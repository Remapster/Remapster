"""The signs, their box and the names at vortices in the map editor (docs/mapgen/EDITOR.md): what an editor sets stays over the step, a compose,
an agent's new files and another person's change."""
import copy
import json
import os
import re
import unittest
from unittest import mock

from tools.mapgen import byhand, compose, editdoc as E, editpic as P, signs as S
from tools.mapgen.tests.test_compose import HEAD, by_id
from tools.mapgen.tests.test_signs import SIGN, WAYS, Case

A, B = SIGN('a'), SIGN('b')


class Signs(Case):
    def setUp(self):
        super().setUp()
        self.step()
        compose.build(self.b, self.repo.root)

    def save(self, hand, base=None):
        base = base or E.read(self.b)
        return E.save(self.b, {**copy.deepcopy(base['state']), 'signs': hand}, base)

    def file(self):
        with open(os.path.join(self.b.zone, S.FILE), encoding='utf-8') as fh:
            return json.load(fh)

    def drawn(self, hand=None):
        return P.draw(self.b, signs=E.read(self.b)['state']['signs'] if hand is None else hand)['signs']

    def test_a_save_writes_only_what_is_by_hand(self):
        was = self.file()
        self.assertEqual(E.read(self.b)['state']['signs'], {})
        self.assertEqual(self.save({}), [])
        hand = {'signs': {A: {'at': [1200, 130]}}, 'box': {'at': [600, 1600]}}
        self.assertEqual(self.save(hand), [S.FILE])
        self.assertEqual(self.file(), {**was, 'by_hand': hand})
        self.assertEqual((E.read(self.b)['state']['signs'], self.save(hand)), (hand, []))

    def test_empty_entries_are_nothing_by_hand_and_a_mistake_is_said_before_a_write(self):
        self.b.write_json({**self.file(), 'by_hand': {'signs': {A: {}}, 'box': {}}}, S.FILE)
        self.assertEqual((E.read(self.b)['state']['signs'], self.save({})), ({}, []))
        with self.assertRaisesRegex(E.Wrong, f'^{S.FILE}: "at" of box by hand is two numbers'):
            self.save({'box': {'at': 'there'}})
        self.assertIn('error', self.drawn({'box': {'at': 'there'}}))

    def test_it_stays_over_the_step_and_a_compose(self):
        hand = {'signs': {A: {'at': [1100, 140]}}, 'box': {'at': [600, 1600]}}
        self.save(hand)
        for _ in range(2):
            self.step()
            root, _ = self.composed()
            self.assertEqual(self.file()['by_hand'], hand)
            self.assertIn('translate(275 35)', by_id(root, f'sign.{A}').get('transform'))
        frame = S.standing(self.b, self.repo.root).frames()['box']
        self.assertEqual([(frame[0] + frame[2]) / 2, (frame[1] + frame[3]) / 2], [600, 1600])

    def test_what_the_page_shows_is_what_compose_draws(self):
        hand = {'signs': {A: {'at': [1100, 140]}}, 'box': {'at': [600, 1600]}}
        got = self.drawn(hand)                          # not saved yet
        self.save(hand)
        root, _ = self.composed()
        plain = lambda svg: re.sub(r'\s+', '', re.sub(r' id="[^"]*"| clip-path="[^"]*"| xmlns(:\w+)?="[^"]*"', '', svg))
        for i in WAYS:
            self.assertEqual(plain(got['signs'][SIGN(i)]['svg']), plain(P._svg(by_id(root, f'sign.{SIGN(i)}'))))
        self.assertEqual(plain(got['box']['svg']), plain(P._svg(by_id(root, S.BOX))))
        self.assertEqual((got['instead'], got['arrows'], got['signs'][A]['to']), (sorted(map(SIGN, WAYS)), [], 'Aydeewa Subterrane'))

    def test_a_moved_box_keeps_its_size_and_lines_when_those_of_the_step_change(self):
        box, at = self.drawn({})['box'], [600, 1600]
        self.save({'box': {'at': at, 'size': box['size'], 'lines': box['lines']}})      # as the page saves a move
        with mock.patch.object(S, 'place_legend', return_value={'at': [300, 1800], 'size': 0.7, 'lines': 2}):
            self.step()
        self.assertEqual(self.file()['generated']['box'], {'at': [300, 1800], 'size': 0.7, 'lines': 2})
        got = self.drawn()['box']
        self.assertEqual((got['at'], got['size'], got['lines']), (at, box['size'], box['lines']))

    def test_automatic_again(self):
        auto = self.file()
        self.save({'signs': {A: {'at': [1100, 140]}}, 'box': {'at': [600, 1600]}})
        self.step()
        self.assertEqual(self.file()['generated'], auto['generated'])
        self.assertEqual(self.drawn({'signs': {A: {'at': [1100, 140]}}})['box']['at'], auto['generated']['box']['at'])
        old = self.file()                               # until 2026-12-31 the step wrote the place by hand into `generated` too
        old['generated']['box']['at'] = [600, 1600]
        self.b.write_json(old, S.FILE)
        self.assertEqual(self.drawn({'signs': {A: {'at': [1100, 140]}}})['box']['at'], auto['generated']['box']['at'])
        self.save({})
        self.assertEqual(self.file(), auto)
        with mock.patch.object(S, 'work_out', side_effect=AssertionError):       # it takes seconds, and nothing asks for it here
            self.drawn({'box': {'at': [700, 700]}})
            self.save({'box': {'at': [700, 700]}})

    def test_the_change_of_a_second_person_and_mine(self):
        base = E.read(self.b)
        self.save({'signs': {B: {'at': [1210, 250]}}})
        mine = {**copy.deepcopy(base['state']), 'signs': {'signs': {A: {'at': [1100, 140]}}}}
        with self.assertRaises(E.Behind):
            E.save(self.b, mine, base)
        now = E.read(self.b)
        got, both = E.rebase(mine, base['state'], now['state'])
        E.save(self.b, got, now)
        self.assertEqual((self.file()['by_hand'], both), ({'signs': {A: {'at': [1100, 140]}, B: {'at': [1210, 250]}}}, []))

    def test_only_the_number_moves_where_a_door_of_the_map_is_the_sign(self):
        self.enterContext(mock.patch.dict(S.DOORS, {900: ('burrow-door-', 27)}))
        with open(os.path.join(self.b.zone, 'decor.svg'), 'w') as fh:
            fh.write(HEAD + '<g id="landmarks">' + ''.join(f'<use id="door.{i}" href="#rm-burrow-door-north-east" x="{WAYS[i][0] - 3}" y="{WAYS[i][1] - 4.7}" width="6" height="5"/>' for i in 'abc') + '</g></svg>')
        self.step()
        got = self.drawn({'signs': {A: {'number_at': [1000, 300]}}})
        self.assertEqual((got['signs'][A]['svg'], got['signs'][A]['number_at'], got['arrows']), ('', [1000, 300], [SIGN('d')]))
        self.assertIn('burrow-door', got['box']['svg'])

    def test_a_map_without_signs(self):
        os.remove(os.path.join(self.b.zone, S.FILE))
        self.assertNotIn('signs', E.read(self.b)['state'])
        self.assertIsNone(self.drawn({}))
        with self.assertRaisesRegex(E.Wrong, 'has no signs.json'):
            self.save({'box': {'at': [1, 1]}})


class Names(Case):
    I = 'teleport.swirling_vortex:102'

    def test_a_name_that_was_moved_and_changed_stays(self):
        self.exits('', marks=[('swirling_vortex', 102, 120, 60)])
        self.step()
        base = E.read(self.b)
        lab = next(e for e in base['state']['labels'] if e['id'] == self.I)
        self.assertEqual(lab[E.FROM], 'exits')          # compose draws it by itself so far
        mine = {k: v for k, v in lab.items() if k != E.FROM}
        mine = {**mine, 'anchor': {'map': [600, 300]}, 'label': {**mine['label'], 'text': 'To La Theine'}}
        E.save(self.b, {**base['state'], 'labels': [mine if e is lab else e for e in base['state']['labels']]}, base)
        path = os.path.join(self.b.zone, 'labels.json')

        def there():
            self.step()
            root, _ = self.composed()
            text = next((e for e in root.iter() if isinstance(e.tag, str) and self.I in (e.get('id') or '')), None)
            self.assertIsNotNone(text)
            self.assertEqual(''.join(text.itertext()), 'To La Theine')
            now = [e for e in E.read(self.b)['state']['labels'] if e['id'] == self.I]
            self.assertEqual([(e['anchor'], e.get('by_hand')) for e in now], [({'map': [600, 300]}, True)])
        there()
        with open(path) as fh:
            old = json.load(fh)
        new = {**old, 'labels': [{**lab, 'label': {**lab['label'], 'text': 'By an agent'}}]}
        with open(path, 'w') as fh:
            json.dump(byhand.keep(old, new)[0], fh)
        there()


if __name__ == '__main__':
    unittest.main()
