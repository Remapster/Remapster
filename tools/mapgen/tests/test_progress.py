"""The progress notes (progress.py): a commit only on change, on a ref of its own; the role's repository and files as
they were, its undo working; the notes from a stand-in for claude and counted ones; the timer ending with its session;
a locked repository; what the ui gets."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

from tools.mapgen import progress as P, run as U, sandgit as SG, session as SN, ui
from tools.mapgen.tests import test_run as TR
from tools.mapgen.tests import test_ui as TU

WALL = '<path id="wall-{0}" data-layer="walls" d="M{1},960 L{1},1000"/>\n'
CLAUDE = '''#!{python}
import json, os, sys, time
here = os.path.dirname(os.path.abspath(__file__))
said = sys.stdin.read()
with open(os.path.join(here, 'calls'), 'a') as fh:
    fh.write(json.dumps({'args': sys.argv[1:], 'said': said, 'cwd': os.listdir('.')}) + '\\n')
with open(os.path.join(here, 'answer')) as fh:
    a = json.load(fh)
time.sleep(a.get('sleep', 0))
print(json.dumps({'result': a['result'], 'total_cost_usd': 0.0005, 'is_error': False}))
sys.exit(a.get('exit', 0))
'''
DREW = json.dumps({'commit': 'Drew the west pier walls.', 'ui': 'Drawing the west pier walls'})


def drawing(*xs):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 2048">\n<g id="pier" data-name="West Pier">\n' + \
        ''.join(WALL.format(i, x) for i, x in enumerate(xs)) + '</g>\n</svg>\n'


@unittest.skipUnless(os.name == 'posix', 'the timer runs beside claude-p, on Linux and macOS')
class Base(unittest.TestCase):
    """A sandbox's repository with one wall drawn, a timer on it, and a stand-in for claude."""
    def setUp(self):
        self.top = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.top, ignore_errors=True)
        self.box, self.root = os.path.join(self.top, 'agent-in'), self.top
        with open(os.path.join(self.top, 'local.settings.json'), 'w') as fh:
            json.dump({'agentPlaces': os.path.join(self.top, 'agents')}, fh)      # not the machine's: it has the limits
        self.put('out/drawing.svg', drawing(1000))
        SG.init(self.box, 'the sandbox as the role gets it', ['/views/**/*.png'])
        self.bin = os.path.join(self.top, 'bin')
        os.makedirs(self.bin)
        with open(os.path.join(self.bin, 'claude'), 'w') as fh:
            fh.write(CLAUDE.replace('{python}', sys.executable))
        os.chmod(os.path.join(self.bin, 'claude'), 0o755)
        self.answer(DREW)
        p = mock.patch.dict(os.environ, {'PATH': self.bin + os.pathsep + os.environ['PATH']})
        p.start()
        self.addCleanup(p.stop)
        self.alive = True
        self.timer = self.make()

    def make(self, model='small'):
        return P.Timer({'root': self.root, 'repo': self.top, 'folder': self.box, 'role': 'cartographer', 'round': 0, 'part': 1,
                        'stem': 'cartographer-r0', 'base': SG.head(self.box), 'model': model},
                       tempfile.mkdtemp(dir=self.top), lambda: self.alive)

    def put(self, rel, text):
        p = os.path.join(self.box, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w') as fh:
            fh.write(text)

    def get(self, rel):
        with open(os.path.join(self.box, rel)) as fh:
            return fh.read()

    def answer(self, result, **kw):
        with open(os.path.join(self.bin, 'answer'), 'w') as fh:
            json.dump({'result': result, **kw}, fh)

    def calls(self):
        try:
            with open(os.path.join(self.bin, 'calls')) as fh:
                return [json.loads(x) for x in fh]
        except OSError:
            return []

    def git(self, *args):
        return subprocess.run(['git', '-C', self.box, *args], capture_output=True, text=True, check=True).stdout

    def lines(self, kind='note'):
        return [x for x in P.read(self.root) if x['kind'] == kind]


class Commits(Base):
    def test_a_commit_only_on_change(self):
        self.assertIsNone(self.timer.tick())
        self.put('out/drawing.svg', drawing(1000, 1010))
        one = self.timer.tick()
        self.assertIsNone(self.timer.tick())
        self.assertEqual((len(self.calls()), len(self.lines())), (1, 1))
        self.put('scratch/try.py', 'x')
        two = self.timer.tick()
        self.assertEqual(len(self.calls()), 1)                         # side files: no model call
        ref = f'{P.REFS}/cartographer-r0'
        self.assertEqual(self.git('log', '--format=%H %an %s', ref).splitlines()[:2],
                         [f'{two} mg Tested with a script of its own', f'{one} mg Drew the west pier walls'])
        self.assertEqual(self.git('rev-parse', f'{one}^').strip(), SG.head(self.box))
        self.assertEqual(self.git('show', f'{one}:out/drawing.svg'), drawing(1000, 1010))

    def test_the_roles_repository_is_left_as_it_was(self):
        self.put('out/labels.json', '{}')
        self.git('add', 'out/labels.json')                             # staged by the role
        self.put('out/labels.json', '{"labels": []}')                  # changed again, not staged
        self.put('out/drawing.svg', drawing(1000, 1010))
        self.put('scratch/new.py', 'x')
        self.put('views/crop.png', 'a picture')

        def state():
            files = {os.path.relpath(os.path.join(d, n), self.box): os.stat(os.path.join(d, n)).st_mtime_ns
                     for d, dirs, names in os.walk(self.box) for n in names if '.git' not in d}
            with open(os.path.join(self.box, '.git', 'index'), 'rb') as fh:
                index = fh.read()
            with open(os.path.join(self.box, '.git', 'HEAD')) as fh:
                head = fh.read()
            return files, index, head, self.git('for-each-ref', 'refs/heads'), self.git('reflog'), \
                self.git('--no-optional-locks', 'status', '--porcelain'), self.git('diff'), self.git('diff', '--cached')
        was = state()
        new = self.timer.tick()
        self.assertEqual(state(), was)
        names = self.git('ls-tree', '-r', '--name-only', new).split()
        self.assertEqual(names, ['out/drawing.svg', 'out/labels.json', 'scratch/new.py'])       # no picture

    def test_the_role_can_still_undo(self):
        """It tries a wall, a tick commits it, and `git diff` and `git checkout` still go by the role's own commit."""
        self.put('out/drawing.svg', drawing(1000, 1010))
        self.git('add', '-A')
        self.git('-c', 'user.name=mg', '-c', 'user.email=mg@x', 'commit', '-qm', 'good')
        self.put('out/drawing.svg', drawing(1000, 1010, 1500))
        self.assertTrue(self.timer.tick())
        self.assertIn('wall-2', self.git('diff'))
        self.git('checkout', '--', 'out/drawing.svg')
        self.assertEqual(self.get('out/drawing.svg'), drawing(1000, 1010))
        self.assertEqual(self.git('status', '--porcelain'), '')
        self.assertTrue(self.timer.tick())                             # the undo is a change too
        self.assertIsNone(self.timer.tick())

    def test_a_session_started_again_keeps_both_lines(self):
        self.put('out/drawing.svg', drawing(1000, 1010))
        one = self.timer.tick()
        SG.commit(self.box, 'r0: again')
        again = self.make()
        self.put('out/drawing.svg', drawing(1000, 1010, 1020))
        two = again.tick()
        self.assertEqual(self.git('rev-parse', f'{two}^1', f'{two}^2').split(), [SG.head(self.box), one])

    def test_l11_does_not_read_its_history(self):
        self.put('scratch/art.txt', 'x')
        self.assertTrue(self.timer.tick())
        os.remove(os.path.join(self.box, 'scratch', 'art.txt'))
        self.assertNotIn('scratch/art.txt', SG.history_names(self.box))
        self.assertIn('out/drawing.svg', SG.history_names(self.box))


class Harmless(Base):
    def skipped(self, why):
        with self.assertRaises(P.Skip) as e:
            self.timer.tick()
        self.assertIn(why, str(e.exception))

    def test_a_locked_repository(self):
        self.put('out/drawing.svg', drawing(1000, 1010))
        lock = os.path.join(self.box, '.git', 'index.lock')
        open(lock, 'w').close()
        self.skipped('a git command is at work')
        self.assertTrue(os.path.exists(lock))                          # not ours to remove
        os.remove(lock)
        self.assertTrue(self.timer.tick())

    def test_a_locked_ref_costs_no_second_call(self):
        self.put('out/drawing.svg', drawing(1000, 1010))
        lock = os.path.join(self.box, '.git', *P.REFS.split('/'), 'cartographer-r0.lock')
        os.makedirs(os.path.dirname(lock))
        open(lock, 'w').close()
        self.skipped('update-ref')
        os.remove(lock)
        self.assertTrue(self.timer.tick())
        self.assertEqual((len(self.calls()), len(self.lines('call')), len(self.lines())), (1, 1, 1))

    def test_half_written(self):
        """An output that does not end is left for one tick; left like that, it is what the role wants."""
        self.put('out/drawing.svg', drawing(1000, 1010)[:-10])
        self.skipped('half written')
        self.assertTrue(self.timer.tick())

    def test_the_sandbox_goes_away(self):
        shutil.rmtree(self.box)
        self.skipped('no repository')
        n = []
        self.timer.alive = lambda: n.append(1) or len(n) < 5           # and the timer goes on to its end
        P.watch(self.timer, 0.01, 0.01)

    def test_an_error_nobody_foresaw_does_not_end_the_timer(self):
        n = []
        self.timer.alive = lambda: len(n) < 3
        with mock.patch.object(self.timer, 'tick', side_effect=lambda: n.append(1) or 1 / 0), \
                self.assertLogs('mapgen.progress', 'ERROR'):
            P.watch(self.timer, 0.01, 0.01)
        self.assertEqual(len(n), 3)

    def test_starting_it_never_raises(self):
        with mock.patch.object(P.C, 'values', side_effect=ValueError('no JSON')), \
                self.assertLogs('mapgen.progress', 'WARNING'):
            self.assertIsNone(P.start(mock.Mock(root='/nowhere'), 'cartographer', 'abc'))


class Notes(Base):
    def tick(self):
        self.put('out/drawing.svg', drawing(1000, 1010, 1020))
        self.assertTrue(self.timer.tick())
        return self.lines()[-1], (self.lines('call') or [None])[-1]

    def test_both_notes_from_one_call(self):
        note, call = self.tick()
        self.assertEqual((note['note'], note['doing'], note['by']),
                         ('Drew the west pier walls', 'Drawing the west pier walls', 'model'))
        self.assertEqual((call['ok'], call['cost_usd'], call['model']), (True, 0.0005, 'small'))
        self.assertGreater(call['ms'], 0)
        one, = self.calls()
        self.assertEqual((one['cwd'], one['args'][one['args'].index('--tools') + 1]), ([], ''))
        self.assertIn('2 walls added', one['said'])
        self.assertIn('[West Pier, H-8] <path id="wall-1"', one['said'])

    def test_the_call_fails(self):
        for answer in ({'result': 'Sorry'}, {'result': DREW, 'exit': 1}, {'result': '{"commit": "Drew it"}'},
                       {'result': json.dumps({'commit': 'Drew it', 'ui': 'Drew it'})}, {'result': DREW, 'sleep': 9}):
            with self.subTest(answer), mock.patch.object(P, 'LOOK', 0.1), mock.patch.object(P.ask, '__defaults__', (
                    lambda: True, 0.8, None)):
                self.answer(**answer)
                self.timer = self.make()
                note, call = self.tick()
                self.assertEqual((note['note'], note['doing'], note['by']), (
                    'Added 2 walls in drawing.svg', 'Adding 2 walls in drawing.svg', 'plain'))
                self.assertFalse(call['ok'])
                self.assertTrue(call['error'])

    def test_no_claude(self):
        with mock.patch.object(P, 'command', return_value=['/nowhere/claude']):
            self.assertEqual(self.tick()[0]['by'], 'plain')

    def test_an_answer_slower_than_one_look(self):
        self.answer(DREW, sleep=0.4)
        with mock.patch.object(P, 'LOOK', 0.1):
            self.assertEqual(self.tick()[0]['by'], 'model')

    def test_switched_off(self):
        self.timer = self.make(model=None)
        self.assertEqual((self.tick()[0]['by'], self.calls()), ('plain', []))

    def test_counted_notes(self):
        C = P.Change
        self.assertEqual(P.plain([C('out/drawing.svg', '~', [('~', 'wall', '')] * 12 + [('+', 'floor', '')] * 3, [])]),
                         ('Changed 12 walls and 3 floors in drawing.svg', 'Changing 12 walls and 3 floors in drawing.svg'))
        self.assertEqual(P.plain([C('README', '+', [], []), C('b.py', '~', [], [])]),
                         ('Added README and 1 other file', 'Adding README and 1 other file'))

    def test_the_digest_is_capped(self):
        many = [P.Change(f'out/{i}.txt', '+', [], ['+' + 'x' * 900] * 100) for i in range(40)]
        text = P.digest([P.Change('out/drawing.svg', '~', P.svg_changes(drawing(), drawing(*range(1000, 1900))), [])] + many)
        self.assertLessEqual(len(text), P.DIGEST)
        self.assertTrue(text.startswith('IN ALL: 900 walls added\nchanged file out/drawing.svg: 900 walls added\n'
                                        'by area: West Pier 900\n'), text[:200])
        self.assertIn('more lines)', text)

    def test_what_a_changed_shape_changed_in(self):
        """241's notes told of a river drawn anew that had changed layer, and of shapes removed and added that moved."""
        svg = lambda *x: '<svg><g id="a">' + ''.join(x) + '</g></svg>'
        river = '<path id="river" data-layer="{}" class="{}" d="M{},1 L9,9"/>'
        cases = [(river.format('water', 'a', 1), river.format('water', 'a', 2), 'moved or reshaped'),
                 (river.format('decorations', 'a', 1), river.format('water', 'a', 1), 'layer decorations to water'),
                 (river.format('water', 'a', 1), river.format('water', 'b', 1), 'other look'),
                 (river.format('water', 'a', 1), river.format('water', 'a', 1).replace('river', 'lake'), 'other details'),
                 ('<path data-layer="water" d="M1,1"/>', '<path data-layer="water" d="M2,1"/>', 'moved or reshaped')]
        for old, new, word in cases:
            with self.subTest(word):
                (sign, kind, line), = P.svg_changes(svg(old), svg(new))
                self.assertEqual((sign, kind), ('~', 'water'))
                self.assertIn(f'({word})', line)
        twice = river.format('water', 'a', 1)
        self.assertEqual(len(P.svg_changes(svg(twice), svg(twice, twice))), 1)            # an id used twice

    def test_the_totals_and_the_first_drawing(self):
        new = drawing(*range(1000, 1090)).replace('</g>', '</g><g id="q" data-name="Quay">' + WALL.format('q', 5) + '</g>')
        ch = P.svg_changes(drawing(), new)
        self.assertTrue(P.totals_line([P.Change('out/drawing.svg', '~', ch, [], 91)]).startswith(
            'IN ALL: 91 walls added, in 2 areas. This is the first drawing of the whole map (drawing.svg)'))
        self.assertNotIn('whole map', P.totals_line([P.Change('out/drawing.svg', '~', ch, [], 400)]))
        labels = P.json_changes('{"labels": [{"id": "a", "type": "place"}]}',
                                '{"labels": [{"id": "a", "type": "door"}, {"id": "b"}]}')
        self.assertEqual([(s, k) for s, k, _ in labels], [('~', 'label'), ('+', 'label')])
        self.assertEqual([k for _, k, _ in P.json_changes('', '[{"id": "F001", "reply": "fixed"}]')], ['reply'])
        self.assertEqual([k for _, k, _ in P.json_changes('{}', '{"changes": [{"id": "F001"}], "new": [{}]}')],
                         ['new finding', 'ruling on a finding'])

    def say(self, text, at=None):
        self.timer.job['session'] = 'abc'
        home = os.path.join(self.top, 'home')
        os.makedirs(os.path.join(home, 'projects', 'x'), exist_ok=True)
        p = mock.patch.dict(os.environ, {'CLAUDE_CONFIG_DIR': home})
        p.start()
        self.addCleanup(p.stop)
        stamp = time.strftime('%Y-%m-%dT%H:%M:%S.5Z', time.gmtime(at or time.time()))
        with open(os.path.join(home, 'projects', 'x', 'abc.jsonl'), 'a') as fh:
            fh.write('{"cut\n' + json.dumps({'type': 'assistant', 'timestamp': stamp, 'message': {'content': [
                {'type': 'text', 'text': text}]}}) + '\n' + json.dumps({'type': 'assistant', 'timestamp': stamp, 'message': {
                    'content': [{'type': 'tool_use', 'name': 'Bash'}]}}) + '\n')

    def test_the_roles_own_sentence(self):
        """It goes to the model with the diff; it is the status alone where no output changed; and an old one is none."""
        self.say('Long ago I looked.', time.time() - 900)
        self.assertIsNone(self.timer.tick())
        self.assertEqual(self.lines(), [])
        self.say("I've now seen **every area** up close. Next I plan.")
        self.assertIsNone(self.timer.tick())                           # no file changed: a note, no commit, no call
        self.assertIsNone(self.timer.tick())
        self.assertEqual([(x['doing'], x['by'], x['commit']) for x in self.lines()],
                         [("I've now seen every area up close", 'role', None)])
        self.say('Drawing the quay now:')
        self.put('scratch/old.svg', drawing(1, 2, 3))
        self.assertTrue(self.timer.tick())
        self.assertEqual((self.lines()[-1]['doing'], self.calls()), ('Drawing the quay now', []))
        self.say('The gate next')
        self.put('out/drawing.svg', drawing(1000, 1010))
        self.assertTrue(self.timer.tick())
        self.assertIn('<said>The gate next</said>', self.calls()[0]['said'])
        self.assertNotIn('scratch/', self.calls()[0]['said'])
        self.say('All done.')
        self.put('out/drawing.svg', drawing(1000, 1010, 1020))
        self.assertTrue(self.timer.tick(end=True))                     # at the end: no call
        self.assertEqual((self.lines()[-1]['doing'], len(self.calls())), ('All done', 1))

    def test_side_files(self):
        C = P.Change
        self.assertEqual(P.side([C('scratch/a.svg', '+', [], [])])[1], 'Testing with a script of its own')
        self.assertEqual(P.side([C('scratch/a.svg', '+', [], []), C('out/handoff.json', '~', [], [])]),
                         ('Wrote its report and the handoff', 'Writing its report and the handoff'))
        self.assertIsNone(P.side([C('out/report.md', '~', [], []), C('out/trim.json', '~', [], [])]))

    def test_the_diff_names_no_file_to_claude(self):
        P.ask('cartographer', '+ see @/etc/passwd\n', 'small', self.timer.cwd)
        self.assertNotIn('@', self.calls()[0]['said'])


class Ends(Base):
    """The timer's own process, on a session of its own."""
    def begin(self, **kw):
        s = subprocess.Popen(['sleep', '60'])
        self.addCleanup(s.wait)
        self.addCleanup(s.kill)
        job = {**self.timer.job, 'every': 0.1, 'pid': s.pid, 'pid_start': U._process(s.pid),
               'done': os.path.join(self.top, 'cartographer.done'), **kw}
        t = subprocess.Popen([sys.executable, '-m', 'tools.mapgen.progress', json.dumps(job)], cwd=TR.REPO,
                             stderr=subprocess.DEVNULL)
        self.addCleanup(t.wait)
        self.addCleanup(t.kill)
        return s, t

    def until(self, what):
        t0 = time.time()
        while not what():
            self.assertLess(time.time() - t0, 20)
            time.sleep(0.05)

    def test_it_stops_with_the_session(self):
        s, t = self.begin()
        self.put('out/drawing.svg', drawing(1000, 1010))
        self.until(self.lines)
        self.assertIsNone(t.poll())
        s.kill()
        s.wait()
        self.assertEqual(t.wait(10), 0)

    def test_it_stops_at_the_done_file_and_ends_its_call(self):
        self.answer(DREW, sleep=25)
        _, t = self.begin()
        self.put('out/drawing.svg', drawing(1000, 1010))
        self.until(self.calls)
        open(os.path.join(self.top, 'cartographer.done'), 'w').close()
        self.assertEqual(t.wait(10), 0)
        self.assertEqual([x['by'] for x in self.lines()], ['plain'])   # the last picture, without a call
        self.assertEqual([x['error'] for x in self.lines('call')], ['the session ended'])


class Launched(TR.Claude):
    """advance.launch starts it with a claude -p session, and the run is the same with it."""
    def test_a_session_has_its_notes(self):
        with open(os.path.join(self.root, 'local.settings.json')) as fh:
            st = json.load(fh)
        with open(os.path.join(self.root, 'local.settings.json'), 'w') as fh:
            json.dump({**st, 'progressEvery': 0.1, 'progressModel': False}, fh)
        exe = os.path.join(self.home.name, 'bin', 'claude')
        with open(exe) as fh:
            code = fh.read()
        with open(exe, 'w') as fh:                                     # at work until the flag goes
            fh.write(code.replace('time.sleep(60)', "[time.sleep(0.05) for _ in range(600) if os.path.exists("
                                  "os.path.join(home, 'slow'))]"))
        slow = self.flag('slow')
        self.assertEqual(self.step(launcher=self.how), 0, self.said)
        folder = TR.sandbox.folder_of(self.b, 'surveyor')
        with open(os.path.join(folder, 'out', 'trim.json'), 'w') as fh:
            fh.write(TR.TRIM)
        for _ in range(200):
            if P.notes(self.b.root):
                break
            time.sleep(0.05)
        self.assertEqual([(x['role'], x['round'], x['text']) for x in P.notes(self.b.root)],
                         [('surveyor', 0, 'Adding 1 trim in trim.json')])
        os.remove(slow)
        self.finished()
        self.assertEqual(self.step(launcher=self.how), 0, self.said)
        self.assertTrue(SN.runs(self.b, 'surveyor')[0]['end'])
        self.assertTrue(all(self.timers) and len(self.timers) == 2)          # the surveyor's and the cartographer's
        self.assertIn('agent-out: what the surveyor left', SG._git(folder, 'log', '--format=%s').stdout)

    def test_timings_count_the_calls_apart(self):
        self.step(launcher=self.how)
        self.finished()
        self.assertNotIn('Progress notes', U.timings_md(self.b))
        with open(os.path.join(self.b.root, P.FILE), 'w') as fh:
            for ok in (True, False):
                fh.write(json.dumps({'kind': 'call', 'at': 1, 'ms': 30000, 'cost_usd': 0.001 if ok else None, 'ok': ok}) + '\n')
        self.assertIn('Progress notes, not in the table: 2 model calls (1 failed), 1.0 min beside the roles, $0.001.',
                      U.timings_md(self.b))


for name in [n for n in dir(TR.Claude) if n.startswith('test_')]:        # those are test_run's
    setattr(Launched, name, None)


class Page(TU.Base):
    def note(self, role, k, text, at):
        with open(os.path.join(self.b.root, P.FILE), 'a') as fh:
            fh.write(json.dumps({'kind': 'note', 'at': at, 'role': role, 'round': k, 'part': 1, 'note': 'Did ' + text,
                                 'doing': text}) + '\n')

    def told(self, role):
        return ui.notes_json(self.b, SN.load(self.b), role)

    def test_a_run_with_no_notes(self):
        self.assertEqual(ui.run_json(self.listed, self.w, '900_1')['notes'], {'status': None, 'earlier': []})

    def test_the_status_and_the_earlier_ones(self):
        self.note('surveyor', 1, 'Cutting a roof', 100)
        self.note('surveyor', 1, '<b>Cutting</b> a deck', 160)
        with open(os.path.join(self.b.root, P.FILE), 'a') as fh:
            fh.write('{"kind": "call", "at": 161, "cost_usd": 1}\n{"kind": "note", "at": 1')      # cut short
        at_work = self.told('surveyor')
        self.assertEqual(at_work['status'], {'at': 160, 'role': 'surveyor', 'rev': 0, 'text': '<b>Cutting</b> a deck'})
        self.assertEqual([x['text'] for x in at_work['earlier']], ['Cutting a roof'])
        ended = ui.run_json(self.listed, self.w, '900_1')['notes']     # nothing at work: all of them, no status
        self.assertEqual((ended['status'], len(ended['earlier'])), (None, 2))

    def test_another_roles_note_is_no_status(self):
        self.note('surveyor', 1, 'Cutting a roof', 100)
        self.assertIsNone(self.told('cartographer')['status'])
        doc = SN.load(self.b)
        doc['roles']['surveyor']['runs'].append({'round': 1, 'start': '2026-12-20T10:00:00'})
        SN.save(self.b, doc)
        self.assertIsNone(self.told('surveyor')['status'])             # its last round's

    def test_the_page_escapes_them(self):
        with open(ui.PAGE, encoding='utf-8') as fh:
            page = fh.read()
        self.assertIn('${esc(say)}', page)                            # the status on the board, said from status.text
        self.assertIn('${esc(n.text)}', page)


if __name__ == '__main__':
    unittest.main()
