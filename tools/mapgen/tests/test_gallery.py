"""SPEC 9.5: the gallery's height shading and its zone rule."""
import unittest

import numpy as np
from PIL import Image

from tools.mapgen import gallery as G


class GalleryTests(unittest.TestCase):
    def test_shade_marks_steps_and_floor_ends(self):
        h = np.zeros((20, 20), np.float32)
        h[:, 10:] = 3.0                      # a 3-yalm step at x = 10
        h[:, :3] = np.nan                    # no floor west of x = 3
        out = G.shade(h)
        dark = out.sum(axis=2) < 200
        self.assertTrue(dark[5, 9:11].all())             # the step
        self.assertTrue(dark[5, 2:4].any())              # the floor's end
        self.assertFalse(dark[5, 6])                     # flat floor
        self.assertEqual(tuple(out[5, 0]), G.PAPER)      # no floor is paper
        self.assertGreater(int(out[5, 15, 0]), int(out[5, 6, 0]))   # higher is lighter

    def test_small_rise_is_not_a_line(self):
        h = np.zeros((10, 10), np.float32)
        h[:, 5:] = 0.5
        self.assertFalse((G.shade(h).sum(axis=2) < 200).any())

    def test_zone_rule(self):
        self.assertEqual(G.zone_of('151_1'), 151)
        files = ['230-plaza.webp', '245-street.webp', '245_1-x.texture.png', '2450-y.webp']
        self.assertEqual(G.from_zone(files, 245), ['245-street.webp', '245_1-x.texture.png'])

    def test_contact_wraps_captions(self):
        import tempfile, os
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'c.webp')
            G.contact([(Image.new('RGB', (100, 50)), 'word ' * 80)], p, width=300)
            self.assertGreater(Image.open(p).size[1], 150 + 40)   # 100 px image + several caption lines


if __name__ == '__main__':
    unittest.main()
