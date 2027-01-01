"""Woods, the order of standing symbols and tiny holes (woods.py, joints.thinner)."""
import os
import unittest

import numpy as np
from lxml import etree
from shapely.geometry import Point, box

from tools.mapgen import compose, joints as J, layout as LY, woods as W
from tools.mapgen.agent import svgq as Q
from tools.mapgen.ximap_repo import maker_of
from tools.mapgen.tests.test_compose import PLAIN, TOKENS, TempRepo, by_id, decor, parse, street

WOOD = '<path id="grove" class="rm-m-wood" data-tree="{}" d="M150,60 L300,60 L300,200 L150,200 Z"/>'
SINGLES = ('<use id="near" href="#rm-mountain" x="300" y="200" width="30" height="20"/><use id="far" href="#rm-palm" x="310" y="190" width="12" height="13"/>'
           '<use id="middle" href="#rm-palm" x="306" y="196" width="12" height="13"/>')


class WoodTests(unittest.TestCase):
    def setUp(self):
        self.repo = self.enterContext(TempRepo())

    def map(self, things):
        b = self.repo.bundle(PLAIN, {0: street(lambda x, y: 0 * x)}, decor('').replace('<g id="decorations"/>', f'<g id="decorations">{things}</g>'))
        return parse(compose.build(b, self.repo.root))

    def trees(self, root):
        return [u for u in by_id(root, 'decorations.gen.stencils.standing') if (W.symbol_of(u) or '').startswith('wood-')]

    def test_a_wood_is_filled(self):
        """L-07: crowded, clear of the floor and its walls, the lower ones in front, lighter at the edge, the same each time.
        No single tree of its kind stands on the map."""
        root = self.map(WOOD.format('canopy'))
        self.assertIsNone(by_id(root, 'grove'))
        trees = self.trees(root)
        self.assertGreater(len(trees), 150)
        self.assertEqual({W.symbol_of(u) for u in trees} - {s.get('id')[3:] for s in root.iter(f'{W.SVG}symbol')}, set())
        num = lambda u, *names: [float(u.get(n)) for n in names]
        feet = [y + h * 54 / 56 for y, h in (num(u, 'y', 'height') for u in trees)]
        self.assertTrue(all(a <= b + 0.03 for a, b in zip(feet, feet[1:])))
        floor = box(20, 20, 220, 120)
        crowns = [Point(x + w / 2, y + 0.42 * h) for x, y, w, h in (num(u, 'x', 'y', 'width', 'height') for u in trees)]
        self.assertFalse([c for c in crowns if c.distance(floor) < 3])
        self.assertTrue(all(box(149, 59, 301, 201).contains(c) for c in crowns))
        tint = np.array([int(W.symbol_of(u).rstrip('m')[-1]) for u in trees])
        deep = np.array([min(300 - c.x, 200 - c.y, c.x - 150, c.y - 60) for c in crowns])
        self.assertGreater(tint[deep < 4].mean(), 2)
        self.assertLess(tint[deep > 12].max(), 2)
        again = self.trees(self.map(WOOD.format('canopy')))
        self.assertEqual([dict(u.attrib) for u in again], [dict(u.attrib) for u in trees])

    def test_a_kind_with_variants_mixes_them(self):
        """L-07: `data-tree` names the kind, compose takes its stencils; every kind of the tokens can be filled."""
        sorts = lambda root: {W.symbol_of(u).removeprefix('wood-').rstrip('m')[:-2] for u in self.trees(root)}
        self.assertEqual(sorts(self.map(WOOD.format('bush'))), {'bush-1', 'bush-2', 'bush-3'})
        for kind in ('tree-bare', 'tree-jungle', 'tree-adoulin', 'bamboo', 'pine'):
            self.assertEqual(sorts(self.map(WOOD.format(kind))), set(TOKENS['woods']['variants'].get(kind, [kind])))

    def test_what_stands_lower_lies_in_front(self):
        self.assertEqual(maker_of('decorations.gen.stencils.standing'), 'decorator')
        root = self.map(SINGLES)
        self.assertEqual([u.get('id') for u in by_id(root, 'decorations.gen.stencils.standing')], ['far', 'middle', 'near'])
        self.repo.settings(hidden=['far'])
        root = self.map(SINGLES)
        self.assertEqual((by_id(root, 'far').get('display'), by_id(root, 'near').get('display')), ('none', None))

    def test_the_roles_tools_know_a_wood(self):
        """Its outline names its trees, and is no line for a label to keep clear of."""
        text = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 2048"><g id="north"><path id="{0}" class="rm-s-{1}" data-layer="decorations" {2} '
                'd="M100,100 L300,100 L300,300 Z"/></g></svg>')
        for tree, wrong in (('data-tree="canopy"', 0), ('data-tree="oak"', 1), ('', 1)):
            path = self.write(text.format('grove', 'wood', tree))
            self.assertEqual(len(LY.read(path, 'decor').errors), wrong, tree)
        kinds = [Q.obstacles([Q.Doc(self.write(text.format('x', c, '')))]) for c in ('wood', 'decoration')]
        self.assertEqual([len(k) for k in kinds], [0, 1])
        self.assertEqual(set(LY.TREES), set(TOKENS['woods']['size']))

    def write(self, text):
        path = os.path.join(self.repo.root, 'decor.svg')
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(text)
        return path

    def test_a_tiny_hole_has_a_thinner_line(self):
        ring = lambda px: [(100 + px / 8 * np.cos(a), 100 + px / 8 * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 13)[:-1]]
        for px, most, least in ((8, 2.1, 1.4), (15, 2.1, 1.4), (24, 3.01, 2.2)):
            pts = ring(px)
            ln = J.Line(('hole', 0, 0), pts + pts[:1], 'wall', TOKENS, 'seed')
            J.plan([ln], TOKENS)
            self.assertLess(ln.half.max() * 8, most)
            self.assertGreater(ln.half.min() * 8, least)

    def test_a_natural_line_with_a_width_of_its_own(self):
        """`data-width`: thinner all along, also where it ends on a line of the usual width, which keeps its own."""
        wall = J.Line(('top', 0, 0), [(0, 0), (60, 0)], 'wall', TOKENS, 'a')
        thin = J.Line(('spur', 0, 0), [(20, 0), (20, 30), (40, 30), (40, 0)], 'wall', TOKENS, 'b', px=2)
        J.plan([wall, thin], TOKENS)
        self.assertLess(thin.half.max() * 8, 2.35)
        self.assertGreater(thin.half.min() * 8, 1.65)
        self.assertGreater(wall.half.min() * 8, 2.2)
        for end in (0, -1):
            self.assertLess(np.hypot(*(wall.middle - thin.middle[end]).T).min(), 0.2)

    def test_a_natural_line_paler_by_itself(self):
        """`data-opacity` reaches the finished line; a line without it gets no opacity."""
        root = etree.fromstring('<svg xmlns="http://www.w3.org/2000/svg"><g id="walls.gen.L0"/></svg>')
        for fid, more in (('spur', {'data-opacity': '0.75'}), ('top', {})):
            ln = J.Line((fid, 0, 0), [(0, 0), (60, 0)], 'wall', TOKENS, fid)
            J.plan([ln], TOKENS)
            compose.place_wall(root, etree.Element('path', {'id': fid, 'class': 'rm-m-wall', **more}), 0, [ln], TOKENS)
        self.assertEqual({e.get('id'): e.get('opacity') for e in root[0]}, {'spur': '0.75', 'top': None})


if __name__ == '__main__':
    unittest.main()
