"""No seam at an exit, and the lighter lines under the walls (passage.py); arrow heads by length, and dashes."""
import io
import os
import subprocess
import unittest

import numpy as np
import shapely
from lxml import etree
from PIL import Image
from shapely.geometry import LineString, box

from tools.mapgen import compose, draw as D, passage as P
from tools.mapgen.ximap_repo import maker_of
from tools.mapgen.tests.test_compose import HAVE_RSVG, HEAD, TOKENS, TempRepo, by_id, decor, parse, street

FIELD = '<path id="floor.street" class="rm-f-floor_field" d="M20,20 L220,20 L220,120 L20,120 Z"/>'
SIDES = '<path id="wall.out" class="rm-m-wall" d="M220,60 L220,20 L20,20 L20,120 L220,120 L220,80"/>'
WAY = '<g id="context"><path class="rm-f-floor_field" d="M220,60 L300,60 L300,80 L220,80 Z"/></g>'
OPEN = f'{HEAD}<g id="floor-L0">{FIELD}</g>{WAY}<g id="walls">{SIDES}</g></svg>'


@unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
class PassageTests(unittest.TestCase):
    def setUp(self):
        self.repo = self.enterContext(TempRepo())

    def map(self, drawing=OPEN, things='', landmarks='', heights=lambda x, y: 0 * x, theme='field'):
        dec = decor('').replace('<g id="decorations"/>', f'<g id="decorations">{things}</g>')
        b = self.repo.bundle(drawing, {0: street(heights)}, dec.replace('<g id="landmarks"/>', f'<g id="landmarks">{landmarks}</g>'), theme=theme)
        root = parse(compose.build(b, self.repo.root))
        png = subprocess.run(['rsvg-convert', '-w', '2048', '-h', '2048', os.path.join(b.zone, 'map.svg')], stdout=subprocess.PIPE, check=True).stdout
        return root, np.asarray(Image.open(io.BytesIO(png)).convert('L')).astype(int)

    def across(self, im, y):
        """The greatest step between neighbouring pixels along the way, from the floor over the seam at u = 220."""
        k = 4
        line = im[int(y * k), int(214 * k):int(228 * k)]
        return np.abs(np.diff(line)).max()

    def test_the_floor_runs_on_past_an_exit_without_a_seam(self):
        """E-02: its colour, its darker edge, its tone and a road, each fading out with the way."""
        road = '<path id="road" class="rm-f-road" d="M120,66 L220,66 L220,74 L120,74 Z"/>'
        slope = lambda x, y: (x - 20) / 10.0
        for name, args in (('plain', {}), ('road', {'things': road}), ('higher', {'heights': slope})):
            root, im = self.map(**args)
            self.assertIsNotNone(by_id(root, 'context.shade.0'), name)
            for y in (62.5, 64, 70, 76):
                self.assertLessEqual(self.across(im, y), 3, (name, y))
        k = 4
        self.assertAlmostEqual(im[int(70 * k), int(299 * k)], im[int(200 * k), int(408 * k)], delta=2)       # nothing at its end

    def test_no_darker_band_on_the_seam(self):
        """208/4, 161/2, 160/1: the picture of the way has the floor's shades in it, and they are not laid over it again."""
        _, im = self.map(heights=lambda x, y: (20 - x) / 200 * 80, theme='dungeon')
        line = im[70 * 4, 214 * 4:228 * 4]
        self.assertLess(line.max(), im[70 * 4, 60 * 4] - 5)                # low ground, darker than the rest
        self.assertGreaterEqual(line[20:28].min(), min(line[:16].min(), line[32:].min()) - 1)

    def test_the_light_border_of_a_red_arrow_takes_nothing_from_a_line(self):
        """L-06, E-09 (68/2, 195/16): the walls and the ledge beside it keep their ink, the ground gets the light, the red stays on top."""
        ledge = SIDES + '<path id="ledge" class="rm-m-wall_built" d="M120,20 L120,120"/>'
        arrow = '<g transform="translate(4 0)" opacity="0.99"><use id="arrow" href="#rm-one-way" x="105" y="65" width="28" height="10"/></g>'
        _, bare = self.map(OPEN.replace(SIDES, ledge))
        root, im = self.map(OPEN.replace(SIDES, ledge), arrow)
        self.assertEqual([g.get('id') for g in by_id(root, 'steps.gen')][:2], ['steps.gen.ways', 'steps.gen.light'])
        self.assertEqual(self.arrows(root, 'steps.gen.light'), ['#rm-one-way.light'])
        self.assertEqual(self.arrows(root, 'decorations.gen'), ['#rm-one-way'])
        line = lambda a, y: a[int(y * 4), 478:482].min()
        for y in (66.5, 73):                      # just beside the shaft
            self.assertLessEqual(abs(line(im, y) - line(bare, y)), 1, y)
        self.assertGreater((im - bare)[240:320, 420:476].max(), 5)         # the ground beside the red gets the light

    def test_a_hidden_arrow_has_no_light(self):
        self.repo.settings(hidden=['arrow'])
        root, _ = self.map(things='<use id="arrow" href="#rm-one-way" x="105" y="65" width="28" height="10"/>')
        self.assertIsNone(by_id(root, 'steps.gen.light'))

    @staticmethod
    def arrows(root, i):
        return [e.get('href') for e in by_id(root, i).iter() if (e.get('href') or '').startswith('#rm-one-way')]

    def test_pale_lines_that_meet_have_one_tone(self):
        """257: they are one group at that opacity, a dashed line, whose group carries it, too, and what has another one stays."""
        box = etree.fromstring('<g><path id="a" opacity="0.5" d="M0,0 L9,0"/><g id="b" opacity="0.5"><path d="M9,0 L9,4"/><path d="M9,5 L9,9"/></g>'
                               '<path id="c" opacity="0.4" d="M0,0 L0,9"/><g id="d" opacity="0.5"><path opacity="0.5" d="M0,9 L9,9"/></g></g>'
                               .replace('<g>', '<g xmlns="http://www.w3.org/2000/svg">', 1))
        P.one_tone(box, '0.5')
        self.assertEqual([(g.get('opacity'), [e.get('id') for e in g]) for g in box if not g.get('id')], [('0.5', ['a', 'b'])])
        self.assertEqual({e.get('opacity') for e in box[0].iter() if e is not box[0]}, {None})
        self.assertEqual([e.get('id') for e in box[1:]], ['c', 'd'])

    def test_lighter_lines_lie_under_the_walls(self):
        """W-04: whoever drew them; what lies on a building's gold stays there, its outline on top."""
        fine = ('<path id="fine" class="rm-m-detail" d="M100,10 L100,30"/><path id="tunnel" class="rm-m-trail" d="M60,110 L60,130"/>'
                '<path id="red" class="rm-m-decoration rm-c-one_way" d="M140,10 L140,30"/><g opacity="0.5"><path id="faint" class="rm-m-decoration" d="M80,110 L80,130"/></g>')
        house = ('<path id="house" class="rm-f-building rm-m-building" d="M150,60 L190,60 L190,90 L150,90 Z"/>'
                 '<path id="roof" class="rm-m-detail" d="M150,70 L190,70"/><path id="half" class="rm-m-detail" d="M170,80 L200,80"/>')
        root, im = self.map(things=fine, landmarks=house)
        layers = [g.get('id') for g in root if compose.is_layer(g)]
        self.assertEqual(layers.index('walls'), layers.index('steps') + 1)
        self.assertEqual([g.get('id') for g in by_id(root, 'walls.gen')][:2], ['walls.gen.thin', 'walls.gen.hidden'])
        under = lambda i: any(a.get('id') == 'walls.gen.thin' for a in by_id(root, i).iterancestors())
        self.assertEqual([i for i in ('fine', 'tunnel', 'red', 'faint', 'roof', 'half') if under(i)], ['fine', 'tunnel', 'faint', 'half'])
        self.assertEqual(by_id(root, 'faint').getparent().get('opacity'), '0.5')
        self.assertEqual([maker_of(g.get('id')) for g in by_id(root, 'walls.gen.thin')], ['decorator', 'decorator'])
        k = 4
        at = lambda u, v: im[int(v * k), int(u * k)]
        for u, v in ((100, 20), (80, 120), (60, 120), (150, 70), (190, 70), (190, 80)):
            around = im[int(v * k) - 2:int(v * k) + 3, int(u * k) - 2:int(u * k) + 3]
            around = around[1:-1] if v in (20, 120) else around[2]     # across the wall
            self.assertLess(around.min(), 80, (u, v))                 # ink; the thin lines are 94 and lighter
        gold = at(160, 65)
        self.assertLess(at(170, 70), gold - 30)
        self.assertLess(at(180, 80), gold - 30)                      # the part on the gold is still seen
        self.assertLess(at(196, 80), at(196, 85) - 30)               # and the one beside it

    def test_the_edge_of_a_fill(self):
        """W-04: it goes on over a wall that runs in under the fill, and lies under one that only touches it; the dashed side of
        a covered way lies under both."""
        shape = lambda i, cls, y: f'<path id="{i}" class="rm-f-paper {cls}" d="M{100 if i != "side" else 60},{y} l20,0 l0,20 l-20,0 Z"/>'
        band = '<path class="rm-f-paper" d="M140,110 L160,110 L160,130 L140,130 Z"/><path id="dashed" class="rm-m-trail" d="M140,110 L140,130"/>'
        root, _ = self.map(things=shape('over', 'rm-m-decoration', 110) + shape('side', 'rm-m-decoration', 120.3) + band)
        self.assertEqual([any(e.get('clip-path') for e in by_id(root, i).iter()) for i in ('over', 'side', 'dashed')], [False, True, True])

    def test_nothing_hidden_comes_back(self):
        house = ('<path id="house" class="rm-f-building rm-m-building" d="M150,60 L190,60 L190,90 L150,90 Z"/>'
                 '<path id="roof" class="rm-m-detail" d="M150,70 L190,70"/>')
        self.repo.settings(hidden=['house', 'fence'])
        root, im = self.map(landmarks=house, things='<g id="fence"><path class="rm-m-detail" d="M100,60 L110,60"/></g>')
        self.assertGreater(im[240 - 2:240 + 3, 420].min(), 150)
        k = 4
        self.assertGreater(im[int(80 * k), int(150 * k)], im[int(20 * k), int(120 * k)] + 60)


class CarryOnTests(unittest.TestCase):
    """A way east out of a floor, its seam at x = 100, y 100 to 110."""
    WAY = box(99.5, 100, 130, 110)

    def picture(self, *parts):
        """The floor's picture: white, with these boxes in a grey each."""
        k = P.GRID / 512
        got = np.full((P.GRID, P.GRID, 3), 250, np.uint8)
        for (x0, y0, x1, y1), v in parts:
            got[int(y0 * k):int(y1 * k), int(x0 * k):int(x1 * k)] = v
        return got

    def colours(self, floor, picture, walls=(), way=WAY):
        lines = shapely.union_all([LineString(w) for w in walls]).buffer(P.NEAR) if walls else None
        win, rgb, on = P.colours(way, floor, 2.0, [picture], np.zeros((P.GRID, P.GRID)), lines)
        k = P.GRID / 512
        def at(x, y):
            r, c = int(y * k) - win[0], int(x * k) - win[1]
            self.assertTrue(on[r, c])
            return float(rgb[r, c].mean())
        return at

    def test_a_hall_behind_the_wall_lends_the_way_no_tone(self):
        """242/0, 242/103: the stairs run along the wall of a hall 26 yalm below. At their cut they had the hall's grey."""
        floor = box(60, 100, 100, 110).union(box(60, 110, 140, 150))
        picture = self.picture(((60, 110, 140, 150), 90))
        wall = [(60, 110), (140, 110)]
        at = self.colours(floor, picture, [wall])
        for x in (104, 115, 128):
            for y in (101, 105, 109):
                self.assertAlmostEqual(at(x, y), 250, delta=3, msg=(x, y))

    def test_a_way_with_walls_all_round_takes_the_floor_s_shade_as_before(self):
        """A seam with a wall drawn across it: better the floor's shade than none."""
        floor = box(60, 100, 100, 110)
        at = self.colours(floor, self.picture(((60, 90, 100, 120), 90)), [[(100, 90), (100, 120)]])
        self.assertAlmostEqual(at(115, 105), 90, delta=3)

    def test_the_shade_along_a_wall_runs_straight_on(self):
        """242/102: the far edge of the way counted as part of its sides, and the shade along the wall slanted away from it."""
        floor = box(60, 100, 100, 110)
        at = self.colours(floor, self.picture(((60, 100, 100, 103), 90)))
        for x in (103, 112, 121, 128):
            self.assertLess(at(x, 101.5), 120, x)
            self.assertGreater(at(x, 105.5), 230, x)

    def test_the_sides_of_a_way_leave_out_its_far_edge(self):
        a, b = P.two_sides(self.WAY, box(60, 90, 100, 120))
        self.assertAlmostEqual(a.length, 30, delta=0.5)
        self.assertAlmostEqual(b.length, 30, delta=0.5)
        self.assertAlmostEqual(a.distance(b), 10, delta=0.1)
        a, b = P.two_sides(box(99.5, 100, 102, 140), box(60, 90, 100, 150))   # wide and short: hardly any sides
        self.assertAlmostEqual(a.distance(b), 0, delta=0.1)
        self.assertIsNone(P.two_sides(self.WAY, box(200, 200, 210, 210)))


class ArrowTests(unittest.TestCase):
    def test_a_short_arrow_has_a_smaller_head(self):
        """E-05, Spalose, eighth round: 75 % up to 52 px, whole from 80 px on, evenly between; shorter ones keep a stub."""
        self.assertEqual([round(D.head_scale(px / 4), 3) for px in (46, 50, 52, 66, 80, 134)], [0.75, 0.75, 0.75, 0.875, 1, 1])
        self.assertAlmostEqual(D.head_scale(4.0), 0.5)

    def test_dashes_get_longer_and_gaps_no_wider(self):
        k = TOKENS['units']['px_per_map_unit']
        for px in np.arange(6, 200, 0.7):
            dash, gap = (v * k for v in compose.fitted_dash(px / k, TOKENS))
            self.assertLessEqual(gap, TOKENS['dashes']['px'][1] + 1e-9, px)
            self.assertLessEqual(dash, 7.01, px)


if __name__ == '__main__':
    unittest.main()
