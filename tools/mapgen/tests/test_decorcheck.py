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
<rect id="planter" class="rm-m-decoration" x="60" y="50" width="10" height="10"/>
<path id="counter" class="rm-m-detail" d="M185,50 L185,90"/>
</g>
<g id="stairs">
<g id="flight.east"><desc>treads seen as straight lines in the texture map</desc>{flight}</g>
</g>
<g id="doors"><use id="door.east" href="#rm-door" x="217" y="68.75" width="6" height="2.5"/></g>
</svg>
'''
DOORS = '<g id="doors"><use id="door.east" href="#rm-door" x="217" y="68.75" width="6" height="2.5"/></g>\n'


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
        self.assertLessEqual({'skill', 'decorator.notes.json', 'drawing.svg', 'brief.md',
                              'exits.json', 'gamemap.webp'}, names)
        self.assertFalse({'cartographer.notes.json', 'walkable.geojson', 'unwalked.json'} & names)
        self.assertIn('decorating.md', os.listdir(self.path('skill')))
        self.assertFalse(os.access(self.path('drawing.svg'), os.W_OK))
        self.assertEqual(sandbox.role_of(self.folder).name, 'decorator')
        self.assertEqual(sandbox.verify(self.folder, self.repo.root, pin=False), [])

    def test_needs_the_drawing(self):
        os.remove(os.path.join(self.b.zone, 'drawing.svg'))
        with self.assertRaises(SystemExit):
            sandbox.build(self.b, self.repo.root, pin=False, role='decorator', force=True)


class CheckTests(Decorator):
    DOOR = '<use id="door.east" href="#rm-door" x="217" y="68.75" width="6" height="2.5"/>'

    def with_doors(self, *doors):
        return DECOR.replace(DOORS, '').replace('</svg>', f'<g id="doors">{"".join(doors)}</g>\n</svg>')

    def test_a_door_symbol_in_every_opening(self):
        """SPEC 18, 28: the cartographer leaves the opening, the decorator draws a symbol in each one."""
        self.assertEqual(self.errors(decor=self.with_doors(self.DOOR)), [])
        for decor in (self.with_doors(), DECOR.replace(DOORS, '')):
            (c, m), = self.errors(decor=decor)
            self.assertEqual((c, 'door._1: no door symbol' in m), ('doors', True), m)
        got = self.errors(decor=self.with_doors(self.DOOR.replace('x="217"', 'x="100"')))
        self.assertEqual(sorted(c for c, _ in got), ['doors', 'doors'], got)
        self.assertTrue(any('no door within' in m for _, m in got), got)
        (c, m), = self.errors(decor=self.with_doors(self.DOOR, '<rect class="rm-m-detail" x="219" y="68" width="2" '
                                                                'height="4"/>'))
        self.assertEqual((c, 'holds only the `door` stencil' in m), ('structure', True), m)
        (c, m), = self.errors(decor=DECOR.replace('<path id="counter"', self.DOOR.replace('east', 'twice')
                                                  + '<path id="counter"'))
        self.assertEqual((c, 'go in `doors`' in m), ('structure', True), m)

    def test_a_door_symbol_the_drawing_has_is_not_drawn_twice(self):
        path = os.path.join(self.b.zone, 'drawing.svg')
        with open(path, 'w') as fh:
            fh.write(DRAWING.replace('<g id="decorations"/>', f'<g id="doors">{self.DOOR.replace("east", "old")}</g>'
                                                              '<g id="decorations"/>'))
        self.approve()
        self.folder = sandbox.build(self.b, self.repo.root, pin=False, role='decorator', force=True)
        self.assertEqual(self.errors(decor=self.with_doors()), [])          # the old symbol counts for its door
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
        """SPEC 20, 28: a change to the approved drawing recorded as pending the owner's re-check passes, with no
        warning to the decorator (the owner approves at the PR; `next` and `stale` say so), and is no problem for
        `notes`; an unrecorded change is an error."""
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
        self.assertFalse([w for w in r['warnings'] if w[0] == 'floorplan'], r['warnings'])
        self.assertEqual(notes.problems(self.b), [])
        from tools.mapgen import cli
        self.assertEqual(cli.pending_lines(self.b), ["cartographer: pending the owner's check (at the PR): stairs "
                                                     "removed, 2026-12-15"])

    def test_pending_without_approval(self):
        """SPEC 21: a drawing marked pending is accepted even when it was never approved (a queue run builds on its
        own cartographer's output)."""
        blob = sandbox.git_blob(os.path.join(self.b.zone, 'drawing.svg'))
        write_json(os.path.join(self.b.zone, 'cartographer.status.json'), {
            'format': 'remapster-status/1', 'role': 'cartographer', 'state': 'pending',
            'pending': [{'by': 'runner', 'at': '2026-12-15', 'what': 'queue run', 'outputs': {'drawing.svg': blob}}]})
        self.write()
        r = decorcheck.check(self.b, *decorcheck._paths(self.folder), self.repo.root)
        self.assertEqual([c for c, _, _ in r['errors']], [])
        self.assertFalse([w for w in r['warnings'] if w[0] == 'floorplan'], r['warnings'])

    def test_approval(self):
        self.approve('0' * 40)
        self.assertIn('floorplan', [c for c, _ in self.errors()])
        os.remove(os.path.join(self.b.zone, 'cartographer.status.json'))
        self.assertTrue(any('no owner approval' in m for c, m in self.errors()))

    def test_labels(self):
        cases = [({**SHOP, 'anchor': {'map': [300, 300]}}, 'off any floor region'),
                 ({**STREET, 'note': ''}, 'no `note`'),
                 ({**STREET, 'anchor': {'map': [60, 20]}}, 'crosses a `walls` line'),
                 ({**STREET, 'anchor': {'map': [60, 48]}}, 'a grid line runs through its text (the line between rows 1 and 2, y = 192 px)'),
                 ({**SHOP, 'room': 7}, 'not in that room'),
                 ({k: v for k, v in SHOP.items() if k != 'room'}, 'say so with "room"'),
                 ({**STREET, 'note': 'I know this street'}, 'does not start with a source'),
                 ({**STREET, 'note': 'gamemap: as on Spalose map'}, 'traces the art')]
        for lab, want in cases:
            others = [x for x in (SHOP, STREET) if x['id'] != lab['id']]
            msgs = [m for c, m in self.errors(labels=[lab, *others])]
            self.assertTrue(any(want in m for m in msgs), (want, msgs))
        self.assertTrue(any('duplicate label id street' in m for c, m in self.errors(labels=[SHOP, STREET, STREET])))

    def test_leaders_are_optional(self):
        """A label may have no leader; one that has a leader ends on floor."""
        bare = {k: v for k, v in SHOP.items() if k != 'leader'}
        self.assertEqual(self.errors(labels=[bare, STREET]), [])
        off = {**STREET, 'anchor': {'map': [300, 30]}}
        self.assertEqual([c for c, m in self.errors(labels=[SHOP, off]) if 'off any floor' in m], [])
        msgs = [m for c, m in self.errors(labels=[SHOP, {**off, 'leader': {'points': [[0, 10]]}}])]
        self.assertTrue(any('off any floor region' in m for m in msgs), msgs)

    def test_grid_lines(self):
        """The text box sits between two horizontal grid lines (32 map units from 16, as compose draws them), in
        map units and in px."""
        self.assertEqual(decorcheck.grid_lines_through(box(20, 50, 60, 78)), [])
        self.assertEqual(decorcheck.grid_lines_through(box(20, 70, 60, 90)), [80.0])
        self.assertEqual(decorcheck.grid_lines_through(box(20, 80, 60, 90)), [])          # touching a line is fine
        self.assertEqual(decorcheck.grid_lines_through(box(500, 70, 510, 90)), [])        # beside the grid
        across = {**STREET, 'anchor': {'map': [60, 48]}}
        self.write(labels=[SHOP, across], px=True)
        r = decorcheck.run(self.b, self.folder, self.repo.root, count=False)
        msgs = [e['message'] for e in r['errors'] if 'grid line' in e['message']]
        self.assertEqual(len(msgs), 1, r['errors'])
        self.assertIn('(the line between rows 1 and 2, y = 192 px)', msgs[0])     # the same in px
        self.assertEqual(decorcheck.grid_line_name(16), 'the top line of row 1, y = 64 px')
        self.assertEqual(decorcheck.grid_line_name(496), 'the bottom line of row 15, y = 1984 px')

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
