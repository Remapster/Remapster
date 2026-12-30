"""The part of the floor that players reach from the exits (SPEC 54)."""
import json
import pathlib
import tempfile
import unittest
from unittest import mock

import shapely

from tools.mapgen import barriers, reachable, sandbox, stops
from tools.mapgen.tests.soup import HAVE_RECAST, FakeClient, Soup, box, run

STAGES = ('bake', 'reach', 'features', 'walkable')


@unittest.skipUnless(HAVE_RECAST, 'Recast not fetched (python -m tools.mapgen build-recast)')
class ReachableTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = tmp.name

    def made(self, soup, boxes=None, **params):
        boxes = [box('z', 3, 20, 1, bid='z001')] if boxes is None else boxes
        b = run(self.root, soup, boxes, STAGES, reach='off', **params)
        walk = pathlib.Path(b.path('geometry', 'walkable.geojson'))
        before = walk.read_bytes()
        with mock.patch.object(stops.zonecut, 'collision', lambda *a: soup.arrays()):
            barriers.advice('reachable', b, FakeClient(boxes))
        self.assertTrue(b.exists('geometry', reachable.FILE), pathlib.Path(b.path('log.txt')).read_text())
        self.assertEqual(walk.read_bytes(), before)
        return b

    def at(self, b, x, n):
        """What the file says of a place: foot, drop, why it is doubtful, or None: out of reach."""
        for f in b.read_features('geometry', reachable.FILE):
            if f['geometry'].contains(shapely.Point(x, 512 - n)):
                return f['properties'].get('by') or f['properties']['why']
        return None

    def test_a_row_with_small_gaps(self):
        """An unseen wall with gaps of half a yalm keeps people out, though the floor runs on; an opening of 2 yalms does not."""
        row = lambda gap, *at: [s.wall(20, n + 8 - gap, 20, n, 0, 4) for n in at]
        s = Soup().floor(0, 0, 40, 40, 0)
        row(.5, 0, 8, 16, 24, 32)
        b = self.made(s)
        self.assertEqual((self.at(b, 10, 20), self.at(b, 30, 20)), ('foot', None))
        self.assertIn('| out of reach | 0 |', '\n'.join(reachable.lines(b)))
        s = Soup().floor(0, 0, 40, 40, 0)
        row(2, 0, 8, 16, 24, 32)
        b = self.made(s)
        self.assertEqual(self.at(b, 30, 20), 'foot')
        self.assertIn('no large part', '\n'.join(reachable.lines(b)))

    def test_a_wall_stops_from_its_front_only(self):
        """As in the game. Where only a crack leads past its back, nobody gets through."""
        s = Soup().floor(0, 0, 40, 40, 0).wall(20, 40, 20, 0, 0, 4)                  # looks west
        self.assertIsNone(self.at(self.made(s), 30, 20))
        self.assertEqual(self.at(self.made(s, [box('z', 37, 20, 1, bid='z001')]), 10, 20), 'foot')
        for wide, got in ((1, None), (6, 'foot')):
            s = Soup().floor(0, 0, 40, 40, 0).wall(20, 20 + wide / 2, 20, 20 - wide / 2, 0, 4)
            s.block(20, 0, 21, 20 - wide / 2, 0, 4).block(20, 20 + wide / 2, 21, 40, 0, 4)
            self.assertEqual(self.at(self.made(s, [box('z', 37, 20, 1, bid='z001')]), 10, 20), got, wide)

    def test_a_wall_on_a_ledge_lets_people_down(self):
        """79/2: a wall on the edge that looks downhill stops who comes from below, not who drops."""
        s = Soup().floor(0, 0, 20, 40, 3).wall(20, 0, 20, 40, 0, 7).floor(20, 0, 40, 40, 0)      # looks east
        self.assertEqual(self.at(self.made(s, [box('z', 3, 20, 4, bid='z001')]), 30, 20), 'drop')
        self.assertIsNone(self.at(self.made(s, [box('z', 37, 20, 1, bid='z001')]), 10, 20))

    def test_a_kerb(self):
        """A kerb with an upright face stops the walker's ball, but no player. Over .45 the walker's own feet do not come up."""
        for high, got, base in ((.2, 'foot', 0), (.44, 'foot', -13.55), (.44, 'foot', 187.4), (.6, None, 0), (1, None, 0)):
            s = Soup().floor(0, 0, 20, 40, base).wall(20, 40, 20, 0, base, base + high).floor(20, 0, 40, 40, base + high)
            self.assertEqual(self.at(self.made(s, [box('z', 3, 20, base + 1, bid='z001')]), 30, 20), got, (high, base))
        s = Soup().floor(0, 0, 20, 40, 0).wall(20, 40, 20, 0, 0, .49).floor(20, 0, 40, 40, .44)          # its edge stands half a yalm high
        self.assertEqual(self.at(self.made(s), 30, 20), 'foot')

    def test_a_pair_of_doors_far_apart(self):
        """The Engraved Tablets of 51: into one, and out at the other."""
        s = Soup().floor(0, 0, 15, 40, 0).floor(25, 0, 40, 40, 0)
        pair = [box('_', x, 20, 1, bid=f'_1f{k}') for k, x in ((1, 10), (2, 32))]
        start = box('z', 3, 20, 1, bid='z001')
        with mock.patch.object(reachable, 'APART', 20):
            self.assertEqual(self.at(self.made(s, [start, *pair]), 37, 20), 'foot')
            pair[1].size = (3, 3, 3)                                                 # another kind of door
            self.assertEqual(self.at(self.made(s, [start, *pair]), 37, 20), 'door')

    def test_a_door_is_open(self):
        s = Soup().floor(0, 0, 40, 40, 0).block(12, 0, 13, 40, 0, 4).block(26, 0, 27, 40, 0, 4)
        self.assertIsNone(self.at(self.made(s), 20, 20))
        door = [box('_', x, 20, 1.5, sx=2, sn=3, bid=f'_{x}') for x in (12.5, 26.5)]
        self.assertEqual(self.at(self.made(s, [box('z', 3, 20, 1, bid='z001'), door[0]]), 20, 20), 'foot')
        b = self.made(s, [box('z', 3, 20, 1, bid='z001'), door[1]])                  # nobody comes to this one
        self.assertEqual([self.at(b, x, 20) for x in (20, 34)], ['door', 'door'])

    def test_a_door_in_a_thick_wall(self):
        """The ground is looked for along the way through a door, also behind its jambs; round a thing that is no door it is not."""
        s = Soup().floor(0, 0, 40, 40, 0).block(16, 0, 24, 40, 0, 4)
        start = box('z', 3, 20, 1, bid='z001')
        self.assertEqual(self.at(self.made(s, [start, box('_', 20, 20, 1.5, sx=1, sn=6, bid='_001')]), 30, 20), 'foot')
        self.assertIsNone(self.at(self.made(s, [start, box('_', 20, 20, 1.5, sx=6, sn=6, bid='_001')]), 30, 20))

    def test_steps_and_a_drop(self):
        up = Soup().floor(0, 0, 10, 40, 0).stairs(10, 0, 20, 40, 0, 4, 10).floor(20, 0, 40, 40, 4)
        self.assertEqual(self.at(self.made(up), 30, 20), 'foot')
        down = Soup().floor(0, 0, 20, 40, 4).wall(20, 0, 20, 40, 0, 4).floor(20, 0, 40, 40, 0)
        self.assertEqual(self.at(self.made(down, [box('z', 3, 20, 5, bid='z001')]), 30, 20), 'drop')
        self.assertIsNone(self.at(self.made(down, [box('z', 37, 20, 1, bid='z001')]), 10, 20))

    def test_a_crack_is_no_drop(self):
        """Where only a crack in the wall at the edge lets the walker fall, nobody drops: the ground below stays out."""
        for wide, got in ((1, None), (6, 'drop')):
            s = Soup().floor(0, 0, 20, 40, 4).wall(20, 0, 20, 40, 0, 4).floor(20, 0, 40, 40, 0)
            s.wall(20, 20 - wide / 2, 20, 0, 4, 8).wall(20, 40, 20, 20 + wide / 2, 4, 8)
            self.assertEqual(self.at(self.made(s, [box('z', 3, 20, 5, bid='z001')]), 30, 20), got, wide)

    def test_past_a_block(self):
        """The arena of Ceizak Battlegrounds: nobody walks in, but it is not out of reach."""
        s = Soup().floor(0, 0, 40, 40, 0).block(20, 0, 21, 40, 0, 4)
        with mock.patch.object(reachable, 'stops_of', lambda *a: [(20.5, 20, (1., 0.))]):
            b = self.made(s)
        self.assertEqual([self.at(b, x, 20) for x in (10, 30)], ['foot', 'past a block'])
        self.assertIn('carried', '\n'.join(reachable.lines(b)))

    def test_a_marker_past_a_block_is_no_start(self):
        """263: the place of its home point is an estimate, inside the arena that two blocks shut off."""
        s = Soup().floor(0, 0, 40, 40, 0).block(20, 0, 21, 40, 0, 4)
        for blocks, got in (([], 'foot'), ([(20.5, 20, (1., 0.))], 'past a block')):
            b = self.made(s)
            k, rec = b.frame()['s'], b.frame()['record']
            mark = {'geometry': shapely.Point(33 * k - rec['off_x'], -20 * k - rec['off_y']), 'properties': {'kind': 'marker', 'marker': 'homepoint_1'}}
            read = b.read_features
            with mock.patch.object(b, 'read_features', lambda *a: read(*a) + ([mark] if a[-1] == 'features.geojson' else [])), \
                    mock.patch.object(stops.zonecut, 'collision', lambda *a: s.arrays()), mock.patch.object(reachable, 'stops_of', lambda *a: blocks):
                reachable.build(b, FakeClient([box('z', 3, 20, 1, bid='z001')]))
            self.assertEqual(self.at(b, 30, 20), got)

    def test_blocks_without_a_name(self):
        """The ways to the arenas of 263 and 265 are shut by things that no name tells: a list has their places."""
        client = mock.Mock(path=lambda f: None)
        self.assertEqual([len(reachable.stops_of(client, z)) for z in (263, 265, 100)], [2, 2, 0])

    def test_past_an_exit(self):
        """The passage goes on past the line that takes people away; a large ground past it is doubtful."""
        s = Soup().floor(0, 0, 40, 10, 0)
        for n in (0, 10):
            s.block(0, n - .5, 40, n + .5, 0, 4)
        out = box('z', 25, 5, 1.5, sx=2, sn=10, bid='z002', link='z901')
        boxes = [box('z', 3, 5, 1, bid='z001'), out, box('z', 0, 0, 0, bid='z901', zone=2)]
        self.assertEqual([self.at(self.made(s, boxes), x, 5) for x in (15, 36)], ['foot', 'foot'])
        with mock.patch.object(reachable, 'PASSAGE', 50):
            self.assertEqual([self.at(self.made(s, boxes), x, 5) for x in (15, 36)], ['foot', 'past an exit'])

    def test_the_marker_of_an_exit_is_no_start(self):
        """It is where the exit's name stands, in the closed wood past it. One without a zone line, and a teleporter, are starts."""
        s = Soup().floor(0, 0, 40, 40, 0).block(20, 0, 21, 40, 0, 4)
        boxes = [box('z', 3, 20, 1, bid='z001', link='z901'), box('z', 0, 0, 0, bid='z901', zone=2)]
        for name, more, got in (('zone', {'zone': 2}, None), ('zone', {'replaces': 'x'}, None), ('zone', {'zone': 7}, 'foot'),
                                ('homepoint', {}, 'foot'), ('auctionhouse', {}, None)):
            with self.subTest(name, **more):
                b = self.made(s, boxes)
                k, rec = b.frame()['s'], b.frame()['record']
                mark = {'geometry': shapely.Point(30 * k - rec['off_x'], -20 * k - rec['off_y']), 'properties': {'kind': 'marker', 'marker': name, **more}}
                read = b.read_features
                with mock.patch.object(b, 'read_features', lambda *a: read(*a) + ([mark] if a[-1] == 'features.geojson' else [])), \
                        mock.patch.object(stops.zonecut, 'collision', lambda *a: s.arrays()):
                    reachable.build(b, FakeClient(boxes))
                self.assertEqual(self.at(b, 30, 20), got)

    def test_a_marker_drawn_into_the_wood(self):
        """Its place may be a few yalms off: people arrive on the ground that has the other markers, not on what lies nearest."""
        s = Soup().floor(0, 0, 40, 40, 0).block(20, 0, 21, 40, 0, 4)
        b = self.made(s, [])
        k, rec = b.frame()['s'], b.frame()['record']
        marks = [{'geometry': shapely.Point(x * k - rec['off_x'], -n * k - rec['off_y']), 'properties': {'kind': 'marker', 'marker': name}}
                 for name, x, n in (('homepoint', 23, 20), ('monster', 5, 5), ('monster', 5, 35))]
        read = b.read_features
        with mock.patch.object(b, 'read_features', lambda *a: read(*a) + (marks if a[-1] == 'features.geojson' else [])), \
                mock.patch.object(stops.zonecut, 'collision', lambda *a: s.arrays()):
            reachable.build(b, FakeClient([]))
        self.assertEqual([self.at(b, x, 20) for x in (10, 30)], ['foot', None])

    def test_nobody_knows_where_players_arrive(self):
        b = self.made(Soup().floor(0, 0, 40, 40, 0), [])
        doc = b.read_json('geometry', reachable.FILE)
        self.assertEqual((doc['start'], {f['properties']['why'] for f in doc['features']}), ('unknown', {'no start known'}))
        self.assertIn('Not known', '\n'.join(reachable.lines(b)))

    def test_the_picture(self):
        b = self.made(Soup().floor(0, 0, 40, 40, 0).block(20, 0, 21, 40, 0, 4))
        im = sandbox.reachable_picture(b.read_json('geometry', 'walkable.geojson'), b.read_json('geometry', reachable.FILE))
        self.assertEqual([im.getpixel((x * 4, (512 - 21) * 4)) for x in (10, 30)], [sandbox.REACH_RGB['foot'], sandbox.REACH_RGB['out']])

    def test_one_that_fails_stops_nothing(self):
        b = self.made(Soup().floor(0, 0, 40, 40, 0))
        with mock.patch.object(reachable, 'flood', side_effect=RuntimeError('no memory')):
            self.assertEqual(barriers.advice('reachable', b, FakeClient([])), [])
        self.assertFalse(b.exists('geometry', reachable.FILE))
        self.assertIn('Not known', '\n'.join(reachable.lines(b)))


class LatenessTests(unittest.TestCase):
    def test_no_map_goes_out_of_date_for_it(self):
        from tools.mapgen import made
        self.assertNotIn('reachable', json.dumps([made.CODE, made.DATA], default=str))


if __name__ == '__main__':
    unittest.main()
