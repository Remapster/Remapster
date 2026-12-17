"""The reviewer's images (.claude/skills/remapster-reviewer/cells.py): which cells get a folder, their names, and
crops that show the same place at the same pixel."""
import importlib.util
import json
import os
import shutil
import tempfile
import unittest
from unittest import mock

import numpy as np
import shapely
from PIL import Image

from tools.mapgen import draw, imgio
from tools.mapgen.criteria import grid_ref
from tools.mapgen.drawcheck import Drawing, read_drawing
from tools.mapgen.tests import REPO

SCRIPT = os.path.join(REPO, '.claude', 'skills', 'remapster-reviewer', 'cells.py')
spec = importlib.util.spec_from_file_location('reviewer_cells', SCRIPT)
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)

SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{}</svg>'


def names(*geoms):
    return [n for n, _, _ in C.cells_drawn(list(geoms))]


def addon_name(u, v):
    """mapping/map.lua map.get_coords at 2048 px: the cell the addon shows a player."""
    col, row = (int((t * 4 - 66) // 128) for t in (u, v))
    return f'{"ABCDEFGHIJKLMNO"[col]}-{row + 1}'


class NameTests(unittest.TestCase):
    def test_letters_run_east_and_numbers_south(self):
        all_cells = C.cells()
        self.assertEqual(len(all_cells), 225)
        self.assertEqual([n for n, _, _ in all_cells[:2]], ['A-1', 'B-1'])
        self.assertEqual(all_cells[-1][0], 'O-15')
        self.assertIn(('H-9', 7, 8), all_cells)
        self.assertEqual(C.cell_box(7, 8), (240, 272, 272, 304))

    def test_cells_are_named_as_the_checks_and_the_addon_name_them(self):
        for n, c, r in C.cells():
            u0, v0, u1, v1 = C.cell_box(c, r)
            for u, v in ((u0 + 1, v0 + 1), (u1 - 1, v1 - 1)):
                self.assertEqual(n, grid_ref(u, v))
                self.assertEqual(n, addon_name(u, v))

    def test_cells_lie_on_the_composed_maps_grid(self):
        lines = draw.grid_lines()
        for c, r in ((0, 0), (14, 14)):
            u0, v0, u1, v1 = C.cell_box(c, r)
            for u in (u0, u1):
                self.assertIn(f'M{u:.1f},16.0 L{u:.1f},496.0', lines)
            for v in (v0, v1):
                self.assertIn(f'M16.0,{v:.1f} L496.0,{v:.1f}', lines)

    def test_sub_cells(self):
        self.assertEqual(C.sub_name(240.1, 272.1), 'H-9/a1')
        self.assertEqual(C.sub_name(249, 289), 'H-9/b3')      # column b, row 3
        self.assertEqual(C.sub_name(271.9, 303.9), 'H-9/d4')
        self.assertEqual(C.sub_name(272.1, 272.1), 'I-9/a1')
        self.assertIsNone(C.sub_name(15, 100))
        self.assertIsNone(C.sub_name(100, 497))


class SelectionTests(unittest.TestCase):
    def test_floor_in_a_cell_selects_it(self):
        self.assertEqual(names(shapely.box(245, 280, 250, 285)), ['H-9'])
        self.assertEqual(names(shapely.box(260, 280, 280, 285)), ['H-9', 'I-9'])

    def test_a_cell_inside_a_big_floor_counts(self):
        self.assertIn('H-9', names(shapely.box(16, 16, 496, 496)))
        self.assertEqual(len(names(shapely.box(16, 16, 496, 496))), 225)

    def test_a_wall_on_the_border_or_a_sliver_over_it_does_not(self):
        self.assertEqual(names(shapely.LineString([(240, 275), (240, 300)])), [])
        self.assertEqual(names(shapely.box(245, 280, 272.3, 285)), ['H-9'])

    def test_drawn_takes_the_cartographers_geometry(self):
        d = Drawing()
        d.floors = {0: shapely.box(17, 17, 20, 20)}
        d.walls = [shapely.LineString([(50, 20), (60, 20)])]
        d.hidden = [shapely.LineString([(84, 20), (90, 20)])]
        d.interiors = shapely.box(115, 20, 120, 25)
        d.context = [shapely.box(147, 20, 150, 25)]
        d.doors = [shapely.Point(180, 20)]
        self.assertEqual([n for n, _, _ in C.cells_drawn(C.drawn(d))], ['A-1', 'B-1', 'C-1', 'D-1', 'E-1', 'F-1'])

    def test_a_real_drawing_reads(self):
        path = os.path.join(REPO, 'zones', '245', 'map1', 'drawing.svg')
        got = [n for n, _, _ in C.cells_drawn(C.drawn(read_drawing(path, REPO)))]
        self.assertIn('H-9', got)
        self.assertNotIn('A-1', got)


class CropTests(unittest.TestCase):
    def test_every_crop_has_the_cell_in_its_middle_third(self):
        for c, r in ((7, 8), (0, 0), (14, 14)):
            x0, y0, x1, y1 = C.crop_box(c, r)
            u0, v0, u1, v1 = C.cell_box(c, r)
            self.assertEqual((x1 - x0, y1 - y0), (1536, 1536))
            self.assertEqual((u0 * 16 - x0, v0 * 16 - y0, u1 * 16 - x0, v1 * 16 - y0), (512, 512, 1024, 1024))

    def test_edges_are_padded(self):
        sheet = Image.new('RGB', (C.SHEET, C.SHEET), (1, 2, 3))
        a, o = C.cut(sheet, C.crop_box(0, 0)), C.cut(sheet, C.crop_box(14, 14))
        self.assertEqual(a.size, (1536, 1536))
        self.assertEqual([a.getpixel((t, t)) for t in (255, 256)], [C.OFF_MAP, (1, 2, 3)])     # 16 units off the map
        self.assertEqual([o.getpixel((t, t)) for t in (1279, 1280)], [(1, 2, 3), C.OFF_MAP])

    def test_the_locating_grid_marks_the_borders_and_stays_on_the_map(self):
        base = Image.new('RGB', (1536, 1536), (255, 255, 255))
        mid = C.locating_grid(base, 7, 8)
        self.assertEqual(mid.size, base.size)
        for x in (512, 1024):
            self.assertEqual(mid.getpixel((x, 700)), C.PURPLE)
        self.assertNotEqual(mid.getpixel((640, 700)), (255, 255, 255))
        self.assertEqual(mid.getpixel((700, 700)), (255, 255, 255))
        corner = np.asarray(C.locating_grid(base, 0, 0))
        self.assertTrue((corner[:508] == 255).all() and (corner[:, :508] == 255).all())

    def test_composite_has_one_image_per_corner(self):
        ims = [Image.new('RGB', (4, 4), (k, k, k)) for k in range(4)]
        out = C.composite(ims)
        self.assertEqual([out.getpixel(p)[0] for p in ((0, 0), (7, 0), (0, 7), (7, 7))], [0, 1, 2, 3])

    @unittest.skipUnless(shutil.which('rsvg-convert'), 'rsvg-convert not installed')
    def test_every_source_puts_a_place_on_the_same_pixels(self):
        """A square at map units 248 to 264, 280 to 296 in each source, at that source's own resolution."""
        with tempfile.TemporaryDirectory() as tmp:
            svg = os.path.join(tmp, 'map.svg')
            with open(svg, 'w', encoding='utf-8') as fh:
                fh.write(SVG.format('<rect x="248" y="280" width="16" height="16"/>'))
            h = np.full((2048, 2048), np.nan, np.float32)
            h[280 * 4:296 * 4, 248 * 4:264 * 4] = 3.0
            imgio.write_height(tmp, 'heightmap.ground', h, {'range': {'floor': [0.0, 6.0]}}, (-8.0, 22.0))
            tex = np.full((4096, 4096, 3), 255, np.uint8)
            tex[280 * 8:296 * 8, 248 * 8:264 * 8] = 0
            imgio.write_image(tmp, 'texturemap.ground', tex, {})
            game = np.full((512, 512, 4), 255, np.uint8)
            game[281:297, 246:262, :3] = 0                           # drawn 2 units west and 1 south
            imgio.write_image(tmp, 'gamemap', game, {'shift': {'map_units': [-2.0, 1.0]}})
            b = mock.Mock(extract=tmp, cache=tmp)
            b.read_features.return_value = []
            with mock.patch.object(C, 'target_heights', return_value=[h]), \
                    mock.patch.object(C, 'line_shift', return_value=None):
                height, texture, rng = C.layer_sheets(b, {'layers': [{'name': 'ground'}]}, {})
                original, used, _ = C.gamemap_sheet(b)
            self.assertEqual((rng, used), ((0.0, 6.0), (-2.0, 1.0)))
            box = C.crop_box(7, 8)
            for sheet, tol in ((C.map_sheet(svg), 1), (height, 0), (texture, 2), (original, 9)):
                px = np.asarray(C.cut(sheet, box)).astype(int)
                ys, xs = np.nonzero(np.abs(px - px[0, 0]).sum(-1) > 380 if sheet is not height
                                    else (px != C.NO_HEIGHT).any(-1))
                got = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
                for g, want in zip(got, (640, 640, 896, 896)):       # H-9's b2 to c3
                    self.assertLessEqual(abs(g - want), tol)


class SourceTests(unittest.TestCase):
    def test_the_highest_target_floor_shows(self):
        n = np.nan
        target = [np.array([[0., 0., n, n, 5.]]), np.array([[6., n, n, n, 2.]])]
        has = [np.array([[1, 1, 1, 0, 1]], bool), np.array([[1, 1, 1, 1, 1]], bool)]
        # a gallery; street under a tree top only the upper layer has; scenery; only the upper has it; ground higher
        self.assertEqual(C.choose(target, has).tolist(), [[1, 0, 0, 1, 0]])
        has[1][0, 0] = False
        self.assertEqual(C.choose(target, has)[0, 0], 0)
        self.assertEqual(C.choose(target, [has[0] & False, has[1] & False]).tolist(), [[-1] * 5])

    def test_height_colours(self):
        px = C.height_rgb(np.array([[0., 10., 10.5, 11.5, np.nan, -3.]], np.float32), 0.0, 10.0)[0]
        self.assertEqual([tuple(int(v) for v in p) for p in px],
                         [C.TURBO[0], C.TURBO[-1], C.TURBO[-1], C.ABOVE, C.NO_HEIGHT, C.TURBO[0]])

    def test_the_height_key_takes_the_emptiest_corner(self):
        img = Image.new('RGB', (1536, 1536), C.TURBO[3])
        img.paste(C.NO_HEIGHT, (0, 1100, 400, 1536))
        px = np.asarray(C.height_key(img, -4.0, 19.0)) != np.asarray(img)
        ys, xs = np.nonzero(px.any(-1))
        self.assertTrue(xs.max() < 400 and ys.min() >= 1100)

    def test_the_game_maps_lines_give_its_shift(self):
        ring = shapely.box(100, 120, 300, 260).union(shapely.box(250, 200, 400, 350))
        img = Image.new('RGB', (512, 512), (230, 215, 180))
        from PIL import ImageDraw
        ImageDraw.Draw(img).line([(x + 2 - 0.5, y - 1 - 0.5) for x, y in ring.exterior.coords], fill=(90, 60, 30), width=2)
        dx, dy = C.line_shift(np.asarray(img), ring.boundary)
        self.assertLessEqual(max(abs(dx - 2), abs(dy + 1)), 0.75)
        self.assertIsNone(C.line_shift(np.full((512, 512, 3), 200, np.uint8), ring.boundary))

    def test_the_hand_drawn_map_is_never_read(self):
        with open(SCRIPT, encoding='utf-8') as fh:
            code = fh.read().split('"""', 2)[2]
        for word in ("'img", 'art.png', 'art_path', "'ref'"):
            self.assertNotIn(word, code)


MAP = """<svg xmlns="http://www.w3.org/2000/svg" xmlns:rm="urn:remapster" viewBox="0 0 512 512">
<metadata><rm:mapgen drawing="{hash}"/></metadata>
<defs><symbol id="rm-door" viewBox="0 0 8 8"><rect width="8" height="8" fill="#432206"/></symbol></defs>
<g id="paper"><g id="paper.gen"><g id="paper.gen.fill"><rect width="512" height="512" fill="#edd08e"/></g></g></g>
<g id="terrain"><g id="terrain.gen"><g id="terrain.gen.walkable-L0"><rect x="100" y="100" width="200" height="200" fill="#f1daa4"/>
</g></g></g>
<g id="walls"><g id="walls.gen"><g id="walls.gen.L0"><rect id="w" x="100" y="100" width="200" height="8" fill="#432206"/></g></g>
<g id="walls.art"><rect x="100" y="200" width="8" height="8" fill="#432206"/></g></g>
<g id="buildings"><g id="buildings.gen"><g id="buildings.gen.doors"><use href="#rm-door" x="120" y="120" width="8" height="8"/></g>
<g id="buildings.gen.landmarks"><rect id="fountain" x="140" y="140" width="8" height="8" fill="#432206"/></g></g></g>
<g id="labels"><g id="labels.gen"><g id="exit.a.arrow"><rect x="160" y="160" width="8" height="8" fill="#432206"/></g>
<rect id="agent:shop" x="180" y="180" width="8" height="8" fill="#432206"/>
<g id="agent:shop.leader"><rect x="190" y="180" width="8" height="8" fill="#432206"/></g></g></g></svg>"""
LABELS = [{'id': 'shop'}]


class MakerTests(unittest.TestCase):
    def test_every_group_compose_fills_has_the_maker_compose_gives_it(self):
        from tools.mapgen import compose
        for gid in [*compose.GROUP_MAP.values(), 'terrain.gen.walkable-L0', 'walls.gen.L2']:
            self.assertEqual(C.maker_of(gid), 'cartographer', gid)
        for gid in [*compose.DECOR_MAP.values(), 'water.gen.edge']:
            self.assertEqual(C.maker_of(gid), 'decorator', gid)
        for gid in ('paper.gen.fill', 'terrain.gen.tone', 'shading.gen.drop', 'grid.gen'):
            self.assertEqual(C.maker_of(gid), 'compose', gid)
        self.assertEqual(C.maker_of('walls.art'), 'by hand')
        for gid in ('walls', 'walls.gen', 'labels.gen', 'flight.north', ''):
            self.assertIsNone(C.maker_of(gid), gid)

    @unittest.skipUnless(shutil.which('rsvg-convert'), 'rsvg-convert not installed')
    def test_shapes_take_their_makers_colour(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(C, 'SHEET', 1024):
            svg = os.path.join(tmp, 'map.svg')
            with open(svg, 'w', encoding='utf-8') as fh:
                fh.write(MAP)
            px = C.role_sheet(svg, LABELS)
        at = {'wall': (200, 104), 'door': (124, 124), 'hand': (104, 204), 'fountain': (144, 144), 'arrow': (164, 164),
              'label': (184, 184), 'leader': (194, 184)}
        want = {'wall': 'cartographer', 'door': 'cartographer', 'hand': 'by hand', 'fountain': 'decorator',
                'arrow': 'compose', 'label': 'decorator', 'leader': 'decorator'}
        for k, (u, v) in at.items():
            got = px.getpixel((u * 2, v * 2))
            self.assertLess(max(abs(a - b) for a, b in zip(got, C.MAKERS[want[k]])), 20, k)
        r, g, b = px.getpixel((500, 500))                  # the floor: a pale tint of the cartographer's blue
        self.assertTrue(b > r + 10 and r > 200)
        r, g, b = px.getpixel((20, 20))                    # the paper: compose's grey
        self.assertTrue(max(r, g, b) - min(r, g, b) <= 1 and r > 200)

    def test_a_map_made_from_other_files_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            paths = {n: os.path.join(tmp, n) for n in ('drawing.svg', 'map.svg', 'decor.svg')}
            with open(paths['drawing.svg'], 'w', encoding='utf-8') as fh:
                fh.write(SVG.format(''))
            with open(paths['map.svg'], 'w', encoding='utf-8') as fh:
                fh.write(MAP.replace('{hash}', C.file_hash(paths['drawing.svg'])))
            decor = SVG.format('<g id="landmarks"><path id="{}" d="M0,0 L1,1"/></g>')
            with open(paths['decor.svg'], 'w', encoding='utf-8') as fh:
                fh.write(decor.format('fountain'))
            self.assertEqual(C.stale_map(paths, LABELS), [])
            with open(paths['decor.svg'], 'w', encoding='utf-8') as fh:
                fh.write(decor.format('statue'))
            with open(paths['drawing.svg'], 'a', encoding='utf-8') as fh:
                fh.write(' ')
            self.assertEqual(C.stale_map(paths, [{'id': 'inn'}]), ['drawing.svg', 'decor.svg', 'labels.json'])


class FolderTests(unittest.TestCase):
    def test_a_cell_gets_eight_images_and_the_grid_lines_up_on_all_four(self):
        sheets = [Image.new('RGB', (C.SHEET, C.SHEET), v) for v in
                  ((240, 220, 160), C.NO_HEIGHT, (40, 40, 40), (230, 215, 180), (250, 250, 250))]
        with tempfile.TemporaryDirectory() as tmp:
            C.write_cell(tmp, sheets, (0.0, 10.0), 7, 8)
            self.assertEqual(sorted(os.listdir(tmp)), sorted(f'{n}.webp' for n in (
                *C.NAMES, 'cell-composite', 'cell-crop-grid', 'cell-composite-grid', 'cell-roles')))
            px = np.asarray(Image.open(os.path.join(tmp, 'cell-composite-grid.webp')).convert('RGB')).astype(int)
            self.assertEqual(px.shape, (3072, 3072, 3))
            for x, y in ((512, 700), (2048, 700), (512, 2236), (2048, 2236)):     # H-9's west border on each
                self.assertLess(np.abs(px[y, x] - C.PURPLE).max(), 40)

    def test_the_height_key_lies_over_the_grid(self):
        h = Image.new('RGB', (1536, 1536), C.NO_HEIGHT)
        grid = C.locating_grid(h, 7, 8, C.GRID_K)
        a, b = np.asarray(C.height_key(h, 0.0, 10.0)), np.asarray(C.height_key(h, 0.0, 10.0, over=grid))
        self.assertTrue((a[8:308, 1444:1528] == b[8:308, 1444:1528]).all())
        self.assertFalse((a == b).all())


class CommandTests(unittest.TestCase):
    def test_errors_are_plain(self):
        with tempfile.TemporaryDirectory() as tmp:
            b = C.Bundle('900', repo=tmp)
            with self.assertRaisesRegex(SystemExit, 'missing: .*frame.json'):
                C.build(b, 'a')
            with self.assertRaisesRegex(SystemExit, 'one folder'):
                C.build(b, '../a')

    def test_existing_cells_need_force(self):
        with tempfile.TemporaryDirectory() as tmp:
            b = C.Bundle('900', repo=tmp)
            os.makedirs(b.zone)
            with open(os.path.join(b.zone, 'drawing.svg'), 'w', encoding='utf-8') as fh:
                fh.write(SVG.format('<g id="floor-L0"><path d="M245,280 L250,280 L250,285 Z"/></g>'))
            os.makedirs(os.path.join(b.review, 'a', 'cells', 'H-9'))
            paths = {'drawing.svg': os.path.join(b.zone, 'drawing.svg')}
            with mock.patch.object(C, 'inputs', return_value=({}, {}, paths, [])):
                with self.assertRaisesRegex(SystemExit, 'not empty'):
                    C.build(b, 'a')
                with self.assertRaisesRegex(SystemExit, 'nothing is drawn in A-1'):
                    C.build(b, 'b', only=['A-1'])


if __name__ == '__main__':
    unittest.main()
