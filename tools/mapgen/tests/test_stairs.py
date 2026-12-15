"""The `stairs` stage (SPEC.md section 8): synthetic floors with stripes and steps, and Lower Jeuno against attempt 1's
flights."""
import math
import os
import unittest

import numpy as np

from tools.mapgen import stairs

PPY = 12.8                  # texture px per yalm, as 245
SIZE = 320                  # 25 yalm
DIR = 30.0                  # degrees across the treads
PERIOD = 0.5                # yalm
TREADS = 16
RISE = 0.25


def frame_coords():
    y, x = np.mgrid[0:SIZE, 0:SIZE].astype(np.float64)
    a = math.radians(DIR)
    c = SIZE / 2
    return (x - c) * math.cos(a) + (y - c) * math.sin(a), -(x - c) * math.sin(a) + (y - c) * math.cos(a)


def flight_mask(width=5.0):
    """Pixels of the flight: TREADS periods across, `width` yalm along the treads, centred."""
    t, s = frame_coords()
    half = TREADS * PERIOD * PPY / 2
    return (np.abs(t) < half) & (np.abs(s) < width * PPY / 2), t, half


def plain(seed=1):
    """Luminance of a plain paving texture: noise, no structure."""
    return (128 + np.random.default_rng(seed).normal(0, 3, (SIZE, SIZE))).astype(np.float32)


def stepped():
    """Depth of a flight climbing towards DIR, with landings before and after it."""
    inside, t, half = flight_mask()
    k = np.clip(np.floor((t + half) / (PERIOD * PPY)), 0, TREADS)
    d = np.where(np.abs(t) < half, k * RISE, np.where(t >= half, TREADS * RISE, 0.0))
    return d.astype(np.float32), inside


def detect(lum, depth, floor=None, height=None):
    floor = np.ones((SIZE, SIZE), bool) if floor is None else floor
    height = depth if height is None else height
    found, _ = stairs.detect(lum, depth, floor, height, PPY, 1.0)
    return found


class StripeWindowTests(unittest.TestCase):
    def test_analyse_finds_period_and_direction(self):
        t, _ = frame_coords()
        win = (128 + 40 * np.sin(2 * np.pi * t / (PERIOD * PPY)))[:51, :51]
        theta, period, peak, coh, spread, rise = stairs.analyse(win, np.ones(win.shape, bool), PPY)
        self.assertAlmostEqual(math.degrees(theta), DIR, delta=3)
        self.assertAlmostEqual(period, PERIOD, delta=0.03)
        self.assertGreater(peak, 0.8)
        self.assertGreater(coh, 0.9)

    def test_analyse_finds_nothing_on_a_ramp(self):
        t, _ = frame_coords()
        self.assertIsNone(stairs.analyse((t * 0.02)[:51, :51], np.ones((51, 51), bool), PPY))

    def test_surface_drops_a_wall(self):
        d = np.zeros((20, 20), np.float32)
        d[:, 12:] = 3.0                       # a wall 3 yalm high beside the centre
        m = stairs.surface(d, np.ones(d.shape, bool))
        self.assertTrue(m[:, :11].all())
        self.assertFalse(m[:, 13:].any())

    def test_risers_counts_one_per_rise(self):
        prof = np.repeat(np.arange(6) * 0.25, 7).astype(float)
        self.assertEqual(len(stairs.risers(prof, 7)), 5)
        self.assertEqual(len(stairs.risers(prof[::-1], 7)), 5)   # a descending profile counts the same


class SyntheticStairTests(unittest.TestCase):
    def check_one(self, found, signal):
        self.assertEqual(len(found), 1, found)
        r = found[0]
        self.assertAlmostEqual(r['tread_yalm'], PERIOD, delta=0.05)
        self.assertLess(stairs.angle_diff(r['theta'], math.radians(DIR)), 3)
        self.assertLessEqual(abs(r['treads'] - TREADS), 1)
        self.assertIn(r['signal'], signal)
        return r

    def test_colour_stripes_make_one_region(self):
        inside, t, _ = flight_mask()
        lum = plain() + np.where(inside, 40 * np.sin(2 * np.pi * t / (PERIOD * PPY)), 0).astype(np.float32)
        flat = np.zeros((SIZE, SIZE), np.float32)
        r = self.check_one(detect(lum, flat), ('colour',))
        self.assertIsNone(r['up'])            # flat: no climb

    def test_stepped_depth_with_plain_colour_makes_the_same_region(self):
        depth, _ = stepped()
        r = self.check_one(detect(plain(), depth), ('depth',))
        self.assertAlmostEqual(r['up'], DIR, delta=3)

    def test_stepped_depth_over_a_smooth_collision_slope(self):
        """The case the texture render is for: the visual mesh has treads where the collision is a ramp."""
        depth, _ = stepped()
        _, t, half = flight_mask()
        ramp = np.clip((t + half) / (2 * half), 0, 1) * TREADS * RISE
        r = self.check_one(detect(plain(), depth, height=ramp.astype(np.float32)), ('depth',))
        self.assertAlmostEqual(r['up'], DIR, delta=3)

    def test_square_tile_grid_gives_nothing(self):
        t, s = frame_coords()
        grid = (np.sin(2 * np.pi * t / (PERIOD * PPY)) + np.sin(2 * np.pi * s / (PERIOD * PPY))) * 30
        self.assertEqual(detect((plain() + grid).astype(np.float32), np.zeros((SIZE, SIZE), np.float32)), [])

    def test_plain_texture_and_flat_depth_give_nothing(self):
        self.assertEqual(detect(plain(), np.zeros((SIZE, SIZE), np.float32)), [])

    def test_stripes_outside_the_walkable_area_give_nothing(self):
        inside, t, _ = flight_mask()
        lum = plain() + np.where(inside, 40 * np.sin(2 * np.pi * t / (PERIOD * PPY)), 0).astype(np.float32)
        depth, _ = stepped()
        _, t, half = flight_mask()
        floor = np.abs(t) >= half + PPY              # the whole band of the flight, and a yalm more, is off the floor
        self.assertEqual(detect(lum, depth, floor=floor), [])


# Attempt 1's 14 flights on 245 (v1 `steps`, before its removal): centre (map units), risers, climbing direction.
ATTEMPT1 = [((216.0, 342.2), 24, 301.4), ((224.6, 306.7), 22, 119.0), ((238.4, 303.4), 24, 300.0),
            ((255.0, 254.0), 23, 298.5), ((259.2, 267.4), 24, 120.0), ((263.5, 226.2), 4, 210.0),
            ((269.9, 215.1), 4, 210.0), ((274.2, 203.2), 4, 317.7), ((288.4, 216.0), 24, 120.0),
            ((294.1, 163.9), 12, 215.1), ((291.8, 177.6), 4, 300.0), ((303.9, 184.3), 4, 300.0),
            ((310.0, 161.0), 16, 300.0), ((318.9, 231.7), 16, 300.0)]
EXIT_STAIRWELL = (310.0, 161.0)
SUNKEN_MIDDLE = [(216.0, 342.2), (224.6, 306.7), (238.4, 303.4), (255.0, 254.0), (259.2, 267.4), (288.4, 216.0)]


class LowerJeunoStairTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from tools.mapgen.bundle import Bundle
        cls.bundle = Bundle('245')
        if not os.path.exists(cls.bundle.path('texture', 'L0.depth.npy')):
            try:
                from tools.gatherers.dat import Client
                from tools.mapgen import texture
                texture.build(cls.bundle, Client())
            except Exception as e:                       # noqa: BLE001 - no EGL or no client: nothing to test on
                raise unittest.SkipTest(f'no texture map for 245: {e}')
        cls.out = stairs.build(cls.bundle)
        cls.found = [(f['geometry'].centroid, f['properties']) for f in cls.out['features']]

    def near(self, centre, tol=4.0):
        return [p for c, p in self.found if math.hypot(c.x - centre[0], c.y - centre[1]) <= tol]

    def test_exit_stairwell_found(self):
        hit = self.near(EXIT_STAIRWELL)
        self.assertEqual(len(hit), 1)
        self.assertLessEqual(abs(hit[0]['treads'] - 16), 2)
        self.assertAlmostEqual(hit[0]['up'], 300.0, delta=10)

    def test_sunken_middle_flights_found(self):
        want = {c: (n, up) for c, n, up in ATTEMPT1}
        for c in SUNKEN_MIDDLE:
            hit = self.near(c)
            self.assertEqual(len(hit), 1, c)
            self.assertLessEqual(abs(hit[0]['treads'] - want[c][0]), 2, c)
            self.assertLess(stairs.angle_diff(math.radians(hit[0]['up']), math.radians(want[c][1])), 10, c)

    def test_no_false_positives(self):
        """Every region is one of attempt 1's flights: nothing on the paving, the planked bridges or the café tables."""
        for c, p in self.found:
            self.assertTrue(any(math.hypot(c.x - a[0], c.y - a[1]) <= 4.0 for a, _, _ in ATTEMPT1), (c, p))

    def test_most_attempt1_flights_found(self):
        self.assertGreaterEqual(sum(bool(self.near(c)) for c, _, _ in ATTEMPT1), 12)

    def test_walkable_flights_have_stepped_collision(self):
        """SPEC 8 asks for a flight whose collision is a smooth slope. On 245 there is none inside the walkable area:
        comparing the depth with the collision height along each region, all of the rise is in steps in both. The
        smooth-slope case is covered by test_stepped_depth_over_a_smooth_collision_slope and, on Southern San d'Oria,
        by SouthernSandoriaSmoothSlopeTests."""
        d = np.load(self.bundle.path('texture', 'L0.depth.npy'), mmap_mode='r')
        h = np.load(self.bundle.path('heights', 'L0.npy'))
        for f in self.out['features']:
            g, p = f['geometry'], f['properties']
            c = np.array(g.centroid.coords[0])
            n = np.array([math.cos(math.radians(p['direction'])), math.sin(math.radians(p['direction']))])
            half = max(abs((np.array(g.exterior.coords) - c) @ n))
            pts = c + np.linspace(-half, half, 400)[:, None] * n
            for arr, k in ((d, 16), (h, 4)):
                v = np.array([arr[int(y * k), int(x * k)] for x, y in pts])
                dv = np.abs(np.diff(v[np.isfinite(v)]))
                self.assertGreater(dv[dv >= 0.08].sum() / dv.sum(), 0.9, p)


@unittest.skipUnless(os.path.exists('zones/230/map1/stairs.geojson') and os.path.exists('build/mapgen/230/heights/L0.npy'),
                     'needs a built 230 bundle (python -m tools.mapgen all 230)')
class SouthernSandoriaSmoothSlopeTests(unittest.TestCase):
    """SPEC 8's flight whose collision is a smooth slope, which 245 lacks: the wide flight west of Southern San d'Oria's
    central plaza, at map (214, 262), climbing south-west. Its collision is a straight 4-yalm ramp and its visual mesh
    nearly one too; the treads are in the texture."""
    AT, UP = (214.2, 262.2), 225.0

    def test_flight_over_a_smooth_collision_ramp_is_found(self):
        from tools.mapgen.bundle import Bundle
        b = Bundle('230')
        hit = [f for f in b.read_features('geometry', 'stairs.geojson')
               if math.hypot(f['geometry'].centroid.x - self.AT[0], f['geometry'].centroid.y - self.AT[1]) < 3]
        self.assertEqual(len(hit), 1)
        p = hit[0]['properties']
        self.assertGreaterEqual(p['treads'], 12)
        self.assertLess(stairs.angle_diff(math.radians(p['up']), math.radians(self.UP)), 10)
        h = np.load(b.path('heights', 'L0.npy'))
        r, c = int(self.AT[1] * h.shape[0] / 512), int(self.AT[0] * h.shape[0] / 512)
        dv = np.diff([h[r + k, c + k] for k in range(-25, 26)])     # down the pixel diagonal, along the flight
        sloped = dv[np.nonzero(dv)[0][0]:np.nonzero(dv)[0][-1] + 1]
        self.assertGreater(np.abs(sloped.sum()), 3.5)                 # it climbs 4 yalm
        self.assertTrue(np.all(sloped != 0))                          # no flat tread anywhere on it
        self.assertLess(np.abs(sloped[1:-1] - np.median(sloped)).max(), 0.01)   # one even slope: a ramp

if __name__ == '__main__':
    unittest.main()
