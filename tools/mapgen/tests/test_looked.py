"""looked.py: the cells the reviewer really looked at, counted in its transcript, and the one review it stays when mg sends
it back for the rest (the owner's condition, 2026-12-20)."""
import contextlib
import json
import os
import shutil
import tempfile
import time
import unittest
from unittest import mock

from tools.mapgen import advance as A
from tools.mapgen import cli, findings as F, looked as L, osys, review as R, run as U, sandbox, session as SN
from tools.mapgen.tests import test_review as TR
from tools.mapgen.tests.test_run import Base, BUILD, FIXED, LOW, MED

TEN = [f'{c}-5' for c in 'ABCDEFGHIJ']


def side(x0, y0, x1, y1, *panels):
    return {'box': [x0, y0, x1, y1], 'panels': [{'type': t, 'scale': s} for t, s in panels]}


class TestCellsIn(unittest.TestCase):
    def test_what_a_picture_counts_for(self):
        block = (960, 960, 1216, 1216)                                        # H-8 to I-9
        four = ['H-8', 'I-8', 'H-9', 'I-9']
        self.assertEqual(L.cells_in(side(*block, ('map', 5))), four)
        self.assertEqual(L.cells_in(side(*block, ('texture:L0', 4), ('map', 4))), four)    # a sheet's panel
        self.assertEqual(L.cells_in(side(*block, ('map', 3))), [])            # too small
        self.assertEqual(L.cells_in(side(*block, ('map', 5)), 0.7), [])       # made smaller on its way to the session
        self.assertEqual(L.cells_in(side(*block, ('texture:L0', 5))), [])     # not the map
        self.assertEqual(L.cells_in(side(960, 960, 1200, 1216, ('map', 5))), ['H-8', 'H-9'])     # I is cut off
        self.assertEqual(L.cells_in(side(832, 832, 1216, 1216, ('map', 4))), ['H-8'])            # a cell's own picture
        self.assertEqual(L.cells_in(side(64, 64, 1984, 1984, ('map', 4))), ['H-8'])              # the whole map: the middle
        self.assertEqual(L.cells_in(side(-64, -64, 320, 320, ('map', 4))), ['A-1'])              # the same at the edge
        self.assertEqual(L.cells_in({}), [])

    def test_the_spots_of_an_alternate(self):
        spots = {'S1': {'box': [970, 970, 1100, 1210]}, 'S2': {'box': [1200, 970, 1300, 1000]}, 'whole': {'box': L.ALL}}
        self.assertEqual(L.cells_in(side(960, 960, 1216, 1216, ('map', 5)), 1, spots), ['H-8', 'I-8', 'H-9', 'I-9', 'S1'])
        self.assertEqual(L.cells_in(side(970, 970, 1100, 1210, ('map', 5)), 1, spots), ['S1'])                 # its own picture
        self.assertEqual(L.cells_in(side(970, 970, 1100, 1210, ('map', 3)), 1, spots), [])                     # too small
        self.assertEqual(L.cells_in(side(832, 832, 1344, 1344, ('map', 4)), 1, spots), [])                     # too wide for one look
        self.assertEqual(sorted(['whole', 'S10', 'S2', 'B-2', 'A-11'], key=L.order), ['B-2', 'A-11', 'S2', 'S10', 'whole'])


class TestTranscript(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.box = os.path.join(self.tmp.name, 'review-in')
        os.makedirs(os.path.join(self.box, 'views'))
        for c in ('A-1', 'B-1', 'C-1', 'D-1', 'E-1'):
            with open(self.pic(c, '.json'), 'w') as fh:
                json.dump(side(*R.cell_box(c), ('map', 4)), fh)
        self.lines, self.n = [], 0

    def pic(self, c, ext='.webp'):
        return os.path.join(self.box, 'views', c + ext)

    def read(self, path, at='2026-12-20T18:00:00.1Z', result=None, name='Read', **kw):
        self.n += 1
        self.lines += [
            {'type': 'assistant', 'timestamp': at, 'cwd': self.box, 'message': {'content': [
                {'type': 'text', 'text': 'look'}, {'type': 'tool_use', 'id': f't{self.n}', 'name': name,
                                                   'input': {'file_path': path}}]}},
            {'type': 'user', 'timestamp': at, 'message': {'content': [
                {'type': 'tool_result', 'tool_use_id': f't{self.n}', 'content': result or [{'type': 'image'}], **kw}]}}]

    def opened(self, since='2026-12-20T17:00:00'):
        p = os.path.join(self.tmp.name, 't.jsonl')
        with open(p, 'w') as fh:
            fh.write(''.join(json.dumps(x) + '\n' for x in self.lines) + '{"type": "assistant", "cut sh')
        return L.opened(p, L._when(since), self.box)

    def test_the_whole_map_beside_its_original(self):
        """Both pictures, as large as they were made."""
        for name, scale in (('map', 1), ('original', 1), ('both', .47)):
            with open(self.pic(name, '.json'), 'w') as fh:
                json.dump(side(*L.ALL, *((t, scale) for t in ('map', 'original') if name in (t, 'both'))), fh)
        self.read(self.pic('both'))
        self.assertEqual(self.opened(), [])
        self.read(self.pic('map'))
        self.assertEqual(self.opened(), [])
        self.read(self.pic('original'))
        self.assertEqual(self.opened(), ['whole'])

    def test_only_pictures_that_were_read(self):
        self.read(self.pic('A-1'))
        self.read('views/B-1.webp')                                           # from its folder
        self.read(self.pic('C-1'), is_error=True)
        self.read(self.pic('D-1'), result='no image')
        self.read(self.pic('E-1'), name='Bash')                               # listed, not read
        self.lines.append({'type': 'user', 'timestamp': '2026-12-20T18:00:00Z', 'message': {'content': 'cells.py: E-1 opened'}})
        self.lines.append({'type': 'api-request-blob', 'message': {'content': [        # a copy without a time
            {'type': 'tool_result', 'tool_use_id': 't4', 'content': [{'type': 'image'}]}]}})
        self.assertEqual(self.opened(), ['A-1', 'B-1'])

    def test_a_path_as_git_bash_spells_it(self):
        """On Windows /c/rw, C:/rw, C:\\rw and c:\\RW are one folder; elsewhere /c/rw is what it says."""
        import ntpath
        for path in ('/c/rw/review-in/views/A-1.webp', '/cygdrive/c/rw/review-in/views/A-1.webp', 'C:/rw/review-in/views/A-1.webp',
                     'C:\\rw\\review-in\\views\\A-1.webp', 'c:\\RW\\Review-in\\views\\A-1.webp'):
            self.assertTrue(L.inside(L.native(path, True), 'C:\\rw\\review-in', ntpath), path)
        for path in ('/c/rw/review-in-2/A-1.webp', '/d/rw/review-in/A-1.webp', '/tmp/c/rw/review-in/A-1.webp'):
            self.assertFalse(L.inside(L.native(path, True), 'C:\\rw\\review-in', ntpath), path)
        self.assertEqual([L.native(x, True) for x in ('/c', '/etc/x', 'views/A-1.webp')], ['C:/', '/etc/x', 'views/A-1.webp'])
        self.assertEqual(L.native('/c/rw/review-in', False), '/c/rw/review-in')

    def test_not_what_an_earlier_review_read(self):
        self.read(self.pic('A-1'), at='2026-12-20T16:00:00Z')
        self.read(self.pic('B-1'))
        self.assertEqual(self.opened(), ['B-1'])

    def test_no_record_is_not_no_cells(self):
        self.assertIsNone(L.opened(None, 0, self.box))
        self.assertIsNone(L.opened(os.path.join(self.tmp.name, 'gone.jsonl'), 0, self.box))
        self.assertIsNone(self.opened())                                      # nothing but a torn line
        self.read(self.pic('A-1'), at='2026-12-20T16:00:00Z')
        self.assertIsNone(self.opened())                                      # nothing of this review
        self.read('START.md', result=[{'type': 'text'}])
        self.assertEqual(self.opened(), [])

    def test_a_compaction_drops_what_came_before(self):
        """A picture read before the session's last compaction is out of the reviewer's context: it no longer counts."""
        self.read(self.pic('A-1'))
        self.read(self.pic('B-1'))
        self.lines.append({'type': 'system', 'subtype': 'compact_boundary', 'timestamp': '2026-12-20T18:00:01Z',
                           'content': 'Conversation compacted'})
        self.read(self.pic('C-1'), at='2026-12-20T18:00:02Z')
        squeezed = []
        p = os.path.join(self.tmp.name, 't.jsonl')
        self.assertEqual(self.opened(), ['C-1'])
        self.assertEqual(L.opened(p, L._when('2026-12-20T17:00:00'), self.box, squeezed), ['C-1'])
        self.assertEqual(squeezed, [True])
        squeezed = []                                                         # one before the review: nothing lost
        self.assertEqual(L.opened(p, L._when('2026-12-20T18:00:02'), self.box, squeezed), ['C-1'])
        self.assertEqual(squeezed, [])

    def test_what_a_compaction_keeps(self):
        """A compaction keeps its last few messages as they were (`preservedMessages`): a picture read there counts,
        also through a second compaction that keeps it again."""
        self.read(self.pic('A-1'))
        self.read(self.pic('B-1'))
        self.lines[-1]['uuid'] = 'u-b1'
        keep = {'type': 'system', 'subtype': 'compact_boundary', 'timestamp': '2026-12-20T18:00:01Z',
                'compactMetadata': {'preservedMessages': {'uuids': ['u-b1']}}}
        self.lines.append(keep)
        self.assertEqual(self.opened(), ['B-1'])
        self.lines.append({**keep, 'timestamp': '2026-12-20T18:00:02Z'})
        self.assertEqual(self.opened(), ['B-1'])
        self.lines.append({**keep, 'timestamp': '2026-12-20T18:00:03Z', 'compactMetadata': {}})
        self.assertEqual(self.opened(), [])

    def test_outside_the_sandbox(self):
        with open(os.path.join(self.tmp.name, 'x.json'), 'w') as fh:
            json.dump(side(*R.cell_box('A-1'), ('map', 4)), fh)
        self.read(os.path.join(self.tmp.name, 'x.webp'))
        self.assertEqual(self.opened(), [])


class TestNeeded(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.drawn = ['B-2', 'A-1', 'C-3', 'D-4', 'E-5', 'F-6']
        self.hand = {'from': 'cartographer', 'id': 'h', 'text': 'x', 'applies_to': {'box': [320, 320, 330, 330]}}     # C-3
        self.put('round.json', {'loop': 1, 'review': 2, 'new_remarks': ['decorator:here', 'decorator:nowhere'],
                                'handoffs': [self.hand]})
        self.put('decorator.feedback.json', {'remarks': [{'id': 'here', 'applies_to': {'sub_area': 456}}, {'id': 'nowhere'},
                                                    {'id': 'old', 'applies_to': {'box': [704, 704, 720, 720]}}]})     # F-6
        self.put('rooms.geojson', {'features': [{'properties': {'sub_area': 456}, 'geometry': {
            'type': 'Polygon', 'coordinates': [[[450, 450], [470, 450], [470, 470]]]}}]})                             # D-4
        self.put('findings.json', {'findings': [{'id': 'F001', 'status': 'open', 'cell': 'O-15'},
                                                {'id': 'F002', 'status': 'fixed', 'cell': 'E-5'}]})

    def put(self, name, doc):
        with open(os.path.join(self.tmp.name, name), 'w') as fh:
            json.dump(doc, fh)

    def test_a_review_in_between(self):
        """The changed cells, the open findings (also where nothing is drawn) and the new remarks. A new handoff's place
        is named, and does not count (Akaden, 2026-12-23)."""
        need = L.needed(self.tmp.name, self.drawn, ['B-2'])
        self.assertEqual(need, ['B-2', 'D-4', 'O-15'])
        self.assertEqual(L.places(self.tmp.name, self.drawn), {'F001': {'O-15'}, 'decorator:here': {'D-4'}})
        named = ['cartographer:h (box 320, 320, 330, 330)']
        self.assertEqual(L.handed(self.tmp.name, self.drawn, need), named)
        self.assertEqual(L.handed(self.tmp.name, self.drawn, need, {L.handoff_key(self.hand)}), named)
        self.assertEqual(L.handed(self.tmp.name, self.drawn, need, set()), [])                # not a new one
        self.assertEqual(L.handed(self.tmp.name, self.drawn, [*need, 'C-3']), [])             # read anyway

    def test_the_message_says_why(self):
        e = {'cells_needed': ['B-2', 'C-3', 'D-4'], 'cells_drawn': 6, 'cells_changed': ['B-2', 'C-3'], 'cells_near': ['C-3'],
             'cells_places': {'F001': ['D-4']}, 'cells_handed': ['cartographer:h (box 1, 2, 3, 4)']}
        text = '\n'.join(SN._needed(e))
        for part in ('Cells this review needs (3 of 6): B-2, C-3, D-4.', 'the map changed in B-2; next to those: C-3; open '
                     'findings and new remarks: F001 (D-4).', 'Open any other cell', 'cartographer:h (box 1, 2, 3, 4)'):
            self.assertIn(part, text)
        text = '\n'.join(SN._needed({'cells_needed': ['B-2'], 'cells_changed': 'all', 'cells_all': 'the frame changed'}))
        self.assertIn('Every drawn cell counts again: the frame changed.', text)
        self.assertNotIn('Why these', text)

    def test_the_whole_map_is_never_left_out(self):
        need = [f'S{n}' for n in range(1, 25)] + ['whole']
        for lacks, says in ((['S3'], 'on'), (['whole'], 'stop'), (['S3', 'S4', 'S5'], 'stop'), ([], 'on')):
            with mock.patch.object(L, 'of_review', return_value=[{'part': 1 + L.SENDS}]):
                self.assertEqual(L.verdict(None, {'needed': need, 'missing': lacks, 'problem': None}), says, lacks)

    def test_spots_that_were_numbered_anew(self):
        """An editor adds a remark within a review: S1 is another place now, and a look at the old one does not count."""
        old, new = ({'S1': {'box': [n, 0, n + 9, 9]}, 'whole': {}} for n in (0, 500))
        part = lambda spots: {'start': 'x', 'spots': spots, 'cells_needed': list(spots), 'looked': {'opened': ['S1'], 'transcript': 'old'}}
        for before, missing in ((old, ['S1']), (new, [])):
            runs = [part(before), {**part(new), 'looked': None}]
            with mock.patch.object(L, 'of_review', return_value=runs), mock.patch.object(SN, 'last_run', return_value=runs[-1]), mock.patch.object(
                    SN, 'load'), mock.patch.object(SN, 'role_doc', return_value={}), mock.patch.object(SN, 'began', return_value=0), mock.patch.object(
                    SN, 'update_run'), mock.patch('tools.mapgen.sandbox.folder_of', return_value='.'), mock.patch.object(L, 'opened', return_value=['whole']):
                self.assertEqual(L.count(None, None)['missing'], missing)

    def test_the_message_of_an_alternate(self):
        e = {'cells_needed': ['S1', 'S2', 'whole'], 'cells_changed': 'all', 'spots': {'S1': {}, 'S2': {}, 'whole': {}}}
        text = '\n'.join(SN._needed(e))
        self.assertIn('needs 2 spots and one look at the whole map beside its original, not every cell: S1, S2, whole.', text)
        self.assertNotIn('Cells this review needs', text)
        self.assertEqual(SN._needed({**e, 'cells_all': 'the trim changed'})[0], 'All of it counts again: the trim changed.')

    def test_a_large_box_counts_only_its_drawn_cells(self):
        """Run fixes 3 (244's F003 made 81 needed cells of 34): an open finding's own cell and the drawn cells in its box;
        a box with nothing drawn in it is still looked at."""
        self.put('round.json', {'loop': 1, 'review': 2})
        self.put('findings.json', {'findings': [
            {'id': 'F001', 'status': 'open', 'cell': 'H-8', 'box': [64, 64, 64 + 8 * 128, 64 + 8 * 128]},
            {'id': 'F002', 'status': 'open', 'box': [1600, 1600, 1610, 1610]}]})                # M-13, nothing drawn
        self.assertEqual(L.needed(self.tmp.name, self.drawn, []),
                         ['A-1', 'B-2', 'C-3', 'D-4', 'E-5', 'F-6', 'H-8', 'M-13'])

    def test_a_full_review(self):
        every = ['A-1', 'B-2', 'C-3', 'D-4', 'E-5', 'F-6']
        self.assertEqual(L.needed(self.tmp.name, self.drawn, 'all'), every)
        self.put('round.json', {'loop': 1, 'review': 7})                      # the last of a loop is one like the others
        self.assertEqual(L.needed(self.tmp.name, self.drawn, ['B-2']), ['B-2', 'O-15'])
        self.assertIsNone(L.needed(self.tmp.name, None, 'all'))               # the cut failed: not "nothing to see"

    def test_the_cells_the_game_map_draws_are_named(self):
        """Fixes of 2026-12-20 (9): the needed cells where the game's map draws shapes and ours nothing are named."""
        text = '\n'.join(SN._needed({'cells_needed': ['B-2', 'C-5'], 'cells_game_only': ['C-5']}))
        self.assertIn('Cells this review needs (2): B-2, C-5.', text)
        self.assertIn("the game's map draws shapes where our map has nothing in: C-5", text)
        self.assertNotIn("game's map", '\n'.join(SN._needed({'cells_needed': ['B-2']})))

    def test_a_box_that_is_none(self):
        for bad in ('H-8', [1, 2, 3], [1, 2, 3, None], [1, 2, 3, float('nan')], {'x': 1}):
            self.put('round.json', {'loop': 1, 'review': 2, 'handoffs': [{'id': 'h', 'text': 'x', 'applies_to': {'box': bad}}]})
            self.assertEqual(L.needed(self.tmp.name, self.drawn, ['B-2']), ['B-2', 'O-15'], bad)


class TestSentBack(Base):
    """A reviewer that is sent back goes on with the same review: it is never counted twice."""
    def setUp(self):
        super().setUp()
        self.need = TEN

    def opens(self, k, *cells, part=1):
        self.can('reviewer', k if part == 1 else f'{k}-{part}', opened__txt=' '.join(cells) or 'none')

    def once(self, reviews=1):
        """One review in every book that counts them."""
        self.assertEqual(len(SN.runs(self.b, 'reviewer')), reviews)
        self.assertEqual(len(R.record(self.b)['loops'][0]['rounds']), reviews)
        self.assertEqual([(x['round'], x.get('sends', 1)) for x in F.load(self.b)['rounds']],
                         [(k, 1) for k in range(reviews)])
        doc = SN.load(self.b)
        self.assertEqual([(x['n'], x['sends']) for x in doc['rounds']], [(k, 1) for k in range(reviews)])
        self.assertEqual(doc['round'], reviews - 1)
        self.assertIn(f'{reviews} of 8 reviews', R.summary(self.b))

    def test_every_cell_opened(self):
        self.review(1)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), BUILD)
        self.assertIn('cells: 10 of 10 needed cells opened', text)
        self.assertNotIn('parts', SN.last_run(self.b, 'reviewer'))
        self.once()

    def test_one_missing_is_sent_back_once(self):
        """The cells of both parts add up, the findings of the file as it is at the end are merged once, and the next
        review has the next number."""
        self.review(1, [LOW])
        self.opens(1, *TEN[:9])
        self.can('reviewer', '1-2', **{'review-delta.json': json.dumps(TR.delta([LOW, MED]))})        # sent again, with more
        self.opens(1, 'J-5', part=2)
        self.review(2, changes=[{'id': 'F002', 'status': 'fixed', 'why': 'drawn'}])
        merge = F.merge_delta
        with mock.patch('tools.mapgen.findings.merge_delta', side_effect=merge) as merged:
            code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(merged.call_count, 2)                                # one a review
        self.assertEqual(self.ran(), BUILD + ['reviewer1', 'cartographer2', 'decorator2', 'reviewer2'])
        self.assertIn('9 of 10 needed cells opened; not: J-5', text)
        self.once(2)
        self.assertEqual([f['id'] for f in F.load(self.b)['findings']], ['F001', 'F002'])
        self.assertEqual([len([h for h in f['history'] if h['round'] == 0]) for f in F.load(self.b)['findings']], [1, 1])
        one = SN.runs(self.b, 'reviewer')[0]
        self.assertEqual((one['looked']['opened'], one['looked']['missing'], one['part']), (TEN, [], 2))
        msg = self.message('reviewer', '1-2')
        self.assertIn('SENT BACK: you opened no picture of 1 of the 10 cells this review needs: J-5.', msg)
        self.assertIn('still the same review', msg)
        self.assertNotIn('Review r1', msg)
        self.assertIn('Review r1 of map 900/0 (at most 8 in a loop, from r0)', self.message('reviewer', 2))
        self.assertIn('| 1 | r0 | 10 of 10, sent back for the rest |', U.timings_md(self.b))

    def test_a_compaction_in_the_middle_of_the_pass(self):
        """The cells read before it go through the send-back; the parts are still one review, counted once."""
        self.review(1, [LOW])
        self.opens(1, *TEN[:4], 'compact', *TEN[4:])
        self.can('reviewer', '1-2', **{'review-delta.json': json.dumps(TR.delta([LOW]))})
        self.opens(1, *TEN[:4], part=2)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertIn('6 of 10 needed cells opened; not: A-5, B-5, C-5, D-5; the session was compacted', text)
        msg = self.message('reviewer', '1-2')
        self.assertIn('SENT BACK: you opened no picture of 4 of the 10 cells this review needs: A-5, B-5, C-5, D-5. '
                      'Your context was compacted', msg)
        self.assertIn('still the same review', msg)
        self.once()
        one = SN.runs(self.b, 'reviewer')[0]
        self.assertEqual((one['looked']['opened'], one['looked']['missing'], one['part']), (TEN, [], 2))

    def test_a_compaction_in_the_second_part(self):
        """It takes out what the first part read too: the same session, the same context."""
        self.review(1)
        self.opens(1, *TEN[:9])
        self.opens(1, 'compact', 'J-5', part=2)
        code, text = self.go()
        self.assertEqual(code, 1, text)
        self.assertIn('1 of 10 needed cells opened', text)
        self.assertEqual(self.ran(), BUILD + ['reviewer1'])
        self.assertEqual(F.load(self.b)['findings'], [])                      # nothing merged

    def test_a_part_with_a_transcript_of_its_own(self):
        """A part read from another transcript (agent-tool starts the sent-back part as a new agent, under the same
        session id): what the first part's transcript counted stays counted."""
        self.review(1)
        self.opens(1, *TEN[:5])
        self.opens(1, *TEN[5:9], part=2)
        real = U.Fake.transcript
        parts = iter(['a', 'b'])

        def own(launcher, bundle, role):
            p = real(launcher, bundle, role)
            if role != 'reviewer' or not os.path.exists(p):
                return p
            mine = f'{p}.{next(parts, "b")}'
            shutil.copyfile(p, mine)
            os.remove(p)                          # the next part's transcript starts empty
            return mine
        with mock.patch.object(U.Fake, 'transcript', own):
            code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertIn('9 of 10, sent back for the rest', U.timings_md(self.b))

    def test_the_last_review_sent_back(self):
        """It does not use up one of the 8, nor end the loop early."""
        with mock.patch.object(R, 'REVIEWS', 2):
            self.review(1, [MED])
            self.opens(1, *TEN[:5])
            self.review(2)
            self.opens(2, *TEN[:5])
            code, text = self.go()
            self.assertEqual(code, 0, text)
            self.once_of(2)
            self.assertEqual(SN.load(self.b)['end']['how'], '2 reviews; the fixes after r1 are not reviewed')

    def once_of(self, n):
        self.assertEqual(len(R.record(self.b)['loops'][0]['rounds']), n)

    def test_ninety_percent_is_enough_after_it(self):
        self.review(1)
        self.opens(1, *TEN[:2])
        self.opens(1, *TEN[2:9], part=2)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), BUILD + ['reviewer1'])
        self.once()
        self.assertIn('9 of 10, sent back for the rest', U.timings_md(self.b))

    def stopped_below(self):
        self.review(1, [MED])
        self.opens(1, *TEN[:2])
        self.opens(1, *TEN[2:8], part=2)
        code, text = self.go()
        self.assertEqual(code, 1, text)
        self.assertEqual(self.ran(), BUILD + ['reviewer1'])
        self.assertIn('8 of 10 needed cells opened; not: I-5, J-5: the coordinator decides', text)
        self.assertEqual(F.load(self.b)['findings'], [])                      # nothing merged
        self.assertEqual(A.next_step(self.b)['step'], 'coordinator')
        code, text = self.go()                                                # run again: it waits, and says the same
        self.assertEqual((code, self.ran()), (1, []))

    def test_below_it_the_coordinator_accepts(self):
        self.stopped_below()
        acc = R.accept(self.b, 'reviewer', 'Bev', 'two cells of open sea')
        self.assertEqual((acc['stage'], acc['failure']), ('reviewer', 'loop-1-r0-cells'))
        self.review(2, changes=FIXED)
        self.opens(2, *TEN)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), ['cartographer2', 'decorator2', 'reviewer2'])
        self.once(2)
        self.assertIn('reviewer, loop 1: accepted by Bev', '\n'.join(R.accepted_md(self.b)))
        with self.assertRaises(SystemExit):
            R.accept(self.b, 'reviewer', 'Bev', 'again')

    def test_below_it_the_coordinator_sends_it_back_once_more(self):
        self.stopped_below()
        R.once_more(self.b, 'Bev')
        self.opens(1, 'I-5', 'J-5', part=3)
        self.review(2, changes=FIXED)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), ['reviewer1', 'cartographer2', 'decorator2', 'reviewer2'])
        self.assertIn('2 of the 10 cells this review needs: I-5, J-5', self.message('reviewer', '1-3'))
        self.once(2)
        with self.assertRaises(SystemExit):
            R.once_more(self.b, 'Bev')

    def test_the_command(self):
        self.stopped_below()
        with contextlib.chdir(self.root), mock.patch('tools.mapgen.cli.Bundle', return_value=self.b), \
                mock.patch('builtins.print') as said:
            self.assertEqual(cli.main(['review', '900', '--again', '--by', 'Bev']), 0)
        self.assertIn('goes back to the reviewer once more', said.call_args[0][0])
        self.assertEqual(L.verdict(self.b, SN.last_run(self.b, 'reviewer')['looked']), 'back')

    def test_no_transcript_stops_for_the_coordinator(self):
        """It is not "read everything", and not worth a send-back either: nobody could count that one."""
        self.review(1)
        self.opens(1, 'no-transcript')
        code, text = self.go()
        self.assertEqual(code, 1, text)
        self.assertEqual(self.ran(), BUILD)
        self.assertIn('there is no transcript of its session', text)
        self.assertIn('mapgen accept 900/0 reviewer', text)
        self.assertEqual(F.load(self.b)['rounds'], [])
        R.accept(self.b, 'reviewer', 'Bev', 'it lists them')
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.once()

    def test_again_without_a_transcript_is_once(self):
        """The coordinator's one --again is one part, not also the send-back mg had left."""
        self.review(1)
        for part in (1, 2, 3):
            self.opens(1, 'no-transcript', part=part)
        self.assertEqual(self.go()[0], 1)
        R.once_more(self.b, 'Bev')
        code, text = self.go()
        self.assertEqual((code, SN.last_run(self.b, 'reviewer')['part']), (1, 2), text)

    def test_an_accept_is_for_the_map_it_was_given_on(self):
        self.stopped_below()
        R.accept(self.b, 'reviewer', 'Bev', 'it is fine')
        got = SN.last_run(self.b, 'reviewer')['looked']
        self.assertEqual(L.verdict(self.b, got), 'on')
        e = SN.last_run(self.b, 'reviewer')
        SN.start_run(self.b, 'reviewer', '.', loop=e['loop'], review=e['review'], map='edited', cells_needed=TEN)
        none = {'needed': TEN, 'opened': [], 'missing': TEN, 'problem': None}
        self.assertEqual((L.sent(self.b), L.verdict(self.b, none)), (0, 'back'))
        self.assertEqual(L.verdict(self.b, {**none, 'problem': 'no transcript'}), 'stop')

    def test_a_review_from_before_the_count(self):
        """run.json of an older mg: the cells it told the reviewer, not every drawn one."""
        self.review(1)
        self.go()
        SN.start_run(self.b, 'reviewer', '.', loop=1, review=2, cells_changed=['A-5'])
        folder = sandbox.folder_of(self.b, 'reviewer')
        with open(os.path.join(folder, 'views', 'cells', 'index.json'), 'w') as fh:
            json.dump({'drawn': TEN}, fh)
        osys.remove(os.path.join(folder, 'round.json'))                        # agent-in's, read-only
        with open(os.path.join(folder, 'round.json'), 'w') as fh:
            json.dump({'loop': 1, 'review': 2}, fh)
        self.assertEqual(L.count(self.b, None)['needed'], ['A-5'])

    def test_the_second_part_of_a_new_session(self):
        """The first part had to start a new session: the second resumes that one, with the short message."""
        self.review(1)
        self.opens(1, *TEN[:5])
        real = A.looked_enough

        def new(*a, **kw):
            if SN.last_run(self.b, 'reviewer').get('part', 1) == 1:
                SN.update_run(self.b, 'reviewer', new_session=True)
            return real(*a, **kw)
        with mock.patch.object(A, 'looked_enough', new):
            code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertNotIn('New session', self.message('reviewer', '1-2'))
        self.assertIn('SENT BACK', self.message('reviewer', '1-2'))

    def test_the_hour_the_clocks_repeat(self):
        e = {'start': '2026-10-25T02:30:00', 'start_s': 1792888200.0}
        self.assertEqual(SN.began(e), 1792888200.0)
        self.assertEqual(SN.began({'start': SN.stamp(1.8e9)}), 1.8e9)
        self.assertAlmostEqual(SN.start_run(self.b, 'surveyor', '.')['start_s'], time.time(), delta=5)

    def test_the_cut_failed(self):
        self.review(1)
        with mock.patch('tools.mapgen.sandbox.cut_cells', return_value=('the cell pictures failed', 'all')):
            code, text = self.go()
        self.assertEqual(code, 1, text)
        self.assertIn('nobody knows which cells are drawn', text)

    def test_mg_stops_between_the_two(self):
        """Wherever it stops, the next step goes on with the same part of the same review."""
        for at in ('advance.go_back', 'sandbox.set_start', 'session.message', 'run.Fake.open', 'run.Fake.launch',
                   'session.clear_done', 'advance.relaunch'):
            with self.subTest(at):
                self.tearDown()
                self.setUp()
                self.need = TEN
                self.review(1, [LOW])
                self.opens(1, *TEN[:5])
                self.can('reviewer', '1-2', **{'review-delta.json': json.dumps(TR.delta([LOW, MED]))})
                self.opens(1, *TEN[5:], part=2)
                self.review(2, changes=[{'id': 'F002', 'status': 'fixed', 'why': 'drawn'}])
                module, name = f'tools.mapgen.{at}'.rsplit('.', 1)
                holder = U.Fake if 'Fake' in at else __import__(module, fromlist=[name])
                real = getattr(holder, name)

                def die(*a, **kw):
                    if (SN.last_run(self.b, 'reviewer') or {}).get('part') == 2:
                        raise KeyboardInterrupt
                    return real(*a, **kw)
                with mock.patch.object(holder, name, die), self.assertRaises(KeyboardInterrupt):
                    self.go()
                self.assertTrue(SN.part_due(SN.last_run(self.b, 'reviewer')))
                self.assertEqual(F.load(self.b)['rounds'], [])
                code, text = self.go()
                self.assertEqual(code, 0, text)
                self.assertEqual(self.ran(), ['reviewer1', 'cartographer2', 'decorator2', 'reviewer2'])
                self.once(2)
                self.assertEqual([f['id'] for f in F.load(self.b)['findings']], ['F001', 'F002'])
                self.assertEqual(SN.runs(self.b, 'reviewer')[0]['part'], 2)

    def test_mg_stops_once_the_second_part_has_ended(self):
        for at in ('looked.count', 'session.figures', 'sandbox.take_out', 'sandbox._review_taken'):
            with self.subTest(at):
                self.tearDown()
                self.setUp()
                self.need = TEN
                self.review(1, [MED])
                self.opens(1, *TEN[:5])
                self.review(2, changes=FIXED)
                module, name = f'tools.mapgen.{at}'.rsplit('.', 1)
                holder = __import__(module, fromlist=[name])
                real = getattr(holder, name)

                def die(*a, **kw):
                    if (SN.last_run(self.b, 'reviewer') or {}).get('part') == 2:
                        raise KeyboardInterrupt
                    return real(*a, **kw)
                with mock.patch.object(holder, name, die), self.assertRaises(KeyboardInterrupt):
                    self.go()
                code, text = self.go()
                self.assertEqual(code, 0, text)
                self.assertEqual(self.ran(), ['cartographer2', 'decorator2', 'reviewer2'])
                self.once(2)
                self.assertEqual(len(F.load(self.b)['findings']), 1)
                self.assertEqual(len(SN.runs(self.b, 'reviewer')[0]['parts']), 2)

    def test_the_second_part_fails(self):
        """A usage limit in it: the same part goes on, with the same message."""
        self.review(1)
        self.opens(1, *TEN[:5])
        self.can('reviewer', '1-2', exit='1', reply__txt='usage limit')
        code, text = self.go()
        self.assertEqual(code, 1, text)
        self.assertIn('usage limit', text)
        os.remove(os.path.join(self.canned.name, 'reviewer-r0-2', 'exit'))
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), ['reviewer1'])
        self.once()

    def test_a_refused_file_is_the_same_review_too(self):
        """agent-out refuses the file of the sent-back reviewer: its next run counts the cells opened before, and is not
        sent back a second time."""
        self.can('reviewer', 1, **{'review-delta.json': '[]'})
        self.opens(1, *TEN[:5])
        self.opens(1, *TEN[5:9], part=2)
        self.review(2)
        self.opens(2, 'A-5')
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), BUILD + ['reviewer1', 'reviewer2'])
        self.assertEqual(len(R.record(self.b)['loops'][0]['rounds']), 1)
        self.assertEqual(SN.last_run(self.b, 'reviewer')['looked']['missing'], ['J-5'])

    def test_by_hand(self):
        """An agent the coordinator started: its transcript is found by the id it noted; without one it decides."""
        self.review(1)
        self.said = []
        U.launcher_of(self.b, 'fake', self.canned.name, self.root)
        while (A.in_flight(self.b) or [''])[0] != 'reviewer':
            self.assertEqual(self.step(launcher=U.Fake()), 0, self.said)
        SN.update_run(self.b, 'reviewer', launched='agent-tool')
        SN.clear_done(self.b, 'reviewer')
        self.assertEqual(self.step(launcher=A.ByHand(), done='reviewer'), 1)
        self.assertIn('no transcript', self.said[-1])
        self.assertIn('run note 900/0 --role reviewer --agent-id ID', self.said[-1])
        R.accept(self.b, 'reviewer', 'Bev', 'I watched it')
        self.assertEqual(self.step(launcher=A.ByHand()), 0, self.said)
        self.once()

    def test_by_hand_with_its_transcript(self):
        """The noted id finds it, for both parts; the reviewer's message is printed again for the second."""
        self.review(1)
        self.opens(1, *TEN[:5])
        self.said = []
        U.launcher_of(self.b, 'fake', self.canned.name, self.root)
        while (A.in_flight(self.b) or [''])[0] != 'reviewer':
            self.assertEqual(self.step(launcher=U.Fake()), 0, self.said)
        home = tempfile.TemporaryDirectory()
        self.addCleanup(home.cleanup)
        log = os.path.join(home.name, 'projects', 'p', 's', 'subagents', 'agent-a1.jsonl')
        os.makedirs(os.path.dirname(log))
        shutil.copy(U.Fake().transcript(self.b, 'reviewer'), log)
        SN.update_run(self.b, 'reviewer', launched='agent-tool')
        U.note_agent(self.b, 'reviewer', 'a1')
        with mock.patch.dict(os.environ, {'CLAUDE_CONFIG_DIR': home.name}):
            self.assertEqual(self.step(launcher=A.ByHand(), done='reviewer'), 0, self.said)
            self.assertIn('SENT BACK', self.said[-1])
            self.assertTrue(any('run note 900/0 --role reviewer' in x for x in self.said))
            U.Fake().open(self.b, TEN[5:])
            shutil.copy(U.Fake().transcript(self.b, 'reviewer'), log)
            self.assertEqual(self.step(launcher=A.ByHand(), done='reviewer'), 0, self.said)
        self.once()
        self.assertEqual(SN.last_run(self.b, 'reviewer')['looked']['missing'], [])


class TestFigures(Base):
    """The time and cost of both parts, under the one review."""
    def claude(self, usd, ms, ended, **kw):
        """The session has ended: claude's result, with the totals of the whole session."""
        e = SN.last_run(self.b, 'reviewer')
        with open(os.path.join(self.b.root, SN.SESSIONS, SN.stem('reviewer', e) + '.json'), 'w') as fh:
            json.dump({'session_id': 's', 'total_cost_usd': usd, 'duration_api_ms': ms, 'duration_ms': 1000, 'num_turns': 5,
                       'usage': {'output_tokens': 10}}, fh)
        with open(SN.done_path(self.b, 'reviewer'), 'w') as fh:
            fh.write('0')
        os.utime(SN.done_path(self.b, 'reviewer'), (ended, ended))
        SN.update_run(self.b, 'reviewer', launched='claude-p')

    def test_both_parts(self):
        os.makedirs(os.path.join(self.b.root, SN.SESSIONS))
        t, how = time.time() - 1000, U.ClaudeP()
        with mock.patch.object(U.SN, 'now', return_value=SN.stamp(t)):
            SN.start_run(self.b, 'reviewer', '.', why='review')
        self.claude(1.0, 60000, t + 100)
        for _ in (0, 1):                                                      # stopped and read again: the same
            SN.figures(self.b, 'reviewer', wall_s=100.0, start=SN.stamp(t), **how.result(self.b, 'reviewer'))
        e = SN.last_run(self.b, 'reviewer')
        first = {k: e[k] for k in ('start', *SN.ADDED, 'usage', 'session_total') if k in e}
        SN.update_run(self.b, 'reviewer', part=2, parts=[first], part_start=SN.stamp(t + 500))
        self.claude(1.4, 75000, t + 540)
        for _ in (0, 1):
            SN.figures(self.b, 'reviewer', wall_s=40.0, start=SN.stamp(t + 500), **how.result(self.b, 'reviewer'))
        e = SN.last_run(self.b, 'reviewer')
        self.assertEqual((e['wall_s'], e['num_turns'], e['usage']), (140.0, 10, {'output_tokens': 20}))
        self.assertAlmostEqual(e['cost_usd'], 1.4)                            # not 2.4: claude counts on
        self.assertEqual((e['duration_api_ms'], e['start']), (75000, SN.stamp(t)))
        rows = [r for r in U.timing_rows(self.b) if r[1] == 'reviewer']
        self.assertEqual([(r[2], r[3], r[4], r[6], r[7], r[8]) for r in rows],
                         [('r0', 'review', 100.0, 60.0, 5, 1.0), ('r0, sent back', 'cells', 40.0, 15.0, 5, 0.4)])
        self.assertIn('| reviewer | 1 | 2.3 | 1.2 | 10 | 1.40 |', U.timings_md(self.b))
        # the next review, the same session
        SN.start_run(self.b, 'reviewer', '.', why='review')
        self.claude(2.0, 80000, t + 900)
        got = how.result(self.b, 'reviewer')
        self.assertEqual((round(got['cost_usd'], 2), got['duration_api_ms']), (0.6, 5000))
        self.assertIn('| reviewer | 2 | 2.3 |', U.timings_md(self.b))           # two reviews: the sent-back part is none

    def test_runs_of_before(self):
        """run.json from before 2026-12-20 holds claude's totals as each run's cost (245 and 246)."""
        for usd in (1.97, 2.73, 7.47):
            SN.start_run(self.b, 'reviewer', '.', cost_usd=usd, duration_api_ms=usd * 1000)
        SN.start_run(self.b, 'reviewer', '.', cost_usd=0.5, duration_api_ms=10, new_session=True)
        rows = [r[8] for r in U.timing_rows(self.b) if r[1] == 'reviewer']
        self.assertEqual(sorted(rows), sorted([1.97, 0.76, 4.74, 0.5]))
        self.assertIn('| 7.97 |', U.timings_md(self.b))


if __name__ == '__main__':
    unittest.main()
