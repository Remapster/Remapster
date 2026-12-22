"""SPEC 27: the reviewer's loop (review.py), its sandbox (agent-in and agent-out --role reviewer), `mapgen next` and
`mapgen review`, and its pictures (ximap's `roles` in the sandbox, skill/cells.py). Made-up maps only."""
import contextlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock
from unittest import mock

from shapely.geometry import box

from tools.mapgen import cli, findings as F, looked, notes as N, review as R, sandbox, session
from tools.mapgen.bundle import Bundle, feature
from tools.mapgen.tests import test_compose as TC
from tools.mapgen.tests import test_sandbox as TS

HAVE_RSVG = shutil.which('rsvg-convert') is not None


def finding(agent='cartographer', severity='medium', cell='H-9/b3', category='missing', text='The wall is left out.'):
    return {'role': agent, 'cell': cell, 'severity': severity, 'category': category, 'description': text}


def delta(new=(), changes=(), **kw):
    """The reviewer's round (out/review-delta.json)."""
    return {'format': F.DELTA_FORMAT, 'changes': list(changes), **kw, 'new': [
        {**{k: v for k, v in f.items() if k != 'description'}, 'text': f['description']} for f in new]}


def listed(bundle, *found):
    """A round after which just these findings are open: the open ones that are not among them, by role, cell and
    category, are fixed, and the others stay."""
    key = lambda f: (f['role'], f['cell'].split('/')[0], f['category'])
    was = {key(f): f['id'] for f in F.load(bundle)['findings'] if f['status'] == 'open'}
    now = {key(f) for f in found}
    return delta([f for f in found if key(f) not in was], summary='listed', changes=[
        {'id': i, 'status': 'open', 'why': 'still there'} if k in now else {'id': i, 'status': 'fixed', 'why': 'drawn'}
        for k, i in was.items()])


class Cells(unittest.TestCase):
    def test_boxes(self):
        self.assertEqual(R.cell_box('A-1'), [64, 64, 192, 192])
        self.assertEqual(R.cell_box('H-9'), [960, 1088, 1088, 1216])
        self.assertEqual(R.cell_box('H-9/b3'), [992, 1152, 1024, 1184])
        for bad in ('H9', 'P-1', 'H-16', 'H-9/e1', 'h-9', '', None):
            with self.assertRaises(ValueError):
                R.cell_box(bad)


class Loop(unittest.TestCase):
    """The loop on a map's folder alone: review.py and notes.py, no sandbox."""
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.b = Bundle('900', repo=self.tmp.name)
        os.makedirs(self.b.zone)
        N.add_note(self.b, 'cartographer', {'id': 'square', 'by': 'owner', 'kind': 'draw', 'text': 'Draw the square.',
                                            'why': 'first run'})

    def tearDown(self):
        self.tmp.cleanup()

    def fixes(self, *steps):
        for s in steps:
            self.assertTrue(R.step_done(self.b, s), s)

    def test_a_review_with_a_medium_finding_sends_all_back(self):
        loop = R.start(self.b, 'runner', 'after the decorator')
        self.assertEqual(loop['new_remarks'], ['cartographer:square'])
        rnd = R.take(self.b, delta([finding('decorator', 'medium', 'C-4'), finding('decorator', 'low', 'D-5')]),
                     {'map.svg': 'abc'})
        self.assertTrue(rnd['sent_back'])
        self.assertEqual(rnd['redo'], ['decorator', 'compose'])
        self.assertEqual([f['id'] for f in session.open_findings(self.b, 'decorator')], ['F001', 'F002'])   # the low too
        self.assertEqual(N.notes(self.b, 'decorator'), [])                 # findings are no notes
        self.assertEqual(F.load(self.b)['rounds'][0]['reviewed'], {'map.svg': 'abc'})
        self.assertEqual(N.problems(self.b), [])
        self.assertEqual(R.next_step(self.b)['step'], 'decorator')
        self.assertNotIn('F001', ' '.join(R.next_step(self.b)['commands']))     # the message quotes them, nobody else

    def test_a_review_with_only_low_findings_ends_the_loop(self):
        R.start(self.b, 'runner', 'after the decorator')
        rnd = R.take(self.b, delta([finding('cartographer', 'low'), finding('data', 'high'), finding('compose')]), {})
        self.assertFalse(rnd['sent_back'])                                 # data and compose are the editor's
        doc = R.record(self.b)
        self.assertEqual((doc['state'], doc['loops'][0]['end']['how']), ('completed', 'r0: no open medium+'))
        self.assertEqual(len(F.load(self.b)['findings']), 3)               # kept for the PR
        self.assertIsNone(R.active(doc))

    def test_a_held_review_is_sent_again(self):
        """p4-notes 1 and 5: a delta that may have lost a medium+ finding is no clean review: the reviewer sends it again,
        as the same review; after the extra rounds the coordinator decides."""
        R.start(self.b, 'runner', 'x')
        told = {}
        rnd = R.take(self.b, {'summary': 'all good'}, {}, told=told)
        self.assertTrue(rnd['held'])
        self.assertIn('new: missing', told['report'][0])
        nxt = R.next_step(self.b)
        self.assertEqual((nxt['step'], nxt['cause']), ('review', 'resend'))
        self.assertIn('r0 (at most 8 reviews)', nxt['why'])
        self.assertEqual((R.round_doc(self.b)['review'], R.round_doc(self.b)['again']), (0, True))
        for _ in range(R.RERUNS):
            self.assertEqual(R.next_step(self.b)['step'], 'review')
            R.take(self.b, {'new': 5}, {})
        self.assertEqual(R.next_step(self.b)['step'], 'coordinator')
        R.set_cap(self.b, 4, 'Akaden')
        self.assertEqual(R.next_step(self.b)['step'], 'review')
        R.take(self.b, delta([finding()]), {})
        loop = R.record(self.b)['loops'][0]
        self.assertEqual((len(loop['rounds']), loop['rounds'][0]['sends'], loop['rounds'][0]['sent_back']), (1, 5, True))
        self.assertEqual([x['round'] for x in F.load(self.b)['rounds']], [0])
        self.assertEqual(R.next_step(self.b)['step'], 'cartographer')

    def test_a_delta_with_nothing_known_writes_nothing(self):
        R.start(self.b, 'runner', 'x')
        before = R.record(self.b)
        with self.assertRaises(SystemExit):
            R.take(self.b, {'findings': [finding()]}, {'map.svg': 'a'})
        self.assertEqual(R.record(self.b), before)
        self.assertFalse(os.path.exists(F.path(self.b)))

    def test_a_stop_between_the_two_files(self):
        """findings.json was written, the loop's record was not: the same review again is not merged twice."""
        R.start(self.b, 'runner', 'x')
        with mock.patch.object(R, '_write', side_effect=KeyboardInterrupt), self.assertRaises(KeyboardInterrupt):
            R.take(self.b, delta([finding()]), {'map.svg': 'a'})
        rnd = R.take(self.b, delta([finding()]), {'map.svg': 'a'})
        self.assertTrue(rnd['sent_back'])
        self.assertEqual(len(F.load(self.b)['findings']), 1)

    def test_the_earliest_role_and_every_later_one_redo(self):
        R.start(self.b, 'runner', 'x')
        rnd = R.take(self.b, listed(self.b, finding('decorator'), finding('surveyor', 'low', 'A-1')), {})
        self.assertEqual(rnd['redo'], ['surveyor', 'cartographer', 'decorator', 'compose'])
        self.assertEqual(R.next_step(self.b)['step'], 'surveyor')

    def test_a_step_undoes_the_later_ones(self):
        R.start(self.b, 'runner', 'x')
        R.take(self.b, listed(self.b, finding('cartographer')), {})
        self.fixes('cartographer', 'decorator')
        self.assertEqual(R.next_step(self.b)['step'], 'compose')
        self.fixes('decorator')                                            # the decorator ran again: compose again
        self.assertEqual(R.next_step(self.b)['step'], 'compose')
        self.assertFalse(R.step_done(self.b, 'surveyor'))                  # not part of these fixes
        self.fixes('compose')                                              # no check step: check is a report
        nxt = R.next_step(self.b)
        self.assertEqual((nxt['step'], nxt['why']), ('review', 'review loop 1, r1 (at most 8 reviews)'))

    def test_an_older_round_with_a_check_step(self):
        """A round recorded before check left the loop still ends when its other fixes are made."""
        R.start(self.b, 'runner', 'x')
        R.take(self.b, listed(self.b, finding('decorator')), {})
        doc = R.record(self.b)
        doc['loops'][0]['rounds'][0]['redo'] = ['decorator', 'compose', 'check']
        N._write_status(self.b, 'reviewer', doc)
        self.fixes('decorator', 'compose')
        self.assertEqual(R.next_step(self.b)['step'], 'review')

    def test_an_older_round_with_check_done_too(self):
        """A round saved before 2026-12-19 with `check` in both redo and done: next_step goes on, no StopIteration."""
        R.start(self.b, 'runner', 'x')
        R.take(self.b, listed(self.b, finding('decorator')), {})
        doc = R.record(self.b)
        doc['loops'][0]['rounds'][0].update(redo=['decorator', 'compose', 'check'],
                                            done=['decorator', 'compose', 'check'])
        N._write_status(self.b, 'reviewer', doc)
        self.assertEqual(R.next_step(self.b)['step'], 'review')
        doc['loops'][0]['rounds'][0]['done'] = ['decorator', 'check']
        N._write_status(self.b, 'reviewer', doc)
        self.assertEqual(R.next_step(self.b)['step'], 'compose')
        self.fixes('compose')
        self.assertEqual(R.next_step(self.b)['step'], 'review')

    def test_eight_reviews_then_completed_not_rejected(self):
        R.start(self.b, 'runner', 'x')
        for k in range(R.REVIEWS):
            self.assertEqual(R.next_step(self.b)['step'], 'review')
            rnd = R.take(self.b, listed(self.b, finding('cartographer', 'high')), {})
            self.assertEqual(rnd['round'], k)
            self.fixes('cartographer', 'decorator')
            self.assertIsNotNone(R.active(R.record(self.b)))
            self.fixes('compose')
        doc = R.record(self.b)
        self.assertEqual(doc['state'], 'completed')
        self.assertEqual(doc['loops'][0]['end']['how'], '8 reviews; the fixes after r7 are not reviewed')
        self.assertEqual([f['id'] for f in F.load(self.b)['findings']], ['F001'])       # the same finding, eight times
        with self.assertRaises(SystemExit):
            R.take(self.b, listed(self.b), {})                                         # no open loop: no 9th review
        self.assertIn('completed', R.summary(self.b))

    def test_restart_at_review(self):
        """The editors add feedback to a finished map; a new loop checks them first and has its own count."""
        R.start(self.b, 'runner', 'after the decorator')
        R.take(self.b, listed(self.b, finding('cartographer', 'high')), {})
        with self.assertRaises(SystemExit):
            R.start(self.b, 'Akaden', 'open')                             # a loop is open
        self.fixes('cartographer', 'decorator', 'compose')
        R.take(self.b, listed(self.b), {})
        N.add_note(self.b, 'decorator', {'id': 'westgate', 'by': 'Akaden', 'kind': 'note', 'why': 'review before the PR',
                                         'text': 'The Westgate label crosses the terrace line.'})
        N.add_note(self.b, 'reviewer', {'id': 'stairs', 'by': 'Akaden', 'kind': 'note', 'why': 'review before the PR',
                                        'text': 'Look at the north stairs.'})
        loop = R.start(self.b, 'Akaden', 'people added notes')
        self.assertEqual(loop['loop'], 2)
        self.assertEqual(loop['new_remarks'], ['decorator:westgate', 'reviewer:stairs'])
        self.assertEqual(loop['rounds'], [])
        self.assertEqual(R.round_doc(self.b)['review'], 0)
        doc = R.record(self.b)
        self.assertEqual(len(doc['loops'][0]['rounds']), 2)                # the first loop stays on record
        self.assertEqual(N.problems(self.b), [])

    def test_record_problems(self):
        R.start(self.b, 'runner', 'x')
        doc = R.record(self.b)
        doc['loops'][0]['rounds'] = [{}] * 9
        N._write_status(self.b, 'reviewer', doc)
        self.assertTrue(any('9 reviews' in p for p in N.problems(self.b)))


class BeforeTheLoop(unittest.TestCase):
    """`mapgen next` before any review: the roles, compose, then the first review; check is a report, not a step."""
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.b = Bundle('900', repo=self.tmp.name)
        os.makedirs(self.b.zone)
        for name in ('frame.json', 'walkable.geojson', 'edges.geojson', 'features.geojson', 'trim.json',
                     'drawing.svg', 'decor.svg', 'labels.json'):
            with open(os.path.join(self.b.zone, name), 'w') as fh:
                fh.write('{}\n')

    def tearDown(self):
        self.tmp.cleanup()

    def test_a_note_the_review_found_followed_sends_no_role_back(self):
        for role in R.AGENTS:
            N.record_run(self.b, role, 'agent-out')
        with open(os.path.join(self.b.zone, 'map.svg'), 'w') as fh:
            fh.write('<svg/>')
        os.makedirs(os.path.join(self.b.root, 'check'))
        with open(os.path.join(self.b.root, 'check', 'report.md'), 'w') as fh:
            fh.write('x')
        R.start(self.b, 'runner', 'x')
        R.take(self.b, listed(self.b), {})
        N.add_note(self.b, 'decorator', {'id': 'westgate', 'by': 'Akaden', 'kind': 'note', 'why': 'before the PR',
                                         'text': 'The Westgate label sits clear of the terrace line.'})
        nxt = R.next_step(self.b)                         # notes for a role after a loop: that role first, in a new loop
        self.assertEqual((nxt['step'], nxt.get('opens')), ('decorator', True))
        self.assertEqual(nxt['commands'][0], 'mapgen run 900/0')
        loop = R.start(self.b, 'Akaden', 'people added notes')
        self.assertEqual((loop['redo'], R.next_step(self.b)['step']), (['decorator', 'compose'], 'decorator'))
        N.record_run(self.b, 'decorator', 'agent-out')
        R.step_done(self.b, 'decorator')
        self.assertEqual(R.next_step(self.b)['step'], 'compose')
        R.step_done(self.b, 'compose')
        self.assertEqual(R.next_step(self.b)['step'], 'review')
        self.assertIn('review loop 2, r0 (at most 8 reviews)', R.next_step(self.b)['why'])
        R.take(self.b, listed(self.b, finding('decorator', 'low')), {})                  # the map follows it: only a low finding
        self.assertEqual((R.next_step(self.b)['step'], R.next_step(self.b)['left']), ('done', []))
        doc = F.load(self.b)
        doc['findings'][-1]['severity'] = 'medium'                            # as after the last fixes of a third review
        F.save(self.b, doc)
        self.assertEqual(R.next_step(self.b)['left'][0], 'still open, the last fixes were not reviewed (1):')
        self.assertIn(f'{doc["findings"][-1]["id"]} medium', R.next_step(self.b)['left'][1])

    def test_notes_for_the_earliest_role_named_and_for_the_reviewer(self):
        """Fixes after the Jeuno runs, 12: the earliest role named starts, every later role reruns, then the review; notes
        for the reviewer alone start with the review."""
        for role in R.AGENTS:
            N.record_run(self.b, role, 'agent-out')
        with open(os.path.join(self.b.zone, 'map.svg'), 'w') as fh:
            fh.write('<svg/>')
        R.start(self.b, 'runner', 'x')
        R.take(self.b, listed(self.b), {})
        note = lambda role, i: N.add_note(self.b, role, {'id': i, 'by': 'Akaden', 'kind': 'note', 'why': 'x', 'text': i})
        note('reviewer', 'stairs')                                         # `mapgen review` opens that loop
        self.assertEqual(R.next_step(self.b)['step'], 'done')
        self.assertNotIn('redo', R.start(self.b, 'runner', 'notes'))
        self.assertEqual(R.next_step(self.b)['step'], 'review')
        R.take(self.b, listed(self.b), {})
        note('decorator', 'label')
        note('cartographer', 'gate')
        nxt = R.next_step(self.b)
        self.assertEqual(nxt['step'], 'cartographer')
        self.assertIn('feedback for the cartographer and the decorator', nxt['why'])
        loop = R.start(self.b, 'runner', 'notes')
        self.assertEqual(loop['redo'], ['cartographer', 'decorator', 'compose'])
        self.assertEqual(loop['new_remarks'], ['cartographer:gate', 'decorator:label'])
        self.assertTrue(R.summary(self.b).endswith(
            'open: the feedback is for cartographer, decorator, compose first, then the review'))
        R.step_done(self.b, 'decorator')                                   # not in its turn: nothing
        self.assertEqual(R.next_step(self.b)['step'], 'cartographer')

    def test_order(self):
        self.assertEqual(R.next_step(self.b)['step'], 'surveyor')
        for role in R.AGENTS:
            N.record_run(self.b, role, 'agent-out')
            self.assertEqual(N.status(self.b, role)['history'][-1]['inputs'], N.blobs(self.b, sandbox.ROLES[role].reads))
        self.assertEqual(R.next_step(self.b)['step'], 'compose')
        with open(os.path.join(self.b.zone, 'map.svg'), 'w') as fh:
            fh.write('<svg/>')
        nxt = R.next_step(self.b)
        self.assertEqual(nxt['step'], 'review')
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:          # a changed input: the decorator
            fh.write('{"changed": 1}\n')
        self.assertEqual(R.next_step(self.b)['step'], 'decorator')


class Failures(unittest.TestCase):
    """SPEC 22.7: a failed stage waits for the coordinator, who reruns it or accepts it, at most RERUNS extra rounds
    per stage per review loop."""
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.b = Bundle('900', repo=self.tmp.name)
        os.makedirs(self.b.zone)
        for name in ('frame.json', 'walkable.geojson', 'edges.geojson', 'features.geojson', 'trim.json',
                     'drawing.svg', 'decor.svg', 'labels.json'):
            with open(os.path.join(self.b.zone, name), 'w') as fh:
                fh.write('{}\n')

    def tearDown(self):
        self.tmp.cleanup()

    def composed_and_checked(self):
        for role in R.AGENTS:
            N.record_run(self.b, role, 'agent-out')
        with open(os.path.join(self.b.zone, 'map.svg'), 'w') as fh:
            fh.write('<svg/>')
        os.makedirs(os.path.join(self.b.root, 'check'), exist_ok=True)
        with open(os.path.join(self.b.root, 'check', 'report.md'), 'w') as fh:
            fh.write('x')

    def test_a_failed_role_runs_again(self):
        N.record_run(self.b, 'surveyor', 'agent-out')
        f = R.fail(self.b, 'surveyor', ['cover: 2 floor islands show no texture'], 'agent-out refused the attempt',
                   outputs='abc')
        self.assertEqual((f['id'], f['loop']), ('surveyor-failure-1', 1))
        nxt = R.next_step(self.b)
        self.assertEqual((nxt['step'], nxt['cause'], nxt['errors']),
                         ('surveyor', 'cover', ['cover: 2 floor islands show no texture']))
        self.assertIn('mapgen accept 900/0 surveyor --by WHO', nxt['commands'][-1])
        N.record_run(self.b, 'surveyor', 'agent-out')                        # a rerun passed
        self.assertIsNone(R.open_failure(self.b, 'surveyor'))
        self.assertEqual(R.next_step(self.b)['step'], 'cartographer')

    def test_the_cap(self):
        for n in range(1, 5):
            R.fail(self.b, 'surveyor', [f'cover: error {n}'], 'refused')
            self.assertEqual(R.reruns_left(self.b, 'surveyor'), 4 - n)
        nxt = R.next_step(self.b)
        self.assertEqual((nxt['step'], nxt['errors']), ('coordinator', ['cover: error 4']))
        self.assertIn('has used its 3 extra rounds', nxt['why'])
        self.assertIn('mapgen accept 900/0 surveyor', nxt['commands'][0])
        self.assertIn('mapgen reruns 900/0 --cap N --by WHO', nxt['commands'][-1])
        with self.assertRaises(SystemExit) as e:
            R.may_rerun(self.b, 'surveyor')
        self.assertIn('accept it', str(e.exception))
        R.may_rerun(self.b, 'cartographer')                                 # another stage has its own count
        self.assertIn('N is the total, now 3', nxt['commands'][-1])
        R.set_cap(self.b, 3, 'Akaden')
        self.assertEqual(R.raised_md(self.b), [])                           # before this run: no run.json yet
        session.save(self.b, session.load(self.b))
        R.set_cap(self.b, 4, 'Akaden')
        self.assertEqual(R.raised_md(self.b), [f'- extra rounds per role or step and review loop set to 4, by Akaden on {N.today()}'])
        self.assertEqual(R.reruns_left(self.b, 'surveyor'), 1)
        R.may_rerun(self.b, 'surveyor')
        R.start(self.b, 'runner', 'x')
        R.take(self.b, delta(), {})
        self.assertEqual(R.loop_number(self.b), 2)                          # a new loop counts afresh
        self.assertEqual(R.reruns_left(self.b, 'surveyor'), 4)
        self.assertEqual(R.problems(self.b), [])

    def test_a_failed_compose(self):
        """The role whose file it could not read, every later role, then compose; an editor's own fix settles it."""
        self.composed_and_checked()
        R.fail(self.b, 'compose', ['decor.svg: no such area', 'drawing.svg: not a valid drawing'], 'compose failed')
        nxt = R.next_step(self.b)
        self.assertEqual((nxt['step'], nxt['cause'], len(nxt['errors'])), ('cartographer', 'compose', 2))
        self.assertFalse([c for c in nxt['commands'] if 'mapgen accept' in c])
        with self.assertRaises(SystemExit):
            R.accept(self.b, 'compose', 'coordinator', 'x')
        self.assertFalse(R.step_done(self.b, 'decorator'))                  # not its turn: counts for nothing
        self.assertEqual(R.next_step(self.b)['step'], 'cartographer')
        R.step_done(self.b, 'cartographer')                                 # ran again, changed nothing
        nxt = R.next_step(self.b)
        self.assertEqual((nxt['step'], nxt['cause'], 'errors' in nxt), ('decorator', 'upstream', False))
        R.step_done(self.b, 'decorator')
        self.assertEqual(R.next_step(self.b)['step'], 'compose')
        R.fail(self.b, 'compose', ['labels.json: no text'], 'compose failed')
        self.assertEqual(R.next_step(self.b)['step'], 'decorator')
        with open(os.path.join(self.b.zone, 'labels.json'), 'w') as fh:          # an editor mended it
            fh.write('{"new": 1}\n')
        self.assertIsNone(R.open_failure(self.b, 'compose'))
        self.assertEqual(R.next_step(self.b)['step'], 'compose')

    def test_a_compose_that_keeps_failing_stops_for_the_owner(self):
        self.composed_and_checked()
        for _ in range(4):
            R.fail(self.b, 'compose', ['drawing.svg: not a valid drawing'], 'compose failed')
        nxt = R.next_step(self.b)
        self.assertEqual(nxt['step'], 'coordinator')
        self.assertFalse([c for c in nxt['commands'] if 'mapgen accept' in c])


MAP = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><g id="terrain"><g id="terrain.gen">'
       '<path id="floor.street" class="rm-f-floor_built" style="fill:#f1daa4" d="M20,20 L220,20 L220,120 L20,120 Z"/>'
       '</g><g id="terrain.art"/></g><g id="walls"><g id="walls.gen.walls"><path d="M20,20 L220,20" '
       'style="stroke:#000;stroke-width:1;fill:none"/></g><g id="walls.art"><path d="M0,0 L5,5"/></g></g></svg>\n')


class Sandbox(unittest.TestCase):
    """agent-in and agent-out --role reviewer on the synthetic map of test_sandbox, its roles run and its map composed."""
    def setUp(self):
        self.repo = TC.TempRepo().__enter__()
        self.repo.code()
        self.b = TS.make_map(self.repo)
        z = self.b.zone
        with open(os.path.join(z, 'drawing.svg'), 'w') as fh:
            fh.write(TS.PX_DRAWING)
        with open(os.path.join(z, 'decor.svg'), 'w') as fh:
            fh.write(TS.PX_DRAWING.replace(TS.PX_FLOOR, '<circle id="fountain" data-layer="landmarks" '
                                           'class="rm-s-landmark" cx="400" cy="300" r="20"/>')
                     .replace('<path id="wall-1"', '<path data-x="1"').replace(' class="rm-s-wall_built" d="M80,240'
                                                                             ' L80,80 L880,80 L880,272 M880,288 L880,480'
                                                                             ' L80,480 L80,320"', ''))
        with open(os.path.join(z, 'labels.json'), 'w') as fh:
            json.dump({'units': 'px', 'labels': [{'id': 'square', 'text': 'Square', 'anchor': [400, 200],
                                                  'note': 'gamemap: printed'}]}, fh)
        with open(os.path.join(z, 'trim.json'), 'w') as fh:
            fh.write('{"layers": []}\n')
        N.add_note(self.b, 'cartographer', {'id': 'street', 'by': 'owner', 'kind': 'note', 'why': 'first run',
                                            'text': 'The street is box 20 20 220 120 in map units, the gate at '
                                                    '(500,400) px.'})
        for role in R.AGENTS:
            N.record_run(self.b, role, 'agent-out')
        with open(os.path.join(z, 'map.svg'), 'w') as fh:
            fh.write(MAP)
        os.makedirs(os.path.join(self.b.root, 'check'), exist_ok=True)
        with open(os.path.join(self.b.root, 'check', 'report.md'), 'w') as fh:
            fh.write('x')
        self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='reviewer', by='runner')

    def tearDown(self):
        sandbox._unlock(self.repo.root)
        self.repo.__exit__()

    def path(self, *p):
        return os.path.join(self.folder, *p)

    def write_out(self, findings, notes='street: followed'):
        with open(self.path('out', 'review-delta.json'), 'w') as fh:
            json.dump(listed(self.b, *findings) | {'remarks': dict([notes.split(': ')] if notes else [])}, fh)

    def reviewed(self):
        """Stand in for a review taken: run.json's run ends, and the loop has had a review."""
        session.update_run(self.b, 'reviewer', end='then')
        p = mock.patch('tools.mapgen.sandbox.first_review', return_value=False)
        p.start()
        self.addCleanup(p.stop)

    def test_an_edit_during_a_review_keeps_what_changed(self):
        """Second review of #58, 2: until the review is taken a refresh compares with the last one taken, and leaves
        the reviewer's out/ alone."""
        self.write_out([finding('cartographer', 'high', 'B-2')], 'street: followed')
        sandbox.take_out(self.b, self.repo.root, role='reviewer')
        with open(self.path('map.svg')) as fh:
            seen = fh.read()
        time.sleep(1.1)                                                    # run.json's times are in seconds
        session.start_run(self.b, 'cartographer', None, end='then')
        for step in ('cartographer', 'decorator', 'compose'):
            R.step_done(self.b, step)
        session.step(self.b, 'compose', time.time(), ok=True)

        def put(name, text):
            with open(os.path.join(self.b.zone, name), 'w') as fh:
                fh.write(text)
        put('map.svg', MAP.replace('d="M20,20 L220,20"', 'd="M20,60 L220,60"'))
        sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
        self.write_out([], 'mine: kept')
        put('labels.json', json.dumps({'units': 'px', 'labels': []}))      # an editor, during review 2
        for _ in range(2):
            sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
            with open(self.path('previous', 'map.svg')) as fh:
                self.assertEqual(fh.read(), seen)
            with open(self.path('START.md')) as fh:
                start = fh.read()
            self.assertIn('Roles that reran: cartographer; compose ran after them (', start)     # 235's review 2
            e = {'roles_reran': ['cartographer'], 'composed': '2026-12-20T18:44:55',
                 'roles_after': '2026-12-20T18:50:00'}
            self.assertIn('but a role ran again after it', session._composed(e))
            self.assertIn('compose did not run', session._composed({**e, 'composed': None}))
            self.assertEqual(session._composed({}), '')
            self.assertRegex(start, r'Inputs changed: [^\n]*labels\.json, map\.svg')
            self.assertIn('your out/ is as you left it', start)
            with open(self.path('out', 'review-delta.json')) as fh:
                self.assertEqual(json.load(fh)['remarks'], {'mine': 'kept'})
        self.assertTrue(sandbox.changed_cells(self.path('previous', 'map.svg'), self.path('map.svg')))

    def test_the_rooms_floors_are_given(self):
        """SPEC 22.8: the rooms' floors, and no other feature of walkable.geojson."""
        self.b.write_features(self.b.read_features('geometry', 'walkable.geojson') + [
            feature('interior.0.r', 'interior', box(150, 30, 170, 50), level=0, sub_area=466, h=[6, 7])],
            'geometry', 'walkable.geojson')
        self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='reviewer', by='runner')
        self.assertIn('rooms.geojson', sandbox.read_manifest(self.folder))
        with open(self.path('rooms.geojson')) as fh:
            rooms = json.load(fh)['features']
        self.assertTrue(rooms)
        self.assertEqual({f['properties']['kind'] for f in rooms}, {'interior'})

    def test_files(self):
        self.assertTrue(self.folder.endswith('review-in'))
        man = sandbox.read_manifest(self.folder)
        for rel in ('skill/SKILL.md', 'skill/cells.py', 'ximap.py', 'svgq.py', 'svgreach.py', 'svgedit.py',
                    'measure.py', 'style-guide/common.md', 'style-guide/city.md',
                    'guides/cartographer/SKILL.md', 'guides/decorator/SKILL.md', 'guides/decorator/labels.md',
                    'guides/surveyor/SKILL.md', 'map.svg', 'roles.svg', 'drawing.svg', 'decor.svg', 'labels.json',
                    'cartographer.feedback.json', 'round.json', 'brief.md', 'frame.json', 'features.geojson',
                    'exits.json', 'heightmap.L0.webp', 'texturemap.L0.webp', 'gamemap.webp', 'style/tokens.css',
                    'style/stencils/tower.svg'):
            self.assertIn(rel, man, rel)
        self.assertTrue(man['guides/cartographer/SKILL.md']['blob'])
        self.assertIn('walkable.geojson', man)                         # the walkways and rooms (SPEC 22.9)
        for name in ('gallery/gallery.json', 'edges.geojson', 'floor.geojson',
                     'trim.json', 'unwalked.json'):
            self.assertNotIn(name, man)
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])
        with open(self.path('map.svg')) as fh:
            text = fh.read()
        self.assertNotIn('.art', text)                                     # no hand work, not even empty groups
        self.assertIn('floor.street', text)
        with open(self.path('roles.svg')) as fh:
            self.assertIn('maker-cartographer', fh.read())
        with open(self.path('frame.json')) as fh:
            self.assertEqual(json.load(fh)['units'], 'px')
        with open(self.path('cartographer.feedback.json')) as fh:
            self.assertIn('box 20 20 220 120 in map units (box 80 80 880 480 px), the gate at (500,400) px.',
                          json.load(fh)['remarks'][0]['text'])               # as written, map units glossed in px
        with open(self.path('round.json')) as fh:
            rd = json.load(fh)
        self.assertEqual((rd['loop'], rd['review'], rd['of'], rd['new_remarks']), (1, 0, 8, ['cartographer:street']))
        self.assertEqual(rd['sends_back'], ['critical', 'high', 'medium'])
        self.assertEqual(R.record(self.b)['loops'][0]['why'], 'after the decorator')

    def test_previous_review_kept_for_diff(self):
        """SPEC 28, tooling plan B.2: refreshed, the sandbox keeps what the last review saw in previous/ (and
        previous/r0/), and `svgq diff` compares it."""
        self.assertEqual(os.listdir(self.path('previous')), [])
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:
            fh.write(TS.PX_DRAWING.replace('L880,480 L80,480 L80,320', 'L880,480 L80,480'))
        self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
        for rel in (('previous', 'drawing.svg'), ('previous', 'r0', 'drawing.svg')):
            with open(self.path(*rel)) as fh:
                self.assertIn('L80,320', fh.read())
        self.assertFalse(os.path.exists(self.path('previous', 'map.svg')))     # the map did not change
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])
        r = subprocess.run([sys.executable, self.path('svgq.py'), 'diff', '--json'], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        diffs = json.loads(r.stdout)
        self.assertEqual((diffs[0]['old'], diffs[0]['new']), ('previous/drawing.svg', 'drawing.svg'))
        self.assertEqual([c['id'] for c in diffs[0]['changed']], ['wall-1'])
        with open(self.path('START.md')) as fh:
            self.assertIn('Inputs changed: drawing.svg', fh.read())

    def test_walls_and_round_json_refreshed(self):
        """The reviewer gets walls.svg; a remark an editor adds mid-loop is in the next round.json."""
        with open(os.path.join(self.path('round.json'))) as fh:
            self.assertEqual(json.load(fh)['new_remarks'], ['cartographer:street'])
        self.write_out([finding('cartographer', 'high', 'B-2')], 'street: followed')
        sandbox.take_out(self.b, self.repo.root, role='reviewer')
        for step in ('cartographer', 'decorator', 'compose'):
            R.step_done(self.b, step)
        N.add_note(self.b, 'decorator', {'id': 'westgate', 'by': 'Akaden', 'kind': 'note', 'why': 'mid-loop',
                                         'text': 'The Westgate label crosses the terrace line.'})
        self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
        with open(self.path('round.json')) as fh:
            rd = json.load(fh)
        self.assertEqual((rd['review'], rd['new_remarks']), (1, ['decorator:westgate']))
        self.assertTrue(os.path.exists(self.path('previous', 'r0', 'out', 'review-delta.json')))
        self.assertFalse(os.path.exists(self.path('out', 'review-delta.json')))         # each review writes its own
        self.assertIn('Feedback changed: decorator:westgate', open(self.path('START.md')).read())
        TS.extracted(self.b, 100)                                         # the surveyor's replay, with walls.svg
        self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
        self.assertIn('walls.svg', sandbox.read_manifest(self.folder))
        self.reviewed()
        TS.extracted(self.b, 140)                                         # a surveyor rerun retraced it
        self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
        self.assertTrue(os.path.exists(self.path('previous', 'walls.svg')))
        self.assertIn('walls.svg', open(self.path('START.md')).read())
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])

    def test_hand_work_never_reaches_it(self):
        with open(self.path('map.svg')) as fh:
            self.assertNotIn('M0,0 L5,5', fh.read())

    def test_out_sends_back_and_says_what_is_next(self):
        self.write_out([finding('cartographer', 'high', 'B-2'), finding('decorator', 'low', 'C-3')], '')
        with self.assertRaises(SystemExit) as e:                           # the note it was asked about
            sandbox.take_out(self.b, self.repo.root, role='reviewer')
        self.assertIn('cartographer:street', str(e.exception))
        self.write_out([finding('cartographer', 'high', 'B-2'), finding('decorator', 'low', 'C-3')],
                       'street: followed')
        wrote = sandbox.take_out(self.b, self.repo.root, role='reviewer')
        self.assertEqual(wrote, ['cartographer', 'decorator'])
        self.assertEqual([f['id'] for f in session.open_findings(self.b, 'decorator')], ['F002'])
        self.assertTrue(os.path.exists(os.path.join(self.b.review, 'loop-1-r0.md')))
        self.assertEqual(R.next_step(self.b)['step'], 'cartographer')
        with self.assertRaises(SystemExit):                                # not a review's turn
            sandbox.build(self.b, self.repo.root, pin=False, role='reviewer', force=True)
        with self.assertRaises(SystemExit):                                # no second take of the same review
            sandbox.take_out(self.b, self.repo.root, role='reviewer')

    def test_out_with_only_low_findings(self):
        self.write_out([finding('decorator', 'low', 'C-3')], 'street: followed')
        self.assertEqual(sandbox.take_out(self.b, self.repo.root, role='reviewer'), [])
        self.assertEqual(N.notes(self.b, 'decorator'), [])
        self.assertEqual(R.next_step(self.b)['step'], 'done')

    def test_the_reviewers_round(self):
        """out/review-delta.json is merged; findings.json is in the next sandbox; what was not taken heads the next
        message, as does what the merge has to say."""
        def put(**kw):
            with open(self.path('out', 'review-delta.json'), 'w') as fh:
                json.dump(delta(**kw), fh)
        put(new=[finding('cartographer', 'high', 'B-2')])
        with self.assertRaises(SystemExit) as e:
            sandbox.take_out(self.b, self.repo.root, role='reviewer')
        self.assertIn('cartographer:street', str(e.exception))
        put(new=[finding('cartographer', 'high', 'B-2'), finding('decorator', 'high', 'Z-9')],
            remarks={'cartographer:street': 'followed'})
        self.assertEqual(sandbox.take_out(self.b, self.repo.root, role='reviewer'), ['cartographer'])
        with open(os.path.join(self.b.review, 'loop-1-r0.md')) as fh:
            self.assertIn('# Review of map 900', fh.read())                # rendered
        for step in ('cartographer', 'decorator', 'compose'):
            R.step_done(self.b, step)
        self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
        with open(self.path('findings.json')) as fh:
            self.assertEqual(json.load(fh)['findings'][0]['id'], 'F001')
        self.assertFalse(os.path.exists(self.path('out', 'review-delta.json')))
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])
        with open(self.path('START.md')) as fh:
            start = fh.read()
        self.assertRegex(start, r"Review r1 of map 900/0[^\n]*\nNOT TAKEN from your last review[^\n]*\n- new finding 2: 'Z-9' is no cell")
        self.assertIn('Open findings: 1 high;', start)

    def test_out_refuses_a_review_of_an_older_map(self):
        self.write_out([], 'street: followed')
        with open(os.path.join(self.b.zone, 'labels.json'), 'w') as fh:
            json.dump({'units': 'px', 'labels': []}, fh)
        with self.assertRaises(SystemExit) as e:
            sandbox.take_out(self.b, self.repo.root, role='reviewer')
        self.assertIn('labels.json changed', str(e.exception))

    def test_out_checks_the_sandbox(self):
        self.write_out([], 'street: followed')
        os.chmod(self.folder, 0o755)
        with open(self.path('edges.geojson'), 'w') as fh:
            fh.write('{}')
        with self.assertRaises(SystemExit):
            sandbox.take_out(self.b, self.repo.root, role='reviewer')

    def test_cli_next_and_review(self):
        cwd = os.getcwd()
        os.chdir(self.repo.root)
        try:
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(cli.main(['next', TC.KEY]), 0)
            self.assertIn('next: review (review loop 1, r0 (at most 8 reviews))', out.getvalue())
            self.write_out([], 'street: followed')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                cli.main(['agent-out', TC.KEY, '--role', 'reviewer'])
                cli.main(['stale', TC.KEY])
            self.assertIn('next: done', out.getvalue())
            self.assertIn('reviewer: loop 1, 1 of 8 reviews, completed: r0: no open medium+', out.getvalue())
            N.add_note(self.b, 'reviewer', {'id': 'stairs', 'by': 'Spalose', 'kind': 'note', 'why': 'before the PR',
                                            'text': 'Look at the stairs.'})
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                cli.main(['review', TC.KEY, '--by', 'Spalose'])
            self.assertIn('review loop 2 started; remarks to check first: reviewer:stairs', out.getvalue())
            self.assertIn('next: review (review loop 2, r0 (at most 8 reviews))', out.getvalue())
        finally:
            os.chdir(cwd)

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    def test_pictures(self):
        """ximap's `roles` and `map` work in the reviewer's sandbox, and cells.py cuts a folder per drawn cell."""
        r = subprocess.run([sys.executable, self.path('ximap.py'), 'crop', '900', '0', 'A-1', 'B-2', '--maps',
                            'map,roles'], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse(os.path.exists(self.path('walls.svg')))           # this map's replay has none yet
        r = subprocess.run([sys.executable, self.path('skill', 'cells.py'), '--cells', 'A-1'], capture_output=True,
                           text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotIn('not available', r.stderr)     # without walls.svg the ids say nothing per cell
        got = sorted(os.listdir(self.path('views', 'cells', 'A-1')))
        for name in ('map.webp', 'roles.webp', 'height.L0.webp', 'texture.L0.webp', 'gamemap.webp', 'sheet.webp'):
            self.assertIn(name, got)
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])

    def test_a_cached_picture_is_keyed_on_its_own_layer(self):
        """245.md: a change to one layer's maps left the other layer's pictures to be drawn again. A height sidecar
        still counts for every height picture: they share one colour scale, the floor range of all layers."""
        code = ('import sys; sys.path.insert(0, sys.argv[1]); import cells; '
                'print(*(cells.key_of(l, l.split(":")[0], "H-8") for l in ("height:L0", "height:L1", "gamemap")))')
        keys = lambda: subprocess.run([sys.executable, '-c', code, self.path('skill')], capture_output=True, text=True,
                                      check=True).stdout.split()

        def with_file(name):
            p = self.path(name)
            with open(p, 'w') as fh:
                fh.write('{}')
            try:
                return keys()
            finally:
                os.remove(p)
        was = keys()
        now = with_file('heightmap.L1.p9.webp')
        self.assertEqual((now[0], now[2]), (was[0], was[2]))
        self.assertNotEqual(now[1], was[1])
        now = with_file('heightmap.L1.json')
        self.assertEqual(now[2], was[2])
        self.assertNotEqual(now[0], was[0])
        self.assertNotEqual(now[1], was[1])

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    def test_agent_in_lists_the_cells_and_cuts_only_the_larger_pictures(self):
        """Run fixes 3 (2026-12-21): mg lists the drawn cells and cuts the larger pictures, no folder per cell; one the
        reviewer cut goes when the map changes, a file of its own there to previous/."""
        line, cut = sandbox.cut_cells(self.b, self.folder, workers=1)
        self.assertIn('no picture cut', line)
        self.assertEqual(cut, 'all')
        with open(self.path('views', 'cells', 'index.json')) as fh:
            drawn = json.load(fh)['drawn']
        self.assertTrue(drawn)
        self.assertFalse([n for n in os.listdir(self.path('views', 'cells'))
                          if os.path.isdir(self.path('views', 'cells', n))])
        with open(self.path('views', 'blocks', 'index.json')) as fh:
            self.assertEqual(sorted(json.load(fh)['needed']), sorted(drawn))
        self.assertEqual(sorted(session.last_run(self.b, 'reviewer')['cells_needed']), sorted(drawn))
        r = subprocess.run([sys.executable, self.path('skill', 'cells.py'), '--cells', drawn[0]], capture_output=True,
                           text=True, cwd=self.folder)                          # the reviewer asks for one
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('map.webp', os.listdir(self.path('views', 'cells', drawn[0])))
        with open(self.path('views', 'cells', drawn[0], 'mine.md'), 'w') as fh:
            fh.write('mine')
        self.reviewed()
        with open(os.path.join(self.b.zone, 'map.svg'), 'w') as fh:
            fh.write(MAP.replace('d="M20,20 L220,20"', 'd="M20,60 L220,60"'))
        k = session.last_run(self.b, 'reviewer')['round']
        self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
        line, cut = sandbox.cut_cells(self.b, self.folder, workers=1)
        self.assertIn('B-2', cut)
        self.assertFalse(os.path.exists(self.path('views', 'cells', drawn[0])))
        self.assertEqual(os.listdir(self.path('previous', f'r{k}', 'views', 'cells', drawn[0])), ['mine.md'])

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    def test_the_data_sheets_with_a_texture_in_tiles(self):
        """111 and 112, 2026-12-21: with the texture stored in tiles the larger pictures had no sheet and no index."""
        from tools.mapgen.tests.test_ximap import tile
        tile(self.folder, 'texturemap.L0', 1024, None)
        line, _ = sandbox.cut_cells(self.b, self.folder, workers=1)
        self.assertNotIn('not all', line)
        with open(self.path('views', 'blocks', 'index.json')) as fh:
            blocks = json.load(fh)['blocks']
        self.assertTrue(blocks)
        for b in blocks:
            got = os.listdir(self.path('views', 'blocks', b['name']))
            for name in ('map.webp', 'texture.L0.webp', 'height.L0.webp', 'sheet.webp'):
                self.assertIn(name, got)

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    @mock.patch.object(sandbox, 'EACH_CELL', True)
    def test_agent_in_cuts_the_cells_and_reuses_what_did_not_change(self):
        """SPEC 29, tooling plan B.2: mg cuts every drawn cell for the first review; after a refresh only the cells
        whose map changed and their neighbours, the height, texture and original pictures copied from the run folder's
        <cache>/cells/; the map the last review saw only when asked for."""
        line, cut = sandbox.cut_cells(self.b, self.folder, workers=2)
        self.assertRegex(line, r'^\d+ cells in .* 2 workers, 0 pictures from the cache\)')
        self.assertEqual(cut, 'all')
        cells = sorted(n for n in os.listdir(self.path('views', 'cells'))
                       if os.path.isdir(self.path('views', 'cells', n)))      # beside them index.json
        self.assertTrue(cells)
        with open(self.path('views', 'cells', 'index.json')) as fh:
            self.assertEqual(sorted(json.load(fh)['drawn']), cells)
        self.assertIn('sheet.webp', os.listdir(self.path('views', 'cells', cells[0])))
        cache = os.path.join(self.b.cache, sandbox.CELLS_CACHE)
        self.assertFalse(os.path.abspath(cache).startswith(os.path.abspath(self.b.root) + os.sep))   # fresh keeps it
        kept = sorted(os.listdir(cache))
        with open(self.path('views', 'blocks', 'index.json')) as fh:   # the larger pictures show every drawn cell
            blocks = json.load(fh)
        self.assertEqual(sorted(blocks['needed']), cells)
        self.assertLessEqual(set(cells), {c for b in blocks['blocks'] for c in b['cells']})
        self.assertLess(len(blocks['blocks']), len(cells) / 2)
        self.assertEqual(sorted(session.last_run(self.b, 'reviewer')['cells_needed']), cells)
        for b in blocks['blocks']:
            with open(self.path('views', 'blocks', b['name'], 'map.json')) as fh:
                self.assertEqual(looked.cells_in(json.load(fh)), b['cells'])        # one picture counts for all it shows
            self.assertIn('sheet.webp', os.listdir(self.path('views', 'blocks', b['name'])))
        # height.L0, texture.L0, original per cell and per larger picture, each
        self.assertEqual(len(kept), 2 * 3 * (len(cells) + len(blocks['blocks'])))
        for name in ('map', 'roles', 'height.L0', 'sheet'):           # with its sidecar (`xi px` on a cell picture)
            with open(self.path('views', 'cells', cells[0], f'{name}.json')) as fh:
                self.assertEqual(json.load(fh)['format'], 'ximap-picture/1')
        self.assertIn('the cell pictures stand', sandbox.cut_cells(self.b, self.folder, workers=1)[0])
        self.assertEqual(session.last_run(self.b, 'reviewer')['cells_changed'], 'all')    # the first review: every cell
        self.reviewed()
        self.assertEqual(sandbox.cut_cells(self.b, self.folder, workers=1)[1], [])    # nothing changed
        with open(os.path.join(self.b.zone, 'map.svg'), 'w') as fh:
            fh.write(MAP.replace('d="M20,20 L220,20"', 'd="M20,60 L220,60"'))
        self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
        self.assertTrue(os.path.exists(self.path('previous', 'map.svg')))
        line, cut = sandbox.cut_cells(self.b, self.folder, workers=1)
        self.assertIn('B-2', cut)
        self.assertNotIn('A-12', cut)
        drawn = cut
        self.assertLessEqual(set(cut), set(cells))
        self.assertIn(f'{3 * len(drawn)} pictures from the cache', line)
        self.assertFalse([c for c in drawn if os.path.exists(self.path('views', 'cells', c, 'before.webp'))])
        r = subprocess.run([sys.executable, self.path('skill', 'cells.py'), 'before', 'B-2', 'C-3/a1'],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout.split(), ['views/before/B-2.webp', 'views/before/C-3.webp'])
        from PIL import Image
        with Image.open(self.path('views', 'before', 'B-2.webp')) as img:
            self.assertEqual(img.size, (3 * 128 * 4, 3 * 128 * 4))
        with open(os.path.join(self.b.zone, 'map.svg'), 'w') as fh:        # an editor's edit in the same review
            fh.write(MAP.replace('d="M20,20 L220,20"', 'd="M20,60 L220,64"'))
        self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
        stale = self.path('views', 'cells', next(c for c in cells if c not in drawn), 'before.webp')
        open(stale, 'wb').close()                                          # what an older mg cut, in a cell that stands
        line, again = sandbox.cut_cells(self.b, self.folder, workers=1)
        self.assertFalse(os.path.exists(stale))
        self.assertIn('B-2', again)
        self.assertNotIn('every cell again', line)
        self.assertEqual(sorted(os.listdir(cache)), kept)
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])
        with open(os.path.join(self.b.root, 'log.txt')) as fh:
            self.assertIn(' cells ', fh.read())

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    @mock.patch.object(sandbox, 'EACH_CELL', True)
    def test_a_later_cut_keeps_up(self):
        """A partial cut lists the drawn cells in index.json and clears a cell that became empty; after a surveyor
        rerun every cell is cut again, with the changed cells those of the map."""
        def index():
            with open(self.path('views', 'cells', 'index.json')) as fh:
                return json.load(fh)

        def there():
            return sorted(n for n in os.listdir(self.path('views', 'cells'))
                          if os.path.isdir(self.path('views', 'cells', n)))

        def compose(text, drawing):
            for name, t in (('map.svg', text), ('drawing.svg', drawing)):
                with open(os.path.join(self.b.zone, name), 'w') as fh:
                    fh.write(t)
            self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
        spot = '<path id="spot" style="stroke:#000;stroke-width:2;fill:none" d="M420,420 L424,424"/></svg>'
        wall = ('<g id="hut" data-name="Hut"><path id="wall-9" class="rm-s-wall_built" d="M1680,1680 L1696,1696"/>'
                '</g></svg>')
        compose(MAP.replace('</svg>', spot), TS.PX_DRAWING.replace('</svg>', wall))
        sandbox.cut_cells(self.b, self.folder, workers=1)
        self.reviewed()
        self.assertIn('M-13', there())
        self.assertIn('M-13', index()['drawn'])
        compose(MAP, TS.PX_DRAWING)                                                       # the spot is gone
        line, cut = sandbox.cut_cells(self.b, self.folder, workers=1)
        self.assertNotIn('M-13', cut)                                      # nothing is drawn there now
        self.assertIn('M-13', sandbox.changed_cells(self.path('previous', 'map.svg'), self.path('map.svg')))
        self.assertLessEqual(set(cut), set(index()['drawn']))
        self.assertEqual(session.last_run(self.b, 'reviewer')['cells_changed'], cut)      # START.md's list
        self.assertNotIn('A-1', cut)
        self.assertNotIn('M-13', there())
        self.assertEqual(sorted(index()['drawn']), there())
        self.assertIn('A-1', there())
        with open(self.path('views', 'cells', 'game_only.json')) as fh:         # the whole map's, from a part cut too
            self.assertEqual(index()['game_only'], json.load(fh)['game_only'])

        self.reviewed()
        TS.extracted(self.b, 100)                                         # the surveyor reran: new layers, a trace
        self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
        self.assertTrue(os.path.exists(self.path('walls.svg')))
        line, cut = sandbox.cut_cells(self.b, self.folder, workers=1)
        self.assertEqual(cut, [])                                          # the map is the same
        self.assertIn('every cell again', line)
        for c in there():
            self.assertTrue(os.path.exists(self.path('views', 'cells', c, 'height.ground.webp')), c)
        self.assertEqual(sorted(index()['drawn']), there())
        self.assertIn('the cell pictures stand', sandbox.cut_cells(self.b, self.folder, workers=1)[0])
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    @mock.patch.object(sandbox, 'EACH_CELL', True)
    def test_a_map_that_looks_the_same(self):
        """Third review of #58: a map that differs in its text only: the pictures stand for it, so the next review is
        not told that every cell changed. And a file the reviewer keeps beside a cell's pictures is not lost."""
        def review_of(text):
            with open(os.path.join(self.b.zone, 'map.svg'), 'w') as fh:
                fh.write(text)
            self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
            got = sandbox.cut_cells(self.b, self.folder, workers=1)
            return got
        sandbox.cut_cells(self.b, self.folder, workers=1)
        self.reviewed()
        same = MAP.replace('</svg>', '<!-- composed again --></svg>')
        line, cut = review_of(same)
        self.assertTrue(line.startswith('no cell to cut again: the cell pictures stand'), line)
        self.assertEqual(cut, [])
        self.reviewed()
        line, cut = review_of(same)
        self.assertTrue(line.startswith('no cell to cut again: the cell pictures stand'), line)
        self.assertEqual(cut, [])
        self.reviewed()
        for name in ('mine.md', 'mine.webp'):
            with open(self.path('views', 'cells', 'B-2', name), 'w') as fh:
                fh.write('mine')
        k = session.last_run(self.b, 'reviewer')['round']
        self.assertIn('B-2', review_of(MAP.replace('d="M20,20 L220,20"', 'd="M20,60 L220,60"'))[1])
        self.assertEqual(sorted(os.listdir(self.path('previous', f'r{k}', 'views', 'cells', 'B-2'))),
                         ['mine.md', 'mine.webp'])

    def test_changed_cells(self):
        import numpy as np
        a = np.zeros((2048, 2048, 4), int)
        b = a.copy()
        b[64 + 128 * 3 + 5, 64 + 128 * 7 + 5] = [255, 0, 0, 255]           # one pixel in H-4
        self.assertEqual(sandbox.cells_differing(a, b), ['G-3', 'H-3', 'I-3', 'G-4', 'H-4', 'I-4', 'G-5', 'H-5',
                                                         'I-5'])
        self.assertEqual(sandbox.cells_differing(a, a), [])


if __name__ == '__main__':
    unittest.main()
