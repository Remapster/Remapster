"""svgread: the SVG readers that compose, brief, check and criteria share (path and shape parsing, <use> anchors,
the drawing and decor readers' parts, the floor a drawing is measured against, the simplicity measures)."""
import os
import tempfile
import unittest

import numpy as np
from shapely.geometry import LineString, box

from tools.mapgen import bundle, svgread as SR
from tools.mapgen.tests.fixtures import STREET_BOX as STREET, make_map, poly_d
from tools.mapgen.tests.test_svgq import Q          # the one svgq module: a second load under its name would take
                                                     # sys.modules['svgq'] from the copy svglabels' tests patch


class UsePointTests(unittest.TestCase):
    """A <use> places its stencil at x, y plus the anchor (PROMPT: x, y is the point minus anchor_px / 4)."""

    def el(self, **attrs):
        from lxml import etree
        return etree.Element('use', {k: str(v) for k, v in attrs.items()})

    def test_anchor_added(self):
        p = SR.use_point(self.el(x=296.05, y=208.83), (3.0, 1.25))
        self.assertAlmostEqual(p.x, 299.05)
        self.assertAlmostEqual(p.y, 210.08)

    def test_rotate_about_the_anchor_keeps_the_point(self):
        p = SR.use_point(self.el(x=296.05, y=208.83, transform='rotate(120 299.05 210.08)'), (3.0, 1.25))
        self.assertAlmostEqual(p.x, 299.05)
        self.assertAlmostEqual(p.y, 210.08)

    def test_rotate_elsewhere_and_translate(self):
        p = SR.use_point(self.el(x=10, y=0, transform='rotate(90 0 0)'))
        self.assertAlmostEqual(p.x, 0.0)
        self.assertAlmostEqual(p.y, 10.0)
        p = SR.use_point(self.el(x=1, y=2, transform='translate(5, 6)'))
        self.assertEqual((p.x, p.y), (6.0, 8.0))
        p = SR.use_point(self.el(x=-210, y=40, transform='scale(-1 1)'), (10, 5))        # a mirrored tree (L-07)
        self.assertEqual((p.x, p.y), (200, 45))
        p = SR.use_point(self.el(x=0, y=0, transform='translate(200 45) scale(-1.1 1.1)'))
        self.assertEqual((p.x, p.y), (200, 45))

    def test_door_anchor_from_tokens(self):
        repo = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
        self.assertEqual(SR.stencil_anchors(repo)['door'], (3.0, 1.25))


class MeasureTests(unittest.TestCase):
    def test_path_parser(self):
        rings = SR.path_rings('m10,10 h5 v5 H10 z M0 0 L3 4')
        self.assertEqual(rings[0], ([(10, 10), (15, 10), (15, 15), (10, 15)], True))
        self.assertEqual(rings[1], ([(0, 0), (3, 4)], False))
        curve = SR.path_rings('M0,0 C0,10 10,10 10,0')[0][0]
        self.assertEqual(len(curve), 9)
        self.assertAlmostEqual(curve[-1][0], 10)
        self.assertAlmostEqual(max(y for _, y in curve), 7.5)

    def test_evenodd_hole(self):
        a = SR.area_of(SR.path_rings(poly_d(0, 0, 10, 10) + ' ' + poly_d(2, 2, 4, 4)))
        self.assertAlmostEqual(a.area, 96)

    def test_nonzero_goes_by_the_way_round(self):
        """26/2: the two edges of a closed wall, which run opposite ways round, leave its inside free."""
        out, in_, isle = 'M0,0 L10,0 L10,10 L0,10 Z', 'M2,2 L2,8 L8,8 L8,2 Z', 'M4,4 L6,4 L6,6 L4,6 Z'
        turned = 'M2,2 L8,2 L8,8 L2,8 Z'
        loop = 'M0,0 L10,0 L10,10 L4,10 L4,4 L6,4 L6,6 L0,6 Z'                       # crosses itself, and goes round twice where it does
        for d, area in ((out, 100), (out + in_, 64), (in_ + out, 64), (out + turned, 100), (out + in_ + isle, 68), (out + 'M20,0 L20,5 L25,5 L25,0 Z', 125),
                        (out + 'M5,0 L15,0 L15,10 L5,10 Z', 150), (loop, 84), (out + 'M3,3 L3,3 L3,3 Z', 100), ('', 0)):
            self.assertAlmostEqual(SR.area_of(SR.path_rings(d), False).area, area, msg=d)
        self.assertAlmostEqual(SR.area_of(SR.path_rings(out + turned)).area, 64)

    def test_simplicity(self):
        sq = [LineString([(0, 0), (10, 0), (10, 10), (0, 10), (0, 0)])]
        m = SR.simplicity(sq, 1.0, axis=0.0)
        self.assertEqual(m['vertices_per_100_yalm'], 12.5)
        self.assertEqual(m['short_share'], 0.0)
        self.assertEqual(m['axis_share'], 1.0)
        self.assertEqual(SR.simplicity(sq, 0.8)['length_yalm'], 50.0)       # s = 0.8 map units per yalm

    def test_main_axes(self):
        from shapely import affinity
        r = affinity.rotate(box(100, 100, 300, 140), 30, origin=(200, 120))
        self.assertAlmostEqual(SR.main_axes(r), 30, delta=0.5)
        self.assertAlmostEqual(SR.main_axes(affinity.rotate(r, 90, origin=(200, 120))), 30, delta=0.5)

    def test_reference_outline_fills_small_holes_and_narrow_nooks(self):
        tmp = tempfile.TemporaryDirectory()
        try:
            b = make_map(tmp.name)
            g = box(*STREET).difference(box(30, 30, 32, 32)).difference(box(60, 10, 61, 20))
            b.write_features([bundle.feature('walkable.0.a', 'walkable', g, level=0)], 'geometry', 'walkable.geojson')
            d = SR.Data(b)
            self.assertAlmostEqual(d.ref[0].area, box(*STREET).area, delta=0.5)   # 4 yalm² hole, 1-yalm nook
            self.assertAlmostEqual(d.core[0].area, g.buffer(-0.5).area)
        finally:
            tmp.cleanup()


class SvgqParserTests(unittest.TestCase):
    def test_svgq_parses_paths_as_svgread(self):
        for d in ('M10,10 L50,10 L50,40 Z', 'm10 10 h40 v30 h-40 z', 'M0,0 C10,20 30,20 40,0 S70,-20 80,0',
                  'M0,0 Q10,20 20,0 T40,0', 'M0,0 A20,10 30 0 1 40,10 a5,5 0 1,0 10,0', 'M1e1,5 L.5,-3'):
            ours = [(pts, closed) for pts, closed, _ in Q.path_rings(d)]
            theirs = SR.path_rings(d)
            self.assertEqual(len(ours), len(theirs), d)
            for (p, c), (q, k) in zip(ours, theirs):
                self.assertEqual(c, k, d)
                np.testing.assert_allclose(np.array(p), np.array(q), atol=1e-9, err_msg=d)


if __name__ == '__main__':
    unittest.main()
