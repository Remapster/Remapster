"""The review helpers (plan T6): agent/svgreach.py behind `svgq reach`, `svgq doors` and `svgq diff --cells`, and the
reviewer's skill/cells.py picking and logging cells (next, open, status). reach runs on the committed Port Jeuno
drawing of review 2 (7c85e49), whose wall-37 shut the Qufim exit that review 1 missed, and on the fixed drawing
(ce4eddd); the rest on made-up drawings."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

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

    def test_text(self):
        code, out = run_q('reach', '-f', os.path.join(self.shut, 'drawing.svg'), '--no-walkable')
        self.assertEqual(code, 0)
        self.assertIn('exit z6u4 to zone 126: NOT reachable', out)
        self.assertIn('1 not reachable', out)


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

    def test_grid_names(self):
        self.assertEqual(R.cell_at(705, 737), 'F-6/a2')
        self.assertEqual(R.cell_at(10, 10), '-')
        self.assertEqual(R.cell_at(64 + 14 * 128 + 127, 64 + 14 * 128 + 127), 'O-15/d4')


class TestCells(unittest.TestCase):
    """skill/cells.py picks the next cell, logs it in views/cells/coverage.log by review, and says what is not
    opened yet: drawn cells, cells changed since previous/, and cells under open findings."""

    def setUp(self):
        self.box = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.box)
        os.makedirs(os.path.join(self.box, 'skill'))
        shutil.copy(CELLS, os.path.join(self.box, 'skill', 'cells.py'))
        for name in ('ximap.py', 'svgq.py', 'svgreach.py'):
            shutil.copy(os.path.join(AGENT, name), self.box)
        for c in ('A-1', 'B-1', 'C-2'):
            os.makedirs(os.path.join(self.box, 'views', 'cells', c))
            open(os.path.join(self.box, 'views', 'cells', c, 'map.webp'), 'w').close()
        self.round(1)
        self.told(1, ['A-1', 'C-2'])
        with open(os.path.join(self.box, 'findings.json'), 'w') as fh:
            json.dump({'findings': [{'id': 'F001', 'box': [200, 70, 230, 90], 'status': 'open'},
                                    {'id': 'F002', 'cell': 'C-2/b3'},
                                    {'id': 'F003', 'cell': 'D-4', 'status': 'fixed'}]}, fh)

    def round(self, k):
        with open(os.path.join(self.box, 'round.json'), 'w') as fh:
            json.dump({'loop': 1, 'review': k}, fh)

    def told(self, k, cells):
        """What agent-in leaves for the review: the changed cells."""
        with open(os.path.join(self.box, 'views', 'cells', 'changed.json'), 'w') as fh:
            json.dump({'review': f'1.{k}', 'cells': cells}, fh)

    def cells(self, *args):
        r = subprocess.run([sys.executable, os.path.join(self.box, 'skill', 'cells.py'), *args], capture_output=True,
                           text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout

    def status(self):
        return json.loads(self.cells('status', '--json'))

    def test_next_open_status(self):
        out = self.cells('next')
        self.assertTrue(out.startswith('A-1 (drawn; 1 of 3 opened in review 1.1, 2 left)'), out)
        self.assertIn(os.path.join('views', 'cells', 'A-1', 'map.webp'), out)
        self.assertTrue(self.cells('next').startswith('B-1 '))
        self.assertIn('logged as opened in review 1.1: C-2', self.cells('open', 'c-2/a1'))
        self.assertIn('no drawn cell left', self.cells('next'))
        st = self.status()
        self.assertEqual((st['review'], st['drawn'], st['opened']), ('1.1', ['A-1', 'B-1', 'C-2'], ['A-1', 'B-1', 'C-2']))
        self.assertEqual(st['drawn_not_opened'], [])
        self.assertEqual(st['changed'], ['A-1', 'C-2'])
        self.assertEqual(st['changed_not_opened'], [])
        self.assertEqual(st['findings'], ['B-1', 'C-2'])                    # F003 is fixed
        with open(os.path.join(self.box, 'views', 'cells', 'coverage.log')) as fh:
            lines = [ln.split('\t') for ln in fh.read().splitlines()]
        self.assertEqual([(k, c, how) for _, k, c, how in lines],
                         [('1.1', 'A-1', 'drawn'), ('1.1', 'B-1', 'drawn'), ('1.1', 'C-2', 'by hand')])
        # the next review starts a new count; the log keeps the old one
        self.round(2)
        self.told(2, ['A-1', 'C-2'])
        st = self.status()
        self.assertEqual((st['review'], st['opened'], st['changed_not_opened']), ('1.2', [], ['A-1', 'C-2']))
        out = self.cells('next', '--changed')
        self.assertTrue(out.startswith('A-1 (changed; 1 of 2'), out)
        self.assertIn('C-2 (changed; 2 of 2', self.cells('next', '--changed'))
        self.assertTrue(self.cells('next', '--findings').startswith('B-1 (finding; 2 of 2'))
        self.assertIn('no finding cell left', self.cells('next', '--findings'))          # C-2 is open already
        self.assertEqual(self.status()['findings_not_opened'], [])

    def test_changed_all(self):
        """The first review: every drawn cell, as START.md says."""
        self.told(1, 'all')
        self.assertEqual(self.status()['changed'], ['A-1', 'B-1', 'C-2'])

    def test_changed_not_told(self):
        """A list of another review is not this one's: the changed cells are unknown, said as such."""
        self.told(2, ['A-1'])
        st = self.status()
        self.assertIsNone(st['changed'])
        self.assertIsNone(st['changed_not_opened'])
        self.assertIn('START.md', st['changed_unknown'])
        out = self.cells('status')
        self.assertIn('unknown changed since the last review', out)
        self.assertIn('changed, not opened: unknown (', out)
        self.assertTrue(self.cells('next', '--changed').startswith('changed: unknown ('))
        self.assertTrue(self.cells('next').startswith('A-1 (drawn'))         # the rest works as before

    def test_bad_ids(self):
        r = subprocess.run([sys.executable, os.path.join(self.box, 'skill', 'cells.py'), '--ids', 'walls'],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)
        self.assertIn('--ids walls: give traced, drawing, decor or all (or none)', r.stderr)
        self.assertNotIn('Traceback', r.stderr)

    def test_help_names_the_commands(self):
        out = self.cells('--help')
        for cmd in ('next [--changed | --findings]', 'open CELL', 'status', 'findings [--id F012]'):
            self.assertIn(cmd, out)

    def test_cut_writes_the_index(self):
        """`next` counts the cells of the last full cut (index.json) before the folders."""
        with open(os.path.join(self.box, 'views', 'cells', 'index.json'), 'w') as fh:
            json.dump({'drawn': ['B-1', 'A-1']}, fh)
        self.assertEqual(self.status()['drawn'], ['A-1', 'B-1'])


if __name__ == '__main__':
    unittest.main()
