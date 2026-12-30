"""The barriers the floor hides, the drops and the table of exits (SPEC 52), and the flood from an exit nothing else leads to."""
import json
import os
import tempfile
import unittest
from unittest import mock

import shapely

from tools.mapgen import barriers, notfloor, ways
from tools.mapgen.bundle import feature
from tools.mapgen.params import FORMER
from tools.mapgen.tests.soup import HAVE_RECAST, FakeClient, Soup, box, run, spans_at


class Ground(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = tmp.name


@unittest.skipUnless(HAVE_RECAST, 'Recast not fetched (python -m tools.mapgen build-recast)')
class BarrierTests(Ground):
    def found(self, soup):
        b = run(self.root, soup, [box('e', 3, 3, 1)])
        return b, barriers.advice('barriers', b)

    def test_a_rock_face(self):
        """Ground 3 yalms higher, with a way up at one end only."""
        s = Soup().floor(0, 0, 20, 40, 0).floor(20, 6, 40, 40, 3).wall(20, 6, 20, 40, 0, 3).floor(20, 0, 30, 6, 0, h1=3).floor(30, 0, 40, 6, 3)
        b, got = self.found(s)
        face = max(got, key=lambda f: f['properties']['long'])
        p, (x0, y0, x1, y1) = face['properties'], face['geometry'].bounds
        self.assertEqual((p['kind'], p['level'], p['drop']), ('face', 0, 3.0))
        self.assertGreater(p['long'], 30)
        self.assertTrue(19 <= x0 < 21 and y0 < 475 and y1 > 502, (x0, y0, x1, y1))
        self.assertIn('| face | 0 |', '\n'.join(barriers.lines(b)))
        self.assertIn('| 3.0 |', '\n'.join(barriers.lines(b)))

    def test_a_thin_wall_and_no_post(self):
        s = Soup().floor(0, 0, 40, 40, 0).wall(20, 0, 20, 30, 0, 4).block(8, 20, 9, 21, 0, 3).block(28, 10, 31, 13, 0, 3)
        _, got = self.found(s)
        self.assertEqual([f['properties']['kind'] for f in got], ['wall'])
        self.assertAlmostEqual(got[0]['properties']['long'], 30, delta=2)

    def test_steps_are_no_barrier(self):
        s = Soup().floor(0, 0, 10, 40, 0).stairs(10, 0, 20, 40, 0, 4, 10).floor(20, 0, 40, 40, 4)
        self.assertEqual(self.found(s)[1], [])

    def test_one_that_fails_stops_nothing(self):
        """And leaves no list of an older floor. The brief is then without the section."""
        b, _ = self.found(Soup().floor(0, 0, 40, 40, 0).wall(20, 0, 20, 30, 0, 4))
        self.assertTrue(b.exists('geometry', barriers.FILE))
        with mock.patch.object(barriers, 'find', side_effect=RuntimeError('no memory')):
            self.assertEqual(barriers.advice('barriers', b), [])
        self.assertFalse(b.exists('geometry', barriers.FILE))
        self.assertEqual(barriers.lines(b), [])
        with open(b.path('log.txt')) as fh:
            self.assertIn('barriers-failed', fh.read())

    def test_made_again_with_the_floor(self):
        """The drops too, which leave out what is not floor."""
        with mock.patch('tools.mapgen.walkable.build'), mock.patch('tools.mapgen.heights.build'), mock.patch.object(ways, 'build') as drops, \
                mock.patch.object(notfloor, 'out_of_date', return_value=True), mock.patch('tools.mapgen.stops.build'), \
                mock.patch('tools.mapgen.reachable.build') as reachable, mock.patch.object(barriers, 'build') as built:
            b, client = mock.Mock(**{'frame.return_value': {}}), object()
            notfloor.refresh(b, None, client)
        built.assert_called_once_with(b)
        drops.assert_called_once_with(b, client)
        reachable.assert_called_once_with(b, client)

    def test_an_island_in_a_hole(self):
        """A courtyard's floor inside the ring of floor round it, whichever comes first."""
        ring, island = shapely.box(0, 480, 32, 512).difference(shapely.box(8, 488, 24, 504)), shapely.box(12, 492, 20, 500)
        cf = mock.Mock(frame={'record': {'off_x': 0, 'off_y': -512}, 's': 1.0}, x0=0.0, n0=0.0, cs=1.0)
        for polys in ([ring, island], [island, ring]):
            got = barriers.covered(polys, cf, (0, 0), (32, 32))
            self.assertEqual([bool(got[k, k]) for k in (4, 10, 16)], [True, False, True])


@unittest.skipUnless(HAVE_RECAST, 'Recast not fetched (python -m tools.mapgen build-recast)')
class DropTests(Ground):
    HIGH = (20, 0, 40, 40)

    def rows(self, soup, *seeds, **params):
        boxes = [box('e', x, n, h, bid=f'e{k}') for k, (x, n, h) in enumerate(seeds)]
        b = run(self.root, soup, boxes, **params)
        with mock.patch.object(ways, 'LARGE', 100.0):
            got = ways.build(b, FakeClient(boxes))
        self.assertTrue(b.exists('geometry', ways.FILE))
        return got

    def cliff(self):
        return Soup().floor(0, 0, 20, 40, 0).floor(*self.HIGH, 3).wall(20, 0, 20, 40, 0, 3)

    def test_ground_with_no_way_back(self):
        got, = self.rows(self.cliff(), (35, 20, 4))
        self.assertEqual((got['down'], got['high'], got['reached'], got['more']), (3.0, 'east', False, []))
        self.assertTrue(78 <= got['at'][0] <= 88, got)                      # px: 4 to the yalm
        self.assertGreater(got['long'], 35)
        self.assertTrue(self.rows(self.cliff(), (35, 20, 4), (3, 3, 1))[0]['reached'])

    def test_a_cliff_people_walk_round(self):
        s = Soup().floor(0, 0, 40, 10, 0).floor(0, 10, 20, 40, 0).floor(20, 14, 40, 40, 3).wall(20, 14, 20, 40, 0, 3).wall(20, 14, 40, 14, 0, 3)
        self.assertEqual(len(self.rows(s, (35, 30, 4))), 1)
        s.floor(4, 40, 20, 46, 0, h1=3).floor(20, 40, 40, 46, 3).floor(0, 40, 4, 46, 0)
        self.assertEqual(self.rows(s, (35, 30, 4)), [])

    def test_rough_rock_is_no_way_up(self):
        """Three ledges of 0.9 yalm each: with the former limits the bake steps over them, and the ground beyond still counts as cut off."""
        ledges = lambda x: Soup().floor(0, 0, x, 40, 0).stairs(x, 0, x + 1.5, 40, 0, 2.7, 3).floor(x + 1.5, 0, 40, 40, 2.7)
        got, = self.rows(ledges(26), (35, 20, 4), **FORMER)
        self.assertEqual(self.rows(ledges(20), (35, 20, 4), **FORMER), [])              # half of all the ground lies behind it: ways up are rough here
        self.assertEqual(got['high'], 'east')
        self.assertEqual(len(self.rows(ledges(20), (35, 20, 4))), 1)

    def test_walls_and_small_tops_give_none(self):
        s = self.cliff().wall(20.5, 0, 20.5, 40, 3, 8)                       # a parapet along the edge
        self.assertEqual(self.rows(s, (35, 20, 4)), [])
        s = Soup().floor(0, 0, 40, 40, 0).block(10, 10, 15, 15, 0, 3)        # the top of a crate
        self.assertEqual(self.rows(s, (3, 3, 1), (12, 12, 4)), [])


@unittest.skipUnless(HAVE_RECAST, 'Recast not fetched (python -m tools.mapgen build-recast)')
class FromAnExit(Ground):
    """A ruin with the only door, a cliff all round it, and open ground with an exit (125/0)."""
    def reach(self, least=500.0):
        s = Soup().floor(0, 0, 60, 40, 0).block(10, 10, 20, 20, 0, 5)
        boxes = [box('e', 15, 15, 6), box('z', 37, 20, 1, 2, 4, 44, bid='z0', link='z9')]
        with mock.patch('tools.mapgen.reach.SHUT_OUT', least):
            b = run(self.root, s, boxes, stages=('bake', 'reach'), extent=60.0)
        return b, spans_at(b, 5, 5)[1], spans_at(b, 55, 5)[1]

    def test_the_open_ground_counts(self):
        """On the larger side of the zone line; what lies past it does not."""
        b, desert, past = self.reach()
        self.assertEqual((desert, past), ([True], [False]))
        self.assertEqual([x['id'] for x in b.read_json('nav', 'reach.json')['main']['seeds']], ['e0', 'z0'])

    def test_a_small_piece_does_not(self):
        self.assertEqual(self.reach(least=5000.0)[1], [False])

    def test_an_exit_the_flood_came_to_changes_nothing(self):
        s = Soup().floor(0, 0, 60, 40, 0)
        b = run(self.root, s, [box('e', 5, 5, 1), box('z', 20, 20, 1, 2, 4, 44, bid='z0', link='z9')], stages=('bake', 'reach'), extent=60.0)
        self.assertEqual((spans_at(b, 10, 5)[1], spans_at(b, 50, 5)[1]), ([True], [False]))


class ExitTests(Ground):
    """The table: one row for each exit, whichever file has it."""
    def bundle(self, hand=(), gen=()):
        from tools.mapgen.tests.soup import make_bundle
        b, _ = make_bundle(self.root, Soup().floor(0, 0, 40, 40, 0))
        os.makedirs(os.path.join(self.root, 'zones', '1'), exist_ok=True)
        for name, key, rows in (('exits.json', 'exits', hand), ('exits.generated.json', 'exits', gen)):
            with open(os.path.join(self.root, 'zones', '1', name), 'w') as fh:
                json.dump({key: list(rows)}, fh)
        return b

    def line(self, rid, x, n, zone=5, role='departure'):
        return feature(f'zl.{rid}', 'zone_line', shapely.box(x - 1, 512 - n - 1, x + 1, 512 - n + 1), rid=rid, dest_zone=zone, role=role, angle=90.0)

    def rows(self, feats=(), **k):
        return [(x['rid'], (x['to'] or {}).get('zone'), x['at'], x['way'], x['note']) for x in ways.exits(self.bundle(**k), feats, self.root)]

    def test_an_exit_in_all_three(self):
        gen = {'marker': 'zone', 'map': 0, 'x': 100, 'y': 412, 'to': {'zone': 5, 'map': 2}, 'ref': 'z1->5/z2'}
        hand = {'marker': 'zone_to_1', 'map': 0, 'x': 110, 'y': 400, 'to': {'zone': 5}}
        self.assertEqual(self.rows([self.line('z1', 100, 412)], hand=[hand], gen=[gen]),
                         [('z1', 5, [400, 400], 'marked: people only arrive here', '')])

    def test_exits_that_only_one_file_has(self):
        gen = {'marker': 'zone', 'map': None, 'x': 200, 'y': 312, 'to': {'zone': 6}, 'ref': 'z7->6/z1'}
        hand = [{'marker': 'map_b', 'map': 0, 'x': 300, 'y': 212, 'to': {'zone': 1, 'map': 2}, 'way': 'Elevator to'},
                {'marker': 'drop_a', 'map': 0, 'to': {'zone': 1, 'map': 3}, 'old_x': 4}, {'marker': 'zone', 'map': 1, 'x': 1, 'y': 1, 'to': {'zone': 8}}]
        self.assertEqual(self.rows([self.line('z1', 100, 412)], hand=hand, gen=[gen]), [
            ('z1', 5, [400, 400], '', ''), ('z7', 6, [800, 800], '', 'the data puts it on no map'),
            ('-', 1, [1200, 1200], '"Elevator to"', 'set by hand, not exact'),
            ('-', 1, None, 'marked: a drop, people only leave here', 'the data has no place for it')])

    def test_two_to_one_zone(self):
        """Each entry stands for the nearer of the two; one that is far from both is an exit of its own."""
        hand = [{'marker': f'zone{k}', 'map': 0, 'x': x, 'y': 412, 'to': {'zone': 5}} for k, x in (('_from', 105), ('_to', 195), ('', 400))]
        self.assertEqual([(r, w) for r, _, _, w, _ in self.rows([self.line('z1', 100, 412), self.line('z2', 200, 412)], hand=hand)],
                         [('z1', 'marked: people only leave here'), ('z2', 'marked: people only arrive here'), ('-', '')])

    def test_the_drops_and_climbing_places_in_the_brief(self):
        b = self.bundle()
        self.assertEqual(ways.drop_lines(b, self.root), [])
        row = {'at': [400, 400], 'high': 'east', 'down': 3.0, 'long': 9.0, 'more': [[k, 8] for k in range(6)], 'reached': False}
        b.write_json({'drops': [row] * (ways.MANY + 2)}, 'geometry', ways.FILE)
        with open(os.path.join(self.root, 'zones', '1', 'markers.json'), 'w') as fh:
            json.dump({'markers': [{'marker': 'climbing', 'map': 0, 'x': 100, 'y': 412}, {'marker': 'climbing', 'map': 1, 'x': 1, 'y': 1}]}, fh)
        said = '\n'.join(ways.drop_lines(b, self.root))
        self.assertIn('| C-3 | (400, 400) | 3.0 | east | 9.0 | (0, 8); (1, 8); (2, 8); (3, 8) and 2 more | no other way in found |', said)
        self.assertIn('must be checked', said)
        self.assertIn('And 2 smaller ones.', said)
        self.assertIn('climb: C-3 (400, 400).', said)
        self.assertEqual(said.count('| C-3 |'), ways.MANY)

    def test_the_sides(self):
        self.assertEqual([ways.side((0, 0), p) for p in ((5, 0), (5, -5), (0, -5), (-5, 0), (0, 5), (5, 5))],
                         ['east', 'north-east', 'north', 'west', 'south', 'south-east'])


if __name__ == '__main__':
    unittest.main()
