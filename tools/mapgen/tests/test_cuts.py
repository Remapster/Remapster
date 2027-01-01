"""Features, exit ornaments, door and exit cuts (SPEC-v1.md 6.4 step 6, 6.6), and thinning drawn treads."""
import math
import os
import tempfile
import unittest
from types import SimpleNamespace

from shapely.geometry import LineString, Point, Polygon

from tools import zonedata
from tools.mapgen import features as F
from tools.mapgen import walkable
from tools.mapgen.check import containment, unseeded_doors
from tools.mapgen.tests.soup import HAVE_RECAST, Soup, box, frame, run


def door(x, n, h, rot=0.0, bid='_0'):
    """A door box 2.4 wide (local x), 3.1 tall, 0.2 deep (local n), centred 1.55 above its floor."""
    return box('_', x, n, h + 1.55, 2.4, 3.1, 0.2, rot, bid=bid)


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
        self.assertLess(min(zf['properties']['angle'] % 360, -zf['properties']['angle'] % 360), 1)   # out to the east
        orn = b.read_json('ornaments.json')['generated']
        self.assertEqual([o['id'] for o in orn], ['exit.zone_line:z1', 'exit.passage_stub:z1'])
        self.assertEqual(orn[0]['link'], {'zone': 2})


class PureTests(unittest.TestCase):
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

    def test_markers_come_from_their_place_in_the_world(self):
        """Also on a map with a frame of our own: the old addon's pixels are those of its picture, in another frame (202/0, 2026-12-31)."""
        with tempfile.TemporaryDirectory() as repo:
            os.makedirs(os.path.join(repo, 'zones', '7'))
            old = os.path.join(repo, 'addons', 'remapster', 'metadata', 'zones')
            os.makedirs(old)
            with open(os.path.join(old, '7.json'), 'w') as fh:
                fh.write('{"maps": [{"markers": [{"marker": "protocrystal", "x": 1048, "y": 1072}, {"marker": "homepoint_1", "x": 9, "y": 9}]}]}')

            def write(name, *rows):
                with open(zonedata.path(7, name, repo), 'w') as fh:
                    fh.write(zonedata.text(name, 7, rows))
            row = {'marker': 'zone', 'x': 10, 'y': -20, 'z': 0, 'to': {'zone': 8}, 'ref': 'a'}
            write(zonedata.GENERATED_EXITS, *({**row, 'map': i} for i in (3, 4, None)))
            write(zonedata.EXITS, {'marker': 'protocrystal', 'map': 3, 'x': 20, 'y': -30, 'to': {'zone': 7, 'map': 4}})
            write(zonedata.MARKERS, {'marker': 'homepoint_1', 'map': 3, 'x': 50, 'y': 10}, {'marker': 'homepoint_2', 'map': 4, 'x': 0, 'y': 0},
                  {'marker': 'inn', 'map': None, 'position': 'not converted', 'old_floor': 1, 'old_x': 4, 'old_y': 4})
            for remapster in (1, None):                                       # whether the old addon has the map makes no difference
                frame = {'zone': 7, 'map_id': 3, 'remapster_map': remapster, 's': 0.8, 'record': {'off_x': -100, 'off_y': -50}}
                got = [(m['marker'], m['x'], m['y'], m.get('zone'), m['origin']) for m in F.load_markers(frame, repo)]
                self.assertEqual(got, [('homepoint_1', 560, 168, None, 'hand'), ('protocrystal', 464, 296, 7, 'hand'),
                                       ('zone', 432, 264, 8, 'generated')])
                client = SimpleNamespace(rid_boxes=lambda zone: [])
                _, marks = containment(frame, client, Point(140, 42).buffer(1), None, None, repo)
                self.assertEqual([(m['marker'], m['at'], m['ok']) for m in marks], [('homepoint_1', [140.0, 42.0], True)])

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
