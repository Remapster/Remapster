"""The map editor's pictures and its drawing of one label (editpic.py, docs/mapgen/EDITOR.md): they are what compose draws."""
import json
import os
import re
import unittest

import numpy as np
from lxml import etree
from PIL import Image

from tools.mapgen import arrowfade as AF, compose, editpic as E, paper, title as T
from tools.mapgen.imgio import atomic_write
from tools.mapgen.tests.test_compose import HAVE_RSVG, HEAD, FLOOR, RING, REPO, TempRepo, by_id, decor, parse, street
from tools.mapgen.tests.test_passage import OPEN, SIDES

DRAWING = HEAD + f'<g id="floor-L0">{FLOOR}</g><g id="walls">{RING}</g></svg>'
FLAT = {0: street(lambda x, y: np.zeros(x.shape))}
LAKE = decor('', '<path id="lake" class="rm-f-water" d="M230,280 L410,280 L410,440 L230,440 Z"/>')


def label(i, x, y, kind='place', text='Mmmmmmmm', **more):
    """An entry in px at (x, y)."""
    return {'id': i, 'type': kind, 'anchor': {'map': [x, y]}, **more, 'label': {'text': text, 'offset': [0, 0], **more.get('label', {})}}


WET, DRY = label('wet', 1280, 1440), label('dry', 1600, 600)


@unittest.skipUnless(HAVE_RSVG, 'rsvg-convert is not installed')
class OfAMap(unittest.TestCase):
    """A composed map with a label on a lake and one on paper."""
    @classmethod
    def setUpClass(cls):
        cls.repo = TempRepo()
        cls.repo.__enter__()
        cls.addClassCleanup(cls.repo.__exit__)
        cls.b = cls.repo.bundle(DRAWING, FLAT, decor=LAKE)
        with open(os.path.join(cls.b.zone, 'labels.json'), 'w') as fh:
            json.dump({'units': 'px', 'labels': [WET, DRY]}, fh)
        cls.b.write_json({'format': T.FORMAT, 'units': 'px', 'generated': {'title': 'Norg', 'at': [1024, 80], 'align': 'center', 'size': 1}, 'by_hand': {}}, T.FILE)
        cls.root = parse(compose.build(cls.b, cls.repo.root))
        cls.pics = E.pics(cls.b)

    def one(self, lab):
        return E.draw(self.b, [lab])['labels'][lab['id']]

    def picture(self, name):
        with Image.open(E.path(self.b, self.pics['stamp'], name)) as im:
            return np.asarray(im.convert('RGBA')).astype(int)

    def test_a_label_is_drawn_as_compose_draws_it(self):
        for lab in (WET, DRY):
            self.assertEqual(self.one(lab)['text'], E._svg(by_id(self.root, f'agent:{lab["id"]}')))

    def test_below_has_no_label_and_no_paper_round_one(self):
        under, at = self.picture(E.BELOW), lambda x, y: tuple(under[y, x, :3])
        self.assertEqual(under.shape, (2048, 2048, 4))
        box = [round(v) for v in self.one(WET)['box']]
        there = under[box[1] - 10:box[3] + 10, box[0] - 10:box[2] + 10, :3]
        self.assertLessEqual(int(np.ptp(there, axis=(0, 1)).max()), 2)             # the lake alone
        self.assertNotEqual(at(1280, 1440), at(1600, 600))

    def test_bare_has_the_land_alone_on_nothing(self):
        bare, lines, below = self.picture(E.BARE), self.picture(E.LINES), self.picture(E.BELOW)
        self.assertEqual((bare.shape, bare[1140, 1600, 3], bare[20, 20, 3]), ((2048, 2048, 4), 0, 0))     # the lake, the paper
        self.assertEqual(self.picture(E.BARE_SHARP).shape[0], E.LARGE)
        self.assertEqual((self.picture(E.LINES_SHARP).shape[0], lines[1140, 1600, 3], int((bare[..., 3] > 0).sum()) > int((lines[..., 3] > 0).sum()) > 0), (E.LARGE, 0, True))
        seen = below[20, 20, :3]
        for layer in (bare, lines):               # the glow of the red arrows is between the two
            seen = seen + (layer[..., :3] - seen) * layer[..., 3:] / 255
        same = np.abs(seen - below[..., :3]).max(axis=2) <= 12
        self.assertTrue(same[:1000].all())        # north of the lake it is the map as it was

    def test_the_grid_alone_is_on_nothing(self):
        grid = self.picture(E.GRID)
        self.assertEqual((grid[2050, 2050, 3], grid.shape[0]), (0, E.LARGE))
        self.assertGreater(grid[..., 3].max(), 200)

    def test_a_picture_is_named_or_not_there(self):
        for stamp, name in ((self.pics['stamp'], '../map.svg'), (self.pics['stamp'], 'tint.png'), ('0' * 12, E.BELOW), ('..', E.BELOW)):
            self.assertIsNone(E.path(self.b, stamp, name))

    def test_what_a_label_lies_on(self):
        """The ground of map.svg for one that stands where it stood, and that of the place for one that moved."""
        for lab, x, y, on in ((WET, 1280, 1440, True), (DRY, 1600, 600, False), (WET, 1600, 600, False), (DRY, 1280, 1440, True)):
            got = self.one({**lab, 'anchor': {'map': [x, y]}})
            self.assertEqual(got['on_tint'], on, (lab['id'], x, y))

    def test_a_label_turned_out_of_the_lake(self):
        far = label('wet', 1280, 1440, label={'offset': [0, -330], 'rotate': 0})
        self.assertFalse(self.one(far)['on_tint'])
        self.assertTrue(self.one({**far, 'label': {**far['label'], 'rotate': 90, 'offset': [0, -200]}})['on_tint'])

    def test_a_look_of_its_own(self):
        plain, own = self.one(DRY), self.one({**DRY, 'look': {'size': 2, 'opacity': 0.3, 'glow': 0.5}})
        self.assertEqual(own['size'], 2 * plain['size'])
        self.assertIn('fill-opacity:0.3', own['text'])

    def test_the_usual_glows_are_those_of_the_tokens_on_the_paper_of_the_theme(self):
        glows, tokens = self.pics['glow'], E._tokens(self.b.repo)
        self.assertEqual(set(glows), {'label', 'paper', 'arrow'})
        self.assertEqual({k: glows['arrow'][k] for k in ('width_px', 'softness', 'strength')}, {k: tokens['red_arrow']['glow'][k] for k in ('width_px', 'softness', 'strength')})
        self.assertEqual(glows['label']['colour'], E.PR._hex(E._theme(self.b).paper))

    def test_leader_and_arrow_apart(self):
        got = self.one(label('exit:z1', 1600, 600, 'exit', style='label.exit', arrow={'angle': 0, 'gap': 20, 'length': 60},
                             leader={'points': [[40, 40]], 'shape': 'curve', 'start': 'ring'}, label={'offset': [0, 200]}))
        self.assertTrue(got['leader'].startswith('<g id="exit:z1.leader">') and got['arrow'].startswith('<g id="exit:z1.arrow">'))
        self.assertNotIn('<g', got['text'])
        self.assertEqual(got['arrow_ends'], [[1620, 600], [1688, 600]])
        self.assertEqual((got['anchor'], got['at']), ([1600, 600], [1600, 800]))

    def test_one_bad_entry_stops_no_other(self):
        got = E.draw(self.b, [{'id': 'no-type', 'anchor': {'map': [1, 1]}}, {'id': 'nowhere', 'type': 'place'}, label('odd', 9, 9, text='a\x01'), DRY])['labels']
        self.assertEqual([k for k, v in got.items() if 'error' in v], ['no-type', 'nowhere', 'odd'])

    def test_the_space_in_a_seas_name(self):
        """rsvg-convert gives a space of its own no width, a browser does."""
        self.assertNotIn('> <', self.one(label('sea', 1280, 1440, 'sea', 'Gugru Blue'))['text'])

    def test_the_title_by_hand(self):
        with open(os.path.join(self.b.zone, T.FILE)) as fh:
            before = fh.read()
        got = E.draw(self.b, title={'at': [1000, 600], 'size': 0.5}, compass={})
        self.assertEqual((got['title']['at'], got['title']['size'], got['title']['box'][1]), ([1000, 600], 0.5, 600))
        self.assertEqual(E.draw(self.b, title={})['title']['svg'], E._svg(by_id(self.root, 'title')))
        self.assertIsNone(E.draw(self.b, title={'hidden': True})['title'])
        self.assertIsNone(got['compass'])                              # the map has no compass.json
        self.assertIn('title.json', E.draw(self.b, title={'size': 9})['title']['error'])
        with open(os.path.join(self.b.zone, T.FILE)) as fh:
            self.assertEqual(fh.read(), before)


@unittest.skipUnless(HAVE_RSVG, 'rsvg-convert is not installed')
class AnArrow(unittest.TestCase):
    """A map with a red arrow over a ledge, on a way out."""
    USE = '<use id="down" href="#rm-one-way" x="{x}" y="65" width="28" height="10"/>'

    @classmethod
    def setUpClass(cls):
        cls.repo = cls.enterClassContext(TempRepo())
        ledge = SIDES + '<path id="ledge" class="rm-m-wall_built" d="M120,20 L120,120"/>'
        cls.b = cls.repo.bundle(OPEN.replace(SIDES, ledge), FLAT, decor('').replace('<g id="decorations"/>', f'<g id="decorations">{cls.USE.format(x=109)}</g>'), theme='field')
        cls.root = parse(compose.build(cls.b, cls.repo.root))

    def crossed(self, x, stamp=None, **more):
        return E.crossed(self.b, stamp or E.stamp_of(self.b), [{'id': 'one-way', 'x': 4 * x, 'y': 260, 'scale': 1, 'transform': '', 'width_px': 4, **more}])[0]

    def test_the_picture_of_the_lines_has_no_fade(self):
        masks = lambda root: [e for e in root.iter() if (e.get('mask') or '').startswith(f'url(#{AF.MASK}.')]
        self.assertEqual((len(masks(self.root)), masks(E._land(self.b, True))), (1, []))

    def test_the_floor_of_a_way_out_is_under_the_light(self):
        self.assertIsNotNone(by_id(self.root, E.WAYS))
        self.assertEqual([by_id(E._land(self.b, lines), E.WAYS) is not None for lines in (False, True)], [True, False])

    def test_where_the_lines_fade_as_an_arrow_moves(self):
        here, other = self.crossed(109), self.crossed(60)
        self.assertEqual((bool(here), other), (True, ''))
        x = [float(v) for v in re.findall(r'(-?[\d.]+),', here)]
        self.assertTrue(119 < min(x) < max(x) < 121)
        self.assertTrue(self.crossed(60, transform='translate(196 0)'))           # px, as all that the page says
        self.assertEqual(self.crossed(109, transform='rotate(90 440 280)'), '')   # along the ledge, beside it

    def test_another_wall_under_it(self):
        path = os.path.join(self.b.zone, 'map.svg')
        with open(path, encoding='utf-8') as fh:
            was = fh.read()
        self.addCleanup(atomic_write, path, was)
        ledge = by_id(root := etree.fromstring(was.encode()), 'ledge')
        old, there = E.stamp_of(self.b), self.crossed(109)
        ledge.getparent().remove(ledge)
        atomic_write(path, etree.tostring(root, encoding='unicode'))
        self.assertEqual(self.crossed(109), '')
        self.assertTrue(there)
        self.assertEqual(self.crossed(109, stamp=old), there)                     # a page that still shows the picture from before
        self.assertIsNone(E.crossed(self.b, '0' * 12, []))

    def test_what_cannot_be_read_spoils_no_other(self):
        good = {'id': 'one-way', 'x': 436, 'y': 260, 'scale': 1, 'transform': '', 'width_px': 4}
        bad = [{}, 7, {**good, 'id': 'tree'}, {**good, 'x': float('inf')}, {**good, 'x': 10 ** 400}, {**good, 'y': None}, {**good, 'transform': 'skewX(3)'}, {**good, 'transform': 'rotate(1 2)'}]
        *none, last = E.crossed(self.b, E.stamp_of(self.b), [*bad, good])
        self.assertEqual((none, bool(last)), ([''] * len(bad), True))

    def test_a_scale_in_the_transform_widens_the_glow_too(self):
        once, twice = (self.crossed(**more) for more in ({'x': 98, 'y': 238, 'scale': 2}, {'x': 49, 'y': 119, 'transform': 'scale(2)'}))
        self.assertTrue(once)
        self.assertEqual(once, twice)

    def test_the_strength_is_that_of_the_tokens(self):
        with open(os.path.join(self.repo.root, compose.TOKENS), encoding='utf-8') as fh:
            self.assertEqual(E.pics(self.b)['line_fade'], json.load(fh)['red_arrow']['glow']['line_fade'])


class Colours(unittest.TestCase):
    def test_a_theme_changes_the_label_and_not_its_words(self):
        theme = paper.Theme(E._tokens(REPO), 'shadowreign')
        text = compose.fragment('<text style="fill:#9c4c36"><tspan>#9c4c36</tspan></text>')
        got = E._svg(E._recoloured(theme, text)[0])
        self.assertIn('<tspan>#9c4c36</tspan>', got)
        self.assertIn(f'fill:{paper._hex(theme.plain(paper.rgb("#9c4c36")))}', got)

    def test_every_style_has_a_name_of_its_own(self):
        got = E.styles(REPO)
        self.assertEqual(len({s['name'] for s in got}), len(got))
        self.assertEqual({s['type'] for s in got}, set(compose.D.TYPE_CLASS) - {'floor_link'})
        self.assertEqual({s['style'] for s in got} - {None}, set(compose.D.STYLE_CLASS))


if __name__ == '__main__':
    unittest.main()
