"""The stencil gallery (tools/style/gallery.py): of the stencils and tokens as they are now, every common stencil in it once."""
import copy
import json
import os
import re
import sys
import unittest

from PIL import Image

from tools.mapgen import sandbox

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(REPO, 'tools', 'style'))
import gallery as SG  # noqa: E402

AGAIN = 'run ./mgpy tools/style/build.py --png'


def read(*rel):
    with open(os.path.join(REPO, *rel), encoding='utf-8') as fh:
        return fh.read()


class StencilGalleryTests(unittest.TestCase):
    def setUp(self):
        self.tokens = json.loads(read('assets/style/tokens.json'))
        self.names = [n for n in self.tokens['stencils'] if n != 'note']

    def test_the_pictures_are_up_to_date(self):
        symbols = {n: re.search(r'<symbol\b.*?</symbol>', read('assets/stencils', f'{n}.svg'), re.S)[0] for n in self.names}
        for name, svg in zip(SG.names(), SG.pictures(self.tokens, symbols, read('assets/style/tokens.css'))):
            self.assertEqual(read(SG.FOLDER, f'{name}.svg'), svg, AGAIN)
            with Image.open(os.path.join(REPO, SG.FOLDER, f'{name}.png')) as im:
                self.assertEqual(im.info.get('gallery'), SG.sha(svg), AGAIN)
                self.assertLessEqual(max(im.size), 1500, 'a role would see it smaller: split it (PAGES)')
        self.assertEqual([os.path.basename(p) for p in sandbox.STENCIL_GALLERY], [f'{n}.png' for n in SG.names()])

    def test_it_has_the_common_stencils_and_says_where_the_others_are(self):
        ids = re.findall(r'class="id"[^>]*>rm-([\w-]+)<', ''.join(read(SG.FOLDER, f'{n}.svg') for n in SG.names()))
        self.assertEqual(sorted(ids), sorted(n for n in self.names if self.tokens['stencils'][n]['gallery'] == 'common'))
        self.assertEqual({n for n in self.names if self.tokens['stencils'][n]['gallery'] == 'none'}, {*sandbox.NO_STENCILS, 'compass'})
        self.assertNotIn('banner-', ''.join(ids))
        for n in SG.names():
            self.assertIn(SG.NOTE, read(SG.FOLDER, f'{n}.svg'))

    def test_a_stencil_without_its_mark_use_or_group_stops_the_build(self):
        for key in ('gallery', 'use', 'group'):
            t = copy.deepcopy(self.tokens)
            del t['stencils']['tree'][key]
            with self.assertRaisesRegex(SystemExit, 'stencils.tree'):
                SG.shown(t)

    def test_the_waves_of_the_portals_are_one_shape(self):
        """L-06: the five differ in their colours alone."""
        waves = [n for n in self.names if n.startswith('wave-')]
        self.assertEqual(len(waves), 5)
        self.assertEqual(len({tuple(re.findall(r' d="([^"]*)"', read('assets/stencils', f'{n}.svg'))) for n in waves}), 1)
        self.assertEqual(len({tuple(re.findall(r'<path class="([^"]*)"', read('assets/stencils', f'{n}.svg'))) for n in waves}), 5)


if __name__ == '__main__':
    unittest.main()
