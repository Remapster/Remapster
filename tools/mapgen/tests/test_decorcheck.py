"""SPEC 19, 20: the decorator's sandbox, decorcheck (stairs included), agent-out and compose with decor.svg, and the
preview cap of both roles, on the synthetic street of test_sandbox."""
import json
import os
import shutil
import unittest

import numpy as np
from lxml import etree
from shapely.geometry import box

from tools.mapgen import bundle, compose, decorcheck, imgio, notes, sandbox
from tools.mapgen import layout as LY
from tools.mapgen.bundle import feature
from tools.mapgen.tests import test_compose as TC
from tools.mapgen.tests import test_sandbox as TS

HAVE_RSVG = shutil.which('rsvg-convert') is not None
ROOM = 'M150,40 L200,40 L200,100 L150,100 Z'
DRAWING = TS.DRAWING.replace('<g id="walls">', f'<g id="interiors"><path id="room.5" class="rm-m-detail" d="{ROOM}"/>'
                             '</g>\n<g id="walls">').replace('</svg>', '<g id="decorations"/>\n</svg>')
DECOR_T = TC.HEAD + '''
<g id="landmarks"><rect id="fountain" class="rm-f-water_city rm-m-water_edge" x="90" y="60" width="10" height="10"/></g>
<g id="decorations">
<rect id="planter" class="rm-m-decoration" x="60" y="50" width="10" height="10" data-explains="floor.0.planter"/>
<path id="counter" class="rm-m-detail" d="M185,50 L185,90" data-explains="counter-note"/>
</g>
<g id="stairs">
<g id="flight.east"><desc>treads seen as straight lines in the texture map</desc>{flight}</g>
</g>
</svg>
'''


def treads(xs, y0=30, y1=50):
    """rm-m-step lines across the street at each x, from y0 to y1."""
    return '<path class="rm-m-step" d="' + ' '.join(f'M{x},{y0} L{x},{y1}' for x in xs) + '"/>'


# The street climbs east from x 110 to 130 (0.3 yalm per yalm, a yalm is a map unit); the flight covers it.
GOOD_FLIGHT = treads(range(112, 130, 2))
DECOR = DECOR_T.replace('{flight}', GOOD_FLIGHT)
SHOP = {'id': 'shop', 'type': 'building', 'anchor': {'map': [175, 70]}, 'room': 5,
        'label': {'text': 'Shop', 'offset': [0, 30]}, 'leader': {'points': [[0, 10]]}, 'note': 'gamemap: printed at (175, 95)'}
STREET = {'id': 'street', 'type': 'place', 'anchor': {'map': [60, 30]}, 'label': {'text': 'Street'},
          'note': 'brief: the street'}


def piece(fid, geom, **kw):
    props = dict(level=0, h=[0, 1], area_yalm2=geom.area, layers=['ground'], source='main',
                 reason='not reached: raised, blocked or closed off', context=False, water=False, walkable=False)
    props.update(kw)
    return feature(fid, 'floor', geom, **props)


def write_json(path, doc):
    with open(path, 'w') as fh:
        json.dump(doc, fh)


class Decorator(unittest.TestCase):
    """A street with a room (sub-area 5), a planter nobody walks, the way past the exit, an approved drawing and a
    draw note; the decorator's sandbox built from it."""

    def setUp(self):
        self.repo = TC.TempRepo().__enter__()
        self.repo.code()
        self.b = b = TS.make_map(self.repo)
        imgio.write_height(b.zone, 'heightmap.L0', TC.street(lambda x, y: np.clip((x - 110) * 0.3, 0, 6)), {'level': 0})
        b.write_features([feature('walkable.0.a', 'walkable', box(20, 20, 220, 120), level=0, piece=0, h=[0, 6]),
                          feature('interior.5', 'interior', box(150, 40, 200, 100), level=0, sub_area=5, h=[0, 0])],
                         'geometry', 'walkable.geojson')
        os.makedirs(b.extract)
        bundle.write_geojson(os.path.join(b.extract, 'floor.geojson'), [
            piece('floor.0.planter', box(60, 50, 70, 60)),
            piece('floor.0.way', box(10, 62, 17, 78), context=True,
                  reason='past an exit: the way on beyond the zone line')])
        with open(os.path.join(b.zone, 'drawing.svg'), 'w') as fh:
            fh.write(DRAWING)
        self.approve()
        write_json(os.path.join(b.zone, 'decorator.notes.json'), {
            'format': 'remapster-notes/1', 'role': 'decorator', 'notes': [
                {'id': 'counter-note', 'by': 'owner', 'at': '2026-12-15', 'kind': 'draw', 'text': 'a counter',
                 'applies_to': {'sub_area': 5, 'box': [180, 50, 195, 90]}}]})
        self.folder = sandbox.build(b, self.repo.root, pin=False, role='decorator')

    def tearDown(self):
        sandbox._unlock(self.repo.root)
        self.repo.__exit__()

    def approve(self, blob=None):
        write_json(os.path.join(self.b.zone, 'cartographer.status.json'), {
            'format': 'remapster-status/1', 'role': 'cartographer', 'state': 'approved',
            'approvals': [{'by': 'owner', 'at': '2026-12-15', 'what': 'test', 'commit': 'x',
                           'outputs': {'drawing.svg': blob or sandbox.git_blob(os.path.join(self.b.zone,
                                                                                         'drawing.svg'))}}]})

    def path(self, *p):
        return os.path.join(self.folder, *p)

    def write(self, decor=DECOR, labels=(SHOP, STREET), px=False):
        """The outputs, in map units as the cases here give them (the checks read both), or as an agent does, in px."""
        doc = {'labels': list(labels)}
        if px:
            decor, doc = LY.to_px(decor, 'decor', ''), LY.px_labels(json.dumps(doc))
        with open(self.path('out', 'decor.svg'), 'w') as fh:
            fh.write(decor)
        write_json(self.path('out', 'labels.json'), doc)

    def errors(self, **kw):
        self.write(**kw)
        r = decorcheck.check(self.b, *decorcheck._paths(self.folder), self.repo.root)
        return [(c, m) for c, m, _ in r['errors']]


class SandboxTests(Decorator):
    def test_inputs(self):
        names = set(os.listdir(self.folder))
        self.assertLessEqual({'skill', 'decorator.notes.json', 'drawing.svg', 'unwalked.json', 'brief.md',
                              'exits.json', 'gamemap.webp'}, names)
        self.assertFalse({'cartographer.notes.json', 'walkable.geojson'} & names)
        self.assertIn('decorating.md', os.listdir(self.path('skill')))
        self.assertFalse(os.access(self.path('drawing.svg'), os.W_OK))
        with open(self.path('unwalked.json')) as fh:
            pieces = {p['id']: p for p in json.load(fh)['pieces']}
        self.assertIsNone(pieces['floor.0.planter']['explained_by'])
        self.assertIn('zone_line.z1', pieces['floor.0.way']['explained_by'])
        self.assertEqual(sandbox.role_of(self.folder).name, 'decorator')
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])

    def test_needs_the_drawing(self):
        os.remove(os.path.join(self.b.zone, 'drawing.svg'))
        with self.assertRaises(SystemExit):
            sandbox.build(self.b, self.repo.root, pin=False, role='decorator', force=True)


class CheckTests(Decorator):
    DOOR = '<use id="door.east" href="#rm-door" x="217" y="68.75" width="6" height="2.5"/>'

    def with_doors(self, *doors):
        return DECOR.replace('</svg>', f'<g id="doors">{"".join(doors)}</g>\n</svg>')

    def test_door_symbols_are_optional_and_stand_at_doors(self):
        """SPEC 18: the cartographer leaves the opening, the decorator may draw the symbol in it."""
        self.assertEqual(self.errors(decor=self.with_doors(self.DOOR)), [])
        self.assertEqual(self.errors(decor=self.with_doors()), [])
        (c, m), = self.errors(decor=self.with_doors(self.DOOR.replace('x="217"', 'x="100"')))
        self.assertEqual((c, 'no door within' in m), ('doors', True), m)
        (c, m), = self.errors(decor=self.with_doors('<rect class="rm-m-detail" x="219" y="68" width="2" height="4"/>'))
        self.assertEqual((c, 'holds only the `door` stencil' in m), ('structure', True), m)
        (c, m), = self.errors(decor=DECOR.replace('<path id="counter"', self.DOOR + '<path id="counter"'))
        self.assertEqual((c, 'go in `doors`' in m), ('structure', True), m)

    def test_a_door_symbol_the_drawing_has_is_not_drawn_twice(self):
        path = os.path.join(self.b.zone, 'drawing.svg')
        with open(path, 'w') as fh:
            fh.write(DRAWING.replace('<g id="decorations"/>', f'<g id="doors">{self.DOOR.replace("east", "old")}</g>'
                                                              '<g id="decorations"/>'))
        self.approve()
        self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='decorator', force=True)
        self.assertEqual(self.errors(), [])
        (c, m), = self.errors(decor=self.with_doors(self.DOOR))
        self.assertEqual((c, 'already has a door symbol' in m), ('doors', True), m)

    def test_line_styles_come_from_the_classes(self):
        line = 'class="rm-m-detail" d="M185,50 L185,90"'
        self.assertIn(line, DECOR)
        trail = line.replace('rm-m-detail', 'rm-m-trail')               # the style guide's dashed line
        self.assertEqual(self.errors(decor=DECOR.replace(line, trail)), [])
        for soft in (line + ' stroke-dasharray="1 1"', trail + ' stroke-dasharray="1 1"', line + ' opacity="0.4"',
                     line + ' stroke-opacity="0.6"', line.replace('rm-m-detail', 'rm-f-edge_glow'),
                     line + ' fill="url(#rm-hatch-mountain-m)"', line.replace('rm-m-detail', 'rm-f-mountain_wash')):
            with self.subTest(soft=soft):
                got = self.errors(decor=DECOR.replace(line, soft))
                self.assertEqual([c for c, _ in got], ['plain lines'], got)
                self.assertIn('counter', got[0][1])
        one_way = '<path class="rm-m-decoration rm-c-one_way" d="M100,25 L104,25"/>'
        self.assertEqual(self.errors(decor=DECOR.replace('<path id="counter"', one_way + '<path id="counter"')), [])

    def test_good_decor_passes(self):
        self.assertEqual(self.errors(), [])
        self.write()
        r = decorcheck.check(self.b, *decorcheck._paths(self.folder), self.repo.root)
        rows = {x['id']: x['by'] for x in r['measures']['explained']}
        self.assertEqual(rows, {'floor.0.planter': ['planter'], 'floor.0.way': ['exit label zone_line.z1']})

    def test_unexplained_floor_and_note(self):
        bare = DECOR.replace(' data-explains="floor.0.planter"', '').replace(' data-explains="counter-note"', '')
        msgs = [m for c, m in self.errors(decor=bare) if c == 'explained']
        self.assertTrue(any('floor.0.planter' in m for m in msgs))
        self.assertTrue(any('counter-note' in m for m in msgs))
        far = DECOR.replace('x="60" y="50"', 'x="120" y="100"')          # named, but away from the planter
        self.assertTrue(any('too far' in m for c, m in self.errors(decor=far)))
        self.assertTrue(any('nothing' in m or 'no piece' in m
                            for c, m in self.errors(decor=DECOR.replace('floor.0.planter', 'floor.0.planter x'))))

    def test_rooms_need_no_decor(self):
        """SPEC 18: a piece in a sub-area's room, or in a passage drawn in `interiors`, needs nothing; a `draw` note in
        a room is still required."""
        path = os.path.join(self.b.extract, 'floor.geojson')
        bundle.write_geojson(path, bundle.read_geojson(path) + [piece('floor.0.strip', box(186, 50, 198, 90), sub_area=5)])
        self.assertEqual(self.errors(), [])
        doc = {p['id']: p['explained_by'] for p in decorcheck.unwalked_doc(self.b, self.repo.root)['pieces']}
        self.assertEqual(doc['floor.0.strip'], 'in a room: none needed')
        self.assertIsNone(doc['floor.0.planter'])
        self.write()
        r = decorcheck.check(self.b, *decorcheck._paths(self.folder), self.repo.root)
        rows = {x['id']: (x['by'], x['in_room']) for x in r['measures']['explained']}
        self.assertEqual(rows['floor.0.strip'], ([], True))
        self.assertEqual(rows['floor.0.planter'], (['planter'], False))
        msgs = [m for c, m in self.errors(decor=DECOR.replace(' data-explains="counter-note"', ''))]
        self.assertEqual(len(msgs), 1)
        self.assertIn('counter-note', msgs[0])

    def test_a_passage_drawn_as_a_room_needs_no_decor(self):
        from shapely.geometry import Polygon
        d = decorcheck.DC.Drawing()
        d.floors, d.interiors = {0: box(0, 0, 50, 50)}, box(60, 0, 80, 20)
        p = {'sub_area': None, 'context': False, 'level': 0, 'geom': box(62, 2, 70, 10)}
        self.assertTrue(decorcheck.in_room(p, d))
        self.assertFalse(decorcheck.in_room({**p, 'level': 1}, d))             # a walkway over the passage
        self.assertFalse(decorcheck.in_room({**p, 'geom': box(2, 2, 9, 9)}, d))
        d.interiors = Polygon()
        self.assertFalse(decorcheck.in_room(p, d))

    def test_water(self):
        """SPEC 23: decor water lies inside the water seen from above and off the drawn floor (1 yalm of slack)."""
        def with_water(d):
            return DECOR.replace('<g id="landmarks">', f'<g id="water"><path id="sea" class="rm-f-water" d="{d}"/></g>'
                                 '\n<g id="landmarks">')
        sea = 'M221,20 L300,20 L300,120 L221,120 Z'
        self.assertIn(('water', 'decor.svg draws water, but no water shows from above on this map (no '
                       'extract/water.webp)'), self.errors(decor=with_water(sea)))
        x, y = TC.grid_xy()
        w = np.where((x > 220) & (x < 300) & (y > 10) & (y < 130), -2.0, np.nan).astype(np.float32)
        imgio.write_height(self.b.extract, 'water', w, {})
        self.assertEqual(self.errors(decor=with_water(sea)), [])
        self.assertEqual(self.errors(decor=with_water('M222,20 L300,20 L300,120 L222,120 Z')), [])
        msgs = [m for c, m in self.errors(decor=with_water('M200,20 L330,20 L330,120 L200,120 Z')) if c == 'water']
        self.assertEqual(len(msgs), 2, msgs)
        self.assertTrue(any('outside the water seen from above' in m for m in msgs))
        self.assertTrue(any('over the drawn floor' in m for m in msgs))

    def test_floorplan_is_the_cartographers(self):
        for bad in (DECOR.replace('rm-m-decoration', 'rm-m-wall_built'),            # a wall class
                    DECOR.replace('id="fountain"', 'id="wall.out"'),               # an id of the drawing
                    DECOR.replace('<g id="landmarks">', '<g id="floor-L0">')):     # a floorplan group
            self.assertIn('structure', [c for c, _ in self.errors(decor=bad)], bad[:60])

    def test_stairs(self):
        """A flight on the slope passes; one across the slope, on flat floor or off the floor fails; treads only in
        flights, steps only in `stairs`."""
        self.write()
        r = decorcheck.check(self.b, *decorcheck._paths(self.folder), self.repo.root)
        self.assertEqual([(x['id'], x['treads'], x['level']) for x in r['measures']['stairs']], [('flight.east', 9, 0)])
        self.assertTrue(3.0 < r['measures']['stairs'][0]['rise_yalm'] < 6.0)
        cases = [(''.join(f'<path class="rm-m-step" d="M112,{y} L128,{y}"/>' for y in range(30, 50, 2)), 'off square'),
                 (treads(range(40, 58, 2)), 'flat floor'),
                 (treads(range(112, 130, 2), 125, 140), 'off the drawn floor')]
        for flight, want in cases:
            msgs = [m for c, m in self.errors(decor=DECOR_T.replace('{flight}', flight)) if c == 'stairs']
            self.assertTrue(any(want in m for m in msgs), (want, msgs))
        for bad in (DECOR.replace('<g id="flight.east">', '<g>'),                          # a flight with no id
                    DECOR.replace('<g id="stairs">', '<g id="stairs">' + treads([114])),    # a tread outside a flight
                    DECOR.replace('class="rm-m-step"', 'class="rm-m-detail"'),            # not a step
                    DECOR.replace('rm-m-decoration', 'rm-m-step'),                        # a step in decorations
                    DECOR.replace('<g id="stairs">', '<g id="steps">')):
            self.assertIn('structure', [c for c, _ in self.errors(decor=bad)], bad[-300:])

    def test_stairs_heights_from_a_layer(self):
        """Where the level height map has no height under a flight (a stairway past an exit), the extracted layer's
        is read; with neither, the flight is on no rising floor."""
        ramp = lambda x, y: np.clip((x - 110) * 0.3, 0, 6)
        imgio.write_height(self.b.zone, 'heightmap.L0', TC.street(lambda x, y: np.where(x < 100, ramp(x, y), np.nan)),
                           {'level': 0})
        self.assertTrue(any('flat floor' in m for c, m in self.errors() if c == 'stairs'))
        imgio.write_height(self.b.extract, 'heightmap.ground', TC.street(ramp), {'layer': 'ground'})
        self.assertEqual(self.errors(), [])

    def test_floorplan_change_pending_recheck(self):
        """SPEC 20: a change to the approved drawing recorded as pending the owner's re-check is a warning for the
        decorator and no problem for `notes`; an unrecorded change is an error."""
        old = sandbox.git_blob(os.path.join(self.b.zone, 'drawing.svg'))
        self.approve('0' * 40)
        self.assertIn('floorplan', [c for c, _ in self.errors()])
        self.assertTrue(notes.problems(self.b))
        path = os.path.join(self.b.zone, 'cartographer.status.json')
        with open(path) as fh:
            doc = json.load(fh)
        doc['pending'] = [{'by': 'test', 'at': '2026-12-15', 'what': 'stairs removed', 'outputs': {'drawing.svg': old}}]
        write_json(path, doc)
        self.assertEqual(self.errors(), [])
        r = decorcheck.check(self.b, *decorcheck._paths(self.folder), self.repo.root)
        self.assertIn('pending', r['warnings'][0][1])
        self.assertEqual(notes.problems(self.b), [])

    def test_pending_without_approval(self):
        """SPEC 21: a drawing marked pending is accepted with a warning even when it was never approved (a queue run
        builds on its own cartographer's output)."""
        blob = sandbox.git_blob(os.path.join(self.b.zone, 'drawing.svg'))
        write_json(os.path.join(self.b.zone, 'cartographer.status.json'), {
            'format': 'remapster-status/1', 'role': 'cartographer', 'state': 'pending',
            'pending': [{'by': 'runner', 'at': '2026-12-15', 'what': 'queue run', 'outputs': {'drawing.svg': blob}}]})
        self.write()
        r = decorcheck.check(self.b, *decorcheck._paths(self.folder), self.repo.root)
        self.assertEqual([c for c, _, _ in r['errors']], [])
        self.assertIn('pending', r['warnings'][0][1])

    def test_approval(self):
        self.approve('0' * 40)
        self.assertIn('floorplan', [c for c, _ in self.errors()])
        os.remove(os.path.join(self.b.zone, 'cartographer.status.json'))
        self.assertTrue(any('no owner approval' in m for c, m in self.errors()))

    def test_labels(self):
        cases = [({**SHOP, 'anchor': {'map': [300, 300]}}, 'off any floor region'),
                 ({**SHOP, 'room': 7}, 'not in that room'),
                 ({k: v for k, v in SHOP.items() if k != 'room'}, 'say so with "room"'),
                 ({**STREET, 'note': 'I know this street'}, 'does not start with a source'),
                 ({**STREET, 'note': 'gamemap: as on Spalose map'}, 'traces the art')]
        for lab, want in cases:
            others = [x for x in (SHOP, STREET) if x['id'] != lab['id']]
            msgs = [m for c, m in self.errors(labels=[lab, *others])]
            self.assertTrue(any(want in m for m in msgs), (want, msgs))

    def test_rounds_and_agent_out(self):
        self.write(px=True)
        for _ in range(sandbox.ROUNDS):
            self.assertTrue(decorcheck.run(self.b, self.folder, self.repo.root)['passed'])
        with self.assertRaises(sandbox.RoundLimit):
            decorcheck.run(self.b, self.folder, self.repo.root)
        write_json(self.path('out', 'findings.json'), [{'id': 'stairs flight.a', 'text': 'a flight',
                                                         'applies_to': {'box': [400, 160, 480, 400]}}])
        self.assertEqual(sandbox.take_out(self.b, self.repo.root, role='decorator'), ['decor.svg', 'labels.json'])
        self.assertIsNotNone(decorcheck.zone_check(self.b, self.repo.root))
        st = notes.status(self.b, 'decorator')
        self.assertEqual(st['state'], 'review')
        self.assertEqual(st['findings'][0]['by'], 'decorator')
        self.assertEqual(LY.units_box(st['findings'][0]), [100, 40, 120, 100])      # kept in px, and says so
        self.assertIn('decorcheck passed', st['history'][-1]['what'])


@unittest.skipUnless(HAVE_RSVG, 'rsvg-convert not installed')
class ComposeTests(Decorator):
    def test_decor_goes_on_top(self):
        self.write()
        for name in ('decor.svg', 'labels.json'):
            shutil.copyfile(self.path('out', name), os.path.join(self.b.zone, name))
        root = etree.parse(compose.build(self.b, self.repo.root)).getroot()
        ids = lambda gid: [e.get('id') for e in compose.by_id(root, gid)]
        self.assertEqual(ids('buildings.gen.landmarks'), ['fountain'])
        self.assertEqual(ids('decorations.gen.decor'), ['planter', 'counter'])
        self.assertEqual(ids('steps.gen.stairs'), ['flight.east'])
        self.assertEqual(self.b.read_json('compose', 'compose.json')['tone']['ramps'], 1)
        self.assertIn('agent:shop', [e.get('id') for e in root.iter() if e.get('id')])

    def test_decorator_preview(self):
        self.write()
        png = compose.build(self.b, self.repo.root, preview=True, png_size=512, role='decorator')
        self.assertEqual(png, self.path('preview', 'map.png'))
        self.assertFalse(os.path.exists(os.path.join(self.b.zone, 'map.svg')))


class PreviewCapTests(Decorator):
    """SPEC 19: compose --preview runs at most sandbox.PREVIEWS times per round; verify enforces it from the log."""

    def test_cap_per_round(self):
        for _ in range(sandbox.PREVIEWS):
            sandbox.count_preview(self.folder)
        with self.assertRaises(sandbox.PreviewLimit):
            sandbox.count_preview(self.folder)
        self.write()
        decorcheck.run(self.b, self.folder, self.repo.root)                # a round: previews open again
        sandbox.count_preview(self.folder)
        self.assertEqual(sandbox.previews_by_round(self.folder), {1: 3, 2: 1})
        self.assertEqual(sandbox.process_problems(self.folder), [])

    def test_verify_reads_the_log(self):
        with open(self.path(sandbox.PREVIEW_LOG), 'w') as fh:
            fh.write('t preview before round 1\n' * (sandbox.PREVIEWS + 1))
        self.assertTrue(any('previews before round 1' in p for p in sandbox.process_problems(self.folder)))
        os.remove(self.path(sandbox.PREVIEW_LOG))
        with open(self.path('preview', 'map.png'), 'wb') as fh:
            fh.write(b'png')
        self.assertTrue(any('not logged' in p for p in sandbox.process_problems(self.folder)))

    def test_scripts_may_not_call_the_checks(self):
        with open(self.path('scratch', 'probe.py'), 'w') as fh:
            fh.write('from tools.mapgen import drawcheck\nprint(drawcheck.preview_check(b, f))\n')
        self.assertTrue(any('runs the pipeline code' in p for p in sandbox.process_problems(self.folder)))
        with open(self.path('scratch', 'probe.py'), 'w') as fh:
            fh.write('subprocess.run(["uv", "run", "python", "-m", "tools.mapgen", "compose", "245", "--preview"])\n')
        self.assertEqual(sandbox.process_problems(self.folder), [])


if __name__ == '__main__':
    unittest.main()
