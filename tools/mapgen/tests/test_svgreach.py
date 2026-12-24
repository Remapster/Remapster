"""agent/svgreach.py: the ways the finished ink closes, and the problems a handoff says are meant (2026-12-23)."""
import contextlib
import io
import json
import os
import shutil
import tempfile
import unittest

from tools.mapgen.tests.test_ximap import load

HERE = os.path.dirname(os.path.abspath(__file__))
Q = load(os.path.join(HERE, '..', 'agent', 'svgq.py'), 'svgq')

HEAD = '<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">'
# two halls, 200 px each, joined by a way between two wall ends {gap} px apart; the exit lies in the left one
DRAWING = HEAD + '''<g id="street" data-name="Street">
<path id="floor-1" class="rm-f-floor_field" d="M100,100 L500,100 L500,300 L100,300 Z"/>
{floors}
<path id="wall-1" class="rm-s-wall" d="M100,100 L500,100 L500,300 L100,300"/>
<path id="wall-2" class="rm-s-wall" d="M300,100 L300,{y0} M300,{y1} L300,300"/>
</g></svg>'''
# a finished map holds the same in map units (512), layer by layer
MAP = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><g id="terrain"><path d="M0,0 L512,0 L512,512 L0,512 Z"/></g>
<g id="walls"><path class="rm-f-ink" fill="none" stroke="#000" stroke-width="1" d="M75,25 L75,{y0} M75,{y1} L75,75"/></g>
<g id="buildings">{house}</g><g id="decorations">{decor}</g></svg>'''


@unittest.skipUnless(shutil.which('rsvg-convert'), 'no rsvg-convert')
class InkTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir)
        for f in ('out', 'preview'):
            os.mkdir(os.path.join(self.dir, f))
        self.write('frame.json', json.dumps({'map': '900', 'px_per_yalm': 0.8, 'size': 2048, 'units': 'px'}))
        self.write('features.geojson', json.dumps({'type': 'FeatureCollection', 'units': 'px', 'features': [
            {'type': 'Feature', 'id': 'exit.z1', 'properties': {'kind': 'zone_line', 'rid': 'z1', 'dest_zone': 101},
             'geometry': {'type': 'Polygon', 'coordinates': [[[98, 180], [102, 180], [102, 220], [98, 220], [98, 180]]]}}]}))

    def write(self, name, text):
        with open(os.path.join(self.dir, name), 'w', encoding='utf-8') as fh:
            fh.write(text)

    def draw(self, gap, name='drawing.svg', floors=''):
        self.write(name, DRAWING.format(y0=200 - gap / 2, y1=200 + gap / 2, floors=floors))

    def finished(self, gap, decor='', name='map.svg', house=''):
        """The finished map: its wall ends `gap` px of clear floor apart, whatever the drawing says."""
        self.write(name, MAP.format(y0=50 - gap / 8, y1=50 + gap / 8, decor=decor, house=house))

    def reach(self, *args, name='drawing.svg'):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = Q.main(['reach', '-f', os.path.join(self.dir, name), *map(str, args)])
        self.assertIn(code, (0, None))
        return json.loads(out.getvalue()) if '--json' in args else out.getvalue().splitlines()

    def test_a_way_the_ink_closes(self):
        """Open in the drawing by 6 px, closed on the finished map: 126's three ways."""
        self.draw(6)
        self.finished(0)
        text = self.reach()
        self.assertRegex(text[0], r'^reach: NOT OK, 1 problem: the ink closes a way \d px wide at \S+ \(300,(199|200|201)\)$')
        self.assertIn('  ink: judged by map.svg', text)
        self.assertTrue(self.reach('--no-ink')[0].startswith('reach: OK'))
        self.finished(5)
        self.assertRegex(self.reach()[0], '^reach: OK: .*no way closed by the ink of a wall$')

    def test_without_a_finished_map_the_lines_count_as_wide_as_their_ink(self):
        self.draw(4.2)
        text = self.reach()
        self.assertIn('NOT OK, 1 problem: the ink closes a way', text[0])
        self.assertTrue(any('judged by the width each line gets' in x and '--preview' in x for x in text))
        self.draw(12)
        self.assertTrue(self.reach()[0].startswith('reach: OK'))

    def test_a_preview_counts_while_it_is_newer(self):
        self.draw(8, 'out/drawing.svg')
        self.finished(0, name='preview/map.svg')
        for age, wrong in ((10, True), (-10, False)):
            at = os.path.getmtime(os.path.join(self.dir, 'out/drawing.svg')) + age
            os.utime(os.path.join(self.dir, 'preview/map.svg'), (at, at))
            text = self.reach(name='out/drawing.svg')
            self.assertEqual('NOT OK' in text[0], wrong)
            self.assertEqual(any('older than the drawing' in x for x in text), not wrong)

    def test_what_the_decorator_drew_is_named_and_no_problem(self):
        self.draw(12)
        tree = '<path class="rm-m-decoration" fill="#000" d="M73,46 L77,46 L77,54 L73,54 Z"/>'
        self.finished(10, tree)
        text = self.reach()
        self.assertTrue(text[0].startswith('reach: OK'), text[0])
        self.assertRegex(text[1], 'something drawn on the floor covers 1 narrow way from side to side: ')

    def test_the_edge_of_an_upper_floor(self):
        """248's footbridge: more floor lies under it, so the flood sees one wide floor; its end is closed all the same."""
        self.draw(100, floors='<path id="floor-2" data-layer="floor-L1" class="rm-f-floor_field" '
                              'd="M320,194 L360,194 L360,206 L320,206 Z"/><path id="wall-3" class="rm-s-wall" '
                              'd="M320,194 L360,194 M320,206 L360,206"/>')
        self.finished(100, house='<path class="rm-m-building" fill="none" stroke="#000" stroke-width="1" d="M80,46 L80,54"/>')
        self.assertRegex(self.reach()[0], r'NOT OK, 1 problem: the ink closes a way 9 px wide at \S+ \(320,200\), '
                                          'the edge of floor-2$')

    def test_a_handoff_says_it_is_meant(self):
        self.draw(6, 'out/drawing.svg')
        mark = {'id': 'shut-gate', 'text': 'The gate is shut.', 'applies_to': {'box': [290, 190, 310, 210]}}
        self.write('out/handoff.json', json.dumps([mark]))
        self.write('preview/map.svg', '')
        self.finished(0, name='preview/map.svg')
        self.assertIn('NOT OK, 1 problem', self.reach(name='out/drawing.svg')[0])          # a handoff alone changes nothing
        self.write('out/handoff.json', json.dumps([{**mark, 'meant': True}]))
        text = self.reach(name='out/drawing.svg')
        self.assertEqual(text[0], 'reach: OK: nothing but 1 place a handoff says is meant')
        self.assertIn('(meant: shut-gate)', text[1])
        self.write('out/handoff.json', '[')                                                 # half written: no error here
        self.assertIn('NOT OK, 1 problem', self.reach(name='out/drawing.svg')[0])

    def test_the_marks_of_the_brief_and_of_round_json(self):
        R = Q.extension('svgreach')
        self.write('brief.md', '- **isle** (cartographer for the decorator; box [1, 2, 30, 40]; meant; 2026-12-23): Nobody gets there.\n'
                               '- **gate** (cartographer; feature z1; meant; 2026-12-23): Shut.\n'
                               '- **other** (cartographer; box [5, 6, 7, 8]; 2026-12-23): This was meant (box) otherwise; meant.\n')
        self.write('round.json', json.dumps({'handoffs': [
            {'from': 'decorator', 'id': 'pit', 'meant': True, 'applies_to': {'box': [9, 9, 1, 1]}},
            {'from': 'decorator', 'id': 'odd', 'meant': True, 'applies_to': {'box': ['a']}}, {'id': 'none', 'meant': True}]}))
        self.assertEqual(R.meant_marks(os.path.join(self.dir, 'drawing.svg')), [
            {'id': 'pit', 'box': [1.0, 1.0, 9.0, 9.0]}, {'id': 'isle', 'box': [1.0, 2.0, 30.0, 40.0]},
            {'id': 'gate', 'feature': 'z1'}])

    def test_islands_exits_and_cuts(self):
        R = Q.extension('svgreach')
        r = {'exits': [{'id': 'z1', 'reachable': False, 'at': [5, 5]}, {'id': 'z2', 'reachable': True, 'at': [5, 5]}],
             'islands': [{'box': [0, 0, 10, 10]}, {'box': [0, 0, 100, 100], 'at': [5, 5]}],
             'splits': [{'at': [5, 5]}, {'at': [50, 50]}], 'shut': []}
        R.mark_meant(r, [{'id': 'a', 'box': [0, 0, 12, 12]}])
        self.assertEqual([x.get('meant') for x in r['exits'] + r['islands'] + r['splits']],
                         ['a', None, 'a', None, 'a', None])                 # an island only when the box covers half of it


if __name__ == '__main__':
    unittest.main()
