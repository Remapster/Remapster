"""The paper behind a map and the colours of a zone's theme (paper.py, SPEC 47)."""
import copy
import io
import json
import os
import subprocess
import tempfile
import unittest
from unittest import mock

import numpy as np
from lxml import etree
from PIL import Image

from tools.mapgen import addon, cli, compose, edge, paper as P, picture, sandbox
from tools.mapgen.tests.test_compose import HAVE_RSVG, HEAD, REPO, TempRepo, by_id, decor, parse, street
from tools.zonedata import world_zones

TOKENS = compose.load_tokens(REPO)
TINTED = [n for n in P.themes(TOKENS) if n != P.DEFAULT]
ZONES = {'shadowreign': [*range(80, 86), *range(87, 93), *range(94, 100), 136, 137, 138, 155, 156, 164, 171, 175],
         'dynamis': [39, 40, 41, 42, 134, 135, *range(185, 189), *range(294, 298)],
         'abyssea': [15, 45, 132, *range(215, 219), 253, 254, 255], 'escha': [288, 289], 'woe': [182, 279, 298]}
# a field with a road, a pond, a building, a tree, grass, a way past an exit, and ground that rises
DRAWING = (HEAD + '<g id="floor-L0"><path id="floor" class="rm-f-floor_field" d="M20,20 L220,20 L220,120 L20,120 Z"/></g>'
           '<g id="context"><path class="rm-f-floor_field" d="M220,60 L300,60 L300,80 L220,80 Z"/></g>'
           '<g id="buildings"><path id="house" class="rm-f-building rm-m-building" d="M40,30 L60,30 L60,45 L40,45 Z"/></g>'
           '<g id="walls"><path id="wall.out" class="rm-m-wall" d="M220,60 L220,20 L20,20 L20,120 L220,120 L220,80"/></g></svg>')
DECOR = decor('', '<path id="sea" class="rm-f-water" d="M0,300 L512,300 L512,512 L0,512 Z"/>').replace(
    '<g id="decorations"/>', '<g id="decorations"><path id="road" class="rm-f-road" d="M30,66 L220,66 L220,74 L30,74 Z"/>'
    '<use id="oak" href="#rm-tree" x="100" y="90" width="11" height="13"/><path id="farm" class="rm-f-vegetation" d="M90,80 L130,80 L130,110 L90,110 Z"/></g>')
ART = '<path xmlns="http://www.w3.org/2000/svg" id="mine" style="fill:#edd08e" fill="#edd08e" d="M300,150 L340,150 L340,170 Z"/>'


def lab(c):
    c = np.asarray(c, float)
    c = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4) @ np.array(
        [[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / [.9505, 1, 1.089]
    x, y, z = np.where(c > .008856, np.cbrt(c), 7.787 * c + 16 / 116).T
    return np.stack([116 * y - 16, 500 * (x - y), 200 * (y - z)], -1)


def pixels(svg, size=512):
    data = etree.tostring(svg) if not isinstance(svg, (bytes, str)) else svg
    png = subprocess.run(['rsvg-convert', '-w', str(size), '-h', str(size)], input=data, stdout=subprocess.PIPE, check=True).stdout
    return np.asarray(Image.open(io.BytesIO(png)).convert('RGB')) / 255


class Themes(unittest.TestCase):
    def test_the_zones_of_each_theme(self):
        """The old addon's `style`, and Akaden's three more: 156, 255 and 298 (2026-12-24)."""
        found = {}
        for z, e in world_zones(REPO).items():
            if 'theme' in e:
                found.setdefault(e['theme'], []).append(z)
        self.assertEqual({k: sorted(v) for k, v in found.items()}, ZONES)
        names = {z: e['name'] for z, e in world_zones(REPO).items()}
        self.assertEqual({z for z, n in names.items() if n.endswith('[S]')}, set(ZONES['shadowreign']))
        for start, theme in (('Dynamis', 'dynamis'), ('Abyssea', 'abyssea'), ('Escha', 'escha'), ('Walk of Echoes', 'woe')):
            self.assertEqual({z for z, n in names.items() if n.startswith(start)}, set(ZONES[theme]), start)

    def test_a_map_has_its_own_zones_theme_whatever_it_is_an_alternate_of(self):
        self.assertEqual([P.theme_of(k, REPO) for k in ('82/0', '88/0', '40/0', '104/0', '106/0', '133/0', '291/0')],
                         ['shadowreign', 'shadowreign', 'dynamis', *4 * ['default']])
        with open(os.path.join(REPO, 'zones', '82', 'zone.json'), encoding='utf-8') as fh:
            self.assertIn('alternate_of', json.load(fh)['maps'][0])

    def test_a_theme_nobody_defined_is_said(self):
        with self.assertRaisesRegex(SystemExit, "no theme 'dynamos'.*dynamis"):
            P.Theme(TOKENS, 'dynamos')

    def test_the_tokens_say_what_the_tint_makes_of_the_paper(self):
        self.assertEqual(set(TINTED), set(ZONES))
        for name in TINTED:
            self.assertEqual(TOKENS['themes'][name]['paper'], P._hex(P.Theme(TOKENS, name).paper), name)
        self.assertEqual(TOKENS['themes'][P.DEFAULT]['paper'], TOKENS['palette']['paper']['value'])

    def test_the_ground_stands_as_far_from_the_paper_as_on_a_normal_map(self):
        """The rule behind ground_step: the four grounds, by their distance in CIE Lab, on average."""
        colour = lambda n: P.rgb(TOKENS['palette'][n]['value'])
        far = lambda a, b: np.linalg.norm(lab(a) - lab(b))
        for name in TINTED:
            t = P.Theme(TOKENS, name)
            share = [far(colour(n), t.flat) / far(t.plain(colour(n)), t.paper) for n in ('floor_built', 'floor_field', 'floor_edge', 'road')]
            self.assertAlmostEqual(t.step, np.mean(share), delta=0.02, msg=name)
            now = [far(t.ground(colour(n)), t.paper) / far(colour(n), t.flat) for n in ('floor_built', 'floor_field', 'floor_edge', 'road')]
            self.assertTrue(0.7 < min(now) and max(now) < 1.4, (name, now))


class Files(unittest.TestCase):
    def test_they_are_made_from_the_sheet_and_the_tokens_as_they_are(self):
        """After a change of either: ./mgpy tools/style/paper.py."""
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, P.FOLDER))
            sheet = os.path.join(P.FOLDER, 'sheet.webp')
            with open(os.path.join(REPO, sheet), 'rb') as a, open(os.path.join(d, sheet), 'wb') as b:
                b.write(a.read())
            made = P.make(TOKENS, d)
            self.assertEqual(set(made), {f for n in P.themes(TOKENS) for _, _, f in P.files(n)})
            for f in made:
                a, b = (np.asarray(Image.open(os.path.join(r, f)), float) for r in (REPO, d))
                self.assertEqual(a.shape, (2048, 2048, 3))
                self.assertLess(np.abs(a - b).mean(), 0.5, f)           # another JPEG library may round otherwise

    def test_the_two_together_multiply_by_the_sheet(self):
        share = np.linspace(0.3, 1.4, 50)
        dark, light = P.split(share)
        c = np.linspace(0.05, 0.7, 50)
        np.testing.assert_allclose(c * dark / (1 - light), c * share)
        self.assertTrue(((dark <= 1) & (light >= 0) & (light < 1)).all())


class Recolour(unittest.TestCase):
    def setUp(self):
        self.t = P.Theme(TOKENS, 'dynamis')

    def of(self, body, css='', kept=()):
        root = etree.fromstring(f'<svg xmlns="http://www.w3.org/2000/svg"><defs><style>{css}</style></defs>{body}</svg>')
        P.recolour(root, self.t, kept)
        return root

    def test_each_kind_of_colour_changes_its_own_way(self):
        c, plain = P.rgb('#e3bd73'), P._hex
        root = self.of('<g id="water"><path fill="#e3bd73"/></g><g id="terrain"><path fill="#e3bd73" style="stroke:#e3bd73;fill:none"/></g>'
                       '<g id="shading"><path fill="#e3bd73"/></g><filter id="glow"><feFlood flood-color="#e3bd73"/></filter><stop id="s" stop-color="#e3bd73"/>',
                       '.rm-f-ink{fill:#e3bd73}\n.rm-f-road{fill:#e3bd73}\n.rm-m-grid{fill:none;stroke:#e3bd73}\n#grid{mix-blend-mode:multiply}')
        want = [plain(self.t.plain(c)), plain(self.t.ground(c)), plain(self.t.over(c))]
        self.assertEqual(len(set(want)), 3)
        self.assertEqual([by_id(root, i)[0].get('fill') for i in ('water', 'terrain', 'shading')], want)
        self.assertEqual((by_id(root, 'glow')[0].get('flood-color'), by_id(root, 's').get('stop-color')), (want[0], want[0]))
        self.assertEqual(by_id(root, 'terrain')[0].get('style'), f'stroke:{want[1]};fill:none')
        self.assertEqual(root.find('.//{*}style').text, f'.rm-f-ink{{fill:{want[0]}}}\n.rm-f-road{{fill:{want[1]}}}\n'
                         f'.rm-m-grid{{fill:none;stroke:{want[2]}}}\n#grid{{mix-blend-mode:multiply}}')

    def test_masks_links_and_what_an_editor_drew_stay(self):
        body = ('<mask id="m"><rect fill="#ffffff"/></mask><g id="walls"><g id="walls.gen"><path fill="url(#abc)"/><use href="#abc"/></g>'
                '<g id="walls.art"><path fill="#edd08e"/></g></g><g id="mine"><path fill="#edd08e"/></g>')
        before = etree.fromstring(f'<svg xmlns="http://www.w3.org/2000/svg"><defs><style/></defs>{body}</svg>')
        self.assertEqual(etree.tostring(self.of(body, kept=('mine',)))[-300:], etree.tostring(before)[-300:])

    def test_pictures_change_and_greys_stay(self):
        def uri(im):
            out = io.BytesIO()
            im.save(out, 'PNG')
            return P.PNG + P.base64.b64encode(out.getvalue()).decode()
        grey, colour = uri(Image.new('L', (2, 2), 200)), uri(Image.new('RGB', (2, 2), '#e3bd73'))
        root = self.of(f'<g id="terrain"><image href="{colour}"/><image href="{grey}"/></g>')
        a, b = by_id(root, 'terrain')
        self.assertEqual(b.get('href'), grey)
        with Image.open(io.BytesIO(P.base64.b64decode(a.get('href')[len(P.PNG):]))) as im:
            self.assertEqual('#%02x%02x%02x' % im.getpixel((0, 0)), P._hex(self.t.ground(P.rgb('#e3bd73'))))

    def test_the_normal_theme_changes_nothing(self):
        self.t = P.Theme(TOKENS, P.DEFAULT)
        self.assertEqual(self.of('<g id="water"><path fill="#ABC"/></g>').find('.//{*}path').get('fill'), '#ABC')


@unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
class Maps(unittest.TestCase):
    def setUp(self):
        self.repo = self.enterContext(TempRepo())
        self.b = self.repo.bundle(DRAWING, {0: street(lambda x, y: (x - 20) / 20)}, DECOR, theme='field')
        self.enterContext(mock.patch.object(edge, 'torn', return_value=False))      # test_edge.py has the torn ones

    def composed(self, theme=None):
        with mock.patch.object(P, 'theme_of', return_value=theme or P.DEFAULT):
            return compose.build(self.b, self.repo.root)

    def test_the_sheet_lies_over_everything_and_only_the_finished_picture_shows_it(self):
        """The files are there, in the folder the links lead to; still nothing but `embed` shows them."""
        path = self.composed()
        root = parse(path)
        layers = [e.get('id') for e in root if compose.is_layer(e)]
        self.assertEqual((layers[-1], root[-1].get(P.LOCKED)), (P.LAYER, 'true'))
        links = [e.get('href') for e in by_id(root, 'texture.gen')]
        self.assertEqual(links, ['../../../assets/paper/default-dark.jpg', '../../../assets/paper/default-light.jpg'])
        self.assertTrue(all(os.path.exists(os.path.join(self.b.zone, link)) for link in links))
        flat = pixels(P.flat(parse(path)))
        self.assertLess(np.ptp(flat[130:290, 230:495].reshape(-1, 3), axis=0).max(), 0.2)      # bare paper and the grid
        self.assertEqual(np.abs(flat - pixels(root)).max(), 0)
        with Image.open(os.path.join(self.b.zone, 'map.png')) as im:                           # what check and the drawsheet see
            self.assertLess(np.abs(np.asarray(im.convert('RGB').resize((512, 512), Image.BOX)) / 255 - flat).mean(), 0.01)
        seen = sandbox.without_hand_work(path)[0]                                              # what the reviewers see
        self.assertNotIn('assets/paper', seen)
        self.assertLess(np.abs(pixels(seen.encode()) - flat).max(), 0.02)
        sheet = np.asarray(Image.open(os.path.join(REPO, P.FOLDER, 'sheet.webp')).convert('RGB').resize((2048, 2048))) / 255
        with Image.open(picture.build(self.b)) as im:
            self.assertEqual((im.size, im.format), ((2048, 2048), 'WEBP'))
            a = np.asarray(im.convert('RGB')) / 255
        self.assertLess(np.abs(a[660:700, 1290:1400] - sheet[660:700, 1290:1400]).mean(), 0.02)      # the sheet as it is, on bare paper
        self.assertGreater(a[660:1160, 940:2000].std((0, 1)).max(), 0.02)

    def test_a_preview_has_no_sheet_and_the_colours_of_the_theme(self):
        folder = os.path.join(sandbox.folder_of(self.b, 'cartographer'), 'out')
        os.makedirs(folder)
        with open(os.path.join(folder, 'drawing.svg'), 'w') as fh:
            fh.write(DRAWING)
        with mock.patch.object(P, 'theme_of', return_value='escha'):
            compose.build(self.b, self.repo.root, preview=True)
        root = parse(os.path.join(os.path.dirname(folder), 'preview', 'map.svg'))
        self.assertEqual(len(by_id(root, 'texture.gen')), 0)
        self.assertIn('.rm-f-paper{fill:%s}' % TOKENS['themes']['escha']['paper'], root.find('.//{*}style').text)

    def test_a_theme_changes_the_map_as_its_tint_changes_the_picture_of_it(self):
        """Without the step of the ground the changed colours give what the tint makes of the finished flat picture."""
        tokens = copy.deepcopy(TOKENS)
        for said in P.themes(tokens).values():
            said.pop('ground_step', None)
        with mock.patch.object(compose, 'load_tokens', lambda repo='.': tokens):
            normal = pixels(P.flat(parse(self.composed())))
            for name in TINTED:
                got = pixels(P.flat(parse(self.composed(name))))
                off = np.abs(got - P.Theme(tokens, name).plain(normal)).max(-1)
                self.assertLess(off.mean(), 0.004, name)
                self.assertLess(np.percentile(off, 99.5), 0.03, name)

    def test_what_an_editor_drew_is_not_changed_again_and_again(self):
        path = self.composed('dynamis')
        root = parse(path)
        by_id(root, 'walls.art').append(etree.fromstring(ART))
        etree.ElementTree(root).write(path)
        first = parse(self.composed('dynamis'))
        with open(path, 'rb') as fh:
            text = fh.read()
        self.assertEqual((by_id(first, 'mine').get('fill'), by_id(first, 'mine').get('style')), ('#edd08e', 'fill:#edd08e'))
        self.composed('dynamis')
        with open(path, 'rb') as fh:
            self.assertEqual(fh.read(), text)
        self.assertEqual(next(first.iter('{*}mapgen')).get('theme'), 'dynamis')

    def test_the_addon_gets_the_colours_and_no_sheet(self):
        svg, _ = addon.build(self.composed('abyssea'))
        self.assertNotIn('<image', svg)
        self.assertIn(TOKENS['themes']['abyssea']['paper'], svg)
        self.assertNotIn('#edd08e', svg)

    def test_a_missing_file_is_said_by_compose_and_stops_the_picture(self):
        path = self.composed('woe')
        self.assertIsNone(self.b.read_json('compose', 'compose.json')['paper_problem'])
        there = os.path.exists
        with mock.patch.object(P.os.path, 'exists', lambda p: not str(p).endswith('woe-light.jpg') and there(p)):
            self.composed('woe')
        self.assertIn('warning: the paper is missing, and the map is flat without it: assets/paper/woe-light.jpg not found', cli.addon_line(self.b))
        with tempfile.TemporaryDirectory() as d:
            root = parse(path)
            with self.assertRaisesRegex(SystemExit, 'the paper is missing: assets/paper/woe-dark.jpg'):
                P.embed(root, d)
            self.b.repo = d
            with self.assertRaisesRegex(SystemExit, 'the paper is missing'):
                picture.build(self.b)
        self.assertFalse(os.path.exists(picture.path(self.b)))
        with self.assertRaisesRegex(SystemExit, 'run compose first'):
            P.embed(P.flat(root), REPO)


if __name__ == '__main__':
    unittest.main()
