"""The signs at many ways into one zone, their box, and the names at vortices and Maws (signs.py, SPEC 57)."""
import json
import os
import pathlib
import re
import shutil
import unittest
from unittest import mock

import numpy as np

from tools.mapgen import addon, byhand, cli, compass, compose, draw, frame, signs as S, targets, title as T
from tools.mapgen.tests.test_compose import FLOOR, HAVE_RSVG, HEAD, REPO, TempRepo, by_id, parse, street

FLAT = {0: street(lambda x, y: 0 * x)}
WAYS = {'a': (300, 30), 'b': (300, 60), 'c': (300, 90), 'd': (60, 200)}            # map units: where each way ends
SHAPES = ('<path id="way.a" class="rm-f-floor_built" d="M220,25 L300,25 L300,35 L220,35 Z"/><path id="way.b" class="rm-f-floor_built" d="M220,55 L300,55 L300,65 L220,65 Z"/>'
          '<path id="way.c" class="rm-f-floor_built" d="M220,85 L300,85 L300,95 L220,95 Z"/><path id="way.d" class="rm-f-floor_built" d="M55,120 L65,120 L65,200 L55,200 Z"/>')
WALL = '<path id="wall.out" class="rm-m-wall_built" d="M220,25 L220,20 L20,20 L20,120 L55,120 M65,120 L220,120 L220,95 M220,85 L220,65 M220,55 L220,35"/>'
DRAWING = HEAD + f'<g id="floor-L0">{FLOOR}</g><g id="context">{SHAPES}</g><g id="walls">{WALL}</g></svg>'
SIGN = 'exit.zone_line:{}'.format


class Case(unittest.TestCase):
    def setUp(self):
        self.repo = self.enterContext(TempRepo())
        self.b = self.repo.bundle(DRAWING, FLAT, labels=[
            {'id': SIGN(i), 'type': 'exit', 'anchor': {'map': [x, y]}, 'arrow': {'angle': 0, 'gap': 1, 'length': 10},
             'label': {'text': 'Aydeewa Subterrane', 'offset': [15, 0], 'align': 'left', 'valign': 'middle'}} for i, (x, y) in WAYS.items()])
        for zone, name in ((900, "Way's End"), (68, 'Aydeewa Subterrane'), (102, 'La Theine Plateau')):
            os.makedirs(os.path.join(self.repo.root, 'zones', str(zone)), exist_ok=True)
            maps = [{'id': m, 'remapster': m + 1, 'visual_id': m + 1} for m in (0, 1)]
            self.write(zone, 'zone.json', {'format': 'remapster-zone/1', 'zone': zone, 'name': name, 'maps': maps})
        self.exits()

    def write(self, zone, name, doc):
        with open(os.path.join(self.repo.root, 'zones', str(zone), name), 'w') as fh:
            json.dump(doc, fh)

    def world(self, x, y):
        """The place in the game that lies at x, y, in map units."""
        fr = self.b.frame()
        o, e, n = (np.array(frame.project(fr, *p), float) for p in ((0, 0), (1, 0), (0, 1)))
        return [float(v) for v in np.linalg.solve(np.column_stack([e - o, n - o]), np.array((x, y)) - o)]

    def exits(self, ways='abcd', maps=(0, 1), color='#78aae6', marks=()):
        """exits.json with `ways` and the `marks` (marker, zone, x, y in map units); the zone lines are always all four."""
        line = lambda i: dict(zip('xy', self.world(*WAYS[i])))
        to = lambda i: {'zone': 68, 'map': maps['abcd'.index(i) % len(maps)]}
        self.write(900, 'exits.json', {'format': 'remapster-exits/1', 'zone': 900, 'exits': [
            *({'marker': f'zone_{n}', 'map': 0, **line(i), 'to': to(i), **({'color': color} if color else {})} for n, i in enumerate(ways)),
            *({'marker': m, 'map': 0, **dict(zip('xy', self.world(x, y))), 'to': {'zone': z, 'map': 0}} for m, z, x, y in marks)]})
        self.write(900, 'exits.generated.json', {'format': 'remapster-exits/1', 'zone': 900, 'exits': [
            {'marker': 'zone', 'map': 0, **line(i), 'to': to(i), 'ref': f'{i}->{i}2'} for i in WAYS]})

    def step(self, hand=None):
        """The step with this by_hand; signs.json after it."""
        if hand is not None:
            self.b.write_json({**(S.read(self.b) or {}), 'by_hand': hand}, S.FILE)
        self.line = S.build(self.b, self.repo.root)
        return S.read(self.b)

    def composed(self):
        path = compose.build(self.b, self.repo.root)
        with open(path, 'rb') as fh:
            return parse(path), fh.read()


class Step(Case):
    def test_a_sign_stands_across_the_end_of_its_way_and_looks_out(self):
        got = self.step()['generated']
        self.assertEqual(set(got['signs']), set(map(SIGN, WAYS)))
        for i, (x, y) in WAYS.items():
            s = got['signs'][SIGN(i)]
            out, side = (s['at'][0] - x * 4, s['at'][1] - y * 4) if i != 'd' else (s['at'][1] - y * 4, s['at'][0] - x * 4)
            self.assertTrue(-60 < out <= 0 and abs(side) <= 3, (i, s))
            self.assertAlmostEqual(s['turn'], 90 if i == 'd' else 0, delta=4)
            self.assertAlmostEqual(s['width'], 38, delta=6)
        self.assertEqual({s['n'] for s in got['signs'].values()}, {1, 2})
        self.assertEqual(got['zones'], {'68': {'colour': '#78aae6'}})
        self.assertEqual((got['box']['size'], got['box']['lines']), (1, 1))

    def test_four_ways_is_the_one_threshold(self):
        self.assertEqual(S.FROM, 4)
        self.exits('abc')
        self.assertIsNone(self.step())
        self.assertIn('4 ways into Aydeewa Subterrane by the zone lines, but exits.json has 3', S.build(self.b, self.repo.root, dry=True))
        with mock.patch.object(S, 'FROM', 3):
            self.assertIn('signs', self.step()['generated'])

    def test_a_zone_with_one_map_has_no_numbers_and_one_without_a_colour_gets_one(self):
        self.exits(maps=(0,), color=None)
        got = self.step()['generated']
        self.assertFalse(any('n' in s or 'number_at' in s for s in got['signs'].values()))
        self.assertEqual(got['zones']['68']['colour'], S.COLOURS[0])

    def test_two_zones_never_share_a_colour_of_ours(self):
        got = S.coloured({1: ({}, None), 2: ({}, S.COLOURS[0]), 3: ({}, None)})
        self.assertEqual(len(set(got.values())), 3)

    def test_a_way_that_the_drawing_has_not_takes_its_labels_place_and_is_named(self):
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:
            fh.write(re.sub(r'<path id="way.d"[^>]*/>', '', DRAWING))
        s = self.step()['generated']['signs'][SIGN('d')]
        self.assertEqual((s['at'], s['turn']), ([240, 800], 0))
        self.assertIn('d has no way of its own', self.line)

    def test_a_label_that_was_moved_away_does_not_take_its_sign_along(self):
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:
            fh.write(re.sub(r'<path id="way.d"[^>]*/>', '', DRAWING))
        path = os.path.join(self.b.zone, 'labels.json')
        with open(path) as fh:
            doc = json.load(fh)
        next(lab for lab in doc['labels'] if lab['id'] == SIGN('d'))['anchor']['map'] = [90, 200]
        with open(path, 'w') as fh:
            json.dump(doc, fh)
        self.assertEqual(self.step()['generated']['signs'][SIGN('d')]['at'], [240, 800])

    def test_the_sides_of_a_way_give_the_direction_where_its_end_is_askew(self):
        way = compose.shapely.Polygon([(0, 0), (50, 0), (42, 5), (0, 5)])
        self.assertAlmostEqual(S.along_sides(way, 180, 10, 25), 0, delta=3)
        self.assertAlmostEqual(S.along_sides(way, 180, 10, -160), -180, delta=3)

    def draw(self, context='', walls='', floor='', decor=None):
        """The drawing with something more in it."""
        doc = DRAWING.replace('</g><g id="walls">', f'{context}</g><g id="walls">').replace('</g><g id="context">', f'{floor}</g><g id="context">')
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:
            fh.write(doc.replace('</g></svg>', walls + '</g></svg>'))
        if decor:
            with open(os.path.join(self.b.zone, 'decor.svg'), 'w') as fh:
                fh.write(HEAD + decor + '</svg>')

    def test_a_sign_goes_back_along_its_way_off_a_line(self):
        """51/0, 61/0: the end of a way lies on a shore or a wall. The sign stands before it, turned as it was, its number with it."""
        free = self.step()['generated']['signs'][SIGN('a')]
        x = free['at'][0] / 4 + 3
        self.draw(walls=f'<path id="wall.near" class="rm-m-wall" d="M{x},5 L{x},50"/>')
        s = self.step()['generated']['signs'][SIGN('a')]
        self.assertTrue(4 <= free['at'][0] - s['at'][0] <= S.BACK, (free, s))
        self.assertEqual((s['at'][1], s['turn']), (free['at'][1], free['turn']))
        line = compose.LineString([(x, 5), (x, 50)]).buffer(.6)
        shown = compose.shapely.affinity.scale(S.bracket_box(s, S.Sign(self.repo.root)), .25, .25, origin=(0, 0))
        self.assertFalse(shown.intersects(line))
        self.draw(walls=f'<path id="trail.near" class="rm-m-trail" d="M{x},5 L{x},50"/>')                   # the side of a covered way is no wall
        self.assertEqual(self.step()['generated']['signs'][SIGN('a')]['at'], free['at'])

    def test_a_way_with_floor_of_the_map_under_its_end_opens_towards_its_exit(self):
        """51/0 z1f8: behind the zone line a covered way goes on over the floor of another hall. compose fades nothing there; the sign stood on
        the zone line and looked back in."""
        for name, more in (('floor', '<path id="floor.hall" class="rm-f-floor_built" d="M45,212 L80,212 L80,240 L45,240 Z"/>'), ('short', '')):
            tail = 'M55,200 L65,200 L65,216 L55,216 Z' if more else 'M55,200 L65,200 L65,205 L55,205 Z'
            doc = re.sub(r'<path id="way.d"[^>]*/>', f'<path id="way.d" class="rm-f-floor_built" d="{tail}"/>', DRAWING)
            doc = doc.replace('</g><g id="context">', f'<path id="floor.d" class="rm-f-floor_built" d="M55,120 L65,120 L65,200 L55,200 Z"/>{more}</g><g id="context">')
            with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:
                fh.write(doc)
            s = self.step()['generated']['signs'][SIGN('d')]
            self.assertAlmostEqual(s['turn'], 90, delta=3, msg=name)
            self.assertTrue(abs(s['at'][0] - 240) <= 3 and 800 < s['at'][1] <= 820, (name, s))
            self.assertNotIn('d has no way', self.line)

    def test_a_number_stands_level_with_its_own_sign_and_on_no_line(self):
        sign = {'at': [400, 400], 'turn': 0, 'width': 15}
        nothing = S.fine([])
        self.assertEqual(S.number_place(sign, nothing), [400 + S.OUT, 400])
        # a closed line, thin as walls are, too long to go round: farther out, still in the middle of the bar
        ring = compose.Polygon([(103.5, 80), (105, 80), (105, 120), (103.5, 120)]).exterior.buffer(.4)
        x, y = S.number_place(sign, S.fine([ring]))
        self.assertEqual(S.under(S.fine([ring]), x, y), 0)
        self.assertTrue(424 < x <= 400 + S.FARTHEST and y == 400, (x, y))
        # another sign under it: not between the two, nor beside the other's number (79/2)
        other = {'at': [430, 440], 'turn': 0, 'width': 15, 'number_at': [440, 425]}
        x, y = S.number_place(sign, nothing, [other])
        self.assertGreater(np.hypot(x - 440, y - 425), S.OWN - 1)
        self.assertLess(np.hypot(x - 400, y - 400), np.hypot(x - 430, y - 440))

    def test_a_number_stands_behind_the_bar_and_never_beside_an_arm(self):
        """Spalose, 2026-12-31: always on the broad flat side. Farther out first, then a little along the bar, but not round to an arm."""
        for turn in (0, 90, 135, -100):
            for width in S.WIDE:
                sign = {'at': [800, 800], 'turn': turn, 'width': width}
                for some in ([], [compose.box(195, 195, 230, 230)], [compose.box(150, 150, 250, 250)]):
                    off = np.subtract(S.number_place(sign, S.fine(some)), 800)
                    a = np.radians(turn)
                    out, along = off @ (np.cos(a), np.sin(a)), off @ (-np.sin(a), np.cos(a))
                    self.assertTrue(S.OUT - 1 <= out <= S.FARTHEST + 1 and abs(along) <= S.ALONG + 1, (turn, width, out, along))
        sign = {'at': [400, 400], 'turn': 0, 'width': 15}
        x, y = S.number_place(sign, S.fine([compose.box(104, 90, 125, 99)]))              # all of one half behind the bar: along it to the other
        self.assertTrue(x == 424 and 400 < y <= 400 + S.ALONG, (x, y))

    def test_a_number_that_still_covers_something_is_named(self):
        self.step()
        self.assertNotIn('still covers', self.line)
        x = WAYS['a'][0]
        self.draw(walls=''.join(f'<path id="wall.{n}" class="rm-m-wall" d="M{x + n},5 L{x + n},50"/>' for n in range(6, 40, 2)))
        s = self.step()['generated']['signs'][SIGN('a')]
        self.assertGreater(s['number_at'][0], s['at'][0])
        self.assertIn('a: its number still covers something', self.line)
        self.step({'signs': {SIGN('a'): {'number_at': [1100, 40]}}})                      # by hand it stands elsewhere
        self.assertNotIn('still covers', self.line)

    def test_the_number_of_a_sign_moved_by_hand_is_placed_where_the_sign_stands_now(self):
        """125/0 z3hu: what is in the way at the step's own place pushed the number off the middle at the other."""
        free = self.step()['generated']['signs'][SIGN('a')]
        x, y = (v / 4 for v in free['number_at'])
        self.draw(decor=f'<g id="decorations"><path id="rock" class="rm-m-wall" d="M{x - 3},{y - 1} L{x + 9},{y - 1}"/></g>')
        self.assertNotEqual(self.step()['generated']['signs'][SIGN('a')]['number_at'], free['number_at'])
        self.step({'signs': {SIGN('a'): {'at': [1700, 1200], 'turn': 90}}})
        got = S.standing(self.b, self.repo.root).signs[SIGN('a')]
        np.testing.assert_allclose(got['number_at'], [1700, 1200 + S.OUT], atol=1)

    def test_a_mirrored_symbol_takes_its_own_box(self):
        self.draw(decor='<g id="decorations"><use id="bush" href="#rm-bush-1" x="100" y="150" width="20" height="8" transform="translate(220 0) scale(-1 1)"/></g>')
        for mirrored in (True, False):
            g = min(S.ink(self.b, self.repo.root, mirrored=mirrored)[1], key=lambda g: g.distance(compose.shapely.Point(110, 154)))
            self.assertEqual(g.equals(compose.box(100, 150, 120, 158)), mirrored)

    def test_the_number_at_the_arrow_of_a_label_stands_beside_it(self):
        """105/0 z2xk: Spalose meant the brackets."""
        x, y = S.number_place({'kind': 'arrow', 'at': [400, 400], 'turn': -90, 'width': 15}, S.fine([compose.box(98, 80, 102, 99)]))
        self.assertGreater(abs(x - 400), 25)

    def test_what_stands_inside_a_closed_line_is_taken_too(self):
        """79/2 z27g: the ground inside a line round the bushes took them away, and a number lay on them."""
        ring, bush = compose.box(20, 20, 200, 200).exterior.buffer(.4), compose.box(100, 95, 112, 105)
        for some in ([ring, bush], [bush, ring]):
            self.assertGreater(S.under(S.fine(some), 424, 400), 40)
        both = compose.shapely.MultiPolygon([bush, ring])
        self.assertTrue(compose.poly_mask(both, 512)[100, 106])
        self.assertFalse(compose.poly_mask(both, 512)[60, 60])

    def test_a_sign_keeps_off_a_number_put_by_hand(self):
        """61/0 z1p6: the number keeps its place, and the sign does not come to lie on it."""
        free = self.step()['generated']['signs'][SIGN('a')]
        x, y = free['at']
        path = os.path.join(self.b.zone, S.FILE)
        with open(path) as fh:
            doc = json.load(fh)
        doc['by_hand'] = {'signs': {SIGN('a'): {'number_at': [x + 10, y]}}}
        with open(path, 'w') as fh:
            json.dump(doc, fh)
        got = self.step()
        self.assertEqual(got['by_hand'], doc['by_hand'])
        self.assertLess(got['generated']['signs'][SIGN('a')]['at'][0], x)

    def test_the_outline_of_a_wood_is_no_line(self):
        """124/0: its trees keep clear of the signs by themselves."""
        was = self.step()['generated']['signs'][SIGN('a')]['number_at']
        x, y = (v / 4 for v in was)
        self.draw(decor=f'<g id="decorations"><path id="wood" class="rm-m-wood" data-tree="canopy" d="M{x},{y - 9} L{x + 20},{y - 9} L{x + 20},{y + 9} L{x},{y + 9} Z"/></g>')
        self.assertEqual(self.step()['generated']['signs'][SIGN('a')]['number_at'], was)

    def test_the_number_over_a_door_moves_off_a_line(self):
        self.assertEqual(S.number_over((400, 400), 32, 0, S.fine([])), [400, 368])
        wall = S.fine([compose.box(103, 60, 104, 100)])                                          # 105/0 z2xa: beside the wall
        x, y = S.number_over((400, 400), 32, 0, wall)
        self.assertEqual(S.under(wall, x, y), 0)
        self.assertTrue(400 > x >= 372 and 356 <= y <= 368, (x, y))

    def test_the_box_is_free_of_drawing_title_and_compass(self):
        with mock.patch.object(T, 'taken', wraps=T.taken) as seen:
            T.build(self.b, self.repo.root)
            compass.build(self.b, self.repo.root)
            got = self.step()['generated']['box']
        legend = S.Legend([('Aydeewa Subterrane', '#78aae6')], S.Sign(REPO), got['size'], got['lines'])
        self.assertTrue(T.free(seen.call_args.args and T.taken(*seen.call_args.args), legend.box_at(got['at'])))
        x0, y0, x1, y1 = legend.box_at(got['at'])
        c = S.compass_box(compass, self.b, self.repo.root)
        self.assertTrue(x1 <= c[0] or c[2] <= x0 or y1 <= c[1] or c[3] <= y0)

    def test_the_box_stands_top_right_else_in_the_corner_with_the_most_room(self):
        boxes = {(s, n): S.Legend([('Aydeewa Subterrane', '#78aae6')], S.Sign(REPO), s, n) for s in S.SIZES for n in (1, 2)}
        lo, hi = T.FIELD

        def corner(*full):
            """Where the box stands on a map with something in these boxes, in px."""
            mask = np.zeros((2048 // T.CELL,) * 2, bool)
            for b in full:
                mask[T.cells(b)] = True
            got = S.place_legend(boxes, mask)
            at = boxes[got['size'], got['lines']].box_at(got['at'])
            self.assertTrue(T.free(mask, at))
            return ('top' if at[1] - lo <= S.BELOW + 4 else 'bottom' if hi - at[3] <= 4 else '') + (' left' if at[0] - lo <= 4 else ' right' if hi - at[2] <= S.ASIDE + 4 else ''), got
        title, right = (400, lo, 1950, 300), (1400, lo, hi, 900)
        self.assertEqual(corner()[0], 'top right')
        self.assertEqual(corner(title)[0], 'top right')                                           # below the title
        self.assertEqual(corner(right, (lo, 200, 700, 900), (1300, 1000, hi, 1750))[0], 'bottom left')
        self.assertEqual(corner(right, (lo, 200, 700, 1800))[0], 'bottom right')
        self.assertEqual(corner(right, (lo, 1000, hi, hi))[0], 'top left')
        self.assertEqual(corner((lo, lo, hi, 1000), (lo, 1100, hi, hi))[1]['size'], 1)             # no corner, but a free strip

    def test_the_field_can_end_sooner(self):
        legend = S.Legend([('Aydeewa Subterrane', '#78aae6')], S.Sign(REPO))
        for full, top in ((0, True), (1500, False)):                                               # rows of px with something in them
            mask = np.zeros((2048 // T.CELL,) * 2, bool)
            mask[:full // T.CELL] = True
            x0, y0, x1, y1 = legend.box_at(S.place_legend({(1, 1): legend}, mask, (1895, 1871))['at'])
            self.assertTrue(1895 - 8 <= x1 <= 1895, x1)
            self.assertTrue(y0 - T.FIELD[0] <= 4 if top else 1871 - 8 <= y1 <= 1871, (y0, y1))

    def test_a_second_run_changes_nothing(self):
        first = self.step()
        self.assertEqual(self.step(), first)


class ByHand(Case):
    def test_it_stays_and_counts_key_by_key(self):
        gen = self.step()['generated']
        hand = {'signs': {SIGN('a'): {'at': [1100, 160]}}, 'box': {'at': [1500, 1500]}}
        self.assertEqual(self.step(hand)['by_hand'], hand)
        got = S.standing(self.b, self.repo.root)
        self.assertEqual((got.signs[SIGN('a')]['at'], got.signs[SIGN('a')]['turn']), ([1100, 160], gen['signs'][SIGN('a')]['turn']))
        self.assertEqual(got.box[1], [1500, 1500])

    def test_a_box_by_hand_leaves_the_steps_own_place_as_generated(self):
        box = self.step()['generated']['box']
        got = self.step({'box': {'at': [1500, 1500]}})
        self.assertEqual((got['generated']['box'], got['by_hand']['box']), (box, {'at': [1500, 1500]}))
        self.assertIn('legend at [1500, 1500]', self.line)
        self.assertNotIn('covers', self.line)
        self.step({'box': {'at': [500, 300]}})                          # on the floor
        self.assertIn('the legend covers something there', self.line)

    def test_a_change_that_is_not_saved_can_be_drawn(self):
        saved = self.step()
        tokens = json.load(open(os.path.join(REPO, compose.TOKENS), encoding='utf-8'))
        doc = {**saved, 'by_hand': {'signs': {SIGN('a'): {'at': [1100, 160]}}, 'box': {'at': [1500, 1500], 'size': 0.7, 'lines': 2}}}
        got = S.drawn(self.b, tokens, self.repo.root, doc)
        self.assertEqual((got[SIGN('a')]['at'], got['box']['at'], got['box']['size'], got['box']['lines']), ([1100, 160], [1500, 1500], 0.7, 2))
        self.assertEqual(S.drawn(self.b, tokens, self.repo.root)['box']['at'], saved['generated']['box']['at'])
        self.assertEqual(S.read(self.b), saved)

    def test_the_number_goes_along_with_its_sign_unless_it_has_a_place_by_hand(self):
        gen = self.step()['generated']['signs'][SIGN('a')]
        off = np.subtract(gen['number_at'], gen['at'])
        place = lambda **own: S.standing(self.b, self.repo.root, {**S.read(self.b), 'by_hand': {'signs': {SIGN('a'): own}}}).signs[SIGN('a')]['number_at']
        np.testing.assert_allclose(place(at=[1100, 160]), np.add([1100, 160], off))
        np.testing.assert_allclose(place(turn=gen['turn'] + 90), np.add(gen['at'], (-off[1], off[0])), atol=1e-6)
        self.assertEqual(place(at=[1100, 160], number_at=[900, 90]), [900, 90])

    def test_a_sign_whose_exit_is_gone_stays_in_the_file_and_is_not_drawn(self):
        self.step({'signs': {SIGN('zz'): {'at': [1, 1]}}})
        root, _ = self.composed()
        self.assertIsNone(by_id(root, 'sign.' + SIGN('zz')))
        self.assertIn(SIGN('zz'), self.b.read_json('compose', 'compose.json')['sign_problems'][0])
        self.assertIn(SIGN('zz'), S.read(self.b)['by_hand']['signs'])

    def test_a_mistake_is_named_and_the_map_is_still_composed(self):
        self.step()
        for hand in ({'signs': {SIGN('a'): {'att': [1, 1]}}}, {'signs': {SIGN('a'): {'at': [1]}}}, {'box': {'lines': 3}}, {'box': {'size': 'big'}},
                     {'boxes': {}}, {'signs': [1]}, {'box': {'hidden': 'no'}}):
            self.b.write_json({**json.loads(open(os.path.join(self.b.zone, S.FILE)).read()), 'by_hand': hand}, S.FILE)
            with self.assertRaises(SystemExit, msg=hand):
                S.read(self.b)
            root, _ = self.composed()
            self.assertIsNone(by_id(root, S.GROUP))
            self.assertIn('Aydeewa Subterrane', ''.join(by_id(root, SIGN('a')).itertext()))
            self.assertTrue(self.b.read_json('compose', 'compose.json')['sign_problems'])

    def test_hidden(self):
        self.step({'signs': {SIGN('a'): {'hidden': True}}, 'box': {'hidden': True}})
        root, _ = self.composed()
        self.assertIsNone(by_id(root, 'sign.' + SIGN('a')))
        self.assertIsNone(by_id(root, SIGN('a')))
        self.assertIsNotNone(by_id(root, 'sign.' + SIGN('b')))
        self.assertIsNone(by_id(root, S.BOX))


class Compose(Case):
    def test_signs_stand_for_the_names_and_without_the_file_all_is_as_before(self):
        _, before = self.composed()
        self.step()
        with mock.patch.object(S, 'place_signs', side_effect=AssertionError), mock.patch.object(S, 'place_legend', side_effect=AssertionError):
            root, _ = self.composed()
        for i in WAYS:
            self.assertIsNone(by_id(root, SIGN(i)))
            self.assertIn(S.GROUP, [g.get('id') for g in by_id(root, 'sign.' + SIGN(i)).iterancestors()])
            self.assertIn(''.join(by_id(root, f'sign.{SIGN(i)}.number').itertext()), '12')
        self.assertEqual(''.join(by_id(root, 'legend.1').itertext()), 'Aydeewa Subterrane')
        self.assertEqual(by_id(root, 'grid.lines').get('clip-path'), f'url(#{S.CLIP})')
        self.assertEqual(S.replaced(self.b, self.repo.root), set(map(SIGN, WAYS)))
        os.remove(os.path.join(self.b.zone, S.FILE))
        self.assertEqual(self.composed()[1], before)

    def test_the_marks_that_a_decorator_drew_for_these_names_go_too(self):
        self.step()
        with open(os.path.join(self.b.zone, 'decor.svg'), 'w') as fh:
            fh.write(HEAD + '<g id="decorations"><path id="arrow.a" class="rm-s-leader" d="M100,50 L110,50"/><circle id="leader.a.dot" class="rm-f-label" cx="90" cy="50" r="1"/><path id="arrow.x" class="rm-s-leader" d="M100,60 L110,60"/></g></svg>')
        root, _ = self.composed()
        self.assertIsNone(by_id(root, 'arrow.a'))
        self.assertIsNone(by_id(root, 'leader.a.dot'))
        self.assertIsNotNone(by_id(root, 'arrow.x'))

    def test_a_way_ends_at_its_sign(self):
        way = compose.shapely.box(220, 55, 300, 65)
        floor = compose.shapely.box(20, 20, 220, 120)
        win = compose.geom_window(way, compose.WAY_GRID, int(compose.WAY_RIM * compose.WAY_GRID / 512) + 1)
        k = compose.WAY_GRID / 512
        was = np.full(tuple(w.stop - w.start for w in win), 100, np.uint8)
        (_, grey), = S.end_ways([{'at': [1120, 240]}], [(way, [])], [(win, was)], floor, 1)
        at = lambda x: grey[int(60 * k) - win[0].start, int(x * k) - win[1].start]
        self.assertEqual((at(250), at(275), at(290)), (255, 255, 0))
        # a wall that runs on across the end stays (61/0), the way's own side does not
        walls = [compose.LineString([(285, 20), (285, 100)]), compose.LineString([(220, 55), (300, 55)])]
        (_, grey), = S.end_ways([{'at': [1120, 240]}], [(way, [])], [(win, was)], floor, 1, walls)
        self.assertEqual((at(285), at(290), grey[int(55 * k) - win[0].start, int(292 * k) - win[1].start]), (255, 0, 0))
        (_, same), = S.end_ways([{'at': [1120, 700]}], [(way, [])], [(win, was)], floor, 1)
        self.assertIs(same, was)

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    def test_the_addon_gets_signs_as_shapes_and_words_as_data(self):
        self.step()
        path = compose.build(self.b, self.repo.root)
        self.assertIsNone(compose.addon_problem(path))
        text = json.dumps(addon.build(path), default=str, ensure_ascii=False)
        self.assertIn('Aydeewa Subterrane', text)
        self.assertNotIn('legend.1"', text.split('labels')[0] if 'labels' in text else '')

    def test_the_box_can_be_left_out_of_a_target(self):
        self.assertIn('legend', targets.PARTS)
        self.step()
        root, _ = self.composed()
        addon.leave_out(root, ['legend'])
        self.assertIsNone(by_id(root, S.BOX))
        self.assertIsNone(by_id(root, 'grid.lines').get('clip-path'))
        self.assertIsNone(S.move_box(root, self.b, (1895, 1871), repo=self.repo.root))                     # none there: nothing to move

    def test_the_box_can_stand_elsewhere_in_a_target(self):
        T.build(self.b, self.repo.root)
        compass.build(self.b, self.repo.root)
        self.step()
        legend, at = S.standing(self.b, self.repo.root).box
        self.assertGreater(legend.box_at(at)[2], 1895)
        files = {p: p.read_bytes() for p in pathlib.Path(self.b.zone).iterdir() if p.is_file()}

        def moved(end, also=()):
            """(the px of the box in a map.svg after it, what the step says)"""
            root, _ = self.composed()
            told = S.move_box(root, self.b, end, also, self.repo.root)
            shift = re.fullmatch(r'translate\((\S+) (\S+)\)', by_id(root, S.BOX)[0].get('transform') or '')
            b = legend.box_at([v + 4 * float(d) for v, d in zip(at, shift.groups())] if shift else at)
            self.assertEqual(by_id(root, S.CLIP)[0].get('d'), S.hole(b))                           # the grid ends at it where it is now
            self.assertEqual(''.join(by_id(root, 'legend.1').itertext()), 'Aydeewa Subterrane')
            return b, told
        self.assertEqual(moved((2000, 2000)), (legend.box_at(at), None))                                   # it is left of that already
        ground = T.taken(S.shapely.union_all([T.obstacles(self.b, self.repo.root), *S.ornaments_of(self.b, self.repo.root)]))
        b, told = moved((1895, 1871))
        self.assertIsNone(told)
        self.assertTrue(b[2] <= 1895 and b[3] <= 1871)
        self.assertTrue(T.free(ground, b))
        sign = [v / 4 for v in b]                                                                  # a marker of the target stands there
        c, told = moved((1895, 1871), [sign])
        self.assertIsNone(told)
        self.assertTrue(T.free(ground, c) and (c[2] <= b[0] or b[2] <= c[0] or c[3] <= b[1] or b[3] <= c[1]), (b, c))
        same, told = moved((1895, 1871), [(0, 0, 512, 512)])
        self.assertEqual(same, legend.box_at(at))
        self.assertIn('stays at', told)
        self.assertEqual({p: p.read_bytes() for p in files}, files)
        root, _ = self.composed()
        self.step({'box': {'at': [1700, 1500]}})
        self.assertIn('older than signs.json', S.move_box(root, self.b, (1600, 1871), repo=self.repo.root))


class Doors(Case):
    """A map whose doors are the signs, as Batallia Downs."""
    def setUp(self):
        super().setUp()
        self.enterContext(mock.patch.dict(S.DOORS, {900: ('burrow-door-', 27)}))

    def decor(self, *doors):
        with open(os.path.join(self.b.zone, 'decor.svg'), 'w') as fh:
            fh.write(HEAD + '<g id="landmarks">' + ''.join(f'<use id="door.{n}" href="#rm-{name}" x="{x}" y="{y}" width="6" height="5"/>' for n, (name, x, y) in enumerate(doors)) + '</g></svg>')

    def test_nothing_before_the_doors_are_drawn(self):
        self.assertIsNone(self.step())
        self.assertIn('are not in the drawing yet', self.line)

    def test_names_keep_off_the_exit_labels_that_stay_until_then(self):
        self.exits(marks=[('swirling_vortex', 102, 280, 45)])
        with mock.patch.object(S, 'ink', wraps=S.ink) as seen:
            self.step()
        self.assertFalse(set(map(SIGN, WAYS)) & set(seen.call_args.kwargs['without']))

    def test_only_a_number_over_the_door_and_an_exit_without_one_keeps_its_arrow(self):
        self.decor(*(('burrow-door-north-east', x - 3, y - 4.7) for x, y in (WAYS[i] for i in 'abc')))
        got = self.step()['generated']['signs']
        self.assertEqual([got[SIGN(i)]['kind'] for i in WAYS], ['door', 'door', 'door', 'arrow'])
        for i in 'abc':
            (x, y), (u, v) = got[SIGN(i)]['at'], got[SIGN(i)]['number_at']
            self.assertTrue(abs(u - x) < 5 and 20 < y - v < 35)
        root, _ = self.composed()
        self.assertEqual(len(by_id(root, S.GROUP)), 0)
        self.assertIsNone(by_id(root, SIGN('a')))
        self.assertIsNone(by_id(root, SIGN('a') + '.arrow'))
        self.assertIsNone(by_id(root, SIGN('d')))
        self.assertIsNotNone(by_id(root, SIGN('d') + '.arrow'))
        self.assertIsNotNone(by_id(root, f'sign.{SIGN("a")}.number'))
        self.assertIn('#rm-burrow-door-north-east', compose.etree.tostring(by_id(root, S.BOX)).decode())


class Names(Case):
    MARK = 'swirling_vortex', 102, 120, 60

    def test_a_vortex_gets_the_name_of_its_zone_beside_it_small(self):
        self.exits('', marks=[self.MARK, ('swirling_vortex', 102, 60, 90), ('maw_past_left', 900, 90, 90)])
        got = self.step()['generated']['names']
        self.assertEqual(set(got), {'teleport.swirling_vortex:102', 'teleport.swirling_vortex:102-2'})
        lab = got['teleport.swirling_vortex:102']
        self.assertEqual((lab['type'], lab['label']['text']), ('door', 'La Theine Plateau'))
        np.testing.assert_allclose(lab['anchor']['map'], (480, 240), atol=0.1)
        root, _ = self.composed()
        self.assertIn('rm-mt-door', by_id(root, lab['id']).get('class'))

    def test_a_name_goes_past_lines_and_other_names_and_stays_near(self):
        at, mark = (1000, 1000), (970, 960, 1030, 1020)
        place = lambda *solid: S.name_place(at, mark, 'La Theine Plateau', S.raster_of([compose.shapely.box(*(v / 4 for v in b)) for b in solid]), S.raster_of([]))
        lines, align, dx, dy, gap, b = place()
        self.assertEqual((lines, align), (['La Theine Plateau'], 'left'))
        self.assertLess(gap, 16)
        words, align, _, _, _, b = place((1030, 0, 2048, 2048))
        self.assertEqual(align, 'right')
        self.assertLessEqual(b[2], 1030)

    def test_a_name_keeps_off_the_title(self):
        self.exits('', marks=[('swirling_vortex', 102, 256, 48)])
        T.build(self.b, self.repo.root)
        lab, = self.step()['generated']['names'].values()
        title = T.standing(self.b, self.repo.root)
        x0, y0, x1, y1 = title[0].box_at(*title[1:])
        x, y = np.add(lab['anchor']['map'], lab['label']['offset'])
        self.assertFalse(x0 < x < x1 and y0 < y < y1)

    def test_labels_json_counts_once_it_has_the_name_and_a_removed_one_stays_away(self):
        self.exits('', marks=[self.MARK])
        lab = self.step()['generated']['names']['teleport.swirling_vortex:102']
        path = os.path.join(self.b.zone, 'labels.json')
        for doc, there in (({'units': 'px', 'labels': [{**lab, 'label': {**lab['label'], 'text': 'Moved'}}]}, 'Moved'), ({'units': 'px', 'labels': [], 'removed': [lab]}, None)):
            with open(path, 'w') as fh:
                json.dump(doc, fh)
            self.step()
            got = by_id(self.composed()[0], lab['id'])
            self.assertEqual(got is not None and ''.join(got.itertext()), there or False)

    def test_a_name_that_is_there_under_another_id_is_not_written_twice(self):
        self.exits('', marks=[self.MARK])
        with open(os.path.join(self.b.zone, 'labels.json'), 'w') as fh:
            json.dump({'labels': [{'id': 'door.x', 'type': 'door', 'anchor': {'map': [125, 65]}, 'label': {'text': 'La Theine Plateau'}}]}, fh)
        self.assertIsNone(self.step())

    def test_every_marker_has_a_mark_in_the_zones_files(self):
        known = set()
        for z in S.zonedata.zones(REPO):
            known |= {e['marker'] for e in S.zonedata.placed(z, REPO)}
        self.assertLessEqual({m for m in S.MARKS if not m.startswith('maw_abyssea')}, known)


class Run(Case):
    def test_a_run_takes_the_step_and_no_mistake_in_it_stops_the_run(self):
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(self.repo.root)
        with mock.patch.object(T.zonefile, 'resolve', return_value=(900, 0)):
            ok, line = cli.final_compose(self.b)
            self.assertTrue(ok)
            self.assertIn('4 at the ways into Aydeewa Subterrane', line)
            self.b.write_json({'by_hand': {'x': {}}}, S.FILE)
            ok, line = cli.final_compose(self.b)
        self.assertTrue(ok)
        self.assertIn('signs.json stays as it was', line)


if __name__ == '__main__':
    unittest.main()
