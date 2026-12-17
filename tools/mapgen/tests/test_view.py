"""agent/view.py, the agents' viewer: `zoom`, one picture of a box with a panel per image in the sandbox."""
import contextlib
import importlib.util
import io
import json
import os
import shutil
import tempfile
import unittest

import numpy as np
from PIL import Image

VIEW = os.path.join(os.path.dirname(__file__), '..', 'agent', 'view.py')
RSVG = shutil.which('rsvg-convert') is not None
PANEL_EXTRA = (2 * 34, 34 + 14 + 34)          # a panel's ruler margins and title, around its picture
RED, GREEN = (200, 0, 0), (0, 200, 0)


def write_image(folder, name, arr, **side):
    Image.fromarray(arr).save(os.path.join(folder, f'{name}.webp'), lossless=True)
    with open(os.path.join(folder, f'{name}.json'), 'w', encoding='utf-8') as fh:
        json.dump({'size': [arr.shape[1], arr.shape[0]], 'tiles': None, **side}, fh)


def solid(colour, n=512):
    arr = np.zeros((n, n, 3), np.uint8)
    arr[:] = colour
    return arr


class Zoom(unittest.TestCase):
    """A sandbox of two layers (L0 red, L1 green, 512 px: one image pixel per 4 px), their height maps, a game map black
    west of u = 400 and white east of it, shifted by 16 px, and a drawing."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir)
        shutil.copy(VIEW, self.dir)
        for layer, colour in (('L0', RED), ('L1', GREEN)):
            write_image(self.dir, f'texturemap.{layer}', solid(colour))
            h = np.zeros((512, 512, 4), np.uint8)
            h[..., 0] = 128
            h[..., 3] = 255
            write_image(self.dir, f'heightmap.{layer}', h, height={'min': 0.0, 'max': 10.0})
        game = solid((0, 0, 0))
        game[:, 100:] = 255
        write_image(self.dir, 'gamemap', game, shift={'px_2048': [16, 0]})
        os.makedirs(os.path.join(self.dir, 'style'))
        open(os.path.join(self.dir, 'style', 'tokens.css'), 'w').close()
        os.makedirs(os.path.join(self.dir, 'out'))
        with open(os.path.join(self.dir, 'out', 'drawing.svg'), 'w', encoding='utf-8') as fh:
            fh.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 2048">'
                     '<g id="a"><rect x="0" y="0" width="2048" height="2048" fill="#0000ff"/></g></svg>')
        spec = importlib.util.spec_from_file_location('sandbox_view', os.path.join(self.dir, 'view.py'))
        self.view = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.view)

    def run_view(self, *args):
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(self.view.main(list(args)), 0)
        path = out.getvalue().strip()
        self.assertTrue(path.startswith(os.path.join(self.dir, 'views')))
        with Image.open(path) as im:
            return path, np.asarray(im.convert('RGB'))

    def centre(self, img, col, row, picture):
        """The colour at the centre of the panel at (col, row), whose picture is `picture` (w, h) px."""
        cw, ch = picture[0] + PANEL_EXTRA[0], picture[1] + PANEL_EXTRA[1]
        return tuple(img[row * ch + 34 + 14 + picture[1] // 2, col * cw + 34 + picture[0] // 2])

    def test_square_box_grid(self):
        path, img = self.run_view('zoom', '0', '0', '256')
        self.assertTrue(path.endswith('zoom-0-0-256-256.png'))
        side = 256                                      # 64 px at the images' resolution, raised to the 256 floor
        cols = 3                                        # two layers and the drawing; two heights and the game map
        self.assertEqual(img.shape[:2], (2 * (side + PANEL_EXTRA[1]), cols * (side + PANEL_EXTRA[0])))
        self.assertEqual(self.centre(img, 0, 0, (side, side)), RED)
        self.assertEqual(self.centre(img, 1, 0, (side, side)), GREEN)

    @unittest.skipUnless(RSVG, 'needs rsvg-convert')
    def test_drawing_panel_over_texture(self):
        _, img = self.run_view('zoom', '0', '0', '256', '--layer', 'L1')
        r, g, b = self.centre(img, 2, 0, (256, 256))
        self.assertGreater(b, 150)                      # the drawing, three quarters opaque ...
        self.assertGreater(g, 20)                       # ... over the texture of --layer
        self.assertEqual(r, 0)

    def test_game_map_shifted(self):
        """The box 320..448 centres on u = 384: the game map's black edge is at 400, sampled 16 px east, so the
        centre is white."""
        _, img = self.run_view('zoom', '320', '0', '128')
        self.assertEqual(self.centre(img, 2, 1, (256, 256)), (255, 255, 255))

    def test_a_part_of_a_pixel_counts(self):
        """The game map has one pixel per 4 px; its shift is in whole px. The edge at 400 shows at 400 - dx."""
        for dx in (1, -1, 11, -6):
            arr = self.view.crop_source('gamemap', 384, 0, 32, (dx, 0))
            self.assertEqual(arr.shape, (32, 32, 4))
            self.assertEqual(np.flatnonzero(arr[0, :, 0])[0], 16 - dx)
        self.assertEqual(self.view.crop_source('gamemap', 384, 0, 32, (4, 0)).shape, (8, 8, 4))

    def test_no_shift_stands_out(self):
        with open(os.path.join(self.dir, 'gamemap.json'), encoding='utf-8') as fh:
            side = json.load(fh)
        with open(os.path.join(self.dir, 'gamemap.json'), 'w', encoding='utf-8') as fh:
            json.dump({**side, 'shift': None}, fh)
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()) as err:
            self.view.main(['gamemap', '320', '0', '128', '--shifted'])
        self.assertIn('no shift stands out', err.getvalue())
        self.run_view('zoom', '320', '0', '128')

    def test_rectangle_keeps_the_scale(self):
        _, img = self.run_view('zoom', '0', '0', '1600', '400')
        w, h = 400, 100                                 # the images' own pixels, under the 1024 cap
        self.assertEqual(img.shape[0], 2 * (h + PANEL_EXTRA[1]))
        self.assertEqual(img.shape[1] % (w + PANEL_EXTRA[0]), 0)

    def test_px_caps_a_panel(self):
        _, img = self.run_view('zoom', '0', '0', '2048', '--px', '300')
        self.assertEqual(img.shape[0], 2 * (300 + PANEL_EXTRA[1]))
        _, img = self.run_view('zoom', '0', '0', '2048', '--px', '5000')
        self.assertEqual(img.shape[0], 2 * (512 + PANEL_EXTRA[1]))   # the images' own resolution, under 1024

    def test_no_drawing_no_drawing_panel(self):
        os.remove(os.path.join(self.dir, 'out', 'drawing.svg'))
        _, img = self.run_view('zoom', '0', '0', '256')
        self.assertEqual(img.shape[1], 3 * (256 + PANEL_EXTRA[0]))   # the bottom row is the widest
        self.assertEqual(self.centre(img, 2, 0, (256, 256)), (255, 255, 255))

    def test_crops_are_reused(self):
        a = self.view.crop_source('texturemap.L0', 0.0, 0.0, 256.0, height=128.0)
        self.assertIs(a, self.view.crop_source('texturemap.L0', 0.0, 0.0, 256.0, height=128.0))
        self.assertEqual(a.shape, (32, 64, 4))
        self.assertFalse(a.flags.writeable)

    def test_box_arguments(self):
        for args in (('zoom', '0', '0'), ('zoom', '10', '0', '5', '20'), ('texture', '0', '0', '5', '5')):
            with self.subTest(args=args), self.assertRaises(SystemExit), \
                    contextlib.redirect_stderr(io.StringIO()):
                self.view.main(list(args))

    def test_single_views_unchanged(self):
        path, img = self.run_view('texture', '0', '0', '256', '--layer', 'L1')
        self.assertTrue(path.endswith('texture-L1-0-0-256.png'))
        self.assertEqual(img.shape[:2], (512 + 68, 512 + 68))
        self.assertEqual(tuple(img[300, 300]), GREEN)


if __name__ == '__main__':
    unittest.main()
