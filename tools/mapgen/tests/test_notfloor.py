"""notfloor.py (tooling plan F.4 #34): the trim's `notfloor` op and the editors' exclude remarks take floor out of the
spans, the walkable pieces, the level height maps, the tone and the sidecars measure.py reads."""
import json
import os
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock

import numpy as np
import shapely
from shapely.geometry import box

from tools.mapgen import (bake, compose as C, extract as X, extract_tools as XT, heights, imgio, notfloor as NF, reach,
                          walkable)
from tools.mapgen.bundle import Bundle, feature
from tools.mapgen.tests import soup
from tools.mapgen.tests.test_extract import scene
from tools.mapgen.tests.test_extract_tools import TRIM, grid, join
from tools.mapgen.tests.test_texture import FRAME, quad

BRIDGE = {'op': 'notfloor', 'box': [-1, 489, 31, 495], 'h': [5.5, 6.5], 'why': 'a beam'}


def write_notes(b, role, *notes):
    b_path = os.path.join(b.zone, f'{role}.feedback.json')
    os.makedirs(b.zone, exist_ok=True)
    with open(b_path, 'w', encoding='utf-8') as fh:
        json.dump({'format': 'remapster-feedback/1', 'role': role, 'remarks': list(notes)}, fh)


def write_trim(b, *ops):
    with open(os.path.join(b.zone, X.TRIM), 'w', encoding='utf-8') as fh:
        json.dump({'format': 'remapster-trim/2', 'trims': [
            {'name': 'L0', 'why': 'all', 'target': [{'source': 'main'}, {'source': 'sub'}], 'ops': list(ops)}]}, fh)


class OpTests(unittest.TestCase):
    def test_schema(self):
        def errs(**op):
            lay = {**TRIM['trims'][0], 'ops': [{'op': 'notfloor', 'why': 'a cart', **op}]}
            return '\n'.join(XT.check_trim({**TRIM, 'trims': [lay]}))
        for ok in ({'box': [0, 0, 1, 1], 'h': [1, 2]}, {'source': 'sa459'}, {'names': ['cart*']}, {'ids': ['0:5']},
                   {'source': 'main', 'h': [20, 30]}):
            self.assertEqual(errs(**ok), '', ok)
        self.assertIn('notfloor needs a box', errs(h=[1, 2]))
        self.assertIn('source main alone is every floor', errs(source='main'))
        self.assertIn('.source: main, sub or sa<id>', errs(source='shop'))
        self.assertIn("unknown key 'above'", errs(box=[0, 0, 1, 1], above=2))
        self.assertIn('.why: every op says why', errs(box=[0, 0, 1, 1], why=''))

    def test_exclude_notes_are_ops(self):
        with tempfile.TemporaryDirectory() as d:
            b = Bundle('900', repo=d)
            self.assertEqual(NF.ops(b, None), [])
            write_notes(b, 'cartographer',
                        {'id': 'house', 'kind': 'exclude', 'text': 'leave it out', 'why': 'a cutscene',
                         'applies_to': {'sub_area': 466, 'box': [1, 2, 3, 4]}},
                        {'id': 'door', 'kind': 'exclude', 'text': 'x', 'applies_to': {'feature': '_6t2', 'box': [0, 0, 9, 9]}},
                        {'id': 'spot', 'kind': 'review', 'text': 'x', 'applies_to': {'box': [0, 0, 9, 9]}})
            write_notes(b, 'surveyor', {'id': 'cart', 'kind': 'exclude', 'text': 'a cart',
                                        'applies_to': {'box': [5, 5, 6, 6], 'h': [8, 10]}})
            got = NF.ops(b, {'trims': [{'name': 'L1', 'ops': [{'op': 'cut', 'h': 3}, BRIDGE]}]})
            self.assertEqual([o['by'] for o in got], ['L1.ops[1]', 'note cart', 'note house'])
            self.assertEqual({k: got[1][k] for k in ('box', 'h', 'why')},
                             {'box': [5, 5, 6, 6], 'h': [8, 10], 'why': 'a cart'})
            self.assertEqual({k: got[2][k] for k in NF.KEYS if k in got[2]}, {'source': 'sa466'})   # the whole room:
            self.assertEqual(got[2]['why'], 'a cutscene')                           # its box only says where it is

    def test_match(self):
        sp = join(grid(0, 0, 10, 10, 0.0), grid(2, 2, 4, 4, 1.5), grid(0, 0, 10, 10, 5.0, source='sa7'))
        sp['water'][0] = True
        m = NF.match({'box': [0, 0, 10, 10], 'h': [-1, 0.5]}, sp, FRAME)
        self.assertEqual(int(m.sum()), 399)                                         # all but the water
        self.assertEqual(set(sp['source'][NF.match({'source': 'sub'}, sp, FRAME)]), {'sa7'})
        self.assertEqual(int(NF.match({'source': 'sa8'}, sp, FRAME).sum()), 0)

    def test_match_by_mesh(self):
        """The floor on the mesh: at its height, over it and one cell past its edge; not the street round it."""
        sp = join(grid(0, 400, 50, 450, 0.0), grid(20, 420, 30, 430, 1.5))
        sp['cell_u2'] = 0.25
        sc = scene(quad(0, 0, 512, 512, 0.0), quad(20.5, 82.5, 29.5, 91.5, 1.6))     # v 420.5..429.5
        sc.placed[1].mesh = 'cart_a'
        for op in ({'names': ['cart_*']}, {'ids': ['0:1']}):
            m = NF.match(op, sp, FRAME, lambda: sc)
            self.assertEqual(set(sp['h'][m]), {1.5})
            self.assertEqual(int(m.sum()), int((sp['h'] == 1.5).sum()))
        self.assertFalse(NF.match({'names': ['crate*']}, sp, FRAME, lambda: sc).any())
        self.assertFalse(NF.match({'names': ['cart_*'], 'h': [3, 4]}, sp, FRAME, lambda: sc).any())

    def test_a_shells_walls_mark_no_floor(self):
        """235's oval roofs: a shell's steep sides reach down to the street beside it. Only the floor on its top is
        marked, so its height range is the roof's, not floor to roof."""
        sp = join(grid(0, 400, 50, 450, 0.0), grid(20, 420, 30, 430, 6.0))
        sp['cell_u2'] = 0.25
        x0, n0, x1, n1 = 20.5, 82.5, 29.5, 91.5                                    # v 420.5..429.5
        top = quad(x0, n0, x1, n1, 6.0)
        xnh = np.array([[x0 - 3, n0 - 3, 0], [x1 + 3, n0 - 3, 0], [x1 + 3, n1 + 3, 0], [x0 - 3, n1 + 3, 0],   # 63°
                        [x0, n0, 6], [x1, n0, 6], [x1, n1, 6], [x0, n1, 6]], float)
        tri = np.array([[0, 1, 5], [0, 5, 4], [1, 2, 6], [1, 6, 5], [2, 3, 7], [2, 7, 6], [3, 0, 4], [3, 4, 7]])
        sides = type(top)(xnh, np.tile(np.array((128,) * 4, np.uint8), (8, 1)), np.zeros((8, 2), np.float32), tri,
                          't', False, 'm', 0, False)
        sc = scene(quad(0, 0, 512, 512, 0.0), top, sides)
        sc.placed[1].mesh = sc.placed[2].mesh = 'shp_roof_h'
        m = NF.match({'names': ['shp_*_h']}, sp, FRAME, lambda: sc)
        self.assertEqual(set(sp['h'][m]), {6.0})
        with mock.patch.object(NF, 'MESH_SLOPE', 90.0):                            # as before: the street too
            self.assertIn(0.0, set(sp['h'][NF.match({'names': ['shp_*_h']}, sp, FRAME, lambda: sc)]))


@unittest.skipUnless(soup.HAVE_RECAST, 'Recast not fetched (python -m tools.mapgen build-recast)')
class StageTests(unittest.TestCase):
    """A street (v 472..512) with a bridge over it (level 1, 6 yalm up, v 490..494) and a room (sub-area 7)."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        s = soup.Soup().floor(10, 0, 20, 40, 0)
        s.floor(0, 18, 10, 22, 0, h1=6).floor(10, 18, 20, 22, 6).floor(20, 18, 30, 22, 6, h1=0)
        s.floor(-2, 16, 0, 24, 0).floor(30, 16, 32, 24, 0)
        s.floor(20, 0, 30, 10, 0, source=7)
        self.b = soup.run(self.tmp.name, s, [soup.box('e', 15, 5, 1), soup.box('e', 1, 20, 1, bid='e1'),
                                             soup.box('m', 25, 5, 1.5, 6, 3, 4, param=7, bid='m0')],
                          stages=('bake', 'reach', 'walkable', 'heights'))

    def tearDown(self):
        self.tmp.cleanup()

    def floors(self, kind='walkable'):
        return [f for f in self.b.read_features('geometry', 'walkable.geojson') if f['properties']['kind'] == kind]

    def levels(self):
        return sorted({f['properties']['level'] for f in self.floors()})

    def test_floor_nobody_reaches_has_a_height_map(self):
        """A terrace over the street, with no way up, in heightmap.unreached; not the sheet of floor under the room."""
        self.assertIsNone(imgio.sidecar(self.b.zone, heights.UNREACHED))
        with tempfile.TemporaryDirectory() as tmp:
            s = soup.Soup().floor(10, 0, 20, 40, 0).floor(20, 20, 32, 40, 7).floor(20, 0, 30, 10, 0, source=7).floor(19.9, 0, 30, 10, -5)
            b = soup.run(tmp, s, [soup.box('e', 15, 5, 1), soup.box('m', 25, 5, 1.5, 6, 3, 4, param=7, bid='m0')],
                         stages=('bake', 'reach', 'walkable', 'heights'))
            h, side = imgio.read_height(b.zone, heights.UNREACHED)
            k = side['grid'] / 512
            at = lambda x, n: h[int((512 - n) * k), int(x * k)]
            self.assertAlmostEqual(at(26, 30), 7.0, delta=0.1)
            self.assertTrue(np.isnan(at(15, 30)))                              # the street has its own
            self.assertTrue(np.isnan(at(25, 5)))
            self.assertEqual([f['properties']['kind'] for f in b.read_features('geometry', 'walkable.geojson')
                              if f['geometry'].contains(shapely.Point(26, 482))], ['unreached'])
            with np.load(b.path('geometry', 'kept.npz')) as z:
                kept = dict(z)
            np.savez_compressed(b.path('geometry', 'kept.npz'), **{**kept, 'unreached': kept['unreached'][:0]})
            heights.build(b)
            self.assertIsNone(imgio.sidecar(b.zone, heights.UNREACHED))        # an old one goes

    def test_reading_only_some_arrays(self):
        """The surveyor's tools read the few arrays they need of the bake (load_spans and load with `only`)."""
        p = self.b.path('nav', 'sa7.spans.npz')
        full, some = bake.load_spans(p), bake.load_spans(p, ('i', 'y'))
        self.assertEqual(set(some), {'i', 'y', 'width', 'height', 'cs', 'ch', 'bmin'})
        for k in some:
            np.testing.assert_array_equal(some[k], full[k])
        full, some = reach.load(self.b), reach.load(self.b, ('level', 'reached'))
        self.assertEqual(set(some), {'main_level', 'main_reached', 'sa7_level', 'sa7_reached'})
        for k in some:
            np.testing.assert_array_equal(some[k], full[k])

    def test_bridge_leaves_everything_and_comes_back(self):
        b = self.b
        self.assertEqual(self.levels(), [0, 1])
        ids = {f['id'] for f in self.floors() if f['properties']['level'] == 0}
        street = shapely.union_all([f['geometry'] for f in self.floors() if f['properties']['level'] == 0])
        self.assertTrue(os.path.exists(os.path.join(b.zone, 'heightmap.L1.webp')))
        write_trim(b, BRIDGE)
        trim = X.read_trim(b)
        # the spans: out of reached, the targets and the cover's total
        before, sp = X.floor_spans(b), X.floor_spans(b, trim)
        gone = before['reached'] & ~sp['reached']
        self.assertEqual(set(np.round(sp['h'][gone])), {6.0})
        self.assertTrue(np.array_equal(sp['notfloor'] & before['reached'], gone))
        self.assertFalse((X.targets(trim['trims'][0], sp) & sp['notfloor']).any())
        shown = np.where(sp['reached'], 'visible', '')                             # nothing shows the bridge ...
        tot = X.overall(sp, [shown])
        self.assertEqual((tot['visible_share'], tot['untargeted_share']), (1.0, 0.0))   # ... and nothing is missing
        (row,) = NF.rows(sp)
        self.assertAlmostEqual(row['reached_u2'], gone.sum() * sp['cell_u2'], places=1)
        self.assertIn('L0.ops[0]', NF.text([row]))
        # the data stages, rerun because the ops changed
        self.assertTrue(NF.refresh(b, trim))
        self.assertFalse(NF.refresh(b, trim))
        self.assertEqual(self.levels(), [0])
        self.assertTrue(shapely.union_all([f['geometry'] for f in self.floors()]).difference(street).area < 1)
        self.assertTrue(any(f['id'] in ids for f in self.floors()))
        self.assertEqual([lv['level'] for lv in b.frame()['levels']], [0])
        self.assertFalse(os.path.exists(os.path.join(b.zone, 'heightmap.L1.webp')))
        self.assertFalse(os.path.exists(b.path('heights', 'L1.npy')))
        self.assertLess(np.nanmax(np.load(b.path('heights', 'L0.npy'))[480:500, 11:19]), 0.1)
        (entry,) = b.read_json('geometry', 'summary.json')['notfloor']
        self.assertEqual((entry['by'], entry['why']), ('L0.ops[0]', 'a beam'))
        self.assertAlmostEqual(entry['pieces'][0]['h'][1], 6.0, delta=0.1)
        # a checkout whose zones/ are older than the shared cache, and a run cut short before heights, are redone
        fr = b.frame()
        for was in (None, 'heights to do'):
            b.write_json({**fr, 'notfloor': was}, 'frame.json')
            self.assertTrue(NF.refresh(b, trim))
            self.assertEqual(b.frame(), fr)
        # another reason is the same op; no op brings the bridge back
        write_trim(b, {**BRIDGE, 'why': 'the beam over the street'})
        self.assertFalse(NF.out_of_date(b, X.read_trim(b)))
        write_trim(b)
        self.assertTrue(NF.refresh(b, X.read_trim(b)))
        self.assertEqual(self.levels(), [0, 1])
        self.assertNotIn('notfloor', b.frame())
        self.assertTrue(os.path.exists(os.path.join(b.zone, 'heightmap.L1.webp')))

    def test_tone(self):
        """Compose's tone reads the level height maps: the bridge's step is gone from both its levels."""
        b = self.b
        floors = {0: box(10, 472, 20, 512), 1: box(10, 490, 20, 494)}
        drawing = SimpleNamespace(floors=floors, levels=[0, 1], rooms=shapely.Polygon(), groups={})
        tokens = C.load_tokens(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))))

        def tones():
            h = C.Heights(b.zone, [0, 1], 4)
            h.set_main(0, floors[0])
            return sorted(p.split('"')[1] for p in C.tone(drawing, {}, h, b.frame(), tokens)[0])
        self.assertTrue(any(t.startswith('tone.L1.') for t in tones()))
        write_trim(b, BRIDGE)
        NF.refresh(b, X.read_trim(b))
        self.assertEqual(tones(), ['tone.L0.b0'])

    def test_exclude_note_takes_the_room_out(self):
        """The whole room, though the note's box covers only a part of it."""
        b = self.b
        self.assertEqual({f['properties']['sub_area'] for f in self.floors('interior')}, {7})
        write_notes(b, 'cartographer', {'id': 'house', 'kind': 'exclude', 'text': 'leave it out',
                                        'applies_to': {'sub_area': 7, 'box': [24, 504, 30, 512]}})
        walkable.build(b)
        heights.build(b)
        self.assertEqual(self.floors('interior'), [])
        self.assertEqual(self.levels(), [0, 1])
        self.assertFalse(X.floor_spans(b, {'trims': []})['reached'][X.floor_spans(b)['source'] == 'sa7'].any())

    def test_reach_off(self):
        """With the flood off every floor triangle joins a piece, but not those that are not floor."""
        b = self.b
        fr = b.frame()
        fr['params']['reach'] = 'off'
        b.write_json(fr, 'frame.json')
        walkable.build(b)
        mid = box(12, 491, 18, 493)
        self.assertTrue(any(f['properties']['h'][1] > 5 and f['geometry'].intersects(mid) for f in self.floors()))
        with np.load(b.path('geometry', 'kept.npz')) as z:
            n = len(z['tri'])
        write_trim(b, BRIDGE)
        walkable.build(b)
        with np.load(b.path('geometry', 'kept.npz')) as z:
            self.assertEqual(len(z['tri']), n - 2)

    def test_sidecar_and_candidates(self):
        b = self.b
        write_trim(b, BRIDGE)
        sp = X.floor_spans(b, X.read_trim(b))
        part = NF.sidecar(b, sp)[0]
        g = shapely.Polygon(part['px'][0])
        self.assertEqual(part['why'], 'a beam')
        self.assertTrue(g.contains(box(41, 1961, 79, 1975)), g.bounds)             # px: the bridge times 4
        feats = XT.small_pieces(b, limit=100)
        c = NF.candidates(b, sp, feats)
        self.assertEqual([x['level'] for x in c], [1])
        self.assertTrue(c[0]['marked'])
        open_ = NF.candidates(b, X.floor_spans(b), feats)
        self.assertFalse(open_[0]['marked'])
        op = {**open_[0]['op'], 'why': 'pasted'}                                    # the op to paste takes it all out
        self.assertEqual(XT.check_op('x', op), [])
        write_trim(b, op)
        NF.refresh(b, X.read_trim(b))
        self.assertEqual(self.levels(), [0])
        self.assertIn('already not floor', NF.candidates_text(c))
        self.assertIn('keep `h` with them', NF.candidates_text(open_))

    def test_the_sidecar_is_cut_in_height_slices(self):
        """An op over the bridge and the street under it, with no `h`: one piece from 0 to 6 yalm would leave out the
        street under the bridge in measure.py too (235's roof shells and the shop under them). The sidecar's outlines
        come in slices of SIDECAR_BAND, each with its own heights; the summary keeps the piece whole."""
        b = self.b
        write_trim(b, {k: v for k, v in BRIDGE.items() if k != 'h'})
        sp = X.floor_spans(b, X.read_trim(b))
        hs = [p['h'] for p in NF.sidecar(b, sp)]
        self.assertGreater(len(hs), 1, hs)
        self.assertTrue(all(h[1] - h[0] <= NF.SIDECAR_BAND for h in hs), hs)
        whole = NF.parts(b, sp)
        self.assertGreater(max(p['h'][1] - p['h'][0] for p in whole), NF.SIDECAR_BAND)

    def test_each_piece_has_the_heights_of_its_own_cells(self):
        """A ring, a cell in its hole and one that only touches its corner: three pieces, in one op over all of them."""
        ring = [(i, j) for i in range(10, 15) for j in range(10, 15) if i in (10, 14) or j in (10, 14)]
        i, j = np.array(ring + [(12, 12), (15, 15), (10, 10)]).T                     # the last: a second floor over the ring's first cell
        h = np.array([1.0] * len(ring) + [5, 7, 3])
        sp = {'i': i, 'j': j, 'h': h, 'source': np.full(len(i), 'main'), 'notfloor_by': [({'by': 'x', 'why': ''}, np.ones(len(i), bool), 0)]}
        with mock.patch.object(NF, 'PART_YALM2', 0):
            self.assertEqual([(p['h'], shapely.get_num_interior_rings(p['geom'])) for p in NF.parts(self.b, sp)][:1], [([1, 3], 1)])
            self.assertEqual(sorted(p['h'] for p in NF.parts(self.b, sp)), [[1, 3], [5, 5], [7, 7]])

    def test_taken(self):
        """agent-out's words: the floor each op took out, and in all, where two ops overlap once."""
        b = self.b
        self.assertEqual(NF.taken({'notfloor': []}), '')
        write_trim(b, BRIDGE, {**BRIDGE, 'why': 'again'})
        sp = X.floor_spans(b, X.read_trim(b))
        a, c = NF.rows(sp)
        self.assertEqual(a['reached_u2'], c['reached_u2'])
        self.assertEqual(round(sp['notfloor_reached'] * sp['cell_u2'], 1), a['reached_u2'])
        said = NF.taken({'notfloor': [a, c], 'notfloor_u2': a['reached_u2']})
        self.assertIn(f'{a["reached_u2"]:g} m.u.² of reached floor: L0.ops[0]', said)
        self.assertIn('(a beam); L0.ops[1]', said)


class FloorTests(unittest.TestCase):
    def test_not_in_the_floor_nobody_walks(self):
        """extract/floor.geojson leaves out what is not floor, as it does a vehicle's deck."""
        with tempfile.TemporaryDirectory() as d:
            b = Bundle('900', repo=d)
            b.write_json(soup.frame(), 'frame.json')
            np.savez(b.path('nav', 'main.spans.npz'), bmin=np.zeros(3), cs=1.0, ch=0.1, width=80, height=80)
            ij = np.array([(i, j) for i in range(40) for j in range(40)])
            inner = ((ij >= 15) & (ij < 25)).all(axis=1)
            n = len(ij)
            sp = {'u': ij[:, 0] + 0.5, 'v': 512 - (ij[:, 1] + 0.5), 'h': np.zeros(n), 'source': np.full(n, 'main'),
                  'level': np.zeros(n, int), 'reached': ~inner, 'water': np.zeros(n, bool),
                  'vehicle': np.zeros(n, bool), 'notfloor': np.zeros(n, bool), 'i': ij[:, 0], 'j': ij[:, 1],
                  'cell_u2': 1.0}
            b.write_features([feature('walkable.0.a', 'walkable', box(0, 472, 40, 512).difference(box(15, 487, 25, 497)),
                                      level=0, piece=0, h=[0.0, 0.0])], 'geometry', 'walkable.geojson')
            b.write_features([], 'geometry', 'features.geojson')
            per = {'ground': (None, None, np.ones(n, bool), None)}
            trim = {'trims': [{'name': 'ground', 'target': [{}]}]}
            self.assertEqual(len(X.survey(b, sp, per, trim)), 1)
            sp['notfloor'] = inner
            self.assertEqual(X.survey(b, sp, per, trim), [])


if __name__ == '__main__':
    unittest.main()
