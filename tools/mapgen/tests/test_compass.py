"""The compass of a map: its file, where it stands, and what compose draws of it (compass.py, SPEC 45)."""
import json
import os
import tempfile
import unittest
from unittest import mock

import numpy as np
from lxml import etree

from tools.mapgen import addon, cli, compass as C, compose, frame, title as T
from tools.mapgen.tests.test_compose import FLOOR, HAVE_RSVG, HEAD, REPO, RING, TempRepo, by_id, parse, street
from tools.mapgen.tests.test_title import FREE, mask

COMPASS = C.Compass(REPO)
DRAWING = HEAD + f'<g id="floor-L0">{FLOOR}</g><g id="walls">{RING}</g></svg>'       # its floor lies under the top left and middle
FLAT = {0: street(lambda x, y: 0 * x)}
WHOLE = (0, 0, 2048, 2048)


class File(unittest.TestCase):
    def test_north_is_the_long_point_and_up_as_on_the_frame(self):
        points = {i: T.bounds(e, C.SHAPE) for i, e in T.parts(REPO, C.SHAPE, ('north', 'east', 'south', 'west'))[1].items()
                  if i in ('north', 'east', 'south', 'west')}
        up, down = COMPASS.y - points['north'][1], points['south'][3] - COMPASS.y
        self.assertGreater(up, down)
        self.assertAlmostEqual(points['east'][2] - COMPASS.x, COMPASS.x - points['west'][0])
        fr = {'record': {'off_x': 3, 'off_y': 5}, 's': 0.8}
        (u, v), (n_u, n_v) = frame.project(fr, 10, 10), frame.project(fr, 10, 11)
        self.assertEqual((n_u == u, n_v < v), (True, True))                   # a step north goes straight up

    def test_a_drawing_that_does_not_fit_its_page_or_was_moved_with_its_layer_is_refused(self):
        with open(os.path.join(REPO, C.SHAPE), encoding='utf-8') as fh:
            text = fh.read()
        for was, now, says in (('viewBox="0 0 384 436"', 'viewBox="0 0 384 400"', 'goes past its page'), ('id="ring"', 'id="circle"', 'it has no ring'),
                               ('<g id="compass">', '<g transform="translate(5)"><g id="compass">', 'the layer round the compass')):
            changed = text.replace(was, now).replace('</svg>', '</g></svg>' if 'transform' in now else '</svg>')
            self.assertNotEqual(changed, text)
            with tempfile.TemporaryDirectory() as repo:
                os.makedirs(os.path.dirname(os.path.join(repo, C.SHAPE)))
                with open(os.path.join(repo, C.SHAPE), 'w', encoding='utf-8') as fh:
                    fh.write(changed)
                with self.assertRaisesRegex(SystemExit, says):
                    C.Compass(repo)

    def test_the_middle_stands_at_the_place_at_every_size(self):
        for size in C.SIZES:
            k, _, _, _, x, y = map(float, T.re.findall(T.SR._NUM, COMPASS.drawn((1728, 320), size).get('transform')))
            np.testing.assert_allclose((x + k * COMPASS.x, y + k * COMPASS.y), (432, 80), atol=1e-4)


class Place(unittest.TestCase):
    def spot(self, m, hand=None):
        got = C.place(COMPASS, m, hand)
        return got.get('place'), got.get('size')

    def test_the_corners_in_order_then_nearer_to_them_then_smaller(self):
        taken, want = [], ['bottom right', 'bottom left', 'top left', 'top right']
        for name in want:
            self.assertEqual(self.spot(mask(*taken)), (name, 1))
            x, y = C.PLACES[name]
            taken.append((x - 20, y - 230, x + 20, y - 200))                  # in the way of its north point
        self.assertEqual(self.spot(mask(*taken)), ('far bottom right', 1))
        side = round(COMPASS.room[3] - COMPASS.room[1])
        low = mask((0, 0, 2048, 1968 - round(side * 0.75)))
        self.assertEqual(self.spot(low), ('far bottom right', 0.7))

    def test_every_place_is_inside_the_grid_at_every_size(self):
        for size in C.SIZES:
            for name, at in COMPASS.spots(size).items():
                self.assertTrue(T.free(FREE, COMPASS.box_at(at, size)), (name, size))

    def test_none_is_said_and_a_place_by_hand_is_taken_over_anything(self):
        self.assertIn('at 60% neither', C.place(COMPASS, mask(WHOLE))['why'])
        self.assertEqual(self.spot(mask(WHOLE), {'place': 'top left'}), ('top left', 1))
        self.assertEqual(C.place(COMPASS, mask(WHOLE), {'at': [900, 900], 'size': 0.5}), {'place': 'by hand', 'at': [900, 900], 'size': 0.5})


class Map(unittest.TestCase):
    def setUp(self):
        self.repo = self.enterContext(TempRepo())
        self.b = self.repo.bundle(DRAWING, FLAT)
        with open(os.path.join(self.repo.root, 'zones', '900', 'zone.json'), 'w') as fh:
            json.dump({'format': 'remapster-zone/1', 'zone': 900, 'name': "Way's End", 'maps': [{'id': 0, 'remapster': 1}]}, fh)

    def build(self, **hand):
        if hand:
            self.b.write_json({'by_hand': hand}, C.FILE)
        return C.build(self.b, self.repo.root)

    def said(self):
        with open(os.path.join(self.b.zone, C.FILE)) as fh:
            return json.load(fh)

    def composed(self):
        path = compose.build(self.b, self.repo.root)
        with open(path, 'rb') as fh:
            return parse(path), fh.read()

    def test_it_keeps_off_the_title_which_stays(self):
        self.assertEqual(self.build(), 'compass: bottom right')
        self.b.write_json({'by_hand': {'place': 'bottom right'}}, T.FILE)
        T.build(self.b, self.repo.root)
        before = T.read(self.b)
        self.assertEqual(self.build(), 'compass: bottom left')
        self.assertEqual(T.read(self.b), before)

    def test_what_an_editor_wrote_wins_and_stays(self):
        self.assertEqual(self.build(at=[256, 256], size=0.5), 'compass: by hand, at 50% of its size; it covers something there')
        self.assertEqual(self.said()['by_hand'], {'at': [256, 256], 'size': 0.5})
        self.build()
        self.assertEqual(self.said()['by_hand'], {'at': [256, 256], 'size': 0.5})
        for hand in ({'place': 'middle'}, {'align': 'left'}, {'at': [1]}, {'size': 'big'}):
            with self.assertRaises(SystemExit, msg=hand):
                self.build(**hand)

    def test_a_place_by_hand_counts_in_compose_without_the_step(self):
        self.build()
        self.b.write_json({**self.said(), 'by_hand': {'place': 'far top right'}}, C.FILE)
        want = COMPASS.drawn(COMPASS.spots(1)['far top right'], 1).get('transform')
        self.assertEqual(by_id(self.composed()[0], 'compass').get('transform'), want)

    def test_compose_draws_by_the_file_alone_and_without_it_as_before(self):
        _, before = self.composed()
        self.assertNotIn(b'id="compass"', before)
        self.build()
        with mock.patch.object(C, 'place', side_effect=AssertionError):
            root, text = self.composed()
        g = by_id(root, 'compass')
        self.assertEqual(g.getparent().get('id'), 'ornaments.gen')
        self.assertEqual({etree.QName(e).localname for e in g.iter()}, {'g', 'path', 'circle'})         # plain shapes
        self.assertEqual([e.get('id') for e in g.iter() if e.get('id')], ['compass'])
        self.assertEqual(self.build(hidden=True), 'no compass: hidden by hand')
        self.assertEqual(self.composed()[1], before)

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    def test_the_addon_has_none(self):
        plain = addon.build(compose.build(self.b, self.repo.root))
        self.build()
        self.assertEqual(addon.build(compose.build(self.b, self.repo.root)), plain)

    def final(self):
        with mock.patch.object(T.zonefile, 'resolve', return_value=(900, 0)):
            self.addCleanup(os.chdir, os.getcwd())
            os.chdir(self.repo.root)
            return cli.final_compose(self.b)

    def test_a_run_places_it_after_the_title_and_no_mistake_in_it_stops_the_run(self):
        ok, line = self.final()
        self.assertTrue(ok)
        self.assertLess(line.index('title: WAY'), line.index('compass: bottom right'))
        self.b.write_json({'by_hand': {'palce': 'x'}}, C.FILE)
        ok, line = self.final()
        self.assertTrue(ok)
        self.assertIn('compass.json stays as it was', line)
        self.assertIn('warning: the map has no compass', line)
        self.assertIsNotNone(by_id(parse(os.path.join(self.b.zone, 'map.svg')), 'title'))

    def test_a_title_placed_again_takes_the_compass_with_it_where_there_is_one(self):
        def again():
            with mock.patch.object(T, 'asked', return_value=(['900/0'], False)), mock.patch.object(T, 'Bundle', return_value=self.b), \
                    mock.patch.object(T.zonefile, 'resolve', return_value=(900, 0)), mock.patch('builtins.print') as said:
                T.main([])
            return said.call_args_list[0].args[0]
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(self.repo.root)
        self.assertNotIn('compass', again())
        self.assertFalse(os.path.exists(os.path.join(self.b.zone, C.FILE)))
        self.build()
        self.b.write_json({'by_hand': {'place': 'bottom right'}}, T.FILE)
        self.assertIn('; compass: bottom left', again())


if __name__ == '__main__':
    unittest.main()
