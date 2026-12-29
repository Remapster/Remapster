"""The red arrows (tools/style/arrows.py, fit_arrows.py) and the lighter shore at a crossing (compose.fade_landings)."""
import json
import os
import re
import sys
import unittest

from lxml import etree
from shapely.geometry import LineString

from tools.mapgen import compose as C

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(REPO, 'tools', 'style'))
import arrows as A  # noqa: E402
import fit_arrows as F  # noqa: E402


def xs(paths):
    return [float(x) for d in paths for x in re.findall(r'(-?[\d.]+) -?[\d.]+', d)]


def tokens():
    with open(os.path.join(REPO, 'assets/style/tokens.json'), encoding='utf-8') as f:
        return json.load(f)


class ArrowTests(unittest.TestCase):
    def test_the_stencils_have_the_tail_of_the_tokens(self):
        tail = tokens()['red_arrow']['tail']
        for name in A.SHAPES:
            with open(os.path.join(REPO, f'assets/stencils/{name}.svg'), encoding='utf-8') as f:
                text = f.read()
            self.assertEqual(text, A.redraw(name, text, tail), f'{name}: run ./mgpy tools/style/build.py')

    def test_only_the_tail_gets_shorter(self):
        for name, draw in A.SHAPES.items():
            long, short = draw(1), draw(0.33)
            self.assertLess(max(xs(short)) - min(xs(short)), max(xs(long)) - min(xs(long)), name)
            for a, b in zip(long[1:], short[1:]):
                self.assertAlmostEqual(max(xs([a])) - min(xs([a])), max(xs([b])) - min(xs([b])), 1)

    def test_the_edge_is_crossed_at_the_anchor_whatever_the_tail(self):
        for tail in (0.15, 0.33, 1):
            self.assertLess(min(xs(A.one_way(tail)[:1])), 44)
            two = xs(A.two_way(tail))
            self.assertAlmostEqual(min(two) + max(two), 112, 1)


class FitTests(unittest.TestCase):
    USE = '<use id="a" href="#rm-one-way" x="56" y="79" width="112" height="40"/>'          # its edge at (100, 100)

    def fit(self, half, use=USE):
        walls = [(False, LineString([(0, 100 - half), (200, 100 - half)])), (False, LineString([(0, 100 + half), (200, 100 + half)])),
                 (True, LineString([(100, 100 - half), (100, 100 + half)]))]
        return F.fit(use, walls, F.shapes())

    def test_an_arrow_with_room_stays(self):
        self.assertIsNone(self.fit(40)[0])

    def test_a_narrow_way_makes_it_smaller_on_its_edge(self):
        new, before, after, _, room, _ = self.fit(10)
        self.assertEqual(before, 1)
        self.assertLess(after, 1)
        self.assertGreaterEqual(room, F.ROOM - 0.05)
        self.assertAlmostEqual(F.placed(new)[0], 100, 1)
        self.assertIsNone(self.fit(10, new)[0])

    def test_one_off_its_edge_goes_back_onto_it(self):
        new, _, after, *_, off = self.fit(40, self.USE.replace('"56"', '"80"'))
        self.assertAlmostEqual(off, -24, 1)
        self.assertEqual(after, 1)
        self.assertAlmostEqual(F.placed(new)[0], 100, 1)

    def test_a_mirrored_one_keeps_its_direction(self):
        use = self.USE.replace('/>', ' transform="translate(200 0) scale(-1 1)"/>')
        self.assertTrue(F.placed(use)[4])
        self.assertIsNone(self.fit(40, use)[0])
        x, y, turn, _, mirrored = F.placed(self.fit(10, use)[0])
        self.assertAlmostEqual(x, 100, 1)
        self.assertEqual((abs(round(turn)), mirrored), (180, False))

    def test_a_wall_that_is_the_edge_only_here_still_counts_beside_it(self):
        one = [(False, LineString([(0, 90), (100, 90), (100, 110), (200, 110)])), (False, LineString([(0, 110), (90, 110)]))]
        self.assertLess(F.fit(self.USE, one, F.shapes())[2], 1)


class LandingTests(unittest.TestCase):
    def test_a_landing_is_lighter_and_the_unreached_stay(self):
        root = etree.fromstring('<svg><path id="a" data-landing="1"/><path id="b"/>'
                                '<path id="c" data-landing="1" data-unreached="1" opacity="0.5"/></svg>')
        self.assertEqual(C.fade_landings(root, tokens()), 1)
        self.assertEqual([e.get('opacity') for e in root], [f"{tokens()['landing']['opacity']:g}", None, '0.5'])


if __name__ == '__main__':
    unittest.main()
