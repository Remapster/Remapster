"""The remarks of the map editor (editremarks.py, docs/mapgen/EDITOR.md): the feedback files and back, and that every reader of
feedback takes a remark in px, its pin and its drawings right."""
import copy
import glob
import json
import os
import tempfile
import unittest

from tools.mapgen import brief, layout as LY, looked, notes as N, notfloor, rendered, sandbox, session
from tools.mapgen import editdoc, editremarks as R
from tools.mapgen.bundle import Bundle

PIN = {'role': 'cartographer', 'by': 'Spalose', 'text': 'Gap in the wall, close it.', 'pin': [1040, 900],
       'drawings': [{'shape': 'circle', 'at': [1040, 900], 'r': 40}, {'shape': 'arrow', 'from': [900, 900.04], 'to': [1000, 900]}]}
OLD = {'id': 'westgate', 'by': 'Akaden', 'at': '2026-12-15', 'kind': 'draw', 'applies_to': {'box': [165.0, 412.0, 230.0, 428.0]},
       'text': 'The gate at (103, 417) map units.', 'why': 'review'}


class RemarksTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.b = Bundle('900', repo=tmp.name)
        os.makedirs(self.b.zone)
        self.put('cartographer', [OLD])

    def put(self, role, remarks):
        with open(os.path.join(self.b.zone, f'{role}.feedback.json'), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(N._text({'format': N.NOTES_FORMAT, 'role': role, 'remarks': remarks}))

    def data(self):
        return {n: editdoc.data_of(os.path.join(self.b.zone, n)) for n in R.files}

    def state(self):
        return json.loads(json.dumps(R.load(self.b, self.data())))

    def save(self, state):
        """The files after a save, those that changed."""
        was = self.data()
        new = {n: d for n, d in R.save(self.b, was, state).items() if d != was[n]}
        for n, d in new.items():
            with open(os.path.join(self.b.zone, n), 'wb') as fh:
                fh.write(d)
        return {n: json.loads(d)['remarks'] for n, d in new.items()}

    def add(self, **kw):
        state = self.state()
        state['remarks'].append({**copy.deepcopy(PIN), **kw})
        return self.save(state)

    def test_a_new_remark_is_feedback_as_the_tools_know_it(self):
        new = self.add()['cartographer.feedback.json'][-1]
        self.assertEqual(new, {'id': 'gap-in-the-wall-close', 'by': 'Spalose', 'at': N.today(), 'kind': 'draw', 'text': PIN['text'], 'why': R.WHY,
                               'units': 'px', 'applies_to': {'box': [900, 860, 1080, 940], 'cell': 'H-7'}, 'pin': [1040, 900],
                               'drawings': [PIN['drawings'][0], {'shape': 'arrow', 'from': [900, 900], 'to': [1000, 900]}]})
        self.assertEqual(N.problems(self.b), [])

    def test_the_other_remarks_keep_their_bytes(self):
        path = os.path.join(self.b.zone, 'cartographer.feedback.json')
        before = editdoc.data_of(path).decode()
        self.assertEqual(self.save(self.state()), {})
        self.add()
        after = editdoc.data_of(path).decode()
        self.assertTrue(after.startswith(before[:before.index('"why": "review"') + 15]))
        state = self.state()
        state['remarks'][0]['text'] = 'Another word.'
        self.save(state)
        changed = [(a, b) for a, b in zip(after.split('\n'), editdoc.data_of(path).decode().split('\n')) if a != b]
        self.assertEqual(len(changed), 1)

    def test_all_feedback_of_the_maps_comes_back_byte_for_byte(self):
        n = 0
        for path in glob.glob('zones/*/*/*.feedback.json'):
            b = Bundle('/'.join(path.replace(os.sep, '/').split('/')[1:3]))
            data = {f: editdoc.data_of(os.path.join(b.zone, f)) for f in R.files}
            whole = lambda s: int(float(s)) if float(s).is_integer() else float(s)       # as JavaScript writes numbers; a text keeps its 4.0
            state = json.loads(json.dumps(R.load(b, data)), parse_float=whole)
            self.assertEqual({f: d for f, d in R.save(b, data, state).items() if d != data[f]}, {}, path)
            n += 1
        self.assertGreater(n, 0)

    def test_a_remark_that_came_another_way_shows_its_box_in_px(self):
        r = self.state()['remarks'][0]
        self.assertEqual((r['box'], r['pin'], r['_more']['applies_to']['box']), ([660, 1648, 920, 1712], None, [165, 412, 230, 428]))
        state = self.state()
        state['remarks'][0]['pin'] = [700, 1700]
        got = self.save(state)['cartographer.feedback.json'][0]
        self.assertEqual((got['units'], got['applies_to'], got['kind']), ('px', {'box': [684, 1684, 716, 1716], 'cell': 'E-13'}, 'draw'))

    def test_the_box_that_the_tools_act_on_stays(self):
        self.put('surveyor', [{**OLD, 'id': 'beam', 'kind': 'exclude', 'units': 'map', 'applies_to': {'box': [1, 2, 3, 4], 'h': [5, 7]}}])
        state = self.state()
        state['remarks'][0].update(pin=[8, 12], drawings=[{'shape': 'circle', 'at': [8, 12], 'r': 9}])
        got = self.save(state)['surveyor.feedback.json'][0]
        self.assertEqual((got['units'], got['applies_to'], got['pin']), ('map', {'box': [1, 2, 3, 4], 'h': [5, 7]}, [8, 12]))
        self.assertEqual(LY.px_entry(got, person=True)['drawings'], got['drawings'])

    def test_the_place_is_always_that_of_the_pin_and_the_drawings(self):
        self.add()
        state = self.state()
        old = copy.deepcopy(state['remarks'][-1])
        state['remarks'][-1].update(text='Another word.', _more={})
        new = self.save(state)['cartographer.feedback.json'][-1]
        self.assertEqual((new['units'], new['applies_to']), ('px', {'box': [900, 860, 1080, 940], 'cell': 'H-7'}))
        state = self.state()
        state['remarks'][-1].update(pin=[100, 100], drawings=[])
        self.save(state)
        state = self.state()
        state['remarks'][-1] = {**old, '_more': state['remarks'][-1]['_more']}           # an undo, beside a box of later
        self.assertEqual(self.save(state)['cartographer.feedback.json'][-1]['applies_to']['box'], [900, 860, 1080, 940])
        state = self.state()
        state['remarks'][0].update(pin=[500, 500])
        was = self.state()['remarks'][0]
        self.save(state)
        state = self.state()
        state['remarks'][0] = was                                                         # an undo of the pin: the box of before is there again
        self.assertEqual(self.save(state)['cartographer.feedback.json'][0]['applies_to'], OLD['applies_to'])
        state = self.state()
        state['remarks'][-1].update(pin=None, drawings=[])
        self.assertNotIn('applies_to', self.save(state)['cartographer.feedback.json'][-1])

    def test_ids_are_unique_over_the_roles_and_a_remark_can_change_its_role(self):
        self.add()
        self.assertEqual(self.add(role='decorator')['decorator.feedback.json'][0]['id'], 'gap-in-the-wall-close-2')
        state = self.state()
        state['remarks'][0]['role'] = 'reviewer'
        got = self.save(state)
        self.assertEqual([r['id'] for r in got['cartographer.feedback.json']], ['gap-in-the-wall-close'])
        self.assertEqual(got['reviewer.feedback.json'][0], OLD)
        self.assertEqual(R.new_id("L'Été d'où", set()), 'lete-dou')
        self.assertEqual(R.new_id('???', {'remark'}), 'remark-2')

    def test_no_file_without_remarks_and_an_empty_list_after_the_last(self):
        self.assertEqual(set(self.add()), {'cartographer.feedback.json'})
        self.assertEqual(self.save({'remarks': []}), {'cartographer.feedback.json': []})
        self.assertEqual((N.problems(self.b), N.notes(self.b), session.note_hashes(self.b, N.NOTE_ROLES)), ([], [], {}))

    def test_a_remark_nobody_may_pass_on_is_refused(self):
        for bad, said in (({'text': 'as in the art of it'}, 'use another word'), ({'text': ' '}, 'no text'), ({'by': ''}, 'who wrote'),
                          ({'role': 'painter'}, 'who it is for'), ({'pin': [1, 'x']}, 'pin'), ({'drawings': [{'shape': 'star'}]}, 'drawing'),
                          ({'drawings': [{'shape': 'circle', 'at': [1, 2], 'r': float('nan')}]}, 'drawing'), ({'id': 'westgate'}, 'id westgate')):
            with self.subTest(said), self.assertRaisesRegex(editdoc.Wrong, f'^Remark 2: .*{said}|^Remark 2 has .*{said}'):
                self.add(**bad)
        self.assertEqual(self.state()['remarks'][0]['id'], 'westgate')

    def test_a_remark_that_nobody_touched_stops_nothing(self):
        self.put('decorator', [{'id': 'x', 'kind': 'draw', 'text': '', 'why': 'as in the art'}])
        self.assertEqual(set(self.add()), {'cartographer.feedback.json'})
        state = self.state()
        state['remarks'][-1]['text'] = 'Now it says something.'
        with self.assertRaisesRegex(editdoc.Wrong, '^Remark 3: it does not say who'):
            self.save(state)

    def test_a_file_of_a_wrong_form_is_named_and_left_alone(self):
        path = os.path.join(self.b.zone, 'decorator.feedback.json')
        own = {'id': 'x', 'by': 'Akaden', 'kind': 'draw', 'why': 'w'}
        for bad in ('[]', '{', '{"remarks": null}', '{"remarks": [3]}', *(json.dumps({'remarks': rows}) for rows in (
                [{**own, 'text': None}], [{'text': 'No id'}], [own, own], [{**own, 'pin': [1]}], [{**own, 'drawings': None}], [{**own, 'applies_to': {'box': 'x'}}]))):
            with self.subTest(bad):
                with open(path, 'w', encoding='utf-8') as fh:
                    fh.write(bad)
                self.assertEqual([r['id'] for r in self.state()['remarks']][:1], ['westgate'])
                self.assertEqual({r['role'] for r in self.state()['remarks']}, {'cartographer'})
                self.assertRegex(' '.join(R.problems(self.data())), '^decorator.feedback.json cannot be read')
                self.assertEqual(set(self.save({'remarks': [{**self.state()['remarks'][0], 'text': bad}]})), {'cartographer.feedback.json'})
                with self.assertRaisesRegex(editdoc.Wrong, '^Remark 2: the file decorator.feedback.json is left alone'):
                    self.add(role='decorator')
                with open(path, encoding='utf-8') as fh:
                    self.assertEqual(fh.read(), bad)
        self.assertEqual(R.problems({**self.data(), 'decorator.feedback.json': None}), [])

    def test_a_drawing_is_kept_as_it_was_drawn(self):
        line = {'shape': 'line', 'points': [[100, 200], [110.04, 200.2], [129.7, 300]]}
        box = {'shape': 'rectangle', 'box': [300, 280, 100, 200]}
        got = self.add(drawings=[line, box], pin=None)['cartographer.feedback.json'][-1]
        self.assertEqual(got['drawings'][0]['points'], [[100, 200], [110, 200.2], [129.7, 300]])
        self.assertEqual((got['drawings'][1]['box'], got['applies_to']), ([100, 200, 300, 280], {'box': [100, 200, 300, 300], 'cell': 'B-2'}))
        self.assertNotIn('pin', got)

    def test_every_reader_takes_the_px_right(self):
        """Its box is px in every sandbox and map units for the code, and what was drawn is never scaled."""
        self.save({'remarks': [{**PIN, 'id': 'gap'}, {**PIN, 'id': 'roof', 'role': 'surveyor'}]})
        note = N.notes(self.b, 'cartographer')[0]
        box, mu = [900, 860, 1080, 940], [225, 215, 270, 235]
        self.assertEqual((LY.units_box(note), N.in_map_units(note)['box']), (mu, mu))
        self.assertIn('box [900, 860, 1080, 940], cell H-7', '\n'.join(brief.notes_section([note])))
        self.assertEqual((N.excluded(self.b), notfloor.ops(self.b, None)), ((set(), [], set()), []))
        with open(os.path.join(self.b.zone, 'cartographer.feedback.json'), encoding='utf-8') as fh:
            placed = json.loads(sandbox._px_text('cartographer.feedback.json', fh.read(), '', '.'))['remarks'][0]
        self.assertEqual((placed['applies_to']['box'], placed['applies_to']['cell'], placed['pin'], placed['drawings']),
                         (box, 'H-7', PIN['pin'], note['drawings']))
        self.assertEqual(looked.place_of('', placed), box)
        with open(os.path.join(self.b.zone, 'surveyor.feedback.json'), encoding='utf-8') as fh:
            placed = json.loads(N.for_surveyor(fh.read()))['remarks'][0]
        self.assertEqual((placed['applies_to']['box'], placed['applies_to']['box_mu'], placed['drawings']), (box, mu, note['drawings']))

    def test_the_tools_that_look_for_changes_see_a_moved_drawing(self):
        self.add()
        hashes, says = session.note_hashes(self.b, N.NOTE_ROLES), rendered.remarks(json.loads(self.data()['cartographer.feedback.json']))
        state = self.state()
        state['remarks'][1]['drawings'][0]['r'] = 50
        self.save(state)
        self.assertEqual(session.changed_notes(hashes, session.note_hashes(self.b, N.NOTE_ROLES)), ['cartographer:gap-in-the-wall-close'])
        self.assertNotEqual(says, rendered.remarks(json.loads(self.data()['cartographer.feedback.json'])))


if __name__ == '__main__':
    unittest.main()
