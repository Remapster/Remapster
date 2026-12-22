"""What differs between systems (osys.py): the locks, a session's process and its ticket, and what is missing on Windows."""
import contextlib
import json
import os
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

from tools.mapgen import osys
from tools.mapgen.tests.test_places import until
from tools.mapgen.tests.test_run import REPO

# a stand-in session: it says its number and that of a child, then does as its first argument says
SESSION = """import json, os, signal, subprocess, sys, time
how, out = sys.argv[1:3]
kid = subprocess.Popen(['sleep', '60'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) if how in ('long', 'deaf') else None
if how == 'deaf':
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
with open(out + '.new', 'w') as fh:
    json.dump([os.getpid(), kid and kid.pid], fh)
os.rename(out + '.new', out)
print('{"result": "ok"}', flush=True)
if how in ('long', 'deaf'):
    time.sleep(60)
if how == 'slow':
    time.sleep(1)
sys.exit(3 if how == 'crash' else 0)
"""
# a process that starts a session with a ticket, and is killed or ends right after
STARTER = """import json, os, sys, time
from tools.mapgen import osys
d, how, stay = sys.argv[1:]
fh = open(d + '/ticket', 'w+')
osys.grab(fh)
pid = osys.launch_session([sys.executable, d + '/session.py', how, d + '/up'], d, d + '/s', d + '/s.done', fh, d + '/lock')
with open(d + '/pid', 'w') as out:
    json.dump([pid, osys.started(pid)], out)
os.rename(d + '/pid', d + '/started')
time.sleep(float(stay))
"""


class Folder(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory(prefix='osys \' "')       # a folder's name needs quoting
        self.addCleanup(t.cleanup)
        self.dir = t.name

    def path(self, name):
        return os.path.join(self.dir, name)

    def read(self, name):
        with contextlib.suppress(FileNotFoundError):
            with open(self.path(name), encoding='utf-8') as fh:
                return fh.read()


class Windows(unittest.TestCase):
    def test_what_is_missing_there_says_so(self):
        """No function without a Windows half does nothing in silence."""
        fh = mock.Mock()
        calls = {'grab': (fh,), 'let_go': (fh,), 'holder': ('x',), 'started': (1,), 'command_line': (1,), 'spawn': ([], '.', 'x'),
                 'spawn_group': ([],), 'kill_group': (fh,), 'lower_priority': (), 'launch_session': ([], '.', 'x', 'y'),
                 'kill_tree': (1, None)}
        with mock.patch.object(osys, 'WINDOWS', True), mock.patch('subprocess.Popen') as popen:
            for name, args in calls.items():
                with self.assertRaisesRegex(SystemExit, rf'on Windows yet: osys\.{name} is missing there'):
                    getattr(osys, name)(*args)
            with tempfile.TemporaryDirectory() as d, self.assertRaisesRegex(SystemExit, 'osys.grab is missing'), \
                    osys.lock(os.path.join(d, 'lock')):
                self.fail('it went on without the lock')
            self.assertFalse(osys.detaches())
            with mock.patch.dict(os.environ, {'LOCALAPPDATA': 'C:\\Users\\x\\AppData\\Local'}):
                self.assertTrue(osys.machine_dir().startswith('C:\\Users\\x\\AppData\\Local'))
        popen.assert_not_called()


@unittest.skipIf(osys.WINDOWS, 'the Windows half is not written')
class Locks(Folder):
    @unittest.skipUnless(shutil.which('flock'), 'needs flock')
    def test_it_is_the_lock_flock_takes(self):
        p = self.path('lock')
        by_hand = lambda: subprocess.run(['flock', '-n', p, 'true']).returncode
        with osys.lock(p):
            self.assertEqual(by_hand(), 1)
            with self.assertRaises(osys.Held), osys.lock(p, wait=False):
                self.fail('taken twice')
        self.assertEqual(by_hand(), 0)

    @unittest.skipUnless(os.path.exists('/proc/locks'), 'the system tells no lock holder')
    def test_who_has_it(self):
        p = self.path('lock')
        self.assertIsNone(osys.holder(p))
        with osys.lock(p):
            self.assertEqual(osys.holder(p), os.getpid())
        self.assertIsNone(osys.holder(p))
        self.assertIn('unittest', osys.command_line(os.getpid()))

    def test_no_addition_is_lost(self):
        with open(self.path('n'), 'w') as fh:
            fh.write('0')
        code = ('import sys\nfrom tools.mapgen import osys\nfor _ in range(200):\n with osys.lock(sys.argv[1] + "/l"):\n'
                '  n = int(open(sys.argv[1] + "/n").read())\n  open(sys.argv[1] + "/n", "w").write(str(n + 1))\n')
        ps = [subprocess.Popen([sys.executable, '-c', code, self.dir], cwd=REPO) for _ in range(4)]
        self.assertEqual([p.wait(60) for p in ps], [0] * 4)
        self.assertEqual(self.read('n'), '800')


@unittest.skipIf(osys.WINDOWS, 'the Windows half is not written')
class Sessions(Folder):
    def setUp(self):
        super().setUp()
        with open(self.path('session.py'), 'w') as fh:
            fh.write(SESSION)

    def start(self, how, stay=0, kill=False):
        """A session started by a process of its own, which is killed (or ends) while the session is at work: (its number, its
        start, the numbers of the stand-in and its child)."""
        p = subprocess.Popen([sys.executable, '-c', STARTER, self.dir, how, str(stay)], cwd=REPO)
        pid, start = json.loads(until(lambda: self.read('started')))
        self.addCleanup(self.sweep, pid)
        if kill:
            p.kill()
        p.wait()
        return pid, start, json.loads(until(lambda: self.read('up')))

    def sweep(self, pid):
        with contextlib.suppress(OSError):
            os.killpg(pid, signal.SIGKILL)

    def free(self):
        """Whether nobody has the ticket's lock."""
        with open(self.path('ticket')) as fh:
            return osys.grab(fh, wait=False)

    def test_the_line_for_sh_is_the_one_it_always_was(self):
        """Its order was hard won, and other checkouts rely on what it leaves."""
        with open(self.path('t'), 'w') as fh, mock.patch('subprocess.Popen', return_value=mock.Mock(pid=7)) as popen:
            self.assertEqual(osys.launch_session(['claude', '-p', 'a b\n\'c\''], '/box', '/r/s-r0', '/r/s.done', fh, '/lock', {'A': '1'}), 7)
            self.assertEqual(osys.launch_session(['claude'], '/box', '/r/s-r0', '/r/s.done'), 7)
        (one, kw), (two, kw2) = popen.call_args_list
        t = shlex.quote(self.path('t'))
        self.assertEqual(one[0], ['sh', '-c', 'echo $$ $(cut -d" " -f22 /proc/$$/stat 2>/dev/null) > /r/s-r0.pid; '
                                  'claude -p \'a b\n\'"\'"\'c\'"\'"\'\' < /dev/null > /r/s-r0.json 2> /r/s-r0.err; '
                                  f'c=$?; [ $c = 0 ] && rm -f {t}; echo $c > /r/s.done.tmp; exec < /dev/null; mv /r/s.done.tmp /r/s.done'])
        self.assertEqual(two[0][2], 'echo $$ $(cut -d" " -f22 /proc/$$/stat 2>/dev/null) > /r/s-r0.pid; claude < /dev/null > '
                         '/r/s-r0.json 2> /r/s-r0.err; c=$?; echo $c > /r/s.done.tmp; exec < /dev/null; mv /r/s.done.tmp /r/s.done')
        self.assertEqual((kw['stdin'], kw['cwd'], kw['start_new_session'], kw['env']), (fh, '/box', True, {'A': '1'}))
        self.assertEqual((kw2['stdin'], kw2['env']), (subprocess.DEVNULL, None))

    def test_it_goes_on_when_mg_is_killed_and_ends_well(self):
        pid, start, _ = self.start('slow', stay=60, kill=True)
        self.assertTrue(osys.alive(pid, start))
        self.assertFalse(self.free())                                         # the session has it, mg is dead
        self.assertIsNone(self.read('s.done'))
        until(lambda: self.read('s.done'))
        self.assertEqual((self.read('s.done'), self.read('s.json')), ('0\n', '{"result": "ok"}\n'))
        self.assertEqual(self.read('s.pid'), f'{pid} {start}\n')
        self.assertFalse(os.path.exists(self.path('ticket')))                 # given back before .done was there
        until(lambda: osys.started(pid) is None)

    def test_one_that_crashes_leaves_its_ticket_free(self):
        self.start('crash')
        until(lambda: self.read('s.done'))
        self.assertEqual(self.read('s.done'), '3\n')
        self.assertTrue(self.free())                                          # its retry finds it there

    def test_it_is_ended_with_all_it_started(self):
        """Also one that does not listen; nothing of it says that it is done."""
        for how in ('long', 'deaf'):
            with self.subTest(how):
                for n in ('started', 'up', 's.pid'):
                    with contextlib.suppress(FileNotFoundError):
                        os.remove(self.path(n))
                pid, start, kids = self.start(how)
                self.assertFalse(self.free())
                osys.kill_tree(pid, start)
                until(lambda: [osys.started(x) for x in (pid, *kids)] == [None] * 3)
                self.assertIsNone(self.read('s.done'))
                self.assertTrue(self.free())

    def test_a_number_used_again_is_not_the_session(self):
        self.assertFalse(osys.alive(os.getpid(), '1'))
        self.assertTrue(osys.alive(os.getpid(), osys.started(os.getpid())))

    def test_a_child_is_ended_with_what_it_started(self):
        p = osys.spawn_group([sys.executable, self.path('session.py'), 'long', self.path('up')], stdout=subprocess.DEVNULL)
        kids = json.loads(until(lambda: self.read('up')))
        osys.kill_group(p)
        self.assertEqual(p.wait(10), -signal.SIGKILL)
        until(lambda: osys.started(kids[1]) is None)
        osys.kill_group(p)                                                    # again: nothing to do

    def test_what_is_detached_writes_to_its_log(self):
        with open(self.path('log'), 'w') as fh:
            fh.write('before\n')
        p = osys.spawn(['-c', 'import os; print(os.getsid(0) == os.getpid(), os.getcwd())'], self.dir, self.path('log'))
        self.assertEqual(p.wait(20), 0)
        self.assertEqual(self.read('log'), f'before\nTrue {os.path.realpath(self.dir)}\n')


if __name__ == '__main__':
    unittest.main()
