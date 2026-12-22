"""The findings file (findings.py, tooling plan section C): schema round-trip, the reviewer's delta merge, ids never
reused, role replies and the loop-end rule. Made-up maps only."""
import contextlib
import io
import json
import os
import subprocess
import tempfile
import unittest
from unittest import mock

from tools.mapgen import cli, findings as F, notes as N, review as R
from tools.mapgen.bundle import Bundle
from tools.mapgen.sandbox import TRACES


def new(agent='cartographer', severity='med', cell='H-9/b3', category='missing', text='The wall is left out.',
        **kw):
    return {'agent': agent, 'cell': cell, 'severity': severity, 'category': category, 'text': text, **kw}


def delta(new_=(), changes=(), **kw):
    return {'format': F.DELTA_FORMAT, 'new': list(new_), 'changes': list(changes), **kw}


def merge(*args):
    return F.merge_delta(*args).report


class Schema(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.b = Bundle('900', repo=self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_empty_when_missing(self):
        doc = F.load(self.b)
        self.assertEqual(doc, F.new('900/0'))
        self.assertEqual(F.problems(doc), [])

    def test_round_trip(self):
        doc = F.new('900')
        F.merge_delta(doc, delta([new(ids=['wall-t3f9a.2'], title='West wall missing'),
                                  new(agent='data', cell=None, severity='low', category='wrong',
                                      text='The game map is shifted.')],
                                 reviewed={'drawing.svg': 'abc'}, coverage={'drawn': 46, 'opened': ['H-9']},
                                 notes={'cartographer:westgate': 'followed'}),
                      loop=1, rnd=1, at='2026-12-19T20:41Z')
        F.add_replies(doc, 'cartographer', [{'id': 'F001', 'reply': 'fixed', 'text': 'drew it', 'changed': ['w1']}],
                      1, 1)
        F.person(doc, 'F002', 'Akaden', 'Known, leave it.', status='accepted', at='2026-12-19T21:00Z')
        F.save(self.b, doc)
        with open(F.path(self.b), encoding='utf-8') as fh:
            raw = fh.read()
        self.assertEqual(raw, F.text(doc))
        back = F.load(self.b)
        self.assertEqual(back, doc)
        self.assertEqual(F.text(back), raw)                                   # byte-stable
        self.assertEqual(json.loads(raw)['format'], 'remapster-findings/1')
        f1 = back['findings'][0]
        self.assertEqual((f1['id'], f1['box'], f1['ids'], f1['title'], f1['loop'], f1['raised']),
                         ('F001', [992, 1152, 1024, 1184], ['wall-t3f9a.2'], 'West wall missing', 1, 1))
        self.assertEqual(back['findings'][1]['title'], 'The game map is shifted.')       # from the text
        self.assertNotIn('cell', back['findings'][1])
        self.assertEqual(back['rounds'][0]['coverage'], {'drawn': 46, 'opened': ['H-9']})

    def test_broken_files_are_refused(self):
        doc = F.new('900')
        F.merge_delta(doc, delta([new()]), 1, 1)
        for breaks in (lambda d: d.update(format='x'),
                       lambda d: d.update(next_id=1),                                  # F001 not below it
                       lambda d: d['findings'].append(dict(d['findings'][0])),         # twice
                       lambda d: d['findings'][0].update(id='X1'),
                       lambda d: d['findings'][0].update(status='closed'),
                       lambda d: d['findings'][0].update(severity='medium'),
                       lambda d: d['findings'][0].update(title=''),
                       lambda d: d['findings'][0].update(history=[]),
                       lambda d: d['findings'][0]['history'].append({'by': 'decorator', 'reply': 'done'})):
            bad = json.loads(json.dumps(doc))
            breaks(bad)
            self.assertTrue(F.problems(bad), msg=str(bad))
            with self.assertRaises(SystemExit):
                F.save(self.b, bad)
        os.makedirs(self.b.zone, exist_ok=True)
        with open(F.path(self.b), 'w', encoding='utf-8') as fh:
            json.dump({**doc, 'next_id': 0}, fh)
        with self.assertRaises(SystemExit):
            F.load(self.b)


class Merge(unittest.TestCase):
    def test_new_findings_and_changes(self):
        doc = F.new('900')
        rep = merge(doc, delta([new(severity='low'), new(agent='decorator', cell='G-5/d3', severity='high',
                                                                 box=[1100, 610, 1180, 650])]), 1, 1)
        self.assertEqual(rep, [])
        self.assertEqual([f['id'] for f in doc['findings']], ['F001', 'F002'])
        self.assertEqual(doc['findings'][1]['box'], [1100, 610, 1180, 650])          # its own box kept
        self.assertEqual(doc['next_id'], 3)
        self.assertEqual(doc['rounds'][0]['summary'], '2 new (1 high, 1 low); open med+: 1')
        rep = merge(doc, delta(changes=[
            {'id': 'F002', 'status': 'fixed', 'why': 'the label moved'},
            {'id': 'F001', 'severity': 'med', 'text': 'The west wall is left out.', 'why': 'worse than I thought'},
        ], summary='one fixed'), 1, 2)
        self.assertEqual(rep, [])
        f1, f2 = doc['findings']
        self.assertEqual((f2['status'], f2['history'][-1]),
                         ('fixed', {'loop': 1, 'round': 2, 'by': 'reviewer', 'status': 'fixed',
                                    'text': 'the label moved'}))
        self.assertEqual((f1['severity'], f1['text'], f1['status']), ('med', 'The west wall is left out.', 'open'))
        self.assertEqual(f1['history'][-1]['set'], {'severity': ['low', 'med'],
                                                    'text': ['The wall is left out.', 'The west wall is left out.']})
        self.assertEqual(doc['rounds'][1]['summary'], 'one fixed')
        self.assertEqual(len(f1['history']), 2)                                       # raised + one change

    def test_a_comment_keeps_the_status(self):
        doc = F.new('900')
        F.merge_delta(doc, delta([new()]), 1, 1)
        F.merge_delta(doc, delta(changes=[{'id': 'F001', 'why': 'still missing'}]), 1, 2)
        h = doc['findings'][0]['history'][-1]
        self.assertEqual((h['status'], h['text'], 'set' in h), ('open', 'still missing', False))

    def test_bad_entries_are_skipped_and_reported(self):
        doc = F.new('900')
        F.merge_delta(doc, delta([new()]), 1, 1)
        rep = merge(doc, delta(
            [new(cell='Z-1'), new(severity='medium'), new(agent='reviewer'), new(text=''),
             new(text="As on Spalose's map."), new(box=[0, 0, 3000, 10]), 'x', new()],
            [{'id': 'F099', 'why': 'x'}, {'id': 'F001', 'status': 'fixed'}, {'id': 'F001', 'status': 'closed',
                                                                             'why': 'x'}]), 1, 2)
        self.assertEqual([f['id'] for f in doc['findings']], ['F001', 'F002', 'F003'])   # the good one and the bad box
        self.assertEqual(len(rep), 12, rep)                                           # + F001 not revisited
        self.assertTrue(any('F099' in r for r in rep))
        self.assertTrue(any('no why' in r for r in rep))
        self.assertEqual(doc['findings'][0]['status'], 'open')
        self.assertEqual(F.problems(doc), [])

    def test_a_change_is_checked_as_it_would_leave_the_finding(self):
        """A data finding has no cell; moving it to a role without one would break the file, so it is skipped."""
        doc = F.new('900')
        F.merge_delta(doc, delta([new(agent='data', cell=None)]), 1, 1)
        rep = merge(doc, delta(changes=[{'id': 'F001', 'agent': 'cartographer', 'why': 'it is the drawing'}]),
                            1, 2)
        self.assertEqual(len(rep), 1, rep)
        self.assertIn('change 1 (F001)', rep[0])
        self.assertEqual((doc['findings'][0]['agent'], len(doc['findings'][0]['history'])), ('data', 1))
        self.assertEqual(F.problems(doc), [])
        rep = merge(doc, delta(changes=[{'id': 'F001', 'agent': 'cartographer', 'cell': 'H-9',
                                                 'why': 'it is the drawing'}]), 1, 3)
        self.assertEqual(rep, [])
        f = doc['findings'][0]
        self.assertEqual((f['agent'], f['cell'], f['box']), ('cartographer', 'H-9', [960, 1088, 1088, 1216]))
        self.assertEqual(F.problems(doc), [])

    def test_the_leak_check_is_only_for_new_text(self):
        """A committed file stays readable if the art check grows stricter; only what is written now is checked."""
        doc = F.new('900')
        F.merge_delta(doc, delta([new()]), 1, 1)
        doc['findings'][0]['text'] = "As on Spalose's map."                       # as if the check grew later
        self.assertEqual(F.problems(doc), [])
        rep = merge(doc, delta(changes=[{'id': 'F001', 'why': 'still missing'}]), 1, 2)
        self.assertEqual(rep, [])
        rep = merge(doc, delta(changes=[{'id': 'F001', 'title': "Spalose's wall", 'why': 'renamed'}]), 1, 3)
        self.assertTrue(rep and 'skipped' in rep[0], rep)

    def test_a_round_merges_once(self):
        doc = F.new('900')
        F.merge_delta(doc, delta([new()]), 1, 1)
        with self.assertRaises(SystemExit):
            F.merge_delta(doc, delta([new()]), 1, 1)
        F.merge_delta(doc, delta([new()]), 2, 1)                                     # a new loop's round 1
        with self.assertRaises(SystemExit):
            F.merge_delta(doc, {'format': 'something/else'}, 2, 2)

    def test_reports_open_findings_not_revisited(self):
        doc = F.new('900')
        F.merge_delta(doc, delta([new(), new(cell='A-1'), new(agent='data', cell=None)]), 1, 1)
        rep = merge(doc, delta(changes=[{'id': 'F001', 'why': 'still there'}]), 1, 2)
        self.assertEqual(rep, ['open findings you gave no word on this round: F002'])  # data ones not asked

    def test_new_finding_on_a_fixed_one_is_flagged(self):
        doc = F.new('900')
        F.merge_delta(doc, delta([new()]), 1, 1)
        F.merge_delta(doc, delta(changes=[{'id': 'F001', 'status': 'fixed', 'why': 'drawn'}]), 1, 2)
        rep = merge(doc, delta([new(text='Again no wall.')]), 1, 3)
        self.assertTrue(any(r.startswith('F002 lies on F001') for r in rep), rep)
        self.assertIn('it is a duplicate', ' '.join(rep))
        self.assertIn('why "duplicate of F001"', ' '.join(rep))
        self.assertEqual(len(doc['findings']), 2)                                     # taken all the same

    def test_a_finding_of_an_earlier_run_is_no_twin(self):
        """230's review 2 was asked to withdraw F028 for F006, fixed in an earlier run: a new drawing, no duplicate."""
        doc = F.new('900')
        F.merge_delta(doc, delta([new()]), 1, 1)
        F.merge_delta(doc, delta(changes=[{'id': 'F001', 'status': 'fixed', 'why': 'drawn'}]), 1, 2)
        F.withdraw_open(doc, 'fresh', 'a fresh start')
        rep = merge(doc, delta([new(text='Again no wall.')]), 2, 1)
        self.assertFalse([r for r in rep if 'lies on' in r], rep)

    def test_repeat_reopens_the_same_id(self):
        doc = F.new('900')
        F.merge_delta(doc, delta([new()]), 1, 1)
        F.merge_delta(doc, delta(changes=[{'id': 'F001', 'status': 'fixed', 'why': 'drawn'}]), 1, 2)
        F.merge_delta(doc, delta(changes=[{'id': 'F001', 'status': 'open', 'why': 'gone again'}]), 1, 3)
        self.assertEqual([f['id'] for f in doc['findings']], ['F001'])
        self.assertEqual([h.get('status') for h in doc['findings'][0]['history']], ['open', 'fixed', 'open'])


class Ids(unittest.TestCase):
    def test_never_reused(self):
        doc = F.new('900')
        F.merge_delta(doc, delta([new(), new()]), 1, 1)
        F.merge_delta(doc, delta(changes=[{'id': 'F002', 'status': 'withdrawn', 'why': 'my mistake'}]), 1, 2)
        self.assertEqual(F.withdraw_open(doc, 'owner', 'fresh run'), ['F001'])      # mg fresh
        doc['findings'] = [f for f in doc['findings'] if f['id'] != 'F002']         # even a removed one
        F.merge_delta(doc, delta([new()]), 2, 1)
        self.assertEqual([f['id'] for f in doc['findings']], ['F001', 'F003'])
        self.assertEqual(doc['next_id'], 4)

    def test_next_id_moves_past_ids_in_the_file(self):
        doc = F.new('900')
        doc['findings'].append({'id': 'F041'})                                       # a hand edit
        self.assertEqual(F.take_id(doc), 'F042')
        self.assertEqual(F.take_id(doc), 'F043')
        doc = {**F.new('900'), 'next_id': 999}
        self.assertEqual((F.take_id(doc), F.take_id(doc)), ('F999', 'F1000'))
        self.assertEqual(F.number('F1000'), 1000)


class LoopEnd(unittest.TestCase):
    """A review with no open med+ finding for a role ends the loop; role replies never close a finding."""
    def setUp(self):
        self.doc = F.new('900')
        F.merge_delta(self.doc, delta([new(agent='decorator', severity='med'),
                                       new(agent='cartographer', severity='low', cell='B-2'),
                                       new(agent='data', cell=None, severity='critical'),
                                       new(agent='compose', cell='C-3', severity='high')]), 1, 1)

    def test_data_and_compose_never_hold_the_loop(self):
        self.assertEqual([f['id'] for f in F.open_medplus(self.doc)], ['F001'])
        self.assertFalse(F.loop_done(self.doc))
        self.assertEqual(F.route(self.doc), ['cartographer', 'decorator'])          # from the earliest, lows count

    def test_role_replies_do_not_close(self):
        for reply in F.REPLIES:
            rep = F.add_replies(self.doc, 'decorator', [{'id': 'F001', 'reply': reply, 'text': 'done'}], 1, 1)
            self.assertEqual(rep, [])
            self.assertEqual(self.doc['findings'][0]['status'], 'open')
            self.assertFalse(F.loop_done(self.doc))
        self.assertEqual([h.get('reply') for h in self.doc['findings'][0]['history']], [None, *F.REPLIES])

    def test_reviewer_closes_and_the_loop_ends(self):
        F.add_replies(self.doc, 'decorator', [{'id': 'F001', 'reply': 'fixed', 'text': 'moved it'}], 1, 1)
        F.merge_delta(self.doc, delta(changes=[{'id': 'F001', 'status': 'fixed', 'why': 'looks right now'}]), 1, 2)
        self.assertTrue(F.loop_done(self.doc))
        self.assertEqual(F.route(self.doc), [])
        self.assertEqual([f['id'] for f in F.open_for(self.doc, 'cartographer')], ['F002'])  # the low stays open

    def test_new_medplus_keeps_it_going_and_accepted_ends_it(self):
        F.merge_delta(self.doc, delta([new(agent='surveyor', severity='high', cell='D-4')],
                                      [{'id': 'F001', 'status': 'accepted', 'why': 'it is fine'}]), 1, 2)
        self.assertEqual(F.route(self.doc), ['surveyor', 'cartographer', 'decorator'])
        F.person(self.doc, 'F005', 'Akaden', 'Not worth it.', severity='low')
        self.assertTrue(F.loop_done(self.doc))
        self.assertEqual(self.doc['findings'][4]['history'][-1]['set'], {'severity': ['high', 'low']})

    def test_a_person_settles_it(self):
        F.person(self.doc, 'F001', 'Akaden', 'Fine as it is.', status='accepted')
        self.assertTrue(F.loop_done(self.doc))
        for bad in (dict(fid='F404'), dict(status='closed'), dict(severity='medium'), dict(text=' ')):
            args = {'fid': 'F001', 'by': 'Akaden', 'text': 'x', **bad}
            with self.assertRaises(SystemExit, msg=str(bad)):
                F.person(self.doc, **args)

    def test_replies_report_what_is_missing(self):
        rep = F.add_replies(self.doc, 'cartographer', [{'id': 'F001', 'reply': 'question', 'text': 'mine?'},
                                                       {'id': 'F404', 'reply': 'fixed'},
                                                       {'id': 'F002', 'reply': 'done'}], 1, 1)
        self.assertEqual(len(rep), 4, rep)                       # not yours, unknown, bad reply, F002 unanswered
        self.assertTrue(rep[-1].endswith('F002'))
        self.assertEqual(F.add_replies(self.doc, 'cartographer', 'nope', 1, 1)[0][:8], 'replies:')


class Commands(unittest.TestCase):
    """`mapgen findings`, and the migration of the reviews of before 2026-12-19 on 246 as it was committed."""
    OLD = 'b5aecf4'

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.b = Bundle('246', repo=self.tmp.name)
        self.addCleanup(self.tmp.cleanup)
        p = mock.patch('tools.mapgen.cli.Bundle', side_effect=lambda m: Bundle(m, repo=self.tmp.name))
        p.start()
        self.addCleanup(p.stop)
        p = mock.patch('tools.mapgen.cli.write_readme')
        p.start()
        self.addCleanup(p.stop)

    def mg(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(cli.main(['findings', *args]), 0)
        return out.getvalue()

    def test_list_reply_render(self):
        doc = F.new('246')
        F.merge_delta(doc, delta([new(), new(agent='decorator', cell='B-2')]), 1, 1)
        F.save(self.b, doc)
        self.assertEqual(json.loads(self.mg('list', '246', '--agent', 'decorator', '--open'))['id'], 'F002')
        self.assertEqual(json.loads(self.mg('list', '246', '--cell', 'B-2'))['id'], 'F002')
        said = self.mg('reply', '246', 'F002', '--by', 'Akaden', '--text', 'Fine as it is.', '--status', 'accepted')
        self.assertIn("F002 (med, for the decorator, accepted): Akaden's word added", said)
        f = F.load(self.b)['findings'][1]
        self.assertEqual((f['status'], f['history'][-1]['by']), ('accepted', 'Akaden'))
        self.assertEqual(F.replies_since(F.load(self.b)), ['F002'])
        for p in self.mg('render', '246').split():
            with open(p) as fh:
                self.assertIn('F00', fh.read())
        with contextlib.redirect_stderr(io.StringIO()):
            for bad in (('list',), ('reply', '246'), ('list', '246', 'F001'), ('list', '246', '--cell', 'Z-9'), ()):
                with self.assertRaises(SystemExit):
                    cli.main(['findings', *bad])

    def old_map(self):
        root = os.path.join(os.path.dirname(__file__), '..', '..', '..')
        git = lambda *a: subprocess.run(['git', '-C', root, *a], capture_output=True, text=True, encoding='utf-8')
        names = git('ls-tree', '--name-only', self.OLD, 'zones/246/map1/').stdout.split()
        if not names:
            self.skipTest(f'{self.OLD} is not in this clone')
        os.makedirs(self.b.zone)
        for n in names:
            if n.endswith(('.json', '.geojson')) and 'heightmap' not in n:
                with open(os.path.join(self.b.zone, os.path.basename(n)), 'w', encoding='utf-8') as fh:
                    fh.write(git('show', f'{self.OLD}:{n}').stdout)

    def test_migrate(self):
        """Every old id has a new one; repeats share one; the machine's notes are gone; nothing else moved, and what
        comes next on the map is the same."""
        self.old_map()
        old = {f['id']: f for lp in R.record(self.b)['loops'] for x in lp['rounds'] for f in x['findings']}
        fixes = [n['id'] for n in N.notes(self.b) if n['kind'] == 'fix']
        left = {r: [f for f in N.handoff(self.b, r) if not f['id'].startswith('review-')] for r in N.ROLES}
        state = lambda: ([R.role_done(self.b, r) for r in R.AGENTS], N.stale(self.b), R.notes_only(self.b),
                         R.summary(self.b).split(',')[0])
        before = state()
        self.assertTrue(N.problems(self.b))                                # says to migrate
        self.assertIn('18 old ids are now 15 findings', self.mg('migrate', '246'))
        doc = F.load(self.b)
        table = doc['migrated']
        self.assertEqual(set(table), set(old))
        self.assertLessEqual(set(fixes), set(table))
        self.assertEqual(table['review-1-3-02'], table['review-1-1-07'])   # "This repeats review-1-2-05 and review-1-1-07"
        for i, f in old.items():
            self.assertEqual(F.find(doc, table[i])['agent'], f['agent'])
        for f in R.record(self.b)['loops'][0]['rounds'][-1]['findings']:
            self.assertEqual(F.find(doc, f['id'])['status'], 'open')       # nobody reviewed their fixes
            self.assertEqual(F.find(doc, f['id'])['text'], next(
                old[i]['description'] for i in reversed(list(table)) if table[i] == f['id']))
        said = F.find(doc, table['review-1-3-03'])['history'][-1]
        self.assertEqual((said['by'], said['round'], 'reply' in said), ('cartographer', 3, False))
        self.assertEqual([n for n in N.notes(self.b) if n['kind'] == 'fix'], [])
        self.assertEqual({r: N.handoff(self.b, r) for r in N.ROLES}, left)
        self.assertEqual(state(), before)
        self.assertEqual(N.problems(self.b), [])
        self.assertIn('nothing to migrate', self.mg('migrate', '246'))

    def test_migrate_reopens_every_finding_a_text_repeats(self):
        from tools.mapgen import findings_migrate as M
        doc = F.new('246')
        new = {'agent': 'decorator', 'severity': 'med', 'category': 'missing', 'text': 'x'}
        F.merge_delta(doc, {'new': [{**new, 'cell': c} for c in ('H-9', 'I-9', 'J-9')]}, 1, 1)
        table = {'review-1-1-01': 'F001', 'review-1-1-02': 'F002', 'review-1-1-03': 'F003'}
        listed = [{'agent': 'decorator', 'cell': 'H-9', 'severity': 'med', 'category': 'missing',
                   'description': 'This repeats review-1-1-01 and review-1-1-02, still not done.'}]
        delta, goes_on = M._delta(doc, table, listed)
        self.assertEqual(goes_on, ['F001'])
        F.merge_delta(doc, delta, 1, 2)
        self.assertEqual([f['status'] for f in doc['findings']], ['open', 'open', 'fixed'])
        self.assertIn('still not done', doc['findings'][1]['history'][-1]['text'])

    def test_migrate_loses_no_note(self):
        """A `fix` note of no recorded review has no new id: nothing is written."""
        self.old_map()
        p = N.notes_path(self.b, 'decorator')
        with open(p, encoding='utf-8') as fh:
            raw = fh.read().replace('"id": "review-1-1-07"', '"id": "review-9-1-07"')
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(raw)
        with self.assertRaises(SystemExit) as e:
            self.mg('migrate', '246')
        self.assertIn('review-9-1-07: in no review', str(e.exception))
        self.assertFalse(os.path.exists(F.path(self.b)))


class Reading(unittest.TestCase):
    def setUp(self):
        self.doc = F.new('900')
        F.merge_delta(self.doc, delta([new(cell='H-9/b3', severity='low'), new(cell='H-9', severity='high'),
                                       new(agent='decorator', cell='A-1', box=[950, 1100, 970, 1120]),
                                       new(agent='decorator', cell='O-15')]), 1, 1)
        F.merge_delta(self.doc, delta(changes=[{'id': 'F004', 'status': 'fixed', 'why': 'ok'}]), 1, 2)

    def test_select(self):
        ids = lambda fs: [f['id'] for f in fs]
        self.assertEqual(ids(F.select(self.doc)), ['F002', 'F003', 'F004', 'F001'])     # worst first
        self.assertEqual(ids(F.select(self.doc, agent='decorator', open_only=True)), ['F003'])
        self.assertEqual(ids(F.select(self.doc, cell='H-9')), ['F002', 'F003', 'F001'])  # sub-cell and box
        self.assertEqual(ids(F.select(self.doc, cell='H-9/b3')), ['F002', 'F001'])
        self.assertEqual(ids(F.select(self.doc, status='fixed')), ['F004'])
        with self.assertRaises(ValueError):
            F.select(self.doc, cell='Z-9')

    def test_entries_are_verbatim(self):
        lines = F.entries(F.open_for(self.doc, 'cartographer')).splitlines()
        self.assertEqual([json.loads(x)['id'] for x in lines], ['F002', 'F001'])
        self.assertEqual(json.loads(lines[0]), {k: v for k, v in self.doc['findings'][1].items() if k != 'history'})

    def test_render(self):
        md = F.render(self.doc)
        self.assertTrue(md.startswith('# Review of map 900\n'))
        self.assertIn('## Open (1 high, 1 med, 1 low)', md)
        self.assertIn('## Fixed (1 med)', md)
        self.assertIn('### F004: The wall is left out.', md)
        self.assertIn('- loop 1 review 2, reviewer (fixed): ok', md)
        self.assertIn('Open med+ for the roles: 2.', md)
        pr = F.render_pr(self.doc)
        self.assertIn('4 findings, 3 open, 1 fixed, 0 withdrawn, 0 accepted.', pr)
        self.assertIn('Open lows, for the owner:', pr)
        self.assertIn('| F001 | low | cartographer | H-9/b3 |', pr)

    def test_pr_counts_this_run_only(self):
        """The PR's counts are the findings raised since the last mg fresh; the earlier runs' get a line apart."""
        doc = F.new('900')
        F.merge_delta(doc, delta([new(), new(), new()]), 1, 1)
        F.merge_delta(doc, delta(changes=[{'id': 'F001', 'status': 'fixed', 'why': 'ok'},
                                          {'id': 'F002', 'status': 'fixed', 'why': 'ok'}]), 1, 2)
        F.withdraw_open(doc, 'owner', 'fresh run')                                # mg fresh: F003 withdrawn
        F.merge_delta(doc, delta([new()]), 2, 1)                                  # this run's F004
        pr = F.render_pr(doc)
        self.assertIn('1 findings, 1 open, 0 fixed, 0 withdrawn, 0 accepted.', pr)
        self.assertIn('Before the last `mg fresh`, earlier runs: 3 findings, 2 fixed, 1 withdrawn; not counted above.',
                      pr)
        F.merge_delta(doc, delta(changes=[{'id': 'F003', 'status': 'open', 'why': 'still there'}]), 2, 2)
        pr = F.render_pr(doc)                                                     # reopened in this run: this run's
        self.assertIn('2 findings, 2 open, 0 fixed, 0 withdrawn, 0 accepted.', pr)
        self.assertIn('earlier runs: 2 findings, 2 fixed; not counted above.', pr)
        self.assertNotIn('Before the last', F.render_pr(self.doc))               # no fresh: no such line
        md = F.render(doc)                                                        # review.md splits them the same
        self.assertIn('## Open (2 med)', md)
        self.assertNotIn('## Fixed', md)
        self.assertIn('## Earlier runs, before the last `mg fresh` (2 fixed)', md)
        self.assertNotIn('Earlier runs', F.render(self.doc))


BROKEN = 'half \ud83d a face'
LEAKY = "As on Spalose's map."
NAN, DEEP = float('nan'), json.loads('[' * 300 + ']' * 300)

# what a reviewer may write instead of a delta's fields, and a word of the report line it must get (None: no line)
ODD_DELTAS = [
    ({'new': 5}, 'new: want a list'), ({'new': True}, 'new: want a list'), ({'new': new()}, 'new: want a list'),
    ({'new': 'x'}, 'new: want a list'), ({'new': None, 'summary': 'x'}, 'new: missing'), ({'format': None}, None),
    ({'changes': 5}, 'changes: want a list'), ({'changes': True}, 'changes: want a list'),
    ({'changes': {'id': 'F001'}}, 'changes: want a list'), ({'new': [None, 3, []]}, 'new finding 3: not an object'),
    ({'new': [new(cell=['H-9', 'I-5'])]}, 'is no cell'), ({'new': [new(cell={'a': 1})]}, 'is no cell'),
    ({'new': [new(cell=7)]}, 'is no cell'), ({'new': [new(agent=['decorator'])]}, 'agent'),
    ({'new': [new(severity={})]}, 'severity'), ({'new': [new(text=5)]}, 'text'),
    ({'new': [new(title=['a'])]}, 'title'), ({'new': [new(ids='wall')]}, 'ids'), ({'new': [new(ids=[1])]}, 'ids'),
    ({'new': [new(box=[NAN, 0, 5, 5])]}, 'box'), ({'new': [new(box=[False, False, True, True])]}, 'box'),
    ({'new': [new(box='x')]}, 'box'), ({'new': [new(ids=None, title=None, box=None, status=None)]}, None),
    ({'new': [new(text=BROKEN)]}, 'broken character'), ({'new': [new(text=DEEP)]}, 'cannot be kept'),
    ({'new': [new(text='a' * 73 + ' artful wall, and more of it')]}, None),       # cut where it would read as a leak
    ({'changes': [{'id': ['F001'], 'why': 'x'}]}, 'no finding'), ({'changes': [{'id': 1, 'why': 'x'}]}, 'no finding'),
    ({'changes': [{'id': 'F001', 'why': 5}]}, 'no why'), ({'changes': [{'id': 'F001', 'why': BROKEN}]}, 'broken'),
    ({'changes': [{'id': 'F001', 'why': 'x', 'cell': ['A-1']}]}, 'is no cell'),
    ({'changes': [{'id': 'F001', 'why': 'x', 'status': ['open']}]}, 'status'),
    ({'changes': [{'id': 'F001', 'why': 'x', 'status': None, 'ids': None, 'title': None}]}, None),
    ({'changes': [{'id': 'F001', 'why': LEAKY}]}, 'change 1 (F001): why'),
    ({'changes': [{'id': LEAKY, 'why': 'x'}]}, 'no finding'),
    ({'summary': 5}, 'summary'), ({'summary': ['a']}, 'summary'), ({'summary': BROKEN}, 'broken'),
    ({'summary': LEAKY}, 'summary: '), ({'notes': {'cartographer:a': LEAKY}}, 'notes.cartographer:a'),
    ({'notes': {LEAKY: 'x'}}, 'notes: a key'), ({'notes': ['x']}, 'notes: want an object'),
    ({'coverage': {'opened': ['H-9', LEAKY], 'by': LEAKY}}, 'coverage.opened[2]'), ({'coverage': 5}, 'coverage'),
    ({'coverage': {'drawn': NAN, 'deep': DEEP}}, 'coverage.drawn'), ({'reviewed': {'drawing.svg': LEAKY}}, 'reviewed'),
    ({'findings': [new()]}, "unknown (known: "), ({'comment': 'x'}, "field 'comment'"), ({LEAKY: 'x'}, 'field'),
    ({'new': [new(note='x', Text='y')]}, "unknown field 'note', 'Text'"),
    ({'new': [new(severity=' Critical ', agent='Decorator')]}, None), ({'new': [new(box=[0, 0, 3000, 9])]}, 'box'),
    ({'changes': [{'id': 'F001', 'why': 'x', 'stauts': 'fixed'}]}, "unknown field 'stauts'"),
    ({'changes': [{'id': 'F001', 'why': 'x', 'box': [5, 5, 1, 1]}]}, 'taken without it'),
    ({'changes': [{'id': 'F001', 'why': 'x', LEAKY: 'y'}]}, 'unknown field'),
    ({'reviewed': 'all', 'notes': None}, 'reviewed'), ({'notes': {BROKEN: BROKEN}}, 'broken'),
]
# the same for a role's replies, with the `changed` the entry must have (no entry: False)
ODD_REPLIES = [
    (None, None, False), (5, 'want a list', False), ({'id': 'F001'}, 'want a list', False),
    ([5], 'not an object', False), ([{'id': ['F001'], 'reply': 'fixed'}], 'no finding', False),
    ([{'id': 'F001', 'reply': ['fixed']}], 'reply', False),
    ([{'id': 'F001', 'reply': 'fixed', 'text': 5}], 'is not text', None),
    ([{'id': 'F001', 'reply': 'Fixed', 'note': 'moved it'}], "unknown field 'note'", None),
    ([{'id': 'F001', 'reply': 'fixed', 'text': None, 'changed': None}], None, None),
    ([{'id': 'F001', 'reply': 'fixed', 'text': BROKEN}], 'broken', None),
    ([{'id': 'F001', 'reply': 'fixed', 'text': LEAKY}], 'text: ', None),
    ([{'id': 'F001', 'reply': 'fixed', 'changed': 5}], 'changed: want a list', None),
    ([{'id': 'F001', 'reply': 'fixed', 'changed': 'wall'}], 'changed: want a list', None),
    ([{'id': 'F001', 'reply': 'fixed', 'changed': ['w1', 7, LEAKY, BROKEN]}], 'changed', ['w1', 'half \ufffd a face']),
]


class OddOutput(unittest.TestCase):
    """Whatever an agent writes, its round is kept, the file can be saved and read, and nothing leaks."""
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.b = Bundle('900', repo=tmp.name)
        self.doc = F.new('900')
        F.merge_delta(self.doc, delta([new()]), 1, 1)

    def kept(self, doc, report, word):
        F.save(self.b, doc)
        self.assertEqual(F.load(self.b), doc)
        with open(F.path(self.b), encoding='utf-8') as fh:
            for out in [*fh, *report, *F.render(doc).splitlines(), F.render_pr(doc)]:
                self.assertIsNone(TRACES.search(out), out)
        if word:
            self.assertTrue(any(word in x for x in report), report)

    def test_deltas(self):
        good = new(text='A good one.', cell='A-1')
        for odd, word in ODD_DELTAS:
            with self.subTest(odd=str(odd)[:90]):
                doc = json.loads(json.dumps(self.doc))
                odd = dict(odd)
                if isinstance(odd.get('new', []), list):
                    odd['new'] = (odd.get('new') or []) + [good]                  # the rest is still taken
                report = merge(doc, odd, 1, 2)
                self.kept(doc, report, word)
                self.assertEqual(len(doc['rounds']), 2)
                self.assertTrue(doc['rounds'][1]['summary'])
                if isinstance(odd['new'], list):
                    self.assertEqual(doc['findings'][-1]['text'], 'A good one.')
                if word is None:
                    self.assertFalse([x for x in report if 'no word on' not in x], report)

    def test_replies(self):
        for odd, word, changed in ODD_REPLIES:
            with self.subTest(odd=str(odd)[:90]):
                doc = json.loads(json.dumps(self.doc))
                report = F.add_replies(doc, 'cartographer', odd, 1, 1)
                self.kept(doc, report, word)
                h = doc['findings'][0]['history']
                self.assertEqual(len(h), 1 if changed is False else 2)
                if changed is not False:
                    self.assertEqual((h[1]['reply'], h[1].get('changed')), ('fixed', changed))

    def test_a_delta_with_nothing_known_is_refused(self):
        before = json.loads(json.dumps(self.doc))
        for bad in ({}, {'findings': [new(severity='critical')]}, {'New': [new()]}, {'format': F.DELTA_FORMAT},
                    {'new': None, 'changes': None}, {LEAKY: []}, [new()], None):
            with self.subTest(bad=str(bad)[:60]), self.assertRaises(SystemExit) as e:
                F.merge_delta(self.doc, bad, 1, 2)
            self.assertIn('want', str(e.exception))
            self.assertIsNone(TRACES.search(str(e.exception)))
            self.assertEqual(self.doc, before)
        self.assertEqual(merge(self.doc, {'new': []}, 1, 2), ['open findings you gave no word on this round: F001'])

    def test_a_skipped_medplus_holds_the_loop(self):
        """F001 is fixed and nothing is open: only what was skipped can keep the loop going."""
        F.merge_delta(self.doc, delta(changes=[{'id': 'F001', 'status': 'fixed', 'why': 'drawn'}]), 1, 2)
        self.assertTrue(F.loop_done(self.doc))
        ch = lambda **kw: {'new': [], 'changes': [{'id': 'F001', 'why': 'x', **kw}]}
        for odd, held in (
                ({'new': [new(severity='severe')]}, True), ({'new': [new(cell='Z-1')]}, True),
                ({'new': [new(text=LEAKY)]}, True), ({'new': [new(agent='Cartografer')]}, True), ({'new': ['x']}, True),
                ({'new': new()}, True), ({'new': 5}, True), ({'changes': {'id': 'F001'}}, True),
                ({'summary': 'x', 'findings': [new()]}, True), ({'summary': 'x', 'New': [5]}, True),
                (ch(stauts='open'), True), (ch(status='reopen'), True), (ch(status='open', why=None), True),
                (ch(status='open', cell='Z-1'), True), ({'changes': [{'id': 'F099', 'why': 'x'}]}, True),
                ({'new': [new(severity='low', cell='Z-1')]}, False), ({'new': [new(agent='data', text='')]}, False),
                ({'new': new(severity='low')}, True), ({'new': {}}, True), ({'new': None, 'summary': 'x'}, True),
                ({'summary': 'x'}, True), (ch(status='fixed', new=1), False),
                ({'new': [], 'round': 3}, False), ({'new': [], 'comment': 'the gate is missing'}, True),
                ({'new': [], 'comment': ' '}, False), ({'new': [], 'findings': [new(severity='low')]}, False),
                (ch(status='fixed', note='x'), False), (ch(why=None), False),
                ({'new': [], 'changes': [{'id': 'F099', 'why': 'x', 'status': 'fixed'}]}, False)):
            with self.subTest(odd=str(odd)[:90]):
                doc = json.loads(json.dumps(self.doc))
                got = F.merge_delta(doc, odd, 1, 3)
                self.kept(doc, got.report, None)
                self.assertTrue(got.skipped)
                self.assertEqual(doc['rounds'][-1]['skipped'], got.skipped)
                self.assertEqual((got.medplus, F.loop_done(F.load(self.b))), (held, not held))
                self.assertEqual(F.route(doc), [])                                # no role has anything to do
                self.assertEqual('so the loop is not done' in F.render(doc), held)
                self.assertEqual('possibly med+' in F.render_pr(doc), held)
                F.merge_delta(doc, delta(), 1, 4)                                 # the reviewer went again
                self.assertTrue(F.loop_done(doc))

    def test_a_resend_completes_its_round(self):
        fix = [{'id': 'F001', 'status': 'fixed', 'why': 'drawn'}]
        got = F.merge_delta(self.doc, {'changes': fix, 'coverage': {'drawn': 3}}, 1, 2)
        self.assertIn('new: missing', got.report[0])
        self.assertEqual((F.loop_done(self.doc), F.route(self.doc)), (False, []))
        with self.assertRaises(SystemExit):
            F.merge_delta(self.doc, delta(), 1, 2)                                # the round is there
        with self.assertRaises(SystemExit):
            F.merge_delta(self.doc, delta(), 1, 3, resend=True)                   # and that one is not
        F.merge_delta(self.doc, delta([new(severity='low')]), 1, 2, resend=True)
        self.assertEqual([(r['round'], r.get('sends')) for r in self.doc['rounds']], [(1, None), (2, 2)])
        self.assertEqual(self.doc['rounds'][1]['coverage'], {'drawn': 3})
        self.assertNotIn('skipped', self.doc['rounds'][1])
        self.assertTrue(F.loop_done(self.doc))
        self.assertEqual(self.doc['findings'][1]['raised'], 2)

    def test_a_change_to_a_closed_finding_is_reported(self):
        fixed = {'id': 'F001', 'status': 'fixed', 'why': 'drawn'}
        rep = merge(self.doc, delta(changes=[fixed, {'id': 'F001', 'severity': 'critical', 'why': 'worse now'}]), 1, 2)
        self.assertIn('a second change to F001 in one delta', rep[0])
        self.assertIn('its severity changed, but it is fixed and stays so: send "status": "open" with it', rep[1])
        rep = merge(self.doc, delta(changes=[{'id': 'F001', 'text': 'Other words.', 'why': 'x', 'stauts': 'open',
                                              'status': 'open'}]), 1, 3)
        self.assertEqual(len(rep), 1)
        self.assertIn("unknown field 'stauts'", rep[0])                           # beside the valid one: both read
        self.assertEqual(self.doc['findings'][0]['status'], 'open')

    def test_a_bad_box_or_case_keeps_the_finding(self):
        F.merge_delta(self.doc, delta([new(box=[0, 0, 3000, 9], severity='Critical'),
                                       new(agent='data', cell=None, box=[1])]), 1, 2)
        f2, f3 = self.doc['findings'][1:]
        self.assertEqual((f2['severity'], f2['box']), ('critical', F.cell_box('H-9/b3')))
        self.assertNotIn('box', f3)
        rep = merge(self.doc, delta(changes=[{'id': 'F002', 'status': 'Fixed', 'box': 'x', 'why': 'ok'}]), 1, 3)
        self.assertIn('taken without it', rep[0])
        self.assertEqual((f2['status'], self.doc['findings'][1]['status']), ('open', 'fixed'))
        self.assertEqual(self.doc['findings'][1]['box'], F.cell_box('H-9/b3'))

    def test_null_fields_are_absent(self):
        F.merge_delta(self.doc, delta([new(ids=None, title=None)],
                                      [{'id': 'F001', 'status': None, 'ids': None, 'why': 'same'}]), 1, 2)
        self.assertEqual(self.doc['findings'][0]['status'], 'open')
        self.assertNotIn('ids', self.doc['findings'][1])
        self.assertEqual(self.doc['findings'][1]['title'], 'The wall is left out.')

    def test_a_crash_leaves_the_file_as_it_was(self):
        before = json.loads(json.dumps(self.doc))
        for name, call in (('open_medplus', lambda: F.merge_delta(self.doc, delta([new()]), 1, 2)),
                           ('open_for', lambda: F.add_replies(self.doc, 'cartographer',
                                                              [{'id': 'F001', 'reply': 'fixed'}], 1, 1))):
            with mock.patch.object(F, name, side_effect=RuntimeError), self.assertRaises(RuntimeError):
                call()
            self.assertEqual(self.doc, before)
        for _ in range(2):                                                        # a retry does not double a reply
            F.add_replies(self.doc, 'cartographer', [{'id': 'F001', 'reply': 'fixed'}], 1, 1)
        self.assertEqual(len(self.doc['findings'][0]['history']), 2)

    def test_a_persons_words(self):
        with self.assertRaises(SystemExit):
            F.person(self.doc, 'F001', 'Akaden', LEAKY, status='accepted')
        self.assertEqual(self.doc['findings'][0]['status'], 'open')               # nothing written
        F.person(self.doc, 'F001', 'Akaden', BROKEN)
        self.kept(self.doc, [], None)

    def test_the_reviewer_cannot_reopen_what_a_person_accepted(self):
        F.person(self.doc, 'F001', 'Akaden', 'Fine as it is.', status='accepted')
        F.merge_delta(self.doc, delta(changes=[{'id': 'F001', 'why': 'noted'}]), 1, 2)          # a comment is fine
        for k, status in enumerate(('open', 'withdrawn'), 3):
            rep = merge(self.doc, delta(changes=[{'id': 'F001', 'status': status, 'why': 'no'}]), 1, k)
            self.assertIn('a person set it to accepted', rep[0])
            self.assertEqual(self.doc['findings'][0]['status'], 'accepted')
        F.person(self.doc, 'F001', 'Akaden', 'On second thought.', status='open')               # a person can
        F.merge_delta(self.doc, delta(changes=[{'id': 'F001', 'status': 'accepted', 'why': 'ok'}]), 1, 5)
        F.merge_delta(self.doc, delta(changes=[{'id': 'F001', 'status': 'open', 'why': 'no'}]), 1, 6)
        self.assertEqual(self.doc['findings'][0]['status'], 'open')               # its own accept it may take back

    def test_a_persons_withdrawal_and_severity_stand(self):
        F.person(self.doc, 'F001', 'Akaden', 'Minor.', severity='low')
        got = F.merge_delta(self.doc, delta(changes=[{'id': 'F001', 'severity': 'high', 'status': 'fixed',
                                                      'why': 'drawn'}]), 1, 2)
        f = self.doc['findings'][0]
        self.assertEqual((f['severity'], f['status'], got.medplus), ('low', 'fixed', False))    # the rest is taken
        self.assertIn('a person set the severity to low', got.report[0])
        F.person(self.doc, 'F001', 'Akaden', 'Not a fault.', status='withdrawn')
        got = F.merge_delta(self.doc, delta(changes=[{'id': 'F001', 'status': 'open', 'why': 'it is'}]), 1, 3)
        self.assertIn('a person set it to withdrawn', got.report[0])
        self.assertEqual(self.doc['findings'][0]['status'], 'withdrawn')
        self.assertTrue(F.loop_done(self.doc))                                    # settled, so it holds nothing
        doc = F.new('900')
        F.merge_delta(doc, delta([new(), new()]), 1, 1)
        F.person(doc, 'F001', 'Akaden', 'Med is right.', severity='med')          # confirming it settles it too
        F.merge_delta(doc, delta(changes=[{'id': 'F001', 'severity': 'low', 'why': 'x'}]), 1, 2)
        self.assertEqual(doc['findings'][0]['severity'], 'med')
        F.withdraw_open(doc, 'owner', 'fresh run')                                # no one's ruling on the finding
        F.merge_delta(doc, delta(changes=[{'id': 'F002', 'status': 'open', 'why': 'still there'}]), 2, 1)
        self.assertEqual(doc['findings'][1]['status'], 'open')

    def test_findings_of_an_earlier_run_are_history(self):
        """Fixes of 2026-12-20, 6: after `mg fresh` an old "fixed" is marked, until someone speaks on it again; a person's
        ruling and the findings of this run are not. The record itself says nothing new."""
        doc = F.new('900')
        F.merge_delta(doc, delta([new() for _ in range(4)], coverage={'H-9': 'quay'}), 1, 1)
        F.merge_delta(doc, delta(changes=[{'id': i, 'status': 'fixed', 'why': 'drawn'} for i in ('F001', 'F002')]), 1, 2)
        F.person(doc, 'F003', 'Akaden', 'Not a fault.', status='withdrawn')
        marked = lambda: [f['id'] for f in F.for_agents(doc)['findings'] if 'earlier_run' in f]
        self.assertEqual(marked(), [])
        F.withdraw_open(doc, 'owner', 'fresh run')
        self.assertEqual(marked(), ['F001', 'F002', 'F004'])
        F.merge_delta(doc, delta([new()], [{'id': 'F002', 'status': 'open', 'why': 'still there'}]), 2, 1)
        self.assertEqual(marked(), ['F001', 'F004'])
        F.merge_delta(doc, delta(changes=[{'id': 'F002', 'status': 'fixed', 'why': 'drawn'}]), 2, 2)
        self.assertEqual(marked(), ['F001', 'F004'])
        self.assertNotIn('earlier_run', json.dumps(doc))
        self.assertEqual(doc['rounds'][0]['coverage'], {'H-9': 'quay'})               # kept, but not sent to the agents
        self.assertNotIn('quay', json.dumps(F.for_agents(doc)))
        self.assertEqual(F.problems(F.for_agents(doc)) if hasattr(F, 'problems') else [], [])


if __name__ == '__main__':
    unittest.main()
