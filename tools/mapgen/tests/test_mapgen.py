import json
import math
import os
import shutil
import sys
import tempfile
import unittest
from types import SimpleNamespace

import numpy as np
import shapely
from shapely.affinity import translate
from shapely.geometry import LineString, Point, Polygon, box

from tools.gatherers.dat import DEFAULT_ROOT, MapRecord
from tools.mapgen import bundle, check, collision, features, frame, heights, imgio, refs, walkable, zonefile
from tools.mapgen.params import DEFAULTS
from tools.mapgen.tests import synth
from tools.mapgen.tests.soup import HAVE_RECAST

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))

HAVE_CLIENT = bool(DEFAULT_ROOT) and os.path.exists(os.path.join(DEFAULT_ROOT, 'VTABLE.DAT'))
HAVE_RSVG = shutil.which('rsvg-convert') is not None


def fake_frame(scale=4, off_x=-288, off_y=-208, map_id=0, **params):
    return {'map': 't', 'zone': 245, 'map_id': map_id, 'remapster_map': 1, 's': scale / 5, 'grid': 2048,
            'record': {'scale': scale, 'off_x': off_x, 'off_y': off_y, 'file_id': 0},
            'params': {**DEFAULTS, 'theme_kind': 'town', 'art_style': 'line', **params}, 'levels': [],
            'tiers': ['own'], 'client': {}}


class FrameTests(unittest.TestCase):
    def test_bounds_are_the_frame(self):
        (x0, x1), (n0, n1) = frame.world_bounds(4, -288, -208, 0)
        f = fake_frame()
        self.assertEqual([round(v, 6) for v in frame.project(f, x0, n1)], [0, 0])
        self.assertEqual([round(v, 6) for v in frame.project(f, x1, n0)], [512, 512])
        self.assertEqual(((x0, x1), (n0, n1)), ((-360.0, 280.0), (-380.0, 260.0)))


class OwnFrameTests(unittest.TestCase):
    """A map with a `frame` in zone.json (SPEC 32)."""
    OURS = {'scale': 32, 'off_x': -254, 'off_y': -291}

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = tmp.name
        os.makedirs(os.path.join(self.repo, 'zones', '900'), exist_ok=True)
        self.game = [MapRecord(900, i, 0, 2, 0, 0, 5470 + i) for i in (0, 1)]
        self.client = SimpleNamespace(map_records=lambda: {900: self.game})

    def zone(self, **more):
        with open(zonefile.path(900, self.repo), 'w', encoding='utf-8') as fh:
            fh.write(zonefile.text({'format': zonefile.FORMAT, 'zone': 900, 'maps': [{'id': 0, **more}, {'id': 1}]}))

    def test_it_takes_the_place_of_the_games_record(self):
        self.zone(frame=self.OURS)
        ours, other = frame.records(self.client, 900, self.repo)
        self.assertEqual((ours.map_id, ours.scale, ours.off_x, ours.off_y, ours.file_id), (0, 32, -254, -291, None))
        self.assertIs(other, self.game[1])
        self.assertEqual(frame.find_record(self.client, 900, 0, self.repo), ours)

    def test_without_one_the_record_is_the_games(self):
        self.assertEqual(frame.records(self.client, 900, self.repo), self.game)      # no zone.json at all
        self.zone()
        self.assertEqual(frame.records(self.client, 900, self.repo), self.game)

    def test_mg_zones_keeps_it(self):
        self.zone(frame=self.OURS)
        self.client.file_table = lambda: {}
        self.assertEqual(zonefile.build(900, self.client, self.repo)['maps'][0]['frame'], self.OURS)

    def test_mg_zones_lists_no_old_number_that_a_map_of_ours_has(self):
        self.client.file_table = lambda: {}
        os.makedirs(os.path.join(self.repo, 'zones', '900'), exist_ok=True)
        with open(os.path.join(self.repo, 'zones', '900', 'first-addon.json'), 'w', encoding='utf-8') as fh:
            json.dump({'maps': [{'id': 0, 'bg': 'a.png'}, {'bg': 'b.png'}, {'bg': 'c.png'}]}, fh)
        self.zone()
        rest = lambda: [m['remapster'] for m in zonefile.build(900, self.client, self.repo)['remapster_only']]
        self.assertEqual(rest(), [2, 3])
        doc = zonefile.load(900, self.repo)
        doc['maps'].append({'id': 102, 'name': None, 'remapster': 2})
        with open(zonefile.path(900, self.repo), 'w', encoding='utf-8') as fh:
            fh.write(zonefile.text(doc))
        self.assertEqual(rest(), [3])

    def test_a_copy_of_a_room_is_no_map_to_draw(self):
        """An arena that a zone has three times: `same_as` with a frame says where a copy lies, and only the addon goes by that."""
        self.client.file_table = lambda: {}
        self.zone(frame=self.OURS)
        doc = zonefile.load(900, self.repo)
        copies = [{'id': i, 'name': None, 'remapster': None, 'same_as': '900/0', 'frame': {**self.OURS, 'off_x': 10.5 * i}} for i in (101, 102)]
        doc['maps'] = [m for m in doc['maps'] if m['id'] == 0] + copies
        with open(zonefile.path(900, self.repo), 'w', encoding='utf-8') as fh:
            fh.write(zonefile.text(doc))
        self.assertEqual([m for m in zonefile.build(900, self.client, self.repo)['maps'] if m['id'] > 100], copies)       # `mg zones` keeps them
        self.assertEqual((zonefile.resolve('900', self.repo), zonefile.several(900, self.repo)), ((900, 0), False))
        self.assertEqual([r.map_id for r in frame.records(self.client, 900, self.repo)], [r.map_id for r in self.game])

    def test_mg_zones_keeps_the_decks(self):
        decks = [{'map': 1, 'x': [-10, 10], 'n': [-24, 21], 'h': [0, None]}]
        self.client.file_table = lambda: {}
        self.zone()
        self.assertNotIn('decks', zonefile.build(900, self.client, self.repo))
        doc = {**zonefile.load(900, self.repo), 'decks': decks}
        with open(zonefile.path(900, self.repo), 'w', encoding='utf-8') as fh:
            fh.write(zonefile.text(doc))
        self.assertEqual(zonefile.load(900, self.repo)['decks'], decks)
        self.assertEqual(zonefile.build(900, self.client, self.repo)['decks'], decks)

    def test_a_zone_the_old_addon_never_had_gets_its_exits(self):
        """201 has no first-addon.json: setup stopped there (2026-12-31)."""
        b = bundle.Bundle('900/0', self.repo)
        f = {'zone': 900, 'map_id': 0, 'remapster_map': None, 'record': {**self.OURS, 'file_id': None}}
        self.assertEqual(features.save_ornaments(b, f, [], '2026-11-27', self.repo)['theme'], 'default')
        old = os.path.join(self.repo, 'zones', '900')
        os.makedirs(old, exist_ok=True)
        with open(os.path.join(old, 'first-addon.json'), 'w', encoding='utf-8') as fh:
            fh.write('{ "style": "woe", "maps": [], }')
        self.assertEqual(features.save_ornaments(b, f, [], '2026-11-27', self.repo)['theme'], 'woe')

    def test_no_game_map_is_left_to_compare_with(self):
        self.zone(frame=self.OURS)
        b = bundle.Bundle('900/0', self.repo)
        b.write_json({'record': {**self.OURS, 'file_id': None}, 'grid': 2048}, 'frame.json')
        imgio.write_image(b.cache, 'gamemap', np.zeros((8, 8, 3), np.uint8), {})      # from before it had the frame
        for name in ('game.png', 'art.png'):
            open(b.path('ref', name), 'w').close()
        refs.build(b, self.client, self.repo)
        self.assertFalse([n for n in os.listdir(b.cache) if n.startswith('gamemap')])
        self.assertEqual(os.listdir(os.path.join(b.cache, 'ref')), [])
        with self.assertRaisesRegex(SystemExit, 'no game map'):
            check.build(b, self.client, self.repo)


class CollisionTests(unittest.TestCase):
    def test_map_floor_bits(self):
        self.assertEqual(collision.map_floor_of(0b101 << 3), 5)
        self.assertEqual(collision.map_floor_of((2 << 26) | (7 << 3)), 23)

    def test_decrypt_is_its_own_inverse(self):
        table = bytes(range(256))
        p = bytearray(os.urandom(400))
        p[0:4] = (0x1B << 24 | 300).to_bytes(4, 'little')
        once = bytearray(p)
        collision.decrypt(once, table)
        self.assertNotEqual(once, p)
        collision.decrypt(once, table)
        self.assertEqual(once, p)

    def test_decode_axes_flags_terrain(self):
        verts = [(0, -2, 0), (4, -2, 0), (0, -2, 4)]          # client y down: height +2
        payload = synth.zonedef_payload([((3 << 3) | 4, verts, [(0, 1, 2, 0, 9, False), (0, 2, 1, 0, 0, True)])])
        t = collision.decode_triangles(payload, source=7)
        self.assertEqual(len(t['a']), 2)
        np.testing.assert_allclose(t['b'][0], [4, 0, 2])      # (x, n, h)
        np.testing.assert_allclose(t['c'][0], [0, 4, 2])
        np.testing.assert_allclose(t['normal'][0], [0, 0, 1])  # up
        self.assertEqual(t['terrain'].tolist(), [9, 0])
        self.assertEqual(t['wall'].tolist(), [False, True])
        self.assertEqual(t['map_id'].tolist(), [3, 3])
        self.assertTrue(t['roofed'].all())
        self.assertEqual(t['source'].tolist(), [7, 7])

    def test_save_load_round_trip(self):
        payload = synth.zonedef_payload([(0, [(0, 0, 0), (1, 0, 0), (0, 0, 1)], [(0, 1, 2, 0, 0, False)])])
        t = collision.decode_triangles(payload)
        with tempfile.TemporaryDirectory() as d:
            collision.save(os.path.join(d, 'c.npz'), t)
            u = collision.load(os.path.join(d, 'c.npz'))
        for k in collision.KEYS:
            np.testing.assert_array_equal(t[k], u[k])


class WalkableTests(unittest.TestCase):
    def test_union_welds_and_closes(self):
        # two triangles of a 10 x 10 square plus a 0.3-unit notch that the 0.6 closing fills
        sq = np.array([[[0, 0], [10, 0], [10, 10]], [[0, 0], [10, 10], [0, 10]]], float)
        mp = walkable.union_polygon(sq, DEFAULTS)
        self.assertEqual(len(mp.geoms), 1)
        self.assertAlmostEqual(mp.area, 100, delta=0.5)

    def test_specks_dropped(self):
        tiny = np.array([[[0, 0], [0.5, 0], [0, 0.5]]], float)
        self.assertTrue(walkable.union_polygon(tiny, DEFAULTS).is_empty)

    def test_in_frame(self):
        t = np.array([[[1, 1], [2, 1], [1, 2]], [[600, 1], [601, 1], [600, 2]]], float)
        self.assertEqual(walkable.in_frame(t).tolist(), [True, False])

    def test_line_classes(self):
        self.assertEqual(walkable.default_line_class('town', 'drop'), 'wall_built')
        self.assertEqual(walkable.default_line_class('town', 'water'), 'water_edge')
        self.assertEqual(walkable.default_line_class('field', 'drop'), 'cliff')
        self.assertEqual(walkable.default_line_class('dungeon'), 'wall')


class BundleTests(unittest.TestCase):
    def test_stable_id_ignores_start_and_direction(self):
        a = Polygon([(0, 0), (4, 0), (4, 3), (0, 3)])
        b = Polygon([(4, 3), (4, 0), (0, 0), (0, 3)])
        self.assertEqual(bundle.stable_id('walkable', 0, a), bundle.stable_id('walkable', 0, b))
        c = Polygon([(0, 0), (4, 0), (4, 3.6), (0, 3)])
        self.assertNotEqual(bundle.stable_id('walkable', 0, a), bundle.stable_id('walkable', 0, c))
        self.assertEqual(bundle.stable_id('edge', 0, LineString([(0, 0), (1, 1)])),
                         bundle.stable_id('edge', 0, LineString([(1, 1), (0, 0)])))

    def test_geojson_round_trip(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'g.geojson')
            bundle.write_geojson(p, [bundle.feature('w.0.x', 'walkable', box(0, 0, 1.23456, 2), level=0)])
            (f,) = bundle.read_geojson(p)
        self.assertEqual(f['properties'], {'kind': 'walkable', 'level': 0})
        self.assertAlmostEqual(f['geometry'].bounds[2], 1.235)

    FOLDED = [[0, 0], [3.941, 1.348], [0.88, 0.301], [0.465, -0.218], [1.5, -3], [-1, -3], [0, 0]]

    def test_a_floor_that_crosses_itself_is_sound_in_the_file_and_read_from_an_old_one(self):
        """289/0: rounded to 3 places in the file, a thin corner of a floor folded over, and shapely joined no floors with it."""
        folded, beside = Polygon(self.FOLDED), box(0.88, -1, 4, 0.301)
        self.assertFalse(folded.is_valid)
        with self.assertRaises(shapely.errors.GEOSException):
            shapely.union_all([folded, beside])
        old = {'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'id': 'w.0.0', 'properties': {'kind': 'walkable', 'level': 0},
                                                          'geometry': {'type': 'Polygon', 'coordinates': [self.FOLDED]}}]}
        with tempfile.TemporaryDirectory() as d:
            p, q = os.path.join(d, 'g.geojson'), os.path.join(d, 'old.geojson')
            bundle.write_geojson(p, [bundle.feature(f'w.0.{n}', 'walkable', g, level=0) for n, g in enumerate((folded, beside))])
            with open(p, encoding='utf-8') as fh:
                written = [shapely.geometry.shape(f['geometry']) for f in json.load(fh)['features']]
            with open(q, 'w', encoding='utf-8') as fh:
                json.dump(old, fh)
            read, before = bundle.read_geojson(p), bundle.read_geojson(q)
        for g in (written[0], read[0]['geometry'], before[0]['geometry']):
            self.assertTrue(g.is_valid)
            self.assertEqual(g.geom_type, 'Polygon')
            self.assertAlmostEqual(g.area, folded.area, 2)
        self.assertTrue(written[1].equals(beside))
        self.assertGreater(bundle.union(read, {'walkable'}).area, beside.area)

    def test_a_repair_leaves_only_areas(self):
        spike = Polygon([(0, 0), (4, 0), (4, 3), (4, 5), (4, 3), (0, 3)])         # make_valid: the area and a line
        self.assertIn('LineString', {g.geom_type for g in shapely.get_parts(shapely.make_valid(spike))})
        self.assertEqual((bundle.sound(spike).geom_type, bundle.sound(spike).area), ('Polygon', 12))
        self.assertEqual(len(bundle.sound(Polygon([(0, 0), (2, 2), (2, 0), (0, 2)])).geoms), 2)       # two real parts both stay
        flat = bundle.sound(Polygon([(0, 0), (4, 0), (2, 0)]))                    # nothing but a line
        self.assertTrue(flat.is_empty and flat.geom_type == 'MultiPolygon')
        for g in (box(0, 0, 1, 1), LineString([(0, 0), (2, 2), (2, 0), (0, 2)]), Point(1, 1)):
            self.assertIs(bundle.sound(g), g)


class RefsTests(unittest.TestCase):
    def test_pal8_offsets_and_orientation(self):
        img = np.zeros((8, 8), np.uint8)
        img[0, 0] = 1                     # top-left
        pal = np.zeros((256, 4), np.uint8)
        pal[:, 3] = 0x80
        pal[1] = (10, 20, 30, 0x80)      # BGRA
        out = refs.decode_map_dat(synth.pal8_dat(img, pal))
        self.assertEqual(out[0, 0].tolist(), [30, 20, 10, 255])
        self.assertEqual(out[0, 1].tolist(), [0, 0, 0, 255])
        self.assertEqual(out[7, 7].tolist(), [0, 0, 0, 255])

    def test_dxt3_orientation(self):
        out = refs.decode_map_dat(synth.dxt3_dat(8, 8, 0xF800))    # red, first block in the file
        self.assertEqual(out[0, 0].tolist(), [255, 0, 0, 255])
        self.assertEqual(out[7, 7].tolist(), [0, 0, 0, 255])


class GameMapShiftTests(unittest.TestCase):
    """The game map's shift comes from its dark lines, in map units: the data's (u, v) shows at (u + dx, v + dy)."""
    ROOMS = shapely.union_all([box(100, 120, 300, 260), box(250, 200, 400, 350), box(120, 300, 180, 380)])

    @staticmethod
    def drawn(walk, dx=0.0, dy=0.0, colour=(150, 115, 70), fill=None, size=512):
        """A parchment game map with the outline of `walk` in brown lines, moved by (dx, dy), and a `fill` drawn
        `fill` units up and left of it."""
        n, yx = 4, (np.arange(size * 4) + 0.5) / 4 * 512 / size              # the centres of 4 x 4 samples a pixel
        u, v = np.meshgrid(yx, yx)
        out = np.full((size * n, size * n, 3), (225, 200, 140), np.float32)
        if fill is not None:
            out[shapely.contains_xy(translate(walk, dx - fill, dy - fill), u, v)] = (242, 225, 180)
        out[shapely.contains_xy(translate(walk.boundary, dx, dy).buffer(0.75), u, v)] = colour
        out = out.reshape(size, n, size, n, 3).mean(axis=(1, 3)).round().astype(np.uint8)
        return np.dstack([out, np.full((size, size), 255, np.uint8)])

    def near(self, got, want):
        self.assertIsNotNone(got)
        self.assertLessEqual(max(abs(a - b) for a, b in zip(got, want)), 0.25, (got, want))

    def test_sign_and_size(self):
        for want in ((0, 0), (2, -1), (-1.5, 3)):
            self.near(refs.game_map_shift(self.drawn(self.ROOMS, *want), self.ROOMS), want)
        self.near(refs.game_map_shift(self.drawn(self.ROOMS, 2, -1, size=1024), self.ROOMS), (2, -1))

    def test_the_lines_count_not_the_fill(self):
        """230's case: a fill whose edge lies 1.5 units off the lines."""
        self.near(refs.game_map_shift(self.drawn(self.ROOMS, 0, 0.25, fill=1.5), self.ROOMS), (0, 0.25))

    def test_no_shift_stands_out(self):
        f = refs.game_map_shift
        noise = np.random.default_rng(1).integers(190, 220, (512, 512, 4), np.uint8)
        self.assertIsNone(f(np.full((512, 512, 4), 200, np.uint8), self.ROOMS))                 # blank
        self.assertIsNone(f(noise, self.ROOMS))                                                # parchment only
        self.assertIsNone(f(self.drawn(self.ROOMS, colour=(220, 195, 135)), self.ROOMS))         # lines too faint
        self.assertIsNone(f(self.drawn(self.ROOMS, 4.5, 0), self.ROOMS))                        # past the search
        self.assertIsNone(f(self.drawn(self.ROOMS), shapely.Polygon()))
        west, east = box(100, 100, 200, 300), box(300, 100, 400, 300)
        torn = np.minimum(self.drawn(west, -1.5, 0), self.drawn(east, 1.5, 0))                  # the halves disagree
        self.assertIsNone(f(torn, shapely.union_all([west, east])))

    def test_sidecar_and_check_agree(self):
        with tempfile.TemporaryDirectory() as tmp:
            b = bundle.Bundle('1', repo=tmp)
            self.assertIsNone(refs.client_shift(b))                                            # nothing built yet
            b.write_features([bundle.feature('w.0.x', 'walkable', self.ROOMS, level=0)], 'geometry', 'walkable.geojson')
            game = self.drawn(self.ROOMS, 2, -1)
            imgio.write_image(b.cache, 'gamemap', game, {})
            self.assertEqual(refs.client_shift(b), refs.client_shift(b, game))
            self.near([v / 4 for v in refs.client_shift(b)], (2, -1))

    def test_check_row(self):
        t = check.shift_text
        self.assertEqual(t({'best_edge_shift': [0, 1], 'recorded_shift': [0, 1]}), '[0, 1]')
        self.assertEqual(t({'best_edge_shift': None, 'recorded_shift': None}), 'no shift stands out')
        self.assertIn('gamemap.json records [6, 6]: run refs', t({'best_edge_shift': [0, 1], 'recorded_shift': [6, 6]}))
        self.assertIn('records none', t({'best_edge_shift': [0, 1], 'recorded_shift': None}))


def line_art(size=512, rect=(150, 150, 350, 330), wall=3):
    """Parchment with a cream room outlined by dark strokes, like the hand-drawn art."""
    a = np.zeros((size, size, 4), np.uint8)
    a[...] = (230, 205, 140, 255)
    x0, y0, x1, y1 = rect
    a[y0:y1, x0:x1] = (60, 30, 5, 255)
    a[y0 + wall:y1 - wall, x0 + wall:x1 - wall] = (242, 222, 175, 255)
    return a


class CheckTests(unittest.TestCase):
    def test_compare_finds_the_shift(self):
        art = line_art()
        geo = np.zeros((512, 512), bool)
        geo[153 + 5:327 + 5, 153:347] = True            # the room, 5 px low
        m, floor, walls = check.compare(geo, art, 'line')
        dx, dy = m['best_edge_shift']               # the strokes are 3 px wide: within a px of the true shift
        self.assertLessEqual(abs(dx), 1)
        self.assertLessEqual(abs(dy + 5), 1)
        geo2 = np.roll(geo, -5, axis=0)
        m2, _, _ = check.compare(geo2, art, 'line')
        self.assertGreater(m2['share_within_4px'], 0.95)

    def test_client_masks(self):
        img = np.zeros((512, 512, 4), np.uint8)
        img[...] = (222, 191, 122, 255)
        img[200:216, 120:400] = (242, 220, 170, 255)  # a street: narrow next to the median window
        floor, walls = check.client_masks(img)
        self.assertGreater(floor[200:216, 130:390].mean(), 0.9)
        self.assertLess(floor.sum(), 16 * 280 * 1.2)
        self.assertFalse(floor[300:400].any())
        self.assertTrue(walls[198:218, 120:400].any())

    def test_box_polygon_rotation(self):
        f = fake_frame(scale=5, off_x=0, off_y=-512)       # s = 1, u = x, v = 512 - n
        b = SimpleNamespace(x=10, north=10, size=(4, 1, 2), rot_y=np.pi / 2)
        p = check.box_polygon(f, b)
        minx, miny, maxx, maxy = p.bounds
        self.assertAlmostEqual(maxx - minx, 2)            # rotated: depth along x
        self.assertAlmostEqual(maxy - miny, 4)
        self.assertAlmostEqual(p.centroid.x, 10)

    def test_box_map_id(self):
        payload = synth.zonedef_payload([(1 << 3, [(0, -1, 0), (2, -1, 0), (0, -1, 2)], [(0, 1, 2, 0, 0, False)]),
                                         (2 << 3, [(0, -9, 0), (2, -9, 0), (0, -9, 2)], [(0, 1, 2, 0, 0, False)])])
        t = collision.decode_triangles(payload)
        floor = np.ones(len(t['a']), bool)
        on_low = SimpleNamespace(x=0.5, north=0.5, height=-1.5, size=(2, 2, 2))
        on_high = SimpleNamespace(x=0.5, north=0.5, height=-9.5, size=(2, 2, 2))
        self.assertEqual(check.box_map_id(t, floor, on_low), 1)
        self.assertEqual(check.box_map_id(t, floor, on_high), 2)


@unittest.skipUnless(HAVE_CLIENT, 'no FFXI install')
class ClientTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from tools.gatherers.dat import Client
        cls.client = Client()

    def test_records(self):
        r = frame.find_record(self.client, 151, 1)
        self.assertEqual((r.map_id, r.scale, r.off_x, r.off_y), (1, 2, -288, -256))
        with self.assertRaisesRegex(ValueError, 'the game has no map 151/7'):
            frame.find_record(self.client, 151, 7)
        r = frame.find_record(self.client, 245, 0)
        self.assertEqual((r.scale, r.off_x, r.off_y, r.file_id), (4, -288, -208, 5494))

    def test_lower_jeuno_collision(self):
        subs = sorted({b.param for b in self.client.rid_boxes(245) if b.id[:1] == 'm'})
        self.assertEqual(subs, list(range(454, 467)))
        t, loaded = collision.load_zone(self.client, 245, subs)
        self.assertEqual(len(t['a']), 119963)
        self.assertEqual(sorted(loaded), subs)
        self.assertEqual(set(t['map_id'].tolist()), {0})
        f = walkable.floor_mask(t, DEFAULTS)
        self.assertEqual(int((f & (t['source'] == 0)).sum()), 10378)
        self.assertEqual(int((f & (t['source'] > 0)).sum()), 11754)

    def test_client_map_decodes(self):
        with open(self.client.path(5494), 'rb') as fh:
            img = refs.decode_map_dat(fh.read())
        self.assertEqual(img.shape, (512, 512, 4))
        # burnt frame edge on both sides: the darkest column is near each border
        lum = img[..., :3].mean(axis=(0, 2))
        self.assertLess(lum[:8].min(), 20)
        self.assertLess(lum[-8:].min(), 20)


@unittest.skipUnless(HAVE_CLIENT and HAVE_RECAST, 'needs the FFXI install and Recast (build-recast)')
class LowerJeunoBakeTests(unittest.TestCase):
    """SPEC-v1 6.3 tests on 245: doors seed the right floor, zone lines are reached, every sub-area bake reaches floor,
    the floor in front of each seeded door is walkable, and the rotation of RID boxes stops the exits."""

    @classmethod
    def setUpClass(cls):
        from tools.gatherers.dat import Client
        from tools.mapgen import bake, reach
        cls.client = Client()
        cls.tmp = tempfile.TemporaryDirectory()
        b = bundle.Bundle('245', repo=cls.tmp.name)
        frame.build(b, cls.client)
        walkable.decode(b, cls.client)
        bake.build(b)
        cls.summary = reach.build(b, cls.client, {})
        features.build(b, cls.client, write_repo=False)
        walkable.build(b)
        heights.build(b)
        cls.b = b

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_doors_seed_their_floor(self):
        doors = {sd['id']: sd for sd in self.summary['main']['seeds'] if sd['kind'] == '_'}
        self.assertEqual(len(doors), 19)
        seeded = {k: v for k, v in doors.items() if v['spans']}
        self.assertEqual(sorted(set(doors) - set(seeded)), ['_6td', '_6te'])   # inner doors of shop 455
        self.assertEqual(check.unseeded_doors(self.summary), [])
        shop = {sd['id']: sd for sd in self.summary['sa455']['seeds']}
        for k in ('_6td', '_6te'):
            self.assertGreater(shop[k]['spans'], 0, k)
            self.assertAlmostEqual(shop[k]['h'], 0.15, delta=0.6)
        for k, v in seeded.items():
            self.assertAlmostEqual(v['h'], v['box_h'] - 1.5, delta=0.6, msg=k)  # the floor under the box
        for k in ('_6t2', '_6t4', '_6t6'):                                    # the three at +7.7: upper floor
            self.assertGreater(seeded[k]['h'], 5.5)

    def test_sub_area_bakes_reach_floor(self):
        subs = {k: v for k, v in self.summary.items() if k.startswith('sa')}
        self.assertEqual(len(subs), 13)
        self.assertTrue(all(v['reached'] > 0 for v in subs.values()))

    def test_zone_lines_reached_and_exits_stop(self):
        from tools.mapgen import bake, reach
        s = bake.load_spans(self.b.path('nav', 'main.spans.npz'))
        r = reach.load(self.b)
        x, n = reach.centres(s)
        for rb in reach.rid_boxes(self.client, 245):
            if rb.kind == 'z':
                self.assertTrue(r['main_reached'][reach.box_spans(s, rb, grow=0.0)].any(), rb.id)
        u, v = 0.8 * x + 288, -0.8 * n + 208
        west_arc = (u > 255) & (u < 280) & (v > 130) & (v < 150)         # Upper Jeuno's ring past z6t2
        self.assertLess(r['main_reached'][west_arc].mean(), 0.05)

    def test_zone_lines_and_exit_ornaments(self):
        zl = {f['properties']['rid']: f['properties'] for f in self.b.read_features('geometry', 'features.geojson')
              if f['properties']['kind'] == 'zone_line'}
        dest = {k: p.get('dest_zone') for k, p in zl.items() if p['role'] == 'departure'}
        self.assertEqual(dest, {'z6t0': 110, 'z6t2': 244, 'z6t4': 246})
        self.assertEqual(zl['zmru']['role'], 'residential')                # the Mog House entrance
        self.assertEqual(sorted(k for k, p in zl.items() if p['role'] == 'arrival'), ['z6t1', 'z6t3', 'z6t5', 'zmrr'])
        orn = {o['id']: o for o in self.b.read_json('ornaments.json')['generated']}
        self.assertEqual(len(orn), 8)
        self.assertEqual(orn['exit.zone_line:z6t0']['style'], 'label.exit.field')   # Rolanberry Fields
        self.assertEqual(orn['exit.zone_line:z6t2']['style'], 'label.exit.city')
        self.assertEqual(orn['exit.residential:zmru']['label']['text'], {'key': 'exit.residential'})
        # each exit label lies outward: from the arrival box through the departure box
        for k, a in (('z6t0', 'z6t1'), ('z6t2', 'z6t3'), ('z6t4', 'z6t5'), ('zmru', 'zmrr')):
            dx, dn = zl[k]['world'][0] - zl[a]['world'][0], zl[k]['world'][1] - zl[a]['world'][1]
            ex, en = zl[k]['dir']
            self.assertGreater(dx * ex + dn * en, 0, k)

    def test_door_and_exit_cuts(self):
        edges = self.b.read_features('geometry', 'edges.geojson')
        cut = {e['properties']['rid'] for e in edges if e['properties'].get('cut')}
        doors = {sd['id'] for sd in self.summary['main']['seeds'] if sd['kind'] == '_'}
        self.assertEqual(sorted(doors - cut), ['_6td', '_6te'])          # inner doors of shop 455: no street edge
        self.assertTrue({'z6t0', 'z6t2', 'z6t4', 'zmru'} <= cut)
        self.assertTrue(any(e['properties']['kind'] == 'inner' for e in edges if e['properties'].get('cut')))

    def test_door_fronts_walkable(self):
        from tools.mapgen import reach
        walk = bundle.union(self.b.read_features('geometry', 'walkable.geojson'), {'walkable'})
        fr = self.b.frame()
        seeded = {sd['id'] for sd in self.summary['main']['seeds'] if sd['kind'] == '_' and sd['spans']}
        for rb in reach.rid_boxes(self.client, 245):
            if rb.id not in seeded:
                continue
            ok = False
            for side in (-1, 1):            # one side of the door is the street, 1 yalm out
                c, s_ = math.cos(rb.rot), math.sin(rb.rot)
                dn = side * (rb.size[2] / 2 + 1.0)
                pt = frame.project(fr, rb.x - dn * s_, rb.n + dn * c)
                ok |= walk.distance(Point(*pt)) <= 0.5
            self.assertTrue(ok, rb.id)


class OrnamentFileTests(unittest.TestCase):
    def test_committed_245_ornaments_validate(self):
        import subprocess
        r = subprocess.run([sys.executable, '-I', 'tools/ornaments/validate.py',
                            'zones/245/0/ornaments.json', 'docs/ornaments/examples/theme-default.json'],
                           capture_output=True, text=True, cwd=REPO)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


@unittest.skipUnless(HAVE_CLIENT and HAVE_RECAST, 'needs the FFXI install and Recast (build-recast)')
class ReachOffTests(unittest.TestCase):
    """SPEC-v1 6.4: with reach off (151_1, three or more records) the walkable union is the POC polygon."""

    def test_151_1_matches_poc(self):
        from tools.gatherers.dat import Client
        from tools.mapgen import bake, reach
        client = Client()
        with tempfile.TemporaryDirectory() as tmp:
            b = bundle.Bundle('151/1', repo=tmp)
            frame.build(b, client)
            walkable.decode(b, client)
            bake.build(b)
            reach.build(b, client, {})
            walkable.build(b)
            fr = b.frame()
            self.assertEqual(fr['params']['reach'], 'off')
            poc = walkable.poc_polygon(collision.load(b.path('collision.npz')), fr)
            walk = bundle.union(b.read_features('geometry', 'walkable.geojson'), {'walkable'})
        self.assertLess(abs(walk.area / poc.area - 1), 0.001)
        self.assertLess(poc.hausdorff_distance(walk), 0.2)


if __name__ == '__main__':
    unittest.main()
