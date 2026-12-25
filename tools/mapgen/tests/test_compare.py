"""SPEC 48: the comparison picture and how the pull request's text shows it."""
import io
import json
import os
import subprocess
import tempfile
import unittest
from unittest import mock

from PIL import Image

from tools.mapgen import advance as A, compare as C, prtext, session as SN, ticket as T
from tools.mapgen.bundle import Bundle
from tools.mapgen.tests.test_advance import ME

SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><g id="walls"><rect x="%d" y="100" width="100" height="100"/></g></svg>')
FULL = SVG.replace('</svg>', '<g id="grid.letters"/></svg>')


def webp(colour, size=(256, 256)):
    out = io.BytesIO()
    Image.new('RGB', size, colour).save(out, 'WEBP', lossless=True)
    return out.getvalue()


def near(img, x, y, colour):
    return all(abs(a - b) < 24 for a, b in zip(img.getpixel((x, y)), colour))


class Comparison(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = tmp.name
        with open(os.path.join(self.root, 'local.settings.json'), 'w') as fh:
            json.dump({'workDir': os.path.join(self.root, 'build'), 'editorName': 'The Owner', 'editorEmail': 'owner@example.org'}, fh)
        self.b = Bundle('900/0', self.root)
        self.git('init', '-q')
        self.base = self.commit(map__svg=FULL % 100)
        p = mock.patch.object(Bundle, 'frame', lambda b: {'zone': 900, 'map': b.map})
        p.start()
        self.addCleanup(p.stop)

    def git(self, *args, text=True):
        got = subprocess.run(['git', '-C', self.root, *args], capture_output=True, check=True, env={**os.environ, **ME}).stdout
        return got.decode().strip() if text else got

    def commit(self, picture=None, **files):
        os.makedirs(os.path.join(self.b.zone, 'renders'), exist_ok=True)
        for name, data in [(n.replace('__', '.'), t.encode()) for n, t in files.items()] + ([('renders/map.webp', picture)] if picture else []):
            with open(os.path.join(self.b.zone, *name.split('/')), 'wb') as fh:
                fh.write(data)
        self.git('add', '-A', '--', 'zones')
        self.git('commit', '-q', '-m', 'x')
        return self.git('rev-parse', 'HEAD')

    def test_old_above_new_and_in_no_final_tree(self):
        base = self.commit(webp((255, 0, 0)))
        head = self.commit(webp((0, 0, 255)))
        with open(os.path.join(self.root, 'staged'), 'w') as fh:            # what somebody has staged stays staged
            fh.write('x')
        self.git('add', 'staged')
        got = C.make(self.b, base, self.root)
        self.assertEqual(self.git('status', '--porcelain', '-uno'), 'A  staged')
        self.assertFalse(os.path.exists(os.path.join(self.b.zone, C.FILE)))
        self.assertEqual(self.git('diff', '--name-only', head, 'HEAD'), '')
        self.assertEqual(self.git('rev-parse', 'HEAD~1', 'HEAD~2').split(), [got['commit'], head])
        self.assertEqual(self.git('diff', '--name-only', head, 'HEAD~1'), f'zones/900/0/{C.FILE}')
        self.assertEqual(self.git('log', '-1', '--format=%an'), 'The Owner')
        with Image.open(io.BytesIO(self.git('show', f'{got["commit"]}:zones/900/0/{C.FILE}', text=False))) as im:
            img = im.convert('RGB')
        self.assertEqual(img.size, (256, 2 * (256 + C.STRIP)))
        self.assertTrue(near(img, 128, C.STRIP + 128, (255, 0, 0)))
        self.assertTrue(near(img, 128, 2 * C.STRIP + 256 + 128, (0, 0, 255)))
        for y in (0, C.STRIP + 256):                                         # a caption in each strip
            self.assertLess(min(img.crop((0, y, 256, y + C.STRIP - 8)).convert('L').getdata()), 90)

    def test_no_picture_before_or_the_same_one(self):
        head = self.commit(webp((255, 0, 0)))
        self.assertIsNone(C.make(self.b, self.base, self.root))
        self.assertIsNone(C.make(self.b, None, self.root))
        self.assertIsNone(C.make(self.b, head, self.root))
        self.assertEqual(self.git('rev-parse', 'HEAD'), head)

    def test_an_old_picture_of_a_part_of_the_map_has_the_same_scale(self):
        old = C.side(webp((255, 0, 0), (200, 200)), (SVG % 100).encode())    # 116 map units, from 92
        new = C.side(webp((0, 0, 255), (512, 512)), (FULL % 100).encode())
        self.assertNotEqual(old[1], (0, 0, 512, 512))
        self.assertEqual(new[1], (0, 0, 512, 512))
        img = C.draw(old, new)
        w = round(old[1][2] - old[1][0])
        self.assertEqual(img.size, (512, 512 + w + 2 * C.STRIP))
        x = round(old[1][0])
        self.assertTrue(near(img, x + 2, C.STRIP + 9, (255, 0, 0)))
        self.assertTrue(near(img, x - 2, C.STRIP + 9, C.PAPER))

    def test_outside_a_torn_edge_is_the_ground(self):
        im = Image.new('RGBA', (512, 512), (0, 0, 0, 0))
        im.paste((0, 0, 255, 255), (20, 20, 492, 492))
        out = io.BytesIO()
        im.save(out, 'WEBP', lossless=True, exact=True)
        img = C.side(out.getvalue(), (FULL % 100).encode())[0]
        self.assertTrue(near(img, 5, 5, C.PAPER) and near(img, 100, 100, (0, 0, 255)))

    def test_the_text_shows_it(self):
        base = self.commit(webp((255, 0, 0)))
        self.git('update-ref', 'refs/remotes/origin/master', base)
        self.commit(webp((0, 0, 255)), map__svg=FULL % 120)
        SN.put(self.b, state='ended')
        own = prtext.picture_md(self.b, 'Zone')
        self.assertIn('renders/map.webp?raw=true', own)
        out = []
        A.before_and_after(self.b, out, self.root)                           # no ticket: nothing
        self.assertEqual((out, prtext.picture_md(self.b, 'Zone')), ([], own))
        T.save('900/0', {'issue': 5, 'changes': [], 'begun': 'now'}, self.root)
        A.before_and_after(self.b, out, self.root)
        at = SN.load(self.b)['compare']['commit']
        self.assertIn(at[:8], out[0])
        self.assertEqual(prtext.picture_md(self.b, 'Zone'), f'![Zone, before and after](../blob/{at}/zones/900/0/renders/compare.webp?raw=true)')
        self.commit(webp((0, 255, 0)))                                       # another picture since: the comparison is old
        self.assertIn('renders/map.webp', prtext.picture_md(self.b, 'Zone'))
        with mock.patch.object(C, 'make', side_effect=OSError('full')):
            A.before_and_after(self.b, out, self.root)
        self.assertIn('comparison picture failed: OSError: full', out[-1])


if __name__ == '__main__':
    unittest.main()
