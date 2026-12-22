"""The three points of the tone by height (SPEC 23; tone.py): the minimum scale, uneven sides, what an agent sets and
where it is kept."""
import contextlib
import io
import os
import re
import shutil
import unittest

import numpy as np

from tools.mapgen import compose, layout as LY, ops, sandbox, tone
from tools.mapgen.tests import test_compose as TC
from tools.mapgen.tests import test_sandbox as TS

SH = TC.TOKENS['shading']['height']
MIN, SIDE = SH['min_range'], SH['min_range'] * SH['min_side']


def fit(lo, hi, floor, **points):
    used, notes = tone.fit(lo, hi, floor, points, MIN, SH['min_side'])
    return tuple(round(used[k], 6) for k in tone.POINTS), notes


class FitTests(unittest.TestCase):
    def test_a_low_map_is_widened_evenly(self):
        for lo, hi, main in ((-6, 6, 0), (-1, 8, 0), (0, 9, 9)):
            self.assertEqual(fit(lo, hi, main), ((main - MIN / 2, main, main + MIN / 2), []))

    def test_a_tall_map_uses_its_own_range(self):
        """One scale for both sides, to the end farther from the main floor, as before the minimum."""
        self.assertEqual(fit(-20, 180, 10), ((-160, 10, 180), []))
        self.assertEqual(tone.fit(-6, 6, 0)[0], {'lowest': -6, 'main': 0, 'highest': 6})       # with no minimum

    def test_points_far_enough_apart_are_kept(self):
        self.assertEqual(fit(-6, 6, 0, lowest=-90, highest=30), ((-90, 0, 30), []))
        self.assertEqual(fit(-6, 6, 0, main=4), ((4 - MIN / 2, 4, 4 + MIN / 2), []))

    def test_the_open_end_gives_way_first(self):
        """One end set: it stays, and what the whole scale lacks goes to the end nobody set."""
        self.assertEqual(fit(-6, 6, 0, highest=SIDE), ((SIDE - MIN, 0, SIDE), []))
        self.assertEqual(fit(-6, 6, 0, lowest=-SIDE), ((-SIDE, 0, MIN - SIDE), []))

    def test_ends_too_close_are_pushed_apart_and_said(self):
        used, notes = fit(-6, 6, 0, lowest=-6, highest=6)
        self.assertEqual(used, (-MIN / 2, 0, MIN / 2))
        self.assertEqual(len(notes), 1)
        for text in ('lowest -6 and highest 6 too close', f'at least {MIN} yalm', f'Used: lowest -{MIN // 2}, main floor 0'):
            self.assertIn(text, notes[0])
        used, notes = fit(-6, 6, 0, highest=6)                     # one short side does not bring the old range back
        self.assertEqual(used, (SIDE - MIN, 0, SIDE))
        self.assertIn('highest 6 too close', notes[0])
        self.assertEqual(fit(-6, 6, 0, lowest=-3, highest=30)[0], (-SIDE, 0, MIN - SIDE))      # the uneven wish stays
        self.assertEqual(fit(-6, 6, 0, lowest=-100, highest=2)[0], (-100, 0, SIDE))            # never drawn closer
        self.assertEqual(fit(-6, 6, 0, lowest=5, highest=-5)[0], (-MIN / 2, 0, MIN / 2))       # the wrong way round

    def test_minimum_holds_whatever_is_asked(self):
        rng = np.random.default_rng(1)
        for a, b, m in rng.uniform(-150, 150, (300, 3)):
            for points in ({'lowest': a, 'highest': b, 'main': m}, {'lowest': a}, {'highest': b, 'main': m}):
                (lo, main, hi), notes = fit(-6, 6, 0, **points)
                self.assertGreaterEqual(round(hi - lo, 4), MIN)
                self.assertGreaterEqual(round(min(main - lo, hi - main), 4), SIDE)
                self.assertLessEqual(lo, points.get('lowest', lo) + 1e-5)            # an end only ever moves out
                self.assertGreaterEqual(hi, points.get('highest', hi) - 1e-5)

    def test_values_that_are_no_height_are_left_out(self):
        root = LY.etree.fromstring('<svg data-tone-main="high" data-tone-lowest="nan" data-tone-highest="4.5"/>')
        points, bad = tone.given(root)
        self.assertEqual(points, {'highest': 4.5})
        self.assertEqual(len(bad), 2)


class BandTests(unittest.TestCase):
    def test_uneven_sides_and_clamping(self):
        hs = compose.Heights.__new__(compose.Heights)
        hs.lo, hs.hi, hs.bands = -6.0, 6.0, 5
        hs.fit(0.0, points={'lowest': -90, 'highest': 30}, min_range=MIN, min_side=SH['min_side'])
        self.assertEqual(list(hs.band(np.array([-500, -90, -45, -8, 0, 7, 8, 30, 500]))), [-4, -4, -2, 0, 0, 0, 1, 4, 4])
        self.assertEqual(hs.step(), 7.5)                           # of the steeper side


def tones(root):
    """{(level, step)} of the tone paths."""
    return {tuple(int(n) for n in re.findall(r'-?\d+', p.get('id'))) for p in compose.by_id(root, 'tone')}


@unittest.skipUnless(TC.HAVE_RSVG, 'needs rsvg-convert')
class ComposeTests(unittest.TestCase):
    """With the tokens as they are: a street of 100 x 100 yalm beside another that lies `up` yalm higher."""

    def setUp(self):
        self.repo = TC.TempRepo().__enter__()
        self.addCleanup(self.repo.__exit__)

    def composed(self, up, points='', drawing=None):
        h = TC.street(lambda x, y: np.where(x < 125, 0.0, up))
        text = (drawing or TC.TERRACES).replace('<svg ', f'<svg {points} ', 1)
        b = self.repo.bundle(text, {0: h, 1: np.where(np.isfinite(TC.walkway()), up, np.nan)})
        return tones(TC.parse(compose.build(b, self.repo.root))), b.read_json('compose', 'compose.json'), b

    def test_a_low_map_comes_out_in_one_colour(self):
        got, info, b = self.composed(9.0)
        self.assertEqual({s for _, s in got}, {0})
        self.assertEqual(info['tone_points'], {'lowest': -MIN / 2, 'main': 0, 'highest': MIN / 2})
        self.assertEqual((info['tone_set'], info['tone_notes']), ([], []))
        png = os.path.join(b.zone, 'map.png')
        self.assertAlmostEqual(TC.lum(png, 40, 110), TC.lum(png, 160, 60), delta=1)

    def test_a_tall_map_uses_its_own_range(self):
        got, info, _ = self.composed(200.0)
        self.assertEqual({s for _, s in got}, {0, 4})
        self.assertEqual(info['tone_points'], {'lowest': -200, 'main': 0, 'highest': 200})

    def test_an_agents_points(self):
        got, info, _ = self.composed(20.0, 'data-tone-highest="30"')
        self.assertEqual({s for _, s in got}, {0, 2})
        self.assertEqual((info['tone_set'], info['tone_notes']), (['highest'], []))
        got, info, _ = self.composed(6.0, 'data-tone-lowest="-6" data-tone-highest="6"')
        self.assertEqual({s for _, s in got}, {0})
        self.assertIn('too close', info['tone_notes'][0])

    def test_the_area_layout_keeps_them(self):
        got, info, _ = self.composed(20.0, 'data-tone-highest="30"', TS.PX_DRAWING)
        self.assertEqual({s for _, s in got}, {0, 2})
        self.assertEqual(info['tone_set'], ['highest'])


@unittest.skipUnless(TC.HAVE_RSVG, 'needs rsvg-convert')
class CommandTests(TS.Sandbox):
    def tone(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            tone.main([TC.KEY, *args], self.repo.root)
        return out.getvalue()

    def points(self, *path):
        return tone.given(LY.parse(os.path.join(*path)))[0]

    def test_shows_sets_and_clears_and_they_last(self):
        with open(self.path('out', 'drawing.svg'), 'w') as fh:
            fh.write(TS.PX_DRAWING)
        said = self.tone()
        for text in ('0 to 6 (5th to 95th', "from the map's heights; none is set", f'minimum: {MIN} yalm'):
            self.assertIn(text, said)
        self.assertEqual(self.points(self.path('out', 'drawing.svg')), {})              # only shown
        said = self.tone('--main', '-1', '--highest', '3')
        self.assertIn('highest 3 too close', said)
        self.assertIn('(set: main floor, highest)', said)
        mine = {'main': -1, 'highest': 3}                                              # as asked, not as used
        self.assertEqual(self.points(self.path('out', 'drawing.svg')), mine)
        sandbox.take_out(self.b, self.repo.root)                                       # agent-out
        self.assertEqual(self.points(self.b.zone, 'drawing.svg'), mine)
        compose.build(self.b, self.repo.root)
        self.assertEqual(self.b.read_json('compose', 'compose.json')['tone_set'], ['highest', 'main'])
        sandbox.build(self.b, self.repo.root, pin=False)                               # a second round
        self.assertEqual(self.points(self.path('out', 'drawing.svg')), mine)
        compose.build(self.b, self.repo.root, preview=True)
        self.assertEqual(self.b.read_json('compose', 'preview.json')['tone_set'], ['highest', 'main'])
        self.tone('--clear', '--lowest', '-40')
        self.assertEqual(self.points(self.path('out', 'drawing.svg')), {'lowest': -40})
        self.tone('--clear')
        self.assertEqual(self.points(self.path('out', 'drawing.svg')), {})

    def test_what_it_does_not_take(self):
        with self.assertRaises(SystemExit):
            self.tone('--lowest', '5', '--main', '1')
        with self.assertRaises(SystemExit):
            self.tone('--main', 'nan')
        sandbox._unlock(self.folder)
        shutil.rmtree(self.folder)
        with open(os.path.join(self.b.zone, 'drawing.svg'), 'w') as fh:
            fh.write(TS.PX_DRAWING)
        self.assertIn('none is set', self.tone())                                      # the map's own drawing: shown
        with self.assertRaises(SystemExit):
            self.tone('--main', '1')                                                   # and not edited

    def test_fresh_takes_them_away(self):
        self.assertIn('drawing.svg', ops.made(self.b))


if __name__ == '__main__':
    unittest.main()
