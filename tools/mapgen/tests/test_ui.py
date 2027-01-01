"""`mapgen ui` (ui.py): the guard on what it serves, its JSON, the board's lanes, times and queue, a zone run's zone review on
the board, the gallery, the findings per review round, the extract of an archived run, and the history of the map's SVGs."""
import http.client
import io
import json
import os
import shutil
import tarfile
import tempfile
import threading
import time
import unittest
import unittest.mock

from tools.mapgen import archive as AR, osys, places as PL, session as SN, ui, zonerun as ZR
from tools.mapgen.bundle import Bundle

MAP = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="10" height="10"/></svg>\n'


def put(path, text='x'):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text)


def history(*steps):
    """A finding's history from (round, status) pairs, the reviewer's."""
    return [{'loop': 1, 'round': k, 'by': 'reviewer', 'status': s, 'text': '.'} for k, s in steps]


class Base(unittest.TestCase):
    """A checkout whose work root holds one run of map 900, with the cartographer's drawing, a cache and an archive
    folder; and the server's list naming it."""
    def setUp(self):
        self.repo = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.repo)
        put(os.path.join(self.repo, 'local.settings.json'), json.dumps({'workDir': 'work', 'agentPlaces': os.path.join(
            self.repo, 'agents')}))                                   # not the machine's
        self.b = Bundle('900', self.repo)
        doc = SN.load(self.b)
        doc.update(state='build', repo=self.repo,
                   steps=[{'step': 'setup', 'start': '2026-12-20T09:00:00', 's': 60.0, 'ok': True},
                          {'step': 'lock wait', 'role': 'surveyor', 'start': '2026-12-20T09:01:00', 's': 5.0}],
                   roles={'surveyor': {'session': 's1', 'runs': [
                       {'round': 0, 'why': 'build', 'start': '2026-12-20T09:02:00', 'end': '2026-12-20T09:12:00',
                        'wall_s': 600, 'cost_usd': 1.5, 'num_turns': 30, 'launched': 'claude-p'}]}})
        SN.save(self.b, doc)
        put(os.path.join(self.b.root, 'agent-in', 'out', 'drawing.svg'), MAP)
        put(os.path.join(self.b.root, 'survey-in', 'out', 'trim.json'), '{}')
        put(os.path.join(self.b.cache, 'texturemap.L0.webp'))
        put(os.path.join(self.b.cache, 'ref', 'art.png'))
        put(os.path.join(self.b.zone, 'heightmap.L0.webp'))
        put(os.path.join(self.b.zone, 'findings.json'), json.dumps({'findings': [
            {'id': 'F001', 'role': 'cartographer', 'severity': 'medium', 'status': 'fixed', 'title': 'a wall',
             'history': history((1, 'open'), (2, 'fixed'), (3, 'open'), (4, 'fixed'))},
            {'id': 'F002', 'role': 'decorator', 'severity': 'low', 'status': 'open', 'title': 'a label',
             'history': history((2, 'open'))}],
            'rounds': [{'loop': 1, 'round': k, 'summary': f'review {k}'} for k in (1, 2, 3, 4)]}))
        self.listed = os.path.join(self.repo, 'ui.repos')
        put(self.listed, f'{self.repo}\n{self.repo}/gone\n')
        self.w = next(iter(ui.roots(self.listed)))


class Guard(Base):
    def test_a_run_file_is_served(self):
        self.assertEqual(ui.resolve(self.b.root, 'agent-in/out/drawing.svg'),
                         os.path.realpath(os.path.join(self.b.root, 'agent-in', 'out', 'drawing.svg')))

    def test_img_maps_is_refused(self):
        put(os.path.join(self.b.root, 'img', 'maps', '900.svg'), MAP)
        self.assertIsNone(ui.resolve(self.b.root, 'img/maps/900.svg'))
        self.assertIsNone(ui.resolve(self.b.root, 'IMG/Maps/900.svg'))

    def test_the_hand_drawn_maps_are_refused_where_they_stand_now(self):
        """refs.ART_DIR, the crops of assets/examples and the addon's hand-drawn routes, by path and through a link."""
        from tools.mapgen import refs
        for i, folder in enumerate((refs.ART_DIR, 'assets/examples/style', 'assets/examples/ornaments', 'addons/remapster/routes')):
            put(os.path.join(self.b.root, *folder.split('/'), '900.png'))
            self.assertIsNone(ui.resolve(self.b.root, f'{folder}/900.png'))
            self.assertIsNone(ui.resolve(self.b.root, f'{folder.upper()}/900.png'))
            self.assertIsNone(ui.resolve(os.path.join(self.b.root, *folder.split('/')), '900.png'))
            os.symlink(os.path.join(self.b.root, *folder.split('/'), '900.png'), os.path.join(self.b.root, f'game{i}.png'))
            self.assertIsNone(ui.resolve(self.b.root, f'game{i}.png'))

    def test_ref_art_png_is_refused(self):
        self.assertIsNone(ui.resolve(self.b.cache, 'ref/art.png'))
        put(os.path.join(self.b.cache, 'extract', 'art.png'))
        self.assertIsNone(ui.resolve(self.b.cache, 'extract/art.png'))

    def test_dot_dot_is_refused(self):
        self.assertIsNone(ui.resolve(os.path.join(self.b.root, 'agent-in'), '../agent-in/out/drawing.svg'))
        self.assertIsNone(ui.resolve(self.b.root, 'agent-in/../agent-in/out/drawing.svg'))
        self.assertIsNone(ui.resolve(self.b.root, '/etc/passwd.txt'))
        self.assertIsNone(ui.resolve(self.b.root, 'agent-in//out/drawing.svg'))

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
        self.assertIsNone(ui.file_path(self.listed, 'deadbeef', '900', 'run', 'agent-in/out/drawing.svg'))
        self.assertIsNone(ui.file_path(self.listed, self.w, '../900', 'run', 'agent-in/out/drawing.svg'))


class Json(Base):
    def test_the_runs(self):
        got = ui.runs_json(self.listed)
        self.assertEqual([(r['map'], r['key'], r['state'], r['working']) for r in got['runs']], [('900/0', '900/0', 'build', False)])
        self.assertEqual(got['roots'], {self.w: os.path.realpath(os.path.join(self.repo, 'work'))})

    def test_a_run(self):
        got = ui.run_json(self.listed, self.w, '900')
        self.assertEqual(list(got['under']['texture']), ['L0'])
        self.assertEqual(list(got['under']['height']), ['L0'])
        self.assertEqual(got['summary']['roles']['surveyor']['runs'], [
            {'r': 0, 'why': 'build', 's': 600, 'live': False, 'cost': 1.5, 'turns': 30}])
        self.assertEqual([x['s'] for x in got['lock_waits']], [5.0])
        self.assertEqual(got['findings']['counts'], {'open': 1, 'fixed': 1})
        self.assertEqual((got['view'], got['history'], got['gallery']), (('map',), [], []))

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
        self.assertEqual((code, json.loads(data)['runs'][0]['key']), (200, '900/0'))
        code, data = self.get(f'/api/run?w={self.w}&map=900')
        self.assertEqual((code, json.loads(data)['summary']['key']), (200, '900/0'))
        self.assertEqual(self.get(f'/api/run?w={self.w}&map=901')[0], 404)
        self.assertEqual(self.get(f'/api/run?w={self.w}&map=..%2F900')[0], 404)

    def test_versions(self):
        ui.record_runs(self.server.history, self.listed)
        hist = json.loads(self.get(f'/api/run?w={self.w}&map=900')[1])['history']
        self.assertEqual([x['slot'] for x in hist], ['drawing'])
        sha = hist[0]['sha']
        self.assertEqual(self.get(f'/api/version?w={self.w}&map=900&i=0&sha={sha}'), (200, MAP.encode()))
        self.assertEqual(self.get(f'/api/version?w={self.w}&map=900&i=0&sha=0000')[0], 404)
        self.assertEqual(self.get(f'/api/version?w={self.w}&map=900&i=1')[0], 404)

    def test_files(self):
        got = self.get(f'/file?w={self.w}&map=900&area=run&path=agent-in/out/drawing.svg')
        self.assertEqual(got, (200, MAP.encode()))
        for path in ('ref/art.png', '..%2Fwork%2Fcache%2F900%2F0%2Fref%2Fart.png', 'img/maps/900.png',
                     'addons/remapster/img/maps/900.png', 'assets/examples/style/900.png', 'addons/remapster/routes/900.png',
                     'addons/remapster/routes/900.svg', 'addons/remapster2/routes/900.png'):
            self.assertEqual(self.get(f'/file?w={self.w}&map=900&area=cache&path={path}')[0], 404, path)
        self.assertEqual(self.get(f'/file?w={self.w}&map=900&area=run&path=..%2F..%2F..%2F..%2Flocal.settings.json')[0], 404)

    def test_a_texture_in_tiles(self):
        """A texture map over 16383 px has no single file (111 and 112): the page gets it shrunk to one picture."""
        import io
        import numpy as np
        from PIL import Image
        from tools.mapgen import imgio
        a = np.zeros((48, 48, 3), np.uint8) + np.uint8([200, 100, 50])
        a[:16, :16] = (250, 248, 240)
        with unittest.mock.patch.object(imgio, 'TILE', 16), unittest.mock.patch.object(imgio, 'MAX_SIDE', 31), \
                unittest.mock.patch.object(ui, 'TILED_PX', 24):
            imgio.write_parts(self.b.cache, 'texturemap.L1', (48, 48), 3, lambda x, y, w, h: a[y:y + h, x:x + w], {},
                              (250, 248, 240))
            got = json.loads(self.get(f'/api/run?w={self.w}&map=900')[1])['under']['texture']
            self.assertEqual(sorted(got), ['L0', 'L1'])
            self.assertTrue(got['L0']['url'].startswith('/file?'))
            code, data = self.get(got['L1']['url'])
        self.assertEqual(code, 200)
        with Image.open(io.BytesIO(data)) as im:
            self.assertEqual(im.size, (24, 24))
            np.testing.assert_allclose(np.asarray(im.convert('RGB'))[20, 20], (200, 100, 50), atol=6)
        for path in ('texturemap.L0.webp', 'made/texture.json', 'texturemap.L7.json', '..%2Ftexturemap.L1.json'):
            self.assertEqual(self.get(f'/tiled?w={self.w}&map=900&path={path}')[0], 404, path)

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
                              ('900/map1/img/maps/900.png', b'art'),
                              ('900/map1/addons/remapster/img/maps/900.png', b'art'), ('900/map1/history.jsonl', b'{}\n')):
                info = tarfile.TarInfo(arc)
                info.size = len(data)
                tf.addfile(info, io.BytesIO(data))
        return name

    def test_an_archive_comes_back_without_the_art(self):
        name = self.archive()
        osys.rmtree(self.b.root)
        self.assertEqual(ui.runs_json(self.listed)['archived'][0]['restorable'], True)
        root = ui.extract(self.repo, name)
        self.assertEqual(root, self.b.root)
        found = sorted(os.path.relpath(os.path.join(d, n), root) for d, _, ns in os.walk(root) for n in ns)
        self.assertEqual(found, ['history.jsonl', 'run.json'])
        self.assertFalse(os.path.exists(os.path.join(self.repo, 'work', 'runs', '900', 'evil.txt')))

    def test_refused_while_the_map_has_a_run(self):
        name = self.archive()
        self.assertEqual(ui.runs_json(self.listed)['archived'][0]['restorable'], False)
        with self.assertRaises(FileExistsError):
            ui.extract(self.repo, name)

    def test_only_an_archive_by_its_name(self):
        for name in ('../work/runs/900/0/run.json', 'x.tar.xz', '2026-12-19-900-map1.tar.xz'):
            with self.assertRaises(LookupError):
                ui.extract(self.repo, name)


class Locks(Base):
    def test_a_lock_held_and_let_go(self):
        path = osys.run_lock(self.b.root)
        with open(path, 'a') as fh:
            osys.grab(fh)
            self.assertTrue(ui.lock_held(path) or not (osys.WINDOWS or os.path.exists('/proc/locks')))
            osys.let_go(fh)
        self.assertFalse(ui.lock_held(path))

    def test_the_url_of_the_server_holding_the_lock(self):
        lock = os.path.join(self.repo, 'ui.lock')
        self.assertIsNone(ui.url(lock))
        with open(lock, 'a+') as fh:
            osys.grab(fh)
            fh.write('http://127.0.0.1:1/\n')
            fh.flush()
            self.assertEqual(ui.url(lock), 'http://127.0.0.1:1/')

    def test_a_slow_first_start_on_windows_is_waited_for(self):
        """There uv first makes an environment for the server. One that has ended is not waited for."""
        clock, up, alive = [0.0], [44.0], [True]

        def sleep(s):
            clock[0] += s
        with unittest.mock.patch.object(ui, 'paths', return_value=(os.path.join(self.repo, 'l'), self.listed, 'log')), \
                unittest.mock.patch.object(ui, 'url', side_effect=lambda lock: 'there' if clock[0] >= up[0] else None), \
                unittest.mock.patch.object(ui.time, 'time', side_effect=lambda: clock[0]), \
                unittest.mock.patch.object(ui.time, 'sleep', side_effect=sleep), \
                unittest.mock.patch.object(osys, 'spawn', return_value=unittest.mock.Mock(pid=1)), \
                unittest.mock.patch.object(osys, 'started', side_effect=lambda pid: 'x' if alive[0] else None), \
                unittest.mock.patch.object(osys, 'WINDOWS', True):
            self.assertEqual(ui.ensure(self.repo), ('there', True))
            clock[0], alive[0] = 0.0, False
            self.assertEqual(ui.ensure(self.repo), (None, True))
            self.assertLess(clock[0], 1)
            with unittest.mock.patch.object(osys, 'WINDOWS', False):       # elsewhere as before
                self.assertEqual(ui.ensure(self.repo), (None, True))
                self.assertAlmostEqual(clock[0], ui.WAIT, delta=0.2)


def run(role, k, start, end=None, wall=None, why='build'):
    return {'round': k, 'why': why, 'start': start, 'end': end, 'wall_s': wall, 'launched': 'claude-p'}


class Board(Base):
    """The board: each run's lane, the four roles' times and revisions, its place in the queue, the zones' names; and
    what an old run.json, without the newer fields, shows (nothing)."""
    def doc(self, **kw):
        doc = {'state': 'review', 'repo': self.repo, 'roles': {
            'surveyor': {'runs': [run('surveyor', 0, '2026-12-20T09:02:00', '2026-12-20T09:12:00', 600)]},
            'cartographer': {'runs': [
                run('cartographer', 0, '2026-12-20T09:13:00', '2026-12-20T09:33:00', 1200),
                run('cartographer', 1, '2026-12-20T09:50:00', '2026-12-20T09:55:00', 300, 'findings')]},
            'decorator': {'runs': [run('decorator', 0, '2026-12-20T09:34:00', '2026-12-20T09:40:00', 360)]},
            'reviewer': {'runs': [run('reviewer', 0, '2026-12-20T09:42:00', '2026-12-20T09:49:00', 400, 'review')]}},
            'rounds': [{'loop': 1, 'n': 1, 'review': {'counts': {'medium': 1}}}, {'loop': 1, 'n': 2, 'review': {}}]}
        doc.update(kw)
        return doc

    def ticket(self, **kw):
        return {'name': '1-00000000000000000005-77.json', 'state': 'waiting', 'root': os.path.abspath(self.b.root),
                'role': 'decorator', 'round': 0, 'since': 1.0, 'limit': 4, **kw}

    def test_revisions_and_times(self):
        got = ui.role_runs(self.doc(), None)
        self.assertEqual([x['r'] for x in got['cartographer']['runs']], [0, 1])
        self.assertEqual({r: x['s'] for r, x in got.items()},
                         {'surveyor': 600, 'cartographer': 1500, 'decorator': 360, 'reviewer': 400})

    def test_two_runs_begun_in_one_second(self):
        doc = self.doc()
        doc['roles']['cartographer']['runs'][1]['start'] = doc['roles']['cartographer']['runs'][0]['start']
        self.assertEqual(ui.role_runs(doc, None)['cartographer']['s'], 1500)

    def test_only_the_session_at_work_is_live(self):
        doc = self.doc()
        doc['roles']['reviewer']['runs'].append(run('reviewer', 1, '2026-12-20T09:57:00', why='review'))
        got = ui.role_runs(doc, 'reviewer')['reviewer']['runs']
        self.assertEqual([(x['r'], x['live']) for x in got], [(0, False), (1, True)])
        self.assertGreater(got[1]['s'], 0)
        waits = ui.role_runs(doc, 'reviewer', {'since': 1.0})['reviewer']['runs']     # its session waits for a slot
        self.assertEqual([(x['live'], x['s']) for x in waits], [(False, 400), (False, 0.0)])
        self.assertFalse(ui.role_runs(doc, None)['reviewer']['runs'][1]['live'])      # crashed: no session

    def test_the_lanes(self):
        old = ui.GRACE + 1
        self.assertEqual(ui.lane(None, None, False, old), 'idle')
        self.assertEqual(ui.lane(self.doc(state='ended'), None, True, 0), 'done')
        self.assertEqual(ui.lane(self.doc(), 'cartographer', True, old), 'work')
        self.assertEqual(ui.lane(self.doc(), None, True, old), 'queue')        # mg between two sessions
        self.assertEqual(ui.lane(self.doc(), None, False, 1), 'queue')         # a session ended a moment ago
        self.assertEqual(ui.lane(self.doc(), None, False, old), 'idle')        # stopped

    def test_a_ticket_in_the_queue(self):
        got = ui.queued(self.b, self.doc(), 'decorator', self.ticket(), self.b.zone)
        self.assertEqual(got, {'role': 'decorator', 'order': '1-00000000000000000005-77.json', 'rev': 0, 'retry': None,
                               'until': None, 'usage': None})

    def test_a_usage_limit_says_when_it_goes_on(self):
        doc = self.doc()
        until = time.time() + 3600
        doc['roles']['decorator']['runs'].append({**run('decorator', 1, None), 'limit': {'ns': 7, 'until': until}})
        got = ui.queued(self.b, doc, 'decorator', self.ticket(usage='usage limit (weekly), goes on Thu 24 Dec'), self.b.zone)
        self.assertEqual((got['until'], got['usage']), (until, 'usage limit (weekly), goes on Thu 24 Dec'))
        doc['roles']['decorator']['runs'][-1]['limit']['until'] = time.time() - 5          # over: nothing to say
        self.assertIsNone(ui.queued(self.b, doc, 'decorator', self.ticket(), self.b.zone)['until'])

    def test_a_retry_goes_first(self):
        doc = self.doc()
        doc['roles']['decorator']['runs'].append({**run('decorator', 1, '2026-12-20T09:56:00'),
                                                  'retry': {'n': 2, 'of': 3, 'ns': 1234}})
        got = ui.queued(self.b, doc, 'decorator', None, self.b.zone)      # crashed, its ticket not taken yet
        self.assertEqual((got['role'], got['order'], got['rev'], got['retry']), ('decorator', f'0-{1234:020d}', 1,
                                                                               {'n': 2, 'of': 3}))
        self.assertLess(got['order'], self.ticket()['name'])

    def test_between_roles_it_waits_for_the_next(self):
        doc = self.doc()
        del doc['roles']['cartographer']['runs'][1]                      # the reviewer ran last: F002 is open
        got = ui.queued(self.b, doc, None, None, self.b.zone)
        self.assertEqual((got['role'], got['rev'], got['retry'], got['until'], got['usage']),
                         ('decorator', None, None, None, None))
        self.assertTrue(got['order'].startswith('2-'))                   # after every ticket: it has none yet
        self.assertEqual(ui.queued(self.b, self.doc(), None, None, self.b.zone)['role'], 'decorator')
        self.assertEqual(ui.queued(self.b, {'state': 'setup', 'roles': {}}, 'setup', None, self.b.zone)['role'], 'setup')
        put(SN.done_path(self.b, 'decorator'), '0')                       # its session ended: the next
        self.assertEqual(ui.queued(self.b, self.doc(), 'decorator', None, self.b.zone)['role'], 'reviewer')

    def test_the_role_after(self):
        self.assertEqual([ui.following(r) for r in (None, 'surveyor', 'cartographer', 'decorator')],
                         ['surveyor', 'cartographer', 'decorator', 'reviewer'])
        self.assertEqual(ui.following('reviewer', {'items': [{'role': 'surveyor', 'status': 'open'}]}), 'surveyor')

    def test_a_run_on_the_board(self):
        SN.save(self.b, self.doc())
        got = ui.summary(self.w, self.b, SN.load(self.b))
        self.assertEqual((got['zone'], got['lane'], got['session'], got['status'], got['reviews']), ('900', 'queue', None, None, 2))
        self.assertEqual(got['roles']['cartographer']['s'], 1500)
        self.assertEqual(got['queue']['role'], 'decorator')
        self.assertEqual((got['zone_name'], got['name']), (None, None))              # no zone.json

    def test_the_names_from_zone_json(self):
        put(os.path.join(self.repo, 'zones', '900', 'zone.json'), json.dumps(
            {'zone': 900, 'name': 'Rehearsal Halls', 'maps': [{'id': 0, 'name': 'Upper hall'}, {'id': 1, 'name': None}]}))
        got = ui.runs_json(self.listed)['runs'][0]
        self.assertEqual((got['zone_name'], got['name']), ('Rehearsal Halls', 'Upper hall'))

    def test_an_old_run_json_shows_nothing_it_lacks(self):
        SN.save(self.b, {'state': 'ended', 'repo': self.repo})            # no roles, steps, rounds, end
        os.utime(SN.path(self.b), (1, 1))
        got = ui.summary(self.w, self.b, SN.load(self.b))
        self.assertEqual((got['lane'], got['role'], got['rev'], got['retry'], got['queue'], got['status'], got['end'],
                          got['reviews']), ('done', None, None, None, None, None, None, 0))
        self.assertEqual(got['roles'], {r: {'runs': [], 's': 0.0} for r in ('surveyor', 'cartographer', 'decorator',
                                                                            'reviewer')})
        self.assertEqual(got['phases'], {'setup': None, 'debrief': None})
        page = ui.run_json(self.listed, self.w, '900')
        self.assertEqual((page['notes'], page['view'], page['lock_waits']), ({'status': None, 'earlier': []}, ('map',), []))

    def test_a_folder_without_run_json(self):
        os.remove(SN.path(self.b))
        got = ui.runs_json(self.listed)['runs'][0]
        self.assertEqual((got['lane'], got['state'], got['zone']), ('idle', 'no run.json', '900'))
        self.assertNotIn('roles', got)

    def test_the_places_now(self):
        got = ui.runs_json(self.listed)['places']
        self.assertEqual(got, {'working': 0, 'limit': 4})
        place = PL.Place(PL.folder(self.repo), {'map': '901/0', 'role': 'surveyor', 'root': '/elsewhere'})
        self.addCleanup(place.close)
        place.turn(4)                                                     # it takes the place
        self.assertEqual(ui.runs_json(self.listed)['places'], {'working': 1, 'limit': 4})


def ago(s):
    return SN.stamp(time.time() - s)


class Phases(Base):
    """The setup and the debrief on a map's row: the step the setup is at, the sessions that answered the debrief, and
    their times once over; an old run's 'data' setup; a zone's map, debriefed with its zone."""
    def summary(self, working=False, **kw):
        """The map's entry with run.json updated by `kw`; `working`: mg holds the map's run."""
        doc = {**SN.load(self.b), **kw}
        SN.save(self.b, doc)
        os.utime(SN.path(self.b), (1, 1))                 # not a moment ago
        with unittest.mock.patch.object(ui, 'lock_held', lambda path: working):
            return ui.summary(self.w, self.b, SN.load(self.b))

    def test_the_setup_at_work(self):
        got = self.summary(True, state='setup', steps=[], roles={},
                           setup={'at': 'geometry', 'since': ago(3), 'start': ago(30)})
        x = got['phases']['setup']
        self.assertEqual((got['lane'], got['role'], x['live'], x['at']), ('work', 'setup', True, 'geometry'))
        self.assertAlmostEqual(x['s'], 30, delta=2)

    def test_a_setup_left_behind_is_not_at_work(self):
        got = self.summary(False, state='setup', steps=[], roles={}, setup={'at': 'floor', 'since': ago(3), 'start': ago(9)})
        self.assertEqual((got['lane'], got['phases']['setup']), ('idle', None))

    def test_the_setup_over(self):
        got = self.summary(steps=[{'step': 'setup', 'start': ago(99), 's': 54.6, 'ok': True, 'parts': {
            'geometry': 20.1, 'floor': 9.8, 'texture': 21.0, 'brief': 3.7}}])
        self.assertEqual(got['phases']['setup'], {'live': False, 's': 54.6, 'at': None, 'ok': True, 'parts': {
            'geometry': 20.1, 'floor': 9.8, 'texture': 21.0, 'brief': 3.7}})

    def test_the_setup_phase(self):
        got = self.summary()                                  # the fixture: state build, a 'setup' step of 60 s
        self.assertEqual((got['phases']['setup']['s'], got['phases']['debrief']), (60.0, None))
        got = self.summary(True, state='setup')
        self.assertEqual((got['role'], got['phases']['setup']['live'], got['lane']), ('setup', False, 'queue'))

    def test_the_debrief_at_work(self):
        got = self.summary(True, state='debrief', debrief={'state': 'running', 'part': 1, 'how': 'ended', 'start': ago(12),
                                                          'asked': 4, 'answered': 2})
        x = got['phases']['debrief']
        self.assertEqual((got['lane'], x['live'], x['asked'], x['answered']), ('work', True, 4, 2))
        self.assertAlmostEqual(x['s'], 12, delta=2)
        got = self.summary(True, state='debrief', debrief={'state': 'running', 'part': 1, 'how': 'ended', 'start': ago(12)})
        self.assertEqual(got['phases']['debrief']['asked'], None)            # as #166 writes it: no count until the end

    def test_the_debrief_over_in_two_parts(self):
        steps = [{'step': 'debrief', 's': 11.2, 'ok': True, 'cost_usd': 0.21, 'sessions': 4, 'from_reports': 0, 'part': 1},
                 {'step': 'debrief', 's': 5.0, 'ok': True, 'cost_usd': 0.09, 'sessions': 2, 'from_reports': 0, 'part': 2}]
        got = self.summary(state='ended', steps=SN.load(self.b)['steps'] + steps,
                           debrief={'state': 'done', 'part': 2, 'how': 'ended', 'start': ago(9), 'end': ago(4)})
        x = got['phases']['debrief']
        self.assertEqual((got['lane'], x['live'], x['state'], x['s'], x['part'], x['sessions'], x['from_reports'], x['error']),
                         ('done', False, 'done', 16.2, 2, 6, 0, None))
        self.assertAlmostEqual(x['cost'], 0.30)

    def test_a_debrief_that_broke(self):
        got = self.summary(state='ended', debrief={'state': 'done', 'part': 1, 'start': ago(9), 'end': ago(4),
                                                   'error': 'OSError: no room'})
        self.assertEqual((got['phases']['debrief']['state'], got['phases']['debrief']['error']), ('done', 'OSError: no room'))

    def test_waits_for_the_debrief(self):
        got = self.summary(True, state='debrief', debrief={'state': 'due', 'part': 1})
        self.assertEqual((got['lane'], got['queue']['role'], got['phases']['debrief']['live']), ('queue', 'debrief', False))

    def test_a_zones_map_is_completed_while_its_debrief_is_the_zones(self):
        for state in ('due', 'running'):                  # the zone run holds the zone's run, not the map's
            got = self.summary(state='ended', debrief={'state': state, 'part': 1, 'asked': 4, 'answered': 1})
            x = got['phases']['debrief']
            self.assertEqual((got['lane'], x['live'], x['state'], x['s']), ('done', False, state, None), state)
        got = self.summary(True, state='ended', debrief={'state': 'running', 'part': 1, 'start': ago(3)})
        self.assertEqual((got['lane'], got['phases']['debrief']['live']), ('work', True))   # `mapgen debrief <map>`
        got = self.summary(state='ended', debrief={'state': 'done', 'part': 1, 'start': ago(40), 'end': ago(2)})
        self.assertAlmostEqual(got['phases']['debrief']['s'], 38, delta=1)    # no step of its own: from start to end

    def test_a_finished_map_of_a_failed_zone_run_is_due_again(self):
        """Its sessions stay open for the zone run's next debrief: its part is over, with its time, and it is completed."""
        got = self.summary(state='ended', steps=[{'step': 'debrief', 's': 9.0, 'ok': True, 'cost_usd': 0.1, 'sessions': 4,
                                                  'from_reports': 1, 'part': 1}],
                           debrief={'state': 'due', 'part': 1, 'how': 'ended', 'start': ago(30), 'end': ago(20), 'asked': 4,
                                    'answered': 3})
        x = got['phases']['debrief']
        self.assertEqual((got['lane'], x['live'], x['state'], x['s'], x['part']), ('done', False, 'due', 9.0, 1))

    def test_the_debriefs_copies_wait_for_places(self):
        """They take places as role agents do, in the same line: tickets with `debrief`, their root <run>/debrief."""
        about = {'map': '900/0', 'role': 'cartographer', 'debrief': True, 'root': os.path.join(self.b.root, 'debrief')}
        for _ in range(2):
            place = PL.Place(PL.folder(self.repo), dict(about))
            self.addCleanup(place.close)
        got = self.summary(True, state='debrief', debrief={'state': 'running', 'part': 1, 'start': ago(5), 'asked': 4,
                                                          'answered': 1})
        self.assertEqual((got['phases']['debrief']['waiting'], got['queue'], got['waiting']), (2, None, None))
        place.turn(4)                                     # one has its place: it counts as at work
        self.assertEqual(ui.runs_json(self.listed)['places']['working'], 1)

    def test_a_map_waits_for_its_setup(self):
        for role in ('agent-in', 'survey-in'):
            osys.rmtree(os.path.join(self.b.root, role))
        got = self.summary(True, state=None, steps=[], roles={}, queued=5)
        self.assertEqual((got['queue']['role'], got['queue']['order']), ('setup', f'1-{5:020d}'))

    def test_neither_phase_takes_a_place(self):
        got = self.summary(True, state='setup', steps=[], roles={}, setup={'at': 'brief', 'since': ago(1), 'start': ago(5)})
        self.assertEqual((got['waiting'], got['roles']['surveyor']['runs']), (None, []))


class ZoneReview(Base):
    """A zone run's zone review on the board (SPEC.md section 33's table): behind the zone's maps, at work with its
    reviewer alone, then done; the zone's maps in line while the zone run is at work."""
    def setUp(self):
        super().setUp()
        self.z = os.path.join(os.path.dirname(self.b.root), 'zone')
        self.zone_run(state='maps')

    def zone_run(self, **kw):
        put(os.path.join(self.z, 'zone-run.json'), json.dumps({
            'format': ZR.FORMAT, 'zone': 900, 'repo': self.repo, 'state': 'maps', 'started': '2026-12-22T09:00:00',
            'ended': None, 'maps': {'900/0': {'state': 'waiting', 'since': '2026-12-22T09:00:00', 'why': None}},
            'review': None, **kw}))

    def held(self):
        """The zone run at work: it holds its run.lock while the test runs."""
        if not (osys.WINDOWS or os.path.exists('/proc/locks')):
            self.skipTest('no /proc/locks')
        fh = open(osys.run_lock(self.z), 'a')
        osys.grab(fh)
        self.addCleanup(fh.close)

    def reviewed(self):
        put(os.path.join(self.repo, 'zones', '900', 'review.json'), json.dumps({'findings': [
            {'id': 'F001', 'map': '900/0', 'role': 'cartographer', 'severity': 'medium', 'status': 'fixed', 'title': 'stairs',
             'history': [{'loop': 1, 'round': 0, 'by': 'zone-reviewer', 'status': 'open', 'text': '.'},
                         {'loop': 1, 'round': 1, 'by': 'zone-reviewer', 'status': 'fixed', 'text': '.'}]}],
            'rounds': [{'loop': 1, 'round': 0, 'sent': {'900/0': 2}}, {'loop': 1, 'round': 1, 'end': 'no open medium+'}]}))

    def entry(self):
        got = [r for r in ui.runs_json(self.listed)['runs'] if r.get('kind') == 'zone']
        self.assertEqual(len(got), 1)
        return got[0]

    def test_behind_its_maps(self):
        self.held()
        doc = SN.load(self.b)
        SN.save(self.b, {**doc, 'roles': {}, 'state': None, 'queued': 5})
        os.utime(SN.path(self.b), (1, 1))                 # not a moment ago: in the queue only by the zone run
        runs = {r['map']: r for r in ui.runs_json(self.listed)['runs']}
        z, m = runs['900/zone'], runs['900/0']
        self.assertEqual((z['lane'], z['queue']['behind'], z['queue']['role'], z['roles']), (
            'queue', True, 'zone-reviewer', {'zone-reviewer': {'runs': [], 's': 0.0}}))
        self.assertEqual((m['lane'], m['queue']['role'], m['queue']['order']), ('queue', 'surveyor', f'1-{5:020d}'))
        self.assertLess(m['queue']['order'], z['queue']['order'])

    def test_a_map_of_a_zone_run_not_at_work_is_not_in_line(self):
        os.utime(SN.path(self.b), (1, 1))
        runs = {r['map']: r for r in ui.runs_json(self.listed)['runs']}
        self.assertEqual((runs['900/0']['lane'], runs['900/zone']['lane']), ('idle', 'idle'))   # killed

    def test_at_work_with_its_reviewer_alone(self):
        self.held()
        self.zone_run(state='review', review={'loop': 1, 'round': 0, 'of': 8})
        z = ui.ZR.ZoneBundle('900', self.repo)
        SN.save(z, {'roles': {'zone-reviewer': {'runs': [
            {'round': 0, 'start': '2026-12-22T09:30:00', 'launched_at': '2026-12-22T09:30:00', 'launched': 'claude-p'}]}}})
        with unittest.mock.patch.object(ui, 'session_of', lambda b: 'zone-reviewer' if b.root.endswith('zone') else None):
            got = self.entry()
        self.assertEqual((got['lane'], got['session'], list(got['roles']), got['review']['round'], got['queue']),
                         ('work', 'zone-reviewer', ['zone-reviewer'], 0, None))
        self.assertTrue(got['roles']['zone-reviewer']['runs'][0]['live'])

    def test_waits_for_a_place_between_two_reviews(self):
        self.held()
        self.zone_run(state='review', review={'loop': 1, 'round': 1, 'of': 8})
        got = self.entry()
        self.assertEqual((got['lane'], got['queue']['behind']), ('queue', False))
        self.assertTrue(got['queue']['order'].startswith('2-'))

    def test_done(self):
        self.zone_run(state='ended', ended='2026-12-22T10:00:00', review={'loop': 1, 'round': 1, 'of': 8, 'end': 'no open medium+'})
        self.reviewed()
        got = self.entry()
        self.assertEqual((got['lane'], got['reviews'], got['left'], got['end']),
                         ('done', 2, 'no open medium+', {'at': '2026-12-22T10:00:00', 'how': 'no open medium+'}))
        page = ui.zone_run_json(self.listed, self.w, '900')
        self.assertEqual([(r['round'], r['raised'], r['closed'], r['sent'], r['end']) for r in page['findings']['rounds']],
                         [(0, ['F001'], [], ['900/0'], None), (1, [], ['F001'], [], 'no open medium+')])
        self.assertEqual(page['findings']['items'][0]['map'], '900/0')
        self.assertEqual(page['maps']['900/0']['state'], 'waiting')

    def test_stopped(self):
        self.zone_run(state='stopped', ended='2026-12-22T10:00:00')
        got = self.entry()
        self.assertEqual((got['lane'], got['end']['how']), ('idle', 'stopped'))

    def test_a_zone_run_at_work_keeps_the_server_up(self):
        with unittest.mock.patch.object(ui, 'at_work', side_effect=lambda b: isinstance(b, ZR.ZoneBundle)):
            server = unittest.mock.Mock()
            t = threading.Thread(target=ui.watch, args=(server, self.listed), kwargs={'idle': 0.05, 'every': 0.01},
                                 daemon=True)
            t.start()
            t.join(0.3)
        self.assertFalse(server.shutdown.called)

    def test_the_cut_at_work_and_over(self):
        self.held()
        self.zone_run(state='cut')
        got = self.entry()
        self.assertEqual((got['lane'], got['phases']['setup']['live'], got['phases']['setup']['at']), ('work', True, 'cut'))
        self.zone_run(state='maps', cut={'at': '2026-12-22T09:00:00', 's': 61.0, 'ok': True})
        got = self.entry()
        self.assertEqual((got['lane'], got['phases']['setup']['s'], got['phases']['setup']['live']), ('queue', 61.0, False))

    def test_the_zones_debrief_at_work(self):
        self.held()                                       # a zone run, or `mapgen debrief <zone>`: both say debrief
        self.zone_run(state='debrief', review={'loop': 1, 'round': 1, 'of': 8, 'end': 'no open medium+'},
                      debrief={'start': ago(20), 'asked': 29, 'answered': 11})
        got = self.entry()
        x = got['phases']['debrief']
        self.assertEqual((got['lane'], x['live'], x['asked'], x['answered']), ('work', True, 29, 11))
        self.assertAlmostEqual(x['s'], 20, delta=2)
        self.zone_run(state='stopped', debrief={'start': ago(20), 'asked': 29, 'answered': 11})
        self.assertEqual(self.entry()['phases']['debrief']['live'], False)

    def test_the_zones_debrief_over(self):
        self.zone_run(state='ended', ended='2026-12-22T10:00:00', review={'loop': 1, 'round': 1, 'of': 8, 'end': 'no open medium+'},
                      debrief={'part': 1, 'start': '2026-12-22T09:59:00', 's': 38.0, 'cost_usd': 1.48, 'sessions': 29,
                               'from_reports': 0, 'asked': 29, 'answered': 29})
        z = ui.ZR.ZoneBundle('900', self.repo)            # the zone reviewer's own step: a part of the whole
        SN.save(z, {'roles': {}, 'steps': [{'step': 'debrief', 's': 38.0, 'cost_usd': 0.06, 'sessions': 1, 'part': 1}],
                    'debrief': {'state': 'done', 'part': 1, 'how': 'ended', 'asked': 1, 'answered': 1}})
        x = self.entry()['phases']['debrief']
        self.assertEqual((x['live'], x['state'], x['s'], x['cost'], x['sessions'], x['from_reports']),
                         (False, 'done', 38.0, 1.48, 29, 0))

    def test_its_page(self):
        server = ui.Server(('127.0.0.1', 0), self.listed)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        for key, code in (('900/zone', 200), ('901/zone', 404), ('900', 200)):
            c = http.client.HTTPConnection('127.0.0.1', server.server_address[1], timeout=10)
            c.request('GET', f'/api/run?w={self.w}&map={key}')
            r = c.getresponse()
            data = json.loads(r.read())
            c.close()
            self.assertEqual(r.status, code, key)
            if code == 200:
                self.assertEqual(data['summary'].get('kind'), 'zone' if key.endswith('zone') else None)


class Gallery(Base):
    def pic(self, rel, age, side=None):
        put(os.path.join(self.b.root, rel))
        t = time.time() - age
        os.utime(os.path.join(self.b.root, rel), (t, t))
        if side:
            put(os.path.join(self.b.root, os.path.splitext(rel)[0] + '.json'), json.dumps(side))

    def test_the_roles_pictures_newest_first(self):
        self.pic('agent-in/views/map-100-200-300-400-x2.png', 30)
        self.pic('agent-in/preview/map.png', 10)
        self.pic('review-in/views/cells/H-6/map.webp', 0)                 # mg's cut: not shown
        self.pic('review-in/views/blocks/A-1_B-2/sheet.webp', 0)
        self.pic('review-in/views/findings/F001/map.webp', 20, {'box': [1, 2, 3, 4]})
        self.pic('decor-in/views/notes.json', 0)
        self.pic('survey-in/views/view_640_320_yaw90_pitch-10_low.png', 40)
        self.pic('review-in/views/before/H-6_c1.webp', 50)
        got = ui.gallery(self.w, self.b)
        self.assertEqual([(x['path'], x['role'], x['box']) for x in got], [
            ('agent-in/preview/map.png', 'cartographer', None),
            ('review-in/views/findings/F001/map.webp', 'reviewer', [1, 2, 3, 4]),
            ('agent-in/views/map-100-200-300-400-x2.png', 'cartographer', [100, 200, 300, 400]),
            ('survey-in/views/view_640_320_yaw90_pitch-10_low.png', 'surveyor',
             [640 - ui.CAMERA, 320 - ui.CAMERA, 640 + ui.CAMERA, 320 + ui.CAMERA]),
            ('review-in/views/before/H-6_c1.webp', 'reviewer', [960 + 64, 704, 960 + 96, 736])])
        self.assertTrue(got[0]['url'].startswith('/file?'))
        self.assertEqual(len(ui.gallery(self.w, self.b, 2)), 2)

    def test_a_picture_deleted_drops_out(self):
        self.pic('agent-in/views/a.png', 0)
        os.remove(os.path.join(self.b.root, 'agent-in', 'views', 'a.png'))
        self.assertEqual(ui.gallery(self.w, self.b), [])


SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 2048">\n{}</svg>\n'


def drawing(n, moved=0):
    return SVG.format(''.join(f'<rect id="r{i}" x="{i * 10 + (moved if i == 0 else 0)}" y="0" width="5" height="5"/>\n'
                              for i in range(n)))


class History(Base):
    def setUp(self):
        super().setUp()
        self.path = os.path.join(self.b.root, 'agent-in', 'out', 'drawing.svg')
        self.hist = ui.History(self.b.root)
        self.t = 1_700_000_000

    def write(self, text, path=None):
        path = path or self.path
        put(path, text)
        self.t += 10
        os.utime(path, (self.t, self.t))

    def test_each_change_once(self):
        self.write(drawing(1))
        self.assertTrue(self.hist.record('drawing', self.path))
        self.assertFalse(self.hist.record('drawing', self.path))          # not modified
        self.write(drawing(1))
        self.assertFalse(self.hist.record('drawing', self.path))          # modified, the same text
        self.write(drawing(2))
        self.assertTrue(self.hist.record('drawing', self.path))
        self.assertEqual([(x['slot'], x['at']) for x in self.hist.index()],
                         [('drawing', self.t - 20), ('drawing', self.t)])

    def test_versions_read_back_from_the_file(self):
        texts = [drawing(n, moved) for n in range(40, 69) for moved in (0, 3)]
        for text in texts:
            self.write(text)
            self.hist.record('drawing', self.path)
        again = ui.History(self.b.root)
        again.refresh()
        self.assertEqual([again.text(i) for i in range(len(texts))], texts)
        with open(os.path.join(self.b.root, ui.HISTORY)) as fh:
            lines = [json.loads(x) for x in fh]
        full = [i for i, x in enumerate(lines) if x['base'] is None]
        self.assertEqual(full[:4], [0, ui.KEY, 2 * ui.KEY][:len(full[:4])])   # a full text every KEY versions
        self.assertLess(os.path.getsize(os.path.join(self.b.root, ui.HISTORY)), sum(map(len, texts)) / 4)

    def test_slots_apart(self):
        decor = os.path.join(self.b.root, 'decor-in', 'out', 'decor.svg')
        self.write(drawing(1))
        self.write(drawing(3), decor)
        self.hist.record('drawing', self.path)
        self.hist.record('decor', decor)
        self.write(drawing(2))
        self.hist.record('drawing', self.path)
        self.assertEqual([x['slot'] for x in self.hist.index()], ['drawing', 'decor', 'drawing'])
        self.assertEqual([self.hist.text(i) for i in range(3)], [drawing(1), drawing(3), drawing(2)])
        self.assertIsNone(self.hist.text(3))
        self.assertIsNone(self.hist.text(0, 'not-its-sha'))

    def test_half_written_waits(self):
        self.write(drawing(2)[:30])
        self.assertFalse(self.hist.record('drawing', self.path))
        self.write(drawing(2))
        self.assertTrue(self.hist.record('drawing', self.path))

    def test_a_line_cut_short_is_passed_over(self):
        self.write(drawing(1))
        self.hist.record('drawing', self.path)
        with open(os.path.join(self.b.root, ui.HISTORY), 'a') as fh:
            fh.write('{"slot": "drawing", "sh')
        hist = ui.History(self.b.root)
        self.write(drawing(2))
        self.assertTrue(hist.record('drawing', self.path))
        again = ui.History(self.b.root)
        again.refresh()
        self.assertEqual([again.text(i) for i in range(2)], [drawing(1), drawing(2)])

    def test_never_makes_the_run_folder(self):
        self.write(drawing(1))
        hist = ui.History(os.path.join(self.b.root, 'gone'))
        self.assertFalse(hist.record('drawing', self.path))
        self.assertFalse(os.path.exists(os.path.join(self.b.root, 'gone')))

    def test_every_run_that_has_not_ended(self):
        kept = {}
        histories = lambda root: kept.setdefault(root, ui.History(root))
        ui.record_runs(histories, self.listed)
        self.assertEqual([x['slot'] for x in kept[self.b.root].index()], ['drawing'])
        doc = SN.load(self.b)
        doc['state'] = 'ended'
        SN.save(self.b, doc)
        self.write(drawing(4))
        ui.record_runs(histories, self.listed)                          # ended, with a history: left alone
        self.assertEqual(len(kept[self.b.root].index()), 1)

    def test_the_slots(self):
        got = ui.slot_files(self.b, SN.load(self.b))
        self.assertEqual(set(got), {'walls', 'drawing', 'decor-drawing', 'decor', 'map'})
        self.assertEqual(got['map'], os.path.join(self.b.zone, 'map.svg'))
        self.assertTrue(all(ui.VIEW[r][-1] in got for r in ui.VIEW))

if __name__ == '__main__':
    unittest.main()
