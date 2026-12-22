"""How the two tracers' lines go together (geolines.combine), natural lines smoothed and joined (geolines.smooth), and
the line-quality counts (geolines.measure)."""
import unittest
from types import SimpleNamespace

import numpy as np

from tools.mapgen.geolines import city_wall_tracer as CW
from tools.mapgen.geolines import clean as C
from tools.mapgen.geolines import combine as K
from tools.mapgen.geolines import measure as M
from tools.mapgen.geolines import smooth as SM

FRAME = {'record': {'off_x': -10.0, 'off_y': -500.0}, 's': 1.0}     # 4 px a yalm; world y 0..40 -> px 2000..1840
PPY = 4.0


def grid(h, n=40, step=1.0):
    """A welded heightfield mesh over [0, n] x [0, n] yalm: h(x, y) -> height."""
    xs = np.arange(0, n + step / 2, step)
    X, Y = np.meshgrid(xs, xs, indexing='ij')
    Z = h(X, Y)
    P = np.stack([X, Y, Z], -1)
    a, b, c, d = P[:-1, :-1], P[1:, :-1], P[1:, 1:], P[:-1, 1:]
    return np.concatenate([np.stack([a, b, c], 2).reshape(-1, 3, 3), np.stack([a, c, d], 2).reshape(-1, 3, 3)])


def bank_x(y):
    return 20 + 3 * np.sin(y / 6)


def bank(x, y, top=5.0):
    """A plateau `top` high west of a curving bank that falls at 60 degrees to the ground east of it."""
    return top - np.clip((x - bank_x(y)) * np.tan(np.radians(60)), 0, top)


def layer(tri, name='L0'):
    no = np.zeros(len(tri), bool)
    return SimpleNamespace(name=name, tri=tri, alpha=no, scenery=no, cut=None)


def line(*pts, h=0.0, closed=False):
    return C.Line([(x, y, h) for x, y in pts], closed)


class Smooth(unittest.TestCase):
    def test_a_sawtooth_wall_comes_out_straight(self):
        x = np.arange(0, 41, 2.0)
        ln = C.Line(np.c_[x, 100 + 0.6 * (np.arange(len(x)) % 2), np.zeros(len(x))])
        s = SM.smooth(ln)
        self.assertEqual(len(s.pts), 2)
        self.assertLess(np.abs(s.pts[:, 1] - 100.3).max(), 0.35)

    def test_a_corner_stays_sharp_and_put(self):
        ln = line(*[(x, 0) for x in range(0, 21, 2)], *[(20, y) for y in range(2, 21, 2)])
        s = SM.smooth(ln)
        self.assertEqual(s.pts[:, :2].tolist(), [[0, 0], [20, 0], [20, 20]])

    def test_a_curve_keeps_its_shape(self):
        t = np.linspace(0, np.pi, 60)
        ln = C.Line(np.c_[100 + 40 * np.cos(t), 100 + 40 * np.sin(t), np.zeros(60)])
        s = SM.smooth(ln)
        r = np.hypot(s.pts[:, 0] - 100, s.pts[:, 1] - 100)
        self.assertLess(np.abs(r - 40).max(), 1.0)
        self.assertGreater(len(s.pts), 6)


class Link(unittest.TestCase):
    def test_pieces_going_on_into_each_other_join(self):
        out, n = SM.link([line((0, 0), (20, 0)), line((26, 1), (50, 1))], 12)
        self.assertEqual((len(out), n), (1, 1))
        self.assertEqual(out[0].pts[:, 0].tolist(), [0, 20, 26, 50])

    def test_pieces_at_an_angle_or_far_stay(self):
        self.assertEqual(SM.link([line((0, 0), (20, 0)), line((24, 2), (24, 30))], 12)[1], 0)
        self.assertEqual(SM.link([line((0, 0), (20, 0)), line((40, 0), (60, 0))], 12)[1], 0)


def plain_despike(P, closed):
    """despike as its rule reads: the first spike goes, then look again from the start."""
    changed = True
    while changed and len(P) > (3 if closed else 2):
        changed = False
        n = len(P)
        for k in range(n) if closed else range(1, n - 1):
            u, v = P[k, :2] - P[k - 1, :2], P[(k + 1) % n, :2] - P[k, :2]
            lu, lv = np.hypot(*u), np.hypot(*v)
            if lu < SM.SPIKE and lv < SM.SPIKE and np.dot(u, v) < np.cos(np.radians(SM.SPIKE_DEG)) * lu * lv:
                P, changed = np.delete(P, k, 0), True
                break
    return P


def plain_windows(s, pinned, total, width):
    """{point: its window} as the rule reads: every point against all the others of its line."""
    out, piv = {}, np.flatnonzero(pinned)
    for k in np.flatnonzero(~pinned):
        ds = s - s[k]
        if total is not None:
            ds = (ds + total / 2) % total - total / 2
        dp = ds[piv]
        out[int(k)] = np.flatnonzero((np.abs(ds) <= width) & (ds >= dp[dp < 0].max(initial=-np.inf)) &
                                     (ds <= dp[dp > 0].min(initial=np.inf))).tolist()
    return out


class SmoothFast(unittest.TestCase):
    """despike and the averaging windows answer as the plain rules do, on lines of every shape."""

    def setUp(self):
        self.r = np.random.default_rng(1)

    def shapes(self, count):
        r = self.r
        for i in range(count):
            n = int(r.integers(4, 60))
            P = [lambda: np.cumsum(r.normal(0, 2, (n, 2)), 0),
                 lambda: np.cumsum(r.integers(-2, 3, (n, 2)), 0).astype(float),            # repeated points, exact turns
                 lambda: np.c_[np.arange(n) * 1.0, np.zeros(n)],
                 lambda: np.c_[np.linspace(0, 60, n), 4 * (np.arange(n) % 2) * r.random(n)]][i % 4]()
            yield np.c_[P + r.integers(0, 2000, 2), r.normal(0, 1, n)], bool(i // 4 % 2)

    def test_despike(self):
        out = 0
        for P, closed in self.shapes(240):
            want = plain_despike(P, closed)
            np.testing.assert_array_equal(SM.despike(P, closed), want)
            out += len(P) - len(want)
        self.assertGreater(out, 500)

    def test_windows(self):
        for P, closed in self.shapes(120):
            at = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.vstack([P, P[:1]]) if closed else P, axis=0)[:, :2], axis=1))]
            s, total = at[:len(P)], at[-1] if closed else None
            if closed and not total:
                continue
            pinned = self.r.random(len(P)) < 0.1
            for width in (0.0, 3.0, 20.0):
                k, w, m = SM._windows(s, pinned, total, width)
                self.assertEqual(m.tolist(), sorted(m.tolist(), reverse=True))
                self.assertEqual({int(a): b[:c].tolist() for a, b, c in zip(k, w, m)},
                                 plain_windows(s, pinned, total, width))

    def test_a_loop_on_one_spot_is_nothing(self):
        self.assertIsNone(SM.smooth(C.Line(np.full((5, 3), 7.0), True)))


class Take(unittest.TestCase):
    def test_city_fragments_along_a_ray_line_go(self):
        ray = [line((0, 0), (100, 0))]
        city = [line((5, 2), (20, 2)), line((30, 2), (45, 2)), line((60, 2), (70, 2)), line((50, 40), (90, 40))]
        r, b, st = K.take(ray, city, PPY)
        self.assertEqual(len(r), 1)
        self.assertEqual([x.pts[:, :2].tolist() for x in b], [[[50, 40], [90, 40]]])

    def test_a_wall_the_city_wall_tracer_already_has_stays_its(self):
        ray = [line((0, 0), (100, 0))]
        city = [line((0, 1), (100, 1))]
        r, b, st = K.take(ray, city, PPY)
        self.assertEqual((r, len(b), st['ray_dropped']), ([], 1, 1))

    def test_a_natural_city_line_further_off_goes_too(self):
        ray = [line((0, 0), (100, 0))]
        city = [line((20, 8), (40, 8)), line((60, 8), (80, 8))]
        self.assertEqual(len(K.take(ray, city, PPY, [True, False])[1]), 1)

    def test_a_ray_line_gives_way_beside_a_long_built_wall(self):
        # 234's plaza curb: a ray line along the curb, a long built city line 3 px beside it on part of it
        ray = [line((0, 0), (400, 0))]
        city = [line((0, 3), (80, 3))]
        keep, out, st = K.take(ray, city, PPY, [False])
        self.assertEqual(len(out), 1)
        self.assertAlmostEqual(out[0].length(), 80, delta=1)
        self.assertEqual(len(keep), 1)
        self.assertGreater(keep[0].pts[:, 0].min(), 80)

    def test_a_ray_line_mostly_along_built_walls_goes_whole(self):
        ray = [line((0, 0), (130, 0))]                             # what the wall leaves of it: 7 yalm
        city = [line((0, 3), (100, 3))]
        keep, out, st = K.take(ray, city, PPY, [False])
        self.assertEqual((len(keep), len(out)), (0, 1))

    def test_a_long_stretch_no_city_line_has_stays(self):
        # 241's banks: half along a parapet, then on by itself
        ray = [line((0, 0), (260, 0))]
        city = [line((0, 3), (100, 3))]
        keep, out, st = K.take(ray, city, PPY, [False])
        self.assertEqual((len(keep), len(out), st['given_back']), (1, 1, 1))
        self.assertGreater(keep[0].pts[:, 0].min(), 99)

    def test_a_long_natural_city_line_further_off_stays(self):
        # a curb: the ray tracer has its outer edge, the city wall tracer its inner edge 8 px in, all along
        ray = [line((0, 0), (200, 0))]
        city = [line((0, 8), (200, 8))]
        self.assertEqual(len(K.take(ray, city, PPY, [True])[1]), 1)
        self.assertEqual(K.take(ray, city, PPY, [True])[2]['city_cut'], 0)

    def test_beside_with_no_lines(self):
        a = line((0, 0), (50, 0))
        self.assertEqual(K.beside([], [a]).tolist(), [])
        self.assertEqual(K.beside([a], []).tolist(), [False])


class NaturalSizes(unittest.TestCase):
    def test_a_short_lone_natural_line_goes_a_built_one_stays(self):
        lines = [line((0, 0), (20, 0)), line((0, 50), (20, 50))]           # 5 yalm each, alone
        kept, flags = CW.sized(lines, PPY, [True, False])
        self.assertEqual([k.pts[0, 1] for k in kept], [50])
        self.assertEqual(flags, [False])
        self.assertEqual(len(CW.sized(lines, PPY)), 2)                         # without flags: as before
        self.assertEqual(len(CW.sized(lines, PPY, scale=2.0)), 0)
        self.assertEqual([k.pts[0, 1] for k in CW.sized(lines, PPY, scale=[2.0, 1.0])], [50])


class Specks(unittest.TestCase):
    def test_a_lone_short_natural_line_goes_after_the_clean_up(self):
        lines = [line((0, 0), (24, 0)), line((0, 50), (24, 50)), line((0, 100), (24, 100)), line((24, 100), (24, 140))]
        x = np.arange(0, 25.0)
        lean = CW.Lean(np.r_[np.c_[x, 0 * x], np.c_[x, 0 * x + 100]], 60 + 10 * (np.arange(50) % 2))   # ground; nothing by the second
        kept, n = CW.specks(lines, lean, PPY)
        self.assertEqual(n, 1)
        self.assertEqual([k.pts[0, 1] for k in kept], [50, 100, 100])           # alone and natural: the first goes

    def test_lean_reads_nearby_evidence_only(self):
        lean = CW.Lean([(0, 0), (1, 0), (100, 0)], [60, 70, 90])
        self.assertEqual(lean.lines([line((0, 1), (3, 1)), line((97, 1), (100, 1)), line((50, 50), (53, 50))]),
                         [True, False, False])
        self.assertEqual(lean.add([line((50, 50), (53, 50))]).lines([line((50, 51), (53, 51))]), [True])

    def test_a_battered_wall_of_one_slope_is_built(self):
        x = np.arange(0, 25.0)
        self.assertEqual(CW.Lean(np.c_[x, 0 * x], np.full(25, 76.0)).lines([line((0, 1), (24, 1))]), [False])
        self.assertEqual(CW.Lean(np.c_[x, 0 * x], 70 + 8 * (x % 2)).lines([line((0, 1), (24, 1))]), [True])


class Quality(unittest.TestCase):
    def test_counts(self):
        lines = [np.array([[0, 0], [100, 0]]), np.array([[0, 1], [50, 1]]),       # a duplicate stroke
                 np.array([[20, -20], [20, 20]]),                                  # crosses both
                 np.array([[200, 0], [205, 0]])]                                   # a speck
        q = M.quality(lines)
        self.assertEqual(q['lines'], 4)
        self.assertEqual(q['short'], 1)
        self.assertEqual(q['specks'], 1)                                        # the speck; the cross is long
        self.assertEqual(q['crossings'], 2)
        self.assertGreaterEqual(q['dup_px'], 100)                               # both strokes, 50 px each
        self.assertEqual(q['dup_lines'], 2)                                     # the copy, and half the original
        self.assertEqual(q['free_ends'], 5)                                     # ends within 1 px of a line touch it
        self.assertLess(q['union_px'], q['length_px'] + 1e-6)

    def test_a_closed_loop_and_a_corner(self):
        q = M.quality([np.array([[0, 0], [10, 0], [10, 10], [0, 10]]), np.array([[50, 0], [60, 0], [60, 10]])],
                      closed=[True, False])
        self.assertEqual((q['strokes'], q['free_ends'], q['crossings'], q['dup_px']), (2, 2, 0, 0))


class Joins(unittest.TestCase):
    """close and clutter: a floor 100 to 400 px square (4 px a yalm), natural lines along its north edge (y 100)."""

    @classmethod
    def setUpClass(cls):
        cls.walk = np.full((2048, 2048), np.nan, np.float32)
        cls.walk[100:400, 100:400] = 0.0

    def close(self, walk, *lines):
        return K.close(list(lines), list(lines), walk, 4.0)

    def test_two_ends_along_the_floors_edge_join(self):
        out, n = self.close(self.walk, line((110, 98), (200, 98)), line((230, 99), (380, 99)))
        self.assertEqual((n, len(out)), (1, 1))

    def test_a_way_through_stays_open(self):
        walk = self.walk.copy()
        walk[60:100, 205:225] = 0.0                          # a passage 5 yalm wide north out of the floor
        out, n = self.close(walk, line((110, 98), (204, 98)), line((226, 98), (380, 98)))
        self.assertEqual((n, len(out)), (0, 2))

    def test_a_corner_stays_sharp(self):
        out, n = self.close(self.walk, line((200, 98), (120, 98)), line((98, 200), (98, 120)))
        self.assertEqual((n, len(out)), (1, 1))
        self.assertIn((98, 98), {tuple(p) for p in out[0].pts[:, :2]})

    def test_ends_heading_elsewhere_do_not_join(self):
        out, n = self.close(self.walk, line((200, 40), (200, 98)), line((230, 98), (230, 40)))
        self.assertEqual(n, 0)

    def test_clutter_goes_on_natural_layers_only(self):
        shore, crate = line((110, 98), (380, 98)), line((200, 250), (240, 250))
        edge = line((398, 200), (398, 240))                  # as short, but the floor's own edge
        far = line((900, 900), (940, 900))                   # no floor near it
        self.assertEqual(K.clutter([crate, edge, far], [shore], self.walk, 4.0), [True, False, True])
        town = line((600, 100), (600, 1000))
        self.assertEqual(K.clutter([crate, far, town], [shore], self.walk, 4.0), [False] * 3)

    def test_a_houses_walls_are_no_clutter_after_the_clean_up_thins_them(self):
        # 239's manors, 2026-12-21: floor inside and out, two faces a wall; one short face is left after the clean-up
        shore, ln = line((110, 98), (380, 98)), line((200, 250), (240, 250))
        faces = [line((200, 250), (240, 250)), line((240, 250), (240, 280)), line((240, 280), (200, 280))]
        self.assertEqual(K.clutter([ln], [shore], self.walk, 4.0), [True])
        self.assertEqual(K.clutter([ln], [shore], self.walk, 4.0, keep=K.houses(faces, [False] * 3, 4.0)), [False])
        self.assertEqual(K.houses([ln], [False], 4.0), [])                      # alone from the start: a crate
        self.assertEqual(K.houses(faces, [True] * 3, 4.0), [])                  # leaning, uneven faces: a rock

    def test_on_a_built_layer_a_long_city_line_wins_over_a_ray_line(self):
        # 246's harbour parapet: its foot slopes, so its long city line counts as natural
        parapet, ray = line((0, 0), (200, 0)), line((120, 3), (190, 3))
        self.assertEqual(len(K.take([ray, line((0, 90), (90, 90))], [parapet], 4.0, [True])[0]), 1)
        wavy = line((60, 3), (120, 3), (135, 20), (150, 20))
        self.assertEqual(len(K.take([wavy], [parapet], 4.0, [True])[0]), 1)
        got, city, _ = K.take([wavy], [parapet], 4.0, [True], town=True)
        self.assertEqual((got, city), ([], [parapet]))


class Once(unittest.TestCase):
    """A wall two layers have is in walls.svg once, and each layer has it still."""

    def once(self, *groups, walks=None):
        out, n = K.once([(f'L{k}', g) for k, g in enumerate(groups)], walks or [None] * len(groups), PPY)
        return [[(ln.pts[:, :2].tolist(), ln.also) for ln in lines] for _, lines in out], n

    def test_a_copy_goes_and_its_layer_is_named(self):
        got, n = self.once([line((0, 0), (100, 0))], [line((0, 1), (100, 1)), line((0, 50), (100, 50))])
        self.assertEqual((n, got), (1, [[([[0, 0], [100, 0]], ('L1',))], [([[0, 50], [100, 50]], ())]]))

    def test_another_height_a_part_or_the_same_layer_is_no_copy(self):
        self.assertEqual(self.once([line((0, 0), (100, 0))], [line((0, 0), (100, 0), h=5.0)])[1], 0)
        self.assertEqual(self.once([line((0, 0), (100, 0))], [line((50, 0), (200, 0))])[1], 0)
        self.assertEqual(self.once([line((0, 0), (100, 0)), line((0, 1), (100, 1))], [])[1], 0)

    def test_it_stays_with_the_layer_whose_floor_it_bounds(self):
        floor, none = np.full((2048, 2048), np.nan, np.float32), np.full((2048, 2048), np.nan, np.float32)
        floor[2:20, 0:120] = 0.0
        got, n = self.once([line((0, 0), (100, 0))], [line((0, 1), (100, 1))], walks=[none, floor])
        self.assertEqual((n, got[0], got[1][0][1]), (1, [], ('L0',)))

    def test_every_layer_keeps_every_wall(self):
        a = [line((0, 0), (60, 0)), line((60, 0), (160, 0))]
        got, n = self.once(a, [line((0, 1), (160, 1))], [line((10, 0), (50, 0))])
        self.assertEqual(n, 3)
        self.assertEqual(got[1], [([[0, 1], [160, 1]], ('L0', 'L2'))])


if __name__ == '__main__':
    unittest.main()
