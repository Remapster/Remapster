"""The shapes of the map editor (editdecor.py, docs/mapgen/EDITOR.md): decor.svg as areas and items, and back."""
import copy
import difflib
import glob
import json
import os
import random
import re
import subprocess
import tempfile
import unittest
from unittest import mock

from lxml import etree

from tools.mapgen import alternate, compose, editdecor as E, editdoc, layout as LY, svgpatch, svgread as SR
from tools.mapgen.bundle import Bundle

DRAWING = LY.prepared('', []).replace('</svg>', '''<g id="docks" data-name="Docks">
<path id="floor-1" class="rm-f-floor_built" d="M100,100 L500,100 L500,500 L100,500 Z"/>
</g>
<g id="hill" data-name="The hill">
<path id="floor-2" class="rm-f-floor_field" d="M1000,1000 L1500,1000 L1500,1500 L1000,1500 Z"/>
<polyline id="wall-1" class="rm-s-wall" points="1600,1000 1600,1500"/>
</g>
</svg>''')
DECOR = LY.prepared('.rm-f-water{fill:#8f8c62}\n', []).replace('</svg>', '''<g id="docks" data-name="Docks">
<!-- the water first -->
<path id="water.docks"  class="rm-f-water" data-layer="water" d="M10,20 L30,40 L10,40 Z"/>
<g id="racks" data-layer="decorations">
<path class="rm-s-decoration" d="m10,20 l30,0"/>
<circle class="rm-f-paper rm-s-decoration" cx="12" cy="20" r="2"/>
</g>
<use id="tree-1" data-layer="decorations" href="#rm-tree" x="100" y="100" width="44" height="52" transform="translate(244 0) scale(-1 1)"/>
</g>
<g id="hill" data-name="The hill">
</g>
</svg>''')
POND = {'id': 'pond.1', 'area': None, 'layer': 'water', 'tag': 'path', 'inside': None,
        'attrs': {'class': 'rm-f-pond', 'd': 'M1450.123,1100 L1550,1100 L1500,1200 Z'}}


def files(name):
    """The files of this name of all maps, as git names them and in the same order on every system."""
    return sorted(p.replace(os.sep, '/') for p in glob.glob(f'zones/*/*/{name}'))


class DecorTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.b = Bundle('900', repo=tmp.name)
        os.makedirs(self.b.zone)
        self.put('drawing.svg', DRAWING)
        self.put('decor.svg', DECOR)

    def put(self, name, text):
        with open(os.path.join(self.b.zone, name), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text)

    def data(self):
        return {'decor.svg': editdoc.data_of(os.path.join(self.b.zone, 'decor.svg'))}

    def state(self):
        return json.loads(json.dumps(E.load(self.b, self.data())))

    def save(self, change):
        """[lines out and in] of a save after `change`(items, removed)."""
        was, state = self.data(), self.state()
        change(state['decor']['items'], state['decor']['removed'])
        new = E.save(self.b, was, state).get('decor.svg', was['decor.svg']).decode()
        self.put('decor.svg', new)
        svgpatch.layout(new)
        self.assertEqual(LY.read(os.path.join(self.b.zone, 'decor.svg'), 'decor').errors, [])
        return [x for x in difflib.ndiff(was['decor.svg'].decode().split('\n'), new.split('\n')) if x[0] in '+-']

    def drawn(self):
        return {k: [e.get('id') for e in v] for k, v in compose.read_decor(os.path.join(self.b.zone, 'decor.svg')).items()}

    def test_the_state(self):
        d = self.state()['decor']
        self.assertEqual(d['areas'], [{'id': 'docks', 'name': 'Docks'}, {'id': 'hill', 'name': 'The hill'}])
        self.assertEqual(d['items'][0], {'id': 'water.docks', 'area': 'docks', 'layer': 'water', 'tag': 'path', 'inside': None,
                                         'attrs': {'class': 'rm-f-water', 'd': 'M10,20 L30,40 L10,40 Z'}})
        self.assertEqual((d['items'][1]['tag'], d['items'][1]['inside'].count('<'), d['removed']), ('g', 2, []))

    def test_unchanged_is_the_same_bytes_on_every_map(self):
        n = 0
        for path in files('decor.svg'):
            b = Bundle('/'.join(path.split('/')[1:3]))
            data = {'decor.svg': editdoc.data_of(path)}
            state = json.loads(json.dumps(E.load(b, data)))
            self.assertEqual(E.save(b, data, state), {}, path)
            self.assertEqual([(i['id'], E.check(i)) for i in state['decor']['items'] if E.check(i)], [], path)
            n += 1
        self.assertGreater(n, 0)

    def test_one_change_is_one_line_on_real_maps(self):
        rng = random.Random(5)
        for path in rng.sample(files('decor.svg'), 12):
            b = Bundle('/'.join(path.split('/')[1:3]))
            data = {'decor.svg': editdoc.data_of(path)}
            state = E.load(b, data)
            one = rng.choice([i for i in state['decor']['items'] if i['tag'] != 'g'] or [None])
            if not one:
                continue
            one['attrs']['data-unreached'] = '1' if one['attrs'].get('data-unreached') != '1' else '2'
            old, new = data['decor.svg'].decode().split('\n'), E.save(b, data, state)['decor.svg'].decode().split('\n')
            self.assertEqual(len(old), len(new), path)
            self.assertEqual([one['id'] in y for x, y in zip(old, new) if x != y], [True], path)

    def test_a_save_loses_nothing_on_any_map(self):
        """One item changed, one removed, one put last and one added: all else in the file is as it was, defs too, and every comment is
        there (one goes along with the item that it stands before). And no element's line moves when it is written anew."""
        rng = random.Random(3)

        def named(data):
            """(the root, {id: element}), those without an id by the one that the editor gives them."""
            root = etree.fromstring(data)
            return root, dict(zip([r.item['id'] for r in E._read(data)[2]], [e for _, els in E._elements(root) for e in els], strict=True))

        def rest(data, ours):
            root, names = named(data)
            mine = [names[i] for i in ours if i in names]
            there = [e for g in root for e in (g if LY.local(g) == 'g' else [g]) if e not in mine]
            told = lambda comments: [etree.tostring(e, with_tail=False) for e in there if (e.tag is etree.Comment) == comments]
            return dict(root.attrib), told(False), sorted(told(True))

        def areas(items):
            return {a: [(i['id'], E._line(i, {})) for i in items if i['area'] == a] for a in {i['area'] for i in items}}

        def points(e):
            return [tuple(p) for s in e.iter() if LY.local(s) in LY.SHAPES for ring, _ in SR.element_rings(s) for p in ring]
        for path in files('decor.svg'):
            b = Bundle('/'.join(path.split('/')[1:3]))
            data = {'decor.svg': editdoc.data_of(path)}
            decor = json.loads(json.dumps(E.load(b, data)))['decor']
            items, there = decor['items'], named(data['decor.svg'])[1]
            for i in items:
                anew = etree.fromstring(f'<svg xmlns="{E.NS}">'.encode() + E._line(i, {}) + b'</svg>')[0]
                self.assertEqual(points(anew), points(there[i['id']]), (path, i['id']))
            if len(items) < 3:
                continue
            changed, gone, last = rng.sample(items, 3)
            changed['attrs'].update({'transform': 'translate(3 2)'} if changed['tag'] == 'g' else {'data-unreached': 'a try'})
            items.remove(gone)
            items.remove(last)
            decor['removed'].append(gone)
            decor['items'] = [*items, last, {**copy.deepcopy(POND), 'area': last['area']}]
            ours = {changed['id'], gone['id'], last['id'], POND['id']}
            new = E.save(b, data, {'decor': decor})['decor.svg']
            self.assertEqual(rest(new, ours), rest(data['decor.svg'], ours), path)
            now = E.load(b, {'decor.svg': new})['decor']         # by what the editor reads: one put last that was last already has no new line, so no id in the file
            self.assertEqual(areas(now['items']), areas(decor['items']), path)
            self.assertIn(gone['id'], [i['id'] for i in now['removed']], path)

    def test_a_shape_without_an_id_keeps_the_one_it_gets(self):
        """Also when another one before it was moved, and none takes the id of a shape that has one."""
        tree = lambda x, more='': f'<use {more}data-layer="decorations" href="#rm-tree" x="{x}" y="100" width="44" height="52"/>\n'
        self.put('decor.svg', LY.prepared('', []).replace('</svg>', '<g id="docks" data-name="Docks">\n' + tree(1) + tree(2) + tree(3, 'id="shape-1" ') + tree(4) + '</g>\n</svg>'))
        now = lambda: [(i['id'], i['attrs']['x']) for i in self.state()['decor']['items']]
        first = now()
        self.assertEqual(first, [('shape-2', '1'), ('shape-3', '2'), ('shape-1', '3'), ('shape-4', '4')])
        self.save(lambda items, _: items.append(items.pop(0)))
        self.assertEqual(now(), [*first[1:], first[0]])
        self.save(lambda items, _: items[1]['attrs'].update(y='90'))
        self.assertEqual(now(), [*first[1:], first[0]])
        self.assertEqual(self.marks(), {'shape-1': '1', 'shape-2': '1'})

        self.put('decor.svg', self.data()['decor.svg'].decode().replace(tree(4), '<g data-layer="decorations"><path id="shape-4" class="rm-s-decoration" d="M1,1 L2,2"/></g>\n'))
        self.assertNotIn('shape-4', dict((i['id'], 0) for i in self.state()['decor']['items']))         # a part has it

    def test_a_shape_without_an_id_that_is_put_where_it_was(self):
        """As shape-183 of 51/0, the last of its area: no line changes, and it keeps the id that the editor gives it, also when others change."""
        tree = lambda x: f'<use data-layer="decorations" href="#rm-tree" x="{x}" y="100" width="44" height="52"/>\n'
        self.put('decor.svg', LY.prepared('', []).replace('</svg>', '<g id="docks" data-name="Docks">\n' + ''.join(map(tree, range(1, 5))) + '</g>\n</svg>'))
        now = lambda: [(i['id'], i['attrs']['x']) for i in self.state()['decor']['items']]
        first = now()
        self.assertEqual(self.save(lambda items, _: items.append(items.pop())), [])
        self.save(lambda items, _: (items[1]['attrs'].update(y='90'), items.append(items.pop())))
        self.assertEqual((now(), self.marks()), (first, {'shape-2': '1'}))

    def test_moves_after_a_commit_keep_the_ids_and_a_mark(self):
        """Many moves, each saved: whatever has git's own line again, the marks say what stands elsewhere, and no shape takes another's id."""
        tree = lambda x, more='': f'<use {more}data-layer="decorations" href="#rm-tree" x="{x}" y="100" width="44" height="52"/>\n'
        self.put('decor.svg', LY.prepared('', []).replace('</svg>', '<g id="docks" data-name="Docks">\n' + tree(0, 'id="t" ') + ''.join(map(tree, range(1, 5))) + '</g>\n</svg>'))
        self.commit()
        first, rng = self.data()['decor.svg'].decode(), random.Random(7)
        order = lambda: [(i['id'], i['attrs']['x']) for i in self.state()['decor']['items']]
        start = order()
        for moves in [[(0, 4), (0, 4)], *([(rng.randrange(5), rng.randrange(5)) for _ in range(4)] for _ in range(40))]:
            self.put('decor.svg', first)
            want = list(start)
            for frm, to in moves:
                self.save(lambda items, _: items.insert(to, items.pop(frm)))
                want.insert(to, want.pop(frm))
                self.assertEqual(order(), want, moves)
                left = [i for i, _ in want if i not in self.marks()]
                self.assertEqual(left, [i for i, _ in start if i in left], moves)

    def test_a_changed_item(self):
        self.assertEqual(self.save(lambda items, _: items[2]['attrs'].update(x='140.5', transform='rotate(20 160 150)')), [
            '- <use id="tree-1" data-layer="decorations" href="#rm-tree" x="100" y="100" width="44" height="52" transform="translate(244 0) scale(-1 1)"/>',
            '+ <use id="tree-1" data-layer="decorations" data-by-hand="1" height="52" href="#rm-tree" width="44" x="140.5" y="100" transform="rotate(20,160,150)"/>'])
        self.assertEqual(self.save(lambda *_: None), [])

    def test_a_group_moves_as_a_whole_and_keeps_no_transform(self):
        self.save(lambda items, _: items[1]['attrs'].update(transform='translate(5 -4)'))
        got = self.state()['decor']['items'][1]
        self.assertNotIn('transform', got['attrs'])
        self.assertIn('d="M15,16 L45,16"', got['inside'])
        self.assertIn('cx="17" cy="16"', got['inside'])

    def test_every_shape_moves_in_its_own_numbers(self):
        for tag, attrs in (('path', {'d': 'M1,2 H5 V6 l1,1 A3,4 0 0 1 9,8 q1,1 2,2 Z m1,1 l2,2 l-3,0 z'}), ('path', {'d': 'm1,2 l3,4 C1,2 3,4 5,6'}),
                           ('rect', {'x': '1', 'y': '2', 'width': '3', 'height': '4'}), ('line', {'x1': '1', 'y1': '2', 'x2': '3', 'y2': '4'}),
                           ('ellipse', {'cx': '9', 'cy': '9', 'rx': '2', 'ry': '3'}), ('polygon', {'points': '1,2 3,4 5,9'})):
            from tools.mapgen import svgread as SR
            e = E._element({'id': 'x', 'tag': tag, 'layer': 'water', 'attrs': attrs})
            before = SR.element_rings(e)
            E._shift(e, 10, -20)
            for (a, _), (b, _) in zip(before, SR.element_rings(e), strict=True):
                for p, q in zip(a, b, strict=True):
                    self.assertAlmostEqual(p[0] + 10, q[0])
                    self.assertAlmostEqual(p[1] - 20, q[1])

    def test_a_new_item_goes_to_the_nearest_area(self):
        self.assertEqual(self.save(lambda items, _: items.append(copy.deepcopy(POND))),
                         ['+ <path id="pond.1" data-layer="water" class="rm-f-pond" data-by-hand="1" d="M1450.12,1100 L1550,1100 L1500,1200 Z"/>'])
        self.assertEqual(self.state()['decor']['items'][-1]['area'], 'hill')
        self.save(lambda items, _: items.insert(1, {**copy.deepcopy(POND), 'id': 'pond.2', 'area': 'docks'}))
        self.assertEqual(self.drawn()['water'], ['water.docks', 'pond.2', 'pond.1'])

    def test_a_new_item_stays_over_what_it_lies_on(self):
        pond = lambda name, x: {**copy.deepcopy(POND), 'id': name, 'attrs': {**POND['attrs'], 'd': f'M{x},1100 L{x + 700},1100 L{x + 700},1200 Z'}}
        self.save(lambda items, _: items.extend([pond('pond.hill', 1300), pond('pond.docks', 700)]))
        now = {i['id']: i['area'] for i in self.state()['decor']['items']}
        self.assertEqual((now['pond.hill'], now['pond.docks']), ('hill', 'hill'))
        self.assertEqual(self.drawn()['water'], ['water.docks', 'pond.hill', 'pond.docks'])

    def commit(self):
        for a in (['init', '-q'], ['add', '-A'], ['-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-qm', 'x']):
            subprocess.run(['git', '-C', self.b.repo, *a], check=True, capture_output=True)

    def marks(self):
        root = etree.fromstring(self.data()['decor.svg'])
        return {e.get('id'): e.get('data-by-hand') for e in root.iter() if isinstance(e.tag, str) and e.get('data-by-hand')}

    def test_only_the_shape_that_was_moved_gets_the_mark(self):
        many = [{**copy.deepcopy(POND), 'id': f'p{n}', 'area': 'hill'} for n in range(6)]
        self.save(lambda items, _: items.extend(many))
        self.put('decor.svg', self.data()['decor.svg'].decode().replace(' data-by-hand="1"', ''))
        start = self.data()['decor.svg'].decode()
        for frm, to in ((3, 8), (8, 3), (4, 6), (7, 4)):
            self.put('decor.svg', start)
            name = self.state()['decor']['items'][frm]['id']
            self.save(lambda items, _: items.insert(to, items.pop(frm)))
            self.assertEqual((self.marks(), self.state()['decor']['items'][to]['id']), ({name: '1'}, name))
        self.put('decor.svg', start)
        self.save(lambda items, _: items[2].update(area='hill'))
        self.assertEqual(self.marks(), {'tree-1': '1'})

    def test_a_shape_that_is_again_as_in_git_has_no_mark(self):
        self.commit()
        first = self.data()
        change = lambda items: items[2]['attrs'].update(x='140')
        there = lambda items: items[2]['attrs'].update(x='100')
        for do, undo in ((lambda items, _: change(items), lambda items, _: there(items)),
                         (lambda items, gone: gone.append(items.pop(1)), lambda items, gone: items.insert(1, gone.pop())),
                         (lambda items, _: items.insert(0, items.pop(2)), lambda items, _: items.append(items.pop(0))),
                         (lambda items, _: items[0].update(area='hill'), lambda items, _: items.insert(0, {**items.pop(), 'area': 'docks'})),
                         (lambda items, _: items.append(copy.deepcopy(POND)), lambda items, gone: gone.append(items.pop()))):
            self.save(do)
            self.assertEqual(len(self.marks()), 1)
            self.save(undo)
            self.assertEqual(self.data()['decor.svg'].decode(), first['decor.svg'].decode())

    def test_a_move_leaves_the_removed_ones_where_they_stood(self):
        """Also among shapes by hand, as on 9/1: only what stands after the moved one itself goes to the one before that."""
        self.save(lambda items, _: items.extend({**copy.deepcopy(POND), 'id': f'p{n}', 'area': 'hill'} for n in range(8)))
        self.commit()

        def remove(items, removed):
            removed += [i for i in items if i['id'] in ('p2', 'p3', 'p6')]
            items[:] = [i for i in items if i not in removed]
        self.save(remove)
        after = lambda: {i['id']: i['after'] for i in self.state()['decor']['removed']}
        self.assertEqual(after(), {'p2': 'p1', 'p3': 'p2', 'p6': 'p5'})
        self.save(lambda items, _: items.append(items.pop([i['id'] for i in items].index('p5'))))
        self.assertEqual(after(), {'p2': 'p1', 'p3': 'p2', 'p6': 'p4'})
        self.assertEqual(re.findall(r'id="(p\d)"', self.data()['decor.svg'].decode()), ['p0', 'p1', 'p2', 'p3', 'p4', 'p6', 'p7', 'p5'])

    def test_a_removed_one_says_what_it_stood_after(self):
        self.save(lambda items, gone: gone.extend([items.pop(0), items.pop(0)]))
        self.assertEqual([(i['id'], i['after']) for i in self.state()['decor']['removed']], [('water.docks', None), ('racks', 'water.docks')])
        self.assertEqual(self.save(lambda _, gone: [i.update(after='nobody') for i in gone]), [])
        self.assertEqual(self.save(lambda _, gone: [i.pop('after') for i in gone]), [])

    def test_no_id_becomes_double(self):
        self.put('decor.svg', self.data()['decor.svg'].decode().replace('<circle class', '<circle id="wheel" class'))
        twin = lambda items: {**copy.deepcopy(items[1]), 'id': 'racks-2'}
        with self.assertRaisesRegex(editdoc.Wrong, 'The id wheel would be there twice, in racks and racks-2'):
            self.save(lambda items, _: items.append(twin(items)))
        with self.assertRaisesRegex(editdoc.Wrong, 'the drawing has the id floor-1'):
            self.save(lambda items, _: items.append({**twin(items), 'inside': '<path id="floor-1" class="rm-s-decoration" d="M1,1 L2,2"/>'}))
        for old in ('id="tree-1"', 'id="racks"'):                       # a file that has them already: of a part, and of a shape
            self.put('decor.svg', self.data()['decor.svg'].decode().replace(old, 'id="wheel"' if 'tree' in old else 'id="water.docks"'))
            self.assertEqual(self.save(lambda *_: None), [])
            self.assertEqual(len(self.save(lambda items, _: items[0]['attrs'].update(d=f'M10,20 L30,{len(old)} L10,40 Z'))), 2)

    def test_an_alternate_s_marks_and_patch(self):
        """Its file is not in git: what was committed comes from its patch. All undone gives the same bytes, so the same patch."""
        path = files('alternate.patch')[0]
        b = Bundle('/'.join(path.split('/')[1:3]))
        first = alternate._build(b, alternate.parse(subprocess.run(['git', 'show', f'HEAD:{path}'], check=True, capture_output=True).stdout), 'decor.svg')

        def save(text, change):
            data = {'decor.svg': text.encode()}
            decor = json.loads(json.dumps(E.load(b, data)))['decor']
            change(decor['items'], decor['removed'])
            with mock.patch.object(E, '_ids', return_value=set()):        # its drawing.svg is not in git either
                new = E.save(b, data, {'decor': decor}).get('decor.svg', text.encode()).decode()
            self.assertEqual(svgpatch.layout(new), new)
            old, to = (svgpatch.layout(s, wrap=True) for s in (first, new))
            patch = svgpatch.hunks(svgpatch.make(old, to, 'a', 'b')).get('b', [])
            self.assertEqual(svgpatch.layout(svgpatch.apply(old, patch)), new)
            return new
        items = E.load(b, {'decor.svg': first.encode()})['decor']['items']
        n = next(n for n in range(len(items) - 1) if items[n]['area'] == items[n + 1]['area'])
        swap = lambda items, _: items.insert(n, items.pop(n + 1))
        for do, undo in ((swap, swap), (lambda items, gone: gone.append(items.pop(n)), lambda items, gone: items.insert(n, gone.pop())),
                         (lambda items, _: items.append({**copy.deepcopy(POND), 'area': items[-1]['area']}), lambda items, _: items.pop())):
            new = save(first, do)
            self.assertEqual(new.count('data-by-hand') - first.count('data-by-hand'), 1)
            self.assertEqual(save(new, undo), first)

    def test_removed_stays_where_it_was_and_comes_back(self):
        said = self.save(lambda items, gone: gone.append(items.pop(0)))
        self.assertEqual(len(said), 2)
        self.assertIn('data-by-hand="removed" display="none"', said[1])
        self.assertEqual(self.drawn(), {'landmarks': [], 'decorations': ['racks', 'tree-1']})
        self.assertEqual([i['id'] for i in self.state()['decor']['removed']], ['water.docks'])
        self.assertNotIn('display', self.state()['decor']['removed'][0]['attrs'])
        self.assertEqual(self.save(lambda *_: None), [])
        self.save(lambda items, gone: items.insert(0, gone.pop()))
        self.assertEqual(self.drawn()['water'], ['water.docks'])
        self.assertNotIn('display', editdoc.data_of(os.path.join(self.b.zone, 'decor.svg')).decode())

    def test_what_a_state_forgets_is_not_lost(self):
        self.save(lambda items, _: items.clear())
        self.assertEqual([i['id'] for i in self.state()['decor']['removed']], ['water.docks', 'racks', 'tree-1'])

    def test_an_alternate_takes_what_is_written(self):
        """In the fixed layout, where an alternate's file is, a save stays in it."""
        self.put('decor.svg', svgpatch.layout(DECOR))
        self.save(lambda items, gone: (items[1]['attrs'].update(transform='translate(1 1)'), items.append(copy.deepcopy(POND)), gone.append(items.pop(0))))
        text = self.data()['decor.svg'].decode()
        self.assertEqual(svgpatch.layout(text), text)

    def test_a_map_without_decor_gets_one(self):
        os.remove(os.path.join(self.b.zone, 'decor.svg'))
        os.makedirs(os.path.join(self.b.repo, 'assets/style'))
        with open('assets/style/tokens.css', encoding='utf-8') as fh, open(os.path.join(self.b.repo, 'assets/style/tokens.css'), 'w', encoding='utf-8') as to:
            to.write(fh.read())
        state = E.load(self.b, {'decor.svg': None})
        self.assertEqual(([a['id'] for a in state['decor']['areas']], state['decor']['items']), (['docks', 'hill'], []))
        self.assertEqual(E.save(self.b, {'decor.svg': None}, state), {})
        state['decor']['items'].append(copy.deepcopy(POND))
        self.put('decor.svg', E.save(self.b, {'decor.svg': None}, state)['decor.svg'].decode())
        self.assertEqual(self.drawn()['water'], ['pond.1'])

    def test_areas_as_inkscape_or_nobody_writes_them(self):
        self.put('decor.svg', DECOR.replace('<g id="hill" data-name="The hill">\n</g>', '<g id="hill" data-name="The hill"/>'))
        self.assertEqual(self.save(lambda *_: None), [])
        self.save(lambda items, _: items.append(copy.deepcopy(POND)))
        self.assertEqual(self.drawn()['water'], ['water.docks', 'pond.1'])
        self.put('decor.svg', re.sub(r'<g id="hill".*?</g>\n', '', DECOR, flags=re.S))
        self.save(lambda items, _: items.append(copy.deepcopy(POND)))
        self.assertEqual(self.state()['decor']['areas'][-1], {'id': 'hill', 'name': 'The hill'})
        self.save(lambda items, _: items.append({**items.pop(0), 'area': 'hill'}))
        self.assertEqual(self.drawn()['water'], ['pond.1', 'water.docks'])

    def test_what_compose_does_not_draw_is_refused(self):
        use = {'tag': 'use', 'layer': 'decorations'}
        size = {'x': '1', 'y': '1', 'width': '9', 'height': '9'}
        for bad, said in (({'tag': 'image'}, 'no image'), ({'layer': 'walls'}, 'layer walls'), ({'attrs': {'class': 'rm-f-gold', 'd': 'M1,1 L2,2'}}, 'no class rm-f-gold'), ({'attrs': {'class': 'rm-m-wall', 'd': 'M1,1 L2,2'}}, 'no class rm-m-wall'),
                          ({'attrs': {'fill': 'red', 'd': 'M1,1 L2,2'}}, 'fill may only be none'),
                          ({'attrs': {'style': 'fill:red', 'd': 'M1,1 L2,2'}}, 'may not have style'), ({'attrs': {'onclick': 'x()', 'd': 'M1,1 L2,2'}}, 'onclick'),
                          ({'attrs': {'d': 'M1,1 Lx,2'}}, 'no number'), ({'attrs': {'d': ''}}, 'point'), ({'attrs': {'d': 'M1,1 L99999,2'}}, 'outside'),
                          ({'attrs': {'class': 'rm-s-stair', 'd': 'M1,1 L2,2'}}, 'treads'), ({'attrs': {'class': 'rm-s-wood', 'd': 'M1,1 L2,2'}}, 'wood'),
                          ({'tag': 'g', 'attrs': {}, 'inside': '<script>1</script>'}, 'script'), ({'tag': 'g', 'attrs': {}, 'inside': '<image/>'}, 'image'),
                          ({'tag': 'g', 'attrs': {'transform': 'rotate(5)'}}, 'only be moved'), ({'tag': 'g', 'attrs': {}, 'inside': '<path'}, 'not complete'),
                          ({**use, 'attrs': {'href': '#rm-door', **size}}, 'no stencil'), ({**use, 'attrs': {'href': 'http://a', **size}}, 'no stencil'),
                          ({**use, 'attrs': {'href': '#rm-tree', **size, 'transform': 'skewX(3)'}}, 'turned'),
                          ({**use, 'attrs': {'href': '#rm-ship-ferry', **size}}, 'has data-live="ship"'), ({**use, 'attrs': {'href': '#rm-tree', **size, 'data-live': 'ship'}}, 'has no data-live'),
                          ({**use, 'attrs': {'href': '#rm-banner-bastok', **size, 'data-glow': 'strength:1'}}, 'no glow'), ({**use, 'attrs': {'href': '#rm-tree', **size, 'data-glow': 'strength:9'}}, 'no glow'),
                          ({'id': 'a b'}, 'signs'), ({'id': 'floor-1'}, 'already'),
                          ({'id': 'water.docks'}, 'Two shapes')):
            with self.subTest(said), self.assertRaisesRegex(editdoc.Wrong, said):
                self.save(lambda items, _: items.append({**copy.deepcopy(POND), **bad}))

    def test_what_the_tokens_have_may_be_drawn_and_moved(self):
        """The bar of a one-way door (9/1), an islet with the line of a wall (30/1) and a ring with fill="none" (9/103)."""
        for text in ('<rect id="new" class="rm-f-one_way" data-layer="decorations" x="988.5" y="888.5" width="7" height="3"/>',
                     '<path id="new" class="rm-s-wall" data-layer="decorations" data-unreached="1" d="M414,942 L470,959 L430,984 Z"/>',
                     '<circle id="new" class="rm-s-building" data-layer="landmarks" cx="1024" cy="1024" fill="none" r="12"/>'):
            with self.subTest(text):
                self.put('decor.svg', DECOR.replace('<use id="tree-1"', text + '\n<use id="tree-1"'))
                self.assertEqual(self.save(lambda *_: None), [])

                def move(items, _):
                    a = next(i for i in items if i['id'] == 'new')['attrs']
                    a.update({'x': '990.5'} if 'x' in a else {'cx': '1026'} if 'cx' in a else {'d': 'M416,942 L470,959 L430,984 Z'})
                out, new = self.save(move)
                self.assertEqual(out, '- ' + text)
                was, now = etree.fromstring(text).attrib, etree.fromstring(new[2:]).attrib
                self.assertEqual({k for k in now if now[k] != was.get(k)}, {'data-by-hand', *({'x', 'cx', 'd'} & {*was})})

    def test_a_ship_keeps_its_mark_when_it_is_moved_and_turned(self):
        """`data-live`: the addon shows it where it is, and its map leaves it out (style guide L-10)."""
        ship = '<use id="ship.1" data-layer="landmarks" data-live="ship" href="#rm-ship-ferry" x="100" y="100" width="198.4" height="198.4" transform="rotate(90 199.2 199.2)"/>'
        self.put('decor.svg', DECOR.replace('<use id="tree-1"', ship + '\n<use id="tree-1"'))
        self.assertEqual(self.save(lambda *_: None), [])
        def move(items, _):
            one = next(i for i in items if i['id'] == 'ship.1')
            self.assertEqual((one['attrs']['data-live'], E.check(one)), ('ship', []))
            one['attrs'].update(x='140', transform='rotate(45,239.2,199.2)')
        out, new = self.save(move)
        self.assertEqual(out, '- ' + ship)
        want = {**etree.fromstring(ship).attrib, 'x': '140', 'transform': 'rotate(45,239.2,199.2)', 'data-by-hand': '1'}
        self.assertEqual(dict(etree.fromstring(new[2:]).attrib), want)

    def test_a_glow_of_its_own_and_back(self):
        put = lambda text: lambda items, _: next(i for i in items if i['id'] == 'tree-1')['attrs'].update({'data-glow': text})
        self.assertIn('data-glow="width_px:9;colour:#ffffff"', self.save(put('width_px:9;colour:#ffffff'))[1])
        self.assertNotIn('data-glow', self.save(lambda items, _: next(i for i in items if i['id'] == 'tree-1')['attrs'].pop('data-glow'))[1])

    def test_what_the_page_offers_may_be_drawn(self):
        for k in E.kinds():
            self.assertEqual(E.check({**POND, 'layer': k['layer'], 'attrs': {**k['attrs'], 'class': k['class'], 'd': 'M1,1 L9,9 L1,9 Z'}}), [], k)
        for s in E.stencils():
            self.assertTrue(s['symbol'].startswith(f'<symbol id="rm-{s["id"]}"'))
            self.assertNotIn('rm:', s['symbol'])
            attrs = {'href': f'#rm-{s["id"]}', 'x': '1', 'y': '1', 'width': str(s['size'][0]), 'height': str(s['size'][1]), **s['attrs']}
            self.assertEqual(E.check({**POND, 'tag': 'use', 'layer': 'decorations', 'attrs': attrs}), [])


if __name__ == '__main__':
    unittest.main()
