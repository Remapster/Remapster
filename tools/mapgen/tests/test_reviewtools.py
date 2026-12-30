"""The review helpers (plan T6): agent/svgreach.py behind `svgq reach`, `svgq doors` and `svgq diff --cells`, and the
reviewer's skill/cells.py (the pictures a review needs). reach runs on the committed Port Jeuno
drawing of review 2 (7c85e49), whose wall-37 shut the Qufim exit that review 1 missed, and on the fixed drawing
(ce4eddd); the rest on made-up drawings."""
import glob
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

from shapely.geometry import shape

from tools.mapgen.tests.test_svgq import Q      # the one svgq copy the tests share (svglabels binds to sys.modules')

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
AGENT = os.path.join(HERE, '..', 'agent')
CELLS = os.path.join(REPO, '.claude', 'skills', 'remapster-reviewer', 'cells.py')
R = Q.extension('svgreach')

SHUT = '7c85e49'          # review 2 of loop 1 on 246: the drawing it reviewed has wall-37 across the Qufim passage
OPENED = 'ce4eddd'        # review 3: the cartographer's fix is in
MAP = 'zones/246/map1'


def git_show(sha, rel, dst):
    r = subprocess.run(['git', '-C', REPO, 'show', f'{sha}:{rel}'], capture_output=True)
    if r.returncode:
        return False
    with open(dst, 'wb') as fh:
        fh.write(r.stdout)
    return True


def svg(body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">\n'
            f'<g id="street">\n{body}\n</g>\n</svg>\n')


def feature(kind, rid, ring, **props):
    return {'type': 'Feature', 'id': f'{kind}.{rid}', 'properties': {'kind': kind, 'rid': rid, **props},
            'geometry': {'type': 'Polygon', 'coordinates': [ring + ring[:1]]}}


def run_q(*args):
    import contextlib
    import io
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = Q.main([str(a) for a in args])
    return code, out.getvalue()


class TestReachByLevel(unittest.TestCase):
    """2026-12-21 (234, 243): a bar drawn over the street and a room's outline under the street split nothing."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir)
        with open(os.path.join(self.dir, 'frame.json'), 'w') as fh:
            json.dump({'px_per_yalm': 4.0, 'units': 'px'}, fh)

    def drawing(self, body):
        p = os.path.join(self.dir, 'drawing.svg')
        with open(p, 'w') as fh:
            fh.write(svg(body))
        return Q.Doc(p)

    STREET = ('<path id="floor-1" data-layer="floor-L0" class="rm-f-floor_built" d="M200,200 L800,200 L800,400 '
              'L200,400 Z"/>')

    def test_a_bar_over_the_street(self):
        d = self.drawing(self.STREET + '<path id="floor-2" data-layer="floor-L1" class="rm-f-floor_built" '
                         'd="M480,180 L520,180 L520,420 L480,420 Z"/>'
                         '<polyline id="wall-a" points="480,180 480,420"/><polyline id="wall-b" points="520,180 520,420"/>')
        r = R.reach(d, [], start=(250, 300))
        self.assertEqual(r['islands'], [])
        self.assertEqual(sorted(x['line'] for x in r['set_aside']), ['wall-a', 'wall-b'])
        self.assertTrue(R.reach_text(r)[0].startswith('reach: OK'))
        self.assertIn('not a split: wall-a, the edge of an upper floor drawn over lower floor', '\n'.join(R.reach_text(r)))

    def test_a_ledge_between_the_street_and_a_terrace_still_splits(self):
        """Review of run fixes 3: the terrace's edge runs along the street, not over it: it stays a wall."""
        d = self.drawing(self.STREET + '<path id="floor-2" data-layer="floor-L1" class="rm-f-floor_built" '
                         'd="M800,200 L1000,200 L1000,400 L800,400 Z"/><polyline id="wall-a" points="800,200 800,400"/>')
        r = R.reach(d, [], start=(250, 300))
        self.assertEqual(r['set_aside'], [])
        self.assertEqual(len(r['islands']), 1)

    def test_a_wall_across_the_street_still_splits(self):
        d = self.drawing(self.STREET + '<polyline id="wall-c" points="500,180 500,420"/>')
        r = R.reach(d, [], start=(250, 300))
        self.assertEqual(len(r['islands']), 1)
        self.assertEqual(r['set_aside'], [])
        first = R.reach_text(r)[0]
        self.assertTrue(first.startswith('reach: NOT OK, 1 problem: island '), first)

    def test_a_room_under_the_street(self):
        import numpy as np
        from PIL import Image
        arr = np.zeros((512, 512, 4), np.uint8)
        arr[..., 0], arr[..., 3] = 128, 255                     # the street at 0 everywhere (-10 to 10 yalm)
        Image.fromarray(arr).save(os.path.join(self.dir, 'heightmap.L0.webp'), lossless=True)
        with open(os.path.join(self.dir, 'heightmap.L0.json'), 'w') as fh:
            json.dump({'size': [512, 512], 'tiles': None, 'height': {'min': -10.0, 'max': 10.0}}, fh)
        body = (self.STREET + '</g><g id="room-7"><polyline id="floor-9" data-layer="interiors" '
                'points="480,180 520,180 520,420 480,420"/>')
        from shapely.geometry import box as box_
        rooms = [({'properties': {'kind': 'interior', 'sub_area': 7, 'h': [-6.0, -4.0]}}, box_(482, 182, 518, 418))]
        r = R.reach(self.drawing(body), [], start=(250, 300), walkable=rooms)
        self.assertEqual(r['islands'], [])
        self.assertEqual(r['set_aside'], [{'line': 'floor-9', 'why': 'the outline of room-7, under the floor drawn over it'}])
        rooms[0][0]['properties']['h'] = [-1.0, 0.5]             # at the street's height: its outline is a wall
        r = R.reach(self.drawing(body), [], start=(250, 300), walkable=rooms)
        self.assertEqual(r['set_aside'], [])
        self.assertEqual(len(r['islands']), 1)


class TestReachWays(unittest.TestCase):
    """In a zone with several maps a way to another map is a way in, as an exit is."""
    TWO = ('<path id="floor-1" data-layer="floor-L0" class="rm-f-floor_built" d="M200,200 L400,200 L400,400 L200,400 Z"/>'
           '<path id="floor-2" data-layer="floor-L0" class="rm-f-floor_built" d="M600,200 L800,200 L800,400 L600,400 Z"/>')
    WEST, EAST = ('9/2', 201.0, 300.0, 10.0), ('9/3', 801.0, 300.0, 10.0)
    EXITS = [(feature('zone_line', 'z1', [[196, 280], [200, 280], [200, 320], [196, 320]]),
              shape({'type': 'Polygon', 'coordinates': [[[196, 280], [200, 280], [200, 320], [196, 320], [196, 280]]]}))]

    setUp, drawing = TestReachByLevel.setUp, TestReachByLevel.drawing

    def test_floor_with_a_way_is_no_island(self):
        d = self.drawing(self.TWO)
        self.assertEqual(len(R.reach(d, [])['islands']), 2)
        r = R.reach(d, [], others=[self.WEST])
        self.assertEqual([i['cell'][:3] for i in r['islands']], ['E-2'])
        r = R.reach(d, [], others=[self.WEST, self.EAST])
        self.assertEqual(r['islands'], [])
        self.assertEqual(R.reach_text(r)[0], 'reach: OK: all 0 exits reachable, floor at all 2 ways to other maps, no island, '
                                               'no way closed by the ink of a wall')

    def test_a_way_with_no_floor_is_named(self):
        r = R.reach(self.drawing(self.TWO), [], others=[self.WEST, self.EAST, ('9/4', 500.0, 300.0, 10.0)])
        self.assertTrue(R.reach_text(r)[0].startswith('reach: NOT OK, 1 problem: no drawn floor at the way to 9/4 at D-2'),
                        R.reach_text(r)[0])

    def test_an_exit_reached_through_another_map(self):
        east = feature('zone_line', 'z2', [[800, 280], [804, 280], [804, 320], [800, 320]])
        ex = self.EXITS + [(east, shape(east['geometry']))]
        d = self.drawing(self.TWO)
        self.assertEqual([e['reachable'] for e in R.reach(d, ex)['exits']].count(False), 1)
        r = R.reach(d, ex, others=[self.WEST, self.EAST])
        self.assertEqual([e['reachable'] for e in r['exits']], [True, True])

    def test_without_ways_nothing_changes(self):
        r = R.reach(self.drawing(self.TWO), self.EXITS)
        self.assertNotIn('ways', r)
        self.assertNotIn('other maps', '\n'.join(R.reach_text(r)))


class TestReachPortJeuno(unittest.TestCase):
    """svgq reach on the committed 246 map: the Qufim exit (z6u4) is cut off before the fix and joined after it."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        cls.shut = os.path.join(cls.tmp, 'shut')
        cls.opened = os.path.join(cls.tmp, 'opened')
        ok = True
        for folder, sha in ((cls.shut, SHUT), (cls.opened, OPENED)):
            os.makedirs(folder)
            for name in ('drawing.svg', 'features.geojson', 'frame.json', 'walkable.geojson'):
                ok = ok and git_show(sha, f'{MAP}/{name}', os.path.join(folder, name))
        if not ok:
            shutil.rmtree(cls.tmp)
            raise unittest.SkipTest(f'needs the repository history ({SHUT}, {OPENED})')

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def reach(self, folder, *extra):
        code, out = run_q('reach', '-f', os.path.join(folder, 'drawing.svg'), '--json', *extra)
        self.assertEqual(code, 0)
        return json.loads(out)

    def test_qufim_exit_cut_off_by_wall_37(self):
        r = self.reach(self.shut)
        by = {e['id']: e for e in r['exits']}
        self.assertEqual(sorted(by), ['z6u0', 'z6u2', 'z6u4', 'zmrs'])           # departures only, no arrivals
        self.assertFalse(by['z6u4']['reachable'])
        self.assertEqual(by['z6u4']['dest_zone'], 126)
        self.assertTrue(by['z6u4']['cell'].startswith('F-5'))
        self.assertIn('walled off', by['z6u4']['why'])
        self.assertTrue(all(by[i]['reachable'] for i in ('z6u0', 'z6u2', 'zmrs')))
        cut = [s for s in r['splits'] if s['wall'] == 'wall-37']           # walkable.geojson beside the drawing
        self.assertTrue(cut)
        self.assertIn('E-6', cut[0]['cells'] + [cut[0]['cell'][:3]])

    def test_fixed_drawing_reaches_every_exit(self):
        r = self.reach(self.opened, '--no-walkable')
        self.assertTrue(all(e['reachable'] for e in r['exits']), r['exits'])
        self.assertIsNone(r['splits'])
        for i in r['islands']:                                       # reported with a box, its cells and its size
            self.assertGreaterEqual(i['area_yalm2'], 9)
            self.assertTrue(i['cells'])

    def test_from_a_point(self):
        r = self.reach(self.shut, '--no-walkable', '--from', '715', '700')        # on the stub past wall-37
        by = {e['id']: e for e in r['exits']}
        self.assertTrue(by['z6u4']['reachable'])
        self.assertFalse(by['zmrs']['reachable'])
        code, _ = run_q('reach', '-f', os.path.join(self.shut, 'drawing.svg'), '--from', '5', '5')
        self.assertEqual(code, 2)                                    # no floor there

    def test_a_sandbox_has_the_rooms_floors_only(self):
        """No walkable.geojson: the walls that cut a room's floor are looked for in rooms.geojson, and the text says so."""
        folder = os.path.join(self.tmp, 'rooms')
        os.makedirs(folder)
        for name in ('drawing.svg', 'features.geojson', 'frame.json'):
            shutil.copyfile(os.path.join(self.shut, name), os.path.join(folder, name))
        with open(os.path.join(self.shut, 'walkable.geojson')) as fh:
            doc = json.load(fh)
        doc['features'] = [f for f in doc['features'] if f['properties']['kind'] == 'interior']
        with open(os.path.join(folder, 'rooms.geojson'), 'w') as fh:
            json.dump(doc, fh)
        r = self.reach(folder)
        self.assertTrue(r['rooms_only'])
        self.assertFalse([s for s in r['splits'] if s['wall'] == 'wall-37'])          # the street's floor: not known here
        self.assertIn("the rooms' floors only", run_q('reach', '-f', os.path.join(folder, 'drawing.svg'))[1])
        self.assertNotIn('rooms_only', self.reach(self.shut))

    def test_text(self):
        code, out = run_q('reach', '-f', os.path.join(self.shut, 'drawing.svg'), '--no-walkable')
        self.assertEqual(code, 0)
        self.assertIn('exit z6u4 to zone 126: NOT reachable', out)
        self.assertIn('1 not reachable', out)


class TestReachSouthernSandoria(unittest.TestCase):
    """svgq reach on the committed 230 drawings: round 1 (b47aa0e) walled the residential exit zmr0 along its zone line
    (wall-82, -84, -86, from a script); round 2 (69dd750) opened it."""

    def test_the_residential_exit(self):
        tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, tmp)
        got = {}
        for sha in ('b47aa0e', '69dd750'):
            os.makedirs(os.path.join(tmp, sha))
            for name in ('drawing.svg', 'features.geojson', 'frame.json'):
                if not git_show(sha, f'zones/230/map1/{name}', os.path.join(tmp, sha, name)):
                    self.skipTest('needs the repository history (b47aa0e, 69dd750)')
            p = os.path.join(tmp, sha, 'drawing.svg')
            got[sha] = {e['id']: e for e in R.reach(Q.Doc(p), R.features(p))['exits']}
        self.assertFalse(got['b47aa0e']['zmr0']['reachable'])
        self.assertEqual(got['b47aa0e']['zmr0']['mouth'], ['wall-82', 'wall-84', 'wall-86'])
        self.assertTrue(all(e['reachable'] for e in got['69dd750'].values()), got['69dd750'])


class TestMadeUp(unittest.TestCase):
    """Doors, islands, diff --cells and the grid's names on made-up drawings."""

    def setUp(self):
        Q.extension('svgreach')                                      # bound to this test's svgq, whatever loaded last
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp)
        # map units (512 space) in the repository's features.geojson: px / 4
        feats = [feature('zone_line', 'zw', [[26, 40], [27, 40], [27, 60], [26, 60]], role='departure', dest_zone=1),
                 feature('zone_line', 'za', [[28, 45], [29, 45], [29, 50], [28, 50]], role='arrival'),
                 feature('zone_line', 'ze', [[123, 40], [124, 40], [124, 60], [123, 60]], role='departure', dest_zone=2)]
        # doors 8 px wide on the line x 200..208 px (x 50..52 map units) at y 100, 140, 180, 220, 260 px
        for k, y in enumerate((100, 140, 180, 220, 260)):
            feats.append(feature('door', f'd{k}', [[50, y / 4 - 0.05], [52, y / 4 - 0.05], [52, y / 4 + 0.05],
                                                   [50, y / 4 + 0.05]]))
        with open(os.path.join(self.tmp, 'features.geojson'), 'w') as fh:
            json.dump({'type': 'FeatureCollection', 'features': feats}, fh)
        with open(os.path.join(self.tmp, 'frame.json'), 'w') as fh:
            json.dump({'px_per_yalm': 3.2}, fh)

    def write(self, name, body):
        p = os.path.join(self.tmp, name)
        with open(p, 'w') as fh:
            fh.write(svg(body))
        return p

    def test_reach_islands_and_a_wall_across(self):
        floor = '<path id="floor-1" class="rm-f-floor_built" d="M100,150 L500,150 L500,250 L100,250 Z"/>'
        room = '<path id="floor-2" class="rm-f-floor_built" d="M600,150 L700,150 L700,250 L600,250 Z"/>'
        p = self.write('drawing.svg', floor + room +
                       '<polyline id="wall-1" class="rm-s-wall_built" points="300,140 300,260"/>')
        r = R.reach(Q.Doc(p), R.features(p))
        by = {e['id']: e for e in r['exits']}
        self.assertFalse(by['zw']['reachable'] and by['ze']['reachable'])
        self.assertNotIn('za', by)                                   # arrivals are not exits
        self.assertEqual([i['cells'] for i in r['islands']], [['E-1', 'E-2']])
        # a hidden wall does not block; a gap narrower than --gap counts as shut, a wider one as open
        p = self.write('drawing.svg', floor + '<path id="wall-1" data-layer="walls-hidden" d="M300,140 L300,260"/>')
        self.assertTrue(all(e['reachable'] for e in R.reach(Q.Doc(p), R.features(p))['exits']))
        for gap, joined in ((2, False), (12, True)):
            p = self.write('drawing.svg', floor + f'<polyline id="wall-1" points="300,140 300,200"/>'
                           f'<polyline id="wall-2" points="300,{200 + gap} 300,260"/>')
            r = R.reach(Q.Doc(p), R.features(p))
            self.assertEqual(all(e['reachable'] for e in r['exits']), joined, gap)

    def test_a_wall_along_an_exits_mouth(self):
        """Fixes of 2026-12-20 (3): a wall along an exit's zone line shuts it, though the flood reaches its floor from
        inside (230's residential exit); a wall across the way beside it does not."""
        floor = '<path id="floor-1" class="rm-f-floor_built" d="M100,150 L500,150 L500,250 L100,250 Z"/>'
        p = self.write('drawing.svg', floor + '<polyline id="wall-1" class="rm-s-wall_built" points="106,155 106,245"/>')
        by = {e['id']: e for e in R.reach(Q.Doc(p), R.features(p))['exits']}
        self.assertFalse(by['zw']['reachable'])
        self.assertEqual(by['zw']['mouth'], ['wall-1'])
        self.assertIn('wall-1 runs across its mouth (opening 0 of 80 px)', by['zw']['why'])
        self.assertTrue(by['ze']['reachable'])
        p = self.write('drawing.svg', floor + '<polyline id="wall-1" class="rm-s-wall_built" points="106,155 106,190"/>'
                       '<polyline id="wall-2" class="rm-s-wall_built" points="100,200 140,200"/>')
        by = {e['id']: e for e in R.reach(Q.Doc(p), R.features(p))['exits']}
        self.assertTrue(by['zw']['reachable'], by['zw'])                    # half of it free; wall-2 runs across

    def test_a_door_shut_since_the_last_round(self):
        """Fixes of 2026-12-20 (6): a door open in the drawing the round started from and shut now is named."""
        a = '<polyline id="wall-1" class="rm-s-wall_built" points="150,100 200,100"/>' \
            '<polyline id="wall-2" class="rm-s-wall_built" points="208,100 260,100"/>'
        os.makedirs(os.path.join(self.tmp, 'out'))
        self.write('drawing.svg', a)
        self.write(os.path.join('out', 'drawing.svg'), a + '<polyline id="wall-3" points="199,100 209,100"/>')
        code, out = run_q('doors', '-f', os.path.join(self.tmp, 'out', 'drawing.svg'), '--box', 0, 90, 400, 110)
        self.assertEqual(code, 0)
        self.assertIn('door d0 at 204,100 B-1/a2: shut; it was open in', out)
        self.assertIn('1 door open in', out)
        self.assertIn('and shut now: d0', out)
        self.assertEqual(out.splitlines()[0], 'doors: NOT OK, 1 door to look at: d0 shut (shut since the round '
                                              'started) at B-1/a2')                  # verdict first (2026-12-21)
        code, out = run_q('doors', '-f', os.path.join(self.tmp, 'drawing.svg'), '--box', 0, 90, 400, 110)
        self.assertNotIn('SHUT SINCE', out)                                  # no previous/ beside it

    def test_doors(self):
        a = '<polyline id="wall-1" class="rm-s-wall_built" points="150,{y} 200,{y}"/>' \
            '<polyline id="wall-2" class="rm-s-wall_built" points="208,{y} 260,{y}"/>'
        body = (a.format(y=100)                                                         # d0 open: an 8 px gap
                + '<polyline id="wall-3" points="150,140 260,140"/>'                    # d1 shut
                + a.format(y=180) + '<polyline id="wall-4" points="204,170 204,190"/>'  # d2 wall through
                + '<polyline id="wall-5" points="150,220 201,220"/><polyline id="wall-6" points="205,220 260,220"/>'
                # d3 narrow; d4 nothing drawn
                )
        p = self.write('drawing.svg', body)
        rows = {r['id']: r for r in R.door_report(Q.Doc(p), R.features(p))}
        self.assertEqual({k: v['status'] for k, v in rows.items()},
                         {'d0': 'open', 'd1': 'shut', 'd2': 'wall through', 'd3': 'narrow', 'd4': 'no line'})
        self.assertEqual(rows['d0']['width_px'], 8.0)
        self.assertAlmostEqual(rows['d0']['opening_px'], 8.0, delta=0.6)
        self.assertEqual(rows['d2']['through'], ['wall-4'])
        self.assertEqual({e['id'] for e in rows['d0']['elements']}, {'wall-1', 'wall-2'})
        code, out = run_q('doors', '-f', p, '--box', 0, 90, 400, 150)
        self.assertEqual(code, 0)
        self.assertIn('door d0 at 204,100 B-1/a2: open', out)
        self.assertIn('2 doors: 1 open, 1 shut', out)

    def test_diff_cells(self):
        old = self.write('old.svg', '<polyline id="wall-1" points="100,100 1000,100"/>'
                                    '<polyline id="wall-2" points="730,730 750,730"/>'
                                    '<polyline id="wall-3" points="330,330 350,330"/>')
        new = self.write('new.svg', '<polyline id="wall-1" points="100,100 1000,100 1000,110"/>'
                                    '<polyline id="wall-2" points="730,730 750,730" class="x"/>'
                                    '<polyline id="wall-4" points="1500,1500 1510,1500"/>')
        code, out = run_q('diff', '--cells', old, new, '--json')
        self.assertEqual(code, 0)
        cells = json.loads(out)[0]['cells']
        self.assertEqual(list(cells), ['H-1', 'C-3', 'F-6', 'L-12'])           # reading order
        self.assertEqual([x['id'] for x in cells['H-1']], ['wall-1'])          # only where its line changed
        self.assertEqual(cells['C-3'][0]['what'], 'removed')
        self.assertEqual(cells['F-6'][0]['what'], 'class')
        self.assertEqual(cells['L-12'][0]['what'], 'added')
        code, out = run_q('diff', '--cells', old, new)
        self.assertIn('  H-1:\n    geometry  wall-1  walls moved', out)
        # what plain diff says of elements with no id and of groups, --cells says too
        new2 = self.write('new2.svg', '<polyline id="wall-1" points="100,100 1000,100"/>'
                                      '<polyline points="5,5 9,9"/></g><g id="yard"><polyline id="wall-9" points="1,1 2,2"/>')
        _, plain = run_q('diff', old, new2)
        _, cells = run_q('diff', '--cells', old, new2)
        for line in ('  elements with no id: 0 removed, 1 added', "  groups added ['yard'], removed []"):
            self.assertIn(line, plain)
            self.assertIn(line, cells)

    def test_diff_in_the_first_review_of_a_run(self):
        """previous/ is empty then: that is said, and no error."""
        self.write('drawing.svg', '')
        with mock.patch.object(Q, 'HERE', self.tmp):
            self.assertNotEqual(run_q('diff', '--cells')[0], 0)                 # no sandbox: OLD NEW is asked for
            os.mkdir(os.path.join(self.tmp, 'previous'))
            code, out = run_q('diff', '--cells')
            self.assertEqual((code, 'all drawn cells count as changed' in out), (0, True))
            self.assertEqual(run_q('diff', '--cells', '--json')[1].strip(), '[]')

    def test_grid_names(self):
        self.assertEqual(R.cell_at(705, 737), 'F-6/a2')
        self.assertEqual(R.cell_at(10, 10), '-')
        self.assertEqual(R.cell_at(64 + 14 * 128 + 127, 64 + 14 * 128 + 127), 'O-15/d4')


class TestCells(unittest.TestCase):
    """skill/cells.py: which larger pictures show the cells a review needs, and which cells have no words yet. It logs
    nothing: mg counts what was read (test_looked.py)."""

    def setUp(self):
        self.box = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.box)
        os.makedirs(os.path.join(self.box, 'skill'))
        shutil.copy(CELLS, os.path.join(self.box, 'skill', 'cells.py'))
        for name in ('ximap.py', 'svgq.py', 'svgreach.py'):
            shutil.copy(os.path.join(AGENT, name), self.box)
        self.put('round.json', {'loop': 1, 'review': 1})
        self.put('views/blocks/index.json', {'review': '1.1', 'needed': ['A-1', 'B-1', 'C-2'], 'blocks': [
            {'name': 'A-1_B-2', 'cells': ['A-1', 'B-1', 'A-2', 'B-2']}, {'name': 'C-1_D-2', 'cells': ['C-1', 'D-1', 'C-2', 'D-2']}]})

    def put(self, rel, doc):
        os.makedirs(os.path.dirname(os.path.join(self.box, rel)), exist_ok=True)
        with open(os.path.join(self.box, rel), 'w') as fh:
            json.dump(doc, fh)

    def run_(self, *args):
        return subprocess.run([sys.executable, os.path.join(self.box, 'skill', 'cells.py'), *args], capture_output=True,
                              text=True)

    def cells(self, *args):
        r = self.run_(*args)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout

    def test_pictures(self):
        out = self.cells('pictures').splitlines()
        self.assertEqual(out, ['A-1 B-1: views/blocks/A-1_B-2/map.webp, beside it sheet.webp',
                               'C-2: views/blocks/C-1_D-2/map.webp, beside it sheet.webp', '3 of 3 cells, 2 places'])
        self.assertEqual(self.cells('pictures', '--left').splitlines()[-1], '3 of 3 cells have no words yet, 2 places')
        self.put('out/review-delta.json', {'coverage': {'A-1': 'quay, matches', 'b-1': 'stairs', 'C-2': ''}})
        self.assertEqual(self.cells('pictures', '--left').splitlines(),
                         ['C-2: views/blocks/C-1_D-2/map.webp, beside it sheet.webp', '1 of 3 cells have no words yet, 1 places'])
        for bad in ([], {'coverage': ['A-1']}, {'coverage': None}):
            self.put('out/review-delta.json', bad)
            self.assertIn('3 of 3 cells', self.cells('pictures', '--left'))
        self.assertFalse(os.path.exists(os.path.join(self.box, 'views', 'cells')))         # nothing logged

    def test_pictures_of_another_review(self):
        self.put('round.json', {'loop': 1, 'review': 2})
        self.assertIn('no larger pictures were cut for this review', self.cells('pictures'))

        out = self.cells('pictures')
        for say in ('`cells.py blocks H-9', '`cells.py --cells H-9`'):       # mg cuts no picture per cell any more
            self.assertIn(say, out)
        self.assertNotIn('has each', out)

    CUT = """
import json, os, re, sys, cells
import numpy as np
from PIL import Image
bad = json.loads(sys.argv[1])           # {folder: label, 'all', 'dies' or 'dies once'}

def crop(place, box, zoom, maps, out=None, **k):
    os.makedirs(out, exist_ok=True)
    at = re.search(r'[A-O]-\\d+_[A-O]-\\d+|S\\d+|whole', out[len(cells.BOX):]).group()       # the folder's, or the fill pass's
    what, written = bad.get(at), []
    if what == 'dies' or (what == 'dies once' and not os.path.exists('died')):
        open('died', 'w').close()
        os._exit(9)
    for label in maps.split(','):
        with open(f'crops-{os.getpid()}.log', 'a') as fh:          # on Windows two processes write over each other in one
            fh.write(json.dumps([label, list(box), cells.X.KEEP]) + '\\n')
        if what in (label, 'all'):
            raise FileNotFoundError(f'no {label} here')
        p = os.path.join(out, label.replace(':', '.') + '.png')
        Image.fromarray(np.full(((box[3] - box[1]) // 4, (box[2] - box[0]) // 4, 3), int(sys.argv[2]), np.uint8)).save(p)
        with open(p[:-4] + '.json', 'w') as fh:
            json.dump({'panels': []}, fh)
        written.append((p, (40, 40), label))
    return 0, written, [], None
cells.X.crop = crop
cells.labels = lambda place: [('map', 'map'), ('roles', 'roles'), ('height:L0', 'height'), ('texture:L0', 'texture')] + [
    ('original', 'original')] * os.path.exists(os.path.join(cells.BOX, 'original.svg'))
def _init():
    pass
cells._init = _init
if __name__ == '__main__':
    sys.exit(cells.picker(['blocks', *sys.argv[3:]]))
"""

    def cut(self, bad, shade, *args):
        """`cells.py blocks` with ximap's crop made up: grey pictures of `shade`, and what `bad` says goes wrong."""
        path = os.path.join(self.box, 'skill', 'cut.py')     # a file: on Windows each worker process loads it again
        with open(path, 'w') as fh:
            fh.write(self.CUT)
        return subprocess.run([sys.executable, path, json.dumps(bad), str(shade), *args], capture_output=True,
                              text=True, cwd=os.path.join(self.box, 'skill'))

    def shade(self, rel):
        from PIL import Image
        with Image.open(os.path.join(self.box, 'views', 'blocks', rel)) as im:
            return round(im.convert('RGB').getpixel((9, 9))[0], -1)

    def there(self):
        root = os.path.join(self.box, 'views', 'blocks')
        return {n: sorted(f for f in os.listdir(os.path.join(root, n)) if f.endswith('.webp'))
                for n in sorted(os.listdir(root)) if os.path.isdir(os.path.join(root, n))}

    FULL = ['height.L0.webp', 'map.webp', 'sheet.webp', 'texture.L0.webp']

    def test_one_failed_picture_leaves_the_others(self):
        """112, 2026-12-21: `blocks D-7` deleted mg's 11 pictures and then crashed on a texture."""
        self.put('views/blocks/index.json', {})
        for workers in ('1', '3'):
            with self.subTest(workers=workers):
                r = self.cut({'C-1_D-2': 'texture:L0', 'F-1_G-2': 'all'}, 100, 'A-1', 'D-1', 'G-1', '--workers', workers)
                self.assertEqual(r.returncode, 1, r.stderr)
                self.assertNotIn('Traceback', r.stderr)
                self.assertIn('C-1_D-2: texture:L0: FileNotFoundError: no texture:L0 here', r.stdout)
                self.assertIn('F-1_G-2: map: FileNotFoundError', r.stdout)
                self.assertEqual(self.there(), {'A-1_B-2': self.FULL, 'C-1_D-2': ['height.L0.webp', 'map.webp', 'sheet.webp']})
                out = self.cells('pictures').splitlines()
                self.assertEqual(out[0], 'A-1: views/blocks/A-1_B-2/map.webp, beside it sheet.webp')
                self.assertIn('(FAILED: texture:L0: FileNotFoundError', out[1])
                self.assertIn('G-1: no picture, it FAILED: map: ', out[2])
                self.assertIn('`cells.py blocks G-1` tries it again', out[2])
        # The reviewer cuts one again: the others stay, whole or not, and the review still needs all its cells.
        r = self.cut({}, 200, 'D-1')
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.there(), {'A-1_B-2': self.FULL, 'C-1_D-2': self.FULL})
        self.assertEqual((self.shade('A-1_B-2/map.webp'), self.shade('C-1_D-2/map.webp')), (100, 200))
        out = self.cells('pictures')
        self.assertIn('G-1: no picture, it FAILED', out)
        self.assertIn('3 of 3 cells', out)
        r = self.cut({'A-1_B-2': 'all'}, 50, 'A-1')                    # it fails now: the one that is there still shows this map
        self.assertEqual(r.returncode, 1)
        self.assertEqual(self.shade('A-1_B-2/map.webp'), 100)
        self.assertIn('A-1: views/blocks/A-1_B-2/map.webp', self.cells('pictures'))

    def test_pictures_of_the_last_map_go(self):
        self.put('views/blocks/index.json', {})
        self.cut({}, 100, 'A-1', 'D-1')
        with open(os.path.join(self.box, 'views', 'blocks', 'C-1_D-2', 'mine.md'), 'w') as fh:
            fh.write('mine')
        with open(os.path.join(self.box, 'map.svg'), 'w') as fh:       # another map
            fh.write('<svg/>')
        r = self.cut({'A-1_B-2': 'map', 'F-1_G-2': 'texture:L0'}, 200, 'A-1', 'G-1')
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertEqual(self.there(), {'A-1_B-2': ['height.L0.webp', 'sheet.webp', 'texture.L0.webp'], 'C-1_D-2': [],
                                        'F-1_G-2': ['height.L0.webp', 'map.webp', 'sheet.webp']})
        self.assertEqual(self.shade('A-1_B-2/height.L0.webp'), 200)
        self.assertTrue(os.path.exists(os.path.join(self.box, 'views', 'blocks', 'C-1_D-2', 'mine.md')))

    def test_a_process_that_dies_takes_no_other_picture_along(self):
        self.put('views/blocks/index.json', {})
        for how, want in (('dies', 1), ('dies once', 0)):
            r = self.cut({'C-1_D-2': how}, 100, 'A-1', 'D-1', 'G-1', 'J-1', '--workers', '2')
            self.assertEqual(r.returncode, want, r.stderr)
            self.assertEqual([n for n in self.there() if n != 'C-1_D-2'], ['A-1_B-2', 'F-1_G-2', 'I-1_J-2'])
            self.assertEqual('C-1_D-2' in self.there(), not want)
            self.assertFalse([n for n in os.listdir(os.path.join(self.box, 'views', 'blocks')) if n.endswith('.new')])
            if os.path.exists(os.path.join(self.box, 'skill', 'died')):
                os.remove(os.path.join(self.box, 'skill', 'died'))
        self.assertIn('C-1_D-2: all of it: BrokenProcessPool', self.cut({'C-1_D-2': 'dies'}, 9, 'D-1', 'G-1').stdout)

    def crops(self):
        """[(label, box, ximap.KEEP)] of each crop since the last call."""
        got = []
        for log in glob.glob(os.path.join(self.box, 'skill', 'crops-*.log')):
            with open(log) as fh:
                got += [(label, tuple(box), keep) for label, box, keep in map(json.loads, fh)]
            os.remove(log)
        return got

    def test_the_cache_is_filled_ahead(self):
        """With --cache the cached types are cut first, each process keeping its decoded files (ximap.KEEP), once a
        larger picture; the larger pictures then copy them as on a warm cut, and the next cut crops none of them."""
        self.put('views/blocks/index.json', {})
        cache = os.path.join(self.box, 'cache')
        r = self.cut({}, 100, 'A-1', 'D-1', 'G-1', '--workers', '1')
        self.assertEqual(r.returncode, 0, r.stderr)
        self.crops()
        plain = self.there()
        for workers in ('1', '3'):
            with self.subTest(workers=workers):
                shutil.rmtree(cache, ignore_errors=True)
                r = self.cut({}, 100, 'A-1', 'D-1', 'G-1', '--workers', workers, '--cache', cache)
                self.assertEqual(r.returncode, 0, r.stderr)
                got = self.crops()
                kept = sorted((label, box) for label, box, keep in got if label.startswith(('height', 'texture')))
                self.assertEqual(len(kept), 6)                         # 2 types, 3 places
                self.assertEqual(len(set(kept)), 6)
                self.assertEqual({keep for label, _, keep in got if label.startswith(('height', 'texture'))}, {4})
                self.assertEqual({keep for label, _, keep in got if label == 'map'}, {0})
                self.assertEqual(self.there(), plain)
                self.assertFalse([n for n in os.listdir(os.path.join(self.box, 'views', 'blocks')) if n.startswith('.')])
                r = self.cut({}, 100, 'A-1', 'D-1', 'G-1', '--workers', workers, '--cache', cache)
                self.assertEqual([label for label, _, _ in self.crops()], ['map'] * 3)

    def test_the_spots_of_an_alternate(self):
        """Each has a picture of its own box, and `whole` the map and its original; the next review has cells again."""
        from PIL import Image
        self.put('views/blocks/index.json', {})
        self.put('original.svg', '')
        self.put('views/spots.json', {'S1': {'box': [100, 100, 250, 200], 'for': 'place 1, new wall-3'}, 'S2': {
            'box': [300, 300, 400, 400], 'for': 'exit'}, 'whole': {'box': [64, 64, 1984, 1984], 'for': 'the whole map beside its original'}})
        cache = os.path.join(self.box, 'cache')
        r = self.cut({}, 100, 'S1', 'S2', 'whole', '--workers', '2', '--cache', cache)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('3 spots in 3 larger pictures', r.stdout)
        self.assertEqual({box for label, box, _ in self.crops() if label == 'map'}, {(100, 100, 250, 200), (300, 300, 400, 400), (64, 64, 1984, 1984)})
        with Image.open(os.path.join(self.box, 'views', 'blocks', 'S1', 'sheet.webp')) as im:      # 2 by 2 panels of 37 by 25 px
            self.assertEqual(im.size, (2 * 37, 2 * (25 + 24)))
        full = sorted([*self.FULL, 'original.webp'])
        self.assertEqual(self.there(), {'S1': full, 'S2': full, 'whole': ['map.webp', 'original.webp']})
        self.put('out/review-delta.json', {'coverage': {'S1': 'the gate stands', 'whole': ''}})
        self.assertEqual(self.cells('pictures', '--left').splitlines(), [
            'S2 (exit): views/blocks/S2/map.webp, beside it sheet.webp',
            'whole (the whole map beside its original): views/blocks/whole/map.webp, beside it original.webp',
            '2 of 3 spots have no words yet, 2 places'])
        self.put('views/spots.json', {'S1': {'box': [500, 500, 600, 600], 'for': 'place 2'}})      # another run: another S1
        self.assertEqual(self.cut({}, 100, 'S1', '--cache', cache).returncode, 0)
        self.assertEqual({box for _, box, _ in self.crops()}, {(500, 500, 600, 600)})
        os.remove(os.path.join(self.box, 'views', 'spots.json'))
        self.put('round.json', {'loop': 1, 'review': 2})
        self.assertEqual(self.cut({}, 100, 'A-1').returncode, 0)
        self.assertEqual(list(self.there()), ['A-1_B-2'])
        self.assertEqual(self.cut({}, 100, 'S1').returncode, 2)                # no cell, and no spot any more

    def test_a_fill_that_fails_leaves_it_to_the_pictures(self):
        self.put('views/blocks/index.json', {})
        cache = os.path.join(self.box, 'cache')
        r = self.cut({'C-1_D-2': 'texture:L0'}, 100, 'A-1', 'D-1', '--workers', '2', '--cache', cache)
        self.assertEqual(r.returncode, 1, r.stderr)
        self.assertIn('C-1_D-2: texture:L0: FileNotFoundError', r.stdout)
        self.assertEqual(self.there(), {'A-1_B-2': self.FULL, 'C-1_D-2': ['height.L0.webp', 'map.webp', 'sheet.webp']})

    def test_the_map_pictures_keep_their_pixels(self):
        """map and roles are WebP at the least effort, and lossless: the pixels they were cut with."""
        code = """
import cells, numpy as np
from PIL import Image
a = np.random.default_rng(2).integers(0, 255, (96, 128, 3), np.uint8)
for label in ('map', 'roles'):
    cells.save(Image.fromarray(a), label + '.webp', label)
    with Image.open(label + '.webp') as im:
        assert (np.asarray(im.convert('RGB')) == a).all(), label
"""
        r = subprocess.run([sys.executable, '-c', code], capture_output=True, text=True,
                           cwd=os.path.join(self.box, 'skill'))
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_windows(self):
        """Few 2 by 2 windows, each in the grid, that show every cell."""
        rnd = random.Random(5)
        every = [(c, r) for c in range(15) for r in range(15)]
        for want, most in ([(3, 3)], 1), ([(14, 14), (0, 0)], 2), ([(c, r) for c in range(1, 7) for r in range(1, 5)], 6), \
                (every, 64), *((rnd.sample(every, n), n) for n in (5, 20, 60)):
            code = f'import json, cells; print(json.dumps(cells.windows({want})))'
            r = subprocess.run([sys.executable, '-c', code], capture_output=True, text=True,
                               cwd=os.path.join(self.box, 'skill'))
            self.assertEqual(r.returncode, 0, r.stderr)
            got = [tuple(w) for w in json.loads(r.stdout)]
            self.assertLessEqual(len(got), most)
            self.assertEqual(len(set(got)), len(got))
            self.assertTrue(all(0 <= v <= 13 for w in got for v in w), got)
            self.assertLessEqual(set(want), {(c + i, r + j) for c, r in got for i in (0, 1) for j in (0, 1)})

    def test_cells_the_game_map_draws_and_ours_does_not(self):
        """Fixes of 2026-12-20 (9): a long stroke of the game map's ink near the drawing where our map has none counts;
        its text, its grid lines and anything far from the drawing do not."""
        code = """
import json, numpy as np, cells
from PIL import Image, ImageDraw
X = cells.X
game = Image.new('RGB', (2048, 2048), (200, 180, 140))
d = ImageDraw.Draw(game)
d.line([(64 + 2 * 128 + 10, 64 + 4 * 128 + 10), (64 + 2 * 128 + 118, 64 + 4 * 128 + 118)], fill=(90, 70, 40), width=4)  # C-5
d.line([(64 + 11 * 128 + 10, 64 + 11 * 128 + 10), (64 + 11 * 128 + 118, 64 + 11 * 128 + 118)], fill=(90, 70, 40), width=4)  # L-12, far
for i in range(8):                                                       # text in E-3: small marks
    d.rectangle([64 + 4 * 128 + 10 + 12 * i, 64 + 2 * 128 + 40, 64 + 4 * 128 + 18 + 12 * i, 64 + 2 * 128 + 60], fill=(90, 70, 40))
d.line([(64 + 3 * 128, 64), (64 + 3 * 128, 2000)], fill=(90, 70, 40), width=2)        # a grid line
ours = Image.new('RGB', (2048, 2048), (230, 210, 160))
X.View.gamemap = lambda self: (game, '')
X.draw_map = lambda v, _: X.Picture(ours)
print(json.dumps([cells.name(*c) for c in cells.game_only(None, {(3, 5), (2, 2)})]))
"""
        r = subprocess.run([sys.executable, '-c', code], capture_output=True, text=True, cwd=os.path.join(self.box, 'skill'))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(json.loads(r.stdout), ['C-5'])

    def test_bad_cell(self):
        r = self.run_('blocks', 'Z-99')
        self.assertEqual(r.returncode, 2)
        self.assertIn('Z-99 is not a cell', r.stderr)

    def test_bad_ids(self):
        r = subprocess.run([sys.executable, os.path.join(self.box, 'skill', 'cells.py'), '--ids', 'walls'],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)
        self.assertIn('--ids walls: give traced, drawing, decor or all (or none)', r.stderr)
        self.assertNotIn('Traceback', r.stderr)

    def test_help_names_the_commands(self):
        out = self.cells('--help')
        for cmd in ('pictures [--left]', 'blocks CELL', 'findings [--id F012]'):
            self.assertIn(cmd, out)


if __name__ == '__main__':
    unittest.main()
