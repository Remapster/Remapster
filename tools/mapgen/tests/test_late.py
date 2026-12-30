"""An original that changed after its alternate was made (SPEC 46): the three versions made into one, the list of late alternates and
`mapgen patch --update`."""
import contextlib
import io
import json
import os
import shutil
import unittest
from unittest import mock

from tools.mapgen import alternate as AL, brief as B, frame, late as L, merge as M, notes as N, params, svgpatch as P
from tools.mapgen.imgio import json_text
from tools.mapgen.tests import test_alternate as TA
from tools.mapgen.tests.test_alternate import ALTERNATE, DECOR, DRAWING, FAR, LABELS, ORIGINAL

SVG = '<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">{}</svg>'


def sheet(**groups):
    """An SVG of groups of small circles: sheet(a='1 2', b='3')."""
    return P.layout(SVG.format(''.join(f'<g id="{g}">' + ''.join(f'<circle id="{i}" cx="{ord(i[0])}" cy="9" r="{i[1:] or 1}"/>' for i in ids.split()) + '</g>'
                                       for g, ids in groups.items())).replace('id="x5"', 'id="x"').replace('id="x7"', 'id="x"'))


def order(text):
    return {g[0]: ' '.join(g[2]) for g in M.pieces(text)[1]}


class Merge(unittest.TestCase):
    def test_each_side_s_change(self):
        got, told = M.svg(sheet(a='p q r'), sheet(a='p q s'), sheet(a='t p q r'))        # one takes r out and draws s, the other adds t
        self.assertEqual((order(got), told), ({'a': 't p q s'}, []))
        got, told = M.svg(sheet(a='p q r'), sheet(a='r p q'), sheet(a='p q r u'))        # one lays r at the bottom
        self.assertEqual((order(got), told), ({'a': 'r p q u'}, []))

    def test_both_changed_it(self):
        """The alternate's stays, and it is named."""
        a, c, b = sheet(a='p x'), sheet(a='p x5'), sheet(a='p x7')
        got, told = M.svg(a, c, b)
        self.assertEqual((got, told), (c, [('both changed it', 'x')]))
        self.assertEqual(M.svg(a, c, sheet(a='p'))[1], [('both changed it, gone in the original', 'x')])
        got, told = M.svg(a, sheet(a='p'), b)
        self.assertEqual((order(got), told), ({'a': 'p'}, [('both changed it, gone in the alternate', 'x')]))
        self.assertEqual(M.svg(a, c, c), (c, []))                                        # the same change

    def test_the_groups(self):
        a = sheet(a='p q', b='r')
        got, told = M.svg(a, sheet(a='p', b='r q'), sheet(a='p q', b='r', d='s'))
        self.assertEqual((order(got), told), ({'a': 'p', 'b': 'r q', 'd': 's'}, []))
        got, told = M.svg(a, sheet(a='p q', b='r s'), sheet(a='p q'))                    # the group goes, with a new piece of the alternate in it
        self.assertEqual(order(got), {'a': 'p q', 'b': 's'})
        self.assertEqual(told, [('a group that one side took out stays, for what the other changed', 'b')])
        level = a.replace('id="b"', 'id="b" data-level="1"')
        self.assertIn(('one side changed the group, the other a piece in it', 'b'), M.svg(a, sheet(a='p q', b='r s'), level)[1])

    def test_the_drawing_order(self):
        self.assertEqual(M.svg(sheet(a='p q r'), sheet(a='q r p'), sheet(a='r p q'))[1][0][1], 'p')     # both moved p, elsewhere
        got, told = M.svg(sheet(a='p q r'), sheet(a='p q s r'), sheet(a='r p q'))        # s lies under r here, r went under all there
        self.assertEqual((order(got), told), ({'a': 'r p q s'}, [('its place in the drawing order', 'r')]))

    def test_both_moved_it(self):
        a = sheet(a='p q', b='r', d='s')
        self.assertEqual(M.svg(a, sheet(a='p', b='r q', d='s'), sheet(a='p', b='r', d='s q'))[1], [('both moved it to another group', 'q')])
        self.assertIn(('both moved the group', 'd'), M.svg(a, sheet(d='s', a='p q', b='r'), sheet(a='p q', d='s', b='r'))[1])

    def test_gone_on_one_side_and_moved_on_the_other(self):
        """The alternate's state stays, and it is named."""
        a, gone = sheet(a='p q r', b='s'), sheet(a='p r', b='s')
        for there in (sheet(a='p r', b='s q'), sheet(a='q p r', b='s')):                 # another group, the bottom of its own
            got, told = M.svg(a, there, gone)
            self.assertEqual((order(got), told), (order(there), [('both changed it, gone in the original', 'q')]))
            got, told = M.svg(a, gone, there)
            self.assertEqual((order(got), told), (order(gone), [('both changed it, gone in the alternate', 'q')]))

    def test_gone_on_one_side_and_exchanged_on_the_other(self):
        """Of two that changed places either may be the one that moved: both count, pieces and groups."""
        a, swapped = sheet(a='p q r s'), sheet(a='p r q s')
        for i in 'qr':
            gone = sheet(a='p q r s'.replace(i + ' ', ''))
            self.assertEqual(M.svg(a, swapped, gone), (swapped, [('both changed it, gone in the original', i)]))
            self.assertEqual(M.svg(a, gone, swapped), (gone, [('both changed it, gone in the alternate', i)]))
        a, swapped = sheet(a='p', b='q r', d='s'), sheet(b='q r', a='p', d='s')
        for k, gone in (('a', sheet(b='q r', d='s')), ('b', sheet(a='p', d='s'))):
            self.assertEqual(M.svg(a, swapped, gone), (swapped, [('a group that one side took out stays, for what the other changed', k)]))
            self.assertEqual(M.svg(a, gone, swapped), (gone, [('both changed the group, gone in the alternate', k)]))
        got, told = M.svg(sheet(a='p q r s'), sheet(a='q r s p'), sheet(a='p r s'))      # only p moved: q goes without a word
        self.assertEqual((order(got), told), ({'a': 'r s p'}, []))

    def test_what_cannot_be_told_apart(self):
        for bad in (sheet(a='p p'), sheet(a='p', b='p'), sheet(a='p').replace(' id="p"', '')):
            with self.assertRaises(M.Unclear):
                M.svg(sheet(a='p'), sheet(a='p'), bad)
        with self.assertRaisesRegex(M.Unclear, 'the id tower would be there twice'):
            M.svg(sheet(a='p'), sheet(a='p tower'), sheet(a='p', tower='q'))

    def test_an_attribute_with_a_bracket(self):
        a, b = (sheet(a=x).replace('id="a"', 'id="a" data-name="A > B"') for x in ('p', 'p q'))
        self.assertEqual(M.svg(a, a, b), (b, []))

    def test_labels(self):
        label = lambda i, text='', **k: {'id': i, 'text': text, **k}
        a = [label('p'), label('q'), label('r'), label('s'), label('out', type='exit')]
        c = [label('p'), label('q', 'mine'), label('s', 'mine'), label('out2', type='exit')]
        b = [label('p', 'new'), label('q', 'new'), label('r'), label('t'), label('out', 'new', type='exit')]
        got, told = M.labels(a, c, b)
        self.assertEqual(got, [label('p', 'new'), label('q', 'mine'), label('s', 'mine'), label('out2', type='exit'), label('t')])
        self.assertEqual(told, [('both changed it', 'q'), ('both changed it, gone in the original', 's')])


class Changed(TA.Alternate):
    """900/0 has a corner of wall-1 of its own, and a fountain moved by 8 px. Both are on origin/master."""
    def setUp(self):
        super().setUp()
        self.start()
        self.edit()
        self.edit('decor.svg')
        AL.ready(self.b)
        self.commit('the alternate')
        self.git('update-ref', N.MAIN, 'HEAD')

    def change(self, title='The original changes (#7)', **files):
        """A later version of the original on origin/master: {drawing, decor or labels: its text}."""
        names = {'drawing': 'drawing.svg', 'decor': 'decor.svg', 'labels': 'labels.json'}
        for k, text in files.items():
            self.write(self.of, names[k], text)
        self.commit(title)
        self.git('update-ref', N.MAIN, 'HEAD')


class Limits(Changed):
    """frame.limits: the original was drawn anew, with today's limits."""
    def test_its_own_until_it_has_the_new_drawing(self):
        old, new = dict(params.FORMER), {k: params.DEFAULTS[k] for k in params.LIMITS}
        for b, has in ((self.b, old), (self.of, old)):
            b.write_json({'params': {**params.DEFAULTS, **has}}, 'frame.json')
        self.assertEqual(frame.limits(self.b, self.b.repo), old)
        self.of.write_json({'params': {**params.DEFAULTS, **new}}, 'frame.json')
        self.change(drawing=DRAWING.replace(FAR, 'M1200,1200 L1450,1200'))
        self.assertEqual(frame.limits(self.b, self.b.repo), old)
        L.update(self.b)
        self.assertEqual(frame.limits(self.b, self.b.repo), new)


class Late(Changed):
    def goes(self):
        doc = L.late(self.b, False)
        return doc and {p['id']: (p['what'], p['goes']) for p in doc['pieces']}

    def test_a_pull_request_of_another_repository(self):
        """The history of a repository that moved names the old one's pull requests in full. Their numbers are none of this one's."""
        for title, pr, said in (('Merge pull request #7 from a/b\n\nThe walls', 7, 'The walls'),
                                ('Merge pull request AkadenTK/Remapster#7 from a/b\n\nThe walls', None, 'The walls'),
                                ('The walls (AkadenTK/Remapster#7)', None, 'The walls (AkadenTK/Remapster#7)'),
                                ('By hand', None, 'By hand')):
            with self.subTest(title):
                self.change(title, drawing=DRAWING.replace('L880,272', f'L880,{300 + len(title)}'))
                doc = L.late(self.b, False)
                self.assertEqual([(x['pr'], x['title']) for x in doc['changed_by']][0], (pr, said))
                self.assertIn('#7' if pr else doc['changed_by'][0]['commit'][:9], L.text(doc)[0])

    def test_three_places(self):
        """One that both changed, one near a change of the alternate, one far from all: the list, then the update."""
        near = '<path id="wall-9" class="rm-s-wall_built" d="M896,60 L896,90"/></g>'
        labels = json.loads(json_text(LABELS))
        labels['labels'][0]['label']['text'] = 'Great Fountain'
        self.change(drawing=DRAWING.replace('L880,272', 'L880,300').replace(FAR, 'M1200,1200 L1450,1200 L1450,1300').replace('</g>', near),
                    labels=json_text(labels))
        doc = L.late(self.b, False)
        self.assertEqual(self.goes(), {'wall-1': ('changed', 'both'), 'wall-2': ('changed', 'in'), 'wall-9': ('new', 'look'),
                                       'fountain': ('changed', 'look')})     # the name lies beside the fountain that moved
        self.assertEqual(doc['decide'], [{'file': 'drawing.svg', 'id': 'wall-1', 'why': 'both changed it'}])
        self.assertEqual([(x['pr'], x['title']) for x in doc['changed_by']], [(7, 'The original changes (#7)')])
        self.assertEqual(next(p for p in doc['pieces'] if p['id'] == 'wall-9')['cell'], 'G-1')
        said = '\n'.join(L.update(self.b))
        self.assertIn('`wall-1` (drawing.svg): both changed it', said)
        now = self.read('drawing.svg')
        for has in ('L888,80 L880,272', 'M1200,1200 L1450,1200 L1450,1300', 'M896,60 L896,90'):
            self.assertIn(has, now)
        self.assertIn('cx="408"', self.read('decor.svg'))
        self.assertIn('Great Fountain', self.read('labels.json'))
        kept = [f for f in os.listdir(self.b.root) if f.startswith('update-')]
        with open(os.path.join(self.b.root, kept[0]), encoding='utf-8') as fh:
            self.assertIn('wall-9', fh.read())
        self.assertEqual(L.update(self.b), [f'{ALTERNATE}: nothing in {ORIGINAL} has changed since. The list of the last update is in '
                                            + os.path.join(self.b.root, kept[0])])
        self.commit('the update')
        self.git('update-ref', N.MAIN, 'HEAD')
        self.assertIsNone(L.late(self.b, False))
        for n in (*AL.FILES, AL.BUILT):                                      # and the patch alone gives it all again
            os.remove(os.path.join(self.b.zone, n))
        AL.ready(self.b)
        self.assertEqual(self.read('drawing.svg'), now)

    def test_two_new_pieces_with_one_id(self):
        """Each side has a new wall-5. Far apart they are two walls, and the original's gets a free id; close together somebody decides."""
        line = lambda x, y: f'<path id="wall-5" class="rm-s-wall_built" d="M{x},{y} L{x + 60},{y}"/></g>'
        self.write(self.b, 'drawing.svg', self.read('drawing.svg').replace('</g>', line(300, 1500), 1))
        AL.ready(self.b)
        self.commit('a wall of its own')
        self.git('update-ref', N.MAIN, 'HEAD')
        self.change(drawing=DRAWING.replace('</g>', line(1500, 1500), 1))
        doc = L.late(self.b, False)
        self.assertEqual((self.goes(), doc['dropped']), ({'wall-6': ('new', 'in')}, []))
        self.assertIn('under this new id, since the alternate has another `wall-5`', '\n'.join(L.text(doc)))
        self.assertEqual([M.free_id(i, {'wall-5', 'wall-12.3', 'floor-40', 'wall-ta1', 'oak'}) for i in ('wall-5', 'wall-ta1', 'ledge-ta1', 'oak')],
                         ['wall-13', 'wall-13', 'ledge-1', 'oak-2'])
        self.change(drawing=DRAWING.replace('</g>', line(300, 1504), 1))
        doc = L.late(self.b, False)
        self.assertEqual([(d['id'], d['what'], d['cell']) for d in doc['dropped']], [('wall-5', 'new', 'C-12')])
        L.update(self.b)
        self.assertNotIn('1504', self.read('drawing.svg'))
        _, rows, kept = L.last_dropped(self.b)
        self.assertRegex(rows[0], r'^- `wall-5` \(drawing.svg\): both changed it. New in the original, C-12, px \d+,150\d$')
        self.assertIn(rows[0], B.not_carried_over(self.b))
        with open(self.b.path('brief.md'), 'w'):
            os.utime(kept, (1, 1))                                          # the roles have read it
        self.change(drawing=DRAWING.replace('</g>', line(300, 1504), 1).replace(FAR, 'M1200,1200 L1450,1200'))
        L.update(self.b)
        self.assertEqual((L.last_dropped(self.b), B.not_carried_over(self.b)), (None, []))

    def test_an_id_that_another_piece_names(self):
        a = sheet(a='p')
        self.assertEqual(M.renamed(a, 'p', 'p-3'), a.replace('id="p"', 'id="p-3"'))
        self.assertIsNone(M.renamed(a.replace('cx=', 'clip-path="url(#p)" cx='), 'p', 'p-3'))

    def label(self, i, at, text):
        return {'id': i, 'type': 'place', 'anchor': {'map': at}, 'label': {'text': text}}

    def write_labels(self, b, *more):
        labels = json.loads(json_text(LABELS))
        labels['labels'] += more
        self.write(b, 'labels.json', json_text(labels))

    def test_an_update_stopped_after_the_labels(self):
        """The same command goes on, and brings no name twice."""
        self.write_labels(self.b, self.label('new', [300, 1500], 'Mine'))
        self.commit('a name of its own')
        self.git('update-ref', N.MAIN, 'HEAD')
        labels = json.loads(json_text(LABELS))
        labels['labels'].append(self.label('new', [1500, 1500], 'Theirs'))
        self.change(labels=json_text(labels), drawing=DRAWING.replace(FAR, 'M1200,1200 L1450,1200'))
        put = AL._put
        with mock.patch.object(AL, '_put', side_effect=lambda p, *a: put(p, *a) if p.endswith('labels.json') else (_ for _ in ()).throw(KeyError())), \
                self.assertRaises(KeyError):
            L.update(self.b)
        L.update(self.b)
        self.assertEqual([x['id'] for x in json.loads(self.read('labels.json'))['labels'] if x['id'].startswith('new')], ['new', 'new-2'])

    def test_a_label_an_editor_removed(self):
        """The original has it anew: it stays out, and is among what was not carried over, with its place."""
        labels = json.loads(self.read('labels.json'))
        self.write(self.b, 'labels.json', json_text({**labels, 'removed': [self.label('x', [300, 1500], 'Old Mill')]}))
        self.commit('without the mill')
        self.git('update-ref', N.MAIN, 'HEAD')
        theirs = json.loads(json_text(LABELS))
        theirs['labels'].append(self.label('mill', [310, 1500], 'Old Mill'))
        self.change(labels=json_text(theirs))
        L.update(self.b)
        self.assertEqual(L.last_dropped(self.b)[1], ['- `mill` (labels.json): an editor removed this label here. New in the original, B-12, px 310,1500'])

    def test_the_glow_of_a_kind(self):
        """Each kind for itself: the original's change comes over, unless the alternate has another value; that is told."""
        glow = lambda b, **kinds: self.write(b, 'labels.json', json_text({**LABELS, 'glow': {k: {'width_px': v} for k, v in kinds.items()}}))
        glow(self.of, place=1, tree=1, bush=1)
        glow(self.b, place=1, tree=7, bush=1)
        self.change()
        L.update(self.b)
        glow(self.of, place=2, tree=2, exit=2)
        self.change()
        said = '\n'.join(L.update(self.b))
        self.assertEqual(json.loads(self.read('labels.json'))['glow'], {'place': {'width_px': 2}, 'tree': {'width_px': 7}, 'exit': {'width_px': 2}})
        self.assertIn('`glow.tree` (labels.json): the alternate has another one', said)
        self.assertFalse(L.is_late(self.b))
        glow(self.of)
        self.change()
        L.update(self.b)
        self.assertEqual(json.loads(self.read('labels.json'))['glow'], {'tree': {'width_px': 7}})

    def test_two_updates_before_a_role_reads(self):
        """The second list has the first one's places too; not once a brief was made in between."""
        self.change(drawing=DRAWING.replace('L880,272', 'L880,300'))
        with mock.patch('time.strftime', return_value='20261229-100000'):
            L.update(self.b)
        first = L.last_dropped(self.b)
        self.assertIn('`wall-1`', first[1][0])
        self.change(drawing=DRAWING.replace('L880,272', 'L880,300').replace(FAR, 'M1200,1200 L1450,1200'))
        with mock.patch('time.strftime', return_value='20261229-110000'):
            L.update(self.b)
        self.assertEqual(L.last_dropped(self.b)[1], first[1])
        with open(self.b.path('brief.md'), 'w'):
            os.utime(L.last_dropped(self.b)[2], (1, 1))
        self.change(drawing=DRAWING.replace('L880,272', 'L880,300').replace(FAR, 'M1200,1200 L1460,1200'))
        with mock.patch('time.strftime', return_value='20261229-120000'):
            L.update(self.b)
        self.assertIsNone(L.last_dropped(self.b))

    def test_the_original_changes_a_piece_that_came_under_a_free_id(self):
        line = lambda i, x, y: f'<path id="{i}" class="rm-s-wall_built" d="M{x},{y} L{x + 60},{y}"/></g>'
        self.write(self.b, 'drawing.svg', self.read('drawing.svg').replace('</g>', line('wall-5', 300, 1500), 1))
        AL.ready(self.b)
        self.commit('a wall of its own')
        self.git('update-ref', N.MAIN, 'HEAD')
        self.change(drawing=DRAWING.replace('</g>', line('wall-5', 1500, 1500), 1))
        L.update(self.b)
        self.change(drawing=DRAWING.replace('</g>', line('wall-5', 1500, 1540), 1))
        L.update(self.b)
        self.assertIn("(the original's old one is `wall-6` here)", L.last_dropped(self.b)[1][0])

    def test_an_exit_s_name_is_told(self):
        """It is each map's own, so it does not go in, also when nothing else changed."""
        labels = json.loads(json_text(LABELS))
        labels['labels'].append({'id': 'way-out', 'type': 'exit', 'anchor': {'map': [200, 300]}, 'label': {'text': 'Way Out'}})
        self.change(labels=json_text(labels))
        self.assertIsNone(L.late(self.b, False))
        self.assertIn("`way-out` (labels.json): the names of the exits are each map's own. New in the original, B-2, px 200,300",
                      '\n'.join(L.update(self.b)))
        self.assertIn('way-out', L.last_dropped(self.b)[1][0])
        kept = os.listdir(self.b.root)
        L.update(self.b)
        self.assertEqual(os.listdir(self.b.root), kept)                      # the list is there already

    def test_a_wall_drawn_again_under_a_new_id(self):
        """The alternate took wall-2 out; the original has it anew as wall-7, which would come back: it stays out until somebody decides."""
        self.write(self.b, 'drawing.svg', self.read('drawing.svg').replace(next(x for x in self.read('drawing.svg').split('\n') if 'wall-2' in x) + '\n', ''))
        AL.ready(self.b)
        self.commit('wall-2 is not here')
        self.change(drawing=DRAWING.replace('wall-2', 'wall-7'))
        self.assertEqual(self.goes(), {'wall-2': ('gone', 'in'), 'wall-7': ('new', 'held')})
        said = '\n'.join(L.update(self.b))
        self.assertIn('To decide: 1, of them 1 new ones that stay out', said)
        self.assertIn('`wall-7` (drawing.svg): the alternate took out what was here. New in the original', L.last_dropped(self.b)[1][0])
        self.assertNotIn('wall-7', self.read('drawing.svg'))
        self.assertFalse(L.is_late(self.b))                                  # and stays out with the next one
        self.change(drawing=DRAWING.replace('wall-2', 'wall-7').replace('L880,272', 'L880,300'))
        L.update(self.b)
        self.assertNotIn('wall-7', self.read('drawing.svg'))

    def test_a_wall_the_alternate_drew_anew_itself(self):
        """Its own wall-9 stands for the wall-2 it took out, so nothing was taken out there."""
        self.write(self.b, 'drawing.svg', self.read('drawing.svg').replace('wall-2', 'wall-9'))
        AL.ready(self.b)
        self.commit('wall-9')
        self.change(drawing=DRAWING.replace('wall-2', 'wall-7'))
        self.assertEqual(self.goes()['wall-7'], ('new', 'look'))

    def test_a_red_arrow_at_an_exit_that_is_gone(self):
        exits = lambda *at: json_text({'type': 'FeatureCollection', 'features': [
            {'type': 'Feature', 'properties': {'kind': 'zone_line', 'dest_zone': 5}, 'geometry': {'type': 'Point', 'coordinates': p}} for p in at]})
        self.write(self.of, 'features.geojson', exits([100, 350], [350, 100]))        # in map units, 4 px each
        self.write(self.b, 'features.geojson', exits([351, 100]))
        arrow = lambda i, x, y: f'<use id="{i}" data-layer="decorations" href="#rm-one-way" x="{x}" y="{y}" width="50" height="18"/>'
        more = arrow('gone', 380, 1390) + arrow('there', 1380, 390) + arrow('far', 700, 1500)
        self.change(decor=DECOR.replace('</g>', more + '</g>', 1))
        self.assertEqual(self.goes(), {'gone': ('new', 'held'), 'there': ('new', 'in'), 'far': ('new', 'in')})
        self.assertEqual([(d['id'], d['why']) for d in L.late(self.b, False)['dropped']], [('gone', L.EXIT_GONE)])
        L.update(self.b)
        self.assertNotIn('id="gone"', self.read('decor.svg'))
        self.assertIn('id="there"', self.read('decor.svg'))

    def test_a_file_saved_anew_is_no_change(self):
        self.change(drawing=DRAWING.replace('\n    ', '\n\t').replace(FAR, 'm 1200.00,1200 h 200 v 100'))
        self.assertIsNone(L.late(self.b, False))
        before = self.files()
        L.update(self.b)
        self.assertEqual(self.files(), before)

    def test_what_changes_no_shape(self):
        """A group's level, and a piece laid over others."""
        row = f'    <path class="rm-s-wall_built" d="{FAR}" id="wall-2"/>\n'
        self.change(drawing=DRAWING.replace('data-name="Market Street"', 'data-name="Market"').replace(row, '').replace(
            '    <rect', row + '    <rect'))
        got = self.goes()
        self.assertEqual(got['wall-2'], ('moved', 'in'))
        self.assertEqual(got['market-street'], ('changed', 'both'))              # the alternate has a wall of its own in it
        L.update(self.b)
        self.assertLess(self.read('drawing.svg').index('wall-2'), self.read('drawing.svg').index('floor-1'))

    def test_another_look_counts_for_the_whole_piece(self):
        """A floor that also grew at its far end, under the corner the alternate moved."""
        self.change(drawing=DRAWING.replace('rm-f-floor_built" x="80" y="80" width="800" height="400"', 'rm-f-floor_field" x="80" y="80" width="800" height="404"'))
        self.assertEqual(self.goes(), {'floor-1': ('changed', 'look')})

    def test_the_colours_of_compose_are_no_change(self):
        style = lambda more: DRAWING.replace('  <g', f'<defs><style id="rm-tokens">\n.a{{fill:red}}\n</style>{more}</defs>\n  <g', 1)
        self.change(drawing=style(''))
        self.assertIsNone(L.late(self.b, False))
        self.change(drawing=style('<linearGradient id="dusk"/>'))
        self.assertEqual(self.goes(), {'defs': ('new', 'look')})

    def test_other_colours_of_compose_are_nothing_to_decide(self):
        style = lambda text, colour: text.replace('  <g', f'<defs><style id="rm-tokens">\n.a{{fill:{colour}}}\n</style></defs>\n  <g', 1)
        self.change(drawing=style(DRAWING, 'red'))
        L.update(self.b)
        self.change(drawing=style(DRAWING.replace(FAR, 'M1200,1200 L1440,1200'), 'grey'))
        L.update(self.b)
        self.assertIn('fill:grey', self.read('drawing.svg'))                 # the alternate had none of its own
        self.write(self.b, 'drawing.svg', self.read('drawing.svg').replace('fill:grey', 'fill:blue'))
        AL.ready(self.b)
        self.commit('the alternate with other colours')
        self.change(drawing=style(DRAWING.replace(FAR, 'M1200,1200 L1450,1200'), 'green'))
        doc = L.late(self.b, False)
        self.assertEqual((self.goes(), doc['decide']), ({'wall-2': ('changed', 'in')}, []))
        L.update(self.b)
        self.assertIn('fill:blue', self.read('drawing.svg'))
        self.assertIn('L888,80', self.read('drawing.svg'))

    def test_a_pull_over_an_edit(self):
        """Both the patch and the file are new: the update stops as every command does, and drops neither."""
        old = {n: self.read(n) for n in (*AL.FILES, AL.BUILT)}
        self.write(self.b, 'drawing.svg', self.read('drawing.svg').replace('L888,80', 'L900,80'))
        AL.ready(self.b)
        pulled = self.read(AL.PATCH)
        for n, x in old.items():
            self.write(self.b, n, x)
        self.write(self.b, AL.PATCH, pulled)
        self.write(self.b, 'drawing.svg', old['drawing.svg'].replace('L888,80', 'L870,80'))
        self.change(drawing=DRAWING.replace(FAR, 'M1200,1200 L1450,1200'))
        before = self.files()
        with self.assertRaisesRegex(SystemExit, 'Nothing was changed'):
            L.update(self.b)
        self.assertEqual(self.files(), before)

    def test_saved_while_it_reads(self):
        self.change(drawing=DRAWING.replace(FAR, 'M1200,1200 L1450,1200'))
        mine, patch, text = self.read('drawing.svg').replace('L888,80', 'L900,80'), self.read(AL.PATCH), L.text

        def slow(doc):
            self.write(self.b, 'drawing.svg', mine)
            return text(doc)
        with mock.patch('tools.mapgen.late.text', side_effect=slow), self.assertRaisesRegex(SystemExit, 'was saved while'):
            L.update(self.b)
        self.assertEqual((self.read('drawing.svg'), self.read(AL.PATCH)), (mine, patch))
        L.update(self.b)
        self.assertIn('L900,80', self.read('drawing.svg'))
        self.assertIn('M1200,1200 L1450,1200', self.read('drawing.svg'))

    def test_a_patch_nobody_here_can_read(self):
        """It does not stop the list."""
        self.write(self.b, AL.PATCH, self.read(AL.PATCH).replace('layout 1', 'layout 99'))
        self.commit('of a later mapgen')
        self.git('update-ref', N.MAIN, 'HEAD')
        self.assertIn('cannot', L.late(self.b, False))

    def test_an_alternate_without_labels(self):
        """It does not stop the list either."""
        os.remove(os.path.join(self.b.zone, 'labels.json'))
        self.change(drawing=DRAWING.replace(FAR, 'M1200,1200 L1450,1200'))
        self.assertIn('labels.json', L.late(self.b, False)['cannot'])

    def test_versions_that_cannot_be_merged(self):
        self.change(drawing=DRAWING.replace('wall-2', 'wall-1'))
        self.assertIn('twice', L.late(self.b, False)['cannot'])
        before = self.files()
        with self.assertRaisesRegex(SystemExit, 'Nothing was changed'):
            L.update(self.b)
        self.assertEqual(self.files(), before)

    def test_an_edit_not_yet_in_the_patch(self):
        """It goes in first, and is there after the update."""
        self.write(self.b, 'drawing.svg', self.read('drawing.svg').replace('L888,80', 'L900,80'))
        self.change(drawing=DRAWING.replace(FAR, 'M1200,1200 L1450,1200'))
        L.update(self.b)
        self.assertIn('L900,80', self.read('drawing.svg'))
        self.assertIn('M1200,1200 L1450,1200', self.read('drawing.svg'))

    def test_the_command(self):
        def run(*args):
            with contextlib.redirect_stdout(io.StringIO()) as out:
                self.assertEqual(L.main(args, self.root), 0)
            return out.getvalue()
        self.assertEqual(run(), f'{ALTERNATE}: as its original\n')
        self.assertEqual(run('--late'), 'none of the 1 alternates is late\n')
        self.assertEqual(json.loads(run('--late', '--json')), {'alternates': []})
        self.change(decor=DECOR.replace('r="20"', 'r="30"'))
        self.assertIn('To decide: 1', run('--late'))
        if shutil.which('rsvg-convert'):
            row, = json.loads(run('--late', '--json'))['alternates']
            self.assertEqual((row['map'], row['original']), (ALTERNATE, ORIGINAL))
            for path in row['pictures'].values():
                self.assertTrue(os.path.getsize(path))


class UpdateStopped(Changed, TA.Stopped):
    test_the_start = test_an_edit = test_force = test_a_build = None

    def test_an_update(self):
        def prepare():
            labels = json.loads(json_text(LABELS))
            labels['labels'][0]['label']['text'] = 'Great Fountain'
            self.change(drawing=DRAWING.replace(FAR, 'M1200,1200 L1450,1200'), labels=json_text(labels))

        def ends():
            self.assertIn('M1200,1200 L1450,1200', self.read('drawing.svg'))
            self.assertIn('Great Fountain', self.read('labels.json'))
        self.each_kill(prepare, lambda: L.update(self.b), ['L888,80', 'cx="408"'], ends)


if __name__ == '__main__':
    unittest.main()
