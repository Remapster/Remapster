"""geolines' clean-up rules (SPEC 30): no crossings on one level, nothing side by side, joined ends share one point,
squaring moves a corner at most 1 px; and walls.svg as written. Made-up lines only, in px with heights in yalm."""
import unittest
import xml.etree.ElementTree as ET

import numpy as np

from tools.mapgen.geolines import clean as C
from tools.mapgen.geolines import walls as W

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

    def test_lines_further_apart_stay(self):
        lines = [line((0, 0), (100, 0)), line((0, C.BESIDE + 1), (100, C.BESIDE + 1))]
        self.assertEqual(C.duplicates(lines, no_floor, 3.0, 10.0)[1], 0)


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


class WallsSvg(unittest.TestCase):
    def test_one_group_per_layer_with_heights(self):
        text = W.svg([('ground', [line((0, 0), (10, 0), h=2.0), line((0, 0), (5, 0), (5, 5), closed=True)]),
                      ('upper', [line((1, 1), (2, 2), h=8.5)])])
        root = ET.fromstring(text)
        self.assertEqual(root.get('viewBox'), '0 0 2048 2048')
        groups = root.findall(f'{SVG}g')
        self.assertEqual([g.get('id') for g in groups], ['walls-ground', 'walls-upper'])
        paths = [p for g in groups for p in g]
        self.assertEqual([p.get('id') for p in paths], ['wall-1', 'wall-2', 'wall-3'])
        self.assertEqual([p.get('data-h') for p in paths], ['2.00', '0.00', '8.50'])
        self.assertEqual(paths[0].get('d'), 'M0.0000,0.0000 L10.0000,0.0000')
        self.assertTrue(paths[1].get('d').endswith(' Z'))
        self.assertTrue(all(p.get('class') == 'rm-s-wall_built' and p.get('stroke') is None for p in paths))


if __name__ == '__main__':
    unittest.main()
