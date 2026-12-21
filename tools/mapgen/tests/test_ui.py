"""`mapgen ui` (ui.py): the guard on what it serves, its JSON, the findings per review round, the extract of an archived
run, and advance.keep_map's copies of the map for its filmstrip."""
import http.client
import io
import json
import os
import shutil
import tarfile
import tempfile
import threading
import unittest
import unittest.mock

from tools.mapgen import advance as A, archive as AR, session as SN, ui
from tools.mapgen.bundle import Bundle

MAP = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="10" height="10"/></svg>\n'


def put(path, text='x'):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(text)


def history(*steps):
    """A finding's history from (round, status) pairs, the reviewer's."""
    return [{'loop': 1, 'round': k, 'by': 'reviewer', 'status': s, 'text': '.'} for k, s in steps]


class Base(unittest.TestCase):
    """A checkout whose work root holds one run of map 900, with a map copy, a cache and an archive folder; and the
    server's list naming it."""
    def setUp(self):
        self.repo = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.repo)
        put(os.path.join(self.repo, 'local.settings.json'), json.dumps({'workDir': 'work'}))
        self.b = Bundle('900', self.repo)
        doc = SN.load(self.b)
        doc.update(state='build', repo=self.repo, maps=[{'file': 'maps/001.svg', 'commit': 'abc1234', 'what': 'compose',
                                                         'at': '2026-12-20T10:00:00'}],
                   steps=[{'step': 'data', 'start': '2026-12-20T09:00:00', 's': 60.0, 'ok': True},
                          {'step': 'lock wait', 'role': 'surveyor', 'start': '2026-12-20T09:01:00', 's': 5.0}],
                   roles={'surveyor': {'session': 's1', 'runs': [
                       {'round': 1, 'why': 'build', 'start': '2026-12-20T09:02:00', 'end': '2026-12-20T09:12:00',
                        'wall_s': 600, 'cost_usd': 1.5, 'num_turns': 30, 'launched': 'claude-p'}]}})
        SN.save(self.b, doc)
        put(os.path.join(self.b.root, 'maps', '001.svg'), MAP)
        put(os.path.join(self.b.root, 'survey-in', 'out', 'trim.json'), '{}')
        put(os.path.join(self.b.cache, 'texturemap.L0.webp'))
        put(os.path.join(self.b.cache, 'ref', 'art.png'))
        put(os.path.join(self.b.zone, 'heightmap.L0.webp'))
        put(os.path.join(self.b.zone, 'findings.json'), json.dumps({'findings': [
            {'id': 'F001', 'agent': 'cartographer', 'severity': 'med', 'status': 'fixed', 'title': 'a wall',
             'history': history((1, 'open'), (2, 'fixed'), (3, 'open'), (4, 'fixed'))},
            {'id': 'F002', 'agent': 'decorator', 'severity': 'low', 'status': 'open', 'title': 'a label',
             'history': history((2, 'open'))}],
            'rounds': [{'loop': 1, 'round': k, 'summary': f'review {k}'} for k in (1, 2, 3, 4)]}))
        self.listed = os.path.join(self.repo, 'ui.repos')
        put(self.listed, f'{self.repo}\n{self.repo}/gone\n')
        self.w = next(iter(ui.roots(self.listed)))


class Guard(Base):
    def test_a_run_file_is_served(self):
        self.assertEqual(ui.resolve(self.b.root, 'maps/001.svg'), os.path.realpath(os.path.join(self.b.root, 'maps', '001.svg')))

    def test_img_maps_is_refused(self):
        put(os.path.join(self.b.root, 'img', 'maps', '900.svg'), MAP)
        self.assertIsNone(ui.resolve(self.b.root, 'img/maps/900.svg'))
        self.assertIsNone(ui.resolve(self.b.root, 'IMG/Maps/900.svg'))

    def test_ref_art_png_is_refused(self):
        self.assertIsNone(ui.resolve(self.b.cache, 'ref/art.png'))
        put(os.path.join(self.b.cache, 'extract', 'art.png'))
        self.assertIsNone(ui.resolve(self.b.cache, 'extract/art.png'))

    def test_dot_dot_is_refused(self):
        self.assertIsNone(ui.resolve(os.path.join(self.b.root, 'maps'), '../maps/001.svg'))
        self.assertIsNone(ui.resolve(self.b.root, 'maps/../maps/001.svg'))
        self.assertIsNone(ui.resolve(self.b.root, '/etc/passwd.txt'))
        self.assertIsNone(ui.resolve(self.b.root, 'maps//001.svg'))

    def test_a_link_out_of_the_folder_is_refused(self):
        put(os.path.join(self.repo, 'img', 'maps', '900.png'))
        os.symlink(os.path.join(self.repo, 'img', 'maps', '900.png'), os.path.join(self.b.root, 'game.png'))
        os.symlink(os.path.join(self.repo, 'local.settings.json'), os.path.join(self.b.root, 'settings.json'))
        self.assertIsNone(ui.resolve(self.b.root, 'game.png'))
        self.assertIsNone(ui.resolve(self.b.root, 'settings.json'))

    def test_other_types_are_refused(self):
        put(os.path.join(self.b.root, 'sessions', 'x.jsonl'), '{}')
        self.assertIsNone(ui.resolve(self.b.root, 'sessions/x.jsonl'))

    def test_only_the_three_areas(self):
        self.assertTrue(ui.file_path(self.listed, self.w, '900', 'zones', 'findings.json'))
        self.assertTrue(ui.file_path(self.listed, self.w, '900', 'cache', 'texturemap.L0.webp'))
        self.assertIsNone(ui.file_path(self.listed, self.w, '900', 'repo', 'local.settings.json'))
        self.assertIsNone(ui.file_path(self.listed, 'deadbeef', '900', 'run', 'maps/001.svg'))
        self.assertIsNone(ui.file_path(self.listed, self.w, '../900', 'run', 'maps/001.svg'))


class Json(Base):
    def test_the_runs(self):
        got = ui.runs_json(self.listed)
        self.assertEqual([(r['map'], r['key'], r['state'], r['working']) for r in got['runs']], [('900_1', '900', 'build', False)])
        self.assertEqual(got['roots'], {self.w: os.path.realpath(os.path.join(self.repo, 'work'))})

    def test_a_run(self):
        got = ui.run_json(self.listed, self.w, '900')
        self.assertEqual([f['commit'] for f in got['frames']], ['abc1234'])
        self.assertEqual(list(got['under']['texture']), ['L0'])
        self.assertEqual(list(got['under']['height']), ['L0'])
        self.assertEqual([(x['lane'], x['label']) for x in got['timeline']],
                         [('data', 'data'), ('mg', 'lock wait (surveyor)'), ('surveyor', 'r1')])
        self.assertEqual(got['timeline'][2]['cost'], 1.5)
        self.assertEqual([x['s'] for x in got['lock_waits']], [5.0])
        self.assertEqual(got['findings']['counts'], {'open': 1, 'fixed': 1})
        self.assertEqual([g['group'] for g in got['artifacts']], ['survey-in/out'])

    def test_a_run_that_is_not_there(self):
        with self.assertRaises(LookupError):
            ui.run_json(self.listed, self.w, '901')
        with self.assertRaises(LookupError):                    # a work root whose checkout went
            ui.run_json(self.listed, 'deadbeef', '900')

    def test_findings_per_round(self):
        with open(os.path.join(self.b.zone, 'findings.json')) as fh:
            got = ui.finding_rounds(json.load(fh))
        self.assertEqual([(r['round'], r['raised'], r['closed'], r['reopened'], r['open']) for r in got],
                         [(1, ['F001'], [], [], 1), (2, ['F002'], ['F001'], [], 1), (3, [], [], ['F001'], 2),
                          (4, [], ['F001'], [], 1)])

    def test_tool_calls_of_a_transcript(self):
        path = os.path.join(self.repo, 't.jsonl')
        lines = [{'type': 'assistant', 'timestamp': f'T{i}', 'message': {'content': [
            {'type': 'text', 'text': f'step {i}'},
            {'type': 'tool_use', 'name': 'Read', 'input': {'file_path': f'/sb/views/{i}.png'}}]}} for i in range(12)]
        put(path, '\n'.join(json.dumps(x) for x in lines) + '\nnot json\n{"type": "user"}\n')
        got, said = ui.calls(path, '/sb')
        self.assertEqual([c['what'] for c in got], [f'views/{i}.png' for i in range(4, 12)])
        self.assertEqual(said, 'step 11')


class Server(Base):
    """The endpoints, through a server on a free port."""
    def setUp(self):
        super().setUp()
        self.server = ui.Server(('127.0.0.1', 0), self.listed)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)

    def get(self, path, method='GET', body=None, headers=None):
        c = http.client.HTTPConnection('127.0.0.1', self.server.server_address[1], timeout=10)
        c.request(method, path, body=body, headers=headers or {})
        r = c.getresponse()
        data = r.read()
        c.close()
        return r.status, data

    def test_the_page_and_the_json(self):
        self.assertEqual(self.get('/')[0], 200)
        code, data = self.get('/api/runs')
        self.assertEqual((code, json.loads(data)['runs'][0]['key']), (200, '900'))
        code, data = self.get(f'/api/run?w={self.w}&map=900')
        self.assertEqual((code, json.loads(data)['frames'][0]['commit']), (200, 'abc1234'))
        self.assertEqual(self.get(f'/api/run?w={self.w}&map=901')[0], 404)

    def test_files(self):
        self.assertEqual(self.get(f'/file?w={self.w}&map=900&area=run&path=maps/001.svg'), (200, MAP.encode()))
        for path in ('ref/art.png', '..%2Fwork%2Fcache%2F900%2Fmap1%2Fref%2Fart.png', 'img/maps/900.png'):
            self.assertEqual(self.get(f'/file?w={self.w}&map=900&area=cache&path={path}')[0], 404, path)
        self.assertEqual(self.get(f'/file?w={self.w}&map=900&area=run&path=..%2F..%2F..%2F..%2Flocal.settings.json')[0], 404)

    def test_it_stops_once_no_run_is_at_work(self):
        busy = [True]
        with unittest.mock.patch('tools.mapgen.ui.at_work', side_effect=lambda b: busy[0]):
            t = threading.Thread(target=ui.watch, args=(self.server, self.listed), kwargs={'idle': 0.1, 'every': 0.01})
            t.start()
            t.join(0.3)
            self.assertTrue(t.is_alive())                       # a run at work keeps it up
            busy[0] = False
            t.join(2)
            self.assertFalse(t.is_alive())                      # and it stopped the server

    def test_a_post_needs_the_header(self):
        self.assertEqual(self.get('/api/extract', 'POST', json.dumps({'w': self.w, 'name': 'x'}))[0], 404)
        self.assertEqual(self.get('/api/extract', 'POST', json.dumps({'w': self.w, 'name': 'x'}), {ui.HEADER: '1'})[0], 409)


class Extract(Base):
    def archive(self, name='2026-12-19-900-map1.tar.xz'):
        path = os.path.join(AR.archive_dir(self.repo), name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with tarfile.open(path, 'w:xz') as tf:
            for arc, data in (('900/map1/run.json', b'{"state": "ended"}'), ('900/map1/ref/art.png', b'art'),
                              ('900/map1/agent-in/out/art.webp', b'art'), ('900/map1/../evil.txt', b'evil'),
                              ('900/map1/img/maps/900.png', b'art'), ('900/map1/maps/001.svg', MAP.encode())):
                info = tarfile.TarInfo(arc)
                info.size = len(data)
                tf.addfile(info, io.BytesIO(data))
        return name

    def test_an_archive_comes_back_without_the_art(self):
        name = self.archive()
        shutil.rmtree(self.b.root)
        self.assertEqual(ui.runs_json(self.listed)['archived'][0]['restorable'], True)
        root = ui.extract(self.repo, name)
        self.assertEqual(root, self.b.root)
        found = sorted(os.path.relpath(os.path.join(d, n), root) for d, _, ns in os.walk(root) for n in ns)
        self.assertEqual(found, ['maps/001.svg', 'run.json'])
        self.assertFalse(os.path.exists(os.path.join(self.repo, 'work', 'runs', '900', 'evil.txt')))

    def test_refused_while_the_map_has_a_run(self):
        name = self.archive()
        self.assertEqual(ui.runs_json(self.listed)['archived'][0]['restorable'], False)
        with self.assertRaises(FileExistsError):
            ui.extract(self.repo, name)

    def test_only_an_archive_by_its_name(self):
        for name in ('../work/runs/900/map1/run.json', 'x.tar.xz', '2026-12-19-900-map1.tar.xz'):
            with self.assertRaises(LookupError):
                ui.extract(self.repo, name)


class Locks(Base):
    def test_a_lock_held_and_let_go(self):
        import fcntl
        path = os.path.join(self.b.root, 'run.lock')
        with open(path, 'a') as fh:
            fcntl.flock(fh, fcntl.LOCK_EX)
            self.assertTrue(ui.lock_held(path) or not os.path.exists('/proc/locks'))
            fcntl.flock(fh, fcntl.LOCK_UN)
        self.assertFalse(ui.lock_held(path))

    def test_the_url_of_the_server_holding_the_lock(self):
        import fcntl
        lock = os.path.join(self.repo, 'ui.lock')
        self.assertIsNone(ui.url(lock))
        with open(lock, 'a+') as fh:
            fcntl.flock(fh, fcntl.LOCK_EX)
            fh.write('http://127.0.0.1:1/\n')
            fh.flush()
            self.assertEqual(ui.url(lock), 'http://127.0.0.1:1/')


class KeepMap(Base):
    def test_one_copy_per_change(self):
        put(os.path.join(self.b.zone, 'map.svg'), MAP.replace('10', '20'))
        A.keep_map(self.b, 'b1', 'compose')
        A.keep_map(self.b, 'b2', 'decorator')                   # the same map: no copy
        put(os.path.join(self.b.zone, 'map.svg'), MAP.replace('10', '30'))
        A.keep_map(self.b, 'b3', 'compose')
        kept = SN.load(self.b)['maps']
        self.assertEqual([(m['file'], m['commit']) for m in kept],
                         [('maps/001.svg', 'abc1234'), ('maps/002.svg', 'b1'), ('maps/003.svg', 'b3')])
        with open(os.path.join(self.b.root, 'maps', '003.svg')) as fh:
            self.assertIn('30', fh.read())


if __name__ == '__main__':
    unittest.main()
