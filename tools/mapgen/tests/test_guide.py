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
REPO_PATH = pathlib.Path(REPO)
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
        self.change(f, 'exits.html', '<p class="how"><code>rm-s-room: #432206, 2.5 px', '<p class="how"><code>rm-s-room: #432206, 1.5 px')
        self.change(f, 'exits.html', 'pics/room.svg', 'pics/rooms.svg')
        self.change(f, 'city.html', 'floor.html#F-05', 'floor.html#F-55')
        self.change(f, 'city.html', '#9c4c36', '#0000ff')
        self.change(f, 'classes.html', '#432206, 3 px; round', '#432206, 5 px; round')
        self.change(f, 'world.html', '(Spalose, 2026-12-23)', '(somebody)')
        got = '\n'.join(G.problems(f))
        for part in ('exits.html R-03: rm-s-room has #432206, 1.5 px; the tokens say #432206, 2.5 px', 'pics/rooms.svg is not there',
                     'pics/room.svg: no page shows it', 'city.html: floor.html#F-55 leads to no', 'city.html E-06: #0000ff',
                     'classes.html rm-s-wall: the tokens say #432206, 3 px', '"(somebody)" is no mark'):
            self.assertIn(part, got)

    def test_a_changed_drawing_makes_its_sheet_out_of_date(self):
        f = self.copy()
        self.change(f, 'pics/front.svg', '>One long line', '>A long line')
        self.assertEqual(G.stale(f), ['sheets/city.png is out of date'])
        self.change(f, 'pics/front.svg', '#432206', '#432207')
        self.assertEqual(G.stale(f), ['pics/front.svg: not the style of the tokens', 'sheets/city.png is out of date'])

    def test_the_glow_of_a_red_arrow_can_lie_under_the_lines(self):
        """As compose lays it: a drawing that sets the glow in by itself has an arrow without one."""
        use = '<svg><title>x</title>\n<use href="#rm-one-way%s"/>%s</svg>'
        both = G.dressed(use % ('.light', '<path/><use href="#rm-one-way"/>'))
        light, arrow = re.findall(r'<symbol.*?</symbol>', both)
        self.assertEqual(('rm-glow' in light, 'rm-f-one_way"' in light), (True, False))
        self.assertEqual(('rm-glow' in arrow, 'rm-f-one_way"' in arrow), (False, True))
        self.assertIn('rm-glow', G.dressed(use % ('', '')))

    def test_the_sandboxes_get_pages_that_exist_and_every_page_reaches_a_drawing_role(self):
        given = set()
        for role in ('surveyor', 'cartographer', 'decorator', 'reviewer'):
            for kind in ('city', 'world', 'dungeon', 'battlefield'):
                for _, src in zonefile.guides([(kind, 'dungeon' if kind == 'battlefield' else kind)], role):
                    self.assertTrue(os.path.exists(os.path.join(REPO, src)), src)
                    given |= {pathlib.Path(src).stem} if role in ('cartographer', 'decorator') else set()
        self.assertEqual(given, set(G.PAGES) - {'classes'})

    def test_a_role_can_read_its_pages_without_a_cut(self):
        """A command's output is cut somewhere past 25,000 characters. The cartographer reads in two commands, half of the pages
        each. The decorator reads in three, the surveyor reads in two, the reviewer in four, the zone reviewer in three, and their guides say which pages go together."""
        def size(pages):
            return sum(len(G.read(G.GUIDE / f'{p}.html')) for p in pages)
        parts = {'surveyor': (('index', 'floor'), ('exits',)), 'reviewer': (('index', 'walls'), ('floor', 'water'), ('exits',), ('labels',)),
                 'decorator': (('index', 'exits'), ('labels',), ('water',))}
        for look in ('city', 'world', 'dungeon'):
            for role in ('surveyor', 'cartographer', 'decorator', 'reviewer'):
                pages = [pathlib.Path(src).stem for _, src in zonefile.guides([('battlefield', look)], role) if src.endswith('.html')]
                if role not in parts:
                    self.assertLess(size(pages), 2 * 24000, (role, look))
                    continue
                commands = [*parts[role][:-1], (*parts[role][-1], look, 'battlefield')]    # the pages of the type go with the last
                self.assertEqual(sorted(pages), sorted(p for c in commands for p in c))
                for c in commands:
                    self.assertLess(size(c), 24000, (role, c))
        parts['zone-reviewer'] = (('index', 'exits'), ('labels',))      # a zone can have maps of every type
        self.assertLess(size(parts['zone-reviewer'][0]), 24000)
        self.assertLess(size(parts['zone-reviewer'][1]), 24000)
        self.assertLess(size(zonefile.TYPES), 24000)                    # its third command
        for role, commands in parts.items():
            said = G.read(REPO_PATH / f'.claude/skills/remapster-{role}/SKILL.md')
            line = next(x for x in said.splitlines() if x.startswith('- `style-guide/`'))
            told = re.findall(r'`(\w+)\.html`', line[line.index('is cut: '):])
            self.assertEqual(told, [p for c in commands for p in c], role)

    def test_what_is_under_discussion(self):
        self.assertEqual([c for p in G.PAGES for c, a in G.articles(G.read(G.GUIDE / f'{p}.html')) if 'under discussion' in a], [])

    def test_one_file(self):
        """Everything inside, every link lands, no id twice."""
        text = G.one()
        self.assertNotRegex(text, r'<img|src="(?!data:)')
        ids = re.findall(r'(?<![\w-])id="([^"]+)"', text)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(set(re.findall(r'href="#([^"]+)"', text)) - set(ids), set())


if __name__ == '__main__':
    unittest.main()
