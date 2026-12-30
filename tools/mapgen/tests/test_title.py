"""The title of a map: how its scroll grows, how wide its text is, where it stands, and what compose draws of it (title.py, SPEC 43)."""
import itertools
import json
import os
import re
import unittest
from unittest import mock

import numpy as np
from lxml import etree
from shapely.geometry import box

from tools.mapgen import addon, cli, compose, review, title as T
from tools.mapgen.tests.test_compose import FLOOR, HAVE_RSVG, HEAD, REPO, RING, TempRepo, by_id, parse, street

SHAPE = T.Shape(REPO)
DRAWING = HEAD + f'<g id="floor-L0">{FLOOR}</g><g id="walls">{RING}</g></svg>'       # its floor lies under the top left and middle
FLAT = {0: street(lambda x, y: 0 * x)}


def title(name='Norg', size=1, floor=(None, None), **more):
    return T.Title({'title': name, **more}, SHAPE, size, floor)


def mask(*boxes):
    """The map with something in these boxes (px)."""
    out = np.zeros((2048 // T.CELL,) * 2, bool)
    for b in boxes:
        out[T.cells(b)] = True
    return out


FREE = mask()


class Scroll(unittest.TestCase):
    def parts(self, t):
        """(the middle, the left end, the right end) as text, without where they stand."""
        middle, left, right = t.drawn((1024, T.TOP), 'center')[0]
        return middle, left, right

    def test_the_ends_are_the_same_at_every_length_and_only_the_middle_is_wider(self):
        a, b = self.parts(title('Norg')), self.parts(title('The Eldieme Necropolis'))
        text = lambda e: etree.tostring(e)
        self.assertEqual(text(a[1]), text(b[1]))
        self.assertEqual(text(a[2][0]), text(b[2][0]))
        self.assertEqual(text(a[0][0]), text(b[0][0]))
        for t, m in ((title('Norg'), a), (title('The Eldieme Necropolis'), b)):
            sx, _, _, sy, _, sy0 = map(float, re.findall(T.SR._NUM, m[0].get('transform')))
            self.assertAlmostEqual(sx * (SHAPE.x1 - SHAPE.x0), t.middle, 2)
            self.assertEqual((sy, sy0), (1, 0))                              # as high, so its level lines are as thick
            self.assertRegex(m[2].get('transform'), r'^matrix\(-1 0 0 1 ')

    def test_the_middle_holds_nothing_that_a_stretch_would_bend(self):
        for path in SHAPE.part['middle'].iter(T.SVG + 'path'):
            self.assertRegex(path.get('d'), r'^M[\d.]+,[\d.]+ H[\d.]+$')

    def test_the_ends_meet_the_middle_on_whole_pixels_at_every_size(self):
        for size, name, (x, _, align) in itertools.product(T.SIZES, ('Norg', "Southern San d'Oria", 'East Sarutabaruta'), T.PLACES.values()):
            t = title(name, size)
            k, _, _, _, dx, _ = map(float, re.findall(T.SR._NUM, t.drawn((x, T.TOP), align, 1).get('transform')))
            for joint in (dx + k * SHAPE.x0, dx + k * (SHAPE.x0 + t.middle)):
                self.assertAlmostEqual(joint, round(joint), 3, (size, name, align))

    def test_a_short_name_still_has_a_scroll_and_a_long_line_widens_it(self):
        self.assertEqual(title('X').middle, T.LEAST)
        line = 'Map #1 - The Lowest Floor of the Whole Castle'
        self.assertGreater(title('Norg', line=line).middle, SHAPE.wide('line', line))

    def test_the_file_has_every_part_and_is_read_where_it_was_moved(self):
        moved = etree.fromstring(f'<g xmlns="{T.SVG[1:-1]}" transform="translate(5) scale(2)"/>')
        np.testing.assert_allclose(T.matrix(moved) @ [1, 1, 1], [7, 2, 1])
        with self.assertRaisesRegex(SystemExit, 'the transform rotate'):
            T.matrix(etree.fromstring('<g transform="rotate(9)"/>'))


class Text(unittest.TestCase):
    def test_widths_are_the_fonts(self):
        """Against Crimson Pro 400 itself, whose advances for these are 2515, 9810 and 11501 thousandths of its size."""
        size, space = SHAPE.look('name')
        for text, advance in (('NORG', 2515), ('SOUTHERN SAN D’ORIA', 9810), ('THE ELDIEME NECROPOLIS', 11501)):
            real = advance / 1000 * size + space * (len(text) - 1)
            self.assertLess(abs(SHAPE.wide('name', text) - real) / real, 0.01, text)

    def test_a_weight_whose_widths_nobody_knows_is_refused(self):
        shape = T.Shape(REPO)
        shape.part['name'].set('style', 'font-size:62px;font-weight:500')
        with self.assertRaisesRegex(SystemExit, 'not for 500'):
            shape.wide('name', 'NORG')

    def test_letter_spacing_goes_between_the_letters(self):
        size, space = SHAPE.look('name')
        self.assertAlmostEqual(SHAPE.wide('name', 'NN'), 2 * SHAPE.wide('name', 'N') + space)

    def test_capitals_and_the_apostrophe(self):
        self.assertEqual(T.capitals("Southern San d'Oria"), 'SOUTHERN SAN D’ORIA')

    def test_the_map_line_is_measured_as_italics(self):
        self.assertLess(SHAPE.wide('line', 'Map #1 - First Floor'), 20 * SHAPE.look('line')[0])
        self.assertNotEqual(SHAPE.wide('line', 'Map'), SHAPE.wide('name', 'Map') * SHAPE.look('line')[0] / SHAPE.look('name')[0])


class Levels(unittest.TestCase):
    def test_a_diamond_a_level_this_maps_dark_and_on_its_height(self):
        t = title('Castle Oztroja', floor=(1, 5))
        g = by_id(t.drawn((1024, T.TOP), 'center'), 'title.levels')
        ys = [float(re.findall(T.SR._NUM, e.get('transform'))[1]) + T.Shape.bounds(SHAPE, k)[1]
              for e, k in zip(g, ['level'] * 4 + ['here'])]
        self.assertEqual(['rm-f-label' in e[0].get('class') for e in g], [False] * 4 + [True])
        self.assertEqual(sorted(ys, reverse=True).index(ys[-1]), 1)          # the second from below
        self.assertAlmostEqual(sorted(ys)[1] - sorted(ys)[0], SHAPE.pitch)

    def test_the_box_has_room_for_all_of_it(self):
        one, five, many = (title('Norg', floor=(0, n)).box() for n in (1, 5, 20))
        self.assertGreater(five[2], one[2])
        self.assertLess(many[1], one[1])

    def test_one_level_and_a_zone_that_is_not_done_have_none(self):
        for floor in ((0, 1), (None, None)):
            self.assertIsNone(by_id(title(floor=floor).drawn((1024, 76), 'center'), 'title.levels'))


class Place(unittest.TestCase):
    TOP, LEFT = (0, 0, 2048, 700), (0, 0, 600, 700)

    def at(self, m, hand=None, sizes=T.SIZES, name='Norg'):
        return T.place([title(name, k) for k in sizes], m, hand)

    def test_the_first_free_place_wins(self):
        got = self.at(FREE)
        self.assertEqual((got['place'], got['at'], got['align'], got['size']), ('top', [1024, T.TOP], 'center', 1))
        middle = (900, 60, 1100, 200)
        self.assertEqual(self.at(mask(middle))['place'], 'top left')
        self.assertEqual(self.at(mask(middle, self.LEFT))['place'], 'top right')
        self.assertEqual(self.at(mask(self.TOP))['place'], 'bottom')

    def test_the_box_keeps_off_the_letters_strip(self):
        for size in T.SIZES:
            for name, (at, align) in {n: (p[:2], p[2]) for n, p in T.PLACES.items()}.items():
                b = title('Jugner Forest', size).box_at(at, align)
                self.assertTrue(T.free(FREE, b), (size, name))
        self.assertFalse(T.free(FREE, (T.GRID[0], 900, 400, 1000)))          # as near to the strip as this is too near

    def test_beside_the_places_along_the_edge(self):
        """Something stands in the way of all six, and beside it there is room."""
        spots = mask((960, 60, 1000, 300), (100, 60, 140, 300), (1900, 60, 1940, 300), (0, 1500, 2048, 2048))
        got = self.at(spots, sizes=(0.7,))
        self.assertEqual(got['place'], 'along the top')
        self.assertTrue(T.free(spots, title(size=0.7).box_at(got['at'], got['align'])))

    def test_no_line_of_the_grid_runs_through_the_name_where_there_is_a_choice(self):
        posts = [(x, 0, x + 40, 2048) for x in (100, 960, 1900)]             # in the way of all six places
        for blocked, place in (((0, 1500, 2048, 2048), 'along the top'), ((0, 0, 2048, 600), 'along the bottom')):
            t = title('Norg', 0.7)
            got = T.place([t], mask(blocked, *posts))
            (a, b), top = t.name_band(), t.box_at(got['at'], got['align'])[1]
            self.assertEqual((got['place'], T.crossed(top + a, top + b)), (place, False))
        low = title('Norg').box()
        h = round(low[3] - low[1])
        tight = mask((0, 0, 2048, 164), (0, 164 + h + 8, 2048, 2048))         # the only rows that are free have a line in them
        self.assertEqual(self.at(tight, sizes=(1,))['place'], 'along the top')

    def test_smaller_only_where_no_place_is_free_for_a_larger(self):
        wide = title('Norg').box()
        w = round(wide[2] - wide[0])
        full = mask((0, 0, 2048, 60), (T.GRID[0] + round(w * .9), 0, 2048, 2048), (0, 400, 2048, 2048))
        self.assertEqual(self.at(full)['size'], 0.8)
        fuller = mask((T.GRID[0] + round(w * .75), 0, 2048, 2048), (0, 400, 2048, 2048))
        self.assertEqual(self.at(fuller)['size'], 0.7)

    def test_none_is_said(self):
        with self.assertRaisesRegex(T.NoTitle, r'no place .* at 70% neither'):
            self.at(mask((0, 0, 2048, 2048)))
        with self.assertRaisesRegex(T.NoTitle, 'too long for a scroll'):
            self.at(FREE, name='The Name of a Zone That No One Would Ever Want to Write on a Map of This Size, or Any')

    def test_the_editors_place_and_size_are_taken_as_they_are(self):
        full = mask((0, 0, 2048, 2048))
        got = self.at(full, {'place': 'bottom right'}, sizes=(1,))
        self.assertEqual((got['place'], got['at']), ('bottom right', [T.RIGHT, T.BOTTOM]))
        got = self.at(FREE, {'at': [700, 900]}, sizes=(1,))
        self.assertEqual((got['place'], got['at'], got['align']), ('by hand', [700, 900], 'center'))


class Map(unittest.TestCase):
    """title.json and map.svg of a map whose zone is named."""

    def setUp(self):
        self.repo = self.enterContext(TempRepo())
        self.b = self.repo.bundle(DRAWING, FLAT)
        self.zone_json({'name': "Way's End", 'maps': [{'id': 0, 'remapster': 1}]})

    def zone_json(self, doc):
        with open(os.path.join(self.repo.root, 'zones', '900', 'zone.json'), 'w') as fh:
            json.dump({'format': 'remapster-zone/1', 'zone': 900, **doc}, fh)

    def build(self, **by_hand):
        if by_hand:
            self.b.write_json({**(T.read(self.b) or {'generated': {}}), 'by_hand': by_hand}, T.FILE)
        return T.build(self.b, self.repo.root)

    def said(self):
        with open(os.path.join(self.b.zone, T.FILE)) as fh:
            return json.load(fh)

    def drawn(self):
        return by_id(parse(compose.build(self.b, self.repo.root)), 'title')

    def test_the_step_writes_and_the_title_covers_nothing_drawn(self):
        self.assertEqual(self.build(), 'WAY’S END: top right')                  # the floor is under the top middle and left
        got = self.said()['generated']
        self.assertEqual(got, {'title': "Way's End", 'place': 'top right', 'at': [T.RIGHT, T.TOP], 'align': 'right', 'size': 1})
        self.assertFalse(box(*[v / 4 for v in title("Way's End").box_at(got['at'], got['align'])]).intersects(T.obstacles(self.b, self.repo.root)))
        before = self.said()
        self.build()
        self.assertEqual(self.said(), before)

    def test_labels_are_in_the_way(self):
        label = {'id': 'a', 'type': 'place', 'anchor': {'map': [440, 40]}, 'label': {'text': 'A Name'}, 'note': 'brief: x'}
        b = self.repo.bundle(DRAWING, FLAT, labels=[label])
        self.assertTrue(T.obstacles(b, self.repo.root).intersects(box(434, 36, 446, 44)))
        self.assertNotEqual(self.build(), 'WAY’S END: top right')

    def test_what_an_editor_wrote_wins_and_stays(self):
        self.build(title="World's End", line='Map #7', at=[1024, 900], size=0.8)
        got = self.said()
        self.assertEqual(got['by_hand'], {'title': "World's End", 'line': 'Map #7', 'at': [1024, 900], 'size': 0.8})
        self.assertEqual((got['generated']['title'], got['generated']['size']), ("Way's End", 0.8))
        self.build()
        self.assertEqual(self.said(), got)
        g = self.drawn()
        self.assertEqual([t.text for t in g.iter(T.SVG + 'text')], ['WORLD’S END', 'Map #7'])
        self.assertRegex(g.get('transform'), r'^matrix\(0\.2 0 0 0\.2 ')

    WRONG = ({'colour': 'red'}, {'place': 'middle'}, {'size': 'big'}, {'at': 'top'}, {'at': [1]}, {'at': [1, '2']}, {'level': 1}, {'title': 7})

    def test_a_wrong_word_by_hand_is_said(self):
        for hand in self.WRONG:
            with self.assertRaises(SystemExit, msg=hand):
                self.build(**hand)
            self.b.write_json({}, T.FILE)
        with self.assertRaisesRegex(SystemExit, 'A level is set in zone.json: mapgen levels <map> --set N'):
            self.build(level=1)

    def test_no_name_no_title(self):
        self.zone_json({'maps': [{'id': 0}]})
        self.assertEqual(self.build(), 'no title: zone 900 has no name in zone.json')
        self.assertIsNone(self.said()['generated']['title'])
        self.assertIsNone(self.drawn())
        self.assertIn('WORLD', self.build(title='World'))                    # by hand it has one

    def test_compose_draws_by_the_file_alone_and_without_it_as_before(self):
        plain = compose.build(self.b, self.repo.root)
        with open(plain, 'rb') as fh:
            before = fh.read()
        self.assertNotIn(b'id="title"', before)
        self.build()
        with mock.patch.object(T, 'place', side_effect=AssertionError):
            self.assertEqual(self.drawn().getparent().get('id'), 'ornaments.gen')
        self.build(hidden=True)
        compose.build(self.b, self.repo.root)
        with open(plain, 'rb') as fh:
            self.assertEqual(fh.read(), before)

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    def test_the_addon_has_no_title(self):
        self.build()
        svg, data = addon.build(compose.build(self.b, self.repo.root))
        self.assertNotIn('END', svg)
        self.assertEqual(data['labels'], [])
        self.assertIsNone(self.b.read_json('compose', 'compose.json')['addon_problem'])

    def test_a_place_by_hand_counts_in_compose_too(self):
        """With no `mg title` after the edit."""
        self.build()
        doc = self.said()
        want = {'bottom left': ({'place': 'bottom left'}, (T.LEFT, T.BOTTOM), 'left'), 'at': ({'at': [1000, 900]}, (1000, 900), 'center')}
        for hand, at, align in want.values():
            self.b.write_json({**doc, 'by_hand': hand}, T.FILE)
            self.assertEqual(self.drawn().get('transform'), title("Way's End").drawn(at, align).get('transform'))

    def final(self):
        with mock.patch.object(T.zonefile, 'resolve', return_value=(900, 0)):
            cwd = os.getcwd()
            self.addCleanup(os.chdir, cwd)
            os.chdir(self.repo.root)
            return cli.final_compose(self.b)

    def test_a_mistake_in_title_json_sends_no_role_round_again(self):
        for text in ('{"by_hand": {"palce": "x"}}', '{"by_hand": {"level": 3}}', '{"generated": {"title": "A", "at": "x"}}', 'no json'):
            with open(os.path.join(self.b.zone, T.FILE), 'w') as fh:
                fh.write(text)
            with mock.patch.object(T, 'build', side_effect=lambda b: T.read(b) and None):      # the step leaves the file as it is
                ok, line = self.final()
            self.assertTrue(ok, text)
            self.assertIn('warning: the map has no title: ', line)
            self.assertIsNone(by_id(parse(os.path.join(self.b.zone, 'map.svg')), 'title'))
            self.assertIsNone(review.open_failure(self.b, 'compose'))

    def test_a_run_finds_the_place_before_it_composes(self):
        ok, line = self.final()
        self.assertTrue(ok)
        self.assertIn('title: WAY’S END: top right', line)
        self.assertIsNotNone(by_id(parse(os.path.join(self.b.zone, 'map.svg')), 'title'))

    def test_the_levels_are_the_ones_in_zone_json_when_compose_runs(self):
        self.build()
        before = self.said()
        doc = {'name': "Way's End", 'maps': [{'id': 0, 'level': 1, 'level_by_hand': True}, {'id': 1, 'level': 2}]}
        self.zone_json(doc)
        g = self.drawn()
        self.assertEqual([len(by_id(g, 'title.levels')), T.LV.late(self.b)], [3, None])
        self.assertEqual(self.said(), before)                                 # no second copy of them
        doc['maps'][1]['level'] = 1
        self.zone_json(doc)
        self.assertEqual(T.LV.late(self.b), ('1/3', '1/2'))
        self.assertEqual(T.LV.late_maps(900, self.repo.root), ['900/0'])
        doc['maps'][1]['level'] = 'x'
        self.zone_json(doc)
        g = self.drawn()                                                      # the title is there, the indicator is not
        self.assertIsNone(by_id(g, 'title.levels'))
        self.assertIn('"level" is a whole number', self.b.read_json('compose', 'compose.json')['level_problem'])
        self.assertEqual(T.LV.late(self.b), None)                              # and no tool stops at it
        with mock.patch.object(T.zonefile, 'resolve', return_value=(900, 0)):
            self.assertIn('"level" is a whole number', T.step(self.b, self.repo.root)[1])

    def test_the_number_is_the_one_in_zone_json_when_compose_runs(self):
        doc = {'name': "Way's End", 'maps': [{'id': 0, 'visual_id': 4}, {'id': 1, 'visual_id': 5}]}
        self.zone_json(doc)
        self.build()
        line = lambda: by_id(self.drawn(), 'title.line').text
        self.assertEqual(line(), 'Map #4')
        doc['maps'][0]['visual_id'] = 0
        self.zone_json(doc)
        self.assertEqual(line(), 'Map #0')                                     # without the title's step
        self.build(line='By hand')
        self.assertEqual(line(), 'By hand')
        self.build(line='')                                                   # an editor took it off
        self.assertIsNone(by_id(self.drawn(), 'title.line'))

    def test_a_fault_in_the_title_stops_no_run(self):
        with mock.patch.object(T, 'step', side_effect=ValueError('x')):
            self.assertIn('ValueError: x', cli.ornament_step(self.b, 'title'))


class Texts(unittest.TestCase):
    ZONE = {'name': 'Castle', 'maps': [{'id': 1, 'visual_id': 3, 'remapster': 7}, {'id': 2, 'visual_id': 4, 'name': 'First Floor'},
                                       {'id': 5, 'remapster': 5}]}

    def of(self, i, doc=ZONE, levels=()):
        doc = {**doc, 'maps': [{**m, **({'level': levels[m['id']]} if m['id'] in levels else {})} for m in doc['maps']]}
        with mock.patch.multiple(T.zonefile, resolve=lambda *a: (900, i), load=lambda *a: doc):
            return T.texts(f'900/{i}', REPO)

    def test_the_map_line(self):
        self.assertEqual(self.of(1)[0]['line'], 'Map #3')
        self.assertEqual(self.of(2)[0]['line'], 'Map #4 - First Floor')
        said, _, missing = self.of(5)
        self.assertNotIn('line', said)
        self.assertIn('no visual_id', missing[0])                              # and not Remapster's in its place

    def test_no_line_in_a_zone_with_one_map(self):
        self.assertEqual(self.of(1, doc={'name': 'Field', 'maps': [{'id': 1, 'remapster': 1}]}), ({'title': 'Field'}, (None, None), []))

    def test_the_levels_or_which_maps_have_none(self):
        self.assertEqual(self.of(2, levels={1: 0, 2: 1, 5: 1})[1:], ((1, 2), []))
        self.assertEqual(self.of(1, levels={1: 0})[1:],
                         ((None, None), ['no floor indicator until every map of the zone has a level: 900/2, 900/5']))


if __name__ == '__main__':
    unittest.main()
