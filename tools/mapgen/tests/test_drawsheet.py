"""drawsheet's crops: a map-unit box at a shift lands on the same place in images of any size."""
import unittest

import numpy as np
from PIL import Image

from tools.mapgen import drawsheet


class CropTests(unittest.TestCase):
    def test_shifted_crop(self):
        a = np.zeros((2048, 2048, 3), np.uint8)
        a[404:408, 804:808] = 255                         # map units (201, 101) at 4 px per unit
        img = Image.fromarray(a)
        c = np.asarray(drawsheet.shifted_crop(img, (200, 100, 210, 110), 1.0, 1.0))
        self.assertEqual(c.shape[:2], (40, 40))
        ys, xs = np.nonzero(c[..., 0])
        self.assertEqual((xs.min(), ys.min()), (0, 0))   # sampled at (u + 1, v + 1)
        small = Image.fromarray(a).resize((512, 512), Image.NEAREST)
        self.assertEqual(drawsheet.shifted_crop(small, (200, 100, 210, 110)).size, (10, 10))

    def test_a_picture_in_tiles(self):
        """A texture map stored in tiles gives the crop one file gives."""
        import tempfile
        from unittest import mock
        from tools.mapgen import imgio
        a = np.random.default_rng(3).integers(0, 255, (64, 64, 3), np.uint8)
        with tempfile.TemporaryDirectory() as d, mock.patch.object(imgio, 'TILE', 16), \
                mock.patch.object(imgio, 'MAX_SIDE', 31):
            imgio.write_image(d, 'texturemap.L0', a, {})
            r, img = drawsheet.Raster(d, 'texturemap.L0'), Image.fromarray(a)
            for box, dx in (((100, 40, 300, 260), 0.0), ((0, 0, 512, 512), 0.0), ((400, 400, 500, 510), 40.0)):
                np.testing.assert_array_equal(np.asarray(drawsheet.shifted_crop(r, box, dx, dx)),
                                              np.asarray(drawsheet.shifted_crop(img, box, dx, dx)))


if __name__ == '__main__':
    unittest.main()
