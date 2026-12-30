"""arrowfade.py: a wall line fades in the glow of the red arrow that crosses it, and no other line does (style guide E-09)."""
import json
import math
import os
import unittest

import shapely
from lxml import etree
from shapely.geometry import LineString

from tools.mapgen import arrowfade as AF
from tools.mapgen import svgread as SR
from tools.mapgen import vectors as V

SVG = AF.SVG
RINGS = '<path stroke-width="8" stroke-opacity="0.2" d="{d}"/><path stroke-width="4" stroke-opacity="0.5" d="{d}"/>'
D = 'M27 19 L60 19 L60 23 L27 23 Z M78 21 L54 9 L58 21 L54 33 Z'
STYLE = '<style>.rm-m-wall{fill:none;stroke:#432206;stroke-width:0.75}.rm-m-trail{fill:none;stroke:#7e522e;stroke-width:0.5;stroke-dasharray:1.25 0.75}</style>'


def tokens(strength=0.7):
    return {'red_arrow': {'glow': {'line_fade': strength}}}


def page(lines, rings=RINGS, use='<use href="#rm-one-way.light" x="89" y="94.75" width="28" height="10"/>'):
    """A map with an arrow that points right, its edge at (100, 100), its wings at y 97 and 103."""
    return etree.fromstring(
        f'<svg xmlns="{SVG[1:-1]}" viewBox="0 0 512 512">{STYLE}<defs><symbol id="rm-one-way.light" viewBox="0 0 112 40">'
        f'<g class="rm-glow">{rings.format(d=D)}</g></symbol></defs><g id="steps"><g id="steps.gen"><g id="steps.gen.light">{use}</g></g></g>'
        f'<g id="walls"><g id="walls.gen">{lines}</g></g></svg>')


def line(i, d, cls='rm-m-wall'):
    return f'<path id="{i}" class="{cls}" d="{d}"/>'


class FadeTests(unittest.TestCase):
    def fade(self, lines, strength=0.7, hidden=(), **more):
        root = page(lines, **more)
        n = AF.fade(root, tokens(strength), hidden)
        faded = {e.get('id') for g in root.iter(f'{SVG}g') if 'rm-line-fade' in (g.get('mask') or '') for e in g}
        self.assertEqual(n, len(faded))
        return root, faded

    def test_the_line_it_crosses_fades_and_the_walls_beside_it_do_not(self):
        lines = line('ledge', 'M100,90L100,110') + line('beside', 'M80,105L130,105') + line('wing', 'M80,97.2L130,97.2') + line('far', 'M200,90L200,110')
        root, faded = self.fade(lines)
        self.assertEqual(faded, {'ledge'})
        self.assertEqual(len(root.findall(f'.//{SVG}mask')), 1)
        self.assertEqual([e.get('id') for e in root.iter(f'{SVG}path') if e.get('id')], ['ledge', 'beside', 'wing', 'far'])

    def test_a_slanted_and_a_dashed_line_and_one_drawn_as_a_shape_count(self):
        lines = line('slant', 'M90,96L112,104') + line('dash', 'M98,90L98,110', 'rm-m-trail') + '<path id="ink" fill="#432206" d="M99,90L99.7,90L99.7,110L99,110Z"/>'
        self.assertEqual(self.fade(lines)[1], {'slant', 'dash', 'ink'})

    def test_0_is_off_and_a_hidden_line_or_a_decoration_stays(self):
        ledge = line('ledge', 'M100,90L100,110')
        self.assertEqual(self.fade(ledge, 0)[1], set())
        self.assertEqual(self.fade(ledge, hidden=['ledge'])[1], set())
        self.assertEqual(self.fade(f'<g id="thin.decorations.gen">{ledge}</g>')[1], set())

    def test_a_glow_without_strength_or_width_fades_nothing(self):
        """The arrow has no glow then. One that is only weak fades the line as much as any."""
        ledge = line('ledge', 'M100,90L100,110')
        for width, strength, faded in ((8, 0, set()), (0, 0.5, set()), (8, 0.05, {'ledge'})):
            rings = f'<path stroke-width="{width}" stroke-opacity="{strength}" d="{{d}}"/>'
            root, got = self.fade(ledge, rings=rings)
            self.assertEqual(got, faded, (width, strength))
        self.assertEqual(root.find(f'.//{SVG}symbol[@id="rm-one-way.fade"]//{SVG}path').get('stroke-opacity'), '0.7')

    def test_a_second_stretch_of_the_line_is_clipped_out(self):
        root, _ = self.fade(line('both', 'M100,90L100,110L125,110L125,103.7L102,103.7'))
        clip = root.find(f'.//{SVG}clipPath/{SVG}path')
        self.assertIsNotNone(clip)
        area = SR.area_of(SR.element_rings(clip))
        self.assertTrue(area.contains(shapely.Point(100, 101.5)))
        self.assertFalse(area.intersects(shapely.Point(103, 103.7)))

    def test_where_a_fade_ends_the_glow_has_ended(self):
        """No hard cut: also on a line that runs along beside the head after it was crossed."""
        red = shapely.box(90, 99.5, 110, 100.5)
        ink = LineString([(92, 97), (96, 102), (112, 102)]).buffer(0.4)
        fades, rest = AF.crossed(ink, red, LineString([(90, 100), (110, 100)]), 2)
        self.assertLess(rest.area, AF.REST)
        self.assertAlmostEqual(shapely.symmetric_difference(fades, ink.intersection(red.buffer(2))).area, 0, 2)

    def test_the_fade_has_its_own_strength_and_the_reach_of_the_glow(self):
        rings = [(8, 0.2), (4, 0.5)]
        for strength in (0.4, 1):
            got = AF.fade_strokes(rings, strength)
            self.assertEqual([w for w, _ in got], [8, 4])
            self.assertAlmostEqual(1 - math.prod(1 - o for _, o in got), strength)

    def test_an_arrow_that_is_turned_and_in_a_group_is_found(self):
        use = ('<g transform="translate(10 0)" opacity="0.5"><use href="#rm-one-way.light" x="79" y="94.75" width="28" height="10" '
               'transform="rotate(90 90 100)"/></g>')
        root, faded = self.fade(line('across', 'M90,100L110,100') + line('along', 'M104,90L104,120'), use=use)
        self.assertEqual(faded, {'across'})
        self.assertIsNone(root.find(f'.//{SVG}mask/{SVG}g').get('opacity'))

    def test_the_addons_version_of_a_line_that_also_fades_at_an_exit_keeps_the_mask(self):
        """vectors.cut makes lines of one colour into one shape: not the one an arrow crosses with another."""
        root, _ = self.fade(line('ledge', 'M100,90L100,110') + line('other', 'M120,90L120,110'))
        doc = V.Map(root)
        areas = [shapely.box(90, 104 + k / 4, 130, 112) for k in range(V.FADE)]
        doc.cut([doc.ids['ledge'], doc.ids['other']], areas, True)
        made = {e.get('id'): e.getparent().get('mask') for e in root.iter(f'{SVG}g') if (e.get('id') or '').endswith('.vec')}
        self.assertEqual(made, {'ledge.vec': 'url(#rm-line-fade.1)', 'other.vec': None})

    def test_where_the_editor_fades_the_picture_of_the_lines(self):
        """The same lines as in the map: one crossed, dashed or a shape, and only the stretch that the arrow crosses."""
        m = [[0.25, 0, 89], [0, 0.25, 94.75], [0, 0, 1]]                          # as `use` of page()
        whole, dash = line('w', 'M80,105L130,105'), line('d', 'M100,90L100,110', 'rm-m-trail')
        shape = '<path id="s" fill="#432206" d="M99.7,90L100.4,90L100.4,110L99.7,110Z"/>'
        for lines in (line('ledge', 'M100,90L100,110') + whole, dash + whole, shape + whole, whole + line('wing', 'M80,97.2L130,97.2'),
                      line('both', 'M100,90L100,110L125,110L125,103.7L102,103.7'), line('hung', 'M100,90L100,110').replace('<path', '<path transform="scale(1)"')):
            root = page(lines)
            there = AF.Lines(etree.fromstring(etree.tostring(root)), ['walls']).crossed(D, m, 1)
            AF.fade(root, tokens())
            red, near = AF.laid([AF.SR.area_of(SR.path_rings(D), False)], m)[0], []
            for g in [g for g in root.iter(f'{SVG}g') if g.get('mask')]:
                ink = V.Map(root).shape(g[0])[0]
                clip = root.find(f'.//{SVG}clipPath/{SVG}path')
                near.append(ink if clip is None else ink.intersection(SR.area_of(SR.element_rings(clip))))
            glow = red.buffer(1)
            wanted = shapely.union_all(near).intersection(glow)
            self.assertEqual(there.is_empty, not near, lines)
            self.assertLess(wanted.difference(there).area, 0.01, lines)          # all of it, and a soft edge more
            self.assertLess(there.intersection(glow).difference(wanted.buffer(0.65)).area, 0.01, lines)

    def test_another_line_over_one_that_fades_stays_whole(self):
        m = [[0.25, 0, 89], [0, 0.25, 94.75], [0, 0, 1]]
        got = AF.Lines(page(line('ledge', 'M100,90L100,110') + line('along', 'M100.2,98.6L130,98.6')), ['walls']).crossed(D, m, 1)
        self.assertTrue(got.contains(shapely.Point(100, 101)))
        self.assertFalse(got.intersects(shapely.Point(100.3, 98.6)))

    def test_the_tokens_have_the_value(self):
        repo = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
        with open(os.path.join(repo, 'assets/style/tokens.json'), encoding='utf-8') as f:
            self.assertTrue(0 <= json.load(f)['red_arrow']['glow']['line_fade'] <= 1)


if __name__ == '__main__':
    unittest.main()
