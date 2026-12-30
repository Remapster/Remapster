"""What an editor edited or removed on a map stays, whatever the agents' tools do (SPEC 50)."""
import copy
import json
import os
import tempfile
import unittest

from tools.mapgen import advance, byhand as B, compose, layout as LY, oldlabels as OL, ops, sandbox, session as SN, svgpatch as P
from tools.mapgen.agent import svgq
from tools.mapgen.imgio import json_text
from tools.mapgen.tests import test_alternate as TA, test_late as TL, test_run as TR


def lab(i, text=None, x=400, **more):
    return {'id': i, 'type': 'place', 'anchor': {'map': [x, 300]}, 'label': {'text': text or i.title()}, **more}


def doc(*labels, removed=()):
    return {'units': 'px', 'labels': list(labels), **({'removed': list(removed)} if removed else {})}


SVG = '<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">{}</svg>\n'
SHAPE = '<circle id="{0}" data-layer="landmarks" class="rm-s-landmark" cx="{1}" cy="300" r="20"{2}/>'
MINE, OUT = ' data-by-hand="1"', ' data-by-hand="removed" display="none"'


def decor(**areas):
    """decor.svg of areas of circles: decor(docks=[('tower', 400, MINE)])."""
    return SVG.format(''.join(f'<g id="{a}">' + ''.join(SHAPE.format(*s) for s in some) + '</g>' for a, some in areas.items()))


def shapes(text):
    """[(area, id, cx, mark)] of a decor.svg."""
    return [(e.getparent().get('id'), e.get('id'), int(e.get('cx')), e.get(B.SHAPE)) for e in LY.etree.fromstring(text).iter('{*}circle')]


class Labels(unittest.TestCase):
    mine = lab('shop', x=500, by_hand=True, look={'size': 1.2})
    old = doc(lab('square'), mine, lab('gate'), removed=[lab('well', 'The Old\nWell'), {'id': 'exit:z1', 'type': 'exit', 'label': {'text': 'Out'}}])

    def keep(self, *labels, old=None, **more):
        got, said = B.keep(old or self.old, {**doc(*labels), **more})
        return [x['id'] for x in got['labels']], got, said

    def test_what_was_left_alone(self):
        got, said = B.keep(self.old, copy.deepcopy(self.old))
        self.assertEqual((got, said), (self.old, []))
        plain = doc(lab('square'))
        self.assertEqual(B.keep(plain, plain), (plain, []))

    def test_a_label_by_hand_stands_as_it_was(self):
        for changed in (lab('shop', x=900), {**self.mine, 'look': {}}, {**self.mine, 'label': {'text': 'Smithy'}}):
            ids, got, said = self.keep(lab('square', x=20), changed, lab('gate'))
            self.assertEqual((ids, got['labels'][1], len(said)), (['square', 'shop', 'gate'], self.mine, 1))
            self.assertEqual(got['labels'][0]['anchor']['map'][0], 20)                # the rest is the role's
        ids, got, said = self.keep(lab('square'), lab('gate'))
        self.assertEqual((ids, got['labels'][1]), (['square', 'shop', 'gate'], self.mine))
        self.assertIn('`shop`', said[0])
        unmarked = {k: v for k, v in self.mine.items() if k != 'by_hand'}
        self.assertEqual(self.keep(unmarked)[1]['labels'][0], self.mine)                 # the mark comes back, and that is no news
        self.assertEqual(self.keep(unmarked)[2], [])

    def test_a_removed_label_stays_removed(self):
        ids, got, said = self.keep(self.mine, lab('well', 'Another'), lab('new-well', ' the old  WELL'), {'id': 'exit:z1', 'type': 'exit'}, lab('mill'))
        self.assertEqual((ids, got['removed'], len(said)), (['shop', 'mill'], self.old['removed'], 3))
        self.assertEqual(self.keep(self.mine, removed=[])[1]['removed'], self.old['removed'])
        self.assertNotIn('removed', B.keep(doc(lab('a')), doc(lab('a'), removed=[lab('b')]))[0])      # a list of the role's own counts for nothing

    def test_a_name_that_stands_twice(self):
        """One of two with the same words was removed: the other one, and a new one like it, may stand."""
        old = doc(lab('stairs-1', 'Stairs'), removed=[lab('stairs-2', 'Stairs')])
        self.assertEqual(self.keep(lab('stairs-1', 'Stairs'), lab('stairs-2', 'Stairs'), lab('stairs-3', 'Stairs'), old=old)[0], ['stairs-1', 'stairs-3'])
        old = doc(removed=[{**lab('exit:z1', 'Jeuno'), 'type': 'exit'}])
        self.assertEqual(self.keep({**lab('exit:z2', 'Jeuno'), 'type': 'exit'}, old=old)[0], ['exit:z2'])        # another exit to there

    def test_a_mark_of_an_agent_counts_for_nothing(self):
        self.assertNotIn('by_hand', self.keep(self.mine, lab('copy', by_hand=True))[1]['labels'][1])

    def test_an_older_file_in_map_units(self):
        old = {'labels': [lab('shop', x=100, by_hand=True)], 'removed': [lab('well')]}
        got = B.keep(old, doc())[0]
        self.assertEqual((got['labels'][0]['anchor']['map'], got['removed'][0]['anchor']['map']), ([400, 1200], [1600, 1200]))

    def test_put_back(self):
        """A file with nothing to put back keeps its bytes; one that cannot be read is for whoever reads it next."""
        old, same = json_text(self.old).encode(), json.dumps(self.old).encode()
        self.assertEqual(B.put_back('labels.json', old, same), (same, []))
        for bad in (b'{', b'{"labels": [1]}', b'[[]]', b'{"labels": {}}'):
            self.assertEqual(B.put_back('labels.json', old, bad)[1], [], bad)
        self.assertEqual(B.put_back('labels.json', None, same), (same, []))
        self.assertEqual(B.put_back('trim.json', old, b'{}'), (b'{}', []))

    def test_what_stays_of_a_map_that_starts_from_nothing(self):
        left = json.loads(B.left('labels.json', json_text(self.old).encode()))
        self.assertEqual(left, {**self.old, 'labels': [self.mine]})
        self.assertIsNone(B.left('labels.json', json_text(doc(lab('a'))).encode()))
        self.assertIsNone(B.left('labels.json', b'<<<'))

    def test_the_glow_of_a_kind_is_an_editor_s_alone(self):
        old = {**doc(lab('a')), 'glow': {'place': {'width_px': 3}}}
        for new in (doc(lab('a')), {**doc(lab('a')), 'glow': {'exit': {'strength': 1}}}, [lab('a')]):
            got, said = B.keep(old, new)
            self.assertEqual((got['glow'], len(said)), (old['glow'], 1))
            self.assertIn('place', said[0])
        self.assertEqual(B.keep(old, old), (old, []))
        self.assertNotIn('glow', B.keep(doc(lab('a')), old)[0])              # a role sets none
        self.assertEqual(json.loads(B.left('labels.json', json_text(old).encode())), {**old, 'labels': []})
        self.assertEqual(LY.px_labels(json.dumps({'labels': [], 'glow': old['glow']}))['glow'], old['glow'])

    def test_a_removed_exit_is_not_seeded_again(self):
        exits = {'exits': [{'id': f'exit:z{n}', 'type': 'exit', 'anchor': {'map': [9, 9]}, 'label': {'text': 'Out'}} for n in (1, 2)]}
        self.assertEqual(compose.exit_labels(self.old, exits)[1], ['exit:z2'])

    def test_the_decorator_s_tool_leaves_them_alone(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'out', 'labels.json')
            os.makedirs(os.path.dirname(path))
            with open(path, 'w') as fh:
                json.dump(self.old, fh)
            for args in (['rm', 'shop'], ['set', 'shop', 'label.wrap=9']):
                a = svgq.argparse.Namespace(labels=path, action=args[0], args=args[1:], json=False)
                with self.assertRaisesRegex(svgq.Wrong, 'an editor placed shop'):
                    svgq._labels_mod().cmd_label(a)
            with open(os.path.join(d, 'exits.json'), 'w') as fh:
                json.dump({'units': 'px', 'exits': [{'id': i, 'label': {'text': 'Out'}} for i in ('exit:z1', 'exit:z2')]}, fh)
            self.assertEqual([e['id'] for e in svgq.exit_labels(path)], ['exit:z2'])


class Decor(unittest.TestCase):
    old = decor(docks=[('pier', 100, ''), ('tower', 400, MINE), ('crane', 500, OUT)], market=[('well', 700, MINE)])

    def test_what_was_left_alone(self):
        self.assertEqual(B.keep_decor(self.old, self.old), (self.old, []))
        again = self.old.replace('cx="400" cy="300"', 'cy="300" cx="400"').replace('cx="100"', 'cx="120"')      # the order of the attributes is no change
        self.assertEqual(B.keep_decor(self.old, again), (again, []))

    def test_a_shape_by_hand_stands_as_it_was(self):
        got, said = B.keep_decor(self.old, decor(docks=[('tower', 900, ''), ('crane', 500, ''), ('pier', 120, ''), ('hut', 50, MINE)]))
        self.assertEqual(shapes(got), [('docks', 'tower', 400, '1'), ('docks', 'crane', 500, 'removed'), ('docks', 'pier', 120, None), ('docks', 'hut', 50, None),
                                       ('market', 'well', 700, '1')])
        self.assertEqual(len(said), 3)
        self.assertEqual(shapes(B.keep_decor(self.old, decor(docks=[('pier', 100, ''), ('hut', 50, '')]))[0])[:4],
                         [('docks', 'pier', 100, None), ('docks', 'tower', 400, '1'), ('docks', 'crane', 500, 'removed'), ('docks', 'hut', 50, None)])

    def test_a_shape_by_hand_stands_where_it_was_put(self):
        """An agent's file that has it elsewhere: in its area again, beside the neighbour that is still there."""
        old = decor(docks=[('a', 1, ''), ('b', 2, ''), ('c', 3, MINE), ('d', 4, '')], market=[('e', 5, '')])
        for new, want in ((dict(docks=[('c', 3, ''), ('a', 1, ''), ('b', 2, ''), ('d', 4, '')]), 'abcd'),
                          (dict(docks=[('a', 1, ''), ('b', 2, ''), ('d', 4, '')], market=[('e', 5, ''), ('c', 3, '')]), 'abcde'),
                          (dict(docks=[('c', 3, ''), ('a', 1, ''), ('d', 4, '')]), 'acd'), (dict(docks=[('d', 4, ''), ('c', 3, '')]), 'cd'),
                          (dict(docks=[('a', 1, ''), ('b', 2, ''), ('new', 9, ''), ('c', 3, MINE), ('d', 4, '')]), ['a', 'b', 'new', 'c', 'd'])):
            got = shapes(B.keep_decor(old, decor(**new))[0])
            self.assertEqual([s[1] for s in got], list(want))
            self.assertIn(('docks', 'c', 3, '1'), got)

    def test_the_marks_in_every_form_of_the_file(self):
        """The fixed layout of a patch, the sandbox's text, compose and svgq: a removed shape is in the file and nowhere else."""
        self.assertEqual(shapes(P.layout(self.old)), shapes(self.old))
        self.assertEqual(shapes(sandbox._px_text('decor.svg', self.old, '', TR.TC.REPO)), shapes(self.old))
        units = SVG.replace('2048', '512').format('<g id="landmarks">' + SHAPE.format('a', 100, OUT) + '</g>')
        self.assertIn(('unsorted', 'a', 400, 'removed'), shapes(LY.to_px(units, 'decor', '')))
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, 'decor.svg')
            with open(path, 'w') as fh:
                fh.write(self.old)
            self.assertEqual([e.get('id') for e in compose.read_decor(path, TR.TC.REPO)['landmarks']], ['pier', 'tower', 'well'])
            self.assertEqual([x.id for x in svgq.Doc(path).items], ['pier', 'tower', 'well'])

    def test_what_stays_of_a_map_that_starts_from_nothing(self):
        self.assertEqual([s[1] for s in shapes(B.left('decor.svg', self.old.encode()))], ['tower', 'crane', 'well'])
        self.assertIsNone(B.left('decor.svg', decor(docks=[('pier', 1, '')]).encode()))


class Runs(TR.Base):
    """A run over a map that an editor worked on."""
    decor = decor(docks=[('tower', 400, MINE), ('crane', 500, OUT)])
    labels = doc(lab('shop', by_hand=True), lab('square'), removed=[lab('well')])

    def drawn(self):
        """The map finished, and then edited by an editor."""
        self.review(1, [])
        self.assertEqual(self.go()[0], 0, self.said)
        for name, text in (('labels.json', json_text(self.labels)), ('decor.svg', self.decor)):
            with open(os.path.join(self.b.zone, name), 'w') as fh:
                fh.write(text)
        self.git('add', '-A', '--', 'zones')
        self.git('commit', '-q', '-m', 'by hand', env={**os.environ, **TR.ME})
        self.b.repo = self.root

    def zones(self, name):
        with open(os.path.join(self.b.zone, name)) as fh:
            return fh.read()

    def test_agent_out_puts_it_back(self):
        self.drawn()
        sandbox.build(self.b, self.root, role='decorator', by='x')
        box = os.path.join(sandbox.folder_of(self.b, 'decorator'), 'out')
        with open(os.path.join(box, 'labels.json')) as fh:
            self.assertEqual(json.load(fh)['removed'], self.labels['removed'])            # the decorator sees them
        for name, text in (('labels.json', json_text(doc(lab('shop', x=900), lab('square', x=20), lab('a-well', 'Well')))), ('decor.svg', decor(docks=[('hut', 9, '')]))):
            with open(os.path.join(box, name), 'w') as fh:
                fh.write(text)
        copied = self.take_out(self.b, self.root, 'decorator')
        got = json.loads(self.zones('labels.json'))
        self.assertEqual([(x['id'], x['anchor']['map'][0]) for x in got['labels']], [('shop', 400), ('square', 20)])
        self.assertEqual({s[1:] for s in shapes(self.zones('decor.svg'))}, {('tower', 400, '1'), ('crane', 500, 'removed'), ('hut', 9, None)})
        with open(os.path.join(box, 'labels.json')) as fh:
            self.assertEqual(json.load(fh), got)
        back = SN.last_run(self.b, 'decorator')['put_back']
        self.assertEqual(len(back), 4)
        self.assertIn('put back what an editor did by hand: `', sandbox.took_line(self.b, 'decorator', copied))
        said = '\n'.join(SN._put_back(self.b, 'decorator', {'round': SN.last_run(self.b, 'decorator')['round'] + 1}))
        self.assertIn('`shop`', said)

    def test_fresh_keeps_it(self):
        self.drawn()
        text = '\n'.join(ops.fresh(self.b, 'owner', self.root))
        self.assertIn('kept: what an editor did by hand in labels.json, decor.svg', text)
        self.assertEqual(json.loads(self.zones('labels.json')), {**self.labels, 'labels': self.labels['labels'][:1]})
        self.assertEqual([s[1] for s in shapes(self.zones('decor.svg'))], ['tower', 'crane'])
        self.assertEqual([x['id'] for x in json.loads(self.zones(OL.FILE))['labels']], ['shop', 'square'])
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')
        ops.fresh(self.b, 'owner', self.root)                                       # no run between: the old places are not lost
        self.assertEqual([x['id'] for x in json.loads(self.zones(OL.FILE))['labels']], ['shop', 'square'])
        with open(os.path.join(self.b.zone, 'labels.json'), 'w') as fh:
            fh.write(json_text({**self.labels, 'removed': [lab('well'), lab('square')], 'labels': self.labels['labels'][:1]}))
        self.assertEqual([x['id'] for x in json.loads(OL.for_decorator(self.b))['labels']], ['shop'])         # removed since
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:
            fh.write(TR.TS.PX_DRAWING)
        sandbox.build(self.b, self.root, role='decorator', by='x')                   # and the next run starts from it
        with open(os.path.join(sandbox.folder_of(self.b, 'decorator'), 'out', 'labels.json')) as fh:
            now = json.load(fh)
        self.assertEqual(([x['id'] for x in now['labels'] if x['type'] != 'exit'], len(now['removed'])), (['shop'], 2))

    def test_a_fresh_stopped_part_way_is_no_edit(self):
        self.drawn()
        for name in ('labels.json', 'decor.svg'):
            path = os.path.join(self.b.zone, name)
            with open(path, 'rb') as fh:
                data = B.left(name, fh.read())
            with open(path, 'wb') as fh:
                fh.write(data)
        self.assertEqual(ops._unexplained(self.b, self.root, advance.stage_paths(self.b, self.root)), [])
        with open(path, 'ab') as fh:
            fh.write(b'\n')
        self.assertEqual(len(ops._unexplained(self.b, self.root, advance.stage_paths(self.b, self.root))), 1)


class Alternates(TA.Alternate):
    def test_the_original_s_marks_stay_there(self):
        """A name by hand on the original is an ordinary one on the alternate, one removed there is not on it."""
        shop, gone = lab('shop', by_hand=True, look={'size': 2}), lab('well')
        self.write(self.of, 'labels.json', json_text(doc(shop, lab('fountain'), removed=[gone])))
        self.commit('by hand')
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')
        self.start()
        plain = {k: v for k, v in shop.items() if k != 'by_hand'}
        self.assertEqual(json.loads(self.read('labels.json')), doc(plain, lab('fountain')))

    def test_a_fresh_run(self):
        """What an editor did on the alternate itself stays, and the original's other names come back."""
        self.start()
        self.write(self.b, 'labels.json', json_text(doc(lab('fountain', x=700, by_hand=True), lab('shop'), removed=[lab('mill')])))
        self.write(self.of, 'labels.json', json_text(doc(lab('fountain'), lab('mill'), lab('hall'))))
        self.commit('by hand')
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')
        ops.fresh(self.b, 'x', self.root)
        self.assertEqual([x['id'] for x in json.loads(self.read('labels.json'))['labels']], ['fountain'])
        self.start()
        self.assertEqual(json.loads(self.read('labels.json')), doc(lab('fountain', x=700, by_hand=True), lab('hall'), removed=[lab('mill')]))


    def test_the_glow_of_a_kind(self):
        """It comes along with the original's labels; what the alternate has of its own stays through a fresh run."""
        glow = lambda **kinds: {**doc(lab('fountain')), 'glow': {k: {'width_px': v} for k, v in kinds.items()}}
        self.write(self.of, 'labels.json', json_text(glow(place=3, tree=4)))
        self.commit('wider')
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')
        self.start()
        self.assertEqual(json.loads(self.read('labels.json')), glow(place=3, tree=4))
        self.write(self.b, 'labels.json', json_text(glow(place=9)))
        self.commit('its own')
        ops.fresh(self.b, 'x', self.root)
        self.start()
        self.assertEqual(json.loads(self.read('labels.json'))['glow'], {'place': {'width_px': 9}, 'tree': {'width_px': 4}})


class Update(TL.Changed):
    def test_it_stays_when_the_original_changed(self):
        self.write(self.b, 'labels.json', json_text(doc(lab('fountain', x=700, by_hand=True), removed=[lab('mill')])))
        self.commit('by hand on the alternate')
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')
        self.change(labels=json_text(doc(lab('fountain', x=410, by_hand=True), lab('the-mill', 'Mill'), lab('hall'))))
        said = '\n'.join(TL.L.update(self.b))
        self.assertEqual(json.loads(self.read('labels.json')), doc(lab('fountain', x=700, by_hand=True), lab('hall'), removed=[lab('mill')]))
        self.assertIn('`the-mill`', said)


if __name__ == '__main__':
    unittest.main()
