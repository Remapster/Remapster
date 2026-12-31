"""The zip of all map files (datpack.py), SPEC 60. The map files are made here, by the format in tools/mapdat/README.md: nothing is the game's."""
import hashlib
import os
import struct
import tempfile
import unittest
import zipfile
import zlib
from types import SimpleNamespace
from unittest import mock

import numpy as np

from tools.mapgen import datpack as D

INK, PAPER = (0, 0, 0), (255, 255, 255)


def chunk(kind, content):
    content += bytes(-len(content) % 16)
    return b'm_10' + struct.pack('<I', kind | (len(content) + 16) // 16 << 7) + bytes(8) + content


def map_file(name=b'm_010_00', size=2048, corner=(-256, -272), light=0xFF, start=(0, 0), ink=()):
    """A map file whose picture is paper, with ink in the tiles `ink` (row, column) of 128 px."""
    dark = np.zeros((16, 16), bool)
    for at in ink:
        dark[at] = True
    blocks = np.zeros((size // 4, size // 4, 16), np.uint8)
    blocks[..., :8] = 0x88
    blocks[..., 8:12] = np.where(dark.repeat(size // 64, 0).repeat(size // 64, 1), 0, 0xFF)[..., None]
    said = b'menumap ' + name
    texture = b'\xa1' + said + struct.pack('<3I2H6I', 40, size, size, 1, 8, 0, 0, 0, 0, 0, 32) + b'3TXD' + struct.pack('<2I', size * size, size * 4)
    x, y = corner
    part = struct.pack('<8h', x, y, x + 512, y, x, y + 512, x + 512, y + 512) + struct.pack('<4HB', size, size, *start, 0)
    element = said + b'\x01' + said + b'\x01\0\x01' + part + bytes([light]) * 16 + b'\x01\0\x02\x02' + said
    return chunk(0x01, bytes(16)) + chunk(0x20, texture + blocks.tobytes()) + chunk(0x31, element) + chunk(0x00, b'')


def picture(ink=()):
    out = np.full((2048, 2048, 4), 255, np.uint8)
    for r, c in ink:
        out[r * 128:(r + 1) * 128, c * 128:(c + 1) * 128, :3] = 0
    return out


GAME = map_file(size=512, light=0x7F, start=(0, 1))


class OneDat(unittest.TestCase):
    def wrong(self, says, new, key=(10, 0), game=GAME):
        with self.assertRaisesRegex(D.Wrong, says):
            D.check_form(key, new, game)

    def test_a_dat_of_ours_differs_from_the_games_in_its_picture_only(self):
        self.assertEqual(len(map_file()), D.LENGTH)
        D.check_form((10, 0), map_file(), GAME)
        self.wrong('is called', map_file(name=b'm_011_00'))
        self.wrong('is called', map_file(), key=(11, 0))                    # the file of another zone
        self.wrong('full brightness', map_file(light=0x7F))
        self.wrong('whole picture', map_file(start=(0, 4)))
        self.wrong('more than the picture', map_file(corner=(-256, -271)))
        self.wrong('bytes, not', map_file()[:-16])
        self.wrong('no map file', map_file()[:-16] + bytes(16))

    def test_the_corner_is_that_of_map_svg_or_none(self):
        D.check_place(map_file(), {'off_x': -256, 'off_y': -272})
        D.check_place(map_file(corner=(0, 0)), {'off_x': -256, 'off_y': -272})      # a ship
        with self.assertRaisesRegex(D.Wrong, 'corner'):
            D.check_place(map_file(), {'off_x': -256, 'off_y': -271})

    def test_it_shows_its_own_picture_and_no_other(self):
        ink = [(3, 4), (9, 12)]
        self.assertLess(D.check_picture(map_file(ink=ink), picture(ink)), 1)
        for other in ([], [(3, 4)], [(4, 3), (12, 9)]):                     # nothing drawn, a sign missing, turned over
            with self.assertRaisesRegex(D.Wrong, 'from its picture'):
                D.check_picture(map_file(ink=ink), picture(other))
        torn = picture(ink)
        torn[:200, :, 3] = 0
        with self.assertRaisesRegex(D.Wrong, 'see-through'):
            D.check_picture(map_file(ink=ink), torn)


class WhichMaps(unittest.TestCase):
    """Zone 1 is a ship, 2 looks like it, 3 does too but the game places people otherwise. 4 has a map we did not finish, and 5/7 no file."""

    def setUp(self):
        self.files = {(1, 0): 'a', (2, 0): 'b', (3, 0): 'c', (4, 0): 'd', (4, 1): 'e', (4, 2): 'f', (4, 3): 'g', (-5, 0): 'h', (6, 0): 'b'}
        records = {}
        for z, m in self.files:
            records.setdefault(z, []).append(SimpleNamespace(map_id=m, scale=2, off_x=9 if z == 3 else 0, off_y=0))
        client = SimpleNamespace(map_records=lambda: records)
        self.maker = SimpleNamespace(files=self.files, owners=D.datfiles.owners(self.files, lambda p: ''), client=client)
        marks = {(2, 0): {'same_as': '1/0'}, (3, 0): {'same_as': '1/0'}, (4, 1): {'part_of': '4/0'}, (4, 2): {'empty': True}, (4, 0): {'visual_id': 3}}
        self.enterContext(mock.patch.object(D, 'entry', lambda key: marks.get(key, {})))
        self.enterContext(mock.patch.object(D.zonefile, 'load', lambda z: {'name': f'Zone {z}'}))

    def test_every_map_of_the_game_is_made_or_has_a_reason(self):
        jobs, left, without = D.plan([(1, 0), (4, 0), (5, 7)], self.maker)
        self.assertEqual((jobs, without), ({(1, 0): [(1, 0), (2, 0)], (4, 0): [(4, 0)]}, [(5, 7)]))
        self.assertEqual({k: v.split(',')[0] for k, v in left.items()},
                         {(-5, 0): 'an overview of several zones', (3, 0): 'not finished yet', (4, 1): 'a piece of map 4/0',
                          (4, 2): 'we know no place in the zone that is on it', (4, 3): 'not finished yet'})
        text = D.listed(self.files, {'a': 0, 'b': 0, 'd': 0}, left, 2).splitlines()
        self.assertEqual(text[0], 'The files of this pack: 3, for 4 maps of the game, made from 2 maps of ours.')
        self.assertIn('   6    0  b                Zone 6', text)                # it shows the file of zone 2
        self.assertIn('   4    0  d                Zone 4, map #3', text)

    def test_a_finished_map_whose_file_is_drawn_for_another_stops_it(self):
        with self.assertRaisesRegex(SystemExit, '6/0'):
            D.plan([(1, 0), (6, 0)], self.maker)


class Zip(unittest.TestCase):
    def setUp(self):
        self.folder = self.enterContext(tempfile.TemporaryDirectory())
        self.texts, self.made = {'README.txt': b'read me'}, {}
        for path, name in (('ROM/1/2.DAT', b'm_010_00'), ('ROM/10/3.DAT', b'm_011_00')):
            data, pack = map_file(name), zlib.compressobj(9, zlib.DEFLATED, -15)
            os.makedirs(os.path.dirname(os.path.join(self.folder, 'DATs', path)))
            with open(os.path.join(self.folder, 'DATs', path + '.z'), 'wb') as fh:
                fh.write(pack.compress(data) + pack.flush())
            self.made[path] = {'key': (int(name[2:5]), 0), 'sha': hashlib.sha256(data).hexdigest(), 'crc': zlib.crc32(data)}
        self.path = os.path.join(self.folder, 'a.zip')

    def write(self):
        D.write_zip(self.path, self.texts, self.made, self.folder, (2027, 1, 1, 0, 0, 0))

    def test_the_zip_holds_what_was_packed_by_the_workers(self):
        self.write()
        D.check_zip(self.path, self.texts, self.made)
        with zipfile.ZipFile(self.path) as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(z.namelist(), ['remapster-maps/README.txt', 'remapster-maps/ROM/1/2.DAT', 'remapster-maps/ROM/10/3.DAT'])
            self.assertEqual(z.read('remapster-maps/ROM/1/2.DAT'), map_file())
        with open(self.path, 'rb') as fh:
            first = fh.read()
        self.write()
        with open(self.path, 'rb') as fh:
            self.assertEqual(fh.read(), first)

    def test_a_swapped_or_missing_file_is_found(self):
        self.write()
        a, b = self.made.values()
        a['key'], b['key'] = b['key'], a['key']
        with self.assertRaisesRegex(SystemExit, 'is not the file of'):
            D.check_zip(self.path, self.texts, self.made)
        with self.assertRaisesRegex(SystemExit, 'does not have the files'):
            D.check_zip(self.path, self.texts, self.made | {'ROM/9/9.DAT': a})

    def test_the_number_of_the_maps_is_a_plain_one(self):
        path = os.path.join(self.folder, 'version.txt')
        with mock.patch.object(D, 'MAP_DATA', path):
            for text in (None, '', '0.7', 'one'):
                if text is not None:
                    with open(path, 'w', encoding='utf-8') as fh:
                        fh.write(text)
                with self.assertRaisesRegex(SystemExit, 'the number of this set'):
                    D.map_data()
            with open(path, 'w', encoding='utf-8') as fh:
                fh.write('12\n')
            self.assertEqual(D.map_data(), '12')


if __name__ == '__main__':
    unittest.main()
