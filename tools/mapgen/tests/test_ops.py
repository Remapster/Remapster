"""`mapgen doctor` and `mapgen fresh` (ops.py, tooling plan B.7)."""
import contextlib
import io
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from unittest import mock

from tools.mapgen import advance, archive, cli, findings as F, notes as N, ops, review as R, run as U, sandbox, session as SN
from tools.mapgen.tests.test_advance import ME
from tools.mapgen.tests.test_run import DECOR, FIXED, LABELS, LOW, MED, TRIM, Base
from tools.mapgen.tests.test_sandbox import PX_DRAWING


class Doctor(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.repo = d.name
        subprocess.run(['git', '-C', self.repo, 'init', '-q'], check=True)
        env = mock.patch.dict(os.environ, {'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_CONFIG_SYSTEM': os.devnull})
        env.start()
        self.addCleanup(env.stop)
        os.environ.pop('FFXI_DIR', None)

    def settings(self, **kw):
        with open(os.path.join(self.repo, 'local.settings.json'), 'w') as fh:
            json.dump(kw, fh)

    def rows(self, which=lambda c: f'/bin/{c}', said=(True, '1.0'), gb=20.0, **kw):
        with mock.patch.object(ops.shutil, 'which', which), mock.patch.object(ops, 'free_gb', return_value=gb), \
                mock.patch.object(ops, '_said', side_effect=said if isinstance(said, list) else None, return_value=said):
            return {name: (state, text) for name, state, text in ops.doctor(self.repo, **kw)}

    def test_nothing_set_up(self):
        rows = self.rows(which=lambda c: None, gb=3.2)
        self.assertEqual({k: v[0] for k, v in rows.items()},
                         {'settings': 'missing', 'config': 'ok', 'FFXI': 'missing', 'commits': 'missing', 'history': 'warning',
                          'git': 'warning',
                          'claude': 'warning', 'rsvg-convert': 'missing', 'Recast': 'missing', 'memory': 'warning'})
        self.assertIn('build-recast', rows['Recast'][1])
        self.assertIn('3.2 GB free', rows['memory'][1])

    def test_all_there(self):
        self.settings(workDir='work', ffxi_dir=self.repo, editorName='The Owner', editorEmail='owner@example.org',
                      editor='Akaden')
        path = os.path.join(self.repo, 'build', 'third_party', 'bin', 'bake')
        os.makedirs(os.path.dirname(path))
        open(path, 'w').close()
        with mock.patch('tools.mapgen.bake.BAKE_BIN', os.path.join('build', 'third_party', 'bin', 'bake')):
            self.assertIn('no name and email', self.rows()['git'][1])
            for key, value in (('name', 'The Owner'), ('email', 'other@example.org')):
                subprocess.run(['git', '-C', self.repo, 'config', f'user.{key}', value], check=True)
            self.assertEqual(self.rows()['git'][0], 'warning')
            subprocess.run(['git', '-C', self.repo, 'config', 'user.email', 'owner@example.org'], check=True)
            rows = self.rows()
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
        self.assertEqual(self.rows()['settings'][0], 'missing')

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
                with contextlib.redirect_stdout(io.StringIO()) as out, \
                        mock.patch.object(ops, '_said', return_value=(True, '1.0')):
                    self.assertEqual(cli.main(['doctor']), 1)
                self.assertEqual(sorted(os.listdir(self.repo)), before)
                state = 'ok' if text == '{"workDir": "work"}' else 'missing'
                self.assertRegex(out.getvalue(), rf'(?m)^{state} +settings: ')
                self.assertIn('memory: ', out.getvalue())

    def test_a_worktree_names_the_file_to_copy(self):
        self.settings(workDir='work')
        subprocess.run(['git', '-C', self.repo, 'commit', '-q', '--allow-empty', '-m', 'x'], check=True,
                       env={**os.environ, **ME})
        tree = os.path.join(self.repo, 'tree')
        subprocess.run(['git', '-C', self.repo, 'worktree', 'add', '-q', '--detach', tree], check=True)
        self.assertIn('cp ' + os.path.join(os.path.realpath(self.repo), 'local.settings.json'), ops._settings(tree)[1])

    def test_smoke(self):
        self.settings()
        good, bad = json.dumps({'result': 'ok', 'is_error': False}), json.dumps({'result': 'Not logged in', 'is_error': True})
        self.assertEqual(self.rows(said=[(True, '1.0'), (True, good)], smoke=True)['claude'], ('ok', 'a session answers'))
        for answer in ((True, bad), (False, bad)):
            state, text = self.rows(said=[(True, '1.0'), answer], smoke=True)['claude']
            self.assertEqual(state, 'missing')
            self.assertIn('Not logged in', text)

    def test_free_memory(self):
        p = os.path.join(self.repo, 'meminfo')
        with open(p, 'w') as fh:
            fh.write('MemTotal: 64 kB\nMemAvailable:   9765625 kB\n')
        self.assertEqual(ops.free_gb(p), 10.0)
        self.assertIsNone(ops.free_gb(p + 'x'))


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
        self.assertIsNotNone(archive.last_archive(self.b))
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
