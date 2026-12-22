"""ray-tracer (geolines.ray_tracer), natural walls and cliffs: waist-height rays and cliff probes from the floor."""
import re
import unittest
from unittest import mock

import numpy as np

from tools.mapgen.geolines import city_wall_tracer as CW
from tools.mapgen.geolines import clean as C
from tools.mapgen.geolines import ray_tracer as RT
from tools.mapgen.geolines import walls as W
from tools.mapgen.geolines.settings import Tracing
from tools.mapgen.tests.test_combine import FRAME, bank, bank_x, grid, layer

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


class CliffStep(unittest.TestCase):
    """_drops and _edge take all rays at once and answer as one ray after another does."""

    def test_as_one_by_one(self):
        r = np.random.default_rng(2)
        want, s = Tracing(), np.arange(1, 13) * RT.STEP
        n, ppy = 3000, 3.2
        down, at_floor = r.random((n, 12)) < 0.2, r.random((n, 12)) < 0.15
        P, a = r.uniform(5, 2040, (n, 2)), r.uniform(0, 2 * np.pi, n)
        N, least = np.stack([np.cos(a), np.sin(a)], 1), r.uniform(0, 1, n)
        hmap = np.where(r.random((2048, 2048)) < 0.1, np.nan, r.uniform(0, 3, (2048, 2048))).astype(np.float32)
        rows, found = [], []
        for i in range(n):
            if not down[i].any():
                continue
            k = int(np.flatnonzero(down[i])[0])
            last = np.flatnonzero(at_floor[i, :k])
            s0 = s[last[-1]] if len(last) else 0.0
            if at_floor[i, k:k + int(round(RT.HOLE / RT.STEP)) + 1].any() or s[k] - s0 > want.cliff_ease_yalm:
                continue
            rows.append((i, s0, s[k]))
            u = np.arange(s0, s[k] + 1e-9, 1 / ppy)
            q = P[i] + (u * ppy)[:, None] * N[i]
            gone = ~(hmap[np.clip(q[:, 1].astype(int), 0, 2047), np.clip(q[:, 0].astype(int), 0, 2047)] >= least[i])
            found.append(u[np.argmax(gone)] if gone.any() else None)
        i, s0, sk = RT._drops(down, at_floor, s, want)
        self.assertEqual(list(zip(i.tolist(), s0.tolist(), sk.tolist())), rows)
        t, ok = RT._edge(hmap, P[i], N[i], least[i], s0, sk, ppy)
        self.assertEqual([x if y else None for x, y in zip(t.tolist(), ok.tolist())], found)
        self.assertTrue(len(rows) > 500 and None in found and any(x is not None for x in found))


class Bank(unittest.TestCase):
    """A plateau 5 yalm high over ground, a curving bank between, floor on both."""

    @classmethod
    def setUpClass(cls):
        cls.tri = grid(bank)
        foot = 5 / TAN60
        walk = walk_where(lambda x, y: np.where(x < bank_x(y) - 0.3, 5.0,
                                                np.where(x > bank_x(y) + foot + 0.3, 0.0, np.nan)))
        cls.walls, cls.cliffs, cls.st = RT.lines(layer(cls.tri), FRAME, walk)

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
        return RT.lines(layer(tri), FRAME, walk)

    def test_a_wall_waist_high_or_more_is_one_closed_line_on_its_faces(self):
        walls, cliffs, st = self.trace(3.0)
        self.assertEqual(len(walls), 1, st)
        ln = walls[0]
        self.assertTrue(ln.closed)
        x, y = world_x(ln), world_y(ln)
        d0, d1, d2, d3 = LEAN * Tracing.waist_yalm / 3                  # the faces lean in so far at waist height
        on_face = np.minimum(np.minimum(np.abs(x - 18 - d3), np.abs(x - 22 + d1)),
                             np.minimum(np.abs(y - 5 - d0), np.abs(y - 35 + d2)))
        self.assertLess(on_face.max(), 0.1)                 # every point on a face: straight, corners sharp
        self.assertLessEqual(len(ln.pts), 6)
        self.assertEqual(cliffs, [])

    def test_a_battered_wall_one_slope_all_round_is_the_city_wall_tracers(self):
        walls, cliffs, st = self.trace(3.0, lean=0.5)
        self.assertEqual((walls, cliffs), ([], []))
        self.assertGreater(st['built_samples'], 0)

    def test_an_upright_wall_is_the_city_wall_tracers(self):
        walls, cliffs, st = self.trace(3.0, lean=0.0)
        self.assertEqual((walls, cliffs), ([], []))
        self.assertGreater(st['built_samples'], 0)

    def test_a_curb_under_waist_height_is_no_wall(self):
        walls, cliffs, st = self.trace(0.6)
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
        walls, cliffs, st = RT.lines(layer(tri), FRAME, walk)
        xs = [float(np.median(world_x(ln))) for ln in middle(cliffs) if np.ptp(world_y(ln)) > 10]
        self.assertTrue(any(abs(x - 30) < 0.6 for x in xs), (xs, st))
        self.assertFalse(any(abs(x - 20.2) < 1.5 for x in xs), xs)


class Whole(unittest.TestCase):
    """walls.layer_lines, both tracers and the clean-up, on the bank."""

    @classmethod
    def setUpClass(cls):
        foot = 5 / TAN60
        cls.walk = walk_where(lambda x, y: np.where(x < bank_x(y) - 0.3, 5.0,
                                                    np.where(x > bank_x(y) + foot + 0.3, 0.0, np.nan)), 14, 66)
        cls.lay = layer(grid(bank, 80))                      # its own edges further off than any join reaches
        cls.lay.walk = cls.lay.floor = cls.walk
        cls.lines, cls.st = W.layer_lines(cls.lay, FRAME)

    def along(self, lines):
        return [ln for ln in lines if np.abs(world_x(ln) - bank_x(world_y(ln))).max() < 1.5
                and np.ptp(world_y(ln)) > 45]

    def test_the_bank_is_one_cliff_in_walls_svg(self):
        got = self.along(self.lines)
        self.assertEqual([ln.kind for ln in got], ['cliff'], self.st)
        self.assertIn('data-kind="cliff"', W.svg([('L0', got)]))

    def test_every_written_coordinate_is_a_whole_pixel(self):
        for ln in self.lines:
            self.assertTrue(np.all(ln.pts[:, :2] == np.round(ln.pts[:, :2])), ln.pts)
        for d in re.findall(r' d="([^"]*)"', W.svg([('L0', self.lines)])):
            self.assertRegex(d, r'^M-?\d+,-?\d+( L-?\d+,-?\d+)+( Z)?$')

    def test_a_layers_settings_reach_the_tracer(self):
        self.lay.tracing = Tracing(tracers='city-wall-tracer')
        try:
            lines, st = W.layer_lines(self.lay, FRAME)
        finally:
            del self.lay.tracing
        self.assertNotIn('rays', st)
        self.assertEqual(st['tracing'], {'tracers': 'city-wall-tracer'})
        self.assertFalse([ln for ln in lines if ln.kind])


class Settings(unittest.TestCase):
    def test_a_lower_waist_finds_a_low_wall_a_higher_one_loses_it(self):
        tri = np.concatenate([grid(lambda x, y: 0 * x), box(18, 22, 5, 35, 0.8, LEAN * 0.8 / 3)])
        walk = walk_where(lambda x, y: np.where((x > 17.7) & (x < 22.3) & (y > 4.7) & (y < 35.3), np.nan, 0.0))
        self.assertEqual(middle(RT.lines(layer(tri), FRAME, walk)[0]), [])
        self.assertEqual(len(middle(RT.lines(layer(tri), FRAME, walk, want=Tracing(waist_yalm=0.5))[0])), 1)

    def test_a_deeper_cliff_drop_leaves_the_bank_out(self):
        walk = walk_where(lambda x, y: np.where(x < bank_x(y) - 0.3, 5.0, np.nan))
        lay = layer(grid(bank))
        self.assertEqual(len(middle(RT.lines(lay, FRAME, walk)[1])), 1)
        self.assertEqual(middle(RT.lines(lay, FRAME, walk, want=Tracing(cliff_drop_yalm=6.0))[1]), [])


class CitySettings(unittest.TestCase):
    """The city wall tracer's settings (city_...)."""

    def test_a_longer_shortest_line_takes_a_crate_away_not_a_house(self):
        tri = np.concatenate([grid(lambda x, y: 0 * x), box(8, 11, 18, 21, 3), box(20, 30, 14, 24, 3)])
        for yalm, want in ((4, [12, 40]), (8, [40])):             # yalm round
            lay = layer(tri)
            lay.tracing = Tracing(city_shortest_line_yalm=yalm)
            got = sorted(round(ln.length() / 4) for ln in middle(W.layer_lines(lay, FRAME)[0]))
            self.assertEqual(got, want)                           # not the mesh's rim: it lies on terrain block lines

    def test_the_shortest_built_line_leaves_the_ray_tracers_lines(self):
        def arm(x, y):                                            # 5 yalm, one end on the others
            return C.Line(np.array([(100.0, 1920.0, 0.0), (100.0 + x, 1920.0 + y, 0.0)]), False)
        lay = layer(grid(lambda x, y: 0 * x))
        lay.walk = lay.floor = walk_where(lambda x, y: 0 * x)
        for yalm in (4, 8):
            lay.tracing = Tracing(city_shortest_line_yalm=yalm)
            with mock.patch.object(RT, 'lines', return_value=([arm(20, 0), arm(-10, 17), arm(-10, -17)], [], {})):
                self.assertEqual(len(middle(W.layer_lines(lay, FRAME)[0])), 2, yalm)       # two of them join

    def test_how_deep_lines_are_kept(self):
        for deck, yalm, want in ((6, 8, 1), (6, 5, 0), (12, 8, 0), (12, 20, 1)):
            tri = np.concatenate([grid(lambda x, y: 0 * x), box(15, 25, 15, 25, 3), grid(lambda x, y: 0 * x + deck)])
            got = CW.lines(layer(tri), FRAME, Tracing(city_deepest_line_yalm=yalm))[0]
            self.assertEqual(len([ln for ln in middle(got) if ln.height() < 1 and ln.length() < 100 * 4]), want, (deck, yalm))


class CoveredFoot(unittest.TestCase):
    def test_a_line_under_a_leaning_cliff_stays_one_under_a_deck_goes(self):
        # a face up from its foot at x 20 to 12 yalm, with a top that stands 1 yalm out over the ground before it
        lean = np.concatenate([grid(lambda x, y: 0 * x), grid(lambda x, y: 0 * x + 12) * [0.5, 1, 1] + [1, 0, 0]])
        face = np.array([[(20, 0.5, 0), (20, 39.5, 0), (20, 39.5, 12)], [(20, 0.5, 0), (20, 39.5, 12), (20, 0.5, 12)]], float)
        foot = lambda tri: [ln for ln in middle(CW.lines(layer(tri), FRAME)[0])
                            if abs(np.median(world_x(ln)) - 20) < 0.5 and ln.height() < 1]
        self.assertEqual(len(foot(np.concatenate([lean, face]))), 1)
        deck = grid(lambda x, y: 0 * x + 12.5)
        self.assertEqual(foot(np.concatenate([lean, face, deck])), [])


class BlockEdges(unittest.TestCase):
    """The ground of a zone is laid in 40 yalm blocks: where the last one stops is no cliff."""

    def both(self, tri, x1):
        lay = layer(tri)
        walk = walk_where(lambda x, y: np.where(x < x1 - 0.3, 0.0, np.nan), 0.3, 39.7)
        near = lambda ls: [ln for ln in ls if abs(np.median(world_x(ln)) - x1) < 1.5 and np.ptp(world_y(ln)) > 20]
        w, c, _ = RT.lines(lay, FRAME, walk)
        return len(near(CW.lines(lay, FRAME)[0])), len(near(w + c))

    def test_a_blocks_end_is_no_line_a_rim_elsewhere_is(self):
        ground = grid(lambda x, y: 0 * x)
        self.assertEqual(self.both(ground, 40), (0, 0))
        self.assertEqual(self.both(ground[ground[:, :, 0].max(1) <= 33], 33), (1, 1))      # a walkway over nothing

    def test_a_cliff_or_a_built_face_on_a_block_line_stays(self):
        ground = grid(lambda x, y: 0 * x)
        face = np.array([[(40, 0, 0), (40, 40, 0), (40, 40, -6)], [(40, 0, 0), (40, 40, -6), (40, 0, -6)]], float)
        self.assertEqual(self.both(np.concatenate([ground, face]), 40)[0], 1)
        below = grid(lambda x, y: 0 * x - 6) + [40, 0, 0]
        self.assertEqual(self.both(np.concatenate([ground, face, below]), 40)[0], 2)       # its edge and its foot


class Slit(unittest.TestCase):
    def test_a_bank_narrower_than_a_px_is_an_edge(self):
        w = np.full((2048, 2048), np.nan, np.float32)
        w[100:140, 100:120], w[100:140, 120:140] = 16.0, 0.0
        got = RT.slit(w, 0.8)
        self.assertTrue(np.isnan(got[100:140, 120]).all())                                 # the px at its foot
        self.assertEqual((int(np.isnan(got[100:140, 100:140]).sum()), float(got[120, 119])), (40, 16.0))
        self.assertEqual(len(RT.outline(got)), 2)

    def test_a_map_that_shows_the_bank_stays_as_it_is(self):
        w = np.zeros((2048, 2048), np.float32)
        w[:, 100:] = 16.0
        self.assertTrue(np.isfinite(RT.slit(w, 3.2)).all())

    def test_ground_one_walks_up_is_whole(self):
        hill = np.tile(np.tan(np.radians(50)) / 0.8 * np.arange(2048, dtype=np.float32), (2048, 1))
        self.assertTrue(np.isfinite(RT.slit(hill, 0.8)).all())


class Outline(unittest.TestCase):
    def test_loops_go_round_the_floor_with_it_on_the_left(self):
        w = np.full((2048, 2048), np.nan, np.float32)
        w[100:110, 200:220] = 1.0
        loops = RT.outline(w)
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
        self.assertEqual(len(RT.outline(w)), 2)


class Holes(unittest.TestCase):
    def test_a_small_hole_in_the_floor_is_no_wall_a_big_one_is(self):
        tri = np.concatenate([grid(lambda x, y: 0 * x), box(10, 11, 20, 21, 3.0, LEAN), box(24, 30, 15, 25, 3.0, LEAN)])
        walk = walk_where(lambda x, y: np.where(((x > 9.7) & (x < 11.3) & (y > 19.7) & (y < 21.3)) |
                                                ((x > 23.7) & (x < 30.3) & (y > 14.7) & (y < 25.3)), np.nan, 0.0))
        walls, _, st = RT.lines(layer(tri), FRAME, walk)
        mid = [ln for ln in walls if 8 < np.median(world_x(ln)) < 32 and 12 < np.median(world_y(ln)) < 28]
        self.assertEqual(len(mid), 1, st)                    # the 6 x 10 block, not the 1 x 1 post
        self.assertGreater(np.median(world_x(mid[0])), 23)


if __name__ == '__main__':
    unittest.main()
