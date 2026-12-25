"""The torn edge of a map (edge.py, SPEC 49)."""
import io
import os
import types
import unittest
from unittest import mock

import numpy as np
from lxml import etree
from PIL import Image

from tools.mapgen import addon, compose, draw, edge as E, paper, picture, sandbox, ticket, ximap_repo, zonefile
from tools.mapgen.agent import ximap
from tools.mapgen.tests.test_compose import HAVE_RSVG, REPO, TempRepo, by_id, parse, street
from tools.mapgen.tests.test_paper import ART, DECOR, DRAWING
from tools.zonedata import world_zones

TOKENS = compose.load_tokens(REPO)
# the clean maps of the survey: towns, their [S] and Dynamis versions, Outer Ra'Kaznar [U1]
STRAIGHT = {26, 42, 48, 50, 53, 80, 87, 94, *range(185, 189), *range(230, 251), 252, 256, 257, 275, *range(294, 298)}


def rgba(svg, size=2048):
    return np.asarray(ximap.rsvg(etree.tostring(svg, encoding='unicode'), (size, size)).convert('RGBA'))


class Which(unittest.TestCase):
    def test_towns_stay_straight_and_all_else_is_torn(self):
        self.assertEqual({z for z in world_zones(REPO) if not E.torn(f'{z}/0', REPO)}, STRAIGHT)

    def test_an_exception_is_one(self):
        """Every zone named in edge.py would be the other way by its zone.json."""
        with mock.patch.multiple(E, STRAIGHT=set(), TORN=set()):
            by_type = {z: E.torn(f'{z}/0', REPO) for z in world_zones(REPO)}
        self.assertTrue(all(by_type[z] for z in E.STRAIGHT) and not any(by_type[z] for z in E.TORN))

    def test_an_alternate_goes_by_its_own_zone(self):
        docs = {900: {'type': 'battlefield', 'look': 'city', 'maps': [{'id': 0, 'alternate_of': '901/0'}]}, 901: {'type': 'world', 'maps': [{'id': 0}]}}
        with mock.patch.object(zonefile, 'load', lambda zone, repo='.': docs[zone]):
            self.assertEqual([E.torn('900/0'), E.torn('901/0')], [False, True])


class Outline(unittest.TestCase):
    def test_no_notch_goes_into_the_grid_and_the_paper_nearly_fills_the_map(self):
        d, k = E.outline(REPO)
        ring = np.array(compose.SR.element_rings(etree.fromstring(f'<path d="{d}"/>'))[0][0]) * k
        self.assertTrue((ring >= 0).all() and (ring <= 512).all())
        deep = np.minimum(ring, 512 - ring).min(1)
        self.assertLess(deep.max(), draw.GRID[0])
        self.assertLess(np.median(deep), 4)
        self.assertLess(len(d), 8000)

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    def test_every_letter_and_number_stands_on_the_paper(self):
        """With 3 px between it and the dark rim."""
        def picture_of(body):
            return rgba(etree.fromstring(f'<svg xmlns="{E.SVG[1:-1]}" viewBox="0 0 512 512">{body}</svg>'))[..., 3]
        d, k = E.outline(REPO)
        with open(os.path.join(REPO, compose.TOKENS_CSS), encoding='utf-8') as fh:
            css = f'<style>{fh.read()}</style>'
        letters = etree.fromstring(f'<g xmlns="{E.SVG[1:-1]}">{draw.grid_letters(TOKENS)}</g>')[0]
        for e in [e for e in letters if e.tag != f'{E.SVG}text']:
            letters.remove(e)
        self.assertEqual(len(letters), 60)
        ink = picture_of(css + etree.tostring(letters, encoding='unicode')) > 60
        reach = (TOKENS['edge']['rim']['width_px'] + 2 * 3) / 4 / k
        gone = picture_of(f'<path d="M0,0H512V512H0Z"/>') - picture_of(f'<path transform="scale({k})" d="{d}"/>')
        rim = picture_of(f'<path transform="scale({k})" d="{d}" fill="none" stroke="#000" stroke-width="{reach:g}"/>')
        self.assertGreater(ink.sum(), 5000)
        self.assertEqual((ink & ((gone > 60) | (rim > 200))).sum(), 0)


@unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
class Maps(unittest.TestCase):
    def setUp(self):
        self.repo = self.enterContext(TempRepo())
        self.b = self.repo.bundle(DRAWING, {0: street(lambda x, y: (x - 20) / 20)}, DECOR, theme='field')

    def composed(self, torn=True, theme=paper.DEFAULT):
        with mock.patch.object(E, 'torn', return_value=torn), mock.patch.object(paper, 'theme_of', return_value=theme):
            return compose.build(self.b, self.repo.root)

    def read(self, path):
        with open(path, 'rb') as fh:
            return fh.read()

    def test_torn_is_the_straight_map_and_the_edge(self):
        straight = self.read(self.composed(False))
        flat = self.read(os.path.join(self.b.zone, 'map.png'))
        self.assertNotIn(b'torn', straight)
        torn = self.read(self.composed())
        self.assertEqual(torn.count(E.outline(REPO)[0].encode()), 1)                 # the path is in it once
        self.assertLess(len(torn) - len(straight), 11000)
        self.assertEqual(etree.tostring(E.off(etree.fromstring(torn, etree.XMLParser(huge_tree=True)))),
                         etree.tostring(etree.fromstring(straight, etree.XMLParser(huge_tree=True))))
        self.assertEqual(self.read(os.path.join(self.b.zone, 'map.png')), flat)      # what the checks look at
        root = etree.fromstring(torn, etree.XMLParser(huge_tree=True))
        self.assertEqual([root[-1].get('id'), root[-1].get(paper.LOCKED)], [E.LAYER, 'true'])
        self.assertTrue(E.drawn(torn[:4096].decode()) and not E.drawn(straight[:4096].decode()))

    def test_composed_again_it_is_the_same_and_nothing_of_it_counts_as_drawn_by_hand(self):
        path = self.composed()
        first = self.read(path)
        self.assertEqual(compose.hand_work(path, self.repo.root), [])
        self.composed()
        self.assertEqual(self.read(path), first)
        self.composed(False)
        self.assertNotIn(b'torn', self.read(path))

    def test_what_an_editor_drew_ends_at_it_too_and_is_kept(self):
        path = self.composed()
        root = parse(path)
        mine = etree.SubElement(root, f'{E.SVG}g', {'id': 'mine.layer', E.INK + 'groupmode': 'layer'})
        mine.append(etree.fromstring(ART))
        etree.ElementTree(root).write(path)
        again = parse(self.composed())
        self.assertEqual((by_id(again, 'mine.layer').get('clip-path'), len(by_id(again, 'mine.layer'))), (E.REF, 1))
        self.assertNotIn(b'mine.layer" inkscape:groupmode="layer" clip-path', self.read(self.composed(False)))

    def test_a_moved_layer_and_one_with_its_own_clip_end_at_it_too(self):
        path = self.composed()
        clip = '<clipPath id="clipPath7"><path d="M0,0H512V256H0Z"/></clipPath>'
        bar = '<path d="M-90,240H600V250H-90Z" fill="#00f"/>'
        for i, more in enumerate(('transform="translate(60 0)"', 'clip-path="url(#clipPath7)"', 'style="display:inline;clip-path:url(#clipPath7)"')):
            with self.subTest(more):
                svg = f'<svg xmlns="{E.SVG[1:-1]}" viewBox="0 0 512 512"><defs>{clip}</defs><metadata><m:mapgen xmlns:m="urn:remapster"/></metadata>\n<g id="mine" {more}>{bar}</g>\n</svg>'
                root = etree.fromstring(svg)
                was = etree.tostring(root)
                E.lay(root, TOKENS, paper.Theme(TOKENS, paper.DEFAULT), REPO)
                row = rgba(root)[980, :, 3]
                clean = rgba(etree.fromstring(self.read(path), etree.XMLParser(huge_tree=True)))[980, :, 3]
                self.assertEqual((row > 0).sum(), (clean > 0).sum())
                self.assertEqual(etree.tostring(E.off(root)), was)

    def test_a_moved_shape_that_blends_still_does(self):
        """librsvg would blend it either way, browsers and Inkscape would not."""
        root = etree.fromstring(f'<svg xmlns="{E.SVG[1:-1]}" viewBox="0 0 512 512"><defs/><metadata><m:mapgen xmlns:m="urn:remapster"/></metadata>'
                                '<g id="mine"><path id="p" transform="translate(9 0)" style="fill:#88f;mix-blend-mode:multiply" d="M0,0H99V99Z"/></g></svg>')
        was = etree.tostring(root)
        E.lay(root, TOKENS, paper.Theme(TOKENS, paper.DEFAULT), REPO)
        group = by_id(root, 'p').getparent()
        self.assertEqual((group.get('clip-path'), group.get('style'), group.getparent().get('id')), (E.REF, 'mix-blend-mode:multiply', 'mine'))
        self.assertIsNone(group.getparent().get('clip-path'))
        self.assertEqual(etree.tostring(E.off(root)), was)

    def test_a_map_that_inkscape_saved(self):
        """It puts every attribute on a line of its own, and copies the clip for the parts of a group that is taken apart."""
        flat = self.composed(False)
        want = rgba(paper.flat(parse(flat)), 512)
        root = parse(self.composed())
        defs = root.find(f'{E.SVG}defs')
        for n, group in enumerate([e for e in root if e.get('clip-path') == E.REF and len(e)][:2]):
            copy = etree.SubElement(defs, f'{E.SVG}clipPath', id=f'clipPath{n}')
            etree.SubElement(copy, f'{E.SVG}use', {'{http://www.w3.org/1999/xlink}href' if n else 'href': f'#{E.OUTLINE}'})
            del group.attrib['clip-path']
            for e in group:
                if n:
                    e.set('style', f'{e.get("style", "")};clip-path:url(#clipPath{n})'.lstrip(';'))
                else:
                    e.set('clip-path', f'url(#clipPath{n})')
        svg = etree.tostring(root, encoding='unicode').replace('<rm:mapgen ', '<rm:mapgen\n     ')
        self.assertTrue(E.drawn(svg[:4096]))
        self.assertEqual(picture.render(svg.encode()).mode, 'RGBA')
        whole = ximap_repo.whole(svg)
        self.assertNotRegex(whole, r'torn|clipPath\d')
        self.assertEqual(np.abs(rgba(etree.fromstring(whole.encode(), etree.XMLParser(huge_tree=True)), 512).astype(int) - want).max(), 0)

    def test_the_picture_is_transparent_outside_and_has_no_pale_rim(self):
        self.composed(False)
        with Image.open(picture.build(self.b)) as im:
            straight = np.asarray(im)
        self.composed()
        with Image.open(picture.build(self.b)) as im:
            self.assertEqual((im.mode, im.size), ('RGBA', (2048, 2048)))
            a = np.asarray(im).astype(int)
        self.assertEqual(straight.shape[2], 3)
        self.assertEqual([a[y, x, 3] for y, x in ((0, 0), (0, 2047), (2047, 0), (2047, 2047))], [0] * 4)
        self.assertEqual(a[100:1948, 100:1948, 3].min(), 255)
        self.assertLess(np.abs(a[120:1920, 120:1920, :3] - straight[120:1920, 120:1920]).mean(), 1.5)       # the map and its paper
        soft = (a[..., 3] > 30) & (a[..., 3] < 225)
        self.assertGreater(soft.sum(), 2000)
        self.assertLess(np.percentile(a[soft][:, :3].max(1), 99), 150)                 # the half seen px are the rim's brown

    def test_no_role_and_no_reviewer_sees_it(self):
        flat = self.composed(False)
        want = rgba(paper.flat(parse(flat)), 512)
        straight = ticket.shapes(self.read(flat))
        path = self.composed()
        seen = sandbox.without_hand_work(path)[0]
        self.assertNotIn('torn', seen)
        self.assertEqual(np.abs(rgba(etree.fromstring(seen.encode()), 512).astype(int) - want).max(), 0)
        self.assertNotIn('torn', ximap_repo.role_svg(path, []))
        torn = ticket.shapes(self.read(path))                    # what a ticket's run hands to a role
        self.assertGreater(len(straight), 5)
        self.assertEqual({i: s.attrs for i, s in torn.items()}, {i: s.attrs for i, s in straight.items()})
        self.assertNotIn('torn', ''.join(ticket._px(s, 'map.svg', i) for i, s in torn.items()))
        with open(path, encoding='utf-8') as fh:
            whole = ximap_repo.whole(fh.read())
        self.assertEqual(np.abs(rgba(etree.fromstring(whole.encode()), 512).astype(int) - want).max(), 0)
        folder = os.path.join(sandbox.folder_of(self.b, 'cartographer'), 'out')
        os.makedirs(folder)
        with open(os.path.join(folder, 'drawing.svg'), 'w') as fh:
            fh.write(DRAWING)
        with mock.patch.object(E, 'torn', return_value=True):
            compose.build(self.b, self.repo.root, preview=True)
        with open(os.path.join(os.path.dirname(folder), 'preview', 'map.svg'), encoding='utf-8') as fh:
            self.assertNotIn('torn', fh.read())

    def test_the_addon_gets_none_of_it(self):
        straight = addon.build(self.composed(False))
        self.assertEqual(addon.build(self.composed()), straight)
        self.assertIsNone(self.b.read_json('compose', 'compose.json')['addon_problem'])

    def test_the_burn_takes_the_colours_of_the_theme(self):
        got = {}
        for name in (paper.DEFAULT, 'shadowreign'):
            root = parse(self.composed(theme=name))
            got[name] = by_id(root, 'edge.burn').get('stroke'), by_id(root, 'edge.rim').get('stroke')
        self.assertEqual(got[paper.DEFAULT], (TOKENS['edge']['burn']['colour'], TOKENS['edge']['rim']['colour']))
        theme = paper.Theme(TOKENS, 'shadowreign')
        self.assertEqual(got['shadowreign'], (paper._hex(theme.over(paper.rgb(got[paper.DEFAULT][0]))), paper._hex(theme.plain(paper.rgb(got[paper.DEFAULT][1])))))

    def test_a_map_with_the_wrong_edge_is_out_of_date(self):
        path = self.composed()
        place = types.SimpleNamespace(bundle=self.b, base=self.repo.root, key='900', show=lambda p: p)
        said = 'its edge is torn and should be straight; run `mapgen compose 900`'
        for torn in (True, False):
            with mock.patch.object(E, 'torn', return_value=torn):
                self.assertEqual(said in ximap_repo.map_late(place, path), not torn)


if __name__ == '__main__':
    unittest.main()
