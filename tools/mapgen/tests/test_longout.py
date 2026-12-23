"""Long outputs and helps of the roles' tools, and a map that does not exist (2026-12-23)."""
import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

from tools.mapgen import cli, zonefile
from tools.mapgen.tests.test_svgq import DRAWING
from tools.mapgen.tests.test_ximap import load

HERE = os.path.dirname(os.path.abspath(__file__))
AGENT = os.path.join(HERE, '..', 'agent')
X = load(os.path.join(AGENT, 'ximap.py'), 'ximap')


class Folder(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir)
        for f in ('out', 'scratch'):
            os.mkdir(os.path.join(self.dir, f))


class ShortenTests(Folder):
    def test_a_long_output_keeps_its_start_and_its_totals(self):
        text = ''.join(f'line {i} {"x" * 40}\n' for i in range(400)) + '400 lines in all\n'
        got = X.shorten(text, 'svgq-list', self.dir).splitlines()
        self.assertLess(sum(map(len, got)), X.SHORT + 300)
        self.assertTrue(got[0].startswith('line 0 '))
        self.assertEqual(got[-1], '400 lines in all')
        n = int(re.match(r'\.\.\. (\d+) more lines, [\d,]+ characters\. All of it: scratch/full/svgq-list\.txt', got[-2])[1])
        self.assertEqual(len(got) - 2 + n, 401)
        with open(os.path.join(self.dir, 'scratch', 'full', 'svgq-list.txt'), encoding='utf-8') as fh:
            self.assertEqual(fh.read(), text)

    def test_what_is_not_long_stays_and_leaves_no_file(self):
        text = 'x\n' * (X.LONG // 2)
        self.assertEqual(X.shorten(text, 'a', self.dir), text)
        self.assertFalse(os.path.exists(os.path.join(self.dir, 'scratch', 'full')))

    def test_one_long_line(self):
        got = X.shorten('y' * 20000, 'a', self.dir)
        self.assertIn('... 1 more line, 15,000 characters', got)

    def test_where_it_cannot_be_kept_it_is_not_cut(self):
        with open(os.path.join(self.dir, 'scratch', 'full'), 'w'):
            pass
        self.assertEqual(X.shorten('z\n' * 9000, 'a', self.dir), 'z\n' * 9000)


class WhereItGoesTests(Folder):
    """svgq in a sandbox: short for the session, whole for a pipe, a file of the sandbox, and --json."""

    def setUp(self):
        super().setUp()
        for n in os.listdir(AGENT):
            if n.endswith('.py'):
                shutil.copyfile(os.path.join(AGENT, n), os.path.join(self.dir, n))
        many = ''.join(f'<polyline id="wall-{i}" class="rm-s-wall_built" points="{i},300 {i},100"/>\n' for i in range(100, 300))
        with open(os.path.join(self.dir, 'drawing.svg'), 'w', encoding='utf-8') as fh:
            fh.write(DRAWING.replace('</g>\n<g id="room-5"', many + '</g>\n<g id="room-5"'))

    def run_q(self, stdout, *args):
        env = {k: v for k, v in os.environ.items() if k != 'REMAPSTER_SANDBOX'}
        r = subprocess.run([sys.executable, os.path.join(self.dir, 'svgq.py'), *args], cwd=self.dir, stdout=stdout,
                           stderr=subprocess.PIPE, text=True, encoding='utf-8', env=env)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout

    def read(self, path):
        with open(path, encoding='utf-8') as fh:
            return fh.read()

    def test_short_only_for_the_session(self):
        whole = self.run_q(subprocess.PIPE, 'list')
        self.assertGreater(len(whole), X.LONG)
        self.assertIn('wall-299', whole)
        mine = os.path.join(self.dir, 'scratch', 'list.txt')
        with open(mine, 'w', encoding='utf-8') as fh:
            self.run_q(fh, 'list')
        self.assertEqual(self.read(mine), whole)
        with tempfile.TemporaryDirectory() as other:                          # where Claude Code keeps a command's output
            path = os.path.join(other, 'output')
            with open(path, 'w', encoding='utf-8') as fh:
                self.run_q(fh, 'list')
            self.assertLess(len(self.read(path)), X.SHORT + 400)
            self.assertIn('All of it: scratch/full/svgq-list.txt', self.read(path))
            self.assertEqual(self.read(os.path.join(self.dir, 'scratch', 'full', 'svgq-list.txt')), whole)
            with open(path, 'w', encoding='utf-8') as fh:
                self.run_q(fh, 'list', '--json')
            self.assertGreater(len(json.loads(self.read(path))), 200)


class HelpTests(unittest.TestCase):
    def help(self, tool, *args):
        out = io.StringIO()
        mod = load(os.path.join(AGENT, tool + '.py'), tool)
        with contextlib.redirect_stdout(out):
            try:
                code = mod.main(list(args))
            except SystemExit as e:
                code = e.code
        self.assertIn(code, (0, None))
        return out.getvalue()

    def test_a_line_a_command_then_each_by_itself_then_all(self):
        for tool, name, says in (('svgq', 'lint', 'a stub is a wall'), ('svgq', 'reach', 'the finished ink (2026'),
                                 ('svgq', 'traced', 'svgq traced copy'), ('measure', 'drops', 'the tallest first in both')):
            short, one, whole = self.help(tool, '-h'), self.help(tool, name, '-h'), self.help(tool, 'help')
            self.assertLess(len(short), 3500, tool)
            self.assertIn(f'    {name} ', short)
            self.assertNotIn(says, short)
            self.assertIn(says, one, (tool, name))
            if name != 'reach':                                                # that one is svgreach.py's own text
                self.assertIn(says, whole)


class NoSuchMapTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir)
        os.makedirs(os.path.join(self.dir, 'zones', '85'))
        with open(os.path.join(self.dir, 'zones', '85', 'zone.json'), 'w') as fh:
            json.dump({'zone': 85, 'maps': [{'id': 1, 'name': 'Lavaule [S]'}]}, fh)

    def test_no_such(self):
        self.assertEqual(zonefile.no_such('85/0', self.dir), 'There is no map 85/0. Zone 85 has 85/1 (Lavaule [S]).')
        self.assertIn('There is no zone 999', zonefile.no_such('999', self.dir))
        self.assertIsNone(zonefile.no_such('85/1', self.dir))
        self.assertIsNone(zonefile.no_such('85', self.dir))
        os.makedirs(os.path.join(self.dir, 'zones', '85', '0'))              # one that has files here counts
        self.assertIsNone(zonefile.no_such('85/0', self.dir))

    def test_run_says_so_before_it_makes_anything(self):
        here = os.getcwd()
        self.addCleanup(os.chdir, here)
        os.chdir(self.dir)
        with mock.patch('tools.mapgen.run.start', side_effect=AssertionError('started'), create=True):
            for stage in ('run', 'wait', 'next'):
                with self.assertRaises(SystemExit) as e:
                    cli.main([stage, '85/0'])
                self.assertIn('There is no map 85/0. Zone 85 has 85/1', str(e.exception))
        self.assertFalse(os.path.exists(os.path.join(self.dir, 'build', 'runs', '85')))
        self.assertEqual(os.listdir(os.path.join(self.dir, 'zones', '85')), ['zone.json'])


if __name__ == '__main__':
    unittest.main()
