"""Check a pending request against the separately retained G2 snapshot. Offline only."""
import argparse
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

if __package__:
    from .check_input import compare, require
else:
    from check_input import compare, require


@dataclass(frozen=True)
class Attachment:
    slot: str
    name: str
    data: bytes


@dataclass(frozen=True)
class Request:
    prompt: str
    segment: str
    model: str
    seconds: int
    params: tuple[tuple[str, str], ...]
    refs: tuple[Attachment, ...]


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), 'JSON 含重复字段')
    return obj


def nonempty(s):
    return isinstance(s, str) and bool(s.strip())


def read_request(path):
    """Read a local export. Relative attachment paths stay under its own folder."""
    doc = json.loads(path.read_text(encoding='utf-8-sig'), object_pairs_hook=unique)
    require(isinstance(doc, dict) and set(doc) == {'prompt', 'segment', 'model', 'seconds', 'params', 'refs'},
            '待发请求字段缺失或未识别')
    require(isinstance(doc['params'], dict) and isinstance(doc['refs'], list), '参数或附件格式错误')
    root = path.resolve().parent
    files = []
    for ref in doc['refs']:
        require(isinstance(ref, dict) and set(ref) == {'slot', 'path'} and nonempty(ref['path']),
                '每项附件须含 slot 和 path')
        file = Path(ref['path'])
        require(not file.anchor and '..' not in file.parts, '附件须在导出目录内')
        source = (root / file).resolve()
        require(source.is_relative_to(root) and source.is_file(), '附件文件缺失或路径越界')
        files.append(Attachment(ref['slot'], file.name, source.read_bytes()))
    return Request(doc['prompt'], doc['segment'], doc['model'], doc['seconds'],
                   tuple(doc['params'].items()), tuple(files))


def verify(request, frozen, lock, prompt_lock, *, max_chars=None, max_bytes=None):
    """Return the immutable input for the caller's existing adapter or raise before it runs."""
    require(sha256(frozen).hexdigest() == lock, '基准清单与留存摘要不符')
    baseline = json.loads(frozen.decode('utf-8-sig'), object_pairs_hook=unique)
    require(isinstance(baseline, dict) and baseline.get('format') == 1 and
            baseline.get('prompt_sha256') == prompt_lock, '清单与独立留存的定稿正文摘要不符')
    require(all(nonempty(s) for s in (request.prompt, request.model, request.segment)) and
            type(request.seconds) is int and request.seconds > 0, '正文、模型、段号或时长无效')
    require(all(nonempty(k) and nonempty(v) for k, v in request.params), '参数需为非空字符串')
    params = unique(request.params)
    require({'aspect', 'fps'} <= params.keys(), '缺少实际画幅 aspect 或帧率 fps')
    raw = request.prompt.encode('utf-8')
    problems = []
    for cap, size, unit in [(max_chars, len(request.prompt), '字符'), (max_bytes, len(raw), 'UTF-8 字节')]:
        if cap is not None:
            require(type(cap) is int and cap > 0, '上限必须是正整数')
            if size > cap:
                problems.append(f'{size} {unit}超过 {cap} {unit}')
    refs = []
    slots = set()
    for item in request.refs:
        require(nonempty(item.slot) and item.slot not in slots and nonempty(item.name) and
                type(item.data) is bytes and item.data, '附件内容为空或槽位无效、重复')
        slots.add(item.slot)
        refs.append(dict(slot=item.slot, name=item.name, sha256=sha256(item.data).hexdigest()))
    missing = set(re.findall(r'@(?:Image|Audio|Video)\d+', request.prompt)) - slots
    if missing:
        problems.append('正文引用缺图或音视频 ' + ' '.join(sorted(missing)))
    actual = dict(format=1, segment=request.segment, model=request.model, seconds=request.seconds,
                  params=params, prompt_sha256=sha256(raw).hexdigest(), refs=refs)
    try:
        compare(frozen, lock, actual)
    except ValueError as exc:
        problems.append(str(exc))
    require(not problems, '。'.join(problems))
    # No path is reopened after validation. The adapter must consume these exact bytes.
    return Request(request.prompt, request.segment, request.model, request.seconds,
                   tuple(params.items()), tuple(request.refs))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--baseline', required=True, type=Path)
    p.add_argument('--lock', required=True)
    p.add_argument('--prompt-lock', required=True)
    p.add_argument('--pending', required=True, type=Path)
    p.add_argument('--max-chars', type=int)
    p.add_argument('--max-bytes', type=int)
    a = p.parse_args()
    require(not a.pending.samefile(a.baseline), '不得用清单自比')
    req = read_request(a.pending)
    require(nonempty(req.prompt), '正文无效')
    print(f'{len(req.prompt)} 字符，{len(req.prompt.encode())} UTF-8 字节，{len(req.refs)} 项附件', flush=True)
    verify(req, a.baseline.read_bytes(), a.lock, a.prompt_lock,
           max_chars=a.max_chars, max_bytes=a.max_bytes)
    print('本地请求与留存版本一致。未发起生成，未验证批准或平台收件。')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, RuntimeError) as exc:
        print('未通过', exc, file=sys.stderr)
        sys.exit(2)
