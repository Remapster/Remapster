"""SPEC 21: the picture of a finished map, cropped to the drawing with its labels."""
import os
import shutil
import tempfile
import unittest

from PIL import Image

from tools.mapgen import paper, picture
from tools.mapgen.bundle import Bundle

SVG = ('<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 512 512">'
       '<g id="paper"><rect width="512" height="512" fill="#0f0"/></g>'
       '<g id="walls"><rect x="100" y="100" width="100" height="10" fill="#000"/></g>'
       '<g id="grid"><path d="M0,300 H512" stroke="#00f"/></g>'
       '<g id="labels"><rect x="150" y="130" width="10" height="20" fill="#f00"/></g></svg>')


@unittest.skipUnless(shutil.which('rsvg-convert'), 'rsvg-convert not installed')
class Pictures(unittest.TestCase):
    def test_the_box_holds_the_drawing_and_the_labels_not_the_grid(self):
        p = picture.PAD
        self.assertEqual(picture.drawing_box(SVG.encode()), (100 - p, 100 - p, 200 + p, 150 + p))

    def test_the_box_stays_on_the_map(self):
        self.assertEqual(picture.drawing_box(SVG.replace('x="100" y="100" width="100"', 'x="2" y="1" width="600"').encode()),
                         (0, 0, 512, 150 + picture.PAD))

    def test_a_map_with_nothing_on_it_is_shown_whole(self):
        self.assertEqual(picture.drawing_box(b'<svg xmlns="http://www.w3.org/2000/svg"><g id="paper"/></svg>'), (0, 0, 512, 512))

    def test_a_map_with_the_letters_of_the_grid_is_shown_whole(self):
        from tools.mapgen import draw
        self.assertIn(f'id="{picture.LETTERS}"', draw.grid_letters({'labels': {'grid': {'size_px': 42, 'wide': 1, 'in_px': [0, 0]}}, 'units': {'px_per_map_unit': 4}}))
        svg = SVG.replace('stroke="#00f"/>', f'stroke="#00f"/><g id="{picture.LETTERS}"/>')
        self.assertEqual(picture.drawing_box(svg.encode()), (0, 0, 512, 512))
        self.assertEqual(picture.render(svg.encode()).size, (2048, 2048))

    def test_build(self):
        with tempfile.TemporaryDirectory() as d:
            b = Bundle('900/2', repo=d)
            os.makedirs(b.zone)
            with self.assertRaises(SystemExit):
                picture.build(b)
            links = ''
            os.makedirs(os.path.join(d, paper.FOLDER))
            for (i, mode, file), colour in zip(paper.files('default'), ('white', 'black')):      # a sheet that changes nothing
                Image.new('RGB', (8, 8), colour).save(os.path.join(d, file))
                links += f'<image id="{i}" width="512" height="512" href="{paper.UP + file}" style="mix-blend-mode:{mode}"/>'
            with open(os.path.join(b.zone, 'map.svg'), 'w') as fh:
                fh.write(SVG.replace('</svg>', f'<g id="texture">{links}</g></svg>'))
            path = picture.build(b)
            self.assertEqual(os.path.relpath(path, d).replace(os.sep, '/'), 'zones/900/2/renders/map.webp')
            self.assertEqual(os.listdir(os.path.dirname(path)), ['map.webp'])
            with Image.open(path) as im:
                img = im.convert('RGB')
        self.assertEqual(img.size, (2048, round(2048 * 66 / 116)))           # the longer side
        k = 2048 / 116
        at = lambda u, v: img.getpixel((int((u - 92) * k), int((v - 92) * k)))
        for got, want in ((at(105, 105), (0, 0, 0)), (at(155, 140), (255, 0, 0)), (at(95, 95), (0, 255, 0)),
                          (img.getpixel((2047, img.height - 1)), (0, 255, 0))):          # the last: no white edge
            self.assertLess(max(abs(a - b) for a, b in zip(got, want)), 12, (got, want))          # the WebP is not lossless


if __name__ == '__main__':
    unittest.main()
