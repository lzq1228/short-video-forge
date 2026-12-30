"""Offline regression tests. Uses only the bundled fictional text fixtures."""
import json
from pathlib import Path
import subprocess
import sys
import unittest
from assemble import digest, render, unique, compare, unmapped

BASE = Path(__file__).resolve().parents[1]
PLAN = BASE / 'examples/key.json'
LOCK = 'd78bc091d8d176152495a8c649c8b06d01bce3a985ae21f0864c7ac156be5062'


def command(*args):
    return subprocess.run([sys.executable, '-B', '-X', 'utf8', str(BASE / 'scripts/assemble.py'),
                           str(PLAN), *args], capture_output=True, timeout=15)


class PromptChecks(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads(PLAN.read_text(encoding='utf-8'), object_pairs_hook=unique)
        self.a, self.b = self.doc['segments']
        self.s1, self.s2 = self.a['shots']
        self.s3, self.s4 = self.b['shots']
        self.cue = self.s4['dialogue'][0]

    def reject(self, pattern):
        with self.assertRaisesRegex(ValueError, pattern):
            render(self.doc)

    def test_reproduce_both_segments(self):
        self.assertEqual(digest(PLAN.read_bytes()), LOCK)
        for sid in ['SEG-01','SEG-02']:
            fixture = BASE / 'examples' / (sid+'.txt')
            args = ['--lock', LOCK, '--segment', sid, '--prompt-lock',digest(fixture.read_bytes())]
            for _ in range(2):
                cp = command(*args)
                self.assertEqual(cp.returncode, 0, cp.stderr)
                self.assertEqual(cp.stdout, fixture.read_bytes())
            self.assertEqual(command(*args, '--check', str(fixture)).returncode, 0)

    def test_changed_lock(self):
        self.assertEqual(command('--lock', '0'*64).returncode, 2)

    def test_no_lock_for_delivery(self):
        self.assertEqual(command('--segment','SEG-01','--check',str(BASE/'examples/SEG-01.txt')).returncode, 2)

    def test_other_segment_rejected(self):
        self.assertEqual(command('--segment','SEG-02','--check',str(BASE/'examples/SEG-01.txt'),'--lock',LOCK,'--prompt-lock',digest((BASE/'examples/SEG-02.txt').read_bytes())).returncode, 2)

    def test_unindexed_clause(self):
        self.assertFalse(unmapped(self.doc))
        self.doc['source']+='\n她没有迈进门。'
        self.assertIn('她没有迈进门。',unmapped(self.doc))

    def test_truncated_delivery(self):
        prompt=(BASE/'examples/SEG-02.txt').read_bytes()
        with self.assertRaisesRegex(ValueError,'第 9 行'):
            compare(prompt,prompt.rsplit(b'\n',1)[0]+b'\n','SEG-02')

    def test_wrong_prompt_lock(self):
        self.assertEqual(command('--segment','SEG-01','--lock',LOCK,'--prompt-lock','0'*64).returncode,2)

    def test_missing_beauty(self):
        self.doc['cast']['小满'] = '小满，蓝外套'
        self.reject('R1')

    def test_no_beauty_record(self):
        del self.doc['beauty_anchor']
        self.reject('beauty_anchor')

    def test_wrong_hand_at_seam(self):
        self.s3['start'] = self.s3['start'].replace('右掌','左掌')
        self.reject('起点')

    def test_lost_push(self):
        self.s3['action'] = '父亲接过钥匙'
        self.reject('R4')

    def test_too_early(self):
        self.cue['span']=[20,36]
        self.reject('R5')

    def test_wrong_speaker(self):
        self.cue['who']='小满'
        self.reject('R5')

    def test_wrong_line(self):
        self.cue['words']='钥匙你自己留着吧。'
        self.reject('R5')

    def test_packed_sentences(self):
        self.cue['words']='留着。别还。'
        self.reject('只放一句')

    def test_cue_crossing_cut(self):
        self.cue['span']=[19,41]
        self.reject('越界')

    def test_two_speakers_in_request(self):
        self.s3['dialogue']=[dict(self.cue,who='小满',span=[2,15])]
        self.reject('多人')

    def test_rolling_window_across_seam(self):
        self.a['audio']='原生普通话，no music'
        self.s1['dialogue']=[dict(self.cue,span=[2,16])]
        self.s2['dialogue']=[dict(self.cue,span=[37,50])]
        self.reject('滚动十秒')

    def test_gap(self):
        self.s2['span'][0]+=1
        self.reject('断裂')

    def test_shot_missing(self):
        self.b['shots'].pop()
        self.reject('铺满')

    def test_bad_total(self):
        self.doc['total']=121
        self.reject('总时间')

    def test_style_missing(self):
        del self.doc['style']['光源/阴影']
        self.reject('风格')

    def test_oversize(self):
        self.a['locks']+='字'*4000
        self.reject('超限')

    def test_incomplete_cast(self):
        self.b['cast'].remove('小满')
        self.reject('未绑定')

    def test_unrendered_shot_field(self):
        self.s3['extra_action']='父亲临时换手'
        self.reject('未处理字段')

    def test_placeholder(self):
        self.s4['sound']='同上'
        self.reject('占位')

    def test_omitted_approval(self):
        self.a['ticks']=130
        self.s2['span'][1]=130
        self.reject('低于红线')

    def test_yellow_density(self):
        self.a['ticks']=90
        self.s2['span'][1]=90
        self.reject('密度偏低')

    def test_only_modified_segment_changes(self):
        before=render(self.doc)[1]
        self.s4['sound']='父亲轻声说完，女儿的袖口擦过衣摆'
        after=render(self.doc)[1]
        self.assertEqual(before['SEG-01'],after['SEG-01'])
        self.assertNotEqual(before['SEG-02'],after['SEG-02'])

    def test_semantics_requires_reader(self):
        # Establish a deliberate limitation. Presence of an anchor cannot disprove a contradiction.
        self.s3['action']+='，但钥匙已经在父亲口袋里'
        self.assertIn('父亲口袋里',render(self.doc)[1]['SEG-02'])

class OneRequestChecks(unittest.TestCase):
    def setUp(self):
        self.plan = BASE / 'examples/key-12s.json'
        self.doc = json.loads(self.plan.read_bytes(), object_pairs_hook=unique)
        self.shots = self.doc['segments'][0]['shots']
        self.expected = (BASE / 'examples/key-12s.txt').read_bytes()

    def test_single_clock(self):
        _, parts, stats = render(self.doc)
        self.assertEqual(list(parts), ['SEG-01'])
        self.assertEqual(stats[0][1], '12.0')
        self.assertEqual([s['span'] for s in self.shots], [[0,30],[30,60],[60,80],[80,120]])
        self.assertEqual(self.shots[3]['dialogue'][0]['span'], [85,101])
        self.assertFalse(unmapped(self.doc))

    def test_same_requirements_and_cast(self):
        old = json.loads(PLAN.read_bytes())
        for prop in ('cast', 'source', 'style', 'total', 'beauty_anchor'):
            self.assertEqual(self.doc[prop], old[prop])
        self.assertEqual([r['quote'] for r in self.doc['rules']], [r['quote'] for r in old['rules']])
        self.assertEqual(len(self.doc['segments'][0]['refs']), 2)

    def test_exact_text(self):
        self.assertEqual(digest(self.plan.read_bytes()), '9952d1ed28252f595767820afd073938f9da1531ef9a94f83b959f12ad101f34')
        self.assertEqual(digest(self.expected), '05f8dbe48a1244647f689cb4520f3f74372153df6f28b2f2c7b155597f84c6fb')
        self.assertEqual(render(self.doc)[1]['SEG-01'].encode(), self.expected)

    def test_dialogue_time_not_reset(self):
        self.shots[3]['dialogue'][0]['span'] = [25,41]
        with self.assertRaisesRegex(ValueError, '越界'):
            render(self.doc)

    def test_last_line_only(self):
        before = render(self.doc)[1]['SEG-01'].splitlines()
        quote = '你那把，留着。'
        self.doc = json.loads(json.dumps(self.doc, ensure_ascii=False).replace(quote, '这把你留着。'))
        after = render(self.doc)[1]['SEG-01'].splitlines()
        self.assertEqual(len(before), len(after))
        self.assertEqual([i for i,pair in enumerate(zip(before,after)) if pair[0] != pair[1]], [7])
        self.assertEqual(before[7].replace(quote, '这把你留着。'),after[7])

    def test_split_notice_only_in_report(self):
        self.assertIn('30 秒以内且含多段',command().stdout.decode())
        for plan in (PLAN,self.plan):
            result = subprocess.run([sys.executable,'-B','-X','utf8',str(BASE/'scripts/assemble.py'),
                                     str(plan),'--segment','SEG-01'], capture_output=True,timeout=15,check=True)
            self.assertNotIn('30 秒以内且含多段',result.stdout.decode())

if __name__ == '__main__':
    unittest.main(verbosity=2)
