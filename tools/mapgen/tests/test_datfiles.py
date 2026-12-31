"""The game's map files (datfiles.py), SPEC 59. On a made-up client: nothing here is the game's."""
import os
import stat
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock

from tools.mapgen import datfiles


def record(map_id, file_id):
    return SimpleNamespace(map_id=map_id, file_id=file_id)


class DatFiles(unittest.TestCase):
    def setUp(self):
        self.root = self.enterContext(tempfile.TemporaryDirectory())
        for path, name, kind in (('ROM/1/1.DAT', b'm_275_01', 0xA1), ('ROM/1/2.DAT', b'm_san_00', 0xB1)):
            os.makedirs(os.path.dirname(os.path.join(self.root, path)), exist_ok=True)
            with open(os.path.join(self.root, path), 'wb') as fh:
                fh.write(bytes(0x30) + bytes([kind]) + b'menumap ' + name + bytes(64))
        records = {133: [record(1, 7)], 275: [record(1, 7), record(2, 99)], -5: [record(0, 8)]}
        self.client = SimpleNamespace(root=self.root, map_records=lambda: records, file_table=lambda: {7: 'ROM/1/1.DAT', 8: 'ROM/1/2.DAT'})

    def maker(self, says='done', code=0):
        """A Maker whose program is a stand-in that writes down how it was called."""
        self.log, program = os.path.join(self.root, 'log'), os.path.join(self.root, 'mapdat')
        with open(program, 'w', encoding='utf-8') as fh:
            fh.write(f'#!/bin/sh\necho "$@" > "{self.log}"\necho "{says}" >&{2 if code else 1}\nexit {code}\n')
        os.chmod(program, stat.S_IRWXU)
        with mock.patch('shutil.which', return_value=program), mock.patch.object(datfiles.dat, 'Client', return_value=self.client):
            return datfiles.Maker(os.path.join(self.root, 'out'))

    def test_the_table_names_the_map_that_a_shared_file_is_drawn_for(self):
        self.assertEqual(datfiles.table(self.client, {133: 'One', 275: 'Two'}).splitlines(), [
            'zone\tmap\tname\tfile\tkind\tfile_of', "-5\t0\tSan d'Oria\tROM/1/2.DAT\tpalette\t",
            '133\t1\tOne\tROM/1/1.DAT\tdxt3\t275/1', '275\t1\tTwo\tROM/1/1.DAT\tdxt3\t'])        # 275/2 has no file

    def test_maps_without_a_file_of_their_own_say_so(self):
        maker = self.maker()
        self.assertIn('the game has no map there', maker.make((46, 101), 'a.png'))
        self.assertIn('the file of 275/1', maker.make((133, 1), 'a.png'))
        self.assertFalse(os.path.exists(self.log))

    @unittest.skipIf(os.name == 'nt', 'the stand-in is a script for sh')
    def test_a_dat_is_made_from_the_games_own_and_from_the_first_px(self):
        self.assertEqual(self.maker('all well').make((275, 1), 'a.png'), '\n  all well')
        with open(self.log, encoding='utf-8') as fh:
            self.assertEqual(fh.read().split(), ['replace', os.path.join(self.root, 'ROM/1/1.DAT'), 'a.png',
                                                 os.path.join(self.root, 'out', 'DATs', 'ROM/1/1.DAT'), '--start', '0,0'])
        with self.assertRaisesRegex(SystemExit, '275/1: no good'):
            self.maker('no good', 1).make((275, 1), 'a.png')

    def test_without_the_program_or_the_game_there_is_only_the_png(self):
        with mock.patch('shutil.which', return_value=None):
            self.assertIn('there is no mapdat; build it', datfiles.Maker('x').make((275, 1), 'a.png'))
        with mock.patch('shutil.which', return_value='mapdat'), mock.patch.object(datfiles.dat, 'Client', side_effect=FileNotFoundError('no game')):
            self.assertIn('no DAT: no game', datfiles.Maker('x').make((275, 1), 'a.png'))


if __name__ == '__main__':
    unittest.main()
