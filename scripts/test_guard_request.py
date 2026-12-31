"""Synthetic offline checks. No actual model, account or network calls."""
from dataclasses import replace
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from check_input import snapshot
from guard_request import read_request, verify


class RequestChecks(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.body = '冬' * 3000 + '。\n@Image1 人物 @Image2 远山 @Image3 果篮 @Image4 古楼'
        self.prompt = self.root / 'approved.txt'
        self.prompt.write_bytes(self.body.encode())
        refs = []
        for n in range(1, 5):
            path = self.root / f'{n}.bin'
            path.write_bytes(bytes([n]))
            refs.append({'slot': f'@Image{n}', 'path': path.name})
        self.raw = dict(prompt=self.body, segment='SEG-01', model='demo', seconds=30,
                        params={'aspect': '9:16', 'fps': '24'}, refs=refs)
        self.pending = self.root / 'pending.json'
        self.pending.write_text(json.dumps(self.raw), encoding='utf8')
        self.req = read_request(self.pending)
        frozen = snapshot(self.prompt, 'demo', 'SEG-01', 30, self.raw['params'].items(),
                          [(r['slot'], self.root / r['path']) for r in refs])
        data = json.dumps(frozen).encode()
        self.base = self.root / 'base.json'
        self.base.write_bytes(data)
        self.locks = data, sha256(data).hexdigest(), sha256(self.body.encode()).hexdigest()

    def test_decoded_text_and_units(self):
        self.assertEqual(self.req, verify(self.req, *self.locks, max_chars=4000))
        for args in [dict(max_bytes=4000), dict(max_chars=3000), dict(max_bytes=0)]:
            with self.assertRaises(ValueError):
                verify(self.req, *self.locks, **args)

    def test_short_and_wrong_images_never_reach_consumer(self):
        sent = []
        bad = replace(self.req, prompt='走过远山和古楼', refs=self.req.refs[:2] + self.req.refs[3:])
        with self.assertRaisesRegex(ValueError, 'prompt_sha256.*附件数量.*第3'):
            sent.append(verify(bad, *self.locks))
        self.assertEqual([], sent)

    def test_post_check_file_change_does_not_replace_checked_bytes(self):
        ok = verify(self.req, *self.locks)
        (self.root / '1.bin').write_bytes(b'different content')
        self.assertEqual(ok.refs[0].data, b'\x01')
        with self.assertRaisesRegex(ValueError, '第1'):
            verify(read_request(self.pending), *self.locks)

    def test_reordered_changed_omitted_or_added(self):
        refs = self.req.refs
        for wrong in [refs[::-1], refs[:-1], refs + (replace(refs[0], slot='first_frame'),),
                      (replace(refs[0], name='other'),) + refs[1:], (refs[0],) * 4, ()]:
            with self.assertRaises(ValueError):
                verify(replace(self.req, refs=wrong), *self.locks)

    def test_different_params(self):
        for changes in [dict(seconds=15), dict(seconds=True), dict(model='changed'), dict(segment='B'),
                        dict(params=(('aspect', '16:9'), ('fps', '24'))), dict(params=(('aspect', '9:16'),)),
                        dict(params=(('aspect', '9:16'), ('fps', '30'))), dict(prompt=self.body + '\n')]:
            with self.assertRaises(ValueError):
                verify(replace(self.req, **changes), *self.locks)

    def test_unbound_tag_even_if_manifest_agrees(self):
        base = json.loads(self.locks[0]); base['refs'].pop()
        data = json.dumps(base).encode()
        with self.assertRaisesRegex(ValueError, '@Image4'):
            verify(replace(self.req, refs=self.req.refs[:-1]), data, sha256(data).hexdigest(), self.locks[2])

    def test_untrusted_or_wrong_locks(self):
        data, lock, prompt_lock = self.locks
        for args in [(data + b' ', lock, prompt_lock), (data, lock, '0' * 64)]:
            with self.assertRaises(ValueError):
                verify(self.req, *args)

    def test_invalid_export(self):
        for content in ['{"prompt":"x","prompt":"y"}', json.dumps(dict(self.raw, extra=True)),
                        json.dumps(dict(self.raw, refs=[dict(slot='x', path='../x')])),
                        json.dumps(dict(self.raw, refs=[dict(slot='x', path='missing')])),
                        json.dumps(dict(self.raw, refs=None))]:
            self.pending.write_text(content, encoding='utf8')
            with self.assertRaises(ValueError):
                read_request(self.pending)

    def test_cli(self):
        cmd = [sys.executable, '-B', '-X', 'utf8', str(Path(__file__).with_name('guard_request.py')),
               '--baseline', str(self.base), '--lock', self.locks[1], '--prompt-lock', self.locks[2],
               '--pending', str(self.pending)]
        for args, code in [(['--max-chars','4000'],0), (['--max-bytes','4000'],2)]:
            proc = subprocess.run(cmd+args, capture_output=True, timeout=10)
            self.assertEqual(proc.returncode, code, proc.stderr)


if __name__ == '__main__':
    unittest.main(verbosity=2)
