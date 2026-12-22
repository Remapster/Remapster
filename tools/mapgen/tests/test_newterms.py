"""`mapgen new-terms`: files in the terms of before 2026-12-22 become the ones of today, and old runs still open."""
import json
import os
import shutil
import subprocess
import tempfile
import unittest

from tools.mapgen import findings as F, newterms as T, notes as N, ops, session as SN, zonecut, zonerun as ZR
from tools.mapgen.bundle import Bundle
from tools.mapgen.sandbox import blob_of

SAID = 'The owner said: "med" is wrong here; see notes/cartographer.md, layers and round 1. \u00e9'
TRIM = '{\n  "format": "remapster-trim/1",\n  "layers": [{"name": "street", "why": "the \\"layers\\" of round 1"}]\n}\n'
NOTES = json.dumps({'format': 'remapster-notes/1', 'role': 'cartographer', 'notes': [
    {'id': 'gate', 'by': 'Akaden', 'at': '2026-12-20', 'kind': 'draw', 'text': SAID, 'why': 'owner'}]},
    indent=1, ensure_ascii=False) + '\n'
FINDING = {'id': 'F001', 'agent': 'cartographer', 'cell': 'H-9', 'box': [960, 1088, 1088, 1216], 'severity': 'med',
           'category': 'missing', 'status': 'open', 'loop': 1, 'raised': 1, 'title': SAID, 'text': SAID, 'history': [
               {'loop': 1, 'round': 1, 'by': 'reviewer', 'status': 'open', 'text': SAID},
               {'loop': 1, 'round': 2, 'by': 'reviewer', 'status': 'open', 'text': 'x',
                'set': {'severity': ['low', 'med'], 'agent': ['decorator', 'cartographer']}}]}


class Convert(unittest.TestCase):
    def setUp(self):
        self.repo = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.repo)
        self.b = Bundle('900/1', repo=self.repo)
        subprocess.run(['git', 'init', '-q', self.repo], check=True)
        self.put('trim.json', TRIM)
        self.put('cartographer.notes.json', NOTES)
        self.put('notes/cartographer.md', '# Notes\n\nround 1, the layers\n')
        self.put('findings.json', json.dumps({
            'format': 'remapster-findings/1', 'map': '900/1', 'next_id': 2, 'findings': [FINDING], 'rounds': [
                {'loop': 1, 'round': 1, 'at': 'x', 'notes': {'cartographer:gate': 'followed'}, 'summary': '1 med'},
                {'loop': 1, 'round': 2, 'at': 'x', 'summary': SAID}]}))
        self.gone = 'a' * 40
        self.put('cartographer.status.json', json.dumps({
            'format': 'remapster-status/1', 'role': 'cartographer', 'approvals': [], 'history': [],
            'pending': [{'inputs': {'trim.json': blob_of(TRIM.encode()), 'cartographer.notes.json': blob_of(NOTES.encode())},
                         'outputs': {'trim.json': self.gone}}],
            'handoff': [{'id': 'a', 'for': ['owner', 'decorator'], 'text': SAID}]}))
        subprocess.run(['git', '-C', self.repo, 'add', '-A'], check=True)          # the blobs are looked up in git

    def put(self, rel, text):
        p = os.path.join(self.b.zone, *rel.split('/'))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8', newline='') as fh:
            fh.write(text)

    def raw(self, rel):
        with open(os.path.join(self.b.zone, *rel.split('/')), 'rb') as fh:
            return fh.read()

    def test_every_word_of_a_remark_stays(self):
        before = {n: self.raw(n) for n in ('trim.json', 'findings.json', 'cartographer.notes.json')}
        said = T.zones(self.repo)
        self.assertTrue(any('1 remark, each as it was' in x for x in said), said)
        self.assertEqual({n: self.raw(n) for n in before}, before)                 # without --go: nothing
        report = self.raw('notes/cartographer.md')
        T.zones(self.repo, go=True)
        self.assertFalse(os.path.exists(os.path.join(self.b.zone, 'cartographer.notes.json')))
        new = self.raw('cartographer.feedback.json').decode()
        self.assertEqual(new, NOTES.replace('remapster-notes/1', 'remapster-feedback/1').replace('\n "notes"', '\n "remarks"'))
        self.assertEqual(N.notes(self.b, 'cartographer')[0]['text'], SAID)
        self.assertEqual(self.raw('reports/cartographer.md'), report)
        self.assertEqual(self.raw('trim.json').decode(), TRIM.replace('trim/1', 'trim/2').replace('"layers":', '"trims":'))
        f = F.load(self.b)                                                         # it is valid, too
        self.assertEqual([r['round'] for r in f['rounds']], [0, 1])
        self.assertEqual(f['rounds'][0]['remarks'], {'cartographer:gate': 'followed'})
        one = f['findings'][0]
        self.assertEqual((one['role'], one['severity'], one['raised'], one['text']), ('cartographer', 'medium', 0, SAID))
        self.assertEqual(one['history'][1]['set'], {'severity': ['low', 'medium'], 'role': ['decorator', 'cartographer']})
        s = json.loads(self.raw('cartographer.status.json'))
        self.assertEqual(s['pending'][0]['inputs'], {'trim.json': blob_of(self.raw('trim.json')),       # so nothing is stale
                                                     'cartographer.feedback.json': blob_of(new.encode())})
        self.assertEqual(s['pending'][0]['outputs'], {'trim.json': self.gone})     # not in git: as it was
        self.assertEqual((s['handoff'][0]['for'], s['handoff'][0]['text']), (['editor', 'decorator'], SAID))
        self.assertEqual(T.zones(self.repo, go=True), [])                          # again: nothing left

    def test_a_lost_word_stops_it(self):
        self.assertEqual(T._same_words({'a': 'med', 'b': ['x']}, {'a': 'medium', 'b': ['x']}), [])
        self.assertEqual(T._same_words({'a': 'x', 'b': 'y'}, {'a': 'x'}), ['y'])


class OldRuns(unittest.TestCase):
    """What a computer still has from before opens, its rounds counted from r0."""
    def setUp(self):
        self.repo = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.repo)

    def test_a_run(self):
        b = Bundle('900', repo=self.repo)
        os.makedirs(b.root)
        with open(SN.path(b), 'w') as fh:
            json.dump({'format': 'remapster-run/1', 'round': 2, 'rounds': [{'loop': 1, 'n': 1}, {'loop': 1, 'n': 2}], 'roles': {
                'reviewer': {'runs': [{'round': 1, 'base': 0, 'review': 1}, {'round': 2, 'base': 1, 'review': 2}]}}}, fh)
        doc = SN.load(b)
        self.assertEqual([(e['round'], e['base'], e['review'], e['files']) for e in doc['roles']['reviewer']['runs']],
                         [(0, -1, 0, 'reviewer-r1'), (1, 0, 1, 'reviewer-r2')])     # its files keep their names
        self.assertEqual([x['n'] for x in doc['rounds']], [0, 1])
        SN.save(b, doc)
        self.assertEqual(SN.load(b), doc)                                          # counted down once

    def test_a_zone_run(self):
        doc = ZR.from_r0({'format': 'remapster-zone-run/1', 'review': {'loop': 1, 'round': 2}})
        self.assertEqual((doc['review']['round'], ZR.from_r0(doc)['review']['round']), (1, 1))

    def test_a_cut(self):
        self.assertIsNone(zonecut.passages(self.repo))
        with open(os.path.join(self.repo, 'connections.json'), 'w') as fh:
            json.dump({'format': 'remapster-connections/1', 'zone': 9, 'connections': [{'kind': 'door'}]}, fh)
        doc = zonecut.passages(self.repo)
        self.assertEqual(doc['passages'], [{'kind': 'door'}])
        self.assertEqual(json.loads(zonecut.passages_text(doc)), doc)

    def test_doctor_names_an_old_key(self):
        with open(os.path.join(self.repo, 'local.settings.json'), 'w') as fh:
            json.dump({'workDir': 'work', 'owner': 'Akaden'}, fh)
        state, said = {n: (s, t) for n, s, t in ops.doctor(self.repo)}['settings']
        self.assertEqual(state, 'warning')
        self.assertIn('"owner" is "editor" now', said)
        self.assertNotIn('Akaden', said)


if __name__ == '__main__':
    unittest.main()
