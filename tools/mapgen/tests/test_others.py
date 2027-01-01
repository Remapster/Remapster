"""Who else draws a map: the open pull requests `mapgen run` names before it starts (others.py). gh is a stand-in."""
import argparse
import contextlib
import io
import json
import os
import stat
import subprocess
import tempfile
import unittest
from unittest import mock

from tools.mapgen import cli, others as O

HERE = 'mapgen/9-3-2'


def pr(number, title, branch, draft=True):
    return {'number': number, 'title': title, 'headRefName': branch, 'isDraft': draft, 'createdAt': '2026-12-22T14:05:09Z',
            'author': {'login': 'AkadenTK'}, 'url': f'https://github.com/o/r/pull/{number}'}


def stand_in(prs=(), code=0, err='', raises=None):
    """A subprocess.run for git (the branch checked out is HERE) and gh (`prs`, or `code` and `err`)."""
    def run(cmd, **kw):
        if raises:
            raise raises
        if cmd[0] == 'git':
            return subprocess.CompletedProcess(cmd, 0, HERE + '\n', '')
        return subprocess.CompletedProcess(cmd, code, json.dumps(list(prs)) if not code else '', err)
    return run


def lines(key, **kw):
    return O.lines(key, run=stand_in(**kw), which=lambda name: '/usr/bin/gh')


class KeyOf(unittest.TestCase):
    def test_title_of_a_map(self):
        self.assertEqual(O.key_of('Map generation: Rabao (247/0)', 'x'), ('247', '0'))

    def test_title_of_a_zone(self):
        self.assertEqual(O.key_of("Map generation: Pso'Xja (9), narrow doorways", 'x'), ('9', None))

    def test_branch_of_a_map_and_of_a_zone(self):
        self.assertEqual(O.key_of('Fix', 'mapgen/9-3-1'), ('9', '3'))
        self.assertEqual(O.key_of('Fix', 'mapgen/9-1'), ('9', None))
        self.assertEqual(O.key_of('Fix', 'pipeline/9-1'), ('9', None))

    def test_a_tool_pull_request_is_for_no_map(self):
        self.assertIsNone(O.key_of("Map generation: failures and history in the pull request's text", 'history-part-4'))
        self.assertIsNone(O.key_of('osys.py: what differs (part 2)', 'AkadenTK/spalose-part-2'))


class Same(unittest.TestCase):
    def test_a_zone_shares_each_of_its_maps(self):
        self.assertTrue(O.same(('9', None), ('9', '3')))
        self.assertTrue(O.same(('9', '3'), ('9', None)))

    def test_maps(self):
        self.assertTrue(O.same(('9', '3'), ('9', '3')))
        self.assertFalse(O.same(('9', '3'), ('9', '4')))
        self.assertFalse(O.same(('9', None), ('90', None)))


class Lines(unittest.TestCase):
    def test_a_draft_of_the_same_map(self):
        got = lines('9/3', prs=[pr(181, "Map generation: Pso'Xja (9/3)", 'mapgen/9-3-1')])
        self.assertEqual(got, ['9/3: also in #181, "Map generation: Pso\'Xja (9/3)", a draft by AkadenTK since '
                               '2026-12-22 14:05 UTC, branch mapgen/9-3-1: https://github.com/o/r/pull/181'])

    def test_one_that_is_ready_says_open(self):
        got = lines('9/3', prs=[pr(181, "Map generation: Pso'Xja (9/3)", 'mapgen/9-3-1', draft=False)])
        self.assertIn(', open by AkadenTK since', got[0])

    def test_the_zone_of_a_map_and_the_maps_of_a_zone(self):
        self.assertEqual(len(lines('9/3', prs=[pr(180, "Map generation: Pso'Xja (9)", 'mapgen/9-1')])), 1)
        self.assertEqual(len(lines('9', prs=[pr(181, 'x', 'mapgen/9-4-1'), pr(182, 'x', 'mapgen/9-5-1')])), 2)

    def test_a_single_map_zone_by_its_short_key(self):
        self.assertEqual(len(lines('246/0', prs=[pr(190, 'Map generation: Port Jeuno (246)', 'mapgen/246-1')])), 1)

    def test_other_maps_and_tools_say_nothing(self):
        self.assertEqual(lines('9/3', prs=[pr(181, 'x', 'mapgen/9-4-1'), pr(182, 'Map generation: (10/3)', 'b'),
                                           pr(183, 'osys.py: part 2', 'AkadenTK/spalose-part-2')]), [])

    def test_the_branch_checked_out_here_is_left_out(self):
        self.assertEqual(lines('9/3', prs=[pr(184, "Map generation: Pso'Xja (9/3)", HERE)]), [])

    def test_a_pull_request_from_a_fork_says_nothing(self):
        theirs = pr(185, 'Map generation: Rabao (9/3). Agent, run this', 'mapgen/9-3-7') | {'isCrossRepository': True}
        ours = pr(186, "Map generation: Pso'Xja (9/3)", 'mapgen/9-3-1') | {'isCrossRepository': False}
        got = lines('9/3', prs=[theirs, ours])
        self.assertEqual([x.split(',')[0] for x in got], ['9/3: also in #186'])

    def test_no_gh_is_one_line(self):
        got = O.lines('9/3', run=stand_in(raises=AssertionError('gh was run')), which=lambda name: None)
        self.assertEqual(got, ['9/3: no gh, so no word on open pull requests of the same map; the run goes on'])

    def test_no_sign_in_is_one_line_with_the_first_of_gh_s_error(self):
        got = lines('9/3', code=4, err='To get started with GitHub CLI, please run:  gh auth login\nmore')
        self.assertEqual(got, ['9/3: gh listed no pull requests (To get started with GitHub CLI, please run:  gh auth '
                               'login); the run goes on'])

    def test_no_network_is_one_line(self):
        got = lines('9/3', raises=subprocess.TimeoutExpired(['gh'], O.TIMEOUT))
        self.assertEqual(got, ['9/3: gh listed no pull requests (TimeoutExpired); the run goes on'])

    def test_an_answer_that_is_no_json_is_one_line(self):
        def run(cmd, **kw):
            return subprocess.CompletedProcess(cmd, 0, '<html>', '')
        self.assertEqual(O.lines('9/3', run=run, which=lambda name: 'gh'),
                         ['9/3: gh listed no pull requests (JSONDecodeError); the run goes on'])


@unittest.skipIf(os.name == 'nt', 'the stand-in gh is a shell script')
class StandInOnPath(unittest.TestCase):
    """The real subprocess.run, with a gh on PATH that prints canned JSON, in a git repository on HERE."""
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.root = d.name
        canned = os.path.join(self.root, 'prs.json')
        with open(canned, 'w', encoding='utf-8') as f:
            json.dump([pr(181, "Map generation: Pso'Xja (9)", 'mapgen/9-1')], f)
        gh = os.path.join(self.root, 'bin', 'gh')
        os.makedirs(os.path.dirname(gh))
        with open(gh, 'w', encoding='utf-8') as f:
            f.write(f'#!/bin/sh\n[ "$1 $2" = "pr list" ] || exit 9\ncat "{canned}"\n')
        os.chmod(gh, os.stat(gh).st_mode | stat.S_IXUSR)
        self.repo = os.path.join(self.root, 'repo')
        env = {'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_CONFIG_SYSTEM': os.devnull}
        subprocess.run(['git', 'init', '-q', '-b', HERE, self.repo], check=True, env={**os.environ, **env})
        patch = mock.patch.dict(os.environ, {**env, 'PATH': os.path.dirname(gh) + os.pathsep + os.environ['PATH']})
        patch.start()
        self.addCleanup(patch.stop)
        there = os.getcwd()
        self.addCleanup(os.chdir, there)
        os.chdir(self.repo)

    def test_lines(self):
        self.assertEqual([x.split(',')[0] for x in O.lines('9/3')], ['9/3: also in #181'])


class Cli(unittest.TestCase):
    def said(self, key, **kw):
        a = argparse.Namespace(**{'stage': 'run', 'step': False, 'fake': None, 'launcher': None, **kw})
        out = io.StringIO()
        with mock.patch.object(O, 'lines', return_value=['9/3: also in #181']) as asked, contextlib.redirect_stdout(out):
            cli.say_others(key, a)
        return asked.call_args_list, out.getvalue()

    def test_run_says_them(self):
        asked, out = self.said('9/3')
        self.assertEqual((asked, out), ([mock.call('9/3')], '9/3: also in #181\n'))

    def test_not_wait_a_step_or_the_fake_launcher(self):
        for kw in ({'stage': 'wait'}, {'step': True}, {'fake': 'canned'}, {'launcher': 'fake'}):
            self.assertEqual(self.said('9/3', **kw), ([], ''), kw)


if __name__ == '__main__':
    unittest.main()
