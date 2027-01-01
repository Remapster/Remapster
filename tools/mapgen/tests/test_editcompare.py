"""The other pictures of a map in the editor (editcompare.py): what is offered, where it lies, and who gets it. All pictures are made up."""
import io
import json
import os
import shutil
import tempfile
import unittest
from unittest import mock

import numpy as np
from PIL import Image

from tools.mapgen import editcompare as E
from tools.mapgen import imgio, osys, refs, zonefile
from tools.mapgen.bundle import Bundle
from tools.mapgen.frame import zone_doc
from tools.mapgen.tests.test_edit import TOKEN, Served, git
from tools.mapgen.tests.test_editdoc import MAP, REPO, Repo

RED, BLUE = (200, 20, 20), (20, 20, 200)


def picture(size, colour=RED):
    return np.full((size, size, 3), colour, np.uint8)


class Made(Repo):
    """A checkout whose local.settings.json names a work root and a folder of hand-drawn maps, both outside it."""

    def setUp(self):
        super().setUp()
        self.away = tempfile.mkdtemp()
        self.addCleanup(osys.rmtree, self.away)
        self.folder = os.path.join(self.away, 'drawn')
        os.mkdir(self.folder)
        p = mock.patch.dict(os.environ)
        p.start()
        self.addCleanup(p.stop)
        os.environ.pop('FFXI_DIR', None)
        self.settings(workDir=os.path.join(self.away, 'work'), handDrawnMaps=self.folder)

    def settings(self, **doc):
        with open(os.path.join(self.repo, 'local.settings.json'), 'w') as fh:
            json.dump(doc, fh)
        self.b = Bundle(MAP, self.repo)

    def drawn(self, name='230.png', size=512, colour=RED):
        Image.fromarray(picture(size, colour)).save(os.path.join(self.folder, name))

    def game(self, shift, file_id=None):
        os.makedirs(self.b.cache, exist_ok=True)
        imgio.write_image(self.b.cache, 'gamemap', picture(512, BLUE), {
            'shift': shift and {'px_2048': shift}, 'source': {'file_id': file_id or self.b.frame()['record']['file_id']}})

    def texture(self, name, scale=1.0):
        os.makedirs(self.b.cache, exist_ok=True)
        imgio.write_image(self.b.cache, f'texturemap.{name}', picture(1024), {'px_per_yalm': self.b.frame()['s'] * 1024 / 512 * scale})

    def got(self, kind, b=None):
        return next(k for k in E.offers(b or self.b) if k['id'] == kind)


class Offers(Made):
    def test_a_fresh_clone_has_none_and_says_why(self):
        os.remove(os.path.join(self.repo, 'local.settings.json'))
        got = E.offers(Bundle(MAP, self.repo))
        self.assertEqual([(k['id'], k['floors']) for k in got], [('game', []), ('drawn', []), ('texture', []), ('height', [])])
        self.assertTrue(all(k['why'].endswith('.') for k in got), got)
        self.assertIn('ffxi_dir', got[0]['why'])
        self.assertIn('handDrawnMaps', got[1]['why'])
        self.assertIsNone(E.picture(Bundle(MAP, self.repo), 'game', 'map'))

    def test_a_folder_or_a_game_that_is_gone_and_settings_that_cannot_be_read_only_say_so(self):
        self.settings(handDrawnMaps=os.path.join(self.away, 'none'), ffxi_dir=os.path.join(self.away, 'none'))
        self.assertIn('is not there', self.got('drawn')['why'])
        self.assertIn('the game is not where', self.got('game')['why'])
        self.settings(handDrawnMaps=self.folder)
        self.assertIn('no picture of this one', self.got('drawn')['why'])
        b = self.b
        with open(os.path.join(self.repo, 'local.settings.json'), 'w') as fh:
            fh.write('{')
        self.assertIn('cannot be read as JSON', self.got('drawn', b)['why'])

    def test_a_broken_sidecar_takes_only_its_own_kind_away(self):
        self.drawn()
        os.makedirs(self.b.cache)
        with open(os.path.join(self.b.cache, 'texturemap.L0.json'), 'w') as fh:
            fh.write('{}')
        with self.assertLogs('mapgen.edit', 'WARNING') as said:
            self.assertEqual(self.got('texture')['why'], 'It is there, but it cannot be read.')
        self.assertNotIn(self.away, ''.join(said.output))
        self.assertTrue(self.got('drawn')['floors'])

    def test_the_levels_of_a_map_are_offered_by_their_number(self):
        for name in ('full', 'L10', 'L2'):
            self.texture(name)
        self.assertEqual([(f['id'], f['name']) for f in self.got('texture')['floors']], [('L2', 'Level 2'), ('L10', 'Level 10'), ('full', 'With roofs')])
        for k in (1, 0):
            imgio.write_height(self.b.zone, f'heightmap.L{k}', np.array([[1.0, 5.5], [np.nan, 3.0]]), {})
        got = self.got('height')['floors']
        self.assertEqual([f['id'] for f in got], ['L0', 'L1'])
        self.assertEqual(got[0]['note'], 'Black is 1.0 yalms high, white 5.5.')
        data, kind = E.picture(self.b, 'height', 'L1')
        self.assertEqual((kind, Image.open(io.BytesIO(data)).mode), ('image/webp', 'RGBA'))

    def test_a_large_texture_map_gets_smaller_and_is_not_written_anywhere(self):
        self.texture('L0')
        before = sorted(os.listdir(self.b.cache))
        with mock.patch.object(E, 'LARGE', 512):
            tiled = {'px_per_yalm': self.b.frame()['s'] * 2048 / 512}
            imgio.write_parts(self.b.cache, 'texturemap.L1', (2048, 2048), 3, lambda x, y, w, h: picture(2048)[y:y + h, x:x + w], tiled, small=1024)
            before = sorted(os.listdir(self.b.cache))
            data, kind = E.picture(self.b, 'texture', 'L1')
        self.assertEqual((Image.open(io.BytesIO(data)).size, kind), ((512, 512), 'image/jpeg'))
        self.assertEqual(sorted(os.listdir(self.b.cache)), before)


class Places(Made):
    def test_the_game_map_is_moved_by_its_measured_shift_as_ximap_reads_it(self):
        self.game([11, -2])
        self.assertEqual(self.got('game')['floors'][0]['at'], [-11, 2, 2048, 2048])
        self.game(None)
        self.assertEqual(self.got('game')['floors'][0]['at'], E.WHOLE)

    def test_the_game_map_of_another_record_does_not_count(self):
        self.game(None, file_id=1)
        self.assertFalse(self.got('game')['floors'])

    def test_without_a_cache_the_game_map_is_decoded_from_the_game(self):
        dat = os.path.join(self.away, 'game.dat')
        with open(dat, 'wb') as fh:
            fh.write(b'x')
        self.settings(ffxi_dir=self.away)
        rgba = np.dstack([picture(512, BLUE), np.full((512, 512), 128, np.uint8)])
        client = mock.Mock(path=lambda file_id: dat)
        with mock.patch.object(E, '_client', lambda root: client), mock.patch.object(refs, 'decode_map_dat', lambda data: rgba), \
                mock.patch.object(refs, 'client_shift', lambda b, game: [4, 8]):
            self.assertEqual(self.got('game')['floors'][0]['at'], [-4, -8, 2048, 2048])
            data, kind = E.picture(self.b, 'game', 'map')
        self.assertEqual((kind, Image.open(io.BytesIO(data)).getpixel((9, 9))), ('image/png', BLUE))

    def test_a_texture_map_of_another_scale_is_left_out(self):
        self.texture('L0', scale=1.5)
        self.assertIn('another frame', self.got('texture')['why'])

    def test_a_hand_drawn_map_fills_the_frame_of_the_game_whatever_its_size(self):
        for size in (512, 2048, 510):
            self.drawn(size=size)
            self.assertEqual(self.got('drawn')['floors'][0]['at'], E.WHOLE)

    def of_the_repository(self, key, image):
        """The map `key` as it is in this repository, with a made-up picture."""
        self.drawn(image)
        zone = key.split('/')[0]
        for f in (f'zones/{zone}/zone.json', f'zones/{key}/frame.json', f'addons/remapster/metadata/zones/{zone}.json'):
            if os.path.exists(os.path.join(REPO, f)):
                os.makedirs(os.path.dirname(os.path.join(self.repo, f)), exist_ok=True)
                shutil.copy(os.path.join(REPO, f), os.path.join(self.repo, f))
        return Bundle(key, self.repo)

    def test_on_a_map_with_a_frame_of_ours_the_same_place_in_the_world_is_the_same_place(self):
        for key, image in (('14/1', '14_1.png'), ('37/125', '37_25.png'), ('77/8', '77_8.png')):
            b = self.of_the_repository(key, image)
            self.assertIsNone(b.frame()['record']['file_id'])
            self.assertIn('no map of this place', self.got('game', b)['why'])
            x0, y0, w, h = self.got('drawn', b)['floors'][0]['at']
            how = next(m for m in zone_doc(b.map.split('/')[0], REPO)['maps'] if m['bg'] == image)['bounds'][0]
            r, s = b.frame()['record'], b.frame()['s']
            for u, v in ((256, 256), (100, 400)):
                x, n = (u + r['off_x']) / s, -(v + r['off_y']) / s                      # frame.py: map units to the world
                old = 2 * (x * how['scale'] + how['x_offset']), 2 * (-n * how['scale'] + how['y_offset'])      # mapping/map.lua of the old addon
                self.assertAlmostEqual(x0 + old[0] / 512 * w, u * 4, delta=.05, msg=key)
                self.assertAlmostEqual(y0 + old[1] / 512 * h, v * 4, delta=.05, msg=key)

    def test_a_room_at_several_places_takes_the_transform_of_its_own(self):
        frame = {'s': 1, 'record': {'off_x': 344, 'off_y': -256}}                       # its middle is x 600, n 0
        rooms = [{'scale': .2, 'x_offset': i, 'y_offset': 0, 'x1': x, 'x2': x + 200, 'y1': -100, 'y2': 100} for i, x in enumerate((-700, 500, 2000))]
        self.assertEqual(E.transform(frame, {'bounds': [{'x1': 590, 'x2': 610}, *rooms]}), (.4, -2, 0))
        self.assertIsNone(E.transform(frame, {'bounds': [{'x1': 0, 'x2': 1}]}))
        self.assertIsNone(E.transform(frame, None))

    def test_one_whose_place_nobody_knows_or_that_shows_other_rooms_is_left_out(self):
        for key, image, why in (('242/0', '242_1.png', 'nothing says where it lies'), ('294/0', '294.png', 'nothing says where it lies'),
                                ('205/18', '205_7.png', 'nothing says for certain'), ('275/2', '275_2.png', 'another part of the zone')):
            self.assertIn(why, self.got('drawn', self.of_the_repository(key, image))['why'])

    def test_every_picture_that_the_old_addon_places_covers_the_middle_of_our_map(self):
        n = 0
        for zone in sorted(os.listdir(os.path.join(REPO, 'zones'))):
            for m in (zonefile.load(zone, REPO) or {'maps': []})['maps'] if zone.isdigit() else ():
                b = Bundle(f'{zone}/{m["id"]}', REPO)
                if not m.get('image') or not b.exists('frame.json') or b.map == '275/2':
                    continue
                frame, how = b.frame(), E.transform(b.frame(), E._old_entry(b))
                if how:
                    x, y, w, h = E.placed(frame, *how)
                    self.assertTrue(x < 1024 < x + w and y < 1024 < y + h, b.map)
                    n += 1
        self.assertGreater(n, 50)


class Answers(Made, Served):
    def test_the_pictures_need_the_token_and_the_browser_keeps_none(self):
        self.drawn()
        code, got = self.call('GET', f'/api/others/{MAP}')
        self.assertEqual(code, 200)
        url = next(k for k in got['kinds'] if k['id'] == 'drawn')['floors'][0]['url']
        self.assertEqual(url, f'/other/{MAP}/drawn/map?t={TOKEN}')
        code, data, headers = self.raw('GET', url, **{'X-Edit-Token': None})
        self.assertEqual((code, headers['Content-Type'], headers['Cache-Control']), (200, 'image/png', 'no-store'))
        with open(os.path.join(self.folder, '230.png'), 'rb') as fh:
            self.assertEqual(data, fh.read())
        self.assertEqual(self.raw('GET', url.split('?')[0])[0], 403)
        self.assertEqual(self.raw('GET', url, Origin='http://evil.example')[0], 403)
        self.assertEqual(self.call('GET', f'/api/others/{MAP}', **{'X-Edit-Token': None})[0], 403)

    def test_a_picture_is_asked_for_by_its_kind_and_never_by_a_path(self):
        self.drawn()
        for path in (f'/other/{MAP}/drawn/230.png', f'/other/{MAP}/drawn/..%2f230', f'/other/{MAP}/height/L0', f'/other/{MAP}/other/map',
                     '/other/231/0/drawn/map', '/other/230.png', f'/other/{MAP}/drawn/'):
            self.assertEqual(self.raw('GET', f'{path}?t={TOKEN}')[0], 404, path)
        zone = os.path.join(self.repo, 'zones/230/zone.json')
        with open(zone, encoding='utf-8') as fh:
            text = fh.read()
        self.assertIn('"230.png"', text)
        with open(zone, 'w', encoding='utf-8') as fh:
            fh.write(text.replace('"230.png"', '"../drawn/230.png"'))
        self.assertEqual(self.raw('GET', f'/other/{MAP}/drawn/map?t={TOKEN}')[0], 404)

    def test_looking_at_one_writes_nothing_into_the_checkout(self):
        git(self.repo, 'init', '-q')
        self.drawn()
        files = lambda: sorted(os.path.join(d, f) for d, _, fs in os.walk(self.repo) for f in fs if '.git' not in d)
        before = files()
        self.call('GET', f'/api/others/{MAP}')
        self.assertEqual(self.raw('GET', f'/other/{MAP}/drawn/map?t={TOKEN}')[0], 200)
        self.assertEqual(files(), before)


if __name__ == '__main__':
    unittest.main()
