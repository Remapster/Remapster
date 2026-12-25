"""ofchecks.py and what the checks in a sandbox make of original.json: what the approved original has too is named, not counted (SPEC 46)."""
import contextlib
import io
import json
import os
import shutil
import tempfile
import unittest
from unittest import mock

from tools.mapgen.tests.test_ximap import load

HERE = os.path.dirname(os.path.abspath(__file__))
Q = load(os.path.join(HERE, '..', 'agent', 'svgq.py'), 'svgq')
M = load(os.path.join(HERE, '..', 'agent', 'measure.py'), 'measure')
HEAD = '<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048"><g id="town" data-name="Town">'
# a square, a yard walled off from it, and a line that stops short of the wall
DRAWING = HEAD + '''<path id="floor-1" class="rm-f-floor_field" d="M100,100 L700,100 L700,500 L100,500 Z"/>
<path id="wall-1" class="rm-s-wall" d="M100,100 L700,100 L700,500 L100,500 Z"/>
<path id="wall-2" class="rm-s-wall" d="M550,100 L550,500"/>
<path id="wall-3" class="rm-s-wall" d="M200,300 L200,496"/>
%s</g></svg>'''
MORE = '<path id="wall-4" class="rm-s-wall" d="M100,200 L180,200 L180,100"/>'
DECOR = HEAD + '<path id="hut" data-layer="landmarks" class="rm-f-snow" d="M540,200 L560,200 L560,300 L540,300 Z"/>%s</g></svg>'
LABELS = {'units': 'px', 'labels': [{'id': 'inn', 'type': 'place', 'anchor': {'map': [900, 300]}, 'label': {'text': 'Inn'},
                                     'leader': {'to': [600, 300]}}]}


class Marked(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir)
        here = mock.patch.object(Q, 'HERE', self.dir)
        here.start()
        self.addCleanup(here.stop)
        self.write('frame.json', {'map': '900', 'px_per_yalm': 0.8, 'size': 2048, 'units': 'px'})
        self.write('features.geojson', {'type': 'FeatureCollection', 'units': 'px', 'features': []})
        self.write('drawing.svg', DRAWING % '')
        self.write('decor.svg', DECOR % '')
        self.write('labels.json', LABELS)

    def write(self, name, what):
        with open(os.path.join(self.dir, name), 'w', encoding='utf-8') as fh:
            fh.write(what if isinstance(what, str) else json.dumps(what))

    def run_(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertIn(Q.main(list(args)), (0, None))
        return json.loads(out.getvalue()) if '--json' in args else out.getvalue().splitlines()

    def approve(self, exits=()):
        """original.json from the drawing that lies here now, as ofchecks.answers makes it."""
        r = {k: v or [] for k, v in self.run_('reach', '--no-ink', '--json').items() if k in ('exits', 'islands', 'splits', 'shut', 'ways')}
        islands = sorted(r['islands'], key=lambda i: -i['area_px2'])[1:]           # its exits lead to the largest floor
        doc = {'reach': {**dict.fromkeys(('exits', 'splits', 'shut', 'ways'), []), **r, 'islands': islands}}
        for name in ('lint', 'doors', 'leaders', 'decor-check'):
            doc[name] = self.run_(name, '--json')
        self.write('original.json', doc)

    def test_a_map_without_a_way_out_is_no_island(self):
        self.assertIn('2 problems: island', self.run_('reach', '--no-ink')[0])
        self.write('original.json', {'reach': {k: [] for k in ('exits', 'islands', 'splits', 'shut', 'ways')}})
        text = self.run_('reach', '--no-ink')
        self.assertRegex(text[0], '^reach: NOT OK, 1 problem: island [0-9.]+ yalm² at E-')         # the yard, not the square
        self.assertTrue(any('reach from the largest floor, as no way leads out' in t for t in text))

    def test_what_the_original_has_too_is_named_and_not_counted(self):
        before = {c: self.run_(*c)[0] for c in (('reach', '--no-ink'), ('decor-check',), ('leaders',))}
        self.assertTrue(all('NOT OK' in v for v in before.values()), before)
        self.assertNotIn('nothing found', self.run_('lint')[-1])
        self.approve()
        self.assertEqual(self.run_('reach', '--no-ink')[0], 'reach: OK: nothing but 1 place the approved original has too')
        self.assertEqual(self.run_('decor-check')[0], 'decor-check: OK: nothing but 1 the approved original has too')
        self.assertEqual(self.run_('leaders')[0], 'leaders: OK: nothing but 1 the approved original has too')
        self.assertRegex(self.run_('lint')[-1], r'nothing found but \d+ the approved original has too$')
        self.assertTrue(any('the approved original has too: hut' in t for t in self.run_('decor-check')))

    def test_a_new_problem_still_counts(self):
        self.approve()
        self.write('drawing.svg', DRAWING % MORE)
        self.write('decor.svg', DECOR % '<path id="shed" data-layer="landmarks" class="rm-f-snow" d="M690,200 L710,200 L710,300 L690,300 Z"/>')
        self.assertRegex(self.run_('reach', '--no-ink')[0], r'^reach: NOT OK, 1 problem: island .* at A-\S+; 1 more the approved original has too$')
        self.assertRegex(self.run_('decor-check')[0], '^decor-check: NOT OK, 1 to look at: shed on the wall wall-1; 1 more the approved original has too$')

    def test_an_island_that_grew_is_new(self):
        self.approve()
        self.write('drawing.svg', (DRAWING % '').replace('M550,100 L550,500', 'M430,100 L430,500'))
        self.assertIn('reach: NOT OK, 1 problem: island', self.run_('reach', '--no-ink')[0])

    def test_drops(self):
        line = lambda x, deep: {'drop': deep, 'places': [[x, y] for y in range(0, 100, 4)]}
        rows = [line(100, 3), line(100, 6), line(300, 3), {'drop': 3, 'places': [[100, y] for y in range(60, 200, 4)]}]
        M.of_the_original(rows, [line(101, 3.4)], 1.0)
        self.assertEqual([r['original'] for r in rows], [True, False, False, False])
        self.assertNotIn('places', rows[0])


if __name__ == '__main__':
    unittest.main()
