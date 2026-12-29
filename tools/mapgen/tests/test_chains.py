"""Crystal chains: the links that compose lays along a line (chains.py)."""
import math
import os
import re
import unittest

from tools.mapgen import chains as C, compose, editdecor as ED, layout as LY
from tools.mapgen.tests.test_compose import PLAIN, TOKENS, TempRepo, by_id, decor, parse, street

LINE = '<path id="ridge" class="rm-s-detail" data-chain="crystal-chain" d="{}"/>'


class ChainTests(unittest.TestCase):
    def setUp(self):
        self.repo = self.enterContext(TempRepo())

    def links(self, d):
        text = decor('').replace('<g id="decorations"/>', f'<g id="decorations">{LINE.format(d)}</g>')
        root = parse(compose.build(self.repo.bundle(PLAIN, {0: street(lambda x, y: 0 * x)}, text), self.repo.root))
        chain = by_id(root, 'ridge')
        self.assertEqual(chain.tag.split('}')[1], 'g')
        return [u for u in chain.iter() if u.tag.endswith('}use')]

    def test_large_and_small_take_turns_and_reach_both_ends(self):
        found = self.links('M150,60 L200,60')
        num = lambda u, *names: [float(u.get(n)) for n in names]
        row = sorted(found, key=lambda u: float(u.get('x')))
        names = [u.get('href')[-1] for u in row]
        self.assertGreaterEqual(len(row), 3)
        self.assertEqual(names, ['1' if i % 2 == 0 else '2' for i in range(len(row))])
        spans = [(x, x + w) for x, w in (num(u, 'x', 'width') for u in row)]
        self.assertAlmostEqual(spans[0][0], 150, delta=0.6)
        self.assertAlmostEqual(spans[-1][1], 200, delta=0.6)
        self.assertTrue(all(b > c for (_, b), (c, _) in zip(spans, spans[1:])), 'a gap between two links')
        self.assertEqual([u.get('href')[-1] for u in found], sorted(names, reverse=True), 'the large ones lie over the small')

    def test_a_short_line_is_one_link_of_its_length(self):
        for long in (25, 40, 50):
            (link,) = self.links(f'M150,60 L{150 + long / 4},60')
            self.assertAlmostEqual(float(link.get('width')) * 4, long, delta=0.1)

    def test_a_link_turns_with_the_line(self):
        turn = {float(re.match(r'rotate\((\S+)', u.get('transform'))[1]) for u in self.links('M150,60 L200,60 L200,110')}
        self.assertTrue({0.0, 90.0} <= turn)

    def test_the_links_fit_every_length(self):
        large, small = (TOKENS['stencils'][f'crystal-chain-{i}']['size_px'][0] for i in (1, 2))
        for long in range(52, 900, 7):
            n, k = C.links(long, large, small)
            self.assertAlmostEqual(k * (n * large + (n - 1) * small - 2 * (n - 1) * C.LAP), long)
            self.assertLess(abs(math.log(k)), 0.45, long)

    def test_only_a_line_on_decorations_is_a_chain(self):
        text = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 2048"><g id="north"><path id="a" class="rm-s-detail" data-layer="{}" data-chain="{}" '
                'd="M100,100 L300,100"/></g></svg>')
        for layer, kind, wrong in (('decorations', 'crystal-chain', 0), ('landmarks', 'crystal-chain', 1), ('decorations', 'iron', 1)):
            path = os.path.join(self.repo.root, 'decor.svg')
            with open(path, 'w', encoding='utf-8') as fh:
                fh.write(text.format(layer, kind))
            self.assertEqual(len(LY.read(path, 'decor').errors), wrong, (layer, kind))
            item = {'id': 'a', 'area': None, 'layer': layer, 'tag': 'path', 'inside': None, 'attrs': {'class': 'rm-s-detail', 'd': 'M1,1 L2,2', 'data-chain': kind}}
            self.assertEqual(len([w for w in ED.check(item) if 'chain' in w]), wrong, (layer, kind))


if __name__ == '__main__':
    unittest.main()
