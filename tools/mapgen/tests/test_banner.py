"""The nation's banner (style guide N-16): `svgq.py banner`, and what compose, the title's step, the map editor and the addon do with it."""
import json
import os
import re
import unittest
from types import SimpleNamespace

from lxml import etree
from shapely.geometry import box

from tools.mapgen import addon, byhand, compose, draw, editdecor, editpic, title as T, ximap_repo
from tools.mapgen.tests.test_addon import DRAWING, LABELS, SEA, SVG, THINGS
from tools.mapgen.tests.test_compose import HAVE_RSVG, REPO, TempRepo, by_id, decor, parse, street
from tools.mapgen.tests.test_svgq import Folder, Q

parse_text = etree.fromstring
B = Q.helper('svgbanner')
BANNER = '<use {id}href="#rm-banner-bastok" x="330" y="125" width="86" height="96.25"/>'
GUIDE = os.path.join(REPO, '.claude', 'skills', 'remapster-style-guide', 'labels.html')
EMPTY = '<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">{}</svg>'


def read(*path):
    with open(os.path.join(REPO, *path), encoding='utf-8') as fh:
        return fh.read()


class OneTruthTests(unittest.TestCase):
    """What svgbanner.py repeats, since a sandbox has neither tokens.json nor the other zones."""

    def test_the_sizes_are_the_stencils(self):
        tokens = json.loads(read('assets', 'style', 'tokens.json'))['stencils']
        self.assertEqual({f'banner-{n}': list(s) for n, s in B.SIZE.items()},
                         {n: s['size_px'] for n, s in tokens.items() if n.startswith('banner-')})

    def test_the_maps_are_those_of_the_style_guide(self):
        rule = re.search(r'<article id="N-16">.*?</article>', read(GUIDE), re.S)[0]
        guide = {name.partition('(')[0].strip(): nation.replace("San d'Oria", 'sandoria').replace(' ', '').lower() for nation, names in re.findall(r"<br>([\w' ]+): ([^;.]+)[;.]", rule)
                 for name in names.split(',')}
        zones = {z: json.loads(read('zones', str(z), 'zone.json')) for z in B.MAPS}
        self.assertEqual(guide, {zones[z]['name']: nation for z, nation in B.MAPS.items()})
        self.assertEqual({z['type'] for z in zones.values()}, {'world'})

    def test_the_editor_and_ximap_know_it(self):
        self.assertLessEqual({f'banner-{n}' for n in B.SIZE}, set(editdecor.STENCILS))
        self.assertIn(compose.BANNER_GROUP, editdecor.BARE)
        self.assertEqual(ximap_repo.maker_of(compose.BANNER_GROUP), 'decorator')


class PlaceTests(Folder):
    def banner(self, drawing, *args, labels=(), decor=''):
        for name, text in (('drawing.svg', EMPTY.format(drawing)), ('decor.svg', EMPTY.format(decor)),
                           ('labels.json', json.dumps({'units': 'px', 'labels': list(labels)}))):
            with open(self.path(name), 'w', encoding='utf-8') as fh:
                fh.write(text)
        return self.run_q('banner', *args)

    def floor(self, x0, y0, x1, y1):
        return f'<g id="a"><path id="floor-1" class="rm-f-floor_field" d="M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z"/></g>'

    def places(self, text):
        return [tuple(float(v) for v in m) for m in re.findall(r'<use [^>]*x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"/>', text)]

    def test_only_the_maps_of_the_rule_get_one(self):
        self.assertIn('this map gets none', self.banner(self.floor(900, 900, 1100, 1100), '--zone', 104))
        self.assertIn('#rm-banner-bastok', self.banner(self.floor(900, 900, 1100, 1100), '--zone', 106))
        self.assertIn('#rm-banner-ahturhgan', self.banner(self.floor(900, 900, 1100, 1100), '--zone', '52/1'))
        self.assertIn('this map gets none', self.banner(self.floor(900, 900, 1100, 1100), '--zone', '52/2'))

    def test_an_alternate_gives_up_the_one_of_its_original(self):
        use = '<g id="a"><use id="banner" data-layer="decorations" href="#rm-banner-jeuno" x="200" y="200" width="440" height="386"/></g>'
        self.assertIn('NOT OK: take out banner', self.banner(self.floor(900, 900, 1100, 1100), '--zone', 84, decor=use))

    def test_only_jeunos_may_stand_on_the_sea(self):
        water = '<g id="a"><path id="{}" data-layer="water" class="rm-f-water" d="M{} Z"/></g>'
        sea, lake = water.format('sea', '700,0 L2048,0 L2048,2048 L700,2048'), water.format('lake', '700,90 L1960,90 L1960,1960 L700,1960')
        land = self.floor(0, 0, 640, 2048)
        got = self.places(self.banner(land, 'jeuno', '--at', 1400, 1000, decor=sea))
        self.assertTrue(got)
        for x, y, w, h in got:
            self.assertGreaterEqual(x, 715)
        for nation, decor in (('jeuno', lake), ('adoulin', sea)):
            self.assertIn('leave it out', self.banner(land, nation, decor=decor))

    def test_an_editors_stays_where_and_as_it_is(self):
        use = '<g id="a"><use id="banner" data-layer="decorations" href="#rm-banner-jeuno" x="800" y="800" width="308" height="270.2" data-by-hand="1"/></g>'
        for zone, floor in ((126, (700, 700, 1300, 1300)), (126, (80, 80, 1968, 1968)), (84, (700, 700, 1300, 1300))):
            text = self.banner(self.floor(*floor), '--zone', zone, decor=use)
            self.assertNotIn('NOT OK', text)
            self.assertNotIn('leave it out', text)

    def test_the_next_run_keeps_an_editors(self):
        use = '<use id="banner" data-layer="decorations" href="#rm-banner-jeuno" x="800" y="800" width="308" height="270.2" data-by-hand="1"/>'
        text, said = byhand.keep_decor(EMPTY.format(f'<g id="sea">{use}</g>'), EMPTY.format('<g id="land"/>'))
        self.assertIn(use, text)
        self.assertEqual(len(said), 1)

    def test_it_is_near_the_gate_covers_nothing_and_its_words_keep_off_the_grid(self):
        got = self.places(self.banner(self.floor(80, 900, 1968, 1968), 'bastok', '--at', 1700, 900))
        self.assertTrue(got)
        x, y, w, h = got[0]
        self.assertEqual((w, h), B.SIZE['bastok'])
        self.assertLess(abs(x + w / 2 - 1700), 200)
        for x, y, w, h in got:
            self.assertFalse(box(x, y, x + w, y + h).intersects(box(80, 900, 1968, 1968).buffer(15)))
            self.assertFalse(any(y < line < y + B.WORDS for line in range(64, 1985, 128)))

    def test_a_name_has_more_room_than_a_line(self):
        """Nearer, the two would read as one text (115 and 116, on the tries of 2026-12-29)."""
        name = {'id': 'way', 'type': 'exit', 'anchor': {'map': [1700, 860]}, 'label': {'text': 'Way Out'}, 'note': 'exits: x'}
        got = self.places(self.banner(self.floor(80, 900, 1968, 1968), 'bastok', '--at', 1700, 900, labels=[name]))
        self.assertTrue(got)
        for x, y, w, h in got:
            self.assertGreater(box(x, y, x + w, y + B.WORDS).distance(box(1660, 845, 1740, 875)), 28)

    def test_it_gets_smaller_and_then_is_left_out(self):
        got = self.places(self.banner(self.floor(80, 440, 1968, 1968), 'bastok'))
        self.assertEqual({w for _, _, w, _ in got}, {round(344 * .8, 1)})
        text = self.banner(self.floor(80, 300, 1968, 1968), 'bastok')
        self.assertIn('leave it out', text)
        self.assertEqual(self.places(text), [])

    def test_one_that_is_there_is_looked_at(self):
        use = '<g id="a"><use id="banner" data-layer="decorations" href="#rm-banner-bastok" x="{}" y="200" width="344" height="385"/></g>'
        self.assertIn('OK: banner covers nothing', self.banner(self.floor(900, 900, 1100, 1100), 'bastok', decor=use.format(400)))
        text = self.banner(self.floor(700, 300, 1100, 1100), 'bastok', decor=use.format(400))
        self.assertIn('NOT OK', text)
        self.assertIn('floor-1', text)

    def test_the_small_name_makes_way(self):
        small = {'id': 'nation', 'type': 'region', 'anchor': {'map': [1000, 500]}, 'label': {'text': 'The Republic\nof Bastok'}, 'note': 'gamemap: x'}
        self.assertIn('take out the label nation', self.banner(self.floor(900, 900, 1100, 1100), 'bastok', labels=[small]))


@unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
class ComposeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.repo = cls.enterClassContext(TempRepo())
        cls.without, cls.report = cls.made('')
        cls.shapes_without = T.obstacles(cls.b, cls.repo.root)
        cls.with_banner, cls.banner_report = cls.made(BANNER.format(id=''))
        cls.shapes_with = T.obstacles(cls.b, cls.repo.root)

    @classmethod
    def made(cls, banner):
        things = decor('', SEA).replace('<g id="decorations"/>', f'<g id="decorations">{THINGS}{banner}</g>')
        cls.b = cls.repo.bundle(DRAWING, {0: street(lambda x, y: (x - 20) / 20)}, things, theme='field', labels=LABELS)
        path = compose.build(cls.b, cls.repo.root)
        with open(path, encoding='utf-8') as fh:
            return fh.read(), cls.b.read_json('compose', 'compose.json')

    def file(self, text):
        path = os.path.join(self.repo.root, 'map.svg')
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(text)
        return path

    def test_it_is_an_ornament_on_the_map(self):
        root = parse(self.file(self.with_banner))
        group = by_id(root, compose.BANNER_GROUP)
        self.assertEqual([e.get('id') for e in group if e.tag == f'{SVG}use'], ['banner.0'])
        self.assertEqual(group[-1].get('id'), 'banner.0')        # over its glow
        self.assertEqual(group.getparent().get('id'), 'ornaments.gen')
        self.assertEqual([e.get('id') for e in root.iter(f'{SVG}use') if e.get('href') == '#rm-banner-bastok'], ['glow.banner.0', 'banner.0'])
        self.assertIsNotNone(by_id(root, 'rm-banner-bastok'))
        self.assertEqual((self.report['banner'], self.banner_report['banner']), (0, 1))
        self.assertNotIn('banner', self.without)

    def test_the_editor_has_its_glow_in_the_picture_and_draws_the_banner_itself(self):
        self.file(self.with_banner)
        root = etree.fromstring(editpic._below(SimpleNamespace(map=self.b.map, repo=self.repo.root, zone=self.repo.root)))
        self.assertEqual([e.get('id') for e in root.iter(f'{SVG}use') if e.get('href') == '#rm-banner-bastok'], ['glow.banner.0'])
        self.assertEqual([by_id(root, i) for i in editpic.LIVE], [None] * len(editpic.LIVE))

    def test_it_glows_as_the_labels_do(self):
        root, t = parse(self.file(self.with_banner)), json.loads(read('assets', 'style', 'tokens.json'))['shading']['label_glow']
        light = by_id(root, compose.BANNER_GROUP)[0]
        self.assertEqual((float(light.get('opacity')), light.get('style')), (t['opacity'], 'mix-blend-mode:screen'))
        label, banner = (re.search(rf'<filter id="{n}".*?</filter>', compose.label_filter(n, self.tokens()))[0] for n in ('rm-label-glow', 'rm-banner-glow'))
        self.assertEqual(label.replace('rm-label-glow', 'rm-banner-glow'), banner)
        self.assertIsNotNone(by_id(root, 'rm-banner-glow'))

    @staticmethod
    def tokens():
        return json.loads(read('assets', 'style', 'tokens.json'))

    def test_the_glow_of_a_worn_one_is_seen_through_its_mask(self):
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"><defs>' + draw.symbol('banner-tavnazia', REPO).replace(' rm:anchor', ' data-anchor')
               + '</defs><g id="ornaments.gen"/></svg>')
        root = parse_text(svg)
        use = parse_text('<use xmlns="http://www.w3.org/2000/svg" id="banner" href="#rm-banner-tavnazia" x="10" y="10" width="106" height="96.5"/>')
        compose.place_banner(root, [use], self.tokens())
        light = by_id(root, compose.BANNER_GROUP)[0]
        self.assertEqual(light.get('mask'), 'url(#rm-wear.banner)')
        self.assertEqual(by_id(root, 'rm-wear.banner')[0].get('href'), '#rm-banner-tavnazia.wear')
        self.assertFalse([e for e in by_id(root, 'rm-banner-tavnazia.whole').iter() if e.get('mask') or e.tag == f'{SVG}mask'])
        self.assertTrue([e for e in by_id(root, 'rm-banner-tavnazia').iter() if e.get('mask')])

    def test_where_the_ground_is_dark_the_paper_shows_instead_of_the_light(self):
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"><defs>' + draw.symbol('banner-jeuno', REPO).replace(' rm:anchor', ' data-anchor')
               + '</defs><g id="paper.gen"/><g id="water.gen"><g id="water.gen.fill"><rect width="256" height="512" fill="#506040"/></g></g><g id="terrain.gen"/><g id="shading.gen"/>'
               '<g id="buildings.gen"/><g id="decorations.gen"><g id="decorations.gen.decor"/></g><g id="ornaments.gen"/></svg>')
        root = parse_text(svg)
        by_id(root, 'paper.gen').append(parse_text('<rect xmlns="http://www.w3.org/2000/svg" width="512" height="512" fill="#edd08e"/>'))
        use = parse_text('<use xmlns="http://www.w3.org/2000/svg" id="banner" href="#rm-banner-jeuno" x="201" y="100" width="110" height="96.5"/>')
        dark = compose.banner_ground(root, [use], self.tokens())
        n = len(dark[0]) / 512
        at = lambda x, y: float(dark[0][int(y * n), int(x * n)])
        self.assertEqual((at(230, 175), at(282, 175), at(50, 175)), (1, 0, 0))
        compose.halo(root, self.tokens(), banners=[use], dark=dark)
        self.assertEqual(by_id(root, 'water.gen.fill').get('mask'), 'url(#rm-halo)')
        compose.place_banner(root, [use], self.tokens(), dark)
        self.assertEqual(by_id(root, compose.BANNER_GROUP)[0][0].get('mask'), 'url(#rm-light.banner)')

    def test_the_addon_gets_the_same_files_as_without_it(self):
        """Of every nation: Tavnazia's holds a picture, its wear, which its glow is seen through too."""
        without = addon.build(self.file(self.without))
        for nation in B.SIZE:
            with self.subTest(nation):
                text, report = self.made(BANNER.format(id='').replace('bastok', nation))
                self.assertIn(f'href="#rm-banner-{nation}', re.search(r'<use [^>]*id="glow\.banner\.0"[^>]*>', text)[0])
                self.assertIsNone(report['addon_problem'])
                self.assertEqual(addon.build(self.file(text)), without)

    def test_title_and_compass_keep_off_it(self):
        middle = box(332, 127, 414, 219)
        self.assertFalse(self.shapes_without.intersects(middle))
        self.assertTrue(self.shapes_with.contains(middle))
        self.assertFalse(self.shapes_with.intersects(box(425, 127, 440, 219)))      # its own box, no wider


if __name__ == '__main__':
    unittest.main()
