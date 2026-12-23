"""What differs between systems (osys.py, oswin.py): the locks, a session's process and its ticket, and files others have open."""
import contextlib
import ctypes
import importlib.util
import json
import os
import shlex
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

from tools.mapgen import osys
from tools.mapgen.tests.test_places import until
from tools.mapgen.tests.test_run import REPO

# a stand-in session: it says its number and that of a child, then does as its first argument says
SESSION = """import json, os, signal, subprocess, sys, time
how, out = sys.argv[1:3]
kid = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) if how in ('long', 'deaf') else None
if how == 'deaf':
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
with open(out + '.new', 'w') as fh:
    json.dump([os.getpid(), kid and kid.pid], fh)
os.replace(out + '.new', out)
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
fh = osys.creating(d + '/ticket')
osys.grab(fh)
pid = osys.launch_session([sys.executable, d + '/session.py', how, d + '/up'], d, d + '/s', d + '/s.done', fh, d + '/lock')
with open(d + '/pid', 'w') as out:
    json.dump([pid, osys.started(pid)], out)
os.replace(d + '/pid', d + '/started')
time.sleep(float(stay))
"""


class Folder(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory(prefix='osys \' ' if osys.WINDOWS else 'osys \' "')       # a folder's name needs quoting
        self.addCleanup(t.cleanup)
        self.dir = t.name

    def path(self, name):
        return os.path.join(self.dir, name)

    def read(self, name):
        with contextlib.suppress(FileNotFoundError):
            with osys.reading(self.path(name)) as fh:
                return fh.read()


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

    @unittest.skipUnless(osys.WINDOWS or os.path.exists('/proc/locks'), 'the system tells no lock holder')
    def test_who_has_it(self):
        p = self.path('lock')
        self.assertIsNone(osys.holder(p))
        with osys.lock(p):
            if osys.WINDOWS:                                                  # it knows only what the holder wrote there
                self.assertEqual(osys.holder(p), 0)
                with open(p, 'w') as fh:
                    fh.write(f'{os.getpid()} mapgen')
            self.assertEqual(osys.holder(p), os.getpid())
        self.assertIsNone(osys.holder(p))
        self.assertIn('unittest', osys.command_line(os.getpid()))

    def test_the_text_and_the_place_in_the_file_stay(self):
        p = self.path('lock')
        with open(p, 'w+') as fh:
            fh.write('who')
            fh.flush()
            self.assertTrue(osys.grab(fh, wait=False))
            fh.write(' it is')
            fh.flush()
            with open(p, 'r+') as other:
                self.assertEqual(other.read(), 'who it is')                   # one that is held can be read
                self.assertFalse(osys.grab(other, wait=False))
                osys.let_go(fh)
                self.assertTrue(osys.grab(other, wait=False))
        self.assertEqual(os.path.getsize(p), 9)

    def test_no_addition_is_lost(self):
        with open(self.path('n'), 'w') as fh:
            fh.write('0')
        code = ('import sys\nfrom tools.mapgen import osys\nfor _ in range(200):\n with osys.lock(sys.argv[1] + "/l"):\n'
                '  n = int(open(sys.argv[1] + "/n").read())\n  open(sys.argv[1] + "/n", "w").write(str(n + 1))\n')
        ps = [subprocess.Popen([sys.executable, '-c', code, self.dir], cwd=REPO) for _ in range(4)]
        self.assertEqual([p.wait(60) for p in ps], [0] * 4)
        self.assertEqual(self.read('n'), '800')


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
            if osys.WINDOWS:
                osys.kill_tree(pid, osys.started(pid))
            else:
                os.killpg(pid, signal.SIGKILL)

    def free(self):
        """Whether nobody has the ticket's lock."""
        with open(self.path('ticket')) as fh:
            return osys.grab(fh, wait=False)

    @unittest.skipIf(osys.WINDOWS, 'the Windows half has no shell')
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
        self.assertEqual(p.wait(10), 1 if osys.WINDOWS else -signal.SIGKILL)
        until(lambda: osys.started(kids[1]) is None)
        osys.kill_group(p)                                                    # again: nothing to do

    def test_what_is_detached_writes_to_its_log(self):
        with open(self.path('log'), 'w') as fh:
            fh.write('before\n')
        code = 'import os, numpy; print(os.getsid(0) == os.getpid() if hasattr(os, "getsid") else True, os.getcwd())'
        p = osys.spawn(['-c', code], self.dir, self.path('log'))
        start, t0 = osys.started(p.pid), time.monotonic()
        said = f'before\nTrue {os.path.realpath(self.dir)}\n'
        with contextlib.suppress(AssertionError):             # so that a failure shows what the log says
            until(lambda: self.read('log') == said or None, 60)
        now = osys.started(p.pid)
        self.assertEqual(self.read('log'), said, f'after {time.monotonic() - t0:.0f} s the process {p.pid} ' + (
            'had ended before mg looked' if start is None else 'still lives' if now == start else 'has ended'))
        until(lambda: osys.started(p.pid) is None)


class Files(Folder):
    def put(self, name, text):
        with open(self.path(name), 'w') as fh:
            fh.write(text)

    def test_one_that_is_read_only_is_replaced_and_its_other_name_stays(self):
        self.put('new', 'new')
        self.put('old', 'old')
        os.link(self.path('old'), self.path('other'))
        os.chmod(self.path('old'), 0o444)
        osys.replace(self.path('new'), self.path('old'))
        self.assertEqual((self.read('old'), self.read('other')), ('new', 'old'))
        self.assertFalse(os.access(self.path('other'), os.W_OK) and os.name == 'nt')
        osys.remove(self.path('other'))
        self.assertEqual(os.listdir(self.dir), ['old'])
        odd = self.path('Zo\U0001f600 ü日\U0001f600.json')
        for text in ('1', '2'):
            self.put('new', text)
            osys.replace(self.path('new'), odd)
        self.assertEqual((self.read(odd), sorted(os.listdir(self.dir))), ('2', sorted(['old', os.path.basename(odd)])))
        with self.assertRaises(FileNotFoundError):
            osys.remove(self.path('other'))

    def test_a_folder_with_read_only_files_goes(self):
        os.makedirs(self.path('a/b'))
        self.put('a/b/x', '')
        os.chmod(self.path('a/b/x'), 0o444)
        os.mkdir(self.path('a/c'), 0o700)
        os.chmod(self.path('a/c'), 0o555)                     # Windows deletes no read-only folder by itself
        osys.rmtree(self.path('a'))
        self.assertFalse(os.path.exists(self.path('a')))
        with self.assertRaises(FileNotFoundError):
            osys.rmtree(self.path('a'))
        osys.rmtree(self.path('a'), ignore_errors=True)

    def test_a_file_that_is_in_use_for_a_moment(self):
        """A slot's ticket that is being deleted while another mg looks at it."""
        with self.assertRaises(FileNotFoundError):
            osys.updating(self.path('x'))
        self.put('x', 'text')
        if osys.WINDOWS:
            from tools.mapgen import oswin
            h = oswin.k.CreateFileW(self.path('x'), 0x80000000, 0, None, 3, 0x80, None)        # nobody else may open it
            threading.Timer(.3, oswin.k.CloseHandle, [h]).start()
        with osys.updating(self.path('x')) as fh:
            self.assertEqual(fh.read(), 'text')

    def test_who_reads_and_who_replaces_are_not_in_each_others_way(self):
        self.put('x', 'a' * 5000)
        code = ('import sys, time\nfrom tools.mapgen import osys\nt = time.time()\nn = 0\nwhile time.time() - t < 4:\n'
                ' with osys.reading(sys.argv[1]) as fh:\n  s = fh.read()\n assert len(s) == 5000 and len(set(s)) == 1, s\n n += 1\nprint(n)\n')
        ps = [subprocess.Popen([sys.executable, '-c', code, self.path('x')], cwd=REPO, stdout=subprocess.PIPE, text=True) for _ in range(3)]
        n = 0
        while any(p.poll() is None for p in ps):
            self.put('x.new', 'abcdefgh'[n % 8] * 5000)
            osys.replace(self.path('x.new'), self.path('x'))
            n += 1
        for p in ps:
            self.assertGreater(int(p.communicate()[0]), 50)
            self.assertEqual(p.returncode, 0)
        self.assertGreater(n, 50)


class StandIn(Folder):
    """What oswin.py decides, on every system: its code with a stand-in for Windows (`k`, `nt`), on plain files. What Windows
    itself does is in `Windows`."""
    def setUp(self):
        super().setUp()
        dlls = {'kernel32': mock.MagicMock(), 'ntdll': mock.MagicMock()}
        dlls['ntdll'].NtResumeProcess.return_value = 0
        self.w = importlib.util.module_from_spec(importlib.util.spec_from_file_location(
            'tools.mapgen.oswin_with_a_stand_in', os.path.join(REPO, 'tools', 'mapgen', 'oswin.py')))
        with mock.patch.dict(sys.modules, msvcrt=mock.MagicMock()), \
                mock.patch.object(ctypes, 'WinDLL', lambda name, **kw: dlls[name], create=True):
            self.w.__spec__.loader.exec_module(self.w)
        self.nt = dlls['ntdll']
        self.put(**{n: getattr(osys, n) for n in ('reading', 'updating', 'remove', 'replace')},         # this system's own
                 grab=lambda fh, wait=True: True, let_go=lambda fh: None, started=lambda pid: '77', _job=lambda name=None: 1, _end_job=lambda job: None)

    def put(self, **stubs):
        for name, stub in stubs.items():
            p = mock.patch.object(self.w, name, stub)
            p.start()
            self.addCleanup(p.stop)

    def session(self, code, **stubs):
        """The runner with a ticket, its command ending with `code`."""
        self.put(_in_job=lambda *a, **kw: mock.Mock(wait=lambda: code), **stubs)
        with open(self.path('ticket'), 'w') as fh:
            fh.write('{"session": true}')
        with open(self.path('s.start'), 'w') as fh:
            fh.write(json.dumps({'word': 'w', 'cmd': ['claude'], 'cwd': self.dir, 'done': self.path('s.done'),
                                 'ticket': self.path('ticket'), 'guard': self.path('lock')}) + '\n')
        self.w._session(self.path('s'), 'w')
        return self.read('s.done'), self.read('ticket')

    def test_a_session_says_it_is_done_whatever_becomes_of_its_ticket(self):
        def refused(path):
            if path == self.path('ticket'):
                raise PermissionError(13, 'in use')
            osys.remove(path)
        self.assertEqual(self.session(0), ('0\n', None))
        self.assertEqual(self.session(3), ('3\n', '{"session": true}'))          # kept for its retry
        self.assertEqual(self.session(0, remove=refused), ('0\n', ''))           # says nothing: the next look clears it

    def test_a_process_that_is_not_let_go_is_ended(self):
        """Started suspended, it would stand still for ever, with its slot."""
        for start in (lambda: self.w._in_job(['x'], 1), lambda: self.w._start({'cmd': ['x'], 'cwd': self.dir, 'log': None})):
            for code in (0, -1073741790):                                     # 0xc0000022, access denied
                self.nt.NtResumeProcess.return_value = code
                with self.subTest(code=code), mock.patch('subprocess.Popen') as popen:
                    if code:
                        with self.assertRaisesRegex(OSError, '0xc0000022'):
                            start()
                    else:
                        start()
                    self.assertEqual(popen.return_value.kill.called, bool(code))

    def test_a_runner_that_ended_at_once_is_not_waited_for(self):
        with open(self.path('ticket'), 'w') as ticket:
            self.put(detached=lambda *a, **kw: 5, started=lambda pid: None)
            t0 = time.monotonic()
            with self.assertRaisesRegex(OSError, 'did not start'):
                self.w.launch_session(['claude'], self.dir, self.path('s'), self.path('s.done'), ticket, self.path('lock'))
            self.assertLess(time.monotonic() - t0, 5)

        def quick(cmd, *a, **kw):                                             # it was through before mg looked
            with open(self.path('s.pid'), 'w') as fh:
                fh.write('5 77\n')
            return 5
        self.put(detached=quick)
        self.assertEqual(self.w.launch_session(['claude'], self.dir, self.path('s'), self.path('s.done')), 5)

    def test_the_whole_name_is_given_to_windows(self):
        for name in ('run.json', 'é/日本.json', 'Zo\U0001f600/a\U0001f600b/run.json'):
            said = []
            self.put(_set=lambda path, kind, info: said.append((info.size, bytes(info.name))))
            self.w._rename_over('new', self.path(name))
            want = os.path.abspath(self.path(name)).encode('utf-16-le')
            self.assertEqual(said, [(len(want), want + b'\0\0')])

    def test_the_runner_gets_whole_paths(self):
        """It works in another folder, and `agentPlaces` may be a relative one."""
        there = os.getcwd()
        self.addCleanup(os.chdir, there)
        os.chdir(self.dir)

        def look(cmd, *a, **kw):
            with open('s.start') as fh:
                self.spec = json.loads(fh.readline())
            with open('s.pid', 'w') as fh:
                fh.write('5 77\n')
            return 5
        self.put(detached=look, _wait_for=lambda look, *a, **kw: look() or True)
        with open('ticket', 'w') as ticket:
            self.w.launch_session(['claude'], self.dir, 's', self.path('s.done'), ticket, 'lock')
        self.assertEqual((self.spec['ticket'], self.spec['guard']), (os.path.abspath('ticket'), os.path.abspath('lock')))

    def test_a_job_that_may_be_in_another(self):
        """Ours lets none go and ends nothing; whether one around it does, Windows does not say."""
        w, flags = self.w, [0]

        def popen(cmd, creationflags, **kw):
            if creationflags & w.BREAKAWAY and not leaves:
                raise PermissionError(5, 'Access is denied')
            return mock.Mock(pid=5, _handle=1)

        def limits(job, kind, x, *a):
            x._obj.basic.flags = flags[0]
            return True
        w.k.IsProcessInJob.side_effect = lambda h, job, x: setattr(x._obj, 'value', inside)
        w.k.QueryInformationJobObject.side_effect = limits
        spec = {'cmd': ['x'], 'cwd': self.dir, 'log': None}
        for leaves, inside, flags[0], says, says_then in (
                (True, False, 0, '5', '5'), (True, True, 0, 'job', 'job'),                     # out; out of one, but in another
                (False, True, w.KILL_ON_CLOSE, 'job', 'job'), (False, True, 0, 'unsure', '5')):
            with self.subTest(leaves=leaves, inside=inside, flags=flags[0]), mock.patch('subprocess.Popen', popen):
                self.assertEqual((w._start(spec), w._start({**spec, 'unsure': True})), (says, says_then))

    def test_where_the_job_does_not_say_wmi_comes_first(self):
        w, asked = self.w, []

        def middleman(cmd, input, **kw):
            asked.append(json.loads(input).get('unsure', False))
            return mock.Mock(stdout='6' if asked[-1] else first, stderr='')
        for first, by_wmi, want, asks in (('5', None, 5, [False]), ('job', '7', 7, [False]), ('unsure', '7', 7, [False]),
                                          ('unsure', 'WMI says 2', 6, [False, True]),          # as before: in our job
                                          ('unsure', w.NOTHING, None, [False]), ('job', 'WMI says 2', None, [False])):
            asked.clear()
            with self.subTest(first=first, by_wmi=by_wmi), mock.patch('subprocess.run', middleman):
                self.put(_by_wmi=lambda spec, env: by_wmi)
                with contextlib.nullcontext() if want else self.assertRaisesRegex(OSError, by_wmi):
                    self.assertEqual(w.detached(['x'], self.dir), want)
                self.assertEqual(asked, asks)


@unittest.skipUnless(osys.WINDOWS, 'of the Windows half')
class Windows(Folder):
    def test_it_waits_for_one_who_has_the_file_open(self):
        with open(self.path('x'), 'w') as fh:
            fh.write('old')
        with open(self.path('y'), 'w') as fh:
            fh.write('new')
        fh = open(self.path('x'))
        threading.Timer(.7, fh.close).start()
        t0 = time.time()
        osys.replace(self.path('y'), self.path('x'))
        self.assertGreater(time.time() - t0, .5)
        self.assertEqual(self.read('x'), 'new')
        with open(self.path('x')), mock.patch('tools.mapgen.oswin.PATIENCE', .3), self.assertRaises(PermissionError):
            osys.remove(self.path('x'))

    def launch(self, ticket=True, **kw):
        with open(self.path('session.py'), 'w') as fh:
            fh.write(SESSION)
        self.fh = fh = osys.creating(self.path('ticket')) if ticket else None
        if fh:
            self.addCleanup(fh.close)
            osys.grab(fh)
        return osys.launch_session([sys.executable, self.path('session.py'), kw.get('how', 'end'), self.path('up')], self.dir,
                                   self.path('s'), self.path('s.done'), fh, ticket and self.path('lock'))

    def test_a_ticket_that_mg_still_has_open_is_in_nobodys_way(self):
        """A session that ends before mg has let go of its copy: neither waits for the other."""
        self.launch()
        with osys.lock(self.path('lock')):                                    # as `owner`: mg writes who has it now
            self.fh.write('{}')
            self.fh.flush()
        until(lambda: self.read('s.done'))
        self.assertEqual((self.read('s.done'), os.path.exists(self.path('ticket'))), ('0\n', False))
        self.assertFalse(self.fh.closed)

    def test_a_ticket_that_something_else_has_open(self):
        self.launch(how='slow')
        with open(self.path('ticket')):                                       # not so that it can be deleted
            until(lambda: self.read('s.done'))
            self.assertEqual(self.read('s.done'), '0\n')
        self.assertEqual(self.read('ticket'), '')

    def test_a_launch_that_was_settled_never_begins(self):
        """mg was killed when the runner was under way; the next mg settles it, and starts another."""
        from tools.mapgen import oswin
        real = oswin.detached

        def late(cmd, *args, **kw):                                           # as mg would find it, just before the runner is up
            osys.settle(self.path('s'))
            return real(cmd, *args, **kw)
        with mock.patch.object(oswin, 'detached', late), self.assertRaisesRegex(OSError, 'did not start'):
            self.launch(ticket=False)
        self.assertFalse([n for n in ('up', 's.pid', 's.done') if os.path.exists(self.path(n))])
        self.launch(ticket=False)
        until(lambda: self.read('s.done'))
        self.assertTrue(self.read('s.pid') and self.read('up'))

    def test_mg_killed_at_each_step_of_a_launch(self):
        """The next mg finds the session at work, or starts it: it runs once, whichever of the two."""
        with open(self.path('session.py'), 'w') as fh:
            fh.write('import sys, time\nopen(sys.argv[1], "a").write("began\\n")\ntime.sleep(.5)\n')
        code = """import contextlib, os, sys
from tools.mapgen import osys, oswin
d, name, when, n = sys.argv[1:]
base, left = d + '/s', [int(n)]
if name:
    real = getattr(oswin, name)
    def stub(*args, **kw):
        left[0] -= 1
        if not left[0] and when == 'before':
            os.kill(os.getpid(), 9)
        try:
            return real(*args, **kw)
        finally:
            if not left[0]:
                os.kill(os.getpid(), 9)
    setattr(oswin, name, stub)
osys.settle(base)
if not os.path.exists(base + '.pid'):
    with contextlib.suppress(FileNotFoundError):
        osys.remove(d + '/ticket')                                            # the one of the dead mg
    fh = osys.creating(d + '/ticket')
    osys.grab(fh)
    osys.launch_session([sys.executable, d + '/session.py', d + '/log'], d, base, base + '.done', fh, d + '/lock')
"""
        run = lambda *a: subprocess.run([sys.executable, '-c', code, self.dir, *a], cwd=REPO, timeout=60, capture_output=True, text=True)
        for name, when, n in (('launch_session', 'before', 1), ('_settling', 'after', 1), ('detached', 'before', 1), ('detached', 'after', 1),
                              ('_says', 'after', 1), ('let_go', 'before', 2), ('let_go', 'after', 2), ('_number', 'after', 1),
                              ('launch_session', 'after', 1)):
            with self.subTest(f'{when} {name}'):
                for x in os.listdir(self.dir):
                    if x != 'session.py':
                        osys.remove(self.path(x))
                self.assertEqual(run(name, when, str(n)).returncode, 9)
                got = run('', '', '0')
                self.assertEqual(got.returncode, 0, got.stderr)
                until(lambda: self.read('s.done'))
                pid = int(self.read('s.pid').split()[0])
                until(lambda: osys.started(pid) is None)
                time.sleep(.3)                                                # one more would be up by now
                self.assertEqual((self.read('log'), self.read('s.done')), ('began\n', '0\n'))
                self.assertFalse(os.path.exists(self.path('ticket')))

    def test_a_command_that_is_not_there_is_said_as_the_shell_says_it(self):
        osys.launch_session(['no-such-program'], self.dir, self.path('s'), self.path('s.done'))
        until(lambda: self.read('s.done'))
        self.assertEqual(self.read('s.done'), '127\n')
        self.assertIn('no-such-program', self.read('s.err'))

    def test_all_of_it_ends_when_the_runner_is_killed(self):
        pid = self.launch(how='long')
        kids = json.loads(until(lambda: self.read('up')))
        subprocess.run(['taskkill', '/F', '/PID', str(pid)], check=True, capture_output=True)      # it alone, not its tree
        until(lambda: [osys.started(x) for x in kids] == [None] * 2)
        self.assertIsNone(self.read('s.done'))
        with open(self.path('ticket'), 'r+') as fh:
            self.assertTrue(osys.grab(fh, wait=False))

    def test_from_a_job_that_ends_all_in_it(self):
        """A job that lets no process go: Windows' own service starts the session, with our environment and our words."""
        from tools.mapgen import oswin
        with open(self.path('session.py'), 'w') as fh:
            fh.write('import os, sys, time\ntime.sleep(3)\nprint(sys.argv[1:], os.environ["MAPGEN_WORD"], flush=True)\n')
        code = ('import sys\nfrom tools.mapgen import osys\nd = sys.argv[1]\nosys.launch_session([sys.executable, d + "/session.py", '
                '"a \'b\' \\"c\\" ü", "$x %PATH%\\n"], d, d + "/s", d + "/s.done")\n')
        for inner in (False, True):                                           # True: in one that ends nothing, inside of that job
            with self.subTest(inner=inner):
                for x in ('s.done', 's.pid'):
                    with contextlib.suppress(FileNotFoundError):
                        os.remove(self.path(x))
                job, more = oswin._job(), oswin.k.CreateJobObjectW(None, None)
                env = {**os.environ, 'MAPGEN_WORD': 'wörd ;='}
                p = subprocess.Popen([sys.executable, '-c', code, self.dir], cwd=REPO, env=env, creationflags=oswin.SUSPENDED)
                self.assertTrue(oswin.k.AssignProcessToJobObject(int(job), int(p._handle)))
                if inner:
                    self.assertTrue(oswin.k.AssignProcessToJobObject(more, int(p._handle)))
                oswin._let_go_on(p)
                self.assertEqual(p.wait(120), 0)
                oswin._end_job(job)
                until(lambda: self.read('s.done'), 60)
                self.assertEqual((self.read('s.done'), self.read('s.json')),
                                 ('0\n', repr(['a \'b\' "c" ü', '$x %PATH%\n']) + ' wörd ;=\n'))
                oswin.k.CloseHandle(more)


if __name__ == '__main__':
    unittest.main()
