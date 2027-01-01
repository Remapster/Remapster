"""SPEC 34: mapgen-artifacts/, the scripts and data files of the roles and the run's record in git: what is taken and what is not,
nothing personal in it, a run that ends, fails or whose debrief breaks, the next run's sandbox, `mapgen fresh`, and by hand."""
import contextlib
import io
import json
import ntpath
import os
import shutil
import subprocess
import unittest
from unittest import mock

from tools.mapgen import advance as A, artifacts as AF, cli, debrief as D, history as H, notes as N, ops, review as R
from tools.mapgen import run as U, sandbox as S, session as SN, zonereview as Z
from tools.mapgen.agent import ximap as X
from tools.mapgen.tests import test_debrief as TD
from tools.mapgen.tests import test_run as TR
from tools.mapgen.tests import test_zonerun as TZ

SVG = '<svg xmlns="http://www.w3.org/2000/svg"><path d="M0,0"/></svg>'


def collect(b, how='ended'):
    out = []
    AF.write(AF.gather(b, how, out), out)
    return out


def command(root, *argv, main=AF.main):
    """(exit code, output) of `mapgen artifacts`, in the checkout `root`."""
    with contextlib.chdir(root), contextlib.redirect_stdout(io.StringIO()) as out:
        code = main(list(argv))
    return code, out.getvalue()


class Files:
    """Fake roles that write in scratch/: {role: {path: text or bytes}}, each time they start."""
    def makes(self, **files):
        self.scratch = files
        real, test = U.Fake.launch, self

        def launch(how, b, role, *a, **kw):
            for rel, data in test.scratch.get(role.replace('-', '_'), {}).items():
                test.put(os.path.join(S.folder_of(b, role), 'scratch', rel), data)
            return real(how, b, role, *a, **kw)
        p = mock.patch.object(U.Fake, 'launch', launch)
        p.start()
        self.addCleanup(p.stop)

    @staticmethod
    def put(p, data):
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'wb') as fh:
            fh.write(data if isinstance(data, bytes) else data.encode())

    def has(self, b=None):
        top = os.path.join((b or self.b).zone, AF.FOLDER)
        return sorted(os.path.relpath(os.path.join(d, n), top).replace(os.sep, '/') for d, _, fs in os.walk(top) for n in fs)

    def text(self, rel, b=None):
        with open(os.path.join((b or self.b).zone, AF.FOLDER, rel), encoding='utf-8') as fh:
            return fh.read()

    def record(self, b=None):
        return AF.read_record(os.path.join((b or self.b).zone, AF.FOLDER))

    def clean_tree(self):
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')


class Run(Files, TD.Base):
    def test_a_run_that_ends(self):
        self.makes(cartographer={'build.py': 'print(1)\n', 'sub/pts.json': '[1, 2]', 'old.svg': SVG, 'x.png': b'\x89PNG\0', 'x.json': '{}'},
                   surveyor={'cover-history/001/cover.txt': 'x', 'probe.txt': 'x', 'mk.py': 'a = 1\r\n'})
        self.can('cartographer', 1, exit='1 0', **{'drawing.svg': TR.TS.PX_DRAWING})
        self.review(1, [TR.MED])
        self.review(2, changes=TR.FIXED)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.has(), ['cartographer/build.py', 'cartographer/sub/pts.json', 'run.json', 'surveyor/mk.py'])
        self.assertEqual(self.text('surveyor/mk.py'), 'a = 1\n')
        self.assertIn(f'{AF.FOLDER}: 3 files of the roles', text)
        self.clean_tree()
        self.assertIn(f'zones/900/0/{AF.FOLDER}/run.json', self.git('show', '--name-only', '--format=%s', 'HEAD').splitlines())
        doc = self.record()
        self.assertEqual((doc['format'], doc['map'], doc['run'], doc['outcome']),
                         ('remapster-run-record/1', '900/0', SN.load(self.b)['started'], 'ended'))
        self.assertEqual([(x['role'], x['round'], len(x['crashed'])) for x in doc['sessions'] if x['role'] == 'cartographer'],
                         [('cartographer', 0, 1), ('cartographer', 1, 0)])
        self.assertEqual([x['sent_back_to'] for x in doc['rounds']], ['cartographer', None])
        self.assertEqual([x['step'] for x in doc['steps']].count('debrief'), 1)       # though it is not in run.json yet then
        self.assertEqual(doc['files']['cartographer']['files'], {'build.py': 9, 'sub/pts.json': 6})
        self.assertNotRegex(self.text('run.json'), r'/tmp|/home|fake-|session_total|account')
        self.assertEqual(self.go()[0], 0)
        self.clean_tree()

    def test_the_fields_of_the_record(self):
        """Later studies read these over many maps: one may be added, none may go or change its meaning without a new format."""
        self.review(1)
        self.assertEqual(self.go()[0], 0)
        doc = self.record()
        self.assertEqual(list(doc), ['format', 'map', 'run', 'ended', 'outcome', 'end', 'mapgen', 'launcher', 'sessions', 'steps', 'rounds',
                                     'files'])
        self.assertEqual(list(doc['sessions'][0]), ['role', 'round', 'part', 'why', 'new_session', 'model', 'start', 's', 'api_s', 'turns',
                                                    'tokens', 'cost_usd', 'refused', 'crashed'])
        self.assertEqual(list(doc['rounds'][0]), ['loop', 'round', 'open', 'sent_back_to', 'sends', 'cells_needed', 'cells_opened'])

    def test_tokens_model_and_cost(self):
        self.put(os.path.join(self.b.root, 'sessions', 'c.json'), json.dumps(
            {'modelUsage': {'claude-small': {'costUSD': 0.1}, 'claude-big': {'costUSD': 2}},
             'usage': {'output_tokens_details': {'thinking_tokens': 3}}}))
        use = {'input_tokens': 1, 'cache_creation_input_tokens': 2, 'cache_read_input_tokens': 4, 'output_tokens': 8}
        doc = {'roles': {'cartographer': {'session': None, 'runs': [
            {'round': 0, 'why': 'build', 'launched_at': '2026-12-23T10:00:00', 'parts': [
                {'result': 'sessions/c.json', 'usage': use, 'wall_s': 60, 'num_turns': 5, 'cost_usd': 2.1, 'duration_api_ms': 30000},
                {'result': 'sessions/gone.json', 'start': '2026-12-23T10:02:00', 'wall_s': 6}],
             'failed_launches': [{'at': 'x', 'why': 'exit 1: /home/me/x', 'wall_s': 3, 'usage': use, 'cost_usd': .5, 'cost_estimated': True}]}]}}}
        a, b = AF._sessions(self.b, doc, AF.Private(self.b, doc, self.b.root).clean)
        self.assertEqual((a['model'], a['tokens'], a['s'], a['api_s'], a['turns'], a['cost_usd']),
                         ('claude-big', {'input': 1, 'cache_write': 2, 'cache_read': 4, 'output': 8, 'thinking': 3}, 60, 30.0, 5, 2.1))
        self.assertEqual((a['crashed'][0]['estimated'], a['crashed'][0]['tokens']['output'], a['crashed'][0]['why']), (True, 8, 'exit 1: ~/x'))
        self.assertEqual((b['part'], b['model'], b['tokens'], b['s'], b['crashed'], b['new_session']), (2, None, None, 6, [], False))

    def test_a_debrief_that_breaks(self):
        self.makes(cartographer={'build.py': 'print(1)\n'})
        self.review(1)
        with mock.patch.object(D, 'known', side_effect=ValueError('a bug')):
            code, text = self.go()
        self.assertEqual((code, self.has()), (0, ['cartographer/build.py', 'run.json']), text)
        self.clean_tree()

    def test_collecting_that_breaks_stops_nothing(self):
        self.makes(cartographer={'build.py': 'print(1)\n'})
        self.review(1)
        with mock.patch.object(AF, '_gather', side_effect=PermissionError('no')), self.assertLogs('mapgen', 'WARNING'):
            code, text = self.go()
        self.assertEqual((code, self.has(), len(self.issues())), (0, [], 1), text)
        self.assertIn('not collected, the run goes on without', text)
        self.assertTrue(D.closed(self.b))

    def test_a_file_that_cannot_be_read(self):
        self.review(1)
        self.assertEqual(self.go()[0], 0)
        self.put(os.path.join(S.folder_of(self.b, 'cartographer'), 'scratch', 'a.py'), 'a')
        self.put(os.path.join(S.folder_of(self.b, 'cartographer'), 'scratch', 'b.py'), 'b')
        real = open

        def no(p, *a, **kw):
            if str(p).endswith('a.py'):
                raise PermissionError(13, 'no')
            return real(p, *a, **kw)
        with mock.patch.object(AF, 'open', no, create=True), self.assertLogs('mapgen', 'WARNING') as said:
            collect(self.b)
        self.assertEqual(self.has(), ['cartographer/b.py', 'run.json'])
        self.assertIn('cartographer/a.py (PermissionError)', said.output[0])

    def test_a_run_that_failed_and_goes_on(self):
        self.settings(agentRetries=0)
        self.makes(surveyor={'mk.py': 'a'}, cartographer={'build.py': 'half'})
        self.can('cartographer', 1, exit='1', **{'drawing.svg': TR.TS.PX_DRAWING})
        self.assertEqual(self.go()[0], 1)
        self.assertEqual((self.has(), self.record()['outcome']), (['cartographer/build.py', 'run.json', 'surveyor/mk.py'], 'failed'))
        self.clean_tree()
        os.remove(os.path.join(self.canned.name, 'cartographer-r0', 'exit'))
        self.scratch['cartographer'] = {'build.py': 'whole'}
        self.review(1)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual((self.text('cartographer/build.py'), self.record()['outcome']), ('whole', 'ended'))
        for role in S.ORDER:                      # the files are of its own run
            self.assertFalse(os.path.exists(os.path.join(S.folder_of(self.b, role), AF.FOLDER)), role)
        self.clean_tree()

    def test_a_role_that_never_came_to_work_keeps_what_it_had(self):
        self.review(1)
        self.assertEqual(self.go()[0], 0)
        doc = SN.load(self.b)
        top = os.path.join(self.b.zone, AF.FOLDER)
        collect(self.b)
        self.put(os.path.join(top, 'cartographer', 'old.py'), 'old')
        self.put(os.path.join(top, 'run.json'), json.dumps({'run': '2026-01-01T00:00:00', 'files': {
            'cartographer': {'run': '2026-01-01T00:00:00', 'files': {'old.py': 3}}}}))
        for k in ('finished', 'end'):
            doc['roles']['cartographer']['runs'][0].pop(k, None)
        SN.save(self.b, doc)
        collect(self.b, 'failed')
        self.assertIn('cartographer/old.py', self.has())


class Next(Files, TD.Base):
    def again(self):
        """The first run is over; the cartographer gets a remark, so that it and what comes after it run again."""
        SN.put(self.b, started='2026-12-01T10:00:00')
        shutil.rmtree(os.path.join(self.b.zone, AF.FOLDER))
        collect(self.b)
        self.git('add', '-A', '--', 'zones')
        self.git('commit', '-q', '-m', 'the first run', env={**os.environ, **TR.ME})
        N.add_note(self.b, 'cartographer', {'id': 'gate', 'by': 'Akaden', 'kind': 'note', 'why': 'x', 'text': 'The gate is open.'})
        self.review(1, remarks={'cartographer:gate': 'followed'})

    def test_the_next_run(self):
        self.makes(surveyor={'mk.py': 'a'}, cartographer={'build.py': 'print("game art")', 'gone.py': 'x', 'floor.geojson': '{"a": 1}'})
        self.review(1)
        self.assertEqual(self.go()[0], 0)
        self.again()
        self.scratch['cartographer'] = {'new.py': 'y'}
        code, text = self.go()
        self.assertEqual(code, 0, text)
        # its own files, in a folder of its own; a line in the first message, none of their text
        box = S.folder_of(self.b, 'cartographer')
        self.assertEqual(sorted(os.listdir(os.path.join(box, AF.FOLDER))), ['build.py', 'floor.geojson', 'gone.py'])
        with open(os.path.join(box, AF.FOLDER, 'build.py')) as fh:
            self.assertEqual(fh.read(), 'print("game [...]")')
        said = self.message('cartographer', 1)
        self.assertIn(f'{AF.FOLDER}/: scripts and data files your role made in the run of 2026-12-01. Reading them is optional', said)
        self.assertNotIn('print', said)
        # no input: not listed, no change, no failed check
        with open(os.path.join(box, 'MANIFEST.txt')) as fh:
            self.assertNotIn(AF.FOLDER, fh.read())
        self.assertEqual(S.verify(box, self.root, pin=False), [])
        self.assertEqual(SN.last_run(self.b, 'cartographer')['changed_inputs'], [])
        self.assertFalse(os.path.exists(os.path.join(S.folder_of(self.b, 'reviewer'), AF.FOLDER)))       # it had made none
        # who ran again has only its new files; who did not keeps its own
        self.assertEqual(self.has(), ['cartographer/new.py', 'run.json', 'surveyor/mk.py'])
        doc = self.record()
        self.assertEqual((doc['files']['surveyor']['run'], doc['files']['cartographer']['run']), ('2026-12-01T10:00:00', doc['run']))
        self.assertGreater(doc['run'], '2026-12-01T10:00:00')
        self.clean_tree()

    def test_a_refresh_leaves_them_and_reports_nothing(self):
        self.makes(cartographer={'build.py': 'x'})
        self.review(1)
        self.assertEqual(self.go()[0], 0)
        self.again()
        self.review(1, [TR.MED], remarks={'cartographer:gate': 'followed'})
        self.review(2, changes=TR.FIXED)
        real = U.Fake.launch

        def launch(how, b, role, *a, **kw):       # the role may do with them what it likes
            p = os.path.join(S.folder_of(b, role), AF.FOLDER, 'build.py')
            if os.path.exists(p):
                with open(p, 'a') as fh:
                    fh.write('y')
            return real(how, b, role, *a, **kw)
        with mock.patch.object(U.Fake, 'launch', launch):
            code, text = self.go()
        self.assertEqual((code, len(SN.runs(self.b, 'cartographer'))), (0, 2), text)
        e = SN.last_run(self.b, 'cartographer')
        self.assertFalse([x for x in e['changed_inputs'] if AF.FOLDER in x])
        self.assertEqual((e['saved'], 'artifacts' in e), ({}, False))
        with open(os.path.join(S.folder_of(self.b, 'cartographer'), AF.FOLDER, 'build.py')) as fh:
            self.assertEqual(fh.read(), 'xyy')

    def test_they_make_nothing_stale(self):
        self.makes(cartographer={'build.py': 'x'})
        self.review(1)
        self.assertEqual(self.go()[0], 0)
        self.put(os.path.join(self.b.zone, AF.FOLDER, 'cartographer', 'build.py'), 'an editor was here')
        self.assertEqual(R.next_step(self.b)['step'], 'done')

    def test_files_that_cannot_be_given_stop_nothing(self):
        self.makes(cartographer={'build.py': 'x'})
        self.review(1)
        self.assertEqual(self.go()[0], 0)
        self.again()
        self.put(os.path.join(self.b.zone, AF.FOLDER, 'cartographer', 'build.py'), b'\xff\xfe\xff')
        with self.assertLogs('mapgen', 'WARNING'):
            code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertNotIn(AF.FOLDER, self.message('cartographer', 1))
        for bad in ('{', '[]', '{"files": 3}'):
            self.put(os.path.join(self.b.zone, AF.FOLDER, 'run.json'), bad)
            self.assertIsNone(AF.place(self.b, 'cartographer', self.root))

    def test_fresh(self):
        self.makes(cartographer={'build.py': 'x'})
        self.review(1)
        self.assertEqual(self.go()[0], 0)
        with mock.patch.object(A, 'commit', side_effect=A.Stop('git is busy')), self.assertRaises(SystemExit):
            ops.fresh(self.b, 'Akaden', self.root)                      # stopped part way: the next one is not refused
        ops.fresh(self.b, 'Akaden', self.root)
        self.assertEqual(self.has(), [])
        self.clean_tree()
        self.assertEqual(self.go()[0], 0)
        self.assertNotIn(AF.FOLDER, self.message('cartographer', 1))


class Taken(Files, TD.Base):
    """What of scratch/ is taken."""
    def setUp(self):
        super().setUp()
        self.review(1)
        self.assertEqual(self.go()[0], 0)
        self.box = S.folder_of(self.b, 'cartographer')

    def of(self, **files):
        shutil.rmtree(os.path.join(self.box, 'scratch'), ignore_errors=True)
        for rel, data in files.items():
            self.put(os.path.join(self.box, 'scratch', rel), data)
        self.said = collect(self.b)
        return [x.removeprefix('cartographer/') for x in self.has() if x != 'run.json']

    def test_not_copies_pictures_or_binaries(self):
        with open(os.path.join(self.box, 'out', 'drawing.svg'), 'rb') as fh:
            drawing = fh.read()
        with open(os.path.join(self.box, 'features.geojson'), 'rb') as fh:
            placed = fh.read()
        self.assertEqual(self.of(**{
            'mine.txt': 'x', 'drawing.bak': drawing, 'f.json': placed, 'half.xml': '<?xml version="1.0"?>\n' + SVG, 'bits': b'a\0b',
            'latin.txt': b'\xe9', 'pic.txt': 'data:image/png;base64,AA', '__pycache__/a.txt': 'x', '.hidden': 'x', 'empty.py': '',
            'wide.txt': 'wide'.encode('utf-16'), 'svg.py': f's = """{SVG}"""', 'mesh.obj': 'v 0 0 0'}), ['mine.txt', 'svg.py', 'wide.txt'])
        self.assertEqual(self.text('cartographer/wide.txt'), 'wide')

    def test_not_the_full_texts_of_long_outputs(self):
        """What a tool's shortened output leaves in scratch/full/ is mapgen's; a role's own folder further in is not."""
        long = 'a line of an output\n' * 1000
        shown = X.shorten(long, 'svgq-list', self.box, 'svgq list')
        made = shown.split('All of it: scratch/')[1].split(' ')[0]
        self.assertTrue(os.path.exists(os.path.join(self.box, 'scratch', made)))
        self.assertEqual(self.of(**{made: long, 'full/svgq-list-0.txt': 'x', 'mine.py': 'x', 'own/full/a.txt': 'y'}),
                         ['mine.py', 'own/full/a.txt'])

    def test_not_what_may_never_be_in_git(self):
        shutil.copy(os.path.join(TR.REPO, '.gitignore'), self.root)
        with self.assertLogs('mapgen', 'WARNING') as said:
            self.assertEqual(self.of(**{'geometry.json': '{"a": 1}', 'heights/a.txt': 'x', 'art.py': 'x', 'edges.geojson': '{"a": 1}',
                                        'see.py': 'open("addons/remapster/img/maps/1.png")',
                                        'way.py': 'open("addons/remapster/routes/7-0.png")', 'old.py': 'open("addons/remapster2/routes/7-0.png")', 'ok.py': 'x'}), ['ok.py'])
        self.assertEqual((len(said.output), said.output[0].count('cartographer/')), (1, 7), said.output)
        self.clean = self.git('status', '--porcelain', '--ignored', '--', 'zones')
        self.assertNotIn('!!', self.clean)

    @unittest.skipIf(os.name == 'nt', 'no such names there')
    def test_not_names_windows_cannot_check_out(self):
        with self.assertLogs('mapgen', 'WARNING'):
            self.assertEqual(self.of(**{'a:b.py': 'x', 'nul.txt': 'x', 'L0.txt': 'x', 'l0.txt': 'y', 'x' * 130: 'x', 'ok.py': 'x'}),
                             ['L0.txt', 'ok.py'])

    def test_sizes(self):
        with mock.patch.multiple(AF, FILE_MAX=100, MAP_MAX=150):
            got = self.of(**{'big.txt': 'x' * 101, 'huge.txt': 'x ' * 4500, 'huge.bak': b'\0' * 9000, 'a.txt': 'x' * 60, 'b.txt': 'x' * 70,
                             'z.py': 'x' * 80})
        self.assertEqual(got, ['a.txt', 'z.py'])                        # the scripts first, then the small ones
        self.assertEqual([x for x in self.said if 'left out' in x], [
            '900/0: mapgen-artifacts: left out for their size or number: cartographer/b.txt (0 KB), cartographer/big.txt (0 KB), '
            'cartographer/huge.txt (9 KB)'])
        x = self.record()['files']['cartographer']
        self.assertEqual((x['left_out'], x['left_out_n']), ({'b.txt': 70, 'big.txt': 101, 'huge.txt': 9000}, 3))

    def test_many_files(self):
        """A loop that writes a file per cell holds nothing up, says little, and does not crowd out the role's script."""
        real, cleaned = AF.H.anonymous, []
        with mock.patch.object(AF.H, 'anonymous', lambda text, ids=(): cleaned.append(len(text)) or real(text, ids)):
            got = self.of(**{f'c/{i}.txt': 'word ' * 40_000 for i in range(150)}, **{f'venv/lib/{i}.py': 'x' for i in range(150)},
                          **{'build.py': 'b = 1\n' * 4500})
        self.assertEqual(got, ['build.py'])
        self.assertLess(max(cleaned), AF.FILE_MAX)                      # what is too large is not even cleaned
        x = self.record()['files']['cartographer']
        self.assertEqual((len(x['left_out']), x['left_out_n']), (10, 150))
        self.assertLess(len(' '.join(self.said)), 700)
        self.assertIn(' and 140 more', self.said[-1])
        with self.assertLogs('mapgen', 'WARNING') as said:
            self.of(**{f'{i}.env': 'x' for i in range(30)})
        self.assertEqual(len(said.output), 1)
        self.assertIn(' and 20 more', said.output[0])

    def test_not_pictures_as_text_orders_or_keys(self):
        with self.assertLogs('mapgen', 'WARNING'):
            self.assertEqual(self.of(**{'p.ppm': 'P3 1 1 1 0 0 0', 'p.XPM': 'x', 'x.b64': 'x', 'm.stl': 'solid', 'x.txt': 'a = ' + 'iVBO' * 250,
                                        'CLAUDE.md': 'x', 'd/claude.local.md': 'x', 'Agents.md': 'x', '.env': 'x', 'creds.env': 'x',
                                        'env.py': 'x', 'my-claude.md': 'x'}), ['env.py', 'my-claude.md'])

    @unittest.skipIf(os.name == 'nt', 'links need a right there')
    def test_not_what_a_link_leads_to(self):
        self.of()
        self.put(os.path.join(self.root, 'code', 'secret.py'), 'x')
        os.symlink(os.path.join(self.root, 'code'), os.path.join(self.box, 'scratch'))
        collect(self.b)
        self.assertEqual(self.has(), ['run.json'])

    def test_a_write_that_fails(self):
        """What was there stays, and nothing new is left for the map's next commit."""
        self.assertEqual(self.of(**{'a.py': 'old', 'gone.py': 'x'}), ['a.py', 'gone.py'])
        was = {x: self.text(x) for x in self.has()}
        real = AF.atomic_write

        def full(p, data):
            if p.endswith('run.json'):
                self.put(f'{p}.tmp{os.getpid()}', 'ha')
                raise OSError(28, 'No space left on device')
            real(p, data)
        with mock.patch.object(AF, 'atomic_write', full), self.assertLogs('mapgen', 'WARNING'):
            self.of(**{'a.py': 'new', 'sub/b.py': 'x'})
        self.assertIn('not collected', self.said[0])
        self.assertEqual({x: self.text(x) for x in self.has()}, was)
        self.assertEqual(self.folders(), [AF.FOLDER])

    def folders(self):
        return sorted(n for n in os.listdir(self.b.zone) if AF.FOLDER in n)

    def test_a_new_folder_that_cannot_take_its_place(self):
        """The old one comes back; if that fails too, it is kept, and the next collecting puts it back."""
        self.of(**{'a.py': 'old'})
        was = {x: self.text(x) for x in self.has()}
        real = AF.osys.rename
        for bad, left in (('.new',), [AF.FOLDER]), (('.new', '.old'), [f'{AF.FOLDER}.old']):
            def no(src, dst, bad=bad):
                if src.endswith(bad):
                    raise PermissionError(13, 'in use')
                real(src, dst)
            with mock.patch.object(AF.osys, 'rename', no), self.assertLogs('mapgen', 'WARNING'):
                self.of(**{'a.py': 'new'})
            self.assertIn('not collected', self.said[0])
            self.assertEqual(self.folders(), left)
            if left == [AF.FOLDER]:
                self.assertEqual({x: self.text(x) for x in self.has()}, was)
        self.assertEqual(self.of(**{'a.py': 'new'}), ['a.py'])
        self.assertEqual((self.text('cartographer/a.py'), self.folders()), ('new', [AF.FOLDER]))

    def test_a_run_killed_between_the_two_renames(self):
        self.of(**{'a.py': 'x'})
        top = os.path.join(self.b.zone, AF.FOLDER)
        doc = self.record()                       # a role this run does not have: only the old folder has its files
        doc['files']['zone-reviewer'] = {'run': '2026-01-01T00:00:00', 'files': {'kept.py': 4}}
        self.put(os.path.join(top, 'run.json'), json.dumps(doc))
        self.put(os.path.join(top, 'zone-reviewer', 'kept.py'), 'kept')
        os.rename(top, f'{top}.old')
        self.put(os.path.join(f'{top}.new', 'half.py'), 'x')
        self.assertEqual(self.of(**{'a.py': 'y'}), ['a.py', 'zone-reviewer/kept.py'])
        self.assertIn('zone-reviewer', self.record()['files'])
        self.assertEqual(self.folders(), [AF.FOLDER])


class Personal(Files, TD.Base):
    def setUp(self):
        super().setUp()
        self.settings(editorName='Jo Q. Public', editorEmail='jo@example.org')
        for p in (mock.patch.object(AF.getpass, 'getuser', return_value='joq'),
                  mock.patch.object(AF.platform, 'node', return_value='jos-tower.lan'),
                  mock.patch.object(AF.os.path, 'expanduser', side_effect=lambda p: p.replace('~', '/home/joq', 1))):
            p.start()
            self.addCleanup(p.stop)
        self.doc = {'repo': '/home/otherjo/work/x', 'roles': {'cartographer': {'session': '01f58eb2-b063-4589-8c33-201ee02025ed', 'runs': [
            {'account': 'e9cf24408e9f'}]}}}
        self.box = S.folder_of(self.b, 'cartographer')
        self.p = AF.Private(self.b, self.doc, self.box)

    def test_paths(self):
        root, work = os.path.abspath(self.root), os.path.dirname(os.path.dirname(os.path.dirname(self.b.root)))
        for text, want in (
                (f"open('{self.box}/scratch/l0.json')", "open('scratch/l0.json')"),
                (f'cd {self.box}', 'cd .'), (f'cd {self.box}/ && ls', 'cd ./ && ls'),
                ("open('/home/joq/work/runs/900/map1/agent-in/out/x.svg')", "open('out/x.svg')"),      # before it moved
                ('C:\\Users\\Jo Q\\w\\runs\\900\\0\\agent-in\\scratch\\a.py', 'scratch\\a.py'),
                (f'{root}/mg x', '[repo]/mg x'), (f'{work}/cache/900', '[repo]/build/cache/900'),
                ('/home/joq/x.py', '~/x.py'), ('file:///home/ann/x', 'file:/~/x'), ('cp /home/ann b/c', 'cp ~ b/c'), ('/Users/ann/x', '~/x'), ('/mnt/c/Users/ann/x', '~/x'),
                ('/c/Users/ann/x', '~/x'), ('"C:\\\\Users\\\\ann\\\\x"', '"~\\\\x"'), ('C:/Users/Ann B/x y', '~/x y'), ('/root/x', '[path]'),
                ('/var/home/ann/x', '~/x'), ('/mnt/disk-of-ann/x', '[path]'), ('D:\\Ann\\work\\x', '[path]'), ('\\\\nas\\ann\\x', '[path]'),
                ('/tmp/claude-1/-home-joq-w/x', '/tmp/claude-1/[path]/x')):
            with self.subTest(text):
                self.assertEqual(self.p.clean(text), want)

    def test_homes_of_others(self):
        """However it is written, and the whole name: in WSL the account of Windows is another one."""
        for text, want in (
                ('C:\\Users\\John Doe', '~'), ('P = "C:\\Users\\John Doe"', 'P = "~"'), ('C:\\Users\\John Doe\nx', '~\nx'),
                ('\\\\wsl$\\Ubuntu\\home\\jdoe', '~'), ('//wsl.localhost/Ubuntu/home/jdoe/x', '~/x'),
                ('"\\\\\\\\wsl.localhost\\\\Ubuntu\\\\home\\\\jdoe\\\\x"', '"~\\\\x"'), ('"\\/home\\/jdoe\\/x"', '"~\\/x"'),
                ('/export/home/jdoe', '~'), ('?p=%2Fhome%2Fjdoe%2Fx', '?p=~%2Fx'), ('%2Fhome%2Fjoq%2Fx', '~/x')):
            with self.subTest(text):
                self.assertEqual(self.p.clean(text), want)
                self.assertNotRegex(H.clean(text), '(?i)doe|joq')             # the debrief's texts, by the same patterns

    def test_keys(self):
        for key in ('sk-ant-api03-' + 'aB3_' * 20, 'ghp_' + 'a1B2' * 9, 'github_pat_' + 'a1B2' * 9):
            self.assertEqual((self.p.clean(f'K = "{key}"'), H.clean(key)), ('K = "[key]"', '[key]'))

    def test_the_name_git_has(self):
        self.settings(editorName='', editorEmail='')
        self.git('config', 'user.name', 'Gil Itname')
        self.git('config', 'user.email', 'gil@example.org')
        self.assertEqual(AF.Private(self.b, self.doc, self.box).clean('by Gil Itname'), 'by [name]')

    def test_an_account_that_is_a_word_of_python(self):
        with mock.patch.object(AF.getpass, 'getuser', return_value='max'):
            self.assertEqual(AF.Private(self.b, self.doc, self.box).clean('max(a, b)'), 'max(a, b)')

    def test_a_folder_on_windows(self):
        with mock.patch.object(H.os, 'path', ntpath):
            sub = lambda text: H.without(text, 'C:\\w k\\Remapster', 'R/', 'R')
            for text in ('C:\\w k\\Remapster\\mg', 'c:/w k/remapster/mg', '/c/w k/Remapster/mg', '"C:\\\\w k\\\\Remapster\\\\mg"'):
                self.assertEqual(sub(text).strip('"'), 'R/mg')
            self.assertEqual(sub('C:\\w k\\Remapster-2\\mg'), 'C:\\w k\\Remapster-2\\mg')

    def test_names_and_ids(self):
        self.assertEqual(self.p.clean('joq JOQ otherjo jos-tower jos-tower.lan Jo Q. Public jo@example.org 01f58eb2 e9cf24408e9f '
                                      '3947786a-7568-4de7-b373-65b02c000371'),
                         '[user] [user] [user] [computer] [computer] [name] [email] [session] [session] [session]')
        self.assertEqual(self.p.clean('Akaden said to Bev'), 'Akaden said to Bev')              # in the history by their own wish

    def test_a_script_stays_a_script(self):
        code = ('#!/usr/bin/env python3\nimport re, sys\nfrom os import path\nX = re.findall(r"\\d+,\\d+", open("out/x.json").read())\n'
                'print("a:\\n", "\\\\n", "\\\\d+/\\\\w", f"{X[0]}/{X[1]}", 3 / 4 // 5, "</g>", "//s:path", file=open("/dev/null", "w"))\n'
                's = "https://example.org/home/x"  # joqs, wall-joqa1 ~5 yalm\n')
        self.assertEqual(self.p.clean(code), code)

    def test_long_lines_take_no_time(self):
        for x in ('a/b' * 130_000, 'M1.5-2' * 60_000, '/runs' * 70_000, 'x' * 400_000, '\\' * 100_000):
            t = TD.time.time()
            self.p.clean(x)
            self.assertLess(TD.time.time() - t, 10)

    def test_in_a_run(self):
        self.makes(cartographer={'a.py': f'P = "{self.box}/out/drawing.svg"  # joq on jos-tower', 'joq.py': 'x'})
        self.review(1)
        with self.assertLogs('mapgen', 'WARNING') as said:
            code, text = self.go()
        self.assertEqual((code, self.has()), (0, ['cartographer/a.py', 'run.json']), text)
        self.assertEqual(self.text('cartographer/a.py'), 'P = "out/drawing.svg"  # [user] on [computer]')
        self.assertNotIn('joq', '\n'.join(x for x in said.output if AF.FOLDER in x))
        self.assertNotRegex(self.text('run.json'), 'joq|jos-tower|example|/home')


class ByHand(Files, TD.Base):
    def setUp(self):
        super().setUp()
        self.makes(cartographer={'build.py': 'x', 'p.png': b'\0', 'p.json': '{"a": 1}'})
        self.review(1)
        self.assertEqual(self.go()[0], 0)
        shutil.rmtree(os.path.join(self.b.zone, AF.FOLDER))         # as before 2026-12-23

    def tree(self, top):
        return {os.path.join(d, n): os.stat(os.path.join(d, n)).st_mtime_ns for d, _, fs in os.walk(top) for n in fs}

    def test_from_the_run_folder(self):
        was = self.tree(self.b.root)
        head = self.git('rev-parse', 'HEAD')
        self.assertIn('1 files', AF.by_hand(self.b)[0])
        self.assertEqual((self.has(), self.tree(self.b.root), self.git('rev-parse', 'HEAD')), (['cartographer/build.py', 'run.json'], was, head))
        self.assertEqual([x['step'] for x in self.record()['steps']].count('debrief'), 1)
        SN.put(self.b, state='build')
        with self.assertRaisesRegex(SystemExit, 'not over'):
            AF.by_hand(self.b)

    def test_from_another_folder(self):
        AF.by_hand(self.b)
        want = self.text('run.json')
        shutil.rmtree(os.path.join(self.b.zone, AF.FOLDER))
        there = shutil.move(self.b.root, os.path.join(self.root, 'unpacked'))
        with self.assertRaisesRegex(SystemExit, 'no run in'):
            AF.by_hand(self.b)
        AF.by_hand(self.b, there)
        self.assertEqual((self.has(), self.text('run.json')), (['cartographer/build.py', 'run.json'], want))
        b = TR.Bundle('900/0', self.root)
        b.map = '900/7'
        with self.assertRaisesRegex(SystemExit, 'is a run of 900/0'):
            AF.by_hand(b, there)

    def test_an_older_run_replaces_nothing(self):
        AF.by_hand(self.b)
        want = {x: self.text(x) for x in self.has()}
        self.put(os.path.join(S.folder_of(self.b, 'cartographer'), 'scratch', 'build.py'), 'older')
        SN.put(self.b, started='2026-01-01T00:00:00')
        AF.by_hand(self.b)
        self.assertEqual({x: self.text(x) for x in self.has()}, want)

    def test_the_command_for_a_map_and_for_none(self):
        code, said = command(self.root, '900', 'nonsense', '900_7', '900/0')
        self.assertEqual((code, self.has()), (1, ['cartographer/build.py', 'run.json']), said)
        self.assertIn("map key 'nonsense' is not", said)
        self.assertEqual(said.count('1 files of the roles'), 2, said)            # what names no map stops no other
        self.assertEqual(command(self.root, '900')[0], 0)

    def test_the_command(self):
        p = subprocess.run([TD.sys.executable, '-m', 'tools.mapgen', 'artifacts', '-h'], cwd=TR.REPO, capture_output=True, text=True)
        self.assertIn('It commits', p.stdout, p.stderr)


class Zone(Files, TZ.Zone):
    IDS = (1, 2)

    def test_the_commands_for_a_zone(self):
        self.makes(cartographer={'build.py': 'x'}, zone_reviewer={'look.py': 'y'})
        self.zone_says(1, [TZ.on('900/1', {**TZ.MED, 'severity': 'low'})])
        self.assertEqual(self.zone(), 0, '\n'.join(self.lines))
        want = [['run.json', 'zone-reviewer/look.py'], *[['cartographer/build.py', 'run.json']] * 2]
        units = (self.z, self.map(1), self.map(2))
        for b in units:
            shutil.rmtree(os.path.join(b.zone, AF.FOLDER))
        code, said = command(self.root, '900')
        self.assertEqual((code, [self.has(b) for b in units]), (0, want), said)
        for b in units:
            shutil.rmtree(os.path.join(b.zone, AF.FOLDER))
        code, said = command(self.root, '900', '--from', os.path.abspath(self.z.root))         # the zone review's alone
        self.assertEqual((code, [self.has(b) for b in units]), (0, [want[0], [], []]), said)
        code, said = command(self.root, '900/2')
        self.assertEqual((code, self.has(self.map(1)), self.has(self.map(2))), (0, [], want[1]), said)
        code, said = command(self.root, 'render', '900', main=lambda a: cli.main(['findings', *a]))
        self.assertEqual(code, 0, said)
        with open(os.path.join(self.root, said.strip()), encoding='utf-8') as fh:
            self.assertIn('F001', fh.read())

    def test_a_zone_run(self):
        self.makes(cartographer={'build.py': 'x'}, zone_reviewer={'look.py': 'y'})
        self.zone_says(1, [TZ.on('900/1', TZ.MED)])
        self.can('reviewer', 2, 1, **{'review-delta.json': json.dumps(TZ.TV.delta())})
        self.zone_says(2, changes=TR.FIXED)
        self.assertEqual(self.zone(), 0, '\n'.join(self.lines))
        self.assertEqual((self.has(self.z), self.has(self.map(2))), (['run.json', 'zone-reviewer/look.py'], ['cartographer/build.py', 'run.json']))
        self.assertEqual([x['maps_sent_back'] for x in self.record(self.z)['rounds']], [['900/1'], []])
        self.assertEqual({x['role'] for x in self.record(self.z)['sessions']}, {Z.ROLE})
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')
        # the next zone run
        SN.put(self.z, started='2026-12-01T10:00:00')
        shutil.rmtree(os.path.join(self.z.zone, AF.FOLDER))
        collect(self.z)
        box = os.path.join(self.root, 'box')
        self.assertEqual(AF.place(self.z, Z.ROLE, box, 'another'), {'run': '2026-12-01', 'files': 1})
        self.git('add', '-A', '--', 'zones')
        self.git('commit', '-q', '-m', 'x', env={**os.environ, **TR.ME})
        # they go once every map was made fresh
        ops.fresh(self.map(1), 'Akaden', self.root)
        self.assertEqual((self.has(self.map(1)), self.has(self.z)), ([], ['run.json', 'zone-reviewer/look.py']))
        ops.fresh(self.map(1), 'Akaden', self.root)
        ops.fresh(self.map(2), 'Akaden', self.root)
        self.assertEqual(self.has(self.z), [])
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')

    def test_the_next_zone_reviewer_gets_them(self):
        self.makes(zone_reviewer={'look.py': 'y'})
        self.zone_says(1)
        self.put(os.path.join(self.z.zone, AF.FOLDER, 'zone-reviewer', 'old.py'), 'z')
        self.put(os.path.join(self.z.zone, AF.FOLDER, 'run.json'), json.dumps({'run': '2026-12-01T10:00:00', 'files': {
            Z.ROLE: {'run': '2026-12-01T10:00:00', 'files': {'old.py': 1}}}}))
        self.assertEqual(self.zone(), 0, '\n'.join(self.lines))
        box = S.folder_of(self.z, Z.ROLE)
        self.assertEqual(os.listdir(os.path.join(box, AF.FOLDER)), ['old.py'])
        with open(os.path.join(box, 'START.md')) as fh:
            self.assertIn('in the run of 2026-12-01. Reading them is optional', fh.read())
        self.assertEqual(self.has(self.z), ['run.json', 'zone-reviewer/look.py'])


if __name__ == '__main__':
    unittest.main()
