"""What lies over a way past an exit (overhead.py)."""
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
