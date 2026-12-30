"""The values of a glow: the usual ones, a kind's and one thing's own (tools/mapgen/glow.py, SPEC 50)."""
import json
import os
import unittest

from tools.mapgen import glow as G

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
with open(os.path.join(REPO, 'assets/style/tokens.json'), encoding='utf-8') as fh:
    TOKENS = json.load(fh)


class GlowTests(unittest.TestCase):
    def test_the_usual_ones_are_drawn_with_the_numbers_of_the_tokens(self):
        usual = G.usual(TOKENS)
        for name, t in (('label', TOKENS['shading']['label_glow']), ('paper', TOKENS['halo'])):
            for a, b in zip(G.spread_blur(usual[name]), (t['spread_px'], t['blur_px'])):
                self.assertAlmostEqual(a, b, 6, name)
        self.assertEqual({k: usual['arrow'][k] for k in G.LIMITS}, {k: TOKENS['red_arrow']['glow'][k] for k in G.LIMITS})

    def test_a_line_and_back(self):
        glow = {'width_px': 2.5, 'softness': 0, 'strength': 1, 'colour': '#ffffff'}
        self.assertEqual(G.text(glow), 'width_px:2.5;softness:0;strength:1;colour:#ffffff')
        self.assertEqual((G.parse(G.text(glow)), G.parse(''), G.parse(None), G.parse('nonsense;width_px:x')), (glow, {}, {}, {}))

    def test_the_nearest_that_is_allowed_counts_and_is_said(self):
        self.assertEqual(G.read({'width_px': 99, 'strength': -1, 'softness': True, 'colour': 'red', 'more': 1}), {'width_px': 20, 'strength': 0})
        self.assertEqual((G.read({}), G.read('much'), G.read(9)), (None, None, 3))
        self.assertEqual(G.problems({'width_px': 99, 'colour': 'red', 'more': 1}, 'g'), ['`g.width_px` is 99, not from 0 to 20', "`g.colour` is 'red', not #rrggbb", '`g.more` is 1: unknown'])
        self.assertEqual((G.problems({'width_px': 9, 'colour': '#FFffff'}), G.problems(2), G.problems(9)), ([], [], ['`glow` is 9, not from 0 to 3']))
        self.assertEqual(G.problems(.5, 'glow.place', share=False), ['`glow.place` is no glow'])       # a kind has the four values only

    def test_its_own_before_its_kind_value_by_value(self):
        kind = {'width_px': 3, 'strength': 0.4}
        self.assertEqual(G.merged(kind, {'strength': 1}), {'width_px': 3, 'strength': 1})
        self.assertEqual((G.merged(None, None), G.merged(kind, None)), ({}, kind))
        base = G.usual(TOKENS)['label']
        self.assertEqual(G.full(base, G.merged(kind, 0.5)), {**base, 'width_px': 3, 'strength': base['strength'] / 2})        # a share is of the usual strength

    def test_kinds(self):
        self.assertEqual([G.kind_of_stencil(n) for n in ('one-way', 'two-way', 'bush-3', 'tower-horutoto')], ['red-arrow', 'red-arrow', 'bush', 'tower-horutoto'])
        self.assertEqual([G.kind_of_label(o) for o in ({'type': 'exit', 'style': 'label.exit.city'}, {'type': 'place'})], ['label.exit.city', 'place'])
        self.assertEqual(G.of_kinds({'glow': {'place': {'width_px': 1}, 'sea': {}, 'door': 2}}), {'place': {'width_px': 1}})
        self.assertEqual((G.of_kinds([]), G.of_kinds({})), ({}, {}))


if __name__ == '__main__':
    unittest.main()
