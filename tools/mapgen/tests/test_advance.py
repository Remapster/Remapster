"""SPEC 29: `mapgen advance` drives a run from one agent to the next: the agent's time, agent-out, the pending entry,
the owner's commit, then agent-in for the next step and the prompt; it stops on a failed stage."""
import json
import os
import subprocess
import unittest

from tools.mapgen import advance as A
from tools.mapgen import notes as N
from tools.mapgen import review as R
from tools.mapgen import sandbox
from tools.mapgen.tests import test_compose as TC
from tools.mapgen.tests import test_sandbox as TS

ME = {'GIT_AUTHOR_NAME': 'setup', 'GIT_AUTHOR_EMAIL': 'setup@example.org', 'GIT_COMMITTER_NAME': 'setup',
      'GIT_COMMITTER_EMAIL': 'setup@example.org'}


class Advance(unittest.TestCase):
    def setUp(self):
        self.repo = TC.TempRepo().__enter__()
        self.repo.code()
        self.root = self.repo.root
        self.b = TS.make_map(self.repo)
        self.git('init', '-q')
        self.git('add', '-A', '--', 'zones', 'metadata')
        self.git('commit', '-q', '-m', 'start', env={**os.environ, **ME})
        self.settings(ownerName='The Owner', ownerEmail='owner@example.org', commitTrailer='Co-Authored-By: Test')
        self.folder = sandbox.build(self.b, self.root, pin=False)        # the cartographer in flight

    def tearDown(self):
        sandbox._unlock(self.root)
        self.repo.__exit__()

    def git(self, *args, env=None):
        return subprocess.run(['git', '-C', self.root, *args], capture_output=True, text=True, check=True,
                              env=env).stdout.strip()

    def settings(self, **kw):
        with open(os.path.join(self.root, 'local.settings.json'), 'w') as fh:
            json.dump(kw, fh)

    def put(self, drawing):
        for name, text in (('drawing.svg', drawing), ('notes.md', '# notes\n')):
            with open(os.path.join(self.folder, 'out', name), 'w') as fh:
                fh.write(text)

    def advance(self, **kw):
        code, lines = A.advance(self.b, self.root, pin=False, **kw)
        return code, '\n'.join(lines)

    def test_an_agent_out_to_the_next_agent(self):
        self.assertEqual(A.in_flight(self.b)[0], 'cartographer')
        self.put(TS.PX_DRAWING)
        code, text = self.advance()
        self.assertEqual(code, 0, text)
        self.assertIn('cartographer: agent time', text)
        with open(os.path.join(self.b.root, 'log.txt')) as fh:
            self.assertRegex(fh.read(), r' agent [\d.]+s role=cartographer\n')
        self.assertEqual(N.status(self.b, 'cartographer')['state'], 'pending')
        self.assertEqual(self.git('log', '-1', '--format=%an <%ae> | %cn <%ce>'),
                         'The Owner <owner@example.org> | The Owner <owner@example.org>')
        msg = self.git('log', '-1', '--format=%B')
        self.assertTrue(msg.startswith('Map generation: '), msg)
        self.assertTrue(msg.endswith('Co-Authored-By: Test'), msg)
        self.assertIn('zones/900/map1/drawing.svg', self.git('show', '--name-only', '--format=', 'HEAD'))
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')
        # next is the surveyor, never run here: its sandbox and the prompt to start it with
        self.assertIn('start a remapster-surveyor agent with this prompt', text)
        self.assertIn(f'Map key: 900 (', text)
        self.assertIn(f'Your sandbox: {sandbox.folder_of(self.b, "surveyor")}{os.sep}.', text)
        self.assertIn('This is a first run (no send-back).', text)
        self.assertEqual(A.in_flight(self.b)[0], 'surveyor')

    def test_not_finished_yet(self):
        code, text = self.advance()                                      # out/ holds only the seeded copy
        self.assertEqual(code, 1)
        self.assertIn('has not finished', text)
        self.assertEqual(A.in_flight(self.b)[0], 'cartographer')

    def test_a_failed_stage_stops_for_the_coordinator(self):
        self.put(TS.HALF)
        code, text = self.advance()
        self.assertEqual(code, 1, text)
        self.assertIn('agent-out: ', text)
        self.assertIn("stop: agent-out refused the cartographer's drawing", text)
        self.assertIn(f'mapgen advance {self.b.map} --rerun', text)
        self.assertIsNone(A.in_flight(self.b))
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')     # the failure is committed
        self.assertEqual(R.next_step(self.b)['step'], 'decide')
        code, text = self.advance(rerun=True)
        self.assertEqual(code, 0, text)
        self.assertIn('send-back after agent-out refused your last attempt. Feedback: agent-out refused', text)
        self.assertTrue(os.path.isdir(os.path.join(self.folder, 'previous')))
        self.assertEqual(A.in_flight(self.b)[0], 'cartographer')

    def test_the_owner_comes_from_settings_or_git_never_from_here(self):
        self.settings()
        with self.assertRaises(A.Stop) as e:
            A.owner(self.root)
        self.assertIn('ownerName', str(e.exception))
        self.git('config', 'user.name', 'Git Owner')
        self.git('config', 'user.email', 'git@example.org')
        self.assertEqual(A.owner(self.root), ('Git Owner', 'git@example.org'))
        self.settings(ownerName='Set', ownerEmail='set@example.org')
        self.assertEqual(A.owner(self.root), ('Set', 'set@example.org'))
        with open(A.__file__, encoding='utf-8') as fh:
            self.assertNotRegex(fh.read(), r'[\w.]+@(?!example)[\w-]+\.\w+')


if __name__ == '__main__':
    unittest.main()
