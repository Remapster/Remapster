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

from tools.mapgen import cli, notes as N, review as R, sandbox, session
from tools.mapgen.bundle import Bundle
from tools.mapgen.tests import test_compose as TC
from tools.mapgen.tests import test_sandbox as TS

HAVE_RSVG = shutil.which('rsvg-convert') is not None


def finding(agent='cartographer', severity='med', cell='H-9/b3', category='missing', text='The wall is left out.'):
    return {'agent': agent, 'cell': cell, 'severity': severity, 'category': category, 'description': text}


class Cells(unittest.TestCase):
    def test_boxes(self):
        self.assertEqual(R.cell_box('A-1'), [64, 64, 192, 192])
        self.assertEqual(R.cell_box('H-9'), [960, 1088, 1088, 1216])
        self.assertEqual(R.cell_box('H-9/b3'), [992, 1152, 1024, 1184])
        for bad in ('H9', 'P-1', 'H-16', 'H-9/e1', 'h-9', '', None):
            with self.assertRaises(ValueError):
                R.cell_box(bad)

    def test_findings_are_checked(self):
        got = R.check_findings([finding(severity='low'), finding(agent='decorator', severity='high')])
        self.assertEqual([f['severity'] for f in got], ['high', 'low'])              # worst first
        for bad in ({'agent': 'reviewer'}, {'severity': 'medium'}, {'category': 'style'}, {'cell': 'Z-1'},
                    {'description': ''}, {'description': 'As on Spalose\'s map.'}):
            with self.assertRaises(SystemExit, msg=str(bad)):
                R.check_findings([{**finding(), **bad}])
        with self.assertRaises(SystemExit):
            R.check_findings({'agent': 'cartographer'})

    def test_the_owners_rule(self):
        """Any finding of medium severity or worse sends the review back; only low ones do not."""
        self.assertTrue(R.sends_back([finding(severity='low'), finding(severity='med')]))
        self.assertTrue(R.sends_back([finding(severity='critical')]))
        self.assertFalse(R.sends_back([finding(severity='low'), finding(severity='low')]))
        self.assertFalse(R.sends_back([]))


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
        self.assertEqual(loop['new_notes'], ['cartographer:square'])
        rnd = R.take(self.b, [finding('decorator', 'med', 'C-4'), finding('decorator', 'low', 'D-5')], {})
        self.assertTrue(rnd['sent_back'])
        self.assertEqual(rnd['redo'], ['decorator', 'compose'])
        fix = N.notes(self.b, 'decorator')
        self.assertEqual([n['id'] for n in fix], ['review-1-1-01', 'review-1-1-02'])  # the low one goes back too
        n = fix[0]
        self.assertEqual((n['by'], n['kind'], n['units'], n['severity'], n['category']),
                         ('reviewer', 'fix', 'px', 'med', 'missing'))
        self.assertEqual(n['applies_to'], {'cell': 'C-4', 'box': [320, 448, 448, 576]})
        self.assertTrue(n['text'].startswith('C-4: '))
        self.assertEqual(N.problems(self.b), [])
        self.assertEqual(R.next_step(self.b)['step'], 'decorator')
        self.assertIn('review-1-1-01', ' '.join(R.next_step(self.b)['commands']))

    def test_a_review_with_only_low_findings_ends_the_loop(self):
        R.start(self.b, 'runner', 'after the decorator')
        rnd = R.take(self.b, [finding('cartographer', 'low')], {})
        self.assertFalse(rnd['sent_back'])
        self.assertEqual(N.notes(self.b, 'cartographer')[1:], [])                     # no fix note
        doc = R.record(self.b)
        self.assertEqual(doc['state'], 'completed')
        self.assertIn('only low findings', doc['loops'][0]['end']['how'])
        self.assertEqual(doc['loops'][0]['rounds'][0]['findings'][0]['severity'], 'low')   # kept for the report
        self.assertIsNone(R.active(doc))

    def test_no_findings_ends_the_loop(self):
        R.start(self.b, 'runner', 'after the decorator')
        R.take(self.b, [], {})
        self.assertEqual(R.record(self.b)['loops'][0]['end']['how'], 'no findings')

    def test_the_earliest_role_and_every_later_one_redo(self):
        R.start(self.b, 'runner', 'x')
        rnd = R.take(self.b, [finding('decorator'), finding('surveyor', 'low', 'A-1')], {})
        self.assertEqual(rnd['redo'], ['surveyor', 'cartographer', 'decorator', 'compose'])
        self.assertEqual(R.next_step(self.b)['step'], 'surveyor')

    def test_a_step_undoes_the_later_ones(self):
        R.start(self.b, 'runner', 'x')
        R.take(self.b, [finding('cartographer')], {})
        self.fixes('cartographer', 'decorator')
        self.assertEqual(R.next_step(self.b)['step'], 'compose')
        self.fixes('decorator')                                            # the decorator ran again: compose again
        self.assertEqual(R.next_step(self.b)['step'], 'compose')
        self.assertFalse(R.step_done(self.b, 'surveyor'))                  # not part of these fixes
        self.fixes('compose')                                              # no check step: check is a report
        nxt = R.next_step(self.b)
        self.assertEqual((nxt['step'], nxt['why']), ('review', 'review loop 1, review 2 of 8'))

    def test_an_older_round_with_a_check_step(self):
        """A round recorded before check left the loop still ends when its other fixes are made."""
        R.start(self.b, 'runner', 'x')
        R.take(self.b, [finding('decorator')], {})
        doc = R.record(self.b)
        doc['loops'][0]['rounds'][0]['redo'] = ['decorator', 'compose', 'check']
        N._write_status(self.b, 'reviewer', doc)
        self.fixes('decorator', 'compose')
        self.assertEqual(R.next_step(self.b)['step'], 'review')

    def test_an_older_round_with_check_done_too(self):
        """A round saved before 2026-12-19 with `check` in both redo and done: next_step goes on, no StopIteration."""
        R.start(self.b, 'runner', 'x')
        R.take(self.b, [finding('decorator')], {})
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
        for k in range(1, R.REVIEWS + 1):
            self.assertEqual(R.next_step(self.b)['step'], 'review')
            rnd = R.take(self.b, [finding('cartographer', 'high')], {})
            self.assertEqual(rnd['round'], k)
            self.fixes('cartographer', 'decorator')
            self.assertIsNotNone(R.active(R.record(self.b)))
            self.fixes('compose')
        doc = R.record(self.b)
        self.assertEqual(doc['state'], 'completed')
        self.assertEqual(doc['loops'][0]['end']['how'], '8 reviews, and the fixes for the last one made')
        self.assertEqual(len(N.notes(self.b, 'cartographer')), 9)        # the person's note and eight fixes
        with self.assertRaises(SystemExit):
            R.take(self.b, [], {})                                         # no open loop: no 9th review
        self.assertIn('completed', R.summary(self.b))

    def test_restart_at_review(self):
        """People add notes to a finished map; a new loop checks them first and has its own count."""
        R.start(self.b, 'runner', 'after the decorator')
        R.take(self.b, [finding('cartographer', 'high')], {})
        with self.assertRaises(SystemExit):
            R.start(self.b, 'Akaden', 'open')                             # a loop is open
        self.fixes('cartographer', 'decorator', 'compose')
        R.take(self.b, [], {})
        N.add_note(self.b, 'decorator', {'id': 'westgate', 'by': 'Akaden', 'kind': 'note', 'why': 'review before the PR',
                                         'text': 'The Westgate label crosses the terrace line.'})
        N.add_note(self.b, 'reviewer', {'id': 'stairs', 'by': 'Akaden', 'kind': 'note', 'why': 'review before the PR',
                                        'text': 'Look at the north stairs.'})
        loop = R.start(self.b, 'Akaden', 'people added notes')
        self.assertEqual(loop['loop'], 2)
        self.assertEqual(loop['new_notes'], ['decorator:westgate', 'reviewer:stairs'])
        self.assertEqual(loop['rounds'], [])
        self.assertEqual(R.round_doc(self.b)['review'], 1)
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
        R.take(self.b, [], {})
        N.add_note(self.b, 'decorator', {'id': 'westgate', 'by': 'Akaden', 'kind': 'note', 'why': 'before the PR',
                                         'text': 'The Westgate label sits clear of the terrace line.'})
        nxt = R.next_step(self.b)                                          # notes changed after a loop: review again
        self.assertEqual(nxt['step'], 'review')
        self.assertEqual(nxt['commands'][0], 'mapgen review 900 --by WHO')
        R.start(self.b, 'Akaden', 'people added notes')
        R.take(self.b, [finding('decorator', 'low')], {})                  # the map follows it: only a low finding
        self.assertEqual(R.next_step(self.b)['step'], 'done')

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
        self.assertIn('agent-in 900 --role reviewer', nxt['commands'][0])
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:          # a changed input: the decorator
            fh.write('{"changed": 1}\n')
        self.assertEqual(R.next_step(self.b)['step'], 'decorator')


class Failures(unittest.TestCase):
    """SPEC 22.7: a failed stage waits for the coordinator, who reruns it or accepts it, at most RERUNS extra runs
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

    def test_a_failed_role_waits_for_the_coordinator(self):
        N.record_run(self.b, 'surveyor', 'agent-out')
        f = R.fail(self.b, 'cartographer', ['coverage: a gap at (100, 200)'], 'agent-out refused the attempt',
                   outputs='abc')
        self.assertEqual((f['id'], f['loop']), ('cartographer-failure-1', 1))
        nxt = R.next_step(self.b)
        self.assertEqual((nxt['step'], nxt['stage'], nxt['errors']), ('decide', 'cartographer',
                                                                      ['coverage: a gap at (100, 200)']))
        self.assertIn('extra runs left: 3 of 3', nxt['why'])
        self.assertEqual(nxt['commands'][0], 'rerun: mapgen agent-in 900 --role cartographer')
        self.assertEqual(nxt['commands'][-1], "or accept the failed attempt as it is: mapgen accept 900 cartographer "
                                              "--by WHO --why '...'")
        N.mark_pending(self.b, 'surveyor', 'runner', 'x')                   # no run of its own: still open
        N.status(self.b, 'cartographer')
        self.assertEqual(R.next_step(self.b)['step'], 'decide')
        N.record_run(self.b, 'cartographer', 'agent-out')                   # a rerun passed
        self.assertIsNone(R.open_failure(self.b, 'cartographer'))
        self.assertEqual(R.next_step(self.b)['step'], 'decorator')

    def test_the_cap(self):
        for n in range(1, 5):
            R.fail(self.b, 'decorator', [f'labels: error {n}'], 'refused')
            self.assertEqual(R.reruns_left(self.b, 'decorator'), 4 - n)
        nxt = R.next_step(self.b)
        self.assertFalse([c for c in nxt['commands'] if c.startswith('rerun')])
        self.assertIn('no rerun left: 3 extra runs used in review loop 1', nxt['commands'][-1])
        self.assertIn('mapgen reruns 900 --cap N --by OWNER', nxt['commands'][-1])
        with self.assertRaises(SystemExit) as e:
            R.may_rerun(self.b, 'decorator')
        self.assertIn('accept it', str(e.exception))
        R.may_rerun(self.b, 'cartographer')                                 # another stage has its own count
        R.set_cap(self.b, 4, 'Akaden')
        self.assertEqual(R.reruns_left(self.b, 'decorator'), 1)
        R.may_rerun(self.b, 'decorator')
        R.start(self.b, 'runner', 'x')
        R.take(self.b, [], {})
        self.assertEqual(R.loop_number(self.b), 2)                          # a new loop counts afresh
        self.assertEqual(R.reruns_left(self.b, 'decorator'), 4)
        self.assertEqual(R.problems(self.b), [])

    def test_a_failed_compose(self):
        self.composed_and_checked()
        R.fail(self.b, 'compose', ['drawing.svg: not a valid drawing'], 'compose failed')
        nxt = R.next_step(self.b)
        self.assertEqual((nxt['step'], nxt['stage']), ('decide', 'compose'))
        self.assertFalse([c for c in nxt['commands'] if 'mapgen accept' in c])
        with self.assertRaises(SystemExit):
            R.accept(self.b, 'compose', 'coordinator', 'x')
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:          # the cartographer ran again
            fh.write('{"new": 1}\n')
        self.assertIsNone(R.open_failure(self.b, 'compose'))


    def test_a_failed_cover_goes_to_the_surveyor(self):
        """The cover check is the one role check left (2026-12-19); its failure is the surveyor's to rerun."""
        R.fail(self.b, 'surveyor', ['cover: 2 floor islands show no texture'], 'extract cover failed')
        nxt = R.next_step(self.b)
        self.assertEqual((nxt['step'], nxt['stage']), ('decide', 'surveyor'))
        self.assertTrue(nxt['feedback']['surveyor'].startswith('extract cover failed on your last trim: cover: 2'))

    def test_a_failed_compose_goes_to_the_role_whose_file_it_could_not_read(self):
        self.composed_and_checked()
        R.fail(self.b, 'compose', ['decor.svg: not a valid decor file', 'drawing.svg: not a valid drawing'],
               'compose failed')
        nxt = R.next_step(self.b)
        self.assertEqual(sorted(nxt['feedback']), ['cartographer', 'decorator'])
        self.assertTrue(nxt['feedback']['decorator'].startswith('compose failed: decor.svg'))
        self.assertEqual(R.CHECKS, {'cover': 'surveyor'})
        self.assertEqual(R.AFTER, ('compose',))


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

    def write_out(self, findings, report):
        with open(self.path('out', 'findings.json'), 'w') as fh:
            json.dump(findings, fh)
        with open(self.path('out', 'review.md'), 'w') as fh:
            fh.write(report)

    def reviewed(self):
        """Stand in for a review taken: run.json's run ends, and the loop has had a review."""
        session.update_run(self.b, 'reviewer', end='then')
        p = mock.patch('tools.mapgen.sandbox.first_review', return_value=False)
        p.start()
        self.addCleanup(p.stop)

    def test_an_edit_during_a_review_keeps_what_changed(self):
        """Second review of #58, 2: until the review is taken a refresh compares with the last one taken, and leaves
        the reviewer's out/ alone."""
        self.write_out([finding('cartographer', 'high', 'B-2')], '## Notes\n- street: followed\n')
        sandbox.take_out(self.b, self.repo.root, role='reviewer')
        with open(self.path('map.svg')) as fh:
            seen = fh.read()
        time.sleep(1.1)                                                    # run.json's times are in seconds
        session.start_run(self.b, 'cartographer', None, end='then')
        for step in ('cartographer', 'decorator', 'compose'):
            R.step_done(self.b, step)

        def put(name, text):
            with open(os.path.join(self.b.zone, name), 'w') as fh:
                fh.write(text)
        put('map.svg', MAP.replace('d="M20,20 L220,20"', 'd="M20,60 L220,60"'))
        sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
        self.write_out([], '## mine\n')
        put('labels.json', json.dumps({'units': 'px', 'labels': []}))      # a person, during review 2
        for _ in range(2):
            sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
            with open(self.path('previous', 'map.svg')) as fh:
                self.assertEqual(fh.read(), seen)
            with open(self.path('START.md')) as fh:
                start = fh.read()
            self.assertIn('Roles that reran: cartographer.', start)
            self.assertRegex(start, r'Inputs changed: [^\n]*labels\.json, map\.svg')
            self.assertIn('your out/ is as you left it', start)
            with open(self.path('out', 'review.md')) as fh:
                self.assertEqual(fh.read(), '## mine\n')
        self.assertTrue(sandbox.changed_cells(self.path('previous', 'map.svg'), self.path('map.svg')))

    def test_files(self):
        self.assertTrue(self.folder.endswith('review-in'))
        man = sandbox.read_manifest(self.folder)
        for rel in ('skill/SKILL.md', 'skill/reviewing.md', 'skill/cells.py', 'ximap.py', 'svgq.py', 'svgreach.py',
                    'measure.py', 'style/style-sheet.md',
                    'rules/cartographer/drawing.md', 'rules/decorator/decorating.md', 'rules/decorator/labels.md',
                    'rules/surveyor/trimming.md', 'map.svg', 'roles.svg', 'drawing.svg', 'decor.svg', 'labels.json',
                    'cartographer.notes.json', 'round.json', 'brief.md', 'frame.json', 'features.geojson',
                    'exits.json', 'heightmap.L0.webp', 'texturemap.L0.webp', 'gamemap.webp', 'style/tokens.css',
                    'style/stencils/door.svg'):
            self.assertIn(rel, man, rel)
        self.assertTrue(man['rules/cartographer/drawing.md']['blob'])
        for name in ('gallery/gallery.json', 'walkable.geojson', 'edges.geojson', 'floor.geojson',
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
        with open(self.path('cartographer.notes.json')) as fh:
            self.assertIn('box 20 20 220 120 in map units (box 80 80 880 480 px), the gate at (500,400) px.',
                          json.load(fh)['notes'][0]['text'])               # as written, map units glossed in px
        with open(self.path('round.json')) as fh:
            rd = json.load(fh)
        self.assertEqual((rd['loop'], rd['review'], rd['of'], rd['new_notes']), (1, 1, 8, ['cartographer:street']))
        self.assertEqual(rd['sends_back'], ['critical', 'high', 'med'])
        self.assertEqual(R.record(self.b)['loops'][0]['why'], 'after the decorator')

    def test_previous_review_kept_for_diff(self):
        """SPEC 28, tooling plan B.2: refreshed, the sandbox keeps what the last review saw in previous/ (and
        previous/r1/), and `svgq diff` compares it."""
        self.assertEqual(os.listdir(self.path('previous')), [])
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:
            fh.write(TS.PX_DRAWING.replace('L880,480 L80,480 L80,320', 'L880,480 L80,480'))
        self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
        for rel in (('previous', 'drawing.svg'), ('previous', 'r1', 'drawing.svg')):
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
        """The reviewer gets walls.svg; a note a person adds mid-loop is in the next round.json."""
        with open(os.path.join(self.path('round.json'))) as fh:
            self.assertEqual(json.load(fh)['new_notes'], ['cartographer:street'])
        self.write_out([finding('cartographer', 'high', 'B-2')], '## Notes\n- street: followed\n')
        sandbox.take_out(self.b, self.repo.root, role='reviewer')
        for step in ('cartographer', 'decorator', 'compose'):
            R.step_done(self.b, step)
        N.add_note(self.b, 'decorator', {'id': 'westgate', 'by': 'Akaden', 'kind': 'note', 'why': 'mid-loop',
                                         'text': 'The Westgate label crosses the terrace line.'})
        self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
        with open(self.path('round.json')) as fh:
            rd = json.load(fh)
        self.assertEqual((rd['review'], rd['new_notes']), (2, ['decorator:westgate']))   # not its own fix note
        self.assertTrue(os.path.exists(self.path('previous', 'r1', 'out', 'findings.json')))
        self.assertFalse(os.path.exists(self.path('out', 'findings.json')))             # each review writes its own
        self.assertIn('Notes changed: decorator:westgate', open(self.path('START.md')).read())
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
        self.write_out([finding('cartographer', 'high', 'B-2'), finding('decorator', 'low', 'C-3')], 'no notes named')
        with self.assertRaises(SystemExit) as e:                           # the note it was asked about
            sandbox.take_out(self.b, self.repo.root, role='reviewer')
        self.assertIn('cartographer:street', str(e.exception))
        self.write_out([finding('cartographer', 'high', 'B-2'), finding('decorator', 'low', 'C-3')],
                       '## Notes\n- street: followed\n')
        wrote = sandbox.take_out(self.b, self.repo.root, role='reviewer')
        self.assertEqual(wrote, ['cartographer.notes.json', 'decorator.notes.json'])
        self.assertEqual([n['id'] for n in N.notes(self.b, 'decorator')], ['review-1-1-02'])
        self.assertTrue(os.path.exists(os.path.join(self.b.review, 'loop-1-review-1.md')))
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

    def test_out_refuses_a_review_of_an_older_map(self):
        self.write_out([], 'street: followed')
        with open(os.path.join(self.b.zone, 'labels.json'), 'w') as fh:
            json.dump({'units': 'px', 'labels': []}, fh)
        with self.assertRaises(SystemExit) as e:
            sandbox.take_out(self.b, self.repo.root, role='reviewer')
        self.assertIn('labels.json changed', str(e.exception))

    def test_out_checks_the_sandbox(self):
        self.write_out([], 'street: followed')
        with open(self.path('walkable.geojson'), 'w') as fh:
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
            self.assertIn('next: review (review loop 1, review 1 of 8)', out.getvalue())
            self.write_out([], 'street: followed')
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                cli.main(['agent-out', TC.KEY, '--role', 'reviewer'])
                cli.main(['stale', TC.KEY])
            self.assertIn('next: done', out.getvalue())
            self.assertIn('reviewer: loop 1, 1 of 8 reviews, completed: no findings', out.getvalue())
            N.add_note(self.b, 'reviewer', {'id': 'stairs', 'by': 'Spalose', 'kind': 'note', 'why': 'before the PR',
                                            'text': 'Look at the stairs.'})
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                cli.main(['review', TC.KEY, '--by', 'Spalose'])
            self.assertIn('review loop 2 started; notes to check first: reviewer:stairs', out.getvalue())
            self.assertIn('next: review (review loop 2, review 1 of 8)', out.getvalue())
        finally:
            os.chdir(cwd)

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    def test_pictures(self):
        """ximap's `roles` and `map` work in the reviewer's sandbox, and cells.py cuts a folder per drawn cell."""
        r = subprocess.run([sys.executable, self.path('ximap.py'), 'crop', '900', '1', 'A-1', 'B-2', '--maps',
                            'map,roles'], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse(os.path.exists(self.path('walls.svg')))           # this map's replay has none yet
        r = subprocess.run([sys.executable, self.path('skill', 'cells.py'), '--cells', 'A-1'], capture_output=True,
                           text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertNotIn('not available', r.stderr)     # without walls.svg the ids say nothing per cell
        got = sorted(os.listdir(self.path('views', 'cells', 'A-1')))
        for name in ('map.webp', 'roles.webp', 'height.L0.webp', 'texture.L0.webp', 'original.webp', 'sheet.webp'):
            self.assertIn(name, got)
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    def test_agent_in_cuts_the_cells_and_reuses_what_did_not_change(self):
        """SPEC 29, tooling plan B.2: mg cuts every drawn cell for the first review; after a refresh only the cells
        whose map changed and their neighbours, each with before.webp of the map the last review saw, the height,
        texture and original pictures copied from the run folder's cells-cache/."""
        line, cut = sandbox.cut_cells(self.b, self.folder, workers=2)
        self.assertRegex(line, r'^\d+ cells in .* 2 workers, 0 pictures from the cache\)')
        self.assertEqual(cut, 'all')
        cells = sorted(n for n in os.listdir(self.path('views', 'cells'))
                       if os.path.isdir(self.path('views', 'cells', n)))      # beside them index.json (cells.py next)
        self.assertTrue(cells)
        with open(self.path('views', 'cells', 'index.json')) as fh:
            self.assertEqual(sorted(json.load(fh)['drawn']), cells)
        self.assertIn('sheet.webp', os.listdir(self.path('views', 'cells', cells[0])))
        cache = os.path.join(self.b.root, sandbox.CELLS_CACHE)
        kept = sorted(os.listdir(cache))
        self.assertEqual(len(kept), 2 * 3 * len(cells))                # height.L0, texture.L0, original per cell, each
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
        drawn = [c for c in cut if c in cells]
        self.assertIn(f'{3 * len(drawn)} pictures from the cache', line)
        for c in drawn:
            self.assertTrue(os.path.exists(self.path('views', 'cells', c, 'before.webp')), c)
        with open(os.path.join(self.b.zone, 'map.svg'), 'w') as fh:        # a person's edit in the same review
            fh.write(MAP.replace('d="M20,20 L220,20"', 'd="M20,60 L220,64"'))
        self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='reviewer')
        line, again = sandbox.cut_cells(self.b, self.folder, workers=1)
        self.assertIn('B-2', again)
        self.assertNotIn('every cell again', line)
        self.assertTrue(os.path.exists(self.path('views', 'cells', 'B-2', 'before.webp')))
        self.assertEqual(sorted(os.listdir(cache)), kept)
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])
        with open(os.path.join(self.b.root, 'log.txt')) as fh:
            self.assertIn(' cells ', fh.read())

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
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
        self.assertIn('M-13', cut)
        self.assertNotIn('A-1', cut)
        self.assertNotIn('M-13', there())
        self.assertEqual(sorted(index()['drawn']), there())
        self.assertIn('A-1', there())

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
        self.assertEqual(review_of(same), ('no cell to cut again: the cell pictures stand', []))
        self.reviewed()
        self.assertEqual(review_of(same), ('no cell to cut again: the cell pictures stand', []))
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
