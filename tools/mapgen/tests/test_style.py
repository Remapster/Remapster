"""Build step 4: candidates, the style file and stylecheck, drawing helpers, and the full assemble (hide hook, G10)."""
import importlib.util
import json
import os
import shutil
import tempfile
import unittest

from shapely.geometry import LineString, Polygon, box

from tools.mapgen import assemble, candidates as C, draw as D, stylecheck as SC
from tools.mapgen.bundle import Bundle, feature, stable_id
from tools.mapgen.tests import soup

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
HAVE_RSVG = shutil.which('rsvg-convert') is not None
HAVE_DEPS = all(importlib.util.find_spec(m) for m in ('jsonschema', 'lxml'))
KEY = '900'               # a map key no real map uses
with open(os.path.join(REPO, 'docs', 'style', 'tokens.json')) as _fh:
    TOKENS = json.load(_fh)


def town(walk_holes=True):
    """A street 100 x 40 with a 10 x 10 block in it (and a speck), a roof crossing it, a level-1 walkway along the
    north side, an interior in two parts, and its outline and inner edges. Map units, y down."""
    outer = [(10, 10), (110, 10), (110, 50), (10, 50)]
    holes = [[(40, 25), (50, 25), (50, 35), (40, 35)], [(80, 30), (80.5, 30), (80.5, 30.5), (80, 30.5)]]
    street = Polygon(outer, holes if walk_holes else [])
    feats = [feature('walkable.0.street', 'walkable', street, level=0, piece=0, h=[0, 0]),
             feature('walkable.1.deck', 'walkable', box(20, 12, 30, 20), level=1, piece=1, h=[5, 5]),
             feature('unreached.0.roof', 'unreached', box(60, 0, 66, 60), component=0, h=[8, 8]),
             feature('interior.0.a', 'interior', box(120, 10, 130, 20), level=0, sub_area=7),
             feature('interior.0.b', 'interior', box(130, 10, 140, 20), level=0, sub_area=7)]
    edges = [feature('edge.0.south', 'outline', LineString([(10, 50), (110, 50)]), level=0, piece=0, side='void',
                     line_class='wall_built'),
             feature('edge.0.north', 'outline', LineString([(10, 10), (110, 10)]), level=0, piece=0, side='void',
                     line_class='wall_built'),
             feature('edge.0.west', 'outline', LineString([(10, 10), (10, 50)]), level=0, piece=0, side='void',
                     line_class='exit'),
             feature('edge.0.east', 'outline', LineString([(110, 10), (110, 50)]), level=0, piece=0, side='void',
                     line_class='wall_built')]
    return feats, edges


class TempRepo:
    """A repo root in a temp dir: docs, assets and the zone files linked from the real repo, metadata/mapgen and
    metadata/ornaments empty."""
    def __enter__(self):
        self.root = tempfile.mkdtemp()
        for part in ('docs', 'assets'):
            os.symlink(os.path.join(REPO, part), os.path.join(self.root, part))
        os.makedirs(os.path.join(self.root, 'metadata', 'mapgen'))
        os.makedirs(os.path.join(self.root, 'metadata', 'ornaments'))
        os.symlink(os.path.join(REPO, 'metadata', 'zones'), os.path.join(self.root, 'metadata', 'zones'))
        return self

    def __exit__(self, *exc):
        shutil.rmtree(self.root)

    def bundle(self, feats, edges, **params):
        b = Bundle(KEY)
        b.root = os.path.join(self.root, 'build')
        fr = soup.frame(**params)
        fr['grid'] = 256
        b.write_json(fr, 'frame.json')
        b.write_features(feats, 'geometry', 'walkable.geojson')
        b.write_features(edges, 'geometry', 'edges.geojson')
        b.write_json({'pieces': [], 'water': [], 'interiors': []}, 'geometry', 'summary.json')
        b.write_features(C.collect(feats, edges, []), 'agent', 'candidates.geojson')
        return b

    def style(self, **parts):
        doc = {'format': 'remapster-mapstyle/1', 'map': KEY, **parts}
        with open(SC.style_path(KEY, self.root), 'w') as fh:
            json.dump(doc, fh)
        return doc

    def settings(self, **parts):
        with open(os.path.join(self.root, 'metadata', 'mapgen', f'{KEY}.json'), 'w') as fh:
            json.dump(parts, fh)


def ids_of_kind(cands, kind):
    return [c['id'] for c in cands if c['properties']['kind'] == kind]


class CandidateTests(unittest.TestCase):
    def test_kinds_labels_and_defaults(self):
        feats, edges = town()
        cands = C.collect(feats, edges, [])
        by = {c['properties']['label']: c for c in cands if c['properties']['kind'] != 'edge'}
        self.assertEqual(sorted(by), ['H1', 'I1', 'P1', 'U1'])          # the 0.25 m.u.^2 speck is no candidate
        self.assertEqual(by['H1']['geometry'].area, 100)
        self.assertEqual(by['I1']['id'], 'interior.7')                     # one per sub-area, parts unioned
        self.assertEqual(by['I1']['geometry'].area, 200)
        self.assertEqual(by['P1']['properties']['default_class'], 'walkway')
        self.assertIsNone(by['H1']['properties']['default_class'])
        self.assertIn('building', by['H1']['properties']['allowed'])
        self.assertNotIn('walkway', by['H1']['properties']['allowed'])
        self.assertEqual(by['U1']['properties']['over_street'], 'crossing')
        e = [c for c in cands if c['properties']['kind'] == 'edge']
        self.assertEqual({c['id']: c['properties']['default_class'] for c in e}['edge.0.west'], 'exit')

    def test_hole_id_stable(self):
        feats, edges = town()
        a = ids_of_kind(C.collect(feats, edges, []), 'hole')
        # the same hole written from another start vertex and the other way round keeps its id
        street = Polygon([(10, 10), (110, 10), (110, 50), (10, 50)], [[(50, 35), (40, 35), (40, 25), (50, 25)]])
        feats[0] = feature('walkable.0.street', 'walkable', street, level=0, piece=0)
        self.assertEqual(ids_of_kind(C.collect(feats, edges, []), 'hole'), a)
        self.assertEqual(a, [stable_id('hole', 0, Polygon([(40, 25), (50, 25), (50, 35), (40, 35)]))])
        # a moved hole gets a new id
        street = Polygon([(10, 10), (110, 10), (110, 50), (10, 50)], [[(42, 25), (52, 25), (52, 35), (42, 35)]])
        feats[0] = feature('walkable.0.street', 'walkable', street, level=0, piece=0)
        self.assertNotEqual(ids_of_kind(C.collect(feats, edges, []), 'hole'), a)


class StylePureTests(unittest.TestCase):
    def test_move_orphans(self):
        style = {'classes': {'a': {'class': 'building'}, 'gone': {'class': 'drop'}},
                 'segments': {'e1': 'cliff', 'e-gone': 'wall'},
                 'stencils': [{'id': 't001', 'stencil': 'tree', 'at': [1, 2], 'for': 'gone2'},
                              {'id': 't002', 'stencil': 'tree', 'at': [1, 2]}]}
        new = SC.move_orphans(style, {'a', 'e1'})
        self.assertEqual([(o['where'], o['id']) for o in new],
                         [('classes', 'gone'), ('segments', 'e-gone'), ('stencils', 'gone2')])
        self.assertEqual(new[0]['decision'], {'class': 'drop'})
        self.assertEqual(list(style['classes']), ['a'])
        self.assertEqual([s['id'] for s in style['stencils']], ['t002'])
        self.assertEqual(style['orphans'], new)
        self.assertEqual(SC.move_orphans(style, {'a', 'e1'}), [])              # nothing new the second time

    def test_label_box_and_footprint(self):
        fr = soup.frame()
        lab = {'id': 'x', 'type': 'place', 'anchor': {'map': [100, 100]}, 'label': {'text': 'Abcd'}}
        r = SC.label_box(lab, fr, TOKENS, lambda z: '')
        size = TOKENS['labels']['area']['size_px'] / TOKENS['units']['px_per_map_unit']
        self.assertAlmostEqual(r.bounds[2] - r.bounds[0], 4 * SC.GLYPH_EM * size)
        self.assertAlmostEqual(r.centroid.x, 100)
        right = SC.label_box({**lab, 'label': {'text': 'Abcd', 'align': 'right'}}, fr, TOKENS, lambda z: '')
        self.assertAlmostEqual(right.bounds[2], 100)
        fp = SC.stencil_footprint({'stencil': 'tree', 'at': [50, 50]}, TOKENS)
        w, h = (v / TOKENS['units']['px_per_map_unit'] for v in TOKENS['stencils']['tree']['size_px'])
        self.assertAlmostEqual(fp.area, w * h)
        self.assertAlmostEqual(SC.stencil_footprint({'stencil': 'tree', 'at': [50, 50], 'scale': 1.2}, TOKENS).area,
                               w * h * 1.44)

    def test_agent_ornament(self):
        o = SC.agent_ornament({'id': 'bridge', 'type': 'place', 'anchor': {'map': [1, 2]}})
        self.assertEqual(o['id'], 'agent:bridge')
        self.assertEqual(o['source']['rule'], 'mapgen.agent')
        self.assertEqual(SC.agent_ornament({'id': 'place:x', 'type': 'place'})['id'], 'place:x')


@unittest.skipUnless(HAVE_DEPS, 'needs jsonschema and lxml (uv run --with jsonschema,lxml)')
class StylecheckTests(unittest.TestCase):
    def setUp(self):
        self.repo = TempRepo().__enter__()
        self.feats, self.edges = town()
        self.b = self.repo.bundle(self.feats, self.edges)
        self.cands = self.b.read_features('agent', 'candidates.geojson')
        self.hole = ids_of_kind(self.cands, 'hole')[0]

    def tearDown(self):
        self.repo.__exit__()

    def check(self, **parts):
        self.repo.style(**parts)
        return SC.run(self.b, self.repo.root)

    def test_clean_file(self):
        r = self.check(classes={self.hole: {'class': 'building'}, 'unreached.0.roof': {'class': 'bridge'}},
                       segments={'edge.0.south': 'cliff'})
        self.assertEqual(r['errors'], [])
        self.assertEqual(r['classed'], 2)
        self.assertEqual(r['warnings'], [])
        self.assertTrue(self.b.exists('agent', 'stylecheck.json'))

    def test_schema_error(self):
        r = self.check(classes={self.hole: {'class': 'castle'}})
        self.assertTrue(r['errors'] and r['errors'][0].startswith('schema: classes/'))
        self.assertTrue(self.check(stencils=[{'id': 't1', 'stencil': 'tree', 'at': [1, 2]}])['errors'])   # id t001

    def test_orphans_moved_and_written_back(self):
        r = self.check(classes={'hole.0.deadbeef': {'class': 'building'}, self.hole: {'class': 'rock'}})
        self.assertEqual(r['errors'], [])
        self.assertEqual([o['id'] for o in r['orphans']], ['hole.0.deadbeef'])
        self.assertTrue(any(w.startswith('orphan: classes hole.0.deadbeef') for w in r['warnings']))
        on_disk = SC.load_style(KEY, self.repo.root)
        self.assertEqual(list(on_disk['classes']), [self.hole])
        self.assertEqual(on_disk['orphans'][0]['decision'], {'class': 'building'})

    def test_class_not_allowed_for_kind(self):
        r = self.check(classes={self.hole: {'class': 'walkway'}})
        self.assertIn('cannot be `walkway`', r['errors'][0])
        r = self.check(classes={'edge.0.south': {'class': 'drop'}})
        self.assertIn('is an edge segment', r['errors'][0])
        r = self.check(segments={self.hole: 'cliff'})
        self.assertIn('is not an edge segment', r['errors'][0])

    def test_bridge_must_cross(self):
        r = self.check(classes={'walkable.1.deck': {'class': 'bridge'}})       # inside the street, crosses nothing
        self.assertIn('does not cross', r['errors'][0])
        r = self.check(stencils=[{'id': 't001', 'stencil': 'bridge', 'at': [63, 30], 'for': 'walkable.1.deck'}])
        self.assertIn('bridge must be `for` a candidate that crosses', r['errors'][0])
        r = self.check(stencils=[{'id': 't001', 'stencil': 'bridge', 'at': [63, 30], 'for': 'unreached.0.roof'}])
        self.assertEqual(r['errors'], [])

    def test_stencils(self):
        r = self.check(stencils=[{'id': 't001', 'stencil': 'dragon', 'at': [1, 2]}])
        self.assertIn('unknown stencil', r['errors'][0])
        r = self.check(stencils=[{'id': 't001', 'stencil': 'building', 'at': [80, 30]}])   # on the street
        self.assertIn('not a floor-safe stencil', r['errors'][0])
        r = self.check(stencils=[{'id': 't001', 'stencil': 'building', 'at': [200, 200]},   # off the floor
                                 {'id': 't002', 'stencil': 'stairs', 'at': [80, 30]}])        # floor-safe
        self.assertEqual(r['errors'], [])
        r = self.check(stencils=[{'id': 't001', 'stencil': 'tree', 'at': [200, 200]},
                                 {'id': 't001', 'stencil': 'tree', 'at': [210, 200]}])
        self.assertIn('duplicate id', r['errors'][0])

    def test_labels(self):
        on_wall = {'id': 'wall', 'type': 'place', 'anchor': {'map': [60, 50]}, 'label': {'text': 'Across the wall'}}
        clear = {'id': 'clear', 'type': 'place', 'anchor': {'map': [60, 30]}, 'label': {'text': 'Square'}}
        r = self.check(labels=[on_wall, clear])
        self.assertEqual(r['errors'], ['labels: wall crosses a thick line'])
        r = self.check(labels=[{'id': 'bad', 'type': 'place', 'anchor': {'map': [60, 30]}, 'label': {'text': 5}}])
        self.assertTrue(any(e.startswith('label bad:') for e in r['errors']))

    def test_unclassed_are_warnings(self):
        r = self.check()
        self.assertEqual(r['errors'], [])
        self.assertEqual(sorted(w.split()[1] for w in r['warnings']), sorted([self.hole, 'unreached.0.roof']))


class DrawTests(unittest.TestCase):
    def test_wobble_deterministic_and_seeded(self):
        fr = soup.frame()
        coords = [(0, 0), (40, 0), (40, 30)]
        a = D.wobble_d(coords, TOKENS, D.wobble_seed(fr, 'edge.0.x'))
        self.assertEqual(a, D.wobble_d(coords, TOKENS, D.wobble_seed(fr, 'edge.0.x')))
        self.assertNotEqual(a, D.wobble_d(coords, TOKENS, D.wobble_seed(fr, 'edge.0.y')))
        self.assertNotEqual(a, D.wobble_d(coords, TOKENS, D.wobble_seed({**fr, 'zone': 2}, 'edge.0.x')))
        # the outline stays within the amplitude plus half the widest stroke of the line
        k = TOKENS['units']['px_per_map_unit']
        reach = (TOKENS['wobble']['offset_amplitude_px'] * 2 + TOKENS['wobble']['width_max_px']) / k
        pts = [tuple(map(float, p.split(','))) for p in a[1:-2].split(' L')]
        self.assertTrue(all(-reach <= y <= 30 + reach and -reach <= x <= 40 + reach for x, y in pts))
        self.assertTrue(any(abs(y) > 1e-3 for x, y in pts if 1 < x < 39))

    def test_wobble_rules(self):
        self.assertTrue(D.wobbles('wall', 'field'))
        self.assertFalse(D.wobbles('wall', 'town'))
        self.assertFalse(D.wobbles('wall', 'dungeon'))
        self.assertFalse(D.wobbles('wall_built', 'field'))
        self.assertTrue(D.wobbles('water_edge', 'town'))
        self.assertTrue(D.wobbles('cliff', 'town'))
        self.assertFalse(D.wobbles('door', 'field'))

    def test_cliff_ticks_hang_downhill(self):
        line = LineString([(0, 0), (40, 0)])
        below = D.cliff_ticks('c', line, box(0, -10, 40, 0), TOKENS)      # floor at y < 0: ticks hang to +y
        above = D.cliff_ticks('c', line, box(0, 0, 40, 10), TOKENS)
        self.assertEqual(len(below), 40 * TOKENS['units']['px_per_map_unit'] // TOKENS['hatching']['cliff']['repeat_px'])
        self.assertNotIn('rotate(180', below[0])
        self.assertIn('rotate(180.00', above[0])
        self.assertIn('href="#rm-cliff-edge"', below[0])

    def test_use_anchor(self):
        u = D.use('s', 'tree', 50, 50, TOKENS)
        k = TOKENS['units']['px_per_map_unit']
        ax = TOKENS['stencils']['tree']['anchor_px'][0] / k
        self.assertIn(f'x="{50 - ax:.2f}"', u)

    def test_merge_patch(self):
        self.assertEqual(assemble.merge_patch({'a': 1, 'b': {'c': 2, 'd': 3}}, {'b': {'c': None, 'e': 4}, 'f': 5}),
                         {'a': 1, 'b': {'d': 3, 'e': 4}, 'f': 5})
        self.assertEqual(assemble.merge_patch({'a': [1]}, {'a': [2]}), {'a': [2]})

    def test_resolve_text(self):
        names = {245: 'Lower Jeuno'}.get
        self.assertEqual(D.resolve_text({'key': 'zone.name', 'args': {'zone': 245}}, names), 'Lower Jeuno')
        self.assertEqual(D.resolve_text({'key': 'zone.name', 'args': {'zone': 9}}, names), 'Zone 9')
        self.assertEqual(D.resolve_text({'key': 'map.link', 'args': {'n': 2}}, names), 'Map #2')
        self.assertEqual(D.resolve_text({'en': 'Bridge'}, names), 'Bridge')
        self.assertEqual(D.resolve_text(None, names), '')

    def test_label_svg(self):
        fr = soup.frame()
        o = {'id': 'exit:a', 'type': 'exit', 'style': 'label.exit', 'anchor': {'map': [100, 100]},
             'label': {'text': 'Upper Jeuno town', 'wrap': 12, 'offset': [5, 0], 'align': 'left'},
             'arrow': {'angle': 270, 'gap': 2, 'length': 10}}
        s = D.label_svg(o, fr, TOKENS, lambda z: '')
        self.assertIn('class="rm-mt-exit"', s)
        self.assertIn('text-anchor="start"', s)
        self.assertGreaterEqual(s.count('<tspan'), 2)                        # wrapped
        self.assertIn('id="exit:a.arrow"', s)
        self.assertIn('M100.00,98.00 L100.00,88.00', s)                     # 270 degrees points up the map
        self.assertNotIn('.arrow', D.label_svg({**o, 'arrow': None}, fr, TOKENS, lambda z: ''))
        field = D.label_svg({**o, 'style': 'label.exit.field'}, fr, TOKENS, lambda z: '')
        self.assertIn(f'style="fill:{TOKENS["palette"]["label_exit_field"]["value"]}"', field)


C14N = dict(method='c14n')


@unittest.skipUnless(HAVE_DEPS and HAVE_RSVG, 'needs jsonschema, lxml and rsvg-convert')
class AssembleTests(unittest.TestCase):
    def setUp(self):
        self.repo = TempRepo().__enter__()
        self.feats, self.edges = town()
        self.b = self.repo.bundle(self.feats, self.edges)

    def tearDown(self):
        self.repo.__exit__()

    def build(self, previous=None):
        from lxml import etree
        svg = assemble.build(self.b, self.repo.root, previous=previous)
        return svg, etree.parse(svg).getroot()

    def by_id(self, root, i):
        return root.find(f'.//*[@id="{i}"]')

    def parent_id(self, root, i):
        return self.by_id(root, i).getparent().get('id')

    def test_contract_and_defaults(self):
        from tools.mapgen import check
        svg, root = self.build()
        self.assertEqual(check.svg_layers_ok(svg, [0, 1], self.repo.root), [])
        self.assertIsNotNone(self.by_id(root, 'walls.art'))                   # Q12
        self.assertIsNotNone(self.by_id(root, 'buildings.art'))
        self.assertIsNone(self.by_id(root, 'edge.0.west'))                   # exit edges stay open
        self.assertEqual(self.parent_id(root, 'edge.0.south'), 'walls.gen.L0')
        self.assertIn('rm-m-wall_built', self.by_id(root, 'edge.0.south').get('class'))
        self.assertEqual(self.parent_id(root, 'walkable.1.deck'), 'terrain.gen.walkable-L1')
        self.assertIsNotNone(self.by_id(root, 'grid.lines'))
        self.assertIsNone(self.by_id(root, 'unreached.0.roof'))              # unclassed: not drawn
        self.assertEqual(self.parent_id(root, 'interior.0.a'), 'walls.gen.interiors')

    def test_style_classes_and_segments(self):
        hole = ids_of_kind(self.b.read_features('agent', 'candidates.geojson'), 'hole')[0]
        self.repo.style(classes={'unreached.0.roof': {'class': 'bridge'}, hole: {'class': 'building'},
                                 'interior.7': {'class': 'drop'}},
                        segments={'edge.0.north': 'cliff'},
                        stencils=[{'id': 't001', 'stencil': 'tree', 'at': [200, 200]}])
        _, root = self.build()
        self.assertEqual(self.parent_id(root, 'unreached.0.roof'), 'buildings.gen.bridges')
        self.assertEqual(self.parent_id(root, hole), 'buildings.gen.blocks')
        self.assertIsNone(self.by_id(root, 'interior.0.a'))
        # the street edges under the bridge are hidden and dashed; the rest stays in L0
        self.assertEqual(self.parent_id(root, 'edge.0.south.hidden'), 'walls.gen.hidden')
        self.assertIsNotNone(self.by_id(root, 'edge.0.south.hidden').get('stroke-dasharray'))
        self.assertEqual(self.parent_id(root, 'edge.0.south'), 'walls.gen.L0')
        self.assertIsNotNone(self.by_id(root, 'edge.0.south.1'))             # split in two by the bridge
        # cliff: wobbled outline (filled, town still wobbles cliffs) with ticks
        north = self.by_id(root, 'edge.0.north')
        self.assertEqual(north.get('class'), 'rm-f-ink')
        self.assertIsNotNone(self.by_id(root, 'edge.0.north.ticks'))
        self.assertIsNotNone(root.find('.//{http://www.w3.org/2000/svg}symbol[@id="rm-cliff-edge"]'))
        self.assertEqual(self.parent_id(root, 'stencil.t001'), 'decorations.gen.stencils')

    def test_stylecheck_errors_stop_assemble(self):
        self.repo.style(stencils=[{'id': 't001', 'stencil': 'dragon', 'at': [1, 2]}])
        with self.assertRaises(SystemExit):
            assemble.build(self.b, self.repo.root, previous=None)

    def test_hide_hook(self):
        self.repo.settings(hidden=['edge.0.south', 'walkable.1.deck', 'nothing.here'])
        _, root = self.build()
        for i in ('edge.0.south', 'walkable.1.deck'):
            el = self.by_id(root, i)
            self.assertEqual(el.get('display'), 'none')
            self.assertEqual(el.get('{urn:remapster}hidden'), '1')
        self.assertIsNone(self.by_id(root, 'edge.0.north').get('display'))
        self.assertEqual(self.b.read_json('out', 'assemble.json')['hidden_missing'], ['nothing.here'])

    def test_hand_work_survives(self):
        """G10: a path in buildings.art, a custom top-level layer, a hand def and the namedview survive, C14N-equal."""
        from lxml import etree
        svg, root = self.build()
        ns = assemble.NS
        art = self.by_id(root, 'buildings.art')
        etree.SubElement(art, f'{{{ns["svg"]}}}path', id='hand.1', d='M1,1 L5,5', style='stroke:#123')
        sub = etree.SubElement(art, f'{{{ns["svg"]}}}g', id='hand.g')
        etree.SubElement(sub, f'{{{ns["svg"]}}}text', x='3', y='4').text = 'Spalose was here'
        custom = etree.Element(f'{{{ns["svg"]}}}g', {'id': 'my-notes', f'{{{ns["inkscape"]}}}groupmode': 'layer',
                                                    f'{{{ns["inkscape"]}}}label': 'notes'})
        etree.SubElement(custom, f'{{{ns["svg"]}}}circle', cx='10', cy='10', r='2')
        self.by_id(root, 'water').addnext(custom)                       # between water and walls
        defs = root.find('svg:defs', ns)
        etree.SubElement(defs, f'{{{ns["svg"]}}}linearGradient', id='hand-grad')
        root.insert(0, etree.Element(f'{{{ns["sodipodi"]}}}namedview', id='nv', pagecolor='#fff'))
        self.by_id(root, 'edge.0.south').set('d', 'M0,0 L1,1')            # a hand edit inside .gen is lost
        prev = os.path.join(self.repo.root, 'prev.svg')
        etree.ElementTree(root).write(prev, xml_declaration=True, encoding='UTF-8')
        before = {i: etree.tostring(self.by_id(root, i), **C14N) for i in ('buildings.art', 'my-notes')}

        _, new = self.build(previous=prev)
        for i, c in before.items():
            self.assertEqual(etree.tostring(self.by_id(new, i), **C14N), c, i)
        layers = [el.get('id') for el in new if assemble.is_layer(el)]
        self.assertEqual(layers.index('my-notes'), layers.index('water') + 1)
        self.assertIsNotNone(self.by_id(new, 'hand-grad'))
        self.assertIsNotNone(new.find('sodipodi:namedview', ns))
        self.assertNotEqual(self.by_id(new, 'edge.0.south').get('d'), 'M0,0 L1,1')
        copied = self.b.read_json('out', 'assemble.json')['copied']
        self.assertEqual(copied['layers'], ['my-notes'])
        self.assertIn('buildings', copied['art'])
        # a second regeneration from the new file keeps them too
        again = os.path.join(self.repo.root, 'again.svg')
        shutil.copyfile(self.b.path('out', f'{KEY}.svg'), again)
        _, third = self.build(previous=again)
        for i, c in before.items():
            self.assertEqual(etree.tostring(self.by_id(third, i), **C14N), c, i)
        self.assertEqual(len(third.findall('.//*[@id="my-notes"]')), 1)

    def test_agent_labels_into_generated(self):
        doc = {'format': 'remapster-ornaments/1', 'zone': 1, 'map': 1, 'generator': {'client': 'x'},
                           'generated': [{'id': 'exit:z1', 'type': 'exit', 'anchor': {'map': [20, 20]},
                                          'label': {'text': 'Out'}, 'source': {'kind': 'generated'}}],
                           'manual': [], 'overrides': {'exit:z1': {'label': {'text': 'Way out'}}}}
        self.b.write_json(doc, 'ornaments.json')
        self.repo.settings()
        with open(os.path.join(self.repo.root, 'metadata', 'ornaments', f'{KEY}.json'), 'w') as fh:
            json.dump(doc, fh)
        self.repo.style(labels=[{'id': 'square', 'type': 'place', 'anchor': {'map': [80, 30]},
                                 'label': {'text': 'Square'}}])
        _, root = self.build()
        doc = self.b.read_json('ornaments.json')
        self.assertEqual(doc['generator']['client'], 'x')
        self.assertEqual([o['id'] for o in doc['generated']], ['exit:z1', 'agent:square'])
        self.assertEqual(self.parent_id(root, 'agent:square'), 'labels.gen')
        self.assertEqual(''.join(self.by_id(root, 'exit:z1').itertext()), 'Way out')     # override merged
        # running again does not add the agent label twice
        self.build()
        self.assertEqual(len(self.b.read_json('ornaments.json')['generated']), 2)


HAVE_245 = os.path.exists(os.path.join(REPO, 'build', 'mapgen', '245', 'geometry', 'edges.geojson'))


@unittest.skipUnless(HAVE_245 and HAVE_DEPS and HAVE_RSVG, 'needs a built 245 bundle (python -m tools.mapgen all 245)')
class LowerJeunoStyleTests(unittest.TestCase):
    def test_candidates_and_assemble(self):
        from tools.mapgen import check
        b = Bundle('245', REPO)
        feats = b.read_features('geometry', 'walkable.geojson')
        cands = C.collect(feats, b.read_features('geometry', 'edges.geojson'),
                          b.read_features('geometry', 'steps.geojson'))
        kinds = {}
        for c in cands:
            kinds[c['properties']['kind']] = kinds.get(c['properties']['kind'], 0) + 1
        self.assertGreaterEqual(sum(v for k, v in kinds.items() if k != 'edge'), 60)
        self.assertEqual(kinds['interior'], 13)                              # one per shop sub-area
        self.assertGreater(kinds['hole'], 0)
        self.assertEqual(len({c['id'] for c in cands}), len(cands))         # ids unique
        self.assertEqual(cands, C.collect(feats, b.read_features('geometry', 'edges.geojson'),
                                          b.read_features('geometry', 'steps.geojson')))
        svg = assemble.build(b, REPO, write_repo=False)
        levels = sorted({f['properties']['level'] for f in feats if f['properties']['kind'] == 'walkable'})
        self.assertEqual(check.svg_layers_ok(svg, levels, REPO), [])


if __name__ == '__main__':
    unittest.main()
