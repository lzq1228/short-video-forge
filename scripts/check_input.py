"""Compare a local input snapshot with independently read text, parameters and files. No network."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def file_id(path):
    h = sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(chunk)
    require(path.stat().st_size > 0, '附件为空')
    return h.hexdigest()


def snapshot(prompt, model, segment, seconds, params, refs):
    raw = prompt.read_bytes()
    require(raw.decode('utf-8-sig').strip(), '正文为空')
    require(model.strip() and segment.strip() and seconds > 0, '需填模型、段号和实际时长')
    options = {}
    for key, value in params:
        require(key.strip() and value.strip() and key not in options, '参数缺失或重复')
        options[key] = value
    files = []
    for slot, name in refs:
        require(slot.strip() and all(r['slot'] != slot for r in files), '附件标签缺失或重复')
        path = Path(name)
        files.append(dict(slot=slot, name=path.name, sha256=file_id(path)))
    return dict(format=1, model=model, segment=segment, seconds=seconds, params=options,
                prompt_sha256=sha256(raw).hexdigest(), refs=files)


def compare(frozen, lock, actual):
    require(sha256(frozen).hexdigest() == lock, '基准清单与留存摘要不符')
    expected = json.loads(frozen.decode('utf-8-sig'))
    require(isinstance(expected, dict) and expected.keys() == actual.keys(), '基准清单字段不全或不兼容')
    changes = [k for k in actual if k not in ('refs', 'params') and expected[k] != actual[k]]
    require(isinstance(expected['params'], dict), '基准参数无效')
    for key in sorted(expected['params'].keys() | actual['params'].keys()):
        if expected['params'].get(key) != actual['params'].get(key):
            changes.append(f'参数 {key}')
    before, after = expected['refs'], actual['refs']
    require(isinstance(before, list), '基准附件列表无效')
    if len(before) != len(after):
        changes.append(f'附件数量 {len(before)} → {len(after)}')
    for i, (left, right) in enumerate(zip(before, after), 1):
        if left != right:
            require(isinstance(left, dict), '基准附件无效')
            diff = [label for field, label in [('slot','槽位'), ('name','文件名'), ('sha256','内容')]
                    if left.get(field) != right.get(field)]
            changes.append(f'第{i}项附件' + ('与'.join(diff) or '字段'))
    require(not changes, '输入不符，核对 ' + '、'.join(changes))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument('--record', type=Path, help='create a new baseline without overwriting')
    group.add_argument('--check', type=Path, help='existing baseline')
    p.add_argument('--lock')
    p.add_argument('--prompt', type=Path, required=True)
    p.add_argument('--model', required=True)
    p.add_argument('--segment', required=True)
    p.add_argument('--seconds', type=int, required=True)
    p.add_argument('--param', nargs=2, action='append', default=[], metavar=('KEY', 'VALUE'))
    files = p.add_mutually_exclusive_group(required=True)
    files.add_argument('--ref', nargs=2, action='append', metavar=('SLOT', 'FILE'))
    files.add_argument('--no-refs', action='store_true')
    a = p.parse_args()
    require((a.check is not None) == (a.lock is not None), '比对必须提供原清单摘要，建档时不传摘要')
    current = snapshot(a.prompt, a.model, a.segment, a.seconds, a.param, a.ref or [])
    if a.record:
        encoded = (json.dumps(current, ensure_ascii=False, indent=2, sort_keys=True) + '\n').encode()
        with a.record.open('xb') as out:
            out.write(encoded)
        print('本地清单 SHA256', sha256(encoded).hexdigest(), '另存摘要，清单不代表批准')
    else:
        require(not a.prompt.samefile(a.check), '正文不能是清单本身')
        compare(a.check.read_bytes(), a.lock, current)
        print('本地输入一致。仅核所列文件与参数，未验证平台收件、批准或成片。')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError) as exc:
        print('未通过', exc, file=sys.stderr)
        sys.exit(2)
