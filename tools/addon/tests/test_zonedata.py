"""The files of docs/zone-data.md as git has them: written as the tools write them, with nothing in them that the note does not have."""
import os
import unittest

from tools import zonedata as D
from tools.addon.pack import REPO
from tools.gatherers.maps import community_boxes
from tools.mapgen import zonefile

PLACE = {'marker', 'map', 'x', 'y', 'z', 'position', 'source', 'old_floor', 'old_x', 'old_y'}
SAID = {'tooltip', 'layer', 'color', 'note'}
MADE = {'gatherer', 'tier', 'source', 'ref', 'entity', 'map_by'}
FIELDS = {D.MARKERS: PLACE | SAID, D.EXITS: PLACE | SAID | {'to', 'way'}, D.SEEN: {'marker', 'map', 'x', 'y', 'z', 'old_floor'},
          D.GENERATED_EXITS: PLACE - {'old_floor', 'old_x', 'old_y'} | MADE | {'to'}, D.GENERATED_MARKERS: PLACE | MADE,
          D.MOVING: {'door', 'ship', 'move', 'size', 'turn', 'under', 'seconds', 'maps', 'x', 'y', 'floors', 'round'},
          D.GENERATED_MOVING: {'door', 'maps', 'x', 'y', 'z', 'turn', 'size', 'floors'},
          D.GENERATED_AREAS: {'map', 'area', 'doors', 'rooms'}}
BOX = {'scale', 'x_offset', 'y_offset', 'x1', 'x2', 'y1', 'y2', 'z1', 'z2', 'note'}


class Files(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.maps = {z: {m['id'] for m in (zonefile.load(z, REPO) or {'maps': []})['maps']} for z in D.zones(REPO)}
        cls.files = [(z, n, D.read(z, n, REPO)) for z in cls.maps for n in D.LISTS if os.path.exists(D.path(z, n, REPO))]

    def test_one_entry_a_line(self):
        for zone, name, rows in self.files:
            with open(D.path(zone, name, REPO), encoding='utf-8') as fh:
                text = fh.read()
            self.assertEqual(text[text.index(f' "{D.LISTS[name]}": ['):], D.text(name, zone, rows).split('\n', 3)[3], (zone, name))

    def test_the_fields(self):
        for zone, name, rows in self.files:
            for e in rows:
                where = zone, name, e
                if name == D.FLOORS:
                    self.assertLessEqual(set(e), {'old_floor', 'map', 'note', 'boxes'}, where)
                    self.assertTrue(e['boxes'] and all(set(b) <= BOX for b in e['boxes']), where)
                    continue
                self.assertLessEqual(set(e), FIELDS[name], where)
                if name == D.GENERATED_AREAS:
                    self.assertTrue(e['map'] in self.maps[zone] and e['doors'] and all(w < a and s < n for w, s, a, n in e['rooms']), where)
                    continue
                if name in (D.MOVING, D.GENERATED_MOVING):
                    self.assertLessEqual(set(e.get('maps', ())), self.maps[zone], where)
                    continue
                self.assertTrue(e['map'] is None or e['map'] in self.maps[zone], where)
                if name == D.SEEN:
                    continue
                self.assertEqual('to' in e, name in (D.EXITS, D.GENERATED_EXITS), where)
                self.assertLessEqual({'exact': set('xyz'), 'calculated': set('xy'), 'not converted': {'old_floor', 'old_x', 'old_y'}}[e['position']],
                                     set(e), where)
                self.assertFalse(e['position'] == 'calculated' and 'z' in e, where)                    # nobody knows the height
                self.assertEqual(e['map'] is None and 'gatherer' not in e, e['position'] == 'not converted', where)

    def test_every_zone_is_in_the_list_once(self):
        listed = D.world_zones(REPO)
        self.assertLessEqual({z for z, *_ in self.files}, set(listed))
        with open(D.path('', D.WORLD, REPO), encoding='utf-8') as fh:
            self.assertEqual(fh.read().count('{"zone": '), len(listed))
        for zone, e in listed.items():
            self.assertLessEqual(set(e), {'zone', 'name', 'same_as', 'theme', 'region'})
            if 'same_as' in e:                                          # it has the markers of the other, and none of its own
                self.assertIn(e['same_as'], listed)
                self.assertEqual(D.placed(zone, REPO), [])

    def test_the_community_boxes_are_of_maps_that_are_there(self):
        for zone, boxes in community_boxes().items():
            self.assertLessEqual({i for i, _ in boxes}, {m['id'] for m in zonefile.load(zone, REPO)['maps']}, zone)
