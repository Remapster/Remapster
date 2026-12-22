"""SPEC 25: the area layout in px, the prepared files, every shape through every reader, and the old layer layout."""
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

import numpy as np
from lxml import etree
from PIL import Image
from shapely.geometry import LineString, Point, Polygon, box

from tools.mapgen import compose, draw as D, layout as LY, notes, sandbox, session, svgread as SR
from tools.mapgen.bundle import feature
from tools.mapgen.tests import test_compose as TC
from tools.mapgen.tests import fixtures as FX
from tools.mapgen.tests import test_sandbox as TS

HAVE_RSVG = shutil.which('rsvg-convert') is not None
HEAD = '<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">'

# One shape each way it can be written, in px, and its area in px².
SHAPES = {
    'rect': ('<rect {} x="200" y="120" width="160" height="80"/>', 12800),
    'rounded rect': ('<rect {} x="200" y="120" width="160" height="80" rx="20"/>', 12800 - 400 * (4 - math.pi)),
    'polygon': ('<polygon {} points="200,160 280,120 360,160 280,200"/>', 6400),           # a rotated room, no transform
    'polyline': ('<polyline {} points="200,120 360,120 360,200 200,200 200,120"/>', 12800),  # returns to its start
    'circle': ('<circle {} cx="280" cy="160" r="80"/>', math.pi * 6400),
    'ellipse': ('<ellipse {} cx="280" cy="160" rx="80" ry="40"/>', math.pi * 3200),
    'path': ('<path {} d="M200,120 L360,120 L360,200 L200,200"/>', None),                    # open: a wall only
    'closed path': ('<path {} d="M200,120 H360 V200 H200 Z"/>', 12800),
    'arc path': ('<path {} d="M200,160 A80 40 0 0 1 360,160 A80 40 0 0 1 200,160 Z"/>', math.pi * 3200),
    'compact arcs': ('<path {} d="M200 160a80 40 0 01160 0a80 40 0 01-160 0z"/>', math.pi * 3200),
    'curve path': ('<path {} d="M200,200 Q280,40 360,200 Z"/>', 160 * 160 * 2 / 3 / 2),
    'line': ('<line {} x1="200" y1="120" x2="360" y2="120"/>', None),
}


def area(*pieces, aid='market-street', name='Market Street'):
    return f'<g id="{aid}" data-name="{name}">\n' + '\n'.join(pieces) + '\n</g>\n'


def drawing(*areas, head=HEAD):
    return head + '\n' + ''.join(areas) + '</svg>\n'


def piece(shape, pid, cls, **attrs):
    more = ''.join(f' {k.replace("_", "-")}="{v}"' for k, v in attrs.items())
    return SHAPES[shape][0].format(f'id="{pid}" class="{cls}"{more}')


class Files(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = tmp.name

    def write(self, text, name='drawing.svg'):
        p = os.path.join(self.dir, name)
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write(text)
        return p

    def read(self, *areas, **kw):
        return SR.read_drawing(self.write(drawing(*areas, **kw)), TC.REPO)

    def errors(self, *areas, **kw):
        return ' / '.join(m for _, m, _ in self.read(*areas, **kw).errors)


class LayoutTests(Files):
    GUILD = area('<rect id="floor-149" class="rm-f-floor_built" x="100" y="100" width="80" height="60"/>',
                 '<line id="wall-388" data-name="north wall" class="rm-s-wall_built" x1="100" y1="100" x2="180" y2="100"/>',
                 '<line id="ledge-232" class="rm-s-wall_built" x1="100" y1="160" x2="180" y2="160"/>',
                 '<line id="wall-2" data-layer="walls-hidden" class="rm-s-wall" x1="100" y1="100" x2="100" y2="160"/>',
                 '<rect id="floor-3" data-layer="floor-L1" class="rm-f-floor_built" x="100" y="100" width="8" height="60"/>',
                 '<rect id="floor-4" data-layer="interiors" class="rm-s-detail" x="140" y="120" width="20" height="20"/>',
                 aid='woodworkers-guild', name="Woodworkers' Guild")

    def test_pieces_sort_into_layers_in_map_units(self):
        d = self.read(self.GUILD)
        self.assertEqual(d.errors, [])
        self.assertTrue(d.px)
        self.assertEqual(d.groups, ['floor-L0', 'floor-L1', 'interiors', 'walls', 'walls-hidden'])
        self.assertEqual(d.floors[0].bounds, (25, 25, 45, 40))
        self.assertEqual(d.floors[1].area, 2 * 15)
        self.assertEqual(d.interiors.area, 25)
        self.assertEqual((len(d.walls), len(d.hidden)), (2, 1))                  # the ledge is a line of `walls`
        self.assertEqual(d.whole, [24, 24])
        wall = next(e for e in d.root.iter() if e.get('id') == 'wall-388')
        self.assertEqual((wall.get('class'), wall.get('data-area'), wall.get('data-name')),
                         ('rm-m-wall_built', 'woodworkers-guild', 'north wall'))

    def test_floors_stack_by_level_whatever_the_order(self):
        up = '<rect id="floor-1" data-layer="floor-L1" class="rm-f-floor_built" x="0" y="0" width="8" height="8"/>'
        low = '<rect id="floor-2" class="rm-f-floor_built" x="0" y="0" width="80" height="80"/>'
        self.assertEqual(self.read(area(up, aid='a1'), area(low, aid='a2')).groups, ['floor-L0', 'floor-L1'])

    def test_rules(self):
        wall = '<line id="wall-1" class="rm-s-wall" x1="0" y1="0" x2="9" y2="0"/>'
        cases = {
            'goes in the group of its area': [wall],
            'top-level group is an area': [area(wall, aid='Market Street')],
            'areas, not layers': [area(wall, aid='walls')],
            "duplicate id 'wall-1'": [area(wall, wall)],
            "duplicate id 'a'": [area(wall, aid='a'), area(aid='a')],
            'holds its pieces themselves': [area(f'<g id="wall-2">{wall}</g>')],
            'kind and a number': [area(wall.replace('wall-1', 'north-wall'))],
            'data-layer is floor-L0': [area(wall.replace('class', 'data-layer="upstairs" class'))],
            'a wall or ledge on walls': [area(wall.replace('class', 'data-layer="floor-L0" class'))],
            'has a fill class': [area(wall.replace('wall-1', 'floor-1').replace('rm-s-wall', 'rm-s-detail'))],
            'use the px stroke classes': [area(wall.replace('rm-s-', 'rm-m-'))],
            'come from the token classes': [area(wall.replace('class', 'stroke-width="9" class'))],
            'cannot be read': [area(wall.replace('x2="9"', 'x2="9px"'))],
            'transform on <line>': [area(wall.replace('class', 'transform="rotate(5)" class'))],
        }
        for want, areas in cases.items():
            self.assertIn(want, self.errors(*areas), want)
        self.assertIn('<defs> holds only', self.errors('<defs><linearGradient id="x"/></defs>', area(wall)))
        self.assertIn('width and height', self.errors(area(wall), head=HEAD.replace('width="2048"', 'width="512"')))
        self.assertIn('viewBox must be', self.errors(area(wall), head=HEAD.replace('0 0 2048 2048', '0 0 1024 1024')))

    def test_old_layer_layout_is_read_as_it_is(self):
        p = self.write(TC.TERRACES)
        doc = LY.read(p)
        self.assertFalse(doc.px)
        self.assertEqual(etree.tostring(doc.root), etree.tostring(LY.parse(p)))
        d = SR.read_drawing(p, TC.REPO)
        self.assertEqual((d.errors, d.px, d.plain), ([], False, []))

    def test_old_drawing_converts_to_the_same_shapes(self):
        old = SR.read_drawing(self.write(TC.TERRACES), TC.REPO)
        text = LY.to_px(TC.TERRACES, 'drawing', '')
        new = SR.read_drawing(self.write(text), TC.REPO)
        self.assertEqual(new.errors, [])
        self.assertTrue(new.px)
        for k in old.floors:
            self.assertTrue(old.floors[k].equals(new.floors[k]))
        self.assertEqual([ln.wkt for ln in old.walls + old.hidden], [ln.wkt for ln in new.walls + new.hidden])
        self.assertEqual([(g, n, p.wkt) for g, n, p in old.uses], [(g, n, p.wkt) for g, n, p in new.uses])
        self.assertEqual(LY.to_px(text, 'drawing', ''), text)                    # already in px: left alone
        names = {e.get('data-name'): e.get('id') for e in etree.fromstring(text.encode()).iter() if e.get('data-name')}
        self.assertEqual((names['wall.mid'], names['floor.walkway']), ('wall-2', 'floor-2'))

    def test_prepared_file_draws_nothing(self):
        with open(os.path.join(TC.REPO, SR.TOKENS_CSS), encoding='utf-8') as fh:
            css = fh.read()
        text = LY.prepared(LY.px_css(css, LY.CARTOGRAPHER_CLASSES), [('room-454', 'Room 454')])
        root = LY.parse(self.write(text))
        self.assertEqual((root.get('width'), root.get('height'), root.get('viewBox')), ('2048', '2048', '0 0 2048 2048'))
        self.assertEqual({LY.local(e) for e in root.iter()}, {'svg', 'defs', 'style', 'g'})
        self.assertIn('.rm-s-wall_built{', text)
        self.assertNotIn('rm-m-', text)
        self.assertEqual(SR.read_drawing(self.write(text), TC.REPO).errors, [])
        self.assertEqual(LY.areas_of(root), [('room-454', 'Room 454')])
        self.assertEqual(LY.without_styles(text), LY.without_styles(LY.prepared('', [('room-454', 'Room 454')])))


class ShapeTests(Files):
    def test_floors_filled_and_stroked(self):
        for name, (_, want) in SHAPES.items():
            if want is None:
                continue
            with self.subTest(name):
                d = self.read(area(piece(name, 'floor-1', 'rm-f-floor_built')))
                self.assertEqual(d.errors, [])
                self.assertAlmostEqual(d.floors[0].area * 16 / want, 1, delta=0.02)
                d = self.read(area(piece(name, 'floor-1', 'rm-s-detail', data_layer='interiors')))
                self.assertEqual(d.errors, [])
                self.assertAlmostEqual(d.interiors.area * 16 / want, 1, delta=0.02)

    def test_walls(self):
        for name, (_, want) in SHAPES.items():
            with self.subTest(name):
                d = self.read(area(piece(name, 'wall-1', 'rm-s-wall_built')))
                self.assertEqual((d.errors, len(d.walls)), ([], 1))
                self.assertEqual(d.walls[0].is_closed, want is not None)
                x0, y0, x1, y1 = d.walls[0].bounds
                self.assertAlmostEqual(x0, 50, delta=0.01)
                self.assertAlmostEqual(x1, 90, delta=0.01)

    def test_a_curve_is_one_simple_shape(self):
        """An oval tower is not over-detail: it counts as its four quarters, not as the 32 pieces it is measured in."""
        d = self.read(area(piece('circle', 'wall-1', 'rm-s-wall_built'), piece('arc path', 'wall-2', 'rm-s-wall_built')))
        self.assertEqual(d.wall_vertices, 4 + 3)
        self.assertGreater(len(d.walls[0].coords), 30)
        self.assertEqual(len(d.plain[0].coords), 5)

    def test_arcs(self):
        """Both sweeps, large arcs, radii too small for the chord, a turned ellipse."""
        ends = lambda d: SR.path_rings(d)[0][0]
        top, bottom = ends('M0,0 A5,5 0 0 1 10,0'), ends('M0,0 A5,5 0 0 0 10,0')
        self.assertAlmostEqual(min(y for _, y in top), -5)                        # y south: sweep 1 goes over the top
        self.assertAlmostEqual(max(y for _, y in bottom), 5)
        self.assertEqual((top[-1], bottom[-1]), ((10, 0), (10, 0)))
        self.assertAlmostEqual(min(y for _, y in ends('M0,0 A1,1 0 0 1 10,0')), -5)
        large = Polygon(ends('M0,0 A10,10 0 1 1 10,0 Z')).area
        small = Polygon(ends('M0,0 A10,10 0 0 1 10,0 Z')).area
        self.assertAlmostEqual((large + small) / (math.pi * 100), 1, delta=0.01)
        turned = LineString(ends('M0,0 A20,5 90 0 1 10,0'))
        self.assertAlmostEqual(turned.bounds[1], -20, delta=0.2)
        self.assertEqual(ends('m5,5 a5,5 0 0 1 10,0')[-1], (15, 5))

    def test_decor_shapes(self):
        for name, (_, want) in SHAPES.items():
            with self.subTest(name):
                el = piece(name, 'basin', 'rm-s-decoration', data_layer='landmarks')
                d = SR.read_decor(self.write(drawing(area(el)), "decor.svg"), TC.REPO)
                self.assertEqual(d.errors, [])
                (group, _, geom), = d.items
                self.assertEqual(group, 'landmarks')
                if want:
                    self.assertAlmostEqual(geom.area * 16 / want, 1, delta=0.02)


class DecorLayoutTests(Files):
    def decor(self, *els):
        return SR.read_decor(self.write(drawing(area(*els)), 'decor.svg'), TC.REPO)

    def test_layers_and_no_stairs_or_doors(self):
        """The map draws no stairs and no door symbols (2026-12-19): such pieces are noted and skipped, never read
        as decorations."""
        d = self.decor('<g id="flight.a" data-layer="stairs"><line class="rm-s-step" x1="0" y1="0" x2="0" y2="40"/></g>',
                       '<use id="door.a" data-layer="doors" href="#rm-door" x="400" y="400"/>',
                       '<g id="tree.a" data-layer="decorations"><circle class="rm-f-tree" cx="8" cy="8" r="4"/></g>')
        self.assertEqual([g for g, _, _ in d.items], ['decorations'])                   # the tree alone
        self.assertEqual(len(d.errors), 2, d.errors)
        self.assertTrue(any('`stairs` group: the map draws no stairs' in m for _, m, _ in d.errors), d.errors)
        self.assertTrue(any('`doors` group: the map draws no door symbols' in m for _, m, _ in d.errors), d.errors)
        self.assertNotIn('market-street', d.ids)                                  # the drawing has the same area
        doc = LY.read(self.write(drawing(area('<g id="flight.a" data-layer="stairs"/>')), 'decor.svg'), 'decor')
        self.assertEqual(doc.errors, [])                                          # an older file reads as it is

    def test_rules(self):
        says = lambda *els: ' / '.join(m for _, m, _ in self.decor(*els).errors)
        self.assertIn('names its layer', says('<circle id="x" class="rm-f-tree" cx="8" cy="8" r="4"/>'))
        self.assertIn('rm-s-wall_built draws the floorplan',
                      says('<line data-layer="landmarks" class="rm-s-wall_built" x1="0" y1="0" x2="9" y2="9"/>'))
        self.assertIn('`rm-s-trail`', says('<line data-layer="decorations" class="rm-s-detail" stroke-dasharray="2" '
                                           'x1="0" y1="0" x2="9" y2="9"/>'))


class TextTests(unittest.TestCase):
    def test_coordinates_in_words(self):
        """The forms the notes, findings and trims of 230, 245 and 246 use."""
        for old, new in {
                'the post at 411.1,235.6 to 413.7,241.6': 'the post at 1644.4,942.4 to 1654.8,966.4',
                'printed at (350-395, 222-242)': 'printed at (1400-1580, 888-968)',
                'u 262-282 and 294-314, v 233-240': 'u 1048-1128 and 294-314, v 932-960',
                'the floor u>289': 'the floor u>1156', 'about 8 map units wide': 'about 32 px wide',
                '2,046 m.u.² of it': '32736 px² of it', '(-0.25, -0.5)': '(-1, -2)'}.items():
            self.assertEqual(LY.px_text(old), new)
        for same in ('rooms 454, 455, 464', 'h 9.4 to 12.1', '3 x 10 x 12 yalm', '2026-12-15', 'SPEC 18', '9 yalm²'):
            self.assertEqual(LY.px_text(same), same)

    def test_labels(self):
        doc = {'labels': [{'id': 'a', 'anchor': {'map': [10, 20.5]}, 'label': {'text': 'A', 'offset': [0, -3], 'wrap': 40,
                           'rotate': 30}, 'leader': {'points': [[1, 2]]}, 'note': 'gamemap: printed at (5, 6)'}]}
        px = LY.px_labels(json.dumps(doc))
        lab = px['labels'][0]
        self.assertEqual((px['units'], lab['anchor']['map'], lab['label']['offset'], lab['label']['wrap'],
                          lab['label']['rotate'], lab['leader']['points'], lab['note']),
                         ('px', [40, 82], [0, -12], 160, 30, [[4, 8]], 'gamemap: printed at (20, 24)'))
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'labels.json')
            for content, is_px in ((doc, False), (px, True)):
                with open(p, 'w') as fh:
                    json.dump(content, fh)
                labels, flag = LY.read_labels(p)
                self.assertEqual((flag, labels[0]['anchor'], labels[0]['label']),
                                 (is_px, doc['labels'][0]['anchor'], doc['labels'][0]['label']))

    def test_entries(self):
        f = {'id': 'x', 'text': 'at (10, 20)', 'applies_to': {'box': [1, 2, 3, 4]}}
        px = LY.px_entry(f)
        self.assertEqual((px['text'], px['applies_to']['box']), ('at (40, 80)', [4, 8, 12, 16]))
        self.assertEqual(LY.px_entry({**px, 'units': 'px'}), px)
        self.assertEqual(LY.px_entry({**f, 'units': 'map'}), px)
        self.assertEqual((LY.units_box(f), LY.units_box({**px, 'units': 'px'})), ([1, 2, 3, 4], [1, 2, 3, 4]))

    # The editors' feedback of 230 (zones/230/map1 on the branch of its run): one gives px in its words, two none.
    NOTES_230 = (
        'Keep the South Auction House leader as it is, but put the label on the other side of its bend: to the left '
        'of the bend at about (912,1668) px, right-aligned, so the leader does not double back under the text.',
        'Take out the filled auction house block south of Victory Square (`auction.house` on `landmarks`). The hall '
        'stays as the floorplan\'s outline round it, with its label and leader.',
        'Tanners\' Guild: draw the two stacked rooms (sub-areas 326 and 327, one above the other) as one room outline, '
        'the union of their floors, not two crossing outlines. Keep the gallery over the entrance landing as one '
        'simple shape with one edge line, and drop the small upper pieces and their stubs and dashes at D-8/c1 and '
        'E-8/a3 unless the texture shows a real walkway there.')

    def test_peoples_words_stay(self):
        """An editor's remark may give px, map units or only directions: px and unmarked numbers stay as written, and a
        place marked as map units keeps its words with its px beside them."""
        for text in self.NOTES_230 + ('the bend at x 900-920, y 1660-1680', 'rooms 454, 455, 464', 'SPEC v2',
                                      'a little north of the square\'s middle', 'printed at (350-395, 222-242)'):
            self.assertEqual(LY.px_gloss(text), text)
        for old, new in {
                'the bend at (228, 417) map units': 'the bend at (228, 417) map units (912, 1668 px)',
                'box 10 20 30 40 in map units, west': 'box 10 20 30 40 in map units (box 40 80 120 160 px), west',
                'the floor u>289 and v 233-240': 'the floor u>289 (x >1156 px) and v 233-240 (y 932-960 px)',
                'about 8 map units wide': 'about 8 map units (32 px) wide',
                '2,046 m.u.² of it': '2,046 m.u.² (32736 px²) of it'}.items():
            self.assertEqual(LY.px_gloss(old), new)

    def test_px_stays_px(self):
        """Neither the editors' feedback nor the roles' findings in map units have a place marked px multiplied again."""
        for text in ('at about (912,1668) px', 'box 100 200 300 400 px', '[10, 20, 30, 40] px', '8 px wide'):
            self.assertEqual(LY.px_text(text), text)
        self.assertEqual(LY.px_text('at (228, 417) map units and (1, 2)'), 'at (912, 1668) px and (4, 8)')
        note = {'id': 'auction-label-side', 'by': 'Akaden', 'kind': 'draw', 'text': self.NOTES_230[0],
                'why': 'owner review of PR #34', 'applies_to': {'box': [165.0, 412.0, 230.0, 428.0]}}
        px = LY.px_entry(note, person=True)
        self.assertEqual((px['text'], px['applies_to']['box']), (note['text'], [660, 1648, 920, 1712]))
        self.assertEqual(note['applies_to']['box'], [165.0, 412.0, 230.0, 428.0])
        finding = {'id': 'f', 'by': 'surveyor', 'text': 'the deck at (100, 50), seen at (400,200) px'}
        self.assertEqual(LY.px_entry(finding)['text'], 'the deck at (400, 200), seen at (400,200) px')

    def test_sandbox_notes(self):
        """agent-in's copy of a notes file: the editors' words as written, their boxes in px; the reviewer's notes (in
        px, marked so) as they are; the findings of a status file in px."""
        fix = {'id': 'review-2-1-06', 'by': 'reviewer', 'kind': 'fix', 'units': 'px', 'text': 'ending near (900,1668)',
               'applies_to': {'cell': 'G-13/c3', 'box': [896, 1664, 928, 1696]}}
        notes = [{'id': f'n{i}', 'by': 'Akaden', 'kind': 'draw', 'text': t, 'why': 'owner review',
                  'applies_to': {'box': [165.0, 412.0, 230.0, 428.0]}} for i, t in enumerate(self.NOTES_230)]
        notes.append({'id': 'mu', 'by': 'Akaden', 'kind': 'draw', 'text': 'the bend at (228, 417) map units',
                      'why': 'x'})
        doc = json.loads(sandbox._px_text('decorator.feedback.json', json.dumps(
            {'format': 'remapster-feedback/1', 'role': 'decorator', 'remarks': notes + [fix]}), '', '.'))
        self.assertEqual([n['text'] for n in doc['remarks']],
                         list(self.NOTES_230) + ['the bend at (228, 417) map units (912, 1668 px)', fix['text']])
        self.assertEqual([n['applies_to']['box'] for n in doc['remarks'][:3]], [[660, 1648, 920, 1712]] * 3)
        self.assertEqual(doc['remarks'][-1], {k: v for k, v in fix.items() if k != 'units'})
        status = json.loads(sandbox._px_text('surveyor.status.json', json.dumps(
            {'findings': [{'id': 'f', 'by': 'surveyor', 'text': 'the deck at (100, 50)'}]}), '', '.'))
        self.assertEqual(status['findings'][0]['text'], 'the deck at (400, 200)')

    def test_brief_notes(self):
        """The brief prints the cartographer's notes as their writers wrote them, the box in px."""
        from tools.mapgen import brief
        lines = brief.notes_section([{'id': 'bend', 'by': 'Akaden', 'at': '2026-12-18', 'kind': 'draw',
                                      'text': self.NOTES_230[0], 'applies_to': {'box': [165, 412, 230, 428]}}])
        self.assertIn(f'- **bend** (draw; box [660, 1648, 920, 1712]; 2026-12-18): {self.NOTES_230[0]}', lines)


class AgentFiles(TS.Sandbox):
    """What the drawing roles are given and what they get back is in px."""

    def test_prepared_start(self):
        """With no earlier drawing, the cartographer starts from the canvas with a group per room."""
        self.b.write_features(self.b.read_features('geometry', 'walkable.geojson') + [
            feature('interior.0.r', 'interior', box(150, 30, 170, 50), level=0, sub_area=466, h=[6, 7])],
            'geometry', 'walkable.geojson')
        folder = sandbox.build(self.b, self.repo.root, pin=False, force=True)
        p = os.path.join(folder, 'drawing.svg')
        self.assertEqual(LY.areas_of(LY.parse(p)), [('room-466', 'Room 466')])
        self.assertIn('drawing.svg', sandbox.read_manifest(folder))
        self.assertFalse(os.access(p, os.W_OK))

    def test_the_data_is_in_px(self):
        def load(name):
            with open(self.path(name), encoding='utf-8') as fh:
                return json.load(fh)
        fr, side = load('frame.json'), load('gamemap.json')
        self.assertEqual((fr['units'], fr['px_per_yalm'], fr['size']), ('px', 4, 2048))
        self.assertNotIn('s', fr)
        self.assertEqual(side['shift'], {'px_2048': [8, 16]})
        self.assertEqual(load('exits.json')['exits'][0]['anchor']['map'], [40, 280])
        door = next(f for f in load('features.geojson')['features'] if f['id'] == 'door._1')
        xy = np.array(door['geometry']['coordinates'][0])
        self.assertEqual((xy.min(0).tolist(), xy.max(0).tolist()), ([876, 272], [884, 288]))
        with open(self.path('style', 'tokens.css'), encoding='utf-8') as fh:
            self.assertNotIn('rm-m-', fh.read())
        for name in ('brief.md', 'drawing.svg', 'exits.json', 'features.geojson'):
            with open(self.path(name), encoding='utf-8') as fh:
                self.assertNotRegex(fh.read(), r'map.units', name)

    def test_the_rooms_floors_are_given(self):
        """SPEC 22.8: rooms.geojson holds the interior features of walkable.geojson and nothing else of it, in px, in
        the cartographer's, the decorator's and the reviewer's sandbox. (walkable.geojson came in on 2026-12-21,
        its walkways and rooms only: SPEC 22.9.)"""
        self.b.write_features(self.b.read_features('geometry', 'walkable.geojson') + [
            feature('interior.0.r', 'interior', box(150, 30, 170, 50), level=0, sub_area=466, h=[6, 7])],
            'geometry', 'walkable.geojson')
        folder = sandbox.build(self.b, self.repo.root, pin=False, force=True)
        with open(os.path.join(folder, 'rooms.geojson'), encoding='utf-8') as fh:
            doc = json.load(fh)
        self.assertTrue(doc['units'].startswith('px'))
        self.assertEqual([f['properties']['kind'] for f in doc['features']], ['interior'])
        self.assertEqual((doc['features'][0]['properties']['sub_area'], doc['features'][0]['properties']['h']), (466, [6, 7]))
        xy = np.array(doc['features'][0]['geometry']['coordinates'][0])
        self.assertEqual((xy.min(0).tolist(), xy.max(0).tolist()), ([600, 120], [680, 200]))
        self.assertIn('rooms.geojson', sandbox.read_manifest(folder))
        with open(os.path.join(folder, 'walkable.geojson'), encoding='utf-8') as fh:
            self.assertLessEqual({f['properties']['kind'] for f in json.load(fh)['features']}, {'walkable', 'interior'})
        self.assertEqual(sandbox.verify(folder, self.repo.root, pin=False), [])

    def test_an_old_drawing_comes_converted(self):
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:
            fh.write(TS.DRAWING)
        folder = sandbox.build(self.b, self.repo.root, pin=False, force=True)
        with open(os.path.join(folder, 'drawing.svg')) as fh:
            self.assertIn('viewBox="0 0 2048 2048"', fh.read())
        with open(os.path.join(self.b.zone, 'drawing.svg')) as fh:
            self.assertEqual(fh.read(), TS.DRAWING)                              # zones/ is left alone
        d = SR.read_drawing(os.path.join(folder, 'drawing.svg'), self.repo.root)
        self.assertEqual(d.errors, [])
        self.assertTrue(d.px)
        self.assertEqual(LY.areas_of(LY.parse(os.path.join(folder, 'drawing.svg')))[0][0], LY.UNSORTED[0])

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    def test_ximap_shows_each_shape_and_stacks_the_layers(self):
        """ximap draws every shape in px, and a floor drawn later does not hide an earlier area's wall."""
        for name in SHAPES:
            with self.subTest(name):
                with open(self.path('out', 'drawing.svg'), 'w') as fh:
                    fh.write(drawing(area(piece(name, 'wall-1', 'rm-s-wall_built'), aid='a1'),
                                     area(TS.PX_FLOOR, aid='a2')))
                r = subprocess.run([sys.executable, self.path('ximap.py'), 'crop', '900', '0', '180,90', '380,290',
                                    '--zoom', '2', '--maps', 'floorplan'], capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, r.stderr)
                with Image.open(r.stdout.split()[0]) as im:
                    a = np.asarray(im.convert('RGB')).astype(int)[:-24]     # less the source line
                ys, xs = np.nonzero(a.sum(-1) < 260)
                self.assertTrue(len(xs))
                self.assertAlmostEqual(xs.min() / 2 + 180, 200, delta=5)            # a mitred corner sticks out
                self.assertAlmostEqual(xs.max() / 2 + 180, 360, delta=5)


class DecoratorFiles(FX.Decorator):
    def test_inputs(self):
        names = set(os.listdir(self.folder))
        self.assertLessEqual({'skill', 'decorator.feedback.json', 'drawing.svg', 'brief.md',
                              'exits.json', 'gamemap.webp', 'rooms.geojson'}, names)
        self.assertFalse({'cartographer.feedback.json', 'edges.geojson', 'unwalked.json'} & names)
        self.assertIn('labels.md', os.listdir(self.path('skill')))
        self.assertFalse(os.access(self.path('drawing.svg'), os.W_OK))
        self.assertEqual(sandbox.role_of(self.folder).name, 'decorator')
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])

    def test_needs_the_drawing(self):
        os.remove(os.path.join(self.b.zone, 'drawing.svg'))
        with self.assertRaises(SystemExit):
            sandbox.build(self.b, self.repo.root, pin=False, role='decorator', force=True)

    def test_agent_out_takes_the_outputs_with_no_check(self):
        """No software check decides on the decorator's files: agent-out takes them once the sandbox is clean, with
        labels compose would refuse nothing for. A stairs group and a door symbol an older decor.svg had are taken
        too, and named in the run for the next round (2026-12-20)."""
        self.write(decor=FX.OLD_DECOR, labels=({**FX.SHOP, 'anchor': {'map': [300, 300]}}, FX.STREET), px=True)
        self.assertEqual(sandbox.take_out(self.b, self.repo.root, role='decorator'), ['decor.svg', 'labels.json'])
        self.assertIn('flight.east (stairs), door.east (doors)',
                      session.last_run(self.b, 'decorator')['not_drawn'][0])
        sandbox.build(self.b, self.repo.root, pin=False, role='decorator')
        FX.write_json(self.path('out', 'handoff.json'), [{'id': 'east-steps', 'text': 'steps east of the shop',
                                                          'applies_to': {'box': [400, 160, 480, 400]}}])
        self.write(decor=FX.DECOR, px=True)
        self.assertEqual(sandbox.take_out(self.b, self.repo.root, role='decorator'), ['decor.svg', 'labels.json'])
        st = notes.status(self.b, 'decorator')
        self.assertEqual(st['handoff'][0]['by'], 'decorator')
        self.assertEqual(LY.units_box(st['handoff'][0]), [100, 40, 120, 100])      # kept in px, and says so
        self.assertIn('sandbox clean', st['history'][-1]['what'])
        self.assertFalse([n for n in os.listdir(self.folder) if n.startswith(('decorcheck', 'preview.log'))])

    def test_exit_labels_are_seeded_on_any_run(self):
        """Tooling plan E: out/labels.json holds every exit label of exits.json, as a label of type `exit` with the
        exit's id, on the first run and on a run whose labels.json has none; the decorator's own placement is kept."""
        with open(self.path('out', 'labels.json')) as fh:
            doc = json.load(fh)
        self.assertEqual([(l['id'], l['type']) for l in doc['labels']], [('exit.zone_line:z1', 'exit')])
        self.write(labels=(FX.SHOP,), px=True)
        moved = {**doc['labels'][0], 'label': {**doc['labels'][0]['label'], 'offset': [8, 8]}}
        sandbox.take_out(self.b, self.repo.root, role='decorator')
        folder = sandbox.build(self.b, self.repo.root, pin=False, role='decorator', force=True)
        with open(os.path.join(folder, 'out', 'labels.json')) as fh:
            self.assertEqual([l['id'] for l in json.load(fh)['labels']], [FX.SHOP['id'], 'exit.zone_line:z1'])
        FX.write_json(os.path.join(folder, 'out', 'labels.json'), {'units': 'px', 'labels': [moved]})
        sandbox.take_out(self.b, self.repo.root, role='decorator')
        folder = sandbox.build(self.b, self.repo.root, pin=False, role='decorator', force=True)
        with open(os.path.join(folder, 'out', 'labels.json')) as fh:
            self.assertEqual(json.load(fh)['labels'], [moved])

    def test_prepared_decor_has_the_drawings_areas(self):
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:
            fh.write(TS.PX_DRAWING)
        folder = sandbox.build(self.b, self.repo.root, pin=False, role='decorator', force=True)
        p = os.path.join(folder, 'decor.svg')
        self.assertEqual(LY.areas_of(LY.parse(p)), [('market-street', 'Market Street')])
        self.assertEqual(SR.read_decor(p, self.repo.root).errors, [])
        with open(os.path.join(folder, 'labels.json')) as fh:
            self.assertEqual(json.load(fh), {'units': 'px', 'labels': []})


HEIGHTS = {0: TC.street(lambda x, y: np.zeros_like(x)), 1: TC.street(lambda x, y: np.full_like(x, 5.0))}


class ComposeTests(unittest.TestCase):
    def same(self, drawing_text, kind, decor=None):
        """The composed picture of a drawing in map units and of its px conversion, as arrays, and the second's root."""
        pics = []
        for conv in (lambda t, k: t, lambda t, k: LY.to_px(t, k, '')):
            with TC.TempRepo() as repo:
                repo.code()
                b = repo.bundle(conv(drawing_text, 'drawing'), HEIGHTS, theme=kind,
                                decor=conv(decor, 'decor') if decor else None)
                root = etree.parse(compose.build(b, repo.root)).getroot()
                with Image.open(os.path.join(b.zone, 'map.png')) as im:
                    pics.append(np.asarray(im.convert('RGB')).astype(int))
        return pics, root

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    def test_old_and_px_drawings_compose_to_the_same_map(self):
        (a, b), root = self.same(TC.TERRACES, 'town', TC.GATE_FLIGHT)
        self.assertLessEqual(np.abs(a - b).max(), 8)
        self.assertEqual(root.get('viewBox'), '0 0 512 512')
        ids = [e.get('id') for e in compose.by_id(root, 'walls.gen.L0')]
        self.assertIn('wall-1', ids)
        wall = compose.by_id(root, 'wall-2')
        self.assertEqual((wall.get('data-name'), wall.get('data-area')), ('wall.mid', 'unsorted'))

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    def test_every_shape_reaches_the_map(self):
        for name in SHAPES:
            with self.subTest(name), TC.TempRepo() as repo:
                repo.code()
                b = repo.bundle(drawing(area(TS.PX_FLOOR, piece(name, 'wall-1', 'rm-s-wall_built'))), HEIGHTS)
                compose.build(b, repo.root)
                with Image.open(os.path.join(b.zone, 'map.png')) as im:
                    k = im.width / 2048
                    a = np.asarray(im.convert('RGB')).astype(int)
                part = a[int(100 * k):int(210 * k), int(190 * k):int(370 * k)]
                self.assertGreater((part.sum(-1) < 300).sum(), 30)

    @unittest.skipUnless(HAVE_RSVG, 'needs rsvg-convert')
    def test_the_class_decides_the_wobble(self):
        """Brick: `wall_built` stays as drawn, in a field too. Rock: `wall` wobbles, in a town too, and keeps its name."""
        text = drawing(area(TS.PX_FLOOR, piece('line', 'wall-1', 'rm-s-wall_built'),
                            piece('circle', 'wall-2', 'rm-s-wall', data_name='the pit')))
        for kind in ('field', 'town'):
            with TC.TempRepo() as repo:
                repo.code()
                b = repo.bundle(text, HEIGHTS, theme=kind)
                root = etree.parse(compose.build(b, repo.root)).getroot()
            self.assertEqual(LY.local(compose.by_id(root, 'wall-1')), 'line')
            pit = compose.by_id(root, 'wall-2')
            self.assertEqual((LY.local(pit), pit.get('class'), pit.get('data-name'), pit.get('data-area')),
                             ('path', 'rm-f-ink', 'the pit', 'market-street'))
            self.assertEqual(pit.get('d').count('Z'), 2)                         # a band: outer and inner ring


class WobbleTests(unittest.TestCase):
    def test_a_closed_wall_has_no_seam(self):
        t = np.linspace(0, 2 * np.pi, 33)
        ring = [(50 + 10 * math.cos(a), 50 + 10 * math.sin(a)) for a in t[:-1]]
        d = D.wobble_d(ring + ring[:1], TC.TOKENS, 'seed', closed=True)
        outer, inner = (pts for pts, _ in SR.path_rings(d))
        for r in (outer, inner):
            steps = [math.dist(a, b) for a, b in zip(r, r[1:] + r[:1])]
            self.assertLess(max(steps), 0.8)                                      # the last point meets the first
        band = Polygon(outer).symmetric_difference(Polygon(inner))
        self.assertFalse(band.contains(Point(50, 50)))



@unittest.skipUnless(HAVE_RSVG, 'rsvg-convert not installed')
class DecorComposeTests(FX.Decorator):
    def compose(self, decor):
        self.write(decor=decor)
        for name in ('decor.svg', 'labels.json'):
            shutil.copyfile(self.path('out', name), os.path.join(self.b.zone, name))
        return etree.parse(compose.build(self.b, self.repo.root)).getroot()

    def test_decor_goes_on_top(self):
        root = self.compose(FX.DECOR)
        ids = lambda gid: [e.get('id') for e in compose.by_id(root, gid)]
        self.assertEqual(ids('buildings.gen.landmarks'), ['fountain'])
        self.assertEqual(ids('decorations.gen.decor'), ['planter', 'counter'])
        self.assertIn('agent:shop', [e.get('id') for e in root.iter() if e.get('id')])
        info = self.b.read_json('compose', 'compose.json')
        self.assertEqual(info['decor_skipped'], [])
        self.assertNotIn('ramps', info['tone'])

    def test_stairs_and_door_symbols_are_skipped_and_named(self):
        """A `stairs` or `doors` group in decor.svg is skipped and named in compose.json; their map.svg groups stay
        in the layer contract, empty (plan A.6)."""
        root = self.compose(FX.OLD_DECOR)
        self.assertEqual(self.b.read_json('compose', 'compose.json')['decor_skipped'], ['stairs', 'doors'])
        for gid in ('steps.gen.stairs', 'buildings.gen.doors'):
            g = compose.by_id(root, gid)
            self.assertEqual([c for c in g if isinstance(c.tag, str)], [], gid)
        self.assertFalse([e for e in root.iter() if (e.get('id') or '').startswith(('flight.', 'door.east'))])

    def test_decorator_preview(self):
        self.write()
        png = compose.build(self.b, self.repo.root, preview=True, png_size=512, role='decorator')
        self.assertEqual(png, self.path('preview', 'map.png'))
        self.assertFalse(os.path.exists(os.path.join(self.b.zone, 'map.svg')))
        self.assertFalse(os.path.exists(self.path('preview.log')))           # previews are not counted


class TracedPieceIds(unittest.TestCase):
    """Plan D.2: a drawing piece may keep a traced line's id from walls.svg, with the cut suffixes."""

    def test_a_traced_id_is_a_drawing_piece(self):
        for ok in ('wall-t3f9a', 'wall-t3f9ax2', 'ledge-t3f9a', 'wall-t3f9a.2', 'wall-t3f9a.2.1', 'wall-388',
                   'wall-388.1', 'floor-149'):
            self.assertTrue(LY.PIECE.match(ok), ok)
        for bad in ('wall-t', 'wall-tz9', 'wall-t3f9a.', 'wall-3f9a', 'north-wall', 'wall-t3f9ax'):
            self.assertFalse(LY.PIECE.match(bad), bad)


if __name__ == '__main__':
    unittest.main()
