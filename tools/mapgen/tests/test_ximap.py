"""agent/ximap.py (SPEC 26): corners, sizes, one place in every type, gridlines, missing data and its exit codes, the
sandbox's limits, both drawing layouts, and the repository's own types. Made-up pictures only."""
import contextlib
import importlib.util
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from types import SimpleNamespace

import numpy as np
from PIL import Image

from tools.mapgen import osys

HERE = os.path.dirname(os.path.abspath(__file__))
XIMAP = os.path.join(HERE, '..', 'agent', 'ximap.py')
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
RSVG = shutil.which('rsvg-convert') is not None
RED, GREEN, BLUE = (220, 0, 0), (0, 160, 0), (0, 0, 220)
MARK = (1000, 1000, 1016, 1016)            # px of the map: a 16 px square drawn into every picture


def load(path, name='ximap_under_test'):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


X = load(XIMAP, 'ximap')


def write_image(folder, name, arr, **side):
    Image.fromarray(arr).save(os.path.join(folder, f'{name}.webp'), lossless=True)
    with open(os.path.join(folder, f'{name}.json'), 'w', encoding='utf-8') as fh:
        json.dump({'size': [arr.shape[1], arr.shape[0]], 'tiles': None, **side}, fh)


def tile(folder, name, side=512, empty=(90, 90, 90)):
    """Store a picture that is there in tiles of `side` px, as imgio does one over 16383 px: `<name>.webp` goes, and a
    tile that is all `empty` is not written (None: every one is)."""
    whole, side_path = os.path.join(folder, f'{name}.webp'), os.path.join(folder, f'{name}.json')
    with Image.open(whole) as im:
        arr = np.asarray(im.convert('RGB'))
    osys.remove(whole)
    with open(side_path, encoding='utf-8') as fh:
        doc = json.load(fh)
    tiles, blank = [], []
    for r, y in enumerate(range(0, arr.shape[0], side)):
        for c, x in enumerate(range(0, arr.shape[1], side)):
            px = arr[y:y + side, x:x + side]
            if empty is not None and (px == empty).all():
                blank.append([x, y, side, side])
                continue
            Image.fromarray(px).save(os.path.join(folder, f'{name}.{r}_{c}.webp'), lossless=True)
            tiles.append({'file': f'{name}.{r}_{c}.webp', 'x': x, 'y': y, 'w': side, 'h': side})
    doc['tiles'] = tiles
    if blank:
        doc['empty'] = {'colour': list(empty), 'tiles': blank}
    osys.remove(side_path)                        # agent-in's are read-only links
    with open(side_path, 'w', encoding='utf-8') as fh:
        json.dump(doc, fh)


def marked(n, colour, ground=(255, 255, 255), shift=(0, 0)):
    """An n px picture of the map (n / 2048 pixels per px) with MARK in `colour`, drawn where (x + dx, y + dy) is."""
    k = n / 2048
    arr = np.zeros((n, n, 4 if len(ground) == 4 else 3), np.uint8)
    arr[:] = ground
    x0, y0, x1, y1 = (int((v + shift[i % 2]) * k) for i, v in enumerate(MARK))
    arr[y0:y1, x0:x1] = colour + ((255,) if arr.shape[2] == 4 else ())
    return arr


PX_DRAWING = '''<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">
<g id="square" data-name="Square">
<rect id="floor-1" class="rm-f-floor_built" x="900" y="900" width="200" height="200"/>
<line id="wall-1" class="rm-s-wall_built" x1="1008" y1="900" x2="1008" y2="1100"/>
<line id="wall-2" data-layer="walls-hidden" class="rm-s-wall_built" x1="900" y1="1050" x2="1100" y2="1050"/>
</g>
</svg>
'''
# The same in the 512 layout of the maps finished before (SPEC 9.2): map units, one group per layer.
OLD_DRAWING = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
<g id="floor-L0"><rect class="rm-f-floor_built" x="225" y="225" width="50" height="50"/></g>
<g id="walls"><line class="rm-m-wall_built" x1="252" y1="225" x2="252" y2="275"/></g>
</svg>
'''
DECOR = '''<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">
<g id="square" data-name="Square">
<circle id="fountain" data-layer="landmarks" class="rm-s-building rm-f-building" cx="1008" cy="1008" r="8"/>
</g>
</svg>
'''
# The surveyor's traced wall lines (extract/walls.svg): one group per layer, presentation on the group.
WALLS = '''<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">
<g id="walls-L0" fill="none" stroke="#e020c0">
<path id="wall-1" class="rm-s-wall_built" data-layer="walls" data-h="0.00" d="M1008.0000,960.0000 L1008.0000,1056.0000"/>
</g>
<g id="walls-L1" fill="none" stroke="#e020c0">
<path id="wall-2" class="rm-s-wall_built" data-layer="walls" data-h="5.00" d="M960.0000,1040.0000 L1056.0000,1040.0000"/>
</g>
</svg>
'''


class Base(unittest.TestCase):
    """A sandbox with a texture map (1024 px) and a height map (512 px) per layer, a game map moved 16 px east, water,
    a drawing and a decor. MARK is red in the texture of L0, green in L1's, high in the height maps, red in the game
    map where the shift puts it, and wet."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir)
        shutil.copy(XIMAP, self.dir)
        with open(os.path.join(self.dir, 'frame.json'), 'w') as fh:
            json.dump({'map': '900/0', 'zone': 900, 'map_id': 0, 'remapster_map': 1, 'units': 'px', 'size': 2048}, fh)
        for layer, colour, area in (('L0', RED, 5000), ('L1', GREEN, 100)):
            write_image(self.dir, f'texturemap.{layer}', marked(1024, colour, (90, 90, 90)))
            h = marked(512, (200, 200, 200), (40, 40, 40, 255))
            write_image(self.dir, f'heightmap.{layer}', h, height={'min': 0.0, 'max': 10.0},
                        range={'floor': [0.0, 10.0]}, coverage={'target_u2': area})
        write_image(self.dir, 'gamemap', marked(512, RED, (255, 255, 255, 255), (16, 0)), shift={'px_2048': [16, 0]})
        write_image(self.dir, 'water', marked(512, (100, 100, 100), (0, 0, 0, 0)), height={'min': 0.0, 'max': 1.0})
        os.makedirs(os.path.join(self.dir, 'style', 'stencils'))
        with open(os.path.join(REPO, 'assets/style/tokens.css'), encoding='utf-8') as fh:
            css = ''.join(re.findall(r'^\.rm-[sfc]-.*\n', fh.read(), re.M))       # as agent-in places it: px only
        with open(os.path.join(self.dir, 'style', 'tokens.css'), 'w') as fh:
            fh.write(css)
        for d in ('out', 'views', 'scratch'):
            os.makedirs(os.path.join(self.dir, d))
        self.put('drawing.svg', PX_DRAWING)
        self.put('decor.svg', DECOR)
        self.put('walls.svg', WALLS)
        self.put('walkable.geojson', json.dumps({'type': 'FeatureCollection', 'units': 'px', 'features': [
            {'type': 'Feature', 'properties': {'kind': 'walkable', 'level': 0},
             'geometry': {'type': 'Polygon', 'coordinates': [[[900, 900], [1100, 900], [1100, 1100], [900, 900]]]}}]}))
        self.x = load(os.path.join(self.dir, 'ximap.py'))

    def put(self, name, text):
        with open(os.path.join(self.dir, name), 'w', encoding='utf-8') as fh:
            fh.write(text)

    def run_x(self, *args, code=0):
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()) as err:
            got = self.x.main(list(args))
        self.assertEqual(got, code, err.getvalue())
        self.err = err.getvalue()
        return {line.split()[-1]: line.split()[0] for line in out.getvalue().splitlines()}

    def image(self, path):
        with Image.open(path) as im:
            return np.asarray(im.convert('RGB')).astype(int)


def centre_of(mask):
    ys, xs = np.nonzero(mask)
    return xs.mean(), ys.mean()


class Corners(unittest.TestCase):
    def test_forms(self):
        self.assertEqual(X.parse_box('H-8', 'H-8'), (960, 960, 1088, 1088))
        self.assertEqual(X.parse_box('h8', 'I-9'), (960, 960, 1216, 1216))
        self.assertEqual(X.parse_box('H-8/b3', 'H-8/b3'), (992, 1024, 1024, 1056))
        self.assertEqual(X.parse_box('1200,640', 'O-15'), (1200, 640, 1984, 1984))
        self.assertEqual(X.parse_box('1200.7, 640.2', '1300.2,700'), (1200, 640, 1301, 700))
        self.assertEqual(X.parse_box('-64,-64', 'A-1'), (-64, -64, 192, 192))

    def test_wrong(self):
        for a, b in (('H-8', 'G-7'), ('P-1', 'P-2'), ('H-16', 'H-16'), ('H-8/e1', 'H-8'), ('12', '13,14'),
                     ('2100,0', '2200,10')):
            with self.subTest(a=a, b=b), self.assertRaises(X.Wrong):
                X.parse_box(a, b)

    def test_size_limit_says_what_fits(self):
        X.check_size((0, 0, 2048, 2048), 2)
        with self.assertRaises(X.Wrong) as e:
            X.check_size((0, 0, 2048, 2048), 4)
        self.assertIn('--zoom 2', str(e.exception))
        self.assertIn('1024 x 1024', str(e.exception))


class Keys(unittest.TestCase):
    def test_a_key_with_the_0_of_one_map(self):
        for given, want in ((['151/1', '0', 'A-1', 'O-15'], ['151', '1', 'A-1', 'O-15']),
                            (['151/1', 'A-1', 'O-15'], ['151', '1', 'A-1', 'O-15']),
                            (['151/1', '0', '0', '0', '640', '640'], ['151', '1', '0', '0', '640', '640']),
                            (['151/1', '0', '0', '640', '640'], ['151', '1', '0', '0', '640', '640']),    # 0,0 in PowerShell
                            (['151/1', '--finding', 'F001'], ['151', '1', '--finding', 'F001']),
                            (['246', '0', 'A-1', 'O-15'], ['246', '0', 'A-1', 'O-15'])):
            self.assertEqual(X.split_key(['crop', *given]), ['crop', *want])
        self.assertEqual(X.split_key(['types', '151/1', '0']), ['types', '151', '1'])


class Kept(unittest.TestCase):
    """ximap.KEEP (cells.py's fill pass): the files a process keeps decoded give the pixels a fresh decode gives."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir)
        self.addCleanup(X._kept.clear)
        self.addCleanup(setattr, X, 'KEEP', 0)
        self.arr = np.random.default_rng(3).integers(0, 255, (300, 400, 3), np.uint8)
        write_image(self.dir, 'one', self.arr)
        write_image(self.dir, 'tiled', self.arr)
        tile(self.dir, 'tiled', 128, None)

    def windows(self, name):
        return [X.read_window(self.dir, name, *w) for w in ((0, 0, 400, 300), (100, 50, 200, 200), (390, 290, 30, 30))]

    def test_the_same_pixels(self):
        for name in ('one', 'tiled'):
            X.KEEP = 0
            X._kept.clear()
            want = self.windows(name)
            self.assertEqual(X._kept, {})
            X.KEEP = 2
            for got, w in zip(self.windows(name), want):
                np.testing.assert_array_equal(got, w)
            self.assertLessEqual(len(X._kept), 2)                    # of 12 tiles, the last two
            np.testing.assert_array_equal(want[0][..., :3], self.arr)

    def test_a_file_written_again_is_decoded_again(self):
        X.KEEP = 2
        self.windows('one')
        write_image(self.dir, 'one', 255 - self.arr)
        path = os.path.join(self.dir, 'one.webp')
        st = os.stat(path)
        os.utime(path, ns=(st.st_atime_ns, st.st_mtime_ns + 10 ** 9))   # a newer file even on a coarse clock
        np.testing.assert_array_equal(self.windows('one')[0][..., :3], 255 - self.arr)


class Sizes(Base):
    def test_zoom_and_box(self):
        for zoom in (1, 2, 4, 8, 16):
            with self.subTest(zoom=zoom):
                out = self.run_x('crop', '900', '0', '992,992', '1024,1040', '--zoom', str(zoom), '--maps',
                                 'texture,height,gamemap,floorplan')
                for label in ('texture:L0', 'height:L0', 'gamemap', 'floorplan'):
                    self.assertEqual(self.image(out[label]).shape[:2], (48 * zoom, 32 * zoom))

    def test_any_whole_zoom_and_map_as_map1(self):
        """SPEC 29: --zoom takes any whole number from 1 to 16, and the map `0`, the game's number, or `map1`, Remapster's."""
        out = self.run_x('crop', '900', 'map1', '992,992', '1024,1040', '--zoom', '3', '--maps', 'texture')
        self.assertEqual(self.image(out['texture:L0']).shape[:2], (48 * 3, 32 * 3))
        for zoom in ('0', '17'):
            with self.assertRaises(SystemExit):
                with contextlib.redirect_stderr(io.StringIO()):
                    self.x.main(['crop', '900', '0', 'H-8', 'H-8', '--zoom', zoom, '--maps', 'texture'])
        self.assertEqual(self.x.map_number('Map2'), 'map2')

    def test_map_runs_the_preview_when_there_is_none(self):
        """SPEC 29: in a drawing role's sandbox, `map` with no preview yet runs `mg compose --preview` for it (through
        the repository REMAPSTER_REPO names), then draws it."""
        repo = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, repo)
        self.put('MANIFEST.txt', '# role: decorator\n')
        with open(os.path.join(repo, 'mg.py'), 'w', encoding='utf-8') as fh:
            fh.write('import os, shutil, sys\nos.chdir(%r)\nopen("args.txt", "w").write(" ".join(sys.argv[1:]))\n'
                     'os.makedirs("preview", exist_ok=True)\nshutil.copyfile("out/drawing.svg", "preview/map.svg")\n'
                     'print("geometry check: 0 errors")\n' % self.dir)
        with open(os.path.join(repo, 'mg.cmd' if os.name == 'nt' else 'mg'), 'w', encoding='utf-8') as fh:
            fh.write(f'@"{sys.executable}" "%~dp0mg.py" %*\n' if os.name == 'nt' else
                     f'#!/bin/sh\nexec "{sys.executable}" "{repo}/mg.py" "$@"\n')
        os.chmod(fh.name, 0o755)
        self.put(os.path.join('out', 'drawing.svg'), PX_DRAWING)
        self.run_x('crop', '900', '0', 'H-8', 'H-8', '--maps', 'map', code=X.ALL_MISSING)   # no repository named
        self.assertIn('through the sandbox', self.err)
        os.environ['REMAPSTER_REPO'] = repo
        self.addCleanup(os.environ.pop, 'REMAPSTER_REPO')
        out = self.run_x('crop', '900', '0', 'H-8', 'H-8', '--maps', 'map')
        self.assertIn('map', out)
        with open(os.path.join(self.dir, 'args.txt')) as fh:
            self.assertEqual(fh.read().split(), ['compose', '900/0', '--preview', '--role', 'decorator'])
        self.assertIn('compose --preview: geometry check: 0 errors', self.err)

    def test_too_large(self):
        self.run_x('crop', '900', '0', '0,0', '2048,2048', '--zoom', '4', '--maps', 'texture', code=X.WRONG)
        self.assertIn('--zoom 2', self.err)


class Alignment(Base):
    def test_one_place_in_every_type(self):
        """MARK lies at the same pixels in the texture, height, steps, game map (moved back by its shift), water and
        the overlays; the drawing's wall at x = 1008 runs through its middle."""
        out = self.run_x('crop', '900', '0', '960,960', '1056,1056', '--zoom', '4', '--maps',
                         'texture,texture:L1,height,gamemap,water' + (',gamemap-overlay,floorplan' if RSVG else ''))
        want = ((1008 - 960) * 4, (1008 - 960) * 4)
        for label, colour in (('texture:L0', RED), ('texture:L1', GREEN), ('gamemap', RED)):
            a = self.image(out[label])
            mask = (a[..., 1] < 128) if label == 'gamemap' else (np.abs(a - colour).sum(-1) < 60)   # blurred: half way
            mask[-24:] = False                                  # the source line
            self.assertAlmostEqual(mask.sum(), 64 * 64, delta=128 if label == 'gamemap' else 0, msg=label)
            self.assertEqual(centre_of(mask), (want[0] - 0.5, want[1] - 0.5), label)
        h = self.image(out['height:L0'])
        hot = h[..., 0] > 150                                   # red: the high square
        self.assertEqual(centre_of(hot & (np.abs(h - h[want[1], want[0]]).sum(-1) < 5)), (want[0] - 0.5, want[1] - 0.5))
        w = self.image(out['water'])
        self.assertEqual(centre_of(np.all(w == X.WATER, -1)), (want[0] - 0.5, want[1] - 0.5))
        if RSVG:
            red = self.image(out['gamemap-overlay'])
            line = (red[..., 0] > 200) & (red[..., 1] < 60) & (red[..., 2] < 60)
            cols = np.nonzero(line[40])[0]                      # a row above MARK: only the wall
            self.assertAlmostEqual(cols.mean(), want[0], delta=1.5)

    def test_off_the_map(self):
        out = self.run_x('crop', '900', '0', '-64,-64', 'A-1', '--maps', 'texture')
        a = self.image(out['texture:L0'])
        self.assertEqual(tuple(a[10, 10]), X.OFF_MAP)
        self.assertEqual(tuple(a[100, 100]), (90, 90, 90))

    def test_steps(self):
        out = self.run_x('crop', '900', '0', '960,960', '1056,1056', '--zoom', '2', '--maps', 'steps')
        a = self.image(out['steps:L0'])
        blue = np.all(a == X.STEP_BLUE, -1)
        self.assertTrue(blue[(1008 - 960) * 2, (1000 - 960) * 2 - 1:(1000 - 960) * 2 + 1].all())   # the square's edge
        self.assertFalse(blue[10, 10])


class Grid(Base):
    def test_lines_and_names(self):
        plain = self.run_x('crop', '900', '0', 'H-8', 'H-8', '--zoom', '4', '--maps', 'texture')
        grid = self.run_x('crop', '900', '0', 'H-8', 'H-8', '--zoom', '4', '--gridlines', '--maps', 'texture')
        a, b = self.image(plain['texture:L0']), self.image(grid['texture:L0'])
        self.assertEqual(a.shape, b.shape)
        purple = (np.abs(b - X.PURPLE).sum(-1) < 40)
        drawn = np.abs(a - b).sum(-1) > 30
        self.assertTrue(drawn[:, 128].sum() > 400)             # the line between sub-cells a and b, 32 px in
        self.assertTrue(drawn[256, :].sum() > 400)             # between rows 2 and 3
        self.assertTrue(purple[:, :4].sum() > 400)             # the cell's own border, heavy
        self.assertTrue(purple[:40, :60].sum() > 50)           # "H-8" in the corner
        self.assertFalse(drawn[200:220, 200:220].any())       # nothing in the middle of a sub-cell

    def test_names_of_a_cut_cell(self):
        """A box that starts inside a cell names the cell where it cuts in."""
        b = self.image(self.run_x('crop', '900', '0', '1000,1000', '1088,1088', '--zoom', '4', '--gridlines', '--maps',
                                  'texture')['texture:L0'])
        self.assertTrue((np.abs(b[:40, :60] - X.PURPLE).sum(-1) < 40).sum() > 50)


@unittest.skipUnless(RSVG, 'needs rsvg-convert')
class Types(Base):
    def test_each_type(self):
        keys = [k for k, t in X.TYPES.items() if not t.repo and k not in ('map', 'roles', 'original')]   # no preview, no reviewer
        out = self.run_x('crop', '900', '0', '960,960', '1056,1056', '--zoom', '2', '--ruler', '--maps', ','.join(keys))
        sizes = {self.image(p).shape for label, p in out.items() if label != 'sheet'}
        self.assertEqual(len(sizes), 1, sizes)                 # with --ruler too: every picture one size
        self.assertEqual(len(out), len(keys) + 1)

    def test_floorplan_and_decor_colours(self):
        out = self.run_x('crop', '900', '0', '960,960', '1056,1056', '--zoom', '2', '--maps', 'floorplan,decor,'
                         'texture-decor')
        plan = self.image(out['floorplan'])
        self.assertLess(plan[20, 96].sum(), 200)               # the wall in ink
        self.assertEqual(tuple(plan[20, 40]), (0xf1, 0xda, 0xa4))   # floor_built
        dec = self.image(out['texture-decor:L0'])
        self.assertTrue(((dec[..., 2] > 150) & (dec[..., 0] < 60)).any())   # the fountain in blue
        self.assertIn('decor: from decor.svg (', self.err)

    def test_walls_of_each_layer(self):
        out = self.run_x('crop', '900', '0', '960,960', '1056,1056', '--zoom', '2', '--maps', 'walls:all')
        self.assertEqual(set(out), {'walls:L0', 'walls:L1', 'sheet'})
        for layer, (x, y) in (('L0', (96, 20)), ('L1', (20, 160))):      # wall-1 at x 1008, wall-2 at y 1040
            a = self.image(out[f'walls:{layer}'])
            magenta = (a[..., 0] > 180) & (a[..., 1] < 80) & (a[..., 2] > 150)
            with self.subTest(layer=layer):
                self.assertTrue(magenta[y - 4:y + 5, x - 4:x + 5].any())
                self.assertLess(magenta.mean(), 0.05)                    # only that layer's line
        self.put('walls.svg', WALLS.replace('walls-L1', 'walls-L7'))
        self.run_x('crop', '900', '0', '960,960', '1056,1056', '--maps', 'walls:L1', code=X.ALL_MISSING)
        self.assertIn('walls.svg has no lines for trim L1', self.err)

    def test_out_first(self):
        self.put(os.path.join('out', 'drawing.svg'), PX_DRAWING.replace('x1="1008" y1="900" x2="1008"',
                                                                         'x1="1040" y1="900" x2="1040"'))
        out = self.run_x('crop', '900', '0', '960,960', '1056,1056', '--zoom', '2', '--maps', 'floorplan')
        self.assertIn("floorplan: from out/drawing.svg (the agent's own, ", self.err)
        self.assertLess(self.image(out['floorplan'])[20, 160].sum(), 200)

    def test_old_layout(self):
        """A drawing in the 512 viewBox and map units draws in the same place, though the sandbox's tokens.css has
        only the px classes."""
        new = self.image(self.run_x('crop', '900', '0', '960,960', '1056,1056', '--zoom', '2', '--maps', 'floorplan')
                         ['floorplan'])
        self.put('drawing.svg', OLD_DRAWING)
        old = self.image(self.run_x('crop', '900', '0', '960,960', '1056,1056', '--zoom', '2', '--maps', 'floorplan')
                         ['floorplan'])
        dark = lambda a: np.nonzero(a[20].sum(-1) < 300)[0]
        self.assertAlmostEqual(dark(old).mean(), dark(new).mean(), delta=1)
        self.assertEqual(len(dark(old)), len(dark(new)))
        self.assertEqual(tuple(old[20, 40]), tuple(new[20, 40]))

    def test_preview_map(self):
        """`map` in a sandbox is compose --preview's map.svg, drawn at the zoom, not enlarged."""
        os.makedirs(os.path.join(self.dir, 'preview'))
        self.put(os.path.join('preview', 'map.svg'), '<svg xmlns="http://www.w3.org/2000/svg" width="2048" '
                 'height="2048" viewBox="0 0 512 512"><rect x="250" y="250" width="0.25" height="10" fill="#000"/></svg>')
        a = self.image(self.run_x('crop', '900', '0', '992,992', '1024,1024', '--zoom', '16', '--maps', 'map')['map'])
        cols = np.nonzero(a[200].sum(-1) < 100)[0]
        self.assertEqual((cols.min(), cols.max()), ((1000 - 992) * 16, (1001 - 992) * 16 - 1))


class Filters(Base):
    """--filter and the single values: nothing changes without them; pictures only, before the overlays; the use log."""
    BOX = ('crop', '900', '0', '940,940', '1080,1080', '--zoom', '2')

    def setUp(self):
        super().setUp()
        rng = np.random.default_rng(1)            # a texture with tones to stretch, empty paper along its left
        a = np.repeat(rng.integers(20, 70, (1024, 1024, 1), np.uint8), 3, axis=2) + np.uint8([0, 25, 5])
        a[:, :480] = self.x.EMPTY
        write_image(self.dir, 'texturemap.L0', a)

    def bytes_of(self, folder):
        out = {}
        for n in sorted(os.listdir(folder)):
            with open(os.path.join(folder, n), 'rb') as fh:
                out[n] = fh.read()
        return out

    def draw(self, sub, maps, *args, code=0):
        folder = os.path.join(self.dir, 'scratch', sub)
        return folder, self.run_x(*self.BOX, '--maps', maps, *args, '--out', folder, code=code)

    def test_neutral_values_change_nothing(self):
        maps = 'texture,gamemap,height,water'
        a, _ = self.draw('a', maps, '--gridlines')
        b, _ = self.draw('b', maps, '--gridlines', '--gamma', '1', '--local-contrast', '0', '--saturation', '1.0')
        self.assertEqual(self.bytes_of(a), self.bytes_of(b))
        self.assertFalse([n for n in os.listdir(a) if 'filter' in n])

    def test_limits(self):
        for args, said in ((('--gamma', '9'), '--gamma 9: give a number from 0.25 to 4 (1 changes nothing)'),
                           (('--brightness', '-1'), 'from 0.25 to 4'), (('--contrast', 'nan'), 'from 0.25 to 4'),
                           (('--local-contrast', '5'), 'from 0 to 4 (0 changes nothing)'),
                           (('--saturation', 'much'), 'from 0 to 4'),
                           (('--filter', 'night'), 'no such preset; the presets: dark, detail')):
            self.draw('a', 'texture', *args, code=X.WRONG)
            self.assertIn(said, self.err)

    def test_preset_and_value(self):
        _, got = self.draw('a', 'texture', '--filter', 'dark', '--gamma', '1.5')
        path = got['texture:L0']
        self.assertTrue(path.endswith('-filter-dark-gamma1.5.png'), path)
        with open(path[:-4] + '.json') as fh:
            side = json.load(fh)
        want = {**X.PRESETS['dark'][0], 'gamma': 1.5}
        self.assertEqual(side['panels'][0]['filter'], {'preset': 'dark', 'values': want})
        plain, _ = self.draw('b', 'texture', *[w for k, v in want.items() for w in (X.option(k), str(v))])
        same, = [n for n in os.listdir(plain) if n.endswith('.png')]
        a, b = self.image(path), self.image(os.path.join(plain, same))
        self.assertTrue((a[:-20] == b[:-20]).all())            # but for the line at the bottom
        own = self.x.filter_of(self.args('--filter', 'dark', '--local-contrast', '0', '--gamma', '1', '--brightness',
                                         '1', '--saturation', '1'))
        self.assertIsNone(own)

    def args(self, *words):
        import argparse
        p = argparse.ArgumentParser()
        self.x.add_filters(p)
        return p.parse_args(words)

    def test_presets_are_within_limits(self):
        for values, why in X.PRESETS.values():
            self.assertTrue(why)
            for k, v in values.items():
                self.assertTrue(X.FILTERS[k][1] <= v <= X.FILTERS[k][2], k)

    def test_dark_lifts_the_dark_and_leaves_the_paper(self):
        a, b = (self.image(self.draw(s, 'texture', *w)[1]['texture:L0'])[:-20]
                for s, w in (('a', ()), ('b', ('--filter', 'dark'))))
        paper = (a == X.EMPTY).all(-1)
        self.assertTrue(paper.any() and not paper.all())
        self.assertTrue((b[paper] == X.EMPTY).all())
        self.assertGreater(b[~paper].mean(), a[~paper].mean() + 30)

    def test_types_whose_colours_mean_something(self):
        a, _ = self.draw('a', 'height,water')
        b, _ = self.draw('b', 'height,water', '--filter', 'dark')
        self.assertEqual(self.bytes_of(a), self.bytes_of(b))
        self.assertIn('no filter on height:L0, water', self.err)
        self.assertFalse(os.path.exists(os.path.join(os.path.dirname(self.dir), X.USES)))

    @unittest.skipUnless(RSVG, 'needs rsvg-convert')
    def test_a_wall_two_layers_have_is_on_both_their_pictures(self):
        count = lambda s: int((self.image(self.draw(s, 'walls:L0')[1]['walls:L0'])[:-20] == (224, 32, 192)).all(-1).sum())
        alone = count('a')
        p = os.path.join(self.dir, 'walls.svg')
        with open(p) as fh:
            text = fh.read()
        with open(p, 'w') as fh:
            fh.write(text.replace('data-h="5.00"', 'data-h="5.00" data-also="L0"'))
        self.assertGreater(count('b'), 1.5 * alone)

    @unittest.skipUnless(RSVG, 'needs rsvg-convert')
    def test_overlays_keep_their_colours(self):
        for maps, colour in (('texture-overlay', (224, 0, 0)), ('steps', X.STEP_BLUE), ('walls', (224, 32, 192))):
            seen = []
            for s, w in (('a', ()), ('b', ('--brightness', '0.5', '--saturation', '0'))):
                _, got = self.draw(s, maps, *w)
                seen.append((self.image(got[f'{maps}:L0'])[:-20] == colour).all(-1))
            self.assertTrue(seen[0].any(), maps)
            self.assertTrue((seen[0] == seen[1]).all(), maps)
        grid = [(self.image(self.draw(s, 'texture', '--gridlines', *w)[1]['texture:L0'])[:-20] == X.PURPLE).all(-1)
                for s, w in (('c', ()), ('d', ('--saturation', '0')))]
        self.assertTrue(grid[0].any() and (grid[0] == grid[1]).all())

    def test_a_place_looks_the_same_in_any_box(self):
        pics = []
        for box in ((960, 960, 1100, 1100), (1000, 900, 1300, 1080)):
            v = self.x.View(self.x.Sandbox(self.dir), box, 2, filter=self.x.filter_of(self.args('--filter', 'detail')))
            pics.append((box, np.asarray(v.texture('L0')).astype(int)))
        cut = [a[(960 - y0) * 2:(1080 - y0) * 2, (1000 - x0) * 2:(1100 - x0) * 2] for (x0, y0, _, _), a in pics]
        self.assertEqual(cut[0].shape, (240, 200, 3))
        self.assertLessEqual(np.abs(cut[0] - cut[1]).max(), 1)

    def test_sheet_says_so_on_the_filtered_panels(self):
        _, got = self.draw('a', 'texture,height', '--filter', 'detail')
        self.assertIn('-filter-detail.png', got['sheet'])
        self.assertNotIn('filter', os.path.basename(got['height:L0']))
        with open(got['sheet'][:-4] + '.json') as fh:
            panels = {p['type']: p for p in json.load(fh)['panels']}
        self.assertEqual(panels['texture:L0']['filter']['preset'], 'detail')
        self.assertNotIn('filter', panels['height:L0'])

    def test_use_log(self):
        """A line per command in the run folder, with the sandbox's role and its round."""
        run = os.path.join(self.dir, 'run')
        box = os.path.join(run, 'agent-in')
        os.makedirs(run)
        shutil.copytree(self.dir, box, ignore=shutil.ignore_patterns('run'))
        with open(os.path.join(box, 'MANIFEST.txt'), 'w') as fh:
            fh.write('# agent-in\n# role: cartographer\n')
        with open(os.path.join(run, 'run.json'), 'w') as fh:
            json.dump({'roles': {'cartographer': {'runs': [{'round': 0}, {'round': 1}]}}}, fh)
        self.x = load(os.path.join(box, 'ximap.py'))
        self.run_x(*self.BOX, '--maps', 'texture,height')
        log = os.path.join(run, X.USES)
        self.assertFalse(os.path.exists(log))
        self.run_x(*self.BOX, '--maps', 'texture,gamemap,height', '--filter', 'dark', '--gamma', '3')
        with open(log) as fh:
            line, = map(json.loads, fh)
        self.assertTrue(line.pop('at'))
        self.assertEqual(line, {'map': '900/0', 'role': 'cartographer', 'round': 'r1', 'tool': 'crop',
                                'types': ['texture:L0', 'gamemap'], 'box': [940, 940, 1080, 1080], 'zoom': 2,
                                'preset': 'dark', 'values': {**X.PRESETS['dark'][0], 'gamma': 3.0}})

    def test_use_log_of_the_zone_reviewer(self):
        """Its folder holds no single map's frame.json: the line names it all the same, and nothing is raised."""
        run = os.path.join(self.dir, 'zone')
        box = os.path.join(run, 'review-in')
        os.makedirs(box)
        with open(os.path.join(run, 'run.json'), 'w') as fh:
            json.dump({'roles': {'zone-reviewer': {'runs': [{'round': 0}]}}}, fh)
        filt = SimpleNamespace(record={'preset': 'dark', 'values': {}})
        X.log_use(run, box, 'view', '900/2', filt)                        # no manifest: nobody's
        with open(os.path.join(box, 'MANIFEST.txt'), 'w') as fh:
            fh.write('# review-in\n# role: zone-reviewer\n')
        X.log_use(run, box, 'view', '900/2', filt)
        with open(os.path.join(run, 'run.json'), 'w') as fh:
            fh.write('{')
        X.log_use(run, box, 'view', '900/2', filt)                        # a torn run.json: the role without its round
        with open(os.path.join(run, X.USES)) as fh:
            got = [json.loads(x) for x in fh]
        self.assertEqual([(x['role'], x['round'], x['map']) for x in got],
                         [(None, None, '900/2'), ('zone-reviewer', 'r0', '900/2'), ('zone-reviewer', None, '900/2')])


class MissingData(Base):
    def test_some_missing(self):
        os.remove(os.path.join(self.dir, 'water.json'))
        out = self.run_x('crop', '900', '0', 'H-8', 'H-8', '--maps', 'texture,water,map,roles,height:merged',
                         code=X.SOME_MISSING)
        self.assertEqual(set(out), {'texture:L0', 'sheet'})
        lines = [x for x in self.err.splitlines() if 'not available' in x]
        self.assertEqual(len(lines), 4)
        self.assertIn('water: not available: no water.webp', self.err)
        self.assertIn('map: not available: no preview/map.svg; made by `mapgen compose 900/0 --preview`', self.err)
        a = self.image(out['sheet'])
        self.assertTrue((np.abs(a - (150, 0, 0)).sum(-1) < 30).any())          # the panels say so in red

    def test_none_available(self):
        out = self.run_x('crop', '900', '0', 'H-8', 'H-8', '--maps', 'map', code=X.ALL_MISSING)
        self.assertEqual(out, {})

    def test_nothing_drawn_yet_and_broken_files(self):
        self.put('drawing.svg', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 2048"><g id="a"/></svg>')
        self.run_x('crop', '900', '0', 'H-8', 'H-8', '--maps', 'floorplan', code=X.ALL_MISSING)
        self.assertIn('nothing is drawn in drawing.svg yet', self.err)
        self.put(os.path.join('out', 'drawing.svg'), '<svg')
        self.run_x('crop', '900', '0', 'H-8', 'H-8', '--maps', 'floorplan,texture', code=X.SOME_MISSING)
        self.assertIn('out/drawing.svg does not parse', self.err)

    def test_wrong_arguments(self):
        for args in (('crop', '900', '0', 'H-8', 'H-8', '--maps', 'textures'),
                     ('crop', '900', '0', 'H-8', 'H-8', '--maps', 'texture:L7'),
                     ('crop', '900', '0', 'H-8', 'H-8', '--maps', 'gamemap:L0'),
                     ('crop', '901', '0', 'H-8', 'H-8', '--maps', 'texture'),
                     ('crop', '900', '0', 'H-8', 'G-8', '--maps', 'texture')):
            with self.subTest(args=args):
                self.run_x(*args, code=X.WRONG)

    def test_exit_codes_from_the_shell(self):
        """No traceback for expected cases; the codes reach the shell."""
        for maps, code in (('texture', 0), ('texture,map', 3), ('map', 4), ('nope', 2)):
            r = subprocess.run([sys.executable, os.path.join(self.dir, 'ximap.py'), 'crop', '900', '0', 'H-8', 'H-8',
                                '--maps', maps], capture_output=True, text=True)
            self.assertEqual(r.returncode, code, r.stderr)
            self.assertNotIn('Traceback', r.stderr)

    def test_types(self):
        os.remove(os.path.join(self.dir, 'decor.svg'))
        self.run_x('types')
        r = subprocess.run([sys.executable, os.path.join(self.dir, 'ximap.py'), 'types'], capture_output=True, text=True)
        text = r.stdout
        for key in X.TYPES:
            self.assertIn(key, text)
        self.assertIn('yes: L0, L1', text)                    # the layer with the most floor first
        self.assertIn('no: no out/decor.svg; made by the decorator', text)
        self.assertIn('roles.svg; made by agent-in, in the reviewer\'s sandbox only', text)


class Limits(Base):
    def test_a_link_out_of_the_sandbox(self):
        outside = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, outside)
        with open(os.path.join(outside, 'drawing.svg'), 'w') as fh:
            fh.write(PX_DRAWING)
        os.symlink(os.path.join(outside, 'drawing.svg'), os.path.join(self.dir, 'out', 'drawing.svg'))
        self.run_x('crop', '900', '0', 'H-8', 'H-8', '--maps', 'floorplan', code=X.WRONG)
        self.assertIn('leads out of this folder', self.err)

    def test_out_stays_in_views_or_scratch(self):
        self.run_x('crop', '900', '0', 'H-8', 'H-8', '--maps', 'texture', '--out', os.path.join(self.dir, 'scratch', 'a'))
        for bad in (os.path.join(self.dir, 'out'), tempfile.gettempdir()):
            self.run_x('crop', '900', '0', 'H-8', 'H-8', '--maps', 'texture', '--out', bad, code=X.WRONG)

    def test_reads_only_its_folder(self):
        """Every file a crop opens is in the sandbox, and none of the floor the checks keep back."""
        opened = []
        real = open

        def spy(path, *a, **k):
            opened.append(os.path.realpath(path))
            return real(path, *a, **k)
        image_open = Image.open

        def spy_image(path, *a, **k):
            opened.append(os.path.realpath(path))
            return image_open(path, *a, **k)
        import builtins
        builtins.open, Image.open = spy, spy_image
        try:
            self.run_x('crop', '900', '0', 'H-8', 'I-9', '--maps', ','.join(k for k, t in X.TYPES.items() if not t.repo),
                       code=X.SOME_MISSING)
        finally:
            builtins.open, Image.open = real, image_open
        root = os.path.realpath(self.dir)
        reads = [p for p in opened if not p.startswith(tempfile.gettempdir() + os.sep + 'tmp') or p.startswith(root)]
        self.assertTrue(reads)
        for p in reads:
            self.assertTrue(p.startswith(root) or p.startswith(os.path.dirname(os.__file__)) or 'site-packages' in p
                            or '/fonts/' in p or 'PIL' in p, p)
        self.assertFalse([p for p in opened if os.path.basename(p) in ('edges.geojson', 'floor.geojson')])

    def test_never_the_art(self):
        for path in (XIMAP, os.path.join(HERE, '..', 'ximap_repo.py')):
            with open(path, encoding='utf-8') as fh:
                text = fh.read()
            for word in ('img/maps', 'assets/examples', 'art.png', "'ref'", 'art_path', 'ART_DIR'):
                self.assertNotIn(word, text, path)


class RepoMode(unittest.TestCase):
    """Outside a sandbox: zones/ and the work root of a made-up map, its run's work first, --from zones."""

    def setUp(self):
        from tools.mapgen import sandbox
        from tools.mapgen.tests import test_compose as TC
        from tools.mapgen.tests import test_sandbox as TS
        self.TS, self.sandbox = TS, sandbox
        self.repo = TC.TempRepo().__enter__()
        self.repo.code()
        self.b = TS.make_map(self.repo)
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:
            fh.write(TS.DRAWING)                       # the finished map's, in the 512 layout
        os.makedirs(os.path.join(self.b.root, 'agent-in', 'out'))
        with open(os.path.join(self.b.root, 'agent-in', 'out', 'drawing.svg'), 'w') as fh:
            fh.write(TS.PX_DRAWING.replace('width="800"', 'width="400"'))   # the run's newer work: half the street

    def tearDown(self):
        self.sandbox._unlock(self.repo.root)
        self.repo.__exit__()

    def ximap(self, *args, code=0):
        r = subprocess.run([sys.executable, os.path.join(self.repo.root, 'tools', 'mapgen', 'agent', 'ximap.py'),
                            *map(str, args)], capture_output=True, text=True, cwd=self.repo.root)
        self.assertEqual(r.returncode, code, r.stderr)
        self.assertNotIn('Traceback', r.stderr)
        self.err = r.stderr
        return {line.split()[-1]: line.split()[0] for line in r.stdout.splitlines()}

    def test_writes_to_the_run(self):
        out = self.ximap('crop', '900', '0', '0,0', '256,256', '--maps', 'texture')
        self.assertTrue(out['texture:L0'].startswith(os.path.join(self.b.root, 'views')), out)
        self.assertIn('texture:L0: from ', self.err)

    def test_a_texture_in_tiles(self):
        """The repository's own stamp and out-of-date check take a texture stored in tiles too."""
        folder = next(d for d in (self.b.extract, self.b.cache) if os.path.exists(os.path.join(d, 'texturemap.L0.json')))
        tile(folder, 'texturemap.L0', 1024, None)
        os.makedirs(self.b.extract, exist_ok=True)
        for n in os.listdir(folder):                        # as the replay leaves it, older than trim.json
            if n.startswith('texturemap.L0.') and folder != self.b.extract:
                shutil.move(os.path.join(folder, n), self.b.extract)
        with open(os.path.join(self.b.zone, 'trim.json'), 'w') as fh:
            fh.write('{}')
        self.ximap('crop', '900', '0', '0,0', '256,256', '--maps', 'texture:L0')
        self.assertIn('texturemap.L0.json (', self.err)

    @unittest.skipUnless(RSVG, 'needs rsvg-convert')
    def test_run_first_or_zones(self):
        """The run's out/ drawing by default (half the street: no floor at x = 800), zones/ with --from zones."""
        args = ('crop', '900', '0', '0,0', '1024,512', '--maps', 'floorplan')
        out = self.ximap(*args)
        self.assertIn('floorplan: from build/runs/900/0/agent-in/out/drawing.svg (run, ', self.err)
        with Image.open(out['floorplan']) as im:
            run = np.asarray(im.convert('RGB'))
        out = self.ximap(*args, '--from', 'zones')
        self.assertIn('floorplan: from zones/900/0/drawing.svg', self.err)
        with Image.open(out['floorplan']) as im:
            zones = np.asarray(im.convert('RGB'))
        floor = (0xf1, 0xda, 0xa4)
        self.assertEqual(tuple(zones[300, 800]), floor)
        self.assertNotEqual(tuple(run[300, 800]), floor)
        self.assertEqual(tuple(run[300, 200]), floor)

    @unittest.skipUnless(RSVG, 'needs rsvg-convert')
    def test_map_roles_and_out_of_date(self):
        from tools.mapgen import compose
        compose.build(self.b, self.repo.root)
        out = self.ximap('crop', '900', '0', '0,0', '1024,1024', '--maps', 'map,roles', '--from', 'zones')
        self.assertEqual(set(out), {'map', 'roles', 'sheet'})
        self.assertNotIn('out of date: zones/900/0/map.svg: composed from another', self.err)
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'a') as fh:
            fh.write('<!-- changed -->')
        self.ximap('crop', '900', '0', '0,0', '1024,1024', '--maps', 'map', '--from', 'zones')
        self.assertIn('out of date: zones/900/0/map.svg: composed from another zones/900/0/drawing.svg', self.err)
        self.assertIn('run `mapgen compose 900/0`', self.err)

    def test_merged_needs_the_survey(self):
        self.ximap('crop', '900', '0', '0,0', '256,256', '--maps', 'texture,texture:merged', code=3)
        self.assertIn('texture:merged: not available: no zones/900/0/trim.json; made by the surveyor', self.err)

    def test_types_lists_the_repository_types(self):
        r = subprocess.run([sys.executable, os.path.join(self.repo.root, 'tools/mapgen/agent/ximap.py'), 'types', '900'],
                           capture_output=True, text=True, cwd=self.repo.root)
        self.assertIn('roles', r.stdout)
        self.assertIn('yes: L0, merged', r.stdout)

    def test_unknown_map(self):
        self.ximap('crop', '901', '0', 'H-8', 'H-8', '--maps', 'texture', code=2)
        self.assertIn('nothing here for map 901/0', self.err)


@unittest.skipUnless(shutil.which('git') and os.path.isdir(os.path.join(REPO, 'zones', '245')), 'needs the repository')
class OutFolder(unittest.TestCase):
    def test_only_where_git_ignores_it(self):
        place = X.Repository(245, 0)
        place.check_out(os.path.join(REPO, 'build', 'ximap-test-never-written'))
        with self.assertRaises(X.Wrong):
            place.check_out(os.path.join(REPO, 'tools', 'ximap-test-never-written'))


if __name__ == '__main__':
    unittest.main()


# Plan D ids: traced lines wall-t<hash> in walls.svg; the drawing keeps one (kept), cuts and moves one (moved), adds one
# by hand. L0's wall-tc0ffe is drawn by nobody.
T_WALLS = """<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">
<g id="walls-L0" fill="none" stroke="#e020c0">
<path id="wall-t1a2b3" data-trace="L0" d="M1008,960 L1008,1056"/>
<path id="wall-tc0ffe" data-trace="L0" d="M968,980 L1040,980"/>
</g>
<g id="walls-L1" fill="none" stroke="#e020c0">
<path id="wall-t4c5d6" data-trace="L1" d="M960,1040 L1056,1040"/>
</g>
</svg>
"""
T_DRAWING = """<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">
<g id="square" data-name="Square">
<rect id="floor-1" class="rm-f-floor_built" x="900" y="900" width="200" height="200"/>
<line id="wall-t1a2b3" class="rm-s-wall_built" x1="1008" y1="960" x2="1008" y2="1056"/>
<path id="wall-t4c5d6.1" class="rm-s-wall_built" d="M960,1046 L1000,1046"/>
<line id="wall-7" class="rm-s-wall_built" x1="970" y1="1000" x2="970" y2="1050"/>
</g>
</svg>
"""
FINDINGS = {'format': 'remapster-findings/2', 'map': '900', 'next_id': 9, 'rounds': [], 'findings': [
    {'id': 'F007', 'role': 'cartographer', 'cell': 'H-8/b3', 'box': [1000, 1000, 1016, 1016], 'ids': ['wall-1'],
     'severity': 'medium', 'status': 'open', 'title': 'a wall through the square', 'history': []},
    {'id': 'F008', 'role': 'decorator', 'cell': 'H-8/b3', 'severity': 'low', 'status': 'open', 'history': []}]}


def exact(a, colour):
    return (a == np.array(colour)).all(-1)


@unittest.skipUnless(RSVG, 'needs rsvg-convert')
class Ids(Base):
    """--ids: the ids at their lines, coloured by status (plan F.3 #22); --finding (#25); --bold (#26)."""

    def setUp(self):
        super().setUp()
        for name in ('svgq.py', 'svgtraced.py'):                               # agent-in places them beside ximap.py
            shutil.copy(os.path.join(HERE, '..', 'agent', name), self.dir)

    def test_statuses_by_traced_id(self):
        self.put('walls.svg', T_WALLS)
        self.put('drawing.svg', T_DRAWING)
        out = self.run_x('crop', '900', '0', '960,960', '1056,1056', '--zoom', '2', '--maps', 'texture:all',
                         '--ids')
        self.assertIn('-ids', out['texture:L0'])
        self.assertIn('note: --ids traced: from walls.svg', self.err)
        self.assertIn('ids: magenta traced, not drawn, green drawn on its traced line', self.err)
        a = self.image(out['texture:L0'])
        c = X.ID_COLOURS
        self.assertTrue(exact(a[100:180, 94:99], c['kept']).any())           # wall-t1a2b3 at x 1008
        self.assertTrue(exact(a[170:175, 2:60], c['moved']).any())           # wall-t4c5d6.1 at y 1046
        self.assertTrue(exact(a[90:170, 18:23], c['hand']).any())            # wall-7 at x 970
        self.assertTrue(exact(a[38:43, 30:60], c['unused']).any())           # wall-tc0ffe, nobody's, at y 980
        self.assertFalse(exact(a[78:83], c['unused']).any())                 # wall-t4c5d6 is drawn: once, orange
        b = self.image(out['texture:L1'])
        self.assertFalse(exact(b, c['unused']).any())                        # L0's traced lines stay off L1's picture

    def test_traced_alone_still_knows_what_is_drawn(self):
        self.put('walls.svg', T_WALLS)
        self.put('drawing.svg', T_DRAWING)
        out = self.run_x('crop', '900', '0', '960,960', '1056,1056', '--zoom', '2', '--maps', 'walls:L0', '--ids',
                         'traced')
        a = self.image(out['walls:L0'])
        self.assertTrue(exact(a[100:180, 94:99], X.ID_COLOURS['kept']).any())
        self.assertFalse(exact(a, X.ID_COLOURS['hand']).any())               # no drawing ids asked for

    def test_old_ids_never_count_as_traced(self):
        """Before the tracer's t-ids, traced wall-1 and drawn wall-1 are different lines: magenta and red."""
        out = self.run_x('crop', '900', '0', '960,960', '1056,1056', '--zoom', '2', '--maps', 'texture:L0', '--ids')
        a = self.image(out['texture:L0'])
        self.assertTrue(exact(a, X.ID_COLOURS['hand']).any())
        self.assertTrue(exact(a, X.ID_COLOURS['unused']).any())
        self.assertFalse(exact(a, X.ID_COLOURS['kept']).any())

    def test_without_svgtraced_the_ids_are_drawn_and_a_note_says_so(self):
        os.remove(os.path.join(self.dir, 'svgtraced.py'))
        X.svgq.cache_clear()
        self.addCleanup(X.svgq.cache_clear)
        self.run_x('crop', '900', '0', '960,960', '1056,1056', '--maps', 'texture:L0', '--ids')
        self.assertIn('note: --ids: svgtraced.py is not beside svgq.py', self.err)

    def test_missing_walls_is_a_note(self):
        os.remove(os.path.join(self.dir, 'walls.svg'))
        self.run_x('crop', '900', '0', '960,960', '1056,1056', '--maps', 'texture:L0', '--ids')
        self.assertIn('note: --ids traced: no walls.svg', self.err)
        self.run_x('crop', '900', '0', '960,960', '1056,1056', '--maps', 'texture:L0', '--ids', 'walls', code=X.WRONG)

    def test_finding(self):
        self.put('findings.json', json.dumps(FINDINGS))
        out = self.run_x('crop', '900', '0', '--finding', 'F7', '--maps', 'texture:L0')
        path = out['texture:L0']
        self.assertIn('F007-944-944-1072-1072-x8', path)                   # the box, 32 px round it, 128 a side, zoom 8
        a = self.image(path)
        self.assertTrue(exact(a[440:456, 470:560], X.PURPLE).any())          # the outline at y 1000
        self.assertTrue(exact(a, X.ID_COLOURS['hand']).any())               # its wall-1
        self.assertFalse(exact(a, X.ID_COLOURS['floor']).any())             # and nothing else
        out = self.run_x('crop', '900', '0', '--finding', 'F008', '--zoom', '1', '--maps', 'texture:L0')
        self.assertIn('F008-', out['texture:L0'])                            # no box: its sub-cell's
        self.run_x('crop', '900', '0', '--finding', 'F099', '--maps', 'texture:L0', code=X.WRONG)
        self.assertIn('its ids: F007, F008', self.err)
        os.remove(os.path.join(self.dir, 'findings.json'))
        self.run_x('crop', '900', '0', '--finding', 'F007', '--maps', 'texture:L0', code=X.WRONG)
        self.assertIn('--finding F007: no findings.json', self.err)

    def test_bold(self):
        thin = self.image(self.run_x('crop', '900', '0', '960,960', '1056,1056', '--zoom', '2', '--maps',
                                     'floorplan')['floorplan'])
        bold = self.image(self.run_x('crop', '900', '0', '960,960', '1056,1056', '--zoom', '2', '--maps',
                                     'floorplan', '--bold')['floorplan'])
        self.assertLess(thin[20, 96].sum(), 200)                             # the style's wall, in ink
        self.assertTrue((bold[10:30, 94:99].sum(-1) < 60).all())             # the same wall, near black, as wide
        self.assertTrue(np.allclose(bold[2, 2], 189, atol=3), bold[2, 2])  # L0's grey texture, faded

    def test_middle_of_the_part_inside(self):
        self.assertEqual(X.middle([[(0, 10), (100, 10)]], (50, 0, 150, 20)), (75.0, 10.0))
        self.assertIsNone(X.middle([[(0, 10), (40, 10)]], (50, 0, 150, 20)))
        self.assertEqual(X.clip((0, 0), (10, 0), (2, -1, 5, 1)), ((2.0, 0.0), (5.0, 0.0)))

    def test_mark_status(self):
        t = [X.Item('traced', 'wall-t0a', 'L0', [[(0, 0), (100, 0)]], 'unused'),
             X.Item('traced', 'wall-t0bx2', 'L0', [[(0, 50), (100, 50)]], 'unused')]
        d = [X.Item('drawing', 'ledge-t0a.2', 'walls', [[(40, 0.3), (90, 0)]]),
             X.Item('drawing', 'wall-t0bx2', 'walls', [[(0, 52), (100, 52)]]),
             X.Item('drawing', 'wall-t0ff', 'walls', [[(0, 9), (1, 9)]]),
             X.Item('drawing', 'wall-12', 'walls', [[(0, 0), (100, 0)]])]
        X.mark_status(t, d)
        self.assertEqual([i.status for i in d], ['kept', 'moved', 'gone', 'hand'])
        self.assertEqual([i.status for i in t], ['kept', 'moved'])

    def test_mark_status_tells_what_svgq_tells(self):
        """A whole copy that stops short has moved; a joined line is drawn; a piece a retrace lost is gone."""
        t = [X.Item('traced', i, 'L0', [[(0, y), (100, y)]], 'unused')
             for i, y in (('wall-t0a', 0), ('wall-t0b', 50), ('wall-t0c', 90), ('wall-t0d', 130))]
        d = [X.Item('drawing', 'wall-t0a', 'walls', [[(0, 0), (60, 0)]]),
             X.Item('drawing', 'wall-t0b.1', 'walls', [[(0, 50), (100, 50)], [(0, 90), (100, 90)]], joined='wall-t0c'),
             X.Item('drawing', 'wall-t0d', 'walls', [[(0, 130), (100, 130)]], gone=True)]
        X.mark_status(t, d)
        self.assertEqual([i.status for i in d], ['moved', 'kept', 'gone'])
        self.assertEqual([i.status for i in t], ['moved', 'kept', 'kept', 'unused'])
        X.mark_status([], d)                                                 # no walls.svg to compare with
        self.assertEqual([i.status for i in d], ['gone'] * 3)


class Coordinates(Base):
    """Image pixel to map px from each picture's sidecar, and cells to px (plan F.3 #23)."""

    def test_sidecar_round_trip(self):
        out = self.run_x('crop', '900', '0', '960,960', '1056,1056', '--zoom', '2', '--ruler', '--maps',
                         'texture:L0,gamemap')
        self.assertIn('x = 960 + (ix - 38) / 2, y = 960 + (iy - 58) / 2', self.err)
        for label in ('texture:L0', 'sheet'):
            path = out[label]
            with open(path[:-4] + '.json') as fh:
                side = json.load(fh)
            self.assertEqual((side['format'], side['box'], side['zoom']), (X.SIDECAR, [960, 960, 1056, 1056], 2))
            img = self.image(path)
            for p in side['panels']:
                with self.subTest(label=label, panel=p['type']):
                    ix = p['origin'][0] + (1008 - 960) * p['scale']
                    iy = p['origin'][1] + (1008 - 960) * p['scale']
                    self.assertEqual(X.px_of(path, ix, iy), (p['type'], 1008.0, 1008.0))
                    self.assertGreater(img[int(iy), int(ix), 0], 180)       # MARK's red, in both types
                    self.assertLess(img[int(iy), int(ix), 1], 60)
            with self.assertRaises(X.Wrong):
                X.px_of(path, 1, 1)                                         # the margin
        with contextlib.redirect_stdout(io.StringIO()) as got:
            self.assertEqual(self.x.main(['px', out['texture:L0'], '134', '154', '38,58']), X.OK)
        self.assertEqual(got.getvalue().split('\n')[:2], ['134,154  1008.0,1008.0  H-8/b2  texture:L0',
                                                           '38,58  960.0,960.0  H-8/a1  texture:L0'])

    def test_no_sidecar(self):
        self.put(os.path.join('views', 'x.png'), '')
        with contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(self.x.main(['px', os.path.join(self.dir, 'views', 'x.png'), '1', '1']), X.WRONG)
        self.assertIn('crop it again', err.getvalue())

    def test_cells(self):
        self.assertEqual(X.cell_box('J-9/d4'), (1312, 1184, 1344, 1216))
        self.assertEqual(X.cell_box('J-9'), (1216, 1088, 1344, 1216))
        self.assertEqual(X.cell_name(1312, 1184), 'J-9/d4')
        self.assertEqual(X.cell_name(1343.9, 1215.9), 'J-9/d4')
        self.assertIsNone(X.cell_name(10, 10))
        with self.assertRaises(X.Wrong):
            X.cell_box('1200,640')
        self.assertEqual(X.cell_lines(['J-9', '1312', '1184']),
                         ['J-9  1216,1088 to 1344,1216 px  centre 1280,1152', '1312,1184  J-9/d4'])

    @unittest.skipUnless(RSVG, 'needs rsvg-convert')
    def test_walls_in_the_reviewers_sandbox(self):
        """#24: walls.svg works wherever agent-in places it, the reviewer's sandbox too."""
        self.put('MANIFEST.txt', '# role: reviewer\n')
        out = self.run_x('crop', '900', '0', '960,960', '1056,1056', '--maps', 'walls:L0')
        self.assertIn('walls:L0', out)


class Windows(Base):
    """What differs on Windows, checked here: its paths (ntpath), a drive of their own, a console in cp1252, the words
    PowerShell may split, git's CRLF, a checkout with CRLF, and a Pillow without its sized font."""

    def test_paths_compared_as_windows_does(self):
        import ntpath
        within, rel_in = (lambda a, b: X.within(a, b, ntpath)), (lambda a, b: X.rel_in(a, b, ntpath))
        self.assertTrue(within(r'C:\Work\Runs\230\map1\agent-in\out\drawing.svg', r'c:\work\runs\230\MAP1\agent-in'))
        self.assertFalse(within(r'D:\work\runs\230\map1\agent-in', r'C:\work\runs\230\map1\agent-in'))   # no ValueError
        self.assertFalse(within(r'C:\work\agent-in2\x.svg', r'C:\work\agent-in'))
        self.assertFalse(within(r'C:\work\agent-in\..\cache\x.webp', r'C:\work\agent-in'))
        self.assertFalse(within(r'agent-in\x.svg', r'C:\work'))                                       # mixed kinds
        self.assertTrue(within(r'\\?\C:\work\agent-in\views', r'C:\work\agent-in'))
        self.assertTrue(within(r'\\?\UNC\server\share\work\x.svg', r'\\server\share\work'))
        self.assertEqual(rel_in(r'C:\Repo\zones\245\map1\drawing.svg', r'c:\repo'), 'zones/245/map1/drawing.svg')
        self.assertIsNone(rel_in(r'D:\work\cache\245\map1\gamemap.webp', r'C:\repo'))
        self.assertEqual(X.show_from(r'D:\work\cache\x.webp', r'C:\repo', ntpath), r'D:\work\cache\x.webp')
        self.assertEqual(X.show_from(r'C:\repo\zones\x.svg', r'C:\repo', ntpath), 'zones/x.svg')
        self.assertTrue(X.same(r'C:\Work\Zones\245', r'c:\work\zones\245\.', ntpath))

    def test_another_drive_is_outside_not_a_crash(self):
        """commonpath raises ValueError for paths on two drives: the sandbox says the file leads out of it."""
        from unittest import mock
        with mock.patch.object(self.x.os.path, 'commonpath', side_effect=ValueError("Paths don't have the same drive")):
            self.run_x('crop', '900', '0', 'H-8', 'H-8', '--maps', 'floorplan', code=2)
            self.assertIn('leads out of this folder', self.err)
            with self.assertRaisesRegex(self.x.Wrong, 'views/ or scratch/'):
                self.x.Sandbox(self.dir).check_out(os.path.join(self.dir, 'views'))

    def test_a_tile_out_of_the_folder_is_refused(self):
        with open(os.path.join(self.dir, 'texturemap.L0.json'), encoding='utf-8') as fh:
            side = json.load(fh)
        side['tiles'] = [{'file': os.path.join('..', 'elsewhere.webp'), 'x': 0, 'y': 0, 'w': 1024, 'h': 1024}]
        with open(os.path.join(self.dir, 'texturemap.L0.json'), 'w', encoding='utf-8') as fh:
            json.dump(side, fh)
        self.run_x('crop', '900', '0', 'H-8', 'H-8', '--maps', 'texture:L0', code=2)
        self.assertIn('leads out of this folder', self.err)

    def test_a_texture_in_tiles(self):
        """The largest outdoor maps' texture is stored in tiles, and there is no texturemap.<layer>.webp (111 and 112,
        2026-12-21: every texture crop crashed on its date). Each type that reads it gives the picture it gave."""
        types = ['texture:L0', 'steps:L0', 'walls:L0', 'walkable:L0'] + ['texture-overlay:L0'] * RSVG
        types = [t for t in types if RSVG or not t.startswith('wal')]
        for corners in (('900,900', '1100,1100'), ('0,0', '2048,2048'), ('1024,0', '1500,300')):   # the last: an empty tile
            for name in ('texturemap.L0', 'texturemap.L1'):
                write_image(self.dir, name, marked(1024, RED, (90, 90, 90)))
            zoom = ('--zoom', '1')
            args = ('crop', '900', '0', *corners, *zoom, '--maps', ','.join(types))
            whole = {k: self.pixels(p) for k, p in self.run_x(*args).items()}
            for empty in (None, (90, 90, 90)):
                write_image(self.dir, 'texturemap.L0', marked(1024, RED, (90, 90, 90)))
                tile(self.dir, 'texturemap.L0', empty=empty)
                tiled = self.run_x(*args)
                self.assertEqual(set(tiled), set(whole))
                self.assertIn('texturemap.L0.json (the agent', self.err)
                for k in types:                                     # off the bottom lines: they name the file
                    np.testing.assert_array_equal(self.pixels(tiled[k])[:-24], whole[k][:-24], k)
                for f in os.listdir(self.dir):
                    if re.match(r'texturemap\.L0\.\d_\d\.webp', f):
                        os.remove(os.path.join(self.dir, f))

    def pixels(self, path):
        with Image.open(path) as im:
            return np.asarray(im.convert('RGB'))

    def test_a_texture_in_tiles_placed_by_agent_in(self):
        """MANIFEST.txt lists the sidecar and the tiles; the picture says where they came from."""
        tile(self.dir, 'texturemap.L0')
        self.put('MANIFEST.txt', '# role: cartographer\n' + ''.join(
            f'0 0 {n}\n' for n in sorted(os.listdir(self.dir)) if n.startswith('texturemap.')))
        self.run_x('crop', '900', '0', 'H-8', 'H-8', '--maps', 'texture:L0', '--filter', 'detail')
        self.assertIn('texturemap.L0.json (placed by agent-in', self.err)

    def test_a_cp1252_console_never_crashes(self):
        """A folder named with characters cp1252 lacks: the paths print escaped, and the run succeeds."""
        for enc in ('cp1252', 'cp437'):
            with self.subTest(enc):
                where = os.path.join(self.dir, 'scratch', 'ジュノ→')
                r = subprocess.run([sys.executable, os.path.join(self.dir, 'ximap.py'), 'crop', '900', '0', 'H-8', 'H-8',
                                    '--maps', 'texture', '--out', where], capture_output=True,
                                   env={**os.environ, 'PYTHONIOENCODING': enc, 'PYTHONUTF8': '0'})
                self.assertEqual(r.returncode, 0, r.stderr.decode(enc, 'replace'))
                self.assertIn(b'\\u30b8', r.stdout)
                self.assertNotIn(b'Traceback', r.stderr)
                self.assertEqual(sorted(os.listdir(where))[0].rsplit('.', 1)[1], 'json')      # the picture's sidecar
                self.assertEqual(len([n for n in os.listdir(where) if n.endswith('.png')]), 1)

    def test_words_powershell_may_split(self):
        """1200,640 as 1200 640 and --maps a,b as a b still mean what was meant."""
        self.assertEqual(X.two_corners(['1200', '640', '1456', '896']), ['1200,640', '1456,896'])
        self.assertEqual(X.two_corners(['-16', '0', 'H-8']), ['-16,0', 'H-8'])
        self.assertEqual(X.two_corners(['H-8/b3', '1456.5', '896']), ['H-8/b3', '1456.5,896'])
        self.assertEqual(X.two_corners([' -16,0', 'H-8']), [' -16,0', 'H-8'])
        for words in (['1200', '640', '1456', '896', '7'], ['H-8'], ['H-8', 'H-9', 'H-10']):
            with self.assertRaises(X.Wrong):
                X.two_corners(words)
        with self.assertRaises(X.Wrong):                          # a number left alone is no corner
            X.parse_box(*X.two_corners(['1200', '640', '1456']))
        got = self.run_x('crop', '900', '0', '960', '960', '1088', '1088', '--maps', 'texture:L0', 'gamemap')
        self.assertEqual(set(got), {'texture:L0', 'gamemap', 'sheet'})
        self.assertIn('960-960-1088-1088', got['gamemap'])

    def test_git_output_with_crlf(self):
        from unittest import mock
        from tools.mapgen import ximap_repo as R
        done = subprocess.CompletedProcess([], 0, stdout='abc1234 1765000000 2026-12-06\r\n'.encode(), stderr=b'')
        with mock.patch('subprocess.run', return_value=done) as run:
            self.assertEqual(R._git(r'C:\repo', 'log', '-1'), 'abc1234 1765000000 2026-12-06')
        self.assertIs(run.call_args.kwargs['stdin'], subprocess.DEVNULL)
        with mock.patch('subprocess.run', side_effect=OSError('no git')):
            self.assertIsNone(R._git(r'C:\repo', 'log'))

    def test_a_crlf_checkout_is_the_drawing_compose_saw(self):
        from tools.mapgen import ximap_repo as R
        from tools.mapgen.bundle import file_hash
        lf = os.path.join(self.dir, 'lf.svg')
        crlf = os.path.join(self.dir, 'crlf.svg')
        with open(lf, 'wb') as fh:
            fh.write(PX_DRAWING.encode())
        with open(crlf, 'wb') as fh:
            fh.write(PX_DRAWING.replace('\n', '\r\n').encode())
        self.assertIn(file_hash(lf), R.drawing_hashes(crlf))

    def test_no_sized_font(self):
        """A Pillow without FreeType (no size for its font) still labels the pictures."""
        from unittest import mock
        plain = self.x.ImageFont.load_default()

        def old(size=None):
            if size is not None:
                raise TypeError("load_default() got an unexpected keyword argument 'size'")
            return plain
        self.x.font.cache_clear()
        self.addCleanup(self.x.font.cache_clear)
        with mock.patch.object(self.x.ImageFont, 'load_default', side_effect=old):
            self.assertIs(self.x.font(20), plain)
            self.run_x('crop', '900', '0', 'H-8', 'H-8', '--gridlines', '--maps', 'texture,gamemap')

    @unittest.skipUnless(RSVG, 'needs rsvg-convert')
    def test_rsvg_gets_full_paths_and_closed_files(self):
        """rsvg-convert is called by its full path (rsvg-convert.exe on Windows), with the system's own paths to
        files that are closed and complete when it starts."""
        from unittest import mock
        real_run, seen = subprocess.run, {}

        def run(cmd, **kw):
            seen['cmd'] = cmd
            with open(cmd[5], encoding='utf-8') as fh:
                seen['svg'] = fh.read()
            return real_run(cmd, **kw)
        with mock.patch.object(self.x.subprocess, 'run', side_effect=run):
            img = self.x.rsvg(PX_DRAWING, (64, 64))
        self.assertEqual(img.size, (64, 64))
        self.assertEqual(seen['cmd'][0], shutil.which('rsvg-convert'))
        self.assertTrue(all(os.path.isabs(p) for p in (seen['cmd'][5], seen['cmd'][7])))
        self.assertEqual(seen['svg'], PX_DRAWING)
