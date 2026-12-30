"""extract.py (SPEC 16): selectors, trims, cuts and coverage on synthetic scenes."""
import os
import subprocess
import sys
import unittest

import numpy as np

from tools.mapgen import extract as X
from tools.mapgen.tests.test_texture import FRAME, HAVE_GL, quad

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))


def spans(points, reached=True, source='main', level=0):
    """Floor spans at (u, v, h) map units / yalm."""
    p = np.asarray(points, float)
    n = len(p)
    return {'u': p[:, 0], 'v': p[:, 1], 'h': p[:, 2], 'source': np.full(n, source),
            'level': np.full(n, level), 'reached': np.full(n, reached), 'cell_u2': 0.04, 'step': 1.05}


def join(*parts):
    out = {k: np.concatenate([p[k] for p in parts]) for k in parts[0] if k not in ('cell_u2', 'step')}
    out |= {k: parts[0][k] for k in ('cell_u2', 'step')}
    return out


def scene(*placed):
    cent = []
    for p in placed:
        c = p.xnh[p.tri].mean(axis=1)
        cent.append(np.stack([c[:, 0], 512 - c[:, 1], c[:, 2]], axis=1).astype(np.float32))
    return X.Scene(list(placed), {}, [f'0:{k}' for k in range(len(placed))], cent)


class SelectTests(unittest.TestCase):
    def test_selectors_and_exclude(self):
        sp = join(spans([[10, 10, 0], [20, 20, 6]]), spans([[30, 30, -5]], source='sa454'),
                  spans([[40, 40, 0]], reached=False))
        self.assertEqual(X.select({}, sp).tolist(), [True, True, True, False])          # reached only
        self.assertEqual(X.select({'source': 'sub'}, sp).tolist(), [False, False, True, False])
        self.assertEqual(X.select({'h': [5, 7]}, sp).tolist(), [False, True, False, False])
        self.assertEqual(X.select({'box': [0, 0, 15, 15]}, sp).tolist(), [True, False, False, False])
        lay = {'target': [{'source': 'main'}, {'source': 'sa454'}], 'exclude': [{'h': [5, 7]}]}
        self.assertEqual(X.targets(lay, sp).tolist(), [True, False, True, False])


class RangeTests(unittest.TestCase):
    def test_range_is_target_floor_padded_and_scenery_does_not_move_it(self):
        sp = join(spans([[10, 10, -6], [20, 20, 6]]), spans([[30, 30, 120]], reached=False))
        lay = {'target': [{}], 'ops': [{'op': 'scenery', 'ids': ['0:1']}]}
        floor, rng = X.height_range(lay, sp)
        self.assertEqual(floor, (-6.0, 6.0))
        self.assertEqual(rng, (-6.0 - X.PAD_BELOW, 6.0 + X.PAD_ABOVE))
        self.assertEqual(X.scenery(lay), ['0:1'])

    def test_quantise_clamps_to_a_fixed_range(self):
        from tools.mapgen import imgio
        rgba, lo, hi = imgio.quantise(np.array([[-50.0, 0.0, 122.0, np.nan]], np.float32), (-10.0, 10.0))
        self.assertEqual((lo, hi), (-10.0, 10.0))
        self.assertEqual(rgba[0, :, 0].tolist()[:3], [0, 128, 255])
        self.assertEqual(rgba[0, 3, 3], 0)

    def test_depth_picture_in_row_blocks_is_the_whole_picture(self):
        """Drawn in blocks of rows, the picture is what one pass over the whole height map gives, across a border."""
        rng = np.random.default_rng(1)
        h = rng.uniform(-5, 20, (1030, 40)).astype(np.float32)
        h[rng.random(h.shape) < 0.3] = np.nan
        for lo, hi in ((None, None), (0.0, 10.0)):
            got, lo2, hi2 = X.depth_picture(h, lo, hi)
            t = np.clip((np.nan_to_num(h, nan=lo2) - lo2) / max(hi2 - lo2, 1e-6), 0, 1)[..., None]
            want = (np.array([20, 30, 90]) + np.array([235, 210, 80]) * t).astype(np.uint8)
            yy, xx = np.indices(h.shape)
            want[np.isnan(h)] = np.where((((yy // 8) + (xx // 8)) % 2 == 0)[np.isnan(h), None], 205, 230)
            np.testing.assert_array_equal(got, want)


class TrimTests(unittest.TestCase):
    def test_drop_by_id_box_and_keep_wins(self):
        sc = scene(quad(0, 0, 100, 100, 0.0), quad(0, 0, 100, 100, 10.0))
        placed, meta = X.trimmed(sc, {'ops': [{'op': 'drop', 'ids': ['0:1']}]})
        self.assertEqual(len(placed), 1)
        placed, meta = X.trimmed(sc, {'ops': [{'op': 'drop', 'h': [5, 20]}, {'op': 'keep', 'ids': ['0:1']}]})
        self.assertEqual(len(placed), 2)
        self.assertEqual(meta[1][:, 1].tolist(), [1.0, 1.0])                        # kept: spared by the cut too
        placed, _ = X.trimmed(sc, {'ops': [{'op': 'drop', 'box': [0, 412, 100, 512]}]})
        self.assertEqual(placed, [])

    def test_cut_takes_the_lowest_and_stays_in_its_box(self):
        sp = spans([[u, v, 2.0] for u in range(0, 512, 4) for v in range(0, 512, 4)])
        lay = {'target': [{}], 'ops': [{'op': 'cut', 'above': 3.0}, {'op': 'cut', 'h': 4.0, 'box': [0, 0, 256, 512]}]}
        cut = X.cut_raster(lay, sp, FRAME, 64)
        self.assertAlmostEqual(float(cut[32, 10]), 4.0, places=3)
        self.assertAlmostEqual(float(cut[32, 50]), 5.0, places=3)
        self.assertIsNone(X.cut_raster({'ops': []}, sp, FRAME))
        np.testing.assert_array_equal(X.cut_raster(lay, sp, FRAME, 64, mask=X.targets(lay, sp)), cut)


class StartTests(unittest.TestCase):
    def test_a_view_starts_without_the_other_stages(self):
        """The surveyor calls `extract view` and `mg view` by the hundred: neither loads scipy or the CLI's
        stages before it needs them."""
        for mod in ('extract', 'view'):
            code = (f"import sys, tools.mapgen.{mod}; "
                    "print([m for m in ('scipy', 'urllib.request', 'tools.mapgen.cli') if m in sys.modules])")
            r = subprocess.run([sys.executable, '-c', code], capture_output=True, text=True, cwd=REPO)
            self.assertEqual((r.returncode, r.stdout.strip()), (0, '[]'), r.stderr)


@unittest.skipUnless(HAVE_GL, 'needs moderngl and a headless EGL context')
class CoverageTests(unittest.TestCase):
    def test_status_is_as_its_words(self):
        words = np.array(['hidden', '', 'bare', 'visible', 'outside', 'empty', 'hidden'])
        st = X.Status(np.array([X.Status.WORDS.index(w) for w in words], np.int8))
        self.assertEqual((len(st), st.tolist(), st[2], st[-1]), (7, words.tolist(), 'bare', 'hidden'))
        for w in X.Status.WORDS:
            np.testing.assert_array_equal(st == w, words == w)
            np.testing.assert_array_equal(st != w, words != w)
        for at in (words != '', np.array([6, 0]), slice(1, 4)):
            np.testing.assert_array_equal(np.asarray(st[at]), words[at])
        np.testing.assert_array_equal(np.unique(st), np.unique(words))

    def test_roof_hides_floor_until_cut_or_dropped(self):
        floor = quad(0, 0, 512, 512, 0.0)
        roof = quad(100, 300, 200, 400, 6.0)
        sc = scene(floor, roof)
        # floor spans inside and outside the roof's footprint (map v = 512 - n)
        sp = spans([[150, 162, 0.0], [300, 300, 0.0]])
        lay = {'name': 'L0', 'target': [{}], 'ops': []}
        summ, st, hider, vis, _ = X.coverage(sc, lay, sp, FRAME, g=512)
        self.assertEqual(st.tolist(), ['hidden', 'visible'])
        self.assertEqual(summ['hiders'][0]['id'], '0:1')
        for op in ({'op': 'cut', 'above': 3.0}, {'op': 'drop', 'ids': ['0:1']}):
            summ, st, _, _, _ = X.coverage(sc, {**lay, 'ops': [op]}, sp, FRAME, g=512)
            self.assertEqual(summ['visible_share'], 1.0, op)

    def test_floor_with_nothing_drawn_is_bare_and_left_out(self):
        # a gangway: collision floor with no visual mesh over it at any height, which no trim can show
        sc = scene(quad(0, 0, 256, 512, 0.0))
        sp = spans([[100, 100, 0.0], [400, 100, 0.0]])
        lay = {'name': 'L0', 'target': [{}], 'ops': []}
        summ, st, _, _, _ = X.coverage(sc, lay, sp, FRAME, g=512)
        self.assertEqual(st.tolist(), ['visible', 'bare'])
        self.assertEqual(summ['visible_share'], 1.0)
        tot = X.overall(sp, [st])
        self.assertEqual(tot['visible_share'], 1.0)

    def test_keep_spares_from_the_cut(self):
        sc = scene(quad(0, 0, 512, 512, 0.0), quad(100, 300, 200, 400, 6.0))
        sp = spans([[150, 162, 0.0]])
        lay = {'name': 'L0', 'target': [{}], 'ops': [{'op': 'cut', 'above': 3.0}, {'op': 'keep', 'ids': ['0:1']}]}
        _, st, _, _, _ = X.coverage(sc, lay, sp, FRAME, g=512)
        self.assertEqual(st.tolist(), ['hidden'])



class SurveyTests(unittest.TestCase):
    """SPEC 18: the floor nobody walks, from unreached spans a layer shows at its floor's height."""

    def test_basin_is_floor_island_and_pile_are_not(self):
        import os
        import tempfile
        from shapely.geometry import box
        from tools.mapgen import bundle
        from tools.mapgen.tests import soup
        with tempfile.TemporaryDirectory() as d:
            b = bundle.Bundle('900', repo=d)
            b.write_json(soup.frame(), 'frame.json')
            np.savez(b.path('nav', 'main.spans.npz'), bmin=np.zeros(3), cs=1.0, ch=0.1, width=80, height=80)
            cells = {}
            for i in range(40):
                for j in range(40):
                    cells[i, j] = (0.0, True)
            for i in range(15, 25):                        # a basin at the street's height that nobody enters
                for j in range(15, 25):
                    cells[i, j] = (0.3, False)
            for i in range(30, 40):                        # a pile 5 yalm up: the top of something, not floor
                for j in range(0, 10):
                    cells[i, j] = (5.0, False)
            for i in range(60, 70):                        # an island far from the street
                for j in range(60, 70):
                    cells[i, j] = (0.0, False)
            ij = np.array(list(cells), int)
            h = np.array([v[0] for v in cells.values()])
            reached = np.array([v[1] for v in cells.values()])
            sp = {'u': ij[:, 0] + 0.5, 'v': 512 - (ij[:, 1] + 0.5), 'h': h, 'source': np.full(len(h), 'main'),
                  'level': np.zeros(len(h), int), 'reached': reached, 'water': np.zeros(len(h), bool),
                  'vehicle': np.zeros(len(h), bool),
                  'i': ij[:, 0], 'j': ij[:, 1], 'cell_u2': 1.0, 'step': 1.05}
            street = box(0, 472, 40, 512).difference(box(15, 487, 25, 497)).difference(box(30, 502, 40, 512))
            b.write_features([bundle.feature('walkable.0.a', 'walkable', street, level=0, piece=0, h=[0.0, 0.0])],
                             'geometry', 'walkable.geojson')
            b.write_features([], 'geometry', 'features.geojson')
            trim = {'trims': [{'name': 'ground', 'target': [{}]}]}
            per = {'ground': (None, None, np.ones(len(h), bool), None)}
            out = X.survey(b, sp, per, trim)
            self.assertEqual(len(out), 1)
            f = out[0]
            self.assertEqual(f['geometry'].bounds, (15.0, 487.0, 25.0, 497.0))
            self.assertEqual({k: f['properties'][k] for k in ('level', 'context', 'water', 'layers', 'area_yalm2')},
                             {'level': 0, 'context': False, 'water': False, 'layers': ['ground'], 'area_yalm2': 100.0})
            self.assertTrue(f['properties']['reason'].startswith('not reached'))
            self.assertFalse(os.path.exists(b.extract))   # survey writes nothing itself
            boat = {'op': 'scenery', 'box': [14, 486, 26, 498], 'h': [0, 1], 'why': 'a boat'}
            trim['trims'][0]['ops'] = [boat]
            self.assertEqual(X.vehicles(trim), [boat])
            sp['vehicle'] = X.in_box(sp['u'], sp['v'], boat['box'])            # SPEC 23: a deck is not floor
            self.assertEqual(X.survey(b, sp, per, trim), [])
            sp['vehicle'] = np.zeros(len(h), bool)
            trim['trims'][0]['ops'] = []
            for role, reason in (('departure', 'past an exit'), ('residential', 'past a residential exit')):
                with self.subTest(role=role):          # the island, past an exit: the way on, or the Mog House's
                    b.write_features([bundle.feature('zone_line.z1', 'zone_line', box(58, 440, 60, 455), rid='z1',
                                                     dest_zone=2 if role == 'departure' else 900, role=role)],
                                     'geometry', 'features.geojson')
                    island = [f for f in X.survey(b, sp, per, trim) if f['geometry'].bounds[0] == 60.0]
                    self.assertEqual(len(island), 1)
                    self.assertTrue(island[0]['properties']['context'])
                    self.assertTrue(island[0]['properties']['reason'].startswith(reason), island[0]['properties'])


    def test_water_seen_from_above(self):
        """SPEC 23: water shows where no layer draws more than WATER_TOL over it, the open view joined to it counts
        as water, a pier over it hides it, and water under a roof everywhere writes no file."""
        import os
        import tempfile
        from unittest import mock
        from tools.mapgen import bundle, imgio
        from tools.mapgen.frame import grids
        from tools.mapgen.tests import soup
        with tempfile.TemporaryDirectory() as d:
            b = bundle.Bundle('900', repo=d)
            b.write_json(soup.frame(), 'frame.json')
            g = grids(b.frame()['s'])['height']
            w = np.full((g, g), np.nan, np.float32)
            w[:, g // 2:] = -2.0                                   # water in the east half
            top = np.full((g, g), np.nan, np.float32)
            top[:, :g // 2] = 0.0                                  # the town in the west half
            top[: g // 4, g // 2: 3 * g // 4] = 0.0                # a pier over the water
            top[: g // 4, 3 * g // 4:] = -1.5                      # a shallow wash, within WATER_TOL
            top[g // 2:, g // 2:] = -2.0                           # the water surface itself
            with mock.patch.object(X, 'water_surface', return_value=w):
                share = X.write_water(b, {'ground': top})
                shown, side = imgio.read_height(b.extract, 'water')
                self.assertEqual(side['layers'], ['ground'])
                self.assertFalse(np.isfinite(shown[:, :g // 2]).any())               # the town
                self.assertFalse(np.isfinite(shown[: g // 4, g // 2: 3 * g // 4]).any())   # under the pier
                self.assertTrue(np.isfinite(shown[g // 4:, g // 2:]).all())          # open view and water
                self.assertTrue(np.isfinite(shown[: g // 4, 3 * g // 4:]).all())
                self.assertAlmostEqual(share, 0.5 - 1 / 16, places=3)
                self.assertEqual(X.write_water(b, {'ground': np.zeros((g, g), np.float32)}), 0.0)
                self.assertFalse(os.path.exists(os.path.join(b.extract, 'water.webp')))


if __name__ == '__main__':
    unittest.main()
