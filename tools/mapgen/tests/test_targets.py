"""The targets, assets/targets/*.json (targets.py), SPEC 56."""
import json
import os
import tempfile
import unittest
from unittest import mock

from lxml import etree

from tools.mapgen import addon, targets

SVG = 'xmlns="http://www.w3.org/2000/svg"'
MAP = (f'<svg {SVG}><g id="walls"/><g id="grid.letters"/><g id="ornaments.gen"><g id="ornaments.gen.banner"/><g id="title"/><g id="compass"/></g>'
       '<g id="decorations"><use id="ship" data-live="ship"/></g><g id="texture"/></svg>')


class Targets(unittest.TestCase):
    def folder(self, **files):
        """The targets are these files instead."""
        folder = self.enterContext(tempfile.TemporaryDirectory())
        for name, target in files.items():
            with open(os.path.join(folder, f'{name}.json'), 'w', encoding='utf-8') as fh:
                json.dump({'format': 1, 'output': 'addon', 'leave_out': [], 'markers': [], **target}, fh)
        self.enterContext(mock.patch.object(targets, 'FOLDER', folder))

    def test_the_addon_does_without_what_it_draws_itself(self):
        self.assertEqual(set(targets.load('addon')['leave_out']), set(targets.PARTS))

    def test_a_name_that_nobody_knows_stops_it(self):
        self.folder(good={}, odd={'leave_out': ['title', 'titel']}, late={'format': 2})
        self.assertEqual(targets.load('good')['leave_out'], [])
        for name, says in (('wiki', 'no target wiki; there are good, late, odd'), ('../good', 'no target'), ('odd', 'called titel; there are title,'),
                           ('late', 'its format is 2')):
            with self.subTest(name), self.assertRaisesRegex(SystemExit, says):
                targets.load(name)

    def test_each_name_takes_out_its_own_part(self):
        def ids(names):
            root = etree.fromstring(MAP)
            addon.leave_out(root, names)
            return {e.get('id') for e in root.iter() if e.get('id')}
        everything = ids([])
        for name, gone in (('title', 'title'), ('compass', 'compass'), ('banner', 'ornaments.gen.banner'), ('grid-letters', 'grid.letters'),
                           ('paper', 'texture'), ('ships', 'ship')):          # the torn edge: test_edge
            with self.subTest(name):
                self.assertEqual(everything - ids([name]), {gone})


if __name__ == '__main__':
    unittest.main()
