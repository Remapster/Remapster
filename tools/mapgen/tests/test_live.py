"""What the addon shows live, such as a ship at its dock (`data-live`, style guide L-10): in the finished map, not in the addon's."""
import json
import os
import re
import unittest
from unittest import mock

from lxml import etree

from tools.mapgen import addon, compose, editpic, ximap_repo
from tools.mapgen.bundle import Bundle
from tools.mapgen.tests.test_addon import DRAWING, LABELS, Q, SEA, SVG, THINGS
from tools.mapgen.tests.test_compose import HAVE_RSVG, KEY, REPO, TempRepo, by_id, decor, parse, street

SHIP = ('<use {id}data-live="ship" href="#rm-ship-ferry" x="100" y="280" width="49.6" height="49.6" transform="rotate(30 124.8 304.8)"/>')
TOKENS = json.load(open(os.path.join(REPO, 'assets', 'style', 'tokens.json'), encoding='utf-8'))['stencils']
TOKENS = {n: s for n, s in TOKENS.items() if isinstance(s, dict)}       # not its note


class StencilTests(unittest.TestCase):
    def test_the_mark_is_on_the_ships_and_nothing_else(self):
        """svgq's decor-check knows them by their name, since a sandbox has no tokens.json."""
        self.assertEqual({n for n, s in TOKENS.items() if s.get('live')}, {n for n in TOKENS if n.startswith('ship-')})
        self.assertEqual({s['live'] for s in TOKENS.values() if s.get('live')}, {'ship'})

    def test_a_ship_is_as_large_as_in_the_game(self):
        """At the scale of the maps it is on: 3.2 px a yalm in the cities, 0.8 in Bibiki Bay. Its middle is the point the game gives."""
        for name, per_yalm in (('ship-airship', 3.2), ('ship-ferry', 3.2), ('ship-manaclipper', 0.8)):
            s = TOKENS[name]
            side = round(s['yalms'] * per_yalm, 3)
            self.assertEqual((s['size_px'], s['anchor_px']), ([side] * 2, [side / 2] * 2), name)


@unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
class LiveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repo = cls.enterClassContext(TempRepo())
        cls.without, cls.report = cls.made('')
        cls.with_ship, cls.ship_report = cls.made(SHIP.format(id='id="ship.1" '))

    @classmethod
    def made(cls, ship):
        """(map.svg's text, compose.json) of a map by the sea, with `ship` among the decorations."""
        things = decor('', SEA).replace('<g id="decorations"/>', f'<g id="decorations">{THINGS}{ship}</g>')
        b = cls.repo.bundle(DRAWING, {0: street(lambda x, y: (x - 20) / 20 + 8 * (x > 150))}, things, theme='field', labels=LABELS)
        with open(compose.build(b, cls.repo.root), encoding='utf-8') as fh:
            return fh.read(), b.read_json('compose', 'compose.json')

    def root(self, text=None):
        return etree.fromstring((text or self.with_ship).encode())

    def test_the_map_shows_the_ship_and_keeps_its_mark(self):
        group = by_id(self.root(), compose.LIVE_GROUP)
        ship, = group
        self.assertEqual((ship.get('id'), ship.get('data-live'), ship.get('transform')), ('ship.1', 'ship', 'rotate(30 124.8 304.8)'))
        self.assertIs(group.getparent()[-1], group)   # over the trees and all else that is drawn
        self.assertEqual(group.getparent().get('id'), 'decorations.gen')
        self.assertIsNotNone(by_id(self.root(), 'rm-ship-ferry'))
        self.assertEqual((self.report['live'], self.ship_report['live']), (0, 1))

    def test_nothing_else_on_the_map_knows_of_it(self):
        """Not the fade of the sea, nor the paper round what stands in it: the addon's map has no ship there."""
        root = self.root()
        for i in (compose.LIVE_GROUP, 'rm-ship-ferry'):
            by_id(root, i).getparent().remove(by_id(root, i))
        plain = lambda r: re.sub(r'\s+', ' ', re.sub(r'<rm:mapgen [^>]*>', '', etree.tostring(r, encoding='unicode')))
        self.assertEqual(plain(root), plain(self.root(self.without)))

    def test_a_map_without_ships_has_no_trace_of_them(self):
        self.assertNotIn('data-live', self.without)
        self.assertNotIn(compose.LIVE_GROUP, self.without)
        self.assertNotIn('ship', self.without)

    def test_a_ship_in_a_group_or_without_an_id_is_taken_too(self):
        text, _ = self.made(f'<g id="quay">{SHIP.format(id="")}<path class="rm-s-decoration" d="M100,300 L110,300"/></g>')
        root = self.root(text)
        self.assertEqual([e.get('id') for e in by_id(root, compose.LIVE_GROUP)], ['live.0'])
        self.assertEqual([len(by_id(root, 'quay')), len(root.findall(f'.//{SVG}use[@data-live]'))], [1, 1])

    def test_a_ship_in_a_group_that_was_moved_stays_where_it_shows(self):
        text, _ = self.made(f'<g transform="translate(40 5)"><g transform="translate(10 0)">{SHIP.format(id="")}</g></g>')
        ship, = by_id(self.root(text), compose.LIVE_GROUP)
        self.assertEqual(ship.get('transform'), 'translate(40 5) translate(10 0) rotate(30 124.8 304.8)')

    def test_the_land_under_the_shapes_of_the_editor_has_none(self):
        """The page draws the ships itself, so they would show twice."""
        self.made(SHIP.format(id=''))
        b = Bundle(KEY, repo=self.repo.root)
        self.assertIn(b'data-live', etree.tostring(editpic._read(b)))
        self.assertNotIn(b'data-live', etree.tostring(editpic._land(b, False)) + etree.tostring(editpic._land(b, True)))

    def test_a_ship_closes_no_way(self):
        path = os.path.join(self.repo.root, 'inked.svg')
        def ink(text):
            with open(path, 'w', encoding='utf-8') as fh:
                fh.write(text)
            return b'href="#rm-ship-ferry"' in Q.helper('svgreach').ink_only(path)
        self.assertTrue(ink(self.with_ship.replace(compose.LIVE_GROUP, 'decorations.gen.decor')))     # any other stencil can
        self.assertFalse(ink(self.with_ship))

    def test_the_addon_gets_the_same_files_as_without_it(self):
        def files(text):
            path = os.path.join(self.repo.root, 'map.svg')
            with open(path, 'w', encoding='utf-8') as fh:
                fh.write(text)
            return addon.build(path)
        self.assertEqual(files(self.with_ship), files(self.without))
        with mock.patch.object(addon, 'without_live'):                     # and it would be there but for this
            self.assertNotEqual(files(self.with_ship), files(self.without))

    def test_it_is_the_decorators(self):
        self.assertEqual(ximap_repo.maker_of(compose.LIVE_GROUP), 'decorator')


if __name__ == '__main__':
    unittest.main()
