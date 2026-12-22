"""SPEC 18: the notes and status files of the map agents (notes.py)."""
import json
import os
import subprocess
import tempfile
import unittest

from tools.mapgen import cli, notes as N
from tools.mapgen import sandbox
from tools.mapgen.bundle import Bundle


class NotesTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.b = Bundle('900', repo=self.tmp.name)
        os.makedirs(self.b.zone)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, doc):
        with open(os.path.join(self.b.zone, name), 'w') as fh:
            json.dump(doc, fh, indent=1)

    def note(self, nid, kind, applies_to, **kw):
        return {'id': nid, 'by': 'owner', 'at': '2026-12-15', 'kind': kind, 'applies_to': applies_to,
                'text': kw.pop('text', 'a note'), **kw}

    def test_excluded_reasons_and_review_spots(self):
        self.write('cartographer.feedback.json', {'format': N.NOTES_FORMAT, 'role': 'cartographer', 'remarks': [
            self.note('house', 'exclude', {'sub_area': 466, 'box': [1, 2, 3, 4]}),
            self.note('door', 'exclude', {'feature': 'door._6t2', 'box': [0, 0, 5, 5]}),         # only where it is
            self.note('strip', 'floor', {'box': [5, 6, 7, 8]}, reason='behind a counter')]})
        self.write('surveyor.feedback.json', {'format': N.NOTES_FORMAT, 'role': 'surveyor', 'remarks': [
            self.note('review-a', 'review', {'name': 'a', 'box': [0, 0, 9, 9]}, text='spot a')]})
        self.assertEqual(N.excluded(self.b), ({466}, [], {'door._6t2'}))
        self.assertEqual(N.floor_reasons(self.b), [({'box': [5, 6, 7, 8]}, 'behind a counter', 'strip')])
        self.assertEqual(N.review_spots(self.b), [{'name': 'a', 'why': 'spot a', 'box': [0, 0, 9, 9]}])
        self.assertEqual([n['role'] for n in N.notes(self.b)], ['surveyor', 'cartographer', 'cartographer',
                                                                 'cartographer'])
        self.assertEqual(N.problems(self.b), [])

    def test_exclude_notes_of_both_roles(self):
        """The checks and the floor read the same notes: the surveyor's and the cartographer's, not the decorator's."""
        from tools.mapgen import notfloor as NF
        for i, role in enumerate(N.ROLES):
            self.write(f'{role}.feedback.json', {'format': N.NOTES_FORMAT, 'role': role, 'remarks': [
                self.note(f'room{i}', 'exclude', {'sub_area': i}), self.note(f'spot{i}', 'exclude', {'box': [i, 0, 9, 9]}),
                self.note(f'cart{i}', 'exclude', {'box': [i, 1, 2, 3], 'h': [4, 5]})]})
        self.assertEqual(N.excluded(self.b), ({0, 1}, [[0, 0, 9, 9], [1, 0, 9, 9]], set()))   # a cart: not the street
        self.assertEqual([o['by'] for o in NF.ops(self.b, None)],                              # under it as well
                         [f'note {x}{i}' for i in (0, 1) for x in ('room', 'spot', 'cart')])
        self.assertEqual(N.problems(self.b), [])

    def test_245_merchants_house(self):
        """245's note (sub-area 466, the box round it): the room goes, the street floor in the box stays."""
        house = {'id': 'merchants-house', 'by': 'owner', 'at': '2026-12-15', 'kind': 'exclude',      # as 245 had it then
                 'applies_to': {'sub_area': 466, 'box': [224, 337, 239, 352]},
                 'text': "Leave out the Merchant's House above the Chocobo Stables (sub-area 466, behind door _6t2). Keep the "
                         'wall closed there: no opening, no door symbol and no room behind it.',
                 'why': 'its door only plays a cutscene and never opens: players never stand in it'}
        self.write('cartographer.feedback.json', {'format': N.NOTES_FORMAT, 'role': 'cartographer', 'remarks': [house]})
        self.assertEqual(N.excluded(self.b), ({466}, [], set()))

    def test_h_on_a_sub_area_is_reported(self):
        self.write('surveyor.feedback.json', {'format': N.NOTES_FORMAT, 'role': 'surveyor', 'remarks': [
            self.note('loft', 'exclude', {'sub_area': 7, 'h': [4, 5]}),
            self.note('cart', 'exclude', {'box': [1, 2, 3, 4], 'h': [4, 5]})]})
        (p,) = N.problems(self.b)
        self.assertIn('remark loft: h is ignored on a room', p)
        self.assertIn('use a box, or a notfloor op with source and h', p)

    def test_boxes_in_px(self):
        """A note whose box says px counts in map units for the tools; the surveyor's copy has both."""
        doc = {'format': N.NOTES_FORMAT, 'role': 'cartographer', 'remarks': [
            self.note('a', 'exclude', {'box': [4, 8, 12, 16]}, units='px'),
            self.note('b', 'floor', {'box': [4, 8, 12, 16]}, units='px', reason='r'),
            self.note('c', 'review', {'box': [1, 2, 3, 4]}, units='map'), self.note('d', 'note', {})]}
        self.write('cartographer.feedback.json', doc)
        self.assertEqual(N.excluded(self.b)[1], [[1, 2, 3, 4]])
        self.assertEqual(N.floor_reasons(self.b)[0][0], {'box': [1, 2, 3, 4]})
        self.assertEqual(N.review_spots(self.b)[0]['box'], [1, 2, 3, 4])
        mine = json.loads(N.for_surveyor(json.dumps(doc)))['remarks']
        self.assertEqual([n['applies_to'].get('box_mu') for n in mine], [[1, 2, 3, 4]] * 3 + [None])
        self.assertEqual(mine[0]['applies_to']['box'], [4, 8, 12, 16])

    def test_add_note(self):
        """`feedback add`: who, when and why recorded; refuses a duplicate id, an action note with no place, a leak."""
        def note(nid, **kw):
            return {'id': nid, 'by': 'Akaden (owner)', 'kind': 'exclude', 'text': 'leave the porch roof out',
                    'why': 'a roof, not floor', 'applies_to': {'box': [1, 2, 3, 4]}, 'reason': None, **kw}
        N.add_note(self.b, 'cartographer', note('roof'))
        with open(N.notes_path(self.b, 'cartographer')) as fh:
            doc = json.load(fh)
        self.assertEqual(doc, {'format': N.NOTES_FORMAT, 'role': 'cartographer', 'remarks': [
            {'id': 'roof', 'by': 'Akaden (owner)', 'at': N.today(), 'kind': 'exclude', 'text': 'leave the porch roof out',
             'why': 'a roof, not floor', 'applies_to': {'box': [1, 2, 3, 4]}, 'units': 'map'}]})
        self.assertNotIn('units', N.add_note(self.b, 'decorator', note('room', applies_to={'sub_area': 5})))
        self.assertEqual(N.problems(self.b), [])
        for bad in (note('roof'), note('nowhere', applies_to={}), note('art', text='as the art draws it'),
                    note('why', why='')):
            with self.assertRaises(SystemExit):
                N.add_note(self.b, 'cartographer', bad)

    def test_leak_check_and_format(self):
        self.write('cartographer.feedback.json', {'format': N.NOTES_FORMAT, 'role': 'cartographer', 'remarks': [
            self.note('wall', 'note', {}, text="the art shows a wall here"),
            self.note('nothing', 'exclude', {}),
            {'id': 'bare', 'kind': 'note', 'text': 'x'}]})
        self.write('decorator.status.json', {'format': N.STATUS_FORMAT, 'role': 'surveyor'})
        probs = N.problems(self.b)
        self.assertTrue(any('"art"' in p for p in probs), probs)
        self.assertTrue(any('nothing' in p and 'applies to' in p for p in probs), probs)
        self.assertTrue(any('bare lacks by, at' in p for p in probs), probs)
        self.assertTrue(any('decorator.status.json: want format' in p for p in probs), probs)

    def test_findings_and_changed_outputs(self):
        trim = os.path.join(self.b.zone, 'trim.json')
        with open(trim, 'w') as fh:
            fh.write('{"layers": []}\n')
        blob = subprocess.run(['git', 'hash-object', trim], capture_output=True, text=True).stdout.strip()
        self.assertEqual(blob, sandbox.git_blob(trim))
        self.write('surveyor.status.json', {'format': N.STATUS_FORMAT, 'role': 'surveyor', 'state': 'approved',
                                            'approvals': [{'by': 'owner', 'at': '2026-12-15', 'what': 'trim',
                                                           'outputs': {'trim.json': blob}}],
                                            'findings': [{'id': 'water', 'by': 'surveyor', 'at': '2026-12-15',
                                                          'text': 'the plane is not passable'}]})
        self.assertEqual(N.findings(self.b), {'water': 'the plane is not passable'})
        self.assertEqual(N.pending(self.b), {})
        with open(trim, 'w') as fh:
            fh.write('{"layers": [1]}\n')
        self.assertEqual(N.pending(self.b), {'surveyor': ['trim.json']})       # no longer what was approved
        self.assertEqual(N.problems(self.b), [])

    def test_a_handoff_replaces_the_findings_of_before(self):
        """The old key goes; an entry that says the same keeps its date."""
        old = {'id': 'w', 'by': 'surveyor', 'at': '2026-12-15', 'text': 'west strip'}
        self.write('surveyor.status.json', {'format': N.STATUS_FORMAT, 'role': 'surveyor', 'findings': [old]})
        self.assertEqual(N.handoff(self.b, 'surveyor'), [old])
        N.record_run(self.b, 'surveyor', 'run', [{'id': 'w', 'text': 'west strip'}, {'id': 'e', 'text': 'east'}])
        st = N.status(self.b, 'surveyor')
        self.assertNotIn('findings', st)
        self.assertEqual([x['at'] for x in st['handoff']], ['2026-12-15', N.today()])

    def test_a_note_cites_findings(self):
        from tools.mapgen import findings as F
        doc = F.new('1')
        F.merge_delta(doc, {'new': [{'role': 'decorator', 'cell': 'H-9', 'severity': 'low', 'category': 'design',
                                     'text': 'A label.'}]}, 1, 1)
        F.save(self.b, doc)
        note = {'id': 'n', 'by': 'owner', 'kind': 'note', 'text': 'Leave it.', 'why': 'x'}
        with self.assertRaises(SystemExit) as e:
            N.add_note(self.b, 'decorator', {**note, 'refs': ['F002']})
        self.assertIn('has no finding F002', str(e.exception))
        self.assertEqual(N.add_note(self.b, 'decorator', {**note, 'refs': ['F001']})['refs'], ['F001'])
        self.assertNotIn('refs', N.add_note(self.b, 'decorator', {**note, 'id': 'm', 'refs': None}))
        self.assertEqual(N.problems(self.b), [])
        os.remove(F.path(self.b))
        self.assertIn('cites F001, which is not in findings.json', N.problems(self.b)[0])

    def test_crlf_blob(self):
        """A Windows checkout's CRLF text has the blob git stores (LF), so pins and approvals hold there too."""
        a, b = (os.path.join(self.b.zone, n) for n in ('a.md', 'b.md'))
        with open(a, 'wb') as fh:
            fh.write(b'one\ntwo\n')
        with open(b, 'wb') as fh:
            fh.write(b'one\r\ntwo\r\n')
        self.assertEqual(sandbox.git_blob(a), sandbox.git_blob(b))

    def test_leaks_skip_by(self):
        """SPEC 21: whoever signs an entry is not checked, everything else is; an editor's name is no leak anywhere."""
        self.write('cartographer.feedback.json', {'format': N.NOTES_FORMAT, 'role': 'cartographer', 'remarks': [
            self.note('wall', 'note', {}, by='Spalose', text='a wall')]})
        self.write('decorator.status.json', {'format': N.STATUS_FORMAT, 'role': 'decorator',
                                             'history': [{'by': 'Spalose', 'at': '2026-12-15', 'what': 'a run'}]})
        self.assertEqual(N.problems(self.b), [])
        self.assertEqual(N.leaks({'by': 'art', 'text': 'as Spalose said'}), [])
        self.assertEqual(N.leaks({'by': 'Spalose', 'text': 'as on the art'}), [('.text', 'art')])


class ApprovalTests(unittest.TestCase):
    """SPEC 21: approvals record real inputs, `stale` follows them down the roles, `pending` and `approve` are
    commands, and agent-out's record of a run carries findings."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.b = Bundle('900', repo=self.tmp.name)
        os.makedirs(self.b.zone)
        self.git('init', '-q')
        for name, text in (('frame.json', '{}'), ('walkable.geojson', '{}'), ('edges.geojson', '{}'),
                           ('features.geojson', '{}'), ('trim.json', '{"layers": []}'),
                           ('drawing.svg', '<svg/>'), ('decor.svg', '<svg/>'), ('labels.json', '{}')):
            self.put(name, text)
        for role in N.ROLES:
            self.put(f'{role}.feedback.json', json.dumps({'format': N.NOTES_FORMAT, 'role': role, 'remarks': []}))
        self.commit()

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args):
        subprocess.run(['git', '-C', self.tmp.name, '-c', 'user.name=t', '-c', 'user.email=t@t', *args], check=True,
                       capture_output=True)

    def put(self, name, text):
        with open(os.path.join(self.b.zone, name), 'w') as fh:
            fh.write(text + '\n')

    def commit(self):
        self.git('add', '-A')
        self.git('commit', '-qm', 'x')

    def stale(self):
        return {role: why for role, why in N.stale(self.b)}

    def test_new_map_runs_every_role(self):
        self.assertEqual(self.stale(), {'surveyor': ['it has no run on record'],
                                        'cartographer': ['it has no run on record', 'after the surveyor'],
                                        'decorator': ['it has no run on record', 'after the surveyor']})

    def test_merging_approves(self):
        """What is on origin/master is approved, with nothing recorded; what differs waits for the editor. Either way a
        role is up to date while its inputs are those of its run."""
        for role in N.ROLES:
            N.mark_pending(self.b, role, 'runner', 'pipeline run')
        self.commit()
        every = {'surveyor': ['trim.json'], 'cartographer': ['drawing.svg'], 'decorator': ['decor.svg', 'labels.json']}
        self.assertEqual(N.pending(self.b), every)                     # no origin/master here
        self.assertEqual(self.stale(), {r: [] for r in N.ROLES})
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')
        self.assertEqual(N.pending(self.b), {})
        self.put('labels.json', '{"labels": []}')
        self.assertEqual(N.pending(self.b), {'decorator': ['labels.json']})
        os.remove(os.path.join(self.b.zone, 'labels.json'))
        self.assertEqual(N.pending(self.b), {'decorator': ['labels.json']})
        os.remove(os.path.join(self.b.zone, 'trim.json'))                # a role's only output
        self.assertEqual(N.pending(self.b), {'surveyor': ['trim.json'], 'decorator': ['labels.json']})
        self.assertIn('surveyor: pending, an editor approves by merging the pull request: trim.json (deleted)',
                      cli.pending_lines(self.b))
        self.git('checkout', '--', '.')
        self.put('map.svg', '<svg/>')                                     # an editor drew in it
        self.assertEqual(N.pending(self.b), {'compose': ['map.svg']})
        os.remove(os.path.join(self.b.zone, 'map.svg'))
        self.put('decorator.feedback.json', '{"remarks": [{}]}')             # a note on a merged map: that role runs
        self.assertEqual(N.pending(self.b), {})
        self.assertEqual(self.stale(), {'surveyor': [], 'cartographer': [], 'decorator': ['changed decorator.feedback.json']})

    def test_a_note_the_review_answered_makes_no_role_stale(self):
        """The role did not run for it, the loop that checked it ended."""
        for role in N.ROLES:
            N.mark_pending(self.b, role, 'runner', 'pipeline run')
        self.put('decorator.feedback.json', '{"remarks": [{}]}')
        self.assertTrue(self.stale()['decorator'])
        from tools.mapgen import review
        ends = {r: N.blobs(self.b, sandbox.ROLES[r].reads) for r in N.ROLES}
        review._write(self.b, {'format': N.STATUS_FORMAT, 'role': 'reviewer',
                               'loops': [{'loop': 1, 'rounds': [], 'end': {'how': 'x', 'inputs': ends}}]})
        self.assertEqual(self.stale(), {r: [] for r in N.ROLES})

    def test_inputs_and_the_chain(self):
        for role in N.ROLES:
            app = N.approve(self.b, role, 'owner', pr='https://github.com/o/r/pull/1')
            self.assertEqual(app['pr'], 'https://github.com/o/r/pull/1')
            self.commit()
        st = N.status(self.b, 'cartographer')
        self.assertEqual(st['state'], 'approved')
        self.assertEqual(set(st['approvals'][-1]['inputs']),
                         {'cartographer.feedback.json', 'frame.json', 'walkable.geojson', 'edges.geojson',
                          'features.geojson', 'trim.json'})
        self.assertEqual(st['approvals'][-1]['outputs'], {'drawing.svg': sandbox.git_blob(
            os.path.join(self.b.zone, 'drawing.svg'))})
        self.assertEqual(self.stale(), {r: [] for r in N.ROLES})
        self.put('cartographer.feedback.json', json.dumps({'format': N.NOTES_FORMAT, 'role': 'cartographer',
                                                        'remarks': [{'id': 'x'}]}))
        self.assertEqual(self.stale(), {'surveyor': [], 'cartographer': ['changed cartographer.feedback.json'],
                                        'decorator': ['after the cartographer']})
        self.put('trim.json', '{"layers": [{"name": "upper"}]}')     # trim.json stands for its replay
        self.assertIn('changed trim.json', self.stale()['cartographer'])

    def test_recorded_extraction_files_are_ignored(self):
        """Approvals made while extract/ was committed recorded its files; they are not in zones/ any more."""
        for role in N.ROLES:
            N.approve(self.b, role, 'owner', what='ok')
            self.commit()
        for role in N.ROLES:
            doc = N.status(self.b, role)
            doc['approvals'][-1]['inputs']['extract/floor.geojson'] = 'f' * 40
            doc['approvals'][-1]['outputs']['extract/heightmap.ground.webp'] = 'e' * 40
            N._write_status(self.b, role, doc)
        self.assertEqual(self.stale(), {r: [] for r in N.ROLES})
        self.assertEqual(N.pending(self.b), {})

    def test_approve_needs_committed_files_and_an_answer(self):
        with self.assertRaises(SystemExit):
            N.approve(self.b, 'surveyor', 'owner')
        self.put('trim.json', '{"layers": [1]}')
        with self.assertRaises(SystemExit) as e:
            N.approve(self.b, 'surveyor', 'owner', what='looks right')
        self.assertIn('trim.json', str(e.exception))

    def test_pending_then_approve(self):
        N.mark_pending(self.b, 'cartographer', 'runner', 'queue run, awaiting PR')
        self.assertIn('cartographer', N.pending(self.b))
        self.assertEqual(N.status(self.b, 'cartographer')['state'], 'pending')
        self.commit()
        N.approve(self.b, 'cartographer', 'owner', what='looks right')
        self.assertNotIn('cartographer', N.pending(self.b))
        self.assertNotIn('pending', N.status(self.b, 'cartographer'))

    def test_record_run(self):
        N.record_run(self.b, 'surveyor', 'cover passed', [{'id': 'w', 'text': 'west strip'}])
        N.record_run(self.b, 'surveyor', 'cover passed', [{'id': 'old', 'text': 'renamed next run'}])
        N.record_run(self.b, 'surveyor', 'cover passed again', [{'id': 'w', 'text': 'west strip, wider'}])
        st = N.status(self.b, 'surveyor')
        self.assertEqual([(f['id'], f['text'], f['by']) for f in st['handoff']], [('w', 'west strip, wider',
                                                                                   'surveyor')])
        N.record_run(self.b, 'surveyor', 'no file', None)
        self.assertEqual(N.status(self.b, 'surveyor')['handoff'], st['handoff'])      # the last one stands
        self.assertEqual([h['what'] for h in st['history']], ['cover passed', 'cover passed', 'cover passed again'])
        N.record_run(self.b, 'surveyor', 'nothing to hand on', [])
        self.assertEqual(N.status(self.b, 'surveyor')['handoff'], [])
        self.assertEqual(st['state'], 'review')

if __name__ == '__main__':
    unittest.main()
