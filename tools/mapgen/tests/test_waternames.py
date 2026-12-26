"""zones/water-names.json, the suggested places of the names of water (SPEC 39)."""
import json
import os
import unittest
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest import mock

from tools.mapgen import draw, sandbox, waternames as WN, zonefile

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))


class Names(unittest.TestCase):
    def test_the_file(self):
        """Every entry is of a map to draw, on the map, and of a type the labels have."""
        with open(os.path.join(REPO, WN.SOURCE), encoding='utf-8') as fh:
            text = fh.read()
        self.assertIsNone(sandbox.TRACES.search(text))
        for key, names in json.loads(text)['maps'].items():
            entry = zonefile.entry(key, REPO)
            self.assertFalse(any(m in entry for m in ('same_as', 'part_of', 'empty')), key)
            for n in names:
                self.assertIn(n['type'], draw.TYPE_CLASS)
                self.assertTrue(all(64 <= v <= 1984 for v in n['at']), (key, n))
            ids = [x['id'] for x in WN.labels(names)]
            self.assertEqual(len(ids), len(set(ids)), key)

    def test_the_decorators_file(self):
        with TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'zones', '9', '0'))
            b = SimpleNamespace(map='9/0', zone=os.path.join(d, 'zones', '9', '0'), path=lambda *p: os.path.join(d, *p), repo=d)
            with mock.patch.object(WN.AL, 'is_one', return_value=False):
                self.assertIsNone(WN.for_decorator(b, d))                          # no file: no suggestion, and no error
                def write(text):
                    with open(os.path.join(d, WN.SOURCE), 'w') as fh:
                        fh.write(text)
                write(json.dumps({'maps': {'9/0': [{'text': 'Sea\nof\nReeds', 'type': 'sea', 'at': [700, 900]}]}}))
                self.assertEqual(json.loads(WN.for_decorator(b, d)), {'units': 'px', 'labels': [
                    {'id': 'water.sea-of-reeds', 'type': 'sea', 'anchor': {'map': [700, 900]},
                     'label': {'text': 'Sea\nof\nReeds', 'align': 'center', 'valign': 'middle'}}]})
                b.map = '9/1'
                self.assertIsNone(WN.for_decorator(b, d))
                write('{')                                                         # broken: a warning, and the run goes on
                with self.assertLogs('mapgen', 'WARNING'):
                    self.assertIsNone(WN.for_decorator(b, d))
            b.map = '9/0'
            with mock.patch.object(WN.AL, 'is_one', return_value=True):
                self.assertIsNone(WN.for_decorator(b, d))
