"""Archiving runs and pruning archives in the work root (archive.py)."""
import collections
import contextlib
import io
import json
import lzma
import os
import shutil
import subprocess
import tarfile
import tempfile
import threading
import time
import unittest
import unittest.mock

from tools.mapgen import advance as AD, archive as A, cli, run as U, session as SN
from tools.mapgen.bundle import Bundle
from tools.mapgen.sandbox import _unlock

Usage = collections.namedtuple('Usage', 'total used free')


class Base(unittest.TestCase):
    def setUp(self):
        self.repo = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.repo)
        self.addCleanup(_unlock, self.repo)                             # runs first: sandboxes are read-only
        self.work = os.path.join(self.repo, 'work')
        self.settings({})

    def settings(self, extra):
        with open(os.path.join(self.repo, 'local.settings.json'), 'w', encoding='utf-8') as fh:
            json.dump({'workDir': 'work', **extra}, fh)

    def put(self, path, text='x'):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(text)

    def run_folder(self, key='245'):
        b = Bundle(key, self.repo)
        self.put(os.path.join(b.root, 'log.txt'), 'stage 1\n')
        self.put(os.path.join(b.root, 'decor-in', 'out', 'decor.svg'), '<svg/>\n')
        self.put(os.path.join(b.root, 'decor-in', 'skill', 'SKILL.md'), 'skill\n')
        os.makedirs(os.path.join(b.root, 'decor-in', 'scratch'))
        os.chmod(os.path.join(b.root, 'decor-in', 'skill', 'SKILL.md'), 0o444)     # sandboxes are read-only
        os.chmod(os.path.join(b.root, 'decor-in', 'skill'), 0o555)
        return b


class ArchiveTests(Base):
    def test_scratch_files_seed_the_next_run(self):
        """Tooling plan C.5: from the newest archive, each role its own, without what a sandbox may not hold."""
        self.assertEqual(A.seed_scratch(Bundle('235', self.repo), 'decor-in', os.path.join(self.work, 'x')), 0)
        for day, text in (('2026-12-16', 'old'), ('2026-12-17', 'new')):
            b = self.run_folder()
            for rel in ('decor-in/scratch/a/build.py', 'decor-in/scratch/art.png', 'decor-in/scratch/edges.geojson',
                        'agent-in/scratch/mine.py', 'decor-in/views/v.txt'):
                self.put(os.path.join(b.root, *rel.split('/')), text)
            self.put(os.path.join(b.root, 'decor-in', 'scratch', 'big.bin'), 'x' * 99)
            A.archive(b, today=day)
        dst = os.path.join(b.root, 'decor-in', 'scratch')
        with unittest.mock.patch.object(A, 'SEED_MAX', 50):
            self.assertEqual(A.seed_scratch(b, 'decor-in', dst), 2)                # a/ and its file
        self.assertEqual(sorted(os.listdir(dst)), ['a'])
        with open(os.path.join(dst, 'a', 'build.py')) as fh:
            self.assertEqual(fh.read(), 'new')
        shutil.rmtree(os.path.join(self.work, 'archive'))                          # read once for every role
        self.assertEqual(A.seed_scratch(b, 'agent-in', os.path.join(b.root, 'agent-in', 'scratch')), 1)

    def test_a_damaged_archive_does_not_stop_the_next_run(self):
        b = self.run_folder()
        self.put(os.path.join(b.root, 'decor-in', 'scratch', 'a.py'), 'x')
        with open(os.path.join(b.root, 'decor-in', 'scratch', 'b.bin'), 'wb') as fh:
            fh.write(os.urandom(400_000))
        p = A.archive(b, today='2026-12-16')
        with open(p, 'rb') as fh:
            data = fh.read()
        dst = os.path.join(self.work, 'x')
        half = len(data) // 2
        for bad, left in ((data[:half] + b'\0' * 999 + data[half + 999:], ['a.py', 'b.bin']),   # only its checksum tells
                          (data[:half], ['a.py']), (b'no archive', None)):                      # no half file
            shutil.rmtree(dst, ignore_errors=True)
            with open(p, 'wb') as fh:
                fh.write(bad)
            shutil.rmtree(b.root, ignore_errors=True)
            with self.assertLogs('mapgen', 'WARNING') as got:
                A.seed_scratch(b, 'decor-in', dst)
            self.assertIn('not all scratch files', got.output[0])
            self.assertEqual(A.seed_unread(b), '2026-12-16-245-0.tar.xz')
            self.assertEqual(sorted(os.listdir(dst)) if os.path.exists(dst) else None, left)

    def test_the_filter_uses_are_kept_beside_the_archive(self):
        from tools.mapgen import filteruse
        b = self.run_folder()
        use = '{"at": "2026-12-16T10:00:00", "map": "245", "role": "decorator", "preset": "dark"}'
        self.put(os.path.join(b.root, filteruse.USES), use + '\n')
        A.archive(b, today='2026-12-16')
        self.assertFalse(os.path.exists(b.root))
        self.assertEqual([u['role'] for u in filteruse.uses(self.work, ['245/0'])], ['decorator'])

    def test_round_trip(self):
        b = self.run_folder()
        p = A.archive(b, today='2026-12-16')
        self.assertEqual(p, os.path.join(self.work, 'archive', '2026-12-16-245-0.tar.xz'))
        self.assertFalse(os.path.exists(b.root))
        out = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, out)
        with tarfile.open(p, 'r:xz') as tf:
            tf.extractall(out, filter='data')
        with open(os.path.join(out, '245', '0', 'decor-in', 'out', 'decor.svg'), encoding='utf-8') as fh:
            self.assertEqual(fh.read(), '<svg/>\n')
        self.assertTrue(os.path.isdir(os.path.join(out, '245', '0', 'decor-in', 'scratch')))
        with open(os.path.join(self.work, 'archive', 'archive.log'), encoding='utf-8') as fh:
            self.assertIn('2026-12-16-245-0.tar.xz', fh.read())

    def test_the_run_stays_unless_its_archive_holds_the_same(self):
        """Damaged on disk, also where only the checksum at its end tells, cut short, or another file's text."""
        b = self.run_folder()
        big = os.path.join(b.root, 'decor-in', 'scratch', 'b.bin')
        with open(big, 'wb') as fh:
            fh.write(os.urandom(400_000))
        os.link(big, os.path.join(b.root, 'same.bin'))                             # links are compared too
        os.symlink('log.txt', os.path.join(b.root, 'link'))
        same = A._same

        def damaged(edit):
            def check(path, src, top):
                with open(path, 'rb') as fh:
                    data = fh.read()
                with open(path, 'wb') as fh:
                    fh.write(edit(data))
                same(path, src, top)
            return check

        def changed(path, src, top):
            self.put(os.path.join(src, 'log.txt'), 'stage 2\n')
            same(path, src, top)

        def added(path, src, top):
            self.put(os.path.join(src, 'new.txt'))
            same(path, src, top)

        def late(path, src, top):
            same(path, src, top)
            self.put(os.path.join(src, 'log.txt'), 'stage 3\n')
        for check in (damaged(lambda d: d[:200_000] + b'\0' * 99 + d[200_099:]), damaged(lambda d: d[:-30]),
                      damaged(lambda d: d[:-8] + b'\0' * 8), damaged(lambda d: d + b'x'),
                      damaged(lambda d: lzma.compress(lzma.decompress(d).rstrip(b'\0'))), damaged(lambda d: b''), changed, added, late):
            with unittest.mock.patch.object(A, '_same', check), self.assertRaises(SystemExit) as e:
                A.archive(b, today='2026-12-16')
            self.assertIn('does not read back as the run folder', str(e.exception))
            self.assertTrue(os.path.exists(big))
            self.assertEqual([n for n in os.listdir(os.path.join(self.work, 'archive')) if '.tar' in n], [])
        A.archive(b, today='2026-12-16')
        self.assertFalse(os.path.exists(b.root))

    def test_same_day_gets_a_number(self):
        self.run_folder('151/2')
        A.archive(Bundle('151/2', self.repo), today='2026-12-16')
        self.run_folder('151/2')
        p = A.archive(Bundle('151/2', self.repo), today='2026-12-16')
        self.assertTrue(p.endswith('2026-12-16-151-2-2.tar.xz'))

    def test_no_run(self):
        with self.assertRaises(SystemExit):
            A.archive(Bundle('245', self.repo))


class SweepTests(Base):
    """A run is archived when its decorator outputs are on origin/master."""

    def git(self, *args):
        return subprocess.run(['git', '-C', self.repo, '-c', 'user.name=t', '-c', 'user.email=t@t', *args],
                              check=True, capture_output=True, text=True).stdout

    def setUp(self):
        super().setUp()
        self.git('init', '-q')
        b = Bundle('245', self.repo)
        for n, text in (('decor.svg', '<svg/>\n'), ('labels.json', '{}\n')):
            self.put(os.path.join(b.zone, n), text)
        self.git('add', 'zones')
        self.git('commit', '-qm', 'map')
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')

    def test_merged_run_is_archived(self):
        b = self.run_folder()
        self.put(os.path.join(b.root, 'decor-in', 'out', 'labels.json'), '{}\n')
        self.assertTrue(A.merged(b))
        self.assertEqual(len(A.sweep(self.repo)), 1)
        self.assertFalse(os.path.exists(b.root))

    def test_every_role_s_outputs_must_be_on_master(self):
        """A new loop on a merged map changed only the drawing: its pull request is open."""
        b = self.run_folder()
        self.put(os.path.join(b.root, 'decor-in', 'out', 'labels.json'), '{}\n')
        self.put(os.path.join(b.root, 'agent-in', 'out', 'drawing.svg'), '<svg/>\n')
        self.assertFalse(A.merged(b))
        self.assertEqual(A.sweep(self.repo), [])
        self.put(os.path.join(b.zone, 'drawing.svg'), '<svg/>\n')
        self.git('add', 'zones')
        self.git('commit', '-qm', 'map')
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')
        self.assertTrue(A.merged(b))

    def test_a_live_run_stays(self):
        """Merged, but not ended (a new review loop, say), or at work."""
        b = self.run_folder()
        self.put(os.path.join(b.root, 'decor-in', 'out', 'labels.json'), '{}\n')
        for state in ('review', 'build'):
            SN.set_state(b, state)
            with self.assertLogs('mapgen', 'WARNING') as logs:
                self.assertEqual(A.sweep(self.repo), [])
            self.assertIn(f"its state is '{state}', not ended", '\n'.join(logs.output))
        SN.set_state(b, 'ended')
        with U._flock(os.path.join(b.root, 'run.lock')), self.assertLogs('mapgen', 'WARNING'):
            self.assertEqual(A.sweep(self.repo), [])
            with self.assertRaises(SystemExit):
                A.archive(b)
        with unittest.mock.patch.object(U, 'working', return_value='decorator'), \
                self.assertRaisesRegex(SystemExit, 'the decorator is at work'):
            A.archive(b)
        self.assertTrue(os.path.exists(b.root))
        self.assertEqual(len(A.sweep(self.repo)), 1)

    def test_an_agent_started_by_hand_keeps_its_run(self):
        """`mapgen agent-in` on a run that has ended leaves its state at `ended`, and mg launched no session."""
        b = self.run_folder()
        self.put(os.path.join(b.root, 'decor-in', 'out', 'labels.json'), '{}\n')
        SN.set_state(b, 'ended')
        for role in ('cartographer', 'decorator'):
            b.log('agent-in', 0, role=role)
            with self.assertLogs('mapgen', 'WARNING') as logs:
                self.assertEqual(A.sweep(self.repo), [])
            self.assertIn(f'the {role} has its sandbox and has not finished', '\n'.join(logs.output))
            with self.assertRaisesRegex(SystemExit, 'archive 245/0 --force'):
                A.archive(b)
        with unittest.mock.patch.object(U, 'working', return_value='decorator'), self.assertRaises(SystemExit):
            A.archive(b, force=True)                                               # it is not dead
        real, asked = A.live, []

        def starts(bundle, *a):                                                    # between the question and the rename
            asked.append(bundle.root)
            if len(asked) == 2:
                bundle.log('agent-in', 0, role='decorator')
            return real(bundle, *a)
        b.log('agent-out', 0, role='decorator')
        with unittest.mock.patch.object(A, 'live', starts), self.assertRaisesRegex(SystemExit, 'has not finished'):
            A.archive(b)
        self.assertTrue(os.path.exists(os.path.join(b.root, 'log.txt')))
        self.assertTrue(os.path.exists(A.archive(b, force=True)))
        self.assertFalse(os.path.exists(b.root))

    def test_two_agents_by_hand(self):
        """The one that finishes first does not free the run of the other."""
        b = self.run_folder()
        for role in ('cartographer', 'decorator'):
            SN.start_run(b, role, None)
            b.log('agent-in', 0, role=role)
        with self.assertRaisesRegex(SystemExit, 'the cartographer and the decorator have their sandboxes'):
            A.archive(b)
        SN.update_run(b, 'decorator', end=SN.now())
        b.log('agent-out', 0, role='decorator')
        with self.assertRaisesRegex(SystemExit, 'the cartographer has its sandbox and has not finished'):
            A.archive(b)
        SN.update_run(b, 'cartographer', end=SN.now())
        A.archive(b)

    def test_a_refused_attempt_is_not_out(self):
        """It has no `end`, refused or crashed on; a new agent-in of that role is out again."""
        b = self.run_folder()
        SN.start_run(b, 'reviewer', None)
        b.log('agent-in', 0, role='reviewer')
        SN.update_run(b, 'reviewer', refused='no review-delta.json')
        self.assertIn('the reviewer has its sandbox', A.live(b))           # the log has it in flight
        b.log('agent', 0, role='reviewer')
        self.assertIsNone(A.live(b, ended=False))
        SN.start_run(b, 'reviewer', None)
        self.assertIn('`mapgen archive', A.live(b))
        self.assertIn('`mapgen fresh', A.live(b, command='fresh'))

    def test_a_session_mg_did_not_write_down_is_at_work(self):
        """`mapgen run` was stopped between its launch and run.json: only its shell's pid file is there."""
        b = self.run_folder()
        SN.start_run(b, 'decorator', None)
        p = subprocess.Popen(['sleep', '60'])
        self.addCleanup(p.wait)
        self.addCleanup(p.kill)
        self.put(os.path.join(b.root, 'sessions', 'decorator-r1.pid'), f'{p.pid} {U._process(p.pid)}\n')
        with self.assertRaisesRegex(SystemExit, 'the decorator is at work'):
            A.archive(b, force=True)
        p.kill()
        p.wait()
        A.archive(b, force=True)

    def test_a_stopped_session_has_ended(self):
        """`mapgen stop` ends mg's session, and the run can go without --force; one still alive, or an agent started by
        hand, keeps it."""
        b = self.run_folder()
        SN.start_run(b, 'decorator', None)
        b.log('agent-in', 0, role='decorator')
        p = subprocess.Popen(['sleep', '60'], start_new_session=True)
        self.addCleanup(p.wait)
        self.addCleanup(p.kill)
        threading.Thread(target=p.wait, daemon=True).start()                       # no zombie: it is gone once killed
        SN.update_run(b, 'decorator', launched='claude', pid=p.pid, pid_start=U._process(p.pid))
        self.assertIn('at work', A.live(b, ended=False))
        self.put(U._stopped(b), 'x')                                               # stopped, but it did not die
        self.assertIn('the decorator is at work', A.live(b, ended=False))
        self.assertIn('stopped the decorator', U.stop(b))
        self.assertIsNone(A.live(b, ended=False, command='fresh'))
        SN.update_run(b, 'decorator', launched=AD.ByHand.name)
        self.assertIn('has not finished', A.live(b, ended=False))
        SN.update_run(b, 'decorator', launched=None)                               # agent-in by hand, or waits for a place
        self.assertIn('has not finished', A.live(b, ended=False))
        SN.put(b, starting={'role': 'decorator', 'n': {}, 'new': False})
        self.assertIsNone(A.live(b, ended=False))
        SN.update_run(b, 'decorator', start_s=int(time.time()) + 5)                # begun after the stop
        self.assertIn('has not finished', A.live(b, ended=False))
        SN.update_run(b, 'decorator', start_s=int(time.time()) - 5)
        A.archive(b)
        self.assertFalse(os.path.exists(b.root))

    def test_a_folder_that_cannot_be_deleted_is_said_not_archived_again(self):
        b = self.run_folder()
        with unittest.mock.patch.object(A.shutil, 'rmtree', side_effect=PermissionError('busy')), \
                unittest.mock.patch.object(A, 'merged', return_value=True), self.assertLogs('mapgen', 'WARNING') as logs:
            A.archive(b)
            self.run_folder()
            for _ in range(2):
                with self.assertRaisesRegex(SystemExit, r'\.0\.deleting.*remove it by hand'):
                    A.archive(b)
                self.assertEqual(A.sweep(self.repo), [])
            A.put_back(b)                         # no reason to stop the other commands
        self.assertIn('archived, but not deleted: busy', '\n'.join(logs.output))
        self.assertEqual(len([n for n in os.listdir(os.path.join(self.work, 'archive')) if '.tar.xz' in n]), 1)
        self.assertTrue(os.path.exists(os.path.join(b.root, 'log.txt')))
        A.archive(b)
        self.assertEqual(os.listdir(os.path.dirname(b.root)), [])

    def test_a_broken_run_json_stops_only_its_own_run(self):
        for key in ('230', '245'):
            self.run_folder(key)
        for bad in ('{"a', '[]'):
            b = self.run_folder('230') if not os.path.exists(Bundle('230', self.repo).root) else Bundle('230', self.repo)
            self.put(os.path.join(b.root, 'run.json'), bad)
            with unittest.mock.patch.object(A, 'merged', return_value=True), self.assertLogs('mapgen', 'WARNING') as logs:
                self.assertEqual(len(A.sweep(self.repo)), 1)
            self.assertIn('cannot be read', '\n'.join(logs.output))
            self.assertTrue(os.path.exists(b.root))
            self.run_folder('245')
        with self.assertRaisesRegex(SystemExit, 'cannot be read.*--force'):      # nor is it known who is at work
            A.archive(b)
        A.archive(b, force=True)

    def test_a_stopped_archiving_is_settled(self):
        """Killed at each point: the run is put back, or its deletion ends; never half a run, nor a second archive."""
        class Killed(BaseException):
            pass

        def kill(*a, **kw):
            raise Killed
        where = os.path.join(self.work, 'archive')
        real, synced = A._sync, []

        def sync(path):                           # the second time: the archive has its name already
            synced.append(path)
            return real(path) if len(synced) % 2 else kill()
        for mod, name, fake in ((A, '_state', kill), (A, '_same', kill), (A, '_sync', kill), (A, '_sync', sync),
                                (A, '_delete', kill), (A.shutil, 'rmtree', kill)):
            for command in ('sweep', 'next'):
                with self.subTest(name, then=command):
                    shutil.rmtree(where, ignore_errors=True)
                    b = self.run_folder()
                    self.put(os.path.join(b.root, 'decor-in', 'out', 'labels.json'), '{}\n')
                    rename, remove = os.rename, os.remove

                    def once(a, to):                  # a kill -9 runs no `finally`: nothing is put back or removed
                        if to == b.root:
                            raise Killed
                        rename(a, to)
                    with unittest.mock.patch.object(mod, name, fake), unittest.mock.patch.object(A.os, 'rename', once), \
                            unittest.mock.patch.object(A.os, 'remove', lambda p: remove(p) if fake is kill else kill()), \
                            self.assertRaises(Killed):
                        A.sweep(self.repo)
                    self.assertFalse(os.path.exists(b.root))
                    deleting = name in ('_delete', 'rmtree') or fake is sync
                    self.put(os.path.join(where, '2026-12-16-9-1.tar.xz.tmp999999999'))
                    self.put(A._mark(b) + '.tmp999999999')
                    with self.assertLogs('mapgen', 'WARNING'):
                        if command == 'sweep':
                            self.assertEqual(len(A.sweep(self.repo)), 0 if deleting else 1)
                        else:
                            A.put_back(b)
                    self.assertEqual(os.path.exists(b.root), command == 'next' and not deleting)
                    self.assertEqual(len([x for x in os.listdir(where) if x.endswith('.tar.xz')]),
                                     1 if deleting or command == 'sweep' else 0)
                    self.assertEqual([x for x in os.listdir(where) if '.tmp' in x] if command == 'sweep' else [], [])
                    self.assertEqual([x for x in os.listdir(os.path.dirname(b.root)) if x[0] == '.'], [])
                    if os.path.exists(b.root):
                        _unlock(b.root)
                        shutil.rmtree(b.root)

    def test_a_command_waits_for_no_archiving(self):
        b = self.run_folder()
        os.rename(b.root, A._asides(b)[0])
        with U._flock(os.path.join(self.work, 'archive', '.lock')), self.assertRaisesRegex(SystemExit, 'being archived'):
            A.put_back(b)
        self.put(os.path.join(b.root, 'log.txt'), 'late\n')                        # something wrote at its place
        with self.assertLogs('mapgen', 'WARNING'):
            A.put_back(b)
        self.assertEqual((os.listdir(b.root), len(os.listdir(os.path.dirname(b.root)))), (['log.txt'], 1))
        self.assertIsNotNone(A.last_archive(b))

    def test_one_at_a_time(self):
        """Two sweeps at once: the second waits for archive/.lock, then finds nothing left."""
        b, got = self.run_folder(), []
        self.put(os.path.join(b.root, 'decor-in', 'out', 'labels.json'), '{}\n')
        both = [threading.Thread(target=lambda: got.append(len(A.sweep(self.repo)))) for _ in range(2)]
        with U._flock(os.path.join(self.work, 'archive', '.lock')):
            for t in both:
                t.start()
            both[0].join(0.3)
            self.assertTrue(both[0].is_alive() and both[1].is_alive() and os.path.exists(b.root))
        for t in both:
            t.join()
        self.assertEqual(sorted(got), [0, 1])
        self.assertEqual([n for n in os.listdir(os.path.join(self.work, 'archive')) if n.endswith('.tmp')], [])

    def test_a_run_that_vanishes_is_passed_over(self):
        for key in ('245', '230'):
            self.run_folder(key)
        real = A._pack

        def pack(b, *a):
            if b.map.startswith('230'):
                raise FileNotFoundError('gone')
            return real(b, *a)
        with unittest.mock.patch.object(A, 'merged', return_value=True), \
                unittest.mock.patch.object(A, '_pack', side_effect=pack), self.assertLogs('mapgen', 'WARNING') as logs:
            self.assertEqual(len(A.sweep(self.repo)), 1)
        self.assertIn('not archived: FileNotFoundError: gone', '\n'.join(logs.output))

    def test_only_when_asked(self):
        """`mapgen all` and `regress` archive nothing; `archive` takes maps or --sweep."""
        with unittest.mock.patch.object(A, 'sweep', return_value=[]) as sweep, \
                unittest.mock.patch.object(cli, 'run_all'), unittest.mock.patch.object(cli, 'regress', return_value=True), \
                unittest.mock.patch.object(cli, 'write_readme'), unittest.mock.patch.object(cli, 'Client'), \
                contextlib.redirect_stdout(io.StringIO()) as said, contextlib.redirect_stderr(io.StringIO()):
            cli.main(['all', '245'])
            cli.main(['regress'])
            sweep.assert_not_called()
            cli.main(['archive', '--sweep'])
            sweep.assert_called_once()
            self.assertIn('nothing to archive', said.getvalue())
            for bad in (['archive'], ['archive', '245', '--sweep']):
                with self.assertRaises(SystemExit):
                    cli.main(bad)

    def test_unmerged_runs_stay(self):
        b = self.run_folder()
        self.put(os.path.join(b.root, 'decor-in', 'out', 'labels.json'), '{"changed": 1}\n')
        other = Bundle('230', self.repo)
        self.put(os.path.join(other.root, 'log.txt'))                  # never reached the decorator
        self.assertEqual(A.sweep(self.repo), [])
        self.assertTrue(os.path.exists(b.root) and os.path.exists(other.root))


class PruneTests(Base):
    def archives(self, *names, size=100):
        folder = os.path.join(self.work, 'archive')
        for n in names:
            self.put(os.path.join(folder, n), 'x' * size)
        return folder

    def left(self):
        return sorted(n for n in os.listdir(os.path.join(self.work, 'archive')) if n.endswith('.tar.xz'))

    def test_below_the_threshold_nothing_goes(self):
        self.archives('2026-01-01-245-map1.tar.xz')
        self.assertEqual(A.prune(self.repo, disk_usage=lambda p: Usage(1000, 899, 101)), [])

    def test_disk_oldest_first_down_to_half(self):
        self.archives('2026-03-01-245-map1.tar.xz', '2026-01-01-230-map1.tar.xz', '2026-01-01-230-map1-2.tar.xz',
                      '2026-02-01-235-map1.tar.xz', size=100)
        gone = A.prune(self.repo, disk_usage=lambda p: Usage(1000, 900, 100))
        self.assertEqual([os.path.basename(p) for p in gone],
                         ['2026-01-01-230-map1-2.tar.xz', '2026-01-01-230-map1.tar.xz', '2026-02-01-235-map1.tar.xz',
                          '2026-03-01-245-map1.tar.xz'])            # by date, then name; 900 -> 500 takes four

    def test_disk_stops_at_half(self):
        self.archives('2026-01-01-230-map1.tar.xz', '2026-02-01-235-map1.tar.xz', '2026-03-01-245-map1.tar.xz',
                      size=300)
        gone = A.prune(self.repo, disk_usage=lambda p: Usage(1000, 950, 50))     # 950 -> 650 -> 350
        self.assertEqual([os.path.basename(p) for p in gone], ['2026-01-01-230-map1.tar.xz', '2026-02-01-235-map1.tar.xz'])
        self.assertEqual(self.left(), ['2026-03-01-245-map1.tar.xz'])

    def test_runs_and_cache_are_never_pruned(self):
        b = self.run_folder()
        self.put(os.path.join(b.cache, 'collision.npz'))
        with self.assertLogs('mapgen', 'WARNING') as logs:
            A.prune(self.repo, disk_usage=lambda p: Usage(1000, 990, 10))
        self.assertTrue(os.path.exists(os.path.join(b.root, 'log.txt')))
        self.assertTrue(os.path.exists(os.path.join(b.cache, 'collision.npz')))
        self.assertIn('no archive left', '\n'.join(logs.output))

    def test_every_archive_name_counts(self):
        """The names in a real work root: a run, numbered and worktree suffixes, a misc archive; undated goes first."""
        self.archives('2026-12-17-245-map1.tar.xz', '2026-12-16-245-map1-saithe-verify.tar.xz',
                      '2026-12-16-misc-regress-and-compare.tar.xz', '2026-12-16-230-map1-pipeline-process.tar.xz',
                      '2026-12-16-245-map1-2.tar.xz', 'old-run.tar.xz', size=100)
        self.put(os.path.join(self.work, 'archive', 'archive.log'), 'x' * 100)          # not an archive: kept
        gone = A.prune(self.repo, disk_usage=lambda p: Usage(1000, 1000, 0))
        self.assertEqual([os.path.basename(p) for p in gone],
                         ['old-run.tar.xz', '2026-12-16-230-map1-pipeline-process.tar.xz',
                          '2026-12-16-245-map1-2.tar.xz', '2026-12-16-245-map1-saithe-verify.tar.xz',
                          '2026-12-16-misc-regress-and-compare.tar.xz'])      # 1000 -> 500
        self.assertEqual(self.left(), ['2026-12-17-245-map1.tar.xz'])
        self.assertTrue(os.path.exists(os.path.join(self.work, 'archive', 'archive.log')))

    def test_capacity_measures_the_work_root(self):
        self.settings({'workDirCapacity': 1})                            # 1 GB
        self.archives('2026-01-01-230-map1.tar.xz', '2026-02-01-235-map1.tar.xz', '2026-03-01-245-map1.tar.xz')
        disk = lambda p: self.fail('the disk is not asked when workDirCapacity is set')
        self.assertEqual(A.prune(self.repo, disk_usage=disk, size_of=lambda p: 0.85 * A.GB), [])
        gone = A.prune(self.repo, disk_usage=disk, size_of=lambda p: 0.95 * A.GB)
        self.assertEqual(len(gone), 3)                                   # 300 bytes never reach 50% of 1 GB
        self.assertEqual(self.left(), [])

    def test_capacity_stops_at_half(self):
        self.settings({'workDirCapacity': 1e-6})                         # 1000 bytes
        self.archives('2026-01-01-230-map1.tar.xz', '2026-02-01-235-map1.tar.xz', '2026-03-01-245-map1.tar.xz',
                      size=300)
        self.assertEqual(A.prune(self.repo, size_of=lambda p: 899), [])
        gone = A.prune(self.repo, size_of=lambda p: 900)                   # 900 -> 600 -> 300
        self.assertEqual([os.path.basename(p) for p in gone], ['2026-01-01-230-map1.tar.xz', '2026-02-01-235-map1.tar.xz'])
        self.assertEqual(self.left(), ['2026-03-01-245-map1.tar.xz'])


if __name__ == '__main__':
    unittest.main()
