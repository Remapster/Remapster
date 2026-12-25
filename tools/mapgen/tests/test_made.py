"""made.py: a stage's inputs recorded by content. Committing map.svg after check, decor.svg after compose, trim.json
after its replay or frame.json after refs never makes anything out of date (`review.composed`,
`mapgen next`, ximap's OUT OF DATE); changing a file's content does. Real git, made-up files."""
import io
import json
import os
import shutil
import subprocess
import tempfile
import time
import types
import unittest
from unittest import mock

from tools.mapgen import made as MADE, review as R, ximap_repo as XR
from tools.mapgen.bundle import Bundle, file_hash

GIT = shutil.which('git') is not None


@unittest.skipUnless(GIT, 'needs git')
class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name
        self.git('init', '-q')
        self.git('config', 'user.email', 'test@example.com')
        self.git('config', 'user.name', 'test')
        self.b = Bundle('900', repo=self.root)
        os.makedirs(self.b.zone)
        XR._GIT.clear()

    def tearDown(self):
        XR._GIT.clear()
        self.tmp.cleanup()

    def git(self, *args, later=0):
        env = dict(os.environ)
        if later:                                 # a commit made `later` seconds after now
            when = f'{int(time.time()) + later} +0000'
            env.update(GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when)
        subprocess.run(['git', '-C', self.root, *args], check=True, capture_output=True, env=env)

    def write(self, name, text, folder=None):
        p = os.path.join(folder or self.b.zone, name)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(text)
        return p

    def commit(self, *names, later=3600):
        self.git('add', '--', *(os.path.relpath(os.path.join(self.b.zone, n), self.root) for n in names))
        self.git('commit', '-q', '-m', 'x', later=later)
        XR._GIT.clear()


class Data(Base):
    """The data stages: made again when their code changes, which `mapgen stale` says."""
    def test_changed_code_makes_the_data_late(self):
        code = os.path.join(self.root, 'code')
        for n in MADE.CODE:
            self.write(n, 'old\n', code)
        self.write('walkable.geojson', '{}\n')
        self.git('add', '-A')
        self.git('commit', '-q', '-m', 'x')
        with mock.patch.object(MADE, '__file__', os.path.join(code, 'made.py')):
            self.assertEqual(MADE.data_late(self.b), [])                   # no record: by the commit of the data
            self.write('walkable.py', 'new\n', code)
            self.write('ui.py', 'new\n', code)
            self.git('add', '-A')
            self.git('commit', '-q', '-m', 'y')
            self.assertEqual(MADE.data_late(self.b), ['changed walkable.py'])
            MADE.record(self.b, 'data', MADE.data_files(self.b))           # made again, the same files: no commit
            self.assertEqual(MADE.data_late(self.b), [])
            self.write('walkable.py', 'newer\n', code)
            self.assertEqual(MADE.data_late(self.b), ['changed walkable.py'])

    def test_stale_needs_a_map(self):
        from tools.mapgen import cli
        with mock.patch.object(cli, 'write_readme'), mock.patch('sys.stderr', io.StringIO()) as said:
            with self.assertRaises(SystemExit) as end:
                cli.main(['stale'])
        self.assertEqual(end.exception.code, 2)
        self.assertIn('give at least one map key', said.getvalue())

    def test_no_git_says_nothing(self):
        self.write('walkable.geojson', '{}\n')
        self.assertEqual(MADE.data_late(self.b), [])


class Unchanged(Base):
    """A commit marked MADE.SAME (moved files, SPEC 35) makes nothing out of date; any other commit still does."""
    def setUp(self):
        super().setUp()
        self.code = os.path.join(self.root, 'code')
        for n in (*MADE.CODE, 'compose.py'):
            self.write(n, 'x = 1\n', self.code)
        for n in MADE.DATA:
            self.write(n, '{}\n')
        self.git('add', '-A')
        self.git('commit', '-q', '-m', 'the map and its code')

    def change(self, text, message, later):
        for n in ('frame.py', 'compose.py'):
            self.write(n, text, self.code)
        self.git('add', '-A')
        self.git('commit', '-q', '-m', message, later=later)

    def late(self):
        with mock.patch.object(MADE, '__file__', os.path.join(self.code, 'made.py')):
            return MADE.data_late(self.b)

    def test_the_data(self):
        for recorded in (False, True):
            with self.subTest(recorded=recorded):
                if recorded:
                    with mock.patch.object(MADE, '__file__', os.path.join(self.code, 'made.py')):
                        MADE.record(self.b, 'data', MADE.data_files(self.b))
                self.assertEqual(self.late(), [])
                self.change(f'moved = {recorded}\n', f'Files move\n\n{MADE.SAME}\n\nCo-Authored-By: x <x@x>', 60)
                self.assertEqual(self.late(), [])
        self.write('frame.py', 'not = "committed"\n', self.code)
        self.assertEqual(self.late(), ['changed frame.py'])
        self.change('y = 2\n', 'a real change', 120)
        self.assertEqual(self.late(), ['changed frame.py'])
        self.change('z = 3\n', f'Files move again\n\n{MADE.SAME}', 180)
        self.assertEqual(self.late(), ['changed frame.py'])                # the real change is still there

    def test_changed_in_some_zones(self):
        for i, (line, late) in enumerate([
                (f'{MADE.ONLY} 90 9001', False), (f'{MADE.ONLY} 900', True), (f'{MADE.ONLY} 105 900 916', True),
                (MADE.ONLY, True), (f'{MADE.ONLY} 105, 116', True)]):        # no zones, or not as the line is written: all
            with self.subTest(line=line):
                with mock.patch.object(MADE, '__file__', os.path.join(self.code, 'made.py')):
                    MADE.record(self.b, 'data', MADE.data_files(self.b))
                self.change(f'n = {i}\n', f'A box less\n\n{line}\n\nCo-Authored-By: x <x@x>', 60 * (i + 1))
                self.assertEqual(self.late(), ['changed frame.py'] if late else [])
        self.change('n = 9\n', f'Another zone\n\n{MADE.ONLY} 105', 600)
        self.assertEqual(self.late(), ['changed frame.py'])                # the change before it is still there

    def branches(self, ours, theirs, text=None, message='Merge'):
        """Two branches that both change the file, each a (text, message), and their merge: git's own, or with `text` in it."""
        self.git('checkout', '-q', '-B', 'side')
        self.change(*theirs, 60)
        self.git('checkout', '-q', '-')
        self.change(*ours, 120)
        try:
            self.git('merge', '-q', '--no-commit', 'side')
        except subprocess.CalledProcessError:
            self.assertIsNotNone(text, 'a conflict')
        for n in ('frame.py', 'compose.py') if text else ():
            self.write(n, text, self.code)
        self.git('add', '-A')
        self.git('commit', '-q', '-m', message, later=180)

    def merged(self, *args, **kw):
        """What of the code is late after `branches`, for data made before both."""
        self.change('a = 1\n\n\nb = 1\n', 'the file they start from', 30)
        with mock.patch.object(MADE, '__file__', os.path.join(self.code, 'made.py')):
            MADE.record(self.b, 'data', MADE.data_files(self.b))
        self.branches(*args, **kw)
        return self.late()

    A, B, BOTH = 'a = 2\n\n\nb = 1\n', 'a = 1\n\n\nb = 2\n', 'a = 2\n\n\nb = 2\n'

    def test_a_merge_that_joins_is_no_change(self):
        for lines, late in (((MADE.SAME, f'{MADE.ONLY} 105'), False), ((MADE.SAME, f'{MADE.ONLY} 900'), True),
                            ((f'{MADE.ONLY} 900', MADE.SAME), True), ((MADE.SAME, 'no line'), True)):
            with self.subTest(lines=lines):
                self.assertEqual(self.merged((self.A, f'x\n\n{lines[0]}'), (self.B, f'y\n\n{lines[1]}')),
                                 ['changed frame.py'] if late else [])
                with open(os.path.join(self.code, 'frame.py'), encoding='utf-8') as fh:
                    self.assertEqual(fh.read(), self.BOTH)

    def test_a_merge_solved_by_hand_is_a_change(self):
        same = f'x\n\n{MADE.SAME}'
        clash = 'a = 3\n\n\nb = 1\n'
        for theirs, text in ((clash, 'a = 4\n\n\nb = 1\n'), (self.B, self.BOTH + 'c = 1\n')):   # a conflict; more than git joins
            for line, late in (('', True), (MADE.SAME, False), (f'{MADE.ONLY} 105', False), (f'{MADE.ONLY} 900', True)):
                with self.subTest(text=text, line=line):
                    self.assertEqual(self.merged((self.A, same), (theirs, same), text=text, message=f'Merge\n\n{line}'),
                                     ['changed frame.py'] if late else [])

    def test_data_made_on_one_branch_lacks_the_other(self):
        self.change('a = 1\n\n\nb = 1\n', 'the file they start from', 30)
        self.branches((self.A, 'a real change'), (self.B, f'y\n\n{MADE.SAME}'))
        for text, late in ((self.B, True), (self.A, False), (self.BOTH, False)):          # as the code was when it was made
            with self.subTest(text=text):
                for t in (text, self.BOTH):
                    self.write('frame.py', t, self.code)
                    if t == text:
                        with mock.patch.object(MADE, '__file__', os.path.join(self.code, 'made.py')):
                            MADE.record(self.b, 'data', MADE.data_files(self.b))
                self.assertEqual(self.late(), ['changed frame.py'] if late else [])

    def test_a_merge_and_the_composed_map(self):
        place, paths = types.SimpleNamespace(base=self.root), ['code/compose.py']
        self.change('a = 1\n\n\nb = 1\n', 'the file they start from', 30)
        was = XR.code_time(place, paths)
        self.branches((self.A, f'x\n\n{MADE.SAME}'), (self.B, f'y\n\n{MADE.NEW_LOOK}'))
        self.assertEqual(XR.code_time(place, paths, (MADE.NEW_LOOK,)), was)
        self.assertGreater(XR.code_time(place, paths), was)
        self.branches(('a = 5\n\n\nb = 2\n', f'x\n\n{MADE.SAME}'), ('a = 6\n\n\nb = 2\n', f'y\n\n{MADE.SAME}'), text='a = 7\n')
        now = XR.code_time(place, paths, (MADE.NEW_LOOK,))
        self.assertGreater(now, was)

    def test_the_composed_map(self):
        place = types.SimpleNamespace(base=self.root)
        was = XR.code_time(place, ['code/compose.py'])
        self.assertTrue(was)
        self.change('moved = 1\n', f'Files move\n\n{MADE.SAME}', 3600)
        self.assertEqual(XR.code_time(place, ['code/compose.py']), was)
        self.change('look = 2\n', f'Darker ground\n\n{MADE.NEW_LOOK}\n\nCo-Authored-By: x <x@x>', 5400)
        self.assertEqual(XR.code_time(place, ['code/compose.py'], (MADE.NEW_LOOK,)), was)      # finished maps stay
        self.assertGreater(XR.code_time(place, ['code/compose.py']), was)
        self.change('coast = 3\n', f'Coasts end sooner\n\n{MADE.ONLY} 235 240', 6600)
        for zone, late in (('235', True), ('236', False), ('23', False)):
            self.assertEqual(XR.code_time(place, ['code/compose.py'], (MADE.NEW_LOOK,), zone) > was, late, zone)
        self.change('y = 2\n', 'a real change', 7200)
        self.assertGreater(XR.code_time(place, ['code/compose.py'], (MADE.NEW_LOOK,), '236'), was)

    def test_a_new_look_says_nothing_about_the_data(self):
        self.change('look = 2\n', f'Darker ground\n\n{MADE.NEW_LOOK}', 60)
        self.assertEqual(self.late(), ['changed frame.py'])


class Checked(Base):
    """check is a report, no step of the loop (2026-12-19); its record still says whether it holds the map."""
    def test_commit_after_check_still_holds(self):
        self.write('map.svg', '<svg/>\n')
        rep = self.write('report.md', 'x', os.path.join(self.b.root, 'check'))
        MADE.record(self.b, 'check', [rep])
        self.assertEqual(MADE.holds(self.b, 'check', [rep]), [])
        self.commit('map.svg')                    # committed an hour after the check ran
        self.assertEqual(MADE.holds(self.b, 'check', [rep]), [])
        self.write('map.svg', '<svg id="new"/>\n')  # a new map.svg: the report is of the old one
        self.assertEqual(MADE.holds(self.b, 'check', [rep]), ['changed map.svg'])

    def test_a_record_of_another_report(self):
        self.write('map.svg', '<svg/>\n')
        rep = self.write('report.md', 'x', os.path.join(self.b.root, 'check'))
        MADE.record(self.b, 'check', [rep])
        self.write('report.md', 'y', os.path.join(self.b.root, 'check'))
        self.assertIsNone(MADE.holds(self.b, 'check', [rep]))


class Composed(Base):
    def setUp(self):
        super().setUp()
        d = self.write('drawing.svg', '<svg/>\n')
        self.write('decor.svg', '<svg id="decor"/>\n')
        self.write('labels.json', '{"labels": []}\n')
        self.m = self.write('map.svg', f'<svg drawing="{file_hash(d)}"/><rm:mapgen map="900/0" edge="torn"/>\n')
        MADE.record(self.b, 'compose', [self.m])

    def test_commit_after_compose_is_not_stale(self):
        self.commit('map.svg', later=60)
        self.commit('decor.svg', 'labels.json', later=3600)   # committed after map.svg
        self.assertTrue(R.composed(self.b))
        place = types.SimpleNamespace(bundle=self.b, base=self.root, key='900',
                                      show=lambda p: os.path.relpath(p, self.root).replace(os.sep, '/'))
        self.assertEqual(XR.map_late(place, self.m), [])
        os.remove(MADE.path(self.b, 'compose'))   # the times alone read it as stale
        self.assertFalse(R.composed(self.b))
        self.assertIn('older than zones/900/0/decor.svg', XR.map_late(place, self.m)[0])

    def test_changed_content_is_stale(self):
        place = types.SimpleNamespace(bundle=self.b, base=self.root, key='900',
                                      show=lambda p: os.path.relpath(p, self.root).replace(os.sep, '/'))
        self.write('labels.json', '{"labels": [{"id": "a"}]}\n')
        self.assertFalse(R.composed(self.b))
        self.assertEqual(XR.map_late(place, self.m), ['older than zones/900/0/labels.json; run `mapgen compose 900`'])

    def test_a_title_with_old_levels(self):
        place = types.SimpleNamespace(bundle=self.b, base=self.root, key='900',
                                      show=lambda p: os.path.relpath(p, self.root).replace(os.sep, '/'))
        with mock.patch.object(XR.levels, 'late', return_value=('none', '1/3')):
            self.assertEqual(XR.map_late(place, self.m), ['its title shows no levels, zone.json has level 1 of 3; run `mapgen title 900` '
                                                          'and `mapgen compose 900`'])
            self.assertTrue(R.composed(self.b))       # said, and no reason to run the map again

    def test_a_map_in_the_colours_of_another_theme(self):
        place = types.SimpleNamespace(bundle=self.b, base=self.root, key='900',
                                      show=lambda p: os.path.relpath(p, self.root).replace(os.sep, '/'))
        with mock.patch.object(XR.paper, 'theme_of', return_value='escha'):
            self.assertEqual(XR.map_late(place, self.m), ['its colours are those of the theme default, zones/world.json has escha; '
                                                          'run `mapgen compose 900`'])
            with open(self.m, 'a', encoding='utf-8') as fh:
                fh.write('<rm:mapgen map="900/0" theme="escha"/>')
            self.assertEqual([w for w in XR.map_late(place, self.m) if 'theme' in w], [])


class Replays(Base):
    """ximap's OUT OF DATE on the trim.json replay and the game map."""
    def place(self):
        return types.SimpleNamespace(bundle=self.b, base=self.root, key='900',
                                     show=lambda p: os.path.relpath(p, self.root).replace(os.sep, '/'))

    def test_trim_committed_after_the_replay(self):
        self.write('trim.json', '{"layers": []}\n')
        side = self.write('heightmap.L0.json', '{}', self.b.extract)
        img = self.write('heightmap.L0.webp', '', self.b.extract)
        MADE.record(self.b, 'extract')
        self.commit('trim.json')

        def late():
            return [w for _, w in XR.warnings(self.place(), [img]) if 'replay is older' in w]
        self.assertEqual(late(), [])
        os.remove(MADE.path(self.b, 'extract'))   # the times alone read it as stale
        self.assertTrue(late())
        MADE.record(self.b, 'extract')
        self.write('trim.json', '{"layers": [{"name": "L0"}]}\n')
        self.assertTrue(late())
        self.assertTrue(os.path.exists(side))

    def test_exclude_notes_are_inputs_of_the_replay(self):
        """Only what an exclude note marks counts: not its words, nor another kind of note."""
        def notes(*ns):
            self.write('cartographer.feedback.json', json.dumps({'remarks': [
                {'id': f'n{i}', 'text': t, 'kind': k, 'applies_to': at} for i, (k, t, at) in enumerate(ns)]}))
        self.write('trim.json', '{"layers": []}\n')
        img = self.write('heightmap.L0.webp', '', self.b.extract)
        self.write('heightmap.L0.json', '{}', self.b.extract)
        MADE.record(self.b, 'extract')
        notes(('draw', 'the alley', {'sub_area': 5}), ('exclude', 'the door', {'feature': '_6t2'}))
        self.assertEqual(MADE.holds(self.b, 'extract'), [])
        notes(('exclude', 'the house', {'sub_area': 7}))
        self.assertEqual(MADE.holds(self.b, 'extract'), ['new exclude notes'])
        late = [w for _, w in XR.warnings(self.place(), [img]) if 'replay is older' in w]
        self.assertEqual(late, ["the replay is older than the editors' exclude remarks; run `mapgen extract build 900`"])
        MADE.record(self.b, 'extract')
        notes(('exclude', 'leave the house out', {'sub_area': 7}), ('draw', 'the alley', {'sub_area': 5}))
        self.assertEqual(MADE.holds(self.b, 'extract'), [])
        notes(('exclude', 'the house', {'sub_area': 8}))
        self.assertEqual(MADE.holds(self.b, 'extract'), ['changed exclude notes'])
        notes()
        self.assertEqual(MADE.holds(self.b, 'extract'), ['missing exclude notes'])

    def test_frame_committed_after_refs(self):
        self.write('frame.json', '{}\n')
        side = self.write('gamemap.json', '{"source": {"date": "2099-01-01"}}', self.b.cache)
        img = self.write('gamemap.webp', '', self.b.cache)
        MADE.record(self.b, 'refs', [side])
        self.commit('frame.json')

        def late():
            return [w for _, w in XR.warnings(self.place(), [img]) if 'older than' in w]
        self.assertEqual(late(), [])
        os.remove(MADE.path(self.b, 'refs'))
        self.assertTrue(late())
        MADE.record(self.b, 'refs', [side])
        self.write('frame.json', '{"changed": 1}\n')
        self.assertEqual(late(), ['older than zones/900/0/frame.json; run `mapgen refs 900`'])


if __name__ == '__main__':
    unittest.main()
