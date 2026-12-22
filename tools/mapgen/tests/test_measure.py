"""measure.py (tooling plan F.2 #16-21): outline --json and --into, room (stacked rooms get separate outlines), at,
grid, drops, water and fit, each run as the agents run it, in a folder laid out like a sandbox.

The height maps are named fixtures (FIXTURES), built in px from shapes, never from the game's pictures:
- `street`: a street at 0 yalm (u 80..480, v 80..480) and a raised one at 6 yalm east of it (u 480..880), with an
  existing drawing whose wall-1 runs along the step;
- `stacked_245`: rooms 458 (upper, 6.1 yalm) and 461 (lower, -5.9 yalm) of Lower Jeuno, their floors and doors read
  from zones/245/map1 as committed in AT_245 (walkable.geojson and features.geojson, map units times 4): layer L0 shows 458 over
  the street, and walls round 461; layer `lower` shows 461 alone. brief.md holds their Rooms rows;
- `doorways`: room 7 (0 yalm, u 400..600, v 400..560), its floor running on west through the entrance _in (its
  sub-area box outside, before the door) into the street, an inner door _mid in a wall at u 500, and _up, a door of
  the room over it; brief.md's box takes in some of the street;
- `canal`: water (water.webp) in a band across the street, a bridge drawn as floor over it, and a
  room drawn open at its door over its east end."""
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

import numpy as np
import shapely
from shapely.geometry import LineString, box, shape

from tools.mapgen import imgio
from tools.mapgen.tests.test_svgq import Q

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
AGENT = os.path.join(REPO, 'tools', 'mapgen', 'agent')
AT_245 = '90d23cb'
PPY = 3.2                                    # px per yalm
SIZE = 2048
GRID = 1024                                  # the fixtures' height maps: 2 px per pixel, as a level map is


def raster(parts, grid=GRID):
    """Heights in yalm (NaN for nothing) on a grid over the 2048 px map: each (shapely geometry or box tuple,
    height) painted in order, later ones on top."""
    from shapely import contains_xy
    k = SIZE / grid
    v, u = (np.mgrid[0:grid, 0:grid] + 0.5) * k
    h = np.full((grid, grid), np.nan, np.float32)
    for g, z in parts:
        g = box(*g) if isinstance(g, tuple) else g
        x0, y0, x1, y1 = g.bounds
        sel = (u >= x0) & (u <= x1) & (v >= y0) & (v <= y1)
        hit = np.zeros_like(sel)
        hit[sel] = contains_xy(g, u[sel], v[sel])
        h[hit] = z
    return h


def write_layer(folder, name, parts, grid=GRID):
    imgio.write_height(folder, f'heightmap.{name}', raster(parts, grid), {'layer': name, 'px_per_yalm': PPY})


def svg(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{SIZE}" height="{SIZE}" viewBox="0 0 {SIZE} {SIZE}">\n'
            f'{body}\n</svg>\n')


STREET_DRAWING = svg('''<g id="market" data-name="Market">
<rect id="floor-3" class="rm-f-floor_built" x="80" y="80" width="800" height="400"/>
<polyline id="wall-1" class="rm-s-wall_built" points="480,80 480,300"/>
<polyline id="wall-2" class="rm-s-wall_built" points="700,300 650,350 600,300"/>
</g>
<g id="rooms" data-name="Rooms"/>''')


def fixture_street(d):
    write_layer(d, 'L0', [((80, 80, 480, 480), 0.0), ((480, 80, 880, 480), 6.0)])
    return {'drawing.svg': STREET_DRAWING}


def zone_features(name):
    """A 245 GeoJSON's features in px (map units times 4), as commit AT_245 has it: the map changes with every run."""
    r = subprocess.run(['git', 'show', f'{AT_245}:zones/245/map1/{name}'], cwd=REPO, capture_output=True)
    if r.returncode:
        raise unittest.SkipTest(f'zones/245 of commit {AT_245} is not in this clone')
    fc = json.loads(r.stdout)
    return [(f['properties'], shapely.affinity.scale(shape(f['geometry']), 4, 4, origin=(0, 0)))
            for f in fc['features']]


def rooms_245():
    """{sub-area: (floor polygon, [h lo, hi])} of rooms 458 and 461, from the committed walkable.geojson."""
    out = {}
    for p, g in zone_features('walkable.geojson'):
        if p.get('kind') == 'interior' and p.get('sub_area') in (458, 461):
            out[p['sub_area']] = (g, p['h'])
    return out


def fixture_stacked_245(d):
    rooms = rooms_245()
    up, h_up = rooms[458]
    low, h_low = rooms[461]
    wall = 1.2 * PPY
    around = shapely.union_all([up, low]).buffer(12 * PPY).envelope
    write_layer(d, 'L0', [(around, 0.0), (low.buffer(wall, join_style='mitre'), 20.0), (low, h_low[0]),
                          (up.buffer(wall, join_style='mitre'), 20.0), (up, h_up[0])], grid=SIZE)
    write_layer(d, 'lower', [(low.buffer(wall, join_style='mitre'), 3.0), (low, h_low[0])], grid=SIZE)
    feats = [{'type': 'Feature', 'properties': p, 'geometry': shapely.geometry.mapping(g)}
             for p, g in zone_features('features.geojson')
             if p.get('kind') == 'door' or (p.get('kind') == 'sub_area' and p.get('param') in (458, 461))]
    doors = {458: [], 461: []}
    for p, g in zone_features('features.geojson'):
        if p.get('kind') == 'door':
            for sa, (floor, _) in rooms.items():
                if g.distance(floor) <= PPY:
                    doors[sa].append(p['rid'])

    def row(sa, layer):
        g, h = rooms[sa]
        b = g.bounds
        return (f'| {sa} | {g.area / PPY ** 2:.1f} | {h} | ({b[0]:.0f}, {b[1]:.0f}) to ({b[2]:.0f}, {b[3]:.0f}) | '
                f'`{layer}` 100% | - | - | {", ".join(sorted(doors[sa])) or "-"} |')
    brief = '\n'.join(['# Brief', '', '## Rooms', '', 'The floor of each sub-area.', '',
                       '| room | floor (yalm²) | height (yalm) | box (px) | trims | stacked | markers | doors |',
                       '|---|---|---|---|---|---|---|---|', row(458, 'L0'), row(461, 'lower'), '', '## Notes', '',
                       '| 999 | not | a | room | row |'])
    return {'features.geojson': json.dumps({'type': 'FeatureCollection', 'units': 'px', 'features': feats}),
            'brief.md': brief, 'drawing.svg': svg('<g id="room-458" data-name="Rooms 458 and 461"/>'),
            '_doors': doors}


def fixture_doorways(d):
    street, hall, back = (300, 300, 390, 660), (400, 400, 498, 560), (502, 400, 600, 560)
    write_layer(d, 'L0', [(street, 0.0), (hall, 0.0), (back, 0.0), ((388, 476, 402, 484), 0.0),
                          ((496, 476, 504, 484), 0.0)], grid=SIZE)

    def feat(kind, g, **kw):
        return {'type': 'Feature', 'properties': {'kind': kind, **kw}, 'geometry': shapely.geometry.mapping(box(*g))}
    size = [2.5, 3.0, 0.2]
    feats = [feat('door', (394.7, 476, 395.3, 484), rid='_in', world=[0, 0, 1.5], size=size),
             feat('door', (499.7, 476, 500.3, 484), rid='_mid', world=[0, 0, 1.5], size=size),
             feat('door', (549.7, 476, 550.3, 484), rid='_up', world=[0, 0, 9.5], size=size),
             feat('sub_area', (370, 466, 390, 494), rid='m1', param=7, world=[0, 0, 2.0], size=[6, 4, 6])]
    brief = '\n'.join(['## Rooms', '', '| sub-area | floor (yalm²) | height (yalm) | box (px) | layer | doors |',
                       '|---|---|---|---|---|---|', '| 7 | 3000 | [0, 1] | (360, 400) to (600, 560) | L0 | _in, _mid, _up |'])
    return {'features.geojson': json.dumps({'type': 'FeatureCollection', 'units': 'px', 'features': feats}),
            'brief.md': brief}


def fixture_canal(d):
    write_layer(d, 'L0', [((80, 80, 880, 480), 0.0), ((80, 240, 880, 320), -3.0)])
    water = np.zeros((SIZE, SIZE, 4), np.uint8)
    water[240:320, 80:880] = (40, 80, 120, 255)
    imgio.write_image(d, 'water', water, {'px_per_yalm': PPY})
    decor = svg('<g id="canal" data-name="Canal"/>')
    drawing = svg('''<g id="market" data-name="Market">
<rect id="floor-1" class="rm-f-floor_built" x="80" y="80" width="800" height="160"/>
<rect id="floor-2" class="rm-f-floor_built" x="80" y="320" width="800" height="160"/>
<rect id="floor-3" class="rm-f-floor_built" x="400" y="230" width="40" height="100"/>
<path id="floor-4" data-layer="interiors" class="rm-s-detail" d="M800,270 L800,230 L900,230 L900,330 L800,330 L800,290"/>
<path id="wall-9" class="rm-s-wall_built" d="M300,100 L370,100 L400,130"/>
</g>''')
    return {'drawing.svg': drawing, 'decor.svg': decor}


def fixture_terraces(d):
    steps = [((100, 100, 200, 300), 20.0), ((200, 100, 300, 300), 3.0), ((300, 100, 700, 300), 0.0),
             ((700, 600, 720, 900), 0.0), ((720, 600, 900, 900), -30.0)]
    write_layer(d, 'L0', steps)
    write_layer(d, 'L1', steps[:2])
    walk = [{'type': 'Feature', 'properties': {'kind': 'walkable'}, 'geometry': shapely.geometry.mapping(box(*g))}
            for g in ((202, 102, 298, 298), (302, 102, 698, 298))]
    return {'walkable.geojson': json.dumps({'type': 'FeatureCollection', 'units': 'px', 'features': walk}),
            'walls.svg': svg('<g id="walls-L0"><path id="wall-t1a11e" class="rm-s-wall" data-layer="walls" data-trace="L0" '
                             'data-h="20" d="M200,100 L200,300"/></g>'),
            'drawing.svg': svg('<g id="g"/>')}


def fixture_island(d):
    write_layer(d, 'L0', [((0, 0, 1000, 1000), -3.0), (shapely.Point(400, 400).buffer(100), 5.0),
                          ((490, 398, 600, 402), 5.0)])
    return {'drawing.svg': svg('<g id="g"/>')}


def fixture_corner_room(d):
    write_layer(d, 'L0', [((400, 400, 600, 560), 0.0), ((800, 400, 1200, 560), 0.0)], grid=SIZE)
    return {'features.geojson': json.dumps({'type': 'FeatureCollection', 'units': 'px', 'features': []}),
            'brief.md': '\n'.join([
                '## Rooms', '', '| sub-area | floor (yalm²) | height (yalm) | box (px) | layer | doors |',
                '|---|---|---|---|---|---|', '| 7 | 3000 | [0, 1] | (420, 420) to (600, 560) | L0 | - |',
                '| 8 | 3000 | [0, 1] | (800, 400) to (1000, 560) | L0 | - |', '', '## Floor nobody walks', '',
                '| piece | level | room | yalm² | box (px) | reason |', '|---|---|---|---|---|---|',
                '| floor.0.a | 0 | 7 | 12 | (400, 400) to (440, 440) | closed off |',
                '| floor.0.b | 0 |  | 12 | (0, 0) to (40, 40) | closed off |'])}


FIXTURES = {'terraces': fixture_terraces, 'island': fixture_island, 'corner_room': fixture_corner_room, 'street': fixture_street, 'stacked_245': fixture_stacked_245, 'doorways': fixture_doorways,
            'canal': fixture_canal}


class Folder(unittest.TestCase):
    """A folder laid out like a drawing role's sandbox: measure.py, ximap.py and svgq.py, frame.json in px, a
    fixture's height maps and files, and out/ with writable copies of the SVGs."""
    FIXTURE = 'street'

    def setUp(self):
        self.dir = tempfile.mkdtemp(prefix='measure-')
        for name in ('measure.py', 'ximap.py', 'svgq.py', 'svgtraced.py'):
            shutil.copy(os.path.join(AGENT, name), self.dir)
        with open(os.path.join(self.dir, 'frame.json'), 'w') as fh:
            json.dump({'map': '900', 'px_per_yalm': PPY, 'size': SIZE, 'units': 'px',
                       'params': {'climb': 1.0, 'agent_height': 2.0, 'theme_kind': 'town'}}, fh)
        os.makedirs(os.path.join(self.dir, 'out'))
        self.extra = {}
        for name, text in FIXTURES[self.FIXTURE](self.dir).items():
            if name.startswith('_'):
                self.extra[name] = text
                continue
            with open(os.path.join(self.dir, name), 'w', encoding='utf-8') as fh:
                fh.write(text)
            if name.endswith('.svg'):
                shutil.copy(os.path.join(self.dir, name), os.path.join(self.dir, 'out', name))

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def measure(self, *args, code=0):
        r = subprocess.run([sys.executable, os.path.join(self.dir, 'measure.py'), *map(str, args)], cwd=self.dir,
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, code, r.stdout + r.stderr)
        self.assertFalse(os.path.exists(os.path.join(self.dir, '__pycache__')))
        self.err = r.stderr
        return r.stdout

    def json(self, *args):
        return json.loads(self.measure(*args, '--json'))

    def out_svg(self, name='drawing.svg'):
        with open(os.path.join(self.dir, 'out', name), encoding='utf-8') as fh:
            return fh.read()


def d_lines(d):
    """Path data (M and L only) as its subpaths' LineStrings, closed ones closed."""
    out = []
    for part in re.findall(r'M[^M]+', d):
        pts = [tuple(map(float, p.split(','))) for p in re.findall(r'-?\d+(?:\.\d+)?,-?\d+(?:\.\d+)?', part)]
        if part.strip().endswith('Z'):
            pts.append(pts[0])
        out.append(LineString(pts))
    return out


class OutlineTests(Folder):
    def test_json(self):
        """--json (accepted and ignored before) prints the floors with their rings, runs and d."""
        data = self.json('outline', 0, 0, 1024, 1024)
        self.assertEqual(len(data['floors']), 2)
        low = min(data['floors'], key=lambda f: f['h_median'])
        self.assertEqual(low['box'], [80, 80, 480, 480])
        self.assertAlmostEqual(low['area_yalm2'], 400 * 400 / PPY ** 2, delta=10)
        self.assertEqual(low['h_min'], 0.0)
        runs = low['rings'][0]['runs']
        self.assertTrue(any(r['from'][0] == r['to'][0] == 480.0 and r['len_yalm'] == 125.0 for r in runs))
        for r in runs:
            self.assertEqual(set(r), {'from', 'to', 'len_yalm', 'bearing', 'residual', 'box_edge'})
        self.assertRegex(low['d'], r'^M\d+,\d+ L\d+,\d+ ')
        part = self.json('outline', 200, 200, 400, 400)
        self.assertTrue(any(r['box_edge'] for r in part['floors'][0]['rings'][0]['runs']))
        self.assertEqual(len(self.json('outline', 0, 0, 1024, 1024, '--at', 600, 200)['floors']), 1)

    def test_a_floor_in_another_ones_window(self):
        """Each floor is traced in its own window of the box: one that lies in another's window stays out of it, and
        the same floor comes out of a small box round it."""
        write_layer(self.dir, 'L0', [((80, 80, 880, 480), 0.0), ((200, 160, 500, 400), 9.0), ((300, 240, 400, 300), 3.0)])
        floors = self.json('outline', 40, 0, 1024, 1024)['floors']
        self.assertEqual([f['box'] for f in floors], [[80, 80, 880, 480], [200, 160, 500, 400], [300, 240, 400, 300]])
        for f, area, h, rings in zip(floors, (800 * 400 - 300 * 240, 300 * 240 - 6000, 6000), (0.0, 9.0, 3.0), (2, 2, 1)):
            self.assertAlmostEqual(f['area_yalm2'], area / PPY ** 2, delta=10)
            self.assertEqual((f['h_min'], f['h_max'], len(f['rings'])), (h, h, rings))
        alone = self.json('outline', 280, 220, 420, 320, '--at', 350, 270)['floors']
        self.assertEqual([(f['box'], f['d']) for f in alone], [(floors[2]['box'], floors[2]['d'])])

    def test_into(self):
        """--into writes the floor as a piece in the area group, with the next free floor id."""
        out = self.measure('outline', 0, 0, 1024, 1024, '--at', 600, 200, '--into', 'out/drawing.svg', '--area',
                           'market', '--data-layer', 'floor-L1')
        self.assertIn('wrote floor-4 into market in out/drawing.svg', out)
        text = self.out_svg()
        self.assertRegex(text, r'<path id="floor-4" data-layer="floor-L1" class="rm-f-floor_built" fill-rule="evenodd" '
                               r'd="M\d+,\d+ L')
        with open(os.path.join(self.dir, 'drawing.svg')) as fh:
            self.assertNotIn('floor-4', fh.read())                         # the placed file stays as it was
        self.measure('outline', 0, 0, 1024, 1024, '--at', 600, 200, '--into', 'out/drawing.svg', '--area', 'market',
                     '--id', 'floor-3', code=2)                            # taken
        self.assertIn('floor-3 is taken', self.err)
        self.measure('outline', 0, 0, 1024, 1024, '--into', 'drawing.svg', '--area', 'market', code=2)
        self.assertIn('not in an out/ folder', self.err)
        self.measure('outline', 0, 0, 1024, 1024, '--into', 'out/drawing.svg', code=2)
        self.assertIn('--into needs --area', self.err)


class NotFloorTests(Folder):
    """A cart (1.5 yalm) on the street, marked as not floor in the layer's sidecar (notfloor.py), and an unmarked one."""
    CART, CRATE = (200, 200, 260, 240), (300, 200, 360, 240)

    def layer(self, marked):
        write_layer(self.dir, 'L0', [((80, 80, 480, 480), 0.0), (self.CART, 1.5), (self.CRATE, 1.5)])
        p = os.path.join(self.dir, 'heightmap.L0.json')
        with open(p, encoding='utf-8') as fh:
            side = json.load(fh)
        if marked:
            side['notfloor'] = [{'why': 'a cart', 'h': [1.4, 1.5],
                                 'px': [[list(c) for c in box(*self.CART).buffer(1, join_style='mitre').exterior.coords]]}]
        with open(p, 'w', encoding='utf-8') as fh:
            json.dump(side, fh)

    def test_outline_drops_and_at(self):
        self.layer(False)
        plain = self.json('outline', 0, 0, 1024, 1024)
        self.assertEqual((len(plain['floors']), plain['not_floor']), (3, []))
        self.assertEqual(len(self.json('drops', 0, 0, 1024, 1024)['drops']), 2)
        self.layer(True)
        data = self.json('outline', 0, 0, 1024, 1024)
        self.assertEqual(data['not_floor'], ['a cart'])
        self.assertEqual(sorted(f['box'] for f in data['floors']), [[80, 80, 480, 480], list(self.CRATE)])
        self.assertIn('left out, not floor: a cart', self.measure('outline', 0, 0, 1024, 1024))
        self.assertEqual(len(self.json('drops', 0, 0, 1024, 1024)['drops']), 1)
        pts = self.json('at', 230, 220, 330, 220)['points']
        self.assertEqual((pts[0].get('not_floor'), pts[1].get('not_floor')), ({'L0': 'a cart'}, None))


class HeightTests(Folder):
    def test_at(self):
        data = self.json('at', 200, 200, 600, 200, 1500, 1500)
        self.assertEqual(data['layers'], ['L0'])
        self.assertEqual([p['L0'] for p in data['points']], [0.0, 6.0, None])
        self.assertIn('none', self.measure('at', 1500, 1500, '--trim', 'all'))
        self.measure('at', 1, 2, 3, code=2)

    def test_grid(self):
        out = self.measure('grid', 400, 100, 560, 140, '--step', 40)
        self.assertIn('trim L0, heights in yalm every 40 px', out)
        self.assertRegex(out, r'\n\s+100\s+0\.0\s+0\.0\s+6\.0\s+6\.0\s+6\.0\n')
        data = self.json('grid', 0, 0, 1000, 1000, '--step', 2)
        self.assertLessEqual(len(data['u']), 48)                          # the step grew to fit
        self.assertGreater(data['step'], 2)
        self.assertIsNone(data['layers']['L0'][0][0])


class DropTests(Folder):
    def test_drops(self):
        """The 6-yalm step at u 480 is a drop; with the drawing, only its part with no wall near (v 300..480) is left."""
        data = self.json('drops', 0, 0, 1024, 1024)
        self.assertEqual(len(data['drops']), 1)
        x = data['drops'][0]
        self.assertAlmostEqual(x['from'][0], 480, delta=2)
        self.assertAlmostEqual(x['len_yalm'], 400 / PPY, delta=2)
        self.assertEqual((x['top'], x['bottom'], x['drop']), (6.0, 0.0, 6.0))
        left = self.json('drops', 0, 0, 1024, 1024, '--drawing')
        self.assertEqual(left['drawing'], 'out/drawing.svg')
        self.assertEqual(len(left['drops']), 1)
        b = left['drops'][0]['box']
        self.assertAlmostEqual(b[1], 300 + 2 * PPY, delta=3)
        self.assertAlmostEqual(b[3], 480, delta=2)
        self.assertEqual(self.json('drops', 0, 0, 1024, 1024, '--min', 200)['drops'], [])


class DropOrderTests(Folder):
    """2026-12-21: every one of eleven maps missed drops, for the list came by length. Terraces at 20, 3 and 0 yalm,
    u 100..200, 200..300 and on to 900; people walk on the two low ones; the step at u 200 is short, that at u 700 (over a
    pit nobody walks) long."""
    FIXTURE = 'terraces'

    def test_beside_walked_floor_first_then_the_tallest(self):
        data = self.json('drops', 0, 0, 1024, 1024, '--drawing', '--trim', 'all')
        rows = data['drops']
        self.assertEqual([(round(r['drop']), r['beside_floor']) for r in rows], [(17, True), (3, True), (30, False)])
        self.assertEqual(data['beside_floor'], 2)
        self.assertEqual([r.get('traced') or '' for r in rows], ['wall-t1a11e', '', ''])
        self.assertEqual({r['layer'] for r in rows}, {'L0'})                 # L1 shows the first step again
        text = self.measure('drops', 0, 0, 1024, 1024, '--drawing', '--trim', 'all')
        first = text.splitlines()[0]
        self.assertIn('3 drops', first)
        self.assertIn('beside walked floor 2', first)
        self.assertIn('traced here, not drawn: wall-t1a11e', text)

    def test_tall_and_top(self):
        tall = self.json('drops', 0, 0, 1024, 1024, '--tall', 10)['drops']
        self.assertEqual([round(r['drop']) for r in tall], [17, 30])
        text = self.measure('drops', 0, 0, 1024, 1024, '--top', 1)
        self.assertIn('17.1 yalm down', text)
        self.assertNotIn(' 2.9 yalm down (', text)

    def test_a_line_just_off_comes_after(self):
        """A line 3 yalm off a 17-yalm drop is likely its other edge: named, after the drops with no line at all."""
        with open(os.path.join(self.dir, 'out', 'drawing.svg'), 'w') as fh:
            fh.write(svg('<g id="g"><path id="wall-1" data-layer="walls" class="rm-s-wall" '
                         'd="M210,90 L210,310"/></g>'))
        rows = self.json('drops', 0, 0, 1024, 1024, '--drawing')['drops']
        self.assertEqual([round(r['drop']) for r in rows], [3, 17, 30])
        self.assertAlmostEqual(rows[1]['line_yalm'], 10 / PPY, delta=0.4)


class ContourTests(Folder):
    """The foot of a round island of 5 yalm in a sea at -3, with a spit 1 yalm wide."""
    FIXTURE = 'island'

    def test_shape_and_line(self):
        data = self.json('contour', 100, 100, 700, 700, '--level', 0)
        self.assertEqual(len(data['pieces']), 1)
        p = data['pieces'][0]
        ring = shapely.Polygon(d_lines(p['d'])[0])
        want = shapely.Point(400, 400).buffer(100)
        self.assertGreater(ring.intersection(want).area / ring.union(want).area, 0.97)       # the spit is smoothed off
        spit = self.json('contour', 100, 100, 700, 700, '--level', 0, '--smooth', 0)['pieces'][0]
        self.assertGreater(spit['box'][2], 590)

    def test_open_at_the_box_below_and_into(self):
        half = self.json('contour', 400, 100, 700, 700, '--level', 0)['pieces'][0]
        line = d_lines(half['line'])
        self.assertEqual(len(line), 1)
        self.assertFalse(line[0].is_closed)                                   # the part on the box is no shore
        self.assertAlmostEqual(line[0].length, math.pi * 100, delta=8)
        sea = self.json('contour', 100, 100, 700, 700, '--level', 0, '--below')['pieces']
        self.assertEqual([p['holes'] for p in sea], [1])
        self.measure('contour', 100, 100, 700, 700, '--level', 0, '--into', 'out/drawing.svg', '--area', 'g')
        self.assertRegex(self.out_svg(), r'<path id="wall-1" data-layer="walls" class="rm-s-wall"')


class RoomBoxTests(Folder):
    """239's F002: brief.md's room box holds the reached floor only; the rest is in "Floor nobody walks"."""
    FIXTURE = 'corner_room'

    def test_unwalked_rows_widen_the_box(self):
        data = self.json('room', 7)
        self.assertEqual(data['outline_box'], [400, 400, 600, 560])
        self.assertNotIn('on_search_box', data)
        text = self.measure('room', 8)
        self.assertIn('the outline lies on the search box, so the floor runs on there: 50 yalm on the right', text)


class WideTests(unittest.TestCase):
    def test_one_transform_as_the_erosions(self):
        """drops' wide parts in one distance transform (235's map-wide drops took 207 s, 1.5 s now): the same parts
        as eroding each part on its own r times."""
        import importlib.util
        from scipy import ndimage
        spec = importlib.util.spec_from_file_location('measure_wide', os.path.join(AGENT, 'measure.py'))
        M = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(M)
        rng = np.random.default_rng(1)
        for _ in range(100):
            lab = ndimage.median_filter(rng.integers(-1, 4, rng.integers(3, 40, 2)), size=int(rng.integers(1, 6)))
            r = int(rng.integers(1, 6))
            want = np.zeros(lab.shape, bool)
            for i in np.unique(lab[lab >= 0]):
                if ndimage.binary_erosion(lab == i, iterations=r).any():
                    want |= lab == i
            self.assertTrue((M.wide_parts(lab, r) == want).all())
        self.assertFalse(M.wide_parts(np.full((4, 4), -1), 1).any())


class FitTests(Folder):
    def test_fit(self):
        pts = ' '.join(f'{500 + 100 * math.cos(t):.2f},{300 + 100 * math.sin(t):.2f}' for t in np.linspace(0, 2, 7))
        arc = self.json('fit', 'arc', '--points', pts)
        self.assertEqual(arc['centre'], [500.0, 300.0])
        self.assertAlmostEqual(arc['r'], 100, delta=0.1)
        self.assertLess(arc['residual_max_px'], 0.05)
        self.assertEqual(arc['start'], [600.0, 300.0])
        self.assertRegex(arc['d'], r'^M600\.0,300\.0 A100\.0,100\.0 0 0 1 ')   # 115°, clockwise on the map
        circ = self.json('fit', 'circle', '--points', pts)
        self.assertEqual(circ['svg'], '<circle cx="500.0" cy="300.0" r="100.0"/>')
        ids = self.json('fit', 'arc', '--ids', 'wall-2')
        self.assertEqual((ids['points'], ids['centre'], ids['r']), (3, [650.0, 300.0], 50.0))
        self.assertEqual(ids['d'], 'M700.0,300.0 A50.0,50.0 0 0 1 600.0,300.0')
        self.measure('fit', 'arc', '--ids', 'wall-1', code=2)               # two points: no circle
        self.measure('fit', 'arc', '--ids', 'wall-404', code=2)
        self.assertIn('no element wall-404', self.err)


class RoomTests(Folder):
    """Stacked rooms get separate outlines, even where they cross (Akaden, 2026-12-19)."""
    FIXTURE = 'stacked_245'

    def test_stacked_pair_gives_two_outlines(self):
        rooms = rooms_245()
        up = self.json('room', 458)
        low = self.json('room', 461)
        self.assertEqual((up['layer'], low['layer']), ('L0', 'lower'))
        for data, sa in ((up, 458), (low, 461)):
            floor = rooms[sa][0]
            self.assertAlmostEqual(data['area_yalm2'], floor.area / PPY ** 2, delta=0.15 * floor.area / PPY ** 2)
            self.assertEqual(len(data['rings']), 1, sa)
            drawn = shapely.Polygon(d_lines(data['d'])[0].coords)
            self.assertGreater(drawn.intersection(floor).area, 0.85 * floor.area, sa)
        self.assertEqual(up['stacked'], [{'sub_area': 461, 'h': rooms[461][1], 'is': 'below'}])
        self.assertEqual(low['stacked'][0]['is'], 'above')
        self.assertTrue(d_lines(up['d'])[0].crosses(d_lines(low['d'])[0]))   # two outlines that cross
        self.assertGreater(low['under_upper'].get('L0', 0), 0.2)            # 461 lies under 458
        self.assertEqual(up['under_upper'], {})

    def test_open_doors_and_into(self):
        doors = self.extra['_doors']
        out = self.measure('room', 458, '--open-doors', '--into', 'out/drawing.svg', '--area', 'room-458')
        self.assertIn('doors (brief.md): ' + doors[458][0], out)
        self.assertIn('wrote floor-1 into room-458', out)
        self.measure('room', 461, '--open-doors', '--into', 'out/drawing.svg', '--area', 'room-458')
        text = self.out_svg()
        els = re.findall(r'<path id="(floor-\d+)" data-layer="interiors" class="rm-s-detail" data-sub-area="(\d+)" '
                         r'd="([^"]+)"', text)
        self.assertEqual([(i, sa) for i, sa, _ in els], [('floor-1', '458'), ('floor-2', '461')])
        data = self.json('room', 458, '--open-doors')
        self.assertEqual(data['open_at'], [r['door'] for r in data['doors'] if r['meets_outline']])
        self.assertTrue(data['open_at'])
        self.assertNotIn('Z', data['d'])                                   # open at its doors
        with open(os.path.join(self.dir, 'features.geojson'), encoding='utf-8') as fh:
            feats = {f['properties']['rid']: shape(f['geometry']) for f in json.load(fh)['features']
                     if f['properties'].get('kind') == 'door'}
        gap = shapely.union_all([feats[r] for r in data['open_at']])
        for ln in d_lines(data['d']):
            self.assertGreater(ln.distance(gap), 0)                        # the outline leaves each door open
        closed = self.json('room', 458)
        self.assertTrue(closed['d'].endswith('Z'))

    def test_brief_rows_and_overrides(self):
        """A room brief.md lacks needs --box and --h; the Rooms table's other sections are not rooms."""
        self.measure('room', 999, code=2)
        self.assertIn('give --box', self.err)
        b = rooms_245()[458][0].bounds
        data = self.json('room', 999, '--box', *b, '--h', 6.1, 6.1)
        self.assertGreater(data['area_yalm2'], 100)
        self.assertEqual(data['layer'], 'L0')
        none = self.json('room', 461, '--trim', 'L0', '--h', 30, 31)
        self.assertEqual(none['area_yalm2'], 0)


class DoorwayTests(Folder):
    FIXTURE = 'doorways'

    def test_floor_is_cut_at_the_doors(self):
        """The floor runs on through both doorways: the street stays out, the back room in, each door open."""
        data = self.json('room', 7, '--open-doors')
        self.assertEqual(data['open_at'], ['_in', '_mid'])
        self.assertGreaterEqual(data['outline_box'][0], 394)               # nothing of the street
        self.assertEqual(data['outline_box'][2], 600)
        self.assertAlmostEqual(data['area_yalm2'], 2 * 98 * 160 / PPY ** 2, delta=10)
        doors = {r['door']: r for r in data['doors']}
        self.assertEqual([doors[d]['entrance'] for d in ('_in', '_mid', '_up')], [True, False, False])
        self.assertTrue(doors['_up']['other_storey'])                      # a door of the room over it
        self.assertFalse(doors['_up']['meets_outline'])
        lines = d_lines(data['d'])
        for u in (395, 500):
            self.assertFalse(any(ln.intersects(LineString([(u, 477), (u, 483)]).buffer(1)) for ln in lines), u)
        self.assertIn('_up is on another storey', self.measure('room', 7))

    def test_closed(self):
        """Without --open-doors the outline is one closed ring, through the inner door."""
        data = self.json('room', 7)
        self.assertEqual(len(data['rings']), 1)
        self.assertGreaterEqual(data['outline_box'][0], 394)
        self.assertNotIn('runs_on_at', data)


    def rewrite(self, features=(), **brief):
        """Change the fixture: more features, and text replaced in brief.md."""
        path = os.path.join(self.dir, 'features.geojson')
        with open(path, encoding='utf-8') as fh:
            doc = json.load(fh)
        for kind, g, props in features:
            doc['features'].append({'type': 'Feature', 'properties': {'kind': kind, **props},
                                    'geometry': shapely.geometry.mapping(box(*g))})
        with open(path, 'w', encoding='utf-8') as fh:
            json.dump(doc, fh)
        path = os.path.join(self.dir, 'brief.md')
        with open(path, encoding='utf-8') as fh:
            text = fh.read()
        for old, new in brief.values():
            self.assertIn(old, text)
            text = text.replace(old, new)
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(text)

    def test_layer_is_chosen_before_the_cut(self):
        """Layer `upper` shows a little more of the room once the street is cut off L0, but less before: L0 stays."""
        write_layer(self.dir, 'upper', [((400, 400, 600, 560), 0.0), ((391, 476, 402, 484), 0.0)], grid=SIZE)
        data = self.json('room', 7)
        self.assertEqual(data['layer'], 'L0')
        self.assertGreater(data['layers_shown']['L0'], data['layers_shown']['upper'])
        self.assertLess(data['area_yalm2'], data['layers_shown']['upper'])
        self.assertEqual(self.json('room', 7, '--trim', 'upper')['layer'], 'upper')

    def test_no_sliver_in_a_doorway(self):
        """A bit of threshold left inside the cut, parted from the room, is no outline of its own."""
        write_layer(self.dir, 'L0', [((300, 300, 390, 660), 0.0), ((388, 476, 397, 484), 0.0),
                                     ((400, 400, 498, 560), 0.0), ((502, 400, 600, 560), 0.0)], grid=SIZE)
        self.rewrite([('sub_area', (480, 460, 520, 500), {'rid': 'm3', 'param': 7, 'world': [0, 0, 20.0],
                                                          'size': [4, 4, 6]})])   # in the room, for no door
        for args in ((), ('--open-doors',)):
            data = self.json('room', 7, *args)
            self.assertEqual(len(data['rings']), 2, args)                  # the hall and the back room
            self.assertEqual(data['outline_box'], [400, 400, 600, 560])

    def test_floor_that_runs_on_round_the_door(self):
        """No wall within reach of the door: the two sides cannot be parted, and the report says so."""
        write_layer(self.dir, 'L0', [((300, 300, 600, 660), 0.0)], grid=SIZE)
        data = self.json('room', 7)
        self.assertEqual(data['runs_on_at'], ['_in'])
        self.assertLess(data['outline_box'][0], 390)                       # the street came along
        self.assertIn('the floor runs on round _in', self.measure('room', 7))

    def test_one_entrance_behind_another(self):
        """A balcony's door set back over the street door: the cut is at the outer one, and the floor between stays."""
        size = [2.5, 3.0, 0.2]
        self.rewrite([('door', (402.7, 476, 403.3, 484), {'rid': '_balcony', 'world': [0, 0, 6.5], 'size': size}),
                      ('sub_area', (380, 466, 394, 494), {'rid': 'm2', 'param': 7, 'world': [0, 0, 7.0],
                                                          'size': [4, 4, 6]})],
                     height=('[0, 1]', '[0, 6]'), doors=('_in, _mid', '_in, _balcony, _mid'))
        data = self.json('room', 7, '--open-doors')
        self.assertEqual([r['door'] for r in data['doors'] if r['entrance']], ['_in', '_balcony'])
        self.assertIn(data['outline_box'][0], (395, 396, 397))             # up to _in: not the street, not only _balcony
        self.assertEqual(set(data['open_at']), {'_in', '_balcony', '_mid'})


class WaterTests(Folder):
    FIXTURE = 'canal'

    def test_water(self):
        data = self.json('water', 0, 0, 1024, 1024)
        self.assertEqual(len(data['polygons']), 1)
        self.assertEqual(data['polygons'][0]['box'], [80, 240, 880, 320])
        self.assertIsNone(data['minus_floor'])
        cut = self.json('water', 0, 0, 1024, 1024, '--minus-floor')
        self.assertEqual(cut['minus_floor'], 'out/drawing.svg')
        self.assertEqual([p['box'] for p in cut['polygons']],              # the bridge splits it; the room, drawn open
                         [[440, 240, 800, 320], [80, 240, 400, 320]])      # at its door, counts whole
        self.assertTrue(all(re.fullmatch(r'[MLZ\d, ]+', p['d']) for p in cut['polygons']))   # whole px
        # a room open at two doors: its two pieces are joined end to end, so the strip between the doors is floor too
        room = ('M590,230 L500,230 L500,330 L590,330 M610,330 L700,330 L700,230 L610,230')
        path = os.path.join(self.dir, 'out', 'drawing.svg')
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(svg(f'<g id="r"><path id="floor-1" data-layer="interiors" class="rm-s-detail" d="{room}"/></g>'))
        two = self.json('water', 0, 0, 1024, 1024, '--minus-floor')
        self.assertEqual([p['box'] for p in two['polygons']], [[80, 240, 500, 320], [700, 240, 880, 320]])
        shutil.copy(os.path.join(self.dir, 'drawing.svg'), path)
        out = self.measure('water', 0, 0, 1024, 1024, '--minus-floor', '--into', 'out/decor.svg', '--area', 'canal')
        self.assertIn('wrote water-1 into canal in out/decor.svg', out)
        self.assertIn('<path id="water-1" data-layer="water" class="rm-f-water_city" fill-rule="evenodd" d="M',
                      self.out_svg('decor.svg'))
        self.measure('water', 0, 0, 60, 60, '--into', 'out/decor.svg', '--area', 'canal', code=2)
        for theme in ('dungeon', 'field'):                                 # only a city has the lighter wash (style guide)
            with open(os.path.join(self.dir, 'frame.json'), encoding='utf-8') as fh:
                frame = json.load(fh)
            frame['params']['theme_kind'] = theme
            with open(os.path.join(self.dir, 'frame.json'), 'w', encoding='utf-8') as fh:
                json.dump(frame, fh)
            self.measure('water', 0, 0, 1024, 1024, '--into', 'out/decor.svg', '--area', 'canal', '--id', f'w-{theme}')
            self.assertIn(f'<path id="w-{theme}" data-layer="water" class="rm-f-water" ', self.out_svg('decor.svg'))
        os.remove(os.path.join(self.dir, 'water.json'))
        self.measure('water', 0, 0, 1024, 1024, code=2)
        self.assertIn('no water.webp here', self.err)


class OutlinePolygonTests(unittest.TestCase):
    """svgq.outline_polygon, which measure's drawn_floor and svglabels' floor_all share."""

    def floor(self, d):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, 'drawing.svg')
            with open(path, 'w', encoding='utf-8') as fh:
                fh.write(svg(f'<g id="r"><path id="floor-1" data-layer="interiors" class="rm-s-detail" d="{d}"/></g>'))
            return Q._labels_mod().floor_all(Q.Doc(path))

    def test_pieces_join_end_to_end(self):
        whole = box(500, 230, 700, 330)
        for d in ('M590,230 L500,230 L500,330 L590,330 M610,330 L700,330 L700,230 L610,230',      # two doors
                  'M590,230 L500,230 L500,330 L590,330 M610,230 L700,230 L700,330 L610,330',      # one piece reversed
                  'M610,230 L700,230 L700,330 L500,330 L500,230 L590,230',                        # one door
                  'M500,230 L700,230 L700,330 L500,330 Z'):                                       # none
            self.assertAlmostEqual(self.floor(d).symmetric_difference(whole).area, 0, msg=d)
        two = self.floor('M0,0 L50,0 L50,50 L0,50 Z M590,230 L500,230 L500,330 L700,330 L700,230 L610,230')
        self.assertAlmostEqual(two.area, whole.area + 2500)                # a closed ring beside an open one


if __name__ == '__main__':
    unittest.main()
