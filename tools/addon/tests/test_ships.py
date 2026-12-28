"""The addon's pictures of ships are the stencils of the maps (ships.py)."""
import os
import re
import unittest

from lxml import etree

from tools.addon import ships


class ShipTests(unittest.TestCase):
    def test_the_colours_have_the_names_that_themes_change(self):
        made = ships.pictures()
        self.assertEqual(set(made), {'ship-airship', 'ship-ferry', 'ship-manaclipper'})
        for name, svg in made.items():
            self.assertNotIn('rm-', svg, name)
            box = [float(v) for v in etree.fromstring(svg).get('viewBox').split()]
            self.assertEqual((box[:2], box[2]), ([0, 0], box[3]), name)            # square, its middle where the game has the ship
            self.assertLessEqual(set(re.findall(r'(?:fill|stroke)-(?!width|line)\w+', svg)), {'fill-paper', 'fill-wall', 'stroke-wall', 'stroke-drawing'}, name)

    def test_the_theme_has_them_as_the_stencils_are(self):
        """The pictures come with the ships of the addon; until it has them there is nothing to compare."""
        for name, svg in ships.pictures().items():
            path = os.path.join(ships.REPO, ships.ICONS, f'{name}.svg')
            if os.path.exists(path):
                with open(path, encoding='utf-8') as fh:
                    self.assertEqual(fh.read(), svg, f'{name}: python -m tools.addon.ships')


if __name__ == '__main__':
    unittest.main()
