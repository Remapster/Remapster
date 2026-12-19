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

import numpy as np
from PIL import Image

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
            json.dump({'map': '900', 'zone': 900, 'units': 'px', 'size': 2048}, fh)
        for layer, colour, area in (('L0', RED, 5000), ('L1', GREEN, 100)):
            write_image(self.dir, f'texturemap.{layer}', marked(1024, colour, (90, 90, 90)))
            h = marked(512, (200, 200, 200), (40, 40, 40, 255))
            write_image(self.dir, f'heightmap.{layer}', h, height={'min': 0.0, 'max': 10.0},
                        range={'floor': [0.0, 10.0]}, coverage={'target_u2': area})
        write_image(self.dir, 'gamemap', marked(512, RED, (255, 255, 255, 255), (16, 0)), shift={'px_2048': [16, 0]})
        write_image(self.dir, 'water', marked(512, (100, 100, 100), (0, 0, 0, 0)), height={'min': 0.0, 'max': 1.0})
        os.makedirs(os.path.join(self.dir, 'style', 'stencils'))
        with open(os.path.join(REPO, 'docs/style/tokens.css'), encoding='utf-8') as fh:
            css = ''.join(re.findall(r'^\.rm-[sfc]-.*\n', fh.read(), re.M))       # as agent-in places it: px only
        with open(os.path.join(self.dir, 'style', 'tokens.css'), 'w') as fh:
            fh.write(css)
        for d in ('out', 'views', 'scratch'):
            os.makedirs(os.path.join(self.dir, d))
        self.put('drawing.svg', PX_DRAWING)
        self.put('decor.svg', DECOR)
        self.put('walls.svg', WALLS)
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


class Sizes(Base):
    def test_zoom_and_box(self):
        for zoom in (1, 2, 4, 8, 16):
            with self.subTest(zoom=zoom):
                out = self.run_x('crop', '900', '1', '992,992', '1024,1040', '--zoom', str(zoom), '--maps',
                                 'texture,height,original,floorplan')
                for label in ('texture:L0', 'height:L0', 'original', 'floorplan'):
                    self.assertEqual(self.image(out[label]).shape[:2], (48 * zoom, 32 * zoom))

    def test_any_whole_zoom_and_map_as_map1(self):
        """SPEC 29: --zoom takes any whole number from 1 to 16, and the map `1` or `map1`."""
        out = self.run_x('crop', '900', 'map1', '992,992', '1024,1040', '--zoom', '3', '--maps', 'texture')
        self.assertEqual(self.image(out['texture:L0']).shape[:2], (48 * 3, 32 * 3))
        for zoom in ('0', '17'):
            with self.assertRaises(SystemExit):
                with contextlib.redirect_stderr(io.StringIO()):
                    self.x.main(['crop', '900', '1', 'H-8', 'H-8', '--zoom', zoom, '--maps', 'texture'])
        self.assertEqual(self.x.map_number('Map2'), 2)

    def test_map_runs_the_preview_when_there_is_none(self):
        """SPEC 29: in a drawing role's sandbox, `map` with no preview yet runs `mg compose --preview` for it (through
        the repository REMAPSTER_REPO names), then draws it."""
        repo = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, repo)
        self.put('MANIFEST.txt', '# role: decorator\n')
        with open(os.path.join(repo, 'mg'), 'w') as fh:
            fh.write('#!/bin/sh\necho "$@" > "%s/args.txt"\nmkdir -p "%s/preview"\ncp "%s/out/drawing.svg" '
                     '"%s/preview/map.svg"\necho geometry check: 0 errors\n' % ((self.dir,) * 4))
        os.chmod(os.path.join(repo, 'mg'), 0o755)
        self.put(os.path.join('out', 'drawing.svg'), PX_DRAWING)
        self.run_x('crop', '900', '1', 'H-8', 'H-8', '--maps', 'map', code=X.ALL_MISSING)   # no repository named
        self.assertIn('through the sandbox', self.err)
        os.environ['REMAPSTER_REPO'] = repo
        self.addCleanup(os.environ.pop, 'REMAPSTER_REPO')
        out = self.run_x('crop', '900', '1', 'H-8', 'H-8', '--maps', 'map')
        self.assertIn('map', out)
        with open(os.path.join(self.dir, 'args.txt')) as fh:
            self.assertEqual(fh.read().split(), ['compose', '900', '--preview', '--role', 'decorator'])
        self.assertIn('compose --preview: geometry check: 0 errors', self.err)

    def test_too_large(self):
        self.run_x('crop', '900', '1', '0,0', '2048,2048', '--zoom', '4', '--maps', 'texture', code=X.WRONG)
        self.assertIn('--zoom 2', self.err)


class Alignment(Base):
    def test_one_place_in_every_type(self):
        """MARK lies at the same pixels in the texture, height, steps, game map (moved back by its shift), water and
        the overlays; the drawing's wall at x = 1008 runs through its middle."""
        out = self.run_x('crop', '900', '1', '960,960', '1056,1056', '--zoom', '4', '--maps',
                         'texture,texture:L1,height,original,water' + (',original-overlay,floorplan' if RSVG else ''))
        want = ((1008 - 960) * 4, (1008 - 960) * 4)
        for label, colour in (('texture:L0', RED), ('texture:L1', GREEN), ('original', RED)):
            a = self.image(out[label])
            mask = (a[..., 1] < 128) if label == 'original' else (np.abs(a - colour).sum(-1) < 60)   # blurred: half way
            mask[-24:] = False                                  # the source line
            self.assertAlmostEqual(mask.sum(), 64 * 64, delta=128 if label == 'original' else 0, msg=label)
            self.assertEqual(centre_of(mask), (want[0] - 0.5, want[1] - 0.5), label)
        h = self.image(out['height:L0'])
        hot = h[..., 0] > 150                                   # red: the high square
        self.assertEqual(centre_of(hot & (np.abs(h - h[want[1], want[0]]).sum(-1) < 5)), (want[0] - 0.5, want[1] - 0.5))
        w = self.image(out['water'])
        self.assertEqual(centre_of(np.all(w == X.WATER, -1)), (want[0] - 0.5, want[1] - 0.5))
        if RSVG:
            red = self.image(out['original-overlay'])
            line = (red[..., 0] > 200) & (red[..., 1] < 60) & (red[..., 2] < 60)
            cols = np.nonzero(line[40])[0]                      # a row above MARK: only the wall
            self.assertAlmostEqual(cols.mean(), want[0], delta=1.5)

    def test_off_the_map(self):
        out = self.run_x('crop', '900', '1', '-64,-64', 'A-1', '--maps', 'texture')
        a = self.image(out['texture:L0'])
        self.assertEqual(tuple(a[10, 10]), X.OFF_MAP)
        self.assertEqual(tuple(a[100, 100]), (90, 90, 90))

    def test_steps(self):
        out = self.run_x('crop', '900', '1', '960,960', '1056,1056', '--zoom', '2', '--maps', 'steps')
        a = self.image(out['steps:L0'])
        blue = np.all(a == X.STEP_BLUE, -1)
        self.assertTrue(blue[(1008 - 960) * 2, (1000 - 960) * 2 - 1:(1000 - 960) * 2 + 1].all())   # the square's edge
        self.assertFalse(blue[10, 10])


class Grid(Base):
    def test_lines_and_names(self):
        plain = self.run_x('crop', '900', '1', 'H-8', 'H-8', '--zoom', '4', '--maps', 'texture')
        grid = self.run_x('crop', '900', '1', 'H-8', 'H-8', '--zoom', '4', '--gridlines', '--maps', 'texture')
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
        b = self.image(self.run_x('crop', '900', '1', '1000,1000', '1088,1088', '--zoom', '4', '--gridlines', '--maps',
                                  'texture')['texture:L0'])
        self.assertTrue((np.abs(b[:40, :60] - X.PURPLE).sum(-1) < 40).sum() > 50)


@unittest.skipUnless(RSVG, 'needs rsvg-convert')
class Types(Base):
    def test_each_type(self):
        keys = [k for k, t in X.TYPES.items() if not t.repo and k not in ('map', 'roles')]   # no preview, no reviewer
        out = self.run_x('crop', '900', '1', '960,960', '1056,1056', '--zoom', '2', '--ruler', '--maps', ','.join(keys))
        sizes = {self.image(p).shape for label, p in out.items() if label != 'sheet'}
        self.assertEqual(len(sizes), 1, sizes)                 # with --ruler too: every picture one size
        self.assertEqual(len(out), len(keys) + 1)

    def test_floorplan_and_decor_colours(self):
        out = self.run_x('crop', '900', '1', '960,960', '1056,1056', '--zoom', '2', '--maps', 'floorplan,decor,'
                         'texture-decor')
        plan = self.image(out['floorplan'])
        self.assertLess(plan[20, 96].sum(), 200)               # the wall in ink
        self.assertEqual(tuple(plan[20, 40]), (0xf1, 0xda, 0xa4))   # floor_built
        dec = self.image(out['texture-decor:L0'])
        self.assertTrue(((dec[..., 2] > 150) & (dec[..., 0] < 60)).any())   # the fountain in blue
        self.assertIn('decor: from decor.svg (', self.err)

    def test_walls_of_each_layer(self):
        out = self.run_x('crop', '900', '1', '960,960', '1056,1056', '--zoom', '2', '--maps', 'walls:all')
        self.assertEqual(set(out), {'walls:L0', 'walls:L1', 'sheet'})
        for layer, (x, y) in (('L0', (96, 20)), ('L1', (20, 160))):      # wall-1 at x 1008, wall-2 at y 1040
            a = self.image(out[f'walls:{layer}'])
            magenta = (a[..., 0] > 180) & (a[..., 1] < 80) & (a[..., 2] > 150)
            with self.subTest(layer=layer):
                self.assertTrue(magenta[y - 4:y + 5, x - 4:x + 5].any())
                self.assertLess(magenta.mean(), 0.05)                    # only that layer's line
        self.put('walls.svg', WALLS.replace('walls-L1', 'walls-L7'))
        self.run_x('crop', '900', '1', '960,960', '1056,1056', '--maps', 'walls:L1', code=X.ALL_MISSING)
        self.assertIn('walls.svg has no lines for layer L1', self.err)

    def test_out_first(self):
        self.put(os.path.join('out', 'drawing.svg'), PX_DRAWING.replace('x1="1008" y1="900" x2="1008"',
                                                                         'x1="1040" y1="900" x2="1040"'))
        out = self.run_x('crop', '900', '1', '960,960', '1056,1056', '--zoom', '2', '--maps', 'floorplan')
        self.assertIn("floorplan: from out/drawing.svg (the agent's own, ", self.err)
        self.assertLess(self.image(out['floorplan'])[20, 160].sum(), 200)

    def test_old_layout(self):
        """A drawing in the 512 viewBox and map units draws in the same place, though the sandbox's tokens.css has
        only the px classes."""
        new = self.image(self.run_x('crop', '900', '1', '960,960', '1056,1056', '--zoom', '2', '--maps', 'floorplan')
                         ['floorplan'])
        self.put('drawing.svg', OLD_DRAWING)
        old = self.image(self.run_x('crop', '900', '1', '960,960', '1056,1056', '--zoom', '2', '--maps', 'floorplan')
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
        a = self.image(self.run_x('crop', '900', '1', '992,992', '1024,1024', '--zoom', '16', '--maps', 'map')['map'])
        cols = np.nonzero(a[200].sum(-1) < 100)[0]
        self.assertEqual((cols.min(), cols.max()), ((1000 - 992) * 16, (1001 - 992) * 16 - 1))


class MissingData(Base):
    def test_some_missing(self):
        os.remove(os.path.join(self.dir, 'water.json'))
        out = self.run_x('crop', '900', '1', 'H-8', 'H-8', '--maps', 'texture,water,map,roles,height:merged',
                         code=X.SOME_MISSING)
        self.assertEqual(set(out), {'texture:L0', 'sheet'})
        lines = [x for x in self.err.splitlines() if 'not available' in x]
        self.assertEqual(len(lines), 4)
        self.assertIn('water: not available: no water.webp', self.err)
        self.assertIn('map: not available: no preview/map.svg; made by `mapgen compose 900 --preview`', self.err)
        a = self.image(out['sheet'])
        self.assertTrue((np.abs(a - (150, 0, 0)).sum(-1) < 30).any())          # the panels say so in red

    def test_none_available(self):
        out = self.run_x('crop', '900', '1', 'H-8', 'H-8', '--maps', 'map', code=X.ALL_MISSING)
        self.assertEqual(out, {})

    def test_nothing_drawn_yet_and_broken_files(self):
        self.put('drawing.svg', '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 2048"><g id="a"/></svg>')
        self.run_x('crop', '900', '1', 'H-8', 'H-8', '--maps', 'floorplan', code=X.ALL_MISSING)
        self.assertIn('nothing is drawn in drawing.svg yet', self.err)
        self.put(os.path.join('out', 'drawing.svg'), '<svg')
        self.run_x('crop', '900', '1', 'H-8', 'H-8', '--maps', 'floorplan,texture', code=X.SOME_MISSING)
        self.assertIn('out/drawing.svg does not parse', self.err)

    def test_wrong_arguments(self):
        for args in (('crop', '900', '1', 'H-8', 'H-8', '--maps', 'textures'),
                     ('crop', '900', '1', 'H-8', 'H-8', '--maps', 'texture:L7'),
                     ('crop', '900', '1', 'H-8', 'H-8', '--maps', 'original:L0'),
                     ('crop', '901', '1', 'H-8', 'H-8', '--maps', 'texture'),
                     ('crop', '900', '1', 'H-8', 'G-8', '--maps', 'texture')):
            with self.subTest(args=args):
                self.run_x(*args, code=X.WRONG)

    def test_exit_codes_from_the_shell(self):
        """No traceback for expected cases; the codes reach the shell."""
        for maps, code in (('texture', 0), ('texture,map', 3), ('map', 4), ('nope', 2)):
            r = subprocess.run([sys.executable, os.path.join(self.dir, 'ximap.py'), 'crop', '900', '1', 'H-8', 'H-8',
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
        self.run_x('crop', '900', '1', 'H-8', 'H-8', '--maps', 'floorplan', code=X.WRONG)
        self.assertIn('leads out of this folder', self.err)

    def test_out_stays_in_views_or_scratch(self):
        self.run_x('crop', '900', '1', 'H-8', 'H-8', '--maps', 'texture', '--out', os.path.join(self.dir, 'scratch', 'a'))
        for bad in (os.path.join(self.dir, 'out'), tempfile.gettempdir()):
            self.run_x('crop', '900', '1', 'H-8', 'H-8', '--maps', 'texture', '--out', bad, code=X.WRONG)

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
            self.run_x('crop', '900', '1', 'H-8', 'I-9', '--maps', ','.join(k for k, t in X.TYPES.items() if not t.repo),
                       code=X.SOME_MISSING)
        finally:
            builtins.open, Image.open = real, image_open
        root = os.path.realpath(self.dir)
        reads = [p for p in opened if not p.startswith(tempfile.gettempdir() + os.sep + 'tmp') or p.startswith(root)]
        self.assertTrue(reads)
        for p in reads:
            self.assertTrue(p.startswith(root) or p.startswith(os.path.dirname(os.__file__)) or 'site-packages' in p
                            or '/fonts/' in p or 'PIL' in p, p)
        self.assertFalse([p for p in opened if os.path.basename(p) in ('walkable.geojson', 'edges.geojson',
                                                                         'floor.geojson')])

    def test_never_the_art(self):
        for path in (XIMAP, os.path.join(HERE, '..', 'ximap_repo.py')):
            with open(path, encoding='utf-8') as fh:
                text = fh.read()
            for word in ('img/maps', 'art.png', "'ref'", 'art_path'):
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
        out = self.ximap('crop', '900', '1', '0,0', '256,256', '--maps', 'texture')
        self.assertTrue(out['texture:L0'].startswith(os.path.join(self.b.root, 'views')), out)
        self.assertIn('texture:L0: from ', self.err)

    @unittest.skipUnless(RSVG, 'needs rsvg-convert')
    def test_run_first_or_zones(self):
        """The run's out/ drawing by default (half the street: no floor at x = 800), zones/ with --from zones."""
        args = ('crop', '900', '1', '0,0', '1024,512', '--maps', 'floorplan')
        out = self.ximap(*args)
        self.assertIn('floorplan: from build/runs/900/map1/agent-in/out/drawing.svg (run, ', self.err)
        with Image.open(out['floorplan']) as im:
            run = np.asarray(im.convert('RGB'))
        out = self.ximap(*args, '--from', 'zones')
        self.assertIn('floorplan: from zones/900/map1/drawing.svg', self.err)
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
        out = self.ximap('crop', '900', '1', '0,0', '1024,1024', '--maps', 'map,roles', '--from', 'zones')
        self.assertEqual(set(out), {'map', 'roles', 'sheet'})
        self.assertNotIn('out of date: zones/900/map1/map.svg: composed from another', self.err)
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'a') as fh:
            fh.write('<!-- changed -->')
        self.ximap('crop', '900', '1', '0,0', '1024,1024', '--maps', 'map', '--from', 'zones')
        self.assertIn('out of date: zones/900/map1/map.svg: composed from another zones/900/map1/drawing.svg', self.err)
        self.assertIn('run `mapgen compose 900`', self.err)

    def test_merged_needs_the_survey(self):
        self.ximap('crop', '900', '1', '0,0', '256,256', '--maps', 'texture,texture:merged', code=3)
        self.assertIn('texture:merged: not available: no zones/900/map1/trim.json; made by the surveyor', self.err)

    def test_types_lists_the_repository_types(self):
        r = subprocess.run([sys.executable, os.path.join(self.repo.root, 'tools/mapgen/agent/ximap.py'), 'types', '900'],
                           capture_output=True, text=True, cwd=self.repo.root)
        self.assertIn('roles', r.stdout)
        self.assertIn('yes: L0, merged', r.stdout)

    def test_unknown_map(self):
        self.ximap('crop', '901', '1', 'H-8', 'H-8', '--maps', 'texture', code=2)
        self.assertIn('nothing here for zone 901', self.err)


@unittest.skipUnless(shutil.which('git') and os.path.isdir(os.path.join(REPO, 'zones', '245')), 'needs the repository')
class OutFolder(unittest.TestCase):
    def test_only_where_git_ignores_it(self):
        place = X.Repository(245, 1)
        place.check_out(os.path.join(REPO, 'build', 'ximap-test-never-written'))
        with self.assertRaises(X.Wrong):
            place.check_out(os.path.join(REPO, 'tools', 'ximap-test-never-written'))


if __name__ == '__main__':
    unittest.main()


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
        self.assertEqual(X.show_from(r'C:\repo\zones\x.svg', r'C:\repo', ntpath), r'zones\x.svg')
        self.assertTrue(X.same(r'C:\Work\Zones\245', r'c:\work\zones\245\.', ntpath))

    def test_another_drive_is_outside_not_a_crash(self):
        """commonpath raises ValueError for paths on two drives: the sandbox says the file leads out of it."""
        from unittest import mock
        with mock.patch.object(self.x.os.path, 'commonpath', side_effect=ValueError("Paths don't have the same drive")):
            self.run_x('crop', '900', '1', 'H-8', 'H-8', '--maps', 'floorplan', code=2)
            self.assertIn('leads out of this folder', self.err)
            with self.assertRaisesRegex(self.x.Wrong, 'views/ or scratch/'):
                self.x.Sandbox(self.dir).check_out(os.path.join(self.dir, 'views'))

    def test_a_tile_out_of_the_folder_is_refused(self):
        with open(os.path.join(self.dir, 'texturemap.L0.json'), encoding='utf-8') as fh:
            side = json.load(fh)
        side['tiles'] = [{'file': os.path.join('..', 'elsewhere.webp'), 'x': 0, 'y': 0, 'w': 1024, 'h': 1024}]
        with open(os.path.join(self.dir, 'texturemap.L0.json'), 'w', encoding='utf-8') as fh:
            json.dump(side, fh)
        self.run_x('crop', '900', '1', 'H-8', 'H-8', '--maps', 'texture:L0', code=2)
        self.assertIn('leads out of this folder', self.err)

    def test_a_cp1252_console_never_crashes(self):
        """A folder named with characters cp1252 lacks: the paths print escaped, and the run succeeds."""
        for enc in ('cp1252', 'cp437'):
            with self.subTest(enc):
                where = os.path.join(self.dir, 'scratch', 'ジュノ→')
                r = subprocess.run([sys.executable, os.path.join(self.dir, 'ximap.py'), 'crop', '900', '1', 'H-8', 'H-8',
                                    '--maps', 'texture', '--out', where], capture_output=True,
                                   env={**os.environ, 'PYTHONIOENCODING': enc, 'PYTHONUTF8': '0'})
                self.assertEqual(r.returncode, 0, r.stderr.decode(enc, 'replace'))
                self.assertIn(b'\\u30b8', r.stdout)
                self.assertNotIn(b'Traceback', r.stderr)
                self.assertEqual(len(os.listdir(where)), 1)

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
        got = self.run_x('crop', '900', '1', '960', '960', '1088', '1088', '--maps', 'texture:L0', 'original')
        self.assertEqual(set(got), {'texture:L0', 'original', 'sheet'})
        self.assertIn('960-960-1088-1088', got['original'])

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
            self.run_x('crop', '900', '1', 'H-8', 'H-8', '--gridlines', '--maps', 'texture,original')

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
