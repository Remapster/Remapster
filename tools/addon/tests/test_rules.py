"""The rules on small made-up zones, one case each, and over all zones git has."""
import json
import math
import os
import tempfile
import unittest

from tools.addon import pack
from tools.addon.pack import REPO
from tools.addon.rules import GENERATED, OLD_ZONES, Atlas, Stop


def square(x0, y0, x1, y1):
    return {'features': [{'geometry': {'type': 'Polygon', 'coordinates': [[[x0, y0], [x1, y0], [x1, y1], [x0, y1], [x0, y0]]]},
                          'properties': {'kind': 'walkable'}}]}


def mark(kind, x, y, zone=None, to=None, **more):
    return {'marker': kind, 'x': x, 'y': y, **({'click': 'transition', 'zone': zone} if zone is not None else {}),
            **({'map': to} if to else {}), **more}


def floor(*markers, bg='a.png', **more):
    return {'bg': bg, 'width': 2048, 'height': 2048, 'markers': list(markers), **more}


def label(i, x, y, zone):
    return {'id': i, 'type': 'exit', 'anchor': {'map': [x, y]}, 'link': {'zone': zone}}


class Repo:
    """A repository with only what the rules read."""

    def __init__(self, test):
        folder = tempfile.TemporaryDirectory()
        test.addCleanup(folder.cleanup)
        self.root = folder.name

    def put(self, path, doc):
        path = os.path.join(self.root, path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as fh:
            json.dump(doc, fh)

    def old(self, zone, *floors, **more):
        self.put(f'{OLD_ZONES}/{zone}.json', {'maps': list(floors), **more})

    def zone(self, zone, name='Z', **maps):
        """maps: m1=3 is map 1, old floor 3; m1={...} are the marks of its entry."""
        self.put(f'zones/{zone}/zone.json', {'zone': zone, 'name': name, 'type': 'city', 'maps': [
            {'id': int(k[1:]), 'name': None, **({'remapster': None, **v} if isinstance(v, dict) else {'remapster': v})} for k, v in maps.items()]})

    def drawn(self, zone, i, at, old=1, off=(0, 0), labels=()):
        """A finished map at 0.8 units a yalm, with its floor."""
        self.put(f'zones/{zone}/{i}/frame.json', {
            'map': f'{zone}/{i}', 's': 0.8, 'remapster_map': old, 'record': {'scale': 4, 'off_x': off[0], 'off_y': off[1]},
            'bounds': {'margin_yalm': 16, 'x': [off[0] / 0.8 - 16, (512 + off[0]) / 0.8 + 16],
                       'n': [-(512 + off[1]) / 0.8 - 16, -off[1] / 0.8 + 16]}})
        self.put(f'zones/{zone}/{i}/walkable.geojson', at)
        self.put(f'zones/{zone}/{i}/labels.json', {'units': 'px', 'labels': list(labels)})

    def text(self, path, text):
        path = os.path.join(self.root, path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(text)

    def atlas(self):
        return Atlas(self.root)


def spots(atlas, key):
    return [(p.doc['marker'], round(p.x), round(p.y)) for p in atlas.maps[key].markers]


class Markers(unittest.TestCase):
    def setUp(self):
        self.repo = Repo(self)

    def test_a_marker_goes_to_the_map_linked_to_its_floor(self):
        self.repo.old(7, floor(mark('inn', 400, 800)), floor(mark('inn', 40, 80), bg='b.png'))
        self.repo.zone(7, m1=2, m5=1, m6=None)
        a = self.repo.atlas()
        self.assertEqual([spots(a, k) for k in ('7/1', '7/5', '7/6')], [[('inn', 10, 20)], [('inn', 100, 200)], []])

    def test_two_maps_with_one_floor_get_the_markers_on_their_drawn_floor(self):
        self.repo.old(7, floor(mark('inn', 40, 40), mark('pit', 1200, 1200), mark('mute', 1600, 40)))
        self.repo.zone(7, m1=1, m2=1)
        self.repo.drawn(7, 1, square(0, 0, 100, 100))
        a = self.repo.atlas()
        self.assertEqual(a.maps['7/1'].markers, [])                     # the other map is not drawn: nobody can say
        self.assertEqual(sum('wait' in what for what in a.notes), 1)
        self.repo.drawn(7, 2, square(200, 200, 400, 400))
        a = self.repo.atlas()
        self.assertEqual([spots(a, '7/1'), spots(a, '7/2')], [[('inn', 10, 10)], [('pit', 300, 300)]])
        (left,), = a.notes.values()
        self.assertIn('mute at 1600, 40 (0)', left)

    def test_a_floor_with_its_own_transform_goes_by_way_of_the_world(self):
        self.repo.old(7, floor(mark('inn', 400, 400), bounds=[{'scale': 0.4, 'x_offset': 0, 'y_offset': 50}]))
        self.repo.zone(7, m1=1)
        self.repo.drawn(7, 1, square(0, 0, 512, 512), off=(-20, -130))
        # on the picture u = 0.8 east, v = 100 - 0.8 north; on the map 20 to the right and 30 down
        self.assertEqual(spots(self.repo.atlas(), '7/1'), [('inn', 120, 130)])

    def test_two_floors_with_one_picture_share_its_transform_and_its_markers(self):
        # as zone 205, floors 7 and 8: both show 205_7.png, and floor 7 holds what stands on the map of floor 8
        box = {'scale': 0.4, 'x_offset': 0, 'y_offset': 0}
        self.repo.old(7, floor(mark('inn', 40, 40), mark('pit', 1200, 1200), bounds=[box]), floor(mark('inn', 40, 40)))
        self.repo.zone(7, m1=1, m2=2)
        self.repo.drawn(7, 1, square(0, 50, 100, 150), off=(0, -90))
        self.repo.drawn(7, 2, square(200, 200, 400, 400), old=2)
        a = self.repo.atlas()
        self.assertEqual([spots(a, '7/1'), spots(a, '7/2')], [[('inn', 10, 100)], [('pit', 300, 300)]])

    def test_a_floor_no_map_answers_to_is_reported_with_its_markers(self):
        self.repo.old(7, floor(mark('inn', 4, 4)), floor(mark('inn', 4, 4), mark('pit', 4, 4), bg='b.png'), floor(mark('pit', 8, 8), bg='c.png'))
        self.repo.zone(7, m1=1, m2={'remapster': 3, 'empty': True})
        (said,), = self.repo.atlas().notes.values()
        self.assertEqual(said, 'zone 7: 2 floors with 3 markers: 2 (2), 3 (1)')

    def test_generated_markers_only_where_no_hand_placed_one_is(self):
        self.repo.old(7, floor(mark('zone_1', 400, 400, 8)))
        self.repo.zone(7, m1=1)
        self.repo.drawn(7, 1, square(0, 0, 512, 512))
        new = {'x': 1000, 'y': 1000, 'world': {'x': 300, 'y': -300}}
        self.repo.put(f'{GENERATED}/7.json', {'maps': [{'markers': [mark('zone', 500, 400, 8), {**mark('zone', 0, 0, 9), **new}]}]})
        self.assertEqual(spots(self.repo.atlas(), '7/1'), [('zone_1', 100, 100), ('zone', 240, 240)])

    def test_a_marker_without_a_place_is_reported(self):
        self.repo.old(7, floor({'marker': 'homepoint_1'}))
        self.repo.zone(7, m1=1)
        a = self.repo.atlas()
        self.assertEqual((a.maps['7/1'].markers, dict(a.notes)), ([], {'markers without a place': ['zone 7, old floor 1: homepoint_1']}))


class Stops(unittest.TestCase):
    """What no rule covers ends the build."""

    def stops(self, why, **maps):
        self.repo.zone(7, **maps)
        with self.assertRaisesRegex(Stop, why):
            self.repo.atlas()

    def setUp(self):
        self.repo = Repo(self)
        self.repo.old(7, floor())

    def test_links(self):
        self.stops('old floor 4, which the zone does not have', m1=4)
        self.stops('has an old floor of its own', m1=None, m2={'remapster': 1, 'same_as': '7/1'})
        self.stops('or that is no drawn map', m1={'same_as': '7/2'}, m2={'part_of': '7/3'}, m3=1)

    def test_transforms(self):
        boxes = [{'scale': 0.4, 'x_offset': x, 'y_offset': 0} for x in (1, 2)]
        self.repo.old(7, floor(bounds=boxes))
        self.stops('2 transforms', m1=1)

    def test_a_marker_off_its_map(self):
        self.repo.old(7, floor(mark('inn', 3000, 4)))
        self.stops('off map 7/1', m1=1)

    def test_a_picture_of_another_size(self):
        self.repo.old(7, {**floor(), 'width': 1024})
        self.stops('1024 x 2048', m1=1)

    def test_a_frame_that_does_not_agree_with_its_bounds(self):
        self.repo.drawn(7, 1, square(0, 0, 9, 9))
        path = 'zones/7/1/frame.json'
        with open(os.path.join(self.repo.root, path)) as fh:
            doc = json.load(fh)
        doc['bounds']['x'][0] -= 1
        self.repo.put(path, doc)
        self.stops('does not agree with itself', m1=1)

    def test_a_home_point_off_the_drawn_floor(self):
        self.repo.old(7, floor(mark('homepoint_1', 440, 40)))
        self.repo.zone(7, m1=1)
        self.repo.drawn(7, 1, square(0, 0, 105, 100))
        self.assertEqual(pack.check_frame(self.repo.atlas())[1], (20, '7/1', 'homepoint_1'))
        self.repo.drawn(7, 1, square(0, 0, 100, 100))
        with self.assertRaisesRegex(Stop, 'homepoint_1 is 40 px off'):
            pack.check_frame(self.repo.atlas())


class Exits(unittest.TestCase):
    def setUp(self):
        self.repo = Repo(self)

    def exits(self, labels, hidden=()):
        a = self.repo.atlas()
        got = a.exits(a.maps['7/1'], labels, {x['id']: x['id'] for x in labels if x['id'] not in hidden})
        return [(e['label'], e['kind'], round(e['x']), e['zone'], e['map']) for e in got]

    def test_a_label_takes_the_place_of_the_old_icon_and_its_target(self):
        self.repo.old(7, floor(mark('zone_1', 400, 400, 8, 2), mark('zone_2', 1600, 400, 8, 1), mark('ferry', 420, 400, 8, 1)))
        self.repo.old(8, floor(), floor(bg='b.png'))
        self.repo.zone(7, m1=1)
        self.repo.zone(8, m3=1, m4=2)
        self.assertEqual(self.exits([label('west', 600, 400, 8)]),
                         [('west', None, 150, 8, 4), (None, 'zone_2', 400, 8, 3), (None, 'ferry', 105, 8, 3)])
        self.assertEqual(self.exits([label('west', 600, 400, 8)], hidden=['west'])[0], (None, 'zone_1', 150, 8, 4))

    def test_one_label_for_two_ways_to_the_same_map(self):
        self.repo.zone(7, m1=1)
        self.repo.zone(8, m3=1, m4=2)
        self.repo.old(8, floor(), floor(bg='b.png'))
        self.repo.old(7, floor(mark('zone_1', 400, 400, 8, 1), mark('zone_2', 500, 400, 8, 1)))
        self.assertEqual(self.exits([label('both', 400, 400, 8)]), [('both', None, 100, 8, 3)])
        self.repo.old(7, floor(mark('zone_1', 400, 400, 8, 1), mark('zone_2', 500, 400, 8, 2)))
        self.assertEqual(len(self.exits([label('both', 400, 400, 8)])), 2)

    def test_a_label_takes_the_place_of_a_ferry(self):
        self.repo.old(7, floor(mark('ferry', 400, 400, 8), mark('maw_past_left', 400, 440, 8)))
        self.repo.old(8, floor())
        self.repo.zone(7, m1=1)
        self.repo.zone(8, m0=1)
        self.assertEqual(self.exits([label('exit.ferry:there', 540, 400, 8)]),
                         [('exit.ferry:there', None, 135, 8, 0), (None, 'maw_past_left', 100, 8, 0)])

    def test_an_exit_far_from_the_drawn_floor_is_left_out(self):
        # units: the floor ends at 100, so one icon is 30 beside it and the other 34
        self.repo.old(7, floor(mark('ferry', 520, 200, 8), mark('ferry', 536, 200, 9)))
        self.repo.zone(7, m1=1)
        self.repo.drawn(7, 1, square(0, 0, 100, 100))
        self.assertEqual(self.exits([]), [(None, 'ferry', 130, 8, None)])

    def test_a_label_far_from_its_zone_line_still_stands_for_it(self):
        # as Port Bastok: the label and the old icon at the end of the road, the generated marker on the line
        self.repo.old(7, floor(mark('zone', 400, 1600, 8)))
        self.repo.zone(7, m1=1)
        self.repo.put(f'{GENERATED}/7.json', {'maps': [{'markers': [mark('zone', 400, 400, 8, ref='z6k2->8/z6k1')]}]})
        self.assertEqual(self.exits([label('exit.zone_line:z6k2', 400, 1500, 8)]), [('exit.zone_line:z6k2', None, 100, 8, None)])

    def test_the_target_map_by_the_way_back(self):
        self.repo.old(7, floor(mark('zone', 400, 400, 8)))
        self.repo.old(8, floor(), floor(mark('zone', 4, 4, 7), bg='b.png'))
        self.repo.zone(7, m1=1)
        self.repo.zone(8, m3=1, m4=2)
        self.assertEqual(self.exits([]), [(None, 'zone', 100, 8, 4)])
        self.repo.old(8, floor(mark('zone', 4, 4, 7)), floor(mark('zone', 4, 4, 7), bg='b.png'))
        self.assertEqual(self.exits([]), [(None, 'zone', 100, 8, None)])      # two ways back: not known

    def test_the_target_map_where_two_share_a_floor(self):
        self.repo.old(7, floor(mark('map_a', 40, 40, 7, 1), mark('map_a', 80, 40, 7, 1), mark('zone', 1200, 1200, 8)))
        self.repo.old(8, floor(mark('zone', 40, 40, 7, 1)))
        self.repo.zone(7, m1=1, m2=1)
        self.repo.zone(8, m0=1)
        self.repo.drawn(7, 1, square(0, 0, 100, 100))
        self.repo.drawn(7, 2, square(200, 200, 400, 400))
        self.assertEqual(self.exits([]), [(None, 'map_a', 10, 7, 1), (None, 'map_a', 20, 7, 1)])
        a = self.repo.atlas()
        self.assertEqual([e['map'] for e in a.exits(a.maps['8/0'], [], {})], [2])

    def test_a_zone_that_looks_like_another(self):
        self.repo.old(7, floor(mark('zone', 400, 400, 9, 2)))
        self.repo.old(8, floor(), floor(bg='b.png'))
        self.repo.put(f'{OLD_ZONES}/9.json', {'clone': 8})
        self.repo.zone(7, m1=1)
        self.repo.zone(8, m3=1, m4=2)
        self.repo.zone(9, m3={'same_as': '8/3'}, m4={'same_as': '8/4'})
        self.assertEqual(self.exits([]), [(None, 'zone', 100, 9, 4)])


class AllZones(unittest.TestCase):
    """What git has, through every rule. A new case that no rule covers fails here before it stops a build."""

    @classmethod
    def setUpClass(cls):
        cls.atlas = Atlas(REPO)

    def test_every_map_has_its_exits(self):
        for m in self.atlas.maps.values():
            labels = m.read('labels.json')['labels'] if m.frame else []
            out = self.atlas.exits(m, labels, {a['id']: a['id'] for a in labels})
            self.assertEqual({e['label'] for e in out if e['label']}, {a['id'] for a in labels if a.get('link')}, m.key)
            self.assertTrue(all(e['label'] or e['kind'] for e in out), m.key)

    def test_no_marker_is_lost(self):
        """Each hand-placed marker is on a map, or no map answers to its floor, or its floor is one of these: pictures of two
        maps, and the home point of 205 that has no place."""
        put = {id(p.doc) for m in self.atlas.maps.values() for p in m.markers}
        lost = {(zone, n) for zone, doc in self.atlas.old.items() for n, f in enumerate(doc.get('maps', []), 1)
                if n not in self.atlas.unlinked(zone) and any(id(a) not in put for a in f.get('markers') or ())}
        self.assertLessEqual(lost, {(29, 1), (30, 1), (158, 6), (205, 1), (205, 7), (205, 8)})

    def test_the_shared_floor_of_psoxja(self):
        self.assertEqual([p.doc['marker'] for p in self.atlas.maps['9/8'].markers], ['zone_6'])
        self.assertEqual([p.doc['marker'] for p in self.atlas.maps['9/9'].markers], ['map_hh', 'map_hh', 'map_ii', 'map_ii', 'map_jj', 'map_kk'])

    def test_maps_that_look_the_same(self):
        same = [m for m in self.atlas.maps.values() if m.entry.get('same_as')]
        self.assertEqual({m.zone for m in same}, {133, 189})
        self.assertTrue(all(m.home == f'275/{m.id}' for m in same))

    def test_the_common_frame(self):
        """Lifts, whose place in the world mapgen has from the game, against the letters somebody put on the old maps: the frames of
        the old and the new maps are one."""
        lifts = {'9/4': {'@097': 'map_c', '@098': 'map_d', '@09a': 'map_e', '@099': 'map_f'}, '9/15': {'@096': 'map_n', '@095': 'map_o'}}
        for key, letters in lifts.items():
            m = self.atlas.maps[key]
            at = {f['properties']['rid']: f['properties']['world'] for f in m.read('features.geojson')['features']
                  if f['properties']['kind'] == 'lift'}
            for rid, letter in letters.items():
                p, = (p for p in m.markers if p.doc['marker'] == letter)
                self.assertLess(4 * math.dist(m.frame.units(*at[rid][:2]), (p.x, p.y)), 24, letter)
        self.assertGreater(pack.check_frame(self.atlas)[0], 80)
