"""SPEC 29: `mapgen advance` drives a run from one agent to the next: the agent's time, agent-out, the pending entry,
the owner's commit, then agent-in for the next step and the prompt; it stops on a failed stage."""
import json
import os
import subprocess
import time
import unittest
from unittest import mock

from tools.mapgen import advance as A
from tools.mapgen import notes as N
from tools.mapgen import review as R
from tools.mapgen import sandbox, session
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
        code, text = self.advance(done='cartographer')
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
        # next is the surveyor, never run here: its sandbox and the message to start it with, START.md's words
        self.assertIn('start (or resume) the remapster-surveyor agent with this message', text)
        self.assertIn(f'--done surveyor', text)
        self.assertIn(f'Map key: 900 (', text)
        self.assertIn(f'Your sandbox: {sandbox.folder_of(self.b, "surveyor")}{os.sep}.', text)
        self.assertIn('Round 1 of map 900.', text)
        self.assertIn('This is a first run (no send-back).', text)
        self.assertEqual(A.in_flight(self.b)[0], 'surveyor')
        with open(os.path.join(self.b.root, 'sessions', 'surveyor-r1.msg')) as fh:
            msg = fh.read()
        with open(os.path.join(sandbox.folder_of(self.b, 'surveyor'), 'START.md')) as fh:
            self.assertIn(msg.split('\n', 1)[1].strip(), fh.read())
        run = session.load(self.b)
        self.assertEqual(run['format'], 'remapster-run/1')
        self.assertEqual(run['roles']['cartographer']['runs'][0]['agent_out']['ok'], True)
        self.assertEqual(run['roles']['surveyor']['runs'][0]['message'], 'sessions/surveyor-r1.msg')
        self.assertIn('cartographer', run['pins']['skills'])
        self.assertEqual(run['state'], 'build')

    def test_not_finished_yet(self):
        """The done signal says an agent finished (B.2): its done file, or --done from the coordinator."""
        self.put(TS.PX_DRAWING)
        code, text = self.advance()
        self.assertEqual(code, 1)
        self.assertIn('the cartographer is in flight: run `mapgen advance 900 --done cartographer`', text)
        self.assertEqual(A.in_flight(self.b)[0], 'cartographer')
        os.makedirs(os.path.join(self.b.root, 'sessions'), exist_ok=True)
        with open(session.done_path(self.b, 'cartographer'), 'w') as fh:     # the launcher's done file
            fh.write('0\n')
        code, text = self.advance()
        self.assertEqual(code, 0, text)
        self.assertFalse(os.path.exists(session.done_path(self.b, 'cartographer')))
        self.assertEqual(A.in_flight(self.b)[0], 'surveyor')

    def test_a_half_drawing_is_taken_as_it_is(self):
        """No drawcheck (2026-12-19): agent-out takes the cartographer's drawing whatever it holds."""
        self.put(TS.HALF)
        code, text = self.advance(done='cartographer')
        self.assertEqual(code, 0, text)
        self.assertIn('agent-out: copied drawing.svg', text)
        self.assertEqual(A.in_flight(self.b)[0], 'surveyor')

    def test_a_failed_cover_stops_for_the_coordinator(self):
        """The surveyor's cover check, the one role check left, stops the run; --rerun starts it again with the
        errors as its feedback."""
        with open(os.path.join(self.b.zone, 'trim.json'), 'w') as fh:
            json.dump({'format': 'remapster-trim/1', 'layers': []}, fh)
        folder = sandbox.build(self.b, self.root, pin=False, role='surveyor')
        trim = {'format': 'remapster-trim/1', 'layers': [{'name': 'ground'}]}
        with open(os.path.join(folder, 'out', 'trim.json'), 'w') as fh:
            json.dump(trim, fh)
        for p in (mock.patch('tools.mapgen.extract.cover_all', return_value=(None, TS.COVER_FAILS, None)),
                  mock.patch('tools.mapgen.extract.read_trim', return_value=trim),
                  mock.patch('tools.mapgen.extract.build')):
            p.start()
            self.addCleanup(p.stop)
        self.assertEqual(A.in_flight(self.b)[0], 'surveyor')
        code, text = self.advance(done='surveyor')
        self.assertEqual(code, 1, text)
        self.assertIn("stop: agent-out refused the surveyor's trim (cover)", text)
        self.assertIn('errors: cover: layer ground shows 0.900 of its floor', text)
        self.assertIn(f'mapgen advance {self.b.map} --rerun', text)
        self.assertIsNone(A.in_flight(self.b))
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')     # the failure is committed
        code, text = self.advance(rerun=True)
        self.assertEqual(code, 0, text)
        self.assertIn('Failed stage, verbatim: extract cover failed on your last trim: cover: layer ground', text)
        self.assertIn('Round 2 of map 900.', text)
        self.assertEqual(A.in_flight(self.b)[0], 'surveyor')
        with open(os.path.join(folder, 'out', 'trim.json')) as fh:           # the same session's attempt, kept
            self.assertEqual(json.load(fh), trim)
        with open(os.path.join(folder, 'START.md')) as fh:
            self.assertIn('Failed stage, verbatim: extract cover failed', fh.read())

    def test_a_failed_compose_stops_for_the_coordinator(self):
        """After the roles, advance composes; a failed compose stops the run and names the role whose file it could not
        read. It is never accepted, only rerun."""
        self.put(TS.PX_DRAWING)
        self.assertEqual(self.advance(done='cartographer')[0], 0)
        sandbox._unlock(self.root)
        for role in ('surveyor', 'decorator'):
            N.record_run(self.b, role, 'agent-out')

        def broken(bundle):
            f = R.fail(bundle, 'compose', ['drawing.svg: not a valid drawing: no floor-L0'], 'compose failed')
            return False, f'{bundle.map}: compose failed, recorded as {f["id"]}'
        self.b.log('agent-out', time.time(), role='surveyor')            # the surveyor's agent is done
        with mock.patch('tools.mapgen.cli.final_compose', side_effect=broken):
            code, text = self.advance()
        self.assertEqual(code, 1, text)
        self.assertIn('compose failed, recorded as compose-failure-1', text)
        self.assertIn('stop: compose failed with 1 errors', text)
        self.assertIn('rerun the cartographer: mapgen agent-in 900 --role cartographer', text)
        self.assertFalse([c for c in R.next_step(self.b)['commands'] if 'mapgen accept' in c])
        self.assertNotIn('--force', text)                                # no printed command starts a sandbox over
        self.assertIn('mapgen advance 900 --rerun', text)
        with open(os.path.join(self.folder, 'scratch', 'mine.py'), 'w') as fh:
            fh.write('x')
        code, text = self.advance(rerun=True)                            # the same refresh a failed cover gets
        self.assertEqual(code, 0, text)
        self.assertIn('Failed stage, verbatim: compose failed: drawing.svg: not a valid drawing', text)
        self.assertEqual(A.in_flight(self.b)[0], 'cartographer')
        self.assertTrue(os.path.exists(os.path.join(self.folder, 'scratch', 'mine.py')))
        with open(os.path.join(self.folder, 'out', 'drawing.svg')) as fh:
            self.assertEqual(fh.read(), TS.PX_DRAWING)

    def test_a_send_back_is_no_failed_stage(self):
        out = []
        self.put(TS.PX_DRAWING)
        self.assertEqual(self.advance(done='cartographer')[0], 0)
        A.start_agent(self.b, 'cartographer', 'fix the reviewer\'s notes review-1-1-01', out, self.root, pin=False)
        self.assertIn('Sent back: fix the reviewer\'s notes review-1-1-01', '\n'.join(out))
        self.assertNotIn('Failed stage', '\n'.join(out))
        self.assertEqual(session.last_run(self.b, 'cartographer')['why'], 'findings')

    def test_no_next_command_starts_a_sandbox_over(self):
        for step in R.AGENTS + ('review', 'compose'):
            self.assertNotIn('--force', ' '.join(R._step(self.b, step, '', None)['commands']), step)

    def test_an_edit_while_the_agent_works(self):
        """advance stops, the agent stays in flight, and after agent-in it goes on."""
        self.put(TS.PX_DRAWING)
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:
            fh.write(TS.PX_DRAWING.replace('L880,480 L80,480 L80,320', 'L880,480 L80,480'))
        code, text = self.advance(done='cartographer')
        self.assertEqual(code, 1, text)
        self.assertIn('their edit wins, nothing copied', text)
        self.assertEqual(A.in_flight(self.b)[0], 'cartographer')
        sandbox.build(self.b, self.root, pin=False)
        code, text = self.advance(done='cartographer')
        self.assertEqual(code, 0, text)
        with open(os.path.join(self.b.zone, 'drawing.svg')) as fh:
            self.assertNotIn('L80,320', fh.read())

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
