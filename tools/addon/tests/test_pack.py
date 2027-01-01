"""The files of the pack, from a map composed by hand."""
import hashlib
import io
import json
import os
import shutil
import tempfile
import unittest
from unittest import mock

import numpy as np
import zstandard
from PIL import Image

from tools import zonedata
from tools.addon import kinds, pack, paper
from tools.addon.rules import Stop
from tools.addon.tests.test_rules import Repo, label, mark, square

KINDS = '[ferry]\nicon = "boat"\nlayer = "travel"\nname = "Ferry Dock"\n[hatter]\nicon = "boat"\nlayer = "shops"\nname = "Hatter"\n'
TOKENS = {'palette': {'paper': {'value': '#c86432'}}, 'themes': {'note': 'x', 'default': {}, 'past': {'tint': [[0.5, 0, 0, 0], [0, 0.5, 0, 0], [0, 0, 0.5, 0.1]]}}}
SVG = '<svg xmlns="http://www.w3.org/2000/svg" data-format="2"/>\n'


def text(i, cls='rm-mt-exit'):
    return {'id': i, 'class': cls, 'anchor': 'middle', 'rotate': 0.0, 'opacity': 1.0, 'on_tint': False, 'style': {}, 'lines': []}


class Pack(unittest.TestCase):
    def setUp(self):
        self.repo = Repo(self)
        at = {'off': (-3, 4)}
        self.repo.hand(7, mark('zone', 100, 100, 8, **at), mark('hatter', 10, 20.25, **at), mark('chest', 11, 20.25, **at), mark('ferry', 20, 30, 6, **at))
        self.repo.zone(7, m1={}, m2={'part_of': '7/1'}, m3={})
        self.repo.zone(9, m1={'same_as': '7/1'})
        self.repo.drawn(7, 1, square(0, 0, 100, 100), off=(-3, 4), labels=[label('exit', 440, 400, 8)])
        self.repo.text(pack.VERSION, '3\n')
        self.repo.text(kinds.TABLE, KINDS)
        self.repo.text(f'{kinds.ICONS}/boat.svg', SVG)
        self.repo.put(paper.TOKENS, TOKENS)
        os.makedirs(os.path.join(self.repo.root, paper.P.FOLDER))
        # Of the colour of the paper on the right half, and half as dark on the left
        sheet = np.full((64, 64, 3), (200, 100, 50), np.uint8)
        sheet[:, :31] //= 2
        Image.fromarray(sheet).save(os.path.join(self.repo.root, paper.SHEET), lossless=True)
        self.compose([text('agent:exit')])

    def compose(self, labels, **more):
        self.repo.put('composed/7-1.json', {'format': 2, 'map': '7/1', 'scale': 0.8, 'off_x': -3, 'off_y': 4, 'labels': labels,
                                            'leaders': [], **more})
        self.repo.text('composed/7-1.svg', SVG)

    def build(self):
        return pack.build(self.repo.atlas(), os.path.join(self.repo.root, 'composed'))

    def test_the_files(self):
        files = self.build()
        self.assertEqual(sorted(files), ['7-1.json', '7-1.svg', 'index.json', 'paper-default.jpg', 'paper-past.jpg'])
        one = {'file': '7-1', 'name': None, 'scale': 0.8, 'off_x': -3, 'off_y': 4, 'box': [0, 0, 110, 100]}
        self.assertEqual(json.loads(files['index.json']), {'format': 4, 'version': 3, 'tones': {},
            'names': {'7': 'Z', '9': 'Z'}, 'regions': [], 'zones': {
            '7': {'type': 'city', 'maps': {'1': one, '2': one}}, '9': {'type': 'city', 'maps': {'1': one}}},
            'kinds': {'ferry': {'icon': 'boat', 'layer': 'travel', 'name': 'Ferry Dock'},
                      'hatter': {'icon': 'boat', 'layer': 'shops', 'name': 'Hatter'}}})
        self.assertEqual(json.loads(files['7-1.json']), {
            'format': 4, 'labels': [{**text('agent:exit'), 'priority': 6}], 'leaders': [],
            'exits': [{'label': 'agent:exit', 'kind': None, 'x': 110, 'y': 100, 'zone': 8, 'map': None},
                      {'label': None, 'kind': 'ferry', 'x': 20, 'y': 30, 'zone': 6, 'map': None}],
            'markers': [{'kind': 'hatter', 'x': 10, 'y': 20.25}], 'walls': [], 'moving': [], 'ships': None})

    def test_the_maps_need_a_number(self):
        for wrong in ('', '0', '1.2', 'two'):
            self.repo.text(pack.VERSION, wrong)
            self.assertRaises(Stop, self.build)

    def test_a_hand_drawn_way(self):
        self.repo.text(f'{pack.ROUTES}/7-1.png', 'way')
        self.repo.text(f'{pack.ROUTES}/7-3.png', 'of a map that is not drawn')
        files = self.build()
        self.assertEqual({n: b for n, b in files.items() if n.startswith('route-')}, {'route-7-1.png': b'way'})
        zones = json.loads(files['index.json'])['zones']
        self.assertTrue(all(of['route'] is True for zone in zones.values() for of in zone['maps'].values()))
        self.repo.text(f'{pack.ROUTES}/7-1.svg', '<svg/>')
        self.assertEqual({n: b for n, b in self.build().items() if n.startswith('route-')}, {'route-7-1.svg': b'<svg/>'})

    def test_the_ways_of_the_repository(self):
        # Attohwa Chasm, but not Abyssea - Attohwa, which looks nearly the same with other slopes. And the notes of Castle Oztroja.
        ways = {os.path.splitext(f)[0].replace('-', '/') for f in os.listdir(os.path.join(pack.REPO, pack.ROUTES))}
        self.assertEqual(ways, {'7/0', '151/4'})
        shown = {m.key for m in pack.Atlas(pack.REPO).maps.values() if (m.home or m.key) in ways}
        self.assertEqual(shown, ways)

    def test_a_map_without_a_number_gets_the_next_free_one(self):
        def numbers(*lines, names=()):
            maps = {i: {'file': f'7-{i}', 'name': dict(names).get(i)} for i in range(len(lines))}
            atlas = self.repo.atlas()
            pack.add_numbers(atlas, 7, maps, {f'7/{i}': n for i, n in enumerate(lines)})
            return [a.get('number') for a in maps.values()], dict(atlas.notes)
        free, twice = 'maps with a number that zone.json does not say', 'numbers that two maps of a zone have'
        self.assertEqual(numbers(3, 1, 2), ([3, 1, 2], {}))
        self.assertEqual(numbers(None, 4, None), ([5, 4, 6], {free: ['7/0: Map 5', '7/2: Map 6']}))
        self.assertEqual(numbers(2, 2), ([2, 2], {twice: ['7: 2']}))
        self.assertEqual(numbers(None, 1, names=[(0, 'Main Deck')]), ([None, 1], {}))
        self.assertEqual(numbers(None), ([None], {}))

    def named(self, zone, title=None):
        """The name and the number of each map of a zone in the pack, with this title.json on 7/1."""
        self.repo.drawn(7, 3, square(0, 0, 100, 100))
        self.repo.put('composed/7-3.json', {'format': 2, 'map': '7/3', 'scale': 0.8, 'off_x': 0, 'off_y': 0, 'labels': [], 'leaders': []})
        self.repo.text('composed/7-3.svg', SVG)
        self.repo.put('zones/7/1/title.json', title or {})
        return {i: (m['name'], m.get('number')) for i, m in json.loads(self.build()['index.json'])['zones'][str(zone)]['maps'].items()}

    def test_the_line_of_a_title(self):
        self.repo.zone(7, m1={'visual_id': 4}, m2={'part_of': '7/1'}, m3={'visual_id': 5})
        # What the title's place was found for can be old. The finished map has the number of zone.json, or the line by hand
        self.assertEqual(self.named(7, {'generated': {'line': 'Map #2'}}), {'1': (None, 4), '2': (None, 4), '3': (None, 5)})
        self.assertEqual(self.named(7, {'generated': {'line': 'Map #4'}, 'by_hand': {'line': 'Map #6 - North'}})['1'], (None, 6))
        self.assertEqual(self.named(7, {'generated': None, 'by_hand': {'line': 'Upper Level'}})['1'], ('Upper Level', None))
        self.assertEqual(self.named(7, {'by_hand': {'line': ''}})['1'], (None, 6))      # none on the picture, so the next free one

    def test_a_drawing_that_zones_share_has_the_number_of_each(self):
        self.repo.zone(7, m1={'visual_id': 7}, m3={'visual_id': 1})
        self.repo.zone(9, m1={'same_as': '7/1', 'visual_id': 1}, m3={'same_as': '7/3', 'visual_id': 2})
        self.assertEqual(self.named(7), {'1': (None, 7), '3': (None, 1)})
        self.assertEqual(self.named(9), {'1': (None, 1), '3': (None, 2)})
        # A number by hand is that of its own zone, a name by hand goes for the drawing
        self.assertEqual(self.named(9, {'by_hand': {'line': 'Map #8'}})['1'], (None, 1))
        self.assertEqual(self.named(9, {'by_hand': {'line': 'Upper Level'}})['1'], ('Upper Level', None))
        # The number of the other zone is never a stand-in: this one gets the next that is free here
        self.repo.zone(9, m1={'same_as': '7/1'}, m3={'same_as': '7/3', 'visual_id': 2})
        self.assertEqual(self.named(9), {'1': (None, 3), '3': (None, 2)})
        self.assertEqual(self.named(9, {'by_hand': {'line': 'Map #8'}})['1'], (None, 3))
        # The only map of its zone needs none
        self.repo.zone(9, m1={'same_as': '7/1', 'visual_id': 2})
        self.assertEqual(self.named(9), {'1': (None, None)})

    def test_copies_of_one_drawing_have_one_number(self):
        self.repo.zone(7, m1={'visual_id': 7}, m3={'visual_id': 1}, m4={'same_as': '7/1'})
        self.repo.zone(9, m1={'same_as': '7/1'}, m2={'same_as': '7/1', 'visual_id': 2}, m3={'same_as': '7/3', 'visual_id': 1})
        self.assertEqual(self.named(7), {'1': (None, 7), '3': (None, 1), '4': (None, 7)})
        self.assertEqual(self.named(9), {'1': (None, 2), '2': (None, 2), '3': (None, 1)})

    def test_the_regions(self):
        def leaf(zone, **more):
            return {'zone': zone, 'name': 'x', **more}

        def group(key, label, *children):
            return {'group': key, 'label': label, 'children': [leaf(c) if isinstance(c, int) else c for c in children]}

        def region(name, *zones):
            return {'name': name, 'zones': [*zones]}
        areas = [group('a', 'West', group('b', 'Hills', 1, 2), group('c', 'Lakes', 3)),
                 group('d', 'The Past', group('', '', 4), group('', '', 5)), group('e', 'Alone', 6)]
        self.repo.put('zones/world.json', {'regions': areas, 'other': [leaf(8, region='b')]})
        atlas = self.repo.atlas()
        self.assertEqual(pack.regions(atlas, {1: {}, 7: {}}), [
            {'name': 'West', 'regions': [region('Hills', 1, 2, 8), region('Lakes', 3)]},
            {'name': 'The Past', 'regions': [region('The Past', 4, 5)]}, {'name': 'Alone', 'regions': [region('Alone', 6)]}])
        self.assertEqual(atlas.notes['zones with a map that are in no region'], ['7'])
        for wrong in ({}, {'region': 'z'}):
            self.repo.put('zones/world.json', {'regions': areas, 'other': [leaf(8, **wrong)]})
            with self.assertRaisesRegex(Stop, 'zone 8'):
                pack.regions(self.repo.atlas(), {})

    def test_every_zone_of_the_repository_is_in_one_region(self):
        atlas = pack.Atlas(pack.REPO)
        zones = [z for area in pack.regions(atlas, atlas.zones) for region in area['regions'] for z in region['zones']]
        self.assertEqual(sorted(zones), sorted(atlas.listed))
        self.assertNotIn('zones with a map that are in no region', atlas.notes)

    def bridge(self, found=None, **said):
        """Zone 7 with a bridge of 13 by 81 yalms at 200, 300 units, of which 50 yalms move."""
        found = {'door': '_abc', 'maps': [1], 'x': (200 - 3) / 0.8, 'y': -(300 + 4) / 0.8, 'z': 3, 'turn': 0.0, 'size': [13, 81], **(found or {})}
        said = {'door': '_abc', 'move': 'bridge', 'size': [13, 50], 'under': [-1, 0], 'seconds': 5.1, **said}
        for name, row in ((zonedata.MOVING, said), (zonedata.GENERATED_MOVING, found)):
            self.repo.text(f'zones/7/{name}', zonedata.text(name, 7, [{k: v for k, v in row.items() if v is not None}]))
        return json.loads(self.build()['7-1.json'])['moving']

    def test_a_bridge(self):
        there = {'door': '_abc', 'move': 'bridge', 'seconds': 5.1, 'at': [200, 300], 'size': [10.4, 40], 'under': [-1, 0], 'arm': 32.4}
        self.assertEqual(self.bridge(), [there])
        self.assertEqual(self.bridge({'maps': [3]}), [])
        self.assertEqual(self.bridge({'maps': [3]}, maps=[1]), [there])

    def test_a_bridge_that_cannot_be_drawn(self):
        for why, found, said in (('has no _abd', {}, {'door': '_abd'}), ('does not know', {}, {'move': 'fly'}), ('does not know', {}, {'speed': 2}),
                                 ('not enough', {}, {'size': None}), ('cannot take 0 seconds', {}, {'seconds': 0}), ('cannot take 61', {}, {'seconds': 61}),
                                 ('is turned', {'turn': 0.5}, {}), ('off the map', {'x': 900}, {}), ('off the map', {}, {'under': [-7, 0]})):
            with self.subTest(why), self.assertRaisesRegex(Stop, why):
                self.bridge(found, **said)

    def test_a_lift(self):
        found = {'door': '@abc', 'size': [5, 10], 'turn': 0.5, 'floors': {'1': [-20, 2.5]}}
        said = {'door': '@abc', 'move': None, 'size': None, 'under': None, 'seconds': None}
        there = {'door': '@abc', 'move': 'lift', 'at': [200, 300], 'size': [4, 8], 'turn': 0.5, 'floors': [20, -2.5]}
        self.assertEqual(self.bridge(found, **said), [there])
        self.assertEqual(self.bridge({**found, 'maps': []}, **said, maps=[1]), [there])
        by_hand = {'size': [2.5, 5], 'floors': {'1': [-20]}}
        self.assertEqual(self.bridge(found, **{**said, **by_hand}), [{**there, 'size': [2, 4], 'floors': [20]}])
        self.assertEqual(self.bridge(found, **said, round=True), [{**there, 'round': True}])
        self.assertEqual(self.bridge({**found, 'maps': [3]}, **said), [])
        for why, more in (('does not know', {'move': 'bridge'}), ('does not know', {'seconds': 5}), ('off the map', {'x': 900}),
                          ('nobody knows how high', {'floors': {'3': [-20]}})):
            with self.subTest(why), self.assertRaisesRegex(Stop, why):
                self.bridge(found, **{**said, **more})

    def test_a_gate(self):
        found = {'door': '_abc', 'size': [0.5, 10], 'turn': 0.5}
        said = {'move': None, 'size': None, 'under': None, 'seconds': None}
        there = {'door': '_abc', 'move': 'gate', 'at': [200, 300], 'size': [8, 0.4], 'turn': 2.0708, 'seconds': 0.5}
        self.assertEqual(self.bridge(found, **said), [there])
        self.assertEqual(self.bridge(found, **{**said, 'size': [10, 5], 'turn': 0, 'seconds': 2.5}), [{**there, 'size': [8, 4], 'turn': 0, 'seconds': 2.5}])
        self.assertEqual(self.bridge({**found, 'maps': [3]}, **said), [])
        for why, more in (('does not know', {'move': 'gate'}), ('does not know', {'floors': {'1': [0]}}), ('off the map', {'x': 900}),
                          ('no size', {'size': [7, 0]}), ('no size', {'size': [900, 1]}), ('cannot take 0 seconds', {'seconds': 0})):
            with self.subTest(why), self.assertRaisesRegex(Stop, why):
                self.bridge(found, **{**said, **more})

    def test_gas(self):
        found = {'door': '_abc', 'size': [5, 10], 'turn': 0.5}
        said = {'move': 'gas', 'size': None, 'under': None, 'seconds': None}
        self.assertEqual(self.bridge(found, **said), [{'door': '_abc', 'move': 'gas', 'at': [200, 300], 'size': [4, 8]}])
        self.assertEqual(self.bridge({**found, 'maps': [3]}, **said), [])
        for why, more in (('does not know', {'seconds': 30}), ('does not know', {'turn': 0}), ('off the map', {'x': 900}), ('no size', {'size': [7, 0]})):
            with self.subTest(why), self.assertRaisesRegex(Stop, why):
                self.bridge(found, **{**said, **more})

    def test_ships(self):
        def ships(*rows):
            self.repo.text(f'zones/7/{zonedata.MOVING}', zonedata.text(zonedata.MOVING, 7, rows))
            data = json.loads(self.build()['7-1.json'])
            self.assertEqual(data['moving'], [])
            return data['ships']
        self.assertEqual(ships({'ship': 'ferry'}), 'ferry')
        self.assertEqual(ships({'ship': 'ferry', 'maps': [1]}), 'ferry')
        self.assertEqual(ships({'ship': 'ferry', 'maps': [3]}), None)
        for rows in ([{'ship': 'canoe'}], [{'ship': 'ferry', 'x': 1}], [{'ship': 'ferry'}, {'ship': 'airship'}]):
            with self.subTest(rows), self.assertRaisesRegex(Stop, 'zone 7: moving.json says something of ships'):
                ships(*rows)

    def test_the_paper_of_each_theme(self):
        files = self.build()
        for name, dark, light in [('default', (100, 50, 25), (200, 100, 50)), ('past', (50, 25, 38), (100, 50, 50.5))]:
            with Image.open(io.BytesIO(files[f'paper-{name}.jpg'])) as im:
                got = np.asarray(im).astype(float)
            self.assertEqual(got.shape, (32, 32, 3))
            np.testing.assert_allclose(got[:, 2:12].mean((0, 1)), dark, atol=2)
            np.testing.assert_allclose(got[:, 20:].mean((0, 1)), light, atol=2)

    def test_a_drawing_in_the_colours_of_another_theme(self):
        self.repo.put('zones/world.json', {'regions': [{'group': 'a', 'label': 'A', 'children': [
            {'zone': 7, 'name': 'Z', 'theme': 'past'}, {'zone': 8, 'name': 'Y', 'theme': 'past'}]}], 'other': []})
        with self.assertRaisesRegex(Stop, 'the theme of its zone is past'):
            self.build()
        self.repo.text('zones/7/1/map.svg', square(0, 0, 100, 100, theme='past'))
        with self.assertRaisesRegex(Stop, '9/1: the theme of its zone is default'):
            self.build()
        self.repo.zone(9)
        # Zone 8 has no map
        self.assertEqual(json.loads(self.build()['index.json'])['tones'], {'7': 'past', '8': 'past'})

    def test_the_walls_near_a_name_with_a_leader(self):
        wall = '<path class="rm-m-wall_built" d="M0,10 h200 M300,300 L301,300 302,302Z"/><path class="rm-f-floor" d="M9 9L8 8"/>'
        leader = {'label': 'agent:pit', 'points': [[50, 10], [60, 20]]}
        self.assertEqual(pack.walls_near(wall, [leader], []), [[[0, 10], [140, 10]]])
        self.assertEqual(pack.walls_near(wall, [leader], [{'label': 'agent:pit'}]), [])
        self.assertEqual(pack.walls_near(SVG, [leader], []), [])

    def test_the_arrow_beside_a_name(self):
        def arrow(x, y, tip):
            return f'<path class="rm-m-leader stroke-way_out" d="M{x},{y} L{tip - 4},{y}"/><path class="rm-f-label fill-way_out" d="M{tip},{y} L{tip - 7},{y + 2} Z"/>'

        def name(i, x, y):
            return {**text(i), 'anchor': 'start', 'lines': [{'text': 'Pit', 'x': x, 'y': y}]}

        labels = [name('far', 200, 12), name('near', 60, 12), name('led', 52, 40)]
        exits = [{'label': 'far'}, {'label': 'near'}, {'label': 'led'}, {'label': None}]
        pack.add_arrows(arrow(20, 10, 50.5) + arrow(20, 40, 50), labels, [{'label': 'led'}], exits)
        self.assertEqual([e.get('arrow') for e in exits], [None, [[20, 10], [50.5, 10]], None, None])

    def test_lines_of_a_path(self):
        self.assertEqual(pack.path_lines('M1,2L3-4 5.5,6v1H.5zm1 1l2,2a1 1 0 1 0 5 5C0 0 1 1 7,8Q9 9 1,2'),
                         [[(1, 2), (3, -4), (5.5, 6), (5.5, 7), (.5, 7), (1, 2)], [(2, 3), (4, 5), (9, 10), (7, 8), (1, 2)]])
        for strange in ('M1 2T3 4', 'M1 2L3', 'M1 2Z3'):
            with self.assertRaisesRegex(Stop, 'does not know'):
                pack.path_lines(strange)

    def test_the_part_that_is_drawn(self):
        # The floor, an exit to its right, a name below it, and one that is partly past the edge of the sheet
        lines = [{'text': 'A', 'x': 50, 'y': 130.55, 'font-size': None}, {'text': 'B', 'x': -20, 'y': 40, 'font-size': None}]
        self.repo.drawn(7, 1, square(30, 25, 100, 100), off=(-3, 4), labels=[label('exit', 440, 400, 8)])
        self.compose([{**text('agent:exit'), 'lines': lines}])
        box = json.loads(self.build()['index.json'])['zones']['9']['maps']['1']['box']
        self.assertEqual(box, [0, 25, 110, 130.6])
        self.repo.drawn(7, 1, '<svg/>', off=(-3, 4), labels=[label('exit', 440, 400, 8)])
        with self.assertRaisesRegex(Stop, '7/1: its map.svg has neither floor nor water'):
            self.build()

    def test_a_map_that_is_only_a_pond(self):
        """291/104. Where there is a floor, the water beside it does not count."""
        def box(floor):
            pond = '<g id="water.gen"><g id="water.gen.fill"><path d="M20,30 L90,30 L90,110 L20,110 Z"/></g></g></svg>'
            self.repo.drawn(7, 1, floor.replace('</svg>', pond), off=(-3, 4))
            return json.loads(self.build()['index.json'])['zones']['9']['maps']['1']['box']
        self.compose([])
        self.repo.hand(7)
        floor = square(40, 50, 60, 70)
        self.assertEqual(box(floor), [40, 50, 60, 70])
        self.assertEqual(box(floor.replace('<path d="M40,50 L60,50 L60,70 L40,70 Z"/>', '')), [20, 30, 90, 110])

    def decks(self, *decks, **maps):
        """The zones of the index when zone 7 has these decks, and zone 9 shows its maps."""
        self.repo.zone(7, **{'m1': {'name': 'Main Deck'}, 'm2': {'part_of': '7/1', 'name': 'Lower Deck'}, 'm3': {}})
        path = os.path.join(self.repo.root, 'zones/7/zone.json')
        with open(path, encoding='utf-8') as fh:
            doc = json.load(fh)
        self.repo.put('zones/7/zone.json', {**doc, 'decks': list(decks)})
        self.repo.zone(9, **(maps or {'m1': {'same_as': '7/1', 'name': 'Z'}}))
        return json.loads(self.build()['index.json'])['zones']

    def test_the_decks_of_a_ship(self):
        decks = [{'map': 1, 'x': [-2, 4], 'n': [-18.2, -10], 'h': [4.0, None]}, {'map': 1, 'x': [-10, 10], 'n': [-24, 21], 'h': [None, 6.9]}]
        zones = self.decks(*decks)
        # A ship that looks like it has the same decks with the same names, and carries nothing itself
        for zone in '79':
            self.assertEqual((zones[zone]['decks'], zones[zone]['maps']['1']['name']), (decks, 'Main Deck'))
        self.assertEqual(zones['7']['maps']['2']['name'], 'Lower Deck')       # drawn on the other, but with its own name
        self.repo.zone(7, m1={'name': 'Main Deck'})
        zones = json.loads(self.build()['index.json'])['zones']
        self.assertTrue(all('decks' not in z for z in zones.values()))
        self.assertEqual([zones[z]['maps']['1']['name'] for z in '79'], ['Main Deck', None])     # as before, without decks

    COPY = {'same_as': '7/1', 'frame': {'scale': 4, 'off_x': 381, 'off_y': 324}}        # 480 yalms east and 400 south of 7/1
    BOXES = [{'map': 1, 'x': [0, 120], 'n': [-125, -5], 'h': [None, None]}, {'map': 4, 'x': [480, 600], 'n': [-525, -405], 'h': [None, None]}]

    def copies(self, boxes=BOXES, **maps):
        self.repo.zone(9, m1={})                    # no ship that looks like zone 7
        self.repo.put('zones/7/zone.json', {'zone': 7, 'name': 'Z', 'type': 'battlefield', 'decks': list(boxes), 'maps': [
            {'id': int(k[1:]), 'name': None, 'remapster': None, **v} for k, v in maps.items()]})
        return json.loads(self.build()['index.json'])['zones']['7']

    def test_an_arena_that_a_zone_has_three_times(self):
        """Drawn once, and each copy shows the drawing at its own place in the world, as the same map in the addon's list."""
        third = {'same_as': '7/1', 'frame': {'scale': 4, 'off_x': -483.5, 'off_y': 4}, 'name': 'not this one'}
        west = {'map': 5, 'x': [-600, -480], 'n': [-125, None], 'h': [None, None]}
        zone = self.copies([*self.BOXES, west], m1={'name': 'Arena'}, m4=self.COPY, m5=third)
        maps = zone['maps']
        self.assertEqual([(m['file'], m['name'], m['scale'], m['off_x'], m['off_y']) for m in maps.values()],
                         [('7-1', 'Arena', 0.8, -3, 4), ('7-1', 'Arena', 0.8, 381, 324), ('7-1', 'Arena', 0.8, -483.5, 4)])
        self.assertEqual((maps['4']['box'], len(zone['decks'])), (maps['1']['box'], 3))
        # The same spot of the arena is the same spot of the sheet
        spot = lambda m, x, n: (round(m['scale'] * x - m['off_x'], 3), round(-m['scale'] * n - m['off_y'], 3))
        self.assertEqual(spot(maps['1'], 50, -60), spot(maps['4'], 50 + 480, -60 - 400))
        # Without a name they have one number, or none when the zone has nothing else
        self.repo.drawn(7, 3, square(0, 0, 100, 100), off=(-3, 4))
        self.repo.put('composed/7-3.json', {'format': 2, 'map': '7/3', 'scale': 0.8, 'off_x': -3, 'off_y': 4, 'labels': [], 'leaders': []})
        self.repo.text('composed/7-3.svg', SVG)
        self.assertEqual([m.get('number') for m in self.copies(m1={}, m3={}, m4=self.COPY)['maps'].values()], [1, 2, 1])
        self.assertEqual(['number' in m for m in self.copies(m1={}, m4=self.COPY)['maps'].values()], [False] * 2)

    def test_a_copy_that_makes_no_sense(self):
        frame = self.COPY['frame']
        for said, bad in (('has the scale 8', {**frame, 'scale': 8}), ('is not a scale', {**frame, 'off_x': None}), ('is not a scale', {**frame, 'off_y': float('nan')}),
                          ('is not a scale', {**frame, 'z': 1}), ('is not a scale', [4, 381, 324]), ('not on the sheet of 7/1', {**frame, 'off_x': -387})):
            with self.subTest(bad), self.assertRaisesRegex(Stop, f'7/4: .*{said}'):
                self.copies(m1={}, m4={**self.COPY, 'frame': bad})
        with self.assertRaisesRegex(Stop, '7/4: is a copy of 7/1 .*no box'):
            self.copies(self.BOXES[:1], m1={}, m4=self.COPY)
        # Nobody has drawn the arena yet, so there is nothing to compare, and it is not in the pack
        self.assertEqual(list(self.copies(self.BOXES[:1], m1={}, m4={**self.COPY, 'same_as': '7/3'}, m3={})['maps']), ['1'])

    def test_a_drawing_of_another_zone_with_the_exits_of_its_own(self):
        """Walk of Echoes: three zones with one geometry, whose ways lead elsewhere in each. Zone 9 shows 7/1."""
        self.repo.drawn(7, 1, square(0, 0, 100, 100), off=(-3, 4), labels=[label('exit', 440, 400, 8), label('door', 40, 40, 6)])
        way = '<path class="rm-m-leader stroke-way_out" d="M100,100 L108,100"/><path class="rm-f-label fill-way_out" d="M108,100 L1,1 Z"/>'
        names = [text('agent:exit'), {**text('door'), 'class': 'rm-mt-door'}, {**text('place'), 'class': 'rm-mt-area'}]
        self.compose(names, leaders=[{'label': 'agent:exit', 'points': [[1, 1], [2, 2]]}, {'label': 'place', 'points': [[1, 1], [2, 2]]}])
        self.repo.text('composed/7-1.svg', SVG.replace('/>', f'><path class="fill-floor" d="M0,0 Z"/>{way}</svg>'))
        at = {'off': (-3, 4)}
        self.repo.hand(9, mark('ferry', 50, 60, 5, **at), mark('hatter', 70, 80, **at))
        files = self.build()
        zones = json.loads(files['index.json'])['zones']
        self.assertEqual([zones[z]['maps']['1']['file'] for z in '79'], ['7-1', '9-1'])
        ours, theirs = (json.loads(files[f'{n}.json']) for n in ('9-1', '7-1'))
        self.assertEqual([(e['kind'], e['x'], e['y'], e['zone']) for e in ours['exits']], [('ferry', 50, 60, 5)])
        self.assertEqual([(m['kind'], m['x'], m['y']) for m in ours['markers']], [('hatter', 70, 80)])
        self.assertEqual(([a['id'] for a in ours['labels']], [a['label'] for a in ours['leaders']]), (['place'], ['place']))
        self.assertEqual((b'way_out' in files['9-1.svg'], b'fill-floor' in files['9-1.svg'], b'way_out' in files['7-1.svg']), (False, True, True))
        self.assertEqual(({e['zone'] for e in theirs['exits']}, len(theirs['labels'])), ({8, 6}, 3))              # as before
        # A way to the zone that it was drawn in is one like any other
        self.repo.hand(9, mark('ferry', 50, 60, 7, **at))
        self.assertEqual(json.loads(self.build()['9-1.json'])['exits'][0]['zone'], 7)
        # A copy at another place shows the same as the first one of its zone, and a marker cannot be on it
        self.repo.put('zones/9/zone.json', {'zone': 9, 'name': 'Z', 'type': 'city', 'decks': [self.BOXES[1]], 'maps': [
            {'id': 1, 'name': 'Arena', 'remapster': None, 'same_as': '7/1'}, {'id': 4, 'name': None, 'remapster': None, **self.COPY}]})
        maps = json.loads(self.build()['index.json'])['zones']['9']['maps']
        self.assertEqual([(m['file'], m['name'], m['off_x']) for m in maps.values()], [('9-1', 'Arena', -3), ('9-1', 'Arena', 381)])
        self.repo.hand(9, mark('hatter', 50, 60, on=4, **at))
        with self.assertRaisesRegex(Stop, 'zone 9: hatter is on map 4, .*not drawn there'):
            self.build()

    def test_a_drawing_without_exits_is_in_the_pack_once(self):
        """The arena of six Cloisters: a zone with exits elsewhere, and none on it."""
        self.repo.zone(7, m1={})
        self.repo.hand(7)
        self.repo.drawn(7, 1, square(0, 0, 100, 100), off=(-3, 4))
        self.compose([{**text('place'), 'class': 'rm-mt-area'}])
        self.repo.hand(9, {**mark('zone', 1, 1, 5), 'map': None})
        files = self.build()
        self.assertEqual((json.loads(files['index.json'])['zones']['9']['maps']['1']['file'], '9-1.svg' in files), ('7-1', False))

    def test_a_zone_that_shares_the_exits_of_another(self):
        """298 has the exits of 279 on the drawings of 182, and the ways within 279 stay in 298."""
        at = {'off': (-3, 4)}
        self.repo.zone(10, m1={'same_as': '7/1'})
        self.repo.hand(9, mark('ferry', 50, 60, 9, 1, **at), mark('ferry', 80, 60, 5, **at))
        self.repo.put('zones/world.json', {'regions': [{'group': 'a', 'label': 'A', 'children': [{'zone': 10, 'name': 'Z', 'same_as': 9}]}], 'other': []})
        files = self.build()
        self.assertEqual([[(e['zone'], e['map']) for e in json.loads(files[f'{z}-1.json'])['exits']] for z in (9, 10)], [[(9, 1), (5, None)], [(10, 1), (5, None)]])

    def test_the_name_of_a_teleport_is_that_of_a_way_out(self):
        """"Xarcabard [S]" at a conflux of 182/0 has no link, and 279 has no way there."""
        names = [{'id': i, 'type': 'door', 'anchor': {'map': [440, 400]}} for i in ('teleport.x', 'teleporter-room')]
        self.repo.drawn(7, 1, square(0, 0, 100, 100), off=(-3, 4), labels=names)
        self.compose([text(f'agent:{a["id"]}', 'rm-mt-door') for a in names])
        self.repo.hand(9, mark('ferry', 50, 60, 5, off=(-3, 4)))
        files = self.build()
        self.assertEqual([[a['id'] for a in json.loads(files[f'{z}-1.json'])['labels']] for z in (7, 9)],
                         [['agent:teleport.x', 'agent:teleporter-room'], ['agent:teleporter-room']])

    def test_signs_with_numbers_cannot_be_those_of_another_zone(self):
        self.repo.hand(9, mark('ferry', 50, 60, 5, off=(-3, 4)))
        self.repo.put('zones/7/1/signs.json', {'generated': {'signs': {'exit': {'zone': 8, 'n': 1, 'at': [440, 400], 'kind': 'arrow'}}}})
        with self.assertRaisesRegex(Stop, '7/1: has signs with numbers'):
            self.build()

    def test_decks_that_make_no_sense(self):
        good = {'map': 1, 'x': [-2, 4], 'n': [-18.2, -10], 'h': [4.0, None]}
        for bad in ({**good, 'map': 8}, {**good, 'map': None}, {**good, 'map': '1'}, {**good, 'x': [4, -2]}, {**good, 'x': [4, 4]}, {**good, 'h': [0]},
                    {**good, 'h': [float('nan'), 1]}, {**good, 'h': [0, float('inf')]}, {**good, 'h': ['0', 1]}, {**good, 'h': [False, 1]},
                    {**good, 'z': [0, 1]}, {k: v for k, v in good.items() if k != 'n'}, 7):
            with self.subTest(bad), self.assertRaisesRegex(Stop, 'zone 7: .*decks'):
                self.decks(good, bad)
        for decks in ([], [good] * 101):
            with self.assertRaisesRegex(Stop, 'zone 7: .*decks'):
                self.decks(*decks)

    def test_decks_that_nobody_has_drawn_yet(self):
        deck = {'map': 3, 'x': [-2, 4], 'n': [-18.2, -10], 'h': [4.0, None]}
        zones = self.decks(deck, m1={'same_as': '7/1'}, m3={'same_as': '7/3'})
        self.assertEqual([(zones[z]['decks'], '3' in zones[z]['maps']) for z in '79'], [([deck], False)] * 2)
        self.repo.zone(8, m0={}, m101={})
        with open(os.path.join(self.repo.root, 'zones/8/zone.json'), encoding='utf-8') as fh:
            doc = json.load(fh)
        self.repo.put('zones/8/zone.json', {**doc, 'decks': [{**deck, 'map': 101}]})
        self.assertNotIn('8', json.loads(self.build()['index.json'])['zones'])    # none of its maps

    def test_decks_of_a_ship_with_other_maps(self):
        deck = {'map': 2, 'x': [-2, 4], 'n': [-18.2, -10], 'h': [4.0, None]}
        with self.assertRaisesRegex(Stop, 'zone 9: .*7/2'):
            self.decks(deck)

    def test_names_of_zones(self):
        # zone.json's first, then the list of zones. Nothing names 6 and 8, where the exits lead
        self.repo.zone(9, m1={'same_as': '7/1'}, name=None)
        self.repo.zone(10, name=None)
        self.repo.put('zones/world.json', {'regions': [{'group': 'a', 'label': 'A', 'children': [
            {'zone': 7, 'name': 'Other'}, {'zone': 10, 'name': "Dragon's Aery"}]}], 'other': []})
        atlas = self.repo.atlas()
        files = pack.build(atlas, os.path.join(self.repo.root, 'composed'))
        self.assertEqual(json.loads(files['index.json'])['names'], {'7': 'Z', '10': "Dragon's Aery"})
        self.assertEqual(atlas.notes['zones without a name'], ['6', '8', '9'])

    def test_the_numbers_of_many_ways_into_one_zone(self):
        """A number in place of an exit's name leads where that did, also where labels.json has no name for its way (SPEC 57)."""
        def line(i, u, v, to):
            return {'marker': f'zone_{i}', **{k: a for k, a in mark('zone', u, v, 8, to, off=(-3, 4)).items() if k != 'marker'}}
        ways = {'exit.zone_line:a': (20, 20), 'exit.zone_line:b': (90, 20), 'exit.zone_line:c': (20, 90), 'exit.zone_line:d': (90, 90)}
        self.repo.hand(7, *(line(n, *at, n) for n, at in enumerate(ways.values(), 1)))
        # The name of `b` stands far from it, `c` has none, and the sign of `d` is hidden.
        names = [label('exit.zone_line:a', 80, 80, 8), label('exit.zone_line:b', 80, 360, 8), label('exit.zone_line:d', 360, 360, 8)]
        self.repo.drawn(7, 1, square(0, 0, 100, 100), off=(-3, 4), labels=names)
        signs = {i: {'zone': 8, 'n': 5, 'at': [4 * v for v in at], 'kind': 'arrow'} for i, at in ways.items()}
        self.repo.put('zones/7/1/signs.json', {'generated': {'signs': signs}, 'by_hand': {'signs': {'exit.zone_line:b': {'at': [0, 0]}, 'exit.zone_line:d': {'hidden': True}}}})
        numbers = [{**text(f'sign.{i}.number'), 'lines': [{'text': '5', 'x': ways[i][0], 'y': ways[i][1] - 5}]} for i in list(ways)[:3]]
        self.compose([*numbers, text('legend.1')])
        arrow = '<path class="rm-m-leader stroke-way_out" d="M20,20 L20,24"/><path class="rm-f-label fill-way_out" d="M20,25 L1,1 Z"/>'
        self.repo.text('composed/7-1.svg', SVG.replace('/>', f'>{arrow}</svg>'))        # the addon would move the number past its tip
        data = json.loads(self.build()['7-1.json'])
        self.assertEqual({(e['label'], e['kind'], e['x'], e['y'], e['zone'], e['map'], 'arrow' in e) for e in data['exits']}, {
            ('sign.exit.zone_line:a.number', None, 20, 20, 8, 1, False), ('sign.exit.zone_line:b.number', None, 90, 20, 8, 2, False),
            ('sign.exit.zone_line:c.number', None, 20, 90, 8, 3, False), (None, 'zone_4', 90, 90, 8, 4, False)})
        self.assertIn('legend.1', [a['id'] for a in data['labels']])        # the box says it, and no click on it leads anywhere

    def test_what_it_does_not_take(self):
        for why, labels, more in (('has no priority', [text('exit', 'rm-mt-new')], {}), ('nothing says where', [text('exit.2')], {}),
                                  ('another frame', [], {'off_x': 0}), ('not format 2', [], {'format': 1})):
            self.compose(labels, **more)
            with self.assertRaisesRegex(Stop, why):
                self.build()

    def test_all_bad_maps_are_named_at_once(self):
        self.repo.drawn(7, 3, square(0, 0, 100, 100), off=(-3, 4), labels=[])
        self.repo.text('composed/7-3.svg', SVG)
        self.repo.text('composed/7-3.json', '{"format": 2, "lab')          # cut off
        self.compose([text('exit.2')])
        with self.assertRaises(Stop) as stop:
            self.build()
        self.assertRegex(str(stop.exception), r'7/1: the exit exit\.2 is not in labels\.json.*\n7/3: JSONDecodeError')

    def test_a_finished_map_that_does_not_compose_stops_the_build(self):
        self.repo.drawn(7, 3, square(0, 0, 100, 100), off=(-3, 4), labels=[])
        self.repo.text('zones/7/3/map.svg', '<svg')
        asked = []

        def compose(maps, folder):
            asked.extend(m.key for m in maps)
            for end in ('svg', 'json'):
                shutil.copy(os.path.join(self.repo.root, f'composed/7-1.{end}'), folder)
        with mock.patch.object(pack, 'compose', compose), self.assertRaisesRegex(Stop, 'do not compose: 7/3$'):
            pack.compose_and_build(self.repo.atlas())
        self.assertEqual(asked, ['7/1', '7/3'])
        os.remove(os.path.join(self.repo.root, 'zones/7/3/map.svg'))
        with mock.patch.object(pack, 'compose', compose):
            files, count = pack.compose_and_build(self.repo.atlas())
        self.assertTrue(count == 1 and '7-1.svg' in files)

    def test_an_exit_within_a_drawing_that_two_zones_show(self):
        self.repo.hand(7, mark('map_a', 1, 1, 7, 1, off=(-3, 4)))
        with self.assertRaisesRegex(Stop, 'would leave zone 9'):
            self.build()

    def test_the_same_bytes_again(self):
        with tempfile.TemporaryDirectory() as d:
            out, got = os.path.join(d, 'pack'), []
            for _ in range(2):
                sizes = pack.write(self.build(), out)
                got.append({n: self.read(out, n) for n in os.listdir(out)})
            self.assertEqual(got[0], got[1])
            sums = dict(reversed(line.split('  ')) for line in got[0].pop(pack.SUMS).decode().splitlines())
            self.assertEqual(sums, {n: hashlib.sha256(b).hexdigest() for n, b in got[0].items()})
            self.assertEqual(sizes, {n: len(b) for n, b in got[0].items()})
            self.assertEqual(zstandard.decompress(got[0]['7-1.svg.zst']).decode(), SVG)
            self.assertTrue(zstandard.get_frame_parameters(got[0]['7-1.svg.zst']).has_checksum)

    def test_where_it_does_not_write(self):
        with self.assertRaisesRegex(Stop, 'never committed'):
            pack.write({}, os.path.join(pack.REPO, 'zones'))
        with self.assertRaisesRegex(Stop, 'not a map pack: it has zones'):
            os.rename(os.path.join(self.repo.root, 'zones'), os.path.join(self.repo.root, 'composed', 'zones'))
            for n in ('7-1.svg', '7-1.json'):
                os.remove(os.path.join(self.repo.root, 'composed', n))
            pack.write({}, os.path.join(self.repo.root, 'composed'))

    @staticmethod
    def read(*path):
        with open(os.path.join(*path), 'rb') as fh:
            return fh.read()
