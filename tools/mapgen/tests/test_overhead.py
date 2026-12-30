"""What lies over a way past an exit (overhead.py)."""
import tempfile
import unittest
from unittest import mock

import numpy as np
from shapely.geometry import box

from tools.mapgen import overhead as O


def plate(x0, y0, x1, y1, h0, h1=None):
    """Two triangles over a box whose height goes from h0 at x0 to h1 at x1."""
    h1 = h0 if h1 is None else h1
    a, b, c, d = ((x0, y0), h0), ((x1, y0), h1), ((x1, y1), h1), ((x0, y1), h0)
    return [(a, b, c), (a, c, d)]


def share(*plates, floor=0.0):
    tris = [t for p in plates for t in p]
    tri = np.array([[p for p, _ in t] for t in tris], float)
    h = np.array([[z for _, z in t] for t in tris], float)
    way = box(0, 0, 20, 4)
    pts = O.grid(way)
    return O.covered_share(pts, O.heights_at(tri, h, pts), pts[:, 0], floor)


class OverheadTests(unittest.TestCase):
    def test_what_counts_as_covered(self):
        floor = plate(0, 0, 20, 4, 0)
        self.assertEqual(share(floor), 0)
        self.assertEqual(share(floor, plate(0, 0, 20, 4, 5)), 1)
        self.assertEqual(share(floor, plate(0, 0, 20, 4, 1)), 0)                 # a kerb
        self.assertEqual(share(floor, plate(0, 0, 20, 4, -6)), 0)                # what lies under a bridge
        self.assertLess(share(floor, plate(0, 0, 5, 4, 5)), O.SHARE)             # a gate at its start, open beyond

    def test_where_a_roof_begins(self):
        """249: a street of 12 yalm before the tunnel. A short stretch, or a beam over the open part, does not count."""
        way = box(0, 0, 40, 4)
        pts = O.grid(way)
        def begins(*roofs, floor=plate(0, 0, 40, 4, 0)):
            tris = [t for p in (floor, *roofs) for t in p]
            tri, h = (np.array([[p[n] for p in t] for t in tris], float) for n in (0, 1))
            return O.begins(O.covered_points(pts, O.heights_at(tri, h, pts), pts[:, 0], 0.0), pts[:, 0])
        self.assertAlmostEqual(begins(plate(12, 0, 40, 4, 5)), 12, delta=1.5)
        self.assertAlmostEqual(begins(plate(12, 0, 40, 4, 5), plate(4, 0, 6, 4, 5)), 12, delta=1.5)
        self.assertEqual(begins(plate(2, 0, 40, 4, 5)), 0)
        self.assertEqual(begins(plate(0, 0, 40, 4, 5)), 0)
        self.assertEqual(begins(plate(10, 0, 40, 4, 5), floor=plate(10, 0, 40, 4, 0)), 0)      # no models before it: not known to be open

    def test_a_way_on_from_covered_floor_is_told_apart(self):
        """173/1: in a cave the floor before the exit is under the same rock as the way. A roof that begins at the exit is not."""
        way, floor = box(20, 0, 40, 4), box(0, 0, 20, 4)
        ground = floor.buffer(0.5)
        self.assertEqual([round(v) for v in O.before(way, ground, 0.5).bounds], [10, 0, 20, 4])
        self.assertIsNone(O.before(way, box(100, 0, 120, 4), 0.5))
        frame = {'s': 1.0, 'record': {'off_x': 0.0, 'off_y': 0.0}}
        def got(cave, *roofs):
            def near(bundle, ways):
                tris = [t for p in (plate(0, 0, 40, 4, 0), *roofs) for t in p]
                return [tuple(np.array([[p[n] for p in t] for t in tris], float) for n in (0, 1)) for _ in ways]
            with tempfile.TemporaryDirectory() as tmp, mock.patch.object(O, 'triangles', near), mock.patch.object(O, 'floor_beside', return_value=0.0):
                bundle = mock.Mock(frame=lambda: frame, cache=tmp)
                first = O.shares(bundle, [(way, ground)], {}, 0.5, cave)
                self.assertEqual(O.shares(bundle, [(way, ground)], {}, 0.5, cave), first)        # and from the file
                return first
        self.assertEqual(got(True, plate(0, 0, 40, 4, 5)), [[1.0, 0.0, 1.0]])
        self.assertEqual(got(True, plate(20, 0, 40, 4, 5)), [[1.0, 0.0, 0.0]])
        self.assertEqual(got(False, plate(0, 0, 40, 4, 5)), [[1.0, 0.0]])

    def test_leaves_are_no_roof(self):
        """241, 104: a road under trees is open. Leaves and branches are the alpha-tested meshes."""
        xnh = np.array([[(0, 0, 5), (20, 0, 5), (20, -4, 5)]], float).reshape(-1, 3)
        placed = [mock.Mock(xnh=xnh, tri=np.array([[0, 1, 2]]), alpha_test=leaf) for leaf in (True, False)]
        frame = {'s': 1.0, 'record': {'off_x': 0.0, 'off_y': 0.0}}
        seen = []
        for one in placed:
            with mock.patch('tools.mapgen.extract.scene', return_value=mock.Mock(placed=[one])):
                got = O.triangles(mock.Mock(frame=lambda: frame), [box(0, 0, 20, 4)])
                seen.append(len(got[0][0]))
        self.assertEqual(seen, [0, 1])

    def test_without_models_none_are_asked_for(self):
        with mock.patch.object(O, 'MODELS', False), mock.patch('tools.mapgen.extract.scene', side_effect=AssertionError):
            self.assertIsNone(O.triangles(None, []))

    def test_the_floor_is_followed_down_a_slope(self):
        """A way that goes down 12 yalm: its own floor is nothing over it, and a roof as high as the exit is."""
        slope = plate(0, 0, 20, 4, 0, -12)
        self.assertEqual(share(slope), 0)
        self.assertGreater(share(slope, plate(0, 0, 20, 4, 3)), 0.95)

    def test_where_the_models_end_nothing_counts(self):
        self.assertEqual(share(plate(0, 0, 6, 4, 0), plate(0, 0, 6, 4, 5)), 1)
