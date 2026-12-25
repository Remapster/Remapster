"""The levels of a zone by the heights of its maps (levels.py, SPEC 43)."""
import json
import os
import tempfile
import unittest

import numpy as np

from tools.mapgen import imgio, levels as L
from tools.mapgen.bundle import Bundle
from tools.mapgen.tests import soup


def floor(height, x=(0, 10), n=(0, 10)):
    """A level floor over these squares."""
    squares = [(a, b) for a in range(*x) for b in range(*n)]
    return L.Floor(np.full(len(squares), float(height)), dict.fromkeys(squares, float(height)))


class Propose(unittest.TestCase):
    def test_storeys_over_each_other_the_lowest_first(self):
        self.assertEqual(L.propose({1: floor(0), 2: floor(16), 3: floor(-24)}), ({3: 0, 1: 1, 2: 2}, None))

    def test_maps_side_by_side_at_one_height_share_a_level(self):
        got, _ = L.propose({1: floor(0), 5: floor(3, x=(20, 30)), 2: floor(16)})
        self.assertEqual(got, {1: 0, 5: 0, 2: 1})

    def test_a_zone_that_only_slopes_has_one(self):
        self.assertEqual(L.propose({1: floor(0), 2: floor(30, x=(20, 30))}), ({1: 0, 2: 0}, None))

    def test_no_guess_between_one_and_two(self):
        got, why = L.propose({1: floor(0), 2: floor(6), 3: floor(20)})
        self.assertIsNone(got)
        self.assertRegex(why, r'maps 1 and 2 are 6\.0 yalm apart')

    def test_no_guess_for_two_over_each_other_at_one_height(self):
        a = floor(0)
        half = {c: (12.0 if c[0] < 5 else -12.0) for c in a.cells}
        got, why = L.propose({1: a, 2: L.Floor(np.array([0.0]), {c: 12.0 for c in half})})
        self.assertIsNone(got)
        self.assertIn('one over the other', why)

    def test_no_guess_for_small_steps_that_add_up(self):
        got, why = L.propose({1: floor(0), 2: floor(4), 3: floor(8), 4: floor(30)})
        self.assertIsNone(got)
        self.assertRegex(why, r'maps 1 and 3 are 8\.0 yalm apart with others between')

    def test_no_guess_where_the_higher_map_lies_under_the_other(self):
        a, b = floor(0), floor(16)
        got, why = L.propose({1: a, 2: L.Floor(b.heights, {c: a.cells[c] - 16 for c in a.cells})})
        self.assertIsNone(got)
        self.assertIn('lies under map 1', why)

    def test_a_shared_stair_is_no_storey(self):
        self.assertIsNone(L.over(floor(0, x=(0, 100)), floor(16, x=(99, 199))))


class Zone(unittest.TestCase):
    def setUp(self):
        self.repo = self.enterContext(tempfile.TemporaryDirectory())

    def zone(self, heights, **more):
        """Zone 900 with maps at these heights; None is a map without height maps."""
        folder = os.path.join(self.repo, 'zones', '900')
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, 'zone.json'), 'w') as fh:
            json.dump({'format': 'remapster-zone/1', 'zone': 900, 'name': 'Zone', 'maps': [{'id': i} for i in heights], **more}, fh)
        for i, h in heights.items():
            if h is not None:
                b = Bundle(f'900/{i}', self.repo)
                b.write_json(soup.frame(), 'frame.json')
                grid = np.full((256, 256), np.nan, np.float32)
                grid[40:120, 40:120] = h
                imgio.write_height(b.zone, 'heightmap.L0', grid, {'level': 0})
        return L.of_zone(900, self.repo)

    def test_from_the_height_maps(self):
        got = self.zone({1: 0, 2: 16})
        self.assertEqual((got.maps, got.count, got.why, got.heights[2]), ({1: 0, 2: 1}, 2, None, (16.0, 16.0, 16.0)))
        self.assertIn('| 900 Zone | 2 | 2 | 1 | 16.0 | 16.0 | 16.0 |', L.table([got]))

    def test_none_until_every_map_has_its_heights(self):
        got = self.zone({1: 0, 2: 16, 3: None})
        self.assertEqual((got.maps, got.count, got.why), (None, None, 'no height maps yet of 3'))

    def test_the_editors_go_first(self):
        got = self.zone({1: 0, 2: 6, 3: None}, levels=[[2], [1, 3]])
        self.assertEqual((got.maps, got.count), ({2: 0, 1: 1, 3: 1}, 2))

    def test_what_is_wrong_in_the_editors_levels_is_said(self):
        for levels, why in (([[1], [1, 2]], 'names twice 1'), ([[1]], 'has no 2'), ([[1], [2, 7]], 'names a map there is not: 7')):
            got = self.zone({1: 0, 2: 16}, levels=levels)
            self.assertIsNone(got.maps)
            self.assertIn(why, got.why)


if __name__ == '__main__':
    unittest.main()
