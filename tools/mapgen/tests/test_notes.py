"""SPEC 18: the notes and status files of the map agents (notes.py)."""
import json
import os
import subprocess
import tempfile
import unittest

from tools.mapgen import notes as N
from tools.mapgen.bundle import Bundle


class NotesTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.b = Bundle('900', repo=self.tmp.name)
        os.makedirs(self.b.zone)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, doc):
        with open(os.path.join(self.b.zone, name), 'w') as fh:
            json.dump(doc, fh, indent=1)

    def note(self, nid, kind, applies_to, **kw):
        return {'id': nid, 'by': 'owner', 'at': '2026-12-15', 'kind': kind, 'applies_to': applies_to,
                'text': kw.pop('text', 'a note'), **kw}

    def test_excluded_reasons_and_review_spots(self):
        self.write('cartographer.notes.json', {'format': N.NOTES_FORMAT, 'role': 'cartographer', 'notes': [
            self.note('house', 'exclude', {'sub_area': 466, 'box': [1, 2, 3, 4]}),
            self.note('door', 'exclude', {'feature': 'door._6t2'}),
            self.note('strip', 'floor', {'box': [5, 6, 7, 8]}, reason='behind a counter')]})
        self.write('surveyor.notes.json', {'format': N.NOTES_FORMAT, 'role': 'surveyor', 'notes': [
            self.note('review-a', 'review', {'name': 'a', 'box': [0, 0, 9, 9]}, text='spot a')]})
        self.assertEqual(N.excluded(self.b), ({466}, [[1, 2, 3, 4]], {'door._6t2'}))
        self.assertEqual(N.floor_reasons(self.b), [({'box': [5, 6, 7, 8]}, 'behind a counter', 'strip')])
        self.assertEqual(N.review_spots(self.b), [{'name': 'a', 'why': 'spot a', 'box': [0, 0, 9, 9]}])
        self.assertEqual([n['role'] for n in N.notes(self.b)], ['surveyor', 'cartographer', 'cartographer',
                                                                 'cartographer'])
        self.assertEqual(N.problems(self.b), [])

    def test_leak_check_and_format(self):
        self.write('cartographer.notes.json', {'format': N.NOTES_FORMAT, 'role': 'cartographer', 'notes': [
            self.note('wall', 'note', {}, text="the art shows a wall here"),
            self.note('nothing', 'exclude', {}),
            {'id': 'bare', 'kind': 'note', 'text': 'x'}]})
        self.write('decorator.status.json', {'format': N.STATUS_FORMAT, 'role': 'surveyor'})
        probs = N.problems(self.b)
        self.assertTrue(any('"art"' in p for p in probs), probs)
        self.assertTrue(any('nothing' in p and 'applies to' in p for p in probs), probs)
        self.assertTrue(any('bare lacks by, at' in p for p in probs), probs)
        self.assertTrue(any('decorator.status.json: want format' in p for p in probs), probs)

    def test_findings_and_stale_approvals(self):
        trim = os.path.join(self.b.zone, 'trim.json')
        with open(trim, 'w') as fh:
            fh.write('{"layers": []}\n')
        blob = subprocess.run(['git', 'hash-object', trim], capture_output=True, text=True).stdout.strip()
        self.write('surveyor.status.json', {'format': N.STATUS_FORMAT, 'role': 'surveyor', 'state': 'approved',
                                            'approvals': [{'by': 'owner', 'at': '2026-12-15', 'what': 'trim',
                                                           'inputs': {'trim.json': blob}}],
                                            'findings': [{'id': 'water', 'by': 'surveyor', 'at': '2026-12-15',
                                                          'text': 'the plane is not passable'}]})
        self.assertEqual(N.findings(self.b), {'water': 'the plane is not passable'})
        self.assertEqual(N.stale(self.b, 'surveyor'), [])
        with open(trim, 'w') as fh:
            fh.write('{"layers": [1]}\n')
        (rel, was, now), = N.stale(self.b, 'surveyor')
        self.assertEqual((rel, was), ('trim.json', blob))
        self.assertNotEqual(now, blob)
        self.assertTrue(any('changed since its approval' in p for p in N.problems(self.b)))


if __name__ == '__main__':
    unittest.main()
