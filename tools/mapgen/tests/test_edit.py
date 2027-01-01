"""The server of the map editor (edit.py): what it answers and to whom, the compose jobs, the lists and the command. The pictures and
labels are a stand-in's: test_editpic.py has the real ones."""
import contextlib
import http.client
import io
import json
import os
import re
import subprocess
import threading
import time
import types
import unittest
from unittest import mock

from PIL import Image

from tools.mapgen import edit, editdoc
from tools.mapgen.tests.test_editdoc import MAP, Repo

TOKEN = 'the-token'
PIC = types.SimpleNamespace(
    PICTURES=('below.png',), styles=lambda repo='.': [{'id': 'building'}],
    pics=lambda b: {'stamp': 'ab12', 'size': 4096, 'below': 'below.png', 'edge': None, 'paper': {'dark': 'assets/paper/default-dark.jpg'}, 'css': '.a{}'},
    path=lambda b, stamp, name: os.path.join(b.repo, name) if (stamp, name) == ('ab12', 'below.png') else None,
    draw=lambda b, labels=(), title=None, compass=None, signs=None: {'labels': {e['id']: {'says': e['label']['text']} for e in labels}, 'title': title},
    crossed=lambda b, stamp, arrows: [a['id'] for a in arrows] if stamp == 'ab12' else None)
PAGE = '<!doctype html><style>a{}</style><script>const T = "__TOKEN__"</script>'


def git(repo, *args):
    subprocess.run(['git', '-C', repo, '-c', 'user.name=t', '-c', 'user.email=t@example.com', *args], check=True, capture_output=True)


class Served(Repo):
    """A server of a checkout with one map."""

    def setUp(self):
        super().setUp()
        page = os.path.join(self.repo, 'edit.html')
        with open(page, 'w') as fh:
            fh.write(PAGE)
        for p in (mock.patch.object(edit, 'pic', lambda: PIC), mock.patch.object(edit, 'PAGE', page)):
            p.start()
            self.addCleanup(p.stop)
        self.editor = edit.Editor(self.repo, TOKEN)
        self.server = edit.Server(0, self.editor)
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        threading.Thread(target=self.server.serve_forever, kwargs={'poll_interval': 0.01}, daemon=True).start()

    def raw(self, method, path, body=None, **headers):
        port = self.server.server_address[1]
        c = http.client.HTTPConnection('127.0.0.1', port, timeout=10)
        self.addCleanup(c.close)
        c.putrequest(method, path, skip_host=True)
        for k, v in {'Host': f'127.0.0.1:{port}', 'X-Edit-Token': TOKEN, 'Content-Length': str(len(body or b'')), **headers}.items():
            if v is not None:
                c.putheader(k, v)
        c.endheaders()
        with contextlib.suppress(OSError):        # refused by its size before it was read
            c.send(body or b'')
        r = c.getresponse()
        return r.status, r.read(), r.headers

    def call(self, method, path, body=None, **headers):
        code, data, _ = self.raw(method, path, None if body is None else json.dumps(body).encode(), **headers)
        return code, json.loads(data)


class Guard(Served):
    def test_a_call_needs_the_token_the_host_and_the_origin(self):
        port = self.server.server_address[1]
        self.assertEqual(self.call('GET', '/api/lists')[0], 200)
        self.assertEqual(self.call('GET', '/api/lists', Host=f'localhost:{port}', Origin=f'http://localhost:{port}')[0], 200)
        for bad in ({'X-Edit-Token': None}, {'X-Edit-Token': 'x'}, {'X-Edit-Token': 'é'}, {'Host': None}, {'Host': 'evil.example'}, {'Host': '127.0.0.1'},
                    {'Origin': 'http://evil.example'}, {'Origin': 'null'}, {'Origin': f'https://127.0.0.1:{port}'}):
            code, got = self.call('GET', '/api/lists', **bad)
            self.assertEqual((code, list(got)), (403, ['error']), bad)
        self.assertEqual(self.raw('GET', '/', Host='evil.example')[0], 403)

    def test_only_the_calls_of_the_list_are_answered(self):
        for method, path in (('GET', '/api/none'), ('POST', '/api/start'), ('DELETE', '/api/map/230/0'), ('GET', '/edit.html'), ('GET', '/zones/230/0/labels.json'),
                             ('GET', '/api/map/230/0/x'), ('GET', '/api/map/231/0'), ('GET', '/api/map/..%2f0'), ('PUT', '/')):
            self.assertEqual(self.call(method, path)[0], 404, path)
        self.assertEqual(self.raw('OPTIONS', '/api/lists')[0], 501)
        self.assertEqual(self.raw('HEAD', '/')[0], 501)

    def test_no_answer_lets_another_site_in(self):
        for path in ('/', '/api/lists'):
            headers = self.raw('GET', path, **{'Origin': None})[2]
            self.assertFalse([k for k in headers if k.lower().startswith('access-control')])
        code, data, headers = self.raw('GET', '/')
        policy = headers['Content-Security-Policy']
        self.assertIn(b'const T = "the-token"', data)
        self.assertRegex(policy, r"default-src 'none'; script-src 'sha256-[\w+/=]+';")
        self.assertNotIn('unsafe-eval', policy)

    def test_a_body_that_is_too_large_or_no_json_is_refused(self):
        self.assertEqual(self.raw('PUT', '/api/open', b'{}', **{'Content-Length': str(edit.BODY + 1)})[0], 413)
        for bad in (b'{', b'[]', b'{"open": NaN}', b'{"open": 5}', b'\xff'):
            self.assertEqual(self.raw('PUT', '/api/open', bad)[0], 400, bad)
        self.assertEqual(self.call('POST', f'/api/save/{MAP}', {'state': {}})[0], 400)

    def test_a_kept_connection_answers_again_and_one_with_a_body_left_unread_is_closed(self):
        c = http.client.HTTPConnection('127.0.0.1', self.server.server_address[1], timeout=10)
        self.addCleanup(c.close)
        for _ in range(3):
            c.request('PUT', '/api/open', '{"open": []}', {'X-Edit-Token': TOKEN})
            r = c.getresponse()
            self.assertEqual((r.status, r.read(), r.headers['Connection']), (200, b'{}', None))
        c.request('PUT', '/api/open', '{"open": []}', {'X-Edit-Token': 'no'})
        self.assertEqual(c.getresponse().headers['Connection'], 'close')

    def test_a_picture_needs_the_token_and_is_one_of_ours(self):
        os.makedirs(os.path.join(self.repo, 'assets/paper'))
        os.makedirs(os.path.join(self.repo, 'img/maps'))
        for f in ('below.png', 'assets/paper/default-dark.jpg', 'img/maps/230.png'):
            with open(os.path.join(self.repo, f), 'wb') as fh:
                fh.write(b'px')
        for path in (f'/pic/{MAP}/ab12/below.png', '/asset/default-dark.jpg'):
            self.assertEqual(self.raw('GET', path, **{'X-Edit-Token': TOKEN})[0], 403)      # by the URL alone
            code, data, headers = self.raw('GET', f'{path}?t={TOKEN}')
            self.assertEqual((code, data, 'immutable' in headers['Cache-Control']), (200, b'px', True), path)
        for path in (f'/pic/{MAP}/ab12/other.png', '/pic/231/0/ab12/below.png', f'/pic/{MAP}/../below.png', f'/pic/{MAP}/ab12/..%2f..%2fimg%2fmaps%2f230.png',
                     '/asset/230.png', '/asset/../img/maps/230.png', '/asset/img/maps/230.png', '/img/maps/230.png', f'/pic/{MAP}/job-1/before.webp'):
            self.assertEqual(self.raw('GET', f'{path}?t={TOKEN}')[0], 404, path)
        os.symlink('/etc/hostname', os.path.join(self.repo, 'assets/paper/default-light.jpg'))
        self.assertEqual(self.raw('GET', f'/asset/default-light.jpg?t={TOKEN}')[0], 404)


class Calls(Served):
    def test_a_connection_that_the_page_dropped_is_no_traceback_and_another_fault_is(self):
        for fault, told in ((ConnectionResetError(), False), (ConnectionAbortedError(), False), (ValueError('x'), True)):
            with contextlib.redirect_stderr(io.StringIO()) as err:
                try:
                    raise fault
                except Exception:
                    self.server.handle_error(None, ('127.0.0.1', 1))
            self.assertEqual('Traceback' in err.getvalue(), told)

    def test_the_start_has_the_maps_and_the_tabs(self):
        self.assertEqual(self.call('PUT', '/api/open', {'open': [MAP, '999/9', MAP]}), (200, {}))
        got = self.call('GET', '/api/start')[1]
        self.assertEqual((got['open'], [m['map'] for m in got['maps']], got['drafts'], got['styles']), ([MAP], [MAP], [], [{'id': 'building'}]))
        self.assertIn('.rm-mt-', got['css'])
        self.assertIn('shadowreign', got['themes'])

    def test_tabs_that_are_kept_at_the_same_time_do_not_meet_in_one_file(self):
        faults = []
        def keep():
            try:
                for _ in range(100):
                    self.server.editor.put_open({'open': [MAP]})
            except OSError as e:
                faults.append(e)
        threads = [threading.Thread(target=keep) for _ in range(4)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        self.assertEqual((faults, self.server.editor.open()), ([], [MAP]))

    def test_the_start_has_the_stencils_and_the_kinds(self):
        got = self.call('GET', '/api/start')[1]
        self.assertIn({'id': 'pond', 'name': 'Pond or spring', 'layer': 'water', 'class': 'rm-f-pond', 'closed': True, 'attrs': {}}, got['kinds'])
        self.assertEqual({'id', 'name', 'size', 'anchor', 'attrs', 'symbol', 'glow', 'kind', 'kind_name'}, set(got['stencils'][0]))
        by = {s['id']: s for s in got['stencils']}
        self.assertEqual([(by[i].get('glow'), by[i].get('kind')) for i in ('one-way', 'two-way', 'bush-2', 'ship-ferry')], [('arrow', 'red-arrow')] * 2 + [('paper', 'bush'), (None, None)])
        self.assertTrue(by['one-way']['outline'].startswith('M') and 'rm-glow' not in by['one-way']['symbol'])
        self.assertIn('rm-f-water', got['gives_way'])
        self.assertEqual([s['id'] for s in got['stencils'] if s['attrs'] == {'data-live': 'ship'}], ['ship-airship', 'ship-ferry', 'ship-manaclipper'])
        self.assertEqual({s['id']: s['zones'] for s in got['stencils'] if 'zones' in s}, {'tower-horutoto': [115, 95], 'crag': [102, 108, 117], 'watchtower-aht-urhgan': [51, 52], 'watchtower-whitegate': [51, 52],
                          'giant-clam': [173], 'tower-beaucedine': [111, 136, 134], 'gate-reisenjima': [291], 'great-root': [275, 274, 133, 189], 'teleporter-aht-urhgan': [72, 73, 74, 75, 76],
                          **dict.fromkeys(('wave-red', 'wave-green', 'wave-blue', 'wave-purple', 'wave-white'), [9]),
                          **dict.fromkeys(('spire', 'grid-edge-1', 'grid-edge-2', 'grid-edge-3'), [16, 18, 20, 22]), **dict.fromkeys(('mesh-edge-1', 'mesh-edge-2', 'mesh-edge-3', 'mesh-edge-4'), [38]), **dict.fromkeys(('pine-1', 'pine-2'), [104, 82]), **{f'burrow-{n}': [105, 84] for n in ('hill', 'door-south-west', 'door-south-east', 'door-north-west', 'door-north-east')}})

    def test_a_shape_that_compose_does_not_draw_is_said_and_nothing_written(self):
        doc = self.call('GET', f'/api/map/{MAP}')[1]
        state = doc['base']['state']
        state['decor']['items'].append({'id': 'x', 'area': None, 'layer': 'water', 'tag': 'image', 'attrs': {}, 'inside': None})
        code, got = self.call('POST', f'/api/save/{MAP}', {'state': state, 'base': doc['base']})
        self.assertEqual((code, got['error']), (400, 'The shape x: a decor has no image on a layer water.'))
        self.assertFalse(os.path.exists(os.path.join(self.b.zone, 'decor.svg')))

    def test_a_map_a_draft_and_a_save(self):
        doc = self.call('GET', f'/api/map/{MAP}')[1]
        self.assertEqual((doc['name'], doc['draft'], doc['behind'], doc['problems'], doc['generated']['title']['at']), ("Southern San d'Oria", None, [], [], [1024, 80]))
        self.assertEqual(doc['pics'], {'stamp': 'ab12', 'size': 4096, 'below': f'/pic/{MAP}/ab12/below.png?t={TOKEN}', 'edge': None,
                                       'paper': {'dark': f'/asset/default-dark.jpg?t={TOKEN}'}, 'css': '.a{}'})
        state, base = json.loads(json.dumps(doc['base']['state'])), doc['base']
        state['labels'][0]['label']['text'] = 'Out'
        self.assertEqual(self.call('POST', f'/api/draw/{MAP}', {'labels': state['labels'][:1], 'title': {}})[1],
                         {'labels': {state['labels'][0]['id']: {'says': 'Out'}}, 'title': {}})
        self.assertEqual(self.call('POST', f'/api/crossed/{MAP}', {'stamp': 'ab12', 'arrows': [{'id': 'one-way'}]}), (200, {'crossed': ['one-way']}))
        self.assertEqual([self.call('POST', f'/api/crossed/{MAP}', body)[0] for body in ({}, {'arrows': []}, {'stamp': 'ab12', 'arrows': 7}, {'stamp': 'ab11', 'arrows': []})], [400, 400, 400, 404])
        self.assertEqual(list(self.call('PUT', f'/api/draft/{MAP}', {'state': {**state, 'later': 1}, 'base': base})[1]), ['saved'])
        self.assertEqual(self.call('GET', f'/api/map/{MAP}')[1]['draft']['state']['later'], 1)
        code, got = self.call('POST', f'/api/save/{MAP}', {'state': state, 'base': base})
        self.assertEqual((code, got['job'], got['doc']['draft'], got['doc']['base']['state']['labels'][0]['by_hand']), (200, None, None, True))
        code, got = self.call('POST', f'/api/save/{MAP}', {'state': state, 'base': base})
        self.assertEqual((code, got['files']), (409, ['labels.json']))
        state['labels'][1]['label']['text'] = 'Mine'
        got = self.call('POST', f'/api/rebase/{MAP}', {'state': state, 'base': base})[1]
        self.assertEqual((got['both'], got['state']['labels'][1]['label']['text']), ([], 'Mine'))
        self.assertEqual(self.call('POST', f'/api/save/{MAP}', {'state': got['state'], 'base': got['doc']['base']})[0], 200)
        self.call('PUT', f'/api/draft/{MAP}', {'state': state, 'base': base})
        self.assertEqual((self.call('DELETE', f'/api/draft/{MAP}'), self.call('GET', '/api/lists')[1]['drafts']), ((200, {}), []))

    def test_a_save_and_a_compose_are_kept_under_the_name_of_who_saved(self):
        work = lambda: self.call('GET', '/api/lists')[1]['work']
        doc = self.call('GET', f'/api/map/{MAP}')[1]
        self.assertEqual(work(), {})
        for who, text, want in ((None, 'A', {}), (7, 'B', {}), ('Spalose', 'C', {'Spalose': {MAP: 'saved'}})):
            state = json.loads(json.dumps(doc['base']['state']))
            state['labels'][0]['label']['text'] = text
            code, got = self.call('POST', f'/api/save/{MAP}', {'state': state, 'base': doc['base'], 'who': who})
            self.assertEqual((code, work()), (200, want))
            doc = got['doc']
        with mock.patch.object(self.editor.jobs, '_compose', lambda job: self.write('map.svg', '<svg n="2"/>') or {}):
            i = self.call('POST', f'/api/compose/{MAP}')[1]['job']
            while self.call('GET', f'/api/job/{i}')[1]['state'] != 'done':
                time.sleep(.01)
        self.assertEqual(work(), {'Spalose': {MAP: 'composed'}})

    def test_the_first_name_gets_the_maps_that_are_not_committed(self):
        git(self.repo, 'init', '-q')
        git(self.repo, 'add', 'zones')
        git(self.repo, '-c', 'user.name=t', '-c', 'user.email=t@example.com', 'commit', '-qm', 'x')
        self.write('title.json', '{}')
        self.assertEqual(self.call('POST', '/api/who', {})[0], 400)
        for who in ('Spalose', 'Akaden'):
            self.assertEqual(self.call('POST', '/api/who', {'who': who}), (200, {}))
            self.assertEqual(self.call('GET', '/api/lists')[1]['work'], {'Spalose': {MAP: 'saved'}})

    def test_what_a_tool_says_of_a_broken_file_reaches_the_person(self):
        self.write('labels.json', '{"half')
        code, got = self.call('GET', f'/api/map/{MAP}')
        self.assertEqual(code, 400)
        self.assertTrue(got['error'].startswith('labels.json cannot be read'), got)
        with mock.patch.object(PIC, 'styles', side_effect=SystemExit('no tokens')):
            self.assertEqual(self.call('GET', '/api/start'), (500, {'error': 'no tokens'}))
        with mock.patch.object(PIC, 'styles', side_effect=KeyError('x')), self.assertLogs('mapgen.edit'):
            self.assertEqual(self.call('GET', '/api/start')[0], 500)

    def test_what_is_not_committed_is_listed_by_map(self):
        git(self.repo, 'init', '-q')
        git(self.repo, 'add', 'zones')
        git(self.repo, 'commit', '-qm', 'x')
        self.assertEqual(edit.changed(self.repo), [])
        self.write('labels.json', '{}')
        os.makedirs(os.path.join(self.b.zone, 'renders'))
        for name in ('renders/map.webp', '../zone.json', '../é b.txt'):
            self.write(name, 'x')
        self.assertEqual(edit.changed(self.repo), [{'map': '230', 'files': ['zone.json', 'é b.txt']}, {'map': MAP, 'files': ['labels.json', 'renders/map.webp']}])


class Jobs(Repo):
    def setUp(self):
        super().setUp()
        self.now, self.most, self.ran, self.go = [], 0, [], threading.Event()
        self.code, self.lock = 0, threading.Lock()
        real = subprocess.run

        def run(cmd, **kw):
            if cmd[0] == 'git':
                return real(cmd, **kw)
            key = cmd[-1]
            with self.lock:
                self.assertNotIn(key, self.now)
                self.now.append(key)
                self.most = max(self.most, len(self.now))
                self.ran.append(key)
            self.go.wait(10)
            self.picture((9, 9, 9), key)
            with self.lock:
                self.now.remove(key)
            return types.SimpleNamespace(returncode=self.code, stdout=b'Traceback (most recent call last):\n  File "x"\nzones/x/drawing.svg: not a valid drawing\n')
        for p in (mock.patch.object(edit.subprocess, 'run', run), mock.patch.object(edit.picture, 'render', lambda svg, repo: Image.new('RGB', (4, 4), (1, 2, 3)))):
            p.start()
            self.addCleanup(p.stop)
        self.jobs = edit.Jobs(self.repo)

    def picture(self, colour, key=MAP):
        p = os.path.join(self.repo, 'zones', *key.split('/'), 'renders', 'map.webp')
        os.makedirs(os.path.dirname(p), exist_ok=True)
        Image.new('RGB', (4, 4), colour).save(p, lossless=True)

    def wait(self, i, *states):
        for _ in range(1000):
            job = self.jobs.get(i)
            if job['state'] in states:
                return job
            time.sleep(0.005)
        self.fail(f'still {job}')

    def test_a_job_keeps_the_picture_from_before_and_after(self):
        self.go.set()
        self.picture((200, 0, 0))
        job = self.wait(self.jobs.start(MAP), 'done', 'failed')
        self.assertEqual((job['state'], self.ran), ('done', [MAP]), job)
        for k, red in (('before', 200), ('after', 9)):
            name = re.fullmatch(rf'/pic/{MAP}/(job-\d+)/{k}\.webp', job[k])
            with Image.open(os.path.join(self.jobs.folder(MAP), name[1], f'{k}.webp')) as im:
                self.assertAlmostEqual(im.convert('RGB').getpixel((0, 0))[0], red, delta=3)

    def test_a_map_svg_newer_than_its_picture_is_drawn_for_the_before(self):
        self.picture((200, 0, 0))
        data = lambda: Image.open(io.BytesIO(edit.before_of(self.b))).convert('RGB').getpixel((0, 0))[0]
        git(self.repo, 'init', '-q')
        git(self.repo, 'add', 'zones')
        git(self.repo, 'commit', '-qm', 'x')
        later = time.time() + 60
        os.utime(os.path.join(self.b.zone, 'map.svg'), (later, later))
        self.assertGreater(data(), 190)           # as git has them: a clone writes them in any order
        self.write('map.svg', '<svg />')
        os.utime(os.path.join(self.b.zone, 'map.svg'), (later, later))
        self.assertLess(data(), 10)

    def test_two_at_a_time_and_one_map_never_twice(self):
        for m in (1, 2):
            os.makedirs(os.path.join(self.repo, 'zones', '230', str(m)))
        first = self.jobs.start(MAP)
        self.wait(first, 'runs')
        second = self.jobs.start(MAP)             # reads what was saved since the first began
        self.assertNotEqual(first, second)
        self.assertEqual(self.jobs.start(MAP), second)
        rest = [self.jobs.start(f'230/{m}') for m in (1, 2)]
        time.sleep(0.05)
        self.assertEqual(self.jobs.get(second)['state'], 'waits')
        self.go.set()
        for i in (first, second, *rest):
            self.assertEqual(self.wait(i, 'done', 'failed')['state'], 'done')
        self.assertEqual((self.most, self.ran.count(MAP)), (2, 2))

    def test_a_failure_says_the_last_words_and_leaves_the_next_job_be(self):
        self.go.set()
        self.code = 1
        with self.assertLogs('mapgen.edit', 'WARNING'):
            job = self.wait(self.jobs.start(MAP), 'done', 'failed')
        self.assertEqual((job['state'], job['said'], self.ran), ('failed', 'zones/x/drawing.svg: not a valid drawing', [MAP]))
        self.code = 0
        self.assertEqual(self.wait(self.jobs.start(MAP), 'done', 'failed')['state'], 'done')
        self.assertEqual(edit.said('a.svg: not valid:\n  line 5\n'), 'a.svg: not valid:\nline 5')
        with self.assertRaises(edit.Refused):
            self.jobs.get('99')

    def test_a_compose_that_fails_sends_no_role_back_to_work(self):
        from tools.mapgen import review
        files = sorted(os.listdir(self.b.zone))
        with mock.patch('tools.mapgen.compose.build', side_effect=SystemExit('no valid drawing')), mock.patch.object(review, '_save') as saved, \
                self.assertRaisesRegex(SystemExit, '^no valid drawing$'):
            edit.main(['--compose', MAP], self.repo)
        self.assertEqual((saved.called, sorted(os.listdir(self.b.zone))), (False, files))

    def test_only_the_last_pictures_of_a_map_are_kept(self):
        self.go.set()
        for _ in range(edit.KEEP + 2):
            self.wait(self.jobs.start(MAP), 'done')
        self.assertEqual(len(os.listdir(self.jobs.folder(MAP))), edit.KEEP)


class Command(Served):
    def main(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), mock.patch.object(edit.webbrowser, 'open') as shown:
            code = edit.main(list(argv), self.repo)
            for t in threading.enumerate():
                if getattr(t, '_target', None) is shown:
                    t.join()
        return code, out.getvalue(), shown.call_args_list

    def test_a_second_one_opens_the_page_that_is_there(self):
        note = editdoc.folder(self.repo, 'server.json')
        edit.atomic_write(note, json.dumps({'url': self.server.url, 'pid': 1}))
        code, said, shown = self.main('230')
        self.assertEqual((code, said, shown), (0, f'The editor is already open: {self.server.url}\n', [mock.call(self.server.url)]))
        self.assertEqual(self.editor.open(), [MAP])
        self.assertEqual(self.main('--no-browser')[2], [])

    def test_a_note_of_a_server_that_is_gone_or_anothers_counts_for_nothing(self):
        note = editdoc.folder(self.repo, 'server.json')
        self.assertIsNone(edit.running(self.repo))
        for text in ('{', '{"url": "http://127.0.0.1:1/"}', '{"url": "http://example.com/"}', '[]'):
            edit.atomic_write(note, text)
            self.assertIsNone(edit.running(self.repo), text)
        edit.atomic_write(note, json.dumps({'url': self.server.url}))
        self.assertEqual(edit.running(self.repo), self.server.url)
        self.editor.sign = 'another'
        self.assertIsNone(edit.running(self.repo))

    def test_it_starts_and_says_what_is_missing_and_how_to_stop(self):
        with mock.patch.object(edit.Server, 'serve_forever', side_effect=KeyboardInterrupt), mock.patch.object(edit, 'missing', lambda: ['No fonts']):
            code, said, shown = self.main('--port', '0')
        self.assertEqual(code, 0)
        self.assertRegex(said, r'^No fonts\nThe map editor: http://127\.0\.0\.1:\d+/\nClose this window or press Ctrl\+C to stop\.\nStopped')
        self.assertEqual(len(shown), 1)
        self.assertFalse(os.path.exists(editdoc.folder(self.repo, 'server.json')))

    def test_a_page_goes_on_after_the_editor_was_started_again(self):
        first = edit.Editor(self.repo).token
        self.assertEqual((edit.Editor(self.repo).token, len(first)), (first, 32))
        edit.atomic_write(editdoc.folder(self.repo, 'token'), '')
        self.assertNotEqual(edit.Editor(self.repo).token, first)

    def test_a_port_that_is_taken_is_said_when_it_was_asked_for(self):
        with self.assertRaisesRegex(SystemExit, 'cannot be used'):
            self.main('--port', str(self.server.server_address[1]))
        with self.assertRaisesRegex(SystemExit, 'no finished map'):
            self.main('231/0')

    def test_what_is_missing_comes_with_its_line(self):
        with mock.patch.object(edit.shutil, 'which', lambda _: None), mock.patch('tools.mapgen.downloads.fonts_missing', lambda: ['Crimson Pro']):
            self.assertEqual([re.search('`(.*)`', x)[1] for x in edit.missing()], ['mg install rsvg', 'mg install fonts'])


del Repo                                          # its own tests are test_editdoc's

if __name__ == '__main__':
    unittest.main()
