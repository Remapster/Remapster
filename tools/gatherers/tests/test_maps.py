import contextlib
import io
import json
import os
import tempfile
import unittest
from unittest import mock

from tools import zonedata
from tools.gatherers import cli, maps, output
from tools.gatherers.dat import MapRecord
from tools.gatherers.gatherers import Marker

R230 = MapRecord(230, 0, 1, 4, -288, -272, 5476)
R151 = [MapRecord(151, 1, 2, 2, -288, -256, 1), MapRecord(151, 15, 1, 2, -288, -256, 2)]
BOX = {'x1': -5, 'x2': 5, 'y1': -5, 'y2': 5, 'z1': -5, 'z2': 5}


class ChooseMap(unittest.TestCase):
    def test_pixel(self):
        # z6e4 (Southern San d'Oria -> Northern) is at x 0, north 58: 1152, 902 on the 2048 map
        px, py = maps.Zone(230, [R230]).pixel(0, 0, 58)
        self.assertEqual((round(px), round(py)), (1152, 902))

    def test_single_map(self):
        self.assertEqual(maps.Zone(230, [R230]).place(0, 58, -8), (maps.Placement(0, 'single map'), None))

    def test_the_map_of_a_capture_wins(self):
        z = maps.Zone(151, R151, [{'old_floor': 1, 'map': 1, 'boxes': [BOX]}])
        self.assertEqual(z.choose_map(0, 0, 0, map_id=15), (15, 'capture map_id'))
        self.assertEqual(z.choose_map(0, 0, 0), (1, 'floors.json'))
        self.assertEqual(z.choose_map(9, 0, 0), (None, 'map unknown'))

    def test_a_box_of_an_old_floor_without_a_map(self):
        z = maps.Zone(5, [R230], [{'old_floor': 2, 'map': None, 'boxes': [BOX]}])
        self.assertEqual(z.choose_map(0, 0, 0), (None, 'on old floor 2, which has no map'))
        self.assertEqual(z.choose_map(9, 0, 0), (0, 'single map'))

    def test_a_map_of_our_own(self):
        own = [MapRecord(230, 101, None, 4, -272, -272, None)]
        z = maps.Zone(230, [R230], [{'old_floor': 20, 'map': 101, 'boxes': [BOX]}], own=own)
        self.assertEqual(z.place(0, 0, 0), (maps.Placement(101, 'floors.json'), None))
        self.assertEqual(z.pixel(101, 0, 0), (1088, 1088))
        self.assertEqual(z.place(9, 0, 0), (maps.Placement(0, 'single map'), None))      # the game still has one map

    def test_the_records_of_our_own_maps(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(maps.own_records(9, d), [])
            os.makedirs(os.path.join(d, 'zones', '9'))
            with open(zonedata.path(9, maps.PATCH, d), 'w', encoding='utf-8') as fh:
                json.dump({'maps': [{'id': 105, 'name': None, 'scale': 4, 'off_x': -272, 'off_y': -270, 'boxes': []}], 'moves': []}, fh)
            self.assertEqual(maps.own_records(9, d), [MapRecord(9, 105, None, 4, -272, -270, None)])
            client = mock.Mock(**{'map_records.return_value': {}})
            self.assertEqual(maps.Atlas(client, d).zone(9).pixel(105, 0, 0), (1088, 1080))

    def test_a_box_that_only_has_a_scale_chooses_nothing(self):
        z = maps.Zone(151, R151, [{'old_floor': 1, 'map': 1, 'boxes': [{'scale': 0.4, 'x_offset': 1, 'y_offset': 1}]}])
        self.assertEqual(z.choose_map(0, 0, 0), (None, 'map unknown'))

    def test_community_boxes(self):
        self.assertEqual(maps.Zone(151, R151, community=[(15, BOX), (15, BOX)]).choose_map(0, 0, 0), (15, 'community boxes'))
        self.assertEqual(maps.Zone(151, R151, community=[(15, BOX), (1, BOX)]).choose_map(0, 0, 0), (None, 'map not clear: [1, 15]'))

    def test_off_the_map_and_without_one(self):
        self.assertEqual(maps.Zone(230, [R230]).place(5000, 0, 0), (None, 'off map 0 (17152, 1088)'))
        self.assertEqual(maps.Zone(67).place(0, 0, 0), (None, 'the game has no map of the zone'))


class Files(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.dir = folder.name

    def test_exits_and_markers_have_their_own_files(self):
        exit_ = Marker('zone', 'zonelines', (1.00049, 2, -3), 'own', 'dat_rid', 'a->8/b', dest_zone=8, dest_map=2)
        point = Marker('homepoint_1', 'travel', (4, 5, 6), 'own', 'live_capture', 'c', {'id': 1, 'index': 1, 'name': 'Home Point #1'})
        made = output.entries([(exit_, maps.Placement(None, 'map unknown')), (point, maps.Placement(0, 'single map'))])
        output.write_zone(self.dir, 7, made, {})
        self.assertEqual(sorted(os.listdir(os.path.join(self.dir, '7'))), ['exits.generated.json', 'markers.generated.json'])
        with open(os.path.join(self.dir, '7', 'exits.generated.json')) as fh:
            self.assertEqual(json.load(fh)['exits'], [{
                'marker': 'zone', 'map': None, 'x': 1.0, 'y': 2.0, 'z': -3.0, 'position': 'exact', 'to': {'zone': 8, 'map': 2},
                'gatherer': 'zonelines', 'tier': 'own', 'source': 'dat_rid', 'ref': 'a->8/b', 'map_by': 'map unknown'}])
        output.write_zone(self.dir, 7, made[:1], {})                      # the exit is gone in the next run, and its file with it
        self.assertEqual(os.listdir(os.path.join(self.dir, '7')), ['markers.generated.json'])

    def test_a_run_removes_the_file_of_a_zone_that_has_nothing_any_more(self):
        os.makedirs(os.path.join(self.dir, '298'))
        old = os.path.join(self.dir, '298', 'exits.generated.json')
        open(old, 'w').close()
        clone = mock.Mock(**{'return_value.zone.return_value': maps.Zone(298, clone=279)})
        with mock.patch.object(cli, 'Client'), mock.patch.object(cli.maps, 'Atlas', clone), contextlib.redirect_stdout(io.StringIO()):
            cli.main(['--zones', '298', '--gatherers', 'travel', '--out', self.dir, '--captures'])
        self.assertFalse(os.path.exists(old))

    def test_a_run_of_some_gatherers_may_not_write_over_zones(self):
        for out in ('zones', 'zones/', './zones'):
            with self.assertRaisesRegex(SystemExit, 'give another --out'):
                cli.main(['--repo', self.dir, '--gatherers', 'travel', '--out', os.path.join(self.dir, out)])

    def test_one_entry_a_line(self):
        text = zonedata.text('exits.json', 7, [{'marker': 'a'}, {'marker': 'b'}])
        self.assertEqual(text, '{\n "format": "remapster-exits/1",\n "zone": 7,\n "exits": [\n  {"marker": "a"},\n  {"marker": "b"}\n ]\n}\n')


if __name__ == '__main__':
    unittest.main()
