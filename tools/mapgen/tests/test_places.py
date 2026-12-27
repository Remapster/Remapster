"""mapgen's settings (config.py) and the places for role agents (places.py): the limit across processes, waiting,
killed holders, a PC's own values."""
import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

from tools.mapgen import config as C, limits as L, osys, places as PL, progress as P, run as U, session as SN, ui
from tools.mapgen.tests import standin
from tools.mapgen.tests import test_run as TR

HOLD = """import sys, time
from tools.mapgen import places as PL
p = PL.take(sys.argv[1], {'map': sys.argv[2], 'account': None}, lambda *a: print('waits', *a, flush=True))
print('has', flush=True)
sys.stdin.read()                                # until the test lets go
"""
STEP = """import sys
from unittest import mock
from tools.mapgen import run as U
from tools.mapgen.bundle import Bundle
root = sys.argv[1]
with mock.patch('tools.mapgen.run.data_due', return_value=False):
    code, lines = U.run(Bundle('900', root), root, launcher=U.ClaudeP(), pin=False)
print(*lines, sep='\\n')
sys.exit(code)
"""


AT_ONCE = 8 if osys.WINDOWS else 2                  # seconds for a session that has nothing to do: its processes start slowly there


def until(what, s=60 if osys.WINDOWS else 20):
    t0 = time.time()
    while time.time() - t0 < s:
        got = what()
        if got:
            return got
        time.sleep(0.02)
    raise AssertionError('it did not happen')


def put(repo, **kw):
    path = os.path.join(repo, 'local.settings.json')
    had = {}
    with contextlib.suppress(OSError):
        with open(path) as fh:
            had = json.load(fh)
    with open(path + '.new', 'w') as fh:
        json.dump({**had, **kw}, fh)
    os.replace(path + '.new', path)


class Places(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.repo = t.name
        put(self.repo, agentPlaces=os.path.join(self.repo, 'agents'), maxAgents=2)

    def hold(self, name, repo=None):
        p = subprocess.Popen([sys.executable, '-c', HOLD, repo or self.repo, name], cwd=TR.REPO, stdin=subprocess.PIPE,
                             stdout=subprocess.PIPE, text=True)

        def end():
            p.kill()
            p.communicate()
        self.addCleanup(end)
        until(lambda: name in self.maps('working') + self.maps('waiting'))
        return p

    def maps(self, state):
        return [x.get('map') for x in PL.look(self.repo)[state]]

    def test_the_limit_holds_across_processes_and_the_first_come_goes_first(self):
        a = self.hold('a')
        self.assertEqual(a.stdout.readline(), 'has\n')
        rest = {n: self.hold(n) for n in 'bcde'}
        self.assertEqual(rest['c'].stdout.readline(), 'waits 2 2 0\n')
        self.assertEqual(rest['d'].stdout.readline(), 'waits 2 2 1\n')
        time.sleep(1.2)                                     # a look or more: nobody slips in
        self.assertEqual((self.maps('working'), self.maps('waiting')), (['a', 'b'], ['c', 'd', 'e']))
        a.communicate('')                                   # it ends
        until(lambda: self.maps('working') == ['b', 'c'])
        self.assertEqual(self.maps('waiting'), ['d', 'e'])

    def test_a_killed_holder_or_waiter_gives_its_place_back(self):
        a, _, c = (self.hold(n) for n in 'abc')
        self.hold('d')
        c.kill()
        c.wait()
        a.kill()
        until(lambda: self.maps('working') == ['b', 'd'])
        self.assertEqual(self.maps('waiting'), [])
        self.assertEqual(len([x for x in os.listdir(PL.folder(self.repo)) if x.endswith('.json')]), 2)

    def test_a_new_limit_holds_at_once(self):
        for n in 'abc':
            self.hold(n)
        self.assertEqual(self.maps('waiting'), ['c'])
        put(self.repo, maxAgents='many')                    # half an edit: the old one holds
        time.sleep(1.2)
        self.assertEqual(self.maps('waiting'), ['c'])
        put(self.repo, maxAgents=3)
        until(lambda: self.maps('waiting') == [])

    def test_a_workspace_keeps_to_its_own_limit(self):
        with tempfile.TemporaryDirectory() as low:
            put(low, agentPlaces=PL.folder(self.repo), maxAgents=1)
            self.hold('a')
            self.hold('low', low)                           # it counts the others' sessions, and holds up nobody
            self.hold('b')
            until(lambda: self.maps('working') == ['a', 'b'])
            self.assertEqual(self.maps('waiting'), ['low'])

    def test_heavy_jobs_at_once(self):
        lock = os.path.join(self.repo, 'heavy.lock')
        put(self.repo, heavyLock=lock)
        heavy = U.heavy_lock(self.repo)
        for n, free in ((1, False), (2, True)):
            put(self.repo, maxHeavyJobs=n)
            got = threading.Event()

            def second():
                with heavy():
                    got.set()
            with heavy():
                t = threading.Thread(target=second)
                t.start()
                self.assertEqual(got.wait(0.6), free)
            t.join()


class Config(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.repo = t.name

    def test_the_defaults_are_the_committed_file(self):
        with open(os.path.join(C.CODE, C.DEFAULTS)) as fh:
            doc = json.load(fh)
        self.assertEqual({k: v for k, (v, _) in C.values(self.repo).items()}, doc)
        self.assertEqual(doc['maxAgents'], 4)

    def test_a_pc_has_its_own(self):
        put(self.repo, maxAgents=2, agentPlaces=os.path.join(self.repo, 'agents'))
        self.assertEqual(C.values(self.repo)['maxAgents'], (2, os.path.join(self.repo, 'local.settings.json')))
        text = '\n'.join(C.show(self.repo))
        self.assertRegex(text, r'maxAgents +2 .*local\.settings\.json\)')
        self.assertRegex(text, r'maxHeavyJobs +1 .*\(mapgen\.settings\.json\)')
        self.assertIn('sessions at work: 0 of 2', text)

    def test_a_bad_value_is_named(self):
        for key, bad in (('maxAgents', 0), ('maxAgents', '4'), ('maxAgents', True), ('maxAgents', 2.5), ('maxHeavyJobs', None), ('agentRetries', -1),
                         ('progressEvery', -1), ('progressModel', 5), ('muteTickets', 'yes'), ('muteTickets', 1)):
            with self.subTest(key=key, bad=bad):
                put(self.repo, **{k: v for k, (v, _) in C.values(tempfile.gettempdir()).items()})
                put(self.repo, **{key: bad})
                with self.assertRaises(C.Bad) as e:
                    C.values(self.repo)
                self.assertIn(f'"{key}" in {self.repo}', str(e.exception))
                self.assertIn('it must be', str(e.exception))
        with open(os.path.join(self.repo, 'local.settings.json'), 'w') as fh:
            fh.write('{"maxAgents": ')
        self.assertRaisesRegex(C.Bad, 'cannot be read as JSON', C.values, self.repo)

    def test_a_worktree_has_the_main_checkouts(self):
        main, tree = os.path.join(self.repo, 'main'), os.path.join(self.repo, 'tree')
        git = lambda *a: subprocess.run(['git', '-C', main, '-c', 'user.name=x', '-c', 'user.email=x@example.org', *a],
                                        check=True, capture_output=True)
        os.makedirs(main)
        git('init', '-q')
        git('commit', '-q', '--allow-empty', '-m', 'x')
        git('worktree', 'add', '-q', tree)
        put(main, maxAgents=7, progressEvery=5)
        put(tree, progressEvery=9)
        got = {k: v for k, (v, _) in C.values(tree).items()}
        self.assertEqual((got['maxAgents'], got['progressEvery'], got['maxHeavyJobs']), (7, 9, 1))


class Runs(TR.Claude):
    """`mapgen run` with a stand-in for claude, one place on the machine."""
    def setUp(self):
        super().setUp()
        self.mgs = []
        put(self.root, maxAgents=1)

    def tearDown(self):
        """What the test left running ends here, while its folder is there. In a cleanup it is gone, and with it
        `agentPlaces`: PL.look then has the machine's own folder, and the sessions there are real."""
        for p in self.mgs:                                  # first: one that waits would start a session now
            p.kill()
            p.wait()
            for f in filter(None, (p.stdin, p.stdout)):
                f.close()
        top = PL.folder(self.root)
        self.assertEqual(top, os.path.join(self.root, 'agents'))
        for x in PL.look(self.root)['working']:
            if x.get('session'):                            # the other tickets are of this process
                with contextlib.suppress(ProcessLookupError):
                    standin.kill(x['pid'])
        super().tearDown()

    def mg(self, root=None):
        """`mapgen run` as a process of its own; tearDown ends it."""
        p = subprocess.Popen([sys.executable, '-c', STEP, root or self.root], cwd=TR.REPO, stdout=subprocess.PIPE, text=True)
        self.mgs.append(p)
        return p

    def at(self):
        got = PL.look(self.root)
        return [x.get('root') for x in got['working']], [x.get('root') for x in got['waiting']]

    def test_a_session_has_the_place_until_it_ends(self):
        slow = self.flag('slow')
        self.step(launcher=self.how)
        e = SN.last_run(self.b, 'surveyor')
        self.assertEqual([x['pid'] for x in PL.look(self.root)['working']], [e['pid']])
        standin.kill(e['pid'])
        until(lambda: self.at() == ([], []))
        os.remove(slow)
        self.step(launcher=self.how)                        # says it failed: no retries here
        self.step(launcher=self.how)
        self.finished()
        self.assertEqual(self.at(), ([], []))               # given back before the done file is there
        self.assertNotIn('agent wait', [x['step'] for x in SN.load(self.b)['steps']])       # no wait: nothing logged

    def test_what_the_session_leaves_running_has_no_place(self):
        exe = os.path.join(self.home.name, 'bin', 'claude')
        with open(exe) as fh:
            text = fh.read()
        with open(exe, 'w') as fh:
            fh.write(text.replace('print(', "import subprocess; subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(20)'], stdout=subprocess.DEVNULL)"
                                  '\nprint(', 1))
        self.step(launcher=self.how)
        self.finished()
        self.assertEqual(self.at(), ([], []))

    def test_a_run_over_the_limit_waits_and_says_so(self):
        busy = PL.take(self.root, {'map': '1', 'role': 'reviewer'})
        got = []
        t = threading.Thread(target=lambda: got.append(self.step(launcher=self.how)))
        with contextlib.redirect_stdout(io.StringIO()) as said:
            t.start()
            until(lambda: self.at()[1] and 'waits for a slot' in said.getvalue())
            time.sleep(2.2)
            self.assertIsNone(SN.last_run(self.b, 'surveyor').get('launched_at'))
            self.assertEqual(ui.waiting_for(self.b)['limit'], 1)
            head = ui.summary('w', self.b, SN.load(self.b))
            busy.close()
            t.join(20)
        self.assertEqual((head['role'], head['waiting']['working']), ('surveyor', 1))
        self.assertEqual((head['lane'], head['queue']['role'], head['queue']['order'][:2]), ('queue', 'surveyor', '1-'))
        self.assertFalse(head['roles']['surveyor']['runs'][0]['live'])
        self.assertEqual(got, [0], self.said)
        self.finished()
        self.step(launcher=self.how)
        self.finished()
        self.assertIsNone(ui.waiting_for(self.b))
        with open(os.path.join(self.b.root, 'log.txt')) as fh:
            log = fh.read()
        self.assertRegex(log, r'agent-queue .*role=surveyor working=1 limit=1')
        self.assertRegex(log, r'agent-wait [2-9]')
        self.assertEqual([x['text'][:8] for x in P.notes(self.b.root)][:2], ['Waiting ', 'Going on'])
        wait = next(x for x in SN.load(self.b)['steps'] if x['step'] == 'agent wait')
        e = SN.runs(self.b, 'surveyor')[0]
        self.assertGreaterEqual(wait['s'], 2)
        self.assertLess(e['wall_s'], AT_ONCE)                     # the wait is not the role's time
        self.assertIsNone(e.get('failed_launches'))

    def test_a_run_killed_while_it_waits_goes_on_later(self):
        busy = PL.take(self.root, {'map': '1'})
        p = self.mg()
        until(lambda: self.at()[1])
        p.kill()
        p.communicate()
        self.assertEqual(self.at()[1], [])
        busy.close()
        self.assertEqual(self.step(launcher=self.how), 0, self.said)
        self.finished()
        self.assertEqual(len(SN.runs(self.b, 'surveyor')), 1)

    def test_runs_of_other_workspaces_count(self):
        """Three `mapgen run`, each a process on a checkout of its own: two sessions at once, then the third."""
        slow = self.flag('slow')
        others = []
        for _ in range(2):
            o = TR.Base('setUp')
            o.setUp()
            self.addCleanup(o.doCleanups)
            self.addCleanup(o.tearDown)
            others.append(o)
        roots = [self.root] + [o.root for o in others]
        for r in roots:
            put(r, maxAgents=2, agentPlaces=PL.folder(self.root))
        ps = [self.mg(r) for r in roots]
        until(lambda: [len(x) for x in self.at()] == [2, 1])
        until(lambda: sum(p.poll() is not None for p in ps) == 2)            # their mg is done, the sessions stay
        time.sleep(1.2)
        self.assertEqual([len(x) for x in self.at()], [2, 1])
        third, first = self.at()[1][0], PL.look(self.root)['working'][0]
        os.remove(slow)
        standin.kill(first['pid'])
        until(lambda: U._process(first['pid']) is None)
        PL.let_go(self.root, first['root'])                 # no `mapgen wait` there that would retry it
        self.assertEqual([p.wait(20) for p in ps], [0, 0, 0])
        said = [p.communicate()[0] for p in ps]
        self.assertEqual(sum('waits for a slot: 2 sessions are at work' in s for s in said), 1)
        done = os.path.join(third, 'sessions', 'surveyor.done')
        until(lambda: os.path.exists(done))


class Retries(Runs):
    """A session that crashes is started again, before every run that waits."""
    def setUp(self):
        super().setUp()
        put(self.root, agentRetries=3)

    def e(self):
        return SN.last_run(self.b, 'surveyor')

    def crash(self):
        """The session at work is killed, once it has its transcript."""
        until(lambda: U.transcript(SN.load(self.b)['roles']['surveyor']['session']))
        pid = self.e()['pid']
        standin.kill(pid)
        until(lambda: U._process(pid) is None)

    def go_wait(self, repo=None):
        """`mapgen wait` in a thread: [its exit code] once it ended, and the thread."""
        got = []
        t = threading.Thread(target=lambda: got.append(U.wait(self.b, lambda: self.step(launcher=self.how), poll=0.05,
                                                              say=lambda x, **k: self.said.append(x))), daemon=True)
        t.start()
        return got, t

    def waiter(self, name='other'):
        p = subprocess.Popen([sys.executable, '-c', HOLD, self.root, name], cwd=TR.REPO, stdin=subprocess.PIPE,
                             stdout=subprocess.PIPE, text=True)
        self.mgs.append(p)
        until(lambda: name in [x.get('map') for x in PL.look(self.root)['waiting']])
        return p

    def test_a_retry_goes_before_the_runs_that_wait(self):
        slow = self.flag('slow')
        self.step(launcher=self.how)
        other = self.waiter()
        self.crash()
        time.sleep(1.5)                                     # the other looks: the place is kept
        self.assertEqual([x['map'] for x in PL.look(self.root)['waiting']], ['other'])
        self.assertEqual(self.step(launcher=self.how), 0, self.said)
        now = PL.look(self.root)['working']
        self.assertEqual([(x['map'], x['retry']) for x in now], [(self.b.map, 'retry 1 of 3')])
        self.assertIn('retry 1 of 3', '\n'.join(C.show(self.root)))
        self.assertEqual(ui.summary('w', self.b, SN.load(self.b))['retry'], 'retry 1 of 3')
        told = self.message('surveyor', 1)
        self.assertIn('You were cut off before you had finished', told)
        self.assertIn('this is retry 1 of 3', told)
        self.assertIn('Same session', told)
        until(lambda: len(self.calls()) == 2)
        self.assertEqual(self.calls()[1]['args'][1], '--resume')
        self.assertIn('retry 1 of 3', self.calls()[1]['args'][-1])
        os.remove(slow)
        self.crash()
        self.step(launcher=self.how)
        self.finished()
        self.assertEqual(other.stdout.readline()[:5], 'waits')
        self.assertEqual(other.stdout.readline(), 'has\n')     # it ended well: nothing is kept, the other goes
        self.assertEqual(len(self.e()['failed_launches']), 2)
        with open(os.path.join(self.b.root, 'log.txt')) as fh:
            log = fh.read()
        self.assertRegex(log, r'agent-crash .*retry=2 of=3')
        self.assertRegex(log, r'agent-retry .*retry=2 of=3')
        texts = [x['text'] for x in P.notes(self.b.root)]
        self.assertTrue(any(x.startswith('Waiting for retry 1 of 3') for x in texts), texts)
        self.assertIn('Starting retry 2 of 3', texts)

    def test_crashed_ones_keep_their_order(self):
        busy = PL.take(self.root, {'map': 'busy'})
        got = []
        for name, first in (('late', None), ('second', 200), ('first', 100)):
            def go(name=name, first=first):
                p = PL.take(self.root, {'map': name, 'root': name}, first=first)
                got.append(name)
                p.close()
            threading.Thread(target=go, daemon=True).start()
            until(lambda n=name: n in [x['map'] for x in PL.look(self.root)['waiting']])
        self.assertEqual([x['map'] for x in PL.look(self.root)['waiting']], ['first', 'second', 'late'])
        busy.close()
        until(lambda: len(got) == 3)
        self.assertEqual(got, ['first', 'second', 'late'])

    def test_a_place_is_not_kept_for_ever(self):
        self.flag('slow')
        self.step(launcher=self.how)
        self.crash()
        with mock.patch.object(PL, 'GRACE', 0.5):
            PL.look(self.root)
            time.sleep(0.6)
            PL.take(self.root, {'map': 'other'}, lambda *a: self.fail('it waits')).close()

    def test_three_retries_then_it_stops(self):
        fail = self.flag('fail')
        got, t = self.go_wait()
        t.join(40)
        self.assertEqual(got, [1], self.said)
        self.assertEqual(len(self.calls()), 4)
        self.assertIn("the surveyor's session failed: exit 0: done (3 of 3 retries used)", '\n'.join(self.said))
        PL.take(self.root, {'map': 'other'}, lambda *a: self.fail('it waits')).close()      # its place is free at once
        e = self.e()
        self.assertEqual((e['retry'], len(e['failed_launches'])), (None, 4))
        # claude gives the session's total each time, 0.25 USD here: the first try has it, the later ones added nothing
        self.assertEqual([x['cost_usd'] for x in e['failed_launches']], [0.25, 0, 0, 0])
        os.remove(fail)
        self.assertEqual(self.step(launcher=self.how), 0)   # an editor's `run`: the same round
        self.finished()
        self.step(launcher=self.how)
        self.assertEqual(SN.runs(self.b, 'surveyor')[0]['cost_usd'], 0)
        rows = [r for r in U.timing_rows(self.b) if r[1] == 'surveyor (cut off)']
        self.assertEqual(len(rows), 4)
        self.assertRegex(U.timings_md(self.b), r'\| surveyor \(cut off\) \| 4 \| .* 0\.25 \|')
        self.finished()

    def test_the_count_is_cleared_on_completion(self):
        fail = self.flag('fail')
        self.step(launcher=self.how)
        self.finished()
        for k in (1, 2):
            if k == 2:
                os.remove(fail)
            self.step(launcher=self.how)
            self.finished()
            self.assertEqual(self.e()['retry']['n'], k)
        self.step(launcher=self.how)                        # it completed; no trim: a normal send-back
        self.finished()
        self.assertEqual(len(SN.runs(self.b, 'surveyor')), 2)
        self.assertEqual([x.get('retry') for x in SN.runs(self.b, 'surveyor')], [None, None])
        self.assertNotIn('cut off', self.message('surveyor', 2))

    def test_a_stop_on_purpose_is_not_retried(self):
        slow = self.flag('slow')
        got, t = self.go_wait()
        until(lambda: U.transcript(SN.load(self.b)['roles'].get('surveyor', {}).get('session')))
        self.assertIn('stopped the surveyor', U.stop(self.b))
        t.join(20)
        self.assertEqual(got, [1])
        self.assertIn('stopped on purpose', self.said[-1])
        self.assertEqual(len(self.calls()), 1)
        PL.take(self.root, {'map': 'other'}, lambda *a: self.fail('it waits')).close()
        os.remove(slow)
        self.assertEqual(self.step(launcher=self.how, person=True), 0)
        self.finished()
        self.assertIsNone(self.e()['retry'])
        self.assertEqual(self.calls()[-1]['args'][1], '--resume')

    def test_a_waiting_run_is_stopped_on_purpose(self):
        busy = PL.take(self.root, {'map': '1'})
        got, t = self.go_wait()
        until(lambda: self.at()[1])
        U.stop(self.b)
        t.join(20)
        self.assertEqual(got, [1])
        self.assertEqual(self.at()[1], [])
        busy.close()

    def test_what_a_person_must_put_right_is_not_retried(self):
        for said in ('Not logged in \u00b7 Please run /login', 'Failed to authenticate. API Error: 401 Invalid bearer token',
                     'Credit balance is too low',
                     "There's an issue with the selected model (x). It may not exist or you may not have access to it."):
            self.assertRegex(said, U.PERSON)
        for said in ('API Error: 529 Overloaded.', 'API Error: Server is temporarily limiting requests (not your usage limit)'):
            self.assertNotRegex(said, U.PERSON)
            self.assertIsNone(L.found({'api_error_status': 429}, said))
        for script, says in (("echo 'Not logged in' >&2; exit 1", 'exit 1: Not logged in'), ('exit 127', 'exit 127')):
            with open(os.path.join(self.home.name, 'bin', 'claude'), 'w') as fh:
                fh.write(f'#!/bin/sh\n{script}\n')
            self.step(launcher=self.how)
            self.finished()
            self.assertEqual(self.step(launcher=self.how), 1)
            self.assertIn(says, self.said[-1])

    def test_a_retry_after_mg_was_restarted(self):
        """mg dies while the retry waits; the next `mapgen run` has the count and its place in the line."""
        slow = self.flag('slow')
        self.step(launcher=self.how)
        self.crash()
        PL.let_go(self.root, os.path.abspath(self.b.root))
        busy = PL.take(self.root, {'map': 'busy'})
        p = self.mg()
        until(lambda: self.at()[1])
        p.kill()
        p.communicate()
        self.assertEqual(self.e()['retry']['n'], 1)
        other = self.waiter()
        got = []
        t = threading.Thread(target=lambda: got.append(self.step(launcher=self.how)))
        t.start()
        until(lambda: len(self.at()[1]) == 2)
        busy.close()
        t.join(20)
        self.assertEqual((got, self.e()['retry']['n']), ([0], 1))
        self.assertEqual([x['map'] for x in PL.look(self.root)['waiting']], ['other'])
        self.crash()                                        # and nobody looked while it crashed: it still counts
        os.remove(slow)
        self.step(launcher=self.how)
        self.assertEqual(self.e()['retry']['n'], 2)
        self.finished()
        other.kill()


class Limits(Retries):
    """A usage limit of the account: every run waits for its end, and goes on by itself. Times are shortened."""
    def setUp(self):
        super().setUp()
        put(self.root, maxAgents=2)
        for k, v in (('MARGIN', 0.3), ('SOON', 0.5), ('STEPS', (1.5, 3)), ('PROBE', 4)):
            p = mock.patch.object(L, k, v)
            p.start()
            self.addCleanup(p.stop)

    def limit(self, s, told=True):
        t = time.time() + s
        with open(self.flag('limit'), 'w') as fh:
            json.dump({'lifts': t, 'told': told}, fh)
        return t

    def met(self):
        with contextlib.suppress(OSError), open(os.path.join(self.home.name, 'projects', 'x', 'met')) as fh:
            return len(fh.readlines())
        return 0

    def others(self, n):
        out = []
        for _ in range(n):
            o = TR.Base('setUp')
            o.setUp()
            self.addCleanup(o.doCleanups)
            self.addCleanup(o.tearDown)
            put(o.root, maxAgents=2, agentPlaces=PL.folder(self.root))
            out.append(o)
        return out

    def start(self, o, **kw):
        t = threading.Thread(target=lambda: U.run(o.b, o.root, launcher=U.ClaudeP(), pin=False, **kw), daemon=True)
        t.start()
        return t

    def begun(self, o):
        with open(os.path.join(o.b.root, 'sessions', 'surveyor-r0.pid')) as fh:
            return os.fstat(fh.fileno()).st_mtime

    def test_a_run_goes_on_after_the_reset(self):
        put(self.root, progressEvery=60)                    # its last picture comes after the limit
        lifts = self.limit(12)
        self.step(launcher=self.how)
        self.finished()
        t = threading.Thread(target=lambda: self.step(launcher=self.how))
        t.start()
        until(lambda: self.at()[1])
        until(lambda: (ui.waiting_for(self.b) or {}).get('usage'))
        self.assertEqual(self.at()[0], [])                  # it holds no place
        p = subprocess.Popen([sys.executable, '-c', HOLD, self.root, 'you'], cwd=TR.REPO, stdin=subprocess.PIPE,
                             stdout=subprocess.PIPE, text=True, env={**os.environ, 'CLAUDE_CODE_OAUTH_TOKEN': 'x'})
        self.assertEqual(p.communicate('')[0], 'has\n')     # another account is not held up
        shown = '\n'.join(C.show(self.root))
        self.assertRegex(shown, r'(?m)^usage limit \(5-hour\), goes on at \d\d:\d\d$')
        self.assertRegex(shown, r'the surveyor, r0.*usage limit \(5-hour\), goes on at')
        until(lambda: any(x.get('commit') for x in P.read(self.b.root)))     # the cut off session's last picture, late
        self.assertRegex([x['text'] for x in P.notes(self.b.root)][-1], r'^Waiting: usage limit')
        t.join(30)
        self.finished()
        self.assertGreaterEqual(self.begun(self), lifts)
        e = self.e()
        self.assertEqual((self.met(), e.get('retry'), e['limit']), (1, None, None))
        self.assertEqual([x['args'][1] for x in self.calls()], ['--session-id', '--resume'])
        self.assertIn('You were cut off before you had finished', self.message('surveyor', 1))
        self.step(launcher=self.how)
        self.finished()
        e = SN.runs(self.b, 'surveyor')[0]
        self.assertLess(e['wall_s'], AT_ONCE)
        self.assertGreater(next(x['s'] for x in SN.load(self.b)['steps'] if x['step'] == 'limit wait'), 2)
        with open(os.path.join(self.b.root, 'log.txt')) as fh:
            self.assertRegex(fh.read(), r'(?s)agent-limit .*until=.*agent-queue .*until=.*agent-wait .*what=limit')

    def test_all_runs_wait_for_the_same_reset(self):
        """One meets the limit; two more never start into it. After it the one that was cut off goes first."""
        put(self.root, maxAgents=1)
        a, b = self.others(2)
        for o in (a, b):
            put(o.root, maxAgents=1)
        lifts = self.limit(25 if osys.WINDOWS else 6)      # until all three wait
        self.step(launcher=self.how)
        self.finished()
        PL.limit_hit(self.root, L.account(), {'kind': '5-hour', 'model': None, 'reset': lifts})      # as its step will
        ts = [self.start(a)]
        until(lambda: len(self.at()[1]) == 1)
        ts.append(self.start(b))
        until(lambda: len(self.at()[1]) == 2)
        ts.append(threading.Thread(target=lambda: self.step(launcher=self.how)))       # it comes last, and was first
        ts[-1].start()
        until(lambda: len(self.at()[1]) == 3)
        self.assertEqual(self.at()[1][0], os.path.abspath(self.b.root))
        for t in ts:
            t.join(60)
        for o in (self, a, b):
            until(lambda o=o: SN.is_done(o.b, 'surveyor'))
        self.assertEqual(self.met(), 1)
        at = [self.begun(o) for o in (self, a, b)]
        self.assertGreaterEqual(at[0], lifts)
        self.assertEqual(at, sorted(at))

    def test_no_time_given(self):
        """It tries at growing intervals, one run at a time; the others start once it works."""
        a, = self.others(1)
        slow = self.flag('slow')
        self.limit(600, told=False)
        got, t = self.go_wait()
        until(lambda: PL.limited(self.root))
        self.assertRegex(L.text(PL.limited(self.root)), r'no reset time given\), tries again at')
        self.start(a)
        until(lambda: len(self.at()[1]) == 2)
        until(lambda: len(self.at()[0]) == 1)
        until(lambda: self.met() == 2)                      # after 1.5 s: still there, then 3 s
        os.remove(self.flag('limit'))
        until(lambda: self.at()[0] == [os.path.abspath(self.b.root)] and len(self.calls()) == 3)
        self.assertEqual(len(self.at()[1]), 1)              # the other waits for the outcome
        until(lambda: len(self.at()[0]) == 2)
        self.assertEqual((self.met(), self.e().get('retry')), (2, None))
        self.assertIsNone(PL.limited(self.root))
        os.remove(slow)
        U.stop(self.b)
        U.stop(a.b)
        t.join(20)
        until(lambda: self.at() == ([], []))
        time.sleep(1.5)                                     # the timers' last pictures

    def test_a_stop_while_it_waits(self):
        self.limit(60)
        got, t = self.go_wait()
        until(lambda: self.at()[1])
        U.stop(self.b)
        t.join(20)
        self.assertEqual((got, self.at(), self.met()), ([1], ([], []), 1))

    def test_a_person_goes_on_sooner(self):
        self.limit(60)
        got, t = self.go_wait()
        until(lambda: any(x.get('usage') for x in PL.look(self.root)[PL.WAITING]))
        os.remove(self.flag('limit'))                       # another account, say
        code, said = U.run(self.b, self.root, launcher=U.ClaudeP(), pin=False, person=True)
        self.assertEqual((code, said), (0, ['the run waited for a usage limit; it tries now']))
        until(lambda: len(self.calls()) == 2)
        until(lambda: PL.limited(self.root) is None)        # it completed: over for all
        U.stop(self.b)
        t.join(20)

    def test_mg_restarted_while_it_waits(self):
        self.limit(60)
        self.step(launcher=self.how)
        self.finished()
        p = self.mg()
        until(lambda: self.at()[1])
        p.kill()
        p.communicate()
        self.assertEqual(self.at()[1], [])
        p = self.mg()                                       # a step of `mapgen wait`: it waits for the same reset
        until(lambda: self.at()[1])
        time.sleep(1.2)
        self.assertEqual((p.poll(), self.met(), len(self.e()['failed_launches'])), (None, 1, 1))
        p.kill()
        p.communicate()
        os.remove(self.flag('limit'))
        self.assertEqual(self.step(launcher=self.how, person=True), 0)       # an editor's `run`: at once
        self.finished()
        self.assertEqual(len(self.calls()), 2)

    def test_the_progress_notes_pause(self):
        with mock.patch.object(P, 'command', return_value=[sys.executable, '-c', 'import sys; sys.stdin.read(); print(sys.argv[1]); '
                               'sys.exit(1)', json.dumps({'is_error': True, 'api_error': 'usage_limit_reached', 'result': "You\u2019ve hit it"})]):
            _, call = P.ask('surveyor', 'x', 'claude-haiku-5-5', self.root)
        self.assertEqual(call['hit'], {'kind': 'usage', 'model': None, 'reset': None})
        PL.limit_hit(self.root, L.account(), {'kind': 'Opus', 'model': 'Opus', 'reset': time.time() + 60})
        self.assertIsNone(PL.limited(self.root, model='claude-haiku-5-5'))
        self.assertTrue(PL.limited(self.root, model='opus'))
        PL.limit_hit(self.root, L.account(), {'kind': 'weekly', 'model': None, 'reset': time.time() + 60})
        self.assertTrue(PL.limited(self.root, model='claude-haiku-5-5'))


class Told(unittest.TestCase):
    """What claude 2.1.354 says of a usage limit, word for word."""
    ZONE = ' (America/Chicago)'

    def at(self, text, now):
        import datetime
        import zoneinfo
        z = zoneinfo.ZoneInfo('America/Chicago')
        t = L.reset_in(text, datetime.datetime(*now, tzinfo=z).timestamp())
        return t and datetime.datetime.fromtimestamp(t, z).strftime('%Y-%m-%d %H:%M')

    def test_the_reset_in_the_text(self):
        for text, now, want in (
                ('hit your 5-hour limit \u00b7 resets 1:21am' + self.ZONE, (2026, 12, 21, 23, 21), '2026-12-22 01:22'),
                ('hit your 5-hour limit \u00b7 resets 2am' + self.ZONE, (2026, 12, 22, 1, 0), '2026-12-22 02:01'),
                ('hit your 5-hour limit \u00b7 resets 2am' + self.ZONE, (2026, 12, 22, 2, 0, 40), '2026-12-22 02:01'),
                ('hit your weekly limit \u00b7 resets Dec 24, 6:55am' + self.ZONE, (2026, 12, 21, 23, 0), '2026-12-24 06:56'),
                ('hit your weekly limit \u00b7 resets Jan 2, 12pm' + self.ZONE, (2026, 12, 30, 9, 0), '2027-01-02 12:01'),
                ('hit your 5-hour limit', (2026, 12, 21, 23, 0), None), ('resets 99am (Nowhere)', (2026, 12, 21, 23, 0), None)):
            with self.subTest(text=text):
                self.assertEqual(self.at(text, now), want)

    def test_the_kinds(self):
        got = {'api_error': 'usage_limit_reached', 'api_error_status': 429}
        for said, kind, model in (("You've hit your 5-hour limit", '5-hour', None), ("You've hit your weekly limit", 'weekly', None),
                                  ("You've hit your Opus limit", 'Opus', 'Opus'),
                                  ("You're out of usage credits", 'usage credits', None)):
            self.assertEqual(L.found(got, said), {'kind': kind, 'model': model, 'reset': None})
        for said in ('API Error: 529 Overloaded.', 'Credit balance is too low', 'Not logged in',
                     'API Error: Server is temporarily limiting requests (not your usage limit)'):
            self.assertIsNone(L.found({}, said))

    def test_the_wait(self):
        now = 1_000_000_000
        hit = lambda reset=None: {'kind': 'weekly', 'model': None, 'reset': reset}
        es, x = L.add([], 'me', hit(now + 7200), now)
        self.assertEqual(x['until'], now + 7200 + L.MARGIN)
        self.assertEqual(L.add([], 'me', hit(now - 5), now)[1]['until'], now + L.SOON)     # never at once
        self.assertRegex(L.when(now + 200_000, now), r'^\w{3} \d\d \w{3} at \d\d:\d\d, in 2 d 7 h$')
        es, t = [], now
        for wait in (*L.STEPS, L.STEPS[-1]):
            es, x = L.add(es, 'me', hit(), t)
            self.assertEqual(x['until'] - t, wait)
            self.assertIs(L.add(es, 'me', hit(), t + 1)[1], x)       # another session at the same time: no longer wait
            t = x['until'] + 5
        self.assertIsNone(L.active(es, 'me', None, t))
        es = L.probed(es, 'me', None, t)
        self.assertTrue(L.active(es, 'me', None, t + 1))
        self.assertIsNone(L.active(es, 'me', None, t + L.PROBE + 1))
        self.assertIsNone(L.active(es, 'you', None, t + 1))
        self.assertEqual(L.without(es, 'me', 'opus', t + 1), [])


for _name in [n for n in vars(Retries) if n.startswith('test_')]:
    setattr(Limits, _name, None)
for _name in [n for n in vars(Runs) if n.startswith('test_')]:
    setattr(Retries, _name, None)
for _name in [n for n in dir(TR.Claude) if n.startswith('test_')]:       # test_run has run those
    setattr(Runs, _name, None)

if __name__ == '__main__':
    unittest.main()
