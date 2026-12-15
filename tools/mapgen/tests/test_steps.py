"""Build step 3 tests: features, exit ornaments, door and exit cuts, steps and flights (SPEC.md 6.4 step 6, 6.6, 6.7)."""
import math
import tempfile
import unittest

from shapely.geometry import LineString, Polygon

from tools.mapgen import features as F
from tools.mapgen import steps, walkable
from tools.mapgen.check import unseeded_doors
from tools.mapgen.tests.soup import HAVE_RECAST, Soup, box, frame, run


def door(x, n, h, rot=0.0, bid='_0'):
    """A door box 2.4 wide (local x), 3.1 tall, 0.2 deep (local n), centred 1.55 above its floor."""
    return box('_', x, n, h + 1.55, 2.4, 3.1, 0.2, rot, bid=bid)


def feats(b, kind=None, name='steps.geojson'):
    return [f for f in b.read_features('geometry', name) if kind is None or f['properties']['kind'] == kind]


@unittest.skipUnless(HAVE_RECAST, 'Recast not fetched (python -m tools.mapgen build-recast)')
class StepTests(unittest.TestCase):
    STAGES = ('bake', 'reach', 'walkable', 'heights', 'steps')

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def test_staircase_is_one_flight_climbing_east(self):
        # floor at 0, ten steps of 0.3 over x 10..20 (treads 1 yalm), landing at 3
        s = Soup().floor(0, 0, 10, 6, 0).stairs(10, 0, 20, 6, 0, 3, 10).floor(20, 0, 30, 6, 3)
        b = run(self.root, s, [box('e', 3, 3, 1)], stages=self.STAGES)
        fl = feats(b, 'flight')
        self.assertEqual(len(fl), 1)
        p = fl[0]['properties']
        self.assertIn(p['count'], (9, 10))
        self.assertLess(steps.angle_diff(p['up'], 0.0, 360), 10)          # map angle 0 = east
        self.assertAlmostEqual(p['h'][0], 0.0, delta=0.1)
        self.assertAlmostEqual(p['h'][1], 3.0, delta=0.1)
        for f in feats(b, 'step'):
            self.assertEqual(f['properties']['flight'], fl[0]['id'])
            self.assertGreater(f["geometry"].length, 3.5)      # across the 6-yalm width, less 1 px (1 yalm here) a side

    def test_ramp_gives_no_steps(self):
        s = Soup().floor(0, 0, 10, 6, 0).floor(10, 0, 20, 6, 0, h1=3).floor(20, 0, 30, 6, 3)
        b = run(self.root, s, [box('e', 3, 3, 1)], stages=self.STAGES)
        self.assertEqual(feats(b), [])

    def test_tall_riser_is_an_inner_edge_not_a_step(self):
        # a 1.5-yalm ledge: too tall to walk up, so it is an inner edge and gives no step line
        s = Soup().floor(0, 0, 10, 10, 0).floor(10, 0, 20, 10, 1.5).wall(10, 0, 10, 10, 0, 1.5)
        b = run(self.root, s, [box('e', 3, 3, 1), box('e', 15, 5, 2.5, bid='e1')], stages=self.STAGES)
        self.assertEqual(feats(b, 'step'), [])
        inner = [e for e in b.read_features('geometry', 'edges.geojson') if e['properties']['kind'] == 'inner']
        self.assertGreater(sum(e['geometry'].length for e in inner), 8.0)

    def test_fields_keep_only_flights(self):
        # one loose step and a flight; with loose_steps off (fields) only the flight's treads stay
        s = Soup().floor(0, 0, 10, 6, 0).stairs(10, 0, 20, 6, 0, 3, 10).floor(20, 0, 30, 6, 3)
        s.floor(0, 8, 30, 14, 0).floor(15, 8, 30, 14, 0.4).wall(15, 8, 15, 14, 0, 0.4)
        s.floor(-2, 0, 0, 14, 0)
        b = run(self.root, s, [box('e', 3, 3, 1)], stages=self.STAGES, loose_steps=True)
        self.assertTrue([f for f in feats(b, 'step') if not f['properties']['flight']])    # the 0.4 ledge
        with tempfile.TemporaryDirectory() as root:
            b = run(root, s, [box('e', 3, 3, 1)], stages=self.STAGES, loose_steps=False)
            st = feats(b, 'step')
        self.assertTrue(st)
        self.assertTrue(all(f['properties']['flight'] for f in st))

    def test_low_kerb_is_dropped(self):
        # a 0.2 riser only 0.6 yalm long is shorter than min_step_len
        s = Soup().floor(0, 0, 20, 10, 0).floor(10, 4, 10.6, 4.6, 0.2).wall(10, 4, 10, 4.6, 0, 0.2)
        b = run(self.root, s, [box('e', 3, 3, 1)], stages=self.STAGES)
        self.assertEqual(feats(b, 'step'), [])


@unittest.skipUnless(HAVE_RECAST, 'Recast not fetched (python -m tools.mapgen build-recast)')
class CutTests(unittest.TestCase):
    STAGES = ('bake', 'reach', 'features', 'walkable')

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def test_door_cuts_the_facade(self):
        # street n 0..10 in front of a closed building (n 10..20); a door on the facade at x 15
        s = Soup().floor(0, 0, 30, 10, 0).block(0, 10, 30, 20, 0, 5)
        b = run(self.root, s, [box('e', 5, 5, 1), door(15, 10.1, 0, bid='_7')], stages=self.STAGES)
        edges = b.read_features('geometry', 'edges.geojson')
        cut = [e for e in edges if e['properties'].get('cut') == 'door']
        self.assertEqual([e['id'] for e in cut], ['door._7'])
        g = cut[0]['geometry']
        self.assertAlmostEqual(g.length, 2.4, delta=0.5)
        self.assertLess(abs(g.centroid.x - 15), 0.5)
        self.assertEqual(cut[0]['properties']['was'], 'wall_built')
        # the facade either side of the door is still a wall
        facade = [e for e in edges if not e['properties'].get('cut') and e['geometry'].distance(g) < 0.1]
        self.assertEqual(len(facade), 2)

    def test_door_above_the_street_does_not_cut_it(self):
        # the same door 6 yalm up on a 10-yalm building (no floor near the door): the street outline stays a wall
        s = Soup().floor(0, 0, 30, 10, 0).block(0, 10, 30, 20, 0, 10)
        b = run(self.root, s, [box('e', 5, 5, 1), door(15, 10.1, 6, bid='_7')], stages=self.STAGES)
        self.assertEqual([e for e in b.read_features('geometry', 'edges.geojson') if e['properties'].get('cut')], [])

    def test_exit_cuts_the_corridor_end_only(self):
        # a corridor along x; a zone line across it at x 26 (thin along x) linking a box in zone 2
        s = Soup().floor(0, 0, 32, 6, 0).wall(0, 0, 32, 0, 0, 4).wall(0, 6, 32, 6, 0, 4)
        zl = box('z', 26, 3, 3, 2.0, 10.0, 10.0, bid='z1', link='z9')
        dest = box('z', 0, 0, 0, bid='z9', zone=2)
        b = run(self.root, s, [box('e', 3, 3, 1), zl, dest], stages=self.STAGES)
        edges = b.read_features('geometry', 'edges.geojson')
        cut = [e for e in edges if e['properties'].get('cut') == 'exit']
        self.assertEqual(len(cut), 1)
        g = cut[0]['geometry']
        self.assertAlmostEqual(g.length, 6.0, delta=0.8)                 # across the corridor
        x0, y0, x1, y1 = g.bounds
        self.assertLess(x1 - x0, 0.6)                                    # runs along n, at the corridor end
        # the side walls are not cut
        sides = [e for e in edges if not e['properties'].get('cut') and e['geometry'].length > 20]
        self.assertEqual(len(sides), 2)
        zf = [f for f in b.read_features('geometry', 'features.geojson') if f['id'] == 'zone_line.z1'][0]
        self.assertEqual(zf['properties']['dest_zone'], 2)
        self.assertLess(steps.angle_diff(zf['properties']['angle'], 0.0, 360), 1)   # out to the east
        orn = b.read_json('ornaments.json')['generated']
        self.assertEqual([o['id'] for o in orn], ['exit.zone_line:z1', 'exit.passage_stub:z1'])
        self.assertEqual(orn[0]['link'], {'zone': 2})


class PureTests(unittest.TestCase):
    def test_flights_group_parallel_close_lines(self):
        lines = [LineString([(k, 0), (k, 6)]) for k in range(4)]
        self.assertEqual(steps.flights(lines, 1.5), [[0, 1, 2, 3]])
        self.assertEqual(steps.flights([LineString([(2 * k, 0), (2 * k, 6)]) for k in range(4)], 1.5), [])
        self.assertEqual(steps.flights(lines[:2], 1.5), [])

    def test_flights_need_overlap_and_parallel(self):
        shifted = [LineString([(k, 10 * k), (k, 10 * k + 6)]) for k in range(4)]     # no overlap along the steps
        self.assertEqual(steps.flights(shifted, 1.5), [])
        fan = [LineString([(0, 0), (6 * math.cos(math.radians(30 * k)), 6 * math.sin(math.radians(30 * k)))])
               for k in range(4)]
        self.assertEqual(steps.flights(fan, 1.5), [])

    def test_dense_treads_thinned_for_drawing(self):
        from tools.mapgen.assemble import MIN_TREAD_U, shown_treads
        treads = [{'id': f't{k}', 'geometry': LineString([(0.3 * k, 0), (0.3 * k, 4)])} for k in range(10)]
        shown = shown_treads(treads, 0.0)
        self.assertEqual(shown, {'t0', 't4', 't8'})                       # 1.2 apart, the first >= MIN_TREAD_U
        self.assertGreaterEqual(1.2, MIN_TREAD_U)
        self.assertEqual(shown_treads(treads, 180.0), {'t9', 't5', 't1'})  # counted from the bottom of the flight

    def test_climb_angle(self):
        self.assertAlmostEqual(steps.climb_angle(1.0, 0.0, 1), 0.0)
        self.assertAlmostEqual(steps.climb_angle(0.0, 1.0, -1), 270.0)

    def test_hand_placed_marker_wins(self):
        hand = [{'marker': 'zone', 'x': 100, 'y': 100, 'zone': 110}, {'marker': 'homepoint_1', 'x': 500, 'y': 500}]
        gen = [{'marker': 'zone', 'x': 180, 'y': 130, 'zone': 110, 'ref': 'z1->110/z2'},
               {'marker': 'zone', 'x': 120, 'y': 100, 'zone': 244, 'ref': 'z3->244/z4'},
               {'marker': 'homepoint_2', 'x': 520, 'y': 500}]
        out = F.merge_markers(hand, gen)
        self.assertEqual(out[0]['replaces'], 'z1->110/z2')                    # same family, same zone
        self.assertEqual(out[1]['replaces'], 'homepoint_2')                   # homepoint family
        self.assertEqual([m['origin'] for m in out], ['hand', 'hand', 'generated'])
        self.assertEqual(out[2]['zone'], 244)                                 # another destination is kept

    def test_exit_direction_and_map_angle(self):
        b = box('z', 10, 10, 0, 2.0, 10.0, 10.0)               # thin along x
        self.assertEqual(F.exit_direction(b, (0, 10)), (1.0, 0.0))
        d = F.exit_direction(b, (20, 10))
        self.assertAlmostEqual(d[0], -1.0)
        self.assertAlmostEqual(F.map_angle(1, 0), 0.0)
        self.assertAlmostEqual(F.map_angle(0, 1), 270.0)        # north is up the map
        self.assertAlmostEqual(F.map_angle(0, -1), 90.0)
        wide = box('z', 0, 0, 0, 10.0, 10.0, 2.0, rot=-math.pi / 2)   # thin along local n, which turns to -x
        d = F.exit_direction(wide, (5, 0))
        self.assertAlmostEqual(d[0], -1.0, places=6)
        self.assertAlmostEqual(d[1], 0.0, places=6)

    def test_label_block_alignment(self):
        self.assertEqual(F.label_block(0, 'x')['align'], 'left')
        self.assertEqual(F.label_block(180, 'x')['align'], 'right')
        lb = F.label_block(90, 'x')
        self.assertEqual((lb['align'], lb['valign']), ('center', 'top'))
        self.assertEqual(lb['offset'], [0.0, 48.0])

    def test_cut_edges(self):
        fr = frame()
        door_feat = {'properties': {'kind': 'door', 'rid': '_1', 'world': [10.0, 500.0, 1.55],
                                    'size': [2.4, 3.1, 0.2], 'rot': 0.0}}
        cuts = F.cuts_from_features(fr, [door_feat], 1.0)
        self.assertEqual(len(cuts), 1)
        v = 512 - 500
        facade = {'type': 'Feature', 'id': 'edge.0.a', 'geometry': LineString([(0, v), (20, v)]),
                  'properties': {'kind': 'outline', 'level': 0, 'side': 'rise', 'line_class': 'wall_built'}}
        across = {'type': 'Feature', 'id': 'edge.0.b', 'geometry': LineString([(10, v - 5), (10, v + 5)]),
                  'properties': {'kind': 'outline', 'level': 0, 'side': 'rise', 'line_class': 'wall_built'}}
        out, lengths = walkable.cut_edges([facade, across], cuts, lambda u, v_, lo, hi: True, set())
        door_lines = [e for e in out if e['properties'].get('cut')]
        self.assertEqual([e['id'] for e in door_lines], ['door._1'])
        self.assertAlmostEqual(door_lines[0]['geometry'].length, 2.4, places=3)
        self.assertAlmostEqual(lengths['door'], 2.4, places=2)
        self.assertIn('edge.0.b', [e['id'] for e in out])                     # the crossing line is untouched
        self.assertEqual(len([e for e in out if not e['properties'].get('cut')]), 3)
        out, _ = walkable.cut_edges([facade], cuts, lambda *a: False, set())   # no floor at the door's height
        self.assertEqual([e['id'] for e in out], ['edge.0.a'])

    def test_unseeded_doors_across_bakes(self):
        summary = {'main': {'seeds': [{'id': '_a', 'kind': '_', 'spans': 0}, {'id': '_b', 'kind': '_', 'spans': 3}]},
                   'sa1': {'seeds': [{'id': '_a', 'kind': '_', 'spans': 5}, {'id': '_c', 'kind': '_', 'spans': 0}]}}
        self.assertEqual(unseeded_doors(summary), ['_c'])

    def test_cut_polygon_grows_door_depth_only(self):
        fr = frame()
        c = F.cuts_from_features(fr, [{'properties': {'kind': 'door', 'rid': '_1', 'world': [10.0, 500.0, 1.55],
                                                      'size': [2.4, 3.1, 0.2], 'rot': 0.0}}], 1.0)[0]
        x0, y0, x1, y1 = c.poly.bounds
        self.assertAlmostEqual(x1 - x0, 2.4)
        self.assertAlmostEqual(y1 - y0, 0.2 + 2 * F.DOOR_REACH)
        self.assertIsInstance(c.poly, Polygon)
        self.assertAlmostEqual(abs(c.axis[0]), 1.0)


if __name__ == '__main__':
    unittest.main()
