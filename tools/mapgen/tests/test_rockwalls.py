"""The rock (natural) wall tracer, how it meets the brick tracer, and the line-quality counts (geolines.measure)."""
import unittest
from types import SimpleNamespace

import numpy as np
import shapely

from tools.mapgen.geolines import brick_wall_tracer as B
from tools.mapgen.geolines import clean as C
from tools.mapgen.geolines import detect as D
from tools.mapgen.geolines import measure as M
from tools.mapgen.geolines import rock_wall_tracer as R
from tools.mapgen.geolines import walls as W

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


def surfaces(tri):
    floor, _ = D.classify(tri)
    return D.Surfaces(tri, np.ones(len(tri), bool)), D.Surfaces(tri, floor)


def line(*pts, h=0.0, closed=False):
    return C.Line([(x, y, h) for x, y in pts], closed)


def to_world(px):
    r = FRAME['record']
    return np.stack([px[:, 0] / 4 + r['off_x'], -(px[:, 1] / 4 + r['off_y'])], 1)


class NaturalBank(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tri = grid(bank)
        cls.lay = layer(cls.tri)
        cls.rock, cls.st = R.lines(cls.lay, FRAME, *surfaces(cls.tri))

    def test_a_curving_bank_is_one_line_along_its_top(self):
        self.assertEqual(len(self.rock), 1, self.st)
        ln = self.rock[0]
        w = to_world(ln.pts[:, :2])
        # it follows the bank's top edge, within a triangle's width, from one side of the mesh to the other
        self.assertLess(np.abs(w[:, 0] - bank_x(w[:, 1])).max(), 1.5)
        self.assertLess(w[:, 1].min(), 3)
        self.assertGreater(w[:, 1].max(), 37)
        self.assertTrue(np.all(np.abs(ln.pts[:, 2] - 5.0) < 1.0))          # the top's height, not the foot's

    def test_no_zig_zags(self):
        P = self.rock[0].pts[:, :2]
        d = np.diff(P, axis=0)
        turn = np.degrees(np.abs(np.arctan2(d[1:, 0] * d[:-1, 1] - d[1:, 1] * d[:-1, 0],
                                            np.einsum('ij,ij->i', d[1:], d[:-1]))))
        self.assertLess(turn.max(), 30)                  # a gentle curve: no point turns back on itself

    def test_the_whole_trace_keeps_the_bank_as_one_line(self):
        lines, st = W.layer_lines(self.lay, FRAME)
        g = [shapely.LineString(ln.pts[:, :2]) for ln in lines]
        top = shapely.LineString(np.c_[(bank_x(np.linspace(1, 39, 80)) + 10) * 4,
                                       (500 - np.linspace(1, 39, 80)) * 4])
        band = top.buffer(6)
        along = [x.intersection(band).length for x in g]
        self.assertGreater(max(along), 0.9 * top.length, st)                # one line runs the bank's length
        self.assertLess(sum(along) - max(along), 0.1 * top.length)          # and no other runs along it

    def test_a_low_step_is_no_wall(self):
        tri = grid(lambda x, y: bank(x, y, top=1.0))
        self.assertEqual(R.lines(layer(tri), FRAME, *surfaces(tri))[0], [])


class BuiltWalls(unittest.TestCase):
    def test_a_plumb_block_makes_no_rock_line(self):
        def block(x, y):
            return np.where((np.abs(x - 20) <= 6) & (np.abs(y - 20) <= 6), 4.0, 0.0)
        tri = grid(block, step=1.0)
        # a heightfield cannot stand upright: move the block's rim posts in plan onto its outline, so its sides are
        # plumb faces welded to the ground and to the top
        P = tri.reshape(-1, 3)
        inside = (np.abs(P[:, 0] - 20) <= 6) & (np.abs(P[:, 1] - 20) <= 6)
        out = (np.abs(P[:, 0] - 20) <= 7) & (np.abs(P[:, 1] - 20) <= 7) & ~inside
        P[out, 0] = 20 + np.clip(P[out, 0] - 20, -6, 6)
        P[out, 1] = 20 + np.clip(P[out, 1] - 20, -6, 6)
        tri = P.reshape(-1, 3, 3)
        self.assertEqual(R.lines(layer(tri), FRAME, *surfaces(tri))[0], [])


    def test_a_battered_wall_of_one_slope_makes_no_rock_line(self):
        def batter(x, y):
            return 6.0 - np.clip((x - 20) * np.tan(np.radians(75)), 0, 6.0)   # one slope all along, a straight foot
        tri = grid(batter, step=0.5)
        self.assertEqual(R.lines(layer(tri), FRAME, *surfaces(tri))[0], [])


class Runs(unittest.TestCase):
    def test_every_run_along_a_chain_is_kept(self):
        # one rim chain: varied leaning wall, a long stretch of no wall, varied leaning wall again
        n = 31
        nodes = np.c_[np.arange(n) * 4.0, np.zeros(n), np.zeros(n)]
        ends = np.c_[np.arange(n - 1), np.arange(1, n)]
        wall = np.ones(n - 1, bool)
        wall[10:20] = False
        lean = np.where(wall, 60 + 20 * (np.arange(n - 1) % 2), np.nan)
        out = R.runs(ends, nodes, wall, lean, fill=3, fill_sheer=8, least=20)
        self.assertEqual([(p[0], p[-1]) for p in sorted(out)], [(0, 10), (20, 30)])


class Smooth(unittest.TestCase):
    def test_a_sawtooth_wall_comes_out_straight(self):
        x = np.arange(0, 41, 2.0)
        ln = C.Line(np.c_[x, 100 + 0.6 * (np.arange(len(x)) % 2), np.zeros(len(x))])
        s = R.smooth(ln)
        self.assertEqual(len(s.pts), 2)
        self.assertLess(np.abs(s.pts[:, 1] - 100.3).max(), 0.35)

    def test_a_corner_stays_sharp_and_put(self):
        ln = line(*[(x, 0) for x in range(0, 21, 2)], *[(20, y) for y in range(2, 21, 2)])
        s = R.smooth(ln)
        self.assertEqual(s.pts[:, :2].tolist(), [[0, 0], [20, 0], [20, 20]])

    def test_a_curve_keeps_its_shape(self):
        t = np.linspace(0, np.pi, 60)
        ln = C.Line(np.c_[100 + 40 * np.cos(t), 100 + 40 * np.sin(t), np.zeros(60)])
        s = R.smooth(ln)
        r = np.hypot(s.pts[:, 0] - 100, s.pts[:, 1] - 100)
        self.assertLess(np.abs(r - 40).max(), 1.0)
        self.assertGreater(len(s.pts), 6)


class Link(unittest.TestCase):
    def test_pieces_going_on_into_each_other_join(self):
        out, n = R.link([line((0, 0), (20, 0)), line((26, 1), (50, 1))], 12)
        self.assertEqual((len(out), n), (1, 1))
        self.assertEqual(out[0].pts[:, 0].tolist(), [0, 20, 26, 50])

    def test_pieces_at_an_angle_or_far_stay(self):
        self.assertEqual(R.link([line((0, 0), (20, 0)), line((24, 2), (24, 30))], 12)[1], 0)
        self.assertEqual(R.link([line((0, 0), (20, 0)), line((40, 0), (60, 0))], 12)[1], 0)


class Take(unittest.TestCase):
    def test_brick_fragments_along_a_rock_line_go(self):
        rock = [line((0, 0), (100, 0))]
        brick = [line((5, 2), (20, 2)), line((30, 2), (45, 2)), line((60, 2), (70, 2)), line((50, 40), (90, 40))]
        r, b, st = R.take(rock, brick, PPY)
        self.assertEqual(len(r), 1)
        self.assertEqual([x.pts[:, :2].tolist() for x in b], [[[50, 40], [90, 40]]])

    def test_a_wall_the_brick_tracer_already_has_stays_brick(self):
        rock = [line((0, 0), (100, 0))]
        brick = [line((0, 1), (100, 1))]
        r, b, st = R.take(rock, brick, PPY)
        self.assertEqual((r, len(b), st['rock_dropped']), ([], 1, 1))

    def test_a_natural_brick_line_further_off_goes_too(self):
        rock = [line((0, 0), (100, 0))]
        brick = [line((20, 8), (40, 8)), line((60, 8), (80, 8))]
        self.assertEqual(len(R.take(rock, brick, PPY, [True, False])[1]), 1)

    def test_a_rock_line_gives_way_beside_a_long_built_wall(self):
        # 234's plaza curb: a rock line along the curb, a long built brick line 3 px beside it on part of it
        rock = [line((0, 0), (400, 0))]
        brick = [line((0, 3), (80, 3))]
        keep, out, st = R.take(rock, brick, PPY, [False])
        self.assertEqual(len(out), 1)
        self.assertAlmostEqual(out[0].length(), 80, delta=1)
        self.assertEqual(len(keep), 1)
        self.assertGreater(keep[0].pts[:, 0].min(), 80)

    def test_a_rock_line_mostly_along_built_walls_goes_whole(self):
        rock = [line((0, 0), (200, 0))]
        brick = [line((0, 3), (100, 3))]
        keep, out, st = R.take(rock, brick, PPY, [False])
        self.assertEqual((len(keep), len(out)), (0, 1))

    def test_a_long_natural_brick_line_further_off_stays(self):
        # a curb: the rock tracer has its outer edge, the brick tracer its inner edge 8 px in, all along
        rock = [line((0, 0), (200, 0))]
        brick = [line((0, 8), (200, 8))]
        self.assertEqual(len(R.take(rock, brick, PPY, [True])[1]), 1)
        self.assertEqual(R.take(rock, brick, PPY, [True])[2]['brick_cut'], 0)


class NaturalSizes(unittest.TestCase):
    def test_a_short_lone_natural_line_goes_a_built_one_stays(self):
        lines = [line((0, 0), (20, 0)), line((0, 50), (20, 50))]           # 5 yalm each, alone
        kept, flags = B.sized(lines, PPY, [True, False])
        self.assertEqual([k.pts[0, 1] for k in kept], [50])
        self.assertEqual(flags, [False])
        self.assertEqual(len(B.sized(lines, PPY)), 2)                         # without flags: as before


class Specks(unittest.TestCase):
    def test_a_lone_short_natural_line_goes_after_the_clean_up(self):
        lines = [line((0, 0), (24, 0)), line((0, 50), (24, 50)), line((0, 100), (24, 100)), line((24, 100), (24, 140))]
        x = np.arange(0, 25.0)
        lean = B.Lean(np.r_[np.c_[x, 0 * x], np.c_[x, 0 * x + 100]], 60 + 10 * (np.arange(50) % 2))   # ground; nothing by the second
        kept, n = B.specks(lines, lean, PPY)
        self.assertEqual(n, 1)
        self.assertEqual([k.pts[0, 1] for k in kept], [50, 100, 100])           # alone and natural: the first goes

    def test_lean_reads_nearby_evidence_only(self):
        lean = B.Lean([(0, 0), (1, 0), (100, 0)], [60, 70, 90])
        self.assertEqual(lean.lines([line((0, 1), (3, 1)), line((97, 1), (100, 1)), line((50, 50), (53, 50))]),
                         [True, False, False])
        self.assertEqual(lean.add([line((50, 50), (53, 50))]).lines([line((50, 51), (53, 51))]), [True])

    def test_a_battered_wall_of_one_slope_is_built(self):
        x = np.arange(0, 25.0)
        self.assertEqual(B.Lean(np.c_[x, 0 * x], np.full(25, 76.0)).lines([line((0, 1), (24, 1))]), [False])
        self.assertEqual(B.Lean(np.c_[x, 0 * x], 70 + 8 * (x % 2)).lines([line((0, 1), (24, 1))]), [True])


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


if __name__ == '__main__':
    unittest.main()
