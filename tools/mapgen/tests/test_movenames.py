"""`mapgen move-names`: a computer's runs, caches and archives get the names with the game's map numbers (movenames.py)."""
import contextlib
import io
import json
import os
import re
import shutil
import tarfile
import tempfile
import unittest
import unittest.mock

from tools.mapgen import archive as A, movenames as M, run as U, sandbox as S, session as SN, ui, zonefile as Z
from tools.mapgen.bundle import Bundle

ZONES = {238: [(1, 1), (2, 2)], 239: [(0, 1)], 9: [(8, 16), (9, 16), (1, 1)]}


def tree(folder):
    """{path: bytes} of a folder's files."""
    out = {}
    for d, _, names in os.walk(folder):
        for n in names:
            with open(os.path.join(d, n), 'rb') as fh:
                out[os.path.relpath(os.path.join(d, n), folder).replace(os.sep, '/')] = fh.read()
    return out


class Base(unittest.TestCase):
    def setUp(self):
        self.repo = os.path.realpath(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.repo)
        self.work, self.home = os.path.join(self.repo, 'work'), os.path.join(self.repo, 'claude')
        self.put('local.settings.json', json.dumps({'workDir': 'work', 'heavyLock': os.path.join(self.repo, 'heavy.lock')}))
        for zone, maps in ZONES.items():
            self.put(f'zones/{zone}/zone.json', json.dumps({'format': Z.FORMAT, 'zone': zone, 'maps': [
                {'id': i, 'remapster': n, 'image': f'{zone}_{n}.png'} for i, n in maps]}))
        env = unittest.mock.patch.dict(os.environ, {'CLAUDE_CONFIG_DIR': self.home})
        env.start()
        self.addCleanup(env.stop)

    def put(self, rel, text='x'):
        p = os.path.join(self.repo, *rel.split('/'))
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(text)
        return p

    def archive(self, name, top):
        p = self.put(f'work/archive/{name}')
        with tarfile.open(p, 'w:xz') as tf:
            for arc, data in ((f'{top}/run.json', b'{"state": "ended"}'), (f'{top}/decor-in/scratch/a.py', b'mine')):
                info = tarfile.TarInfo(arc)
                info.size = len(data)
                tf.addfile(info, io.BytesIO(data))

    def folders(self):
        self.put('work/runs/239/map1/log.txt', 'a log')
        self.put('work/runs/238/map2/log.txt', 'another')
        self.put('work/cache/239/map1/scene.pkl', 'scene')
        self.put('work/cache/9/map16/scene.pkl', 'shared')
        self.archive('2026-12-16-238-map1.tar.xz', '238/map1')
        self.archive('2026-12-16-238-map1-2.tar.xz', '238/map1')
        self.archive('2026-12-16-239-map1-by-hand.tar.xz', '239/map1')

    def go(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = M.main(list(args), self.repo)
        return code, out.getvalue()


class Move(Base):
    def test_shown_first_then_done_then_nothing_left(self):
        self.folders()
        before = tree(self.work)
        code, said = self.go()
        self.assertEqual((code, tree(self.work)), (0, before))
        for line in ('runs: runs/239/map1 becomes runs/239/0', 'runs: runs/238/map2 becomes runs/238/2',
                     'cache: cache/9/map16 becomes cache/9/8',
                     'archive: archive/2026-12-16-238-map1-2.tar.xz becomes archive/2026-12-16-238-1-2.tar.xz', 'nothing changed'):
            self.assertIn(line, said)
        self.assertEqual(self.go('--go')[0], 0)
        after = tree(self.work)
        want = {re.sub(r'(238[/-])map', r'\1', k).replace('239/map1', '239/0').replace('239-map1', '239-0')
                .replace('9/map16', '9/8'): v for k, v in before.items()}
        self.assertEqual({k: v for k, v in after.items() if k in want}, want)          # every file, byte for byte
        self.assertEqual({k for k in after if k not in want} - {'archive/archive.log', 'archive/.lock'}, set())
        self.assertIn('nothing to rename', self.go('--go')[1])
        self.assertEqual(Bundle('239', self.repo).root, os.path.join(self.work, 'runs', '239', '0'))

    def test_a_stop_half_way_and_again(self):
        self.folders()
        want, real, n = len(tree(self.work)), os.rename, []

        def rename(a, b):
            n.append(a)
            if len(n) == 3:
                raise KeyboardInterrupt
            real(a, b)
        with unittest.mock.patch('os.rename', rename), self.assertRaises(KeyboardInterrupt):
            self.go('--go')
        self.assertTrue(M.plan(self.repo)[0])
        self.assertEqual(self.go('--go')[0], 0)
        self.assertEqual(M.plan(self.repo), ([], []))
        self.assertEqual(len([k for k in tree(self.work) if k not in ('archive/archive.log', 'archive/.lock')]), want)

    def test_a_taken_name_and_an_unknown_map_stay(self):
        self.put('work/runs/239/map1/log.txt', 'old')
        self.put('work/runs/239/0/log.txt', 'new')
        self.put('work/runs/238/map7/log.txt', 'whose')
        before = tree(self.work)
        code, said = self.go('--go')
        self.assertEqual((code, {k: v for k, v in tree(self.work).items() if k in before}), (1, before))
        self.assertIn('is there already', said)
        self.assertIn("no map of the game for Remapster's map 7", said)

    def test_refused_while_something_is_at_work(self):
        self.folders()
        before = tree(self.work)
        for lock in (os.path.join(self.work, 'runs', '239', 'map1', 'run.lock'), os.path.join(self.repo, 'heavy.lock'),
                     os.path.join(self.work, 'archive', '.lock')):
            with U._flock(lock):
                code, said = self.go('--go')
                self.assertEqual(code, 1, said)
                self.assertIn('nothing changed, something is at work there', said)
                self.assertIn('--go would refuse now', self.go()[1])
            os.remove(lock)
        self.assertEqual({k: v for k, v in tree(self.work).items() if k in before}, before)
        self.assertEqual(self.go('--go')[0], 0)

    def test_an_agent_that_has_not_finished(self):
        root = os.path.join(self.work, 'runs', '239', 'map1')
        b = M._at('239/0', root, self.repo)
        SN.save(b, {**SN.load(b), 'roles': {'cartographer': {'runs': [{'round': 1, 'started': '2026-12-20T10:00:00'}]}}})
        code, said = self.go('--go')
        self.assertEqual((code, os.path.isdir(root)), (1, True), said)
        self.assertIn('--force', said)
        self.assertEqual(self.go('--go', '--force')[0], 0)
        self.assertTrue(os.path.isdir(os.path.join(self.work, 'runs', '239', '0')))

    def test_the_run_knows_its_new_place(self):
        """Its sessions can go on, and mg's own files in a sandbox do not read as the agent's changes."""
        old, new = (os.path.join(self.work, 'runs', '239', x) for x in ('map1', '0'))
        b, folder = M._at('239/0', old, self.repo), os.path.join(old, 'agent-in')
        SN.save(b, {**SN.load(b), 'map': '239', 'state': 'ended', 'roles': {'cartographer': {'session': 's1', 'cwd': folder}}})
        at = self.put(f'claude/projects/{M._slug(folder)}/s1.jsonl', '{}\n')
        self.put(f'claude/projects/{M._slug(folder)}/s1/subagents/a.jsonl', '{}\n')
        rows = []
        for name in ('mg', S.START, 'frame.json'):
            p = self.put(f'work/runs/239/map1/agent-in/{name}', f'cd {folder}/out {old}2\n')
            os.chmod(p, 0o444)
            rows.append(f'{S.sha(p)}  {os.path.getsize(p)}  {name}')
        self.put('work/runs/239/map1/agent-in/MANIFEST.txt', '# role: cartographer\n' + '\n'.join(rows) + '\n')
        self.assertEqual(U.transcript('s1'), at)
        self.assertEqual(self.go('--go')[0], 0)
        now = Bundle('239', self.repo)
        doc = SN.load(now)
        role = doc['roles']['cartographer']
        self.assertEqual((now.root, doc['map'], role['cwd']), (new, '239/0', os.path.join(new, 'agent-in')))
        self.assertEqual(os.path.basename(os.path.dirname(U.transcript('s1'))), M._slug(role['cwd']))
        self.assertEqual(role['transcript'], U.transcript('s1'))
        self.assertFalse(os.path.exists(at))
        self.assertTrue(os.path.exists(os.path.join(os.path.dirname(U.transcript('s1')), 's1', 'subagents', 'a.jsonl')))
        got = tree(os.path.join(new, 'agent-in'))
        for name in ('mg', S.START):
            self.assertEqual(got[name].decode(), f'cd {new}/agent-in/out {old}2\n')
            self.assertIn(f'{S.sha(os.path.join(new, "agent-in", name))}  {len(got[name])}  {name}', got['MANIFEST.txt'].decode())
            self.assertIn(S.sha(os.path.join(new, 'agent-in', name)), SN.refresh_state(now, 'cartographer')['placed'][name])
        self.assertIn(rows[2], got['MANIFEST.txt'].decode())                 # not one of mg's: as it was
        self.assertIn(old, got['frame.json'].decode())

    def test_a_cache_stays_up_to_date(self):
        """The records of made.py name frame.json by its hash, and its map's name changed."""
        now, was = '{\n "map": "239/0",\n "zone": 239\n}\n', '{\n "map": "239",\n "zone": 239\n}\n'
        self.put('zones/239/0/frame.json', now)
        self.put('work/cache/239/map1/made/refs.json', json.dumps({'inputs': {'frame.json': S.blob_of(was.encode()), 'x': 'y'}, 'of': {'levels': [1]}}))
        self.assertEqual(self.go('--go')[0], 0)
        got = json.loads(tree(self.work)['cache/239/0/made/refs.json'])
        self.assertEqual(got, {'inputs': {'frame.json': S.blob_of(now.encode()), 'x': 'y'}, 'of': {'levels': [1]}})


class OldArchives(Base):
    """An archive from before opens under both names: its file's, and the folder in it."""

    def test_the_next_run_and_the_page(self):
        b = Bundle('238/1', self.repo)
        self.archive('2026-12-16-238-map1.tar.xz', '238/map1')
        self.archive('2026-12-15-238-1.tar.xz', '238/1')
        for name in ('2026-12-16-238-map1.tar.xz', '2026-12-16-238-1.tar.xz'):       # as it was, then moved
            self.assertEqual((A.map_of(name, self.repo), os.path.basename(A.last_archive(b))), ('238/1', name))
            self.assertEqual(A.seed_scratch(b, 'decor-in', os.path.join(self.work, name)), 1)
            shutil.rmtree(os.path.join(b.root), ignore_errors=True)
            self.assertEqual(ui.extract(self.repo, name), b.root)
            self.assertEqual(sorted(tree(b.root)), ['decor-in/scratch/a.py', 'run.json'])
            shutil.rmtree(b.root)
            if 'map1' in name:
                self.assertEqual(self.go('--go')[0], 0)
