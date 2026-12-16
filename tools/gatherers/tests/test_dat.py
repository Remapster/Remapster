import os
import struct
import unittest

from tools.gatherers import dat

HAVE_CLIENT = bool(dat.DEFAULT_ROOT) and os.path.exists(os.path.join(dat.DEFAULT_ROOT, 'VTABLE.DAT'))


def name_record(name, eid):
    return name.encode('latin1').ljust(28, b'\0') + struct.pack('<I', eid)


def rid_box(box_id, link, x, h, n):
    b = bytearray(0x40)
    struct.pack_into('<fff', b, 0x10, x, h, n)
    struct.pack_into('<fff', b, 0x28, 1, 2, 3)
    b[0x34:0x38] = box_id.encode().ljust(4, b'\0')
    b[0x38:0x3c] = link.encode().ljust(4, b'\0')
    return bytes(b)


class Parsers(unittest.TestCase):
    def test_entity_names_skip_record_zero(self):
        data = name_record('none', 0) + name_record('Home Point #1', 0x010E6087)
        (e,) = dat.parse_entity_names(230, data)
        self.assertEqual((e.zone, e.id, e.index, e.name), (230, 0x010E6087, 135, 'Home Point #1'))

    def test_rid_chunk(self):
        body = bytes(0x30) + rid_box('z6e4', 'z6f1', 0.5, -8.5, 58.0) + rid_box('z6e5', '', 1, 2, 3)
        a, b = dat.parse_rid_chunk(230, body)
        self.assertEqual((a.id, a.link, a.x, a.height, a.north), ('z6e4', 'z6f1', 0.5, -8.5, 58.0))
        self.assertEqual(b.link, '')

    def test_map_records(self):
        rec = struct.pack('<hBBBBHHhh', 100, 0, 1, 0, 1, 1, 1, -312, -248)
        nxt = struct.pack('<hBBBBHHhh', 151, 15, 1, 1, 2, 25, 45, -288, -256)
        r1, r2 = dat.parse_map_records(b'junk' + rec + nxt + bytes(14))
        self.assertEqual((r1.zone, r1.scale, r1.off_x, r1.file_id), (100, 1, -312, 5313))
        self.assertEqual((r2.map_id, r2.file_id), (15, 53295 + 45))

    def test_file_ids(self):
        self.assertEqual(dat.entity_name_file(230), 6950)
        self.assertEqual(dat.entity_name_file(288), 86523)
        self.assertEqual(dat.zone_model_file(256), 83891)


@unittest.skipUnless(HAVE_CLIENT, 'retail install not found')
class RealClient(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c = dat.Client()

    def test_resolver(self):
        self.assertTrue(self.c.path(6720 + 230).endswith('.DAT'))
        self.assertIsNone(self.c.path(10_000_000))

    def test_entity_names(self):
        hp = [e for e in self.c.entities(230) if e.name == 'Home Point #1']
        self.assertEqual([(e.id, e.index) for e in hp], [(17719431, 135)])

    def test_rid_zone_line(self):
        box = next(b for b in self.c.rid_boxes(230) if b.id == 'z6e4')
        self.assertEqual(box.link, 'z6f1')
        self.assertAlmostEqual(box.north, 57.97, places=1)
        self.assertTrue(any(b.id == 'z6f1' for b in self.c.rid_boxes(231)))

    def test_map_record(self):
        (r,) = self.c.map_records()[230]
        self.assertEqual((r.map_id, r.scale, r.off_x, r.off_y), (0, 4, -288, -272))


if __name__ == '__main__':
    unittest.main()
