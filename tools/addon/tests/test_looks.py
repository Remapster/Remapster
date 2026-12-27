"""The looks of the maps in the addon's theme are the colours that mapgen draws them in."""
import json
import os
import tomllib
import unittest

from tools.mapgen import colour_names, paper

REPO = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
THEME = os.path.join(REPO, 'addons/remapster2/themes/paper/paper')
# These are the addon's own, and no map has them.
OWN = {'ruler', 'on-ruler', 'bar-dark', 'bar-light', 'cone', 'cone-edge', 'name', 'name-water'}

# Mapgen has one colour for both.
SAME = {'stairs': 'wall', 'water-edge': 'wall', 'trail': 'drawing'}


def look(name):
    with open(os.path.join(THEME, name), 'rb') as fh:
        return tomllib.load(fh)['colours']


class Looks(unittest.TestCase):
    def test_each_colour_is_the_one_of_the_maps(self):
        with open(os.path.join(REPO, 'assets/style/tokens.json'), encoding='utf-8') as fh:
            tokens = json.load(fh)
        themes, normal = paper.themes(tokens), look('map.toml')
        for theme in themes:
            of = colour_names.Colours(tokens, theme).of
            has = normal if theme == 'default' else {**normal, **look(f'map-{theme}.toml')}
            for name, colour in of.items():
                if name not in ('white', 'grid'):         # the grid of a map is multiplied over its paper
                    self.assertEqual(has[name.replace('_', '-')], '#%02x%02x%02x' % tuple(int(v) for v in colour), (theme, name))
            self.assertEqual({k: has[k] for k in SAME}, {k: has[of_both] for k, of_both in SAME.items()}, theme)
            self.assertEqual({k.replace('-', '_') for k in set(has) - OWN - set(SAME)}, set(of) - {'white'})
        files = {f for f in os.listdir(THEME) if f.startswith('map')}
        self.assertEqual(files, {'map.toml', *(f'map-{t}.toml' for t in themes if t != 'default')})


if __name__ == '__main__':
    unittest.main()
