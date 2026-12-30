"""leftout.py (SPEC 16): the floor no picture shows, which the cover's share does not count."""
import json
import os
import tempfile
import unittest

import numpy as np

from tools.mapgen import brief, extract as X, leftout as LO
from tools.mapgen.bundle import Bundle
from tools.mapgen.tests.test_extract import scene
from tools.mapgen.tests.test_texture import FRAME, HAVE_GL, quad

STEP = 0.5                              # map units a cell, half a yalm at 1 map unit a yalm


def slab(u0, v0, u1, v1, h, reached=False, water=False, marked=False, source='main'):
    """Spans of a flat floor, one a cell."""
    i, j = np.meshgrid(np.arange(round(u0 / STEP), round(u1 / STEP)), np.arange(round(v0 / STEP), round(v1 / STEP)))
    i, j = i.ravel(), j.ravel()
    n = len(i)
    return {'i': i, 'j': j, 'u': (i + 0.5) * STEP, 'v': (j + 0.5) * STEP, 'h': np.full(n, float(h)),
            'source': np.full(n, source), 'level': np.zeros(n, int), 'water': np.full(n, water),
            'was_reached': np.full(n, reached), 'reached': np.full(n, reached and not marked),
            'notfloor': np.full(n, marked), 'vehicle': np.zeros(n, bool)}


def join(*parts):
    return {**{k: np.concatenate([p[k] for p in parts]) for k in parts[0]}, 'cell_u2': STEP * STEP, 'step': 1.05}


def river(deck):
    """Two banks at 10 yalm with a river between them at 0, and a deck 4 wide over it."""
    return join(slab(80, 100, 100, 140, 10), slab(120, 100, 140, 140, 10),
                slab(100, 100, 120, 140, 0, water=True), deck)


BRIDGE = slab(100, 118, 120, 122, 10)


class PatchTests(unittest.TestCase):
    def named(self, sp, shown=None):
        return LO.patches(sp, np.zeros(len(sp['u']), bool) if shown is None else shown, 1.0)

    def test_a_bridge_nobody_reaches_is_named(self):
        """240: the upper bridge over Blacktea River, which no share of the cover counts."""
        (got,), rest = self.named(river(BRIDGE))
        self.assertEqual((got['area_u2'], got['h'], got['under'], got['under_h']), (80.0, [10.0, 10.0], 'water', 0.0))
        self.assertEqual((got['reached'], got['box_px']), (False, [401, 473, 479, 487]))
        self.assertTrue(400 < got['px'][0] < 480 and 472 < got['px'][1] < 488, got['px'])
        self.assertEqual(len(rest), 2)                                       # the banks: ground, in the other list

    def test_a_shown_one_is_not(self):
        sp = river(BRIDGE)
        got, rest = self.named(sp, np.ones(len(sp['u']), bool))
        self.assertEqual((got, rest), ([], []))

    def test_a_roof_or_a_jetty_nobody_reaches_is_in_the_other_list(self):
        for deck in (slab(102, 118, 118, 122, 10), slab(100, 118, 115, 122, 10)):      # no end on a bank, and one
            got, rest = self.named(river(deck))
            self.assertEqual((got, len(rest)), ([], 3))

    def test_floor_people_walk_on_is_named_whatever_its_form(self):
        """173/2: the rock bridge no layer aimed at. Also when the trim marks it, and with nothing under it."""
        (got,), _ = self.named(join(slab(0, 0, 30, 30, -1.4), slab(10, 10, 16, 16, 4.7, reached=True)))
        self.assertEqual((got['reached'], got['under'], got['under_h'], got['marked']), (True, 'other floor', -1.4, False))
        sp = slab(10, 10, 16, 16, 4.7, reached=True, marked=True)
        (got,), _ = self.named({**sp, 'cell_u2': STEP * STEP, 'step': 1.05}, np.ones(len(sp['u']), bool))
        self.assertEqual((got['reached'], got['under'], got['marked']), (True, 'nothing', True))

    def test_what_the_trim_marks_comes_last(self):
        got, _ = self.named(join(slab(0, 0, 20, 20, 0, reached=True, marked=True),
                                 slab(20, 0, 26, 6, 0, reached=True)))
        self.assertEqual([(x['area_u2'], x['marked']) for x in got], [(36.0, False), (400.0, True)])

    def test_small_ones_are_left_out(self):
        got, rest = self.named(join(slab(0, 0, 4, 4, 0, reached=True)))
        self.assertEqual((got, rest), ([], []))

    def test_a_room_has_the_street_under_it(self):
        (got,), _ = self.named(join(slab(0, 0, 9, 9, 6, reached=True, source='sa7'), slab(0, 0, 4, 4, 0)))
        self.assertEqual(got['under'], 'nothing')                            # over most of it
        (got,), _ = self.named(join(slab(0, 0, 9, 9, 6, reached=True, source='sa7'), slab(0, 0, 9, 9, 0)))
        self.assertEqual(got['under'], 'other floor')

    def test_ten_at_most_the_largest_first(self):
        sp = join(*[slab(20 * k, 0, 20 * k + 5 + k, 5, 0, reached=True) for k in range(13)])
        rep = LO.report(sp, np.zeros(len(sp['u']), bool), 1.0)
        areas = [x['area_u2'] for x in rep['patches']]
        self.assertEqual((len(areas), areas[0], rep['more'], rep['more_u2']), (10, 85.0, 3, 90.0))
        self.assertEqual(areas, sorted(areas, reverse=True))
        ls = LO.lines(rep)
        self.assertEqual((len(ls), ls[-1]), (11, 'and 3 smaller, 90 m.u.² in all'))
        self.assertIn('none', LO.text(LO.report(join(slab(0, 0, 9, 9, 0)), np.ones(324, bool), 1.0)))

    def test_a_cave_nobody_reaches_has_its_place_and_size(self):
        """123: the cover passed and only counted the cave and the terrace no trim showed."""
        cave, terrace = slab(20, 20, 26, 26, -12), slab(100, 100, 112, 112, 3)
        roof = slab(200, 200, 230, 230, 9, marked=True)
        sp = join(slab(0, 200, 40, 240, 0, reached=True), cave, terrace, roof)
        h_all = np.full((512, 512), 3.0)                                     # ground over the cave
        h_all[200:230, 200:230] = 9
        rep = LO.report(sp, sp['reached'], 1.0, h_all, X.TOL)
        self.assertEqual((rep['patches'], rep['other'], rep['other_u2']), ([], 3, 1080.0))
        self.assertEqual([(x['area_u2'], x['roofed'], x['h']) for x in rep['unreached']],
                         [(144.0, False, [3.0, 3.0]), (36.0, True, [-12.0, -12.0])])
        ls = LO.text(rep).split('\n')
        self.assertIn('3 places of 20 m.u.² or more, 1080 m.u.² in all', ls[0])
        self.assertRegex(ls[2], r'at 42\d,42\d px \(box \[401, 401, 447, 447\]\): 144 m.u.², height 3, .*open to the sky')
        self.assertRegex(ls[3], r'at 9\d,9\d px .*: 36 m.u.², height -12, .*something is drawn over it')
        self.assertIn('and 1 more, which are smaller still, marked', ls[4])  # the trim gave its reason for the roof
        self.assertEqual(LO.lines(rep), [])                                  # the brief has it in its warnings

    def test_the_unreached_after_ten_have_place_and_size_only(self):
        sp = join(*[slab(9 * k, 0, 9 * k + 6, 5, 0) for k in range(56)])
        rep = LO.report(sp, np.zeros(len(sp['u']), bool), 1.0)
        n = rep['other']
        self.assertEqual(len(rep['unreached']), n)
        ls = LO.text(rep).split('\n')
        self.assertEqual(sum('box [' in x for x in ls), LO.MOST)
        self.assertEqual(ls[-2].count(';') + 1, LO.SHORT)
        self.assertIn(f'and {n - LO.MOST - LO.SHORT} more', ls[-1])

    def test_unreached_floor_nothing_is_drawn_at_is_only_counted(self):
        sp = join(slab(20, 20, 30, 30, 0))                                   # 243: 807 m.u.² of collision without a mesh
        rep = LO.report(sp, np.zeros(len(sp['u']), bool), 1.0, np.full((512, 512), np.nan), X.TOL)
        self.assertEqual((rep['unreached'], rep['other']), ([], 1))
        self.assertIn('or nothing is drawn there', LO.text(rep))


@unittest.skipUnless(HAVE_GL, 'needs a GL context')
class ShownTests(unittest.TestCase):
    def test_floor_cut_away_counts_as_visible_but_is_not_shown(self):
        """The cover's test is that nothing lies above the floor; here the floor has to be there."""
        sc = scene(quad(0, 0, 512, 512, 0.0), quad(100, 300, 200, 400, 6.0))
        sp = join(slab(140, 150, 150, 160, 6, reached=True), slab(300, 300, 310, 310, 0, reached=True))
        lay = {'name': 'L0', 'target': [{}], 'ops': [{'op': 'cut', 'h': 3.0}]}
        summ, _, _, _, (_, h, _) = X.coverage(sc, lay, sp, FRAME, g=512)
        self.assertEqual(summ['visible_share'], 1.0)
        rep = LO.report(sp, LO.shown(h, sp, X.TOL), 1.0, X.bare_heights(sc, sp, FRAME, g=512), X.TOL)
        self.assertEqual([(x['area_u2'], x['undrawn']) for x in rep['patches']], [(100.0, False)])
        h = X.coverage(sc, {**lay, 'ops': []}, sp, FRAME, g=512)[4][1]
        self.assertTrue(LO.shown(h, sp, X.TOL).all())

    def test_floor_without_a_mesh_says_so(self):
        sc = scene(quad(0, 0, 512, 512, 0.0))
        sp = join(slab(140, 150, 150, 160, 6, reached=True))
        h = X.bare_heights(sc, sp, FRAME, g=512)
        self.assertIn('no trim can show it', LO.text(LO.report(sp, LO.shown(h, sp, X.TOL), 1.0, h, X.TOL)))


class ReportTests(unittest.TestCase):
    def test_it_does_not_change_whether_the_cover_passes(self):
        sp = river(BRIDGE)
        left = LO.report(sp, np.zeros(len(sp['u']), bool), 1.0)
        summ = {'layer': 'L0', 'target_u2': 1.0, 'bare_u2': 0.0, 'visible_share': 1.0, 'hidden_share': 0.0,
                'empty_share': 0.0, 'outside_share': 0.0, 'unreached_floor_visible_u2': 0.0, 'hiders': []}
        reached = join(slab(0, 0, 9, 9, 0, reached=True))
        per = {'L0': (np.full(len(reached['u']), 'visible'), None, np.ones(len(reached['u']), bool), None)}
        for le in (left, None):
            text, rep = X.cover_report(None, None, reached, per, {'trims': []}, [summ], rooms=False, left=le)
            self.assertTrue(rep['passed'])
            self.assertTrue(text.endswith('passed (each layer and all floor at least 0.98): True'))
            self.assertEqual((text.startswith(LO.TITLE), 'left_out' in rep), (le is not None,) * 2)      # first

    def test_the_brief_has_the_list(self):
        sp = river(BRIDGE)
        rep = LO.report(sp, np.zeros(len(sp['u']), bool), 2.0)
        with tempfile.TemporaryDirectory() as d:
            b = Bundle('900', repo=d)
            self.assertEqual(brief.left_out(b, 2.0), [])                     # before the first trim
            os.makedirs(os.path.join(b.root, 'extract'))
            for doc, title in (({'left_out': rep}, True), ({}, False), ({'left_out': {**rep, 'patches': []}}, False)):
                with open(os.path.join(b.root, 'extract', 'cover.json'), 'w', encoding='utf-8') as fh:
                    json.dump(doc, fh)
                text = '\n'.join(brief.left_out(b, 2.0))
                self.assertEqual('## Floor no picture shows' in text, title)
                self.assertEqual('20.0 yalm², height 10, under it water at 0' in text, title)


if __name__ == '__main__':
    unittest.main()
