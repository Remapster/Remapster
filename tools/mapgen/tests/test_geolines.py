"""geolines' clean-up rules (SPEC 30): no crossings on one level, nothing side by side, joined ends share one point,
squaring moves a corner at most 1 px, tidy leaves whole pixels without sub-pixel jogs or tiny steps; walls.svg as
written, its ids from each line's content; layers traced in parallel as serially. Made-up lines only, in px with heights
in yalm."""
import hashlib
import multiprocessing
import os
import random
import re
import tempfile
import tracemalloc
import unittest
import xml.etree.ElementTree as ET
from types import SimpleNamespace
from unittest import mock

import numpy as np
import shapely

from tools.mapgen.geolines import clean as C
from tools.mapgen.geolines import detect as D
from tools.mapgen.geolines import walls as W
from tools.mapgen.geolines.settings import Tracing

SVG = '{http://www.w3.org/2000/svg}'


def line(*pts, h=0.0, closed=False):
    return C.Line([(x, y, h) for x, y in pts], closed)


def no_floor(q, h):
    return np.zeros(len(q), bool)


def angle(P, k):
    return C._angle(P[k - 1], P[k], P[(k + 1) % len(P)])


class Crossings(unittest.TestCase):
    def test_a_crossing_on_one_level_loses_a_piece(self):
        out, dropped = C.uncross([line((0, 50), (100, 50)), line((50, 0), (50, 120))])
        self.assertEqual(dropped, 1)
        self.assertEqual(C.crossings(out), [])
        # the cheaper side goes: half of the shorter line, up to the crossing, so its end now touches the other
        self.assertEqual(sorted(round(ln.length()) for ln in out), [50, 120])

    def test_lines_on_two_levels_may_cross(self):
        lines = [line((0, 50), (100, 50)), line((50, 0), (50, 100), h=C.LEVEL_DH + 1)]
        self.assertEqual(C.crossings(lines), [])
        out, dropped = C.uncross(lines)
        self.assertEqual((dropped, len(out)), (0, 2))

    def test_an_end_on_a_line_is_a_touch(self):
        self.assertEqual(C.crossings([line((0, 50), (100, 50)), line((50, 50), (50, 100))]), [])


class SideBySide(unittest.TestCase):
    def test_the_shorter_of_two_goes(self):
        long_, short = line((0, 0), (100, 0)), line((10, 3), (90, 3))
        out, cut = C.duplicates([long_, short], no_floor, 3.0, 10.0)
        self.assertEqual(cut, 1)
        self.assertEqual(len(out), 1)
        np.testing.assert_array_equal(out[0].pts, long_.pts)       # nothing shifted
        self.assertEqual(C.duplicates(out, no_floor, 3.0, 10.0)[1], 0)

    def test_the_face_to_the_street_wins(self):
        """Two faces of one wall (no floor between): the shorter stays when it faces floor and the longer does not."""
        def street_south(q, h):                                    # floor south of the wall's face at y 3
            return q[:, 1] > 3.5
        long_, short = line((0, 0), (100, 0)), line((10, 3), (90, 3))
        out, _ = C.duplicates([long_, short], street_south, 3.0, 10.0)
        np.testing.assert_array_equal(max(out, key=C.Line.length).pts, short.pts)
        self.assertEqual(C.duplicates(out, no_floor, 3.0, 10.0)[1], 0)
        # what is left of the longer line keeps a gap of at least GAP px from the shorter one's ends
        for ln in out:
            if ln is not short:
                self.assertTrue(ln.pts[:, 0].max() <= 10 - C.GAP / 2 + 1e-9 or ln.pts[:, 0].min() >= 90 + C.GAP / 2 - 1e-9)

    def test_of_lines_that_each_give_way_to_the_next_one_stays(self):
        # 238's bridge: several rims side by side, and no line of them left
        long_, mid, short = line((0, 0), (100, 0)), line((0, 3), (95, 3)), line((0, -3), (90, -3))
        cut = lambda ln: (ln, 0.0, ln.length())
        got = C._orphans([], [cut(short), cut(long_), cut(mid)], C.BESIDE)
        self.assertEqual([ln.pts[:, :2].tolist() for ln in got], [[[0, 0], [100, 0]]])
        self.assertEqual(C._orphans([long_], [cut(short), cut(mid)], C.BESIDE), [])
        half = C._orphans([line((0, 3), (50, 3))], [cut(long_)], C.BESIDE)
        self.assertEqual(len(half), 1)
        self.assertGreater(half[0].pts[:, 0].min(), 50)

    def test_lines_further_apart_stay(self):
        lines = [line((0, 0), (100, 0)), line((0, C.BESIDE + 1), (100, C.BESIDE + 1))]
        self.assertEqual(C.duplicates(lines, no_floor, 3.0, 10.0)[1], 0)

    def test_memory_does_not_grow_with_lines_times_pairs(self):
        # each line's part of the side-by-side pairs once held the pairs of all lines: 231 took 14.5 GB
        lines = [line((0, 20 * k + y), (200, 20 * k + y)) for k in range(150) for y in (0, 3)]
        tracemalloc.start()
        try:
            out, n = C.duplicates(lines, no_floor, 3, 10)
            peak = tracemalloc.get_traced_memory()[1]
        finally:
            tracemalloc.stop()
        self.assertEqual((len(out), n), (150, 150))
        self.assertLess(peak, 50e6)


class Joins(unittest.TestCase):
    def test_close_ends_become_one_shared_point(self):
        out, made = C.joins([line((0, 0), (50, 0)), line((50.8, 0.6), (50.8, 50))])
        self.assertEqual((made, len(out)), (1, 1))
        P = out[0].pts
        self.assertEqual(len(P), 3)
        np.testing.assert_allclose(P[1], (50.4, 0.3, 0.0))       # the average of the two ends, in both lines
        self.assertEqual(C.check(out, [])['loose_ends'], 0)

    def test_ends_apart_or_on_two_levels_stay(self):
        for b in (line((50 + C.JOIN + 0.5, 0), (50 + C.JOIN + 0.5, 50)), line((51, 0), (51, 50), h=C.LEVEL_DH + 1)):
            with self.subTest(b=b.pts[0]):
                out, made = C.joins([line((0, 0), (50, 0)), b])
                self.assertEqual((made, len(out)), (0, 2))

    def test_a_line_closing_on_itself_becomes_a_loop(self):
        out, made = C.joins([line((0, 0), (40, 0), (40, 40), (0, 40), (0, 1))])
        self.assertEqual((made, len(out)), (1, 1))
        self.assertTrue(out[0].closed)

    def test_check_counts_ends_left_apart(self):
        self.assertEqual(C.check([line((0, 0), (50, 0)), line((51, 0), (51, 50))], [])['loose_ends'], 1)


class Squaring(unittest.TestCase):
    def test_a_near_corner_is_squared_by_its_point_alone(self):
        before = line((0, 100), (0, 0), (100, 1))
        out, squared, refused = C.square([before])
        P = out[0].pts
        self.assertEqual((len(squared), refused), (1, 0))
        self.assertAlmostEqual(angle(P, 1), 90.0, places=8)
        moved = np.linalg.norm(P[:, :2] - before.pts[:, :2], axis=1)
        self.assertLessEqual(moved.max(), C.SQUARE_MOVE)
        self.assertEqual((moved[0], moved[2]), (0, 0))             # the line's ends stay
        self.assertGreater(moved[1], 0)

    def test_a_corner_that_would_move_over_1_px_stays(self):
        before = line((0, 100), (0, 0), (100, 10))                 # 84 degrees: 7 px off the right angle's circle
        out, squared, refused = C.square([before])
        self.assertEqual((squared, refused), ([], 1))
        np.testing.assert_array_equal(out[0].pts, before.pts)

    def test_corners_off_90_by_more_than_the_window_are_left(self):
        before = line((0, 100), (0, 0), (100, 50))
        out, squared, refused = C.square([before])
        self.assertEqual((squared, refused), ([], 0))
        np.testing.assert_array_equal(out[0].pts, before.pts)

    def test_corners_side_by_side_are_solved_together(self):
        before = line((0, 50), (0, 0), (60, 0.5), (60.4, 50))      # a U: both corners move, each by its point
        out, squared, _ = C.square([before])
        P = out[0].pts
        self.assertEqual(len(squared), 2)
        for k in (1, 2):
            self.assertAlmostEqual(angle(P, k), 90.0, places=8)
        self.assertLessEqual(np.linalg.norm(P[:, :2] - before.pts[:, :2], axis=1).max(), C.SQUARE_MOVE)
        self.assertLess(C.check(out, squared)['square_err_deg'], 1e-8)


def tidy1(ln):
    out, counts = C.tidy([ln])
    return out, counts


class Tidy(unittest.TestCase):
    def assertWhole(self, lines):
        for ln in lines:
            np.testing.assert_array_equal(ln.pts[:, :2], np.round(ln.pts[:, :2]))

    def test_a_jog_under_a_pixel_goes(self):
        """A straight wall with a 0.7 px step in it is one straight segment."""
        before = line((0, 10.2), (40, 10.2), (40.1, 10.9), (80, 10.9))
        out, counts = tidy1(before)
        self.assertEqual(len(out), 1)
        self.assertWhole(out)
        self.assertEqual(len(out[0].pts), 2)
        self.assertLessEqual(counts['move_px'], C.TIDY_MOVE)

    def test_a_nick_under_a_pixel_goes(self):
        """The 246 dock-walkway case: a wall that steps 0.7 px out for 2.6 px and back, and a 0.5 px stub at its end."""
        before = line((782.4, 986.116), (782.3993, 985.6011), (774.4, 985.6125), (763.5296, 998.4049),
                      (763.4584, 1009.9146), (764.1646, 1009.919), (764.1487, 1012.4843), (763.456, 1012.48))
        out, counts = tidy1(before)
        self.assertWhole(out)
        P = out[0].pts[:, :2]
        # the stub, the nick and the step go; the level run stays level and the upright one upright
        self.assertEqual(P.tolist(), [[782, 986], [774, 986], [764, 998], [764, 1012]])
        self.assertLessEqual(counts['move_px'], C.TIDY_MOVE)

    def test_an_upright_wall_on_a_half_pixel_stays_upright(self):
        out, _ = tidy1(line((100.52, 0.3), (100.47, 60.2)))
        self.assertWhole(out)
        self.assertEqual(out[0].pts[0, 0], out[0].pts[1, 0])

    def test_a_sharp_corner_stays_sharp(self):
        """A right angle stays where it is; one clipped by a 0.6 px chamfer becomes the corner again."""
        out, _ = tidy1(line((0, 50), (0, 0), (50, 0)))
        self.assertEqual(out[0].pts[:, :2].tolist(), [[0, 50], [0, 0], [50, 0]])
        out, counts = tidy1(line((10.2, 60.1), (10.2, 10.6), (10.6, 10.2), (60.3, 10.2)))
        self.assertEqual(counts['corners'], 1)
        self.assertEqual(out[0].pts[:, :2].tolist(), [[10, 60], [10, 10], [60, 10]])

    def test_a_corner_deeper_than_the_tolerance_is_kept(self):
        """A 3 px step is a real step, not a jog."""
        out, _ = tidy1(line((0, 0), (40, 0), (40, 3), (80, 3)))
        self.assertEqual(out[0].pts[:, :2].tolist(), [[0, 0], [40, 0], [40, 3], [80, 3]])

    def test_a_curve_stays_curved(self):
        """A quarter circle of radius 60 traced every 2 degrees keeps a chain of chords, none further than the
        tolerance from the arc, and does not become one straight line."""
        a = np.radians(np.arange(0, 91, 2))
        before = line(*zip(200 + 60 * np.cos(a), 200 + 60 * np.sin(a)))
        out, counts = tidy1(before)
        self.assertWhole(out)
        self.assertGreaterEqual(len(out[0].pts), 6)
        r = np.hypot(*(out[0].pts[:, :2] - 200).T)
        self.assertLess(np.abs(r - 60).max(), 1.0)
        self.assertLessEqual(counts['move_px'], C.TIDY_MOVE)

    def test_points_are_rounded_and_repeats_dropped(self):
        out, _ = tidy1(line((0.4, 0.4), (0.6, 30.2), (0.9, 30.4), (20.2, 29.7)))
        self.assertWhole(out)
        P = out[0].pts[:, :2]
        self.assertFalse(np.any(np.all(P[1:] == P[:-1], axis=1)))

    def test_shared_points_stay_one_point(self):
        """Two lines meeting at one point still meet after rounding, and a T keeps touching."""
        a = line((0.3, 0.4), (50.6, 0.4))
        b = line((50.6, 0.4), (50.6, 40.7))
        c = line((25.3, 0.4), (25.3, 30.2))                  # its end on a's inside
        out, counts = C.tidy([a, b, c])
        self.assertEqual(counts['tees'], 1)
        self.assertWhole(out)
        np.testing.assert_array_equal(out[0].pts[-1], out[1].pts[0])
        self.assertEqual(shapely.LineString(out[0].pts[:, :2]).distance(shapely.Point(out[2].pts[0, :2])), 0)
        self.assertEqual(C.crossings(out), [])

    def test_lines_that_collapse_go(self):
        out, counts = C.tidy([line((10.2, 10.2), (10.4, 10.6)),                        # under a pixel
                              line((0, 0), (0.3, 0.2), (0.1, 0.4), closed=True),         # no area once rounded
                              line((0, 0), (30, 0), (30, 30), closed=True)])
        self.assertEqual((len(out), counts['collapsed']), (1, 2))
        self.assertTrue(out[0].closed)

    def test_heights_and_svg_stay(self):
        before = line((0.2, 0.2), (40.4, 0.3), h=3.25)
        out, _ = tidy1(before)
        self.assertEqual(out[0].height(), 3.25)
        root = ET.fromstring(W.svg([('ground', out)]))
        p = root.find(f'{SVG}g').find(f'{SVG}path')
        self.assertEqual((p.get('d'), p.get('data-h'), p.get('data-trace')), ('M0,0 L40,0', '3.25', 'ground'))
        self.assertRegex(p.get('id'), r'^wall-t[0-9a-f]{5}$')


class TinyJogs(unittest.TestCase):
    """Akaden, 2026-12-19: drop tiny jogs. Steps of 1 to 2 px along straight walls (246's port walls) and stepped
    corners."""

    def test_a_step_between_parallel_runs_goes(self):
        """A 2 px step: the shorter run goes onto the longer run's line."""
        out, counts = tidy1(line((0, 10), (60, 10), (60, 12), (90, 12)))
        self.assertEqual(out[0].pts[:, :2].tolist(), [[0, 10], [90, 10]])
        self.assertGreaterEqual(counts['jogs'], 1)
        self.assertLessEqual(counts['move_px'], C.TIDY_MOVE)

    def test_a_wall_wiggling_both_ways_ends_straight_and_near(self):
        """The 246 case: an upright wall stepping 2 px out and back four times is one straight line, no further
        than STEP from any point it had."""
        before = line((1278, 1368), (1283, 1368), (1283, 1382), (1285, 1382), (1285, 1402), (1283, 1402),
                      (1283, 1434), (1285, 1434), (1285, 1453), (1283, 1453), (1283, 1467), (1277, 1467))
        out, counts = tidy1(before)
        P = out[0].pts[:, :2]
        self.assertEqual(len(P), 4)
        self.assertEqual(P[1, 0], P[2, 0])
        self.assertLessEqual(shapely.hausdorff_distance(shapely.LineString(before.pts[:, :2]),
                                                        shapely.LineString(P)), C.STEP)

    def test_a_stepped_corner_becomes_a_chamfer(self):
        before = line((813, 998), (813, 1013), (836, 1013), (836, 1011), (838, 1011), (838, 1009), (839, 1009),
                      (839, 990))
        out, counts = tidy1(before)
        self.assertEqual(out[0].pts[:, :2].tolist(), [[813, 998], [813, 1013], [836, 1013], [839, 1009], [839, 990]])
        self.assertGreaterEqual(counts['jogs'], 1)

    def test_a_real_step_and_a_shared_point_stay(self):
        """A 3 px step is a wall's step; a step whose corner another line ends on is where they meet."""
        out, _ = tidy1(line((0, 0), (40, 0), (40, 3), (80, 3)))
        self.assertEqual(len(out[0].pts), 4)
        a = line((0, 10), (60, 10), (60, 12), (90, 12))
        b = line((60, 12), (60, 40))
        out, _ = C.tidy([a, b])
        self.assertEqual(out[0].pts[:, :2].tolist(), [[0, 10], [60, 10], [60, 12], [90, 12]])

    def test_jogs_stay_within_step_of_the_line_before_its_staircases(self):
        """Review of PR #49: bounded only against the line after its staircases, a line drifted 3.5 px (fuzzed)."""
        pts = [(0.0, 0.0), (9.49917496266541, 0.0), (9.49917496266541, -1.5), (9.726539688808128, 0.0),
               (9.726539688808128, 2.0), (22.01075973904271, 2.0), (23.92549501366356, 0.5),
               (23.92549501366356, 2.0), (29.713731968213978, 2.0)]
        P = np.array([(x, y, 0.0) for x, y in pts])
        Q, _ = C._jogs(P, False, np.zeros(len(P), bool), {'jogs': 0})
        self.assertLessEqual(shapely.hausdorff_distance(shapely.LineString(pts), shapely.LineString(Q[:, :2])),
                             C.STEP + 1e-9)

    def test_jogs_never_make_a_line_cross_itself(self):
        """Review of PR #49: this hook's jog, straightened, ran through the line's own start (fuzzed)."""
        pts = [(0, 0), (0.4, 0.3), (2.4, 0.3), (3.5, 1.4), (3.8, -1), (-2.2, -1)]
        for P in (pts, pts[::-1]):
            P = np.array([(x, y, 0.0) for x, y in P])
            self.assertTrue(shapely.LineString(P[:, :2]).is_simple)
            Q, _ = C._jogs(P, False, np.zeros(len(P), bool), {'jogs': 0})
            self.assertTrue(shapely.LineString(Q[:, :2]).is_simple)
        rng = random.Random(1)
        for _ in range(3000):
            closed, P = rng.random() < 0.3, [(0.0, 0.0)]
            for _ in range(rng.randint(4, 10)):
                s, a = rng.choice([0.5, 1, 1.5, 2, 2.4, 6, 12]), np.radians(rng.choice([0, 90, 180, 270, 45, 200]))
                P.append((P[-1][0] + s * np.cos(a), P[-1][1] + s * np.sin(a)))
            P = np.array([(x, y, 0.0) for x, y in P])
            if not shapely.LineString(C.Line(P, closed).ring()[:, :2]).is_simple:
                continue
            Q, _ = C._jogs(P, closed, np.zeros(len(P), bool), {'jogs': 0})
            self.assertTrue(shapely.LineString(C.Line(Q, closed).ring()[:, :2]).is_simple, P.tolist())

    def test_a_closed_line_loses_its_step(self):
        out, _ = tidy1(line((0, 0), (40, 0), (40, 30), (20, 30), (20, 32), (0, 32), closed=True))
        self.assertEqual(len(out[0].pts), 4)
        self.assertTrue(out[0].closed)


def ids_of(text):
    return [p.get('id') for p in ET.fromstring(text).iter(f'{SVG}path')]


def by_d(text):
    return {p.get('d'): p.get('id') for p in ET.fromstring(text).iter(f'{SVG}path')}


LAYERS = [('L0', [line((0, 0), (10, 0), h=2.0), line((0, 0), (5, 0), (5, 5), closed=True),
                  line((100, 100), (200, 100), (200, 180)), line((300, 50), (300, 400))]),
          ('L1', [line((1, 1), (2, 2), h=8.5), line((100, 100), (200, 100), (200, 180))])]


class TracedIds(unittest.TestCase):
    """Plan D.1: ids from each line's content, so a retrace keeps the ids of the lines it does not change."""

    def test_the_same_trace_gives_the_same_ids(self):
        a, b = W.svg(LAYERS), W.svg([(n, list(ls)) for n, ls in LAYERS])
        self.assertEqual(a, b)
        self.assertTrue(all(re.fullmatch(r'wall-t[0-9a-f]{5}(x\d+)?', i) for i in ids_of(a)))
        self.assertEqual(len(set(ids_of(a))), len(ids_of(a)))

    def test_order_and_direction_do_not_change_an_id(self):
        shuffled = [(n, list(ls)) for n, ls in LAYERS]
        random.Random(4).shuffle(shuffled[0][1])
        k = next(i for i, ln in enumerate(shuffled[0][1]) if ln.pts[0, 0] == 300)
        shuffled[0][1][k] = C.Line(shuffled[0][1][k].pts[::-1])          # traced the other way round
        old, new = by_d(W.svg(LAYERS)), by_d(W.svg(shuffled))
        self.assertEqual(old['M300,50 L300,400'], new['M300,400 L300,50'])
        self.assertTrue(all(new[d] == i for d, i in old.items() if d in new))
        self.assertEqual(len(old), len(new))

    def test_a_changed_line_leaves_the_others_ids(self):
        old = W.svg(LAYERS)
        moved = [(n, list(ls)) for n, ls in LAYERS]
        moved[0][1][3] = line((300, 50), (300, 420))
        new = W.svg(moved)
        a, b = ids_of(old), ids_of(new)
        self.assertEqual([i for i, j in zip(a, b) if i != j], [a[3]])

    def test_the_same_line_on_two_layers_has_two_ids(self):
        ids = ids_of(W.svg(LAYERS))
        self.assertNotEqual(ids[2], ids[5])

    def test_lines_with_one_hash_are_told_apart(self):
        twins = [('L0', [line((0, 0), (5, 3), (10, 0)), line((0, 0), (5, -3), (10, 0))])]
        ids = ids_of(W.svg(twins))
        first = min(ids, key=len)
        self.assertEqual(sorted(ids), [first, first + 'x2'])
        self.assertEqual(by_d(W.svg([('L0', twins[0][1][::-1])])), by_d(W.svg(twins)))   # by points, not by order

    def test_the_root_names_the_trace(self):
        text = W.svg(LAYERS)
        root = ET.fromstring(text)
        body = text.split('\n', 1)[1]
        self.assertEqual(root.get('data-trace-sha'), hashlib.sha256(body.encode()).hexdigest()[:12])
        self.assertEqual({p.get('data-trace') for p in root.iter(f'{SVG}path')}, {'L0', 'L1'})


def fake_lines(lay, frame, city=None):
    """A stand-in for layer_lines: lines made from the layer's name and the frame, in another process."""
    k = int(lay.name[1:])
    return [line((k, 0.25 * k), (100 + k, frame['s'] * k)), line((0, k), (k, k), (k, 2 * k))], {'lines': 2,
                                                                                                'length_px': 0,
                                                                                                'check': {}}


class Lay:
    def __init__(self, name):
        self.name = name


class Parallel(unittest.TestCase):
    """Plan B.7: one process a layer; the file is byte for byte the serial one's."""

    def test_parallel_is_serial(self):
        layers = [Lay(f'L{k}') for k in range(5)]
        with mock.patch.object(W, 'layer_lines', fake_lines), mock.patch.object(W.CW, 'built', lambda lay: None), \
                mock.patch.object(W.CW, 'lines', lambda lay, fr, want, have: None):
            ser = W.trace(layers, {'s': 1.5}, workers=1)
            par = W.trace(layers, {'s': 1.5}, workers=3)
        groups = lambda res: [(lay.name, lines) for lay, (lines, _) in zip(layers, res)]
        self.assertEqual(W.svg(groups(ser)), W.svg(groups(par)))
        self.assertIsNone(W._LAYERS)


class Alike(unittest.TestCase):
    def test_one_geometry_with_two_settings_runs_the_city_wall_tracer_once(self):
        tri = np.zeros((2, 3, 3))
        layers = [SimpleNamespace(name='L0', tri=tri, k=0), SimpleNamespace(name='L1', tri=tri + 1, k=1),
                  SimpleNamespace(name='L0', tri=tri, k=2)]
        with mock.patch.object(W.CW, 'lines', return_value='city') as city, \
                mock.patch.object(W.CW, 'built', return_value='built') as built, \
                mock.patch.object(W, 'layer_lines', side_effect=lambda lay, fr, city=None: (lay.k, city)):
            got = W.trace(layers, {'s': 1}, workers=1)
        self.assertEqual((got, city.call_count, built.call_count), ([(0, 'city'), (1, 'city'), (2, 'city')], 2, 2))

    def test_layers_that_differ_in_the_cut_share_what_the_triangles_say(self):
        layers = [D.Layer(f'L{k}', np.zeros((2, 3, 3)), np.zeros(2, bool), np.zeros(2, bool), np.full((4, 4), float(k)))
                  for k in range(3)]
        with mock.patch.object(W.CW, 'lines', side_effect=lambda lay, fr, want, have: have), \
                mock.patch.object(W.CW, 'built', return_value='built') as built, \
                mock.patch.object(W, 'layer_lines', side_effect=lambda lay, fr, city=None: (lay.name, city)):
            got = W.trace(layers, {'s': 1}, workers=1)
        self.assertEqual((got, built.call_count), ([(f'L{k}', 'built') for k in range(3)], 1))

    def test_other_settings_of_the_city_wall_tracer_run_it_again(self):
        tri = np.zeros((2, 3, 3))
        layers = [SimpleNamespace(tri=tri, tracing=t) for t in (
            Tracing(), Tracing(waist_yalm=0.5), Tracing(city_shortest_line_yalm=6.0), Tracing(city_deepest_line_yalm=6.0))]
        self.assertEqual(W._alike(layers), [[0, 1], [2], [3]])


class Kept(unittest.TestCase):
    """A layer traced before comes from the map's cache; anything the trace depends on makes another key."""

    FRAME = {'s': 1.5, 'record': {'off_x': 0, 'off_y': 0}}

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        p = mock.patch.object(W, 'layer_lines', side_effect=fake_lines)
        self.traced = p.start()
        self.addCleanup(p.stop)
        q = mock.patch.object(W.CW, 'lines', side_effect=lambda lay, fr, want, have: ([line((0, 0), (9, 0))], {'t': {'x': 1}},
                                                                                      None, None, [True], W.CW.Lean([(1, 2)], [80.0])))
        self.city = q.start()
        self.addCleanup(q.stop)

    def lay(self, name='L1', **kw):
        a = {'tri': np.zeros((2, 3, 3)), 'alpha': np.zeros(2, bool), 'scenery': np.zeros(2, bool), 'cut': None, **kw}
        return D.Layer(name, **a)

    def trace(self, layers, frame=None):
        """(walls.svg of the layers, how many were traced for it)"""
        n = self.traced.call_count
        got = W.trace(layers, frame or self.FRAME, workers=1, cache=self.tmp.name)
        return W.svg([(lay.name, lines) for lay, (lines, _) in zip(layers, got)]), self.traced.call_count - n

    def test_once(self):
        first, n = self.trace([self.lay(), self.lay('L2', tri=np.ones((2, 3, 3)))])
        self.assertEqual(n, 2)
        self.assertEqual(self.trace([self.lay(), self.lay('L2', tri=np.ones((2, 3, 3)))]), (first, 0))
        self.assertEqual(self.trace([self.lay(), self.lay('L2', tri=np.full((2, 3, 3), 2.0))])[1], 1)   # the other stands
        st = W.trace([self.lay()], self.FRAME, workers=1, cache=self.tmp.name)[0][1]
        self.assertEqual((st['kept'], st['seconds']), (True, 0.0))      # cover.json's times are this run's

    def test_what_makes_it_another(self):
        self.trace([self.lay()])
        for kw in ({'alpha': np.ones(2, bool)}, {'scenery': np.ones(2, bool)}, {'cut': np.zeros((4, 4))},
                   {'walk': np.zeros((4, 4))}, {'floor': np.zeros((4, 4))}, {'tracing': Tracing(waist_yalm=0.5)},
                   {'tracing': Tracing(city_shortest_line_yalm=6.0)}, {'tracing': Tracing(city_deepest_line_yalm=6.0)}):
            self.assertEqual(self.trace([self.lay(**kw)])[1], 1, kw)
        self.assertEqual(self.trace([self.lay()], {**self.FRAME, 's': 2.0})[1], 1)
        self.assertEqual(self.trace([self.lay()], {**self.FRAME, 'record': {'off_x': 4, 'off_y': 0}})[1], 1)
        self.assertEqual(self.trace([self.lay()])[1], 0)

    def test_a_torn_file_is_traced_again_and_old_ones_go(self):
        self.trace([self.lay()])
        for f in os.listdir(self.tmp.name):
            with open(os.path.join(self.tmp.name, f), 'wb') as fh:
                fh.write(b'x')
        self.assertEqual(self.trace([self.lay()])[1], 1)
        for k in range(W.KEPT + 3):
            self.trace([self.lay(tri=np.full((2, 3, 3), float(k + 5)))])
        kept = [os.path.splitext(f)[1] for f in os.listdir(self.tmp.name)]
        self.assertEqual((kept.count('.pkl'), kept.count(W.CITY), kept.count(W.BUILT), len(kept)),
                         (W.KEPT, W.KEPT, W.KEPT_BUILT, 2 * W.KEPT + W.KEPT_BUILT))

    def test_a_try_of_the_ray_tracer_reads_back_the_city_wall_tracers_part(self):
        self.trace([self.lay()])
        self.assertEqual(self.trace([self.lay(tracing=Tracing(waist_yalm=0.5))])[1], 1)
        self.assertEqual(self.trace([self.lay(walk=np.zeros((4, 4)))])[1], 1)                # it never reads the floor
        self.assertEqual(self.city.call_count, 1)
        got = W.city_lines(self.lay(), self.FRAME, self.tmp.name)
        self.assertEqual((got[0][0].pts.tolist(), got[1], got[4]), ([[0, 0, 0], [9, 0, 0]], {'t': {}}, [True]))
        self.assertEqual((got[5].pts.tolist(), got[5].slope.tolist()), ([[1, 2]], [80.0]))
        for n, kw in enumerate(({'tri': np.ones((2, 3, 3))}, {'cut': np.zeros((4, 4))}, {'water': np.zeros((4, 4))},
                                {'tracing': Tracing(city_shortest_line_yalm=6.0)}), 2):
            self.trace([self.lay(**kw)])
            self.assertEqual(self.city.call_count, n, kw)


def write_built(path, seed, times):
    """What two layers traced at once do to one kept file: write it again and again (a process of its own)."""
    W._LAYERS = [seed]
    with mock.patch.object(W.CW, 'built', lambda k: W.CW.Built(*[np.full(20_000, float(k))] * 10)):
        for _ in range(times):
            W._built_one(0, path)


class KeptBuilt(unittest.TestCase):
    """What the city wall tracer finds from the triangles alone is kept: only the same triangles and code read it back,
    and whatever happens to the file costs time only."""

    FRAME = Kept.FRAME

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        p = mock.patch.object(W.CW, 'built', side_effect=W.CW.built)
        self.built = p.start()
        self.addCleanup(p.stop)
        #: a floor with a wall 5 yalm high along one side
        x = np.array([[(0, 0, 0), (40, 0, 0), (40, 30, 0)], [(0, 0, 0), (40, 30, 0), (0, 30, 0)],
                      [(0, 30, 0), (40, 30, 0), (40, 30, 5)], [(0, 30, 0), (40, 30, 5), (0, 30, 5)]], float)
        self.tri = x * [1, -1, 1] + [10, 0, 0]

    def trace(self, tri=None, cut=None, **kw):
        """(walls.svg, how often the part was made)"""
        n, tri = self.built.call_count, self.tri if tri is None else tri
        lay = D.Layer('L0', tri, np.zeros(len(tri), bool), np.zeros(len(tri), bool),
                      None if cut is None else np.full((64, 64), cut), **kw)
        got = W.trace([lay], self.FRAME, workers=1, cache=self.tmp.name)
        return W.svg([('L0', got[0][0])]), self.built.call_count - n

    def file(self):
        name, = [f for f in os.listdir(self.tmp.name) if f.endswith(W.BUILT)]
        return os.path.join(self.tmp.name, name)

    def drop_lines(self):
        """The finished lines go, so the next trace asks for the part."""
        for f in os.listdir(self.tmp.name):
            if not f.endswith(W.BUILT):
                os.remove(os.path.join(self.tmp.name, f))

    def test_the_same_triangles_read_it_back(self):
        first, n = self.trace()
        self.assertIn('<path', first)
        self.assertEqual(n, 1)
        self.drop_lines()
        self.assertEqual(self.trace(), (first, 0))
        self.assertEqual(self.trace(cut=4.0)[1], 0)
        self.assertEqual(self.trace(tracing=Tracing(city_shortest_line_yalm=6.0))[1], 0)

    def test_other_triangles_make_another(self):
        self.trace()
        moved = self.tri.copy()
        moved[2, 0, 0] += 1e-9
        self.assertEqual(self.trace(moved)[1], 1)
        self.assertEqual(self.trace(self.tri[:3])[1], 1)

    def test_other_code_makes_another(self):
        self.trace()
        self.drop_lines()
        code = os.path.join(self.tmp.name, 'detect.py')
        with open(D.__file__, 'rb') as a, open(code, 'wb') as b:
            b.write(a.read() + b'\n# changed')
        with mock.patch.object(D, '__file__', code):
            self.assertEqual(self.trace()[1], 1)

    def test_a_damaged_file_is_made_again(self):
        first, _ = self.trace()
        path = self.file()
        with open(path, 'rb') as fh:
            whole = fh.read()
        flipped = bytearray(whole)
        flipped[len(whole) // 2] ^= 1                                    # one bit, in the middle of an array
        for bad in (b'', b'x', whole[:20], whole[:len(whole) // 2], whole[:-1], bytes(flipped), whole + b'x'):
            with open(path, 'wb') as fh:
                fh.write(bad)
            self.drop_lines()
            self.assertEqual(self.trace(), (first, 1), len(bad))
            with open(path, 'rb') as fh:
                self.assertEqual(fh.read(), whole)

    def test_without_the_cache_or_a_disk_to_keep_it_the_lines_are_the_same(self):
        first, _ = self.trace()
        os.remove(self.file())
        self.drop_lines()
        self.assertEqual(self.trace(), (first, 1))
        os.remove(self.file())
        self.drop_lines()
        real = W.atomic_write

        def full(path, data):
            if path.endswith(W.BUILT):
                raise OSError(28, 'No space left on device')
            real(path, data)
        with mock.patch.object(W, 'atomic_write', full), self.assertLogs('mapgen', 'WARNING'):
            self.assertEqual(self.trace(), (first, 1))

    @unittest.skipUnless('fork' in multiprocessing.get_all_start_methods(), 'needs fork')
    def test_two_at_once_leave_a_whole_file(self):
        path = os.path.join(self.tmp.name, 'x' + W.BUILT)
        ctx = multiprocessing.get_context('fork')
        at_work = [ctx.Process(target=write_built, args=(path, k, 60)) for k in (1, 2)]
        for p in at_work:
            p.start()
        seen = set()
        while any(p.is_alive() for p in at_work):
            if os.path.exists(path):
                got = W._kept_built(path)
                self.assertIsNotNone(got)                                # never half of one, or of both
                values = set(np.concatenate([got.m0, got.e_floor]).tolist())
                self.assertEqual(len(values), 1)
                seen |= values
        for p in at_work:
            p.join()
            self.assertEqual(p.exitcode, 0)
        self.assertTrue(seen)
        self.assertIsNotNone(W._kept_built(path))
        self.assertEqual(os.listdir(self.tmp.name), [os.path.basename(path)])


class CutOverKept(unittest.TestCase):
    def test_what_keep_spares_stands_over_the_cut(self):
        frame = {'s': 1.0, 'record': {'off_x': 0.0, 'off_y': -512.0}}
        x = np.array([(100, 100, 5), (140, 100, 5), (100, 140, 5)], float)
        cut = np.full((512, 512), 2.0, np.float32)
        for spared, foot, want in ((1, -3, 5.0 + D.KEPT_OVER), (0, -3, 2.0), (1, 3, 2.0)):      # a roof, its foot over the cut
            low = SimpleNamespace(xnh=np.r_[x, [(140, 140, foot)]], tri=np.array([[0, 1, 2], [1, 3, 2]]), blend=False)
            got = D.lifted(cut, [low], [np.array([[0, spared]] * 2)], frame)
            self.assertAlmostEqual(float(got[512 - 110, 110]), want, places=4)
            self.assertEqual(float(got[10, 10]), 2.0)
        self.assertIsNone(D.lifted(None, [], [], frame))


class SurfaceBlocks(unittest.TestCase):
    """Candidate pairs are tested in blocks (all at once, 235 and 230 took over 10 GB); the block size changes no
    answer."""

    def setUp(self):
        r = np.random.default_rng(7)
        at = np.c_[r.uniform(-30, 30, (400, 2)), r.uniform(-5, 5, 400)]
        tri = at[:, None] + r.uniform(-6, 6, (400, 3, 3)) * [1, 1, 0.3]
        tri[:20, 2] = tri[:20, 1]                                        # no area
        tri[20:40, 1, :2] = tri[20:40, 0, :2]                            # upright
        self.s = D.Surfaces(tri, np.ones(400, bool))
        self.q = np.r_[r.uniform(-30, 30, (600, 2)), [[500.0, 500.0]], tri[40:80, 0, :2], [[-500.0, 0.0]]]
        self.h = r.uniform(-5, 5, len(self.q))
        self.ceiling = np.where(r.random(len(self.q)) < 0.3, np.inf, r.uniform(-4, 6, len(self.q)))

    def ask(self, block):
        old, D.PAIR_BLOCK = D.PAIR_BLOCK, block
        try:
            sizes = [(len(a), len(np.unique(a))) for a, _ in self.s._blocks(self.q)]
            return self.s.top(self.q, self.ceiling), self.s.near(self.q, self.h, 1.5, 0.5), sizes
        finally:
            D.PAIR_BLOCK = old

    def test_blocks_answer_as_one_go(self):
        top, near, sizes = self.ask(10 ** 12)
        self.assertEqual(len(sizes), 1)
        self.assertTrue(np.isfinite(top).any() and np.isinf(top).any() and near.any() and not near.all())
        for block in (1, 7, 100, 1000):
            t, n, s = self.ask(block)
            np.testing.assert_array_equal(t, top)
            np.testing.assert_array_equal(n, near)
            self.assertGreater(len(s), 1)
            self.assertEqual(sum(k for k, _ in s), sizes[0][0])
            self.assertTrue(all(k <= block or points == 1 for k, points in s))

    def test_box_pairs_are_the_overlapping_ones_in_order(self):
        r = np.random.default_rng(3)
        A, B = [D.boxes(r.uniform(-20, 20, (n, 1, 3)) + r.uniform(-5, 5, (n, 3, 3)), 0.02) for n in (90, 120)]
        hit = np.all((A[0][:, None] <= B[1][None]) & (B[0][None] <= A[1][:, None]), axis=2)
        want = np.argwhere(hit)                                          # every pair tried, sorted by a, then b
        self.assertGreater(len(want), 100)
        old = D.PAIR_BLOCK
        try:
            for block in (1, 50, 1000, 10 ** 12):
                D.PAIR_BLOCK = block
                np.testing.assert_array_equal(np.stack(D.pairs(A, B), 1), want)
        finally:
            D.PAIR_BLOCK = old
        none = np.zeros((0, 3))
        self.assertEqual([len(x) for x in D.pairs((none, none), B)], [0, 0])
        self.assertEqual([len(x) for x in D.pairs(A, (none, none))], [0, 0])

    def test_a_layer_without_floor_wall_pairs_has_no_meetings(self):
        floor = np.array([[[0, 0, 0], [9, 0, 0], [0, 9, 0]], [[9, 0, 0], [9, 9, 0], [0, 9, 0]]], float)
        wall = np.array([[[50, 50, 0], [59, 50, 0], [50, 50, 9]]], float)
        frame = {'record': {'off_x': -100, 'off_y': -100}, 's': 1.0}
        none = np.zeros((0, 3, 3))
        for tri, edges in ((floor, 1), (wall, 0), (np.concatenate([floor, wall]), 1), (none, 0)):
            no = np.zeros(len(tri), bool)
            layer = SimpleNamespace(name='ground', tri=tri, alpha=no, scenery=no, cut=None)
            self.assertEqual(len(D.meetings(tri, *D.classify(tri)).p0), 0)
            self.assertEqual(len(W.layer_lines(layer, frame)[0]), edges)         # the floor's own rim, over nothing

    def test_no_points_and_no_triangles(self):
        none = np.zeros((0, 2))
        self.assertEqual((len(self.s.top(none, np.zeros(0))), len(self.s.near(none, np.zeros(0), 1, 1))), (0, 0))
        empty = D.Surfaces(np.zeros((3, 3, 3)), np.zeros(3, bool))
        self.assertTrue(np.isinf(empty.top(self.q, self.ceiling)).all())
        self.assertFalse(empty.near(self.q, self.h, 1, 1).any())


class ColumnStarts(unittest.TestCase):
    """columns asks _column_at only where _column_starts says a column may start: it must miss none."""

    def lines(self):
        """Made-up walls with columns, notches and corners of all sizes, open and closed."""
        r = np.random.default_rng(11)
        for k in range(400):
            p, a, pts = np.zeros(2), 0.0, [np.zeros(2)]
            for _ in range(r.integers(4, 30)):
                a += r.choice([0, 90, -90, 90, -90, 45, r.uniform(-120, 120)]) + r.choice([0.0, r.uniform(-3, 3)])
                p = p + r.choice([r.uniform(0.5, 6), r.uniform(6, 25)]) * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
                pts.append(p)
            yield C.Line(np.c_[np.array(pts), np.zeros(len(pts))], bool(k % 2))
        yield line((50, 2), (46, 0), (34, 0), (30, 2), (30 - 4, 2), (2, 0), (-2, 2))
        for long in (12, 18, 24, 60):                             # a column whose first side is long (243's walls)
            yield line((-40, 0), (0, 0), (long, 4), (long + 3, 4), (long + 3, 0), (long + 40, 0))

    def test_no_column_is_missed(self):
        lines = list(self.lines())
        got = C.columns(lines, no_floor)
        with mock.patch.object(C, '_column_starts', lambda P, *a: np.ones(len(P), bool)):
            want = C.columns(lines, no_floor)
        self.assertGreater(want[1] + want[2], 50)
        self.assertEqual(got[1:], want[1:])
        self.assertEqual([x.pts.tolist() for x in got[0]], [x.pts.tolist() for x in want[0]])


class WallSamples(unittest.TestCase):
    """The walls are sampled only where a question reaches; the answers are those of all samples in one tree."""

    def test_the_answers_are_those_of_every_sample(self):
        from scipy.spatial import cKDTree
        r = np.random.default_rng(5)
        tri = r.uniform(-20, 20, (120, 1, 3)) + r.uniform(-6, 6, (120, 3, 3))
        xy, h = r.uniform(-24, 24, (3000, 2)), r.uniform(-8, 8, 3000)
        every, = D.surface_samples(tri)
        walls = D.Walls(tri, np.ones(120, bool))
        want = {}
        for dh in (0.75, 1.5, -1.0):
            reach = D.COLUMN_SLACK + abs(dh) / np.tan(np.radians(D.WALL_MIN_DEG))
            k = reach / D.BAND
            d, _ = cKDTree(every * [1, 1, k]).query(np.c_[xy, (h + dh) * k], distance_upper_bound=reach)
            want[dh] = np.isfinite(d)
            self.assertTrue(50 < want[dh].sum() < 2950)
        for strip in (100, 10 ** 6):
            with mock.patch.object(D, 'STRIP', strip):
                for dh, w in want.items():
                    np.testing.assert_array_equal(walls.reaches(xy, h, dh), w)
                np.testing.assert_array_equal(D.standing(walls, xy, h, 1.5), want[0.75] & want[1.5])
        self.assertFalse(D.Walls(tri, np.zeros(120, bool)).reaches(xy, h, 1.0).any())
        self.assertEqual(len(walls.reaches(xy[:0], h[:0], 1.0)), 0)


class WallsSvg(unittest.TestCase):
    def test_one_group_per_layer_with_heights(self):
        text = W.svg([('ground', [line((0, 0), (10, 0), h=2.0), line((0, 0), (5, 0), (5, 5), closed=True)]),
                      ('upper', [line((1, 1), (2, 2), h=8.5)])])
        root = ET.fromstring(text)
        self.assertEqual(root.get('viewBox'), '0 0 2048 2048')
        groups = root.findall(f'{SVG}g')
        self.assertEqual([g.get('id') for g in groups], ['walls-ground', 'walls-upper'])
        paths = [p for g in groups for p in g]
        self.assertTrue(all(p.get('id').startswith('wall-t') for p in paths))
        self.assertEqual([p.get('data-h') for p in paths], ['2.00', '0.00', '8.50'])
        self.assertEqual(paths[0].get('d'), 'M0,0 L10,0')
        self.assertTrue(paths[1].get('d').endswith(' Z'))
        self.assertTrue(all(p.get('class') == 'rm-s-wall_built' and p.get('stroke') is None for p in paths))


if __name__ == '__main__':
    unittest.main()
