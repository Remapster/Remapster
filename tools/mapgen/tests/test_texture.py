"""The mesh decoder port (mmb.py) on synthetic payloads, and the texture renderer (texture.py) on synthetic quads.
Render tests need moderngl and a headless EGL context; they are skipped without them."""
import functools
import os
import struct
import tempfile
import unittest
from unittest import mock

import numpy as np

from tools.mapgen import mmb
from tools.mapgen.tests.soup import HAVE_RECAST

try:
    from tools.mapgen import texture
    texture.context().release()
    HAVE_GL = True
except Exception:                                    # noqa: BLE001 - no moderngl, no EGL: skip the render tests
    HAVE_GL = False


def xor_reference(buf, t1):
    """The C# DecryptZoneMesh pass 1 loop, byte by byte."""
    meta = int.from_bytes(buf[0:4], 'little')
    n = min((meta & 0xFFFFFF) - 8, len(buf) - 8)
    key, c = t1[buf[5] ^ 0xF0], 0
    for i in range(n):
        kb = key % 256
        c += 1
        key += c
        buf[8 + i] ^= (((kb << 8) | kb) >> (key % 8)) & 0xFF
        c += 1
        key += c


def submesh(tex, verts, idx, flags=0):
    """A 36-byte-stride submesh record: name, counts, vertices, index header, indices, padding to 4."""
    out = tex.encode().ljust(16, b'\0') + struct.pack('<HH', len(verts), flags)
    for (x, y, z), (u, v) in verts:
        out += struct.pack('<3f3f4B2f', x, y, z, 0, -1, 0, 0x40, 0x60, 0x80, 0x80, u, v)
    out += struct.pack('<HH', len(idx), 0) + struct.pack(f'<{len(idx)}H', *idx)
    return out + b'\0' * (-len(out) % 4)


def mesh_payload(start, offset_at=None, offset=None, config=0, name='quad'):
    head = bytearray(start)
    struct.pack_into('<I', head, 4, config)
    head[0x10:0x10 + len(name)] = name.encode()
    struct.pack_into('<I', head, 0x20, 1)
    if offset_at is not None:
        struct.pack_into('<I', head, offset_at, offset)
    quad = [((0, 0, 0), (0, 0)), ((1, 0, 0), (1, 0)), ((1, 0, 1), (1, 1)), ((0, 0, 1), (0, 1))]
    return bytes(head) + submesh('tex01', quad, [0, 1, 2, 0, 2, 3])


class DecoderTests(unittest.TestCase):
    def test_xor_closed_form_matches_the_loop(self):
        t1 = bytes((i * 37 + 11) % 256 for i in range(256))
        rng = np.random.default_rng(3)
        raw = bytearray(rng.integers(0, 256, 70000, dtype=np.uint8).tobytes())   # past 32 KB: 64-bit keys
        raw[0:4] = (70000 | (6 << 24)).to_bytes(4, 'little')
        raw[6:8] = b'\0\0'
        a, b = bytearray(raw), bytearray(raw)
        xor_reference(a, t1)
        mmb.decrypt_mesh(b, t1, t1)
        self.assertEqual(a, b)

    def test_block_swap(self):
        t2 = bytes([1] * 256)                         # key2 odd on the first block only (key1 + 9 keeps it even after)
        buf = bytearray(8 + 32)
        buf[0:4] = (40 | (1 << 24)).to_bytes(4, 'little')
        buf[6:8] = b'\xff\xff'
        buf[8:40] = bytes(range(32))
        mmb.decrypt_mesh(buf, bytes(256), t2)
        self.assertEqual(bytes(buf[8:16]), bytes(range(16, 24)))
        self.assertEqual(bytes(buf[24:32]), bytes(range(0, 8)))

    def test_direct_path(self):
        m = mmb.parse_mesh(mesh_payload(0x40, 0x3C, 0x20))
        self.assertEqual((m.name, m.path), ('quad', 'direct'))
        s = m.submeshes[0]
        self.assertEqual(s.texture, 'tex01')
        self.assertEqual(s.tri.tolist(), [[0, 1, 2], [0, 2, 3]])
        self.assertEqual(s.color[0].tolist(), [0x80, 0x60, 0x40, 0x80])      # BGRA -> RGBA

    def test_alternate_and_scan_paths(self):
        self.assertEqual(mmb.parse_mesh(mesh_payload(0x80, 0x4C, 0x60)).path, 'alternate')
        self.assertEqual(mmb.parse_mesh(mesh_payload(0x80)).path, 'scan')

    def test_collision_only_and_failed(self):
        p = bytearray(mesh_payload(0x40, 0x3C, 0x20))
        struct.pack_into('<I', p, 0x20, 0)
        self.assertEqual(mmb.parse_mesh(bytes(p)).path, 'collision-only')
        junk = bytearray(0x40) + b'\x01' * 40
        struct.pack_into('<I', junk, 0x20, 1)
        self.assertEqual(mmb.parse_mesh(bytes(junk)).path, 'failed')

    def test_corrupt_vertex_clamped_to_median(self):
        verts = [((0, 0, 0), (0, 0)), ((1, 0, 0), (0, 0)), ((1e9, 0, 1), (0, 0)), ((0, 0, 1), (0, 0)),
                 ((1, 0, 1), (0, 0))]
        head = bytearray(0x40)
        struct.pack_into('<I', head, 0x20, 1)
        struct.pack_into('<I', head, 0x3C, 0x20)
        m = mmb.parse_mesh(bytes(head) + submesh('tx', verts, [0, 1, 2, 2, 3, 4]))
        self.assertEqual(m.submeshes[0].pos[2, 0], 1.0)

    def test_strips(self):
        self.assertEqual(mmb.strip_triangles(np.array([0, 1, 2, 3]), 4).tolist(), [[0, 1, 2], [2, 1, 3]])
        # degenerate windows are skipped and restart the parity, as the C# does
        self.assertEqual(mmb.strip_triangles(np.array([0, 1, 2, 2, 3, 4, 5]), 6).tolist(),
                         [[0, 1, 2], [2, 3, 4], [4, 3, 5]])
        self.assertEqual(mmb.list_triangles(np.array([0, 1, 2, 0, 1, 9]), 3).tolist(), [[0, 1, 2]])

    def test_trs(self):
        m = mmb.trs((10, 0, 0), (0, 0, np.pi / 2), (2, 1, 1))
        p = np.array([1.0, 0, 0]) @ m[:3, :3] + m[3, :3]
        np.testing.assert_allclose(p, [10, 2, 0], atol=1e-9)
        self.assertLess(np.linalg.det(mmb.trs((0, 0, 0), (0, 0, 0), (-1, 1, 1))[:3, :3]), 0)

    def test_dxt1_texture(self):
        d = bytearray(0x45 + 8)
        d[0] = 0xA1
        d[1:6] = b'model'
        struct.pack_into('<ii', d, 0x15, 4, 4)
        d[0x39:0x3D] = b'1TXD'
        struct.pack_into('<HHI', d, 0x45, 0xF800, 0, 0)
        name, img = mmb.decode_texture(bytes(d))
        self.assertEqual(name, 'model')
        self.assertEqual(img.shape, (4, 4, 4))
        self.assertEqual(img[0, 0].tolist(), [255, 0, 0, 255])

    def test_paletted_texture_rows_and_alpha(self):
        d = bytearray(57 + 1024 + 4)
        d[0] = 0x91
        struct.pack_into('<ii', d, 21, 2, 2)
        struct.pack_into('<H', d, 31, 8)
        struct.pack_into('<I', d, 53, 0x20)
        struct.pack_into('<I', d, 57 + 4, 0x80FF0000)          # entry 1: red, alpha 0x80
        d[57 + 1024:57 + 1028] = bytes([1, 0, 0, 0])            # bottom row first in the file
        _, img = mmb.decode_texture(bytes(d))
        self.assertEqual(img[1, 0].tolist(), [255, 0, 0, 255])   # alpha doubled, bottom row
        self.assertEqual(img[0, 0, 3], 0)

    def test_templates_resolve_lod_and_tail(self):
        t = mmb.Templates()
        hi = mmb.Mesh('door_h', 'sec1', 'direct', [object()])
        t.register('door_h', hi, mmb.RANK_NAME)
        lo = mmb.Mesh('x tail', 'sec2', 'direct', [object()])
        t.register('tail', lo, mmb.RANK_TAIL)
        self.assertIs(t.resolve('door_l'), hi)
        self.assertIs(t.resolve('door'), hi)
        self.assertIs(t.resolve('TAIL'), lo)
        self.assertIsNone(t.resolve('nothing'))

    def test_render_state(self):
        self.assertTrue(mmb.alpha_tested('_tree', 'x'))
        self.assertTrue(mmb.alpha_tested('tree', '_x'))
        self.assertFalse(mmb.alpha_tested('ground', 'step03'))
        self.assertTrue(mmb.is_sky('cloud01'))
        self.assertFalse(mmb.is_sky('sunakabe'))


FRAME = {'s': 1.0, 'record': {'scale': 5, 'off_x': 0, 'off_y': -512}}


def quad(x0, n0, x1, n1, h, tex='t', blend=False, alpha_test=False, rgba=(128, 128, 128, 128)):
    """A flat quad in world x/n at height h; with this FRAME, map u = x and v = 512 - n."""
    xnh = np.array([[x0, n0, h], [x1, n0, h], [x1, n1, h], [x0, n1, h]], float)
    uv = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], np.float32)
    col = np.tile(np.array(rgba, np.uint8), (4, 1))
    return mmb.Placed(xnh, col, uv, np.array([[0, 1, 2], [0, 2, 3]]), tex, blend, 'm', 0, alpha_test)


def solid(rgb, a=255, size=8):
    img = np.zeros((size, size, 4), np.uint8)
    img[..., :3] = rgb
    img[..., 3] = a
    return img


@unittest.skipUnless(HAVE_GL, 'needs moderngl and a headless EGL context')
class RenderTests(unittest.TestCase):
    def test_textured_quad_place_and_size(self):
        rgb, h, tex = texture.render([quad(100, 300, 200, 400, 5.0)], {'t': solid((0, 200, 0))}, FRAME, 512)
        rows, cols = np.nonzero(~np.isnan(h))
        self.assertEqual((cols.min(), cols.max()), (100, 199))
        self.assertEqual((rows.min(), rows.max()), (112, 211))
        np.testing.assert_allclose(rgb[150, 150], [0, 200, 0], atol=2)  # vertex colour 0x80 x 2 is about 1.0
        self.assertAlmostEqual(float(h[150, 150]), 5.0, places=4)
        self.assertTrue(tex[150, 150])
        self.assertEqual(rgb[10, 10].tolist(), list(texture.BACKGROUND))

    def test_missing_texture_draws_vertex_colour_untextured(self):
        rgb, h, tex = texture.render([quad(10, 400, 50, 450, 0.0, tex='gone')], {}, FRAME, 512)
        self.assertFalse(np.isnan(h[80, 30]))
        self.assertFalse(tex[80, 30])

    def test_higher_surface_wins_and_the_cut_drops_a_roof(self):
        floor = quad(0, 0, 512, 512, 0.0, tex='f')
        roof = quad(100, 300, 200, 400, 10.0, tex='r')
        tx = {'f': solid((0, 0, 200)), 'r': solid((200, 0, 0))}
        rgb, h, _ = texture.render([roof, floor], tx, FRAME, 512)
        np.testing.assert_allclose(rgb[150, 150], [200, 0, 0], atol=2)
        cut = np.full((512, 512), 3.0, np.float32)
        rgb, h, _ = texture.render([roof, floor], tx, FRAME, 512, cut=cut)
        np.testing.assert_allclose(rgb[150, 150], [0, 0, 200], atol=2)
        self.assertAlmostEqual(float(h[150, 150]), 0.0, places=4)

    def test_render_state_from_the_name_not_the_texture(self):
        faint = {'t': solid((0, 200, 0), a=20)}
        _, h, _ = texture.render([quad(0, 0, 100, 100, 0.0)], faint, FRAME, 256, view=(0, 412, 100))
        self.assertTrue(np.isfinite(h).all())                           # opaque: alpha ignored
        _, h, _ = texture.render([quad(0, 0, 100, 100, 0.0, alpha_test=True)], faint, FRAME, 256, view=(0, 412, 100))
        self.assertTrue(np.isnan(h).all())                              # alpha-tested foliage: dropped

    def test_blended_surface_tints_colour_only(self):
        ground = quad(0, 0, 100, 100, 0.0, tex='g')
        decal = quad(0, 0, 100, 100, 0.5, tex='d', blend=True, rgba=(128, 128, 128, 64))
        tx = {'g': solid((0, 0, 200)), 'd': solid((200, 0, 0), a=128)}
        rgb, h, _ = texture.render([decal, ground], tx, FRAME, 64, view=(0, 412, 100))
        r, g, b = rgb[32, 32].tolist()
        self.assertGreater(r, 50)
        self.assertGreater(b, 50)
        self.assertAlmostEqual(float(h[32, 32]), 0.0, places=4)

    def test_view_window(self):
        _, h, _ = texture.render([quad(100, 300, 200, 400, 1.0)], {}, FRAME, 100, view=(150, 162, 100))
        rows, cols = np.nonzero(~np.isnan(h))
        self.assertEqual((cols.min(), cols.max(), rows.min(), rows.max()), (0, 49, 0, 49))

    def test_windows_of_one_drawing_are_what_render_gives(self):
        """A Drawing draws many windows from buffers it uploads once: each is render's, with and without a cut, also
        where only a blended surface lies (nothing, to a texture map), and also when picture (no float target) and
        heights take turns."""
        placed = [quad(0, 0, 200, 512, 0.0, tex='g'), quad(100, 300, 200, 400, 10.0, tex='r'),
                  quad(150, 100, 300, 200, 0.5, tex='d', blend=True, rgba=(128, 128, 128, 64))]
        tx = {'g': solid((0, 0, 200)), 'r': solid((200, 0, 0)), 'd': solid((0, 200, 0), a=128)}
        cut = np.full((64, 64), 3.0, np.float32)
        ctx = texture.context()
        self.addCleanup(ctx.release)
        d = texture.Drawing(placed, tx, FRAME, ctx)
        self.addCleanup(d.release)
        for view in ((0.0, 0.0, 512.0), (128.0, 256.0, 128.0), (0.0, 0.0, 512.0), (256.0, 0.0, 256.0)):
            for c in (None, cut):
                want, h, _ = texture.render(placed, tx, FRAME, 256, view, c, ctx)     # one context at a time
                rgb, covered = d.picture(256, view, c)
                np.testing.assert_array_equal(rgb, want)
                np.testing.assert_array_equal(covered, np.isfinite(h))
                np.testing.assert_array_equal(d.window(256, view, c)[1], h)
                np.testing.assert_array_equal(d.heights(256, view, c), h)

    def test_empty_windows(self):
        """`empty` is true only where render draws nothing."""
        ctx = texture.context()
        self.addCleanup(ctx.release)
        d = texture.Drawing([quad(100, 300, 200, 400, 5.0)], {}, FRAME, ctx)         # map v 112 to 212
        self.addCleanup(d.release)
        for view, want in (((0.0, 0.0, 64.0), True), ((256.0, 0.0, 256.0), True), ((0.0, 256.0, 256.0), True),
                           ((0.0, 0.0, 256.0), False), ((120.0, 130.0, 8.0), False), ((200.0, 112.0, 64.0), False)):
            self.assertEqual(d.empty(view, 64), want, view)
        self.assertTrue(texture.Drawing([], {}, FRAME, ctx).empty((0.0, 0.0, 512.0), 64))


def _have_client():
    from tools.gatherers.dat import DEFAULT_ROOT
    return bool(DEFAULT_ROOT) and os.path.exists(os.path.join(DEFAULT_ROOT, 'FFXiMain.dll'))


@functools.lru_cache(None)
def lower_jeuno():
    """245 up to the `render` stage, built from the game's data in a temporary repository: neither the finished map's files
    nor the machine's cache. Both classes below share it."""
    from tools.gatherers.dat import Client
    from tools.mapgen import bake, features, frame, heights, reach, render, walkable
    from tools.mapgen.bundle import Bundle
    tmp = tempfile.TemporaryDirectory()
    unittest.addModuleCleanup(tmp.cleanup)
    b, client = Bundle('245', repo=tmp.name), Client()
    frame.build(b, client)
    walkable.decode(b, client)
    bake.build(b)
    reach.build(b, client, {})
    features.build(b, client, write_repo=False)
    walkable.build(b)
    heights.build(b)
    render.build(b)
    return b


@unittest.skipUnless(HAVE_GL and _have_client() and HAVE_RECAST, 'needs a GL context, the FFXI install and Recast')
class LowerJeunoProbeTests(unittest.TestCase):
    def test_probe_gate(self):
        from tools.gatherers.dat import Client
        r = texture.probe(lower_jeuno(), Client())
        self.assertEqual(r['zone_meshes'], {'direct': 219, 'collision-only': 7})
        self.assertEqual(r['zone_texture_sections'], {'sections': 98, 'decoded': 98})
        self.assertGreaterEqual(r['mesh_share_direct_or_alternate'], texture.GATE_MESHES)
        self.assertGreaterEqual(r['l0_walkable_textured'], texture.GATE_COVER)
        self.assertEqual(r['verdict'], 'go')


def profile(depth, px_per_mu, a, b, n=400):
    """Depth sampled along the map-unit segment a -> b: (distance in yalm, heights)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    pts = a + (b - a) * np.linspace(0, 1, n)[:, None]
    h = np.array([depth[int(p[1] * px_per_mu), int(p[0] * px_per_mu)] for p in pts])
    return np.linspace(0, np.linalg.norm(b - a), n), h


class StandsTests(unittest.TestCase):
    """The texture stage draws nothing when nothing it reads changed and its files are as it left them."""

    def setUp(self):
        from tools.mapgen.bundle import Bundle, feature
        from shapely.geometry import box
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dat = os.path.join(self.tmp.name, 'zone.dat')
        with open(self.dat, 'wb') as fh:
            fh.write(b'dat')
        self.b = Bundle('900', repo=self.tmp.name)
        self.b.write_json({'s': 1.0, 'zone': 900, 'client': {}, 'record': {'off_x': 0, 'off_y': 0}, 'tiers': ['own'],
                           'params': {'cut_above': 3.0}}, 'frame.json')
        self.b.write_features([feature('w', 'walkable', box(20, 20, 220, 120), level=0, piece=0, h=[0, 6])],
                              'geometry', 'walkable.geojson')
        np.save(self.b.path('render', 'cut_L0.npy'), np.zeros((2048, 2048), np.float32))
        self.client = mock.Mock(path=lambda fid: self.dat)
        self.drawn = 0

        def picture(w, view, cut):
            self.drawn += 1
            return np.zeros((w, w, 3), np.uint8), np.ones((w, w), bool)
        drawing = mock.Mock(picture=picture, empty=lambda view, w: False)
        for p in (mock.patch.object(texture.zonecut, 'scene', return_value=([], {})),
                  mock.patch.object(texture, 'context'), mock.patch.object(texture, 'Drawing', return_value=drawing),
                  mock.patch.object(texture, 'grids', return_value={'texture': 2048, 'height': 2048})):
            p.start()
            self.addCleanup(p.stop)

    def builds(self):
        was, out = self.drawn, texture.build(self.b, self.client)
        self.assertEqual(out['levels'], 'L0')
        return self.drawn > was

    def test_stands_until_something_changes(self):
        self.assertTrue(self.builds())
        self.assertFalse(self.builds())
        with open(self.dat, 'wb') as fh:                                       # the game's data
            fh.write(b'other')
        self.assertTrue(self.builds())
        np.save(self.b.path('render', 'cut_L0.npy'), np.ones((2048, 2048), np.float32))
        self.assertTrue(self.builds())
        self.b.write_json({**self.b.frame(), 's': 1.5}, 'frame.json')
        self.assertTrue(self.builds())
        self.assertFalse(self.builds())
        os.remove(os.path.join(self.b.cache, 'texturemap.full.webp'))
        self.assertTrue(self.builds())

    def test_a_stage_that_stopped_is_run_again(self):
        self.assertTrue(self.builds())
        with open(self.dat, 'wb') as fh:
            fh.write(b'other')
        with mock.patch.object(texture.imgio, 'start_parts', side_effect=OSError('disk full')), self.assertRaises(OSError):
            self.builds()
        self.assertTrue(self.builds())


@unittest.skipUnless(HAVE_GL and _have_client() and HAVE_RECAST, 'needs a GL context, the FFXI install and Recast')
class LowerJeunoTextureMapTests(unittest.TestCase):
    """The texture stage on 245 (SPEC 7): the level maps cover the walkable area, and the stairwell to the Upper Jeuno
    exit (north-east of the crossroads at map (304, 167)) shows its treads in the rendered height."""

    @classmethod
    def setUpClass(cls):
        from tools.gatherers.dat import Client
        cls.bundle = lower_jeuno()
        cls.out = texture.build(cls.bundle, Client())

    def test_sizes_and_levels(self):
        from tools.mapgen import imgio
        self.assertEqual(self.out['levels'], 'L0,L1')
        for name in ('texturemap.L0', 'texturemap.L1', 'texturemap.full'):
            side = imgio.sidecar(self.bundle.cache, name)
            self.assertEqual(side['size'], [8192, 8192])
            self.assertEqual(side['px_per_yalm'], 12.8)

    def test_covers_walkable(self):
        self.assertGreaterEqual(self.out['L0_walkable_drawn'], 0.98)
        self.assertGreaterEqual(self.out['L1_walkable_drawn'], 0.98)

    def test_exit_stairwell_treads_in_depth(self):
        from tools.gatherers.dat import Client
        frame = self.bundle.frame()
        subs = [int(k) for k in frame['client'].get('sub_area_dats', {})]
        placed, lookup, _ = texture.gather(mmb.load_zone(Client(), frame['zone'], subs))
        cut = np.load(self.bundle.path('render', 'cut_L0.npy'))
        u0, v0, side, px = 296, 136, 40, 16                  # the stairwell, at the texture grid's 16 px a map unit
        k = cut.shape[0] / 512
        _, d, _ = texture.render(placed, lookup, frame, side * px, (u0, v0, side),
                                 cut[int(v0 * k):int((v0 + side) * k), int(u0 * k):int((u0 + side) * k)])
        dist, h = profile(d, px, (302 - u0, 170 - v0), (316 - u0, 142 - v0))
        rises = np.where((np.diff(h) > 0.15) & (np.diff(h) < 0.4))[0]      # the 1-yalm kerb at the top is not a tread
        self.assertEqual(len(rises), 16)
        self.assertTrue(np.allclose(np.diff(h)[rises], 0.25, atol=0.02))
        gaps = np.diff(dist[rises]) * 1.25                   # yalm along the profile
        self.assertLess(np.std(gaps) / np.mean(gaps), 0.15)   # periodic
        self.assertTrue(0.6 < np.mean(gaps) < 1.4)


if __name__ == '__main__':
    unittest.main()
