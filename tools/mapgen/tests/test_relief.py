"""relief.py (SPEC 39): the edge of natural ground, the shadow at drops, open line ends, and how compose draws them."""
import copy
import os
import re
import unittest

import numpy as np
import shapely
from shapely.geometry import LineString, Polygon, box

from .. import compose, draw, relief
from .. import svgread as SR
from .test_compose import FIELD, FLOOR, HEAD, RING, TOKENS, TempRepo, by_id, decor, grey_at, grid_xy, parse, street

PX = relief.GRID / 512
CUT = 'd="M20,70 L220,70"'
GROUND = HEAD + '''
<g id="floor-L0"><path class="rm-f-floor_field" d="M20,20 L220,20 L220,120 L20,120 Z"/></g>
<g id="walls">%s</g>
</svg>
'''


def at(got, x, y):
    """The share (0 to 1) of a (window, greys) picture at a place in map units; 0 off it."""
    win, grey = got
    r, c = int(y * PX) - win[0].start, int(x * PX) - win[1].start
    return grey[r, c] / 255 if 0 <= r < grey.shape[0] and 0 <= c < grey.shape[1] else 0.0


class Edge(unittest.TestCase):
    def edge(self, floor, walls, natural=None, **tokens):
        return relief.ground_edge(natural or floor, floor, walls, {**TOKENS, 'ground_edge': {**TOKENS['ground_edge'], **tokens}})

    def test_darkest_at_the_wall_and_gone_after_its_width(self):
        got = self.edge(box(20, 20, 220, 220), [LineString([(20, 20), (220, 20)])])
        shares = [at(got, 120, 20 + d / PX) for d in (1, 20, 45, 70, 92)]
        self.assertGreater(shares[0], 0.98)
        self.assertEqual(shares, sorted(shares, reverse=True))
        self.assertAlmostEqual(shares[2], 0.5, delta=0.05)
        self.assertEqual(shares[4], 0)
        self.assertEqual(at(got, 120, 219), 0)                                  # no wall there: an open mouth

    def test_a_narrow_way_keeps_a_middle(self):
        """At most way_share of the way's width: a tunnel of 80 px has 20 px of edge on each side."""
        floor = box(20, 20, 220, 40)
        walls = [LineString([(20, 20), (220, 20)]), LineString([(20, 40), (220, 40)])]
        got = self.edge(floor, walls)
        self.assertGreater(at(got, 120, 20.3), 0.9)
        self.assertLess(at(got, 120, 26), 0.02)
        self.assertGreater(at(self.edge(floor, walls, way_share=1), 120, 26), 0.5)

    def test_not_at_a_ledge_inside_the_floor_or_where_there_is_no_natural_wall(self):
        floor = box(20, 20, 220, 220)
        self.assertIsNone(self.edge(floor, [LineString([(60, 120), (180, 120)])]))
        self.assertIsNone(self.edge(floor, []))
        self.assertIsNone(self.edge(floor, [LineString([(20, 20), (220, 20)])], width_px=0))


class Drops(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repo = TempRepo().__enter__()
        cls.addClassCleanup(cls.repo.__exit__, None, None, None)

    def shadow(self, drawing, heights, theme='field', tokens=TOKENS):
        b = self.repo.bundle(drawing, {0: heights}, theme=theme)
        fr = b.frame()
        d = compose.Drawing(os.path.join(b.zone, 'drawing.svg'), self.repo.root)
        h, _ = compose.heights_of(b, d, compose.walls_index(d, fr['s']), fr, tokens)
        return relief.drop_shadow(d, h, fr, tokens)

    def test_on_the_low_side_only_and_gone_after_32_px(self):
        got = self.shadow(FIELD, street(lambda x, y: np.where(y < 70, 6.0, 0.0)))
        self.assertGreater(at(got, 120, 71.5), 0.6)
        self.assertEqual(at(got, 120, 68), 0)
        self.assertGreater(at(got, 120, 70 + 20 / PX), 0.1)
        self.assertLess(at(got, 120, 70 + 36 / PX), 0.02)

    def test_its_strength_follows_the_height(self):
        """Half at 2 yalm, 70 % at 5, full at 20; none where the ground is walked up."""
        got = {}
        for fall in (0.5, 2, 5, 20):
            g = self.shadow(FIELD, street(lambda x, y: np.where(y < 70, float(fall), 0.0)))
            got[fall] = at(g, 120, 70.9) if g else 0
        self.assertEqual(got[0.5], 0)
        self.assertGreater(got[20], 0.8)
        for fall, share in ((2, 0.5), (5, 0.7)):
            self.assertAlmostEqual(got[fall] / got[20], share, delta=0.02)

    def test_which_looks_have_it(self):
        tokens = copy.deepcopy(TOKENS)
        tokens['shading']['drops']['looks'] = ['field']
        h = street(lambda x, y: np.where(y < 70, 6.0, 0.0))
        self.assertIsNotNone(self.shadow(FIELD, h, 'town'))
        self.assertIsNone(self.shadow(FIELD, h, 'town', tokens))
        self.assertIsNotNone(self.shadow(FIELD, h, 'field', tokens))

    def test_none_past_another_line_or_round_a_small_thing(self):
        two = FIELD.replace('</g>\n</svg>', '<path id="w2" class="rm-m-wall" d="M20,75 L220,75"/></g>\n</svg>')
        got = self.shadow(two, street(lambda x, y: np.where(y < 70, 6.0, 0.0)))
        self.assertGreater(at(got, 120, 73), 0.2)
        self.assertEqual(at(got, 120, 76.5), 0)
        stall = GROUND % '<path id="stall" class="rm-m-wall_built" d="M100,60 L108,60 L108,68 L100,68 Z"/>'
        self.assertIsNone(self.shadow(stall, street(lambda x, y: np.where((x > 100) & (x < 108) & (y > 60) & (y < 68), 6.0, 0.0))))

    def test_a_balcony_in_a_dungeon_is_no_thing(self):
        """161/15, 164/3, 174/1: a small raised part of a dungeon is a balcony or the head of a stair. A low one is a stone or a crate (142/1)."""
        part = GROUND % '<path id="part" class="rm-m-wall_built" d="M100,60 L108,60 L108,68 L100,68 Z"/>'
        shadow = lambda up, theme: self.shadow(part, street(lambda x, y: np.where((x > 100) & (x < 108) & (y > 60) & (y < 68), up, 0.0)), theme)
        self.assertGreater(at(shadow(4.0, 'dungeon'), 104, 69), 0.3)
        self.assertIsNone(shadow(1.8, 'dungeon'))
        self.assertIsNone(shadow(4.0, 'town'))

    def test_balconies_do_not_fill_a_small_room(self):
        """161/15: the shadow beside one is no wider than a share of the ground before it; in a wide room it is as elsewhere."""
        up = street(lambda x, y: np.where((x > 100) & (x < 108) & (y > 60) & (y < 68), 4.0, 0.0))
        part = '<path id="part" class="rm-m-wall_built" d="M100,60 L108,60 L108,68 L100,68 Z"/>'
        wide = self.shadow(GROUND % part, up, 'dungeon')
        small = self.shadow(GROUND % (part + '<path id="wall" class="rm-m-wall_built" d="M90,74 L118,74"/>'), up, 'dungeon')
        self.assertGreater(at(wide, 104, 71), 0.2)
        self.assertGreater(at(small, 104, 69), 0.3)
        self.assertLess(at(small, 104, 71), 0.05)

    def test_only_a_balcony_s_shadow_is_narrower(self):
        """245/0, 130/0: in towns and in the open a drop beside a stall keeps the whole width of its shadow."""
        lines = GROUND % ('<path id="cut" class="rm-m-wall_built" d="M20,70 L220,70"/><path id="stall" class="rm-m-wall_built" d="M100,70 L100,62 L108,62 L108,70"/>'
                          '<path id="wall" class="rm-m-wall_built" d="M20,75 L220,75"/>')
        up = street(lambda x, y: np.where(y < 70, 6.0, 0.0))
        whole = copy.deepcopy(TOKENS)
        whole['shading']['drops']['room_share'] = 100
        for theme in ('town', 'field', 'dungeon'):
            now, then = (self.shadow(lines, up, theme, tokens) for tokens in (TOKENS, whole))
            self.assertEqual(np.array_equal(now[1], then[1]), theme != 'dungeon', theme)

    def test_none_in_a_room(self):
        room = FIELD.replace('<g id="walls">', '<g id="interiors"><path id="room" class="rm-m-detail" '
                             'd="M100,71 L140,71 L140,110 L100,110 Z"/></g><g id="walls">')
        got = self.shadow(room, street(lambda x, y: np.where(y < 70, 6.0, 0.0)))
        self.assertEqual(at(got, 120, 74), 0)
        self.assertGreater(at(got, 60, 72), 0.5)

    def test_none_from_the_top_of_a_wall(self):
        """9/1, 9/3: the data has the top of a wall or of a door's frame as a thin strip of height: no floor, so no drop from it."""
        up = lambda wide: street(lambda x, y: np.where((y > 70 - wide / 2) & (y < 70 + wide / 2), 3.0, 0.0))
        self.assertIsNone(self.shadow(FIELD, up(1.0)))
        self.assertGreater(at(self.shadow(FIELD.replace(CUT, 'd="M20,76 L220,76"'), up(12.0)), 120, 77.5), 0.3)       # a rampart people walk on

    def test_a_drop_to_where_the_data_has_nothing(self):
        """157/5, 184/3: the height there is that of the nearest floor, so a low drop is a guess."""
        def got(fall):
            return self.shadow(FIELD, street(lambda x, y: np.where(y < 70, float(fall), np.where(y < 90, np.nan, 0.0))))
        self.assertIsNone(got(1.3))
        self.assertGreater(at(got(6), 120, 71.5), 0.5)

    def test_none_on_ground_as_high_as_the_top(self):
        """169/1: beside a stair the shadow of the drop ran up to the ground that the stair climbs to."""
        got = self.shadow(FIELD, street(lambda x, y: np.where(y < 70, 6.0, np.clip((x - 100) / 5, 0, 6))))
        self.assertGreater(at(got, 90, 71.5), 0.5)
        self.assertLess(at(got, 135, 73), 0.05)

    def test_a_level_over_another(self):
        """A walkway's shadow lies on the street beside it, the walkway itself has none."""
        x, y = grid_xy()
        b = self.repo.bundle(HEAD + f'<g id="floor-L0">{FLOOR}</g><g id="floor-L1"><path class="rm-f-floor_built" d="M60,20 L80,20 '
                             f'L80,120 L60,120 Z"/></g><g id="walls">{RING}<path id="side" class="rm-m-wall_built" d="M80,20 L80,120"/></g></svg>',
                             {0: street(lambda x, y: np.zeros(x.shape)),
                              1: np.where((x >= 60) & (x <= 80) & (y >= 20) & (y <= 120), 10.0, np.nan).astype(np.float32)})
        root = parse(compose.build(b, self.repo.root))
        self.assertIsNotNone(by_id(root, 'drops'))
        d = compose.Drawing(os.path.join(b.zone, 'drawing.svg'), self.repo.root)
        h, _ = compose.heights_of(b, d, compose.walls_index(d, 1.0), b.frame(), TOKENS)
        got = relief.drop_shadow(d, h, b.frame(), TOKENS)
        self.assertGreater(at(got, 82, 70), 0.6)
        self.assertEqual(at(got, 78, 70), 0)


class HeldLight(unittest.TestCase):
    def test_a_road_and_the_rim_stand_out_on_high_ground(self):
        """102, 108: under the full light of high ground a road was as pale as the ground, and the rim as the paper outside."""
        lum = lambda name: compose.luminance(compose.hex_rgb(TOKENS['palette'][name]['value']))
        size, most = 512, TOKENS['shading']['height']['light_opacity']
        seen = lambda own, share: own + share * most * (compose.luminance((255, 255, 255)) - own)
        light = compose.V.Shade(np.ones((size, size), np.float32), size)
        road, ground = box(100, 0, 110, 512), box(0, 0, 512, 512)
        got = relief.held_light(light, road, ground, None, TOKENS).share
        self.assertEqual((got[256, 105], got[256, 300]), (1, 1))                  # the road and the ground far from it keep their light
        self.assertGreater(seen(lum('road'), 1) - seen(lum('floor_field'), got[256, 112]), 20)       # 8 px beside it; it was 9
        self.assertLess(np.abs(np.diff(got[256, 112:200])).max(), 0.15)           # softly
        edge = (slice(0, relief.GRID), slice(0, relief.GRID // 4)), np.full((relief.GRID, relief.GRID // 4), 255.0)
        got = relief.held_light(light, Polygon(), ground, edge, TOKENS).share
        self.assertLess(seen(lum('floor_edge'), got[256, 60]), lum('paper') - TOKENS['ground_edge']['under_paper'] + 0.5)
        self.assertEqual(got[256, 300], 1)
        got = relief.held_light(light, road, Polygon(), edge, TOKENS).share
        self.assertEqual(got.min(), 1)                                            # laid floor: nothing changes


class Ends(unittest.TestCase):
    FLOOR = box(20, 20, 220, 120)

    def ends(self, walls, others=(), beside=(), wild=Polygon()):
        """{id: (start, end)} of the open ends of [(id, class, [points])]."""
        els = [(compose.fragment(f'<path id="{i}" class="{c}"/>')[0], [LineString(p)]) for i, c, p in walls]
        got = relief.open_ends(els, list(others), self.FLOOR, {'s': 1.0}, TOKENS, beside, wild)
        return {el.get('id'): got.get((id(el), 0), (False, False)) for el, _ in els}

    def test_open_and_joined(self):
        for cls in relief.WALLS:
            got = self.ends([('a', cls, [(60, 20), (60, 60)]), ('rim', cls, [(20, 20), (220, 20)])])
            self.assertEqual(got['a'], (False, True), cls)                      # it meets the rim, and ends in the open

    def test_another_line_or_a_closed_one(self):
        self.assertEqual(self.ends([('a', 'rm-m-wall', [(60, 40), (60, 60)])], [LineString([(50, 61), (70, 61)])])['a'], (True, False))
        self.assertEqual(self.ends([('a', 'rm-m-wall', [(60, 40), (60, 60), (80, 60), (60, 40)])])['a'], (False, False))
        self.assertEqual(self.ends([('a', 'rm-m-detail', [(60, 40), (60, 60)])])['a'], (False, False))

    def test_an_opening_in_a_built_wall(self):
        """Both sides of a door keep their width; a gap in a natural wall tapers; a wide gap is no door."""
        gap = lambda cls, w: self.ends([('a', cls, [(40, 70), (100, 70)]), ('b', cls, [(100 + w, 70), (160 + w, 70)])])
        self.assertEqual(gap('rm-m-wall_built', 5), {'a': (True, False), 'b': (False, True)})
        self.assertEqual(gap('rm-m-wall', 5), {'a': (True, True), 'b': (True, True)})
        self.assertEqual(gap('rm-m-wall_built', 40), {'a': (True, True), 'b': (True, True)})

    def test_a_door_in_a_corner(self):
        """234: one wall points at the opening, the other runs past it; or both run side by side, or splay. Both sides
        keep their width, one line round a room with a door too; a short stub in the open has two points."""
        w = 'rm-m-wall_built'
        for b, far in (([(106, 72), (106, 110)], 'corner'), ([(40, 78), (100, 78)], 'side by side'), ([(40, 82), (100, 82)], '231, 12 yalm wide'), ([(109, 78), (150, 110)], 'splayed'),
                       ([(115, 72), (115, 110)], 'a wide gate one of them faces')):
            got = self.ends([('a', w, [(40, 70), (100, 70)]), ('b', w, b)])
            near = 0 if b[0][0] >= 100 else 1
            self.assertEqual((got['a'][1], got['b'][near]), (False, False), far)
            self.assertEqual((got['a'][0], got['b'][1 - near]), (True, True) if near == 0 else (False, False), far)
        self.assertEqual(self.ends([('a', w, [(60, 40), (40, 40), (40, 80), (90, 80), (90, 40), (66, 46)])])['a'], (False, False))
        self.assertEqual(self.ends([('a', w, [(60, 40), (66, 40)])])['a'], (True, True))
        self.assertEqual(self.ends([('a', w, [(40, 70), (100, 70)]), ('b', 'rm-m-wall', [(106, 72), (106, 110)])])['b'], (True, True))

    def test_a_ledge_with_a_line_at_its_side(self):
        """230 F037, 102 F001: the end of a ledge beside a stair or a wall that only runs along it tapers; a line it points at keeps
        it wide, and so does any line for a wall of a building."""
        w, along, ahead = 'rm-m-wall_built', LineString([(80, 74), (130, 74)]), LineString([(104, 60), (104, 80)])
        for name, other, want in (('ledge-1', along, True), ('ledge-1', ahead, False), ('wall-1', along, False)):
            self.assertEqual(self.ends([(name, w, [(40, 70), (100, 70)])], [other])[name][1], want, (name, other))

    def test_a_wall_beside_another(self):
        """172, 43/1: a canal's wall and the bank beside it end together, and the wall tapers. Not where the bank only begins there,
        nor beside another wall: the two sides of a narrow mouth keep their width both (5/0)."""
        for cls, other, want in (('water_edge', [(40, 71.2), (100, 71.2)], True), ('water_edge', [(40, 70.3), (100, 70.3)], True),
                                 ('water_edge', [(100, 71.2), (160, 71.2)], False), ('wall', [(40, 71.2), (100, 71.2)], False)):
            got = self.ends([('a', 'rm-m-wall', [(40, 70), (100, 70)]), ('b', f'rm-m-{cls}', other)])
            self.assertEqual(got['a'][1], want, (cls, other))

    def test_a_short_piece_that_goes_on(self):
        """102: the last 2 map units of a ledge are a line of their own. Their point is that of the whole ledge."""
        got = self.ends([('a', 'rm-m-wall', [(40, 70), (100, 70)]), ('ledge-b', 'rm-m-wall', [(100, 70), (102, 70)])])
        self.assertEqual(got, {'a': (True, False), 'ledge-b': (False, 62.0)})
        self.assertEqual(self.ends([('a', 'rm-m-wall', [(40, 70), (100, 70)]), ('b', 'rm-m-wall', [(100, 70), (102, 70)])])['b'], (False, True))
        _, (tip,) = draw.tapered(LineString([(100, 70), (102, 70)]), TOKENS, 'wall_built', (False, 20.0))       # a short built one
        xs = [float(p.split(',')[0]) for p in re.findall(r'[-\d.]+,[-\d.]+', tip)]
        self.assertAlmostEqual(max(xs) - min(xs), 2, delta=0.01)
        self.assertAlmostEqual(draw.taper_length(TOKENS, 2.0, 62.0), 2.0)
        self.assertAlmostEqual(draw.taper_length(TOKENS, 2.0), 2 / 3)

    def test_a_wall_that_runs_on_as_a_kerb(self):
        """231: a line it can meet, not the other side of an opening."""
        wall = [('a', 'rm-m-wall_built', [(40, 70), (100, 70)])]
        self.assertEqual(self.ends(wall, beside=[LineString([(100, 70), (150, 70)])])['a'], (True, False))
        self.assertEqual(self.ends(wall, beside=[LineString([(110, 60), (110, 80)])])['a'], (True, True))
        self.assertEqual(self.ends(wall, [LineString([(106, 60), (106, 80)])])['a'], (True, False))

    def test_a_far_line_is_no_door(self):
        """W-10 (61/0, 184/2): the end of a wall on natural ground that points at a far line tapers. On laid floor it is a gate or a stair (234)."""
        wall, far = [('a', 'rm-m-wall_built', [(40, 70), (100, 70)])], [LineString([(114, 60), (114, 80)])]
        self.assertEqual(self.ends(wall, far, wild=self.FLOOR)['a'], (True, True))
        self.assertEqual(self.ends(wall, far)['a'], (True, False))

    def test_the_walls_of_a_ruin(self):
        """18/0, 20/0, 22/0: short pieces that stand free on the floor taper, though others end 12 yalm away."""
        w = 'rm-m-wall_built'
        ruin = [('a', w, [(60, 70), (80, 70)]), ('b', w, [(92, 70), (110, 70)])]
        self.assertEqual(self.ends(ruin, wild=self.FLOOR), {'a': (True, True), 'b': (True, True)})
        self.assertEqual(self.ends(ruin), {'a': (True, False), 'b': (False, True)})
        self.assertEqual(self.ends([ruin[0], ('b', w, [(85, 70), (110, 70)])], wild=self.FLOOR), {'a': (True, False), 'b': (False, True)})     # a door

    def test_a_built_wall_at_an_exit(self):
        got = self.ends([('a', 'rm-m-wall_built', [(200, 60), (220, 60)]), ('n', 'rm-m-wall', [(200, 90), (220, 90)])])
        self.assertEqual(got, {'a': (True, False), 'n': (True, True)})

    def test_both_classes_come_to_a_point(self):
        ln = LineString([(0, 0), (40, 0)])
        d = draw.wobble_d(list(ln.coords), TOKENS, '1.0', taper=(False, True))
        natural = shapely.Polygon(SR.element_rings(compose.fragment(f'<path d="{d}"/>')[0])[0][0]).buffer(0)
        wide = lambda g, x: g.intersection(box(x, -5, x + 0.2, 5)).area / 0.2
        self.assertGreater(wide(natural, 20), 0.45)
        self.assertGreater(wide(natural, 1), 0.45)
        self.assertLess(wide(natural, 39.7), 0.35)
        middle, tips = draw.tapered(ln, TOKENS, 'wall_built', (True, True))
        self.assertEqual(len(tips), 2)
        far = TOKENS['taper']['length_px'] / PX
        self.assertEqual([round(v, 2) for v in SR.lines_of(SR.element_rings(compose.fragment(f'<path d="{middle}"/>')[0]))[0].bounds],
                         [far - 0.05, 0, 40 - far + 0.05, 0])      # a little under the tips: no seam
        for tip in tips:
            g = shapely.Polygon(SR.element_rings(compose.fragment(f'<path d="{tip}"/>')[0])[0][0]).buffer(0)
            self.assertAlmostEqual(g.bounds[2] - g.bounds[0], far, delta=0.1)

    def test_a_short_wall_is_no_spindle(self):
        """W-10 (Spalose, 2026-12-28), 18/0, 101/0: a short ruin narrows over a quarter of its length, to half its width."""
        half = TOKENS['strokes']['wall_built']['width_px'] / 2 / PX
        shape = lambda tip: shapely.Polygon(SR.element_rings(compose.fragment(f'<path d="{tip}"/>')[0])[0][0]).bounds
        wide = lambda tip, x: [abs(float(q)) for p, q in re.findall(r'([-\d.]+),([-\d.]+)', tip) if abs(float(p) - x) < 0.01]
        for stroke, length, far, end in (('wall_built', 12, 3, half / 2), ('wall_built', 40, 7, 0.1), ('wall', 12, 4, 0.1)):
            middle, tips = draw.tapered(LineString([(0, 0), (length, 0)]), TOKENS, stroke, (True, False))
            x0, _, x1, _ = shape(tips[0])
            self.assertAlmostEqual(x1 - x0, far, delta=0.01)
            self.assertAlmostEqual(max(wide(tips[0], 0)), end, delta=0.01, msg=(stroke, length))
            self.assertAlmostEqual(max(wide(tips[0], far)), half, delta=0.01)

    def test_no_step_where_the_taper_begins(self):
        """18/0, 101/0: the cap of the line's middle stood out over the narrowing tip on both sides."""
        from tools.mapgen import joints
        for stroke, far_end in (('wall_built', 'square'), ('wall', 'round')):
            for taper in ((True, True), (True, False)):
                ln = joints.Line('a', [(0, 0), (40, 0)], stroke, TOKENS, taper=taper)
                d, style, fill, _ = compose.straight([ln], TOKENS)
                self.assertEqual(style, 'stroke-linecap:butt')
                ends = [float(p.split(',')[0]) for p in re.findall(r'[ML]([-\d.,]+)', d)]
                self.assertEqual(max(ends) > 40, taper == (True, False) and far_end == 'square')      # the other end keeps its own
                self.assertEqual(' a' in fill, taper == (True, False) and far_end == 'round')


class Composed(unittest.TestCase):
    def test_a_wall_meets_the_decorator_s_lines_not_its_roads_or_symbols(self):
        d = 'M118,70 L122,70 L122,90 L118,90 Z'
        for what, tapers in ((f'<path id="k" class="rm-m-decoration" d="{d}"/>', False), (f'<path id="k" class="rm-f-road" d="{d}"/>', True),
                             ('<use id="k" href="#rm-tree" x="116" y="70" width="8" height="10"/>', True)):
            with TempRepo() as repo:
                b = repo.bundle(HEAD + f'<g id="floor-L0">{FLOOR}</g><g id="walls">{RING}<path id="spur" class="rm-m-wall_built" '
                                'd="M120,20 L120,70"/></g></svg>', {0: street(lambda x, y: np.zeros(x.shape))},
                                HEAD + f'<g id="water"/><g id="landmarks"/><g id="decorations">{what}</g></svg>')
                root = parse(compose.build(b, repo.root))
                self.assertEqual(b.read_json('compose', 'compose.json')['tapered_ends'], tapers, what)

    def test_a_tapered_wall_keeps_its_name(self):
        with TempRepo() as repo:
            b = repo.bundle(HEAD + f'<g id="floor-L0">{FLOOR}</g><g id="walls">{RING}<path id="spur" data-name="Spur" '
                            'class="rm-m-wall_built" d="M120,20 L120,70"/></g></svg>', {0: street(lambda x, y: np.zeros(x.shape))})
            repo.settings(hidden=['spur'])
            root = parse(compose.build(b, repo.root))
            spur = by_id(root, 'spur')
            self.assertEqual((spur.get('data-name'), spur.get('display')), ('Spur', 'none'))      # all of it is hidden at once
            self.assertEqual({c.get('class') for c in spur}, {'rm-m-wall_built', 'rm-f-ink'})
            self.assertEqual(b.read_json('compose', 'compose.json')['tapered_ends'], 1)

    def test_no_shadow_of_a_drop_on_a_road(self):
        """117, L-05: a road stays the lightest shade where it is, at the foot of a ledge too; beside it the shadow stays."""
        lay = lambda y: decor('').replace('<g id="decorations"/>', '<g id="decorations"><path id="road" class="rm-f-road" '
                                          f'd="M100,{y} L140,{y} L140,{y + 6} L100,{y + 6} Z"/></g>')
        with TempRepo() as repo:
            dark = {}
            for name, dec in (('none', None), ('road', lay(71))):
                b = repo.bundle(FIELD, {0: street(lambda x, y: np.where(y < 70, 6.0, 0.0))}, decor=dec)
                root = parse(compose.build(b, repo.root))
                image = by_id(root, 'rm-drops').find(f'{{{compose.NS["svg"]}}}image')
                dark[name] = [grey_at(image, *p) for p in ((120, 73), (60, 73), (141, 73))]
            self.assertGreater(dark['none'][0], 60)
            self.assertLess(dark['road'][0], 3)
            self.assertEqual(dark['road'][1], dark['none'][1])
            self.assertGreater(dark['road'][2], dark['none'][2] * 0.7)

    def test_a_road_in_the_open_has_a_soft_edge(self):
        road = decor('').replace('<g id="decorations"/>', '<g id="decorations"><path id="road" class="rm-f-floor_built" '
                                 'd="M20,90 L220,90 L220,96 L20,96 Z"/></g>')
        for theme, soft in (('field', True), ('town', False)):
            with TempRepo() as repo:
                b = repo.bundle(FIELD, {0: street(lambda x, y: np.zeros(x.shape))}, decor=road, theme=theme)
                root = parse(compose.build(b, repo.root))
                self.assertEqual(by_id(root, 'road').get('filter'), 'url(#rm-road-0)' if soft else None)
                self.assertEqual(by_id(root, 'rm-road-0') is not None, soft)


if __name__ == '__main__':
    unittest.main()
