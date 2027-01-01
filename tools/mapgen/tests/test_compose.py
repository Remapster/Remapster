"""Build step 5: compose on a synthetic map from hand-made drawing.svg files (SPEC 10, 11), the label helpers, and
G10 (hand work survives a regeneration)."""
import base64
import glob
import io
import json
import math
import os
import pickle
import re
import shutil
import subprocess
import tempfile
import unittest
from unittest import mock

import numpy as np
import shapely
from lxml import etree
from PIL import Image
from scipy import ndimage
from shapely.geometry import LineString, Polygon, box

from tools.mapgen import addon, cli, compose, edge, draw as D, glow as G, imgio, osys, svgread as SR, vectors
from tools.mapgen.bundle import Bundle, feature, zone_dir
from tools.mapgen.frame import ZONES_DIR
from tools.mapgen.tests import soup

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
HAVE_RSVG = shutil.which('rsvg-convert') is not None
KEY = '900'               # a map key no real map uses
SIZE = 1024               # height grid: 2 px per map unit; the soup frame has 1 map unit per yalm
with open(os.path.join(REPO, 'assets', 'style', 'tokens.json')) as _fh:
    TOKENS = json.load(_fh)

HEAD = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">'
FLOOR = '<path id="floor.street" class="rm-f-floor_built" d="M20,20 L220,20 L220,120 L20,120 Z"/>'
RING = '<path id="wall.out" class="rm-m-wall_built" d="M20,20 L220,20 L220,120 L20,120 Z"/>'

# A town street in two terraces split by a built wall at x = 120, a level-1 walkway over the west terrace with the
# street edge under it hidden; a door, a tree and a building as drawings had before SPEC 18 gave them to the decorator;
# the decorator's water and flight of steps, and a door the map no longer draws (2026-12-19).
TERRACES = HEAD + f'''
<g id="floor-L0">{FLOOR}</g>
<g id="floor-L1"><path id="floor.walkway" class="rm-f-floor_built" d="M60,40 L80,40 L80,100 L60,100 Z"/></g>
<g id="context"><path class="rm-f-floor_built" d="M220,60 L260,60 L260,80 L220,80 Z"/></g>
<g id="interiors"/>
<g id="buildings"><path id="house" class="rm-m-building rm-f-building" d="M190,90 L210,90 L210,110 L190,110 Z"/></g>
<g id="walls">{RING}<path id="wall.mid" class="rm-m-wall_built" d="M120,20 L120,120"/>
  <path id="wall.walkway" class="rm-m-wall_built" d="M60,40 L80,40 M60,100 L80,100"/></g>
<g id="walls-hidden"><path id="hidden.1" class="rm-m-wall_built" d="M70,40 L70,100"/></g>
<g id="doors"><use id="door.1" href="#rm-door" x="196" y="116" width="8" height="8"/></g>
<g id="decorations"><use href="#rm-tree" x="30" y="100" width="6" height="6"/></g>
</svg>
'''


def decor(stairs, water='', doors=''):
    """A decor.svg (SPEC 18, 19, 20, 23) holding only these flights, this water and these doors."""
    return (HEAD + f'<g id="water">{water}</g><g id="landmarks"/><g id="decorations"/><g id="stairs">{stairs}</g>'
                   f'<g id="doors">{doors}</g></svg>')


POND = ('<path id="pond" class="rm-f-water_city" d="M150,30 L170,30 L170,40 L150,40 Z"/>'
        '<path id="pond.edge" class="rm-m-water_edge" d="M150,30 L170,30 L170,40 L150,40 Z"/>')
GATE_FLIGHT = decor('<g id="flight.gate"><desc>a short flight by the gate</desc>'
                    '<path id="tread.1" class="rm-m-step" d="M100,30 L100,36"/></g>', POND,
                    '<use id="door.2" href="#rm-door" x="17" y="68.75" width="6" height="2.5"/>')
# The same street with the terraces joined by the decorator's flight (x 110 to 118) and no wall between them.
STAIR_JOIN = HEAD + f'''
<g id="floor-L0">{FLOOR}</g>
<g id="walls">{RING}</g>
</svg>
'''
JOIN_FLIGHT = decor('<g id="flight.join"><path class="rm-m-step" d="M112,20 L112,120 M116,20 L116,120"/></g>')

# A field: the north half 6 yalm above the south half, the edge between drawn as a natural wall.
FIELD = HEAD + '''
<g id="floor-L0"><path class="rm-f-floor_field" d="M20,20 L220,20 L220,120 L20,120 Z"/></g>
<g id="walls"><path id="cliff" class="rm-m-wall" d="M20,70 L220,70"/></g>
</svg>
'''

PLAIN = HEAD + f'''
<g id="floor-L0">{FLOOR}</g>
<g id="walls">{RING}</g>
</svg>
'''


def grid_xy():
    c = (np.arange(SIZE) + 0.5) * 512 / SIZE
    return np.meshgrid(c, c)


def street(fn):
    """Heights fn(x, y) on the street rectangle, NaN off it."""
    x, y = grid_xy()
    h = fn(x, y).astype(np.float32)
    h[~((x >= 20) & (x <= 220) & (y >= 20) & (y <= 120))] = np.nan
    return h


def walkway():
    x, y = grid_xy()
    return np.where((x >= 60) & (x <= 80) & (y >= 40) & (y <= 100), 10.0, np.nan).astype(np.float32)


def link(src, dst):
    """A symlink to src, or a copy where the platform refuses one (Windows without developer mode)."""
    try:
        os.symlink(src, dst, target_is_directory=os.path.isdir(src))
    except OSError:
        (shutil.copytree if os.path.isdir(src) else shutil.copyfile)(src, dst)


class TempRepo:
    """A repo root in a temp dir: docs, assets, tools, the addon's metadata/zones and zones/world.json linked from the real repo."""
    def __enter__(self):
        self.root = tempfile.mkdtemp()
        for part in ('docs', 'assets', 'tools'):
            link(os.path.join(REPO, part), os.path.join(self.root, part))
        os.makedirs(os.path.join(self.root, os.path.dirname(ZONES_DIR)))
        link(os.path.join(REPO, ZONES_DIR), os.path.join(self.root, ZONES_DIR))
        os.makedirs(os.path.join(self.root, 'zones'))
        link(os.path.join(REPO, 'zones', 'world.json'), os.path.join(self.root, 'zones', 'world.json'))
        return self

    def code(self):
        """.claude/ (the skills that agent-in copies) linked from the real repo."""
        link(os.path.join(REPO, '.claude'), os.path.join(self.root, '.claude'))

    def __exit__(self, *exc):
        osys.rmtree(self.root)                # on Windows a process that was just ended has its files a moment longer

    def bundle(self, drawing, heights, decor=None, theme='town', labels=None, folder=None):
        b = Bundle(KEY, repo=self.root)
        fr = soup.frame(theme_kind=theme)
        fr['grid'] = SIZE
        b.write_json(fr, 'frame.json')
        for k, h in heights.items():
            imgio.write_height(b.zone, f'heightmap.L{k}', h, {'level': k})
        folder = folder or b.zone
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, 'drawing.svg'), 'w') as fh:
            fh.write(drawing)
        if decor is not None:
            with open(os.path.join(folder, 'decor.svg'), 'w') as fh:
                fh.write(decor)
        if labels is not None:
            with open(os.path.join(folder, 'labels.json'), 'w') as fh:
                json.dump({'labels': labels}, fh)
        return b

    def in_zones(self, name):
        folder = zone_dir(KEY, self.root)
        os.makedirs(folder, exist_ok=True)
        return os.path.join(folder, name)

    def settings(self, **parts):
        with open(self.in_zones('settings.json'), 'w') as fh:
            json.dump(parts, fh)

    def ornaments(self, doc):
        with open(self.in_zones('ornaments.json'), 'w') as fh:
            json.dump(doc, fh)


def parse(path):
    from lxml import etree
    return etree.parse(path, etree.XMLParser(huge_tree=True)).getroot()


def by_id(root, i):
    return compose.by_id(root, i)


def parent_id(root, i):
    return by_id(root, i).getparent().get('id')


def image_of(el):
    href = el.get('href')
    return np.asarray(Image.open(io.BytesIO(base64.b64decode(href.split(',', 1)[1]))).convert('RGBA'))


def grey_at(el, u, v):
    """The grey an <image> of the document holds at a map point; 255 outside it (the masks are white there)."""
    a, (x, y, w, h) = image_of(el)[..., 0], (float(el.get(k)) for k in ('x', 'y', 'width', 'height'))
    r, c = int((v - y) / h * a.shape[0]), int((u - x) / w * a.shape[1])
    return int(a[r, c]) if x <= u < x + w and y <= v < y + h else 255


def tone_fills(root):
    return [p.get('fill') for p in by_id(root, 'tone')]


def lum(png, u, v):
    img = np.asarray(Image.open(png).convert('RGB'), float)
    k = img.shape[0] / 512
    return float(img[int(v * k), int(u * k)].mean())


@unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
class ComposeTests(unittest.TestCase):
    """On the synthetic street's few yalms, so with no minimum scale (`min_range`; test_tone.py has that)."""

    def setUp(self):
        self.repo = TempRepo().__enter__()
        tokens = {**TOKENS, 'shading': {**TOKENS['shading'], 'height': {**TOKENS['shading']['height'], 'min_range': 0}}}
        patch = mock.patch.object(compose, 'load_tokens', lambda repo='.': tokens)
        patch.start()
        self.addCleanup(patch.stop)

    def tearDown(self):
        self.repo.__exit__()

    def terraces(self, **kw):
        h = street(lambda x, y: np.where(x < 120, 0.0, 6.0))
        return self.repo.bundle(TERRACES, {0: h, 1: walkway()}, decor=GATE_FLIGHT, **kw)

    def test_contract_and_groups(self):
        from tools.mapgen import check
        b = self.terraces()
        svg = compose.build(b, self.repo.root)
        self.assertEqual(svg, os.path.join(b.zone, 'map.svg'))
        self.assertTrue(os.path.exists(os.path.join(b.zone, 'map.png')))
        self.assertEqual(check.svg_layers_ok(svg, [0, 1], self.repo.root), [])
        root = parse(svg)
        for el, group in (('floor.street', 'terrain.gen.walkable-L0'), ('floor.walkway', 'terrain.gen.walkable-L1'),
                          ('pond', 'water.gen.fill'), ('pond.edge', 'water.gen.edge'), ('house', 'buildings.gen.blocks'),
                          ('wall.out', 'walls.gen.L0'), ('wall.mid', 'walls.gen.L0'), ('wall.walkway', 'walls.gen.L1'),
                          ('hidden.1', 'walls.gen.hidden'), ('context.0', 'context.fills'),
                          ('decorations.0', 'decorations.gen.stencils.standing'), ('grid.lines', 'grid.gen'), ('grid.letters', 'grid.gen')):
            self.assertEqual(parent_id(root, el), group, el)
        self.assertEqual({e.get('stroke-opacity') for e in by_id(root, 'walls.gen.hidden')}, {compose.HIDDEN_OPACITY})
        self.assertEqual(by_id(root, 'context.fills').get('opacity'), str(TOKENS['fills']['context']['opacity']))
        for el in ('door.1', 'door.2'):                                          # no door symbols; their group stays, empty
            self.assertIsNone(by_id(root, el), el)
        self.assertEqual(len(by_id(root, 'buildings.gen.doors')), 0)
        self.assertEqual(parent_id(root, 'flight.gate'), 'steps.gen.stairs')
        self.assertEqual(by_id(root, 'tread.1').get('class'), 'rm-m-stair')       # an older decor's step, thin and faint
        info = b.read_json('compose', 'compose.json')
        self.assertEqual(info['decor_skipped'], ['drawing.svg doors', 'doors'])
        self.assertNotIn('ramps', info['tone'])
        layers = [el.get('id') for el in root if compose.is_layer(el)]
        self.assertEqual(layers.index('shading'), layers.index('terrain') + 1)        # tone over the floor fill

    def missing_with_level_1(self, floor1):
        """The ids check misses in a composed map whose drawing has level 0 only and whose data has floor1 on level 1."""
        from tools.mapgen import check
        b = self.repo.bundle(PLAIN, {0: street(lambda x, y: np.zeros_like(x))})
        b.write_features([feature('walkable.0.a', 'walkable', box(20, 20, 220, 120), level=0, piece=0),
                          feature('walkable.1.a', 'walkable', floor1, level=1, piece=0)],
                         'geometry', 'walkable.geojson')
        b.write_features([], 'geometry', 'features.geojson')
        return check.svg_missing(b, compose.build(b, self.repo.root), self.repo.root)

    def test_level_too_small_to_draw_needs_no_layers(self):
        self.assertEqual(self.missing_with_level_1(box(60, 40, 61.4, 40.6)), [])     # 0.6 yalm deep: no core

    def test_level_with_floor_needs_its_layers(self):
        self.assertEqual(self.missing_with_level_1(box(60, 40, 80, 100)), ['terrain.gen.walkable-L1', 'walls.gen.L1'])

    def test_contract_ids_are_a_report_row(self):
        """Plan A.2: the contract ids map.svg lacks are reported in compose.json, and compose still succeeds."""
        self.missing_with_level_1(box(60, 40, 80, 100))
        info = Bundle(KEY, repo=self.repo.root).read_json('compose', 'compose.json')
        self.assertEqual(info['contract_missing'], ['terrain.gen.walkable-L1', 'walls.gen.L1'])
        self.missing_with_level_1(box(60, 40, 61.4, 40.6))
        self.assertEqual(Bundle(KEY, repo=self.repo.root).read_json('compose', 'compose.json')['contract_missing'], [])

    def test_terraces_split_by_a_wall(self):
        """The higher terrace is lighter and the tone edge lies on the drawn wall."""
        b = self.terraces()
        compose.build(b, self.repo.root)
        png = os.path.join(b.zone, 'map.png')
        west, east = lum(png, 100, 106), lum(png, 160, 106)
        self.assertGreater(east, west + 10)
        self.assertLess(lum(png, 117.5, 106), west - 5)                  # the shadow at the foot (H-06), on the low side only
        self.assertAlmostEqual(lum(png, 122.5, 106), east, delta=2)
        info = b.read_json('compose', 'compose.json')
        self.assertEqual(info['tone']['isoband_regions'], 0)
        self.assertEqual(info['tone']['regions'], 3)                     # two terraces and the walkway

    def test_door_symbols_and_treads_inside_drawn_groups_are_skipped(self):
        """A door symbol or a tread put in `decorations` or `landmarks` is skipped like a `doors` or `stairs` group,
        and named in decor_skipped; the rest of the group is drawn."""
        decor = (HEAD + '<g id="water"/><g id="landmarks"><g id="gate.arch"><path id="arch" class="rm-f-building" '
                 'd="M30,30 L40,30 L40,40 Z"/><path id="arch.step" class="rm-m-step" d="M30,45 L40,45"/></g></g>'
                 '<g id="decorations"><use id="door.x" href="#rm-door" x="50" y="50" width="6" height="2.5"/>'
                 '<use id="tree.x" href="#rm-tree" x="80" y="80" width="6" height="6"/></g></svg>')
        b = self.repo.bundle(PLAIN, {0: street(lambda x, y: np.zeros_like(x))}, decor=decor)
        root = parse(compose.build(b, self.repo.root))
        info = b.read_json('compose', 'compose.json')
        self.assertEqual(sorted(info['decor_skipped']), ['decorations: door.x', 'landmarks: arch.step'])
        for gone in ('door.x', 'arch.step'):
            self.assertIsNone(by_id(root, gone), gone)
        for kept in ('tree.x', 'arch'):
            self.assertIsNotNone(by_id(root, kept), kept)

    def test_stairs_in_a_drawing_are_skipped(self):
        """agent-out takes a drawing with stairs and reports them (2026-12-20), so compose skips a `stairs` group, a
        tread and the stairs stencil in drawing.svg and names each, where it refused the drawing before."""
        drawing = PLAIN.replace('<g id="walls">', '<g id="walls"><path id="wall.step" class="rm-m-step" '
                                'd="M30,45 L40,45"/>').replace('</svg>', '<g id="stairs"><path id="flight" '
                                'class="rm-m-step" d="M60,45 L70,45"/></g><g id="decorations"><use id="up" '
                                'href="#rm-stairs" x="80" y="80" width="6" height="6"/></g></svg>')
        b = self.repo.bundle(drawing, {0: street(lambda x, y: np.zeros_like(x))})
        root = parse(compose.build(b, self.repo.root))
        info = b.read_json('compose', 'compose.json')
        self.assertEqual(sorted(info['decor_skipped']), ['drawing.svg decorations: up', 'drawing.svg stairs',
                                                         'drawing.svg walls: wall.step'])
        for gone in ('wall.step', 'flight', 'up'):
            self.assertIsNone(by_id(root, gone), gone)

    def test_the_lines_round_what_nobody_can_reach_are_half_as_strong(self):
        """`data-unreached` (style guide F-03): lines at half their opacity, the floor as it is, a natural wall too."""
        drawing = PLAIN.replace('<g id="walls">', '<g id="walls"><path id="yard" class="rm-m-wall_built" data-unreached="1" '
                                'd="M30,45 L40,45"/><path id="rock" class="rm-m-wall" data-unreached="1" d="M60,45 L90,45"/>')
        decor = (HEAD + '<g id="landmarks"><g id="isle" data-unreached="1"><path id="isle.hut" class="rm-f-building rm-m-building" '
                 'd="M30,30 L40,30 L40,40 Z"/><path id="isle.line" class="rm-m-trail" d="M30,50 L40,50"/></g></g></svg>')
        b = self.repo.bundle(drawing, {0: street(lambda x, y: np.zeros_like(x))}, decor=decor)
        root = parse(compose.build(b, self.repo.root))
        self.assertEqual(b.read_json('compose', 'compose.json')['unreached'], 3)
        halves = [e for e in root.iter() if e.get('data-unreached') and e.get('id') in ('yard', 'rock')]
        self.assertEqual(len(halves), 2)
        self.assertIs(halves[0].getparent(), halves[1].getparent())        # one group carries it, so that ends that meet add up to no
        self.assertEqual(halves[0].getparent().get('opacity'), '0.5')       # dark knot (257)
        self.assertEqual({s.get('opacity') for e in halves for s in e.iter()}, {None})
        self.assertEqual(by_id(root, 'isle.hut').get('style'), 'stroke-opacity:0.5')
        self.assertIsNone(by_id(root, 'isle.hut').get('opacity'))
        self.assertEqual(by_id(root, 'isle.line').get('opacity'), '0.5')
        self.assertIsNone(by_id(root, 'wall.out').get('opacity'))

    def test_a_natural_wall_covers_the_edge_of_its_floor(self):
        """Style guide W-01: the wobbling line lies over the edge of the floor all along, so nothing straight shows
        beside it."""
        line = LineString([(20, 20), (90, 26), (160, 18), (220, 40)])
        for seed in 'abcdefgh':
            band = shapely.union_all([shapely.make_valid(shapely.Polygon(p)) for p, _ in SR.path_rings(
                D.wobble_d(list(line.coords), TOKENS, seed))])
            self.assertLess(line.difference(band.buffer(0.02)).length, 0.3, seed)      # a hair at its ends

    def test_natural_walls_are_2_25_to_3_px_wide_and_round(self):
        """Style guide W-01: at every point, whatever the shape, but not at tapered ends; no sharp corner; near the line."""
        zigzag = [(20 + 3 * i, 20 + 3 * (i % 2)) for i in range(20)]
        lines = {'zigzag': zigzag, 'bend': [(20, 20), (60, 20), (60, 50), (61, 50.2), (61, 90), (30, 60)], 'spur': [(20, 20), (40, 20), (39.8, 20), (60, 24)],
                 'rock': [(50, 50), (56, 51), (57, 56), (51, 57), (50, 50)]}
        seen = []
        for name, line in lines.items():
            for seed in 'abcdef':
                closed = name == 'rock'
                mid, half = D.wobble_line(line, TOKENS, seed, closed=closed)
                wide, mid = half * 8, mid * 4
                self.assertTrue(wide.min() >= 2.25 - 1e-9 and wide.max() <= 3 + 1e-9, (name, seed, wide.min(), wide.max()))
                seen += [wide.min(), wide.max()]
                turn = np.diff(np.unwrap(np.arctan2(*np.diff(mid, axis=0).T[::-1])))
                self.assertLess(np.abs(turn).max(), 1.2, (name, seed))        # drawn: up to a full turn back
                far = [LineString(line).distance(shapely.Point(p / 4)) * 4 for p in mid]
                self.assertLess(max(far), 1.7, (name, seed))
        self.assertTrue(min(seen) < 2.3 and max(seen) > 2.95, seen)              # and all of that range is used

    def test_the_shift_is_calm(self):
        """Spalose, fifth round: half as far and half as often as it was, 1.2 px over 24 px, inland and at coasts alike."""
        line = [(0, 0), (400, 0)]
        for seed in 'abcd':
            y = D.wobble_line(line, TOKENS, seed)[0][:, 1] * 4
            self.assertLess(np.abs(y).max(), 1.3, seed)
            self.assertLess((np.diff(np.sign(y)) != 0).sum(), 2 * 1600 / 30, seed)        # crossings of the line as drawn

    def test_the_letters_of_the_grid_name_the_cells_of_the_game(self):
        """(H-8) is column H, row 8: each letter stands in the middle of its cell's column, each number in its row's, on all
        four sides, between the bar outside the grid and the edge of the map; every other place that names cells says the same."""
        from lxml import etree

        from tools.mapgen import criteria, gone, progress, title
        texts = [e for e in etree.fromstring(f'<svg xmlns="{compose.SVG[1:-1]}">{D.grid_letters(TOKENS)}</svg>').iter() if e.get('x')]
        self.assertEqual(len(texts), 60)
        half = TOKENS['labels']['grid']['size_px'] / 4 * D.CAPITAL / 2
        self.assertAlmostEqual(2 * half, 6, delta=0.15)                      # map units, as high as on the maps of the game
        sides = {}
        for e in texts:
            side, said = e.get('id').split('.')[1:]
            self.assertEqual(e.text, said)
            sides.setdefault(side, {})[said] = float(e.get('x')), float(e.get('y')) - half     # the middle of the letter
        for a, b, along in (('top', 'bottom', 0), ('left', 'right', 1)):
            self.assertEqual([p[along] for p in sides[a].values()], [p[along] for p in sides[b].values()])
        letters, numbers = 6.375, 7                   # a little nearer to the ruler than to the edge of the map
        self.assertEqual([{round(p[1], 2) for p in sides[s].values()} for s in ('top', 'bottom')], [{6.38}, {505.63}])
        self.assertEqual([{p[0] for p in sides[s].values()} for s in ('left', 'right')], [{numbers}, {512 - numbers}])
        self.assertLess(letters + half, 16 - D.BAR)
        turned = {e.get('id'): e.get('transform') for e in texts}          # the letters are wider, about their own middle; the numbers are not
        self.assertEqual({i.split('.')[1] for i, t in turned.items() if t}, {'top', 'bottom'})
        for e in texts:
            if e.get('transform'):
                a, _, _, d, dx, dy = (float(v) for v in e.get('transform')[7:-1].split())
                self.assertEqual((a, d, dy), (TOKENS['labels']['grid']['wide'], 1, 0))
                self.assertAlmostEqual(a * float(e.get('x')) + dx, float(e.get('x')), 3)
        self.assertLess(16, title.FIELD[0] / 4)
        for letter, (x, _) in sides['top'].items():
            for number, (_, y) in sides['left'].items():
                cell = f'{letter}-{number}'
                self.assertEqual(criteria.grid_ref(x, y), cell)
                self.assertEqual(gone.cell_of(4 * x, 4 * y).split('/')[0], cell)
                self.assertEqual(progress._cell(4 * x, 4 * y), cell)
        self.assertEqual((sides['top']['H'][0], round(sides['left']['8'][1], 1)), (256, 256))      # as in the addon's Cell

    def test_the_ruler_is_dark_along_the_first_half_of_each_cell(self):
        """On all four sides, right outside the grid's outer line, with nothing in the corners."""
        from lxml import etree
        root = etree.fromstring(f'<svg xmlns="{compose.SVG[1:-1]}">{D.grid_letters(TOKENS)}</svg>')
        boxes = {tuple(v) for v in ((min(x), min(y), max(x), max(y)) for x, y in
                                    (zip(*ring) for ring, _ in compose.SR.element_rings(by_id(root, 'grid.ruler'))))}
        starts = [16 + 32 * i for i in range(15)]
        self.assertEqual(boxes, {b for s in starts for b in ((s, 12, s + 16, 16), (s, 496, s + 16, 500), (12, s, 16, s + 16), (496, s, 500, s + 16))})
        rings = [frozenset(map(tuple, ring)) for ring, _ in compose.SR.element_rings(by_id(root, 'grid.ruler.lines'))]
        square = lambda a, b: frozenset({(a, a), (b, a), (b, b), (a, b)})
        ends = [16 + 32 * i for i in range(16)]           # between the cells a line goes on from the grid to the edge of the map
        ticks = [frozenset(p) for v in ends for a in (0, 496) for p in (((v, a), (v, a + 16)), ((a, v), (a + 16, v)))]
        self.assertEqual(sorted(map(sorted, rings)), sorted(map(sorted, [square(12, 500), square(16, 496), *ticks])))

    def test_the_margin_is_dark_and_the_grid_on_the_map_stays_pale(self):
        """On the paper the colours that were measured on the hand-drawn sheet; the grid's own lines as Spalose wanted them."""
        paper = [int(TOKENS['palette']['paper']['value'][i:i + 2], 16) / 255 for i in (1, 3, 5)]
        for name, want in (('margin', (0x4e, 0x19, 0x04)), ('ruler', (0xa7, 0x85, 0x50)), ('ruler_line', (0xa3, 0x6e, 0x4d))):
            got = [int(TOKENS['palette'][name]['value'][i:i + 2], 16) * p for i, p in zip((1, 3, 5), paper)]
            self.assertLess(max(abs(a - b) for a, b in zip(got, want)), 3, name)
        self.assertEqual((TOKENS['labels']['grid']['colour'], TOKENS['strokes']['ruler']['colour'], TOKENS['strokes']['grid']['colour']),
                         ('margin', 'ruler_line', 'grid_shade'))

    def test_the_grid_lies_on_top_and_multiplies(self):
        root = parse(compose.build(self.repo.bundle(PLAIN, {0: street(lambda x, y: np.zeros_like(x))}), self.repo.root))
        tops = [g.get('id') for g in root if g.tag == f'{compose.SVG}g']
        self.assertEqual(tops[-3:], ['grid', 'texture', 'edge'])      # over it only the paper sheet and the burnt edge (SPEC 47, 48)
        self.assertEqual(tops[:-1], [la['id'] for la in TOKENS['layers']])
        css = ''.join(root.itertext('{*}style'))
        self.assertIn('#grid{mix-blend-mode:multiply}', css)

    def test_treads_get_one_between_them_once(self):
        """F-08, fifth round: a flight drawn at 8 px gets a line halfway; one at 5 px, and a flight composed again, none."""
        tread = lambda x, y0=40, y1=60: f'<path class="rm-m-stair" d="M{x},{y0} L{x},{y1}"/>'
        wide, close = ''.join(tread(40 + 2 * i) for i in range(6)), ''.join(tread(80 + 1.25 * i) for i in range(6))
        far = tread(120) + tread(126) + tread(140, 70, 90) + tread(142, 95, 115)            # too far, or not beside one another
        landing = ''.join(tread(x) for x in (160, 161.25, 162.5, 165.5, 166.75, 168))                    # 193/2, 233/0: 12 px between two flights
        rock = ''.join(tread(x) for x in (180, 182.5, 188, 194))                                          # 176/4: steps far apart, one nearer
        for text, n in ((wide, 5), (close, 0), (far, 0), (landing, 0), (rock, 0), (wide + close + far, 5)):
            b = self.repo.bundle(PLAIN, {0: street(lambda x, y: np.zeros_like(x))}, decor=decor(text))
            root = parse(compose.build(b, self.repo.root))
            self.assertEqual(b.read_json('compose', 'compose.json')['treads_added'], n)
            xs = sorted(ln.coords[0][0] for e in by_id(root, 'steps.gen.stairs').iter() if e.get('class') == 'rm-m-stair'
                        for ln in SR.lines_of(SR.element_rings(e)))
            self.assertEqual(len(xs), text.count('<path') + n)
            if text == wide:
                self.assertEqual(xs, [40 + i for i in range(11)])

    def test_a_round_wall_has_no_corners(self):
        """9/2, 196/14, 237/0: an open arc of a wall or a building stays round: no piece of it turns by more than 6 degrees, and not 11."""
        arc = lambda cls, x: f'<path id="{cls}" class="rm-m-{cls}" d="M{x - 14.5},70 A14.5,14.5 0 0 1 {x + 14.5},70"/>'
        plain = PLAIN.replace(RING, RING + arc('wall_built', 80)).replace('<g id="walls">', '<g id="interiors">' + arc('room', 160) + '</g><g id="walls">')
        root = parse(compose.build(self.repo.bundle(plain, {0: street(lambda x, y: np.zeros_like(x))}), self.repo.root))
        for i in ('wall_built', 'room'):
            el = by_id(root, i)
            pts = max((ln for e in el.iter() for ln in SR.lines_of(SR.element_rings(e, compose.CURVE))), key=lambda ln: ln.length).coords
            d = np.diff(np.asarray(pts), axis=0)
            turn = np.degrees(np.abs(np.diff(np.unwrap(np.arctan2(d[:, 1], d[:, 0])))))
            self.assertTrue(len(turn) > 30 and turn.max() < 6, (i, len(turn), turn.max()))

    def test_only_the_outline_of_the_land_becomes_a_wall(self):
        """236: decoration round land with the open outside beyond it is a natural wall; what parts two pieces of land,
        a closed shape and a line that stands alone stay."""
        lines = ('<path id="rim" class="rm-m-decoration" d="M220,30 L300,20 L330,70 L300,125 L220,110"/>'
                 '<path id="between" class="rm-m-decoration" d="M220,70 L330,70"/><path id="lone" class="rm-m-decoration" d="M400,200 L400,300"/>'
                 '<path id="shape" class="rm-m-decoration" d="M60,200 L90,200 L90,230 L60,230 Z"/><path id="mark" class="rm-m-decoration" d="M60,60 L100,60"/>')
        dec = decor('').replace('<g id="decorations"/>', f'<g id="decorations">{lines}</g>')
        b = self.repo.bundle(PLAIN, {0: street(lambda x, y: np.zeros_like(x))}, decor=dec)
        root = parse(compose.build(b, self.repo.root))
        self.assertEqual({i: by_id(root, i).get('class') for i in ('rim', 'between', 'lone', 'shape', 'mark')},
                         {'rim': 'rm-f-ink', **dict.fromkeys(('between', 'lone', 'shape', 'mark'), 'rm-m-decoration')})
        self.assertEqual(b.read_json('compose', 'compose.json')['land_edges'], 1)

    def test_rooms_and_buildings_are_ink_and_2_5_px(self):
        for name in ('room', 'room_below', 'building'):
            self.assertEqual((TOKENS['strokes'][name]['width_px'], TOKENS['strokes'][name]['colour']), (2.5, 'ink'), name)
        self.assertEqual(TOKENS['strokes']['detail']['colour'], 'ink_deco')
        room = PLAIN.replace('<g id="walls">', '<g id="interiors"><path id="old" class="rm-m-detail" d="M60,40 L60,30 L90,30 L90,40"/>'
                             '<path id="new" class="rm-m-room" d="M160,40 L160,30 L190,30 L190,40"/></g><g id="walls">')
        root = parse(compose.build(self.repo.bundle(room, {0: street(lambda x, y: np.zeros_like(x))}), self.repo.root))
        self.assertEqual([by_id(root, i).get('class') for i in ('old', 'new')], ['rm-m-room', 'rm-m-room'])

    def test_a_road_lies_under_the_tone_in_the_open(self):
        decor = HEAD + ('<g id="decorations"><path id="road" class="rm-f-floor_built" d="M30,60 L200,60 L200,66 L30,66 Z"/>'
                        '</g></svg>')
        for theme, group, cls in (('field', 'terrain.gen.roads', 'rm-f-road'), ('town', 'terrain.gen.roads', 'rm-f-road'),
                                  ('town', 'decorations.gen.decor', 'rm-f-floor_built')):      # the class until 2026-12-23
            decor = decor.replace('rm-f-floor_built', cls).replace('rm-f-road', cls)
            b = self.repo.bundle(PLAIN, {0: street(lambda x, y: np.zeros_like(x))}, decor=decor, theme=theme)
            root = parse(compose.build(b, self.repo.root))
            self.assertEqual((parent_id(root, 'road'), by_id(root, 'road').get('class')), (group, cls))
        order = [g.get('id') for g in by_id(root, 'terrain.gen')]
        self.assertLess(order.index('terrain.gen.roads'), order.index('terrain.gen.tone'))

    def test_a_road_on_high_ground_darkens_the_ground_beside_it(self):
        """L-05 (108): the light of the height tone is held back beside a road, and nowhere else."""
        def light(deco):
            b = self.repo.bundle(FIELD, {0: street(lambda x, y: np.clip((x - 40) / 160 * 60, 0, 60))}, theme='field', decor=HEAD + f'<g id="decorations">{deco}</g></svg>')
            im = by_id(parse(compose.build(b, self.repo.root)), 'rm-tone-light').find(f'{{{compose.NS["svg"]}}}image')
            a, x0, y0 = image_of(im)[..., 0].astype(float), float(im.get('x')), float(im.get('y'))
            return lambda x, y: a[int((y - y0) * 2) - 2:int((y - y0) * 2) + 2, int((x - x0) * 2) - 2:int((x - x0) * 2) + 2].mean()
        bare, road = light(''), light('<path id="road" class="rm-f-road" d="M180,72 L184,72 L184,118 L180,118 Z"/>')
        self.assertLess(road(187, 95), bare(187, 95) - 40)
        self.assertAlmostEqual(road(182, 95), bare(182, 95), delta=12)
        self.assertAlmostEqual(road(205, 95), bare(205, 95), delta=2)

    def test_a_sea_as_that_of_another_map(self):
        for settings, seed in (({}, '44/1'), ({'sea_as': '4/2'}, '4/2')):
            with mock.patch('tools.mapgen.compose.load_settings', return_value=settings):
                self.assertEqual(compose.sea_seed('44/1'), seed)

    def test_open_sea_fades_out_from_the_coast(self):
        """Style guide S-05: water that reaches the square edge of the map is sea, full at every drawn coast, the floor's or not, and
        gone a short way out; a lake keeps its strength, and so does a narrow sea."""
        sea = '<path id="sea" class="rm-f-water" d="M0,140 L512,140 L512,512 L0,512 Z"/>'
        lake = '<path id="lake" class="rm-f-water" d="M300,40 L340,40 L340,80 L300,80 Z"/>'
        floor, coast = box(20, 20, 220, 120), [LineString([(20, 140), (492, 140)])]
        fade = lambda lines, water=sea + lake: compose.sea_fade(self.water(water), floor, TOKENS, lines)
        grey, _ = fade(coast)
        at = lambda x, y: grey[int(y * 2):int(y * 2) + 4, int(x * 2):int(x * 2) + 4].mean() / 255    # over its grain
        t = TOKENS['fills']['water']['sea']
        near, far = t['near_px'] / 4, t['far_px'] / 4
        half = []
        for x in range(60, 460, 20):                           # beside the floor, and beside land nobody walks on
            self.assertGreater(at(x, 141), 0.95)
            half.append(next(y for y in range(140, 400) if at(x, y) < 0.5) - 140)
            self.assertLess(at(x, 142 + far / (1 - t['uneven'])), 0.02)
        self.assertTrue(near < min(half) and max(half) < far, half)
        self.assertGreater(max(half) - min(half), 8)           # no even glow (Spalose, 2026-12-26)
        self.assertTrue(np.array_equal(grey, fade(coast)[0]))
        self.assertLess(at(1, 145), 0.05)                      # at the edge of the map, coast or not
        self.assertEqual(at(320, 60), 1)
        grey, _ = fade(coast + [LineString([(250, 300), (260, 300), (260, 310), (250, 310), (250, 300)])])
        self.assertGreater(at(255, 315), 0.95)                 # round an islet as well
        grey, _ = fade(coast + [LineString([(16, 160), (496, 160)])])
        self.assertGreater(at(256, 150), 0.99)
        grey, _ = fade(coast + [LineString([(494, 140), (494, 500)])])
        self.assertLess(at(485, 400), 0.02)                    # the line that only ends the picture is no coast
        self.assertIsNone(fade([], lake))

    def test_the_end_of_a_narrow_river_fades_out_between_its_banks(self):
        """43/1, 140/1, 291/1: the banks are 12 px apart, so all of the end lay as near to them as a shore does."""
        water, floor = box(100, 98.5, 200, 101.5), box(200, 80, 300, 120)
        banks = [LineString([(100, y), (200, y)]) for y in (98.5, 101.5)]
        def fade(water, lines, floor=floor):
            return compose.water_fade(self.water(f'<path class="rm-f-water" d="{D.poly_d(water)}"/>'), floor, {'s': 1.0}, TOKENS, 1024, lines)
        def at(got, x):
            win, grey, _ = got
            return int(grey[200 - win[0].start, int(x * 2) - win[1].start])
        got = fade(water, banks)
        self.assertLess(at(got, 101), 40)
        self.assertEqual(at(got, 109), 255)                                                  # over 30 px, not 64, or its banks end long after it (143/2)
        self.assertGreater(at(got, 104), 110)
        win, grey, _ = got
        self.assertLess(grey[2 * 97 - win[0].start, 2 * 101 - win[1].start], 120)           # a bank that ends with it fades too, by the same mask
        wide = fade(box(100, 97, 200, 103), [LineString([(100, y), (200, y)]) for y in (97, 103)])
        self.assertLess(at(wide, 108), 150)                                                  # 24 px wide: over 60 px
        self.assertEqual(at(got, 198), 255)                                                  # against the floor it stays
        short = fade(box(170, 98.5, 200, 101.5), [LineString([(170, y), (200, y)]) for y in (98.5, 101.5)])
        self.assertEqual(at(short, 187), 255)                                                # half of a short one stays (93/11)
        for lines in ([*banks, LineString([(100, 98.5), (100, 101.5)])],                     # a line across: a dam, a grate
                      [*banks, LineString([(90, 100), (99, 100)])]):                         # something is drawn past the end
            self.assertIsNone(fade(water, lines), lines)
        self.assertIsNone(fade(water, banks, shapely.union_all([floor, box(80, 90, 99, 110)])))           # it goes in under floor

    def test_a_name_on_the_open_sea_has_water_of_its_own(self):
        """Style guide S-05 (118; Spalose, 2026-12-26): it lies under the name and past it, and is one shape with the coast's. A name on land has none."""
        sea = '<path id="sea" class="rm-f-water" d="M0,140 L512,140 L512,512 L0,512 Z"/>'
        floor, coast, name = box(20, 20, 220, 120), [LineString([(20, 140), (492, 140)])], box(220, 280, 300, 310)
        fade = lambda *names: compose.sea_fade(self.water(sea), floor, TOKENS, coast, names)[0] / 255
        bare, named = fade(), fade(name)
        cut = lambda g, x0, y0, x1, y1: g[y0 * 2:y1 * 2, x0 * 2:x1 * 2]
        self.assertLess(cut(bare, 220, 280, 300, 310).max(), 0.05)
        self.assertGreater(cut(named, 218, 278, 302, 312).min(), 0.9)
        self.assertGreater(cut(named, 250, 142, 270, 312).min(), 0.6)                # no paper between the coast and the name
        self.assertLess(cut(named, 220, 440, 300, 480).max(), 0.05)
        self.assertLess(cut(named, 60, 290, 100, 310).max(), 0.05)
        self.assertTrue(np.array_equal(bare, fade(box(40, 40, 120, 60))))

    def test_a_bay_with_coast_nearly_all_round_keeps_its_colour(self):
        """Style guide S-05 (240; Spalose, 2026-12-26); a coast that is open to one side fades."""
        water = lambda d: self.water(f'<path class="rm-f-water" d="{d}"/>')
        bay = 'M80,60 L432,60 L432,400 L340,400 L340,512 L170,512 L170,400 L80,400 Z'
        ring = [LineString([(170, 496), (170, 400), (80, 400), (80, 60), (432, 60), (432, 400), (340, 400), (340, 496)])]
        grey, _ = compose.sea_fade(water(bay), box(20, 20, 60, 40), TOKENS, ring)
        self.assertGreater(grey[140:760, 180:840].min() / 255, 0.97)
        self.assertLess(grey[1010:, 420:580].max() / 255, 0.1)                       # but not to the edge of the map
        self.assertIsNone(compose.enclosed(compose.water_of(water('M0,140 L512,140 L512,512 L0,512 Z')), 120))

    def test_a_river_is_no_open_sea(self):
        """Style guide S-05 (235, 236): a river keeps its colour out to the edge of the map, and so does a lake it joins to it; a wide one
        that flows into the sea has it back a short way up; a small end of a sea at the map's edge is still sea (103)."""
        path = lambda d: f'<path class="rm-f-water" d="{d}"/>'
        share = lambda *ds: compose.sea_fade(self.water(''.join(map(path, ds))), box(20, 20, 60, 30), TOKENS, [])
        self.assertIsNone(share('M0,200 L512,200 L512,310 L0,310 Z'))                      # 440 px wide
        lake = 'M150,150 L350,150 L350,240 L512,240 L512,250 L350,250 L350,350 L150,350 Z'
        self.assertIsNone(share(lake))
        self.assertIsNotNone(share('M0,184 L44,184 L44,254 L0,254 Z'))
        grey = share('M0,300 L200,300 L200,0 L310,0 L310,300 L512,300 L512,512 L0,512 Z')[1]
        self.assertGreater(grey[2:200, 420:600].min(), 0.99)                                 # the river, up to the edge
        self.assertLess(grey[900:, 300:700].max(), 0.02)                                     # the sea
        self.assertLess(np.abs(np.diff(grey[200:1000, 510])).max(), 0.02)                    # with no edge between them

    def test_open_sea_is_masked_on_the_map(self):
        sea = '<path id="sea" class="rm-f-water" d="M0,140 L512,140 L512,512 L0,512 Z"/>'
        b = self.repo.bundle(PLAIN, {0: street(lambda x, y: np.zeros_like(x))}, decor=decor('', sea))
        root = parse(compose.build(b, self.repo.root))
        self.assertEqual(by_id(root, 'water.gen.fill').get('mask'), 'url(#rm-sea-fade)')
        self.assertTrue(b.read_json('compose', 'compose.json')['sea'])

    def test_the_coast_is_a_natural_wall_whoever_drew_it(self):
        """Style guide S-04 (111): a decoration or water's edge along water that reaches the outer line of the grid is as
        wide as a wall. A lake's edge, a line elsewhere and a landmark on the coast stay."""
        sea = '<path id="sea" class="rm-f-water" d="M300,20 L494,20 L494,400 L300,400 Z"/>'
        lake = '<path id="lake" class="rm-f-water" d="M40,200 L90,200 L90,240 L40,240 Z"/><path id="bank" class="rm-m-water_edge" d="M40,200 L90,200"/>'
        lines = '<path id="coast" class="rm-m-decoration" d="M300,20 L300,400"/><path id="path" class="rm-m-decoration" d="M250,20 L250,400"/>'
        lines += '<path id="frame" class="rm-m-decoration" d="M494,20 L494,400"/>'
        lines += '<path id="isle" class="rm-f-paper rm-m-decoration" data-unreached="1" d="M400,200 L420,200 L420,220 L400,220 Z"/>'
        sea = sea.replace('Z"/>', 'Z M400,200 L400,220 L420,220 L420,200 Z"/>')
        dec = decor('', sea + lake).replace('<g id="decorations"/>', f'<g id="decorations">{lines}</g>').replace(
            '<g id="landmarks"/>', '<g id="landmarks"><path id="mast" class="rm-m-decoration" d="M300,100 L300,130"/></g>')
        wall = '<path id="quay" class="rm-m-water_edge" d="M300,400 L494,400"/><path id="pool" class="rm-m-water_edge" d="M60,60 L90,60"/>'
        b = self.repo.bundle(PLAIN.replace('<g id="walls">', '<g id="walls">' + wall), {0: street(lambda x, y: np.zeros_like(x))}, decor=dec)
        root = parse(compose.build(b, self.repo.root))
        cls = {i: by_id(root, i).get('class') for i in ('coast', 'path', 'bank', 'mast', 'pool')}
        self.assertEqual(cls, {'coast': 'rm-f-ink', 'path': 'rm-m-decoration', 'bank': 'rm-m-water_edge', 'mast': 'rm-m-decoration', 'pool': 'rm-m-water_edge'})
        self.assertFalse([e for e in by_id(root, 'quay').iter() if 'water_edge' in e.get('class', '')])
        self.assertEqual(parent_id(root, 'coast'), 'decorations.gen.decor')
        self.assertEqual((by_id(root, 'isle').get('class'), by_id(root, 'isle.coast').get('class')), ('rm-f-paper', 'rm-f-ink'))
        self.assertEqual((by_id(root, 'isle').get('opacity'), by_id(root, 'isle.coast').get('opacity')), (None, '0.5'))
        self.assertEqual(by_id(root, 'frame').get('class'), 'rm-m-decoration')       # the sea is cut off there: no coast
        self.assertEqual(b.read_json('compose', 'compose.json')['coast'], 2)

    def test_a_straight_bank_of_a_coast_stays_straight(self):
        """236: long sides at right angles are a quay, cut corners and short sides that go on from them too; the rest is natural."""
        quay = [(80, 357), (82, 355), (106, 355), (106, 351), (108, 349)]
        shore = [(50, 398), (54, 394), (63, 393), (71, 386), (77, 389), (80, 393)]
        self.assertEqual(compose.banks(LineString(shore + quay)), [(shore, False), (shore[-1:] + quay, True)])
        self.assertEqual([built for _, built in compose.banks(LineString(shore))], [False])
        self.assertEqual([built for _, built in compose.banks(LineString([(0, 0), (60, 3)]))], [True])       # long enough by itself
        self.assertEqual([built for _, built in compose.banks(LineString([(0, 0), (10, 0), (10, 10)]))], [False])
        square = box(0, 0, 30, 30).exterior
        self.assertEqual([built for _, built in compose.banks(square)], [True])
        ring = LineString([(0, 0), (30, 0), (30, 30), (20, 41), (9, 38), (-4, 27), (0, 0)])
        parts = compose.banks(ring)
        self.assertEqual([built for _, built in parts], [True, False])
        self.assertEqual((parts[0][0][0], parts[0][0][-1]), (parts[1][0][-1], parts[1][0][0]))               # they meet

    def test_a_river_behind_a_bridge_is_sea_and_its_quay_built(self):
        river = ('<path id="west" class="rm-f-water" d="M16,200 L240,200 L240,300 L16,300 Z"/>'
                 '<path id="mid" class="rm-f-water" d="M252,200 L340,200 L340,300 L252,300 Z"/>'
                 '<path id="pool" class="rm-f-water" d="M345,200 L360,200 L360,220 L345,220 Z"/>')
        line = '<path id="quay" class="rm-m-decoration" d="M252,300 L300,300 L300,280 L340,280"/><path id="rim" class="rm-m-decoration" d="M345,220 L360,220"/>'
        self.assertEqual(len(compose.open_sea(compose.water_of(self.water(river)))), 2)
        river = river.replace('L340,300 L252,300', 'L340,280 L300,280 L300,300 L252,300')
        dec = decor('', river).replace('<g id="decorations"/>', f'<g id="decorations">{line}</g>')
        root = parse(compose.build(self.repo.bundle(PLAIN, {0: street(lambda x, y: np.zeros_like(x))}, decor=dec), self.repo.root))
        self.assertEqual(by_id(root, 'quay.bank').get('class'), 'rm-m-wall_built')
        self.assertEqual(parent_id(root, 'quay.bank'), 'decorations.gen.decor')
        self.assertEqual(by_id(root, 'rim').get('class'), 'rm-m-decoration')

    def test_sea_and_coast_run_out_together(self):
        """248: along the coast the sea grows from nothing at its end to full strength, and never gets fainter on the way
        back out from under the end (the pale bow); a coast that ends there tapers and has the mask."""
        sea = '<path id="sea" class="rm-f-water" d="M0,300 L512,300 L512,512 L0,512 Z"/>'
        shore = LineString([(150, 300), (512, 300)])
        win, grey, _ = compose.water_fade(self.water(sea), box(300, 100, 340, 140), {'s': 1.0}, TOKENS, 1024, [shore])
        full = np.full((1024, 1024), 255)
        full[win] = grey
        at = lambda x, y: full[int(y * 2) - 3:int(y * 2) + 4, int(x * 2) - 3:int(x * 2) + 4].mean()
        self.assertLess(at(150, 303), 30)
        self.assertGreater(at(215, 303), 245)
        for y in (310, 325, 340):
            row = [at(x, y) for x in range(40, 240, 5)]
            self.assertTrue(all(b >= a - 4 for a, b in zip(row, row[1:])), (y, row))
        line = '<path id="coast" class="rm-m-decoration" d="M150,300 L200,303 L260,299 L330,304 L400,300 L496,302"/>'
        dec = decor('', sea).replace('<g id="decorations"/>', f'<g id="decorations">{line}</g>')
        b = self.repo.bundle(PLAIN, {0: street(lambda x, y: np.zeros_like(x))}, decor=dec)
        root = parse(compose.build(b, self.repo.root))
        self.assertEqual(by_id(root, 'coast').get('mask'), 'url(#rm-water-fade)')
        self.assertGreaterEqual(b.read_json('compose', 'compose.json')['tapered_ends'], 1)

    def test_a_coast_along_the_floor_keeps_its_ink(self):
        """54/10, 54/3, 56/10: the water beside it fades toward its open end, the floor does not."""
        sea = '<path id="sea" class="rm-f-water" d="M100,120 L512,120 L512,512 L100,512 Z"/>'
        ring = RING.replace('M20,20 L220,20 L220,120 L20,120 Z', 'M100,120 L20,120 L20,20 L220,20 L220,60')
        shore = '<path id="shore" class="rm-m-wall" d="M104,120 L220,120 L300,122 L400,119 L496,121"/>'
        b = self.repo.bundle(PLAIN.replace(RING, ring + shore), {0: street(lambda x, y: np.zeros_like(x))}, decor=decor('', sea.replace('100,', '104,')))
        root = parse(compose.build(b, self.repo.root))
        self.assertIsNotNone(by_id(root, 'rm-water-fade'))
        self.assertIsNone(by_id(root, 'shore').get('mask'))

    def test_a_small_sea_at_the_edge_is_no_box(self):
        """103: its short open edges run off the grid, so they are open sea and no gap in a shore: strength falls slowly
        towards them, and its corner stays emptier than the middle of its edge."""
        sea = '<path id="sea" class="rm-f-water" d="M0,184 L44,184 L44,254 L0,254 Z"/>'
        for drawn, wide in (([LineString([(44, 184), (44, 254)])], True), ([LineString([(44, 184), (44, 254)]), LineString([(0, 184), (30, 184)]), LineString([(0, 254), (44, 254)])], False)):
            win, grey, _ = compose.water_fade(self.water(sea), box(300, 100, 340, 140), {'s': 1.0}, TOKENS, 1024, drawn)
            full = np.full((1024, 1024), 255)
            full[win] = grey
            at = full[2 * 184 + 36:2 * 184 + 44, 72:80].mean()       # 80 px of the map in from its north edge, near the shore
            self.assertEqual(at < 250, wide, at)

    def light_of(self, heights, drawing=FIELD):
        """What the light of the height tone is at a map point of a map in the open (0 to 255), over its grain."""
        b = self.repo.bundle(drawing, {0: street(heights)}, theme='field')
        root = parse(compose.build(b, self.repo.root))
        im = by_id(root, 'rm-tone-light').find(f'{{{compose.NS["svg"]}}}image')
        a, x0, y0 = image_of(im)[..., 0].astype(float), float(im.get('x')), float(im.get('y'))
        def at(x, y):
            r, c = int((y - y0) * 2) // 4 * 4, int((x - x0) * 2) // 4 * 4
            return a[r:r + 4, c:c + 4].mean()
        return at

    def test_a_slope_in_the_open_has_no_steps(self):
        """106: the light follows the height evenly over the main floor."""
        at = self.light_of(lambda x, y: np.clip((x - 40) / 160 * 60, 0, 60))
        row = [at(x, 70) for x in range(130, 196, 4)]                       # over the main floor, the middle of the slope
        steps = np.diff(row)
        self.assertGreater(row[-1] - row[0], 60)
        self.assertGreater(steps.min(), 0.2 * steps.mean())                      # no level stretch
        self.assertLess(steps.max(), 2 * steps.mean())                           # and no jump

    def test_the_light_does_not_cross_a_wall(self):
        """106: evened out, but the ground below a cliff stays as dark as it was right up to the wall."""
        a = np.zeros((60, 80))
        a[:, 40:] = 1
        apart = np.zeros(a.shape, bool)
        apart[:, 40] = True
        got = compose.evened(a, apart, 8)
        self.assertEqual((got[:, :40].max(), got[:, 41:].min()), (0, 1))
        open_ = compose.evened(a, np.zeros(a.shape, bool), 4)
        self.assertTrue(0.4 < open_[30, 39] < 0.6 and open_[30, 30] < 0.05 and open_[30, 50] > 0.95, open_[30, 28:52])
        self.assertAlmostEqual(float(open_.mean()), float(a.mean()), places=4)

    def test_a_long_fade_has_no_rings(self):
        ramp = np.tile(np.linspace(0.6, 0.7, 400), (64, 1))
        for share, most in ((0.5, 0.35), (0.3, 0.45)):         # what a colour channel of the water makes of it, in whole levels
            seen = np.rint(compose.dithered(ramp) * share).mean(0)
            seen = np.convolve(seen, np.ones(8) / 8, 'valid')
            want = np.convolve(ramp[0] * 255 * share, np.ones(8) / 8, 'valid')
            self.assertLess(np.abs(seen - want).max(), most)
        self.assertEqual(set(np.unique(compose.dithered(np.array([[0.0, 1.0]] * 4)))), {0, 255})

    @staticmethod
    def water(shapes):
        from lxml import etree
        return {'water': list(etree.fromstring(decor('', shapes))[0])}

    def test_terraces_joined_by_stairs(self):
        """A decorator's flight between two terraces with no wall between them is drawn (2026-12-23) and adds no ramp. The terraces share one tone region, and each keeps its own tone."""
        h = street(lambda x, y: np.clip((x - 110) * 0.6, 0, 6))
        b = self.repo.bundle(STAIR_JOIN, {0: h}, decor=JOIN_FLIGHT)
        root = parse(compose.build(b, self.repo.root))
        info = b.read_json('compose', 'compose.json')
        self.assertEqual(info['decor_skipped'], [])
        self.assertNotIn('ramps', info['tone'])
        self.assertEqual(info['tone']['regions'], 1)
        self.assertIsNone(root.find('.//{http://www.w3.org/2000/svg}linearGradient'))
        self.assertEqual(len(by_id(root, 'steps.gen.stairs')), 1)
        png = os.path.join(b.zone, 'map.png')
        self.assertGreater(lum(png, 180, 70), lum(png, 60, 70) + 10)

    def test_wall_less_stairway_keeps_the_levels_apart(self):
        """Tone (c), plan E: a lower terrace with most of the street and an upper one 6 yalm above, joined by a stair
        with no wall: the region's median is the lower terrace, and the upper one is still lighter, its own level,
        with the stair between in steps."""
        _, b = self.shades(lambda x, y: np.clip((x - 150) * 0.6, 0, 6))
        png = os.path.join(b.zone, 'map.png')
        low, stair, high = lum(png, 60, 70), lum(png, 155.5, 70), lum(png, 200, 70)
        self.assertGreater(high, low + 10)
        self.assertTrue(low < stair < high, (low, stair, high))
        self.assertEqual(b.read_json('compose', 'compose.json')['tone']['level_regions'], 1)

    def toned(self, fn, drawing=PLAIN):
        """compose.tone() of a street with the heights fn(x, y)."""
        b = self.repo.bundle(drawing, {0: street(fn)})
        d, fr = compose.Drawing(os.path.join(b.zone, 'drawing.svg'), self.repo.root), b.frame()
        walls = compose.walls_index(d, fr['s'])
        return compose.tone(d, walls, compose.heights_of(b, d, walls, fr, TOKENS)[0], fr, TOKENS)

    def tones(self, fn, drawing=PLAIN):
        """The steps of the height tone of a street with the heights fn(x, y), on the scale of the finished maps: {step: its shape}."""
        from lxml import etree
        paths = self.toned(fn, drawing)[0]
        return {int(e.get('id').split('.b')[1]): SR.area_of(SR.element_rings(e), True) for e in map(etree.fromstring, paths)}

    def test_a_long_ramp_goes_from_shade_to_shade(self):
        """H-02 (212/1, 68/7): up as well as down, also with no level part at its top. Its own flat tone lay over the lighter steps."""
        from shapely.geometry import Point
        got = self.tones(lambda x, y: (x - 20) / 200 * 80)
        at = [min(b for b, g in got.items() if g.contains(Point(x, 70))) for x in (30, 60, 120, 180, 210)]
        self.assertEqual(at, sorted(at))
        self.assertEqual((at[0] < 0, at[2], at[-1] > 1), (True, 0, True), at)
        self.assertGreater(len(set(at)), 3)

    def test_the_first_light_comes_up_softly_along_a_slope(self):
        """205/17, 205/18, 208/6: where a way climbs past the main floor with no wall, its light began at a hard edge. At a wall, or a
        cliff with none, it still does, and it does not come round the end of a wall into the next way."""
        from shapely.geometry import Point
        way, dark, none = box(0, 0, 100, 10), box(0, 0, 50, 10), Polygon()
        got = compose.soft_edge(dark, way, none, 8)
        shares = []
        for x in np.arange(45.5, 55):
            on = [s for s, g in got if g.contains(Point(x, 5))]
            shares.append(on[-1] if on else float(x > 50))
        self.assertEqual(shares, sorted(shares))
        self.assertLess(max(b - a for a, b in zip(shares, shares[1:])), 0.21)
        self.assertEqual((shares[0], shares[-1]), (0, 1))
        self.assertEqual(compose.soft_edge(dark, way, LineString([(50, 0), (50, 10)]).buffer(0.5), 8), [])
        self.assertEqual(compose.soft_edge(shapely.GeometryCollection(), way, none, 8), [])                # 245
        self.assertEqual(len(compose.soft_edge(shapely.GeometryCollection([dark, Point(60, 5)]), way, none, 8)), len(got))
        wall = LineString([(40, 5), (60, 5)]).buffer(0.5)                  # two ways side by side, one light all along
        beside = compose.soft_edge(box(0, 0, 50, 5), way, wall, 8)
        self.assertTrue(beside)
        self.assertFalse(any(g.contains(Point(x, 8)) for _, g in beside for x in range(44, 57)))

    def test_a_way_down_from_the_main_floor_gets_no_light(self):
        """26/1, 42/2: only where a way comes up into the first lighter step is there light to come up softly."""
        greys = lambda fn: set(re.findall(r'fill="(#\w+)"', ''.join(self.toned(fn)[1])))
        down, up = greys(lambda x, y: -np.clip((90 - x) * 0.8, 0, 50)), greys(lambda x, y: np.clip((x - 150) * 0.8, 0, 50))
        self.assertEqual(down, {'#000000'})
        self.assertGreater(len(up), compose.SOFT_STEPS)

    def test_the_edge_of_a_step_runs_straight_across_a_way(self):
        """160/4, 62/3, 274/1: heights that rise toward the walls and waver do not make it run along the way or ragged."""
        got = self.tones(lambda x, y: (x - 20) / 200 * 80 + 0.8 * np.sin(x * 2.1) * np.sin(y * 1.7)
                         + 4 * np.clip((abs(y - 70) - 44) / 6, 0, 1))
        rim = got[1].boundary.intersection(box(170, 25, 215, 115))
        self.assertFalse(rim.is_empty)
        self.assertLess(rim.length, 1.15 * 90)

    def test_a_raise_much_lower_than_a_step_has_no_tone(self):
        """63/7, 143/2, 147/15: floor a little under the edge of a step, with a mound of 2.5 yalm that reaches over it."""
        def fn(x, y):
            h = np.interp(x, (125, 125.1, 190, 210), (0, 13.5, 13.5, 40))
            return np.where(np.hypot(x - 157, y - 70) < 12, h + 2.5, h)
        parted = PLAIN.replace(RING, RING + '<path id="between" class="rm-m-wall_built" d="M125,20 L125,120"/>')
        self.assertTrue(self.tones(fn, parted)[0].contains(box(140, 55, 175, 85)))

    def test_a_climb_that_is_a_small_part_of_its_floor_goes_from_shade_to_shade(self):
        """H-02 (212/1, 160/9): level floor, and a way up over its last eighth, with no level and no drop."""
        got = self.tones(lambda x, y: np.maximum((x - 196) * 0.95, 0))
        self.assertGreaterEqual(max(got), 1, sorted(got))

    def test_deck_parted_by_a_drop_no_wall_follows(self):
        """Tone (b), plan E: a deck 6 yalm over the street, too small to move the region's percentiles, with no wall
        along its edge: the drop parts it from the street and it gets its own, lighter tone. A crate stays unshaded."""
        def fn(x, y):
            h = np.where((x > 150) & (x < 200) & (y > 40) & (y < 80), 6.0, 0.0)     # 10% of the street
            return np.where((x > 40) & (x < 44) & (y > 40) & (y < 44), 2.0, h)
        _, b = self.shades(fn)
        png = os.path.join(b.zone, 'map.png')
        self.assertGreater(lum(png, 175, 60), lum(png, 100, 65) + 10)
        self.assertAlmostEqual(lum(png, 42, 42), lum(png, 100, 65), delta=2)
        self.assertEqual(b.read_json('compose', 'compose.json')['tone']['isoband_regions'], 1)

    def test_cliffs(self):
        h = np.array([[0.0, 0.0, 3.0], [0.0, 0.5, 3.0], [0.0, 0.0, 0.0]])
        inside = np.ones(h.shape, bool)
        self.assertEqual(compose.cliffs(h, inside, 1.0).tolist(),
                         [[False, False, True], [False, False, True], [False, False, False]])
        inside[0, 2] = False
        self.assertEqual(compose.cliffs(h, inside, 1.0)[:, 2].tolist(), [False, True, False])

    def test_a_small_jump_where_heights_are_missing_is_no_cliff(self):
        """205/16, 205/17: on a slope with gaps in its heights the nearest ones meet in jumps, and the tone's edge was ragged."""
        inside, sure = np.ones((3, 6), bool), np.ones((3, 6), bool)
        sure[:, 2:4] = False
        jump = lambda up: np.tile([0.0, 0, 0, up, up, up], (3, 1))
        found = lambda up, sure: compose.sure_cliffs(jump(up), inside, sure, 1.0, 5.0).any()
        self.assertFalse(found(3.0, sure))
        self.assertTrue(found(3.0, inside))                                 # measured on both sides
        self.assertTrue(found(8.0, sure))                                   # so high, it is one all the same

    def test_strays_are_not_the_floors_heights(self):
        """A storey far below in the shaft of a lift (158/1), a root over a place without heights (68/3), the foot of a rock along a wall (140/1)."""
        flat, none = np.full((40, 40), 100.0), np.zeros((40, 40), bool)
        def gone(h, apart=none, small=60):
            return compose.strays(h, np.isfinite(h), apart, small, 1.0)
        def same(got, a, b):                                                # all of the square, and beside it no more than a rim of the floor
            square, far = np.zeros((40, 40), bool), np.zeros((40, 40), bool)
            square[a:b, a:b], far[a - 2:b + 2, a - 2:b + 2] = True, True
            return bool(got[square & np.isfinite(h)].all() and not got[~far].any())
        for off in (-40.0, 3.0):                                            # deep under the floor, or a little over it
            h = flat.copy()
            h[5:13, 5:13] += off
            self.assertTrue(same(gone(h, small=80), 5, 13), off)
            self.assertFalse(gone(h, small=20)[7:11, 7:11].any(), off)        # as large as that it is floor of its own
        h = flat.copy()
        h[15:25, 15:25] = np.nan
        h[18:21, 18:21] = 105.0                                             # in the middle of a gap: it would have stood for all of it
        self.assertTrue(same(gone(h), 18, 21))
        h[18:21, 18:21] = 100.6
        self.assertFalse(gone(h).any())
        h = flat.copy()
        h[:, 36:] = 104.0                                                   # long, thin, and with no line between: a rim
        self.assertTrue(gone(h)[:, 39].all())
        self.assertFalse(gone(h, np.arange(40)[None, :].repeat(40, 0) == 35)[:, 39].any())       # behind a drawn line it is a walk

        h = flat.copy()
        h[:, 20:] = 105.0
        h[:, 21:23] = 100.0                                                 # the low floor's heights reach past the wall (275/2)
        wall = np.arange(40)[None, :].repeat(40, 0) == 20
        self.assertTrue(gone(h, wall, 200)[:, 21:23].all())

    def test_floor_reached_by_a_stair_is_no_stray(self):
        h = np.full((40, 40), 100.0)
        h[5:9, 5:9] = 96.0
        h[7, 9:18] = np.linspace(96.4, 100, 9)
        self.assertFalse(compose.strays(h, np.isfinite(h), h < 0, 60, 1.0)[5:9, 5:9].any())

    def test_a_tones_edge_runs_straight_across_a_way(self):
        """What rises along the sides of a way, or a bump in it, gave the edge between two tones teeth (62/1, 205/17)."""
        y, x = np.mgrid[:80, :60]
        inside, apart = (x >= 10) & (x < 50), np.zeros((80, 60), bool)
        teeth = 40 + 4 * ((x // 3) % 2) + 6 * (x < 14)
        out = compose.straightened((y > teeth).astype(int), inside, apart, 2.0)
        edge = np.array([(out[:, c] == 0).sum() for c in range(12, 48)])
        self.assertLessEqual(edge.max() - edge.min(), 3)
        self.assertAlmostEqual(edge.mean(), 43, delta=2)
        apart[:, 30] = True                                                 # a wall: each side has an edge of its own
        out = compose.straightened(np.where(x < 30, y > 20, y > 60).astype(int), inside, apart, 2.0)
        self.assertEqual([int((out[:, c] == 0).sum()) for c in (20, 40)], [21, 61])

    def test_a_level_just_at_an_edge_between_two_tones_has_one_of_them(self):
        """274/1: a landing 0.1 yalm under an edge; the slope beside it goes through the edge as before."""
        h = np.full((20, 40), 4.9) + np.random.default_rng(1).uniform(-.15, .15, (20, 40))
        h[:, 20:] = np.linspace(4, 9, 20)
        inside, apart = np.ones(h.shape, bool), np.zeros(h.shape, bool)
        apart[:, 20] = True
        bands = (h >= 5).astype(int)
        self.assertEqual(len(np.unique(bands[:, :20])), 2)
        out = compose.whole_levels(bands, h, inside, [(5.0, 0, 1)], apart)
        self.assertEqual(np.unique(out[:, :20]).tolist(), [0])
        self.assertEqual(out[:, 21:].tolist(), bands[:, 21:].tolist())
        h = np.full((20, 60), 4.9)                                    # 274/2: one end of the platform, not much, lies higher over the edge
        h[:, :12] = 5.8
        self.assertFalse(compose.whole_levels((h >= 5).astype(int), h, np.ones(h.shape, bool), [(5.0, 0, 1)], np.zeros(h.shape, bool)).any())
        ramp = h.copy()                                                     # 231/0: a way that goes on up from it keeps its foot, too
        ramp[:, :12] = np.linspace(9, 5.2, 12)
        self.assertTrue(compose.whole_levels((ramp >= 5).astype(int), ramp, np.ones(h.shape, bool), [(5.0, 0, 1)], np.zeros(h.shape, bool))[:, :12].all())
        h[:, :40] = 5.8                                                     # most of it: a floor of its own
        self.assertTrue(compose.whole_levels((h >= 5).astype(int), h, np.ones(h.shape, bool), [(5.0, 0, 1)], np.zeros(h.shape, bool))[:, :40].all())
        h = np.full((20, 60), 15.1)                                         # 195/16: a hall a yalm under the edge, and the way from it just over it
        h[:, 45:] = 16.2
        flat = np.ones(h.shape, bool), np.zeros(h.shape, bool)
        self.assertFalse(compose.whole_levels((h >= 16.1).astype(int), h, flat[0], [(16.1, 0, 1)], flat[1]).any())

    def test_field(self):
        """A 6-yalm natural drop in a field: the natural wall wobbled, and no light on slopes (H-03)."""
        b = self.repo.bundle(FIELD, {0: street(lambda x, y: np.where(y < 70, 6.0, 0.0))}, theme='field')
        root = parse(compose.build(b, self.repo.root))
        self.assertEqual(by_id(root, 'cliff').get('class'), 'rm-f-ink')          # wobbled natural wall
        self.assertEqual([e.tag.rpartition('}')[2] for e in by_id(root, 'rm-tone-light')], ['image'])        # no steps
        self.assertIsNone(by_id(root, 'hillshade'))
        self.assertEqual([el.get('id') for el in by_id(root, 'shading.gen')], ['shading.gen.tone', 'shading.gen.drops', 'shading.gen.holes'])

    def test_lower_ground_in_the_open_is_no_darker(self):
        """shading.height.darker (a proposal of 2026-12-23): in a field the floor below the main floor keeps its colour, in
        a town it is darkened, natural ground less far than laid floor, as it is darker already."""
        low = lambda x, y: np.where(y < 40, -40.0, 0.0)
        ground = FIELD.replace('d="M20,70 L220,70"', 'd="M20,40 L220,40"')
        root = parse(compose.build(self.repo.bundle(ground, {0: street(low)}, theme='field'), self.repo.root))
        self.assertEqual(set(tone_fills(root)), {'#ffffff'})
        both = ground.replace('<g id="floor-L0">', '<g id="floor-L0"><path class="rm-f-floor_built" d="M20,20 L120,20 L120,120 L20,120 Z"/>'
                              ).replace('M20,20 L220,20 L220,120 L20,120', 'M120,20 L220,20 L220,120 L120,120')
        root = parse(compose.build(self.repo.bundle(both, {0: street(low)}, theme='dungeon'), self.repo.root))
        tones = {el.get('id'): el.get('fill') for el in by_id(root, 'tone')}
        laid, natural = (next(v for k, v in tones.items() if '.b-' in k and k.endswith('.natural') == wild) for wild in (False, True))
        self.assertLess(compose.luminance(compose.hex_rgb(laid)), compose.luminance(compose.hex_rgb(natural)))
        self.assertNotEqual(natural, '#ffffff')

    def test_no_shadow_where_no_line_is_and_an_old_one_goes(self):
        """A steep fall with no line drawn along it has no shadow, in towns or fields, and a map composed with that of
        before 2026-12-17 loses it when it is composed again."""
        from lxml import etree
        for theme in ('town', 'field'):
            b = self.repo.bundle(PLAIN, {0: street(lambda x, y: np.where(x < 120, 6.0, 0.0))}, theme=theme)
            svg = compose.build(b, self.repo.root)
            root = parse(svg)
            self.assertIsNone(by_id(root, 'drops'))
            old = etree.SubElement(by_id(root, 'shading.gen'), f'{{{compose.NS["svg"]}}}g', id='shading.gen.drop')
            etree.SubElement(old, f'{{{compose.NS["svg"]}}}image', id='drop.L0', href='data:image/png;base64,')
            etree.ElementTree(root).write(svg, xml_declaration=True, encoding='UTF-8')
            again = parse(compose.build(b, self.repo.root))
            self.assertIsNone(by_id(again, 'shading.gen.drop'))
            self.assertIsNone(by_id(again, 'drop.L0'))

    def shades(self, fn, drawing=PLAIN, **kw):
        """(map.svg's root, the bundle) of a street with the heights fn(x, y)."""
        b = self.repo.bundle(drawing, {0: street(fn)}, **kw)
        root = parse(compose.build(b, self.repo.root))
        return root, b

    def test_low_raise_is_not_shaded(self):
        """A raise of 0.8 yalm over a band limit (the sunken yard sets the scale) gets no tone, nor does a tall but
        small thing such as a crate; a large raise of 3.5 yalm does."""
        def fn(raise_y):
            def heights(x, y):
                h = np.where(x < 70, -6.0, 0.0)                              # bands of 1.5 yalm, limits at -1.5, -3 ...
                h = np.where((x < 60) & (y > 50) & (y < 90) & (x > 30), -6.0 + raise_y, h)
                return np.where((x < 30) & (x > 26) & (y > 30) & (y < 34), -2.0, h)       # a crate
            return heights
        for raise_y, shown in ((0.8, False), (3.5, True)):                   # -6 and -5.2 are steps -4 and -3
            _, b = self.shades(fn(raise_y))
            png = os.path.join(b.zone, 'map.png')
            self.assertEqual(abs(lum(png, 45, 70) - lum(png, 25, 70)) > 2, shown, raise_y)
            self.assertAlmostEqual(lum(png, 28, 32), lum(png, 25, 70), delta=2)
        self.assertGreater(lum(png, 100, 106), lum(png, 25, 106) + 10)       # the yard stays darker than the street

    def test_tone_edges_are_clean(self):
        """A sunken yard with a ragged, slanting edge and holes in its heights: one shape with a few straight edges,
        the holes toned as the yard round them, and the edge on the drawn wall that runs beside it."""
        def heights(x, y):
            h = np.where(x + 0.4 * (np.floor(y * 2) % 2) < 80 + (y - 20) / 2, -6.0, 0.0)
            return np.where(((x - 40) ** 2 + (y - 60) ** 2 < 36) | ((x > 22) & (x < 25) & (y > 80)), np.nan, h)
        root, b = self.shades(heights)
        dark = [p for p in by_id(root, 'tone') if p.get('fill') != '#ffffff']
        self.assertEqual(len(dark), 1)
        self.assertEqual(dark[0].get('d').count('M'), 1)
        self.assertLess(dark[0].get('d').count(' '), 40)
        png = os.path.join(b.zone, 'map.png')
        self.assertAlmostEqual(lum(png, 40, 60), lum(png, 55, 60), delta=1)
        # the heights change 0.7 yalm short of a wall that leaves gaps at both ends (one region): the tone, on the wall
        wall = PLAIN.replace(RING, RING + '<path id="rail" class="rm-m-wall_built" d="M100,30 L100,110"/>')
        root, _ = self.shades(lambda x, y: np.where(x < 99.3, -6.0, 0.0), wall)
        dark = next(p for p in by_id(root, 'tone') if p.get('fill') != '#ffffff')
        self.assertEqual(by_id(root, 'tone.L0.b-4'), dark)
        edge = SR.area_of(SR.element_rings(dark), True)
        self.assertAlmostEqual(edge.intersection(box(0, 69, 512, 71)).bounds[2], 100, delta=0.5)

    def test_low_raise_behind_a_wall_is_not_shaded(self):
        """The same inside a ring of drawn wall: a line is allowed, a tone of its own is not."""
        ring = PLAIN.replace(RING, RING + '<path id="kerb" class="rm-m-wall_built" d="M40,40 L80,40 L80,80 L40,80 Z"/>')
        def fn(up):
            return lambda x, y: np.where(x > 120, 0.0, np.where((x > 40) & (x < 80) & (y > 40) & (y < 80), -6.0 + up, -6.0))
        for up, same in ((0.9, True), (3.0, False)):
            _, b = self.shades(fn(up), ring)
            png = os.path.join(b.zone, 'map.png')
            self.assertEqual(abs(lum(png, 60, 60) - lum(png, 100, 60)) < 2, same, up)

    def test_ledge_is_toned(self):
        """A drop of 3 yalm with no drawn wall: the low side is darker, with the edge on the drop."""
        _, b = self.shades(lambda x, y: np.where(x < 140, 3.0, 0.0))
        png = os.path.join(b.zone, 'map.png')
        self.assertGreater(lum(png, 137, 70), lum(png, 147, 70) + 10)

    def test_floor_under_an_upper_one_lends_no_height_to_what_shows(self):
        """9/2: a low hall under a drawn upper floor gave the street beside it its own tone, up to the next edge."""
        deck = PLAIN.replace('<g id="walls">', '<g id="floor-L1"><path id="deck" class="rm-f-floor_built" d="M100,40 L140,40 L140,100 L100,100 Z"/></g><g id="walls">')
        x, y = grid_xy()
        on = (x >= 100) & (x <= 140) & (y >= 40) & (y <= 100)
        b = self.repo.bundle(deck, {0: street(lambda x, y: np.where((x > 100) & (x < 140) & (y > 40) & (y < 100), -9.0, 0.0)), 1: np.where(on, 0.0, np.nan).astype(np.float32)})
        compose.build(b, self.repo.root)
        png = os.path.join(b.zone, 'map.png')
        self.assertAlmostEqual(lum(png, 97, 70), lum(png, 60, 70), delta=2)

    def test_long_slope_keeps_its_bands(self):
        """A slope of 1 in 15 that climbs 6 yalm to the street shades in steps, each darker than the next."""
        _, b = self.shades(lambda x, y: np.clip((x - 110) / 15, -6, 0))
        h = street(lambda x, y: np.clip((x - 180) / 20, -8, 0))
        for width in (2.0, 0.5):                                             # also where a band is under 1 yalm
            raw = np.trunc(np.nan_to_num(h) / width).astype(int)
            out = compose.level_low_raises(raw, h, np.isfinite(h))[200]
            self.assertGreaterEqual(len(set(out[40:440])), len(set(raw[200, 40:440])) - 2, width)
        png = os.path.join(b.zone, 'map.png')
        at = [lum(png, x, 70) for x in (25, 60, 75, 210)]
        self.assertTrue(all(p + 2 < q for p, q in zip(at, at[1:])), at)

    def test_rooms_are_not_shaded(self):
        """A room over a sunken yard: no tone inside its outline, tone beside it."""
        room = PLAIN.replace('<g id="walls">', '<g id="interiors"><path id="room" class="rm-m-detail" '
                             'd="M30,60 L110,60 L110,100 L30,100 Z"/></g><g id="walls">')
        _, b = self.shades(lambda x, y: np.where(x < 80, -6.0, 0.0), room)
        png = os.path.join(b.zone, 'map.png')
        self.assertAlmostEqual(lum(png, 50, 80), lum(png, 160, 80), delta=2)
        self.assertGreater(lum(png, 160, 40), lum(png, 50, 40) + 10)

    def test_flat_map(self):
        b = self.repo.bundle(PLAIN, {0: street(lambda x, y: np.full(x.shape, 3.0))})
        root = parse(compose.build(b, self.repo.root))
        self.assertEqual(set(tone_fills(root)), {'#ffffff'})

    def test_band_from_main_floor(self):
        """SPEC 23: the main floor is step 0, one scale both ways, clipped at bands-1; a flat map is all step 0."""
        hs = compose.Heights.__new__(compose.Heights)
        hs.lo, hs.hi, hs.bands = -2.0, 8.0, 5
        hs.fit(0.0)
        self.assertEqual(list(hs.band(np.array([-2.0, 0.0, 1.9, 2.0, 8.0, 20.0]))), [-1, 0, 0, 1, 4, 4])
        hs.lo = hs.hi = 3.0
        hs.fit(3.0)
        self.assertEqual(hs.band(3.0), 0)
        self.assertEqual(compose.tone_colour(TOKENS, 4, 5), '#ffffff')
        flat = {**TOKENS, 'shading': {**TOKENS['shading'], 'height': {**TOKENS['shading']['height'], 'opacity': 0}}}
        self.assertEqual(compose.tone_colour(flat, -4, 5), TOKENS['shading']['height']['low'])   # no cap needed

    def test_floor_stays_lighter_than_water(self):
        """Fixes of 2026-12-20 (4): the deepest step of a town or a field keeps its floor over_water luminance levels
        lighter than the lightest water wash over the paper (235's road came out darker than its river); the steps up
        to half the way there are as they were, and each is darker than the one above it."""
        pal, sh = TOKENS['palette'], TOKENS['shading']['height']
        paper = compose.hex_rgb(pal['paper']['value'])
        water = max(compose.luminance(paper * (1 - pal[k]['opacity']) + compose.hex_rgb(pal[k]['value']) * pal[k]['opacity'])
                    for k in ('water', 'water_city'))
        for fills in compose.FILLS.values():
            for bands in (5, 12):
                lum = []
                for b in range(0, -bands, -1):
                    tone = compose.hex_rgb(compose.tone_colour(TOKENS, b, bands, fills))
                    lum.append(min(compose.luminance(compose.hex_rgb(pal[k]['value']) * (1 - sh['opacity'] + sh['opacity']
                                                                                          * tone / 255)) for k in fills))
                self.assertTrue(all(p > q for p, q in zip(lum, lum[1:])), lum)
                half = compose.tone_reach(TOKENS, fills) / 2
                for k in (k for k in range(1, bands) if k / (bands - 1) <= half):                # a shallow step: no cap
                    self.assertEqual(compose.tone_colour(TOKENS, -k, bands, fills), compose.tone_colour(
                        {**TOKENS, 'palette': {**TOKENS['palette'], 'water': {'value': '#000000'},
                                               'water_city': {'value': '#000000'}}}, -k, bands, fills))
                self.assertGreaterEqual(lum[-1], water + sh['over_water'] - 0.5, (fills, bands))
                self.assertLess(lum[-1], water + sh['over_water'] + 1.5)          # and goes no lighter than it must
        self.assertEqual((compose.light_grey(-2, 5, 0.5), compose.light_grey(0, 5, 0.5), compose.light_grey(4, 5, 0.5)), ('#000000', '#000000', '#ffffff'))

    def test_the_first_step_up_stands_out_from_the_paper(self):
        """H-02 (Spalose, 2026-12-28): 68/1's high cave had the paper's colour. Each step is still lighter than the one below."""
        sh, pal = TOKENS['shading']['height'], TOKENS['palette']
        for fill in ('floor_field', 'floor_built'):
            lum = []
            for step in range(sh['bands_town']):
                share = int(compose.light_grey(step, sh['bands_town'], sh['light_first'])[1:3], 16) / 255 * sh['light_opacity']
                lum.append(compose.luminance(compose.hex_rgb(pal[fill]['value']) * (1 - share) + 255 * share))
            self.assertGreater(lum[1], compose.luminance(compose.hex_rgb(pal['paper']['value'])) + 8, fill)
            self.assertTrue(all(b > a + 3 for a, b in zip(lum, lum[1:])), lum)

    def test_walkway_above_the_main_floor_is_lighter(self):
        """SPEC 23: the street keeps the plain floor colour and the walkway over it is lit, not the street darkened."""
        b = self.repo.bundle(TERRACES, {0: street(lambda x, y: np.zeros(x.shape)), 1: walkway()}, decor=GATE_FLIGHT)
        root = parse(compose.build(b, self.repo.root))
        self.assertEqual({f for f in tone_fills(root) if not f.startswith('url')}, {'#ffffff'})
        self.assertIsNotNone(by_id(root, 'tone.light'))
        self.assertEqual(b.read_json('compose', 'compose.json')['main_floor'], 0.0)
        png = os.path.join(b.zone, 'map.png')
        self.assertGreater(lum(png, 65, 70), lum(png, 40, 70) + 10)

    def test_water_under_the_floor_fades_at_open_edges(self):
        """SPEC 23: decor water goes in water.gen under terrain, with a fade mask that is clear where the water meets
        the floor and fades out at its open edge."""
        sea = '<path id="sea" class="rm-f-water" d="M220,20 L300,20 L300,120 L220,120 Z"/>'
        b = self.repo.bundle(PLAIN, {0: street(lambda x, y: np.zeros(x.shape))}, decor=decor('', sea))
        root = parse(compose.build(b, self.repo.root))
        self.assertEqual(parent_id(root, 'sea'), 'water.gen.fill')
        layers = [el.get('id') for el in root if compose.is_layer(el)]
        self.assertEqual(layers.index('water'), layers.index('terrain') - 1)
        mask = by_id(root, 'water.gen').get('mask')
        self.assertEqual(mask, 'url(#rm-water-fade)')
        fade = by_id(root, 'rm-water-fade').find('{http://www.w3.org/2000/svg}image')
        self.assertEqual(grey_at(fade, 222, 70), 255)                            # against the floor: clear
        self.assertLess(grey_at(fade, 299.5, 70), 30)                            # the open edge: faded out

    def fade_of(self, drawing=PLAIN, water=None, heights=None, theme='town', landmarks=''):
        """(the composed root, the grey of its water mask at a map point) with this water in decor.svg."""
        dec = decor('', water).replace('<g id="landmarks"/>', f'<g id="landmarks">{landmarks}</g>') if water else None
        b = self.repo.bundle(drawing, heights or {0: street(lambda x, y: np.zeros(x.shape))}, decor=dec, theme=theme)
        root = parse(compose.build(b, self.repo.root))
        mask = by_id(root, 'rm-water-fade')
        return root, lambda u, v: 255 if mask is None else grey_at(mask.find(f'{{{compose.NS["svg"]}}}image'), u, v)

    def test_water_reaches_a_shore_with_a_line(self):
        """239, 111: a shore drawn as a wall or as the decorator's own line is closed, also when the water ends a few px
        short of it; the open side still fades, and a ripple is no shore."""
        sea = '<path id="sea" class="rm-f-water" d="M220,20 L300,20 L300,120 L220,120 Z"/>'
        shore = '<path id="shore" class="rm-m-detail" d="M{0},15 L{0},125"/>'
        for at, clear in ((300, True), (301.5, True), (306, False)):
            _, grey = self.fade_of(water=sea, landmarks=shore.format(at))
            self.assertEqual(grey(299, 70) == 255, clear, at)
            self.assertLess(grey(260, 20.5), 60)                                 # the north side has no line
        _, grey = self.fade_of(water=sea, landmarks=shore.format(300).replace('detail', 'ripple'))
        self.assertLess(grey(299, 70), 60)
        wall = PLAIN.replace('</g>\n</svg>', '<path id="coast" class="rm-m-wall" d="M220,20 L300,20 L300,120 L220,120"/></g>\n</svg>')
        root, grey = self.fade_of(wall, sea)
        self.assertIsNone(by_id(root, 'rm-water-fade'))                          # a line all round: no fade at all
        root, _ = self.fade_of(wall.replace('"rm-m-wall"', '"rm-m-trail"'), sea)
        self.assertIsNone(by_id(root, 'rm-water-fade'))                          # the side of a covered way is a wall
        _, grey = self.fade_of(water=sea, landmarks=shore.format(300).replace('detail', 'trail'))
        self.assertLess(grey(299, 70), 60)                                       # a dashed line of the decor is none

    WAY = '<g id="context"><path id="way" class="rm-f-floor_{}"{} d="M220,60 L300,60 L300,80 L220,80 Z"/></g>'

    def exit_of(self, under='', walls='', ground='built', share=(None,), theme='town'):
        """The map with a way past the exit of PLAIN's street, whose models say `share`; `walls` more walls."""
        draw = PLAIN.replace('<g id="walls">', self.WAY.format(ground, under) + '<g id="walls">').replace('</g>\n</svg>', walls + '</g>\n</svg>')
        with mock.patch('tools.mapgen.overhead.shares', side_effect=lambda b, w, *a: [v if v is None or isinstance(v, list) else [v, 0.0] for v in share[:len(w)]]):
            return self.fade_of(draw, theme=theme)[0]

    def test_a_wall_that_goes_on_past_a_way_does_not_fade_with_it(self):
        """9/14: the stairs lead along the hall's wall, which has no gap where they have faded out."""
        for to, whole in ((360, True), (300, False)):
            root = self.exit_of(walls=f'<path id="hall" class="rm-m-wall_built" d="M220,60 L{to},60"/>')
            fade = by_id(root, 'rm-way-fade').find(f'{{{compose.NS["svg"]}}}image')
            self.assertLess(grey_at(fade, 298, 70), 5)
            self.assertEqual(grey_at(fade, 298, 60) > 250, whole, to)

    def test_a_way_past_an_exit_has_the_walls_going_on_and_fades_out(self):
        """E-04, Spalose, sixth round: its sides are the walls of the exit going on, one line with them, none across the
        far end or where a wall is drawn; the fill, the lines and the walls beside it fade out at the end, and the
        floor's own walls do not."""
        jambs = ''.join(f'<path id="{i}" class="rm-m-{{0}}" d="M{x},{y} L220,{y}"/>' for i, x, y in (('up', 180, 60), ('low', 180, 80.5)))
        for kind, ground, theme in (('wall_built', 'built', 'town'), ('wall', 'field', 'field')):
            root = self.exit_of(walls=jambs.format(kind), ground=ground, theme=theme)
            self.assertIsNone(by_id(root, 'context.side.0'))                     # no line of their own: no step
            for name, y in (('up', 60), ('low', 80)):
                el = vectors.without(by_id(root, name))
                pts = np.array([p for e in el.iter() if e.get('d') for ring, _ in SR.element_rings(e) for p in ring])
                self.assertGreater(pts[:, 0].max(), 285, name)
                self.assertLess(pts[:, 0].max(), 299.5, name)
                self.assertLess(np.abs(pts[pts[:, 0] > 230][:, 1] - y).max(), 1.0, name)
            for gid in ('terrain.gen.context', 'walls.gen'):
                self.assertEqual(by_id(root, gid).get('mask'), 'url(#rm-way-fade)')
            fade = by_id(root, 'rm-way-fade').find(f'{{{compose.NS["svg"]}}}image')
            self.assertEqual([grey_at(fade, u, 70) for u in (221, 240, 260)], [255] * 3)
            self.assertTrue(30 < grey_at(fade, 285, 60) < 200)
            self.assertLess(grey_at(fade, 299, 70), 5)
            self.assertLess(grey_at(fade, 299, 59), 5)                           # the wall or line beside it
            self.assertEqual(grey_at(fade, 219.5, 59), 255)                      # the street's own wall
        root = self.exit_of(walls='<path id="side" class="rm-m-wall_built" d="M220,60 L300,60"/>')
        self.assertIsNotNone(by_id(root, 'context.side.0'))
        self.assertIsNone(by_id(root, 'context.side.1'))                         # the walled side gets no second line

    def test_a_way_with_walls_drawn_all_round(self):
        """118: no side is left to draw."""
        root = self.exit_of(walls='<path id="round" class="rm-m-wall_built" d="M220,60 L300,60 L300,80 L220,80 Z"/>')
        self.assertIsNone(by_id(root, 'context.side.0'))
        self.assertIsNotNone(by_id(root, 'round'))

    def test_a_covered_way_past_an_exit_is_dashed(self):
        """E-04: what the models say, unless the cartographer says otherwise; without either, what the map had. The walls
        drawn along it are dashed too. The answer stays on the floor of the way."""
        side = '<path id="side" class="rm-m-wall_built" d="M150,60 L300,60"/>'
        cave, gate = [0.9, 0.0, 0.9], [0.9, 0.0, 0.2]                             # E-02: in a cave the floor before the exit is covered as well
        for under, share, want in (('', 0.9, True), ('', 0.3, False), (' data-covered="no"', 0.9, False), (' data-covered="yes"', 0.0, True),
                                   ('', cave, False), ('', gate, True), (' data-covered="yes"', cave, True)):
            root = self.exit_of(under, side, share=[share])
            covered = [e for e in by_id(root, 'walls.gen.hidden') if e.get('id', '').startswith('context.covered')]
            self.assertEqual(len(covered), 2 if want else 0, (under, share))
            self.assertEqual(by_id(root, 'way').get('data-covered'), 'yes' if want else 'no')
            for g in map(vectors.without, covered):
                self.assertEqual(g.get('stroke-opacity'), compose.COVERED_OPACITY)
                self.assertEqual({e.get('class') for e in g}, {'rm-m-wall_built'})
                self.assertTrue(all('stroke-dasharray:' in e.get('style') for e in g))
            x = max(c[0] for e in by_id(root, 'side').iter() if e.get('d') for ring, _ in SR.element_rings(e) for c in ring)
            self.assertLess(x, 222) if want else self.assertGreater(x, 299)
        for near, want in ((301, True), (310, False)):                           # a door of the data at the way is a gate, in a cave too
            with mock.patch('tools.mapgen.overhead.doors', return_value=shapely.box(near, 60, near + 2, 80)):
                self.assertEqual(by_id(self.exit_of('', side, share=[cave]), 'way').get('data-covered'), 'yes' if want else 'no')
        b = self.repo.bundle(PLAIN.replace('<g id="walls">', self.WAY.format('built', '') + '<g id="walls">'), {0: street(lambda x, y: 0 * x)})
        svg = os.path.join(b.zone, 'before.svg')
        drawing = compose.Drawing(b.zone + '/drawing.svg', self.repo.root)
        found, _, _ = compose.ways(drawing, drawing.floors[0], [], b.frame(), TOKENS)
        with mock.patch('tools.mapgen.overhead.shares', return_value=[None]):
            for had in ('yes', 'no'):
                with open(svg, 'w') as fh:
                    fh.write(f'<svg xmlns="http://www.w3.org/2000/svg"><path id="way" data-covered="{had}"/></svg>')
                for el in found[0][1]:
                    el.attrib.pop('data-covered', None)
                self.assertEqual(compose.covered_exits(b, found, drawing, b.frame(), svg), [0.0 if had == 'yes' else None])
            with open(svg, 'w') as fh:
                fh.write('<svg xmlns="http://www.w3.org/2000/svg"><path id="way" data-covered="yes" data-covered-from="30"/></svg>')
            for el in found[0][1]:
                el.attrib.pop('data-covered', None)
            self.assertEqual(compose.covered_exits(b, found, drawing, b.frame(), svg), [30.0])
        for el in found[0][1]:                    # a bridge over drawn water: its own deck is no roof
            el.attrib.pop('data-covered', None)
        with mock.patch('tools.mapgen.overhead.shares', side_effect=lambda b, w, *a: [[1.0, 0.0]] * len(w)):
            self.assertEqual(compose.covered_exits(b, found, drawing, b.frame(), None, shapely.box(0, 0, 512, 512)), [None])
            self.assertEqual(compose.covered_exits(b, found, drawing, b.frame(), None, shapely.box(0, 0, 1, 1)), [0.0])

    def test_a_way_whose_tunnel_begins_later(self):
        """E-04 (249): the sides are drawn on as walls up to where the roof begins, and dashed from there; the floor of the way
        keeps where that is, and says it again without the models."""
        side = '<path id="side" class="rm-m-wall_built" d="M150,60 L300,60"/>'
        spans = lambda root, i: [f([c[0] for e in by_id(root, i).iter() if e.get('d') for ring, _ in SR.element_rings(e) for c in ring]) for f in (min, max)]
        root = self.exit_of('', side, share=[[0.8, 30.0]])
        way = by_id(root, 'way')
        self.assertEqual((way.get('data-covered'), way.get('data-covered-from')), ('yes', '30'))
        self.assertAlmostEqual(spans(root, 'side')[1], 250, delta=2)
        covered = [e.get('id') for e in vectors.without(root).iter() if re.fullmatch(r'context\.covered\.\d+', e.get('id') or '')]
        self.assertEqual(len(covered), 2)
        for i in covered:
            self.assertAlmostEqual(spans(root, i)[0], 250, delta=2)

    def test_a_tint_on_a_way_past_an_exit_fades_with_it(self):
        """33/0: water laid on the floor as a tint ended in a straight edge where floor and shore had faded out."""
        for x, faded in ((290, True), (120, False)):
            b = self.repo.bundle(PLAIN.replace('<g id="walls">', self.WAY.format('built', '') + '<g id="walls">'), {0: street(lambda x, y: 0 * x)},
                                 decor=HEAD + f'<g id="decorations"><path id="tint" class="rm-f-water" d="M{x - 90},62 L{x},62 L{x},78 L{x - 90},78 Z"/></g></svg>')
            with mock.patch('tools.mapgen.overhead.shares', return_value=[None]):
                root = parse(compose.build(b, self.repo.root))
            self.assertEqual(by_id(root, 'tint').get('mask'), 'url(#rm-way-fade)' if faded else None)
            self.assertEqual(by_id(root, 'tint.vec') is not None, faded)                     # the addon has no masks

    def test_treads_on_a_way_past_an_exit_fade_with_it(self):
        """245: they were left standing on the paper. Those on the floor of the same map get no mask."""
        paths = ''.join(f'<path id="tread-{x}" class="rm-m-stair" d="M{x},62 L{x},78"/>' for x in (290, 120))
        b = self.repo.bundle(PLAIN.replace('<g id="walls">', self.WAY.format('built', '') + '<g id="walls">'), {0: street(lambda x, y: 0 * x)},
                             decor=HEAD + f'<g id="stairs">{paths}</g></svg>')
        with mock.patch('tools.mapgen.overhead.shares', return_value=[None]):
            root = parse(compose.build(b, self.repo.root))
        self.assertIsNone(by_id(root, 'steps.gen.stairs').get('mask'))
        for x, faded in ((290, True), (120, False)):
            self.assertEqual(by_id(root, f'tread-{x}').get('mask'), 'url(#rm-way-fade)' if faded else None)
            self.assertEqual(by_id(root, f'tread-{x}.vec') is not None, faded)               # the addon has no masks

    def test_the_treads_of_a_stairwell_stay_whole(self):
        """223/0: the stairs down through the deck have the floor all round them, and lost the middle of each tread; those on a way
        past an exit of the same map still fade."""
        well = 'M60,50 L60,90 L90,90 L90,50 Z'
        draw = PLAIN.replace('L20,120 Z"/></g>', f'L20,120 Z {well}"/></g>')
        draw = draw.replace('<g id="walls">', self.WAY.format('built', '').replace('</g>', f'<path id="well" class="rm-f-floor_built" d="{well}"/></g>')
                            + '<g id="walls"><path id="rail" class="rm-m-wall_built" d="M60,50 L60,90 L90,90 L90,50"/>')
        paths = '<path id="deep" class="rm-m-stair" d="M60,80 L90,80"/><path id="out" class="rm-m-stair" d="M290,62 L290,78"/>'
        b = self.repo.bundle(draw, {0: street(lambda x, y: 0 * x)}, decor=HEAD + f'<g id="stairs">{paths}</g></svg>')
        with mock.patch('tools.mapgen.overhead.shares', return_value=[None, None]):
            root = parse(compose.build(b, self.repo.root))
        fades = [f for f in by_id(root, 'rm-way-fade').iter(f'{{{compose.NS["svg"]}}}image')
                 if float(f.get('x')) <= 75 <= float(f.get('x')) + float(f.get('width'))]
        self.assertLess(min(grey_at(fades[0], 75, v) for v in range(75, 88)), 100)           # its floor does fade
        self.assertEqual([by_id(root, i).get('mask') for i in ('deep', 'out')], [None, 'url(#rm-way-fade)'])
        self.assertIsNone(by_id(root, 'deep.vec'))

    def test_the_sides_of_a_narrow_way_do_not_cross_it(self):
        """104: a way 2 map units wide with a wall on one side only: the other side began on the first one, across the mouth."""
        for walls in ((), ('M100,40 L100,60',), ('M100,40 L100,60', 'M100,62 L100,90')):
            for covered in (None, 0.0, 20.0):
                els = [compose.fragment(f'<path id="w{i}" class="rm-m-wall_built" d="{d}"/>')[0] for i, d in enumerate(walls)]
                drawing = mock.Mock(floors={0: shapely.box(20, 20, 100, 120)}, groups={'walls': els})
                drawing.lines = lambda g: [(e, SR.lines_of(SR.element_rings(e))) for e in drawing.groups.get(g, [])]
                way = compose.fragment('<path id="way" class="rm-f-floor_built"/>')[0]
                sides = [(LineString([(100.6, y), (139, y)]), 0) for y in (60, 62)]
                compose.way_walls(drawing, [(shapely.box(100, 60, 140, 62), [way])], sides, [covered], {'s': 1.0}, False)
                lines = [ln for g in drawing.groups.values() for e in g for ln in SR.lines_of(SR.element_rings(e))]
                middle = LineString([(100.3, 61), (138, 61)])
                self.assertEqual([e.get('data-unreached') for g in drawing.groups.values() for e in g if e not in els], [None] * sum(e not in els for g in drawing.groups.values() for e in g))
                self.assertFalse(any(ln.crosses(middle) or ln.intersects(middle) for ln in lines), (walls, covered, [ln.wkt for ln in lines]))

    def test_both_sides_of_a_narrow_way_nobody_can_reach_are_marked(self):
        """F-03: the wall beside it is marked on one side only; the other side takes the mark though it does not go on from there."""
        wall = compose.fragment('<path id="w" class="rm-m-wall_built" data-unreached="1" d="M100,40 L100,60"/>')[0]
        drawing = mock.Mock(floors={0: shapely.box(20, 20, 100, 120)}, groups={'walls': [wall]})
        drawing.lines = lambda g: [(e, SR.lines_of(SR.element_rings(e))) for e in drawing.groups.get(g, [])]
        way = compose.fragment('<path id="way" class="rm-f-floor_built"/>')[0]
        sides = [(LineString([(100.6, y), (139, y)]), 0) for y in (60, 62)]
        compose.way_walls(drawing, [(shapely.box(100, 60, 140, 62), [way])], sides, [0.0], {'s': 1.0}, False)
        self.assertEqual([e.get('data-unreached') for e in drawing.groups['walls-covered']], ['1', '1'])

    def test_a_covered_way_goes_on_from_its_trails(self):
        """E-08 (61): both sides of a way on paper are trails, though the first one begins at the end of the second's."""
        els = [compose.fragment(f'<path id="{c}" class="rm-m-{c}" d="{d}"/>')[0] for c, d in (('trail', 'M112,59 L102,60.5'), ('wall', 'M106,56 L116,56'))]
        drawing = mock.Mock(floors={0: shapely.box(20, 20, 120, 60)}, groups={'walls': els})
        drawing.lines = lambda g: [(e, SR.lines_of(SR.element_rings(e))) for e in drawing.groups.get(g, [])]
        way = compose.fragment('<path id="way" class="rm-f-paper"/>')[0]
        sides = [(LineString([(x, y), (x, 100)]), 0) for x, y in ((100, 61.8), (102.3, 61.7))]
        compose.way_walls(drawing, [(shapely.box(100, 61, 102.3, 100), [way])], sides, [0.0], {'s': 1.0}, False)
        lines = {(e.get('class'), round(ln.bounds[3])) for g in drawing.groups.values() for e in g for ln in SR.lines_of(SR.element_rings(e))}
        self.assertEqual({c for c, far in lines if far > 90}, {'rm-m-trail'}, lines)

    def test_the_dashed_sides_of_a_way_nobody_can_reach_are_paler(self):
        """F-03 on a way past an exit: the mark on its floor counts for the sides compose draws, that on a wall for the
        side that goes on from it, and a wall people do reach stays strong up to the way (135/0, 185/0)."""
        wall = '<path id="side" class="rm-m-wall_built"%s d="M150,60 L300,60"/>'
        def faded(under, mark):
            root = self.exit_of(under, wall % mark, share=[0.9])
            covered = [e for e in vectors.without(root).iter() if re.fullmatch(r'context\.covered\.\d+', e.get('id') or '')]
            self.assertEqual(len(covered), 2)
            half = lambda e: any(x.get('opacity') == '0.5' for x in (e, *e.iterancestors())) or {x.get('opacity') for x in vectors.without(e).iter() if x.tag.endswith('path')} == {'0.5'}
            return sum(map(half, covered)), half(by_id(root, 'side'))
        no = ' data-unreached="1"'
        self.assertEqual(faded('', ''), (0, False))
        self.assertEqual(faded(no, no), (2, True))
        self.assertEqual(faded('', no), (1, True))
        self.assertEqual(faded(no, '')[1], False)
        self.assertGreaterEqual(faded(no, '')[0], 1)

    def test_dashes_are_fitted_to_their_line(self):
        """Spalose, sixth round: one pattern; every dashed line begins and ends on a dash, and a short one still has two."""
        k, (dash, gap) = 4, TOKENS['dashes']['px']
        for name in ('room_below', 'trail'):
            self.assertEqual(TOKENS['strokes'][name]['dash_px'], [dash, gap])
        for px in (7, 9, 12, 13, 20, 41, 300):
            a, b = (v * k for v in compose.fitted_dash(px / k, TOKENS))
            n = (px + b) / (a + b)
            self.assertAlmostEqual(n, round(n), places=5)
            self.assertGreaterEqual(round(n), 2)
            self.assertAlmostEqual(a / b, dash / gap, places=5)
            if px > 20:
                self.assertAlmostEqual(a, dash, delta=0.8)
        self.assertIsNone(compose.fitted_dash(5 / k, TOKENS))
        a, b = compose.fitted_dash(100 / k, TOKENS, True)
        self.assertAlmostEqual(100 / k / (a + b) % 1, 0, places=5)

    def test_a_wall_under_a_bridge_runs_through_and_a_short_one_is_faint(self):
        """248, the walkway of the guild houses: the covered piece stopped halfway, 5 px long, and read as a fault. It runs
        on to the wall beyond, from edge to edge of the bridge. With no room there for two whole dashes it is one faint line (L-05)."""
        walls = ('<path id="n" class="rm-m-wall_built" d="M100,50 L140,50"/><path id="s" class="rm-m-wall_built" d="M100,53.25 L140,53.25"/>'
                 '<path id="above" class="rm-m-wall_built" d="M120,40 L120,50"/><path id="below" class="rm-m-wall_built" d="M120,54.75 L120,58"/>'
                 '<path id="posts" class="rm-m-wall_built" d="M150,30 L150,45 M170,30 L170,45 M161,30 L161,36.8"/>')
        hidden = '<g id="walls-hidden"><path id="under" class="rm-m-wall_built" d="M120,50 L120,51.25"/>{}</g>'
        lone = '<path id="lone" class="rm-m-wall_built" d="M130,51 L130,51.25"/>'                   # on no wall
        door = '<path id="a" class="rm-m-wall_built" d="M150,37 L158,37"/><path id="b" class="rm-m-wall_built" d="M170,37 L162,37"/>'
        for more, through in (('', 1), (lone, 1), (door, 1)):
            draw = PLAIN.replace('</g>\n</svg>', walls + '</g>' + hidden.format(more) + '</svg>')
            b = self.repo.bundle(draw, {0: street(lambda x, y: 0 * x)})
            root = parse(compose.build(b, self.repo.root))
            self.assertEqual(b.read_json('compose', 'compose.json')['drawn_through'], through)
            part, = by_id(root, 'under')
            (pts, _), = SR.element_rings(part)
            self.assertAlmostEqual(pts[0][1], 50.3, places=2)
            self.assertAlmostEqual(pts[-1][1], 52.95, places=2)
            self.assertIn('stroke-dasharray:none', part.get('style'))
            self.assertIn(f'stroke-opacity:{TOKENS["dashes"]["short"]["opacity"]:g}', part.get('style'))

    def test_short_covered_lines(self):
        """L-05 (43, Spalose, 2026-12-25): under a narrow bridge the wall of a walkway is one short, faint line, the bank of a river is left
        out. A longer one has its dashes, and so has the side of a covered way, however short."""
        hidden = ('<g id="walls-hidden"><path id="walk" class="rm-m-wall" d="M60,40 L62.5,40"/><path id="bank" class="rm-m-wall" d="M60,80 L62.5,80"/>'
                  '<path id="long" class="rm-m-wall" d="M60,84 L64,84"/><path id="way" class="rm-m-trail" d="M60,60 L62.5,60"/>'
                  '<path id="edge" class="rm-m-water_edge" d="M90,40 L92,40"/></g>')
        river = '<path id="river" class="rm-f-water" d="M30,80 L60,80 L60,84 L30,84 Z M62.5,80 L90,80 L90,84 L62.5,84 Z"/>'
        b = self.repo.bundle(PLAIN.replace('</svg>', hidden + '</svg>'), {0: street(lambda x, y: 0 * x)}, decor=decor('', river))
        root = parse(compose.build(b, self.repo.root))
        dashes = {i: [p.get('style').split(';')[0].split(':')[1] for p in by_id(root, i)] for i in ('walk', 'bank', 'long', 'way', 'edge')}
        self.assertEqual([dashes[i] for i in ('walk', 'bank', 'edge')], [['none'], [], []])
        self.assertTrue(all(' ' in dashes[i][0] for i in ('long', 'way')))

    def test_a_hole_is_filled_up_to_its_outline(self):
        """W-11 (213, Spalose, 2026-12-25): a shade of its own over the floor's plain colour, to the middle of the line as it is drawn,
        so that nothing else shows inside; no other closed line is filled."""
        ring = 'M80,50 L90,48 L97,56 L93,66 L82,64 Z'
        walls = f'<path id="hole" data-hole="1" class="rm-m-wall" d="{ring}"/><path id="post" class="rm-m-wall" d="M150,50 L156,50 L156,56 Z"/>'
        for text, cls in ((FIELD, 'rm-f-floor_field'), (PLAIN, 'rm-f-floor_built')):
            b = self.repo.bundle(text.replace('</g>\n</svg>', walls + '</g>\n</svg>'), {0: street(lambda x, y: 0 * x)}, theme='field')
            root = parse(compose.build(b, self.repo.root))
            fill, ground = by_id(root, 'hole.hole'), by_id(root, 'hole.hole.ground')
            self.assertEqual((parent_id(root, 'hole.hole'), parent_id(root, 'hole.hole.ground')), ('shading.gen.holes', 'terrain.gen.holes'))
            self.assertEqual((fill.get('fill'), ground.get('class'), fill.get('d')), (TOKENS['shading']['hole']['colour'], cls, ground.get('d')))
            self.assertIsNone(by_id(root, 'post.hole'))
            self.assertEqual(b.read_json('compose', 'compose.json')['holes'], 1)
            inside = SR.area_of(SR.element_rings(fill))
            ink = shapely.make_valid(SR.area_of(SR.element_rings(by_id(root, 'hole')), True))            # a ring as wide as the line
            within = shapely.union_all([Polygon(g.exterior) for g in shapely.get_parts(ink)]).difference(ink)
            self.assertGreater(within.area, 50)
            self.assertLess(within.difference(inside).area, 1e-6)                    # no gap
            self.assertLess(inside.difference(shapely.union_all([within, ink])).area, 1e-6)          # nor outside

    def test_a_pit_has_its_own_fill_and_leaves_its_island_free(self):
        """W-12 (Spalose, 2026-12-26): a shaft nobody can walk on, over the plain floor colour and with no shading on it; the lift's
        platform in it, a second closed part of the path, stays floor. A line with both marks is a pit, and one left open is said."""
        ring, isle = 'M80,50 L100,50 L100,70 L80,70 Z', 'M87,57 L93,57 L93,63 L87,63 Z'
        walls = (f'<path id="shaft" data-pit="1" class="rm-m-wall_built" d="{ring} {isle}"/>'
                 '<path id="both" data-pit="1" data-hole="1" class="rm-m-wall_built" d="M110,50 L116,50 L116,56 L110,56 Z"/>'
                 '<path id="open" data-pit="1" class="rm-m-wall_built" d="M120,50 L130,50 L130,60 L120,60"/>')
        b = self.repo.bundle(PLAIN.replace('</g>\n</svg>', walls + '</g>\n</svg>'), {0: street(lambda x, y: 0 * x)})
        root = parse(compose.build(b, self.repo.root))
        fill = by_id(root, 'shaft.pit')
        self.assertEqual([parent_id(root, f'shaft.pit{e}') for e in ('.ground', '', '.clear')],
                         ['terrain.gen.holes', 'terrain.gen.holes', 'shading.gen.holes'])
        self.assertEqual((fill.get('class'), by_id(root, 'shaft.pit.clear').get('fill')), ('rm-f-pit', '#ffffff'))
        self.assertAlmostEqual(shapely.make_valid(SR.area_of(SR.element_rings(fill), True)).area, 400 - 36, delta=0.5)
        info = b.read_json('compose', 'compose.json')
        self.assertEqual((info['holes'], info['pits']), (0, 3))
        self.assertIsNone(by_id(root, 'both.hole'))
        self.assertEqual(len(info['hole_problems']), 1)
        self.assertIn('open has data-pit but is not closed', info['hole_problems'][0])

    def test_a_way_that_ends_at_a_pit_fades_out_into_it(self):
        """26/2: a stair down to the edge of a lift's shaft stood pale and hard against the brown; beside a pit, or away from it, it is as before."""
        way = '<g id="context"><path id="stair" class="rm-f-floor_built" d="M220,60 L300,60 L300,80 L220,80 Z"/></g>'
        for name, pit, into in (('end', 'M299,50 L340,50 L340,90 L299,90 Z', True), ('side', 'M230,80 L330,80 L330,110 L230,110 Z', False), ('off', 'M330,50 L340,50 L340,90 L330,90 Z', False)):
            src = PLAIN.replace('<g id="walls">', way + '<g id="walls">').replace('</g>\n</svg>', f'<path id="shaft" data-pit="1" class="rm-m-wall_built" d="{pit}"/></g>\n</svg>')
            b = self.repo.bundle(src, {0: street(lambda x, y: 0 * x)})
            root = parse(compose.build(b, self.repo.root))
            under, floor = by_id(root, 'shaft.pit'), by_id(root, 'terrain.gen.context').get('mask')
            self.assertEqual((parent_id(root, 'shaft.pit') == 'terrain.gen.tone', b.read_json('compose', 'compose.json')['ways_into_pits']), (into, int(into)), name)
            self.assertEqual((floor, by_id(root, 'walls.gen').get('mask')), ('url(#rm-way-fade.floor)' if into else 'url(#rm-way-fade)', 'url(#rm-way-fade)'))
            if into:                                                                 # one shape with the pit: no line where they meet
                self.assertEqual(under.get('d'), by_id(root, 'shaft.pit.ground').get('d'))
                got = shapely.make_valid(SR.area_of(SR.element_rings(under), True))
                self.assertEqual(got.geom_type, 'Polygon')
                self.assertGreater(got.bounds[0], 240)                               # only where the way fades
                self.assertGreater(got.intersection(box(280, 60, 300, 80)).area, 399)
                png = os.path.join(b.zone, 'map.png')
                self.assertGreater(lum(png, 230, 70), lum(png, 296, 70) + 30)
                brown = lum(png, 310, 70)
                self.assertLess(max(lum(png, x / 2, y) for x in range(2 * 294, 2 * 310) for y in (62, 70, 78)), brown + 1.5)      # no pale line at its edge

    def test_a_hole_that_is_not_closed_is_said(self):
        """W-11 (review of #350): an open outline, a mark on a group, on a water's edge and outside the walls; a closed one is fine."""
        ring = 'M80,50 L90,48 L97,56 L93,66 L82,64'
        walls = (f'<path id="open" data-hole="1" class="rm-m-wall" d="{ring}"/><path id="shut" data-hole="1" class="rm-m-wall_built" d="{ring} Z"/>'
                 f'<path id="back" data-hole="1" class="rm-m-wall" d="{ring} L80,50"/><path id="wet" data-hole="1" class="rm-m-water_edge" d="{ring} Z"/>'
                 f'<g id="many" data-hole="1"><path id="one" class="rm-m-wall" d="{ring} Z"/></g>')
        b = self.repo.bundle(PLAIN.replace('</g>\n</svg>', walls + '</g>\n</svg>'), {0: street(lambda x, y: 0 * x)})
        root = parse(compose.build(b, self.repo.root))
        info = b.read_json('compose', 'compose.json')
        said = info['hole_problems']
        self.assertEqual([x.split(' has ')[0] for x in said], ['open', 'wet', 'many'])
        self.assertIn('ends, at 320,200 and 328,256 px, are 57 px apart', said[0])
        self.assertEqual([by_id(root, f'{i}.hole') is not None for i in ('open', 'shut', 'back', 'wet', 'one')], [True, True, True, False, False])
        self.assertEqual(cli.hole_lines(info).count('\n  warning: '), 3)
        self.assertEqual(cli.hole_lines({}), '')

    def test_a_bent_tread_has_its_middle_line_at_the_same_distance(self):
        """F-08, sixth round (236, Beligen Square): the line put between two treads bends where they bend."""
        a = LineString([(339.25, 224), (339.25, 236.5), (333, 242.75), (333, 262.5)])
        b = LineString([(342.25, 221), (342.25, 236.75), (336, 243.25), (336, 262.5)])
        rounded = LineString([(342.25, 221), (342.25, 235.5), (341.6, 237.4), (337, 242.2), (336, 243.8), (336, 262.5)])
        for other in (b, b.reverse(), rounded):
            off, turned = compose.neighbours(a, other)
            self.assertAlmostEqual(off, 3, delta=0.4)
            mid = compose.halfway(a, turned)
            for m in np.linspace(0.15, 1, 60):
                p = mid.interpolate(m, normalized=True)
                self.assertAlmostEqual(p.distance(a), p.distance(other), delta=0.35)
        self.assertEqual(len(compose.halfway(a, b).coords), 4)
        self.assertIsNone(compose.neighbours(a, LineString([(339, 224), (359, 224)])))

    def test_no_stairs_wholly_inside_a_room(self):
        """F-08, sixth round (236, the agency and both warehouses): a flight in a room or a gold building is left out; one
        that leads in or out, and one in the street, stay."""
        room = '<g id="interiors"><path id="shop" class="rm-m-room" d="M110,60 L100,60 L100,30 L150,30 L150,60 L120,60"/></g>'
        lines = lambda x, y, n: ' '.join(f'M{x},{y + 2 * i} L{x + 6},{y + 2 * i}' for i in range(n))
        text = ''.join(f'<path id="{i}" class="rm-m-stair" d="{d}"/>' for i, d in
                       (('in', lines(130, 35, 4)), ('out', lines(112, 55, 5)), ('street', lines(60, 35, 4)), ('both', lines(140, 50, 3) + ' ' + lines(70, 50, 3))))
        b = self.repo.bundle(PLAIN.replace('<g id="walls">', room + '<g id="walls">'), {0: street(lambda x, y: 0 * x)}, decor=decor(text))
        root = parse(compose.build(b, self.repo.root))
        self.assertEqual(b.read_json('compose', 'compose.json')['treads_indoors'], 7)
        self.assertIsNone(by_id(root, 'in'))
        left = {i: len(SR.element_rings(by_id(root, i))) for i in ('out', 'street', 'both')}
        self.assertEqual(left, {'out': 5, 'street': 4, 'both': 3})

    def test_stairs_to_another_map_are_drawn_in_a_room_too(self):
        """F-08 (Akaden, 2026-12-27; 220, the ferry's cabin): a flight wholly inside a room stays when a way to another map
        of the zone begins beside it, not when that way leads out of the zone."""
        room = ('<g id="context"><path id="down" class="rm-f-floor_built" d="M122,44 L130,44 L130,56 L122,56 Z"/></g>'
                '<g id="interiors"><path id="cabin" class="rm-m-room" d="M110,60 L100,60 L100,30 L150,30 L150,60 L120,60"/></g>')
        lines = lambda x, y: ' '.join(f'M{x},{y + 2 * i} L{x + 6},{y + 2 * i}' for i in range(4))
        text = f'<path id="wide" class="rm-m-stair" d="{lines(130, 35)}"/><path id="in" class="rm-m-stair" d="{lines(104, 35)}"/>'
        b = self.repo.bundle(PLAIN.replace('<g id="walls">', room + '<g id="walls">'), {0: street(lambda x, y: 0 * x)}, decor=decor(text))
        root = parse(compose.build(b, self.repo.root))
        self.assertEqual(b.read_json('compose', 'compose.json')['treads_indoors'], 4)
        self.assertIsNone(by_id(root, 'in'))
        self.assertEqual(len(SR.element_rings(by_id(root, 'wide'))), 4)
        b.write_features([{'type': 'Feature', 'id': 'z', 'geometry': shapely.box(123, 45, 129, 47), 'properties': {'kind': 'zone_line'}}],
                         'geometry', 'features.geojson')
        root = parse(compose.build(b, self.repo.root))
        self.assertIsNone(by_id(root, 'wide'))

    def test_stairs_between_two_levels_are_drawn_in_a_room_too(self):
        """F-08 (242/104, the way up into the chamber): a flight wholly inside a room stays where it joins the floors of two
        drawn levels, not where both ends are on one."""
        room = '<g id="interiors"><path id="hall" class="rm-m-room" d="M110,60 L100,60 L100,30 L150,30 L150,60 L120,60"/></g>'
        upper = '<g id="floor-L1"><path id="chamber" class="rm-f-floor_built" d="M130,31 L149,31 L149,43 L130,43 Z"/></g>'
        lines = lambda x, y: ' '.join(f'M{x},{y + 2 * i} L{x + 6},{y + 2 * i}' for i in range(4))
        text = f'<path id="up" class="rm-m-stair" d="{lines(136, 44)}"/><path id="in" class="rm-m-stair" d="{lines(104, 35)}"/>'
        b = self.repo.bundle(PLAIN.replace('<g id="walls">', upper + room + '<g id="walls">'), {0: street(lambda x, y: 0 * x)}, decor=decor(text))
        root = parse(compose.build(b, self.repo.root))
        self.assertIsNone(by_id(root, 'in'))
        self.assertEqual(len(SR.element_rings(by_id(root, 'up'))), 4)

    def test_an_arrow_ends_at_the_outer_line_of_the_grid(self):
        """SPEC 44: shortened, with a whole head, by hand or not. One inside the grid stays as it is."""
        from lxml import etree
        o = {'id': 'x', 'type': 'exit', 'anchor': {'map': [30, 200]}, 'label': {'text': 'Out', 'offset': [20, 20]}}
        fr = {'grid': 2048, 's': 2.0, 'off_x': 0.0, 'off_y': 0.0}
        for gap, length, angle, tip in ((2, 14, 180, 16.0), (2, 9, 180, 17.0), (2, 14, 0, 48.0), (2, 14, 200, None), (9, 10, 180, 16.0), (14, 3, 180, 16.0)):
            svg = D.label_svg({**o, 'arrow': {'gap': gap, 'length': length, 'angle': angle}}, fr, TOKENS, lambda z: '')
            head = [p for ring, _ in SR.element_rings(etree.fromstring(re.search(r'<path class="rm-f-label"[^>]*>', svg)[0])) for p in ring]
            self.assertAlmostEqual(min(x for x, _ in head) if angle else max(x for x, _ in head), tip or 16.0, delta=0.02)
            self.assertGreater(np.ptp([x for x, _ in head]), 4)                # a whole head
        for tip in ((8, 200), (200, 8)):
            u = np.array(tip) - 200
            u = u / np.abs(u).max()
            self.assertEqual(D.past_grid(*tip, *u), 8)
        arrow = '<path id="shaft" class="rm-m-leader" d="M460,100 L500,100"/><path id="head" class="rm-f-label" d="M504,100 L500,98 L500,102 Z"/>'
        dec = decor('', '').replace('<g id="decorations"/>', f'<g id="decorations">{arrow}</g>')
        root = parse(compose.build(self.repo.bundle(PLAIN, {0: street(lambda x, y: np.zeros_like(x))}, decor=dec), self.repo.root))
        self.assertTrue(by_id(root, 'head').get('d').startswith('M496.00,100.00 '))
        self.assertIsNone(by_id(root, 'shaft').get('clip-path'))
        bent = [etree.fromstring(f'<path class="{c}" d="{d}"/>') for c, d in (('rm-m-leader', 'M480,100 L494,100 L500,103'), ('rm-f-label', 'M503.6,104.8 L499,104.8 L501,100.8 Z'))]
        self.assertEqual(compose.hand_arrows({'decorations': bent}), 1)        # a bend at the line
        ends = [np.array(SR.element_rings(e)[0][0]) for e in bent]
        self.assertEqual(ends[1][0].tolist(), [496.0, 101.0])
        self.assertLess(ends[0][:, 0].max(), 496)

    def test_a_hand_drawn_arrow_gets_the_head_of_all(self):
        """123: the second arrow of one label, a leader with a small triangle. A triangle elsewhere stays."""
        deco = ('<g id="decorations"><path id="shaft" class="rm-m-leader" d="M100,100 L110,100"/>'
                '<path id="head" class="rm-f-label" d="M112,100 L110,101.2 L110,98.8 Z"/>'
                '<path id="other" class="rm-f-label" d="M60,100 L58,101.2 L58,98.8 Z"/></g>')
        root = parse(compose.build(self.repo.bundle(PLAIN, {0: street(lambda x, y: 0 * x)}, decor('').replace('<g id="decorations"/>', deco)), self.repo.root))
        head, _ = D.arrow_head(112, 100, 1, 0, 0.75)
        self.assertEqual(by_id(root, 'head').get('d'), head)
        self.assertAlmostEqual(SR.lines_of(SR.element_rings(by_id(root, 'shaft')))[0].length, 8.5, delta=0.02)
        self.assertEqual(len(SR.element_rings(by_id(root, 'other'))[0][0]), 3)

    def test_a_slope_line_is_a_brush_stroke(self):
        """H-03: one filled outline, thin at both ends, at the token's strength, and no wall: no shadow, no split tone."""
        from lxml import etree
        slope = PLAIN.replace('</svg>', '<g id="slopes"><path id="ledge-7" data-name="hill" class="rm-m-slope" d="M60,80 Q100,40 140,80"/></g></svg>')
        h = {0: street(lambda x, y: x / 20)}
        root, _ = self.fade_of(slope, heights=h)
        g = by_id(root, 'ledge-7')
        self.assertEqual((parent_id(root, 'ledge-7'), g.get('opacity'), g.get('data-name')), ('steps.gen.slopes', '0.4', 'hill'))
        (pts, closed), = SR.element_rings(g[0])
        self.assertTrue(closed)
        n = len(pts) // 2
        wide = [math.dist(pts[i], pts[-1 - i]) for i in range(n)]
        self.assertAlmostEqual(max(wide), 0.5, delta=0.02)
        self.assertLess(max(wide[0], wide[-1]), 0.25)
        way = np.degrees(np.unwrap(np.arctan2(*np.diff(np.array(pts[1:n - 1]), axis=0).T[::-1])))
        self.assertLess(np.abs(np.diff(way)).max(), 8)                           # a curve, no corners
        plain, _ = self.fade_of(PLAIN, heights=h)
        for gid in ('shading.gen', 'walls.gen'):
            self.assertEqual(etree.tostring(by_id(root, gid)), etree.tostring(by_id(plain, gid)))

    def test_a_lower_room_is_dashed_only_under_the_upper_one(self):
        """R-04: the parts of the lower outline inside the upper room, whose doors are open, are dashed; the rest is
        solid. A nook elsewhere in the upper outline's element covers nothing between."""
        up = '<path id="up" class="rm-m-detail" d="M50,60 L40,60 L40,30 L90,30 L90,60 L60,60 M150,30 L160,30 L160,40 L150,40"/>'
        low = '<path id="low" data-sub-area="7" class="rm-m-room_below" d="M130,70 L130,45 L70,45 L70,80 L130,80 L130,76"/>'
        for text, dashed in ((up + low, 35.0), (low, 0.0)):
            root, _ = self.fade_of(PLAIN.replace('<g id="walls">', f'<g id="interiors">{text}</g><g id="walls">'))
            g = by_id(root, 'low')
            got = {}
            under = by_id(root, 'thin.walls.gen.interiors')                      # the dashed parts lie under the walls
            for c in (*g.iter(f'{{{compose.NS["svg"]}}}path'), *(under.iter(f'{{{compose.NS["svg"]}}}path') if under is not None else ())):
                got[c.get('class')] = got.get(c.get('class'), 0) + sum(ln.length for ln in SR.lines_of(SR.element_rings(c)))
            self.assertEqual(g.get('data-sub-area'), '7')
            self.assertAlmostEqual(got.get('rm-m-room_below', 0), dashed, delta=0.6)
            self.assertAlmostEqual(sum(got.values()), 184, delta=0.1)            # nothing is lost
        self.assertEqual(list(got), ['rm-m-room'])

    def test_a_lower_room_is_dashed_under_a_street_above(self):
        """R-04 (246): under the floor of a level above the lowest it is dashed like under a room."""
        low = '<path id="low" class="rm-m-room_below" d="M130,70 L130,45 L70,45 L70,80 L130,80 L130,76"/>'
        draw = PLAIN.replace('<g id="walls">', '<g id="floor-L1"><path class="rm-f-floor_built" d="M60,40 L90,40 L90,90 L60,90 Z"/></g>'
                             f'<g id="interiors">{low}</g><g id="walls">')
        over = np.where((grid_xy()[0] >= 60) & (grid_xy()[0] <= 90) & (grid_xy()[1] >= 40) & (grid_xy()[1] <= 90), 10.0, np.nan).astype(np.float32)
        b = self.repo.bundle(draw, {0: street(lambda x, y: 0 * x), 1: over})
        root = parse(compose.build(b, self.repo.root))
        dashed = [ln for e in root.iter() if e.get('class') == 'rm-m-room_below' for ln in SR.lines_of(SR.element_rings(e))]
        self.assertAlmostEqual(sum(ln.length for ln in dashed), 75, delta=2)
        self.assertLess(max(ln.bounds[2] for ln in dashed), 91)
        own = compose.fragment(f'<g>{low}</g>')                                    # the floor it stands on itself is not over it
        compose.place_rooms_below(own[0], {0: shapely.box(200, 20, 300, 100), 1: shapely.box(60, 40, 140, 90)})
        self.assertEqual({e.get('class') for e in own[0].iter() if e.get('d')}, {'rm-m-room'})

    def test_a_gold_building_hides_its_room_and_stairs(self):
        """R-06: the room more than half under gold is left out, one beside it or under a paper shape or a fill with no outline
        stays. The gold lies over floor, walls, rooms and stairs."""
        rooms = ('<g id="interiors"><path id="inn" class="rm-m-room" d="M50,60 L40,60 L40,30 L90,30 L90,60 L60,60"/>'
                 '<path id="shop" class="rm-m-room" d="M110,60 L100,60 L100,30 L150,30 L150,60 L120,60"/></g>')
        for cls, left in (('rm-f-building rm-m-building', ['shop']), ('rm-f-paper rm-m-building', ['inn', 'shop']), ('rm-f-building', ['inn', 'shop'])):
            deco = (f'<g id="landmarks"><path id="gold" class="{cls}" d="M38,33 L110,33 L110,62 L38,62 Z"/></g>'
                    '<g id="stairs"><path id="tread" class="rm-m-stair" d="M50,40 L50,50"/></g>')
            b = self.repo.bundle(PLAIN.replace('<g id="walls">', rooms + '<g id="walls">'), {0: street(lambda x, y: x * 0)},
                                 decor('', POND).replace('<g id="decorations"/>', deco))
            root = parse(compose.build(b, self.repo.root))
            self.assertEqual([e.get('id') for e in by_id(root, 'walls.gen.interiors') if '.joint' not in e.get('id')], left)
            order = [e.get('id') for e in root.iter() if isinstance(e.tag, str)]
            for under in ('terrain.gen', 'walls.gen', 'steps.gen'):
                self.assertLess(order.index(under), order.index('gold'))
            self.assertEqual(b.read_json('compose', 'compose.json')['rooms_under_gold'], ['inn'] * (len(left) == 1))

    def test_paper_shines_through_round_symbols(self):
        """L-06: a mask of half strength on floor, water, tones and fills, on no line."""
        deco = ('<g id="decorations"><use id="oak" href="#rm-tree" x="100" y="60" width="11" height="13"/>'
                '<path id="farm" class="rm-f-vegetation rm-m-decoration" d="M90,50 L130,50 L130,90 L90,90 Z"/></g>')
        b = self.repo.bundle(PLAIN, {0: street(lambda x, y: x / 20)}, decor('', POND).replace('<g id="decorations"/>', deco))
        root = parse(compose.build(b, self.repo.root))
        im = by_id(root, 'rm-halo').find(f'{{{compose.NS["svg"]}}}image')
        self.assertAlmostEqual(grey_at(im, 105.5, 66), 255 * (1 - TOKENS['halo']['strength']), delta=2)
        self.assertEqual(grey_at(im, 60, 60), 255)
        masked = {e.get('id') for e in root.iter() if e.get('mask') == 'url(#rm-halo)'}
        self.assertLessEqual({'terrain.gen.walkable-L0', 'farm.fill'}, masked)
        self.assertFalse([m for m in masked if m.startswith(('walls', 'steps', 'labels', 'grid'))])
        line = by_id(root, 'farm')
        self.assertEqual((line.get('class'), line.get('mask')), ('rm-m-decoration', None))

    def test_a_bridge_past_an_exit_fades_only_past_the_bank(self):
        """235: the bridge to Bastok Mines ends in a wide head at the south bank, and the way goes on from there. Bridge,
        bank and river keep their strength, though the river's shape runs on under the head; the way past it fades out."""
        way = '<g id="context"><path id="way" class="rm-f-floor_built" d="M220,64 L248,64 L248,56 L270,56 L270,64 L290,64 L290,74 L270,74 L270,84 L248,84 L248,74 L220,74 Z"/></g>'
        banks = ('<path id="north" class="rm-m-wall_built" d="M220,64 L248,64 L248,56 L270,56 L270,20"/>'
                 '<path id="south" class="rm-m-wall_built" d="M220,74 L248,74 L248,84 L270,84 L270,120"/>')
        river = '<path id="river" class="rm-f-water" d="M220,20 L270,20 L270,120 L220,120 Z"/>'
        draw = PLAIN.replace('<g id="walls">', way + '<g id="walls">').replace('</g>\n</svg>', banks + '</g>\n</svg>')
        root, water = self.fade_of(draw, river)
        fade = by_id(root, 'rm-way-fade').find(f'{{{compose.NS["svg"]}}}image')
        self.assertEqual([grey_at(fade, *p) for p in ((250, 70), (268, 58), (269.5, 85))], [255] * 3)       # head, corner, bank
        self.assertTrue(30 < grey_at(fade, 279, 69) < 250)
        self.assertLess(grey_at(fade, 289, 69), 5)
        self.assertEqual([water(268, y) for y in (50, 54, 86, 90)], [255] * 4)
        self.assertLess(water(245, 20.5), 60)                                    # its open end fades as before

    def test_a_ledge_along_a_way_is_not_its_exit(self):
        """112: the way to the Uleguerand Range runs along a ledge below it, behind a wall. Counted from there it was too
        short to have sides and a fade."""
        way = '<g id="context"><path id="way" class="rm-f-floor_built" d="M220,60 L228,60 L228,62 L220,62 Z"/></g>'
        ledge = '<path id="ledge" class="rm-f-floor_built" d="M220,62 L224,62 L224,70 L220,70 Z"/>'
        for wall in ('<path id="edge" class="rm-m-wall_built" d="M220,62 L224,62 L224,70"/>', ''):
            draw = PLAIN.replace('<g id="walls">', way + '<g id="walls">').replace('</g>\n</svg>', wall + '</g>\n</svg>').replace(FLOOR, FLOOR + ledge)
            draw = draw.replace(RING, '<path id="wall.out" class="rm-m-wall_built" d="M220,60 L220,20 L20,20 L20,120 L220,120 L220,70"/>')
            root, _ = self.fade_of(draw)
            self.assertEqual(by_id(root, 'rm-way-fade') is not None, bool(wall))
            self.assertEqual(any((e.get('id') or '').startswith(('context.side', 'context.covered')) for e in root.iter()), bool(wall))

    def test_a_way_fades_evenly_beside_a_strip_of_floor(self):
        """220/101: a strip of floor behind the wall along the way was taken for a second place where the way begins. The
        fade then left out the half of the way beside it, and its end had a step."""
        way = '<g id="context"><path id="way" class="rm-f-floor_built" d="M220,60 L229,60 L229,80 L220,80 Z"/></g>'
        strip = '<path id="strip" class="rm-f-floor_built" d="M218,80 L229,80 L229,80.5 L218,80.5 Z"/>'
        wall = '<path id="south" class="rm-m-wall_built" d="M200,80 L240,80"/>'
        draw = PLAIN.replace('<g id="walls">', way + '<g id="walls">').replace('</g>\n</svg>', wall + '</g>\n</svg>')
        draw = draw.replace(RING, '<path id="wall.out" class="rm-m-wall_built" d="M220,60 L220,20 L20,20 L20,120 L220,120 L220,80"/>')
        for more in ('', strip):
            root, _ = self.fade_of(draw.replace(FLOOR, FLOOR + more))
            fade = by_id(root, 'rm-way-fade').find(f'{{{compose.NS["svg"]}}}image')
            for x in (222, 225.5, 228.5):
                top, low = grey_at(fade, x, 64), grey_at(fade, x, 78.5)
                self.assertAlmostEqual(top, low, delta=8, msg=(bool(more), x))
            self.assertLess(grey_at(fade, 228.5, 78.5), 5)
        self.assertEqual([grey_at(fade, x, 80) for x in (222, 225.5, 228.5)], [255] * 3)       # the wall goes on

    def test_a_way_fades_along_its_walls_where_a_hall_lies_behind_one(self):
        """242/0: the stairs run along the wall of a hall. The fade counted from their cut left out a strip beside that wall."""
        way = '<g id="context"><path id="way" class="rm-f-floor_built" d="M220,60 L250,60 L250,68 L220,68 Z"/></g>'
        hall = '<path id="hall" class="rm-f-floor_built" d="M220,68 L260,68 L260,110 L220,110 Z"/>'
        wall = '<path id="between" class="rm-m-wall_built" d="M220,68 L260,68"/>'
        draw = PLAIN.replace('<g id="walls">', way + '<g id="walls">').replace('</g>\n</svg>', wall + '</g>\n</svg>').replace(FLOOR, FLOOR + hall)
        draw = draw.replace(RING, '<path id="wall.out" class="rm-m-wall_built" d="M220,60 L220,20 L20,20 L20,120 L220,120 L220,68"/>')
        b = self.repo.bundle(draw, {0: street(lambda x, y: 0 * x)})
        b.write_json({**b.read_json('frame.json'), 's': 4.0}, 'frame.json')      # that map's scale, about: 2 map units are half a yalm
        fade = by_id(parse(compose.build(b, self.repo.root)), 'rm-way-fade').find(f'{{{compose.NS["svg"]}}}image')
        for x in (242, 248):
            self.assertAlmostEqual(grey_at(fade, x, 64), grey_at(fade, x, 67), delta=25, msg=x)
        self.assertLess(grey_at(fade, 248, 67), 30)
        self.assertEqual(grey_at(fade, 248, 68), 255)                            # the wall goes on

    def test_an_arm_of_a_way_that_a_wall_closes_does_not_fade(self):
        """193/14: past the passage the way forks. The south arm is a dead end with a wall across it and keeps its floor, its sides
        and that wall; the north one leads on and fades."""
        fork = ('<g id="context"><path id="way" class="rm-f-floor_built" d="M220,60 L236,60 L236,30 L290,30 L290,40 L246,40 L246,100 L{0},100 L{0},110 '
                'L236,110 L236,80 L220,80 Z"/></g>')
        end = lambda d: f'<path id="end" class="rm-m-wall_built" d="{d}"/>'
        for x in (290, 300, 276):                                                # the closed arm as long as the open one, longer, shorter
            for d, shut in ((f'M{x},101 L{x},109', True), (f'M240,110 L{x},110 L{x},100 L250,100', True),
                            (f'M240,110 L{x},110', False), (f'M{x},100 L{x + 4},100 L{x + 4},110 L{x},110 Z', False)):      # its side; a pit's edge
                draw = PLAIN.replace('<g id="walls">', fork.format(x) + '<g id="walls">').replace('</g>\n</svg>', end(d) + '</g>\n</svg>')
                root, _ = self.fade_of(draw)
                fade = by_id(root, 'rm-way-fade').find(f'{{{compose.NS["svg"]}}}image')
                if not shut:
                    self.assertLess(grey_at(fade, 289 if x < 290 else x - 1, 35 if x < 290 else 105), 20, (x, d))
                    continue
                self.assertEqual([grey_at(fade, u, 105) for u in (242, 260, x - 1)], [255] * 3, (x, d))
                self.assertEqual(grey_at(fade, x, 105), 255, (x, d))             # the wall itself
                self.assertLess(grey_at(fade, 289, 35), 5, (x, d))
                walls = shapely.union_all([shapely.LineString(ring) for e in by_id(root, 'walls.gen').iter() if e.get('d') and e.get('class') == 'rm-m-wall_built'
                                           for ring, _ in SR.element_rings(e) if len(ring) > 1])
                for y in (100, 110):                                             # its sides go on to that wall
                    self.assertLess(max(walls.distance(shapely.Point(u, y)) for u in np.arange(250, x + 0.5, 1)), 1.1, (x, d, y))

    def test_a_way_whose_only_end_is_closed_does_not_fade(self):
        """223/0: the stairs down end at a wall."""
        root = self.exit_of(walls='<path id="end" class="rm-m-wall_built" d="M300,60 L300,80"/>')
        fade = by_id(root, 'rm-way-fade').find(f'{{{compose.NS["svg"]}}}image')
        self.assertEqual([grey_at(fade, u, 70) for u in (221, 260, 285, 299)], [255] * 4)

    def test_a_room_has_a_floor(self):
        """R-01, F-02: the cartographer draws only its outline, open at its doors; compose lays the floor under all drawn
        floor, through the door to the street. None where the street's own floor is under the room, and none under gold."""
        rooms = ('<g id="interiors"><path id="shop" class="rm-m-room" d="M100,20 L80,20 L80,2 L130,2 L130,20 L110,20"/>'
                 '<path id="below" class="rm-m-room_below" d="M160,20 L150,20 L150,5 L190,5 L190,20 L170,20"/>'
                 '<path id="stall" class="rm-m-room" d="M50,60 L40,60 L40,30 L90,30 L90,60 L60,60"/>'
                 '<path id="nook" class="rm-m-detail" d="M60,2 L70,2"/></g>')
        root, _ = self.fade_of(PLAIN.replace('<g id="walls">', rooms + '<g id="walls">'))
        first = [e.get('id') for e in by_id(root, 'terrain.gen.walkable-L0')]
        self.assertEqual(first[:2], ['shop.floor', 'below.floor'])
        self.assertFalse([i for i in first if i and i.startswith(('stall', 'nook'))])
        floor = by_id(root, 'shop.floor')
        self.assertEqual(floor.get('class'), 'rm-f-floor_built')
        area = SR.area_of([ring for ring in SR.element_rings(floor) if ring[1]])
        self.assertTrue(area.covers(shapely.box(80.1, 2.1, 129.9, 19.9)))
        self.assertTrue(area.covers(shapely.box(100.1, 19.9, 109.9, 20.9)))      # through the door
        self.assertFalse(area.intersects(shapely.box(85, 20.1, 95, 21)))         # not through the wall
        gold = '<path id="gold" class="rm-f-building rm-m-building" d="M78,0 L132,0 L132,22 L78,22 Z"/>'
        root, _ = self.fade_of(PLAIN.replace('<g id="walls">', rooms + '<g id="walls">'), POND, landmarks=gold)
        self.assertIsNone(by_id(root, 'shop.floor'))
        self.assertIsNotNone(by_id(root, 'below.floor'))

    def test_a_passage_between_two_rooms_is_shut_across_its_ends(self):
        """245: two walls of unequal reach; joined nearest first, its floor was cut along a diagonal."""
        el = compose.fragment('<path d="M10,0 L10,20 M20,12 L20,34"/>')[0]
        self.assertAlmostEqual(compose.room_area(el).area, 210, delta=0.1)
        many = [shapely.Point(x, y) for x in range(0, 200, 20) for y in (0, 3)]
        self.assertEqual(sorted(map(sorted, compose.in_pairs(many))), [[i, i + 1] for i in range(0, 20, 2)])

    def test_a_scrap_of_context_is_no_way(self):
        root, _ = self.fade_of(PLAIN.replace('<g id="walls">', '<g id="context"><path class="rm-f-floor_built" '
                                             'd="M220,60 L224,60 L224,80 L220,80 Z"/></g><g id="walls">'))
        self.assertIsNone(by_id(root, 'context.side.0'))
        self.assertIsNone(by_id(root, 'rm-way-fade'))

    def test_a_covered_passage_in_the_land_s_colour(self):
        """240: walkable floor drawn as the game's map draws a passage under rock, with the classes there are. Its sides
        are two dashed lines (Akaden, 2026-12-23), which stay as drawn: dashed by their class, not made uneven."""
        root, _ = self.fade_of(HEAD + '<g id="floor-L0">' + FLOOR + '<path id="passage" class="rm-f-paper" '
                               'd="M220,60 L260,60 L260,80 L220,80 Z"/></g><g id="walls"><path id="rim" '
                               'class="rm-m-trail" d="M220,60 L260,60 M220,80 L260,80"/></g></svg>')
        self.assertEqual((parent_id(root, 'passage'), by_id(root, 'passage').get('class')),
                         ('terrain.gen.walkable-L0', 'rm-f-paper'))
        clip = shapely.Polygon(SR.element_rings(by_id(root, 'rm-clip-tone')[0])[0][0])       # no tone on it
        whole = shapely.Polygon(SR.element_rings(by_id(root, 'rm-clip-floor')[0])[0][0])
        self.assertTrue(whole.contains(shapely.Point(240, 70)))
        self.assertFalse(clip.contains(shapely.Point(240, 70)))
        shaded = [e for e in root.iter() if isinstance(e.tag, str) and e.get('id') in ('tone', 'tone.light')]
        self.assertTrue(shaded)
        self.assertEqual({e.get('clip-path') for e in shaded}, {'url(#rm-clip-tone)'})
        self.assertIsNone(by_id(self.fade_of(PLAIN)[0], 'rm-clip-tone'))
        self.assertEqual((parent_id(root, 'rim'), {c.get('class') for c in by_id(root, 'rim')}), ('thin.walls.gen.L0', {'rm-m-trail'}))
        self.assertEqual([ln.length for c in by_id(root, 'rim') for ln in SR.lines_of(SR.element_rings(c))], [40, 40])

    def test_hide_hook(self):
        self.repo.settings(hidden=['wall.mid', 'house', 'nothing.here'])
        b = self.terraces()
        root = parse(compose.build(b, self.repo.root))
        for i in ('wall.mid', 'house'):
            self.assertEqual(by_id(root, i).get('display'), 'none')
            self.assertEqual(by_id(root, i).get('{urn:remapster}hidden'), '1')
        self.assertIsNone(by_id(root, 'wall.out').get('display'))
        self.assertEqual(b.read_json('compose', 'compose.json')['hidden_missing'], ['nothing.here'])

    def test_hand_work_survives(self):
        """G10: a path in buildings.art, a custom top-level layer, a hand def and the namedview survive, C14N-equal."""
        from lxml import etree
        ns = compose.NS
        b = self.terraces()
        svg = compose.build(b, self.repo.root)
        root = parse(svg)
        art = by_id(root, 'buildings.art')
        etree.SubElement(art, f'{{{ns["svg"]}}}path', id='hand.1', d='M1,1 L5,5', style='stroke:#123')
        sub = etree.SubElement(art, f'{{{ns["svg"]}}}g', id='hand.g')
        etree.SubElement(sub, f'{{{ns["svg"]}}}text', x='3', y='4').text = 'drawn by hand'
        custom = etree.Element(f'{{{ns["svg"]}}}g', {'id': 'my-notes', f'{{{ns["inkscape"]}}}groupmode': 'layer',
                                                    f'{{{ns["inkscape"]}}}label': 'notes'})
        etree.SubElement(custom, f'{{{ns["svg"]}}}circle', cx='10', cy='10', r='2')
        by_id(root, 'water').addnext(custom)
        etree.SubElement(root.find('svg:defs', ns), f'{{{ns["svg"]}}}linearGradient', id='hand-grad')
        root.insert(0, etree.Element(f'{{{ns["sodipodi"]}}}namedview', id='nv', pagecolor='#fff'))
        by_id(root, 'wall.mid').set('d', 'M0,0 L1,1')                           # an edit inside .gen is lost
        etree.ElementTree(root).write(svg, xml_declaration=True, encoding='UTF-8')
        before = {i: etree.tostring(by_id(root, i), method='c14n') for i in ('buildings.art', 'my-notes')}
        for _ in range(2):                                                    # two regenerations from map.svg
            new = edge.off(parse(compose.build(b, self.repo.root)))
            for i, c in before.items():
                self.assertEqual(etree.tostring(by_id(new, i), method='c14n'), c, i)
            layers = [el.get('id') for el in new if compose.is_layer(el)]
            self.assertEqual(layers.index('my-notes'), layers.index('water') + 1)
            self.assertEqual(layers.count('my-notes'), 1)
            self.assertIsNotNone(by_id(new, 'hand-grad'))
            self.assertIsNotNone(new.find('sodipodi:namedview', ns))
            self.assertNotEqual(by_id(new, 'wall.mid').get('d'), 'M0,0 L1,1')
        copied = b.read_json('compose', 'compose.json')['copied']
        self.assertEqual(copied['layers'], ['my-notes'])
        self.assertIn('buildings', copied['art'])

    def ornament_doc(self):
        return {'format': 'remapster-ornaments/1', 'zone': 1, 'map': 1, 'generator': {'client': 'x'},
                'generated': [{'id': 'exit:z1', 'type': 'exit', 'anchor': {'map': [20, 60]}, 'label': {'text': 'Out'},
                               'source': {'kind': 'generated', 'rule': 'exit.zone_line'}},
                              {'id': 'agent:old', 'type': 'place', 'anchor': {'map': [50, 50]},
                               'label': {'text': 'Old'}, 'source': {'kind': 'generated', 'rule': 'mapgen.agent'}}],
                'manual': [], 'overrides': {'exit:z1': {'label': {'text': 'Way out'}}}}

    def test_labels_into_generated(self):
        self.repo.settings()
        self.repo.ornaments(self.ornament_doc())
        labels = [{'id': 'square', 'type': 'place', 'anchor': {'map': [160, 60]},
                   'label': {'text': 'Upper\nTerrace'}, 'note': 'gamemap: printed at (160, 60)'}]
        b = self.terraces(labels=labels)
        root = parse(compose.build(b, self.repo.root))
        with open(self.repo.in_zones('ornaments.json')) as fh:
            doc = json.load(fh)
        self.assertEqual([o['id'] for o in doc['generated']], ['exit:z1', 'agent:square'])
        agent = doc['generated'][1]
        self.assertNotIn('note', agent)
        self.assertEqual(agent['source']['rule'], 'mapgen.agent')
        self.assertEqual(parent_id(root, 'agent:square'), 'labels.text')      # on laid floor, lighter than the paper
        order = [e.get('id') for e in by_id(root, 'labels.gen')]                 # leaders, the glow, the texts
        self.assertEqual(order[-2:], ['labels.glow', 'labels.text'])
        self.assertEqual({e.tag.rpartition('}')[2] for e in by_id(root, 'labels.text')}, {'text'})
        self.assertIsNotNone(by_id(root, 'rm-label-glow'))
        self.assertEqual([t.text for t in by_id(root, 'agent:square')], ['Upper', 'Terrace'])
        self.assertEqual(''.join(by_id(root, 'exit:z1').itertext()), 'Way out')       # override merged
        compose.build(b, self.repo.root)
        with open(self.repo.in_zones('ornaments.json')) as fh:
            self.assertEqual(len(json.load(fh)['generated']), 2)

    def test_a_look_in_the_map_and_in_the_ornament_file(self):
        """SPEC 50: each other strength of glow is a group of its own, every glow under every text; `by_hand` stays in labels.json."""
        self.repo.settings()
        self.repo.ornaments({**self.ornament_doc(), 'generated': []})
        at = {'plain': None, 'none': 0, 'strong': 3, 'faint': 0.5}
        labels = [{'id': i, 'type': 'place', 'by_hand': True, 'anchor': {'map': [160, 60 + 20 * n]}, 'label': {'text': 'Terrace'}, 'note': 'by hand',
                   **({} if glow is None else {'look': {'size': 1.5, 'glow': glow}})} for n, (i, glow) in enumerate(at.items())]
        path = compose.build(self.terraces(labels=labels), self.repo.root)
        svg, data = addon.build(path)[:2]                                            # the addon's files have the size, and no glow
        self.assertNotIn('glow', svg)
        self.assertEqual([t['style']['font-size'] for t in data['labels']], ['9px', '13.5px', '13.5px', '13.5px'])
        root = parse(path)
        self.assertEqual([e.get('id') for e in by_id(root, 'labels.gen')], ['labels.glow', 'labels.glow.2', 'labels.glow.3', 'labels.text', 'labels.text.1',
                                                                            'labels.text.2', 'labels.text.3'])
        self.assertEqual([parent_id(root, f'agent:{i}') for i in at], ['labels.text', 'labels.text.1', 'labels.text.2', 'labels.text.3'])
        most = TOKENS['shading']['label_glow']['opacity']
        self.assertEqual([by_id(root, f'labels.glow{n}').get('opacity') for n in ('', '.2', '.3')], [f'{most:g}', '1', f'{most / 2:g}'])
        with open(self.repo.in_zones('ornaments.json')) as fh:
            made = json.load(fh)['generated']
        self.assertEqual([o.get('look') for o in made], [None, {'size': 1.5, 'glow': 0}, {'size': 1.5, 'glow': 3}, {'size': 1.5, 'glow': 0.5}])
        self.assertFalse([o for o in made if 'by_hand' in o])

    def test_what_a_person_removed_is_not_drawn(self):
        """SPEC 50: no label and no generated exit label whose id is in `removed`; the exit stays in the ornament file."""
        self.repo.settings()
        self.repo.ornaments({**self.ornament_doc(), 'overrides': {}})
        lab = lambda i: {'id': i, 'type': 'place', 'anchor': {'map': [160, 60]}, 'label': {'text': i}}
        b = self.terraces(labels=[lab('here'), lab('gone')])
        with open(self.repo.in_zones('labels.json'), 'w') as fh:
            json.dump({'labels': [lab('here'), lab('gone')], 'removed': [lab('gone'), {'id': 'exit:z1'}]}, fh)
        root = parse(compose.build(b, self.repo.root))
        self.assertEqual([t.get('id') for t in by_id(root, 'labels.gen').iter('{*}text')], ['agent:here'])
        with open(self.repo.in_zones('ornaments.json')) as fh:
            self.assertEqual([o['id'] for o in json.load(fh)['generated']], ['exit:z1', 'agent:here'])

    def test_the_paper_round_a_label_by_its_glow(self):
        """SPEC 50: on darker ground it is the paper round that label alone."""
        at = {'plain': (300, None), 'half': (340, 0.5), 'none': (380, 0), 'more': (420, 2)}
        labels = [{'id': i, 'type': 'place', 'anchor': {'map': [320, y]}, 'label': {'text': 'Mmmmmmmm'}, **({} if g is None else {'look': {'glow': g}})}
                  for i, (y, g) in at.items()]
        dec = decor('', '<path id="lake" class="rm-f-water" d="M230,280 L410,280 L410,440 L230,440 Z"/>')
        root = parse(compose.build(self.repo.bundle(PLAIN, {0: street(lambda x, y: np.zeros(x.shape))}, decor=dec, labels=labels), self.repo.root))
        a = image_of(by_id(root, 'rm-halo').find(f'{{{compose.NS["svg"]}}}image'))[..., 0]
        full = 255 * TOKENS['halo']['strength']
        for i, taken in (('plain', full), ('half', full / 2), ('none', 0), ('more', 255)):
            y = at[i][0]
            self.assertAlmostEqual(255 - int(a[int((y - 8) * 4):int((y + 8) * 4), 1240:1320].min()), taken, delta=2, msg=i)

    GLOWS = ('<g id="decorations"><use id="oak" href="#rm-tree" x="100" y="60" width="11" height="13"/>'
             '<use id="elm" href="#rm-tree" x="100" y="90" width="11" height="13" data-glow="strength:1"/>'
             '<use id="fir" href="#rm-conifer" x="140" y="60" width="8" height="14" data-glow="colour:#ff0000"/>'
             '<use id="down" href="#rm-one-way" x="150" y="90" width="28" height="10"/><use id="up" href="#rm-two-way" x="150" y="105" width="28" height="10" data-glow="width_px:9;colour:#00ff00"/></g>')

    def glowing(self, deco=GLOWS, labels=(), kinds=None):
        b = self.repo.bundle(PLAIN, {0: street(lambda x, y: x / 20)}, decor('', POND).replace('<g id="decorations"/>', deco), labels=list(labels))
        if kinds:
            with open(self.repo.in_zones('labels.json')) as fh:
                doc = json.load(fh)
            with open(self.repo.in_zones('labels.json'), 'w') as fh:
                json.dump({**(doc if isinstance(doc, dict) else {'labels': doc}), 'glow': kinds}, fh)
        path = compose.build(b, self.repo.root)
        return path, parse(path)

    def test_symbols_with_a_glow_of_their_own(self):
        """SPEC 50: another strength is in the same mask; a colour is a sheet of its own under the symbol, and takes nothing from the ground."""
        path, root = self.glowing()
        image = lambda i: by_id(root, i).find(f'{{{compose.NS["svg"]}}}image')
        self.assertAlmostEqual(grey_at(image('rm-halo'), 105.5, 66), 255 * (1 - TOKENS['halo']['strength']), delta=2)
        self.assertAlmostEqual(grey_at(image('rm-halo'), 105.5, 96), 0, delta=2)
        self.assertEqual(grey_at(image('rm-halo'), 144, 67), 255)
        self.assertAlmostEqual(grey_at(image('rm-glow.1'), 144, 67), 255 * TOKENS['halo']['strength'], delta=2)
        sheet = by_id(root, 'glow.1.own')
        self.assertEqual((sheet.get('fill'), sheet.get('mask'), [e.get('id') for e in sheet.itersiblings()][:2], parent_id(root, 'glow.1.own')), ('#ff0000', 'url(#rm-glow.1)', ['glow.1.own.vec', 'fir'], 'decorations.gen.stencils.standing'))

    def test_a_colour_lies_under_every_symbol_that_has_one(self):
        """In each group a sheet of its own, under the first of them: a tree's does not lie over the waterfall that has the same."""
        own = ' data-glow="colour:#ff0000"/>'
        deco = ('<g id="decorations"><use id="fall" href="#rm-waterfall" x="60" y="60" width="16" height="22"' + own + '<use id="oak" href="#rm-tree" x="100" y="60" width="11" height="13"' + own +
                '<use id="elm" href="#rm-tree" x="104" y="64" width="11" height="13" data-glow="width_px:3;colour:#00ff00"/></g>')
        _, root = self.glowing(deco)
        sheets = {e.get('id'): e for e in root.iter('{*}rect') if G.CHOSEN.search(e.get('id') or '')}
        self.assertEqual(len(sheets), 3)
        for i in ('fall', 'oak', 'elm'):
            symbol = by_id(root, i)
            group = [e.get('id') for e in symbol.getparent()]
            here = [g for g in group if g in sheets]
            self.assertEqual(len(here), 1 if i == 'fall' else 2)
            self.assertTrue(all(group.index(g) < group.index(i) for g in here), group)

    def test_arrows_with_a_glow_of_their_own(self):
        """Its strokes are anew from its values, in its own colour, and lie where the usual ones do; the other arrow keeps the usual."""
        _, root = self.glowing()
        light = {u.get('href')[1:] for u in by_id(root, 'steps.gen.light')}
        self.assertEqual(light, {'rm-one-way.light', 'rm-two-way.light.1.own'})
        usual, own = (by_id(root, i)[0] for i in ('rm-one-way.light', 'rm-two-way.light.1.own'))
        self.assertEqual((usual.get('stroke'), 'screen' in usual.get('style')), (None, True))
        self.assertEqual((own.get('class'), own.get('stroke'), own.get('style'), own[0].get('stroke-width')), ('rm-glow', '#00ff00', None, '18'))

    def test_one_glow_for_all_of_a_kind(self):
        """`glow` of labels.json; what one thing has of its own counts before it, value by value."""
        lab = lambda i, y, **more: {'id': i, 'type': 'place', 'anchor': {'map': [320, y]}, 'label': {'text': 'Mm'}, **more}
        _, root = self.glowing(labels=[lab('a', 300), lab('b', 360, look={'glow': {'strength': 1}}), lab('c', 420, type='region')],
                               kinds={'red-arrow': {'width_px': 6}, 'tree': {'strength': 0}, 'place': {'width_px': 3}})
        glow = {i: by_id(root, i).get('data-glow') for i in ('oak', 'elm', 'fir', 'down', 'up')}
        self.assertEqual(glow, {'oak': 'strength:0', 'elm': 'strength:1', 'fir': 'colour:#ff0000', 'down': 'width_px:6', 'up': 'width_px:9;colour:#00ff00'})
        self.assertEqual(grey_at(by_id(root, 'rm-halo').find(f'{{{compose.NS["svg"]}}}image'), 105.5, 66), 255)
        self.assertEqual({u.get('href')[1:] for u in by_id(root, 'steps.gen.light')}, {'rm-one-way.light.1', 'rm-two-way.light.1.own'})
        self.assertEqual([parent_id(root, f'agent:{i}') for i in 'abc'], ['labels.text.1', 'labels.text.2', 'labels.text'])
        self.assertEqual(by_id(root, 'labels.glow.2').get('opacity'), '1')

    def test_a_label_with_a_glow_of_its_own_colour(self):
        """It covers what is under it, on paper and on darker ground, where paper shows round the others."""
        lab = lambda i, x, y: {'id': i, 'type': 'place', 'anchor': {'map': [x, y]}, 'label': {'text': 'Mmmmmm'}, 'look': {'glow': {'colour': '#0000ff', 'softness': 0}}}
        lake = '<path id="lake" class="rm-f-water" d="M230,280 L410,280 L410,440 L230,440 Z"/>'
        b = self.repo.bundle(PLAIN, {0: street(lambda x, y: np.zeros(x.shape))}, decor=decor('', lake), labels=[lab('dry', 320, 480), lab('wet', 320, 360)])
        path = compose.build(b, self.repo.root)
        root = parse(path)
        self.assertEqual([e.get('id') for e in by_id(root, 'labels.gen')], ['labels.glow.1', 'labels.on-tint.1', 'labels.glow.2', 'labels.text.2'])
        for n in (1, 2):
            filt = by_id(root, f'rm-label-glow.{n}.own')
            self.assertEqual((filt.find('{*}feFlood').get('flood-color'), filt.find('{*}feGaussianBlur'), by_id(root, f'labels.glow.{n}').get('style')), ('#0000ff', None, None))
            use = by_id(root, f'labels.glow.{n}')              # it grows by a line round the letters: round at the corners
            self.assertEqual((use.get('stroke-linejoin'), filt.find('{*}feMorphology')), ('round', None))
            self.assertAlmostEqual(float(use.get('stroke-width')) * 4, 2 * G.usual(TOKENS)['paper' if n == 1 else 'label']['width_px'], delta=.01)
        self.assertIsNone(by_id(root, 'rm-halo'))
        self.assertEqual({t['id']: t['on_tint'] for t in addon.build(path)[1]['labels']}, {'agent:dry': False, 'agent:wet': True})

    def test_the_addon_has_the_glow_round_symbols_in_its_own_colour(self):
        """No picture and no filter is left; a colour that an editor chose is no theme's to change, and is not said to lack a name."""
        path, _ = self.glowing()
        svg, _, without = addon.built(path)
        root = etree.fromstring(svg)
        self.assertEqual({e.get('fill') for e in root.iter('{*}g') if e.get('fill') == '#ff0000'}, {'#ff0000'})
        self.assertIn('stroke="#00ff00"', svg)
        self.assertFalse([c for _, c in without if c in ('#ff0000', '#00ff00')])

    def test_a_theme_changes_the_usual_glow_and_no_chosen_colour(self):
        from tools.mapgen import paper
        _, root = self.glowing()
        chosen = {e.get('id') for e in root.iter() if isinstance(e.tag, str) and (e.get('id') or '').endswith(G.OWN)}
        self.assertEqual(chosen, {'glow.1.own', 'rm-two-way.light.1.own'})
        paper.recolour(root, paper.Theme(TOKENS, next(n for n in paper.themes(TOKENS) if n != paper.DEFAULT)), chosen)
        self.assertEqual((by_id(root, 'glow.1.own').get('fill'), by_id(root, 'rm-two-way.light.1.own')[0].get('stroke')), ('#ff0000', '#00ff00'))

    def test_a_label_on_darker_ground_has_a_mask_and_one_on_paper_a_glow(self):
        """N-09: a mask on what is darker than the paper, a glow on paper and what is lighter. Never both; gold glows."""
        at = {'paper': (400, 300), 'gold': (400, 200), 'water': (320, 420), 'floor': (120, 70), 'mostly-floor': (205, 100), 'mostly-paper': (238, 40), 'ground': (60, 440)}
        labels = [{'id': i, 'type': 'place', 'anchor': {'map': list(p)}, 'label': {'text': 'Mmmmmmmm'}, 'note': 'brief: x'} for i, p in at.items()]
        self.repo.settings()
        self.repo.ornaments({**self.ornament_doc(), 'generated': []})
        dec = decor('', '<path id="lake" class="rm-f-water" d="M260,390 L400,390 L400,450 L260,450 Z"/>'
                    '<path id="meadow" class="rm-f-floor_field" d="M30,420 L130,420 L130,460 L30,460 Z"/>').replace(
            '<g id="landmarks"/>', '<g id="landmarks"><path id="hall" class="rm-f-building" d="M350,180 L450,180 L450,220 L350,220 Z"/></g>')
        b = self.repo.bundle(PLAIN, {0: street(lambda x, y: np.zeros(x.shape))}, decor=dec, labels=labels)
        root = parse(compose.build(b, self.repo.root))
        for i in at:
            on = 'labels.on-tint' if i in ('water', 'ground') else 'labels.text'
            self.assertEqual(parent_id(root, f'agent:{i}'), on, i)
        self.assertEqual(by_id(root, 'labels.glow').get('href'), '#labels.text')
        im = by_id(root, 'rm-halo').find(f'{{{compose.NS["svg"]}}}image')
        a = image_of(im)[..., 0]
        least = lambda p: a[int((p[1] - 8) * 4):int((p[1] + 8) * 4), int((p[0] - 12) * 4):int((p[0] + 12) * 4)].min()
        self.assertAlmostEqual(int(least(at['water'])), 255 * (1 - TOKENS['halo']['strength']), delta=2)
        self.assertEqual((least(at['paper']), least(at['gold'])), (255, 255))
        self.assertFalse([e.get('id') for e in root.iter() if e.get('mask') == 'url(#rm-halo)' and (e.get('id') or '').startswith(('labels', 'walls'))])

    def test_exit_labels_from_labels_json(self):
        """Plan E: the decorator places the exit labels. An exit entry of labels.json (the generated id) replaces the
        generated ornament, which is drawn once, where the decorator put it; generated exits it does not give stay, and
        so do the passage stubs."""
        self.repo.settings()
        doc = self.ornament_doc()
        doc['generated'] += [
            {'id': 'exit.zone_line:z2', 'type': 'exit', 'anchor': {'map': [200, 60]}, 'label': {'text': 'East'},
             'source': {'kind': 'generated', 'rule': 'exit.zone_line'}},
            {'id': 'exit.passage_stub:z1', 'type': 'passage_stub', 'anchor': {'map': [20, 60]}, 'angle': 180,
             'source': {'kind': 'generated', 'rule': 'exit.passage_stub'}}]
        doc['overrides'] = {}
        self.repo.ornaments(doc)
        exits = {'exits': [o for o in doc['generated'] if o['type'] == 'exit']}
        seeded, added = compose.exit_labels({'units': 'px', 'labels': []}, exits)
        self.assertEqual(added, ['exit:z1', 'exit.zone_line:z2'])
        self.assertEqual(compose.exit_labels(seeded, exits)[1], [])                  # seeded once
        moved = seeded['labels'][0]
        self.assertEqual(moved['type'], 'exit')
        self.assertNotIn('source', moved)
        self.assertIn('note', moved)
        moved['label']['offset'] = [30, -20]                                         # the decorator moves one
        b = self.terraces(labels=[moved])
        root = parse(compose.build(b, self.repo.root))
        texts = root.findall('.//{http://www.w3.org/2000/svg}text[@id="exit:z1"]')
        self.assertEqual(len(texts), 1)
        self.assertEqual(texts[0].find('{http://www.w3.org/2000/svg}tspan').get('x'), '50.00')
        with open(self.repo.in_zones('ornaments.json')) as fh:
            gen = {o['id']: o for o in json.load(fh)['generated']}
        self.assertEqual(sorted(gen), ['exit.passage_stub:z1', 'exit.zone_line:z2', 'exit:z1'])
        self.assertEqual(gen['exit:z1'], doc['generated'][0])                        # the file keeps the original
        self.assertIsNotNone(by_id(root, 'exit.zone_line:z2'))

    def test_a_lost_exit_label_is_drawn_and_seeded_again(self):
        """A final compose keeps the generated exits in the ornament file and its bundle copy, so an exit the decorator
        later drops from labels.json is drawn as generated and seeded again, with no run of the features stage."""
        from tools.mapgen import sandbox
        self.repo.settings()
        doc = self.ornament_doc()
        doc['overrides'] = {}
        self.repo.ornaments(doc)
        b = self.terraces()
        path = self.repo.in_zones('ornaments.json')

        def x_of(labels):
            root = parse(compose.build(self.terraces(labels=labels), self.repo.root))
            texts = root.findall('.//{http://www.w3.org/2000/svg}text[@id="exit:z1"]')
            self.assertEqual(len(texts), 1)
            with open(path) as fh:
                stored = json.load(fh)
            self.assertEqual(b.read_json('ornaments.json')['generated'], stored['generated'])
            ids = [o['id'] for o in stored['generated']]
            self.assertEqual(len(ids), len(set(ids)))                                # validate.py: ids are unique
            self.assertEqual([o['id'] for o in sandbox.exits_doc(b, self.repo.root)['exits']], ['exit:z1'])
            return float(texts[0].find('{http://www.w3.org/2000/svg}tspan').get('x'))

        seeded, added = compose.exit_labels({'labels': []}, sandbox.exits_doc(b, self.repo.root))
        self.assertEqual(added, ['exit:z1'])
        seeded['labels'][0]['label']['offset'] = [30, -20]
        for _ in range(2):                                                           # a second compose changes nothing
            self.assertEqual(x_of(seeded['labels']), 50)
        self.assertEqual(x_of([]), 20)                                               # dropped: the generated one draws
        again, added = compose.exit_labels({'labels': []}, sandbox.exits_doc(b, self.repo.root))
        self.assertEqual(added, ['exit:z1'])
        self.assertNotIn('offset', again['labels'][0]['label'])
        self.assertEqual(x_of(again['labels']), 20)

    def test_no_labels(self):
        """The walkable drawing step: no label at all, exits included, and the ornament file untouched."""
        self.repo.settings()
        self.repo.ornaments(self.ornament_doc())
        path = self.repo.in_zones('ornaments.json')
        with open(path) as fh:
            before = fh.read()
        labels = [{'id': 'square', 'type': 'place', 'anchor': {'map': [160, 60]}, 'label': {'text': 'Sq'},
                   'note': 'brief'}]
        root = parse(compose.build(self.terraces(labels=labels), self.repo.root, labels=False))
        self.assertEqual(len(by_id(root, 'labels.gen')), 0)
        with open(path) as fh:
            self.assertEqual(fh.read(), before)

    def test_preview_writes_only_the_preview(self):
        self.repo.settings(hidden=['wall.mid'])
        self.repo.ornaments(self.ornament_doc())
        orn = self.repo.in_zones('ornaments.json')
        with open(orn) as fh:
            before = fh.read()
        b0 = Bundle(KEY, repo=self.repo.root)
        out = os.path.join(b0.root, 'agent-in', 'out')
        b = self.repo.bundle(TERRACES, {0: street(lambda x, y: np.where(x < 120, 0.0, 6.0)), 1: walkway()},
                             labels=[{'id': 'sq', 'type': 'place', 'anchor': {'map': [160, 60]},
                                      'label': {'text': 'Sq'}, 'note': 'brief'}], folder=out)
        png = compose.build(b, self.repo.root, preview=True, png_size=1024)
        self.assertEqual(png, os.path.join(b.root, 'agent-in', 'preview', 'map.png'))
        self.assertEqual(Image.open(png).size, (1024, 1024))
        self.assertFalse(os.path.exists(os.path.join(b.zone, 'map.svg')))
        self.assertFalse(os.path.exists(os.path.join(b.zone, 'map.png')))
        with open(orn) as fh:
            self.assertEqual(fh.read(), before)

    def test_structure_errors_stop_compose(self):
        b = self.repo.bundle(PLAIN.replace('<g id="walls">', '<g id="walls"><image href="x.png"/>'),
                             {0: street(lambda x, y: np.zeros(x.shape))})
        with self.assertRaises(SystemExit):
            compose.build(b, self.repo.root)
        with open(b.path('log.txt')) as fh:                     # a failed compose has its line too (236)
            self.assertRegex(fh.read().splitlines()[-1], r' compose [\d.]+s failed="[^"]*not a valid drawing')

    def test_no_drawing_no_map(self):
        b = Bundle(KEY, repo=self.repo.root)
        b.write_json(soup.frame(), 'frame.json')
        self.assertIsNone(compose.build(b, self.repo.root))


class NoGameTests(unittest.TestCase):
    def test_compose_needs_no_game(self):
        """The map editor runs on computers without the game."""
        from tools.gatherers import dat
        from tools.mapgen import cli
        with TempRepo() as repo, mock.patch.object(dat, 'DEFAULT_ROOT', None), \
                mock.patch.object(compose, 'build', return_value=None) as build:
            repo.bundle(drawing='<svg xmlns="http://www.w3.org/2000/svg"/>', heights={})
            self.addCleanup(os.chdir, os.getcwd())
            os.chdir(repo.root)
            self.assertEqual(cli.main(['compose', KEY]), 0)
            os.chdir(REPO)
        build.assert_called_once()


@unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
class ShadingTests(unittest.TestCase):
    """The shading a compose keeps in the map's cache: taken again for the same inputs only, and a lost, damaged or
    half-written file costs time and nothing else."""

    def setUp(self):
        self.repo = TempRepo().__enter__()
        self.addCleanup(self.repo.__exit__)
        self.b = self.repo.bundle(FIELD, {0: street(lambda x, y: np.where(y < 70, 6.0, 0.0))}, theme='field')
        self.made = mock.patch.object(compose, 'heights_of', side_effect=compose.heights_of)
        self.heights_of = self.made.start()
        self.addCleanup(self.made.stop)

    def compose(self, **kw):
        """(map.svg's bytes, whether the shading was worked out)."""
        n = self.heights_of.call_count
        with open(compose.build(self.b, self.repo.root, **kw), 'rb') as fh:
            return fh.read(), self.heights_of.call_count > n

    def kept(self):
        return glob.glob(os.path.join(self.b.cache, compose.SHADED, '*'))

    def key(self, **kw):
        args = {'bundle': self.b, 'src': os.path.join(self.b.zone, 'drawing.svg'), 'frame': self.b.frame(),
                'tokens': compose.load_tokens(self.repo.root), 'preview': False, 'repo': self.repo.root, **kw}
        return compose.shading_key(**args)

    def test_the_same_drawing_takes_it_from_the_cache(self):
        first, made = self.compose()
        self.assertTrue(made)
        again, made = self.compose()
        self.assertFalse(made)
        self.assertEqual(again, first)
        self.assertIn(b'id="ground.edge"', again)
        self.assertIn(b'id="drops"', again)
        with open(self.b.path('log.txt')) as fh:
            self.assertEqual([' shading=kept' in ln for ln in fh.read().splitlines()], [False, True])

    def test_other_decor_takes_it_from_the_cache(self):
        self.compose()
        with open(os.path.join(self.b.zone, 'decor.svg'), 'w') as fh:
            fh.write(GATE_FLIGHT)
        self.assertFalse(self.compose()[1])

    def test_a_changed_drawing_is_a_miss(self):
        self.compose()
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:
            fh.write(FIELD.replace('M20,20 L220,20', 'M24,20 L220,20'))
        self.assertTrue(self.compose()[1])

    def test_a_changed_height_map_is_a_miss(self):
        self.compose()
        imgio.write_height(self.b.zone, 'heightmap.L0', street(lambda x, y: np.where(y < 70, 5.0, 0.0)), {'level': 0})
        self.assertTrue(self.compose()[1])

    def test_a_new_height_map_is_a_miss(self):
        before = self.key()
        imgio.write_height(self.b.zone, 'heightmap.L1', walkway(), {'level': 1})       # under_upper reads every level
        self.assertNotEqual(self.key(), before)

    def test_a_changed_frame_is_a_miss(self):
        self.compose()
        fr = self.b.frame()
        fr['s'] = 1.5
        self.b.write_json(fr, 'frame.json')
        self.assertTrue(self.compose()[1])

    def test_the_preview_flag_is_a_miss(self):
        self.assertNotEqual(self.key(preview=True), self.key())

    def test_changed_tokens_are_a_miss(self):
        """In the file, which the drawing's stencils are read from too, and as loaded."""
        before = self.key()
        style = os.path.join(self.repo.root, 'assets', 'style')
        os.remove(os.path.join(self.repo.root, 'assets'))
        shutil.copytree(os.path.join(REPO, 'assets', 'style'), style)
        self.assertEqual(self.key(), before)
        with open(os.path.join(style, 'tokens.json'), 'a') as fh:
            fh.write('\n')
        self.assertNotEqual(self.key(), before)
        tokens = compose.load_tokens(REPO)
        tokens['ground_edge']['width_px'] = 50
        self.assertNotEqual(self.key(tokens=tokens), self.key())

    def test_changed_code_is_a_miss(self):
        """compose.py, a module it imports (and one that imports), relief.py: each changes the key."""
        code = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, code)
        for p in glob.glob(os.path.join(compose.CODE, '*.py')):
            shutil.copy(p, code)
        with mock.patch.object(compose, 'CODE', code):
            compose.shading_code.cache_clear()
            self.addCleanup(compose.shading_code.cache_clear)
            keys = [self.key()]
            for name in ('compose.py', 'tone.py', 'layout.py', 'relief.py'):
                with open(os.path.join(code, name), 'a') as fh:
                    fh.write('\n# changed\n')
                compose.shading_code.cache_clear()
                keys.append(self.key())
            self.assertEqual(len(set(keys)), len(keys))

    def test_a_damaged_or_half_written_file_is_composed_afresh(self):
        want, _ = self.compose()
        path, = self.kept()
        with open(path, 'rb') as fh:
            whole = fh.read()
        for bad in (whole[:len(whole) // 2], b'', b'not a pickle', whole[:-1], pickle.dumps(('other', 1))):
            with self.subTest(size=len(bad)):
                with open(path, 'wb') as fh:
                    fh.write(bad)
                with self.assertLogs('mapgen', 'WARNING'):
                    got, made = self.compose()
                self.assertTrue(made)
                self.assertEqual(got, want)
                with open(path, 'rb') as fh:
                    self.assertEqual(fh.read(), whole)                       # written again whole

    def test_a_write_that_dies_leaves_no_file(self):
        """It writes to a temporary name and renames it: a compose that dies while writing leaves nothing behind, and
        the next one works the shading out again."""
        def dies(obj, fh, protocol=None):
            fh.write(pickle.dumps(obj)[:100])
            raise OSError(28, 'No space left on device')
        with mock.patch.object(compose.pickle, 'dump', dies), self.assertLogs('mapgen', 'WARNING'):
            want, made = self.compose()
        self.assertTrue(made)
        self.assertEqual(self.kept(), [])
        got, made = self.compose()
        self.assertTrue(made)
        self.assertEqual(got, want)
        self.assertEqual(len(self.kept()), 1)
        self.assertFalse(self.compose()[1])

    def test_two_writers_at_once_leave_a_whole_file(self):
        """Two composes write the same key at the same time, each half-way when the other starts: the file is one
        of theirs, whole, and no temporary file is left."""
        import threading
        self.compose()
        path, = self.kept()
        with open(path, 'rb') as fh:
            got = pickle.load(fh)
        os.remove(path)
        both, seen = threading.Barrier(2), []

        def slow(obj, fh, protocol=None):
            data = pickle.dumps(obj, protocol)
            fh.write(data[:len(data) // 2])
            both.wait(10)
            seen.append(compose.kept_shading(path))                        # each half-way: no file there yet
            fh.write(data[len(data) // 2:])
            both.wait(10)
        with mock.patch.object(compose.pickle, 'dump', slow):
            folder = os.path.dirname(path)
            runs = [threading.Thread(target=compose.keep_shading, args=(folder, path, got)) for _ in range(2)]
            for t in runs:
                t.start()
            for t in runs:
                t.join()
        self.assertEqual(seen, [None, None])
        self.assertEqual(self.kept(), [path])
        self.assertIsNotNone(compose.kept_shading(path))

    def test_the_newest_few_are_kept(self):
        folder = os.path.join(self.b.cache, compose.SHADED)
        for i in range(compose.SHADED_KEEP + 2):
            compose.keep_shading(folder, os.path.join(folder, f'k{i}.pkl'), ('x', i))
            os.utime(os.path.join(folder, f'k{i}.pkl'), (i, i))
        compose.keep_shading(folder, os.path.join(folder, 'last.pkl'), ('x', 9))
        self.assertEqual(sorted(os.path.basename(p) for p in self.kept()),
                         ['k3.pkl', 'k4.pkl', 'k5.pkl', 'last.pkl'])


def committed(sha, folder, names):
    """Copies of zones/ files as commit `sha` holds them, into a temp dir, or None when this clone lacks them."""
    out = tempfile.mkdtemp()
    try:
        for name in names:
            data = subprocess.run(['git', 'show', f'{sha}:{folder}/{name}'], cwd=REPO, check=True,
                                  capture_output=True).stdout
            with open(os.path.join(out, name), 'wb') as fh:
                fh.write(data)
    except (OSError, subprocess.CalledProcessError):
        shutil.rmtree(out)
        return None
    return out


class SideTests(unittest.TestCase):
    """The two steps of compose.tone that work inside a region stay on their side of a drawn wall."""
    def setUp(self):
        self.wall = np.zeros((20, 30), bool)
        self.wall[:15, 10] = True                # open at its lower end: both sides are one region

    def test_nearest_side(self):
        known = np.zeros(self.wall.shape, bool)
        known[:, :3] = known[:, 12:] = True
        a = np.where(np.arange(30) < 10, 1.0, 9.0) * np.ones((20, 1))
        a[~known] = np.nan
        every = np.ones(self.wall.shape, bool)
        self.assertEqual(compose.nearest(a, known)[5, 8], 9)                     # across the wall
        got = compose.nearest_side(a, known, every, self.wall)
        self.assertTrue((got[:8, :10] == 1).all())
        self.assertTrue((got[:8, 11:] == 9).all())                               # further down, round the open end
        self.assertTrue(np.isfinite(got).all())
        shut = np.zeros(self.wall.shape, bool)
        shut[:, 10] = True
        only = known & (np.arange(30) > 10)                                      # nothing known on the left: as before
        a[:, :10] = np.nan
        self.assertTrue((compose.nearest_side(a, only, every, shut) == 9).all())

    def test_a_strip_shut_in_by_walls(self):
        """All of it is beside a wall, so none of its heights are clear: it keeps its own, not those across the wall."""
        walls = np.zeros((20, 30), bool)
        walls[:, [10, 14]] = True
        a = np.zeros((20, 30))
        a[:, 11:14] = 6
        a[5, 12] = np.nan                                                        # a hole in it
        known = np.ones(a.shape, bool)
        known[:, 9:16] = False
        got = compose.nearest_side(a, known, np.ones(a.shape, bool), walls)
        self.assertTrue((got[:, 11:14] == 6).all())
        self.assertTrue((got[:, :10] == 0).all())

    def test_a_sliver_beside_a_wall_takes_the_wall_s_other_side(self):
        """Between a region's edge and its wall line: a pixel or two whose heights bleed in from beyond the wall."""
        walls = np.zeros((20, 30), bool)
        walls[:, 10] = True
        a = np.where(np.arange(30) < 10, 0.0, 6.0) * np.ones((20, 1))
        within = np.arange(30) >= 8
        known = (np.arange(30) >= 13) * np.ones((20, 1), bool)
        got = compose.nearest_side(a, known, within * np.ones((20, 1), bool), walls)
        self.assertTrue((got[:, 8:] == 6).all())

    def test_small_patches_join_their_own_side(self):
        h = np.where(np.arange(30) < 10, 0.0, 6.0) * np.ones((20, 1))
        h[2:12, 8:10] = 6.2                                                      # the walkway's height, outside its ledge
        bands = np.round(h / 2).astype(int)
        mask = np.ones(h.shape, bool)
        self.assertEqual(compose.level_low_raises(bands, h, mask, 40)[5, 8], 3)
        got = compose.level_low_raises(bands, h, mask, 40, self.wall)
        self.assertTrue((got[:15, :10] == 0).all())
        self.assertTrue((got[:15, 11:] == 3).all())


class BareTests(unittest.TestCase):
    """What stands on the floor and is none stays out of the heights: roofs past a room's outline, loose things."""
    Y = 1.0                                                                      # yalm per map unit; 2 px each at SIZE

    def bare(self, h, drawing=PLAIN):
        with tempfile.TemporaryDirectory() as d:
            imgio.write_height(d, 'heightmap.L0', h, {'level': 0})
            with open(os.path.join(d, 'drawing.svg'), 'w') as fh:
                fh.write(drawing)
            dr = compose.Drawing(os.path.join(d, 'drawing.svg'), REPO)
            hs = compose.Heights(d, [0], 5)
        lines = [ln for ls in compose.walls_index(dr, self.Y).values() if ls and not isinstance(ls[0], tuple) for ln in ls]
        return hs.bare(dr, lines, 1.0, self.Y), hs

    def test_a_loose_beam_goes_and_a_ledge_with_a_line_stays(self):
        def beam(x, y):
            return np.where((abs(x - 100) < 12) & (abs(y - 70) < 1), 4.0, 0.0)
        n, hs = self.bare(street(beam))
        self.assertGreater(n['loose'], 100)
        self.assertLess(abs(hs.at(0, 100, 70)), 0.1)
        self.assertLess(np.nanmax(hs.h[0]), 0.1)
        lined = PLAIN.replace('</g>\n</svg>', '<path id="kerb" class="rm-m-wall_built" d="M88,71 L112,71"/></g>\n</svg>')
        n, hs = self.bare(street(beam), lined)
        self.assertEqual((n['loose'], round(hs.at(0, 100, 70))), (0, 4))

    def test_large_or_wide_heights_stay(self):
        for half, reach in ((8, 8), (60, 1)):                                    # a mound, a long wall top
            h = street(lambda x, y: np.where((abs(x - 100) < half) & (abs(y - 70) < reach), 4.0, 0.0))
            self.assertEqual(self.bare(h)[0]['loose'], 0)
        slope = self.bare(street(lambda x, y: x * 0.8))[0]
        self.assertEqual(slope, {'roof': 0, 'loose': 0})

    def test_a_roof_past_its_room_takes_the_ground_beside(self):
        """239's manors: the terrace over a room reaches 2 yalm past its outline."""
        room = PLAIN.replace('<g id="walls">', '<g id="interiors"><path id="r" class="rm-m-detail" data-sub-area="401" '
                             'd="M90,60 L120,60 L120,80 L90,80 Z"/></g><g id="walls">')
        h = street(lambda x, y: np.where((abs(x - 105) < 17) & (abs(y - 70) < 12), 5.0, 0.0))
        n, hs = self.bare(h, room)
        self.assertGreater(n['roof'], 100)
        self.assertEqual([round(hs.at(0, *p), 1) for p in ((88.8, 70), (121.5, 70), (105, 81.5))], [0.0] * 3)
        self.assertEqual(round(hs.at(0, 105, 70), 1), 5.0)                       # the room's own heights stay
        terrace = self.bare(street(lambda x, y: np.where(x > 60, 5.0, 0.0)), room)
        self.assertEqual(terrace[0]['roof'], 0)                                  # a room that stands on high ground


class SpeedTests(unittest.TestCase):
    """The parts a large raster is worked in give what the whole gives."""

    def setUp(self):
        r = np.random.default_rng(1)
        self.known = ndimage.gaussian_filter(r.random((700, 900)), 6) > 0.505
        self.a = r.random(self.known.shape)

    def test_grow_by_distance_gives_what_a_disc_gives(self):
        lines = ndimage.binary_dilation(self.known) & ~self.known & (np.arange(900) % 40 < 3)
        for r in (1, 2.4, 5, 32):
            y, x = np.ogrid[-int(r):int(r) + 1, -int(r):int(r) + 1]
            disc = ndimage.binary_dilation(lines, y * y + x * x <= r * r)
            self.assertTrue((compose.grow(lines, r) == disc).all(), r)
        self.assertFalse(compose.grow(np.zeros((9, 9), bool), 3).any())

    def test_nearest_in_parts(self):
        need = ~self.known & (np.arange(900) % 7 > 2)
        got = compose.nearest(self.a, self.known, need)
        whole = compose.nearest(self.a, self.known)
        self.assertTrue((got[need] == whole[need]).all())
        self.assertTrue((got[~need] == self.a[~need]).all())
        far = np.zeros(self.known.shape, bool)
        far[3, 4] = True                                                         # one known pixel, far from most
        self.assertTrue((compose.nearest(self.a, far, ~far) == self.a[3, 4]).all())

    def test_distance_in_parts(self):
        edge = np.zeros(self.known.shape, bool)
        edge[100, 50:800] = edge[650, 20] = True
        want = np.clip(ndimage.distance_transform_edt(~edge) / 90, 0, 1)
        self.assertTrue(np.array_equal(compose.distance_to(edge, 90), want))

    def test_side_disc_finds_what_the_distance_finds(self):
        """nearest_side's wide pockets: a pixel eroded by SIDE_DISC is one SIDE_PX or more from the pocket's edge."""
        left = np.pad(self.known, 1)                                             # nearest_side pads with a rim
        want = ndimage.distance_transform_edt(left) >= compose.SIDE_PX
        self.assertTrue(np.array_equal(ndimage.binary_erosion(left, compose.SIDE_DISC), want))

    def test_grow(self):
        for r in (1, 2.4, 6):
            want = ndimage.distance_transform_edt(~self.known) <= r
            self.assertTrue(np.array_equal(compose.grow(self.known, r), want))

    def test_a_mask_in_its_window(self):
        g = box(10.3, 20.7, 200.2, 90.1).difference(box(50, 30, 60.4, 80)).union(box(300, -5, 340, 40))
        win, part = compose.poly_part(g, SIZE)
        whole = compose.poly_mask(g, SIZE)
        self.assertTrue(np.array_equal(whole[win], part))
        self.assertEqual(whole.sum(), part.sum())

    def test_holds_core(self):
        for g in (box(0, 0, 9, 9), box(0, 0, 50, 0.9), box(0, 0, 10, 10).difference(box(1, 1, 9, 9))):
            self.assertEqual(compose.holds_core([g], 0.5), g.buffer(-0.5).area > 0)
        halves = [box(0, 0, 9, 0.8), box(0, 0.8, 9, 1.6)]                        # only together wide enough
        self.assertTrue(compose.holds_core(halves, 0.5))


class CommittedMapTests(unittest.TestCase):
    """Plan E on the committed maps: 245's H-9 walkway (3671c7f, the drawing reviews 2 and 3 saw) and 230's exits
    (4df07fb)."""

    def files(self, sha, folder, names):
        d = committed(sha, folder, names)
        if d is None:
            self.skipTest(f'{folder} of commit {sha} is not in this clone')
        self.addCleanup(shutil.rmtree, d)
        return d

    def test_245_h9_walkway_gets_its_own_tone(self):
        """The +6 walkway at H-9 (px 1031-1047 x 1099-1111) shares a tone region with the sunken market (-6) and the
        street, with no wall between: it was toned as the region's median, the street. Now it is a level of its own,
        the lightest step, and the market keeps its darkest one."""
        d = self.files('3671c7f', 'zones/245/map1', ['drawing.svg', 'frame.json'] + [
            f'heightmap.L{k}.{e}' for k in (0, 1) for e in ('json', 'webp')])
        with open(os.path.join(d, 'frame.json')) as fh:
            fr = json.load(fh)
        drawing = compose.Drawing(os.path.join(d, 'drawing.svg'), REPO)
        sh = TOKENS['shading']['height']
        hs = compose.Heights(d, drawing.levels, sh['bands_town'])
        hs.set_main(0, drawing.floors[0])
        paths, _, info = compose.tone(drawing, compose.walls_index(drawing, fr['s']), hs, fr, TOKENS)
        from lxml import etree
        from shapely.geometry import Point

        def step_at(px, py):
            """The tone step drawn at a point of level 0: the last (darkest) path over it."""
            found = [int(e.get('id').split('.b')[1]) for e in map(etree.fromstring, paths)
                     if e.get('id').startswith('tone.L0.')
                     and SR.area_of(SR.element_rings(e), True).contains(Point(px / 4, py / 4))]
            return found[-1] if found else None
        self.assertAlmostEqual(hs.at(0, 1039 / 4, 1105 / 4), 6.0, delta=0.2)
        self.assertEqual(step_at(1039, 1105), hs.bands - 1)
        self.assertEqual(step_at(960, 1080), -(hs.bands - 2))           # the market beside it, as before
        self.assertGreaterEqual(info['level_regions'], 1)

    def test_tones_end_at_drawn_walls(self):
        """Fixes of 2026-12-20, 5 (245's F022): the raised walkway, the street and the sunken middle are one region, as
        the ledges between them are open at their ends. Each tone ends at the ledge: the walkway's light one no longer
        lies on the street, the middle's dark one reaches its corner."""
        d = self.files('d7f68dc', 'zones/245/map1', ['drawing.svg', 'frame.json'] + [
            f'heightmap.L{k}.{e}' for k in (0, 1) for e in ('json', 'webp')])
        with open(os.path.join(d, 'frame.json')) as fh:
            fr = json.load(fh)
        drawing = compose.Drawing(os.path.join(d, 'drawing.svg'), REPO)
        hs = compose.Heights(d, drawing.levels, TOKENS['shading']['height']['bands_town'])
        hs.set_main(0, drawing.floors[0])
        paths, _, _ = compose.tone(drawing, compose.walls_index(drawing, fr['s']), hs, fr, TOKENS)
        from lxml import etree
        from shapely.geometry import Point
        shapes = [(int(e.get('id').split('.b')[1]), SR.area_of(SR.element_rings(e), True))
                  for e in map(etree.fromstring, paths) if e.get('id').startswith('tone.L0.')]

        def step(px, py):
            return [b for b, g in shapes if g.contains(Point(px / 4, py / 4))][-1]
        top, low = hs.bands - 1, -(hs.bands - 2)
        street = step(1040, 1030)
        self.assertNotIn(street, (top, low))
        self.assertEqual([step(*p) for p in ((1049, 1020), (1054, 1012), (1062, 999))], [street] * 3)      # was the top step
        self.assertEqual(step(1075, 1010), top)
        self.assertEqual([step(*p) for p in ((1020, 1060), (1026, 1057))], [low] * 2)

    def test_230_exit_label_inside_the_frame(self):
        """230's Residential Area label ran to x = 2046 px, past the grid frame (1984): the generated exit labels are
        moved inside it, the arrow left at the zone line."""
        from tools.mapgen import features as F
        from tools.mapgen.bundle import read_geojson
        from tools.mapgen.tests.soup import FakeClient
        d = self.files('4df07fb', 'zones/230/map1', ['features.geojson', 'frame.json'])
        with open(os.path.join(d, 'frame.json')) as fh:
            fr = json.load(fh)
        out = F.exit_ornaments(fr, read_geojson(os.path.join(d, 'features.geojson')), FakeClient([]), REPO)
        name = compose.zone_namer(REPO)
        labels = [o for o in out if o.get('label')]
        self.assertEqual(len(labels), 4)
        for o in labels:
            x0, y0, x1, y1 = D.label_layout(o, fr, TOKENS, name)['box']
            self.assertTrue(16 <= x0 and x1 <= 496 and 16 <= y0 and y1 <= 496, (o['id'], x0, y0, x1, y1))
        res = next(o for o in labels if o['id'] == 'exit.residential:zmr0')
        self.assertLess(res['label']['offset'][0], round(F.LABEL_DIST * math.cos(math.radians(315)), 1))
        self.assertEqual(res['arrow']['angle'], 315.0)


class LabelTests(unittest.TestCase):
    def setUp(self):
        self.fr = soup.frame()

    def test_line_breaks(self):
        self.assertEqual(D.wrap('Upper\nJeuno', None, 8), ['Upper', 'Jeuno'])
        self.assertEqual(D.wrap('Port of Jeuno\nAirship', 30, 8), ['Port of', 'Jeuno', 'Airship'])
        o = {'id': 'a', 'type': 'place', 'anchor': {'map': [100, 100]}, 'label': {'text': 'Two\nlines'}}
        s = D.label_svg(o, self.fr, TOKENS, lambda z: '')
        self.assertEqual(s.count('<tspan'), 2)
        lay = D.label_layout(o, self.fr, TOKENS, lambda z: '')
        self.assertAlmostEqual(lay['box'][3] - lay['box'][1], 2 * lay['size'] * 1.05)

    def test_leaders(self):
        o = {'id': 'shop', 'type': 'building', 'anchor': {'map': [100, 100]},
             'label': {'text': 'Shop', 'offset': [40, -20], 'align': 'left'},
             'leader': {'points': [[10, 0]], 'shape': 'elbow', 'start': 'dot'}}
        s = D.label_svg(o, self.fr, TOKENS, lambda z: '')
        self.assertIn('id="shop.leader"', s)
        self.assertIn('<circle class="rm-f-label" cx="100.00" cy="100.00"', s)
        lay = D.label_layout(o, self.fr, TOKENS, lambda z: '')
        x0 = lay['box'][0]
        d = s.split('class="rm-m-leader" d="')[1].split('"')[0]
        pts = [tuple(map(float, p.split(','))) for p in d[1:].split(' L')]
        self.assertEqual(pts[:2], [(100.0, 100.0), (110.0, 100.0)])
        self.assertEqual(pts[2][0], 110.0)                                      # elbow: up, then level into the text
        self.assertEqual(pts[2][1], pts[3][1])
        self.assertLess(pts[3][0], x0)                                          # ends left of the text block
        straight = D.label_svg({**o, 'leader': {}}, self.fr, TOKENS, lambda z: '')
        self.assertEqual(straight.split('class="rm-m-leader" d="')[1].split('"')[0].count('L'), 1)
        self.assertNotIn('.leader', D.label_svg({k: v for k, v in o.items() if k != 'leader'}, self.fr, TOKENS,
                                                lambda z: ''))

    def test_arrow_and_style(self):
        o = {'id': 'exit:a', 'type': 'exit', 'style': 'label.exit', 'anchor': {'map': [100, 100]},
             'label': {'text': 'Upper Jeuno town', 'wrap': 12, 'offset': [5, 0], 'align': 'left'},
             'arrow': {'angle': 270, 'gap': 2, 'length': 10}}
        s = D.label_svg(o, self.fr, TOKENS, lambda z: '')
        self.assertIn('class="rm-mt-exit"', s)
        self.assertIn('text-anchor="start"', s)
        self.assertGreaterEqual(s.count('<tspan'), 2)
        self.assertIn('M100.00,98.00 L100.00,89.50', s)                         # 270 degrees points up the map
        self.assertIn('d="M100.00,86.00 L101.88,91.25 L100.00,89.75 L98.12,91.25 Z"', s)   # a chevron, notched at the back; three quarters: the arrow is short
        field = D.label_svg({**o, 'style': 'label.exit.field'}, self.fr, TOKENS, lambda z: '')
        self.assertIn(f'style="fill:{TOKENS["palette"]["label_exit_field"]["value"]}"', field)

    def test_the_residential_arrow_is_small_and_blue(self):
        o = {'id': 'exit:r', 'type': 'exit', 'anchor': {'map': [200, 200]},
             'label': {'text': 'Residential Area', 'wrap': 12, 'offset': [0, 48], 'align': 'center'},
             'arrow': {'angle': 90, 'length': 21, 'gap': 23}}
        for style, tip, wide, blue in (('label.exit.residential', 236.6, 1.93, 2), ('label.exit', 246, 2.5, 0)):
            svg = D.label_svg({**o, 'style': style}, self.fr, TOKENS, lambda z: '')
            self.assertIn(f'd="M200.00,{tip:.2f} L{200 - wide:.2f},', svg)
            self.assertEqual(svg[svg.index('.arrow'):].count('label_residential'), blue, style)

    def test_a_look_of_its_own(self):
        """SPEC 50: the size carries the lines, their distance, the box and the wrap along; without a look nothing is written."""
        o = {'id': 'a', 'type': 'building', 'anchor': {'map': [100, 100]}, 'label': {'text': 'Gems by Kshama', 'sub': 'below', 'wrap': 60}}
        with_look = lambda f, look: f({**o, **({'look': look} if look else {})}, self.fr, TOKENS, lambda z: '')
        draw, lay = (lambda **look: with_look(D.label_svg, look)), (lambda **look: with_look(D.label_layout, look))
        self.assertNotIn('style="fill', draw())
        self.assertNotIn('style="font-size:8', draw())
        one, two = lay(), lay(size=2)
        self.assertEqual((len(one['lines']), len(two['lines'])), (1, 2))
        for k in ('size', 'sub_size', 'line'):
            self.assertAlmostEqual(two[k], 2 * one[k])
        self.assertAlmostEqual(two['box'][3] - two['box'][1], 2 * (2 * one['line'] + one['sub_size'] * 1.05))       # the line below is as high as its own size
        self.assertIn('style="font-size:17px;fill-opacity:0.3"', draw(size=2, opacity=0.3))
        self.assertIn(';font-size:21px"', D.label_svg({**o, 'type': 'exit', 'style': 'label.exit.field', 'look': {'size': 2}}, self.fr, TOKENS, lambda z: ''))
        self.assertEqual(D.look_of({'look': {'size': 99, 'opacity': -1, 'glow': 'much'}}), {'size': 4, 'opacity': 0})
        self.assertEqual((draw(size='big'), draw(glow=2)), (draw(), draw()))

    def test_look_problems_stop_nothing(self):
        doc = {'units': 'px', 'labels': [{'id': 'a', 'type': 'place', 'look': {'size': 9, 'opacity': '1', 'colour': 'red'}}]}
        self.assertEqual(compose.label_problems(doc), ['label 1 (a): `look.colour` is unknown', 'label 1 (a): `look.size` is 9, not from 0.3 to 4',
                                                       'label 1 (a): `look.opacity` is not a number'])
        self.assertEqual(compose.label_problems(doc, looks=False), [])

    def test_label_box(self):
        o = {'id': 'a', 'type': 'place', 'anchor': {'map': [100, 100]}, 'label': {'text': 'Square', 'align': 'left'}}
        r = D.label_box(o, self.fr, TOKENS, lambda z: '')
        self.assertAlmostEqual(r.bounds[0], 100.0)
        self.assertIsNone(D.label_box({**o, 'anchor': {}}, self.fr, TOKENS, lambda z: ''))

    def test_agent_ornament(self):
        o = compose.agent_ornament({'id': 'sq', 'type': 'place', 'note': 'brief', 'label': {'text': 'Sq'}})
        self.assertEqual(o['id'], 'agent:sq')
        self.assertNotIn('note', o)
        self.assertEqual(o['source']['rule'], 'mapgen.agent')

    def test_merge_patch(self):
        self.assertEqual(compose.merge_patch({'a': 1, 'b': {'c': 2, 'd': 3}}, {'b': {'c': None, 'e': 4}, 'f': 5}),
                         {'a': 1, 'b': {'d': 3, 'e': 4}, 'f': 5})
        self.assertEqual(compose.merge_patch({'a': [1]}, {'a': [2]}), {'a': [2]})


class DrawTests(unittest.TestCase):
    def test_poly_d_skips_lines(self):
        import shapely
        g = shapely.GeometryCollection([shapely.box(0, 0, 2, 2), shapely.LineString([(5, 5), (6, 6)])])
        self.assertEqual(D.poly_d(g), D.poly_d(shapely.box(0, 0, 2, 2)))

    def test_wobble_deterministic_and_seeded(self):
        fr = soup.frame()
        coords = [(0, 0), (40, 0), (40, 30)]
        a = D.wobble_d(coords, TOKENS, D.wobble_seed(fr, 'edge.0.x'))
        self.assertEqual(a, D.wobble_d(coords, TOKENS, D.wobble_seed(fr, 'edge.0.x')))
        self.assertNotEqual(a, D.wobble_d(coords, TOKENS, D.wobble_seed(fr, 'edge.0.y')))
        self.assertNotEqual(a, D.wobble_d(coords, TOKENS, D.wobble_seed({**fr, 'zone': 2}, 'edge.0.x')))
        k = TOKENS['units']['px_per_map_unit']
        reach = (TOKENS['wobble']['offset_amplitude_px'] * 2 + TOKENS['wobble']['width_max_px']) / k
        pts = [tuple(map(float, p.split(','))) for p in a[1:-2].split(' L')]
        self.assertTrue(all(-reach <= y <= 30 + reach and -reach <= x <= 40 + reach for x, y in pts))
        self.assertTrue(any(abs(y) > 1e-3 for x, y in pts if 1 < x < 39))

    def test_resolve_text(self):
        names = {245: 'Lower Jeuno'}.get
        self.assertEqual(D.resolve_text({'key': 'zone.name', 'args': {'zone': 245}}, names), 'Lower Jeuno')
        self.assertEqual(D.resolve_text({'key': 'zone.name', 'args': {'zone': 9}}, names), 'Zone 9')
        self.assertEqual(D.resolve_text({'key': 'map.link', 'args': {'n': 2}}, names), 'Map #2')
        self.assertEqual(D.resolve_text({'en': 'Bridge'}, names), 'Bridge')
        self.assertEqual(D.resolve_text(None, names), '')

    def test_mask_polygons(self):
        m = np.zeros((8, 8), bool)
        m[2:4, 1:5] = True
        g = compose.mask_polygons(m, 8)
        self.assertAlmostEqual(g.area, 2 * 4 * 64 * 64)
        self.assertEqual(g.bounds, (64.0, 128.0, 320.0, 256.0))


class UnderUpperTests(unittest.TestCase):
    """Heights.under_upper (243's plaza over its sunk rooms, 2026-12-21), beyond and joined."""

    def setUp(self):
        self.repo = TempRepo().__enter__()
        self.addCleanup(self.repo.__exit__)

    def heights(self, own, upper, rest=0.0):
        l0 = np.full((512, 512), rest, float)
        l0[200:260, 200:260] = own
        l1 = np.full((512, 512), np.nan)
        l1[200:260, 200:260] = upper
        h = compose.Heights.__new__(compose.Heights)
        h.h, h.size = {0: l0, 1: l1}, 512
        return h

    def run_it(self, h, floors):
        class Drawn:
            pass
        d = Drawn()
        d.floors = floors
        with tempfile.TemporaryDirectory() as folder:
            return h.under_upper(folder, d, {k: [g] for k, g in floors.items()}, 1.0)

    def patch(self, h):
        return float(np.median(h.h[0][200:260, 200:260]))

    def test_a_floor_drawn_over_a_sunk_passage_takes_the_upper_heights(self):
        h = self.heights(-9.0, 0.0)
        self.assertEqual(self.run_it(h, {0: box(100, 100, 400, 400)}), 60 * 60)
        self.assertEqual(self.patch(h), 0.0)

    def test_a_street_under_a_walkway_nobody_drew_keeps_its_heights(self):
        h = self.heights(-2.0, 6.8, rest=-2.0)
        self.assertEqual(self.run_it(h, {0: box(100, 100, 400, 400)}), 0)
        self.assertEqual(self.patch(h), -2.0)

    def test_an_upper_floor_drawn_there_leaves_the_lower_one(self):
        h = self.heights(-9.0, 0.0)
        self.assertEqual(self.run_it(h, {0: box(100, 100, 400, 400), 1: box(200, 200, 260, 260)}), 0)
        self.assertEqual(self.patch(h), -9.0)

    def test_scraps_of_a_low_storey_beside_it_do_not_stand_for_the_floor(self):
        """62/1: round the patch most heights of the level are a pit's bottom, in scraps; the hall it belongs to lies on, larger, one step off."""
        h = self.heights(-9.0, 0.0)
        for i in range(196, 264, 4):
            h.h[0][i:i + 3, 190:199] = h.h[0][190:199, i:i + 3] = h.h[0][i:i + 3, 261:270] = h.h[0][261:270, i:i + 3] = -9.0
        self.run_it(h, {0: box(100, 100, 400, 400)})
        self.assertEqual(self.patch(h), 0.0)

    def test_an_upper_floor_that_the_data_has_a_level_lower(self):
        """178/15, 190/1: a part of a hall drawn on level 1, whose heights are in level 0, where they go on from the hall."""
        for low, want in ((2.0, 2.0), (-20.0, None)):                          # a storey below is none of it
            h = self.heights(low, np.nan)
            h.h[1][120:380, 120:380] = 1.0
            h.h[1][200:260, 200:260] = np.nan
            self.run_it(h, {1: box(120, 120, 380, 380)})
            got = h.h[1][205:255, 205:255]
            self.assertTrue(np.isnan(got).all() if want is None else (got == want).all(), low)

    def test_an_upper_floor_does_not_take_the_foot_of_a_climb(self):
        """143/2: beside the arch the level below has the way that goes down from it. A strip of it is as high as the arch."""
        h = self.heights(0.0, np.nan)
        h.h[1][120:380, 120:380] = 20.0
        h.h[1][200:260, 200:260] = np.nan
        h.h[0][200:260, 200:260] = np.linspace(20, -9, 60)[:, None]
        self.assertEqual(self.run_it(h, {1: box(120, 120, 380, 380)}), 0)

    def test_a_long_strip_down_a_slope_goes_by_the_floor_beside_it(self):
        """5/0: under a seam that runs down 25 yalm of snow the level has a storey 30 lower. One height round all of it is that of no part."""
        slope = np.repeat(np.linspace(0, 100, 512)[:, None], 512, axis=1)
        h = self.heights(0.0, np.nan)
        h.h[0], h.h[1] = slope.copy(), np.full((512, 512), np.nan)
        h.h[0][150:350, 250:258] -= 30
        h.h[1][150:350, 250:258] = slope[150:350, 250:258]
        self.assertEqual(self.run_it(h, {0: box(100, 100, 400, 400)}), 200 * 8)
        np.testing.assert_allclose(h.h[0][100:400, 100:400], slope[100:400, 100:400])

    def test_a_floor_whose_heights_lie_on_two_upper_levels(self):
        """253's ridge: level 1 has a strip of a tunnel, or nothing, where level 2 has the ridge."""
        h = self.heights(-9.0, 0.0)
        h.h[1][220:224, 200:260] = -6.0
        h.h[1][224:230, 200:260] = np.nan
        l2 = np.full((512, 512), np.nan)
        l2[218:232, 200:260] = 0.5
        h.h[2] = l2
        self.run_it(h, {0: box(100, 100, 400, 400)})
        self.assertEqual(np.unique(h.h[0][200:260, 200:260]).tolist(), [0.0, 0.5])

    def test_an_island_the_data_has_a_storey_up(self):
        """130's eastern islands: no height of the level it is drawn on, and no floor of it round about."""
        h = self.heights(np.nan, 7.0, rest=np.nan)
        self.run_it(h, {0: box(190, 190, 270, 270)})
        self.assertEqual(self.patch(h), 7.0)
        self.assertTrue(np.isnan(h.h[0][195, 195]))
        h = self.heights(-9.0, 7.0, rest=np.nan)                               # a street under a deck has its own
        self.run_it(h, {0: box(190, 190, 270, 270)})
        self.assertEqual(self.patch(h), -9.0)

    def test_drawn_floor_nobody_reaches_has_its_own_height(self):
        """266's plateau, 265's canyon: heightmap.unreached fills the places the level has no height for, not a strip along a wall."""
        h = self.heights(np.nan, np.nan)
        h.h[0][300:303, 100:400] = np.nan
        h.most, own = None, np.full((512, 512), 20.0, np.float32)
        d = type('Drawn', (), {'floors': {0: box(100, 100, 400, 400)}})()
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(h.beyond(folder, d, 1.0), 0)                       # a map whose setup is older
            half = own.copy()
            half[:, 230:] = np.nan                                              # knows half the place: that would end in an edge (257/0)
            imgio.write_height(folder, 'heightmap.unreached', half, {'level': None})
            self.assertEqual(h.beyond(folder, d, 1.0), 0)
            imgio.write_height(folder, 'heightmap.unreached', own, {'level': None})
            self.assertEqual(h.beyond(folder, d, 1.0), 60 * 60)
        self.assertAlmostEqual(self.patch(h), 20.0, delta=0.1)
        self.assertTrue(np.isnan(h.h[0][301, 200]))
        self.assertEqual(h.h[0][150, 150], 0.0)

    def test_a_drawn_level_that_the_data_has_none_of(self):
        """206/101's stands: nobody gets up to them, so only heightmap.unreached has their height."""
        h = self.heights(0.0, np.nan)
        del h.h[1]
        h.most, own = None, np.full((512, 512), np.nan, np.float32)
        own[200:260, 200:260] = 14.0
        d = type('Drawn', (), {'floors': {0: box(100, 100, 400, 400), 1: box(200, 200, 260, 260)}})()
        with tempfile.TemporaryDirectory() as folder:
            self.assertEqual(h.beyond(folder, d, 1.0), 0)
            self.assertNotIn(1, h.h)
            imgio.write_height(folder, 'heightmap.unreached', own, {'level': None})
            self.assertEqual(h.beyond(folder, d, 1.0), 60 * 60)
        self.assertAlmostEqual(float(h.h[1][230, 230]), 14.0, delta=0.1)
        self.assertTrue(np.isnan(h.h[1][150, 150]))
        self.assertEqual(self.patch(h), 0.0)

    def falls(self, l0, wall='M200,260 L260,260', h1=None):
        """Heights with a piece drawn on level 1, x and y 200 to 260, that joins the floor north of it; level 0 is `l0`."""
        h = compose.Heights.__new__(compose.Heights)
        h.h, h.size, h.ref = {0: l0, **({} if h1 is None else {1: h1})}, 512, 0.0
        floor = lambda k, d: f'<g id="floor-L{k}"><path class="rm-f-floor_field" d="{d}"/></g>'
        b = self.repo.bundle(HEAD + floor(0, 'M100,100 L400,100 L400,200 L100,200 Z M100,260 L400,260 L400,400 L100,400 Z')
                             + floor(1, 'M200,200 L260,200 L260,260 L200,260 Z')
                             + f'<g id="walls"><path id="edge" class="rm-m-wall" d="{wall}"/></g></svg>', {0: l0}, theme='field')
        return h, h.joined(compose.Drawing(os.path.join(b.zone, 'drawing.svg')), 1.0)

    def test_a_piece_without_heights_goes_on_from_the_floor_it_joins(self):
        """5/0, 253/0: the falls down a ridge are too steep to walk on, so the data has no height for them. The heights of the level
        under them, of the ridge above and the snow below, met halfway down in a hard edge."""
        l0 = np.full((512, 512), 50.0)
        l0[:230] = 170.0
        l0[202:258, 202:258] = np.nan
        for h1 in (None, np.full((512, 512), np.nan)):
            h, got = self.falls(l0, h1=h1)
            self.assertGreaterEqual(got, 60 * 60)
            self.assertEqual(np.unique(h.h[1][200:260, 200:260]).tolist(), [170.0])
            self.assertTrue(np.isnan(h.h[1][150, 150]))
        h1 = np.full((512, 512), np.nan)
        h1[200:260, 200:220] = 9.0                                             # a third of it has its own heights
        self.assertEqual(self.falls(l0, h1=h1)[1], 0)

    def test_a_piece_whose_heights_the_data_has_a_level_lower(self):
        """242/104: the walkway up to the chamber is drawn on level 1; level 0 has all its heights, 47 to 49, the chamber is at 62."""
        l0 = np.full((512, 512), 47.0)
        l0[:200] = 62.0
        self.assertEqual(self.falls(l0)[1], 0)

    def test_a_few_heights_beside_a_piece_are_no_floor_to_go_by(self):
        """28/2: a way over another, whose own floor has no heights, took those of the one 16 yalm under it, and lost its shadow."""
        l0 = np.full((512, 512), np.nan)
        l0[190:200, 200:210] = -8.0
        self.assertEqual(self.falls(l0)[1], 0)

    def test_a_piece_between_two_heights_takes_neither(self):
        """No wall at either end: which of the two it goes on from, nobody can tell."""
        l0 = np.full((512, 512), 50.0)
        l0[:230] = 170.0
        l0[202:258, 202:258] = np.nan
        l0[:, :202] = 110.0
        self.assertEqual(self.falls(l0, wall='M100,260 L120,260')[1], 0)

    def test_an_upper_level_far_from_the_floor_round_it_is_not_taken(self):
        h = self.heights(-9.0, 6.0)
        self.assertEqual(self.run_it(h, {0: box(100, 100, 400, 400)}), 0)


class TestLabelInFrame(unittest.TestCase):
    """Run fixes 3: an exit label's text, measured as svgq labels measures it, keeps 1 map unit inside the frame."""

    def shifted(self, anchor, x0, x1):
        from unittest import mock
        from tools.mapgen import features as FT
        lay = {'box': (x0, 100.0, x1, 110.0), 'anchor': anchor}
        with mock.patch.object(D, 'label_layout', return_value=lay):
            return FT.label_in_frame({'label': {'offset': [0.0, 0.0]}}, None, None, None)['label']['offset'][0]

    def test_it_grows_away_from_its_anchor(self):
        # 40 m.u. at 0.5 em a glyph run 48 at 0.6, with 0.5 each side; the text keeps left of 495
        self.assertAlmostEqual(self.shifted('start', 400.0, 440.0), 0.0)          # 399.5 to 448.5
        self.assertAlmostEqual(self.shifted('start', 450.0, 490.0), -3.5)         # 449.5 to 498.5
        self.assertAlmostEqual(self.shifted('end', 450.0, 490.0), 0.0)            # 441.5 to 490.5
        self.assertAlmostEqual(self.shifted('middle', 455.0, 495.0), -4.5)        # 450.5 to 499.5
