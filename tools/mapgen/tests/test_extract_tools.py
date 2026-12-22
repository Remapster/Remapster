"""extract_tools.py: the surveyor's helpers (tooling plan F.4): trim edits and their schema check, the cover history
and its diff, per-room cover, rooms stacked and scenery, surfaces over a point, names and overlap in ops, hidden and
bare clusters, the walls diff, and on the work machine probe, rooms and the walls preview on 230's cache."""
import glob
import io
import json
import os
import re
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from types import SimpleNamespace
from unittest import mock

import numpy as np
from shapely.geometry import Point, box

from tools.mapgen import extract as X, extract_tools as XT, imgio, run as RUN
from tools.mapgen.bundle import Bundle, feature
from tools.mapgen.geolines import settings as TS
from tools.mapgen.tests import soup
from tools.mapgen.tests.test_extract import scene
from tools.mapgen.tests.test_texture import FRAME, HAVE_GL, quad

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))


def spans(points, reached=True, source='main', level=0):
    p = np.asarray(points, float)
    n = len(p)
    return {'u': p[:, 0], 'v': p[:, 1], 'h': p[:, 2], 'source': np.full(n, source), 'level': np.full(n, level),
            'reached': np.full(n, reached), 'vehicle': np.zeros(n, bool), 'water': np.zeros(n, bool),
            'cell_u2': 0.04}


def join(*parts):
    out = {k: np.concatenate([p[k] for p in parts]) for k in parts[0] if k != 'cell_u2'}
    out['cell_u2'] = parts[0]['cell_u2']
    return out


def grid(u0, v0, u1, v1, h, step=0.5, **kw):
    return spans([[u, v, h] for u in np.arange(u0, u1, step) for v in np.arange(v0, v1, step)], **kw)


TRIM = {'format': 'remapster-trim/1', 'layers': [
    {'name': 'L0', 'why': 'ground', 'target': [{'level': 0}], 'exclude': [{'source': 'sa2'}],
     'ops': [{'op': 'cut', 'above': 2.0, 'why': 'roofs'}]},
    {'name': 'L1', 'why': 'upper', 'target': [{'source': 'sa2'}], 'ops': []}]}


def rooms_bundle(root):
    """A map with three rooms: sa1 (ground, a shop marker) under sa2 (upstairs), and sa3, an airship's cabin the
    trim marks as scenery."""
    b = Bundle('900', repo=root)
    b.write_json(soup.frame(), 'frame.json')
    b.write_features([feature('walkable.0.a', 'walkable', box(0, 0, 100, 100), level=0, piece=0, h=[0, 1]),
                      feature('walkable.1.b', 'walkable', box(50, 50, 52, 52), level=1, piece=1, h=[4, 4]),
                      feature('interior.0.1', 'interior', box(10, 10, 30, 30), level=0, sub_area=1, h=[0.0, 0.5]),
                      feature('interior.0.2', 'interior', box(12, 12, 28, 30), level=0, sub_area=2, h=[6.0, 6.5]),
                      feature('interior.0.3', 'interior', box(60, 60, 70, 70), level=0, sub_area=3, h=[1.0, 1.0])],
                     'geometry', 'walkable.geojson')
    b.write_features([feature('door._1', 'door', box(29, 15, 31, 17), rid='_1', size=[2.0, 3.0, 2.0], world=[0.0, 0.0, 1.5]),
                      feature('marker.hand.shop.0', 'marker', Point(20, 20), marker='weaponshop'),
                      feature('marker.hand.inn.1', 'marker', Point(80, 80), marker='inn')],
                     'geometry', 'features.geojson')
    return b


class TrimSchemaTests(unittest.TestCase):
    def test_committed_trims_check(self):
        trims = glob.glob(os.path.join(REPO, 'zones', '*', '*', 'trim.json'))
        self.assertTrue(trims)
        for p in trims:
            with open(p, encoding='utf-8') as fh:
                self.assertEqual(XT.check_trim(json.load(fh)), [], p)

    def test_errors_name_where(self):
        bad = json.loads(json.dumps(TRIM))
        bad['layers'][0]['ops'] += [{'op': 'cut', 'above': 1, 'h': 3, 'why': 'x'},
                                    {'op': 'drop', 'ids': ['0:1x'], 'box': [5, 0, 1, 1], 'why': 'x'},
                                    {'op': 'keep', 'idz': ['0:1'], 'why': 'x'},
                                    {'op': 'scenery', 'why': 'x'},
                                    {'op': 'drop', 'names': ['n*']},
                                    {'op': 'melt', 'why': 'x'}]
        bad['layers'][1]['target'] = [{'source': 'sa', 'h': [3, 1]}]
        bad['layers'].append({'name': 'L0', 'target': [{}]})
        errs = '\n'.join(XT.check_trim(bad))
        for want in ('L0.ops[1]: a cut has exactly one of above', 'L0.ops[2].ids', 'L0.ops[2].box: u0 > u1',
                     "L0.ops[3]: unknown key 'idz'", 'L0.ops[4]: scenery needs', 'L0.ops[5].why',
                     'L0.ops[6].op: one of', 'L1.target[0].source', 'L1.target[0].h: lo > hi',
                     "L0.name: two layers named 'L0'"):
            self.assertIn(want, errs)

    def test_names_and_ops_of_any_type(self):
        """A name or an op that is a list is said to be wrong; it does not crash the check."""
        for name in (['L0'], {}, None, 'L0\n'):
            errs = XT.check_trim({**TRIM, 'layers': [{**TRIM['layers'][0], 'name': name}]})
            self.assertIn('.name: letters, digits, - and _', errs[0])
        self.assertIn('.op: one of', XT.check_op('L0.ops[0]', {'op': ['cut'], 'why': 'x'})[0])

    def test_paths_and_edits(self):
        self.assertEqual(XT.parse_path('L0.ops[2].above'), ['L0', 'ops', 2, 'above'])
        with self.assertRaises(SystemExit):
            XT.parse_path('L0..x[')
        t = XT.edit(TRIM, 'set', ['L0.ops[0].above', '3.5'])
        self.assertEqual(t['layers'][0]['ops'][0]['above'], 3.5)
        self.assertEqual(TRIM['layers'][0]['ops'][0]['above'], 2.0)                        # a copy
        t = XT.edit(t, 'add-op', ['L1', '{"op": "drop", "names": ["roof_*"], "why": "roofs"}'])
        self.assertEqual(t['layers'][1]['ops'][0]['names'], ['roof_*'])
        t = XT.edit(t, 'add-op', ['L1', '{"op": "keep", "ids": ["0:1"], "why": "tower"}', '0'])
        self.assertEqual([o['op'] for o in t['layers'][1]['ops']], ['keep', 'drop'])
        t = XT.edit(t, 'rm-op', ['L1', '0'])
        self.assertEqual([o['op'] for o in t['layers'][1]['ops']], ['drop'])
        t = XT.edit(t, 'add-sel', ['L0', 'exclude', '{"box": [0, 0, 5, 5]}'])
        t = XT.edit(t, 'rm-sel', ['L0', 'exclude', '0'])
        self.assertEqual(t['layers'][0]['exclude'], [{'box': [0, 0, 5, 5]}])
        t = XT.edit(t, 'unset', ['L0.why'])
        self.assertNotIn('why', t['layers'][0])
        t = XT.edit(t, 'layer', ['add', 'under', '{"target": [{"h": [-9, -3]}]}'])
        self.assertEqual(t['layers'][-1]['target'], [{'h': [-9, -3]}])
        t = XT.edit(t, 'layer', ['rm', 'under'])
        self.assertEqual(len(t['layers']), 2)
        self.assertEqual(XT.check_trim(t), [])
        for action, args in (('rm-op', ['L1', '5']), ('set', ['L9.why', 'x']), ('unset', ['L0.ops[0].nothing']),
                             ('layer', ['add', 'L0']), ('set', ['L0.ops.above', '3']),
                             ('set', ['L0.why.x', '3']), ('layer', ['add', 'under', '[{"op": "drop"}]']),
                             ('layer', ['add', 'under', 'why'])):
            with self.assertRaises(SystemExit):
                XT.edit(t, action, args)
        self.assertIn('+     "above": 3.5', XT.diff_text(TRIM, XT.edit(TRIM, 'set', ['L0.ops[0].above', '3.5'])))

    def test_tracing_settings(self):
        trim = {'format': 'remapster-trim/1', 'layers': [{'name': 'L0', 'target': [{'source': 'main'}]}]}
        new = XT.edit(trim, 'set', ['L0.tracing.waist_yalm', '0.6'])
        self.assertEqual(new['layers'][0]['tracing'], {'waist_yalm': 0.6})
        self.assertEqual(XT.check_trim(new), [])
        self.assertIn('tracing waist_yalm 0.6', XT.show(new))
        self.assertEqual(XT.edit(new, 'unset', ['L0.tracing.waist_yalm']), trim)       # no empty object left behind
        for path, v, say in (('waist_yalm', '9', 'from 0.3 to 5 yalm (default 1), got 9'),
                             ('city_shortest_line_yalm', '12', 'from 2 to 8 yalm (default 4), got 12'),
                             ('city_deepest_line_yalm', '3', 'from 5 to 20 yalm (default 8), got 3'),
                             ('waist_yalm', 'true', 'a number'), ('waist', '1', "unknown setting 'waist'"),
                             ('tracers', 'none', '"both" or "city-wall-tracer", got "none"')):
            errs = XT.check_trim(XT.edit(trim, 'set', [f'L0.tracing.{path}', v]))
            self.assertEqual(len(errs), 1, errs)
            self.assertIn(say, errs[0])
        with self.assertRaisesRegex(SystemExit, 'from 0.5 to 8 yalm'):
            TS.parse(['reach_yalm=50'])
        self.assertEqual(TS.parse(['reach_yalm=3', 'tracers=both']), {'reach_yalm': 3, 'tracers': 'both'})
        self.assertEqual(TS.trim_changes(trim), {})
        self.assertEqual(TS.trim_changes(XT.edit(new, 'set', ['L0.tracing.reach_yalm', '2'])), {'L0': {'waist_yalm': 0.6}})

    def test_the_maps_pull_request_names_settings_only_when_changed(self):
        with tempfile.TemporaryDirectory() as d:
            b = SimpleNamespace(zone=d)
            self.assertEqual(RUN.tracing_md(b), [])
            for lay, want in (({}, None), ({'tracing': {'waist_yalm': 1.0}}, None),
                              ({'tracing': {'waist_yalm': 0.6}}, '- L0: waist_yalm 0.6 (the rest as the defaults)')):
                with open(os.path.join(d, 'trim.json'), 'w', encoding='utf-8') as fh:
                    json.dump({'layers': [{'name': 'L0', **lay}]}, fh)
                got = RUN.tracing_md(b)
                self.assertEqual(got[-1] if got else None, want)

    def test_trim_command_writes_only_checked_trims(self):
        with tempfile.TemporaryDirectory() as d:
            b = rooms_bundle(d)
            p = os.path.join(d, 'trim.json')
            XT.write_file(p, TRIM)

            def run(*a):
                return XT.trim_main([b.map, *a, '--file', p])
            with redirect_stdout(io.StringIO()) as out, _cwd(d):
                self.assertEqual(run('add-op', 'L0', '{"op": "drop", "ids": ["0:1"]}'), 1)     # no why
            self.assertIn('not written', out.getvalue())
            self.assertEqual(XT.read_file(p), TRIM)
            with redirect_stdout(io.StringIO()), _cwd(d):
                self.assertEqual(run('set', 'L0.ops[0].above', '2.5', '--dry-run'), 0)
                self.assertEqual(XT.read_file(p), TRIM)
                self.assertEqual(run('set', 'L0.ops[0].above', '2.5'), 0)
            self.assertEqual(XT.read_file(p)['layers'][0]['ops'][0]['above'], 2.5)
            with redirect_stdout(io.StringIO()) as out, _cwd(d):
                self.assertEqual(run('validate'), 0)
            self.assertIn('valid', out.getvalue())

    def test_edit_target_is_the_sandbox_never_zones(self):
        with tempfile.TemporaryDirectory() as d:
            b = rooms_bundle(d)
            with self.assertRaises(SystemExit):
                XT.edit_target(b)                                                   # no sandbox yet
            XT.write_file(os.path.join(b.zone, 'trim.json'), TRIM)
            os.makedirs(os.path.join(b.root, 'survey-in', 'out'))
            p = XT.edit_target(b)
            self.assertEqual(p, os.path.join(b.root, 'survey-in', 'out', 'trim.json'))
            self.assertFalse(os.path.exists(p))
            self.assertEqual(XT.read_file(XT.edit_source(b, p)), TRIM)              # starts from zones'

            def run(*a):
                with redirect_stdout(io.StringIO()) as out, _cwd(d):
                    return XT.trim_main([b.map, *a]), out.getvalue()
            # a dry run, a refused edit and a wrong path leave the sandbox as it was
            self.assertEqual(run('set', 'L0.ops[0].above', '2.5', '--dry-run')[0], 0)
            self.assertEqual(run('add-op', 'L0', '{"op": "melt"}')[0], 1)
            with self.assertRaises(SystemExit):
                run('set', 'L0.ops.above', '2.5')
            self.assertEqual(os.listdir(os.path.dirname(p)), [])
            code, text = run('set', 'L0.ops[0].above', '2.5')
            self.assertEqual(code, 0)
            self.assertIn('starting from', text)
            self.assertEqual(XT.read_file(p)['layers'][0]['ops'][0]['above'], 2.5)
            self.assertEqual(XT.read_file(os.path.join(b.zone, 'trim.json')), TRIM)


class _cwd:
    def __init__(self, d):
        self.d = d

    def __enter__(self):
        self.old = os.getcwd()
        os.chdir(self.d)

    def __exit__(self, *a):
        os.chdir(self.old)


def report(vis, rooms=()):
    return {'layers': [{'layer': 'L0', 'visible_share': vis, 'hidden_share': 1 - vis, 'empty_share': 0.0,
                        'target_u2': 10.0}],
            'overall': {'visible_share': vis, 'untargeted_share': 0.0}, 'passed': vis >= 0.98,
            'rooms': [{'room': r, 'visible_share': v, 'layers': {'L0': {'targeted': 1.0, 'visible': v}}}
                      for r, v in rooms]}


class CoverHistoryTests(unittest.TestCase):
    def test_kept_once_compared_and_restored(self):
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, 'h')
            self.assertEqual(XT.save_history(f, TRIM, report(0.99, [('sa1', 0.97)])), 1)
            self.assertEqual(XT.save_history(f, TRIM, report(0.99, [('sa1', 0.97)])), 1)     # same: not again
            t2 = XT.edit(TRIM, 'set', ['L0.ops[0].above', '3'])
            self.assertEqual(XT.save_history(f, t2, report(0.985, [('sa1', 0.90)])), 2)
            n, old, trim = XT.load_history(f, 'prev', 2)
            self.assertEqual((n, trim), (1, TRIM))
            text = XT.cover_diff(report(0.985, [('sa1', 0.90)]), old, n)
            self.assertIn('L0 | -0.0050', text)
            self.assertIn('sa1: 0.970 -> 0.900 (-0.070) FLAG', text)
            self.assertIn('\n2 | ', XT.history_text(f))
            with self.assertRaises(SystemExit):
                XT.load_history(f, '7')
            with self.assertRaises(SystemExit):
                XT.load_history(f, 'prev', 1)

    def test_restore_through_the_command(self):
        with tempfile.TemporaryDirectory() as d:
            b = rooms_bundle(d)
            folder = XT.history_dir(b)
            self.assertTrue(folder.startswith(os.path.join(b.root, 'extract')))      # no sandbox: the run's
            os.makedirs(os.path.join(b.root, 'survey-in', 'scratch'))
            folder = XT.history_dir(b)
            self.assertEqual(folder, os.path.join(b.root, 'survey-in', 'scratch', 'cover-history'))
            XT.save_history(folder, TRIM, report(0.99))
            p = os.path.join(d, 'trim.json')
            XT.write_file(p, XT.edit(TRIM, 'set', ['L0.ops[0].above', '9']))
            with redirect_stdout(io.StringIO()), _cwd(d):
                self.assertEqual(XT.trim_main([b.map, 'restore', '1', '--file', p]), 0)
            self.assertEqual(XT.read_file(p), TRIM)


class CommandTests(unittest.TestCase):
    def test_diff_never_takes_the_map(self):
        for argv, want in ((['cover', '230', '--diff'], ('230', 'prev')),
                           (['cover', '--diff', '230'], ('230', 'prev')),
                           (['cover', '--diff', '151/2'], ('151/2', 'prev')),
                           (['cover', '230', '--diff', '3'], ('230', '3')),
                           (['cover', '--diff', '3', '230'], ('230', '3')),
                           (['cover', '--diff', 'prev', '230', '--json'], ('230', 'prev')),
                           (['cover', '230'], ('230', None)),
                           (['walls', '--diff', 'a.svg', 'b.svg'], (None, ['a.svg', 'b.svg']))):
            a = X.parse(argv)
            self.assertEqual((a.map, a.diff), want, argv)
        for argv in (['cover', '--diff'], ['cover', '230', '--diff', 'x'], ['walls', '--diff', 'a.svg'], ['rooms']):
            with self.assertRaises(SystemExit), redirect_stderr(io.StringIO()):
                X.parse(argv)

    def test_the_cover_text_is_kept(self):
        """230's surveyor ran cover twice on one trim to cut its text with head and tail: it is kept in a file."""
        with tempfile.TemporaryDirectory() as d:
            b = rooms_bundle(d)
            XT.write_file(os.path.join(b.zone, 'trim.json'), TRIM)
            with mock.patch.object(X, 'cover_all', return_value=('the cover\nline two', report(0.99, []), {})), \
                    _cwd(d), redirect_stdout(io.StringIO()) as out:
                X.main(['cover', b.map])
                kept = re.search(r'this text is in (\S+/001/cover\.txt): read or grep it', out.getvalue())
                self.assertIsNotNone(kept, out.getvalue())
                with open(kept[1]) as fh:
                    self.assertEqual(fh.read(), 'the cover\nline two\n')

    def test_cover_json_holds_the_diff(self):
        with tempfile.TemporaryDirectory() as d:
            b = rooms_bundle(d)
            XT.write_file(os.path.join(b.zone, 'trim.json'), TRIM)
            XT.save_history(XT.history_dir(b), XT.edit(TRIM, 'set', ['L0.ops[0].above', '9']),
                            report(0.99, [('sa1', 0.97)]))
            now = report(0.985, [('sa1', 0.90)])
            with mock.patch.object(X, 'cover_all', return_value=('text', now, {})), _cwd(d):
                with redirect_stdout(io.StringIO()) as out:
                    X.main(['cover', '--json', '--diff', b.map])
                got = json.loads(out.getvalue())
                self.assertEqual(got['diff']['against'], 1)
                self.assertEqual(got['diff']['layers'][0]['visible_share'], -0.005)
                self.assertEqual(got['diff']['rooms'][0]['change'], -0.07)
                self.assertEqual({k: v for k, v in got.items() if k != 'diff'}, json.loads(json.dumps(now)))
                with redirect_stdout(io.StringIO()) as out:
                    X.main(['cover', b.map, '--json'])
                self.assertNotIn('diff', json.loads(out.getvalue()))
                with redirect_stdout(io.StringIO()) as out, self.assertRaises(SystemExit):
                    X.main(['cover', b.map, '--json', '--diff', '9'])
                self.assertEqual(out.getvalue(), '')                       # no half answer


class RoomTests(unittest.TestCase):
    def test_storeys_skip_the_stairs(self):
        h = np.r_[np.full(50, 1.0), np.linspace(1.5, 5.5, 8), np.full(40, 6.0), np.full(30, 6.4)]
        got = XT.storeys(h)
        self.assertEqual([s['h'] for s in got], [[1.0, 1.0], [6.0, 6.4]])
        self.assertEqual(XT.storeys([]), [])

    def test_stacked_markers_doors_and_scenery(self):
        with tempfile.TemporaryDirectory() as d:
            b = rooms_bundle(d)
            trim = {**TRIM, 'layers': TRIM['layers'] + [{'name': 'x', 'target': [{}], 'ops': [
                {'op': 'scenery', 'ids': ['3:0', '3:1', '0:7'], 'why': 'the cabin'}]}]}
            rooms = {r['sub_area']: r for r in XT.room_geometry(b, trim)}
            self.assertEqual(rooms[2]['stacked'], {'over': [1], 'under': []})
            self.assertEqual(rooms[1]['stacked'], {'over': [], 'under': [2]})
            self.assertEqual(rooms[1]['markers'], ['weaponshop'])
            self.assertEqual(rooms[2]['markers'], ['weaponshop'])                  # no height: both stacked rooms
            self.assertEqual(rooms[1]['doors'], ['_1'])
            self.assertEqual([sa for sa, r in rooms.items() if r['scenery']], [3])
            # the same cabin marked by mesh name
            sc = scene(quad(0, 0, 9, 9, 0.0), quad(0, 0, 9, 9, 0.0))
            sc.placed[1].mesh, sc.ids[1] = 'sroom_wall', '3:0'
            named = {'layers': [{'name': 'x', 'ops': [{'op': 'scenery', 'names': ['sroom_*'], 'why': 'the cabin'}]}]}
            self.assertEqual(XT.scenery_subareas(named, sc), {3})
            self.assertEqual([r['sub_area'] for r in XT.room_geometry(b, named, sc) if r['scenery']], [3])
            info = XT.brief_rooms(b, trim)
            self.assertEqual(info[2]['stacked'], 'upper, over 1')
            self.assertEqual(info[1]['stacked'], 'lower, under 2')
            self.assertEqual(info[1]['layers'], '')                                # no cover.json yet
            self.assertTrue(info[3]['scenery'])

    def test_per_room_cover_from_the_layers(self):
        with tempfile.TemporaryDirectory() as d:
            b = rooms_bundle(d)
            sp = join(grid(10, 10, 30, 30, 0.0, source='sa1'), grid(12, 12, 28, 30, 6.0, source='sa2'),
                      grid(60, 60, 70, 70, 1.0, source='sa3'))
            sp['vehicle'][sp['source'] == 'sa3'] = True
            sp['reached'][sp['source'] == 'sa3'] = False
            n = len(sp['u'])
            sc = scene(quad(0, 0, 512, 512, 0.0), quad(0, 0, 10, 10, 9.0))
            # L0 shows sa1 but for a corner its roof (placed 1) hides; L1 shows all of sa2
            st0 = np.where(sp['source'] == 'sa1', 'visible', '').astype('<U7')
            corner = (sp['source'] == 'sa1') & (sp['u'] < 16) & (sp['v'] < 20)
            st0[corner] = 'hidden'
            hid0 = np.where(corner, 1, -1)
            st1 = np.where(sp['source'] == 'sa2', 'visible', '').astype('<U7')
            per = {'L0': (st0, hid0, None, None), 'L1': (st1, np.full(n, -1), None, None)}
            rooms = {r['room']: r for r in XT.room_report(b, sc, sp, per, TRIM)}
            r1 = rooms['sa1']
            self.assertAlmostEqual(r1['visible_share'], 1 - corner.sum() / (sp['source'] == 'sa1').sum(), places=3)
            self.assertTrue(r1['flag'])
            self.assertEqual(r1['top_hider']['id'], '0:1')
            self.assertEqual(list(r1['layers']), ['L0'])
            self.assertEqual(rooms['sa2']['layers'], {'L1': {'targeted': 1.0, 'visible': 1.0}})
            self.assertFalse(rooms['sa2']['flag'])
            self.assertTrue(rooms['sa3']['scenery'])
            self.assertFalse(rooms['sa3']['flag'])
            self.assertEqual(rooms['sa1']['storeys'][0]['h'], [0.0, 0.0])
            self.assertIn('FLAG', X.summary_text([], None, list(rooms.values())))
            # the brief reads the layers from the run's cover.json
            b.write_json({'rooms': list(rooms.values())}, 'extract', 'cover.json')
            info = XT.brief_rooms(b, TRIM)
            self.assertEqual(info[2]['layers'], '`L1` 100%')
            self.assertTrue(info[1]['layers'].startswith('`L0` '))

    def test_floors_and_small_pieces(self):
        with tempfile.TemporaryDirectory() as d:
            b = rooms_bundle(d)
            self.assertEqual([f['id'] for f in XT.small_pieces(b)], ['walkable.1.b'])
            with mock.patch.multiple(X, read_trim=mock.DEFAULT, scene=mock.DEFAULT, floor_spans=mock.DEFAULT,
                                     cover_all=mock.Mock(return_value=(None, None, {}))), _cwd(d), \
                    mock.patch.object(XT, 'room_report', return_value=[{'room': 'sa1'}]), \
                    mock.patch.object(X.NF, 'candidates', side_effect=lambda b, sp, feats, sc: [{'id': f['id']} for f in feats]):
                for argv, want in ((['--small'], {'rooms': [{'room': 'sa1'}], 'small': [{'id': 'walkable.1.b'}]}),
                                   ([], [{'room': 'sa1'}])):
                    with redirect_stdout(io.StringIO()) as out:
                        X.main(['rooms', b.map, '--json', *argv])
                    got = json.loads(out.getvalue())                     # JSON and nothing after it
                    self.assertEqual(got, want)
            text = XT.floors_text(b, level=0)
            self.assertIn('walkable.0.a | 0 | 0 |', text)
            self.assertNotIn('walkable.1.b', text)
            self.assertNotIn('walkable.0.a', XT.floors_text(b, box=[200, 200, 300, 300]))


class SurfaceTests(unittest.TestCase):
    def setUp(self):
        self.sc = scene(quad(0, 0, 512, 512, 0.0), quad(100, 300, 200, 400, 6.0), quad(140, 340, 160, 360, 3.0))
        self.sc.placed[1].mesh = 'roof_big'
        self.sc.frame = FRAME

    def test_every_surface_over_a_point(self):
        (rows, h), (rows2, h2) = XT.heights_at(self.sc, [[150, 162], [300, 300]])
        s = XT.soup(self.sc)
        self.assertEqual([int(s.k[r]) for r in rows], [1, 2, 0])
        np.testing.assert_allclose(h, [6.0, 3.0, 0.0])
        self.assertEqual([int(s.k[r]) for r in rows2], [0])

    def test_names_and_overlap_in_ops(self):
        sc = self.sc
        self.assertEqual([r[0] for r in XT.mesh_ids(sc, '^roof')], ['0:1'])
        placed, _ = X.trimmed(sc, {'ops': [{'op': 'drop', 'names': ['roof_*']}]})
        self.assertEqual(len(placed), 2)
        # the roof's two triangles are centred near (133, 145) and (167, 179): a small box between misses them by
        # centroid, and takes them by footprint
        small = [148, 158, 152, 162]
        placed, _ = X.trimmed(sc, {'ops': [{'op': 'drop', 'ids': ['0:1'], 'box': small}]})
        self.assertEqual(len(placed), 3)
        placed, _ = X.trimmed(sc, {'ops': [{'op': 'drop', 'ids': ['0:1'], 'box': small, 'overlap': True}]})
        self.assertEqual(len(placed), 2)
        self.assertIn('0:1', XT.overlap_only(sc, small))
        t = XT.resolve_names({'layers': [{'name': 'a', 'ops': [{'op': 'scenery', 'names': ['roof_*'], 'ids': ['0:2']}]}]},
                             sc)
        self.assertEqual(t['layers'][0]['ops'][0], {'op': 'scenery', 'ids': ['0:2', '0:1']})


@unittest.skipUnless(HAVE_GL, 'needs moderngl and a headless EGL context')
class ClusterTests(unittest.TestCase):
    def test_hidden_blob_with_its_hider_and_selector(self):
        sc = scene(quad(0, 0, 512, 512, 0.0), quad(100, 300, 120, 320, 6.0))
        sp = join(grid(90, 180, 130, 220, 0.0), grid(300, 300, 310, 310, 0.0))
        lay = {'name': 'L0', 'target': [{}], 'ops': []}
        _, st, hd, _, (_, h, _) = X.coverage(sc, lay, sp, FRAME, g=1024)
        blobs = XT.hidden_blobs(sc, sp, st, hd, h, min_area=1.0, g=1024)
        self.assertEqual(len(blobs), 1)
        b = blobs[0]
        self.assertEqual(b['hiders'][0][0], '0:1')
        self.assertTrue(99 <= b['box'][0] <= 101 and 119 <= b['box'][2] <= 121, b['box'])
        sel = XT.blob_selector(b)
        self.assertEqual(XT.check_selector('x', sel), [])
        self.assertIn('"op": "drop"', XT.hidden_text('L0', blobs, as_selectors=True))

    def test_bare_deck(self):
        sc = scene(quad(0, 0, 256, 512, 0.0))
        sp = join(grid(100, 100, 110, 110, 0.0), grid(400, 100, 420, 110, -5.0))
        got = XT.bare_pieces(sc, sp, FRAME, g=1024)
        self.assertEqual(len(got), 1)
        self.assertEqual(got[0]['suggest']['op'], 'scenery')
        self.assertEqual(XT.check_op('x', got[0]['suggest']), [])
        self.assertTrue(399 <= got[0]['box'][0] <= 401)


class WallsDiffTests(unittest.TestCase):
    def svg(self, d, name, paths):
        p = os.path.join(d, name)
        body = ''.join(f'<path id="{i}" d="{dd}"/>' for i, dd in paths)
        with open(p, 'w') as fh:
            fh.write(f'<svg xmlns="http://www.w3.org/2000/svg"><g id="walls-L0">{body}</g></svg>')
        return p

    def test_same_moved_removed_added(self):
        with tempfile.TemporaryDirectory() as d:
            old = self.svg(d, 'a.svg', [('wall-1', 'M0,0 L100,0'), ('wall-2', 'M0,50 L100,50'),
                                         ('wall-3', 'M500,500 L600,500'), ('wall-4', 'M0,0 L0,10 L10,10 Z')])
            new = self.svg(d, 'b.svg', [('wall-9', 'M0,0 L100,0'), ('wall-8', 'M0,53 L100,53'),
                                         ('wall-7', 'M900,900 L950,900'), ('wall-6', 'M0,0 L0,10 L10,10 Z')])
            text, res = XT.walls_diff(old, new)
            got = res['L0']
            self.assertEqual(sorted(got['same']), [('wall-1', 'wall-9'), ('wall-4', 'wall-6')])
            self.assertEqual(got['moved'], [('wall-2', 'wall-8', 3.0)])
            self.assertEqual(got['removed'], ['wall-3'])
            self.assertEqual(got['added'], ['wall-7'])
            self.assertIn('2 same, 1 moved or reshaped, 1 removed, 1 added', text)


class GameMapTests(unittest.TestCase):
    def test_gamemap_keeps_the_box_aspect_and_shift(self):
        with tempfile.TemporaryDirectory() as d:
            b = rooms_bundle(d)
            game = np.full((512, 512, 4), 255, np.uint8)
            game[53:56, 101:104] = (255, 0, 0, 255)               # the data's (100, 50), 2 right and 4 down
            imgio.write_image(b.cache, 'gamemap', game, {'shift': {'px_2048': [8, 16], 'map_units': [2.0, 4.0]}})
            img, note = XT.gamemap_box(b, [80, 45, 120, 55], 400)
            self.assertEqual(img.size, (400, 100))
            px = np.asarray(img)
            ys, xs = np.nonzero(px[..., 1] < 128)
            self.assertTrue(abs(xs.mean() - 205) <= 8 and abs(ys.mean() - 55) <= 8, (xs.mean(), ys.mean()))
            self.assertIn('moved by (-2, -4)', note)
            path, _ = XT.compare_view(b, None, 'gamemap', [80, 45, 120, 55], 400, views=d)
            self.assertTrue(os.path.exists(path))

    def test_gamemap_filtered(self):
        with tempfile.TemporaryDirectory() as d:
            b = rooms_bundle(d)
            game = np.random.default_rng(1).integers(40, 90, (512, 512, 4), np.uint8)
            game[..., 3] = 255
            imgio.write_image(b.cache, 'gamemap', game, {'shift': {'px_2048': [8, 16], 'map_units': [2.0, 4.0]}})
            f = X.parse(['view', '230', '--filter', 'detail', '--gamma', '2']).filt
            a, c = (np.asarray(XT.gamemap_box(b, bx, n, f)[0]).astype(int)
                    for bx, n in (([80, 40, 144, 104], 256), ([96, 40, 128, 72], 128)))
            self.assertLessEqual(np.abs(a[16:112, 80:176] - c[16:112, 16:112]).max(), 1)     # the same in another box
            self.assertGreater(a.mean(), np.asarray(XT.gamemap_box(b, [80, 40, 144, 104], 256)[0]).mean() + 20)
            plain, _ = XT.compare_view(b, None, 'gamemap', [80, 45, 120, 55], 400, views=d)
            path, _ = XT.compare_view(b, None, 'gamemap', [80, 45, 120, 55], 400, views=d, filt=f)
            self.assertEqual(path, plain[:-4] + '-filter-detail-gamma2.png')


class FilterTests(unittest.TestCase):
    """--filter on `extract view`: the texture only, under the marks; the names; the use log."""

    def test_arguments(self):
        self.assertIsNone(X.parse(['view', '230']).filt)
        for args, said in ((['view', '230', '--gamma', '9'], '--gamma 9: give a number from 0.25 to 4'),
                           (['view', '230', '--filter', 'x'], 'no such preset'),
                           (['cover', '230', '--filter', 'dark'], 'for `extract view`')):
            with redirect_stderr(io.StringIO()) as err, self.assertRaises(SystemExit):
                X.parse(args)
            self.assertIn(said, err.getvalue())

    def run_view(self, d, *args):
        """The picture of `extract view` on a made-up scene: textured left of u = 256, paper right of it."""
        from tools.mapgen import texture
        from PIL import Image
        rgb = np.random.default_rng(2).integers(20, 60, (2048, 2048, 3), np.uint8)
        rgb[:, 1024:] = X.XI.EMPTY

        def render(sc, layer, sp, frame, size, view=(0.0, 0.0, 512.0), ctx=None, cut=None):
            k = 2048 // size if view[2] == 512 else 1
            y, x = int(view[1] * 4), int(view[0] * 4)
            out = rgb[y:y + size * k:k, x:x + size * k:k]
            return out, np.arange(size * size, dtype=np.float32).reshape(size, size), None
        sp = grid(40, 40, 60, 60, 0.0)
        n = len(sp['u'])
        b = SimpleNamespace(map='230', frame=lambda: FRAME, root=d, path=lambda *a: os.path.join(d, a[-1]))
        status, vis = np.full(n, 'hidden'), np.zeros(n, bool)
        with mock.patch.object(X, 'render_layer', render), mock.patch.object(X, 'Bundle', lambda m: b), \
                mock.patch.object(X, 'scene', lambda *a: SimpleNamespace(ids=['0:1'])), \
                mock.patch.object(X, 'read_trim', lambda *a: TRIM), mock.patch.object(X, 'trim_arg', lambda *a: None), \
                mock.patch.object(X, 'floor_spans', lambda *a: sp), mock.patch.object(X, 'views_folder', lambda b: d), \
                mock.patch.object(X, 'coverage', lambda *a: ({}, status, np.zeros(n, int), vis, None)), \
                mock.patch.object(X, 'summary_text', lambda s: ''), \
                mock.patch.object(texture, 'context', lambda: SimpleNamespace(release=lambda: None)), \
                mock.patch.dict(os.environ), redirect_stdout(io.StringIO()) as out:
            os.environ.pop('REMAPSTER_SANDBOX', None)
            self.assertFalse(X.main(['view', '230', '--layer', 'L0', '--px', '512', *args]))
        self.out = out.getvalue()
        path = self.out.splitlines()[0]
        with Image.open(path) as im:
            return path, np.asarray(im.convert('RGB')).astype(int)[34:-34, 34:-34]

    def test_texture_filtered_marks_and_paper_not(self):
        box = ['--box', '32', '32', '160', '160']
        with tempfile.TemporaryDirectory() as d:
            for kind in ('tex', 'cover'):
                plain, a = self.run_view(d, '--kind', kind, *box)
                path, b = self.run_view(d, '--kind', kind, *box, '--filter', 'dark')
                self.assertEqual(path, plain[:-4] + '-filter-dark.png')
                self.assertGreater(b.mean(), a.mean() + 10)
                if kind == 'cover':
                    red = [(p[:-20] == X.STATUS_RGB['hidden']).all(-1) for p in (a, b)]
                    self.assertTrue(red[0].any() and (red[0] == red[1]).all())
            _, whole = self.run_view(d, '--filter', 'dark')
            right = whole[:-20, 257:]
            self.assertTrue((right[1:9, 1:9] == X.XI.EMPTY).all())
            with open(os.path.join(d, 'filters.jsonl')) as fh:
                uses = [json.loads(x) for x in fh]
            self.assertEqual([u['types'] for u in uses], [['tex:L0'], ['cover:L0'], ['tex:L0']])
            self.assertEqual((uses[0]['tool'], uses[0]['box'], uses[0]['zoom'], uses[0]['preset']),
                             ('extract view', [128, 128, 640, 640], 1.0, 'dark'))

    def test_a_place_looks_the_same_in_any_box(self):
        with tempfile.TemporaryDirectory() as d:
            _, a = self.run_view(d, '--box', '32', '32', '160', '160', '--filter', 'detail')
            _, b = self.run_view(d, '--box', '64', '32', '192', '160', '--filter', 'detail')
            keep = lambda p, x0: p[40:60, x0 + 10:x0 + 60]
            self.assertLessEqual(np.median(np.abs(keep(a, 128) - keep(b, 0))), 1)

    def test_depth_takes_none(self):
        with tempfile.TemporaryDirectory() as d:
            plain, a = self.run_view(d, '--kind', 'depth')
            path, b = self.run_view(d, '--kind', 'depth', '--filter', 'dark')
            self.assertEqual(path, plain)
            self.assertTrue((a == b).all())
            self.assertIn('no filter on the height picture', self.out)
            self.assertFalse(os.path.exists(os.path.join(d, 'filters.jsonl')))


# The trim 230 had on 2026-12-20 (58dbb5c5): it stays here, whatever the finished map's trim is now.
TRIM_230 = {'format': 'remapster-trim/1', 'layers': [
    {'name': 'L0', 'why': 'the streets and the ground floors',
     'target': [{'source': 'main', 'level': 0}, {'source': 'sub', 'level': 0}],
     'ops': [{'op': 'cut', 'above': 2, 'why': 'roofs, upper storeys and arcade tops'}]},
    {'name': 'L1', 'why': 'the upper storeys, and the ground floors that lie under other floor',
     'target': [{'source': 'main', 'level': 1}, {'source': 'sub', 'level': 1},
                {'source': 'sa329', 'level': 0, 'box': [356, 177, 371, 192]}, {'source': 'sa326', 'box': [132, 254, 141, 264]}],
     'ops': [{'op': 'cut', 'above': 2, 'why': 'roofs, attics and porch roofs'}]},
    {'name': 'L2', 'why': 'the stairs and top storeys over the upper storeys',
     'target': [{'source': s, 'level': k} for k in (2, 3) for s in ('main', 'sub')],
     'ops': [{'op': 'cut', 'above': 3, 'why': 'roofs over the top storeys'}]}]}


def _have_client():
    from tools.gatherers.dat import DEFAULT_ROOT
    return os.path.exists(os.path.join(DEFAULT_ROOT, 'FFXiMain.dll'))


@unittest.skipUnless(HAVE_GL and _have_client() and soup.HAVE_RECAST, 'needs a GL context, the FFXI install and Recast')
class On230Tests(unittest.TestCase):
    """On zone 230 as the game has it, with a trim of the tests' own (TRIM_230), all in a temporary repository: neither the
    finished map's files nor the machine's cache are read."""

    @classmethod
    def setUpClass(cls):
        from tools.gatherers.dat import Client
        from tools.mapgen import bake, features, frame, reach, walkable
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        client, cls.b = Client(), Bundle('230', repo=tmp.name)
        frame.build(cls.b, client)
        walkable.decode(cls.b, client)
        bake.build(cls.b)
        reach.build(cls.b, client, {})
        features.build(cls.b, client, write_repo=False)
        walkable.build(cls.b)
        cls.trim = os.path.join(cls.b.zone, 'trim.json')
        XT.write_file(cls.trim, TRIM_230)

    def test_probe_names_the_cut_and_the_top(self):
        text = XT.probe(self.b, 'L0', 359, 224, 0.5, trim_path=self.trim)
        self.assertIn('cut here: ', text)
        ops = X.layer_named(X.read_trim(self.b, self.trim), 'L0')['ops']           # as the trim has them today
        said = [f'set by ops[{k}] (' + (f'above {op["above"]:g} over the smoothed surface)' if 'above' in op else
                                       f'fixed h {op["h"]:g})') for k, op in enumerate(ops) if op['op'] == 'cut']
        self.assertEqual(sum(x in text for x in said), 1, text)
        self.assertIn('sa331 | 0 | -3.0 | hidden', text)
        self.assertIn('| TOP', text)

    def test_many_points_in_one_run(self):
        """A line a point, and the text of each as a probe of that point alone gives it."""
        points = [(359, 224), (300, 250)]
        rows, texts = XT.probes(self.b, 'L0', points, 0.5, trim_path=self.trim)
        self.assertEqual(texts, [XT.probe(self.b, 'L0', u, v, 0.5, trim_path=self.trim) for u, v in points])
        self.assertEqual(len(rows), 3)
        self.assertRegex(rows[1], r'^359 224 \| .*hidden -3\.0.* \| h -?[\d.]+, .* \| -?[\d.]+ \(ops\[\d+\]\)$')

    def test_rooms_flag_sa331(self):
        trim = X.read_trim(self.b, self.trim)
        sc = X.scene(self.b)
        sp = X.floor_spans(self.b, trim)
        _, report, per = X.cover_all(self.b, sc=sc, sp=sp, trim=trim)
        rooms = {r['room']: r for r in report['rooms']}
        self.assertTrue(rooms['sa331']['flag'])
        self.assertAlmostEqual(rooms['sa331']['visible_share'], 0.935, delta=0.01)
        self.assertEqual(rooms['sa327']['stacked']['over'], [326])
        self.assertIn('restaurant', rooms['sa329']['markers'])
        self.assertEqual(sorted(r['room'] for r in report['rooms']), sorted(rooms))
        full = XT.room_report(self.b, sc, sp, per, trim, ceilings=True)
        self.assertTrue(all(r.get('over_floor') for r in full if r['reached_u2']))

    def test_walls_preview_stays_out_of_the_cache(self):
        kept = os.path.join(self.b.extract, 'walls.svg')                           # as the replay of the trim left it
        XT.write_file(kept, {'the': 'replay'})
        before = os.stat(kept).st_mtime_ns
        with tempfile.TemporaryDirectory() as d:
            text, svg, pngs = XT.walls_preview(self.b, X.read_trim(self.b, self.trim), 'L0', [340, 210, 365, 250], d)
            self.assertTrue(svg.startswith(d) and all(p.startswith(d) for p in pngs))
            self.assertIn("'crossings': 0", text)
            _, res = XT.walls_diff(svg, svg)
            self.assertEqual(res['L0']['removed'], [])
        self.assertEqual((before, ['walls.svg']), (os.stat(kept).st_mtime_ns, os.listdir(self.b.extract)))


class TrimArgTests(unittest.TestCase):
    def test_a_missing_file_stops_it(self):
        with tempfile.TemporaryDirectory() as d:
            b = SimpleNamespace(zone=d)
            for which in ('scratch/t3.json', 'zones', os.path.join(d, 'none.json'), d):
                with self.assertRaisesRegex(SystemExit, '--trim: no file'):
                    X.trim_arg(b, which)
            p = os.path.join(d, X.TRIM)
            open(p, 'w').close()
            self.assertEqual((X.trim_arg(b, 'zones'), X.trim_arg(b, p)), (p, p))


if __name__ == '__main__':
    unittest.main()
