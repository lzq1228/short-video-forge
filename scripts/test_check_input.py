"""Offline regression tests with synthetic text fixtures only."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


class Transfer(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.prompt = '手先碰到开关。\n灯亮了才收手。'.encode()
        for name in ('原文', '回读'):
            (self.root / name).write_bytes(self.prompt)
        for i in range(1, 6):
            (self.root / str(i)).write_text(str(i), encoding='utf8')
        self.args = ['--model', 'demo', '--segment', 'SEG-01', '--seconds', '8', '--param', 'aspect', '9:16']
        self.refs = [part for i in range(1, 5) for part in ['--ref', f'@Image{i}', str(i)]]
        self.record = ['--record', 'base.json', '--prompt', '原文']
        self.call(self.record + self.args + self.refs, 0)
        self.lock = sha256((self.root / 'base.json').read_bytes()).hexdigest()
        self.check = ['--check', 'base.json', '--prompt', '回读', '--lock', self.lock]

    def call(self, args, status):
        tool = Path(__file__).resolve().with_name('check_input.py')
        result = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(tool), *args],
                                cwd=self.root, capture_output=True, timeout=10)
        self.assertEqual(result.returncode, status, result.stderr.decode('utf8'))

    def test_copy(self):
        self.call(self.check + self.args + self.refs, 0)

    def test_no_overwrite(self):
        self.call(self.record + self.args + self.refs, 2)
        self.assertEqual(sha256((self.root/'base.json').read_bytes()).hexdigest(), self.lock)

    def test_shortened_or_prefixed(self):
        for raw in (self.prompt.splitlines()[0], b'use skill\n'+self.prompt, self.prompt+b'\n'):
            (self.root / '回读').write_bytes(raw)
            self.call(self.check + self.args + self.refs, 2)

    def test_slot_order_and_review_only_frame(self):
        for refs in (self.refs[3:]+self.refs[:3], self.refs[:-3], self.refs+['--ref','@Image5','5'],
                     self.refs+['--ref','@Image4','5'], ['--no-refs']):
            self.call(self.check + self.args + refs, 2)

    def test_same_name_new_bytes(self):
        (self.root / '2').write_bytes(b'changed')
        self.call(self.check + self.args + self.refs, 2)

    def test_runtime_change(self):
        for pos, value in ((1,'different'), (3,'SEG-02'), (5,'12'), (8,'16:9')):
            args = self.args.copy()
            args[pos] = value
            self.call(self.check + args + self.refs, 2)

    def test_change_baseline_or_omit_lock(self):
        self.call(self.check[:-2] + self.args + self.refs, 2)
        with (self.root / 'base.json').open('ab') as stream:
            stream.write(b' ')
        self.call(self.check + self.args + self.refs, 2)

    def test_explicit_text_only(self):
        self.call(['--record','solo.json','--prompt','原文'] + self.args + ['--no-refs'], 0)
        lock = sha256((self.root/'solo.json').read_bytes()).hexdigest()
        self.call(['--check','solo.json','--prompt','回读','--lock',lock] + self.args + ['--no-refs'], 0)


if __name__ == '__main__':
    unittest.main(verbosity=2)
