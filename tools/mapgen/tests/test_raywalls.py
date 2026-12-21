"""The ray candidate for natural walls (geolines.ray_wall_tracer): waist-height rays and cliff probes from the floor."""
import unittest

import numpy as np

from tools.mapgen.geolines import detect as D
from tools.mapgen.geolines import ray_wall_tracer as Y
from tools.mapgen.tests.test_rockwalls import FRAME, bank, bank_x, grid, layer

TAN60 = np.tan(np.radians(60))


def px_world():
    """World x, y of every px centre of the 2048 frame (FRAME: 4 px a yalm)."""
    c = np.arange(2048) + 0.5
    X, Yy = np.meshgrid(c, c)
    r = FRAME['record']
    return X / 4 + r['off_x'], -(Yy / 4 + r['off_y'])


def walk_where(f, lo=2.0, hi=38.0):
    """A walk raster: f(x, y) -> floor height or nan, inside [lo, hi] yalm."""
    x, y = px_world()
    inside = (x >= lo) & (x <= hi) & (y >= lo) & (y <= hi)
    out = np.full(x.shape, np.nan, np.float32)
    v = f(x[inside], y[inside])
    out[inside] = v
    return out


def middle(lines, lo=12.0, hi=28.0):
    """The lines away from the test mesh's edges (their mean world y between lo and hi)."""
    out = []
    for ln in lines:
        y = -(ln.pts[:, 1] / 4 + FRAME['record']['off_y'])
        if lo <= y.mean() <= hi:
            out.append(ln)
    return out


def world_x(ln):
    return ln.pts[:, 0] / 4 + FRAME['record']['off_x']


def world_y(ln):
    return -(ln.pts[:, 1] / 4 + FRAME['record']['off_y'])


class Bank(unittest.TestCase):
    """A plateau 5 yalm high over ground, a curving bank between, floor on both."""

    @classmethod
    def setUpClass(cls):
        cls.tri = grid(bank)
        foot = 5 / TAN60
        walk = walk_where(lambda x, y: np.where(x < bank_x(y) - 0.3, 5.0,
                                                np.where(x > bank_x(y) + foot + 0.3, 0.0, np.nan)))
        cls.walls, cls.cliffs, cls.probes, cls.st = Y.lines(layer(cls.tri), FRAME, walk)

    def test_the_bank_is_one_cliff_line_along_its_top(self):
        c = middle(self.cliffs)
        self.assertEqual(len(c), 1, self.st)
        err = np.abs(world_x(c[0]) - bank_x(world_y(c[0])))
        self.assertLess(err.max(), 0.6)                     # yalm: on the top edge
        self.assertGreater(np.ptp(world_y(c[0])), 30)

    def test_the_face_seen_from_below_is_no_second_line(self):
        self.assertEqual(middle(self.walls), [])
        self.assertGreater(self.st['walls_under_cliffs'], 0)

    def test_the_height_map_placed_the_edge(self):
        self.assertGreater(self.st['hint_placed'], self.st['hint_disagreed'])


class BandBank(unittest.TestCase):
    """The slope-band candidate (band_wall_tracer) on the same bank: its edge with the plateau's floor is the line."""

    def test_the_bank_is_one_cliff_line_along_its_top(self):
        from tools.mapgen.geolines import band_wall_tracer as BW

        def rough(x, y):                                   # the bank's slope varies along it, as ground does
            top = 5.0
            k = np.tan(np.radians(50 + 8 * np.sin(y / 3)))
            return top - np.clip((x - bank_x(y)) * k, 0, top)
        tri = grid(rough, step=0.5)
        walk = walk_where(lambda x, y: np.where(x < bank_x(y) - 0.3, 5.0, np.where(x > bank_x(y) + 6, 0.0, np.nan)))
        walls, cliffs, _, st = BW.lines(layer(tri), FRAME, walk)
        c = middle(cliffs)
        self.assertEqual(len(c), 1, st)
        err = np.abs(world_x(c[0]) - bank_x(world_y(c[0])))
        self.assertLess(err.max(), 0.8)                     # yalm: on the top edge (a vertex of the mesh)
        self.assertEqual(middle(walls), [])


def box(x0, x1, y0, y1, h, lean=0.0):
    """A closed box's four sides and its top (two triangles each); with lean (yalm, or four: the y0, x1, y1 and x0
    sides), the sides lean in so far at the top (a rock, a bank: not upright, so not built)."""
    l0, l1, l2, l3 = np.broadcast_to(np.asarray(lean, float), (4,))
    c = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    t = [(x0 + l3, y0 + l0), (x1 - l1, y0 + l0), (x1 - l1, y1 - l2), (x0 + l3, y1 - l2)]
    out = []
    for k in range(4):
        (ax, ay), (bx, by) = c[k], c[(k + 1) % 4]
        (cx, cy), (dx, dy) = t[k], t[(k + 1) % 4]
        out += [[(ax, ay, 0), (bx, by, 0), (dx, dy, h)], [(ax, ay, 0), (dx, dy, h), (cx, cy, h)]]
    (a0, b0), (a1, b1) = t[0], t[2]
    out += [[(a0, b0, h), (a1, b0, h), (a1, b1, h)], [(a0, b0, h), (a1, b1, h), (a0, b1, h)]]
    return np.array(out, float)


LEAN = np.array([0.2, 0.5, 0.8, 1.1])    # yalm in over 3 up, per side: 86 to 70 degrees, as rough ground varies


class Walls(unittest.TestCase):
    def trace(self, h, lean=LEAN):
        tri = np.concatenate([grid(lambda x, y: 0 * x), box(18, 22, 5, 35, h, lean * h / 3)])
        walk = walk_where(lambda x, y: np.where((x > 17.7) & (x < 22.3) & (y > 4.7) & (y < 35.3), np.nan, 0.0))
        return Y.lines(layer(tri), FRAME, walk)

    def test_a_wall_waist_high_or_more_is_one_closed_line_on_its_faces(self):
        walls, cliffs, _, st = self.trace(3.0)
        self.assertEqual(len(walls), 1, st)
        ln = walls[0]
        self.assertTrue(ln.closed)
        x, y = world_x(ln), world_y(ln)
        d0, d1, d2, d3 = LEAN * Y.WAIST / 3                  # the faces lean in so far at waist height
        on_face = np.minimum(np.minimum(np.abs(x - 18 - d3), np.abs(x - 22 + d1)),
                             np.minimum(np.abs(y - 5 - d0), np.abs(y - 35 + d2)))
        self.assertLess(on_face.max(), 0.1)                 # every point on a face: straight, corners sharp
        self.assertLessEqual(len(ln.pts), 6)
        self.assertEqual(cliffs, [])

    def test_a_battered_wall_one_slope_all_round_is_the_brick_tracers(self):
        walls, cliffs, _, st = self.trace(3.0, lean=0.5)
        self.assertEqual((walls, cliffs), ([], []))
        self.assertGreater(st['built_samples'], 0)

    def test_an_upright_wall_is_the_brick_tracers(self):
        walls, cliffs, _, st = self.trace(3.0, lean=0.0)
        self.assertEqual((walls, cliffs), ([], []))
        self.assertGreater(st['built_samples'], 0)

    def test_a_curb_under_waist_height_is_no_wall(self):
        walls, cliffs, _, st = self.trace(0.6)
        self.assertEqual(middle(walls), [])
        self.assertEqual(middle(cliffs), [])


class Cracks(unittest.TestCase):
    def test_a_narrow_crack_is_no_cliff_a_drop_is(self):
        # flat floor, a 0.5 yalm crack 3 deep at x 20 (floor both sides), and a 3 yalm drop at x 30 (rough: its face
        # 55 to 85 degrees along it)
        def h(x, y):
            face = np.tan(np.radians(70 + 15 * np.sin(y / 2)))
            return np.where((x > 19.9) & (x < 20.6), -3.0, -np.clip((x - 30.1) * face, 0, 3))
        tri = grid(h, step=0.25)
        walk = walk_where(lambda x, y: np.where((x < 19.6) | ((x > 20.9) & (x < 29.8)), 0.0, np.nan))
        walls, cliffs, _, st = Y.lines(layer(tri), FRAME, walk)
        xs = [float(np.median(world_x(ln))) for ln in middle(cliffs) if np.ptp(world_y(ln)) > 10]
        self.assertTrue(any(abs(x - 30) < 0.6 for x in xs), (xs, st))
        self.assertFalse(any(abs(x - 20.2) < 1.5 for x in xs), xs)


class Outline(unittest.TestCase):
    def test_loops_go_round_the_floor_with_it_on_the_left(self):
        w = np.full((2048, 2048), np.nan, np.float32)
        w[100:110, 200:220] = 1.0
        loops = Y.outline(w)
        self.assertEqual(len(loops), 1)
        P, out, h = loops[0]
        self.assertEqual(len(P), 2 * (10 + 20))
        inside = P - 0.5 * out                               # half a px inward of every edge is floor
        self.assertTrue(np.isfinite(w[inside[:, 1].astype(int), inside[:, 0].astype(int)]).all())
        outside = P + 0.5 * out
        self.assertFalse(np.isfinite(w[outside[:, 1].astype(int), outside[:, 0].astype(int)]).any())

    def test_two_floors_touching_at_a_corner_are_two_loops(self):
        w = np.full((2048, 2048), np.nan, np.float32)
        w[100:110, 100:110] = 1.0
        w[110:120, 110:120] = 1.0
        self.assertEqual(len(Y.outline(w)), 2)


class Strays(unittest.TestCase):
    def walk(self):
        w = np.full((2048, 2048), np.nan, np.float32)
        w[100:200, 100:300] = 0.0                            # a floor 100 x 200 px
        return w

    def test_a_short_stroke_across_the_floor_or_far_from_it_goes(self):
        from tools.mapgen.tests.test_rockwalls import line
        lines = [line((150, 150), (160, 150)),                # on the floor, walkable both sides
                 line((150, 600), (160, 600)),                # far from any floor
                 line((100, 120), (100, 140))]                # on the floor's edge: bounds it
        self.assertEqual(Y.strays(lines, self.walk(), 4.0), [True, True, False])

    def test_a_long_line_or_one_tied_at_both_ends_stays(self):
        from tools.mapgen.tests.test_rockwalls import line
        lines = [line((120, 150), (280, 150)),                # long
                 line((150, 160), (160, 160)), line((150, 150), (150, 160)), line((160, 150), (160, 160)),
                 line((150, 150), (160, 150))]                # a closed little box of four tied pieces
        self.assertEqual(Y.strays(lines, self.walk(), 4.0), [False] * 5)

    def test_floorless_needs_floor_nowhere_near(self):
        from tools.mapgen.tests.test_rockwalls import line
        self.assertEqual(Y.floorless([line((150, 600), (300, 600)), line((150, 205), (300, 205))], self.walk(), 4.0),
                         [True, False])


class Holes(unittest.TestCase):
    def test_a_small_hole_in_the_floor_is_no_wall_a_big_one_is(self):
        tri = np.concatenate([grid(lambda x, y: 0 * x), box(10, 11, 20, 21, 3.0, LEAN), box(24, 30, 15, 25, 3.0, LEAN)])
        walk = walk_where(lambda x, y: np.where(((x > 9.7) & (x < 11.3) & (y > 19.7) & (y < 21.3)) |
                                                ((x > 23.7) & (x < 30.3) & (y > 14.7) & (y < 25.3)), np.nan, 0.0))
        walls, _, _, st = Y.lines(layer(tri), FRAME, walk)
        mid = [ln for ln in walls if 8 < np.median(world_x(ln)) < 32 and 12 < np.median(world_y(ln)) < 28]
        self.assertEqual(len(mid), 1, st)                    # the 6 x 10 block, not the 1 x 1 post
        self.assertGreater(np.median(world_x(mid[0])), 23)


class Joins(unittest.TestCase):
    """close and clutter: a floor 100 to 400 px square (4 px a yalm), natural lines along its north edge (y 100)."""

    @classmethod
    def setUpClass(cls):
        cls.walk = np.full((2048, 2048), np.nan, np.float32)
        cls.walk[100:400, 100:400] = 0.0

    def close(self, walk, *lines):
        return Y.close(list(lines), list(lines), walk, 4.0)

    def test_two_ends_along_the_floors_edge_join(self):
        from tools.mapgen.tests.test_rockwalls import line
        out, n = self.close(self.walk, line((110, 98), (200, 98)), line((230, 99), (380, 99)))
        self.assertEqual((n, len(out)), (1, 1))

    def test_a_way_through_stays_open(self):
        from tools.mapgen.tests.test_rockwalls import line
        walk = self.walk.copy()
        walk[60:100, 205:225] = 0.0                          # a passage 5 yalm wide north out of the floor
        out, n = self.close(walk, line((110, 98), (204, 98)), line((226, 98), (380, 98)))
        self.assertEqual((n, len(out)), (0, 2))

    def test_a_corner_stays_sharp(self):
        from tools.mapgen.tests.test_rockwalls import line
        out, n = self.close(self.walk, line((200, 98), (120, 98)), line((98, 200), (98, 120)))
        self.assertEqual((n, len(out)), (1, 1))
        self.assertIn((98, 98), {tuple(p) for p in out[0].pts[:, :2]})

    def test_ends_heading_elsewhere_do_not_join(self):
        from tools.mapgen.tests.test_rockwalls import line
        out, n = self.close(self.walk, line((200, 40), (200, 98)), line((230, 98), (230, 40)))
        self.assertEqual(n, 0)

    def test_clutter_goes_on_natural_layers_only(self):
        from tools.mapgen.tests.test_rockwalls import line
        shore, crate = line((110, 98), (380, 98)), line((200, 250), (240, 250))
        edge = line((398, 200), (398, 240))                  # as short, but the floor's own edge
        far = line((900, 900), (940, 900))                   # no floor near it
        self.assertEqual(Y.clutter([crate, edge, far], [shore], self.walk, 4.0), [True, False, True])
        town = line((600, 100), (600, 1000))
        self.assertEqual(Y.clutter([crate, far, town], [shore], self.walk, 4.0), [False] * 3)


if __name__ == '__main__':
    unittest.main()
