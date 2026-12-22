"""zones/ layout and image formats (SPEC.md v2 sections 4 and 5, build step 1): imgio round trips, tiling, windowed
reads, atomic writes, the zones path, and the stages' published files."""
import json
import os
import shutil
import stat
import tempfile
import unittest
from unittest import mock

import numpy as np

from tools.mapgen import bundle, frame, imgio
from tools.mapgen.tests import soup

META = {'frame': 'frame.json', 'grid': 64, 'px_per_yalm': 1.0, 'level': 0, 'cut': None,
        'source': {'tiers': ['own'], 'tool': 'test'}}


def rgba(rows, cols, seed=0):
    rng = np.random.default_rng(seed)
    return rng.integers(0, 256, (rows, cols, 4), dtype=np.uint8)


def contents(folder):
    out = {}
    for n in os.listdir(folder):
        with open(os.path.join(folder, n), 'rb') as fh:
            out[n] = fh.read()
    return out


class TempDir(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = self.tmp.name

    def tearDown(self):
        for root, _, files in os.walk(self.d):
            for f in files:
                os.chmod(os.path.join(root, f), 0o644)
        self.tmp.cleanup()

    def files(self):
        return sorted(os.listdir(self.d))


class ImageTests(TempDir):
    def test_rgba_round_trip_is_exact_under_alpha_zero(self):
        a = rgba(40, 50)
        a[:5, :, 3] = 0                                  # colour under alpha 0 is kept (exact=True)
        imgio.write_image(self.d, 'pic', a, META)
        b, side = imgio.read_image(self.d, 'pic')
        np.testing.assert_array_equal(a, b)
        self.assertEqual(side['format'], 'remapster-raster/1')
        self.assertEqual(side['size'], [50, 40])
        self.assertIsNone(side['tiles'])

    def test_rgb_round_trip(self):
        a = rgba(30, 20)[..., :3].copy()
        imgio.write_image(self.d, 'pic', a, META)
        np.testing.assert_array_equal(imgio.read_image(self.d, 'pic')[0], a)

    def test_file_is_lossless_webp(self):
        imgio.write_image(self.d, 'pic', rgba(8, 8), META)
        with open(os.path.join(self.d, 'pic.webp'), 'rb') as fh:
            head = fh.read(16)
        self.assertEqual((head[:4], head[8:12], head[12:16]), (b'RIFF', b'WEBP', b'VP8L'))

    def test_bad_shape_is_refused(self):
        with self.assertRaises(ValueError):
            imgio.write_image(self.d, 'pic', np.zeros((4, 4), np.uint8), META)

    def test_rewrite_unchanged_keeps_date_and_bytes(self):
        a = rgba(16, 16)
        imgio.write_image(self.d, 'pic', a, META)
        side = os.path.join(self.d, 'pic.json')
        with open(side) as fh:
            doc = json.load(fh)
        doc['source']['date'] = '2000-01-01'
        with open(side, 'w') as fh:
            json.dump(doc, fh)
        imgio.write_image(self.d, 'pic', a, META)
        self.assertEqual(imgio.sidecar(self.d, 'pic')['source']['date'], '2000-01-01')
        a[0, 0] = 0
        imgio.write_image(self.d, 'pic', a, META)
        self.assertNotEqual(imgio.sidecar(self.d, 'pic')['source']['date'], '2000-01-01')

    def test_encoding_is_deterministic(self):
        a = rgba(64, 64)
        self.assertEqual(imgio.encode(a), imgio.encode(a.copy()))

    def test_texture_setting_keeps_the_pixels(self):
        """The texture maps' faster setting changes the bytes only."""
        a = rgba(64, 64)[..., :3].copy()
        imgio.write_parts(self.d, 'pic', a.shape[:2], 3, lambda x, y, w, h: a[y:y + h, x:x + w], META,
                          webp=imgio.TEXTURE)
        np.testing.assert_array_equal(imgio.read_image(self.d, 'pic')[0], a)

    def test_sidecar_is_sorted_json(self):
        imgio.write_image(self.d, 'pic', rgba(4, 4), META)
        with open(os.path.join(self.d, 'pic.json')) as fh:
            text = fh.read()
        self.assertEqual(text, imgio.json_text(json.loads(text)))

    def test_read_only_original_is_replaced(self):
        """A hardlinked, read-only original (agent-in, round 3 m2) is replaced, and the link keeps the old copy."""
        imgio.write_image(self.d, 'pic', rgba(8, 8, 1), META)
        p = os.path.join(self.d, 'pic.webp')
        link = os.path.join(self.d, 'link.webp')
        os.link(p, link)
        os.chmod(p, stat.S_IRUSR)
        imgio.write_image(self.d, 'pic', rgba(8, 8, 2), META)
        np.testing.assert_array_equal(imgio.read_image(self.d, 'pic')[0], rgba(8, 8, 2))
        self.assertNotEqual(os.stat(p).st_ino, os.stat(link).st_ino)
        self.assertEqual(imgio.decode(link, 4).tolist(), rgba(8, 8, 1).tolist())


@mock.patch.object(imgio, 'TILE', 16)
@mock.patch.object(imgio, 'MAX_SIDE', 31)
class TileTests(TempDir):
    """Tiling at small sizes: MAX_SIDE 31 and TILE 16 stand for 16383 and 8192."""

    def test_limits(self):
        with mock.patch.object(imgio, 'TILE', 8192), mock.patch.object(imgio, 'MAX_SIDE', 16383):
            self.assertIsNone(imgio.tile_layout(16383, 16383))
            self.assertEqual(len(imgio.tile_layout(16384, 8000)), 2)
            self.assertEqual(len(imgio.tile_layout(32768, 32768)), 16)

    def test_fits_in_one_file(self):
        imgio.write_image(self.d, 'pic', rgba(31, 31), META)
        self.assertEqual(self.files(), ['pic.json', 'pic.webp'])

    def test_tiled_round_trip(self):
        a = rgba(40, 33)
        side = imgio.write_image(self.d, 'pic', a, META)
        self.assertEqual(self.files(), ['pic.0_0.webp', 'pic.0_1.webp', 'pic.0_2.webp', 'pic.1_0.webp',
                                        'pic.1_1.webp', 'pic.1_2.webp', 'pic.2_0.webp', 'pic.2_1.webp',
                                        'pic.2_2.webp', 'pic.json'])
        self.assertEqual(side['tiles'][-1], {'file': 'pic.2_2.webp', 'x': 32, 'y': 32, 'w': 1, 'h': 8})
        np.testing.assert_array_equal(imgio.read_image(self.d, 'pic')[0], a)

    def test_empty_tiles_are_not_written_and_read_as_zero(self):
        a = rgba(32, 48)
        a[:, 16:32, 3] = 0
        a[:, 16:32, :3] = 0
        imgio.write_image(self.d, 'pic', a, META)
        self.assertNotIn('pic.0_1.webp', self.files())
        np.testing.assert_array_equal(imgio.read_image(self.d, 'pic')[0], a)

    def test_empty_tiles_of_a_picture_without_alpha(self):
        """A texture map's tile that is all background, drawn or not (None), is not written and reads as it would."""
        paper = (250, 248, 240)
        a = rgba(32, 48)[..., :3].copy()
        a[:16, 16:32] = paper                                       # drawn, and nothing in it
        a[16:, 32:] = paper                                         # known to be empty: not drawn
        asked = []

        def part(x, y, w, h):
            asked.append((x, y))
            return None if (x, y) == (32, 16) else a[y:y + h, x:x + w]
        side = imgio.write_parts(self.d, 'pic', a.shape[:2], 3, part, META, paper)
        self.assertEqual(asked, [(0, 0), (16, 0), (32, 0), (0, 16), (16, 16), (32, 16)])
        self.assertEqual(self.files(), ['pic.0_0.webp', 'pic.0_2.webp', 'pic.1_0.webp', 'pic.1_1.webp', 'pic.json'])
        self.assertEqual(side['empty'], {'colour': [250, 248, 240], 'tiles': [[16, 0, 16, 16], [32, 16, 16, 16]]})
        np.testing.assert_array_equal(imgio.read_image(self.d, 'pic')[0], a)
        np.testing.assert_array_equal(imgio.read_image(self.d, 'pic', (10, 3, 30, 20))[0], a[3:23, 10:40])
        self.assertEqual(imgio.write_parts(self.d, 'pic', a.shape[:2], 3, part, META, paper), side)

    def test_a_picture_with_no_empty_tile_has_the_sidecar_it_had(self):
        a = rgba(32, 48)[..., :3]
        side = imgio.write_parts(self.d, 'pic', a.shape[:2], 3, lambda x, y, w, h: a[y:y + h, x:x + w], META, (1, 2, 3))
        self.assertNotIn('empty', side)
        self.assertEqual(len(side['tiles']), 6)

    def test_small_files(self):
        """A picture written in small files (4 px stands for SMALL) reads, crops and shrinks as one written whole, also
        one that would fit in one file (a town's texture map); a part known to be empty is listed once."""
        paper = (250, 248, 240)
        for shape in ((40, 33), (12, 10)):
            a = rgba(*shape)[..., :3].copy()
            a[:8, 4:8] = paper
            side = imgio.write_parts(self.d, 'pic', shape, 3, lambda x, y, w, h: a[y:y + h, x:x + w], META, paper,
                                     small=4)
            self.assertLessEqual(max(max(t['w'], t['h']) for t in side['tiles']), 4)
            self.assertEqual(side['empty']['tiles'], [[4, 0, 4, 4], [4, 4, 4, 4]])
            np.testing.assert_array_equal(imgio.read_image(self.d, 'pic')[0], a)
            np.testing.assert_array_equal(np.asarray(imgio.crop(self.d, 'pic', (3, 5, 9, 11))),
                                          np.asarray(imgio.Image.fromarray(a).crop((3, 5, 9, 11))))
            np.testing.assert_array_equal(np.asarray(imgio.reduced(self.d, 'pic', 2)),
                                          np.asarray(imgio.Image.fromarray(a).reduce(4)))     # no more than a file
            imgio.remove_image(self.d, 'pic')
        side = imgio.write_parts(self.d, 'pic', (40, 33), 3, lambda x, y, w, h: None if (x, y) == (16, 0) else
                                 np.zeros((h, w, 3), np.uint8), META, paper, small=4)
        self.assertEqual(side['empty']['tiles'], [[16, 0, 16, 16]])

    def test_images_sharing_encoders(self):
        """Images started on one Encoders are drawn now and finished later: a sidecar comes with its finish, and each
        image reads back as drawn."""
        a = rgba(32, 48)[..., :3].copy()
        b = a[::-1].copy()
        with imgio.Encoders() as encoders:
            done = [imgio.start_parts(self.d, n, p.shape[:2], 3, lambda x, y, w, h, p=p: p[y:y + h, x:x + w], META,
                                      encoders, (1, 2, 3)) for n, p in (('a', a), ('b', b))]
            self.assertNotIn('a.json', self.files())
            for f in done:
                f()
        np.testing.assert_array_equal(imgio.read_image(self.d, 'a')[0], a)
        np.testing.assert_array_equal(imgio.read_image(self.d, 'b')[0], b)

    def test_a_failed_encode_of_shared_encoders_is_told(self):
        a = rgba(32, 48)[..., :3].copy()
        with mock.patch.object(imgio, 'encode', side_effect=MemoryError), self.assertRaises(MemoryError):
            with imgio.Encoders() as encoders:
                imgio.start_parts(self.d, 'a', a.shape[:2], 3, lambda x, y, w, h: a[y:y + h, x:x + w], META,
                                  encoders, (1, 2, 3))()
        self.assertNotIn('a.json', self.files())

    def test_all_empty(self):
        side = imgio.write_parts(self.d, 'pic', (32, 48), 3, lambda *a: None, META, (9, 8, 7))
        self.assertEqual((side['tiles'], self.files()), ([], ['pic.json']))
        self.assertTrue((imgio.read_image(self.d, 'pic')[0] == (9, 8, 7)).all())
        imgio.write_parts(self.d, 'small', (8, 8), 3, lambda *a: None, META, (9, 8, 7))        # one file: written
        self.assertTrue((imgio.read_image(self.d, 'small')[0] == (9, 8, 7)).all())

    def test_a_part_that_fails_is_told(self):
        a = rgba(32, 48)
        with mock.patch.object(imgio, 'encode', side_effect=MemoryError), self.assertRaises(MemoryError):
            imgio.write_image(self.d, 'pic', a, META)
        self.assertNotIn('pic.json', self.files())

    def test_reduced_and_crop(self):
        """A look at a tiled picture without its whole in memory, and a box of it as Image.crop gives it."""
        paper = (250, 248, 240)
        a = np.zeros((32, 48, 3), np.uint8) + np.uint8([200, 100, 50])
        a[:16, 16:32] = paper
        imgio.write_parts(self.d, 'pic', a.shape[:2], 3, lambda x, y, w, h: a[y:y + h, x:x + w], META, paper)
        small = np.asarray(imgio.reduced(self.d, 'pic', 12))
        np.testing.assert_array_equal(small, a[::4, ::4])
        for box in ((10, 3, 40, 20), (-5, -5, 20, 20), (40, 20, 60, 40), (100, 100, 110, 110)):
            np.testing.assert_array_equal(np.asarray(imgio.crop(self.d, 'pic', box)),
                                          np.asarray(imgio.Image.fromarray(a).crop(box)), str(box))

    def test_window_reads_only_the_tiles_it_touches(self):
        a = rgba(48, 48)
        imgio.write_image(self.d, 'pic', a, META)
        opened = []
        real = imgio.decode
        with mock.patch.object(imgio, 'decode', lambda p, c: opened.append(os.path.basename(p)) or real(p, c)):
            w, _ = imgio.read_image(self.d, 'pic', (10, 20, 10, 5))
        np.testing.assert_array_equal(w, a[20:25, 10:20])
        self.assertEqual(sorted(opened), ['pic.1_0.webp', 'pic.1_1.webp'])

    def test_window_outside_is_refused(self):
        imgio.write_image(self.d, 'pic', rgba(48, 48), META)
        with self.assertRaises(ValueError):
            imgio.read_image(self.d, 'pic', (40, 0, 10, 4))

    def test_untiled_window(self):
        a = rgba(20, 20)
        imgio.write_image(self.d, 'pic', a, META)
        np.testing.assert_array_equal(imgio.read_image(self.d, 'pic', (3, 4, 5, 6))[0], a[4:10, 3:8])

    def test_shrinking_removes_stale_tiles(self):
        imgio.write_image(self.d, 'pic', rgba(48, 48), META)
        imgio.write_image(self.d, 'pic', rgba(20, 20), META)
        self.assertEqual(self.files(), ['pic.json', 'pic.webp'])

    def test_remove_image(self):
        imgio.write_image(self.d, 'pic', rgba(48, 48), META)
        imgio.write_image(self.d, 'other', rgba(4, 4), META)
        imgio.remove_image(self.d, 'pic')
        self.assertEqual(self.files(), ['other.json', 'other.webp'])


class HeightTests(TempDir):
    def heights(self):
        h = np.linspace(-10.8, 15.0, 30 * 40, dtype=np.float32).reshape(30, 40)
        h[10:14] = np.nan
        return h

    def test_gray_stored_as_rgba(self):
        imgio.write_height(self.d, 'hm', self.heights(), META)
        a, side = imgio.read_image(self.d, 'hm')
        self.assertEqual(a.shape[2], 4)
        np.testing.assert_array_equal(a[..., 0], a[..., 1])
        np.testing.assert_array_equal(a[..., 0], a[..., 2])
        self.assertEqual(side['height'], {'min': -10.8, 'max': 15.0, 'units': 'yalm'})

    def test_round_trip_within_half_a_step(self):
        h = self.heights()
        imgio.write_height(self.d, 'hm', h, META)
        back, _ = imgio.read_height(self.d, 'hm')
        np.testing.assert_array_equal(np.isnan(back), np.isnan(h))
        step = (15.0 + 10.8) / 255
        self.assertLessEqual(float(np.nanmax(np.abs(back - h))), step / 2 + 1e-4)

    def test_nodata_is_alpha_zero_and_black(self):
        imgio.write_height(self.d, 'hm', self.heights(), META)
        a, _ = imgio.read_image(self.d, 'hm')
        self.assertTrue((a[10:14] == 0).all())
        self.assertTrue((a[:10, :, 3] == 255).all())

    def test_min_and_max_are_per_level(self):
        h0 = np.full((8, 8), 2.0, np.float32)
        h1 = np.full((8, 8), 30.0, np.float32)
        h1[0, 0] = 40.0
        imgio.write_height(self.d, 'L0', h0, META)
        imgio.write_height(self.d, 'L1', h1, META)
        self.assertEqual(imgio.sidecar(self.d, 'L0')['height'], {'min': 2.0, 'max': 2.0, 'units': 'yalm'})
        self.assertEqual(imgio.sidecar(self.d, 'L1')['height']['min'], 30.0)
        np.testing.assert_array_equal(imgio.read_height(self.d, 'L0')[0], h0)     # flat level reads back exactly
        self.assertEqual(float(imgio.read_height(self.d, 'L1')[0][0, 0]), 40.0)

    def test_whole_read_matches_the_rgba_read(self):
        """A whole one-file picture is read from its red and alpha alone: the same bits as from the RGBA array, with
        nodata and without (libwebp keeps the second as RGB)."""
        for h in (self.heights(), np.linspace(-3.3, 7.1, 30 * 40, dtype=np.float32).reshape(30, 40)):
            imgio.write_height(self.d, 'hm', h, META)
            a, side = imgio.read_image(self.d, 'hm')
            lo, hi = side['height']['min'], side['height']['max']
            want = (lo + a[..., 0].astype(np.float32) / 255 * (hi - lo)).astype(np.float32)
            want[a[..., 3] == 0] = np.nan
            got = imgio.read_height(self.d, 'hm')[0]
            self.assertEqual(got.dtype, np.float32)
            np.testing.assert_array_equal(got.view(np.uint32), want.view(np.uint32))

    def test_all_nodata(self):
        imgio.write_height(self.d, 'hm', np.full((8, 8), np.nan, np.float32), META)
        self.assertTrue(np.isnan(imgio.read_height(self.d, 'hm')[0]).all())

    @mock.patch.object(imgio, 'TILE', 16)
    @mock.patch.object(imgio, 'MAX_SIDE', 31)
    def test_tiled_height_window(self):
        h = np.linspace(0, 10, 40 * 40, dtype=np.float32).reshape(40, 40)
        imgio.write_height(self.d, 'hm', h, META)
        whole, _ = imgio.read_height(self.d, 'hm')
        part, _ = imgio.read_height(self.d, 'hm', (12, 12, 10, 10))
        np.testing.assert_array_equal(part, whole[12:22, 12:22])


class ZoneDirTests(unittest.TestCase):
    def test_paths(self):
        self.assertEqual(bundle.zone_dir('245'), os.path.join('.', 'zones', '245', '0'))
        self.assertEqual(bundle.zone_dir('151/2', '/r'), os.path.join('/r', 'zones', '151', '2'))
        with self.assertRaises(ValueError):
            bundle.zone_dir('x')

    def test_published_names_go_to_zones(self):
        b = bundle.Bundle('151/2', '/r')
        self.assertEqual(b._file(('geometry', 'walkable.geojson')), os.path.join('/r', 'zones', '151', '2', 'walkable.geojson'))
        self.assertEqual(b._file(('frame.json',)), os.path.join('/r', 'zones', '151', '2', 'frame.json'))
        self.assertEqual(b._file(('geometry', 'summary.json')), '/r/build/cache/151/2/geometry/summary.json')
        self.assertEqual(b._file(('heights', 'L0.npy')), '/r/build/cache/151/2/heights/L0.npy')
        self.assertEqual(b._file(('check', 'report.md')), '/r/build/runs/151/2/check/report.md')
        self.assertEqual(b.extract, '/r/build/cache/151/2/extract')


class WorkRootTests(unittest.TestCase):
    """The work root: `workDir` in local.settings.json, else build/ in the repository."""

    def setUp(self):
        self.repo = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.repo)

    def settings(self, doc):
        with open(os.path.join(self.repo, 'local.settings.json'), 'w', encoding='utf-8') as fh:
            json.dump(doc, fh)

    def test_absent_file_defaults_to_build(self):
        self.assertEqual(bundle.work_root(self.repo), os.path.join(self.repo, 'build'))

    def test_absent_key_defaults_to_build(self):
        self.settings({'ffxi_dir': '/ffxi'})
        self.assertEqual(bundle.work_root(self.repo), os.path.join(self.repo, 'build'))

    def test_key_present(self):
        work = os.path.join(self.repo, 'elsewhere')
        self.settings({'workDir': work})
        self.assertEqual(bundle.work_root(self.repo), work)
        b = bundle.Bundle('245', self.repo)
        self.assertEqual(b.root, os.path.join(work, 'runs', '245', '0'))
        self.assertEqual(b.cache, os.path.join(work, 'cache', '245', '0'))

    def test_relative_key_is_from_the_repository(self):
        self.settings({'workDir': 'scratch-work'})
        self.assertEqual(bundle.work_root(self.repo), os.path.join(self.repo, 'scratch-work'))

    def test_suite_never_uses_the_configured_work_root(self):
        from tools.mapgen import tests
        self.assertEqual(bundle.work_root(), tests.TEMP_WORK)
        self.assertEqual(bundle.Bundle('245').root, os.path.join(tests.TEMP_WORK, 'runs', '245', '0'))
        self.assertTrue(tests.TEMP_WORK.startswith(tempfile.gettempdir()))

    def test_readme_written_once(self):
        self.settings({'workDir': 'w'})
        p = bundle.write_readme(self.repo)
        self.assertEqual(p, os.path.join(self.repo, 'w', 'README.md'))
        with open(p, 'w', encoding='utf-8') as fh:
            fh.write('mine')
        bundle.write_readme(self.repo)
        with open(p, encoding='utf-8') as fh:
            self.assertEqual(fh.read(), 'mine')

    def test_grids_match_the_spec_table(self):
        self.assertEqual(frame.grids(0.8), {'height': 2048, 'texture': 8192})
        self.assertEqual(frame.grids(0.6), {'height': 2048, 'texture': 16384})
        self.assertEqual(frame.grids(0.4), {'height': 4096, 'texture': 16384})
        self.assertEqual(frame.grids(0.2), {'height': 8192, 'texture': 32768})


class WriterTests(TempDir):
    def test_geojson_is_deterministic_and_rounded(self):
        from shapely.geometry import box
        b = bundle.Bundle('900', self.d)
        f = [bundle.feature('walkable.0.a', 'walkable', box(0, 0, 1.23456, 2), level=0, z=1.0004)]
        b.write_features(f, 'geometry', 'walkable.geojson')
        p = os.path.join(self.d, 'zones', '900', '0', 'walkable.geojson')
        with open(p) as fh:
            first = fh.read()
        b.write_features(f, 'geometry', 'walkable.geojson')
        with open(p) as fh:
            self.assertEqual(fh.read(), first)
        self.assertIn('1.235', first)
        self.assertIn('"z": 1.0', first)
        self.assertEqual(b.read_features('geometry', 'walkable.geojson')[0]['id'], 'walkable.0.a')

    def test_json_replaces_read_only_file(self):
        b = bundle.Bundle('900', self.d)
        b.write_json({'b': 1, 'a': 2}, 'frame.json')
        p = os.path.join(self.d, 'zones', '900', '0', 'frame.json')
        os.chmod(p, stat.S_IRUSR)
        b.write_json({'a': 3}, 'frame.json')
        self.assertEqual(b.frame(), {'a': 3})
        b.write_json({'b': 1, 'a': 2}, 'frame.json')
        with open(p) as fh:
            self.assertLess(fh.read().index('"a"'), 10)          # sorted keys


class HeightStageTests(TempDir):
    """heights publishes one heightmap per level with floor in walkable.geojson, on the height grid."""

    def run_two_levels(self):
        s = soup.Soup().floor(0, 0, 20, 20, 0.0).floor(5, 5, 15, 15, 6.0)      # a deck over the floor
        return soup.run(self.d, s, [soup.box('e', 2, 2, 1), soup.box('e', 10, 10, 7, bid='e1')],
                        stages=('bake', 'reach', 'walkable', 'heights'))

    def test_published_levels(self):
        b = self.run_two_levels()
        floors = sorted({f['properties']['level'] for f in b.read_features('geometry', 'walkable.geojson')
                         if f['properties']['kind'] == 'walkable'})
        self.assertEqual(floors, [0, 1])
        names = sorted(n for n in os.listdir(b.zone) if n.startswith('heightmap'))
        self.assertEqual(names, sorted(f'heightmap.L{k}.{e}' for k in floors for e in ('json', 'webp')))
        side = imgio.sidecar(b.zone, f'heightmap.L{floors[0]}')
        self.assertEqual(side['grid'], 2048)
        self.assertEqual(side['size'], [2048, 2048])
        self.assertEqual(side['px_per_yalm'], 4.0)
        h, _ = imgio.read_height(b.zone, f'heightmap.L{floors[0]}')
        self.assertTrue(np.isfinite(h).any())

    def test_level_without_floor_loses_its_file(self):
        b = self.run_two_levels()
        imgio.write_height(b.zone, 'heightmap.L7', np.zeros((4, 4), np.float32), META)
        from tools.mapgen import heights
        heights.build(b)
        self.assertFalse(os.path.exists(os.path.join(b.zone, 'heightmap.L7.json')))
        self.assertFalse(os.path.exists(os.path.join(b.zone, 'heightmap.L7.webp')))

    def test_extracted_map_keeps_level_maps_in_zones(self):
        """SPEC 23: with trim.json the level maps stay in zones/ (compose's tone source in a clean checkout), and any
        an earlier version left in build/ are removed."""
        b = self.run_two_levels()
        with open(os.path.join(b.zone, 'trim.json'), 'w') as fh:
            fh.write('{"format": "remapster-trim/2", "trims": []}\n')
        old = os.path.join(b.path('heights'), 'heightmap.L0.json')
        with open(old, 'w') as fh:
            fh.write('{}\n')
        from tools.mapgen import heights
        heights.build(b)
        self.assertFalse(os.path.exists(old))
        h, side = imgio.read_height(b.zone, 'heightmap.L0')
        self.assertTrue(np.isfinite(h).any())
        self.assertEqual(side['frame'], 'frame.json')

    def test_rerun_leaves_no_diff(self):
        b = self.run_two_levels()
        before = contents(b.zone)
        from tools.mapgen import heights, walkable
        walkable.build(b)
        heights.build(b)
        self.assertEqual(before, contents(b.zone))


if __name__ == '__main__':
    unittest.main()
