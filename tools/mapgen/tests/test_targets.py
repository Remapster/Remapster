"""The targets, assets/targets/*.json (targets.py), SPEC 56."""
import contextlib
import io
import json
import os
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock

from lxml import etree
from PIL import Image

from tools.mapgen import addon, cli, targets
from tools.mapgen.tests.test_compose import HAVE_RSVG, REPO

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
        self.assertEqual(set(targets.load('addon')['leave_out']), set(targets.PARTS) - {'legend'})         # its map has signs, so it needs what says their zone

    def test_a_name_that_nobody_knows_stops_it(self):
        self.folder(good={}, odd={'leave_out': ['title', 'titel']}, late={'format': 2}, other={'output': 'gif'}, marked={'markers': ['chest']})
        self.assertEqual(targets.load('good')['leave_out'], [])
        for name, says in (('wiki', 'no target wiki; there are good, late, marked, odd, other'), ('../good', 'no target'), ('odd', 'called titel; there are title,'),
                           ('late', 'its format is 2'), ('other', 'no output is called gif; there are addon, png, dat'),
                           ('marked', 'draws its markers itself')):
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

    def test_a_marker_without_a_picture_stops_it(self):
        self.assertEqual(set(targets.Icons(targets.load('bg-wiki'), REPO).own), set(targets.load('bg-wiki')['markers']))
        for kind in ('vortex', 'pop'):
            with self.assertRaisesRegex(SystemExit, f'no picture for the marker {kind}'):
                targets.Icons({'markers': [kind]}, REPO)

    def test_the_markers_lie_over_the_drawing_and_under_the_names(self):
        root = etree.fromstring(f'<svg {SVG}><g id="decorations"/><g id="labels"/><g id="texture"/></svg>')
        placed = [SimpleNamespace(doc={'marker': kind, 'source': 'community'}, x=100, y=200) for kind in ('coffer', 'pop', 'swirling_vortex')]
        self.assertEqual(targets.add_markers(root, 33, placed, targets.Icons(targets.load('bg-wiki'), REPO)), 2)
        self.assertEqual([g.get('id') for g in root], ['decorations', 'markers', 'labels', 'texture'])
        self.assertEqual([[float(e.get(k)) for k in ('x', 'y')] for e in root[1]], [[100 - 12 / 2, 200 - 15 / 2], [100 - 12 / 2, 200 - 24 / 2]])
        self.assertEqual([root[1][0].get(k) for k in ('width', 'height')], ['11.5', '9.5'])           # 46 by 38 px of 2048

    def test_a_layer_is_all_that_the_addon_shows_there(self):
        icons = targets.Icons({'markers': ['layer:travel']}, REPO)
        shown = {k: icons.of(230, {'marker': k}) for k in ('homepoint_2', 'residential', 'auctionhouse', 'chest', 'zone_a')}
        self.assertEqual([k for k, v in shown.items() if v], ['homepoint_2', 'residential'])         # not a shop, a treasure or an ordinary exit
        for (data, (x, y), _), at in ((shown['homepoint_2'], (12, 34)), (shown['residential'], None)):   # no anchor: its middle
            size = Image.open(io.BytesIO(data)).size
            self.assertEqual((round(x), round(y)), at or tuple(round(v / 2) for v in size))
        with self.assertRaisesRegex(SystemExit, 'no layer trvel; there are travel, shops'):
            targets.Icons({'markers': ['layer:trvel']}, REPO)

    def test_the_size_of_the_markers(self):
        def drawn(size, *kinds):
            root = etree.fromstring(f'<svg {SVG}><g id="labels"/></svg>')
            icons = targets.Icons({'markers': ['coffer', 'layer:travel', 'layer:shops'], 'icon_size': size, 'icons': targets.load('bg-wiki')['icons']}, REPO)
            targets.add_markers(root, 230, [SimpleNamespace(doc={'marker': k}, x=100, y=200) for k in kinds], icons)
            return [[float(e.get(k)) for k in ('x', 'y', 'width', 'height')] for e in root[0]]
        self.assertEqual(drawn(1, 'coffer')[0][::2], [97, 5.75])
        big, small = (drawn({'layer:travel': 1.5, 'layer:shops': k}, 'homepoint_2', 'auctionhouse', 'coffer') for k in (1.5, 1))
        self.assertEqual((small[0], small[2]), (big[0], big[2]))             # only the shops change; one without a size has 2
        self.assertEqual(small[2][2], 11.5)
        for (x, y, w, h), one in ((big[1], 1.5), (small[1], 1)):             # a sign keeps its middle on the place
            self.assertAlmostEqual(x + w / 2, 100, delta=.01)
            self.assertAlmostEqual(y + h / 2, 200, delta=.01)
            self.assertAlmostEqual(w / one, small[1][2])
        for wrong in ('layer:shop', 'airshp', 'chest'):
            with self.assertRaisesRegex(SystemExit, f'icon_size has {wrong}, which the target does not show'):
                drawn({wrong: 1})

    def test_a_kind_can_have_a_size_of_its_own(self):
        icons = targets.Icons({'markers': ['layer:travel'], 'icon_size': {'layer:travel': 1.5, 'airship': 1, 'homepoint_N': 3, 'waypoint_fs': 4, 'waypoint_N': 5}}, REPO)
        self.assertEqual([icons.of(230, {'marker': k})[2] for k in ('ferry', 'airship', 'homepoint_2', 'homepoint', 'waypoint_fs', 'waypoint_5')], [1.5, 1, 3, 1.5, 4, 5])
        with self.assertRaisesRegex(SystemExit, 'icon_size has auctionhouse, which the target does not show'):
            targets.Icons({'markers': ['layer:travel'], 'icon_size': {'auctionhouse': 1}}, REPO)

    def test_the_large_signs_of_the_target_dat_are_all_of_one_size(self):
        icons = targets.Icons(targets.load('dat'), REPO)
        for kind, entry in icons.kinds.table.items():
            if '{N}' in entry['icon'] or 'marker' in entry:
                continue
            data, _, size = icons.of(230, {'marker': kind})
            with self.subTest(kind):
                self.assertEqual(size, 1 if entry['layer'] == 'shops' or Image.open(io.BytesIO(data)).width > 70 else 1.5)

    def test_only_the_dat_moves_the_box_of_the_exits(self):
        self.assertEqual([n for n in ('addon', 'bg-wiki', 'dat') if 'box_right' in targets.load(n)], ['dat'])
        zone = os.path.join(REPO, 'zones', '61', '0')
        before = {p: read(p) for p in files(zone)}
        seen = {}
        with mock.patch.dict(targets.OUTPUTS, dat=lambda root, repo: etree.tostring(root)):
            for name, target in (('now', targets.load('dat')), ('before', {k: v for k, v in targets.load('dat').items() if k != 'box_right'})):
                atlas = SimpleNamespace(maps={'61/0': SimpleNamespace(markers=[])})
                seen[name] = etree.fromstring(targets.compose(os.path.join(zone, 'map.svg'), target, targets.Icons(target, REPO), atlas, REPO)[2])
        now, was = ({e.get('id'): etree.tostring(e) for e in root.iter() if e.get('id')} for root in seen.values())
        self.assertEqual({i for i in was if now[i] != was[i]}, {'ornaments', 'ornaments.gen', 'ornaments.gen.legend', 'rm-legend-grid'})
        self.assertEqual({p: read(p) for p in files(zone)}, before)

    def run_mg(self, *args):
        """What `mg <args>` wrote into a work root of its own: (its code, what it printed, {file: bytes})."""
        work = self.enterContext(tempfile.TemporaryDirectory())
        with mock.patch('tools.mapgen.bundle.work_root', return_value=work), contextlib.redirect_stdout(io.StringIO()) as said:
            code = cli.main(list(args))
        return code, said.getvalue(), {os.path.relpath(p, work): read(p) for p in files(work) if not p.endswith('README.md')}

    def test_the_target_addon_is_compose_addon(self):
        code, _, made = self.run_mg('compose', '--target', 'addon', '33/0')
        self.assertEqual((code, sorted(made)), (0, [os.path.join('addon', '33-0.json'), os.path.join('addon', '33-0.svg')]))
        self.assertEqual(made, self.run_mg('compose-addon', '33/0')[2])

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    def test_a_picture_for_bg_wiki_leaves_the_finished_map_alone(self):
        zone = os.path.join(REPO, 'zones', '33')
        before = {p: read(p) for p in files(zone)}
        code, said, made = self.run_mg('compose', '--target=bg-wiki', 'nowhere.svg', '33/0')
        self.assertEqual(code, 1)                      # for the one that is not there; the other is made
        self.assertIn('nowhere.svg: no such file', said)
        self.assertIn('2 markers', said)
        (name, data), = made.items()
        self.assertEqual(name, os.path.join('targets', 'bg-wiki', '33-0.png'))
        with Image.open(io.BytesIO(data)) as im:
            self.assertEqual((im.format, im.mode, im.size), ('PNG', 'P', (2048, 2048)))
            im = im.convert('RGBA')
            self.assertEqual(im.getpixel((0, 0))[3], 0)            # outside the torn edge
            r, g, b, _ = im.getpixel((570, 715))                   # the western vortex, which stands on (570, 731)
            self.assertGreater(g, max(r, b) + 20)
        self.assertEqual({p: read(p) for p in files(zone)}, before)


def files(folder):
    return [os.path.join(d, f) for d, _, names in os.walk(folder) for f in names]


def read(path):
    with open(path, 'rb') as fh:
        return fh.read()


if __name__ == '__main__':
    unittest.main()
