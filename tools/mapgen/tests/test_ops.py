"""`mapgen doctor` and `mapgen fresh` (ops.py, tooling plan B.7)."""
import json
import os
import subprocess
import tempfile
import unittest
from unittest import mock

from tools.mapgen import archive, findings as F, notes as N, ops, review as R, run as U, session as SN
from tools.mapgen.tests.test_advance import ME
from tools.mapgen.tests.test_run import FIXED, LOW, MED, Base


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
                         {'settings': 'missing', 'FFXI': 'missing', 'owner': 'missing', 'claude': 'warning',
                          'rsvg-convert': 'missing', 'Recast': 'missing', 'memory': 'warning'})
        self.assertIn('build-recast', rows['Recast'][1])
        self.assertIn('3.2 GB free', rows['memory'][1])

    def test_all_there(self):
        self.settings(workDir='work', ffxi_dir=self.repo, ownerName='The Owner', ownerEmail='owner@example.org')
        path = os.path.join(self.repo, 'build', 'third_party', 'bin', 'bake')
        os.makedirs(os.path.dirname(path))
        open(path, 'w').close()
        with mock.patch('tools.mapgen.bake.BAKE_BIN', os.path.join('build', 'third_party', 'bin', 'bake')):
            rows = self.rows()
            self.assertEqual({v[0] for v in rows.values()}, {'ok'}, rows)
            self.assertNotIn('example.org', str(rows))
            os.utime(path, (1, 1))
            self.assertEqual(self.rows()['Recast'][0], 'warning')           # built again by the next bake

    def test_settings_that_do_not_parse(self):
        with open(os.path.join(self.repo, 'local.settings.json'), 'w') as fh:
            fh.write('{"workDir": ')
        self.assertEqual(self.rows()['settings'][0], 'missing')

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
        """A finished run: every output there, one low finding open, a person's note that cites a finding."""
        self.can('decorator', 2, **{'notes.md': 'mine'})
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
        for gone in ('trim.json', 'drawing.svg', 'decor.svg', 'labels.json', 'map.svg', 'notes/decorator.md',
                     *(f'{r}.status.json' for r in N.NOTE_ROLES)):
            self.assertNotIn(gone, left)
        for kept in ('decorator.notes.json', 'findings.json', 'frame.json', 'walkable.geojson'):
            self.assertIn(kept, left)
        doc = F.load(self.b)
        self.assertEqual([f['id'] for f in doc['findings']], ids)
        self.assertEqual([f['status'] for f in doc['findings']], ['fixed', 'withdrawn'])
        self.assertEqual(N.problems(self.b), [])                           # the note's F001 still resolves
        self.assertEqual(F.take_id(doc), 'F003')
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')           # committed, by the owner
        self.assertEqual(self.git('log', '-1', '--format=%an'), 'The Owner')
        self.assertIsNotNone(archive.last_archive(self.b))
        self.assertFalse(os.path.exists(SN.path(self.b)))

    def test_the_next_run_starts_from_nothing(self):
        self.drawn()
        scratch = os.path.join(self.b.root, 'decor-in', 'scratch', 'build.py')
        os.makedirs(os.path.dirname(scratch), exist_ok=True)
        open(scratch, 'w').close()
        ops.fresh(self.b, 'owner', self.root)
        self.review(1, [MED], notes={'decorator:gate': 'followed'})      # asked about again
        self.review(2, changes=[{'id': 'F003', 'status': 'fixed', 'why': 'drawn'}])
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran()[:4], ['surveyor1', 'cartographer1', 'decorator1', 'reviewer1'])
        self.assertFalse(os.path.exists(scratch))
        self.assertEqual([f['id'] for f in F.load(self.b)['findings']], ['F001', 'F002', 'F003'])
        self.assertEqual(R.record(self.b)['loops'][0]['loop'], 2)          # a number findings.json has not used

    def test_hand_work_stays(self):
        """What people drew in map.svg is in no other file: compose carries it over from there."""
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


if __name__ == '__main__':
    unittest.main()
