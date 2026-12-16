"""Build step 7: the SPEC 13 criteria helpers on synthetic masks and shapes."""
import shutil
import unittest

import numpy as np
from shapely.geometry import LineString, box

from tools.mapgen import check as K, criteria as CR

HAVE_RSVG = shutil.which('rsvg-convert') is not None
SIZE = 2048       # px for 512 map units, as check renders


def square_walls():
    return [LineString([(100, 100), (400, 100), (400, 400), (100, 400), (100, 100)]),
            LineString([(250, 100), (250, 400)])]


def art_of(walls, shift=(0, 0), quad_shift=None):
    """A wall mask from lines, shifted; with quad_shift the bottom-right quadrant moves by that instead."""
    m = CR.ST.line_mask(walls, K.render_svg, SIZE)
    out = np.roll(m, (shift[1], shift[0]), axis=(0, 1))
    if quad_shift:
        q = np.roll(m, (quad_shift[1], quad_shift[0]), axis=(0, 1))
        out[1040:, 1040:] = q[1040:, 1040:]
    return out


class Basics(unittest.TestCase):
    def test_grid_ref(self):
        self.assertEqual(CR.grid_ref(16.5, 16.5), 'A-1')
        self.assertEqual(CR.grid_ref(250, 300), 'H-9')
        self.assertEqual(CR.grid_ref(600, -5), 'O-1')     # clamped to the 15 x 15 grid

    def test_line_stats_and_pass(self):
        dist = np.zeros((10, 10))
        dist[:, 5:] = 30
        mask = np.ones((10, 10), bool)
        s = CR.line_stats(mask, dist)
        self.assertEqual(s['within_4px'], 0.5)
        self.assertEqual(s['beyond_24px'], 0.5)
        self.assertFalse(CR.l1_pass(s))
        self.assertTrue(CR.l1_pass({'within_4px': 0.7, 'p90': 5.0, 'beyond_24px': 0.01}))
        self.assertIsNone(CR.line_stats(np.zeros((4, 4), bool), dist[:4, :4]))

    def test_miss_regions_rank_by_off_length(self):
        rows = [{'grid': 'A-1', 'px': 100, 'within_4px': 0.9}, {'grid': 'B-2', 'px': 100, 'within_4px': 0.2},
                {'grid': 'B-2', 'px': 50, 'within_4px': 0.0}]
        out = CR.miss_regions(rows)
        self.assertEqual(out[0]['grid'], 'B-2')
        self.assertEqual(out[0]['walls'], 2)
        self.assertAlmostEqual(sum(r['share_of_miss'] for r in out), 1.0, places=2)


@unittest.skipUnless(HAVE_RSVG, 'rsvg-convert not installed')
class Offset(unittest.TestCase):
    def run_l1(self, art_walls):
        floor = box(100, 100, 400, 400)
        art_floor = np.zeros((SIZE, SIZE), bool)
        art_floor[400:1600, 400:1600] = True
        return CR.drawing_vs_art(square_walls(), floor, art_floor, art_walls, K.render_svg, K.best_chamfer_shift, SIZE)

    def test_consistent_shift_is_used(self):
        a = self.run_l1(art_of(square_walls(), (5, 2)))
        self.assertEqual(a['shift'], [5, 2])
        self.assertTrue(a['consistent'])
        self.assertEqual(a['judged_at'], [5, 2])
        self.assertGreater(a['judged']['within_4px'], 0.95)
        self.assertLess(a['zero']['within_4px'], a['judged']['within_4px'])
        self.assertTrue(CR.l1_pass(a['judged']), a['judged'])

    def test_quadrant_disagreement_judges_at_zero(self):
        a = self.run_l1(art_of(square_walls(), (5, 2), quad_shift=(-8, -8)))
        self.assertFalse(a['consistent'])
        self.assertEqual(a['judged_at'], [0, 0])
        self.assertEqual(len(a['quadrant_shifts']), 4)

    def test_per_wall_rows_name_grid_squares(self):
        a = self.run_l1(art_of([square_walls()[0]]))         # the art has no middle wall
        mid = [w for w in a['per_wall'] if w['wall'] == 1][0]
        self.assertLess(mid['within_4px'], 0.2)
        self.assertEqual(CR.miss_regions(a['per_wall'])[0]['grid'], mid['grid'])


class Crossings(unittest.TestCase):
    def setUp(self):
        street = box(0, 0, 100, 40)
        sunken = {'type': 'Feature', 'id': 'walkable.0.a', 'geometry': street,
                  'properties': {'kind': 'walkable', 'level': 0}}
        self.bar = box(40, -5, 50, 45)
        bar = {'type': 'Feature', 'id': 'walkable.1.bar', 'geometry': self.bar,
               'properties': {'kind': 'walkable', 'level': 1}}
        inner = {'geometry': LineString([(0, 20), (100, 20)]), 'properties': {'kind': 'inner', 'level': 0}}
        self.feats, self.edges = [sunken, bar], [inner]
        self.over = [{'id': 'walkable.1.bar', 'kind': 'crossing', 'cover': 'piece', 'at': [45, 20]}]

    def test_hidden_street_edge_passes(self):
        hidden = [LineString([(38, y), (52, y)]) for y in (0, 20, 40)]      # the sunken street's edges under the bar
        r = CR.crossings(self.feats, self.edges, self.over, {0: box(0, 0, 100, 40), 1: self.bar}, hidden, [], 1.0)
        self.assertEqual(r[0]['cover'], 1.0)
        self.assertGreater(r[0]['hidden'], 0.9)
        self.assertTrue(r[0]['ok'])

    def test_street_edge_in_walls_misses(self):
        walls = [LineString([(0, y), (100, y)]) for y in (0, 20, 40)]
        r = CR.crossings(self.feats, self.edges, self.over, {0: box(0, 0, 100, 40), 1: self.bar}, [], walls, 1.0)
        self.assertEqual(r[0]['hidden'], 0.0)
        self.assertGreater(r[0]['in_walls'], 0.9)
        self.assertFalse(r[0]['ok'])

    def test_bar_not_drawn_misses(self):
        r = CR.crossings(self.feats, self.edges, self.over, {0: box(0, 0, 100, 40)}, [], [], 1.0)
        self.assertEqual(r[0]['cover'], 0.0)
        self.assertFalse(r[0]['ok'])


class FakeHeights:
    """West of x = 50 stands at 10, east at 0; ten bands over 0..10."""
    bands = 10

    def at(self, level, x, y):
        return 10.0 if x < 50 else 0.0

    def band(self, v):
        return int(min(9, v))


class HeightOrder(unittest.TestCase):
    DROP = {'width_per_yalm': 1.5, 'min_yalm': 1, 'max_yalm': 8}
    WALL = [(LineString([(50, 10), (50, 90)]), 0)]

    def run_order(self, west_lum, east_lum, floor=box(0, 0, 100, 100), climb=0.5):
        L = np.zeros((512, 512))
        L[:, :50], L[:, 50:] = west_lum, east_lum
        return CR.height_order({0: floor}, self.WALL, FakeHeights(), L, 1.0, climb, self.DROP)

    def test_higher_lighter_passes(self):
        rows = self.run_order(220, 150)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['dh_max'], 10.0)
        self.assertGreater(rows[0]['strict'][1], 50)
        self.assertEqual(rows[0]['strict'][0], rows[0]['strict'][1])
        self.assertTrue(rows[0]['ok'])

    def test_higher_darker_misses(self):
        self.assertFalse(self.run_order(150, 220)[0]['ok'])

    def test_rise_under_climb_is_skipped(self):
        self.assertEqual(self.run_order(220, 150, climb=20.0), [])

    def test_narrow_terrace_counted_apart(self):
        rows = self.run_order(220, 150, floor=box(45, 0, 55, 100))     # 5 units each side, w + 1 = 9
        self.assertEqual(rows[0]['strict'][1], 0)
        self.assertGreater(rows[0]['near'][1], 50)
        self.assertTrue(rows[0]['ok'])

    def test_narrow_terrace_judged_at_its_centre(self):
        # a dark band on the outer half of each narrow side (the far wall's ink) must not be read
        L = np.zeros((512, 512))
        L[:, :50], L[:, 50:] = 220, 150
        L[:, 45:47] = 0
        L[:, 53:55] = 255
        rows = CR.height_order({0: box(45, 0, 55, 100)}, self.WALL, FakeHeights(), L, 1.0, 0.5, self.DROP)
        self.assertTrue(rows[0]['ok'])

    def test_masked_pixels_are_not_read(self):
        L = np.zeros((512, 512))
        L[:, :50], L[:, 50:] = 150, 220               # wrong way round: fails unless masked
        mask = np.zeros((512, 512), dtype=bool)
        mask[:, :] = True
        self.assertEqual(CR.height_order({0: box(0, 0, 100, 100)}, self.WALL, FakeHeights(), L, 1.0, 0.5,
                                         self.DROP, mask=mask), [])

    def test_line_mask(self):
        m = CR.line_mask([LineString([(10, 10), (10, 90)])], (512, 512), 1.0)
        self.assertTrue(m[50, 10] and m[50, 11])
        self.assertFalse(m[50, 12])
        self.assertFalse(CR.line_mask([], (512, 512), 1.0).any())
        self.assertIsNone(CR.lum_at(np.ones((512, 512)), 50, 50, mask=np.ones((512, 512), dtype=bool)))


if __name__ == '__main__':
    unittest.main()
