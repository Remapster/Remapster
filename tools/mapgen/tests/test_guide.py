"""The style guide (.claude/skills/remapster-style-guide/) and tools/style/guide.py: true to the tokens, links whole, sheets up to date."""
import os
import pathlib
import re
import shutil
import sys
import tempfile
import unittest

from tools.mapgen import zonefile

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(REPO, 'tools', 'style'))
import guide as G  # noqa: E402

AGAIN = 'run ./mgpy tools/style/guide.py, and look at the sheets it names'


class GuideTests(unittest.TestCase):
    def test_nothing_is_wrong_or_out_of_date(self):
        self.assertEqual(G.problems(), [])
        self.assertEqual(G.stale(), [], AGAIN)

    def copy(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        folder = pathlib.Path(tmp.name) / 'guide'
        shutil.copytree(G.GUIDE, folder)
        css = pathlib.Path(tmp.name) / 'css'
        css.write_text('')
        for page in G.PAGES:                      # its one link out of the folder
            p = folder / f'{page}.html'
            p.write_text(G.read(p).replace('../../../assets/style/tokens.css', '../css'), encoding='utf-8')
        self.assertEqual(G.problems(folder), [])
        return folder

    def change(self, folder, name, old, new):
        text = G.read(folder / name)
        self.assertIn(old, text)
        (folder / name).write_text(text.replace(old, new, 1), encoding='utf-8')

    def test_faults_are_named(self):
        f = self.copy()
        self.change(f, 'common.html', '<code>rm-s-detail</code> (<code>#7e522e</code>, 1.5 px)', '<code>rm-s-detail</code> (<code>#7e522e</code>, 2 px)')
        self.change(f, 'common.html', 'pics/room.svg', 'pics/rooms.svg')
        self.change(f, 'city.html', 'common.html#F-05', 'common.html#F-55')
        self.change(f, 'city.html', '#5d5477', '#0000ff')
        self.change(f, 'classes.html', '#432206, 4 px', '#432206, 5 px')
        self.change(f, 'world.html', '(Spalose, 2026-12-23)', '(somebody)')
        got = '\n'.join(G.problems(f))
        for part in ('common.html R-03: rm-s-detail has #7e522e, 2 px; the tokens say #7e522e, 1.5 px', 'pics/rooms.svg is not there',
                     'pics/room.svg: no page shows it', 'city.html: common.html#F-55 leads to no', 'city.html E-07: #0000ff',
                     'classes.html rm-s-wall: the tokens say #432206, 4 px', '"(somebody)" is no mark'):
            self.assertIn(part, got)

    def test_a_changed_drawing_makes_its_sheet_out_of_date(self):
        f = self.copy()
        self.change(f, 'pics/front.svg', '>One long line', '>A long line')
        self.assertEqual(G.stale(f), ['sheets/city.png is out of date'])
        self.change(f, 'pics/front.svg', '#432206', '#432207')
        self.assertEqual(G.stale(f), ['pics/front.svg: not the style of the tokens', 'sheets/city.png is out of date'])

    def test_the_sandboxes_get_every_sheet_of_their_pages(self):
        for kind in ('city', 'world', 'dungeon', 'battlefield'):
            files = [src for _, src in zonefile.guides([(kind, 'dungeon' if kind == 'battlefield' else kind)])]
            for src in files:
                self.assertTrue(os.path.exists(os.path.join(REPO, src)), src)
            pages = ' '.join(G.read(pathlib.Path(REPO, src)) for src in files if src.endswith('.html'))
            self.assertEqual(sorted(set(re.findall(r'data-sheet="([\w-]+)"', pages))),
                             sorted(pathlib.Path(src).stem for src in files if src.endswith('.png')), kind)

    def test_what_is_under_discussion(self):
        self.assertEqual([c for p in G.PAGES for c, a in G.articles(G.read(G.GUIDE / f'{p}.html')) if 'under discussion' in a], ['H-03'])

    def test_one_file(self):
        """Everything inside, every link lands, no id twice."""
        text = G.one()
        self.assertNotRegex(text, r'<img|src="(?!data:)')
        ids = re.findall(r'(?<![\w-])id="([^"]+)"', text)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(set(re.findall(r'href="#([^"]+)"', text)) - set(ids), set())


if __name__ == '__main__':
    unittest.main()
