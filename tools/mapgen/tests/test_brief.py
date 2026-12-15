"""brief.py's attempt-4 helpers: floor behind doors."""
import unittest

from shapely.geometry import box

from tools.mapgen import brief as B
from tools.mapgen.bundle import feature


def walk(i, g, level=0, piece=0):
    return feature(f'walkable.{level}.{i}', 'walkable', g, level=level, piece=piece)


class BehindDoorsTests(unittest.TestCase):
    FEATS = [walk('a', box(0, 0, 100, 40), piece=0),          # the street
             walk('b', box(0, 45, 10, 60), piece=1),          # a back passage behind a door
             walk('c', box(50, 45, 60, 60), piece=2),         # the same size, no door near it
             walk('d', box(80, 45, 82, 47), piece=3),         # by a door, too small
             walk('e', box(0, 45, 10, 60), level=1, piece=4)]  # an upper level
    DOORS = [feature('door.1', 'door', box(4, 40, 6, 45)), feature('door.2', 'door', box(80, 40, 82, 45))]

    def test_only_door_pieces_over_the_area(self):
        got = B.behind_doors(self.FEATS, self.DOORS, 1.0)
        self.assertEqual([k for k, _, _, _ in got], [1])
        self.assertEqual(got[0][1], 150.0)

    def test_no_doors_or_one_piece(self):
        self.assertEqual(B.behind_doors(self.FEATS, [], 1.0), [])
        self.assertEqual(B.behind_doors(self.FEATS[:1], self.DOORS, 1.0), [])


class RoomsTests(unittest.TestCase):
    TRIM = {'layers': [{'name': 'ground', 'target': [{'source': 'main'}, {'source': 'sub'}],
                        'exclude': [{'source': 'sa458'}]},
                       {'name': 'upper', 'target': [{'source': 'main'}, {'source': 'sa458'}]}]}

    def test_sub_layer(self):
        self.assertEqual(B.sub_layer(self.TRIM, 457), 'ground')
        self.assertEqual(B.sub_layer(self.TRIM, 458), 'upper')
        self.assertIsNone(B.sub_layer(None, 457))
        self.assertIsNone(B.sub_layer({'layers': [{'name': 'x', 'target': [{'source': 'main'}]}]}, 457))

    def test_near_ids(self):
        doors = [feature('door.1', 'door', box(4, 40, 6, 45), rid='_1'), feature('door.2', 'door', box(80, 40, 82, 45),
                                                                                 rid='_2')]
        self.assertEqual(B.near_ids(box(0, 45.5, 10, 60), doors, 1.0), ['_1'])
        self.assertEqual(B.near_ids(box(0, 47, 10, 60), doors, 1.0), [])


if __name__ == '__main__':
    unittest.main()
