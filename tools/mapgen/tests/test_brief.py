"""brief.py's attempt-4 helpers: floor behind doors."""
import unittest
from unittest import mock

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


class DoorsTests(unittest.TestCase):
    def door(self, rid, size, h=0.0):
        return feature(f'door.{rid}', 'door', box(0, 0, 1, 1), rid=rid, size=size, world=[0.0, 0.0, h])

    def test_what_lies_in_the_floor(self):
        for size in ([4.0, 0.25, 4.0], [6.0, 0.25, 4.0], [2.587, 0.153, 2.587]):               # 151's trap doors
            self.assertTrue(B.lies_flat(self.door('_a', size)), size)
        for size in ([5.0, 5.705, 0.45], [0.5, 8.822, 7.0],                                    # in a wall, turned
                     [0.318, 0.329, 0.732], [0.687, 0.613, 0.687], [0.15, 0.578, 0.872],       # levers, lamps
                     [8.925, 2.6, 0.85], [1.0, 2.0, 1.0], [13.0, 5.0, 81.0], [3.0, 0.9, 0.4]):
            self.assertFalse(B.lies_flat(self.door('_a', size)), size)

    def test_the_flat_ones_are_apart(self):
        up, flat = self.door('_470', [0.45, 5.7, 5.0], 2.6), self.door('_47a', [4.0, 0.25, 4.0], -0.373)
        text = '\n'.join(B.doors_section([flat, up, feature('lift.1', 'lift', box(0, 0, 1, 1), rid='@1')]))
        first, second = text.split('1 lies in the floor: a trap door, a lid or a lift, not an opening in a wall.')
        self.assertIn('1 door. Each needs an opening', first)
        self.assertIn('| _470 | (2, 2) | 5.0 x 0.5 | 5.7 | -0.2 |', first)
        self.assertNotIn('_47a', first)
        self.assertIn('| _47a | (2, 2) | 4.0 x 4.0 | 0.2 | -0.5 |', second)

    def test_only_flat_ones_or_none(self):
        text = '\n'.join(B.doors_section([self.door('_a', [4.0, 0.25, 4.0]), self.door('_b', [4.0, 0.25, 4.0])]))
        self.assertIn('2 lie in the floor', text)
        self.assertIn('Sizes are', text)
        self.assertNotIn('Each needs an opening', text)
        self.assertEqual(B.doors_section([]), [])


class OtherMapsTests(unittest.TestCase):
    DOC = {'format': 'remapster-passages/1', 'zone': 900, 'passages': [
        {'maps': [1, 2], 'kind': 'floor', 'at': [-39.9, 39.6, -0.5], 'px': {'1': [256, 1217], '2': [1792, 961]}, 'width': 23.5},
        {'maps': [2, 3], 'kind': 'stairs', 'at': [0.1, 99.8, 5.5], 'px': {'2': [384, 1024], '3': [1472, 1024]}, 'width': 9.5},
        {'maps': [1, None], 'kind': 'door', 'at': [5.0, 9.0, 1.0], 'px': {'1': [700, 710]}, 'width': 4.0, 'box': '_4t1'}]}

    def section(self, key, doc):
        import json
        import os
        import tempfile
        from tools.mapgen.bundle import Bundle
        with tempfile.TemporaryDirectory() as root:
            b = Bundle(key, root)
            b.cache = os.path.join(root, 'cache', *key.split('/'))
            os.makedirs(os.path.join(root, 'cache', '900'))
            os.makedirs(os.path.join(root, 'zones', '900'))
            with open(os.path.join(root, 'zones', '900', 'zone.json'), 'w') as fh:
                json.dump({'maps': [{'id': 1, 'name': None}, {'id': 2, 'name': 'Lower Floor'}, {'id': 3, 'name': None}]}, fh)
            if doc:
                with open(os.path.join(root, 'cache', '900', 'passages.json'), 'w') as fh:
                    json.dump(doc, fh)
            return B.other_maps(b, root)

    def test_each_map_gets_its_own_ways_in_its_own_pixels(self):
        self.assertEqual(self.section('900/1', self.DOC)[-2:], [
            '| 900/2 (Lower Floor) | floor | (256, 1217) | 23.5 | -0.5 |',
            '| a spot on no map | door _4t1 | (700, 710) | 4.0 | 1.0 |'])
        self.assertEqual(self.section('900/2', self.DOC)[-2:], [
            '| 900/1 | floor | (1792, 961) | 23.5 | -0.5 |', '| 900/3 | stairs | (384, 1024) | 9.5 | 5.5 |'])

    def test_no_word_of_it_without_a_way(self):
        self.assertEqual(self.section('900/4', self.DOC), [])                                 # it meets no other
        self.assertEqual(self.section('900/1', {**self.DOC, 'passages': []}), [])          # all of it is one map's
        self.assertEqual(self.section('900/1', None), [])                                     # not cut
        self.assertEqual(self.section('900', self.DOC), [])

    def test_reach_reads_the_table(self):
        import os
        import tempfile
        from tools.mapgen.tests.test_reviewtools import R
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, 'brief.md'), 'w') as fh:
                fh.write('\n'.join(['# A map', *self.section('900/1', self.DOC), '', '## Doors', '',
                                    '| x | floor | (1, 2) | 3 | 4 |']))
            self.assertEqual(R.ways(os.path.join(d, 'drawing.svg')), [
                ('900/2 (Lower Floor)', 256.0, 1217.0, 23.5), ('a spot on no map', 700.0, 710.0, 4.0)])


class RoomsTests(unittest.TestCase):
    def test_rooms_table_layers_stacking_markers_and_scenery(self):
        """The Rooms table takes each room's layers from the surveyor's cover (cover.json), says which stacked room
        is upper, lists the markers on its floor, and leaves out the sub-areas the trim makes scenery."""
        import json
        import os
        from shapely.geometry import Point
        from tools.mapgen.tests import test_compose as TC, test_sandbox as TS
        with TC.TempRepo() as repo:
            b = TS.make_map(repo, ornaments=False)
            feats = b.read_features('geometry', 'walkable.geojson')
            b.write_features(feats + [feature('interior.0.1', 'interior', box(30, 30, 60, 60), level=0, sub_area=1,
                                              h=[0.0, 0.5]),
                                      feature('interior.0.2', 'interior', box(32, 32, 58, 60), level=0, sub_area=2,
                                              h=[6.0, 6.5]),
                                      feature('interior.0.3', 'interior', box(150, 30, 170, 50), level=0, sub_area=3,
                                              h=[0.0, 0.0])], 'geometry', 'walkable.geojson')
            ff = b.read_features('geometry', 'features.geojson')
            b.write_features(ff + [feature('marker.hand.shop.0', 'marker', Point(45, 45), marker='weaponshop')],
                             'geometry', 'features.geojson')
            with open(os.path.join(b.zone, 'trim.json'), 'w') as fh:
                json.dump({'format': 'remapster-trim/2', 'trims': [
                    {'name': 'ground', 'why': 'the street', 'target': [{}], 'ops': [
                        {'op': 'scenery', 'ids': ['3:0'], 'why': 'an airship cabin'}]},
                    {'name': 'upper', 'why': 'upstairs', 'target': [{'source': 'sa2'}]}]}, fh)
            b.write_json({'rooms': [{'sub_area': 1, 'layers': {'ground': {'targeted': 1.0, 'visible': 0.97}}},
                                    {'sub_area': 2, 'layers': {'upper': {'targeted': 1.0, 'visible': 0.9},
                                                               'ground': {'targeted': 0.1, 'visible': 0.02}}}]},
                         'extract', 'cover.json')
            text = B.text(b, repo.root)
        rooms = text[text.index('## Rooms'):]
        self.assertIn('| trims | stacked | markers | doors |', rooms)
        self.assertRegex(rooms, r'\| 1 \|[^\n]*\| `ground` 97% \| lower, under 2 \| weaponshop \|')
        self.assertRegex(rooms, r'\| 2 \|[^\n]*\| `upper` 90% \| upper, over 1 \| weaponshop \|')
        self.assertNotRegex(rooms, r'\| 3 \|')
        self.assertIn('Sub-area 3 is scenery in the trim', rooms)
        self.assertIn('one outline each, even where the outlines cross', rooms)
        self.assertNotIn('ONE outline', rooms)

    def test_floor_no_path_reaches_is_one_line(self):
        """230's brief had 13 warnings of the same words: the pieces go in one line."""
        import os
        from tools.mapgen.tests import test_compose as TC, test_sandbox as TS
        with TC.TempRepo() as repo:
            b = TS.make_map(repo, ornaments=False)
            p = os.path.join(b.root, 'geometry', 'summary.json')
            summary = b.read_json('geometry', 'summary.json') if os.path.exists(p) else {}
            summary['unreached'] = [{'area_u2': 30.0, 'bbox': [300, 300, 310, 310], 'h': 4.0},
                                    {'area_u2': 40.0, 'bbox': [320, 300, 330, 310], 'h': 5.0}]
            b.write_json(summary, 'geometry', 'summary.json')
            text = B.text(b, repo.root)
        self.assertEqual(text.count('Floor no path reaches'), 1)
        self.assertIn('Floor no path reaches (2): ', text)

    def test_field_words(self):
        """A map with no doors and rooms: no word of shops, doors or rooms in its brief (111 and 112)."""
        import json
        import os
        from tools.mapgen.tests import test_compose as TC, test_sandbox as TS
        with TC.TempRepo() as repo:
            b = TS.make_map(repo, ornaments=False)
            keep = [f for f in b.read_features('geometry', 'walkable.geojson') if f['properties']['kind'] != 'interior']
            b.write_features(keep, 'geometry', 'walkable.geojson')
            ff = b.read_features('geometry', 'features.geojson')
            b.write_features([f for f in ff if f['properties']['kind'] not in ('door', 'sub_area')], 'geometry',
                             'features.geojson')
            p = os.path.join(b.zone, 'frame.json')
            with open(p) as fh:
                doc = json.load(fh)
            doc['params']['theme_kind'] = 'field'
            with open(p, 'w') as fh:
                json.dump(doc, fh)
            text = B.text(b, repo.root)
        self.assertNotRegex(text.lower(), r'\bshop|\bdoor|\bcounter\b|street edge')
        self.assertIn('## Exits', text)

    def test_near_ids(self):
        doors = [feature('door.1', 'door', box(4, 40, 6, 45), rid='_1'), feature('door.2', 'door', box(80, 40, 82, 45),
                                                                                 rid='_2')]
        self.assertEqual(B.near_ids(box(0, 45.5, 10, 60), doors, 1.0), ['_1'])
        self.assertEqual(B.near_ids(box(0, 47, 10, 60), doors, 1.0), [])


class NotFloorTests(unittest.TestCase):
    def test_lists_the_pieces_in_px(self):
        self.assertEqual(B.not_floor({}), [])
        self.assertEqual(B.not_floor({'notfloor': [{'by': 'L0.ops[1]', 'why': 'x', 'pieces': []}]}), [])
        text = '\n'.join(B.not_floor({'notfloor': [{'by': 'L0.ops[1]', 'why': 'a cart', 'pieces': [
            {'h': [8.65, 9.55], 'bbox': [245.0, 281.0, 250.5, 285.5], 'area_u2': 12.0}]}]}))
        self.assertIn('## Not floor', text)
        self.assertIn('| L0.ops[1] | a cart | 8.65 to 9.55 | (980, 1124) to (1002, 1142) |', text)
        self.assertIn('runs on under them', text)
        self.assertNotIn('Rooms left out', text)

    def test_a_room_left_out_is_one_row(self):
        room = {'notfloor': [{'by': 'note house', 'why': 'a cutscene', 'source': 'sa466', 'pieces': [
            {'h': [6.1, 10.1], 'bbox': [222.0, 338.0, 235.5, 351.0], 'area_u2': 80.0},
            {'h': [6.0, 6.2], 'bbox': [236.0, 340.0, 237.0, 341.5], 'area_u2': 1.5}]}]}
        text = B.not_floor(room)
        self.assertEqual([x for x in text if x.startswith('| note')],
                         ['| note house (sub-area 466) | a cutscene | 6.0 to 10.1 | (888, 1352) to (948, 1404) |'])
        self.assertIn('Rooms left out', '\n'.join(text))
        self.assertNotIn('in the notes', '\n'.join(text))            # a surveyor's note: the brief does not print it
        self.assertIn('is in the feedback: house.', '\n'.join(B.not_floor(room, ['door', 'house'])))
        self.assertNotIn('runs on under them', '\n'.join(text))

    def test_the_same_words_are_one_row(self):
        """235's brief had 56 rows of one roof's words: one row, with every piece's box."""
        roof = {'by': 'L0.ops[2]', 'why': 'the oval roof', 'pieces': [
            {'h': [8.0, 9.0], 'bbox': [245.0, 281.0, 250.5, 285.5], 'area_u2': 12.0}]}
        two = {**roof, 'pieces': [{'h': [7.0, 8.5], 'bbox': [100.0, 100.0, 101.0, 101.0], 'area_u2': 1.0}]}
        rows = [x for x in B.not_floor({'notfloor': [roof, two]}) if x.startswith('| L0')]
        self.assertEqual(rows, ['| L0.ops[2] | the oval roof (2 pieces) | 7.0 to 9.0 | (980, 1124) to (1002, 1142); '
                                '(400, 400) to (404, 404) |'])


class WaysOnTests(unittest.TestCase):
    """111 and 112: plateaus beside an exit were called the road past it."""

    def test_by_height_place_and_size(self):
        ex = feature('zl.1', 'zone_line', box(100, 100, 102, 110), rid='z1', world=[0, 0, 5.0], size=[2.0, 10.0, 10.0])
        un = lambda c, g, h: feature(f'unreached.0.{c}', 'unreached', g, component=c, h=h)
        feats = [un(1, box(102, 100, 150, 110), [0.5, 4.0]),                  # the road on, at the exit's floor (0)
                 un(2, box(102, 110, 200, 200), [14.0, 25.0]),                # a plateau over it
                 un(3, box(0, 0, 100, 100), [-1.0, 30.0]),                    # a hillside down to it
                 un(4, box(300, 300, 310, 310), [0.0, 0.0])]                  # far off
        got = B.ways_on(feats, [ex], 1.0)
        self.assertEqual({c: [f['properties']['rid'] for f in fs] for c, fs in got.items()}, {1: ['z1']})


class VisibleWaterTests(unittest.TestCase):
    def test_sea_and_river_no_floor_touches(self):
        """240's sea and river were in no table: no floor touches them. A bridge does not part the sea; the river, higher,
        is a water of its own."""
        import numpy as np
        from tools.mapgen import imgio
        from tools.mapgen.tests import test_compose as TC, test_sandbox as TS
        with TC.TempRepo() as repo:
            b = TS.make_map(repo, ornaments=False)
            self.assertEqual(B.visible_water(b), (None, 0))
            h = np.full((1024, 1024), np.nan, np.float32)
            h[600:900, 200:800] = -10.0
            h[600:900, 500:501] = np.nan                                     # a bridge
            h[300:599, 480:520] = 4.0
            h[100, 100] = 0.0                                                 # a crumb
            imgio.write_height(b.extract, 'water', h, {'layer': 'water'})
            got, empty = B.visible_water(b)
            table = '\n'.join(B.water_section(b, [], {}, []))
            open(b.path('collision.npz'), 'wb').close()
            real = np.where(np.arange(1024) < 700, h, np.nan)                 # the rest is empty space beside it (111)
            with mock.patch('tools.mapgen.extract.water_surface', return_value=real):
                part, space = B.visible_water(b)
                said = '\n'.join(B.water_section(b, [], {}, []))
        self.assertEqual((empty, part[0]['box'][2]), (0, 350))
        self.assertGreater(space, 100)
        self.assertNotIn('empty space', table)
        self.assertIn(f'opens {space:.0f} yalm² of empty space', said)
        self.assertEqual([w['h'] for w in got], [[-10.0, -10.0], [4.0, 4.0]])
        self.assertEqual(got[0]['box'], (100, 300, 400, 450))
        self.assertIn('(400, 1200) to (1600, 1800)', table)
        self.assertIn('(960, 600) to (1040, 1198)', table)
        self.assertIn('at the bottom of a hollow the data decides', table)


class HollowsTests(unittest.TestCase):
    def test_a_hollow_with_water_has_its_cell_and_place(self):
        bed = lambda c, g, terrain: {'properties': {'kind': 'water_bed', 'component': c, 'h': [-9.0, -8.0], 'rim': 2.0, 'water': -8.0, 'terrain': terrain}, 'geometry': g}
        b = mock.Mock(frame=lambda: {'s': 1.0})
        said = B.hollows_section(b, [bed(1, box(150, 240, 160, 250), 9), bed(2, box(20, 20, 24, 24), 8)])
        self.assertEqual(said[-2:], ['| E-8 | (620, 980) | 100 | 10.0 | deep |', '| A-1 | (88, 88) | 16 | 10.0 | shallow |'])
        self.assertIn('W-12', '\n'.join(said))
        self.assertEqual(B.hollows_section(b, [{'properties': {'kind': 'water'}, 'geometry': box(0, 0, 9, 9)}]), [])


class GameWaterTests(unittest.TestCase):
    """The water table's last column: what the game map shows under a piece the data calls water (2026-12-21)."""

    def gm(self, rgb):
        import numpy as np
        img = np.full((512, 512, 3), (225, 205, 165), np.uint8)          # plain ground
        img[100:200, 100:200] = rgb
        return img, (0, 0)

    def test_colours(self):
        piece = box(100, 100, 200, 200)                                  # map units; the game map is 1 per unit here
        self.assertEqual(B.game_water(self.gm((150, 160, 150)), piece), 'water')            # 231's moat, green-grey
        self.assertEqual(B.game_water(self.gm((200, 150, 60)), piece), 'no water: a filled shape')   # 234's Depot
        self.assertEqual(B.game_water(self.gm((225, 205, 165)), piece), 'no water: plain ground')
        self.assertEqual(B.game_water(self.gm((150, 160, 150)), box(100, 100, 102, 102)), 'too small to tell')
        self.assertEqual(B.game_water(None, piece), '-')

    def test_a_part_in_the_water_colour_is_unsure(self):
        """241's middle canal: 6 of 14 px in the water colour was called no water."""
        import numpy as np
        gm = self.gm((150, 160, 150))
        self.assertEqual(B.game_water(gm, box(170, 100, 270, 200)), 'unsure: water on 30% of it')
        at = np.arange(100, 200) + 0.5
        self.assertEqual(B.game_water(gm, (at, at)), 'water')                # points instead of a shape


if __name__ == '__main__':
    unittest.main()
