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


if __name__ == '__main__':
    unittest.main()
