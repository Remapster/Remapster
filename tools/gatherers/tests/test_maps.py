import os
import unittest

from tools.gatherers import maps
from tools.gatherers.dat import MapRecord

R230 = MapRecord(230, 0, 1, 4, -288, -272, 5476)


def zone(maps_, records=(R230,), community=None):
    return maps.Zone(230, {'maps': maps_}, list(records), community)


class Projection(unittest.TestCase):
    def test_record_transform(self):
        # z6e4 (Southern San d'Oria -> Northern) is at x 0, north 58: 1152, 902 on the 2048 art
        px, py = maps.record_transform(R230, 0, 58)
        self.assertEqual((round(px * 4), round(py * 4)), (1152, 902))

    def test_box_transform(self):
        b = {'scale': 0.4, 'x_offset': 145, 'y_offset': 136}
        self.assertEqual(maps.box_transform(b, 0, 58), (290, 2 * (-0.4 * 58 + 136)))
        self.assertIsNone(maps.box_transform({'scale': 0.4}, 0, 0))

    def test_single_map_uses_record(self):
        p, why = zone([{'width': 2048, 'height': 2048}]).place(0, 58, -8)
        self.assertIsNone(why)
        self.assertEqual((p.map_index, p.x, p.y), (1, 1152, 902))
        self.assertTrue(p.projected_by.startswith('client map record'))

    def test_zone_bounds_transform_wins(self):
        box = {'x1': -10, 'x2': 10, 'y1': 0, 'y2': 100, 'z1': -50, 'z2': 50, 'scale': 0.4, 'x_offset': 145, 'y_offset': 136}
        p, _ = zone([{'bounds': [box]}]).place(0, 58, -8)
        self.assertEqual(p.projected_by, 'zone bounds transform')
        self.assertEqual(p.x, 1160)

    def test_capture_map_id_picks_floor(self):
        recs = [MapRecord(151, 1, 2, 2, -288, -256, 1), MapRecord(151, 15, 1, 2, -288, -256, 2)]
        z = maps.Zone(151, {'maps': [{'id': 1}, {'id': 15}]}, recs, None)
        p, _ = z.place(0, 0, 0, map_id=15)
        self.assertEqual((p.map_index, p.floor_by), (2, 'capture map_id'))
        p, why = z.place(0, 0, 0)
        self.assertIsNone(p)
        self.assertEqual(why, 'floor unknown')

    def test_community_bounds_by_list_order(self):
        recs = [MapRecord(151, 1, 2, 2, -288, -256, 1), MapRecord(151, 2, 3, 2, -288, -256, 2)]
        boxes = {'1': [[{'x1': -5, 'x2': 5, 'y1': -5, 'y2': 5, 'z1': -5, 'z2': 5}]]}
        z = maps.Zone(151, {'maps': [{'id': 1}, {'id': 2}]}, recs, boxes)
        p, _ = z.place(0, 0, 0)
        self.assertEqual((p.map_index, p.floor_by), (2, 'bounds.json (list order)'))

    def test_off_map(self):
        p, why = zone([{}]).place(5000, 0, 0)
        self.assertIsNone(p)
        self.assertIn('off map', why)


class RealMetadata(unittest.TestCase):
    def test_lenient_json(self):
        d = maps.load_lenient(os.path.join(maps.ZONES_DIR, '230.json'))
        self.assertEqual(d['maps'][0]['bg'], '230.png')


if __name__ == '__main__':
    unittest.main()
