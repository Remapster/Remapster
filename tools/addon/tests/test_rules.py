"""The rules on small made-up zones, one case each, and over all zones git has."""
import json
import math
import os
import tempfile
import unittest

from tools import zonedata
from tools.addon import pack
from tools.addon.pack import REPO
from tools.addon.rules import Atlas, Stop


def square(x0, y0, x1, y1, level=0, theme=''):
    """A map.svg with this floor."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:rm="urn:rm"><rm:mapgen theme="{theme}"/><g id="terrain.gen.walkable-L{level}">'
            f'<path d="M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z"/></g>'
            '<g id="terrain.gen.context"><path d="M0,0 L512,0 L512,512 L0,512 Z"/></g></svg>')


def mark(kind, u, v, zone=None, to=None, on=1, off=(0, 0), **more):
    """An entry at units u, v of map `on`, whose frame is one of Repo.drawn's."""
    return {'marker': kind, 'map': on, 'x': (u + off[0]) / 0.8, 'y': -(v + off[1]) / 0.8, 'position': 'calculated',
            **({'to': {'zone': zone, **({'map': to} if to is not None else {})}} if zone is not None else {}), **more}


def label(i, x, y, zone):
    return {'id': i, 'type': 'exit', 'anchor': {'map': [x, y]}, 'link': {'zone': zone}}


class Repo:
    """A repository with only what the rules read."""

    def __init__(self, test):
        folder = tempfile.TemporaryDirectory()
        test.addCleanup(folder.cleanup)
        self.root = folder.name

    def put(self, path, doc):
        self.text(path, json.dumps(doc))

    def hand(self, zone, *entries):
        for name, rows in ((zonedata.MARKERS, [e for e in entries if 'to' not in e]), (zonedata.EXITS, [e for e in entries if 'to' in e])):
            self.text(f'zones/{zone}/{name}', zonedata.text(name, zone, rows))

    def generated(self, zone, *entries):
        self.text(f'zones/{zone}/{zonedata.GENERATED_EXITS}',
                  zonedata.text(zonedata.GENERATED_EXITS, zone, [{'gatherer': 'zonelines', 'ref': '', **e} for e in entries]))

    def zone(self, zone, name='Z', **maps):
        """maps: m1={...} is map 1 with the marks of its entry."""
        self.put(f'zones/{zone}/zone.json', {'zone': zone, 'name': name, 'type': 'city', 'maps': [
            {'id': int(k[1:]), 'name': None, 'remapster': None, **v} for k, v in maps.items()]})

    def drawn(self, zone, i, at, off=(0, 0), labels=()):
        """A finished map at 0.8 units a yalm, with its floor."""
        self.put(f'zones/{zone}/{i}/frame.json', {
            'map': f'{zone}/{i}', 's': 0.8, 'remapster_map': None, 'record': {'scale': 4, 'off_x': off[0], 'off_y': off[1]},
            'bounds': {'margin_yalm': 16, 'x': [off[0] / 0.8 - 16, (512 + off[0]) / 0.8 + 16],
                       'n': [-(512 + off[1]) / 0.8 - 16, -off[1] / 0.8 + 16]}})
        self.text(f'zones/{zone}/{i}/map.svg', at)
        self.put(f'zones/{zone}/{i}/labels.json', {'units': 'px', 'labels': list(labels)})

    def text(self, path, text):
        path = os.path.join(self.root, path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(text)

    def atlas(self):
        return Atlas(self.root)


ALL = square(0, 0, 512, 512)


def spots(atlas, key):
    return [(p.doc['marker'], round(p.x), round(p.y)) for p in atlas.maps[key].markers]


class Markers(unittest.TestCase):
    def setUp(self):
        self.repo = Repo(self)

    def test_a_marker_goes_to_its_map_by_way_of_the_world(self):
        self.repo.hand(7, mark('inn', 100, 200, on=5), mark('inn', 10, 20, on=1), mark('pit', 3, 4, on=6))
        self.repo.zone(7, m1={}, m5={}, m6={})
        self.repo.drawn(7, 1, ALL)
        self.repo.drawn(7, 5, ALL, off=(-20, -130))
        a = self.repo.atlas()
        self.assertEqual([spots(a, k) for k in ('7/1', '7/5', '7/6')], [[('inn', 10, 20)], [('inn', 120, 330)], []])     # 7/6 is not drawn

    def test_a_marker_without_a_map_is_reported(self):
        self.repo.hand(7, {'marker': 'inn', 'map': None, 'position': 'not converted', 'old_floor': 2, 'old_x': 4, 'old_y': 4}, mark('inn', 4, 4))
        self.repo.zone(7, m1={})
        self.assertEqual(dict(self.repo.atlas().notes), {'markers without a map': ['zone 7: 1']})

    def test_a_marker_on_an_empty_map_is_reported(self):
        self.repo.hand(7, mark('inn', 4, 4))
        self.repo.zone(7, m1={'empty': True})
        self.assertEqual(dict(self.repo.atlas().notes), {'markers on a map that nobody draws, as it is empty': ['zone 7: 1']})

    def test_generated_markers_only_where_no_hand_placed_one_is(self):
        self.repo.hand(7, mark('zone_1', 100, 100, 8))
        self.repo.zone(7, m1={})
        self.repo.drawn(7, 1, ALL)
        self.repo.generated(7, mark('zone', 125, 100, 8), mark('zone', 240, 240, 9), mark('zone', 250, 100, 8), mark('zone', 1, 1, 9, on=None))
        self.assertEqual(spots(self.repo.atlas(), '7/1'), [('zone_1', 100, 100), ('zone', 250, 100), ('zone', 240, 240)])


class Stops(unittest.TestCase):
    """What no rule covers ends the build."""

    def stops(self, why, **maps):
        self.repo.zone(7, **maps)
        with self.assertRaisesRegex(Stop, why):
            self.repo.atlas()

    def setUp(self):
        self.repo = Repo(self)

    def test_links(self):
        self.stops('has an old floor of its own', m1={}, m2={'remapster': 1, 'part_of': '7/1'})
        self.stops('but that is no drawn map', m1={'same_as': '7/2'}, m2={'part_of': '7/3'}, m3={})
        self.stops('but that is no drawn map', m1={'same_as': '7/4'})

    def test_a_map_of_an_old_floor_that_looks_like_another(self):
        self.repo.zone(7, m1={}, m2={'remapster': 1, 'same_as': '7/1'})
        self.assertEqual(self.repo.atlas().maps['7/2'].home, '7/1')
        self.repo.hand(7, mark('inn', 4, 4, on=2))                 # nobody would see it there
        self.stops('inn is on map 2, .*or not drawn there', m1={}, m2={'remapster': 1, 'same_as': '7/1'})

    def test_a_map_that_is_not_there_or_drawn_elsewhere(self):
        self.repo.hand(7, mark('inn', 4, 4, on=2))
        self.stops('inn is on map 2, which the zone does not have', m1={})
        self.stops('inn is on map 2, .*or not drawn there', m1={}, m2={'part_of': '7/1'})

    def test_a_marker_off_its_map(self):
        self.repo.hand(7, mark('inn', 600, 4))
        self.repo.drawn(7, 1, ALL)
        self.stops('7/1: inn at .* is off the map, at 600.0, 4.0 units', m1={})

    def test_a_frame_that_does_not_agree_with_its_bounds(self):
        self.repo.drawn(7, 1, square(0, 0, 9, 9))
        path = 'zones/7/1/frame.json'
        with open(os.path.join(self.repo.root, path)) as fh:
            doc = json.load(fh)
        doc['bounds']['x'][0] -= 1
        self.repo.put(path, doc)
        self.stops('does not agree with itself', m1={})

    def test_a_home_point_off_the_drawn_floor(self):
        self.repo.hand(7, mark('homepoint_1', 110, 10))
        self.repo.zone(7, m1={})
        self.repo.drawn(7, 1, square(0, 0, 105, 100))
        off, *where = pack.check_frame(self.repo.atlas())[1]
        self.assertEqual((round(off, 6), *where), (20, '7/1', 'homepoint_1'))
        self.repo.drawn(7, 1, square(0, 0, 105, 100, level=1))
        self.assertEqual(round(pack.check_frame(self.repo.atlas())[1][0], 6), 20)
        self.repo.drawn(7, 1, square(0, 0, 100, 100))
        with self.assertRaisesRegex(Stop, 'homepoint_1 is 40 px off'):
            pack.check_frame(self.repo.atlas())


class Exits(unittest.TestCase):
    def setUp(self):
        self.repo = Repo(self)
        self.repo.zone(7, m1={})
        self.repo.drawn(7, 1, ALL)
        self.repo.zone(8, m3={}, m4={})

    def exits(self, labels, hidden=()):
        a = self.repo.atlas()
        got = a.exits(a.maps['7/1'], labels, {x['id']: x['id'] for x in labels if x['id'] not in hidden})
        return [(e['label'], e['kind'], round(e['x']), e['zone'], e['map']) for e in got]

    def test_a_label_takes_the_place_of_the_icon_and_its_target(self):
        self.repo.hand(7, mark('zone_1', 100, 100, 8, 4), mark('zone_2', 400, 100, 8, 3), mark('ferry', 105, 100, 8, 3))
        self.assertEqual(self.exits([label('west', 600, 400, 8)]),
                         [('west', None, 150, 8, 4), (None, 'zone_2', 400, 8, 3), (None, 'ferry', 105, 8, 3)])
        self.assertEqual(self.exits([label('west', 600, 400, 8)], hidden=['west'])[0], (None, 'zone_1', 150, 8, 4))

    def test_a_label_with_only_the_number_of_the_zone(self):
        self.assertEqual(self.exits([{**label('west', 600, 400, 8), 'link': 8}]), [('west', None, 150, 8, None)])

    def test_a_label_with_the_name_of_the_zone(self):
        with self.assertRaisesRegex(Stop, '7/1: the link of west, east '):
            self.exits([{**label(i, 600, 400, 8), 'link': link} for i, link in (('west', 'Old Town'), ('mid', 8), ('east', {'zone': '8'}))])

    def test_one_label_for_two_ways_to_the_same_map(self):
        self.repo.hand(7, mark('zone_1', 100, 100, 8, 3), mark('zone_2', 125, 100, 8, 3))
        self.assertEqual(self.exits([label('both', 400, 400, 8)]), [('both', None, 100, 8, 3)])
        self.repo.hand(7, mark('zone_1', 100, 100, 8, 3), mark('zone_2', 125, 100, 8, 4))
        self.assertEqual(len(self.exits([label('both', 400, 400, 8)])), 2)

    def test_a_label_takes_the_place_of_a_ferry(self):
        self.repo.hand(7, mark('ferry', 100, 100, 8), mark('maw_past_left', 100, 110, 8))
        self.repo.zone(8, m0={})
        self.assertEqual(self.exits([label('exit.ferry:there', 540, 400, 8)]),
                         [('exit.ferry:there', None, 135, 8, 0), (None, 'maw_past_left', 100, 8, 0)])

    def test_an_exit_far_from_the_drawn_floor_is_left_out(self):
        # units: the floor ends at 100, so one icon is 30 beside it and the other 34
        self.repo.hand(7, mark('ferry', 130, 50, 8), mark('ferry', 134, 50, 9))
        self.repo.drawn(7, 1, square(0, 0, 100, 100))
        self.assertEqual(self.exits([]), [(None, 'ferry', 130, 8, None)])

    def test_an_exit_in_water_that_people_wade_through(self):
        # units: the floor ends at 100, the water at 300: one icon is in it, the other 50 beyond it
        floor, water = square(0, 0, 100, 100)[:-6], '<g id="water.gen.fill"><path d="M100,0 L300,0 L300,100 L100,100 Z"/></g></svg>'
        self.repo.hand(7, mark('protocrystal', 200, 50, 7, 1), mark('zone', 350, 50, 9))
        for wade, out in ((True, [(None, 'protocrystal', 200, 7, 1)]), (False, [])):
            self.repo.zone(7, m1={'wade': wade})
            self.repo.drawn(7, 1, floor + water)
            self.assertEqual([(e['label'], e['kind'], round(e['x']), e['zone'], e['map']) for e in self.repo.atlas().exits(self.repo.atlas().maps['7/1'], [], {})], out)

    def test_a_label_far_from_its_zone_line_still_stands_for_it(self):
        # as Port Bastok: the label and the hand-placed icon at the end of the road, the generated marker on the line
        self.repo.hand(7, mark('zone', 100, 400, 8))
        self.repo.generated(7, mark('zone', 100, 100, 8, ref='z6k2->8/z6k1'))
        self.assertEqual(self.exits([label('exit.zone_line:z6k2', 400, 1500, 8)]), [('exit.zone_line:z6k2', None, 100, 8, None)])

    def test_the_target_map_by_the_way_back(self):
        self.repo.hand(7, mark('zone', 100, 100, 8))
        self.repo.hand(8, mark('zone', 1, 1, 7, on=4), mark('zone', 1, 1, 7, 2, on=3))      # the other leads to another map
        self.assertEqual(self.exits([]), [(None, 'zone', 100, 8, 4)])
        self.repo.hand(8, mark('zone', 1, 1, 7, on=3), mark('zone', 1, 1, 7, on=4))
        self.assertEqual(self.exits([]), [(None, 'zone', 100, 8, None)])      # two ways back: not known

    def test_a_target_that_only_the_old_addon_has(self):
        self.repo.zone(8, m3={})
        self.repo.hand(7, {**mark('zone', 100, 100), 'to': {'zone': 8, 'old_floor': 2}})
        self.assertEqual(self.exits([]), [(None, 'zone', 100, 8, None)])

    def test_a_zone_that_looks_like_another(self):
        self.repo.hand(7, mark('zone', 100, 100, 9))
        self.repo.hand(8, mark('zone', 1, 1, 7, on=4))
        self.repo.zone(9, m3={'same_as': '8/3'}, m4={'same_as': '8/4'})
        self.assertEqual(self.exits([]), [(None, 'zone', 100, 9, 4)])


class AllZones(unittest.TestCase):
    """What git has, through every rule. A new case that no rule covers fails here before it stops a build."""

    @classmethod
    def setUpClass(cls):
        cls.atlas = Atlas(REPO)

    def test_every_map_has_its_exits(self):
        for m in (m for m in self.atlas.maps.values() if m.frame):
            labels = m.read('labels.json')['labels']
            out = self.atlas.exits(m, labels, {a['id']: a['id'] for a in labels})
            self.assertEqual({e['label'] for e in out if e['label']}, {a['id'] for a in labels if a.get('link')}, m.key)
            self.assertTrue(all(e['label'] or e['kind'] for e in out), m.key)

    def test_exits_that_were_once_left_out(self):
        self.atlas.notes.clear()
        out = {k: [(e['kind'], e['zone']) for e in self.atlas.exits(self.atlas.maps[k], [], {})] for k in ('211/0', '249/0', '261/0')}
        self.assertIn(('protocrystal', 211), out['211/0'])          # in the shallow water
        self.assertLessEqual({('ferry', 248), ('ferry', 50)}, set(out['249/0']))
        self.assertIn(('zone_to_2', 268), out['261/0'])             # where the warp out of Sih Gates ends, no longer in the margin

    def test_every_exit_leads_to_a_map_that_is_there(self):
        for zone, entries in self.atlas.hand.items():
            for e in entries:
                if zonedata.is_exit(e) and (i := self.atlas.target(zone, e['map'], e['to'])) is not None:
                    self.assertIn(f'{e["to"]["zone"]}/{i}', self.atlas.maps, (zone, e))

    def test_the_two_maps_of_one_old_picture_in_psoxja(self):
        on = lambda i: [e['marker'] for e in self.atlas.hand[9] if e['map'] == i]
        self.assertEqual((on(8), on(9)), (['zone_6'], ['map_hh', 'map_hh', 'map_ii', 'map_ii', 'map_jj', 'map_kk']))

    def test_maps_that_look_the_same(self):
        # zones whose maps are all those of one other zone; a room that is another zone's, or a copy of a room, makes no such zone
        of = {z: {(m['same_as'].split('/')[0] if m.get('same_as') and not m.get('frame') else None) for m in doc['maps']} for z, doc in self.atlas.zones.items()}
        same = [m for m in self.atlas.maps.values() if len(of[m.zone]) == 1 and None not in of[m.zone]]
        homes = {133: 275, 189: 275, 221: 220, 227: 220, 228: 220, 47: 46, 59: 58, 224: 223, 225: 223, 226: 223}
        self.assertEqual({m.zone for m in same}, set(homes))
        self.assertTrue(all(m.home == f'{homes[m.zone]}/{m.id}' for m in same))
        for zone, home in homes.items():                           # every deck, not only the first
            self.assertEqual([m['id'] for m in self.atlas.zones[zone]['maps']], [m['id'] for m in self.atlas.zones[home]['maps']])

    def test_the_common_frame(self):
        """Lifts, whose place in the world mapgen has from the game, against the letters somebody put on the pictures of the old
        addon: those have the frames of the drawn maps."""
        lifts = {'9/4': {'@097': 'map_c', '@098': 'map_d', '@09a': 'map_e', '@099': 'map_f'}, '9/15': {'@096': 'map_n', '@095': 'map_o'}}
        for key, letters in lifts.items():
            m = self.atlas.maps[key]
            at = {f['properties']['rid']: f['properties']['world'] for f in m.read('features.geojson')['features']
                  if f['properties']['kind'] == 'lift'}
            for rid, letter in letters.items():
                p, = (p for p in m.markers if p.doc['marker'] == letter)
                self.assertLess(4 * math.dist(m.frame.units(*at[rid][:2]), (p.x, p.y)), 24, letter)
        self.assertGreater(pack.check_frame(self.atlas)[0], 80)
