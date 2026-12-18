"""drawcheck (SPEC.md 9.3) on a synthetic map, and the scripted drawing's axis snap.

The map: s = 1 (a map unit is a yalm). Level 0 is a street, x 10..110, y 10..50. Level 1 is a crossbar over it,
x 50..54, y 5..55, 5 yalm above it. An exit box sits on the east end, a door in the south edge and a home point inside.
"""
import json
import os
import tempfile
import unittest

import numpy as np
from shapely.geometry import LineString, Point, box

from tools.mapgen import bundle, drawcheck as DC
from tools.mapgen.tests import scripted, soup

STREET = (10, 10, 110, 50)
CROSS = (50, 5, 54, 55)


def poly_d(x0, y0, x1, y1):
    return f'M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z'


GRID = 1024


def heights(b, level, *parts, name=None):
    """A level height map (or, with name, a layer's) holding each (box, yalm or f(u, v)) on NaN, later ones on top."""
    v, u = (np.mgrid[0:GRID, 0:GRID] + 0.5) * 512 / GRID
    h = np.full((GRID, GRID), np.nan, np.float32)
    for (x0, y0, x1, y1), z in parts:
        m = (u >= x0) & (u <= x1) & (v >= y0) & (v <= y1)
        h[m] = z(u, v)[m] if callable(z) else z
    from tools.mapgen import imgio
    imgio.write_height(b.extract if name else b.zone, f'heightmap.{name or f"L{level}"}', h, {'level': level})


def make_map(root):
    b = bundle.Bundle('900', repo=root)
    fr = soup.frame()
    fr['record'] = {'scale': 5, 'off_x': 0, 'off_y': -512, 'file_id': 0}
    b.write_json(fr, 'frame.json')
    b.write_features([bundle.feature('walkable.0.a', 'walkable', box(*STREET), level=0, piece=0),
                      bundle.feature('walkable.1.a', 'walkable', box(*CROSS), level=1, piece=0)],
                     'geometry', 'walkable.geojson')
    b.write_features([bundle.feature('zone_line.z1', 'zone_line', box(108, 25, 112, 35), dest_zone=2, rid='z1', dir=[1, 0]),
                      bundle.feature('door.d1', 'door', box(29, 49.8, 31, 50.2), rid='d1'),
                      bundle.feature('marker.hand.homepoint_1.0', 'marker', Point(20, 20), marker='homepoint_1')],
                     'geometry', 'features.geojson')
    heights(b, 0, (STREET, 0.0))
    heights(b, 1, (CROSS, 5.0))
    return b


def svg(floor0=None, floor1=None, walls='', hidden='', doors='', extra_top='', order=None, interiors=''):
    floor0 = poly_d(*STREET) if floor0 is None else floor0
    floor1 = poly_d(*CROSS) if floor1 is None else floor1
    groups = {
        'floor-L0': f'<path class="rm-f-floor_built" d="{floor0}"/>' if floor0 else '',
        'floor-L1': f'<path class="rm-f-floor_built" d="{floor1}"/>' if floor1 else '',
        'interiors': f'<path class="rm-m-detail" d="{interiors}"/>' if interiors else '',
        'walls': f'<path class="rm-m-wall_built" d="{walls}"/>' if walls else '',
        'walls-hidden': f'<path class="rm-m-wall_built" d="{hidden}"/>' if hidden else '',
        'doors': doors}
    body = ''.join(f'<g id="{k}">{groups[k]}</g>' for k in (order or groups))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{extra_top}{body}</svg>'


# the good drawing: street edges with the exit gap (x 108..110 at y 25..35 is the east end) and a door gap; the
# crossbar's own edges, its sides over the street too; the street edge under the crossbar hidden
SIDES = ' M50,10 L50,50 M54,10 L54,50'
GOOD_WALLS = ('M10,10 L50,10 M54,10 L110,10 L110,24 M110,36 L110,50 L54,50 M50,50 L32,50 M28,50 L10,50 L10,10 '
              'M50,5 L54,5 L54,10 M54,50 L54,55 L50,55 L50,50 M50,10 L50,5' + SIDES)
GOOD_HIDDEN = 'M50,10 L54,10 M50,50 L54,50'


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.b = make_map(self.tmp.name)
        self.data = DC.Data(self.b)
        self.folder = os.path.join(self.tmp.name, 'agent-in')
        os.makedirs(os.path.join(self.folder, 'out'))

    def tearDown(self):
        self.tmp.cleanup()

    def check(self, text, **kw):
        p = os.path.join(self.folder, 'out', 'drawing.svg')
        with open(p, 'w') as fh:
            fh.write(text)
        return DC.check(DC.read_drawing(p), self.data, **kw)

    def errors(self, text):
        return sorted({c for c, _, _ in self.check(text)['errors']})

    def good(self, **kw):
        args = dict(walls=GOOD_WALLS, hidden=GOOD_HIDDEN)
        args.update(kw)
        return svg(**args)


class DrawcheckTests(Base):
    def test_good_drawing_passes(self):
        r = self.check(self.good())
        self.assertEqual(r['errors'], [])
        self.assertEqual(r['warnings'], [])
        self.assertEqual(r['measures']['L0']['coverage'], 1.0)

    # structure
    def test_forbidden_elements(self):
        self.assertIn('structure', self.errors(self.good(extra_top='<image href="x.png"/>')))
        self.assertIn('structure', self.errors(self.good(extra_top='<script>1</script>')))
        self.assertIn('structure', self.errors(self.good(extra_top='<text>hi</text>')))

    def test_unknown_class_and_style(self):
        bad = self.good().replace('rm-f-floor_built', 'my-floor', 1)
        self.assertIn('structure', self.errors(bad))
        self.assertIn('structure', self.errors(self.good().replace('<path class="rm-m-wall_built"',
                                                                   '<path style="stroke:red" class="rm-m-wall_built"', 1)))

    def test_group_order_and_unknown_group(self):
        self.assertIn('structure', self.errors(self.good(order=['floor-L0', 'floor-L1', 'walls-hidden', 'walls',
                                                                'doors'])))
        self.assertIn('structure', self.errors(self.good(extra_top='<g id="shading"/>')))

    def test_duplicate_ids_and_transforms(self):
        self.assertIn('structure', self.errors(self.good().replace('id="doors"', 'id="walls"')))
        self.assertIn('structure', self.errors(self.good().replace('<path class="rm-m-wall_built"',
                                                                   '<path transform="scale(2)" class="rm-m-wall_built"', 1)))

    def test_use_must_name_a_token_stencil(self):
        self.assertIn('structure', self.errors(self.good(doors='<use href="#rm-dragon" x="30" y="50"/>')))
        self.assertIn('structure', self.errors(self.good(doors='<use href="other.svg#rm-door" x="30" y="50"/>')))

    def test_path_data_that_does_not_parse(self):
        for bad in (' M0,0 A5,5 0 0 2 10,0', ' M0,0 L5', ' M0,0 X5,5', ' M0,0 L5,5 Z 3,3'):
            self.assertIn('structure', self.errors(self.good(walls=GOOD_WALLS + bad)), bad)

    def test_stairs_are_the_decorators(self):
        """SPEC 20: a `stairs` group, a step line or the stairs stencil in drawing.svg is a structure error."""
        treads = '<path class="rm-m-step" d="M71,12 L71,20 M73,12 L73,20"/>'
        for bad in (self.good(extra_top='').replace('</svg>', f'<g id="stairs">{treads}</g></svg>'),
                    self.good(doors=treads),
                    self.good(doors='<use href="#rm-stairs" x="73" y="16" width="6" height="6"/>')):
            r = self.check(bad)
            self.assertTrue(any(c == 'structure' and "decorator's" in m for c, m, _ in r['errors']), r['errors'])

    def test_water_is_the_decorators(self):
        """SPEC 23: water in drawing.svg is a structure error; an empty `water` group is dropped."""
        water = '<g id="water"><path class="rm-f-water" d="M71,12 L80,12 L80,20 Z"/></g>'
        r = self.check(self.good(extra_top='').replace('</svg>', f'{water}</svg>'))
        self.assertTrue(any(c == 'structure' and "water is the decorator's" in m for c, m, _ in r['errors']),
                        r['errors'])
        r = self.check(self.good(extra_top='').replace('</svg>', '<g id="water"/></svg>'))    # older drawings
        self.assertFalse(any(c == 'structure' for c, m, _ in r['errors']), r['errors'])

    def test_viewbox(self):
        self.assertIn('structure', self.errors(self.good().replace('0 0 512 512', '0 0 1024 1024')))

    # geometry
    def test_coverage(self):
        self.assertIn('coverage', self.errors(self.good(floor0=poly_d(10, 10, 100, 50))))
        self.assertIn('coverage', self.errors(self.good(floor1='')))

    def test_small_simplification_passes(self):
        # the floor drawn 0.4 yalm short of the edges and a little skewed: inside the core's 0.5 yalm
        f = 'M10.4,10.4 L109.6,10.2 L109.6,49.6 L10.4,49.6 Z'
        self.assertEqual(self.errors(self.good(floor0=f)), [])

    def test_roof(self):
        roof = poly_d(10, 10, 110, 50) + ' ' + poly_d(60, 52, 64, 56)
        self.assertEqual(self.errors(self.good(floor0=roof)), ['no roofs'])
        small = poly_d(10, 10, 110, 50) + ' ' + poly_d(60, 52, 61.5, 53.5)
        self.assertEqual(self.errors(self.good(floor0=small)), [])

    def test_spill_share(self):
        wide = poly_d(10, 10, 110, 50) + ' ' + poly_d(10, 52, 110, 54)       # thin strips: no roof, but spill
        self.assertIn('spill', self.errors(self.good(floor0=wide)))

    def test_walls_off_the_edge(self):
        shifted = 'M10,13 L110,13 M10,47 L110,47 M13,10 L13,50 M107,10 L107,24'
        self.assertIn('walls on the edge', self.errors(self.good(walls=shifted, hidden='')))

    def test_edge_covered(self):
        self.assertIn('edge covered', self.errors(self.good(walls='M10,10 L110,10', hidden='')))
        msg = [m for c, m, _ in self.check(self.good(walls='M10,10 L110,10', hidden=''))['errors'] if c == 'edge covered']
        self.assertRegex(msg[0], r"\d+ of \d+ edge points lie over 2.0 yalm from a wall, at most \d+ may, in \d+ stretches")

    def test_every_uncovered_stretch_is_listed_with_its_crop(self):
        """SPEC 22: every stretch of uncovered edge, not just the worst point, with its box and crop, one line each in
        the short report; the measures go to the details file."""
        with open(os.path.join(self.folder, 'out', 'drawing.svg'), 'w') as fh:
            fh.write(self.good(walls='M10,10 L110,10', hidden=''))
        r = DC.run(self.b, self.folder, count=False)
        st = r['measures']['edge_covered']['stretches']
        self.assertGreaterEqual(len(st), 2)                                   # the bottom and the sides
        self.assertEqual(sorted(st, key=lambda s: -s['length_yalm']), st)
        with open(os.path.join(self.folder, 'drawcheck.md')) as fh:
            md = fh.read()
        for s in st:
            self.assertTrue(os.path.exists(os.path.join(self.folder, s['crop'])))
            self.assertIn(f'{s["length_yalm"]} yalm of edge up to {s["max_yalm"]} yalm from a wall', md)
        self.assertNotIn('## Measures', md)
        with open(os.path.join(self.folder, DC.DETAILS)) as fh:
            self.assertIn('## Measures', fh.read())

    def test_exit_without_direction_uses_the_split(self):
        from shapely.geometry import MultiLineString
        b = box(100, 20, 110, 40)
        floor = box(*STREET)
        self.assertTrue(DC.blocked(b, None, MultiLineString([[(105, 15), (105, 45)]]), floor, 1.0))
        self.assertFalse(DC.blocked(b, None, MultiLineString([[(100, 20), (110, 20)]]), floor, 1.0))

    def test_exit_needs_floor_and_no_wall(self):
        closed = GOOD_WALLS.replace('L110,24 M110,36', 'L110,36')
        self.assertIn('exits', self.errors(self.good(walls=closed)))
        self.assertIn('exits', self.errors(self.good(floor0=poly_d(10, 10, 100, 50))))

    def test_door_needs_an_opening(self):
        shut = GOOD_WALLS.replace('L32,50 M28,50', 'L28,50')
        self.assertEqual(self.errors(self.good(walls=shut)), ['doors'])
        (m, at), = [(m, at) for c, m, at in self.check(self.good(walls=shut))['errors'] if c == 'doors']
        self.assertIn('leave an opening', m)
        self.assertEqual((round(at[0]), round(at[1])), (30, 50))
        # a door symbol is no opening, except on a finished map from before SPEC 18's rule
        old = self.good(walls=shut, doors='<use href="#rm-door" x="27" y="48.75" width="6" height="2.5"/>')
        self.assertEqual(self.errors(old), ['doors', 'walls and floors'])
        r = self.check(old, finished=True)
        self.assertEqual(r['errors'], [])
        self.assertEqual([c for c, _, _ in r['warnings']], ['walls and floors'])
        far = old.replace('x="27"', 'x="60"')
        self.assertEqual([c for c, _, _ in self.check(far, finished=True)['errors']], ['doors'])

    def test_walls_and_floors_only(self):
        """A door symbol, a post, a sign, a stencil or decor is refused with its place."""
        post = '<rect class="rm-m-building" x="28" y="29" width="4" height="2"/>'
        for group, what in (('doors', '<use href="#rm-door" x="27" y="28.75" width="6" height="2.5"/>'), ('buildings', post),
                            ('decorations', post), ('decorations', '<use href="#rm-tree" x="24.5" y="17.5" width="11" '
                                                                   'height="13"/>')):
            with self.subTest(group=group, what=what[:5]):
                t = self.good()
                if group == 'doors':
                    t = t.replace('<g id="doors">', '<g id="doors">' + what)
                else:
                    at = '<g id="walls">' if group == 'buildings' else '</svg>'
                    t = t.replace(at, f'<g id="{group}">{what}</g>{at}')
                (c, m, at), = self.check(t)['errors']
                self.assertEqual(c, 'walls and floors')
                self.assertIn(f'in `{group}`', m)
                self.assertEqual((round(at[0]), round(at[1])), (30, 30))
                self.assertEqual(self.check(t, finished=True)['errors'], [])

    def test_marker_inside(self):
        hole = poly_d(10, 10, 110, 50) + ' ' + poly_d(18, 18, 22, 22)
        self.assertIn('markers', self.errors(self.good(floor0=hole)))

    def test_levels_hidden(self):
        self.assertEqual(self.errors(self.good(walls=GOOD_WALLS + ' ' + GOOD_HIDDEN, hidden='')), ['levels'])

    def test_floor_of_a_level_the_data_lacks(self):
        t = self.good().replace('<g id="walls">', '<g id="floor-L2"><path class="rm-f-floor_built" '
                                                  'd="M200,200 L210,200 L210,210 Z"/></g><g id="walls">')
        self.assertIn('levels', self.errors(t))

    def test_over_detail(self):
        zig = 'M10,10 ' + ' '.join(f'L{10 + k * 0.5},{10 + (k % 2) * 0.3}' for k in range(1, 81)) + ' M54,10 L110,10'
        r = self.check(self.good(walls=GOOD_WALLS.replace('M10,10 L50,10', zig)))
        self.assertIn('over-detail', [c for c, _, _ in r['warnings']])

    # labels are the decorator's: drawcheck reads none, even when a labels.json lies in out/
    def test_labels_are_not_checked(self):
        with open(os.path.join(self.folder, 'out', 'drawing.svg'), 'w') as fh:
            fh.write(self.good())
        bad = {'id': 'shop', 'type': 'place', 'anchor': {'map': [80, 60]}, 'label': {'text': 'Shop'}, 'note': ''}
        with open(os.path.join(self.folder, 'out', 'labels.json'), 'w') as fh:
            json.dump([bad, bad], fh)
        r = DC.run(self.b, self.folder, crops=False, count=False)
        rows = {f['check'] for f in r['errors'] + r['warnings']}
        self.assertFalse(rows & {'labels', 'label anchor'}, rows)

    def test_floor_in_interiors_counts_as_covered(self):
        cut = poly_d(10, 10, 100, 50)
        self.assertIn('coverage', self.errors(self.good(floor0=cut)))
        r = self.check(self.good(floor0=cut, interiors=poly_d(100, 10, 110, 50)))
        self.assertNotIn('coverage', [c for c, _, _ in r['errors']])
        self.assertEqual(r['measures']['L0']['coverage'], 1.0)

    def test_interiors_and_buildings_read_as_shapes(self):
        p = os.path.join(self.folder, 'out', 'drawing.svg')
        with open(p, 'w') as fh:
            fh.write(self.good(interiors=poly_d(20, 20, 30, 30) + ' M40,40 L45,45'))
        d = DC.read_drawing(p)
        self.assertAlmostEqual(d.interiors.area, 100.0)
        self.assertTrue(d.buildings.is_empty)

    def test_interior_outline_covers_the_edge(self):
        """A back yard drawn as a closed shape in `interiors` needs no walls round it (attempt-4 lesson)."""
        cut = poly_d(10, 10, 100, 50)
        walls = 'M10,10 L50,10 M54,10 L100,10 M100,50 L54,50 M50,50 L32,50 M28,50 L10,50 L10,10 ' \
                'M50,5 L54,5 L54,10 M54,50 L54,55 L50,55 L50,50 M50,10 L50,5'
        r = self.check(self.good(floor0=cut, walls=walls, interiors=poly_d(100, 10, 110, 50)))
        self.assertNotIn('edge covered', [c for c, _, _ in r['errors']])
        r = self.check(self.good(floor0=cut, walls=walls, interiors=''))
        self.assertIn('edge covered', [c for c, _, _ in r['errors']])

    def test_rooms_need_their_real_floor(self):
        """Each sub-area's floor must lie inside a closed `interiors` shape; a trigger-box square is not enough."""
        self.b.write_features(self.data.feats + [bundle.feature('interior.1', 'interior', box(20, 60, 40, 80),
                                                                level=0, sub_area=401)],
                              'geometry', 'walkable.geojson')
        self.data = DC.Data(self.b)
        self.assertIn('rooms', self.errors(self.good()))
        self.assertIn('rooms', self.errors(self.good(interiors=poly_d(28, 68, 32, 72))))
        r = self.check(self.good(interiors=poly_d(20, 60, 40, 80)))
        self.assertNotIn('rooms', [c for c, _, _ in r['errors']])
        self.assertEqual(r['measures']['rooms'], {'401': 1.0})
        r = self.check(self.good(interiors=poly_d(20, 60, 40, 80) + ' ' + poly_d(150, 150, 170, 170)))
        self.assertIn('rooms', [c for c, _, _ in r['errors']])            # an `interiors` shape over nothing

    def test_rounds_are_counted_and_limited(self):
        from tools.mapgen import sandbox
        with open(os.path.join(self.folder, 'out', 'drawing.svg'), 'w') as fh:
            fh.write(self.good())
        for n in range(sandbox.ROUNDS):
            DC.run(self.b, self.folder, crops=False)
            self.assertEqual(sandbox.rounds_used(self.folder), n + 1)
        with self.assertRaises(sandbox.RoundLimit):
            DC.run(self.b, self.folder, crops=False)
        self.assertEqual(sandbox.rounds_used(self.folder), sandbox.ROUNDS)
        DC.run(self.b, self.folder, crops=False, count=False)                # agent-out's own run
        self.assertEqual(sandbox.rounds_used(self.folder), sandbox.ROUNDS)

    # the run
    def test_run_writes_report_and_crops(self):
        with open(os.path.join(self.folder, 'out', 'drawing.svg'), 'w') as fh:
            fh.write(self.good(floor0=poly_d(10, 10, 100, 50)))
        r = DC.run(self.b, self.folder)
        self.assertFalse(r['passed'])
        cov = [e for e in r['errors'] if e['check'] == 'coverage'][0]
        self.assertTrue(cov['crop'].startswith(os.path.join('views', 'drawcheck', 'e')))
        self.assertTrue(os.path.exists(os.path.join(self.folder, cov['crop'])))
        with open(os.path.join(self.folder, 'drawcheck.json')) as fh:
            self.assertEqual(json.load(fh)['passed'], False)
        with open(os.path.join(self.folder, 'drawcheck.md')) as fh:
            self.assertIn('# drawcheck: FAIL', fh.read())

    def test_scripted_drawing_passes(self):
        r = self.check(scripted.build(self.data, 0.5))
        self.assertEqual([c for c, _, _ in r['errors']], [])


class FloorTests(Base):
    """SPEC 18: drawcheck's target is the surveyor's floor (walkable plus extract/floor.geojson), the notes take areas
    out, and a wall on a ledge of the extracted height maps is on the edge."""

    def survey(self, *pieces):
        bundle.write_geojson(os.path.join(self.b.extract, 'floor.geojson'), list(pieces))
        self.data = DC.Data(self.b)

    def piece(self, fid, geom, **kw):
        props = dict(level=0, h=[0, 1], area_yalm2=geom.area, layers=['ground'], source='main',
                     reason='not reached: raised, blocked or closed off', context=False, water=False, walkable=False)
        props.update(kw)
        return bundle.feature(fid, 'floor', geom, **props)

    def notes(self, role, *notes):
        with open(os.path.join(self.b.zone, f'{role}.notes.json'), 'w') as fh:
            json.dump({'format': 'remapster-notes/1', 'role': role, 'notes': list(notes)}, fh)
        self.data = DC.Data(self.b)

    def test_floor_nobody_walks_must_be_drawn_and_is_not_spill(self):
        os.makedirs(self.b.extract)
        self.survey(self.piece('floor.0.basin', box(60, 50, 80, 60)))
        self.assertIn('coverage', self.errors(self.good()))                  # 200 of 4200 yalm² left out
        both = poly_d(10, 10, 110, 50) + ' ' + poly_d(60, 49.9, 80, 60)
        r = self.check(self.good(floor0=both, walls=GOOD_WALLS + ' M60,50 L60,60 L80,60 L80,50'))
        self.assertEqual([c for c, _, _ in r['errors']], [])
        row = r['measures']['not_walkable'][0]
        self.assertEqual((row['id'], row['drawn'], row['reason']),
                         ('floor.0.basin', 1.0, 'not reached: raised, blocked or closed off'))

    def test_way_past_an_exit_and_water_are_allowed_not_required(self):
        os.makedirs(self.b.extract)
        self.survey(self.piece('floor.0.road', box(112, 20, 140, 40), context=True,
                               reason='past an exit: the way on beyond the zone line'),
                    self.piece('floor.0.pond', box(60, 50, 80, 60), water=True, reason='water'))
        self.assertEqual(self.errors(self.good()), [])
        more = poly_d(10, 10, 110, 50) + ' ' + poly_d(112, 20, 140, 40) + ' ' + poly_d(60, 50, 80, 60)
        self.assertNotIn('spill', self.errors(self.good(floor0=more)))
        self.assertNotIn('no roofs', self.errors(self.good(floor0=more)))

    def test_room_floor_behind_a_counter_belongs_to_the_room(self):
        self.b.write_features(self.data.feats + [bundle.feature('interior.1', 'interior', box(20, 60, 40, 80),
                                                                level=0, sub_area=401, h=[0, 1])],
                              'geometry', 'walkable.geojson')
        os.makedirs(self.b.extract)
        self.survey(self.piece('floor.0.strip', box(40, 60, 50, 80), sub_area=401,
                               reason='in a room but not reached: behind a counter, or on furniture'))
        self.assertIn('rooms', self.errors(self.good(interiors=poly_d(20, 60, 40, 80))))
        self.assertNotIn('rooms', self.errors(self.good(interiors=poly_d(20, 60, 50, 80))))
        self.notes('cartographer', {'id': 'counter', 'by': 'owner', 'at': '2026-12-15', 'kind': 'floor',
                                    'applies_to': {'box': [39, 59, 51, 81]}, 'reason': 'behind the counter',
                                    'text': 'floor'})
        r = self.check(self.good(interiors=poly_d(20, 60, 50, 80)))
        self.assertEqual(r['measures']['not_walkable'][0]['reason'], 'behind the counter')
        self.assertEqual(r['measures']['not_walkable'][0]['note'], 'counter')

    def test_excluded_room_is_not_expected_and_may_be_drawn(self):
        self.b.write_features(self.data.feats + [bundle.feature('interior.1', 'interior', box(20, 60, 40, 80),
                                                                level=0, sub_area=401, h=[0, 1])],
                              'geometry', 'walkable.geojson')
        self.data = DC.Data(self.b)
        self.assertIn('rooms', self.errors(self.good()))
        self.notes('cartographer', {'id': 'cutscene', 'by': 'owner', 'at': '2026-12-15', 'kind': 'exclude',
                                    'applies_to': {'sub_area': 401}, 'text': 'leave it out'})
        self.assertEqual(self.errors(self.good()), [])
        self.assertEqual(self.errors(self.good(interiors=poly_d(20, 60, 40, 80))), [])

    def test_excluded_box_leaves_its_floor_out(self):
        self.notes('cartographer', {'id': 'box', 'by': 'owner', 'at': '2026-12-15', 'kind': 'exclude',
                                    'applies_to': {'box': [90, 0, 120, 60]}, 'text': 'not this end'})
        self.assertEqual(self.data.floor[0].bounds[2], 90.0)
        self.assertNotIn('coverage', self.errors(self.good(floor0=poly_d(10, 10, 90, 50))))
        self.assertNotIn('spill', self.errors(self.good()))                   # drawing it anyway is no error

    def test_wall_on_a_ledge_is_on_the_edge(self):
        """A wall along a height step inside the street (a kerb of 2 yalm at x = 80) fails without the layer height
        maps and passes with them."""
        far = GOOD_WALLS + ' M80,12 L80,48'
        self.assertIn('walls on the edge', self.errors(self.good(walls=far)))
        n = 512
        x = (np.arange(n) + 0.5) * 512 / n
        h = np.where(x[None, :] < 80, 0.0, 2.0).repeat(n, axis=0).astype(np.float32)
        from tools.mapgen import imgio
        imgio.write_height(self.b.extract, 'heightmap.ground', h, {'layer': 'ground'})
        self.data = DC.Data(self.b)
        self.assertNotIn('walls on the edge', self.errors(self.good(walls=far)))

    def test_preview_check_is_free(self):
        with open(os.path.join(self.folder, 'out', 'drawing.svg'), 'w') as fh:
            fh.write(self.good(floor0=poly_d(10, 10, 100, 50)))
        lines = DC.preview_check(self.b, self.folder)
        self.assertTrue(lines[0].startswith('geometry check (free, not a drawcheck round): '))
        self.assertTrue(any(line.startswith('- coverage:') for line in lines))
        self.assertFalse(os.path.exists(os.path.join(self.folder, 'drawcheck.log')))
        self.assertFalse(os.path.exists(os.path.join(self.folder, 'drawcheck.json')))


class LedgeTests(Base):
    """SPEC 18: where a floor drops by more than the climb to another level, outside rooms, its edge needs a line."""

    def found(self, text):
        return [(m, at) for c, m, at in self.check(text)['errors'] if c == 'ledges']

    def walls(self, *gaps, side='M50,10 L50,50'):
        """The good drawing with the west side of the crossbar open at each (v0, v1)."""
        v, d = 10, ''
        for a, b in gaps:
            d, v = d + f' M50,{v} L50,{a}', b
        return self.good(walls=GOOD_WALLS.replace(side, d.strip() + f' M50,{v} L50,50'))

    def test_bridge_with_no_side_lines_fails_and_names_each_side(self):
        got = self.found(self.good(walls=GOOD_WALLS.replace(SIDES, '')))
        self.assertEqual(len(got), 2)
        for m, at in got:
            self.assertIn('drops 5.0 yalm to the floor of another level with no line (box ', m)
            self.assertIn(round(at[0]), (50, 54))
            self.assertTrue(10 < at[1] < 50)
        self.assertIn('ledges', DC.GEOMETRY)                          # the free preview check prints them too

    def test_a_short_gap_is_not_lost_in_the_edge_allowance(self):
        errs = self.errors(self.walls((20, 30)))
        self.assertEqual(errs, ['ledges'])                            # `edge covered` lets 5% go
        (m, at), = self.found(self.walls((20, 30)))
        self.assertTrue(20 <= at[1] <= 30)
        self.assertEqual(self.errors(self.walls((20, 24))), [])       # the ends of the lines hold it

    def test_a_stair_is_an_opening(self):
        heights(self.b, 0, (STREET, 0.0), ((40, 20, 50, 30), lambda u, v: (u - 40) * 0.5))
        self.data = DC.Data(self.b)
        self.assertEqual(self.errors(self.walls((20, 30))), [])
        self.assertEqual(self.errors(self.walls((20, 40))), ['ledges'])   # wider than the stair

    def test_a_walkway_at_the_same_height_is_an_opening(self):
        def build(z):
            self.b.write_features(self.data.feats + [bundle.feature('walkable.2.a', 'walkable', box(35, 20, 50, 30),
                                                                    level=2, piece=0)], 'geometry', 'walkable.geojson')
            heights(self.b, 2, ((35, 20, 50, 30), z))
            self.data = DC.Data(self.b)
        text = self.walls((20, 30)).replace('<g id="interiors">', '<g id="floor-L2"><path class="rm-f-floor_built" d="'
                                            + poly_d(35, 20, 50, 30) + '"/></g><g id="interiors">')
        text = text.replace('M10,10 L50,10', 'M50,20 L35,20 L35,30 L50,30 M10,10 L50,10')
        build(5.4)
        self.assertEqual(self.errors(text), [])
        build(9.0)                                                    # 4 yalm above the crossbar: no way on
        self.assertIn('ledges', self.errors(text))

    def test_a_drop_within_the_climb_needs_no_line(self):
        heights(self.b, 1, (CROSS, 0.9))
        self.data = DC.Data(self.b)
        self.assertEqual(self.errors(self.good(walls=GOOD_WALLS.replace(SIDES, ''))), [])

    def test_a_dashed_line_is_an_edge_line(self):
        bare = GOOD_WALLS.replace(SIDES, '')
        self.assertEqual(self.found(self.good(walls=bare, hidden=GOOD_HIDDEN + SIDES)), [])
        got = self.found(self.good(walls=bare, hidden=GOOD_HIDDEN + ' M50,10 L50,20 M50,30 L50,50 M54,10 L54,50'))
        self.assertEqual(len(got), 1, got)                            # the stretch with no line at all
        self.assertIn('with no line (box ', got[0][0])
        self.assertTrue(20 <= got[0][1][1] <= 30)

    def test_a_house_wall_is_no_drop(self):
        """The street runs on under the crossbar, but the layer that shows the crossbar has a house on its west side."""
        os.makedirs(self.b.extract, exist_ok=True)
        heights(self.b, 1, (STREET, 0.0), ((30, 10, 50, 50), 12.0), (CROSS, 5.0), name='upper')
        self.data = DC.Data(self.b)
        self.assertEqual(self.errors(self.walls((12, 48))), [])
        east = self.good(walls=GOOD_WALLS.replace(' M54,10 L54,50', ''))
        self.assertEqual(self.errors(east), ['ledges'])

    def test_floor_no_layer_shows_and_roof_rims_need_no_line(self):
        os.makedirs(self.b.extract, exist_ok=True)
        heights(self.b, 0, (STREET, 0.0), name='ground')              # no layer shows the crossbar
        self.data = DC.Data(self.b)
        bare = self.good(walls=GOOD_WALLS.replace(SIDES, ''))
        self.assertEqual(self.found(bare), [])
        os.remove(os.path.join(self.b.extract, 'heightmap.ground.json'))
        rim = (50, 5, 51.2, 55)
        self.b.write_features([f for f in self.data.feats if f['properties']['level'] == 0]
                              + [bundle.feature('walkable.1.a', 'walkable', box(*rim), level=1, piece=0)],
                              'geometry', 'walkable.geojson')
        heights(self.b, 1, (rim, 5.0))
        self.data = DC.Data(self.b)
        self.assertEqual(self.found(bare), [])

    def test_posts_signs_and_porches_need_no_line(self):
        """Tall but small: a post, a wide sign, and the porch roof over a door. A walkway of the porch's size does."""
        street = [f for f in self.data.feats if f['properties']['level'] == 0]

        def build(part, z=5.0, street_z=0.0):
            self.b.write_features(street + [bundle.feature('walkable.1.a', 'walkable', box(*part), level=1, piece=0)],
                                  'geometry', 'walkable.geojson')
            heights(self.b, 0, (STREET, street_z))
            heights(self.b, 1, (part, z))
            self.data = DC.Data(self.b)
            return self.found(svg(floor1=poly_d(*part), walls='M10,10 L110,10 L110,24 M110,36 L110,50 L32,50 M28,50 L10,50 '
                                                              'L10,10'))
        self.assertEqual(build((70, 20, 72.8, 22.8)), [])             # a post
        self.assertEqual(build((70, 20, 78, 21.6)), [])               # a sign on its edge
        self.assertEqual(build((70, 20, 77, 24)), [])                 # a canopy: no way on or off it
        self.assertEqual(build((26, 44, 34, 50.3)), [])               # a porch roof over the door
        self.assertEqual(build((26, 44, 34, 50.3), street_z=lambda u, v: np.where(u < 26, 5.0, 0.0)), [])
        got = build((70, 20, 77, 28), street_z=lambda u, v: np.where(u < 70, 5.0, 0.0))     # a landing the street joins
        self.assertEqual(len(got), 1, got)

    def test_a_level_with_no_height_map_is_a_warning(self):
        os.remove(os.path.join(self.b.zone, 'heightmap.L1.json'))
        self.data = DC.Data(self.b)
        r = self.check(self.good())
        self.assertEqual(r['errors'], [])
        self.assertEqual([c for c, _, _ in r['warnings']], ['ledges'])


class EmptyRoomTests(Base):
    """SPEC 18: a room from the cartographer is its walls and floor, nothing else."""
    ROOM = poly_d(20, 60, 40, 80)

    def setUp(self):
        super().setUp()
        self.rooms((box(20, 60, 40, 80), 401, 0))

    def rooms(self, *rooms):
        street = [f for f in self.data.feats if f['properties']['kind'] == 'walkable']
        self.b.write_features(street + [bundle.feature(f'interior.{sa}', 'interior', g, level=0, sub_area=sa, h=[z, z])
                                        for g, sa, z in rooms], 'geometry', 'walkable.geojson')
        self.data = DC.Data(self.b)

    def put(self, group, what, **kw):
        """The good drawing and its empty room, with `what` drawn in `group`."""
        t = self.good(**{'interiors': self.ROOM, **kw})
        if f'<g id="{group}">' in t:
            return t.replace(f'<g id="{group}">', f'<g id="{group}">{what}')
        return t.replace('<g id="interiors">', f'<g id="{group}">{what}</g><g id="interiors">')

    def found(self, text):
        return [(m, at) for c, m, at in self.check(text)['errors'] if c == 'empty rooms']

    def test_an_empty_room_passes(self):
        self.assertEqual(self.errors(self.good(interiors=self.ROOM)), [])

    def test_anything_in_a_room_fails_with_its_place(self):
        line = '<path id="counter" class="rm-m-detail" d="M26,70 L34,70"/>'
        shape = '<rect id="counter" class="rm-m-detail" x="28" y="69" width="4" height="2"/>'
        for group, what in (('interiors', line), ('interiors', shape), ('context', shape), ('walls', line),
                            ('walls-hidden', line), ('floor-L1', shape)):
            with self.subTest(group=group, what=what[:5]):
                got = self.found(self.put(group, what))
                self.assertEqual(len(got), 1, got)
                self.assertTrue(26 <= got[0][1][0] <= 34 and 68 <= got[0][1][1] <= 72, got)

    def door(self, *b):
        ff = self.b.read_features('geometry', 'features.geojson')
        self.b.write_features(ff + [bundle.feature('door.d2', 'door', box(*b), rid='d2')], 'geometry',
                              'features.geojson')
        self.data = DC.Data(self.b)

    def test_a_room_outline_open_at_its_door(self):
        """SPEC 28: a room is one outline, open at each door and nowhere else. Open at its door it counts as closed;
        closed across its door it passes with a warning; open anywhere else it is an open line."""
        self.door(29, 59.8, 31, 60.2)
        opened = self.check(self.good(interiors='M31,60 L40,60 L40,80 L20,80 L20,60 L29,60'))
        self.assertEqual(opened['errors'], [])
        self.assertFalse([w for w in opened['warnings'] if w[0] == 'doors'], opened['warnings'])
        two = self.check(self.good(interiors='M31,60 L40,60 L40,80 L30,80 M30,80 L20,80 L20,60 L29,60'))
        self.assertEqual(two['errors'], [])                                   # drawn in two pieces
        shut = self.check(self.good(interiors=self.ROOM))
        self.assertEqual(shut['errors'], [])
        (m,) = [m for c, m, _ in shut['warnings'] if c == 'doors']
        self.assertIn('door.d2: a room outline runs across it', m)
        elsewhere = self.errors(self.good(interiors='M31,60 L40,60 L40,80 L20,80 L20,70'))
        self.assertIn('empty rooms', elsewhere)
        self.assertIn('rooms', elsewhere)
        wide = self.errors(self.good(interiors='M36,60 L40,60 L40,80 L20,80 L20,60 L24,60'))   # wider than the door
        self.assertIn('empty rooms', wide)

    def test_a_counter_in_the_height_map_is_no_edge(self):
        os.makedirs(self.b.extract, exist_ok=True)
        heights(self.b, 0, (STREET, 0.0), ((20, 60, 40, 80), 0.0), ((25, 69, 35, 71), 1.4), name='ground')
        self.data = DC.Data(self.b)
        r = self.errors(self.put('walls', '<path class="rm-m-wall_built" d="M25,69 L35,69"/>'))
        self.assertEqual(r, ['empty rooms', 'walls on the edge'])

    def test_rooms_one_above_another_keep_their_outlines(self):
        self.rooms((box(20, 60, 40, 80), 401, 0), (box(25, 65, 35, 75), 402, 6))
        both = self.ROOM + ' ' + poly_d(25, 65, 35, 75)
        separate = self.put('interiors', f'<path class="rm-m-detail" d="{poly_d(25, 65, 35, 75)}"/>')
        self.assertEqual(self.found(separate), [])
        self.assertEqual(self.found(self.good(interiors=both)), [])

    def test_stacked_rooms_take_one_outline(self):
        """Rooms one above the other (230's Tanners' Guild, 326 and 327) get one outline, the union of their floors:
        `rooms` finds each sub-area inside it and `empty rooms` finds nothing in it."""
        self.rooms((box(20, 60, 40, 80), 401, 0), (box(22, 60, 40, 78), 402, 6))
        union = poly_d(20, 60, 40, 80)
        r = self.check(self.good(interiors=union))
        self.assertEqual([c for c, _, _ in r['errors'] if c in ('rooms', 'empty rooms')], [])
        self.assertEqual(r['measures']['rooms'], {'401': 1.0, '402': 1.0})

    def test_a_room_round_a_block(self):
        block = box(26, 66, 34, 74)
        self.rooms((box(20, 60, 40, 80).difference(block), 401, 0))
        self.assertEqual(self.found(self.good(interiors=self.ROOM + ' ' + poly_d(26, 66, 34, 74))), [])

    def test_a_walkway_over_a_room_keeps_its_edges(self):
        """The room lies under the street and the crossbar: their edges and floor are no furniture."""
        self.rooms((box(45, 40, 60, 60), 401, -6))
        self.assertEqual(self.found(self.good(interiors=poly_d(45, 40, 60, 60))), [])

    def test_a_lower_raise_outside_rooms_may_have_a_line(self):
        os.makedirs(self.b.extract, exist_ok=True)
        line = GOOD_WALLS + ' M80,15 L80,45'
        for rise, ok in ((0.7, True), (0.3, False)):
            heights(self.b, 0, (STREET, lambda u, v: np.where(u > 80, rise, 0.0)), (CROSS, 5.0), name='ground')
            self.data = DC.Data(self.b)
            self.assertEqual(self.errors(self.good(walls=line, interiors=self.ROOM)), [] if ok else ['walls on the edge'])
            self.assertEqual(self.errors(self.good(interiors=self.ROOM)), [])      # and never needs one


class UsePointTests(unittest.TestCase):
    """A <use> places its stencil at x, y plus the anchor (PROMPT: x, y is the point minus anchor_px / 4)."""

    def el(self, **attrs):
        from lxml import etree
        return etree.Element('use', {k: str(v) for k, v in attrs.items()})

    def test_anchor_added(self):
        p = DC.use_point(self.el(x=296.05, y=208.83), (3.0, 1.25))
        self.assertAlmostEqual(p.x, 299.05)
        self.assertAlmostEqual(p.y, 210.08)

    def test_rotate_about_the_anchor_keeps_the_point(self):
        p = DC.use_point(self.el(x=296.05, y=208.83, transform='rotate(120 299.05 210.08)'), (3.0, 1.25))
        self.assertAlmostEqual(p.x, 299.05)
        self.assertAlmostEqual(p.y, 210.08)

    def test_rotate_elsewhere_and_translate(self):
        p = DC.use_point(self.el(x=10, y=0, transform='rotate(90 0 0)'))
        self.assertAlmostEqual(p.x, 0.0)
        self.assertAlmostEqual(p.y, 10.0)
        p = DC.use_point(self.el(x=1, y=2, transform='translate(5, 6)'))
        self.assertEqual((p.x, p.y), (6.0, 8.0))

    def test_door_anchor_from_tokens(self):
        repo = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
        self.assertEqual(DC.stencil_anchors(repo)['door'], (3.0, 1.25))


class MeasureTests(unittest.TestCase):
    def test_path_parser(self):
        rings = DC.path_rings('m10,10 h5 v5 H10 z M0 0 L3 4')
        self.assertEqual(rings[0], ([(10, 10), (15, 10), (15, 15), (10, 15)], True))
        self.assertEqual(rings[1], ([(0, 0), (3, 4)], False))
        curve = DC.path_rings('M0,0 C0,10 10,10 10,0')[0][0]
        self.assertEqual(len(curve), 9)
        self.assertAlmostEqual(curve[-1][0], 10)
        self.assertAlmostEqual(max(y for _, y in curve), 7.5)

    def test_evenodd_hole(self):
        a = DC.area_of(DC.path_rings(poly_d(0, 0, 10, 10) + ' ' + poly_d(2, 2, 4, 4)))
        self.assertAlmostEqual(a.area, 96)

    def test_simplicity(self):
        sq = [LineString([(0, 0), (10, 0), (10, 10), (0, 10), (0, 0)])]
        m = DC.simplicity(sq, 1.0, axis=0.0)
        self.assertEqual(m['vertices_per_100_yalm'], 12.5)
        self.assertEqual(m['short_share'], 0.0)
        self.assertEqual(m['axis_share'], 1.0)
        self.assertEqual(DC.simplicity(sq, 0.8)['length_yalm'], 50.0)       # s = 0.8 map units per yalm

    def test_main_axes(self):
        from shapely import affinity
        r = affinity.rotate(box(100, 100, 300, 140), 30, origin=(200, 120))
        self.assertAlmostEqual(DC.main_axes(r), 30, delta=0.5)
        self.assertAlmostEqual(DC.main_axes(affinity.rotate(r, 90, origin=(200, 120))), 30, delta=0.5)

    def test_reference_outline_fills_small_holes_and_narrow_nooks(self):
        tmp = tempfile.TemporaryDirectory()
        try:
            b = make_map(tmp.name)
            g = box(*STREET).difference(box(30, 30, 32, 32)).difference(box(60, 10, 61, 20))
            b.write_features([bundle.feature('walkable.0.a', 'walkable', g, level=0)], 'geometry', 'walkable.geojson')
            d = DC.Data(b)
            self.assertAlmostEqual(d.ref[0].area, box(*STREET).area, delta=0.5)   # 4 yalm² hole, 1-yalm nook
            self.assertAlmostEqual(d.core[0].area, g.buffer(-0.5).area)
        finally:
            tmp.cleanup()


class SnapTests(unittest.TestCase):
    def test_near_axis_edges_snap(self):
        ring = [(0, 0), (10, 0.8), (10.5, 10), (0, 10), (0, 0)]
        out = scripted.snap_ring(ring)
        self.assertEqual(out[0][1], out[1][1])                   # the 4.6° edge is now level
        self.assertEqual(out[1][0], out[2][0])                   # the 3° edge is now upright
        self.assertEqual(out[0], out[-1])

    def test_snap_follows_the_main_axis(self):
        from shapely import affinity
        p = affinity.rotate(box(100, 100, 200, 150), 30, origin=(256, 256))
        wobbly = affinity.rotate(p, 4, origin=p.centroid)
        out = scripted.snap(wobbly, 30.0)
        _, ang = DC.segments(DC.boundary_lines(out))
        self.assertTrue(np.all(DC.angle_off(ang, 30.0) < 0.01))


if __name__ == '__main__':
    unittest.main()


@unittest.skipUnless(os.path.exists('zones/245/map1/walkable.geojson'),
                     'needs a built 245 bundle (python -m tools.mapgen all 245)')
class LowerJeunoCalibrationTests(unittest.TestCase):
    def test_every_case_as_expected(self):
        from tools.mapgen.tests import calibrate
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertTrue(calibrate.main('245'))
