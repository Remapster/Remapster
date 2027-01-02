"""The areas of a zone whose rooms the addon hides, from a drawing made by hand, and those in git."""
import re
import unittest

import shapely

from tools import zonedata
from tools.addon import areas
from tools.addon.pack import REPO
from tools.addon.rules import PX, UNITS, Atlas, Stop
from tools.addon.tests.test_rules import Repo, square

# In map units, 0.8 of which are a yalm: two rooms side by side with a door in the wall between them, one below the left one
# with a way in that has no door, and a balcony at the right one.
FLOORS = [(100, 100, 260, 180), (100, 180, 180, 220), (260, 120, 280, 160)]
WALLS = ['M100 100H260V180H180V220H100Z', 'M180 100V136', 'M180 144V180', 'M100 180H130', 'M150 180H180', 'M260 120H280V160H260Z']
DOOR = {'door': '_abc', 'maps': [1], 'x': 225.0, 'y': -175.0, 'z': 0.0, 'turn': 0.0, 'size': [0.5, 10.0]}


def drawing(floors=FLOORS, walls=WALLS):
    floor = ''.join(f'<rect class="rm-f-floor" x="{a * PX}" y="{b * PX}" width="{(c - a) * PX}" height="{(d - b) * PX}"/>' for a, b, c, d in floors)
    line = ''.join('<path class="rm-s-wall" d="{}"/>'.format(re.sub(r'\d+', lambda n: str(PX * int(n[0])), w)) for w in walls)
    return f'<svg xmlns="http://www.w3.org/2000/svg">{floor}{line}</svg>'


class Areas(unittest.TestCase):
    def setUp(self):
        self.repo = Repo(self)
        self.repo.zone(7, m1={}, m2={})
        for i in (1, 2):
            self.repo.drawn(7, i, square(0, 0, 512, 512))
            self.repo.text(f'zones/7/{i}/drawing.svg', drawing())

    def make(self, *doors):
        self.repo.text(f'zones/7/{zonedata.GENERATED_MOVING}', zonedata.text(zonedata.GENERATED_MOVING, 7, doors))
        rows = areas.made(self.repo.atlas(), 7)
        self.repo.text(f'zones/7/{zonedata.GENERATED_AREAS}', areas.text(self.repo.atlas(), 7))
        return rows

    def of_map(self, i=1):
        atlas = self.repo.atlas()
        return areas.for_map(atlas, atlas.maps[f'7/{i}'])

    def test_a_door_parts_two_areas(self):
        left, right = self.make(DOOR, {**DOOR, 'door': '@lif'})
        self.assertEqual([(a['map'], a['area'], a['doors']) for a in (left, right)], [(1, 1, ['_abc']), (1, 2, ['_abc'])])
        ground = [shapely.union_all([shapely.box(*r) for r in a['rooms']]) for a in (left, right)]
        has = [[g.contains(shapely.Point(x / 0.8, -y / 0.8)) for x, y in ((140, 140), (140, 200), (220, 140), (270, 140))] for g in ground]
        self.assertEqual(has, [[True, True, False, False], [False, False, True, True]])     # the balcony is of the room that it lies at

    def test_the_addon_gets_the_whole_sheet(self):
        self.make(DOOR)
        got = self.of_map()
        self.assertEqual((got['count'], got['doors']), (2, [{'door': '_abc', 'at': [180, 140], 'joins': [0, 1]}]))
        boxes = [(p['of'], shapely.box(x, y, x + w, y + h)) for p in got['parts'] for x, y, w, h in p['boxes']]
        self.assertAlmostEqual(sum(b.area for _, b in boxes), UNITS ** 2, 1)
        self.assertAlmostEqual(shapely.union_all([b for _, b in boxes]).area, UNITS ** 2, 1)
        of = {at: next(o for o, b in boxes if b.contains(shapely.Point(at)))
              for at in ((140, 140), (99.4, 140), (220, 140), (180.1, 110.1), (50, 50), (98, 140))}
        self.assertEqual(list(of.values()), [[0], [0], [1], [0, 1], [], []])        # the line around a room goes with it, one between two with both
        self.assertIsNone(self.of_map(2))                               # no door lies on it

    def test_a_door_with_a_way_around_it(self):
        self.repo.text('zones/7/1/drawing.svg', drawing(walls=[w for w in WALLS if w != 'M180 100V136']))
        rows = self.make(DOOR)
        self.assertEqual([a['doors'] for a in rows], [['_abc']])
        self.assertEqual(self.of_map()['doors'][0]['joins'], [0, 0])

    def test_what_stops_it(self):
        with self.assertRaisesRegex(Stop, '7/1: the door _abc has 0 areas'):
            self.make({**DOOR, 'x': 500.0})
        self.make(DOOR)
        self.repo.text(f'zones/7/{zonedata.GENERATED_MOVING}', zonedata.text(zonedata.GENERATED_MOVING, 7, [{**DOOR, 'door': '_new'}]))
        with self.assertRaisesRegex(Stop, 'does not go with _abc'):
            self.of_map()

    def test_those_in_git_are_of_the_newest_drawings(self):
        atlas = Atlas(REPO)
        zones = zonedata.zones(REPO, (zonedata.GENERATED_AREAS,))
        self.assertEqual(zones, [77])
        for zone in zones:
            with open(zonedata.path(zone, zonedata.GENERATED_AREAS, REPO), encoding='utf-8') as fh:
                self.assertEqual(fh.read(), areas.text(atlas, zone), f'run `python -m tools.addon.areas {zone}`')
            for m in atlas.maps.values():
                got = areas.for_map(atlas, m) if m.zone == zone else None
                self.assertTrue(got is None or all(len(p['of']) < 4 for p in got['parts']))


if __name__ == '__main__':
    unittest.main()
