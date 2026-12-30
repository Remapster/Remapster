"""The simulated walker (walker.py) and the `stops` stage (SPEC 53), on synthetic ground: 1 yalm is 1 map unit."""
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock

import numpy as np
from shapely.geometry import box

from tools.mapgen import stops, walker
from tools.mapgen.bundle import feature
from tools.mapgen.tests.soup import Soup, make_bundle


def ground(soup):
    t = soup.arrays()
    return walker.Ground(np.stack([t[c] for c in 'abc'], 1), t['normal'])


def lines(solid, drawn=None, seeds=((2, 2),)):
    """The properties of the lines of stops.geojson for the collision `solid` where the game draws `drawn` (the same without
    it), for people who start at `seeds`; and their geometry."""
    drawn = solid if drawn is None else drawn
    t = drawn.arrays()
    placed = [SimpleNamespace(source=0, xnh=np.stack([t[c] for c in 'abc'], 1).reshape(-1, 3), tri=np.arange(3 * len(t['a'])).reshape(-1, 3))]
    with tempfile.TemporaryDirectory() as root:
        b, client = make_bundle(root, solid, extent=62.0)
        b.write_features([feature('w', 'walkable', box(-2, 450, 62, 514), level=0)], 'geometry', 'walkable.geojson')

        def start(bundle, client, g, part, on_floor):
            return np.array([np.argmin(np.hypot(g.x - x, g.n - n)) for x, n in seeds])
        with mock.patch.object(stops.zonecut, 'collision', lambda *a: solid.arrays()), \
                mock.patch.object(stops.zonecut, 'scene', lambda *a: (placed, None)), \
                mock.patch.object(stops, 'seeds', start):
            stops.build(b, client)
        feats = b.read_features('geometry', 'stops.geojson')
    return [(f['properties'], f['geometry']) for f in feats]


class WalkerTest(unittest.TestCase):
    def walk(self, g, x, n, h, dx, dn, far):
        return np.round(g.walk([x], [n], [h], dx, dn, far)[0][0], 1).tolist()

    def test_a_wall_stops_from_its_front_only(self):
        g = ground(Soup().floor(0, 0, 20, 20, 0).wall(10, 20, 10, 0, 0, 4))           # looks west
        self.assertEqual(self.walk(g, 5, 10, 0, 1, 0, 10), [9.3, 10, 0])
        self.assertGreater(self.walk(g, 15, 10, 0, -1, 0, 10)[0], 4)
        self.assertLess(self.walk(g, 15, 10, 0, -1, 0, 10)[0], 6)

    def test_slopes_and_steps(self):
        slope = lambda h: ground(Soup().floor(0, 0, 10, 10, 0).floor(10, 0, 20, 10, 0, h1=h).floor(20, 0, 30, 10, h))
        self.assertGreater(self.walk(slope(8), 5, 5, 0, 1, 0, 18)[2], 7.9)             # 39 degrees
        self.assertLess(self.walk(slope(12), 5, 5, 0, 1, 0, 18)[2], 1)                 # 50 degrees
        step = lambda h: ground(Soup().floor(0, 0, 10, 10, 0).floor(10, 0, 20, 10, h))
        self.assertEqual(self.walk(step(0.4), 5, 5, 0, 1, 0, 10)[2], 0.4)
        self.assertEqual(self.walk(step(1.0), 5, 5, 0, 1, 0, 10)[2], 0)
        self.assertEqual(self.walk(step(9), 15, 5, 9, -1, 0, 10)[2], 0)                # down any height

    def test_nobody_stands_under_a_floor_that_buries_the_ground(self):
        g = ground(Soup().floor(0, 0, 20, 20, 0).floor(5, 5, 15, 15, 1.5))
        self.assertFalse(((abs(g.x - 10) < 3) & (abs(g.n - 10) < 3) & (g.h < 1)).any())
        g = ground(Soup().floor(0, 0, 20, 20, 0).floor(5, 5, 15, 15, 4))
        self.assertTrue(((abs(g.x - 10) < 3) & (abs(g.n - 10) < 3) & (g.h < 1)).any())


class StopsTest(unittest.TestCase):
    def test_an_unseen_wall_across_the_way(self):
        floor = lambda: Soup().floor(0, 0, 60, 30, 0)
        both = floor().wall(30, 30, 30, 0, 0, 4).wall(30, 0, 30, 30, 0, 4)
        (p, line), = lines(both, floor())
        self.assertEqual((p['kind'], p['stops'], p['beyond'], 'from' in p), ('unseen', 'both ways', 'unreached', False))
        self.assertAlmostEqual(line.centroid.x, 30, delta=0.3)
        self.assertGreater(line.length, 27)
        self.assertEqual(lines(both), [])                                              # drawn as well: people see it
        (p, line), = lines(floor().wall(30, 30, 30, 0, 0, 4), floor())                 # one side
        self.assertEqual((p['stops'], p['from']), ('from the right', 'W'))
        self.assertLess(line.coords[0][1], line.coords[-1][1])                         # down the map: its right is west

    def test_an_opening_is_no_wall(self):
        """Two walls with a way between them that a person fits through are two lines."""
        s = lambda: Soup().floor(0, 0, 60, 30, 0)
        solid = s().wall(30, 13.7, 30, 0, 0, 4).wall(30, 30, 30, 16.3, 0, 4)
        self.assertEqual(len(lines(solid, s())), 2)

    def test_what_stands_behind_a_wall(self):
        """Steps are no reason to leave a wall out, and the wall at the mouth of a way through rock is listed."""
        s = lambda: Soup().floor(0, 0, 60, 5, 0).wall(60, 0, 0, 0, 0, 4).wall(0, 5, 60, 5, 0, 4)
        steps = lambda: s().stairs(31, 0, 41, 5, 0, 3, 10)
        self.assertEqual(len(lines(steps().wall(30, 5, 30, 0, 0, 4), steps())), 1)
        rock = lambda: Soup().floor(0, 0, 60, 30, 0).wall(31, 30, 31, 17, 0, 4).wall(31, 13, 31, 0, 0, 4)
        (_, line), = lines(rock().wall(30, 30, 30, 0, 0, 4), rock())
        self.assertAlmostEqual(line.centroid.y, 512 - 15, delta=1)

    def test_something_overhead(self):
        """A low block that nobody sees: its under side has no way out to the side, and that is no trouble."""
        s = lambda: Soup().floor(0, 0, 60, 30, 0)
        lines(s().block(20, 10, 28, 18, 1.4, 4), s())

    def test_a_short_wall_runs_one_way(self):
        s = lambda: Soup().floor(0, 0, 60, 2.8, 0).wall(60, 0, 0, 0, 0, 4).wall(0, 2.8, 60, 2.8, 0, 4)
        (p, line), = lines(s().wall(30, 2.8, 30, 0, 0, 4), s(), seeds=[(2, 1.4)])
        self.assertEqual((p['from'], line.is_simple), ('W', True))
        self.assertLess(line.length, 3)

    def test_what_stands_in_the_open_closes_nothing(self):
        s = lambda: Soup().floor(0, 0, 60, 30, 0)
        self.assertEqual(lines(s().block(20, 10, 23, 13, 0, 4), s()), [])              # a post
        self.assertEqual(len(lines(s().wall(30, 23, 30, 8, 0, 4), s())), 1)            # a long wall

    def test_a_drop_and_the_way_round(self):
        """A ledge without a way up, one with a ramp far off at one end, and one with a ramp close by, which is no news."""
        ledge = lambda n=60: Soup().floor(0, 0, 30, n, 4).wall(30, 0, 30, n, 0, 4).floor(30, 0, 60, n, 0)
        (p, line), = lines(ledge())
        self.assertEqual((p['kind'], p['down_to'], p['way_back'], p['fall']), ('drop', 'E', False, 4))
        self.assertGreater(line.length, 55)
        self.assertGreater(line.coords[0][1], line.coords[-1][1])                      # up the map: its right is east
        self.assertEqual(lines(ledge().floor(30, 26, 42, 34, 4, h1=0)), [])
        for n in (0, 192):
            (p, _), = lines(ledge(200).floor(30, n, 42, n + 8, 4, h1=0))
            self.assertTrue(p['way_back'])

    def test_an_object_lost_far_away(self):
        """Zone 261 has one ten million yalms off, with a grid as wide no memory would be enough."""
        far = np.array([[(0, -1e7, 0), (9, -1e7, 0), (0, -1e7 + 9, 0)], [(0, 0, 0), (9, 0, 0), (0, 9, 0)]])
        self.assertEqual(stops.near_the_map(far).tolist(), [False, True])

    def test_the_side_of_the_map(self):
        self.assertEqual(stops.compass([(0, 0), (10, 0)]), 'S')
        self.assertEqual(stops.compass([(0, 0), (0, 10)]), 'W')
        self.assertIsNone(stops.compass([(0, 0), (10, 0), (10, 10), (0, 10), (0, 0)]))


if __name__ == '__main__':
    unittest.main()
