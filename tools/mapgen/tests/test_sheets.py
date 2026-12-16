"""SPEC 21: the review sheets for a map's pull request: which spots get a close-up, and a crop of the composed map."""
import json
import os
import shutil
import tempfile
import unittest

from tools.mapgen import sheets
from tools.mapgen.bundle import Bundle

SVG = ('<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 512 512">'
       '<rect width="512" height="512" fill="#fff"/><rect x="100" y="100" width="10" height="10" fill="#000"/></svg>')


class SheetTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.b = Bundle('900_2', repo=self.tmp.name)
        os.makedirs(self.b.zone)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, doc):
        with open(os.path.join(self.b.zone, name), 'w') as fh:
            json.dump(doc, fh)

    def test_folder(self):
        self.assertEqual(os.path.relpath(sheets.folder(self.b, self.tmp.name), self.tmp.name).replace(os.sep, '/'),
                         'docs/mapgen/sheets/900/map2')

    def test_spots_add_findings_no_review_spot_shows(self):
        self.write('surveyor.notes.json', {'format': 'remapster-notes/1', 'role': 'surveyor', 'notes': [
            {'id': 'review-a', 'by': 'owner', 'at': '2026-12-15', 'kind': 'review', 'text': 'spot a',
             'applies_to': {'name': 'a', 'box': [0, 0, 50, 50]}}]})
        self.write('decorator.status.json', {'format': 'remapster-status/1', 'role': 'decorator', 'findings': [
            {'id': 'stairs flight.in', 'text': 'inside a', 'applies_to': {'box': [10, 10, 20, 20]}},
            {'id': 'stairs flight.out', 'text': 'elsewhere', 'applies_to': {'box': [100, 100, 120, 120]}},
            {'id': 'no box', 'text': 'nowhere'}]})
        self.assertEqual([(s['name'], s['slug']) for s in sheets.spots(self.b)],
                         [('a', 'a'), ('decorator-stairs flight.out', 'decorator-stairs-flight-out')])

    @unittest.skipUnless(shutil.which('rsvg-convert'), 'rsvg-convert not installed')
    def test_render_crops_the_viewbox(self):
        img = sheets.render(SVG, (90, 90, 130, 110), 400)
        self.assertEqual(img.size, (400, 200))
        self.assertEqual(img.getpixel((150, 150)), (0, 0, 0))       # map units (105, 105): the black square
        self.assertEqual(img.getpixel((350, 50)), (255, 255, 255))


if __name__ == '__main__':
    unittest.main()
