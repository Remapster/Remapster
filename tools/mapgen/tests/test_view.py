"""The `view` command (view.py): camera conventions, drawing pixels to world, the camera height pick, and a render on
synthetic walls. No DATs; the render test needs moderngl and a headless EGL context and is skipped without them."""
import argparse
import contextlib
import io
import json
import os
import tempfile
import types
import unittest
import unittest.mock

import numpy as np
from PIL import Image

from tools.mapgen import frame as F, mmb, view
from tools.mapgen.tests import REPO

try:
    from tools.mapgen import texture
    texture.context().release()
    HAVE_GL = True
except Exception:                                    # noqa: BLE001 - no moderngl, no EGL: skip the render test
    HAVE_GL = False

FRAME = {'s': 0.8, 'record': {'off_x': -304, 'off_y': -256, 'scale': 4}}    # 246's
SIZE = (400, 300)


def close(a, b, tol=1e-9):
    return np.allclose(np.asarray(a, float), np.asarray(b, float), atol=tol)


def to_screen(mvp, size, pts):
    """World points (N, 3) -> (N, 2) picture pixels (x right, y down) and (N,) a mask of points in front: the oracle
    for the camera."""
    p = np.c_[np.asarray(pts, float), np.ones(len(pts))] @ mvp.T
    ndc = p[:, :2] / p[:, 3:4]
    return np.c_[(ndc[:, 0] + 1) / 2 * size[0], (1 - ndc[:, 1]) / 2 * size[1]], p[:, 3] > 0


class CameraTests(unittest.TestCase):
    def test_yaw_is_clockwise_from_north(self):
        for yaw, fwd in ((0, (0, 1, 0)), (90, (1, 0, 0)), (180, (0, -1, 0)), (270, (-1, 0, 0))):
            r, u, f = view.basis(yaw, 0)
            self.assertTrue(close(f, fwd), (yaw, f))
            self.assertTrue(close(u, (0, 0, 1)))
            self.assertTrue(close(np.cross(r, u), -f))           # right-handed: right x up = back

    def test_pitch_negative_looks_down(self):
        _, _, f = view.basis(0, -30)
        self.assertLess(f[2], 0)
        self.assertAlmostEqual(f[2], -0.5)

    def test_straight_down_keeps_the_map_up(self):
        r, u, f = view.basis(0, -90)
        self.assertTrue(close(f, (0, 0, -1)))
        self.assertTrue(close(u, (0, 1, 0)))                       # north at the picture's top
        self.assertTrue(close(r, (1, 0, 0)))                       # east at its right
        mvp = view.camera((0, 0, 50), 0, -90, 90, (400, 400))
        (px,), _ = to_screen(mvp, (400, 400), [(10, 0, 0)])
        (py,), _ = to_screen(mvp, (400, 400), [(0, 10, 0)])
        self.assertGreater(px[0], 200)
        self.assertLess(py[1], 200)

    def test_projection(self):
        eye = (10.0, -5.0, 2.0)
        mvp = view.camera(eye, 90, 0, 90, SIZE)                    # looking east
        pts = [(30, -5, 2),               # straight ahead
               (30, -25, 2),              # 45 degrees right (south of an eastward look): the right edge at fov 90
               (30, -5, 12),              # above
               (-30, -5, 2)]              # behind
        xy, front = to_screen(mvp, SIZE, pts)
        self.assertTrue(close(xy[0], (200, 150), 1e-6))
        self.assertAlmostEqual(xy[1][0], 400, places=6)
        self.assertAlmostEqual(xy[1][1], 150, places=6)
        self.assertLess(xy[2][1], 150)
        self.assertEqual(front.tolist(), [True, True, True, False])

    def test_vertical_fov_follows_the_shape(self):
        mvp = view.camera((0, 0, 0), 0, 0, 90, SIZE)
        # tan(vfov / 2) = tan(45) * 300 / 400: a point at that slope sits on the top edge
        (p,), _ = to_screen(mvp, SIZE, [(0, 100, 75)])
        self.assertAlmostEqual(p[1], 0, places=6)


class PixelTests(unittest.TestCase):
    def test_pixel_to_world_inverts_project(self):
        for px, py in ((0, 0), (1024, 1024), (1300, 1024), (2047.5, 3)):
            x, n = view.pixel_to_world(FRAME, px, py)
            u, v = F.project(FRAME, x, n)
            self.assertAlmostEqual(u * 4, px)
            self.assertAlmostEqual(v * 4, py)

    def test_map_top_is_north(self):
        _, n_top = view.pixel_to_world(FRAME, 1000, 100)
        _, n_low = view.pixel_to_world(FRAME, 1000, 1900)
        self.assertGreater(n_top, n_low)

    def test_map_key(self):
        self.assertEqual(view.map_key('246', '0'), '246/0')
        self.assertEqual(view.map_key('151', 'map2'), '151_2')      # Remapster's map 2
        self.assertEqual(view.map_key('151', '2'), '151/2')
        self.assertEqual((view.map_key('151/2'), view.map_key('246')), ('151/2', '246'))
        self.assertEqual((view.map_key('151/1', '0'), view.map_key('151/2', '2')), ('151/1', '151/2'))
        for zone, number in (('246', 'mapx'), ('151/1', '2')):       # two maps: which one?
            with self.assertRaises(ValueError):
                view.map_key(zone, number)

    def test_the_0_after_a_key(self):
        from tools.mapgen.zonefile import lone_zero
        self.assertEqual(lone_zero(['compose', '151/1', '0', '--preview']), ['compose', '151/1', '--preview'])
        same = ['extract', 'probe', '151/1', '--at', '0', '0']
        self.assertEqual(lone_zero(same), same)
        self.assertEqual(lone_zero(['view', '246', '0']), ['view', '246', '0'])

    def test_inside(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(view.inside(os.path.join(d, 'a', 'b.png'), d))
            self.assertFalse(view.inside(os.path.join(os.path.dirname(d), 'elsewhere.png'), d))


class AtAndOutTests(unittest.TestCase):
    """--at takes a cell, --out defaults into the sandbox (plan F.3 #27)."""

    def test_at_a_cell(self):
        self.assertEqual(view.parse_at('H-8'), (1024, 1024))
        self.assertEqual(view.parse_at('h8/b3'), (1008, 1040))
        self.assertEqual(view.parse_at('1200,640'), (1200, 640))
        for bad in ('H-16', 'P-3', 'H-8/e1'):
            with self.assertRaises(argparse.ArgumentTypeError):
                view.parse_at(bad)
        self.assertEqual(view.cell_name(1008, 1040), 'H-8/b3')

    def test_sandbox_out(self):
        b = types.SimpleNamespace(map='246/0', repo=REPO)
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, 'frame.json'), 'w') as fh:
                json.dump({'map': '246'}, fh)
            self.assertEqual(view.sandbox_out(b, 'v.png', folder=d), os.path.join(d, 'views', 'v.png'))
            mine = os.path.join(d, 'scratch', 'a.png')
            self.assertEqual(view.sandbox_out(b, 'v.png', mine, folder=d), mine)
            self.assertEqual(view.sandbox_out(b, 'v.png', 'scratch/a.png', folder=d), mine)      # not mg's own folder
            for bad in (os.path.join(d, 'out', 'a.png'), 'out/a.png', 'scratch/../out/a.png', '../a.png'):
                with self.assertRaises(ValueError, msg=bad):
                    view.sandbox_out(b, 'v.png', bad, folder=d)
            with self.assertRaises(ValueError):
                view.sandbox_out(types.SimpleNamespace(map='245/0', repo=REPO), 'v.png', folder=d)
            with unittest.mock.patch.dict(os.environ, {view.SANDBOX_ENV: d}):
                self.assertEqual(view.sandbox_out(b, 'v.png'), os.path.join(d, 'views', 'v.png'))
        with unittest.mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop(view.SANDBOX_ENV, None)
            self.assertIsNone(view.sandbox_out(b, 'v.png'))
        with tempfile.TemporaryDirectory() as d, self.assertRaises(ValueError):
            view.sandbox_out(b, 'v.png', folder=d)                       # no frame.json: no sandbox


class FilterTests(unittest.TestCase):
    """--filter on a view: its name, its sidecar, the use log; without one the picture as rendered."""

    def test_filtered_and_not(self):
        rgb = np.random.default_rng(1).integers(0, 80, (150, 200, 3), np.uint8)
        args = ['246', '1', '--at', '10,10', '--yaw', '0', '--size', '200x150', '--height', '1']
        with tempfile.TemporaryDirectory() as d:
            for sub in ('zone', 'run'):
                os.makedirs(os.path.join(d, sub))
            with open(os.path.join(d, 'zone', 'frame.json'), 'w') as fh:
                json.dump(FRAME, fh)
            b = types.SimpleNamespace(map='246', root=os.path.join(d, 'run'), zone=os.path.join(d, 'zone'),
                                      cache=os.path.join(d, 'cache'), repo=os.path.join(d, 'repo'), frame=lambda: FRAME)
            log = os.path.join(b.root, 'filters.jsonl')
            env = {k: v for k, v in os.environ.items() if k != view.SANDBOX_ENV}
            with unittest.mock.patch.object(view, 'Bundle', lambda key: b), \
                    unittest.mock.patch.object(view, 'render', lambda *a, **k: rgb), \
                    unittest.mock.patch.object(view, 'work_root', lambda repo: d), \
                    unittest.mock.patch('tools.mapgen.extract.scene',
                                        lambda *a: types.SimpleNamespace(placed=[], lookup={})), \
                    unittest.mock.patch.dict(os.environ, env, clear=True), \
                    contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as err:
                view.main(args)
                self.assertFalse(os.path.exists(log))
                view.main(args + ['--filter', 'dark', '--gamma', '3'])
                with self.assertRaises(SystemExit):
                    view.main(args + ['--gamma', '40'])
            self.assertIn('--gamma 40: give a number from 0.25 to 4', err.getvalue())
            views = os.path.join(b.root, 'views')
            plain, filtered = 'view_10_10_yaw0_pitch0_h1.png', 'view_10_10_yaw0_pitch0_h1-filter-dark-gamma3.png'
            self.assertEqual(sorted(n for n in os.listdir(views) if n.endswith('.png')), sorted([plain, filtered]))
            Image.fromarray(rgb).save(os.path.join(d, 'as-before.png'), compress_level=1)
            with open(os.path.join(d, 'as-before.png'), 'rb') as x, open(os.path.join(views, plain), 'rb') as y:
                self.assertEqual(x.read(), y.read())
            with open(os.path.join(views, plain[:-4] + '.json')) as fh:
                self.assertNotIn('filter', json.load(fh))
            with open(os.path.join(views, filtered[:-4] + '.json')) as fh:
                self.assertEqual(json.load(fh)['filter']['values']['gamma'], 3)
            with open(log) as fh:
                use, = map(json.loads, fh)
            self.assertEqual((use['tool'], use['preset'], use['role'], use['at_px']), ('view', 'dark', None, [10, 10]))


def rasters():
    """Two levels on a 1024 grid (half the drawing's resolution): L0 a floor at 0 over x < 1000 and a pit at -6 to its
    right, L1 a bridge at 6 over x 500-700."""
    l0 = np.full((1024, 1024), np.nan, np.float32)
    l0[:, :500] = 0.0
    l0[:, 500:600] = -6.0
    l1 = np.full((1024, 1024), np.nan, np.float32)
    l1[:, 250:350] = 6.0
    return {0: l0, 1: l1}


class HeightTests(unittest.TestCase):
    def test_floor_at_scales_the_grid(self):
        r = rasters()
        self.assertEqual(view.floor_at(r, 100, 100), {0: 0.0})
        self.assertEqual(view.floor_at(r, 600, 100), {0: 0.0, 1: 6.0})
        self.assertEqual(view.floor_at(r, 1100, 100), {0: -6.0})
        self.assertEqual(view.floor_at(r, 1500, 100), {})
        self.assertEqual(view.floor_at(r, -5, 100), {})

    def test_lowest_floor_by_default(self):
        h, what, floor = view.eye_height(rasters(), 600, 100)
        self.assertEqual((h, what, floor), (view.EYE, 'L0', 0.0))

    def test_level_picks_its_floor(self):
        h, what, floor = view.eye_height(rasters(), 600, 100, level=1)
        self.assertEqual((h, what, floor), (6.0 + view.EYE, 'L1', 6.0))
        with self.assertRaisesRegex(ValueError, 'L1 has no walkable floor.*levels there: L0.*--height'):
            view.eye_height(rasters(), 100, 100, level=1)

    def test_level_in_a_room(self):
        """The height maps leave the rooms out: --level takes the bake's floor in a room of that level."""
        under, rooms = [(2.0, 'sa461'), (9.0, 'main')], [(1, 1.8, 2.2)]
        self.assertEqual(view.eye_height(rasters(), 100, 100, level=1, under=under, rooms=rooms),
                         (2.0 + view.EYE, 'L1', 2.0))
        for other in ([(2, 1.8, 2.2)], [(1, 5.0, 6.0)]):
            with self.assertRaisesRegex(ValueError, 'L1 has no walkable floor'):
                view.eye_height(rasters(), 100, 100, level=1, under=under, rooms=other)

    def test_rooms_at(self):
        square = {'type': 'Polygon', 'coordinates': [[[20, 20], [30, 20], [30, 30], [20, 30], [20, 20]]]}
        feats = [{'geometry': square, 'properties': {'kind': k, 'level': 1, 'h': [1.8, 2.2]}} for k in ('interior', 'walkable')]
        b = types.SimpleNamespace(exists=lambda *p: True, read_features=lambda *p: feats)
        self.assertEqual(view.rooms_at(b, 100, 100), [(1, 1.8, 2.2)])
        self.assertEqual(view.rooms_at(b, 200, 100), [])
        self.assertEqual(view.rooms_at(types.SimpleNamespace(exists=lambda *p: False), 100, 100), [])

    def test_height_outright(self):
        self.assertEqual(view.eye_height(rasters(), 1500, 100, height=40), (40.0, 'given', None))

    def test_no_floor_needs_height(self):
        with self.assertRaisesRegex(ValueError, r'give --height.*nearest floor is at 119\d,10\d \(L0\)'):
            view.eye_height(rasters(), 1230, 100)
        with self.assertRaisesRegex(ValueError, 'give --height'):
            view.eye_height(rasters(), 1900, 100)

    def test_a_floor_under_the_level_wins(self):
        # a room under the bridge that the level raster (its top floor) hides, from the bake
        h, what, floor = view.eye_height(rasters(), 600, 100, under=[(-2.0, 'sa461'), (6.0, 'main')])
        self.assertEqual((what, floor), ('sa461', -2.0))
        # --level still takes the level's own floor
        self.assertEqual(view.eye_height(rasters(), 600, 100, level=1, under=[(-2.0, 'sa461')])[1], 'L1')

    def test_spans_at_merges_one_floor(self):
        cell = 0.2
        sp = {'u': np.array([100.0, 100.05, 100.1, 100.1, 103.0]), 'v': np.array([50.0, 50.0, 50.05, 50.1, 50.0]),
              'h': np.array([6.3, 6.0, 0.4, 6.5, -9.0]), 'source': np.array(['main', 'main', 'sa1', 'main', 'main']),
              'cell': cell}
        self.assertEqual(view.spans_at(sp, 400, 200), [(0.4, 'sa1'), (6.0, 'main')])
        self.assertEqual(view.spans_at(sp, 300, 200), [])
        self.assertEqual(view.spans_at(None, 400, 200), [])


def wall(x0, x1, n, h0, h1, rgb):
    """A vertical quad across x at north n, from h0 to h1, of one vertex colour (0x80 = 1.0)."""
    xnh = np.array([[x0, n, h0], [x1, n, h0], [x1, n, h1], [x0, n, h1]], float)
    col = np.tile(np.array(list(rgb) + [128], np.uint8), (4, 1))
    uv = np.zeros((4, 2), np.float32)
    return mmb.Placed(xnh, col, uv, np.array([[0, 1, 2], [0, 2, 3]]), 'none', False, 'm', 0)


@unittest.skipUnless(HAVE_GL, 'no moderngl or headless OpenGL context')
class RenderTests(unittest.TestCase):
    def test_wall_ahead_and_depth(self):
        near = wall(-2, 2, 10, -2, 2, (128, 0, 0))                # red, 10 north, 4 wide
        far = wall(-50, 50, 30, -50, 50, (0, 0, 128))             # blue, behind it and larger
        mvp = view.camera((0, 0, 0), 0, 0, 90, (200, 100))
        rgb = view.render([far, near], {}, mvp, (200, 100), supersample=1)
        self.assertEqual(rgb.shape, (100, 200, 3))
        self.assertGreater(rgb[50, 100, 0], 200)                  # the near wall in front, whatever the draw order
        self.assertLess(rgb[50, 100, 2], 30)
        self.assertGreater(rgb[50, 20, 2], 200)                   # the far wall around it
        back = view.render([far, near], {}, view.camera((0, 0, 0), 180, 0, 90, (200, 100)), (200, 100),
                           supersample=1)
        self.assertTrue((back == view.SKY).all())                 # looking south: sky only

    def test_supersampled_size(self):
        rgb = view.render([wall(-2, 2, 10, -2, 2, (128, 128, 128))], {},
                          view.camera((0, 0, 0), 0, 0, 60, (64, 48)), (64, 48))
        self.assertEqual(rgb.shape, (48, 64, 3))


if __name__ == '__main__':
    unittest.main()
