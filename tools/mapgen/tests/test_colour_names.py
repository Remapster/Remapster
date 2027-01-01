"""The names of the colours in the addon's maps (colour_names.py)."""
import json
import os
import re
import unittest

import numpy as np
from lxml import etree

from tools.mapgen import colour_names as N, paper as P

REPO = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
SVG = 'xmlns="http://www.w3.org/2000/svg"'
with open(os.path.join(REPO, 'assets/style/tokens.json'), encoding='utf-8') as fh:
    TOKENS = json.load(fh)


def value(colours, name):
    """What a theme makes of a name."""
    first, *rest = name.split('-')
    c = colours.of[first]
    for key, n in zip(rest[::2], rest[1::2]):
        c = c + ((c * colours.of[key] / 255 if key == 'shadow' else colours.of[key]) - c) * int(n) / 100
    return c


def named(body, theme='default', css=''):
    root = etree.fromstring(f'<svg {SVG} viewBox="0 0 512 512"><style>{css}</style>{body}</svg>')
    left = N.name(root, TOKENS, theme)
    return root, left


class ColourNames(unittest.TestCase):
    def test_a_mix_is_the_colour_that_is_drawn(self):
        for theme in P.themes(TOKENS):
            colours = N.Colours(TOKENS, theme)
            floor, edge, light = (colours.of[k] for k in ('ground', 'ground_edge', 'light'))
            for e, w in ((0.3, 0), (0.8, 0), (0, 0.2), (0.6, 0.12)):
                c = floor + (edge - floor) * e
                text = '#%02x%02x%02x' % tuple(int(v) for v in np.round(c + (light - c) * w))
                name = colours.mixed(text, ('ground', 'floor', 'road', 'paper'), (('ground_edge',), ('light', 'shadow')))
                self.assertLess(np.abs(value(colours, name) - P.rgb(text) * 255).max(), N.FAR, (theme, text, name))

    def test_a_colour_of_the_style_that_is_a_mix_has_its_value(self):
        colours = N.Colours(TOKENS, 'default')
        for name, mix in N.MIXES.items():
            self.assertLessEqual(np.abs(value(colours, mix) - P.rgb(TOKENS['palette'][name]['value']) * 255).max(), 0.5, name)
        root, left = named('<path class="rm-f-mesh"/>', css='.rm-f-mesh{fill:#dfc796}')
        self.assertEqual((root[1].get('class'), left), ('rm-f-mesh fill-road-rock-50', set()))

    def test_what_is_far_from_every_mix_has_no_name(self):
        self.assertIsNone(N.Colours(TOKENS, 'default').mixed('#2040ff', ('ground',), (('ground_edge',), ('light', 'shadow'))))

    def test_the_layer_and_the_class_say_what_it_is(self):
        css = '.rm-m-stair{fill:none;stroke:#432206}.rm-f-ink{fill:#432206}.rm-m-wall{fill:none;stroke:#432206}.rm-f-paper{fill:#edd08e}'
        root, left = named('<g id="steps.gen"><path class="rm-m-stair"/><path class="rm-f-ink"/></g><g id="walls.gen"><path class="rm-f-ink"/>'
                           '<path class="rm-f-paper rm-m-wall"/><g fill="#7e522e"><path/></g><path fill="#010203"/></g>', css=css)
        self.assertEqual([e.get('class') for e in root.iter('{*}path', '{*}g')][1:], [
            'rm-m-stair stroke-stairs', 'rm-f-ink fill-stairs', None, 'rm-f-ink fill-wall', 'rm-f-paper rm-m-wall fill-paper stroke-wall', 'fill-drawing', None, None])
        self.assertEqual(left, {('walls.gen', '#010203')})

    def test_a_way_past_an_exit_has_the_name_of_the_floor_there(self):
        """The colours of a road and of the ground in a shade are nearly the same, and in the first two ways the very same."""
        css = '.rm-f-floor_field{fill:#eac883}.rm-f-floor_built{fill:#f1daa4}.rm-f-paper{fill:#edd08e}'
        way = lambda n, x: (f'<g id="context.shade.{n}.vec"><g transform="scale(0.01)"><path fill="#eccd8e" d="M{x}00 2000l1000 0 0 400-1000 0z"/>'
                            f'<path fill="#e9c887" d="M{x}00 2400l1000 0 0 100-1000 0z"/></g></g>')
        body = ('<g id="terrain.gen.walkable-L0"><path class="rm-f-floor_field" d="M0 0H99V19H0Z"/><path class="rm-f-floor_built" d="M100 0H200V19H100Z"/>'
                '<path class="rm-f-paper" d="M45 0H52V19H45Z"/></g><g id="terrain.gen.roads"><g id="r.vec" fill="#f5e1b1"><g transform="scale(0.01)">'
                '<path d="M7000 0l1000 0 0 1900-1000 0z"/></g></g></g>')
        root, left = named(f'{body}<g id="terrain.gen.context">{way(0, 40)}{way(1, 140)}{way(2, 70)}{way(3, 400)}</g>', css=css)
        shades = [re.sub(r'\d+', 'N', p.get('class')) for g in root.iter('{*}g') if 'context.shade' in (g.get('id') or '') for p in g.iter('{*}path')]
        self.assertEqual(left, set())
        for n, start in enumerate(('ground', 'floor', 'ground', 'ground')):
            self.assertTrue(all(s.startswith(f'fill-{start}') for s in shades[2 * n:2 * n + 2]), shades)
        self.assertFalse(any('road' in s for s in shades[:4] + shades[6:]), shades)

    def test_what_a_mask_or_an_editor_has_keeps_its_colour(self):
        root, left = named('<mask id="m"><path fill="#ffffff"/></mask><g id="walls.art"><path fill="#432206"/></g>')
        self.assertEqual(([e.get('class') for e in root.iter('{*}path')], left), ([None, None], set()))

    def test_the_wave_of_a_portal_keeps_its_colour(self):
        """Its colour says which portal it is. Its edge goes with the walls."""
        css = '.rm-f-ink{fill:#432206}.rm-f-wave_red{fill:#c2604c}'
        root, left = named('<g id="rm-wave-red"><path class="rm-f-ink"/><path class="rm-f-wave_red"/></g>', css=css)
        self.assertEqual(([e.get('class') for e in root.iter('{*}path')], left), (['rm-f-ink fill-wall', 'rm-f-wave_red'], set()))

    def test_a_name_has_the_colour_of_its_exit(self):
        """The name of a way home is violet, that of another map is as the arrow, and the rest are names."""
        for theme in P.themes(TOKENS):
            of = N.Colours(TOKENS, theme).of
            hexed = lambda key: '#%02x%02x%02x' % tuple(int(v) for v in of[key])
            made = [{'class': f'rm-mt-{kind}', 'style': {'fill': fill}} for kind, fill in
                    (('exit', hexed('way_home')), ('exit', hexed('way_out')), ('exit_city', '#010203'), ('sea', '#010203'), ('area', hexed('way_out')))]
            N.name_labels(made, TOKENS, theme)
            self.assertEqual([m['colour'] for m in made], ['way_home', 'way_out', 'way_out', 'name_water', 'name'], theme)

    def test_the_paper_round_a_tree_goes_with_it(self):
        """Two trees side by side share a piece; the third stands with a tower, which stays."""
        use = lambda kind, x: f'<use href="#rm-{kind}" x="{x}" y="10" width="8" height="8"/>'
        ring = lambda x, wide=120: f'M{x} 80l{wide} 0 0 120-{wide} 0z'
        hole = 'M110 90l20 0 0 20-20 0z'
        root, _ = named(f'<g id="halo.vec" fill="#edd08e"><g transform="scale(0.1)"><path fill-rule="evenodd" d="{ring(80)}{ring(1000, 300)}{ring(2000, 300)}{hole}"/></g></g>'
                        + use('tree', 10) + use('wood-canopy-1m', 102) + use('rock', 115) + use('tree', 202) + use('tower', 215))
        paths = {p.get('class'): p.get('d') for p in root.iter('{*}path')}
        self.assertEqual(paths, {'is-tree': ring(80) + hole, 'is-rock-tree': ring(1000, 300), None: ring(2000, 300)})
        self.assertEqual([u.get('class') for u in root.iter('{*}use')], ['is-tree', 'is-tree', 'is-rock', 'is-tree', None])


if __name__ == '__main__':
    unittest.main()
