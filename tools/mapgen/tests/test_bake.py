"""Synthetic tests for the bake, flood, walkable edges, heights and the R0 render (SPEC-v1.md 6.3-6.5, 6.9)."""
import os
import struct
import subprocess
import tempfile
import unittest
from unittest import mock

import numpy as np
import shapely
from shapely.geometry import LineString, Point

from tools.mapgen import bake, heights, raster, reach, render, walkable
from tools.mapgen.reach import Box
from tools.mapgen.tests.soup import HAVE_RECAST, Soup, box, frame, run, spans_at


def door(x, n, h, rot=0.0, bid='_0'):
    """A door box 2.4 wide, 3.1 tall, 0.2 deep, centred 1.55 above its floor."""
    return box('_', x, n, h + 1.55, 2.4, 3.1, 0.2, rot, bid=bid)


def kinds(b, kind):
    return [f for f in b.read_features('geometry', 'walkable.geojson') if f['properties']['kind'] == kind]


def edges(b, kind=None):
    return [e for e in b.read_features('geometry', 'edges.geojson') if kind is None or e['properties']['kind'] == kind]


@unittest.skipUnless(HAVE_RECAST, 'Recast not fetched (python -m tools.mapgen build-recast)')
class FloodTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def test_bridge_over_street(self):
        # street along n at h 0; a bridge across it along x at h 6 with ramps down at both ends, on posts
        s = Soup().floor(10, 0, 20, 40, 0)
        s.floor(0, 18, 10, 22, 0, h1=6).floor(10, 18, 20, 22, 6).floor(20, 18, 30, 22, 6, h1=0)
        s.floor(-2, 16, 0, 24, 0).floor(30, 16, 32, 24, 0)
        b = run(self.root, s, [box('e', 15, 5, 1), box('e', 1, 20, 1, bid='e1')])
        fh, reached, level, _ = spans_at(b, 15, 20)
        np.testing.assert_allclose(fh, [0.0, 6.0], atol=0.06)
        self.assertEqual(reached, [True, True])
        self.assertEqual(level, [0, 1])
        _, _, ramp_level, _ = spans_at(b, 5, 20)          # the ramp lies over nothing: level 0
        self.assertEqual(ramp_level, [0])

    def test_roof_with_no_access_is_unreached(self):
        s = Soup().floor(0, 0, 30, 30, 0).block(10, 10, 20, 20, 0, 4)
        b = run(self.root, s, [box('e', 3, 3, 1)])
        fh, reached, _, _ = spans_at(b, 15, 15)
        np.testing.assert_allclose(fh, [0.0, 4.0], atol=0.06)   # the floor inside the box and its top
        self.assertEqual(reached, [False, False])
        tops = sorted(f['properties']['h'][1] for f in kinds(b, 'unreached'))
        self.assertAlmostEqual(tops[-1], 4.0, delta=0.06)        # the roof (the boxed-in floor is the other)
        self.assertEqual(spans_at(b, 5, 5)[1], [True])

    def test_door_gap_reached_only_through_the_door(self):
        # two rooms split by a wall at x = 15 with a closed door; the door box joins them
        s = Soup().floor(0, 0, 30, 20, 0).wall(15, 0, 15, 20, 0, 4)
        seed = box('e', 5, 10, 1)
        b = run(self.root, s, [seed])
        self.assertEqual(spans_at(b, 25, 10)[1], [False])
        b = run(self.root, s, [seed, door(15, 10, 0, rot=np.pi / 2)])
        self.assertEqual(spans_at(b, 25, 10)[1], [True])

    def test_thin_door_box_seeds_a_span(self):
        s = Soup().floor(0, 0, 20, 20, 0)
        b = run(self.root, s, [door(10, 10, 0)], stages=('bake', 'reach'))
        seeds = b.read_json('nav', 'reach.json')['main']['seeds']
        self.assertGreater(seeds[0]['spans'], 0)
        self.assertAlmostEqual(seeds[0]['h'], 0.0, delta=0.06)

    def test_zone_line_reached_not_crossed(self):
        # a corridor with a zone line across it at x = 20 to 22: the box is reached, the far side is not
        s = Soup().floor(0, 0, 40, 6, 0)
        b = run(self.root, s, [box('e', 3, 3, 1), box('z', 21, 3, 1, 2, 4, 8, bid='z0')])
        self.assertEqual(spans_at(b, 21, 3)[1], [True])
        self.assertEqual(spans_at(b, 35, 3)[1], [False])

    def test_zone_lines_seed_when_nothing_else_does(self):
        s = Soup().floor(0, 0, 40, 6, 0)
        b = run(self.root, s, [box('z', 21, 3, 1, 2, 4, 8, bid='z0')], stages=('bake', 'reach'))
        self.assertEqual(spans_at(b, 35, 3)[1], [True])
        self.assertEqual(b.read_json('nav', 'reach.json')['main']['fallback'], 'zone lines seed')

    def test_a_box_with_no_name_seeds_nothing(self):
        # as in zone 116: the only box besides the zone line has no name, and lies in a closed corner
        s = Soup().floor(0, 0, 40, 6, 0).wall(6, 0, 6, 6, 0, 4)
        nameless = box('', 3, 3, 0, 1, 1, 1)
        nameless.id = ''
        b = run(self.root, s, [nameless, box('z', 21, 3, 1, 2, 4, 8, bid='z0')], stages=('bake', 'reach'))
        main = b.read_json('nav', 'reach.json')['main']
        self.assertEqual([x['id'] for x in main['seeds']], ['z0'])
        self.assertEqual(main['fallback'], 'zone lines seed')
        self.assertEqual(spans_at(b, 35, 3)[1], [True])
        self.assertEqual(spans_at(b, 3, 3)[1], [False])

    def test_water_beside_street_not_reached_or_crossed(self):
        s = Soup().floor(0, 0, 10, 30, 0).floor(10, 0, 20, 30, 0, terrain=9).floor(20, 0, 30, 30, 0)
        b = run(self.root, s, [box('e', 5, 5, 1)])
        self.assertEqual(spans_at(b, 15, 15)[1], [False])
        self.assertEqual(spans_at(b, 25, 15)[1], [False])
        b = run(self.root, s, [box('e', 5, 5, 1)], wade=True)
        self.assertEqual(spans_at(b, 25, 15)[1], [True])

    def test_drop_needs_max_drop(self):
        s = Soup().floor(0, 0, 10, 10, 2).floor(10, 0, 20, 10, 0)
        seed = [box('e', 5, 5, 3)]
        self.assertEqual(spans_at(run(self.root, s, seed), 15, 5)[1], [False])
        self.assertEqual(spans_at(run(self.root, s, seed, max_drop=3.0), 15, 5)[1], [True])
        b = run(self.root, s, [box('e', 15, 5, 1)], max_drop=3.0)   # one-way: the top is not reached from below
        self.assertEqual(spans_at(b, 5, 5)[1], [False])

    def test_one_cell_overhang_relabelled(self):
        # a walkway at h 4 beside a street at 0, overhanging it by a quarter yalm (one cell), reached by a ramp
        s = Soup().floor(0, 0, 10, 30, 0).floor(9.75, 0, 20, 30, 4).floor(20, 0, 30, 30, 4, h1=0)
        s.floor(30, 0, 34, 30, 0)
        b = run(self.root, s, [box('e', 5, 5, 1), box('e', 15, 5, 5, bid='e1')])
        fh, reached, level, _ = spans_at(b, 9.85, 15)
        self.assertEqual(reached, [True, True])
        self.assertEqual(level, [0, 0])                  # the one-cell sliver takes its neighbours' level
        self.assertEqual({f['properties']['level'] for f in kinds(b, 'walkable')}, {0})
        self.assertGreater(b.read_json('nav', 'reach.json')['main']['relabelled'], 0)

    def test_shell_floor_goes_street_stays(self):
        # a shop shell floor at h 0 (zone DAT), the interior's own floor on the same footprint (sub-area 7),
        # and a street in front of it
        s = Soup().floor(0, 0, 30, 10, 0).floor(5, 10, 25, 25, 0)
        s.floor(5, 10, 25, 25, 0, source=7).wall(5, 10, 5, 25, 0, 4, source=7).wall(25, 10, 25, 25, 0, 4, source=7)
        m = box('m', 15, 10, 1.5, 6, 3, 4, param=7, bid='m0')
        b = run(self.root, s, [box('e', 5, 5, 1), m])
        self.assertEqual(spans_at(b, 15, 18)[0], [])     # the shell floor is gone from the main bake
        walk = shapely.union_all([f['geometry'] for f in kinds(b, 'walkable')])
        self.assertAlmostEqual(walk.area, 300, delta=6)   # the street stays whole
        inter = kinds(b, 'interior')
        self.assertEqual({f['properties']['sub_area'] for f in inter}, {7})
        self.assertAlmostEqual(sum(f['geometry'].area for f in inter), 300, delta=10)


@unittest.skipUnless(HAVE_RECAST, 'Recast not fetched (python -m tools.mapgen build-recast)')
class SpanLimitTests(unittest.TestCase):
    """Recast numbers a bake's spans in 24 bits (bake.MAX_SPANS). Here the limit is a few thousand."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    @staticmethod
    def soup():
        """Streets, a bridge with ramps, stairs, blocks and water: floors over floors and walls on every seam, some of
        them just on a cell's edge, and slopes that no cell edge meets."""
        s = Soup()
        for n in range(-2, 40):                 # short pieces: a triangle counts in every strip that it touches
            s.floor(-2, n, 40, n + 1, 0)
        for n in range(0, 40, 2):
            s.floor(3, n, 5, n + 2, 6).floor(5, n, 12, n + 2, 6, h1=0).floor(30, n, 38, n + 2, -0.5, terrain=9)
        for k in range(13):
            s.block(14, 3 * k, 16, 3 * k + 1.5, 0, 3).block(18 + k * 0.13, 3 * k + 0.37, 20, 3 * k + 2.11, 0, 0.8)
        s.stairs(22, 0, 28, 39.9, 0, 5, 12)
        rng = np.random.default_rng(5)
        for c in rng.uniform([0, 0, 1], [38, 38, 9], (150, 3)):
            s.tris.append(c + rng.uniform(-3, 3, (3, 3)) * (1, 1, 0.4))
            s.terrain.append(0)
            s.source.append(0)
        return s

    def limited(self, limit, runs):
        """Recast with room for `limit` spans: past it the bake's file has what bake.cpp leaves there, zeros."""
        real = subprocess.run

        def run_(cmd, **kw):
            done = real(cmd, **kw)
            if len(cmd) == 3 and cmd[2].endswith('.rmsp'):
                with open(cmd[2], 'r+b') as fh:
                    head = '<4sIii3f2fII'
                    n = struct.unpack(head, fh.read(struct.calcsize(head)))[-2]
                    runs.append(n)
                    at = fh.tell()
                    for size in (4, 4, 2, 1, 1, 16):          # i, j, y, h, area, nbr
                        if n > limit:
                            fh.seek(at + limit * size)
                            fh.write(bytes((n - limit) * size))
                        at += n * size
            return done
        return mock.patch.object(bake, 'MAX_SPANS', limit), mock.patch.object(bake.subprocess, 'run', run_)

    def test_more_spans_than_recast_can_number(self):
        whole = run(os.path.join(self.root, 'a'), self.soup(), [box('e', 1, 5, 1)])
        want = bake.load_spans(whole.path('nav', 'main.spans.npz'))
        n = len(want['y'])
        for limit in (n - 1, n // 3, n // 4):
            with self.subTest(limit=limit, spans=n):
                runs = []
                a, b = self.limited(limit, runs)
                with a, b:
                    joined = run(os.path.join(self.root, str(limit)), self.soup(), [box('e', 1, 5, 1)])
                self.assertGreater(len(runs), 2)
                if limit == n // 4:             # one of the strips is itself over the limit, and is halved
                    self.assertTrue([r for r in runs[1:] if r > limit], runs)
                got = bake.load_spans(joined.path('nav', 'main.spans.npz'))
                self.assertEqual(list(got), list(want))
                for k in want:                  # exactly the bake that Recast makes with room for all, links and all
                    self.assertEqual(np.asarray(got[k]).dtype, np.asarray(want[k]).dtype, k)
                    np.testing.assert_array_equal(got[k], want[k], k)
                r, w = reach.load(joined), reach.load(whole)
                for k in w:
                    np.testing.assert_array_equal(r[k], w[k], k)

    def test_a_row_over_the_limit_stops(self):
        a, b = self.limited(300, [])            # the triangles at one row make more spans than that
        with a, b, self.assertRaisesRegex(ValueError, 'more than Recast can number'):
            run(self.root, self.soup(), stages=('bake',))

    def test_blocks_change_no_result(self):
        # reach and walkable read links and triangles in blocks, for the memory: the same for every size of them
        boxes = [box('e', 1, 5, 1), door(4, 20, 6)]
        want = run(os.path.join(self.root, 'a'), self.soup(), boxes, max_drop=3.0)
        with mock.patch.object(reach, 'BLOCK', 997), mock.patch.object(walkable, 'ASSIGN_TRIS', 7):
            got = run(os.path.join(self.root, 'b'), self.soup(), boxes, max_drop=3.0)
        r, w = reach.load(got), reach.load(want)
        for k in w:
            np.testing.assert_array_equal(r[k], w[k], k)
        for name in ('walkable.geojson', 'edges.geojson', 'summary.json'):
            with open(got.path('geometry', name), 'rb') as a, open(want.path('geometry', name), 'rb') as b:
                self.assertEqual(a.read(), b.read(), name)

    def test_a_bake_at_the_limit_is_baked_once(self):
        whole = run(os.path.join(self.root, 'a'), self.soup(), stages=('bake',))
        n = len(bake.load_spans(whole.path('nav', 'main.spans.npz'))['y'])
        runs = []
        a, b = self.limited(n, runs)
        with a, b:
            run(os.path.join(self.root, 'b'), self.soup(), stages=('bake',))
        self.assertEqual(runs, [n])


@unittest.skipUnless(HAVE_RECAST, 'Recast not fetched (python -m tools.mapgen build-recast)')
class ReachOffTests(unittest.TestCase):
    """Zones with three or more maps: no flood, every floor counts, and floors over each other keep their levels."""
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def floors(self, soup):
        """{level: its floor} as walkable.geojson has it, and frame.json's levels."""
        b = run(self.root, soup, reach='off')
        out = {}
        for f in kinds(b, 'walkable'):
            out.setdefault(f['properties']['level'], []).append(f['geometry'])
        return {k: shapely.union_all(v) for k, v in out.items()}, b.frame()['levels']

    def test_bridge_is_a_level_of_its_own(self):
        """A bridge from ledge to ledge over a hall: the ledges and the hall are the lowest floor, as without the bridge,
        and nothing under it is lost."""
        hall = Soup().floor(0, 0, 30, 30, 0).block(0, 30, 30, 36, 0, 5).block(0, -6, 30, 0, 0, 5)
        without, _ = self.floors(hall)
        got, levels = self.floors(hall.floor(12, 0, 17, 30, 5))
        self.assertEqual([x['level'] for x in levels], [0, 1])
        self.assertLess(got[0].symmetric_difference(without[0]).area, 0.5)
        self.assertAlmostEqual(got[1].area, 150, delta=8)
        self.assertAlmostEqual(levels[1]['h'][0], 5, delta=0.2)
        self.assertLess(got[1].difference(got[0]).area, 0.5)

    def test_floor_nobody_reaches_stays(self):
        """Two rooms with no way between them and no entry: both are floor, on one level."""
        got, levels = self.floors(Soup().floor(0, 0, 10, 10, 0).floor(20, 0, 30, 10, 8))
        self.assertEqual([x['level'] for x in levels], [0])
        self.assertAlmostEqual(got[0].area, 200, delta=2)

    def test_three_storeys(self):
        got, _ = self.floors(Soup().floor(0, 0, 20, 20, 0).floor(0, 0, 20, 20, 5).floor(0, 0, 12, 20, 10))
        self.assertEqual({k: round(g.area, -1) for k, g in got.items()}, {0: 400, 1: 400, 2: 240})


class EdgeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def inner(self, b):
        return [e['geometry'] for e in edges(b, 'inner')]

    def test_two_floors_apart_give_an_inner_edge(self):
        s = Soup().floor(0, 0, 10, 30, 0).floor(10, 0, 20, 30, 6)
        b = run(self.root, s, [box('e', 5, 5, 1), box('e', 15, 5, 7, bid='e1')])
        lines = self.inner(b)
        self.assertTrue(lines)
        u = np.mean([np.mean([x for x, _ in ln.coords]) for ln in lines])
        self.assertAlmostEqual(u, 10, delta=0.3)
        self.assertEqual({e['properties']['side'] for e in edges(b, 'inner')}, {'rise'})

    def test_stair_has_no_inner_edge_across_it(self):
        s = Soup().floor(0, 0, 10, 30, 0).floor(10, 0, 20, 30, 6)
        s.stairs(4, 12, 10, 18, 0, 6, 12)               # stairs up to the high floor at n 12-18
        b = run(self.root, s, [box('e', 5, 5, 1)])
        self.assertEqual(spans_at(b, 15, 25)[1], [True])  # the high floor is reached over the stairs
        wall_line = shapely.union_all(self.inner(b))
        self.assertGreater(wall_line.length, 15)           # along the wall
        self.assertLess(wall_line.intersection(shapely.box(9, 13, 11, 17)).length, 0.5)   # not across the stair

    def test_side_by_side_pieces_give_one_line(self):
        s = Soup().floor(0, 0, 10, 30, 0).floor(10, 0, 20, 30, 3)
        b = run(self.root, s, [box('e', 5, 5, 1), box('e', 15, 5, 4, bid='e1')])
        near = [e for e in edges(b) if e['geometry'].distance(LineString([(10, 485), (10, 509)])) < 0.5]
        self.assertTrue(near)
        cover = shapely.union_all([e['geometry'] for e in near]).intersection(shapely.box(9, 486, 11, 508))
        self.assertLess(cover.length, 22.0 * 1.15)        # one line along the 22-unit stretch, not two

    def test_fence_between_floors_gives_one_line_and_two_fills(self):
        s = Soup().floor(0, 0, 30, 30, 0).block(14.85, 0, 15.15, 30, 0, 1.5)
        b = run(self.root, s, [box('e', 5, 5, 1), box('e', 25, 5, 1, bid='e1')])
        walk = kinds(b, 'walkable')
        self.assertEqual(len(walk), 2)
        fence = [e['geometry'] for e in edges(b) if e['geometry'].distance(LineString([(15, 485), (15, 509)])) < 0.6]
        cover = shapely.union_all(fence).intersection(shapely.box(13, 486, 17, 508))
        self.assertGreater(cover.length, 18)
        self.assertLess(cover.length, 22.0 * 1.15)

    def test_corridor_keeps_its_outline_and_no_inner_edges(self):
        s = Soup().floor(0, 0, 30, 6, 0).wall(0, 0, 30, 0, 0, 4).wall(0, 6, 30, 6, 0, 4)
        b = run(self.root, s, [box('e', 5, 3, 1)])
        self.assertEqual(edges(b, 'inner'), [])
        walk = kinds(b, 'walkable')
        self.assertEqual(len(walk), 1)
        self.assertAlmostEqual(walk[0]['geometry'].area, 180, delta=6)

    def test_water_touching_kept_water_below_left_out(self):
        s = Soup().floor(0, 0, 10, 20, 0).floor(10, 0, 20, 20, 0, terrain=9)
        b = run(self.root, s, [box('e', 5, 5, 1)])
        self.assertEqual(len(kinds(b, 'water')), 1)
        s = Soup().floor(0, 0, 10, 20, 0).floor(10, 0, 20, 20, -2, terrain=9)
        b = run(self.root, s, [box('e', 5, 5, 1)])
        self.assertEqual(kinds(b, 'water'), [])
        self.assertEqual(len(b.read_json('geometry', 'summary.json')['water']), 1)

    @staticmethod
    def hollow(terrain, bed=-6, under=True):
        """Floor with a square hollow 8 yalms wide, steep sides and water at the bottom, which goes on under the floor round it."""
        s = Soup()
        for x0, n0, x1, n1 in ((0, 0, 30, 10), (0, 20, 30, 30), (0, 10, 10, 20), (20, 10, 30, 20)):
            s.floor(x0, n0, x1, n1, 0)
        for x0, n0, x1, n1 in ((10, 10, 20, 10), (10, 20, 20, 20), (10, 10, 10, 20), (20, 10, 20, 20)):
            s.wall(x0, n0, x1, n1, bed, 0)
        return s.floor(*((2, 2, 28, 28) if under else (11, 11, 19, 19)), bed, terrain=terrain)

    def test_the_water_of_a_hollow_is_a_kind_of_its_own(self):
        seed = [box('e', 5, 5, 1)]
        for terrain, under in ((9, True), (9, False), (8, False)):
            with self.subTest(terrain=terrain, under=under):
                b = run(self.root, self.hollow(terrain, under=under), seed)
                bed, = kinds(b, 'water_bed')
                p = bed['properties']
                self.assertEqual((p['terrain'], round(p['rim'] - p['h'][1])), (terrain, 6))
                self.assertAlmostEqual(bed['geometry'].area, 100 if under else 64, delta=12)      # what is under the floor is left out
                self.assertEqual(kinds(b, 'water'), [])
                walk = shapely.union_all([f['geometry'] for f in kinds(b, 'walkable')])
                self.assertAlmostEqual(walk.area, 800, delta=25)
                self.assertLess(walk.intersection(bed['geometry']).area, 2)

    def test_a_dry_hollow_and_water_people_reach_are_no_beds(self):
        seed = [box('e', 5, 5, 1)]
        self.assertEqual(kinds(run(self.root, self.hollow(1, under=False), seed), 'water_bed'), [])
        beside = Soup().floor(0, 0, 10, 20, 0).floor(10, 0, 20, 20, 0, terrain=9)
        self.assertEqual(kinds(run(self.root, beside, seed), 'water_bed'), [])
        shallow = Soup().floor(0, 0, 10, 20, 0).floor(10, 0, 20, 20, 0, terrain=8)
        self.assertEqual(kinds(run(self.root, shallow, seed), 'water_bed'), [])
        drain = Soup().floor(0, 0, 30, 30, 0).floor(5, 5, 15, 15, -4, terrain=9)                 # all under the floor
        self.assertEqual(kinds(run(self.root, drain, seed), 'water_bed'), [])

    def test_a_lake_is_no_bed_and_sheets_over_each_other_are_one(self):
        seed = [box('e', 5, 5, 1)]
        with mock.patch.object(walkable, 'BED_MOST', 50.0):
            self.assertEqual(kinds(run(self.root, self.hollow(9, under=False), seed), 'water_bed'), [])
        b = run(self.root, self.hollow(9, bed=-8, under=False).floor(11, 11, 19, 19, -4, terrain=9), seed)
        bed, = kinds(b, 'water_bed')
        self.assertAlmostEqual(bed['properties']['water'], -4, delta=0.1)

    def test_beds_with_reach_off(self):
        """All dry floor counts as reached there, the shallow water at the bottom of a hollow too."""
        for terrain in (9, 8):
            b = run(self.root, self.hollow(terrain, under=False), reach='off')
            self.assertEqual([f['properties']['terrain'] for f in kinds(b, 'water_bed')], [terrain])

    def test_outline_side_drop_and_rise(self):
        s = Soup().floor(0, 0, 10, 20, 0).floor(10, 0, 20, 20, -4).wall(0, 0, 0, 20, 0, 4)
        b = run(self.root, s, [box('e', 5, 5, 1)])
        sides = {}
        for e in edges(b, 'outline'):
            c = e['geometry'].centroid
            sides.setdefault(e['properties']['side'], []).append(c.x)
        self.assertIn('drop', sides)
        self.assertAlmostEqual(np.mean(sides['drop']), 10, delta=1)
        self.assertIn('rise', sides)
        self.assertAlmostEqual(np.mean(sides['rise']), 0, delta=1)


class PureTests(unittest.TestCase):
    def test_cover_hits_cell_centres(self):
        tri = np.array([[[0, 0], [4, 0], [0, 4]]], float)
        t, r, c, z = raster.cover(tri, np.array([[1.0, 1.0, 1.0]]), (8, 8))
        self.assertEqual(len(t), 10)                      # centres (c + .5, r + .5) with c + r + 1 <= 4
        self.assertTrue(np.allclose(z, 1.0))

    def test_cover_centroid_for_small_triangles(self):
        tri = np.array([[[1.1, 1.1], [1.3, 1.1], [1.1, 1.3]]], float)
        t, r, c, z = raster.cover(tri, np.zeros((1, 3)), (4, 4))
        self.assertEqual(len(t), 0)
        t, r, c, z = raster.cover(tri, np.zeros((1, 3)), (4, 4), centroids=True)
        self.assertEqual((r.tolist(), c.tolist()), ([1], [1]))

    def test_zbuffer_keeps_highest(self):
        t, r, c, z = np.array([0, 1]), np.array([0, 0]), np.array([0, 0]), np.array([1.0, 3.0])
        zb, ti = raster.zbuffer(t, r, c, z, (2, 2))
        self.assertEqual((zb[0, 0], ti[0, 0]), (3.0, 1))
        self.assertTrue(np.isnan(zb[1, 1]))

    def test_tilted_plane_gradient(self):
        tri = np.array([[[0, 0], [64, 0], [64, 64]], [[0, 0], [64, 64], [0, 64]]], float)
        h = np.array([[0, 8, 8], [0, 8, 0]], float)      # rises 8 yalm eastwards over 64 map units
        r = heights.level_raster(tri, h, 512)[:200, :200]
        row = r[100, 10:250 // 2]
        self.assertTrue(np.all(np.diff(row[np.isfinite(row)]) > 0))
        self.assertAlmostEqual(float(np.nanmax(r) - np.nanmin(r)), 8, delta=0.2)

    def test_two_levels_give_two_rasters(self):
        tri = np.array([[[0, 0], [64, 0], [64, 64]]], float)
        r0 = heights.level_raster(tri, np.zeros((1, 3)), 512)
        r1 = heights.level_raster(tri, np.full((1, 3), 6.0), 512)
        both = np.isfinite(r0) & np.isfinite(r1)
        self.assertTrue(both.any())
        self.assertTrue(np.allclose((r1 - r0)[both], 6.0))

    def test_roof_dropped_by_the_cut_kept_in_full(self):
        s = Soup().floor(0, 0, 30, 30, 0).floor(10, 10, 20, 20, 6)
        tris = s.arrays()
        fr = frame()
        fr['grid'] = 512
        sel = np.ones(len(tris['a']), bool)
        full, _ = render.render(tris, fr, sel, None, -1, 7)
        l0 = np.full((512, 512), np.nan, np.float32)
        l0[482:512, 0:30] = 0.0
        cut = render.cut_surface(l0, 1.0, 3.0)
        cut0, zb = render.render(tris, fr, sel, cut, -1, 7)
        roof_px = (15, 512 - 15)                          # (col, row) of the roof's centre
        self.assertNotEqual(full[roof_px[1], roof_px[0], :3].tolist(), cut0[roof_px[1], roof_px[0], :3].tolist())
        self.assertAlmostEqual(float(zb[roof_px[1], roof_px[0]]), 0.0, delta=0.05)

    def test_box_contains_rotated(self):
        b = Box('_0', '_', 0, 0, 0, (4, 2, 0.2), np.pi / 2)
        self.assertTrue(b.contains(np.array([0.05]), np.array([1.9]))[0])
        self.assertFalse(b.contains(np.array([1.9]), np.array([0.05]))[0])

    def test_smooth_runs(self):
        side = np.array(['void'] * 5 + ['rise'] + ['void'] * 5 + ['drop'] * 6, object)
        out = walkable.smooth_runs(side, 3)
        self.assertEqual(out.tolist(), ['void'] * 11 + ['drop'] * 6)

    def test_column_levels(self):
        s = {'i': np.array([0, 0, 0, 1]), 'j': np.array([0, 0, 0, 0]), 'y': np.array([0, 30, 31, 0]),
             'bmin': np.zeros(3), 'ch': 0.1, 'width': 2}
        lev = reach.column_levels(s, np.array([True, True, True, True]), 2.0)
        self.assertEqual(lev.tolist(), [0, 1, 1, 0])

    def test_flood_seed_of(self):
        src, dst = np.array([0, 1, 3]), np.array([1, 2, 4])
        reached, seed = reach.flood(6, src, dst, [0, 3])
        self.assertEqual(reached.tolist(), [True, True, True, True, True, False])
        self.assertEqual(seed.tolist(), [0, 0, 0, 3, 3, -1])

    def test_span_kind(self):
        from shapely.geometry import box as rect
        from tools.mapgen.structure import span_kind
        street_edges = shapely.union_all([LineString([(0, 0), (0, 20)]), LineString([(10, 0), (10, 20)])])
        self.assertEqual(span_kind(rect(-1, 8, 11, 12), street_edges), 'crossing')    # a bar across the street
        self.assertEqual(span_kind(rect(-1, 8, 5, 10), street_edges), 'overhang')     # an eave over one side
        self.assertEqual(span_kind(rect(3, 8, 7, 12), street_edges), 'inside')        # a stage in the middle

    def test_point_in_frame_mapping(self):
        fr = frame()
        cf = walkable.CellFrame({'bmin': np.array([-2.0, 0, -2.0]), 'cs': 0.25}, fr)
        i, j = cf.cell_of(np.array([1.0]), np.array([511.0]))   # world x 1, n 1
        self.assertEqual((int(i[0]), int(j[0])), (12, 12))
        self.assertTrue(Point(1.1, 510.9).within(cf.mask_polygon(i, j)))


    def test_along_is_line_interpolate_point_to_the_bit(self):
        rng = np.random.default_rng(3)
        ring = np.cumsum(rng.normal(0, 3, (400, 2)), axis=0)
        ring = np.vstack([ring, ring[5:6], ring[:1]])          # a repeated vertex (a zero-length segment) and closed
        line = LineString(ring)
        dist = np.r_[0.0, rng.uniform(0, line.length, 3000), line.length, line.length + 1,
                     np.linspace(0, line.length, 500)]
        want = shapely.get_coordinates(shapely.line_interpolate_point(line, dist))
        self.assertTrue(np.array_equal(walkable.along(np.asarray(line.coords), dist), want))


    def test_level_of_piece_takes_each_piece_majority(self):
        rng = np.random.default_rng(4)
        piece, level = rng.integers(0, 40, 5000), rng.integers(0, 6, 5000).astype(np.int16)
        sel = rng.random(5000) < 0.8
        pairs, cnt = np.unique(np.stack([piece[sel], level[sel]], axis=1), axis=0, return_counts=True)
        pairs = pairs[np.lexsort((-cnt, pairs[:, 0]))]
        want = np.zeros(int(piece[sel].max()) + 1, np.int64)
        first = np.r_[True, pairs[1:, 0] != pairs[:-1, 0]]
        want[pairs[first, 0]] = pairs[first, 1]                 # np.unique over rows, as before the int64 keys
        got = walkable.level_of_piece({'main_piece': piece, 'main_level': level}, sel)
        self.assertEqual(got.tolist(), want.tolist())


    def test_components_numbered_in_label_order(self):
        rng = np.random.default_rng(5)
        n = 3000
        nbr = np.where(rng.random((n, 4)) < 0.3, rng.integers(0, n, (n, 4)), -1)
        s, sel = {'y': np.zeros(n), 'nbr': nbr}, rng.random(n) < 0.6
        lab, size = reach.components(s, sel)
        from scipy.sparse import csr_matrix
        from scipy.sparse.csgraph import connected_components
        src, dst = np.repeat(np.arange(n), 4), nbr.ravel()
        e = (dst >= 0) & sel[src] & sel[np.maximum(dst, 0)]
        _, raw = connected_components(csr_matrix((np.ones(e.sum()), (src[e], dst[e])), shape=(n, n)), directed=False)
        uniq, inv = np.unique(raw[sel], return_inverse=True)  # the numbering before: np.unique's inverse
        self.assertEqual(lab[sel].tolist(), inv.tolist())
        self.assertTrue(np.all(lab[~sel] == -1))
        self.assertEqual(size.tolist(), np.bincount(inv, minlength=len(uniq)).tolist())


    def test_span_cache_reads_back_as_numpy_wrote_it(self):
        from tools.mapgen import bake
        arrays = {'i': np.arange(7, dtype=np.int32), 'h': np.array([0.5, np.nan, -2.0]), 'ok': np.array([True, False]),
                  'name': np.array(['main', 'sa408']), 'nbr': np.arange(12).reshape(3, 4), 'cs': np.float64(0.25)}
        with tempfile.TemporaryDirectory() as d:
            bake.save_spans(f'{d}/ours.npz', arrays)
            np.savez_compressed(f'{d}/numpy.npz', **arrays)
            with np.load(f'{d}/ours.npz') as a, np.load(f'{d}/numpy.npz') as b:
                self.assertEqual(a.files, b.files)
                for k in b.files:
                    self.assertEqual(a[k].dtype, b[k].dtype)
                    self.assertTrue(np.array_equal(a[k], b[k], equal_nan=a[k].dtype.kind == 'f'), k)


if __name__ == '__main__':
    unittest.main()
