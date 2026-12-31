"""The state of the map editor (editdoc.py): the files as they were but for what changed, a draft on changed files, the drafts."""
import concurrent.futures
import copy
import glob
import json
import os
import shutil
import subprocess
import tempfile
import threading
import unittest
from unittest import mock

from tools.mapgen import alternate, editdoc as E, osys
from tools.mapgen.bundle import Bundle
from tools.mapgen.imgio import json_text

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
MAP = '230/0'


def from_js(v):
    """A state as the page sends it back: JavaScript has no 15.0."""
    if isinstance(v, float) and v == int(v):
        return int(v)
    if isinstance(v, dict):
        return {k: from_js(x) for k, x in v.items()}
    return [from_js(x) for x in v] if isinstance(v, list) else v


def text_of(path):
    with open(path, 'rb') as fh:
        return fh.read().decode('utf-8')


def lab(i, text='Shop', x=100, **more):
    return {'id': i, 'type': 'building', 'anchor': {'map': [x, 100]}, 'label': {'text': text, 'offset': [0, 15.0]}, **more}


class Repo(unittest.TestCase):
    """A checkout with the files of one map."""

    def setUp(self):
        self.repo = tempfile.mkdtemp()
        self.addCleanup(osys.rmtree, self.repo)
        shutil.copytree(os.path.join(REPO, 'assets/style'), os.path.join(self.repo, 'assets/style'))
        shutil.copytree(os.path.join(REPO, 'assets/stencils'), os.path.join(self.repo, 'assets/stencils'))
        os.makedirs(os.path.join(self.repo, 'zones', *MAP.split('/')))
        for f in ('world.json', '230/zone.json', *(f'{MAP}/{n}' for n in ('labels.json', 'title.json', 'compass.json', 'frame.json', 'drawing.svg'))):
            shutil.copy(os.path.join(REPO, 'zones', f), os.path.join(self.repo, 'zones', f))
        with open(os.path.join(self.repo, 'zones', MAP, 'map.svg'), 'w') as fh:
            fh.write('<svg/>')
        self.b = Bundle(MAP, self.repo)

    def file(self, name):
        return text_of(os.path.join(self.b.zone, name))

    def write(self, name, text):
        with open(os.path.join(self.b.zone, name), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text)

    def state(self):
        base = E.read(self.b)
        return from_js(copy.deepcopy(base['state'])), base


class Bytes(unittest.TestCase):
    def test_every_file_of_the_maps_comes_back_byte_for_byte_from_a_state_that_nobody_changed(self):
        n = 0
        for folder in {os.path.dirname(p) for part in E.PARTS for f in part.files for p in glob.glob(os.path.join(REPO, 'zones', '*', '*', f))}:
            data = E._data(b := Bundle('/'.join(folder.split(os.sep)[-2:]), REPO))
            for part in E.PARTS:
                got = part.save(b, data, from_js(json.loads(json.dumps(part.load(b, data)))))
                self.assertEqual({f: d for f, d in got.items() if d != data[f]}, {}, folder)
                n += len(got)
        self.assertGreater(n, 1000)

    def test_one_changed_number_changes_one_line_in_each_layout(self):
        doc = {'units': 'px', 'labels': [lab('é'), lab('b')]}
        now = copy.deepcopy(from_js(doc))
        now['labels'][1]['label']['offset'][0] = 7
        for how in E.FORMATS:
            for end in ('', '\n'):
                old = json.dumps(doc, **how) + end
                new = E.rewrite(old.encode(), E.as_was(doc, now)).decode()
                self.assertEqual(new, json.dumps(E.as_was(doc, now), **how) + end)
                if how['indent']:
                    self.assertEqual(sum(a != b for a, b in zip(old.split('\n'), new.split('\n'))), 1)

    def test_a_value_that_is_equal_keeps_its_form_and_a_yes_is_no_one(self):
        self.assertEqual(json.dumps(E.as_was({'a': 15.0, 'b': [1.0, 2], 'c': 1}, {'c': True, 'b': [1, 3, 4], 'a': 15, 'd': 0})),
                         '{"a": 15.0, "b": [1.0, 3, 4], "c": true, "d": 0}')


class Save(Repo):
    def test_a_changed_label_is_by_hand_and_the_others_are_as_they_were(self):
        state, base = self.state()
        state['labels'][5]['label']['offset'][0] += 3
        old = json.loads(self.file('labels.json'))
        self.assertEqual(E.save(self.b, state, base), ['labels.json'])
        new = json.loads(self.file('labels.json'))
        self.assertEqual([i for i, (a, b) in enumerate(zip(old['labels'], new['labels'])) if a != b], [5])
        self.assertIs(new['labels'][5]['by_hand'], True)
        self.assertNotIn('removed', new)

    def test_a_label_is_added_removed_and_brought_back(self):
        state, base = self.state()
        first = state['labels'].pop(0)
        state['removed'].append(first)
        state['labels'].append(lab('building.gems', note='by hand'))
        E.save(self.b, state, base)
        doc = json.loads(self.file('labels.json'))
        self.assertEqual([e['id'] for e in doc['removed']], [first['id']])
        self.assertEqual(json.dumps(doc['removed'][0]), json.dumps(base['state']['labels'][0]))      # in the file's own form
        self.assertEqual((doc['labels'][-1]['id'], doc['labels'][-1]['by_hand']), ('building.gems', True))
        state, base = self.state()
        state['labels'].insert(0, state['removed'].pop())
        E.save(self.b, state, base)
        self.assertNotIn('removed', json.loads(self.file('labels.json')))

    def test_the_exits_of_compose_are_in_the_state_and_in_the_file_only_when_changed(self):
        gone = json.loads(self.file('labels.json'))
        exits = [e for e in gone['labels'] if e['type'] == 'exit']
        gone['labels'] = [e for e in gone['labels'] if e['type'] != 'exit']
        self.write('labels.json', json_text(gone))
        self.write('ornaments.json', json_text({'generated': [
            {**{k: v for k, v in e.items() if k != 'note'}, 'source': {'rule': 'exit.zone_line', 'key': 'x'}} for e in exits]}))
        before = self.file('labels.json')
        state, base = self.state()
        auto = [e for e in state['labels'] if e.get('_from') == 'exits']
        self.assertEqual([e['id'] for e in auto], [e['id'] for e in exits])
        self.assertEqual((E.save(self.b, state, base), self.file('labels.json')), ([], before))
        del auto[0]['_from']
        auto[0]['label']['text'] = 'Out'
        state['labels'].remove(auto[1])
        state['removed'].append(auto[1])
        E.save(self.b, state, base)
        doc = json.loads(self.file('labels.json'))
        self.assertEqual([(e['id'], e['by_hand']) for e in doc['labels'] if e['type'] == 'exit'], [(auto[0]['id'], True)])
        self.assertNotIn('_from', self.file('labels.json'))
        self.assertNotIn(auto[1]['id'], [e['id'] for e in E.read(self.b)['state']['labels']])

    def test_title_and_compass_change_by_hand_only_and_are_checked_first(self):
        state, base = self.state()
        state |= {'title': {'at': [900, 80]}, 'compass': {'size': 0.8}}
        self.assertEqual(sorted(E.save(self.b, state, base)), ['compass.json', 'title.json'])
        doc = json.loads(self.file('title.json'))
        self.assertEqual((doc.pop('by_hand'), doc['generated']['at']), ({'at': [900, 80]}, [1024, 80]))
        state, base = self.state()
        state['labels'][0]['label']['text'] = 'Never'
        with self.assertRaisesRegex(E.Wrong, '^title.json: .*share of the full size'):
            E.save(self.b, {**state, 'title': {'size': 9}}, base)
        self.assertNotIn('Never', self.file('labels.json'))

    def test_automatic_again_after_mg_title_took_the_place_by_hand(self):
        shutil.copytree(os.path.join(REPO, 'assets/ornaments'), os.path.join(self.repo, 'assets/ornaments'))
        for part, was in (('title', [900, 600]), ('compass', [500, 900])):
            auto = E.PARTS[1 if part == 'title' else 2].module.work_out(self.b, self.repo)[0]['generated']
            state, base = self.state()
            E.save(self.b, {**state, part: {'at': was, 'size': .6}}, base)
            self.write(f'{part}.json', json_text(E.PARTS[1 if part == 'title' else 2].module.work_out(self.b, self.repo)[0]))
            self.assertEqual(json.loads(self.file(f'{part}.json'))['generated']['at'], was)
            self.assertEqual(E.generated(self.b)[part], auto)
            state, base = self.state()
            E.save(self.b, {**state, part: {}}, base)
            self.assertEqual({k: json.loads(self.file(f'{part}.json'))[k] for k in ('generated', 'by_hand')}, {'generated': auto, 'by_hand': {}})

    def test_a_label_that_is_again_as_in_git_has_no_mark(self):
        git = lambda *a: subprocess.run(['git', '-C', self.repo, '-c', 'user.name=t', '-c', 'user.email=t@t', *a], check=True, capture_output=True)
        git('init', '-q'); git('add', 'zones'); git('commit', '-qm', 'x')
        before, (state, base) = self.file('labels.json'), self.state()
        moved = copy.deepcopy(state)
        moved['labels'][0]['label']['offset'] = [1, 2]
        E.save(self.b, moved, base)
        self.assertIn('by_hand', self.file('labels.json'))
        E.save(self.b, state, E.read(self.b))
        self.assertEqual(self.file('labels.json'), before)

    def test_a_map_without_a_title_has_none_in_its_state(self):
        os.remove(os.path.join(self.b.zone, 'title.json'))
        state, base = self.state()
        self.assertEqual(('title' in state, base['files']['title.json']), (False, None))
        self.assertEqual(E.save(self.b, state, base), [])

    def test_files_that_changed_are_named_and_nothing_is_written(self):
        state, base = self.state()
        state['title'] = {'at': [900, 80]}
        self.write('labels.json', self.file('labels.json') + ' ')
        with self.assertRaises(E.Behind) as e:
            E.save(self.b, state, base)
        self.assertEqual(e.exception.files, ['labels.json'])
        self.assertNotIn('900', self.file('title.json'))

    def test_of_two_saves_at_once_one_is_behind(self):
        state, base = self.state()
        got = []

        def one(n):
            mine = copy.deepcopy(state)
            mine['labels'][0]['label']['text'] = f'By {n}'
            try:
                got.append(bool(E.save(self.b, mine, base)))
            except E.Behind:
                got.append(False)
        threads = [threading.Thread(target=one, args=(n,)) for n in range(4)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        self.assertEqual(sorted(got), [False, False, False, True])

    def test_what_is_no_label_is_refused(self):
        for bad in ({'id': 'x'}, lab(''), 'x'):
            state, base = self.state()
            with self.assertRaises(E.Wrong):
                E.save(self.b, {**state, 'labels': [*state['labels'], bad] if bad != 'x' else [lab('a'), lab('a')]}, base)

    def test_the_glow_of_a_label_and_of_a_kind(self):
        was = json.loads(self.file('labels.json'))
        state, base = self.state()
        self.assertEqual(state['glow'], {})
        state['labels'][0]['look'] = {'glow': {'width_px': 3, 'colour': '#ffffff'}}
        state['glow'] = {'place': {'strength': 1}, 'red-arrow': {}}
        E.save(self.b, state, base)
        doc = json.loads(self.file('labels.json'))
        self.assertEqual((doc['glow'], doc['labels'][0]['look'], doc['labels'][0]['by_hand']), ({'place': {'strength': 1}}, {'glow': {'width_px': 3, 'colour': '#ffffff'}}, True))
        state, base = self.state()
        state['glow'] = {}
        del state['labels'][0]['look']
        E.save(self.b, state, base)
        was['labels'][0]['by_hand'] = True        # git does not have the map here, so the mark stays
        self.assertEqual(json.loads(self.file('labels.json')), was)
        for bad in ({'place': {'width_px': 99}}, {'place': {'colour': 'red'}}):
            state, base = self.state()
            with self.assertRaisesRegex(E.Wrong, 'glow of place'):
                E.save(self.b, {**state, 'glow': bad}, base)

    def test_a_state_without_labels_leaves_the_file_alone_and_a_key_of_nobody_is_not_saved(self):
        _, base = self.state()
        self.assertEqual(E.save(self.b, {'later': [1]}, base), [])

    def test_an_alternate_gets_its_patch_after_the_files(self):
        state, base = self.state()
        state['labels'][0]['label']['text'] = 'New'
        with mock.patch.object(alternate, 'ready', side_effect=lambda b: seen.append('New' in self.file('labels.json')) or []) as _:
            seen = []
            E.save(self.b, state, base)
        self.assertEqual(seen, [False, True])


class Rebase(unittest.TestCase):
    BASE = {'labels': [lab('a'), lab('b'), lab('c'), lab('exit', _from='exits')], 'removed': [], 'title': {}, 'compass': {}}

    def three(self, mine, now):
        out = []
        for change in (mine, now):
            s = copy.deepcopy(self.BASE)
            change(s)
            out.append(s)
        return E.rebase(out[0], self.BASE, out[1])

    def test_each_ones_changes_are_there(self):
        def mine(s):
            s['labels'][0]['label']['text'] = 'Mine'
            s['removed'].append(s['labels'].pop(1))
            s['labels'].append(lab('new'))
            s['title'] = {'at': [1, 2]}

        def now(s):
            s['labels'][2]['label']['text'] = 'Theirs'
            s['labels'].insert(0, lab('theirs'))
            s['compass'] = {'size': 0.8}
        got, both = self.three(mine, now)
        self.assertEqual([(e['id'], e['label']['text']) for e in got['labels']],
                         [('theirs', 'Shop'), ('a', 'Mine'), ('c', 'Theirs'), ('new', 'Shop'), ('exit', 'Shop')])
        self.assertEqual(([e['id'] for e in got['removed']], got['title'], got['compass'], both), (['b'], {'at': [1, 2]}, {'size': 0.8}, []))

    def test_what_both_changed_is_named_and_the_persons_stays(self):
        def mine(s):
            s['labels'][0]['label']['text'] = 'Mine'
            s['removed'].append(s['labels'].pop(1))
            s['labels'][1]['label']['text'] = 'Mine too'
            s['title'] = {'at': [1, 2]}

        def now(s):
            s['labels'][0]['label']['text'] = s['labels'][1]['label']['text'] = 'Theirs'
            del s['labels'][2]
            s['title'] = {'at': [3, 4]}
        got, both = self.three(mine, now)
        self.assertEqual([e['label']['text'] for e in got['labels']], ['Mine', 'Mine too', 'Shop'])
        self.assertEqual(([e['id'] for e in got['removed']], got['title'], sorted(both)), (['b'], {'at': [1, 2]}, ['a', 'b', 'c', 'title']))

    def test_the_glow_of_each_kind_goes_for_itself(self):
        base = {'glow': {'a': {'strength': 1}, 'b': {'strength': 1}}}
        got = lambda mine, now: E.rebase({'glow': mine}, base, {'glow': now})
        self.assertEqual(got({**base['glow'], 'c': {'strength': 0}}, {'a': {'strength': 1}}), ({'glow': {'a': {'strength': 1}, 'c': {'strength': 0}}}, []))
        self.assertEqual(got({'a': {'strength': 0.5}}, {'a': {'strength': 0}, 'b': {'strength': 1}}), ({'glow': {'a': {'strength': 0.5}}}, ['glow.a']))
        self.assertEqual(E.rebase({}, {}, base)[0]['glow'], base['glow'])          # a draft from before there was one

    def test_each_sign_goes_for_itself_and_so_does_the_box(self):
        at = lambda *v: {'at': [*v]}
        base = {'signs': {'signs': {'a': at(1, 1), 'b': at(2, 2)}}}
        got = lambda mine, now, was=base: E.rebase({'signs': mine}, was, {'signs': now})
        self.assertEqual(got({'signs': {'a': at(5, 5), 'b': at(2, 2)}}, {'signs': {'a': at(1, 1), 'c': at(3, 3)}, 'box': at(9, 9)}),
                         ({'signs': {'signs': {'a': at(5, 5), 'c': at(3, 3)}, 'box': at(9, 9)}}, []))
        self.assertEqual(got({'signs': {'a': at(5, 5), 'b': at(2, 2)}, 'box': at(7, 7)}, {'signs': {'a': at(6, 6), 'b': at(2, 2)}, 'box': at(8, 8)}),
                         ({'signs': {'signs': {'a': at(5, 5), 'b': at(2, 2)}, 'box': at(7, 7)}}, ['signs.a', 'signs.box']))
        self.assertEqual(got({}, base['signs']), ({'signs': {}}, []))              # automatic again
        self.assertEqual(got({}, {}, {'signs': {}}), ({'signs': {}}, []))
        self.assertEqual(E.rebase({}, {}, base), (base, []))                       # a draft from before the map had signs
        self.assertNotIn('signs', E.rebase({}, {}, {})[0])

    def test_the_same_change_by_both_is_none(self):
        def same(s):
            s['labels'][0]['label']['text'] = 'Same'
        got, both = self.three(same, lambda s: (same(s), s['labels'][0].update(by_hand=True)))
        self.assertEqual((got['labels'][0]['by_hand'], both), (True, []))

    def test_an_exit_that_came_into_the_file_is_the_files(self):
        got, both = self.three(lambda s: None, lambda s: s['labels'][3].pop('_from'))
        self.assertEqual((['_from' in e for e in got['labels']], both), ([False] * 4, []))

    def test_other_keys_pass_and_lists_with_ids_go_one_by_one(self):
        base = {'labels': [], 'removed': [], 'remarks': [{'id': 'x', 't': 1}, {'id': 'y', 't': 1}], 'plain': 1}
        now = {'labels': [], 'removed': [], 'remarks': [{'id': 'x', 't': 2}, {'id': 'y', 't': 1}], 'plain': 2}
        got, both = E.rebase({**base, 'remarks': [{'id': 'x', 't': 1}, {'id': 'y', 't': 3}, {'id': 'z', 't': 1}], 'unknown': {'a': [1]}}, base, now)
        self.assertEqual((got['remarks'], got['plain'], got['unknown'], both),
                         ([{'id': 'x', 't': 2}, {'id': 'y', 't': 3}, {'id': 'z', 't': 1}], 2, {'a': [1]}, []))


    def test_the_lists_of_a_key_go_one_by_one_too_and_the_persons_order_stays(self):
        base = {'decor': {'areas': [], 'items': [{'id': i, 't': 1} for i in 'abc'], 'removed': []}}
        mine = {'decor': {'areas': [], 'items': [{'id': i, 't': 1} for i in 'cb'], 'removed': [{'id': 'a', 't': 1}]}}
        now = {'decor': {'areas': [], 'items': [{'id': i, 't': 2 if i == 'b' else 1} for i in 'abcd'], 'removed': []}}
        got, both = E.rebase(mine, base, now)
        self.assertEqual((got, both), ({'decor': {'areas': [], 'items': [{'id': 'c', 't': 1}, {'id': 'b', 't': 2}, {'id': 'd', 't': 1}],
                                                  'removed': [{'id': 'a', 't': 1}]}}, []))
        now['decor']['items'][0]['t'] = 3
        self.assertEqual(E.rebase(mine, base, now)[1], ['a'])


class Drafts(Repo):
    def test_an_older_draft_of_a_window_changes_nothing_not_even_after_it_was_put_away(self):
        base = E.read(self.b)
        E.keep_draft(self.b, {'v': 2}, base, 'a', 2)
        E.keep_draft(self.b, {'v': 1}, base, 'a', 1)
        self.assertEqual(E.draft(self.b)['state'], {'v': 2})
        E.put_away(self.b, 'a', 4)
        E.keep_draft(self.b, {'v': 3}, base, 'a', 3)
        self.assertIsNone(E.draft(self.b))

    def test_a_window_does_not_write_over_the_draft_of_another_unless_it_says_so(self):
        base = E.read(self.b)
        E.keep_draft(self.b, {'v': 'a'}, base, 'a', 1)
        with self.assertRaises(E.Elsewhere) as e:
            E.keep_draft(self.b, {'v': 'b'}, base, 'b', 1)
        E.keep_draft(self.b, {'v': 'b'}, base, 'b', 2, over=e.exception.rev)
        self.assertRaises(E.Elsewhere, E.keep_draft, self.b, {'v': 'a'}, base, 'a', 2)
        self.assertEqual(E.draft(self.b)['state'], {'v': 'b'})

    def test_a_save_leaves_another_windows_draft_and_one_that_is_replaced_is_kept(self):
        base, old = E.read(self.b), os.path.join(self.repo, E.FOLDER, 'drafts/old/*.json')
        E.keep_draft(self.b, {'v': 'a'}, base, 'a', 1)
        E.put_away(self.b, 'b', 1)
        self.assertEqual(E.draft(self.b)['state'], {'v': 'a'})
        E.keep_draft(self.b, {'v': 'b'}, base, 'b', 2, over='a:1')
        self.assertEqual([json.loads(text_of(p))['state'] for p in glob.glob(old)], [{'v': 'a'}])
        E.put_away(self.b, 'c', 1, over='b:2')
        self.assertIsNone(E.draft(self.b))

    def test_many_drafts_at_once_leave_a_whole_one_and_a_damaged_one_is_told(self):
        base = E.read(self.b)
        with concurrent.futures.ThreadPoolExecutor(8) as pool:
            list(pool.map(lambda n: E.keep_draft(self.b, {'n': n, 'text': 'x' * 100000}, base), range(60)))
        self.assertEqual(len(E.draft(self.b)['state']['text']), 100000)
        self.assertIsNone(E.unreadable(self.b))
        with open(E._draft(self.b), 'w') as fh:
            fh.write('{"map"')
        self.assertIsNone(E.draft(self.b))
        self.assertIn('cannot be read', E.unreadable(self.b))

    def test_a_draft_is_kept_listed_and_put_away_and_the_last_ones_stay(self):
        state, base = self.state()
        E.keep_draft(self.b, {**state, 'unknown': 5}, base)
        self.assertEqual((E.draft(self.b)['state']['unknown'], [(d['map'], d['behind']) for d in E.drafts(self.repo)]), (5, [(MAP, [])]))
        self.write('compass.json', '{}')
        self.assertEqual(E.drafts(self.repo)[0]['behind'], ['compass.json'])
        for n in range(E.OLD + 3):
            E.keep_draft(self.b, {'n': n}, base)
            E.put_away(self.b)
        E.put_away(self.b)                        # none there: nothing to do
        old = sorted(glob.glob(E.folder(self.repo, 'drafts', 'old', '*')))
        self.assertEqual((E.draft(self.b), len(old), json.loads(text_of(old[-1]))['state']), (None, E.OLD, {'n': E.OLD + 2}))

    def test_a_file_that_is_just_being_replaced_is_read_again(self):
        real, refused = open, [PermissionError(13, 'in use')] * 3
        busy = lambda *a, **kw: (_ for _ in ()).throw(refused.pop()) if refused else real(*a, **kw)
        with mock.patch('builtins.open', busy):
            self.assertIn(b'labels', E.data_of(os.path.join(self.b.zone, 'labels.json')))
        with mock.patch('builtins.open', side_effect=PermissionError(13, 'not yours')), mock.patch.object(E.time, 'sleep'):
            self.assertRaises(PermissionError, E.data_of, 'x')

    def test_a_draft_that_cannot_be_read_is_set_aside_not_lost(self):
        os.makedirs(E.folder(self.repo, 'drafts'))
        with open(E._draft(self.b), 'w') as fh:
            fh.write('{"half')
        self.assertEqual((E.draft(self.b), E.drafts(self.repo)), (None, []))
        self.assertEqual(text_of(E._draft(self.b) + '.unreadable'), '{"half')


class Maps(Repo):
    def test_only_finished_maps_are_listed(self):
        self.assertEqual([(m['map'], m['name'], m['number'], m['line']) for m in E.maps(self.repo)], [(MAP, "Southern San d'Oria", '230_1', None)])
        os.remove(os.path.join(self.b.zone, 'map.svg'))
        self.assertEqual(E.maps(self.repo), [])

    def test_the_maps_of_this_repository(self):
        got = {m['map']: m for m in E.maps(REPO)}
        self.assertEqual((got['82/0']['alternate_of'], got['151/1']['line'], got['82/0']['theme']), ('104/0', 'Map #1', 'shadowreign'))


class PartsTwoAndThree(Repo):
    """Remarks and shapes go the way of the labels: load, draft, rebase, save, and a file that changed meanwhile."""

    def setUp(self):
        super().setUp()
        shutil.copy(os.path.join(REPO, 'zones', MAP, 'decor.svg'), self.b.zone)
        self.note = {'id': 'gate', 'by': 'Akaden', 'at': '2026-12-15', 'kind': 'draw', 'text': 'The gate.', 'why': 'review'}
        for role in ('cartographer', 'decorator'):      # two roles may have a remark of one id
            self.feedback(role, [self.note, {**self.note, 'id': f'other-{role}'}])

    def feedback(self, role, remarks):
        self.write(f'{role}.feedback.json', json.dumps({'format': 'remapster-feedback/1', 'role': role, 'remarks': remarks}, indent=1) + '\n')

    def test_a_save_writes_only_what_changed(self):
        state, base = self.state()
        self.assertEqual(E.save(self.b, state, base), [])
        state['remarks'].append({'id': '_1', 'role': 'reviewer', 'by': 'Spalose', 'text': 'Look here.', 'pin': [500, 500], 'drawings': []})
        state['decor']['items'][0]['attrs']['data-unreached'] = '1'
        self.assertEqual(sorted(E.save(self.b, state, base)), ['decor.svg', 'reviewer.feedback.json'])
        self.assertEqual(E.read(self.b)['state']['remarks'][-1]['id'], 'look-here')
        with self.assertRaises(E.Behind) as e:
            E.save(self.b, state, base)
        self.assertEqual(e.exception.files, ['reviewer.feedback.json', 'decor.svg'])

    def test_a_remark_that_both_changed_is_named_with_its_role(self):
        (state, base), (now, _) = self.state(), self.state()
        state['remarks'][2]['text'], now['remarks'][2]['text'] = 'Mine.', 'Theirs.'
        got, both = E.rebase(state, base['state'], now)
        self.assertEqual((got['remarks'][2]['text'], both), ('Mine.', ['decorator:gate']))
        state['remarks'].append({'id': '_1', 'role': 'surveyor', 'by': 'Spalose', 'text': 'New.', 'pin': [500, 500], 'drawings': []})
        self.assertEqual([r['role'] for r in E.rebase(state, base['state'], now)[0]['remarks']], ['surveyor', *['cartographer'] * 2, *['decorator'] * 2])

    def test_a_pull_loses_no_shape_and_no_remark(self):
        state, base = self.state()
        items = state['decor']['items']
        mine, gone, theirs, theirs_gone, clash = (i['id'] for i in items[:5])
        items[0]['attrs']['data-unreached'] = items[4]['attrs']['data-unreached'] = '1'
        state['decor']['removed'].append(items.pop(1))
        items.append({**copy.deepcopy(items[0]), 'id': 'new.1'})
        state['remarks'][0]['text'] = 'Mine.'
        state['remarks'].append({'id': '_1', 'role': 'decorator', 'by': 'Spalose', 'text': 'New.', 'pin': [500, 500], 'drawings': []})
        E.keep_draft(self.b, state, base)
        there = E.read(self.b)                    # what the pull brings: one changed, one gone, one changed on both sides, one more
        for i in there['state']['decor']['items']:
            if i['id'] in (theirs, clash):
                i['attrs']['data-name'] = 'theirs'
        there['state']['decor']['items'] = [i for i in there['state']['decor']['items'] if i['id'] != theirs_gone]
        there['state']['decor']['items'].append({**copy.deepcopy(items[0]), 'id': 'theirs.new'})
        E.save(self.b, there['state'], E.read(self.b))
        self.feedback('decorator', [{**self.note, 'text': 'Theirs.'}, {**self.note, 'id': 'one-more'}])
        d = E.draft(self.b)
        now = E.read(self.b)
        got, both = E.rebase(d['state'], d['base']['state'], now['state'])
        self.assertEqual(both, [clash])
        self.assertEqual([(r['role'], r['id'], r['text']) for r in got['remarks']], [
            ('cartographer', 'gate', 'Mine.'), ('cartographer', 'other-cartographer', 'The gate.'), ('decorator', 'gate', 'Theirs.'),
            ('decorator', 'one-more', 'The gate.'), ('decorator', '_1', 'New.')])
        E.save(self.b, got, now)
        decor = E.read(self.b)['state']['decor']
        at = {i['id']: i['attrs'] for i in decor['items']}
        self.assertEqual({i['id'] for i in decor['removed']}, {gone, theirs_gone})
        self.assertEqual(([at[i].get('data-unreached') for i in (mine, clash)], at[theirs]['data-name'], 'data-name' in at[clash]), (['1', '1'], 'theirs', False))
        self.assertLessEqual({'new.1', 'theirs.new'}, set(at))
        self.assertEqual(len(at) + 2, len(base['state']['decor']['items']) + 2)

    def test_one_side_removes_what_the_other_changed(self):
        state, base = self.state()
        there = copy.deepcopy(base['state'])
        state['decor']['items'][0]['attrs']['data-unreached'] = '1'
        there['decor']['removed'].append(there['decor']['items'].pop(0))
        i = base['state']['decor']['items'][0]['id']
        got, both = E.rebase(state, base['state'], there)
        self.assertEqual((both, [x['id'] for x in got['decor']['items']].count(i), got['decor']['removed']), ([i], 1, []))
        got, both = E.rebase(there, base['state'], state)
        self.assertEqual((both, [x['id'] for x in got['decor']['items']].count(i), [x['id'] for x in got['decor']['removed']]), ([i], 0, [i]))


if __name__ == '__main__':
    unittest.main()
