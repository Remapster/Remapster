"""The jumps of a zone (SPEC 58, style guide E-13 and E-14): the data, the red lines, keys and sacks compose draws, and the addon's version."""
import json
import math
import os
import re
import tempfile
import unittest

from lxml import etree
from shapely import affinity

from tools.mapgen import addon, compose, jumps, rendered as RD
from tools.mapgen.bundle import zone_dir
from tools.mapgen.tests.test_compose import HAVE_RSVG, KEY, REPO, TERRACES, TempRepo, by_id, street, walkway
from tools.mapgen.tests.test_rendered import Repository

TOKENS = json.load(open(os.path.join(REPO, 'assets', 'style', 'tokens.json'), encoding='utf-8'))
SVG = '{http://www.w3.org/2000/svg}'
MAP_ID = int(os.path.basename(zone_dir(KEY, REPO)))
OWN = {'id': 'own', 'ends': [{'map': MAP_ID, 'at': [400, 600]}, {'map': MAP_ID, 'at': [700, 640], 'needs': 'key item'}]}
AWAY = {'id': 'away', 'ends': [{'map': MAP_ID, 'at': [900, 600]}, {'map': MAP_ID + 1, 'at': [900, 760], 'needs': 'item'}]}
OTHER = {'id': 'other', 'ends': [{'map': MAP_ID + 1, 'at': [1, 2]}, {'map': MAP_ID + 1, 'at': [30, 40]}]}
ARENAS = (261, 262, 263, 265, 266, 267)          # the Wildskeeper Reives: players are carried in with a key item


def doc(*js):
    return json.dumps({'format': 'remapster-jumps/1', 'zone': 1, 'units': 'px', 'jumps': js})


class ReadTests(unittest.TestCase):
    def read(self, text):
        with tempfile.TemporaryDirectory() as tmp:
            if text is not None:
                with open(os.path.join(tmp, RD.JUMPS), 'w', encoding='utf-8') as fh:
                    fh.write(text)
            return jumps.read(tmp)

    def test_no_file_and_a_broken_one(self):
        self.assertEqual(self.read(None), ([], []))
        for text in ('{', '[]', '{"jumps": 3}'):
            good, bad = self.read(text)
            self.assertEqual((good, len(bad)), ([], 1), text)

    def test_what_cannot_be_drawn_is_named_and_the_rest_is_drawn(self):
        end = {'map': 1, 'at': [10, 20]}
        good, bad = self.read(doc(OWN, 'x', {'id': 'one', 'ends': [end]}, {'id': 'same', 'ends': [end, end]}, {'ends': [end, {'map': 1, 'at': [10, 4000]}]},
                                  {'ends': [end, {'map': '2', 'at': [1, 2]}]}, {'id': 'b', 'ends': [end, {'map': 1, 'at': [1, 2]}], 'bend': 'no'},
                                  {'id': 'n', 'ends': [end, {'map': 1, 'at': [1, 2], 'needs': 'a scale'}]}, OWN))
        self.assertEqual([j['id'] for j in good], ['jump.own', 'jump.own-9'])          # no id twice in map.svg
        self.assertEqual([b.split(':')[0] for b in bad], ['jump 2', 'jump one', 'jump same', 'jump 5', 'jump 6', 'jump b', 'jump n'])

    def test_the_zones_that_have_jumps(self):
        """Riverne: 37 jumps, 14 of them from map to map, and 9 that need an item, each at one end only. Mount Zhayolm and the six
        Wildskeeper Reive arenas of Adoulin: one each, with a key item."""
        zones = {}
        for zone in (29, 30, 61, *ARENAS):
            zones[zone], bad = jumps.read(os.path.join(REPO, 'zones', str(zone)))
            self.assertEqual(bad, [])
        ends = [j['ends'] for j in zones[29] + zones[30]]
        self.assertEqual((len(ends), sum(a['map'] != b['map'] for a, b in ends)), (37, 14))
        needs = [[e['needs'] for e in two if 'needs' in e] for two in ends]
        self.assertEqual(sorted(needs), [[]] * 28 + [['item']] * 9)
        for zone in (61, *ARENAS):
            self.assertEqual([e.get('needs') for j in zones[zone] for e in j['ends']], ['key item', None])


class LineTests(unittest.TestCase):
    def test_it_bends_up_and_is_the_same_from_both_ends(self):
        a, b = (100, 100), (200, 120)
        _, m, _ = jumps.curve(a, b, 0.1)
        self.assertEqual(m, jumps.curve(b, a, 0.1)[1])
        self.assertLess(m[1], 110)
        self.assertAlmostEqual(math.dist(m, (150, 110)) / 2, 0.1 * math.dist(a, b))      # the curve goes half as far as its handle
        self.assertGreater(jumps.curve(a, b, -0.1)[1][1], 110)

    def test_it_begins_and_ends_on_a_dash(self):
        for length in (5, 60, 63.3, 150):
            dash, gap = jumps.dashes(length, 12.6, 6.9)
            n = (length + gap) / (dash + gap)
            self.assertAlmostEqual(n, round(n))
            self.assertGreaterEqual(round(n), 2)


@unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
class ComposeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repo = cls.enterClassContext(TempRepo())
        cls.b = cls.repo.bundle(TERRACES, {0: street(lambda x, y: x * 0.0), 1: walkway()}, labels=[])
        cls.file = os.path.join(os.path.dirname(cls.b.zone), RD.JUMPS)
        cls.without, cls.none = cls.made()
        with open(cls.file, 'w', encoding='utf-8') as fh:
            fh.write(doc(OWN, AWAY, OTHER, {'id': 'bad'}))
        cls.with_jumps, cls.report = cls.made()

    @classmethod
    def made(cls):
        path = compose.build(cls.b, cls.repo.root)
        with open(path, encoding='utf-8') as fh:
            return fh.read(), cls.b.read_json('compose', 'compose.json')

    def root(self):
        return etree.fromstring(self.with_jumps.encode())

    def test_the_lines_of_this_map_and_their_marks(self):
        root = self.root()
        group = by_id(root, jumps.GROUP)
        self.assertEqual(group.getparent().get('id'), 'decorations.gen')
        lines = by_id(root, 'jumps.red')
        self.assertEqual([e.get('id') for e in lines], ['jump.own', 'jump.away'])
        self.assertIn('mix-blend-mode:multiply', lines.get('style'))
        self.assertTrue(all(e.get('class') == 'rm-m-jump' for e in lines))
        marks = []                                          # also at the end that lies on the other map
        for use in group.iter(f'{SVG}use'):
            name = use.get('href')[len('#rm-'):]
            size, middle = (TOKENS['stencils'][name][k] for k in ('size_px', 'anchor_px'))
            self.assertEqual([float(use.get(s)) * 4 for s in ('width', 'height')], size)
            marks.append((use.get('id'), *(float(use.get(a)) * 4 + m for a, m in zip('xy', middle))))
            self.assertIsNotNone(by_id(root, f'rm-{name}'))
        self.assertEqual(marks, [('jump.own.key1', 700, 640), ('jump.away.sack1', 900, 760)])
        self.assertEqual((self.report['jumps'], self.report['jump_problems']), (2, ['jump bad: `ends` are not two places']))

    def test_a_map_without_jumps_stays_as_it_was(self):
        self.assertEqual((self.none['jumps'], self.none['jump_problems']), (0, []))
        root = self.root()
        group = by_id(root, jumps.GROUP)
        group.getparent().remove(group)
        for i in ('steps.gen.light', *(f'rm-{n}{part}' for n in jumps.NEEDS.values() for part in ('', '.light', '.fade'))):
            for e in [e for e in [by_id(root, i)] if e is not None]:
                e.getparent().remove(e)
        # the torn edge clips a group with something multiplied in it piece by piece (edge.py)
        bare = lambda r: re.sub(r'<rm:mapgen [^>]*>| clip-path="url\(#rm-clip-torn\)"|\s+', '', etree.tostring(r, encoding='unicode'))              # noqa: E731
        self.assertEqual(bare(root), bare(etree.fromstring(self.without.encode())))

    def test_the_glow_of_a_mark_is_that_of_the_arrows_and_under_every_line(self):
        root = self.root()
        light = [(e.get('href'), e.get('x'), e.get('y')) for e in by_id(root, 'steps.gen.light').iter(f'{SVG}use')]
        marks = list(by_id(root, jumps.GROUP).iter(f'{SVG}use'))
        self.assertEqual(sorted(light), sorted((m.get('href') + '.light', m.get('x'), m.get('y')) for m in marks))
        for name in jumps.NEEDS.values():
            self.assertFalse(any('rm-glow' in (e.get('class') or '') for e in by_id(root, f'rm-{name}').iter()))
            self.assertTrue(any('rm-glow' in (e.get('class') or '') for e in by_id(root, f'rm-{name}.light').iter()))

    def test_no_light_lies_on_a_dash(self):
        """The red is multiplied, so it would sink into the light."""
        from tools.mapgen import svgread as SR
        from tools.mapgen.vectors import Map
        root = self.root()
        red = Map(root).shape(by_id(root, 'jump.own'))[0]
        glows = [affinity.scale(SR.area_of(SR.element_rings(e)), 0.01, 0.01, origin=(0, 0)) for e in by_id(root, 'jump.own.light')]
        self.assertGreaterEqual(len(glows), 4)
        for g in glows:
            self.assertLess(g.buffer(-0.05).intersection(red).area, 0.02 * red.area)
            self.assertGreater(g.area, 0)

    def test_the_addon_gets_lines_and_marks_as_shapes(self):
        self.assertIsNone(self.report['addon_problem'])
        path = os.path.join(self.b.zone, 'map.svg')
        root = etree.fromstring(addon.build(path)[0].encode())
        lines = [e for e in root.iter(f'{SVG}path') if 'rm-m-jump' in (e.get('class') or '')]
        self.assertEqual(['stroke-one_way' in e.get('class') for e in lines], [True, True])
        self.assertLessEqual({'#rm-key', '#rm-sack'}, {e.get('href') for e in root.iter(f'{SVG}use')})


class TicketTests(Repository):
    def test_a_jump_counts_for_the_maps_that_show_it(self):
        def end(m, x, **more):
            return {'map': m, 'at': [x, 5], **more}
        name = f'zones/900/{RD.JUMPS}'

        def maps(*js):
            a = self.git('rev-parse', 'HEAD')
            return sorted(RD.touched(RD.Repo(self.root), a, self.commit('jumps', {name: doc(*js)})))
        self.assertTrue(RD.is_input(name))
        self.assertEqual(maps({'ends': [end(0, 1), end(0, 9)]}), ['900/0'])
        self.assertEqual(maps({'ends': [end(0, 1), end(0, 9)], 'note': 'x'}), [])
        self.assertEqual(maps({'ends': [end(0, 1), end(0, 9)]}, {'ends': [end(0, 1), end(1, 9)]}), ['900/0', '900/1'])
        self.assertEqual(maps({'ends': [end(0, 1), end(0, 9)]}, {'ends': [end(0, 1), end(1, 9, needs='item')]}), ['900/0', '900/1'])
        self.assertEqual(maps(), ['900/0', '900/1'])


if __name__ == '__main__':
    unittest.main()
