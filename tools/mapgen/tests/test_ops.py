"""`mapgen doctor` and `mapgen fresh` (ops.py, tooling plan B.7)."""
import contextlib
import io
import json
import ntpath
import os
import shutil
import subprocess
import tempfile
import unittest
from unittest import mock

from tools.mapgen import advance, archive, cli, findings as F, notes as N, oldlabels as OL, ops, review as R, run as U, sandbox, session as SN
from tools.mapgen.tests.test_advance import ME
from tools.mapgen.tests.test_run import DECOR, FIXED, LABELS, LOW, MED, TRIM, Base
from tools.mapgen.tests.test_sandbox import PX_DRAWING

EXE = '.exe' if ops.osys.WINDOWS else ''             # mg takes only a real claude.exe there


class Doctor(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.repo = d.name
        subprocess.run(['git', '-C', self.repo, 'init', '-q'], check=True)
        env = mock.patch.dict(os.environ, {'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_CONFIG_SYSTEM': os.devnull})
        env.start()
        self.addCleanup(env.stop)
        for k in ('FFXI_DIR', 'UV', 'CLAUDE_CODE_GIT_BASH_PATH', 'OneDrive'):
            os.environ.pop(k, None)

    def settings(self, **kw):
        with open(os.path.join(self.repo, 'local.settings.json'), 'w') as fh:
            json.dump(kw, fh)

    def temp(self):
        """The system's temporary folder somewhere else than this test's repository."""
        return mock.patch.object(ops.tempfile, 'gettempdir', return_value='/the/temp')

    def rows(self, which=lambda c: f'/bin/{c}{EXE}', said=(True, '1.0'), gb=20.0, total=64.0, disk=100, fonts=(), **kw):
        """The doctor's rows, with what it asks this computer answered: `said` is one answer for every command, or a
        function of the command."""
        answer = said if callable(said) else lambda cmd, timeout: said
        with mock.patch.object(ops.shutil, 'which', which), mock.patch.object(ops.osys, 'memory_gb', return_value=(total, gb)), \
                mock.patch.object(ops, '_said', side_effect=answer), \
                mock.patch.object(ops.shutil, 'disk_usage', return_value=shutil._ntuple_diskusage(0, 0, disk * 1e9)), \
                mock.patch.object(ops.D, 'fonts_missing', return_value=list(fonts)), \
                mock.patch.object(ops.D, 'rsvg_convert', return_value=None), self.temp():
            return {name: (state, text) for name, state, text in ops.doctor(self.repo, **kw)}

    def test_nothing_set_up(self):
        rows = self.rows(which=lambda c: None, said=(False, 'no display'), gb=3.2, total=8.0, disk=5,
                         fonts=['Crimson Pro', 'Uncial Antiqua'])
        self.assertEqual({k: v[0] for k, v in rows.items()},
                         {'settings': 'missing', 'config': 'ok', 'FFXI': 'missing', 'commits': 'missing', 'history': 'warning',
                          'git': 'warning', 'git program': 'warning', 'gh': 'warning', 'claude': 'warning', 'uv': 'warning',
                          'Python': 'ok', 'fonts': 'warning', 'rsvg-convert': 'missing', 'Recast': 'missing',
                          'OpenGL': 'warning', 'memory': 'warning', 'disk': 'warning', 'work root': 'warning',
                          'suggested': 'warning'})
        self.assertIn('install recast', rows['Recast'][1])
        self.assertIn('install rsvg', rows['rsvg-convert'][1])
        self.assertIn('install fonts', rows['fonts'][1])
        self.assertIn('3.2 GB free', rows['memory'][1])
        self.assertIn('archive --sweep', rows['disk'][1])
        self.assertIn('git does not ignore it', rows['work root'][1])          # build/ of a repository without .gitignore
        self.assertIn('no display', rows['OpenGL'][1])
        self.assertIn('cities and dungeons only', rows['suggested'][1])         # 8 GB
        for name in ('git program', 'gh', 'claude', 'uv'):
            self.assertIn('install', rows[name][1], name)

    def test_what_is_new_only_warns(self):
        """The checks of 2026-12-22 report; only what was missing before can stop a run (cli's exit code)."""
        self.settings(workDir='work', ffxi_dir=self.repo, editor='Akaden')
        rows = self.rows(which=lambda c: None if c in ('git', 'gh', 'claude', 'uv') else f'/bin/{c}', said=(False, 'x'),
                         gb=1.0, disk=1, fonts=['Crimson Pro'])
        new = ('git program', 'gh', 'claude', 'uv', 'Python', 'fonts', 'OpenGL', 'memory', 'disk', 'work root', 'suggested')
        self.assertFalse({k for k in new if rows[k][0] == 'missing'}, rows)

    def test_all_there(self):
        self.settings(workDir='work', ffxi_dir=self.repo, editorName='The Owner', editorEmail='owner@example.org',
                      editor='Akaden')
        with open(os.path.join(self.repo, '.gitignore'), 'w') as fh:
            fh.write('work/\n')
        path = os.path.join(self.repo, 'build', 'third_party', 'bin', 'bake')
        os.makedirs(os.path.dirname(path))
        open(path, 'w').close()
        with mock.patch('tools.mapgen.bake.BAKE_BIN', os.path.join('build', 'third_party', 'bin', 'bake')):
            self.assertIn('no name and email', self.rows()['git'][1])
            for key, value in (('name', 'The Owner'), ('email', 'other@example.org')):
                subprocess.run(['git', '-C', self.repo, 'config', f'user.{key}', value], check=True)
            self.assertEqual(self.rows()['git'][0], 'warning')
            subprocess.run(['git', '-C', self.repo, 'config', 'user.email', 'owner@example.org'], check=True)
            rows = self.rows(said=lambda cmd, t: (True, 'uv 0.13.17' if cmd[-1] == '--version' and os.path.basename(cmd[0]) in ('uv', 'uv.exe')
                                                  else '1.0'))
            self.assertEqual({v[0] for v in rows.values()}, {'ok'}, rows)
            self.assertNotIn('example.org', str(rows))
            os.utime(path, (1, 1))
            self.assertEqual(self.rows()['Recast'][0], 'warning')           # built again by the next bake

    def test_a_work_root_that_gets_in_the_way(self):
        for root, said in (('C:\\Users\\X\\OneDrive - Home\\rw', 'OneDrive'), ('/home/x/Dropbox/rw', 'Dropbox'),
                           ('/home/x/Google Drive/rw', 'Google Drive')):
            self.assertRegex(' '.join(ops._root_troubles(root, True)), f'^{said} syncs that folder')
        long = 'C:\\' + 'x' * 60
        self.assertIn('63 characters', ops._root_troubles(long, True)[0])
        self.assertEqual(ops._root_troubles(long, False), [])                 # only Windows stops at 260
        self.assertEqual(ops._root_troubles('/home/x/onedriver/dropboxes/rw', True), [])
        self.settings(workDir='work')
        self.assertEqual(self.rows()['settings'][0], 'ok')
        os.makedirs(os.path.join(self.repo, '.stfolder'))
        state, text = self.rows()['settings']
        self.assertEqual(state, 'warning')
        self.assertIn('Syncthing syncs that folder', text)

    def test_settings_that_do_not_parse(self):
        with open(os.path.join(self.repo, 'local.settings.json'), 'w') as fh:
            fh.write('{"workDir": ')
        rows = self.rows()
        self.assertEqual(rows['settings'][0], 'missing')
        self.assertNotIn('work root', rows)                    # it reads the settings too

    def test_the_command_changes_nothing_and_survives_broken_settings(self):
        path, here = os.path.join(self.repo, 'local.settings.json'), os.getcwd()
        self.addCleanup(os.chdir, here)
        os.chdir(self.repo)
        for text in (None, '{"workDir": "work"}', '{"workDir": ', '[]', '{"workDir": 5}', '{"ffxi_dir": ["x"]}', b'\xff\xfe'):
            with self.subTest(text):
                if text is not None:
                    with open(path, 'wb') as fh:
                        fh.write(text if isinstance(text, bytes) else text.encode())
                before = sorted(os.listdir(self.repo))
                with contextlib.redirect_stdout(io.StringIO()) as out, self.temp(), \
                        mock.patch.object(ops, '_said', return_value=(True, '1.0')):
                    self.assertEqual(cli.main(['doctor']), 1)
                self.assertEqual(sorted(os.listdir(self.repo)), before)
                state = 'ok' if text == '{"workDir": "work"}' else 'missing'
                self.assertRegex(out.getvalue(), rf'(?m)^{state} +settings: ')
                self.assertIn('memory: ', out.getvalue())
                self.assertIn('suggested: ', out.getvalue())

    def test_a_worktree_names_the_file_to_copy(self):
        self.settings(workDir='work')
        subprocess.run(['git', '-C', self.repo, 'commit', '-q', '--allow-empty', '-m', 'x'], check=True,
                       env={**os.environ, **ME})
        tree = os.path.join(self.repo, 'tree')
        subprocess.run(['git', '-C', self.repo, 'worktree', 'add', '-q', '--detach', tree], check=True)
        self.assertIn('cp ' + os.path.join(os.path.realpath(self.repo), 'local.settings.json').replace(os.sep, '/'), ops._settings(tree)[1])

    def test_smoke(self):
        self.settings()
        good, bad = json.dumps({'result': 'ok', 'is_error': False}), json.dumps({'result': 'Not logged in', 'is_error': True})

        def said(answer):
            return lambda cmd, timeout: answer if cmd == ops.SMOKE else (True, '1.0')
        self.assertEqual(self.rows(said=said((True, good)), smoke=True)['claude'], ('ok', 'a session answers'))
        for answer in ((True, bad), (False, bad)):
            state, text = self.rows(said=said(answer), smoke=True)['claude']
            self.assertEqual(state, 'missing')
            self.assertIn('Not logged in', text)

    def test_memory(self):
        p = os.path.join(self.repo, 'meminfo')
        with open(p, 'w') as fh:
            fh.write('MemTotal:       67108864 kB\nMemFree: 1 kB\nMemAvailable:   10485760 kB\n')
        with mock.patch.object(ops.osys, 'WINDOWS', False), mock.patch.object(ops.osys, 'MACOS', False):
            self.assertEqual(ops.osys.memory_gb(p), (64.0, 10.0))
            self.assertEqual(ops.osys.free_gb(p), 10.0)
            self.assertEqual(ops.osys.memory_gb(p + 'x'), (None, None))
        self.assertEqual(ops._memory(64.0, 10.0), ('ok', '64 GB, 10.0 GB free'))
        self.assertEqual(ops._memory(64.0, 8.0)[0], 'ok')
        state, text = ops._memory(8.0, 5.0)
        self.assertEqual(state, 'warning')
        self.assertIn('under the 8 GB a large outdoor map may need (a city or a dungeon: 4)', text)
        self.assertEqual(ops._memory(None, None)[0], 'warning')

    def test_git_bash(self):
        def bash(git, *there):
            got = ops.git_bash(git, lambda p: p.replace(os.sep, '/') in there)
            return got and got.replace(os.sep, '/')
        there = '/c/Git/bin/bash.exe'
        self.assertEqual(bash('/c/Git/cmd/git.exe', there), there)
        self.assertEqual(bash('/c/Git/mingw64/bin/git.exe', there), there)
        self.assertIsNone(bash('/d/Other/git.exe', there))
        with mock.patch.dict(os.environ, {'CLAUDE_CODE_GIT_BASH_PATH': '/e/bash.exe'}):
            self.assertEqual(bash('/c/Git/cmd/git.exe', '/e/bash.exe', there), '/e/bash.exe')

    def test_git_on_windows_needs_git_bash(self):
        with mock.patch.object(ops.shutil, 'which', lambda c: '/c/Git/cmd/git.exe'), \
                mock.patch.object(ops, '_said', return_value=(True, 'git version 2.50.0.windows.1')):
            with mock.patch.object(ops, 'git_bash', return_value=None):
                state, text = ops._git_program(windows=True)
            self.assertEqual(state, 'warning')
            self.assertIn('Git for Windows', text)
            with mock.patch.object(ops, 'git_bash', return_value='/c/Git/bin/bash.exe'):
                self.assertEqual(ops._git_program(windows=True)[0], 'ok')

    def test_a_git_bash_path_that_points_nowhere(self):
        with mock.patch.object(ops.shutil, 'which', lambda c: '/c/Git/cmd/git.exe'), \
                mock.patch.object(ops, '_said', return_value=(True, 'git version 2.50.0.windows.1')), \
                mock.patch.object(ops, 'git_bash', return_value='/c/Git/bin/bash.exe'), \
                mock.patch.dict(os.environ, {'CLAUDE_CODE_GIT_BASH_PATH': os.path.join(self.repo, 'no', 'bash.exe')}):
            state, text = ops._git_program(windows=True)
        self.assertEqual(state, 'warning')
        self.assertIn('$CLAUDE_CODE_GIT_BASH_PATH names', text)
        self.assertIn('which is not there', text)

    def test_settings_with_a_bom(self):
        """PowerShell 5.1's `Set-Content -Encoding utf8` starts the file with a BOM: every reader of the settings takes it."""
        from tools.gatherers import dat
        from tools.mapgen import bundle, config as C
        with open(os.path.join(self.repo, 'local.settings.json'), 'w', encoding='utf-8-sig') as fh:
            json.dump({'workDir': 'work', 'ffxi_dir': self.repo, 'editor': 'Akaden', 'maxAgents': 2}, fh)
        code = os.path.join(self.repo, 'code')
        os.makedirs(code)
        with open(os.path.join(os.path.dirname(ops.__file__), '..', '..', 'mapgen.settings.json'), encoding='utf-8') as fh, \
                open(os.path.join(code, 'mapgen.settings.json'), 'w', encoding='utf-8-sig') as out:
            out.write(fh.read())
        self.assertEqual(bundle.local_settings(self.repo)['workDir'], 'work')
        self.assertEqual(ops._settings(self.repo)[0], 'ok')
        with mock.patch.object(C, 'CODE', code):
            self.assertEqual(C.value(self.repo, 'maxAgents'), 2)
            self.assertEqual(C.value(self.repo, 'maxHeavyJobs'), 1)
        with mock.patch.object(dat, 'LOCAL_SETTINGS', os.path.join(self.repo, 'local.settings.json')):
            self.assertEqual(dat.install_root(), self.repo)

    def test_claude_on_windows_is_an_exe(self):
        with mock.patch.object(ops, '_said', return_value=(True, '2.1.0 (Claude Code)')):
            for path, state in (('/n/npm/claude.cmd', 'warning'), ('/u/.local/bin/claude.exe', 'ok')):
                with mock.patch.object(ops.shutil, 'which', lambda c: path):
                    self.assertEqual(ops._claude(windows=True)[0], state, path)
            with mock.patch.object(ops.shutil, 'which', lambda c: '/u/bin/claude'):
                self.assertEqual(ops._claude(windows=False), ('ok', 'claude 2.1.0 (Claude Code)'))

    def test_gh_signed_in_or_not(self):
        with mock.patch.object(ops.shutil, 'which', lambda c: '/bin/gh'):
            said = {('gh', '--version'): (True, 'gh version 2.80.0 (2026-10-01)\nhttps://github.com/cli/cli'),
                    ('gh', 'auth', 'status', '--hostname', 'github.com'): (True, '  Logged in to github.com account Spal (keyring)')}
            with mock.patch.object(ops, '_said', side_effect=lambda cmd, t: said[tuple(cmd)]):
                self.assertEqual(ops._gh(), ('ok', 'gh version 2.80.0 (2026-10-01), signed in as Spal'))
            said[('gh', 'auth', 'status', '--hostname', 'github.com')] = (False, 'You are not logged into any GitHub hosts.')
            with mock.patch.object(ops, '_said', side_effect=lambda cmd, t: said[tuple(cmd)]):
                state, text = ops._gh()
            self.assertEqual(state, 'warning')
            self.assertIn('gh auth login', text)

    def test_claude_off_path_on_windows(self):
        home = os.path.join(self.repo, 'home')
        os.makedirs(os.path.join(home, '.local', 'bin'))
        self.assertIsNone(ops.claude_off_path(home))
        open(os.path.join(home, '.local', 'bin', 'claude.exe'), 'w').close()
        self.assertEqual(ops.claude_off_path(home), os.path.join(home, '.local', 'bin', 'claude.exe'))
        with mock.patch.object(ops.shutil, 'which', lambda c: None), \
                mock.patch.object(ops, 'claude_off_path', return_value='C:/Users/s/.local/bin/claude.exe'):
            state, text = ops._claude(windows=True)
            self.assertEqual(state, 'warning')
            self.assertIn('not on PATH', text)
            self.assertIn('step 9', text)
            self.assertIn('no claude on PATH', ops._claude(windows=False)[1])

    def test_the_oldest_uv_that_works(self):
        with mock.patch.dict(os.environ, {'UV': '/bin/uv'}):
            for said, state in (('uv 0.13.17 (abc 2026-12-01)', 'ok'), ('uv 0.14.2', 'ok'), ('uv 1.0.0', 'ok'),
                                ('uv 0.13.0', 'warning'), ('uv 0.9.17', 'warning'), ('nonsense', 'warning')):
                with mock.patch.object(ops, '_said', return_value=(True, said)):
                    got = ops._uv()
                self.assertEqual(got[0], state, said)
                if said == 'uv 0.13.0':
                    self.assertIn('0.13.17', got[1])
                    self.assertIn('uv self update', got[1])

    def test_python(self):
        self.assertEqual(ops._python((3, 13, 1)), ('ok', 'Python 3.13.1'))
        self.assertEqual(ops._python((3, 11, 9))[0], 'warning')

    def test_work_root_place(self):
        with open(os.path.join(self.repo, '.gitignore'), 'w') as fh:
            fh.write('build/\n')
        cases = [('/data/work', {}, 'ok', ''),
                 ('/the/temp/work', {}, 'warning', 'temporary'),
                 ('//server/share/work', {'windows': True}, 'warning', 'network'),
                 ('//server/share/work', {'windows': False}, 'ok', ''),
                 (os.path.join(self.repo, 'build'), {}, 'ok', ''),
                 (os.path.join(self.repo, 'work'), {}, 'warning', 'git does not ignore')]
        for root, kw, state, said in cases:
            with self.subTest(root), self.temp():
                got = ops._work_place(self.repo, root, **{'windows': False, **kw})
                self.assertEqual(got[0], state, got)
                self.assertIn(said, got[1])

    def test_work_root_on_another_drive_or_share(self):
        """On Windows commonpath raises for paths on two drives, or a drive and a share: neither is in the repository."""
        repo = 'C:\\code\\Remapster'
        cases = [('D:\\remapster-work', False), ('\\\\srv\\share\\w', False), ('C:\\code\\Remapster\\build', True),
                 ('C:\\code\\Remapster', True), ('C:\\code\\Remapster2', False)]
        for root, inside in cases:
            with self.subTest(root):
                self.assertIs(ops.within(repo, root, ntpath), inside)

    def test_disk_of_a_drive_that_is_not_there(self):
        with mock.patch.object(ops.shutil, 'disk_usage', side_effect=FileNotFoundError(2, 'not found')):
            state, text = ops._disk(os.path.join(self.repo, 'work'))
        self.assertEqual(state, 'warning')
        self.assertIn('cannot be read', text)

    def test_a_check_that_fails_does_not_stop_the_others(self):
        with mock.patch.object(ops, '_opengl', side_effect=RuntimeError('broken')):
            rows = self.rows()
        self.assertEqual(rows['OpenGL'], ('warning', 'the check itself failed: RuntimeError: broken'))
        self.assertIn('suggested', rows)

    def test_an_old_check_that_cannot_run_is_missing(self):
        """A check of before 2026-12-22 that fails stops the doctor's exit code, as its traceback did."""
        self.settings(workDir='work', ffxi_dir=self.repo, editor='Akaden')
        for name, f in (('settings', '_settings'), ('FFXI', '_ffxi'), ('config', '_config'), ('commits', '_owner'),
                        ('rsvg-convert', '_rsvg'), ('Recast', '_recast'), ('claude', '_claude')):
            with self.subTest(name), mock.patch.object(ops, f, side_effect=PermissionError(13, 'Permission denied')):
                rows = self.rows()
                self.assertEqual(rows[name], ('missing', 'the check itself failed: PermissionError: [Errno 13] Permission denied'))

    def test_no_git_on_path_is_missing_and_the_doctor_says_so_by_its_exit_code(self):
        self.settings(workDir='work', ffxi_dir=self.repo, editor='Akaden')
        with mock.patch.object(ops.A, '_git', side_effect=FileNotFoundError(2, 'No such file or directory', 'git')):
            rows = self.rows(which=lambda c: None if c == 'git' else f'/bin/{c}')
            with mock.patch.object(ops, 'doctor', return_value=[(k, *v) for k, v in rows.items()]), \
                    contextlib.redirect_stdout(io.StringIO()):
                code = cli.main(['doctor'])
        self.assertEqual(rows['git'][0], 'missing')
        self.assertIn('FileNotFoundError', rows['git'][1])
        self.assertEqual(rows['git program'][0], 'warning')
        self.assertEqual(code, 1)

    def test_a_mend_says_how_mg_starts_on_that_system(self):
        for windows, mg in ((True, '.\\mg.cmd'), (False, './mg')):
            with self.subTest(windows=windows), mock.patch.object(ops.osys, 'WINDOWS', windows):
                self.assertIn(f'`{mg} install recast`', ops._recast(self.repo)[1])

    def test_disk(self):
        with mock.patch.object(ops.shutil, 'disk_usage', return_value=shutil._ntuple_diskusage(0, 0, 400e9)) as du:
            self.assertEqual(ops._disk(os.path.join(self.repo, 'not', 'there')), ('ok', '400 GB free for the work root'))
        du.assert_called_once_with(self.repo)                  # the nearest folder that is there

    KEYS = ('maxAgents', 'maxHeavyJobs', 'maxLightJobs')
    TABLE = {(8, 4): ((1, 1, 1), (1, 1, 1)),            # INSTALL.md's table: (GB, processors): on Linux, on Windows
             (12, 4): ((1, 1, 1), (1, 1, 1)),
             (16, 8): ((2, 1, 2), (1, 1, 2)),
             (20, 6): ((6, 1, 2), (4, 1, 2)),
             (32, 12): ((8, 2, 2), (8, 2, 2)),
             (64, 16): ((8, 2, 2), (8, 2, 2))}

    def test_suggest(self):
        for (gb, cpus), both in self.TABLE.items():
            for windows, want in zip((False, True), both):
                with self.subTest(gb=gb, cpus=cpus, windows=windows):
                    self.assertEqual(ops.suggest(gb, cpus, windows), dict(zip(self.KEYS, want)))
        cases = {(64, 4): (6, 1, 2),                    # 2 sessions more than processors, one heavy step under 8 of them
                 (30, 8): (8, 2, 2), (29, 8): (8, 1, 2), (64, 24): (8, 2, 4), (8, 64): (1, 1, 1)}
        for (gb, cpus), want in cases.items():
            with self.subTest(gb=gb, cpus=cpus):
                self.assertEqual(ops.suggest(gb, cpus), dict(zip(self.KEYS, want)))

    def test_the_install_page_has_the_same_table(self):
        with open(os.path.join(os.path.dirname(ops.__file__), '..', '..', 'docs', 'mapgen', 'INSTALL.md'), encoding='utf-8') as fh:
            page = fh.read()
        for (gb, cpus), (linux, windows) in self.TABLE.items():
            row = next(x for x in page.splitlines() if x.startswith(f'| {gb} GB, {cpus} |'))
            self.assertIn('| ' + ', '.join(map(str, linux)), row)
            if gb > 8:                                  # there: "the same, with other programs closed"
                self.assertIn('| ' + ', '.join(map(str, windows)) + ' |', row)

    def test_the_memory_counts_as_it_is_sold(self):
        """A computer sold with 32 GB says 31.3 or so: what the system keeps for itself is missing."""
        for says, sold in ((7.7, 8), (15.5, 16), (20.0, 20), (31.3, 32), (62.7, 63)):
            with self.subTest(says=says):
                rows = self.rows(total=says)
                self.assertIn(f'for {sold} GB and ', rows['suggested'][1])
                self.assertIn(f'{sold} GB, ', rows['memory'][1])

    def test_a_heavy_step_that_hardly_fits(self):
        with mock.patch.object(ops.os, 'cpu_count', return_value=4):
            for gb, windows, state in ((8, True, 'warning'), (8, False, 'warning'), (11, False, 'warning'), (12, True, 'warning'),
                                       (12, False, 'ok'), (13, True, 'warning'), (14, True, 'ok'), (16, True, 'ok')):
                with self.subTest(gb=gb, windows=windows):
                    got = ops._suggested(self.repo, float(gb), windows=windows)
                    self.assertEqual(got[0], state, got)
                    if state == 'warning':
                        self.assertIn(f'8 GB on a large outdoor map, which {"does not fit" if gb == 8 else "hardly fits"} beside '
                                      + ('Windows' if windows else 'the system'), got[1])
                        self.assertEqual('cities and dungeons only' in got[1], gb == 8)

    def test_suggested_says_what_is_set(self):
        self.settings(maxAgents=2)
        with mock.patch.object(ops.os, 'cpu_count', return_value=16):
            state, text = ops._suggested(self.repo, 64.0)
        self.assertEqual(state, 'ok')
        self.assertIn('maxAgents 8, maxHeavyJobs 2, maxLightJobs 2 (set: maxAgents 2,', text)
        self.assertEqual(ops._suggested(self.repo, None)[0], 'warning')


class Fresh(Base):
    def drawn(self):
        """A finished run: every output there, one low finding open, an editor's remark that cites a finding."""
        self.can('decorator', 2, **{'report.md': 'mine'})
        self.review(1, [MED, LOW])
        self.review(2, changes=FIXED)
        self.assertEqual(self.go()[0], 0, self.said)
        self.b.repo = self.root
        N.add_note(self.b, 'decorator', {'id': 'gate', 'by': 'owner', 'kind': 'note', 'text': 'keep it', 'why': 'mine',
                                         'refs': ['F001']})
        self.git('add', '-A', '--', 'zones')
        self.git('commit', '-q', '-m', 'note', env={**os.environ, **ME})

    def test_keeps_what_people_wrote(self):
        self.drawn()
        scratch = os.path.join(self.b.root, 'decor-in', 'scratch', 'build.py')
        os.makedirs(os.path.dirname(scratch), exist_ok=True)
        open(scratch, 'w').close()
        ids = [f['id'] for f in F.load(self.b)['findings']]
        text = '\n'.join(ops.fresh(self.b, 'owner', self.root))
        self.assertIn('withdrawn: F002', text)
        left = {os.path.relpath(os.path.join(d, n), self.b.zone) for d, _, ns in os.walk(self.b.zone) for n in ns}
        for gone in ('trim.json', 'drawing.svg', 'decor.svg', 'labels.json', 'map.svg', 'reports/decorator.md',
                     *(f'{r}.status.json' for r in N.NOTE_ROLES)):
            self.assertNotIn(gone, left)
        for kept in ('decorator.feedback.json', 'findings.json', 'frame.json', 'walkable.geojson'):
            self.assertIn(kept, left)
        doc = F.load(self.b)
        self.assertEqual([f['id'] for f in doc['findings']], ids)
        self.assertEqual([f['status'] for f in doc['findings']], ['fixed', 'withdrawn'])
        self.assertEqual(N.problems(self.b), [])                           # the note's F001 still resolves
        self.assertEqual(F.take_id(doc), 'F003')
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')           # committed, by the editor
        self.assertEqual(self.git('log', '-1', '--format=%an'), 'The Owner')
        self.assertIn(self.b.map, [archive.map_of(n, self.b.repo) for n in os.listdir(archive.archive_dir(self.b.repo))])
        self.assertFalse(os.path.exists(SN.path(self.b)))

    def test_the_next_run_starts_from_nothing(self):
        self.drawn()
        scratch = os.path.join(self.b.root, 'decor-in', 'scratch', 'build.py')
        os.makedirs(os.path.dirname(scratch), exist_ok=True)
        open(scratch, 'w').close()
        ops.fresh(self.b, 'owner', self.root)
        self.review(1, [MED], remarks={'decorator:gate': 'followed'})      # asked about again
        self.review(2, changes=[{'id': 'F003', 'status': 'fixed', 'why': 'drawn'}])
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran()[:4], ['surveyor1', 'cartographer1', 'decorator1', 'reviewer1'])
        self.assertFalse(os.path.exists(scratch))
        self.assertEqual([f['id'] for f in F.load(self.b)['findings']], ['F001', 'F002', 'F003'])
        self.assertEqual(R.record(self.b)['loops'][0]['loop'], 2)          # a number findings.json has not used

    def test_the_next_run_gets_nothing_of_the_old_agents(self):
        """No scratch, handoffs, answers or notes of theirs, in any sandbox or message; the editors' words are there."""
        for role in ('surveyor', 'cartographer', 'decorator'):
            out = {'report.md': f'OLDWORK {role} notes', 'handoff.json': json.dumps(
                [{'id': 'h', 'for': [r for r in ('cartographer', 'decorator', 'reviewer') if r != role], 'text': 'OLDWORK handoff'}])}
            for k in (1, 2):
                if role == 'decorator' or k == 1:
                    self.can(role, k, **out)
        self.can('decorator', 2, **{'report.md': 'OLDWORK', 'replies.json': json.dumps(
            [{'id': f'F00{i}', 'reply': 'fixed', 'text': 'OLDWORK answer'} for i in (1, 2)])})
        self.review(1, [MED, LOW, {**LOW, 'cell': 'G-5'}])
        self.review(2, changes=FIXED)
        self.assertEqual(self.go()[0], 0, self.said)
        self.b.repo = self.root
        doc = F.load(self.b)
        self.assertIn('OLDWORK answer', F.text(doc))
        F.person(doc, 'F003', 'Akaden', 'FINE as it is', status='accepted')
        F.save(self.b, doc)
        N.add_note(self.b, 'decorator', {'id': 'gate', 'by': 'owner', 'kind': 'note', 'text': 'KEEP it', 'why': 'mine'})
        self.git('add', '-A', '--', 'zones')
        self.git('commit', '-q', '-m', 'note', env={**os.environ, **ME})
        for r in ('surveyor', 'cartographer', 'decorator', 'reviewer'):
            p = os.path.join(sandbox.folder_of(self.b, r), 'scratch', 'old.py')
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, 'w') as fh:
                fh.write('OLDWORK')
        ops.fresh(self.b, 'owner', self.root)
        shutil.rmtree(self.canned.name)                                            # what the next agents leave
        os.makedirs(self.canned.name)
        self.can('surveyor', 1, **{'trim.json': TRIM})
        self.can('cartographer', 1, **{'drawing.svg': PX_DRAWING})
        self.can('decorator', 1, **{'decor.svg': DECOR, 'labels.json': LABELS})
        self.review(1, [], remarks={'decorator:gate': 'followed'})
        code, text = self.go()
        self.assertEqual(code, 0, text)
        found, words = [], set()
        for d, _, names in os.walk(self.b.root):
            if os.path.relpath(d, self.b.root).split(os.sep)[0] in ('review', 'pr'):
                continue                                                           # for people
            for n in names:
                with open(os.path.join(d, n), 'rb') as fh:
                    data = fh.read()
                found += [os.path.join(d, n)] if b'OLDWORK' in data else []
                words |= {w for w in (b'KEEP it', b'FINE as it is') if w in data}
        self.assertEqual(found, [])
        self.assertEqual(len(words), 2)
        with open(os.path.join(self.b.root, 'decor-in', 'brief.md')) as fh:
            brief = fh.read()
        self.assertIn('F003', brief)                                               # an editor ruled on it
        self.assertNotIn('F001', brief)                                            # fixed on a map that is gone
        self.assertIn('OLDWORK answer', F.text(F.load(self.b)))                    # the history itself is kept

    def test_stopped_part_way_it_goes_on(self):
        class Killed(BaseException):
            pass
        for k in range(99):
            n, done = [0], True

            def step(f):
                def g(*a, **kw):
                    n[0] += 1
                    if n[0] == k + 1:
                        raise Killed
                    return f(*a, **kw)
                return g
            self.tearDown()
            self.doCleanups()
            self.setUp()
            self.can('decorator', 2, **{'decor.svg': DECOR, 'labels.json': self.labels(('fountain', 400))})
            self.drawn()
            with mock.patch.object(os, 'remove', step(os.remove)), mock.patch.object(os, 'replace', step(os.replace)), \
                    mock.patch.object(shutil, 'rmtree', step(shutil.rmtree)), \
                    mock.patch.object(advance, '_git_write', step(advance._git_write)):
                try:
                    ops.fresh(self.b, 'owner', self.root)
                except Killed:
                    done = False
            if done:
                break
            ops.fresh(self.b, 'owner', self.root)
            self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '', k)
            self.assertEqual(ops._unexplained(self.b, self.root, ['zones']), [])
            self.assertFalse(os.path.exists(os.path.join(self.b.zone, 'drawing.svg')))
            self.assertFalse(os.path.exists(self.b.root))
            self.assertEqual(self.kept(), {'fountain': 400}, k)
            self.assertEqual([[h.get('fresh') for h in f['history']].count(True) for f in F.load(self.b)['findings']], [1, 1])
        self.assertGreater(k, 8)

    def test_a_crash_after_the_last_review_still_ends_and_is_swept(self):
        self.review(1, [MED])
        self.review(2, changes=[{'id': 'F001', 'status': 'fixed', 'why': 'drawn'}])
        real = sandbox._review_taken

        def late(bundle, asked, *a, **kw):
            if asked['review'] == 1:
                raise RuntimeError('late')
            return real(bundle, asked, *a, **kw)
        with mock.patch.object(sandbox, '_review_taken', late):
            self.assertEqual(self.go()[0], 0, self.said)
        self.b.repo = self.root
        self.assertNotIn('end', SN.last_run(self.b, 'reviewer'))
        with mock.patch.object(archive, 'merged', return_value=True):
            self.assertEqual(len(archive.sweep(self.root)), 1)

    def test_agent_in_by_hand_takes_the_run_off_ended(self):
        """So the sweep leaves it between two roles; `mapgen run` ends it again."""
        self.drawn()
        here = os.getcwd()
        self.addCleanup(os.chdir, here)
        os.chdir(self.root)
        with contextlib.redirect_stdout(io.StringIO()):
            cli.main(['agent-in', self.b.map, '--role', 'cartographer'])
            self.assertEqual(SN.load(self.b)['state'], 'build')
            cli.main(['agent-out', self.b.map, '--role', 'cartographer'])
        with mock.patch.object(archive, 'merged', return_value=True), self.assertLogs('mapgen', 'WARNING') as logs:
            self.assertEqual(archive.sweep(self.root), [])
        self.assertIn("its state is 'build', not ended", '\n'.join(logs.output))
        os.chdir(here)
        self.review(3, remarks={'decorator:gate': 'followed'})
        self.assertEqual(self.go()[0], 0, self.said)
        self.assertEqual(SN.load(self.b)['state'], 'ended')

    def labels(self, *names):
        """What a decorator may write: each (id, x) with all that a label can have."""
        return json.dumps({'units': 'px', 'labels': [
            {'id': i, 'type': 'place', 'anchor': {'map': [x, 300]}, 'label': {'text': i.title(), 'offset': [8, 0], 'align': 'left'}, 'room': 4,
             'leader': {'points': [[4, 0]]}, 'style': 'label.exit', 'note': 'gamemap: OLDWORK'} for i, x in names]})

    def kept(self, folder=None):
        """{id: x} of labels.before.json in the map's folder, or in the decorator's sandbox; None without one."""
        path = os.path.join(folder or self.b.zone, OL.FILE)
        if not os.path.exists(path):
            return None
        with open(path) as fh:
            return {x['id']: x['anchor']['map'][0] for x in json.load(fh)['labels']}

    def test_the_labels_places_stay(self):
        """Akaden, 2026-12-25: the decorator of the next run gets where the names stood, and nothing else; the run after that does not."""
        box = os.path.join(self.b.root, 'decor-in')
        self.can('decorator', 1, **{'decor.svg': DECOR, 'labels.json': self.labels(('fountain', 400), ('market', 600))})
        self.can('decorator', 2, **{'decor.svg': DECOR, 'labels.json': self.labels(('fountain', 400), ('market', 600))})
        self.drawn()
        self.assertIsNone(self.kept(box))
        self.assertIn(f'kept: {OL.FILE}', '\n'.join(ops.fresh(self.b, 'owner', self.root)))
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')
        with open(os.path.join(self.b.zone, OL.FILE)) as fh:
            doc = json.load(fh)
        self.assertEqual(doc, {'units': 'px', 'labels': [
            {'id': i, 'type': 'place', 'anchor': {'map': [x, 300]}, 'label': {'text': i.title(), 'offset': [8, 0], 'align': 'left'}}
            for i, x in (('fountain', 400), ('market', 600))]})
        ops.fresh(self.b, 'owner', self.root)                                       # no run between: they are not lost
        self.assertEqual(self.kept(), {'fountain': 400, 'market': 600})

        for k in (1, 2):
            self.can('decorator', k, **{'decor.svg': DECOR, 'labels.json': self.labels(('fountain', 700))})
        self.review(1, [MED], remarks={'decorator:gate': 'followed'})
        self.review(2, changes=[{'id': 'F003', 'status': 'fixed', 'why': 'drawn'}])
        self.assertEqual(self.go()[0], 0, self.said)
        self.assertEqual(self.ran().count('decorator2'), 1)
        self.assertEqual(self.kept(box), {'fountain': 400, 'market': 600})          # in the second round too
        with open(os.path.join(self.b.root, 'decor-in', 'MANIFEST.txt')) as fh:
            self.assertIn(OL.FILE, fh.read())
        self.assertFalse(os.path.exists(os.path.join(self.b.root, 'agent-in', OL.FILE)))
        self.assertIsNotNone(OL.for_decorator(self.b, SN.load(self.b)['started']))
        self.assertIsNone(OL.for_decorator(self.b, 'a later run'))                  # labels.json has them now
        ops.fresh(self.b, 'owner', self.root)
        self.assertEqual(self.kept(), {'fountain': 700})                            # of the newer map
        self.assertIsNotNone(OL.for_decorator(self.b))

    def test_an_edit_of_the_old_places_is_not_dropped(self):
        self.can('decorator', 2, **{'decor.svg': DECOR, 'labels.json': self.labels(('fountain', 400))})
        self.drawn()
        with open(os.path.join(self.b.zone, OL.FILE), 'w') as fh:
            fh.write('{"labels": []}')
        with self.assertRaisesRegex(SystemExit, OL.FILE):
            ops.fresh(self.b, 'owner', self.root)

    def test_labels_nobody_can_read_stop_no_fresh(self):
        self.drawn()
        with open(os.path.join(self.b.zone, 'labels.json'), 'w') as fh:
            fh.write('<<<<<<<')
        self.git('add', '-A', '--', 'zones')
        self.git('commit', '-q', '-m', 'broken', env={**os.environ, **ME})
        self.assertIn('places are not kept', '\n'.join(ops.fresh(self.b, 'owner', self.root)))
        self.assertIsNone(self.kept())

    def test_hand_work_stays(self):
        """What the editors drew in map.svg is in no other file: compose carries it over from there."""
        path = os.path.join(self.b.zone, 'map.svg')
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape">'
               '<g id="buildings" inkscape:groupmode="layer"><g id="buildings.art">%s</g></g></svg>')
        for drawn, stays in (('<path id="p" d="M0,0 L9,9"/>', True), ('', False)):
            with open(path, 'w') as fh:
                fh.write(svg % drawn)
            self.git('add', '-A', '--', 'zones')
            self.git('commit', '-q', '-m', 'hand work', env={**os.environ, **ME})
            text = '\n'.join(ops.fresh(self.b, 'owner', self.root))
            self.assertEqual((os.path.exists(path), 'buildings.art' in text), (stays, stays))

    def test_refuses_and_changes_nothing(self):
        self.drawn()
        with mock.patch.object(U, 'working', return_value='decorator'), self.assertRaisesRegex(SystemExit, 'at work'):
            ops.fresh(self.b, 'owner', self.root)
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'a') as fh:
            fh.write('<!-- by hand -->')
        with self.assertRaisesRegex(SystemExit, 'commit or restore'):
            ops.fresh(self.b, 'owner', self.root)
        self.assertTrue(os.path.exists(os.path.join(self.b.zone, 'decor.svg')) and os.path.exists(SN.path(self.b)))
        self.git('checkout', '--', 'zones')
        with open(F.path(self.b), 'r+') as fh:                              # somebody's edit, not a withdrawal
            text = fh.read().replace('"title": "', '"title": "X ')
            fh.seek(0)
            fh.write(text)
        with self.assertRaisesRegex(SystemExit, 'findings.json'):
            ops.fresh(self.b, 'owner', self.root)
        self.git('checkout', '--', 'zones')
        self.b.log('agent-in', 0, role='decorator')                         # started by hand, never finished
        with self.assertRaisesRegex(SystemExit, 'has not finished'):
            ops.fresh(self.b, 'owner', self.root)
        ops.fresh(self.b, 'owner', self.root, force=True)


if __name__ == '__main__':
    unittest.main()
