"""Where the zone's water stands (watersurface) and the shores traced at its height (geolines.shore)."""
import struct
import unittest

import numpy as np

from tools.mapgen import watersurface as WS
from tools.mapgen.geolines import city_wall_tracer as CW
from tools.mapgen.geolines import shore as SH
from tools.mapgen.geolines import walls as W
from tools.mapgen.geolines.settings import Tracing
from tools.mapgen.tests.test_combine import FRAME, PPY, grid, layer, line
from tools.mapgen.tests.test_ray_tracer import box, middle, walk_where, world_x, world_y


def shore_x(y):
    return 20 + 2 * np.sin(y / 5)


def beach(x, y):
    """Ground 3 yalm up in the west that runs down into a lake, 4 yalm deep, in the east: height 0 at shore_x."""
    return np.clip(shore_x(y) - x, -4, 3)


def water(level=0.0):
    """The water's raster over the whole test mesh."""
    return WS.raster(np.array([[(0, 0, level), (40, 0, level), (40, 40, level)],
                               [(0, 0, level), (40, 40, level), (0, 40, level)]], float), FRAME)


def lake(tri, level=0.0):
    lay = layer(tri)
    lay.water = water(level)
    return lay


class Shore(unittest.TestCase):
    def test_the_shore_is_one_line_at_the_waters_height(self):
        for level in (0.0, -1.5):
            got, st = SH.lines(lake(grid(beach, step=0.5), level), FRAME)
            self.assertEqual(len(got), 1, st)
            ln = got[0]
            self.assertEqual((ln.kind, ln.height()), ('shore', level))
            self.assertLess(np.abs(world_x(ln) - shore_x(world_y(ln)) + level).max(), 0.4)      # yalm
            self.assertGreater(np.ptp(world_y(ln)), 36)

    def test_without_water_there_is_none(self):
        lay = layer(grid(beach))
        self.assertEqual(SH.lines(lay, FRAME)[0], [])
        self.assertIsNone(WS.raster(np.zeros((0, 3, 3)), FRAME))
        self.assertFalse(SH.sunk(lay, np.array([(100.0, 1920.0, -3.0)])).any())

    def test_plants_and_stumps_in_the_water_give_none(self):
        tri = np.concatenate([grid(beach, step=0.5), box(30, 33, 18, 21, 1.0) - [0, 0, 0.5]])
        lay = lake(tri)
        self.assertEqual(len(SH.lines(lay, FRAME)[0]), 1)                                 # 9 square yalm
        self.assertEqual(len(SH.lines(lay, FRAME, Tracing(ignore_objects_sq_yalm=2))[0]), 2)
        leaf = grid(lambda x, y: 0.5 * np.sin(x), 8) + [28, 10, 0]
        lay = lake(np.concatenate([grid(beach, step=0.5), leaf]))
        lay.alpha = np.r_[np.zeros(len(lay.tri) - len(leaf), bool), np.ones(len(leaf), bool)]
        lay.scenery = np.zeros(len(lay.tri), bool)
        self.assertEqual(len(SH.lines(lay, FRAME)[0]), 1)

    def test_a_shore_under_a_deck_is_not_seen(self):
        deck = grid(lambda x, y: 0 * x + 3.5, 12) + [14, 14, 0]
        got, _ = SH.lines(lake(np.concatenate([grid(beach, step=0.5), deck])), FRAME)
        self.assertFalse(any(((world_y(ln) > 15) & (world_y(ln) < 25)).any() for ln in got))
        self.assertEqual(len(got), 2)

    def test_lines_on_the_bed_are_sunk(self):
        self.assertEqual(SH.sunk(lake(grid(beach)), np.array([(100.0, 1920.0, h) for h in (-2.0, -0.2, 1.0)])).tolist(),
                         [True, False, False])

    def test_a_quays_upright_wall_in_the_water_stays_a_banks_foot_goes(self):
        quay = lambda out: np.array([[(30, 0.5, -4), (30, 39.5, -4), (30 + out, 39.5, 2)],
                                     [(30, 0.5, -4), (30 + out, 39.5, 2), (30 + out, 0.5, 2)]], float)
        for out, want in ((0.0, 1), (2.0, 0)):
            lines = CW.lines(lake(np.concatenate([grid(lambda x, y: 0 * x - 4), quay(out)])), FRAME)[0]
            self.assertEqual(len([ln for ln in middle(lines) if abs(np.median(world_x(ln)) - 30) < 0.5]), want)

    def test_the_banks_top_beside_a_shore_goes_a_high_cliff_stays(self):
        shore = line((0, 0), (400, 0))
        top = lambda h: line((0, 8), (200, 8), (200, 200), h=h)
        got, n = SH.without_banks([top(2.0)], [shore], PPY, 4)
        self.assertEqual((n, len(got)), (1, 1))
        self.assertAlmostEqual(got[0].length(), 192, delta=8)              # what leaves the shore stays
        got, n = SH.without_banks([top(15.0)], [shore], PPY, 4)
        self.assertEqual((n, len(got)), (0, 1))

    def test_walls_svg_has_the_shore_once(self):
        lay = lake(grid(beach, step=0.5))
        lay.walk = lay.floor = walk_where(lambda x, y: np.where(x < shore_x(y) - 0.5, beach(x, y), np.nan))
        got = [ln for ln in middle(W.layer_lines(lay, FRAME)[0]) if ln.kind == 'shore']
        self.assertEqual(len(got), 1)
        self.assertIn('data-kind="shore"', W.svg([('L0', got)]))
        self.assertTrue((got[0].pts[:, :2] == np.round(got[0].pts[:, :2])).all())

    def test_other_water_makes_another_trace(self):
        from tools.mapgen.geolines import detect as D
        no = np.zeros(2, bool)
        lay = lambda w: D.Layer('L0', np.zeros((2, 3, 3)), no, no, None, water=w)
        self.assertEqual(len({W.trace_digest(lay(w), FRAME) for w in (None, water(0.0), water(1.0))}), 3)


def sheet(w=20.0, h=0.0, tilt=0.0):
    """A square w yalm wide at height h, rising tilt per yalm in x."""
    a, b, c, d = (0, 0, h), (w, 0, h + tilt * w), (w, w, h + tilt * w), (0, w, h)
    return np.array([[a, b, c], [a, c, d]], float)


class Surfaces(unittest.TestCase):
    def test_water_is_a_level_sheet_over_a_wet_bed(self):
        bed = np.array([[(5, 5, -3), (6, 5, -3), (5, 6, -3)]], float)
        self.assertTrue(WS.is_water(sheet(), bed))
        self.assertTrue(WS.is_water(sheet(tilt=0.1), bed))                 # a river runs down
        self.assertFalse(WS.is_water(sheet(tilt=1.0), bed))                # a waterfall, a cloud
        self.assertFalse(WS.is_water(sheet(w=8), bed))                     # a ring on the water
        self.assertFalse(WS.is_water(sheet(h=-8.0), bed))                  # under the bed
        self.assertFalse(WS.is_water(sheet(), bed + [50, 0, 0]))           # a sheet of light over dry ground
        self.assertFalse(WS.is_water(sheet(), np.zeros((0, 3, 3))))

    def test_a_generators_commands(self):
        gen = bytearray(0x90)
        struct.pack_into('<2I', gen, 0x74, 0x7C + 16, 0x90 + 16)
        struct.pack_into('<I3f', gen, 0x7C, 0x09 | 4 << 8, 1.0, 2.0, 3.0)
        got = list(WS.commands(bytes(gen)))
        self.assertEqual([(op, len(b)) for op, b in got], [(0x09, 16)])
        self.assertEqual(struct.unpack_from('<3f', got[0][1], 4), (1.0, 2.0, 3.0))
        self.assertEqual(list(WS.commands(b'short')), [])

    def test_the_raster_holds_the_waters_height(self):
        a = water(-1.5)
        x, y = 100, 1920
        self.assertAlmostEqual(float(a[y, x]), -1.5, places=5)
        self.assertTrue(np.isnan(a[10, 10]))


if __name__ == '__main__':
    unittest.main()
