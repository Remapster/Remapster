"""Tooling plan B.3, B.4, B.6: `mapgen run` and `wait` with the fake launcher (canned outputs), whole loops on a made-up
map; the claude -p launcher's command and its handling of sessions, with a stand-in for claude; the timings and the PR's
text."""
import contextlib
import datetime
import glob
import hashlib
import io
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

from tools.mapgen import advance as A
from tools.mapgen import (cli, compose, extract, findings as F, notes as N, osys, progress as P, review as R, run as U, sandbox,
                          session as SN, zonerun)
from tools.mapgen.bundle import Bundle
from tools.mapgen.tests import standin
from tools.mapgen.tests import test_compose as TC
from tools.mapgen.tests import test_review as TR
from tools.mapgen.tests import test_sandbox as TS
from tools.mapgen.tests.test_advance import ME

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
TRIM = '{"format": "remapster-trim/2", "trims": [{"name": "ground"}]}'
PASSES = {'passed': True, 'goal': 0.98, 'layers': [{'layer': 'ground', 'visible_share': 1.0}],
          'overall': {'visible_share': 1.0}}
DECOR = TS.PX_DRAWING.replace(TS.PX_FLOOR, '<circle id="fountain" data-layer="landmarks" class="rm-s-landmark" '
                              'cx="400" cy="300" r="20"/>')
LABELS = json.dumps({'units': 'px', 'labels': []})
LOW, MED = TR.finding(severity='low', cell='C-3'), TR.finding(severity='medium')
FIXED = [{'id': 'F001', 'status': 'fixed', 'why': 'drawn'}]


def nth(k):
    """The round's number in mapgen of a role's k-th visit, as these tests count them: 1 is r0, '1-cells' is r0-cells."""
    return k - 1 if isinstance(k, int) else re.sub(r'^\d+', lambda m: str(int(m[0]) - 1), k)


class Base(unittest.TestCase):
    """A map with its data and no role's work, in a git repository; check, the map's picture, the cell pictures, the trim's replay
    and the composing itself are stand-ins."""
    def setUp(self):
        self.repo = TC.TempRepo().__enter__()
        self.repo.code()
        self.root = self.repo.root
        self.b = TS.make_map(self.repo)
        self.git('init', '-q')
        self.git('add', '-A', '--', 'zones', 'addons')
        self.git('commit', '-q', '-m', 'start', env={**os.environ, **ME})
        with open(os.path.join(self.root, 'local.settings.json'), 'w') as fh:
            json.dump({'editorName': 'The Owner', 'editorEmail': 'owner@example.org',
                       'agentPlaces': os.path.join(self.root, 'agents'),            # not the machine's
                       'progressEvery': 0}, fh)     # no timer: it outlives its session, and would write while tearDown
                                                    # removes the folder. A test of Claude may set it
        self.canned = tempfile.TemporaryDirectory()
        self.composed, self.cover = [], [PASSES]
        self.read_trim = extract.read_trim
        self.final_compose, self.take_out = cli.final_compose, sandbox.take_out
        self.need = ['H-9']
        for p in (mock.patch('tools.mapgen.sandbox.cut_cells', side_effect=self.cut),
                  mock.patch('tools.mapgen.extract.build'),
                  mock.patch('tools.mapgen.extract.read_trim', return_value={}),
                  mock.patch('tools.mapgen.extract.cover_all', side_effect=lambda *a, **k: (None, self.cover.pop(0) if len(
                      self.cover) > 1 else self.cover[0], None)),
                  mock.patch('tools.mapgen.cli.final_compose', side_effect=self.compose),
                  mock.patch('tools.mapgen.advance.report', return_value=mock.Mock(returncode=0, stdout='ok\n')),
                  mock.patch('tools.mapgen.run.data_due', return_value=False)):
            p.start()
            self.addCleanup(p.stop)
        self.can('surveyor', 1, **{'trim.json': TRIM})
        self.can('cartographer', 1, **{'drawing.svg': TS.PX_DRAWING})
        self.can('decorator', 1, **{'decor.svg': DECOR, 'labels.json': LABELS})

    def tearDown(self):
        sandbox._unlock(self.root)
        self.canned.cleanup()
        self.repo.__exit__()

    def git(self, *args, env=None):
        return subprocess.run(['git', '-C', self.root, *args], capture_output=True, text=True, check=True,
                              env=env).stdout.strip()

    def compose(self, bundle):
        """compose: fails with the next of self.fail_with, else writes a map."""
        errors = self.fail_with.pop(0) if getattr(self, 'fail_with', None) else None
        self.composed.append(errors)
        if errors:
            f = R.fail(bundle, 'compose', [errors], 'compose failed')
            return False, f'compose failed, recorded as {f["id"]}'
        with open(os.path.join(bundle.zone, 'map.svg'), 'w') as fh:
            fh.write(TR.MAP.replace('M20,20 L220,20"', f'M20,{20 + len(self.composed)} L220,20"'))
        R.passed(bundle, 'compose')
        R.step_done(bundle, 'compose')
        return True, 'composed'

    def cut(self, bundle, folder, **kw):
        """cut_cells: a picture per needed cell, with its sidecar."""
        for c in self.need:
            d = os.path.join(folder, 'views', 'cells', c)
            os.makedirs(d, exist_ok=True)
            x0, y0, x1, y1 = R.cell_box(c)
            with open(os.path.join(d, 'map.json'), 'w') as fh:
                json.dump({'box': [x0 - 128, y0 - 128, x1 + 128, y1 + 128], 'panels': [{'type': 'map', 'scale': 4}]}, fh)
        SN.update_run(bundle, 'reviewer', cells_needed=self.need)
        return '1 cell', ['H-9']

    def can(self, role, k, **files):
        d = os.path.join(self.canned.name, f'{role}-r{nth(k)}')
        os.makedirs(d, exist_ok=True)
        for name, text in files.items():
            with open(os.path.join(d, name.replace('__', '.')), 'w') as fh:
                fh.write(text)

    def review(self, k, new=(), changes=(), **kw):
        self.can('reviewer', k, **{'review-delta.json': json.dumps(TR.delta(new, changes, **kw))})

    def step(self, **kw):
        code, lines = U.run(self.b, self.root, pin=False, **kw)
        self.said += lines
        return code

    def go(self, **kw):
        """`mapgen run --launcher fake`, then wait."""
        self.said = []
        U.launcher_of(self.b, 'fake', self.canned.name, self.root)
        code = U.wait(self.b, lambda: self.step(**kw), poll=0.01)
        return code, '\n'.join(self.said)

    def ran(self):
        """The order the roles ran in, '<role><nth visit>': `cartographer2` is its r1."""
        rows = [x for x in U.timing_rows(self.b) if x[1] in sandbox.ORDER and 'sent back' not in str(x[2])]
        doc = SN.load(self.b)
        self.assertEqual(len(rows), sum(len(x['runs']) for x in doc['roles'].values()))
        return [f'{m[1]}{int(m[2]) + 1}{m[3]}' for line in self.said
                for m in [re.match(r'launched: the ([a-z-]+), r(\d+)(\S*)', line)] if m]

    def message(self, role, k):
        with open(os.path.join(self.b.root, 'sessions', f'{role}-r{nth(k)}.msg')) as fh:
            return fh.read()

    def why(self, role, k):
        return SN.runs(self.b, role)[k - 1]['why']


BUILD = ['surveyor1', 'cartographer1', 'decorator1', 'reviewer1']


class Loops(Base):
    def test_a_run_ends_with_no_open_medplus(self):
        """Build, a review with a medium finding, its fixes, a review that closes it."""
        self.review(1, [MED, TR.finding('decorator', 'low', 'D-4'), TR.finding('data', 'high', 'A-1')])
        self.review(2, [LOW], FIXED)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), BUILD + ['cartographer2', 'decorator2', 'reviewer2'])
        self.assertEqual(SN.load(self.b)['end']['how'], 'r1: no open medium+')
        self.assertEqual(SN.load(self.b)['state'], 'ended')
        msg = self.message('cartographer', 2)
        f = F.load(self.b)['findings']
        self.assertIn('\n' + json.dumps({k: v for k, v in f[0].items() if k != 'history'}).replace('"fixed"', '"open"')
                      + '\n', msg)                                         # verbatim
        self.assertNotIn('F002', msg)
        self.assertIn('"id": "F002"', self.message('decorator', 2))        # the low goes out too
        self.assertEqual([self.why('cartographer', 2), self.why('decorator', 2), self.why('reviewer', 2)],
                         ['findings', 'findings', 'review'])
        self.assertIn('Open findings: 1 medium, 1 low;', self.message('reviewer', 2))
        log = self.git('log', '--format=%s').splitlines()
        self.assertEqual(sum('review loop 1, r0' in x for x in log), 1)        # one commit per review
        self.assertEqual(sum(x.endswith(' cartographer') for x in log), 2)           # and per agent-out
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')
        rounds = SN.load(self.b)['rounds']
        self.assertEqual([(x['n'], x['route'] and x['route']['first']) for x in rounds], [(0, 'cartographer'), (1, None)])
        self.assertTrue(all('compose_s' in x for x in rounds))              # each review's own compose (234)
        self.assertNotIn('compose_s_next', SN.load(self.b))
        with open(os.path.join(self.b.root, 'pr', 'body.md')) as fh:
            body = fh.read()
        for word in ('The run ended: r1: no open medium+.', '(low, cartographer, ', '(high, data, A-1)', '| Cartographer | 2 |'):
            self.assertIn(word, body)
        self.assertEqual(self.step(), 0)                                   # nothing more to do, and nothing done twice
        self.assertFalse([x for x in self.said if x.startswith('check')])          # a report only on request
        self.assertEqual(sum(x.startswith('picture') for x in self.said), 1)

    def test_answers_and_handoffs_reach_those_they_are_for(self):
        """Tooling plan C.3, G16: a role's replies land in findings.json and the reviewer's message names them; what
        the decorator says of the drawing reaches the reviewer, who alone makes it a finding."""
        self.can('decorator', 1, **{'handoff.json': json.dumps(
            [{'id': 'gate', 'for': ['cartographer'], 'text': 'a wall crosses the gate'}]), 'report.md': 'mine'})
        self.review(1, [MED])
        self.can('cartographer', 2, **{'replies.json': json.dumps([{'id': 'F001', 'reply': 'fixed', 'text': 'cut it'}])})
        self.review(2, changes=FIXED)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertIn('replies since your last review: none.', self.message('reviewer', 1))
        self.assertIn('replies since your last review: F001.', self.message('reviewer', 2))
        with open(os.path.join(self.b.root, 'review-in', 'round.json')) as fh:
            self.assertEqual([(x['from'], x['id'], x['text']) for x in json.load(fh)['handoffs']],
                             [('decorator', 'gate', 'a wall crosses the gate')])
        self.assertNotIn('a wall crosses the gate', self.message('cartographer', 2))
        self.assertEqual([(h['by'], h.get('reply'), h.get('status')) for h in F.load(self.b)['findings'][0]['history']],
                         [('reviewer', None, 'open'), ('cartographer', 'fixed', None), ('reviewer', None, 'fixed')])
        self.assertEqual(self.git('show', f'HEAD:{os.path.relpath(self.b.zone, self.root)}/reports/decorator.md'.replace(os.sep, '/')), 'mine')

    def test_a_role_with_no_findings_reruns_with_none(self):
        self.review(1, [TR.finding('surveyor', 'high', 'B-2')])
        self.review(2, changes=FIXED)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), BUILD + ['surveyor2', 'cartographer2', 'decorator2', 'reviewer2'])
        for role in ('cartographer', 'decorator'):
            self.assertIn('Open findings for you, verbatim: none.', self.message(role, 2))
            self.assertEqual(self.why(role, 2), 'upstream')

    def test_it_ends_after_review_8_with_the_fixes(self):
        self.review(1, [MED])
        for k in range(2, 9):
            self.review(k, changes=[{'id': 'F001', 'why': 'still there'}])
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran()[-3:], ['reviewer8', 'cartographer9', 'decorator9'])
        self.assertEqual(SN.load(self.b)['end']['how'], '8 reviews; the fixes after r7 are not reviewed')
        self.assertEqual(len(self.composed), 9)

    def test_a_failed_cover_resumes_the_surveyor(self):
        self.cover[:] = [TS.COVER_FAILS, PASSES]
        self.review(1)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), ['surveyor1', 'surveyor2', 'cartographer1', 'decorator1', 'reviewer1'])
        self.assertEqual(self.why('surveyor', 2), 'cover')
        self.assertIn('What failed, verbatim: extract cover failed on your last trim: cover: trim ground shows 0.900',
                      self.message('surveyor', 2))

    def test_a_failed_compose_resumes_the_role_whose_file_it_is(self):
        self.fail_with = ['drawing.svg: not a valid drawing: no floor-L0', None, 'labels.json: no text']
        self.review(1, [MED])
        self.review(2, changes=FIXED)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), BUILD[:3] + ['cartographer2', 'decorator2', 'reviewer1', 'cartographer3',
                                                  'decorator3', 'decorator4', 'reviewer2'])
        self.assertEqual([self.why('cartographer', 2), self.why('decorator', 2), self.why('decorator', 4)],
                         ['compose', 'upstream', 'compose'])
        self.assertIn('What failed, verbatim: compose failed: drawing.svg: not a valid drawing: no floor-L0',
                      self.message('cartographer', 2))
        self.assertNotIn('compose failed', self.message('decorator', 2))
        self.assertEqual(len(self.composed), 4)

    def test_a_held_review_is_sent_again(self):
        self.can('reviewer', 1, **{'review-delta.json': json.dumps({'summary': 'fine'})})                 # no `new`
        self.can('reviewer', 2, **{'review-delta.json': json.dumps({'findings': [], 'nothing': 1})})      # nothing known
        self.review(3)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), BUILD + ['reviewer2', 'reviewer3'])
        self.assertEqual([self.why('reviewer', 2), self.why('reviewer', 3)], ['resend', 'refused'])
        msg = self.message('reviewer', 2)
        self.assertIn('Review r0 of map 900/0 (at most 8 in a loop, from r0) again, the same review.', msg)
        self.assertIn('NOT TAKEN from your last review, send it again if it still holds:\n- new: missing', msg)
        self.assertIn('nothing in it that is known', self.message('reviewer', 3))
        self.assertEqual(SN.load(self.b)['end']['how'], 'r0: no open medium+')
        self.assertEqual(len(R.record(self.b)['loops'][0]['rounds']), 1)

    def test_a_reviewer_that_leaves_nothing_stops_for_the_owner(self):
        code, text = self.go()
        self.assertEqual(code, 1, text)
        self.assertEqual(self.ran()[-4:], [f'reviewer{k}' for k in range(1, 5)])
        self.assertIn("agent-out refused the reviewer's attempt 4 times running: the coordinator decides", text)

    def test_a_failed_session_stops_and_resumes(self):
        self.can('cartographer', 1, exit='1', reply__txt='Not logged in')
        code, text = self.go()
        self.assertEqual(code, 1, text)
        self.assertIn("the cartographer's session failed: exit 1: Not logged in. `mapgen run 900/0` resumes it",
                      text)
        self.assertFalse(os.path.exists(os.path.join(self.b.zone, 'drawing.svg')))    # nothing was taken
        os.remove(os.path.join(self.canned.name, 'cartographer-r0', 'exit'))
        self.review(1)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), [x for x in BUILD if x != 'surveyor1'])           # the same round, not another
        self.assertEqual(len(SN.runs(self.b, 'cartographer')[0]['failed_launches']), 1)

    def test_a_new_loop_after_people_add_notes(self):
        self.review(1)
        self.assertEqual(self.go()[0], 0)
        N.add_note(self.b, 'reviewer', {'id': 'stairs', 'by': 'Akaden', 'kind': 'note', 'why': 'before the PR',
                                        'text': 'Look at the north stairs.'})
        cwd = os.getcwd()
        os.chdir(self.root)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                cli.main(['review', '900', '--by', 'Akaden'])
        finally:
            os.chdir(cwd)
        self.assertEqual(SN.load(self.b)['state'], 'ended')                # that run is over
        self.review(1, remarks={'reviewer:stairs': 'followed'})
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), ['reviewer1'])                        # of a new run, a new session
        self.assertIn('a new run: the last one is over', text)
        self.assertEqual([x['loop'] for x in F.load(self.b)['rounds']], [1, 2])
        self.assertEqual(SN.load(self.b)['state'], 'ended')

    def test_notes_for_a_role_start_the_loop_with_it(self):
        """Fixes after the Jeuno runs, 12: no review first; the cartographer, the decorator, compose, then the review."""
        self.review(1)
        self.assertEqual(self.go()[0], 0)
        N.add_note(self.b, 'cartographer', {'id': 'gate', 'by': 'Akaden', 'kind': 'note', 'why': 'before the PR',
                                            'text': 'The gate is open.'})
        self.can('cartographer', 1, **{'drawing.svg': TS.PX_DRAWING.replace('L80,320', 'L80,330')})
        self.review(1, remarks={'cartographer:gate': 'followed'})
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), ['cartographer1', 'decorator1', 'reviewer1'])
        self.assertIn("Feedback new or changed since the map's last review: cartographer:gate.", self.message('cartographer', 1))
        self.assertEqual([(x['loop'], x['round']) for x in F.load(self.b)['rounds']], [(1, 0), (2, 0)])

    def test_a_new_run_on_a_reviewed_map(self):
        """The run folder is new, the map's record is not: its reviewer has seen no cell, and a role's first run may
        come with findings."""
        self.review(1)
        SN.put(self.b, started='2026-12-01T10:00:00')     # else both runs may begin in one second, which is a run's name in the history
        self.assertEqual(self.go()[0], 0)
        sandbox._unlock(self.b.root)
        osys.rmtree(self.b.root)
        self.assertTrue(sandbox.first_review(self.b))
        R.start(self.b, 'Akaden', 'people added notes')
        self.review(1, [MED])
        self.review(2, changes=FIXED)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), ['reviewer1', 'cartographer1', 'decorator1', 'reviewer2'])
        self.assertRegex(self.message('cartographer', 1),
                         r'This is your first round\.\nhistory\.json: .*\nOpen findings for you, verbatim: \n{"id": "F001"')

    def test_the_newest_words_of_a_reopened_finding(self):
        """Words a later review kept it open with are newer than those that reopened it; a finding that never came
        back has none."""
        h = [{'status': 'open', 'by': 'reviewer', 'loop': 1, 'round': 0, 'text': 'first'},
             {'status': 'fixed', 'by': 'reviewer', 'loop': 1, 'round': 1, 'text': 'drawn'}]
        self.assertIsNone(SN.reopened({'history': h[:1]}))
        h.append({'status': 'open', 'by': 'reviewer', 'loop': 2, 'round': 0, 'text': 'back'})
        self.assertEqual(SN.reopened({'history': h})['text'], 'back')
        h.append({'reply': 'fixed', 'by': 'cartographer', 'text': 'moved it'})
        h.append({'status': 'open', 'by': 'reviewer', 'loop': 2, 'round': 1, 'text': 'still back'})
        self.assertEqual(SN.reopened({'history': h}), {'loop': 2, 'round': 1, 'text': 'still back'})

    def test_lessons_of_an_earlier_run(self):
        """Fixes of 2026-12-20 (2): a role's findings fixed in an earlier run come as short keep lines; one that comes back
        carries the words it was opened again with."""
        doc = F.load(self.b)
        F.merge_delta(doc, TR.delta([TR.finding('decorator', text='The label lies on the outline.'),
                                     TR.finding('cartographer', text='The gate is shut.')]), 1, 1)
        F.merge_delta(doc, TR.delta(changes=[{'id': i, 'status': 'fixed', 'why': 'drawn'} for i in ('F001', 'F002')]), 1, 2)
        F.withdraw_open(doc, 'Akaden', 'fresh run')
        for f in doc['findings']:
            f['history'].append({'by': 'Akaden', 'at': '2026-12-20T23:37Z', 'text': 'fresh run', 'fresh': True})
        F.merge_delta(doc, TR.delta(changes=[{'id': 'F002', 'status': 'open', 'why': 'It is back: wall-84 shuts it.'}]), 2, 1)
        F.save(self.b, doc)
        self.review(1, changes=[{'id': 'F002', 'status': 'fixed', 'why': 'open now'}])
        code, text = self.go()
        self.assertEqual(code, 0, text)
        deco, carto = self.message('decorator', 1), self.message('cartographer', 1)
        self.assertIn('keep them so', deco)
        self.assertIn('- keep: F001 (H-9/b3): The label lies on the outline.', deco)
        self.assertNotIn('- keep:', carto)                                    # its one is open again
        self.assertIn('"reopened": {"loop": 2, "round": 1, "text": "It is back: wall-84 shuts it."}', carto)
        self.assertIn('A finding with `reopened` came back', carto)

    def test_one_run_at_a_time(self):
        self.said = []
        with U._flock(osys.run_lock(self.b.root)):
            self.assertEqual(self.step(launcher=U.Fake()), 1)
        self.assertIn('another `mapgen run` is at work', self.said[-1])
        self.assertIsNone(A.in_flight(self.b))

    # ---- the second review of #66: stops at any point, and output nobody foresaw

    def stopped(self, what, after=False, **kw):
        """Run steps with mg killed at its next call of `what`, before it did anything or (`after`) when it had."""
        real = self.real(what)
        hit = []

        def die(*a, **k):
            if hit:
                return real(*a, **k)
            hit.append(1)
            if after:
                real(*a, **k)
            raise KeyboardInterrupt
        with mock.patch(f'tools.mapgen.{what}', side_effect=die):
            with self.assertRaises(KeyboardInterrupt):
                self.go(**kw)

    def real(self, what):
        mod, _, name = what.rpartition('.')
        return getattr(__import__(f'tools.mapgen.{mod}', fromlist=[name]), name)

    def test_a_list_in_the_delta_file_closes_nothing(self):
        """`[]` read as the whole list of old marked F001 fixed and ended the run; one without cells crashed."""
        self.review(1, [MED])
        self.can('reviewer', 2, **{'review-delta.json': '[]'})
        self.can('reviewer', 3, **{'review-delta.json': json.dumps([{'role': 'cartographer', 'text': 'x'}])})
        self.review(4, changes=FIXED)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), BUILD + ['cartographer2', 'decorator2', 'reviewer2', 'reviewer3', 'reviewer4'])
        for k in (3, 4):
            self.assertIn('review-delta.json: want an object, {"format": "remapster-review-delta/1", "new": [...]',
                          self.message('reviewer', k))
        self.assertEqual([(x['round'], len(x.get('skipped', []))) for x in F.load(self.b)['rounds']], [(0, 0), (1, 0)])

    def test_stopped_while_it_cuts_the_cells(self):
        """The cells are cut before the reviewer starts, and the words it was sent back with stay."""
        self.can('reviewer', 1, **{'review-delta.json': '[]'})             # refused: round 2 has a reason
        self.review(2)
        cuts = iter((self.cut, mock.Mock(side_effect=KeyboardInterrupt)))
        with mock.patch('tools.mapgen.sandbox.cut_cells', side_effect=lambda *a, **kw: next(cuts)(*a, **kw)):
            with self.assertRaises(KeyboardInterrupt):
                self.go()
        self.assertEqual(A.in_flight(self.b)[0], 'reviewer')

        def cells(bundle, folder, repo='.'):
            self.cut(bundle, folder)
            SN.update_run(bundle, 'reviewer', cells_changed=['H-9'])
            return '2 cells', ['H-9']
        with mock.patch('tools.mapgen.sandbox.cut_cells', side_effect=cells) as cut:
            code, text = self.go()
        self.assertEqual(code, 0, text)
        cut.assert_called_once()
        self.assertIn('Cells changed: H-9 (`cells.py before CELL` shows one as the last review saw it).', self.message('reviewer', 2))
        self.assertIn('What failed, verbatim: agent-out refused your last attempt: ', self.message('reviewer', 2))
        self.assertEqual(self.ran(), ['reviewer2'])
        self.assertNotIn('starting', SN.load(self.b))

    def test_stopped_in_agent_in(self):
        """Stopped once the new run is in run.json but not in the log: the next agent-in has the same reason, and the
        attempts before it still count."""
        self.can('reviewer', 1, **{'review-delta.json': '[]'})
        self.can('reviewer', 3, **{'review-delta.json': '[]'})             # r2 is the stopped one
        self.review(4)
        seen = []
        real = sandbox._write_manifest

        def die(folder, text):
            if len(SN.runs(self.b, 'reviewer')) == 2 and not seen:
                seen.append(folder)
                raise KeyboardInterrupt
            return real(folder, text)
        with mock.patch('tools.mapgen.sandbox._write_manifest', side_effect=die):
            with self.assertRaises(KeyboardInterrupt):
                self.go()
        self.assertEqual(len(SN.runs(self.b, 'reviewer')), 2)
        self.assertIsNone(A.in_flight(self.b))
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertIn('agent-out refused your last attempt: ', self.message('reviewer', 3))
        self.assertIn('agent-out refused the reviewer\'s attempt 2 times running', text)

    def test_stopped_after_the_review_was_recorded(self):
        for what in ('sandbox._review_taken', 'sandbox._ran', 'session.step'):
            with self.subTest(what):
                self.tearDown()
                self.setUp()
                self.review(1, [MED])
                self.review(2, changes=FIXED)
                if what == 'sandbox._review_taken':
                    self.stopped(what)
                else:                                                      # its end in run.json, not in the log
                    with mock.patch.object(sandbox, '_review_taken', side_effect=self.after_ran):
                        with self.assertRaises(KeyboardInterrupt):
                            self.go()
                self.assertEqual(A.in_flight(self.b)[0], 'reviewer')
                code, text = self.go()
                self.assertEqual(code, 0, text)
                self.assertEqual([x['round'] for x in F.load(self.b)['rounds']], [0, 1])
                self.assertEqual(self.ran(), ['cartographer2', 'decorator2', 'reviewer2'])
                self.assertEqual(SN.load(self.b)['end']['how'], 'r1: no open medium+')

    def after_ran(self, bundle, asked, rnd, told, t0):
        SN.update_run(bundle, 'reviewer', report=[], skipped=[])
        sandbox._ran(bundle, 'reviewer', t0, ok=True)
        raise KeyboardInterrupt

    def test_a_torn_manifest(self):
        """What a stopped write leaves beside a placed file is mg's, not the agent's."""
        self.review(1)
        self.stopped('sandbox.set_start')
        folder = sandbox.folder_of(self.b, 'surveyor')
        for rel in ('MANIFEST.txt.tmp4711', 'START.md.tmp4711'):
            with open(os.path.join(folder, rel), 'w') as fh:
                fh.write('half')
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), BUILD)                                # no attempt refused
        self.assertEqual([n for n in os.listdir(folder) if '.tmp' in n], [])

    def test_output_nobody_foresaw(self):
        """A trim without layers, a label without an id: the role gets the error, and then goes on."""
        self.can('surveyor', 1, **{'trim.json': '{"format": "remapster-trim/2"}'})
        self.can('surveyor', 2, **{'trim.json': TRIM})
        self.can('decorator', 1, **{'labels.json': '{"units": "px", "labels": [{"type": "area"}]}'})
        self.can('decorator', 2, **{'decor.svg': DECOR, 'labels.json': LABELS})
        self.review(1)

        def cover(bundle, trim, keep=None):
            return None, (trim['trims'], PASSES)[1], None
        with mock.patch('tools.mapgen.extract.read_trim', side_effect=self.read_trim), \
                mock.patch('tools.mapgen.extract.cover_all', side_effect=cover):
            code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), ['surveyor1', 'surveyor2', 'cartographer1', 'decorator1', 'decorator2', 'reviewer1'])
        self.assertIn('is not a trim, nothing copied:\n  trims: a list', self.message('surveyor', 2))
        self.assertIn('out/labels.json: label 1 has no id: {"type": "area"}', self.message('decorator', 2))

    def test_a_crash_ends_with_the_owner_and_its_traceback(self):
        with mock.patch('tools.mapgen.sandbox.role_check', side_effect=KeyError('spam')):
            code, text = self.go()
        self.assertEqual(code, 1)
        self.assertEqual(self.ran(), ['surveyor1', 'surveyor2', 'surveyor3', 'surveyor4'])
        self.assertIn("agent-out could not read your output, it crashed with KeyError: 'spam'", self.message('surveyor', 2))
        self.assertIn('the coordinator decides', text)
        self.assertIn('Traceback (most recent call last):', text)
        self.review(1)
        R.set_cap(self.b, 9, 'owner')
        code, text = self.go()                                             # the bug is mended
        self.assertEqual(code, 0, text)
        self.assertEqual(SN.crash(self.b), '')

    def test_a_crash_in_compose_goes_to_the_role_whose_file_it_is(self):
        self.review(1)

        def final(bundle):
            with mock.patch('tools.mapgen.compose.build', side_effect=KeyError('id')), \
                    mock.patch('tools.mapgen.compose.unreadable', return_value=['labels.json: ValueError: label 1 has no id']):
                return self.final_compose(bundle)
        with mock.patch('tools.mapgen.cli.final_compose', side_effect=[None]) as p:
            p.side_effect = lambda b: final(b) if p.call_count == 1 else self.compose(b)
            code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), ['surveyor1', 'cartographer1', 'decorator1', 'decorator2', 'reviewer1'])
        self.assertIn("compose failed: labels.json: ValueError: label 1 has no id; compose crashed: KeyError: 'id'",
                      self.message('decorator', 2))
        for name, text in (('drawing.svg', TS.PX_DRAWING), ('labels.json', '{"units": "px", "labels": [{}]}')):
            with open(os.path.join(self.b.zone, name), 'w') as fh:
                fh.write(text)
        self.assertEqual(compose.unreadable(self.b, self.root), ['labels.json: ValueError: label 1 has no id: {}'])

    # ---- the third review of #66

    def test_a_label_compose_cannot_draw_goes_back_to_the_decorator(self):
        """Whatever key compose needs: agent-out says which, and the decorator reads it."""
        full = {'id': 'east', 'type': 'place', 'anchor': {'map': [300, 300]}, 'label': {'text': 'East'}}

        def bad(**kw):
            lab = {k: v for k, v in {**full, **kw}.items() if v is not None}
            return json.dumps({'units': 'px', 'labels': [lab]})
        for lab, want in ((bad(type=None), 'label 1 (east) has no type'),
                          (bad(anchor={'map': [300]}), 'label 1 (east) cannot be drawn: ValueError'),
                          (bad(anchor={'map': ['300', '300']}), 'label 1 (east) cannot be drawn: TypeError'),
                          (bad(anchor={'world': {'x': 1}}), 'label 1 (east) has no y'),
                          (bad(label={'text': 'East', 'offset': 'x'}), 'label 1 (east) cannot be drawn: '),
                          (bad(label={'text': 'Ea\x01st'}), 'which no SVG can hold, in label.text: U+0001'),
                          (bad(arrow={'angle': 'x'}), 'label 1 (east) cannot be drawn: TypeError')):
            with self.subTest(want):
                self.assertTrue(any(want in p for p in compose.label_problems(json.loads(lab), self.b, self.root)),
                                compose.label_problems(json.loads(lab), self.b, self.root))
        self.assertEqual(compose.label_problems(json.loads(bad()), self.b, self.root), [])
        self.can('decorator', 1, **{'decor.svg': DECOR, 'labels.json': bad(type=None)})
        self.can('decorator', 2, **{'decor.svg': DECOR, 'labels.json': bad()})
        self.review(1)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), ['surveyor1', 'cartographer1', 'decorator1', 'decorator2', 'reviewer1'])
        self.assertIn('out/labels.json: label 1 (east) has no type', self.message('decorator', 2))

    def test_a_compose_error_that_names_no_file_reaches_every_role(self):
        self.fail_with = ["compose crashed: KeyError: 'spam'"]
        self.review(1)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), ['surveyor1', 'cartographer1', 'decorator1', 'cartographer2', 'decorator2',
                                      'reviewer1'])
        for role in ('cartographer', 'decorator'):
            self.assertIn("compose failed: compose crashed: KeyError: 'spam'; no file could be named as the cause",
                          self.message(role, 2))

    def test_a_low_sent_again_as_med_holds_the_loop(self):
        self.review(1, [LOW, {**MED, 'cell': 'Z-99'}])
        self.review(2, [{**LOW, 'severity': 'medium'}])
        self.review(3, changes=FIXED)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), BUILD + ['reviewer2', 'cartographer2', 'decorator2', 'reviewer3'])
        f, = F.load(self.b)['findings']
        self.assertEqual((f['id'], f['severity'], f['status']), ('F001', 'medium', 'fixed'))
        self.assertEqual([h.get('set') for h in f['history']], [None, {'severity': ['low', 'medium']}, None])

    def test_a_torn_file_in_zones_is_not_committed(self):
        dead = subprocess.Popen([sys.executable, '-c', ''])
        dead.wait()
        names = [f'drawing.svg.tmp{dead.pid}', f'labels.json.tmp{os.getppid()}']       # the second one's mg is alive
        for name in names:
            with open(os.path.join(self.b.zone, name), 'w') as fh:
                fh.write('half')
        A._clear_torn(self.b)
        self.assertEqual([n for n in names if os.path.exists(os.path.join(self.b.zone, n))], names[1:])

    def test_stopped_before_a_held_review_was_logged(self):
        """Its end is in run.json, its line not in the log: it is not merged twice, and no resend is used."""
        self.review(1, [LOW, {**MED, 'cell': 'Z-99'}])
        self.review(2, [MED])
        self.review(3, changes=[{'id': 'F002', 'status': 'fixed', 'why': 'x'}])
        real = sandbox._ran

        def die(bundle, role, *a, **kw):
            real(bundle, role, *a, **kw)
            if role == 'reviewer' and len(SN.runs(bundle, role)) == 1:
                raise KeyboardInterrupt
        with mock.patch('tools.mapgen.sandbox._ran', side_effect=die), self.assertRaises(KeyboardInterrupt):
            self.go()
        self.assertEqual(A.in_flight(self.b)[0], 'reviewer')
        self.assertEqual(R.held(R.active(R.record(self.b))).get('sends', 1), 1)
        with mock.patch('tools.mapgen.findings.merge_delta', side_effect=AssertionError), \
                mock.patch('tools.mapgen.advance.start_agent', side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                self.go()
        self.assertEqual(R.held(R.active(R.record(self.b))).get('sends', 1), 1)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual([(f['id'], f['severity']) for f in F.load(self.b)['findings']], [('F001', 'low'), ('F002', 'medium')])

    def test_stopped_once_the_findings_are_saved(self):
        """What the merge had to say still reaches the reviewer."""
        self.review(1, [{**MED, 'spam': 1}])
        self.review(2, changes=FIXED)
        real = F.save

        def die(*a):
            real(*a)
            raise KeyboardInterrupt
        with mock.patch('tools.mapgen.findings.save', side_effect=die), self.assertRaises(KeyboardInterrupt):
            self.go()
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(len(F.load(self.b)['findings']), 1)
        self.assertRegex(self.message('reviewer', 2), r'About your last review:\n- new finding 1: .*spam')

    def test_a_note_changed_after_the_loop(self):
        N.add_note(self.b, 'decorator', {'id': 'n', 'by': 'owner', 'kind': 'note', 'text': 'x', 'why': 'y'})
        self.review(1, remarks={'decorator:n': 'followed'})
        self.assertEqual(self.go()[0], 0)
        p = os.path.join(self.b.zone, 'decorator.feedback.json')
        with open(p) as fh:
            text = fh.read()
        with open(p, 'w') as fh:
            fh.write(text.replace('"x"', '"another"'))
        self.review(1, remarks={'decorator:n': 'followed'})
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertIn('Feedback changed: decorator:n.', self.message('reviewer', 1))

    def test_a_note_removed_after_the_loop(self):
        N.add_note(self.b, 'decorator', {'id': 'n', 'by': 'owner', 'kind': 'note', 'text': 'x', 'why': 'y'})
        self.review(1, remarks={'decorator:n': 'followed'})
        self.assertEqual(self.go()[0], 0)
        p = os.path.join(self.b.zone, 'decorator.feedback.json')
        with open(p) as fh:
            doc = json.load(fh)
        with open(p, 'w') as fh:
            json.dump({**doc, 'remarks': []}, fh)
        self.review(1)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertIn('Remarks removed since your last review: decorator:n.', self.message('reviewer', 1))

    def test_a_refused_review_is_not_told_that_the_inputs_changed(self):
        self.can('reviewer', 1, **{'review-delta.json': '[]'})
        self.review(2)
        self.assertEqual(self.go()[0], 0)
        self.assertIn('agent-out refused your last attempt', self.message('reviewer', 2))
        self.assertNotIn('The inputs changed before', self.message('reviewer', 2))

    def test_a_note_written_while_the_reviewer_works(self):
        """It is never passed over: another review, or after the last one, named at the end and first in the next loop."""
        self.review(1)
        self.review(2, remarks={'decorator:late': 'followed'})
        self.late = ['late']
        with mock.patch('tools.mapgen.sandbox.take_out', side_effect=self.note_first):
            code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), BUILD + ['reviewer2'])
        self.assertIn('Feedback changed: decorator:late.', self.message('reviewer', 2))
        self.assertEqual(SN.load(self.b)['end']['how'], 'r1: no open medium+')

    def test_a_note_after_the_last_review(self):
        self.review(1)
        self.late = ['late']
        with mock.patch('tools.mapgen.sandbox.take_out', side_effect=self.note_first), mock.patch.object(R, 'REVIEWS', 1):
            code, text = self.go()
        self.assertEqual(code, 0, text)
        with open(os.path.join(self.b.root, 'pr', 'body.md')) as fh:
            self.assertIn('not reviewed, written after that review began: the remarks decorator:late', fh.read())
        self.assertEqual(R.start(self.b, 'owner', 'again')['new_remarks'], ['decorator:late'])

    def note_first(self, bundle, repo='.', role='cartographer'):
        if role == 'reviewer' and self.late:
            N.add_note(bundle, 'decorator', {'id': self.late.pop(), 'by': 'owner', 'kind': 'note', 'text': 'x', 'why': 'y'})
        return self.take_out(bundle, repo, role=role)

    def test_a_resend_is_told_what_was_taken(self):
        self.review(1, [LOW, {**MED, 'cell': 'Z-99'}])
        self.review(2, [LOW, MED])                                         # the low again, and the one that was lost
        self.review(3, changes=[{'id': 'F002', 'status': 'fixed', 'why': 'x'}])
        code, text = self.go()
        self.assertEqual(code, 0, text)
        doc = F.load(self.b)
        self.assertEqual([(f['id'], f['severity']) for f in doc['findings']], [('F001', 'low'), ('F002', 'medium')])
        self.assertIn(f'send only that. Already in findings.json: F001 ({doc["findings"][0]["title"]}).',
                      self.message('reviewer', 2))

    def test_two_maps_commit_in_one_checkout(self):
        """Another git's index.lock is waited for; one that stays stops the run, and its first line says what to do."""
        lock = os.path.join(self.root, '.git', 'index.lock')
        with open(os.path.join(self.b.zone, 'trim.json'), 'w') as fh:
            fh.write(TRIM)
        open(lock, 'w').close()
        with mock.patch.object(A.time, 'sleep', side_effect=lambda s: os.remove(lock)):
            self.assertTrue(A.commit(self.b, 'x', self.root))
        open(lock, 'w').close()
        with open(os.path.join(self.b.zone, 'trim.json'), 'w') as fh:
            fh.write(TRIM + ' ')
        with mock.patch.object(A.time, 'sleep'), self.assertRaises(A.Stop) as e:
            A.commit(self.b, 'x', self.root)
        first, words = str(e.exception).split('\n', 1)
        self.assertRegex(first, 'index.lock is still there.*When no git is at work in this checkout, delete that file and run this again')
        self.assertIn('index.lock', words)
        os.remove(lock)

    def test_only_a_lock_of_git_is_called_one(self):
        """A commit hook may name a file such as uv.lock: no advice to delete it."""
        ours, git = os.path.join(self.root, 'uv.lock'), os.path.join(self.root, '.git', 'refs', 'x.lock')
        said = f"error: '{ours}' is out of date\nfatal: Unable to create '{git}': File exists."
        for p in (ours, git):
            self.assertIsNone(A._git_lock(self.root, said))
            open(p, 'w').close()
        self.assertEqual(A._git_lock(self.root, said), git)
        self.assertIsNone(A._git_lock(self.root, said.split('\n')[0]))
        tree = os.path.join(self.root, 'tree')                          # its index is in its own folder, the refs are not
        subprocess.run(['git', '-C', self.root, 'worktree', 'add', '-q', '--detach', tree], check=True, capture_output=True)
        index = os.path.join(self.root, '.git', 'worktrees', 'tree', 'index.lock')
        open(index, 'w').close()
        for p in (index, git):
            self.assertEqual(A._git_lock(tree, f"'{ours}' '{p}'"), p)
        bad = mock.Mock(returncode=1, stdout='', stderr=said.split('\n')[0])
        real = A._git
        with mock.patch.object(A.time, 'sleep'), self.assertRaises(A.Stop) as e, \
                mock.patch.object(A, '_git', side_effect=lambda r, *a, **k: bad if a[0] == 'commit' else real(r, *a, **k)):
            A._git_write(self.root, 'commit')
        self.assertNotIn('delete', str(e.exception))
        self.assertIn('is out of date', str(e.exception))

    def test_by_hand(self):
        """The fallback: `mapgen run` with the agent-tool launcher prints the message and waits to be told."""
        self.said = []
        U.launcher_of(self.b, 'agent-tool', repo=self.root)
        self.assertEqual(U.wait(self.b, self.step, poll=0.01), 0)
        self.assertIn('start (or resume) the remapster-surveyor agent', '\n'.join(self.said))
        self.assertEqual(self.step(), 1)
        self.assertIn('--done surveyor', self.said[-1])
        with open(os.path.join(sandbox.folder_of(self.b, 'surveyor'), 'out', 'trim.json'), 'w') as fh:
            fh.write(TRIM)
        self.assertEqual(self.step(done='surveyor'), 0)
        self.assertEqual(A.in_flight(self.b)[0], 'cartographer')
        U.note_agent(self.b, 'cartographer', 'agent-7')
        self.assertEqual(SN.load(self.b)['roles']['cartographer']['agent_id'], 'agent-7')

    def test_the_launcher_where_nobody_chose_one(self):
        """On Windows npm's claude.CMD starts no session: the roles are started by hand there."""
        for windows, found, want in ((False, '/usr/bin/claude', 'claude-p'), (False, None, 'agent-tool'),
                                     (True, 'C:\\Users\\x\\.local\\bin\\claude.EXE', 'claude-p'), (True, None, 'agent-tool'),
                                     (True, 'C:\\Users\\x\\AppData\\Roaming\\npm\\claude.CMD', 'agent-tool')):
            with self.subTest(windows=windows, found=found), mock.patch.object(U.shutil, 'which', return_value=found), \
                    mock.patch.object(U.osys, 'WINDOWS', windows), mock.patch.object(SN, 'ensure', return_value={}), \
                    mock.patch.object(SN, 'save'):
                self.assertEqual(U.launcher_of(self.b, repo=self.root).name, want)

    def test_decide_and_timings(self):
        self.review(1)
        self.go()
        with self.assertRaises(SystemExit):
            U.decide(self.b, 'x', '', 'coordinator')
        U.decide(self.b, 'left the pier out', 'no floor there', 'coordinator')
        with open(os.path.join(self.b.root, 'pr', 'body.md')) as fh:              # written again: the run had ended
            self.assertIn('left the pier out (no floor there)', fh.read())
        tsv, _ = U.write_timings(self.b)
        with open(tsv) as fh:
            lines = [x.rstrip('\n').split('\t') for x in fh]
        self.assertEqual(lines[0], list(U.COLUMNS))
        self.assertLessEqual({'surveyor', 'reviewer', 'mg compose', 'mg commit', 'mg agent-out (decorator)'},
                             {x[1] for x in lines})
        e = SN.last_run(self.b, 'reviewer')
        self.assertLessEqual(e['start'], e['launched_at'])                     # its cells come before its launch
        self.assertIn(e['launched_at'], [x[0] for x in lines if x[1] == 'reviewer'])

    def test_a_wait_for_the_heavy_lock_is_logged(self):
        lock = os.path.join(self.root, 'heavy.lock')
        with open(os.path.join(self.root, 'local.settings.json'), 'w') as fh:
            json.dump({'heavyLock': lock}, fh)
        heavy, held = U.heavy_lock(self.root, self.b), threading.Event()

        def hold():
            with U._flock(lock):
                held.set()
                time.sleep(U.LOCK_WAIT + 0.3)
        t = threading.Thread(target=hold)
        t.start()
        held.wait()
        with heavy('reviewer'):
            pass
        t.join()
        with heavy('reviewer'):                                                # no wait: nothing logged
            pass
        waits = [x for x in SN.load(self.b)['steps'] if x['step'] == 'lock wait']
        self.assertEqual([x['role'] for x in waits], ['reviewer'])
        self.assertGreaterEqual(waits[0]['s'], U.LOCK_WAIT)
        if not osys.WINDOWS:                                                   # which does not say whose a lock is
            self.assertIn('python', waits[0]['behind'])                        # a holder that wrote no name: its command
        with open(os.path.join(self.b.root, 'log.txt')) as fh:
            self.assertIn('lock-wait', fh.read())


    @unittest.skipUnless(os.path.exists('/proc/locks'), 'the system tells no lock holder')
    def test_the_heavy_lock_names_its_holder(self):
        lock = os.path.join(self.root, 'heavy.lock')
        with open(os.path.join(self.root, 'local.settings.json'), 'w') as fh:
            json.dump({'heavyLock': lock}, fh)
        self.assertIsNone(U.lock_holder(lock))                                 # no file yet
        with U.heavy_lock(self.root, self.b)('surveyor'):
            self.assertRegex(U.lock_holder(lock), rf'^mapgen {self.b.map} surveyor since \d\d:\d\d:\d\d$')
        self.assertIsNone(U.lock_holder(lock))
        with open(lock) as fh:
            self.assertEqual(fh.read(), '')


class LightSteps(Base):
    """compose, the reviewer's cells and the pictures of a zone's maps do not wait for the heavy lock (232 and 173, 2026-12-22:
    294 s of waiting for 3.6 s of work). They have a small limit of their own."""

    def settings(self, **more):
        p = os.path.join(self.root, 'local.settings.json')
        with open(p) as fh:
            own = json.load(fh)
        with open(p, 'w') as fh:
            json.dump({**own, 'heavyLock': os.path.join(self.root, 'heavy.lock'), **more}, fh)

    def test_which_steps_take_which_lock(self):
        took = []

        def lock(name):
            @contextlib.contextmanager
            def held(role=None):
                took.append((name, role))
                yield
            return held
        heavy = lock('heavy')
        heavy.light = lock('light')
        out = []
        with mock.patch('subprocess.run', return_value=mock.Mock(returncode=0, stdout='', stderr='')):
            U.run_setup(self.b, out, self.root, heavy)
            zonerun.cut(900, self.root, heavy)
        self.assertEqual(took, [('heavy', None)] * 2)                          # setup, a zone's cut
        took.clear()
        self.review(1)
        code, text = self.go(heavy=heavy)
        self.assertEqual((code, SN.load(self.b)['state']), (0, 'ended'), text)
        self.assertEqual(took[:3], [('heavy', 'surveyor'), ('light', None), ('light', 'reviewer')])    # agent-out, compose,
                                                                               # cells
        self.assertEqual(len(took), 3)
        took.clear()
        for several in (False, True):                                          # the picture
            with mock.patch('tools.mapgen.advance._several', return_value=several), \
                    mock.patch('tools.mapgen.advance.commit', return_value=None):
                A.wrap_up(self.b, {}, out, self.root, U.unless_stopped(self.b, heavy))
            self.assertEqual(took, [('light', None)] * several)

    def test_a_light_step_goes_while_a_heavy_one_works(self):
        self.settings(maxLightJobs=2)
        lock = U.unless_stopped(self.b, U.heavy_lock(self.root, self.b))
        self.assertEqual(U.light_paths(self.root), [os.path.join(self.root, 'heavy.lock.light'),
                                                    os.path.join(self.root, 'heavy.lock.light.2')])
        got = threading.Event()

        def third():
            with A.light(lock)():
                got.set()
        with lock('surveyor'), A.light(lock)(), A.light(lock)('reviewer'):     # none of them waits
            t = threading.Thread(target=third)
            t.start()
            self.assertFalse(got.wait(0.6))                                    # the limit
        t.join(10)
        self.assertTrue(got.is_set())
        got.clear()

        def cells():
            with A.light(lock)('reviewer'):
                got.set()
        with A.light(lock)('reviewer'):                                        # one map's cells at a time: 4.9 GB on 111
            t = threading.Thread(target=cells)
            t.start()
            self.assertFalse(got.wait(0.6))
            with A.light(lock)():                                              # the one that waits takes no other's place
                pass
        t.join(10)
        self.assertTrue(got.is_set())
        self.assertIs(A.light(contextlib.nullcontext), contextlib.nullcontext)       # a lock with no light one

    def test_a_stopped_run_takes_no_light_step(self):
        self.settings()
        lock = U.unless_stopped(self.b, U.heavy_lock(self.root, self.b))
        SN.ensure(self.b, self.root)
        U.stop(self.b)
        with self.assertRaises(A.Stop), A.light(lock)():
            self.fail('it went on')
        with contextlib.redirect_stdout(io.StringIO()) as out:
            cli.print_next(self.b)
        self.assertIn(f'the run was stopped on purpose; `mapgen run {self.b.map}` goes on', out.getvalue())
        os.remove(U._stopped(self.b))
        with contextlib.redirect_stdout(io.StringIO()) as out:
            cli.print_next(self.b)
        self.assertNotIn('stopped on purpose', out.getvalue())


LIGHT = """import sys
from tools.mapgen import cli, sandbox as S, session as SN
from tools.mapgen.bundle import Bundle
b = Bundle(sys.argv[1])
ok, line = cli.final_compose(b)
SN.ensure(b, '.')
S.build(b, '.', role=S.REVIEWER, by='runner', pin=False)
print(ok, S.cut_cells(b)[0])
"""


@unittest.skipUnless(shutil.which('rsvg-convert'), 'needs rsvg-convert')
class LightStepsAtOnce(unittest.TestCase):
    def test_compose_and_cells_of_several_maps_at_once(self):
        """Four maps of one zone, each in a process of its own as mg runs them: all at once they write what they write
        one after the other."""
        with TC.TempRepo() as repo:
            self.addCleanup(shutil.rmtree, repo.root, ignore_errors=True)
            repo.code()
            first = TS.make_map(repo, ornaments=False)
            keys = [f'900/{i}' for i in range(4)]
            for i, key in enumerate(keys):
                b = Bundle(key, repo.root)
                if i:
                    shutil.copytree(first.zone, b.zone, dirs_exist_ok=True)
                    shutil.copytree(first.cache, b.cache, dirs_exist_ok=True)
                    shutil.copytree(first.root, b.root, dirs_exist_ok=True)
                    b.write_json({**b.frame(), 'map': b.map, 'map_id': i}, 'frame.json')
            for i, key in enumerate(keys):                                     # after the copies: each its own drawing
                b = Bundle(key, repo.root)
                for name, text in (('drawing.svg', TS.PX_DRAWING.replace(TS.PX_FLOOR, TS.PX_FLOOR.replace('800', str(800 - 80 * i)))),
                                   ('decor.svg', DECOR), ('labels.json', LABELS), ('trim.json', '{"layers": []}\n')):
                    with open(os.path.join(b.zone, name), 'w') as fh:
                        fh.write(text)
                for role in R.AGENTS:
                    N.record_run(b, role, 'agent-out')
            clean = tempfile.mkdtemp(dir=repo.root)
            for part in ('zones', 'build'):
                shutil.copytree(os.path.join(repo.root, part), os.path.join(clean, part))

            def run(key):
                return subprocess.Popen([sys.executable, '-c', LIGHT, key], cwd=repo.root, text=True,
                                        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)

            def made(key):
                b, got = Bundle(key, repo.root), {}
                for top in (os.path.join(b.zone, 'map.svg'), os.path.join(b.root, 'review-in', 'views'),
                            os.path.join(b.cache, 'cells')):
                    for p in [top] if os.path.isfile(top) else glob.glob(os.path.join(top, '**', '*.webp'), recursive=True):
                        with open(p, 'rb') as fh:
                            got[os.path.relpath(p, repo.root)] = hashlib.sha256(fh.read()).hexdigest()
                return got
            out = {}
            for how in ('in turn', 'at once'):
                jobs = []
                for key in keys:
                    jobs.append(run(key))
                    if how == 'in turn':
                        jobs[-1].wait()
                for key, r in zip(keys, jobs):
                    said = r.communicate(timeout=120)[0]
                    self.assertEqual(r.returncode, 0, said)
                    self.assertIn('True ', said)
                    self.assertIn('larger pictures', said)
                out[how] = [made(key) for key in keys]
                self.assertEqual(glob.glob(os.path.join(repo.root, '[zb]*', '**', '*.tmp*'), recursive=True), [])
                sandbox._unlock(repo.root)
                for part in ('zones', 'build'):
                    shutil.rmtree(os.path.join(repo.root, part))
                    shutil.copytree(os.path.join(clean, part), os.path.join(repo.root, part))
            self.assertEqual(out['at once'], out['in turn'])
            self.assertEqual(len({next(iter(x.values())) for x in out['at once']}), 4)     # each map its own
            self.assertTrue(all(any('blocks' in p for p in x) for x in out['at once']))



class Setup(Base):
    def test_setup_comes_first_once(self):
        mock.patch.stopall()
        with mock.patch('subprocess.run', return_value=mock.Mock(returncode=1, stdout='', stderr='no DATs\n')), \
                mock.patch('tools.mapgen.debrief.debrief') as told:                # git is mocked too
            self.assertTrue(U.data_due(self.b))
            code, lines = U.run(self.b, self.root, launcher=U.Fake(), pin=False)
        self.assertEqual((code, any('no DATs' in x for x in lines), told.call_count), (1, True, 1))
        self.assertTrue(U.data_due(self.b))                                # they failed: still due
        SN.step(self.b, 'setup', time.time(), ok=True)
        self.assertFalse(U.data_due(self.b))


CLAUDE = r'''#!{python}
import json, os, sys, time
a = sys.argv[1:]
opt = lambda n: a[a.index(n) + 1] if n in a else None
sid = opt('--session-id') or opt('--resume')
home = os.path.join(os.environ['CLAUDE_CONFIG_DIR'], 'projects', 'x')
t = os.path.join(home, sid + '.jsonl')
if '--resume' in a and not os.path.exists(t):
    sys.exit('No conversation found')
os.makedirs(home, exist_ok=True)
with open(t, 'a') as fh:
    fh.write(json.dumps(dict(args=a, cwd=os.getcwd(), stdin=sys.stdin.read(), utf8=os.environ.get('PYTHONUTF8'))) + '\n')
limit = os.path.join(home, 'limit')                 # a usage limit, refused as claude 2.1.354 does (limits.py) until it lifts
limit = json.load(open(limit)) if os.path.exists(limit) else dict(lifts=0)
if time.time() < limit['lifts']:
    with open(os.path.join(home, 'met'), 'a') as fh:
        fh.write(sid + '\n')
    quota = dict(status='rejected', rateLimitType='five_hour', **(dict(resetsAt=limit['lifts']) if limit['told'] else dict()))
    with open(t, 'a') as fh:
        fh.write(json.dumps(dict(type='assistant', isApiErrorMessage=True, apiError='usage_limit_reached', quotaLimits=quota,
                                 timestamp=time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime()))) + '\n')
    print(json.dumps(dict(result="You've hit your 5-hour limit", is_error=True, api_error='usage_limit_reached',
                          api_error_status=429, session_id=sid, total_cost_usd=0, duration_api_ms=0)))
    sys.exit(1)
if os.path.exists(os.path.join(home, 'slow')):
    time.sleep(60)
print(json.dumps(dict(result='done', is_error=os.path.exists(os.path.join(home, 'fail')), session_id=sid, num_turns=3,
                      duration_ms=5000, duration_api_ms=4000, total_cost_usd=0.25, usage=dict(input_tokens=7),
                      permission_denials=[])))
'''


class Claude(Base):
    """The claude -p launcher against a stand-in for claude that keeps transcripts."""
    def setUp(self):
        super().setUp()
        self.home = tempfile.TemporaryDirectory()
        self.addCleanup(self.home.cleanup)
        exe = os.path.join(self.home.name, 'bin', 'claude')
        os.makedirs(os.path.dirname(exe))
        standin.program(exe, CLAUDE.replace('{python}', sys.executable))
        p = mock.patch.dict(os.environ, {'PATH': os.path.dirname(exe) + os.pathsep + os.environ['PATH'],
                                         'CLAUDE_CONFIG_DIR': self.home.name})
        p.start()
        self.addCleanup(p.stop)
        self.said, self.how = [], U.ClaudeP()
        path = os.path.join(self.root, 'local.settings.json')
        with open(path) as fh:
            st = json.load(fh)
        with open(path, 'w') as fh:
            json.dump({**st, 'agentRetries': 0}, fh)                           # test_places has the retries
        self.timers, start = [], P.start                                       # of the tests that set progressEvery

        def started(*a, **kw):
            self.timers.append(start(*a, **kw))
            return self.timers[-1]
        p = mock.patch.object(P, 'start', side_effect=started)
        p.start()
        self.addCleanup(p.stop)

    def tearDown(self):
        """The progress timers end first: one that still commits would write into the folder while it is removed."""
        for t in filter(None, self.timers):
            t0 = time.time()
            while osys.started(t.pid) is not None:
                if time.time() - t0 > 20:
                    standin.kill(t.pid)
                time.sleep(0.02)
        super().tearDown()

    def flag(self, name):
        d = os.path.join(self.home.name, 'projects', 'x')
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, name), 'w').close()
        return os.path.join(d, name)

    def finished(self, role='surveyor'):
        for _ in range(3000 if osys.WINDOWS else 500):
            if SN.is_done(self.b, role):
                return
            time.sleep(0.02)
        self.fail('no done file')

    def calls(self):
        with open(U.transcript(SN.load(self.b)['roles']['surveyor']['session'])) as fh:
            return [x for x in map(json.loads, fh) if 'args' in x]

    @mock.patch.dict(os.environ, {'PYTHONUTF8': '0'})
    def test_one_session_for_the_run(self):
        """A uuid mg made, the sandbox as cwd, no stdin, the agent definition's effort, and the same flags on a resume."""
        self.assertEqual(self.step(launcher=self.how), 0, self.said)
        sid = SN.load(self.b)['roles']['surveyor']['session']
        self.assertIn(f'new session {sid}', self.said[-1])
        self.finished()
        self.assertEqual(self.step(launcher=self.how), 0, self.said)       # no trim.json: refused, so it is resumed
        self.finished()
        one, two = self.calls()
        self.assertEqual(one['args'][:3], ['-p', '--session-id', sid])
        self.assertEqual(two['args'][:3], ['-p', '--resume', sid])
        self.assertEqual(one['args'][3:-1], two['args'][3:-1])
        flags = dict(zip(one['args'][3:-1:2], one['args'][4:-1:2]))
        self.assertEqual((flags['--agent'], flags['--effort'], flags['--output-format']),
                         ('remapster-surveyor', 'medium', 'json'))
        with open(flags['--agents']) as fh:
            agent = json.load(fh)['remapster-surveyor']
        self.assertEqual((agent['model'], agent['tools']), ('opus', ['Bash', 'Read', 'Write', 'Edit']))
        self.assertTrue(agent['prompt'])
        with open(flags['--settings']) as fh:
            self.assertEqual(json.load(fh)['permissions'], {'defaultMode': 'dontAsk', 'allow': list(U.TOOLS)})
        self.assertEqual({x['cwd'] for x in (one, two)}, {os.path.realpath(sandbox.folder_of(self.b, 'surveyor'))})
        self.assertEqual((one['stdin'], one['args'][-1] + '\n'), ('', self.message('surveyor', 1)))
        self.assertEqual(one['utf8'], '1')                                 # whatever mg itself was started with
        e = SN.runs(self.b, 'surveyor')[0]
        self.assertEqual((e['num_turns'], e['duration_api_ms'], e['cost_usd'], e['usage']), (3, 4000, 0.25,
                                                                                             {'input_tokens': 7}))

    def test_a_working_session_is_left_alone(self):
        slow = self.flag('slow')
        self.step(launcher=self.how)
        pid, sid = SN.last_run(self.b, 'surveyor')['pid'], SN.load(self.b)['roles']['surveyor']['session']
        for _ in range(500):
            if U.transcript(sid):
                break
            time.sleep(0.02)
        self.assertEqual(self.step(launcher=self.how), 0)
        self.assertIn('the surveyor is working', self.said[-1])
        self.assertEqual(SN.last_run(self.b, 'surveyor')['pid'], pid)      # no second session
        os.remove(slow)
        standin.kill(pid)                                                  # the machine went down
        time.sleep(0.1)
        self.assertEqual(self.step(launcher=self.how), 1)
        self.assertIn('it ended without a result', '\n'.join(self.said))
        self.assertEqual(self.step(launcher=self.how), 0)                  # the same session, the same message
        self.finished()
        self.assertEqual(self.calls()[-1]['args'][1], '--resume')
        self.assertEqual(len(SN.runs(self.b, 'surveyor')), 1)

    def test_a_killed_try_keeps_its_cost_its_time_and_its_files(self):
        """claude says nothing of a killed session: its transcript has the tokens. The next try writes over nothing of it."""
        slow, got = self.flag('slow'), []
        t = threading.Thread(target=lambda: got.append(U.wait(self.b, lambda: self.step(launcher=self.how), poll=0.05,
                                                              say=lambda x, **k: self.said.append(x))), daemon=True)
        t.start()
        for _ in range(500):
            log = U.transcript((SN.load(self.b).get('roles', {}).get('surveyor') or {}).get('session'))
            if log and SN.last_run(self.b, 'surveyor').get('launched'):
                break
            time.sleep(0.02)
        with open(log, 'a') as fh:
            now = datetime.datetime.now(datetime.timezone.utc)                 # to the ms: a line before the launch is not counted
            fh.write(json.dumps({'type': 'assistant', 'timestamp': now.strftime('%Y-%m-%dT%H:%M:%S.') + f'{now.microsecond // 1000:03}Z',
                                 'message': {'id': 'm1', 'model': 'claude-opus-5-6', 'usage': {
                                     'input_tokens': 10, 'output_tokens': 50_000}}}) + '\n')
        old = time.time() - 60                    # it thinks: no line in its transcript for a while
        os.utime(log, (old, old))
        base = os.path.join(self.b.root, SN.SESSIONS, 'surveyor-r0')
        with open(base + '.err', 'w') as fh:
            fh.write('its last words')
        time.sleep(1)
        standin.kill(SN.last_run(self.b, 'surveyor')['pid'])
        t.join(20)
        self.assertEqual(got, [1])
        f = SN.last_run(self.b, 'surveyor')['failed_launches'][0]
        self.assertEqual((f['cost_usd'], f['cost_estimated'], f['usage']['output_tokens']), (1.00004, True, 50_000))
        self.assertGreaterEqual(f['wall_s'], 1)                            # to its death, not to its last line
        with open(os.path.join(self.b.root, 'log.txt')) as fh:
            logged = float(re.search(r'agent-crash ([\d.]+)s', fh.read())[1])
        self.assertAlmostEqual(logged, f['wall_s'], delta=0.11)            # one length in both
        self.assertIn('$1.00 of the cost is an estimate', U.timings_md(self.b))
        self.assertRegex(U.timings_md(self.b), r'\| surveyor \(cut off\) \| 1 \| .* 1\.00 \|')
        os.remove(slow)
        self.assertEqual(self.step(launcher=self.how), 0)
        self.finished()
        self.assertEqual(f['files'], 'sessions/surveyor-r0.try1')
        with open(base + '.try1.err') as one, open(base + '.err') as two:
            self.assertEqual((one.read(), two.read()), ('its last words', ''))
        self.assertTrue(os.path.exists(base + '.try1.json') and os.path.exists(base + '.try1.msg'))

    def test_the_text_says_what_loop_1_was(self):
        self.step(launcher=self.how)
        self.finished()
        row = {'n': 1, 'review': {'counts': {}}}
        for loops, said in (((1, 2), None), ((2, 3), 'This run begins with loop 2. Loop 1 was the earlier run.'),
                            ((4,), 'This run begins with loop 4. Loops 1 to 3 were the earlier runs.')):
            SN.put(self.b, rounds=[{**row, 'loop': n} for n in loops])
            text = U.timings_md(self.b)
            self.assertIn(said, text) if said else self.assertNotIn('This run begins', text)

    def test_an_error_is_no_result(self):
        fail = self.flag('fail')
        self.step(launcher=self.how)
        self.finished()
        self.assertEqual(self.step(launcher=self.how), 1)
        self.assertIn("the surveyor's session failed", '\n'.join(self.said))
        os.remove(fail)
        self.assertEqual(self.step(launcher=self.how), 0)
        self.finished()

    def test_a_lost_session_starts_anew(self):
        self.step(launcher=self.how)
        self.finished()
        sid = SN.load(self.b)['roles']['surveyor']['session']
        os.remove(U.transcript(sid))
        self.step(launcher=self.how)
        self.finished()
        self.assertNotEqual(SN.load(self.b)['roles']['surveyor']['session'], sid)
        self.assertIn('New session, same folder', self.message('surveyor', 2))
        self.assertIn(sid, SN.load(self.b)['warnings'][-1]['what'])

    def test_a_session_lost_before_a_relaunch(self):
        """Within one round too, a new session is told that it is new."""
        fail = self.flag('fail')
        self.step(launcher=self.how)
        self.finished()
        self.assertEqual(self.step(launcher=self.how), 1)
        os.remove(fail)
        sid = SN.load(self.b)['roles']['surveyor']['session']
        os.remove(U.transcript(sid))
        self.assertEqual(self.step(launcher=self.how), 0, self.said)
        self.finished()
        self.assertEqual(len(SN.runs(self.b, 'surveyor')), 1)
        self.assertIn('New session, same folder', self.message('surveyor', 1))
        self.assertNotIn('Same session', self.message('surveyor', 1))
        with open(os.path.join(sandbox.folder_of(self.b, 'surveyor'), 'START.md')) as fh:
            self.assertIn('New session, same folder', fh.read())

    def test_stopped_once_the_session_was_started(self):
        """mg was killed before it wrote the launch down: the session is taken up, not started twice."""
        slow = self.flag('slow')
        real = SN.update_run

        def die(bundle, role, **kw):
            if kw.get('launched'):
                raise KeyboardInterrupt
            return real(bundle, role, **kw)
        with mock.patch('tools.mapgen.session.update_run', side_effect=die), self.assertRaises(KeyboardInterrupt):
            self.step(launcher=self.how)
        pid = os.path.join(self.b.root, SN.SESSIONS, 'surveyor-r0.pid')
        for _ in range(500):
            if os.path.exists(pid) and U.transcript(SN.load(self.b)['roles']['surveyor']['session']):
                break
            time.sleep(0.02)
        self.assertFalse(SN.last_run(self.b, 'surveyor').get('launched'))
        self.assertEqual(self.step(launcher=self.how), 0)
        self.assertIn('the surveyor is working', self.said[-1])
        e = SN.last_run(self.b, 'surveyor')
        self.assertEqual((e['launched'], e['pid_start']), ('claude-p', U._process(e['pid'])))
        self.assertEqual(len(self.calls()), 1)
        os.remove(slow)
        standin.kill(e['pid'])

    def test_the_reviewer_and_cartographer_compact_late(self):
        """The reviewer's and the cartographer's auto-compact window is 800K tokens, new or resumed; the other roles keep
        claude's default."""
        self.step(launcher=self.how)
        self.finished()
        for new in (True, False):
            for role in ('reviewer', 'cartographer'):
                cmd = self.how.command(self.b, role, 'Map key: 900', 's', new, self.root)
                self.assertEqual(cmd[cmd.index('--autocompact') + 1], '800000')
            for role in ('surveyor', 'decorator'):
                self.assertNotIn('--autocompact', self.how.command(self.b, role, 'Map key: 900', 's', new, self.root))

    def test_a_long_message_points_to_start_md(self):
        self.step(launcher=self.how)
        self.finished()
        cmd = self.how.command(self.b, 'surveyor', 'Map key: 900\n' + 'x' * U.MAX_ARG, 's', False, self.root)
        self.assertIn('read all of START.md', cmd[-1])
        self.assertLess(len(shlex.join(cmd)), 4000)


if __name__ == '__main__':
    unittest.main()
