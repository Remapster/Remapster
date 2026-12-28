"""Doors of a made-up zone, on made-up heightmaps of 512 px: one pixel is one map unit, and a yalm at scale 5."""
import json
import math
import os
import tempfile
import unittest

import numpy as np

from tools import zonedata
from tools.gatherers import moving
from tools.gatherers.dat import RidBox
from tools.mapgen import imgio


def box(name='_abc', x=0, height=-10, north=0, turn=0.0, size=(10, 4, 40)):
    return RidBox(7, name, '', x, height, north, turn, size)


class Client:
    tables_date = '2026-01-01'

    def __init__(self, *boxes):
        self.boxes = boxes

    def rid_boxes(self, zone):
        return self.boxes


class Moving(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.repo = folder.name

    def map(self, i, level=0, height=10.0, **floor):
        """A map whose middle is the zone's, with floor at `height` yalms in the given slices of its pixels."""
        folder = os.path.join(self.repo, 'zones', '7', str(i))
        os.makedirs(folder, exist_ok=True)
        h = np.full((512, 512), np.nan, np.float32)
        h[floor.get('rows', slice(None)), floor.get('columns', slice(None))] = height
        imgio.write_height(folder, f'heightmap.L{level}', h, {}, (0.0, 51.0))
        with open(os.path.join(folder, 'frame.json'), 'w', encoding='utf-8') as fh:
            json.dump({'record': {'scale': 5, 'off_x': -256, 'off_y': -256}}, fh)

    def under(self, b):
        return sorted(moving.Floors(7, self.repo).under(b))

    def test_the_floor_has_the_height_of_the_box(self):
        self.map(1)
        self.map(2, height=20)
        self.map(3, height=20)
        self.map(3, level=1, height=13)
        self.assertEqual(self.under(box()), [1, 3])
        self.assertEqual(self.under(box(height=-15, size=(10, 10, 40))), [1, 2, 3])         # a lift

    def test_the_floor_is_beside_the_box(self):
        self.map(1, columns=slice(256 + 6, None))
        self.map(2, columns=slice(256 + 9, None))
        self.map(3, rows=slice(0, 256 - 18))
        self.map(4, rows=slice(256 + 23, None))
        self.assertEqual(self.under(box()), [1, 3])

    def test_a_touch_of_floor_is_not_enough(self):
        self.map(1, columns=slice(256 + 6, 257 + 6))                          # 1 of 15 yalms
        self.map(2, columns=slice(256 + 6, 257 + 6), rows=slice(256, None))   # and half as long
        self.assertEqual(self.under(box()), [1])

    def test_the_box_is_turned_clockwise(self):
        self.map(1, rows=slice(0, 226), columns=slice(286, None))              # the north-east corner
        long = box(size=(10, 4, 120))
        self.assertEqual(self.under(long), [])
        self.assertEqual(self.under(box(size=long.size, turn=math.pi / 4)), [1])
        self.assertEqual(self.under(box(size=long.size, turn=-math.pi / 4)), [])

    def test_a_box_at_the_edge_and_beyond_it(self):
        self.map(1)
        self.assertEqual(self.under(box(x=254)), [1])
        self.assertEqual(self.under(box(x=400)), [])
        self.assertEqual(self.under(box(x=-400, north=400)), [])

    def test_where_one_gets_on_a_lift(self):
        lift = box('@abc', height=-15, size=(10, 40, 10))
        self.map(1, rows=slice(0, 256), height=4)
        self.map(1, level=1, rows=slice(256, None), height=20)
        self.map(1, level=2, rows=slice(249, 250), columns=slice(249, 256), height=12)                  # a step
        self.map(2, height=20)
        self.map(2, level=1, rows=slice(251, 261), columns=slice(251, 261), height=1)                   # the bottom of the shaft
        self.assertEqual(moving.entry(lift, moving.Floors(7, self.repo).under(lift))['floors'], {'1': [-20, -4], '2': [-20]})

    def test_the_entries(self):
        self.map(1)
        client = Client(box('z7e1'), box('_abd'), box(x=1.23456), box('@abc', x=900), box('@abd'))

        def made(*parts):
            with open(zonedata.path(7, zonedata.MOVING, self.repo), 'w', encoding='utf-8') as fh:
                fh.write(zonedata.text(zonedata.MOVING, 7, parts))
            return moving.made(client, 7, self.repo)
        self.assertEqual(made({'door': '_abc'}), [{'door': '_abc', 'maps': [1], 'x': 1.235, 'y': 0, 'z': -10, 'turn': 0, 'size': [10, 40]}])
        self.assertEqual({k: v for k, v in made({'door': '@abc', 'maps': [1]})[0].items() if k in ('maps', 'floors')}, {'maps': [], 'floors': {}})
        self.assertEqual(made({'door': '@abd'})[0]['floors'], {'1': [-10]})
        self.assertEqual(made({'ship': 'ferry'}), [])
        with self.assertRaisesRegex(SystemExit, 'zone 7: @abc lies on no drawn map'):
            made({'door': '@abc'})
        with self.assertRaisesRegex(SystemExit, 'zone 7: the game\'s files have no _abe'):
            made({'door': '_abe'})


if __name__ == '__main__':
    unittest.main()
