"""The level of each map of a zone, in zone.json (levels.py, SPEC 43)."""
import contextlib
import io
import json
import os
import subprocess
import tempfile
import unittest

import numpy as np

from tools.mapgen import advance, imgio, levels as L, zonefile
from tools.mapgen.bundle import Bundle
from tools.mapgen.tests import soup


def floor(height, x=(0, 10), n=(0, 10)):
    """A level floor over these squares."""
    squares = [(a, b) for a in range(*x) for b in range(*n)]
    return L.Floor(np.full(len(squares), float(height)), dict.fromkeys(squares, float(height)))


def tower(*heights):
    """Maps 1, 2, ... one over the other."""
    return {i: floor(h) for i, h in enumerate(heights, 1)}


class Propose(unittest.TestCase):
    def said(self, floors, hand=None, close=()):
        got, calls = L.propose(floors, hand)
        self.assertEqual(len(calls), len(close), calls)
        for c, want in zip(calls, close):
            self.assertRegex(c, want)
        return got

    def test_storeys_over_each_other_the_lowest_first(self):
        self.assertEqual(self.said(tower(0, 16, -24)), {3: 0, 1: 1, 2: 2})

    def test_maps_side_by_side_at_one_height_share_a_level(self):
        self.assertEqual(self.said({1: floor(0), 5: floor(3, x=(20, 30)), 2: floor(16)}), {1: 0, 5: 0, 2: 1})

    def test_a_zone_that_only_slopes_has_one(self):
        self.assertEqual(self.said({1: floor(0), 2: floor(30, x=(20, 30))}), {1: 0, 2: 0})

    def test_a_shared_stair_is_no_storey(self):
        self.assertEqual(self.said({1: floor(0, x=(0, 100)), 2: floor(16, x=(99, 199))}), {1: 0, 2: 0})

    def test_a_close_call_is_a_guess_and_is_said(self):
        self.assertEqual(self.said(tower(0, 5, 20), close=[r'maps 1 and 2 are 5\.0 yalm apart .*: one level', 'maps 1 and 2 lie one over the other']),
                         {1: 0, 2: 0, 3: 1})
        self.assertEqual(self.said(tower(0, 7, 20), close=[r'maps 1 and 2 are 7\.0 yalm apart .*: two levels']), {1: 0, 2: 1, 3: 2})

    def test_small_steps_do_not_add_up_to_one_level(self):
        """No map of a level is as much as NEAR over its lowest."""
        self.assertEqual(self.said({i: floor(4 * i, x=(20 * i, 20 * i + 10)) for i in range(4)} | {9: floor(40)}), {0: 0, 1: 0, 2: 1, 3: 1, 9: 2})

    def test_a_small_overlap_is_said_either_way(self):
        for x, want, words in ((93, {1: 0, 2: 1}, '7.0% .* has levels'), (97, {1: 0, 2: 0}, '3.0% .* has one level')):
            self.assertEqual(self.said({1: floor(0, x=(0, 100)), 2: floor(16, x=(x, x + 100))}, close=[words]), want)

    def test_the_higher_map_under_the_other_is_said(self):
        a, b = floor(0), floor(16)
        self.assertEqual(self.said({1: a, 2: L.Floor(b.heights, {c: -16.0 for c in a.cells})}, close=['lies under map 1']), {1: 0, 2: 1})


class ByHand(unittest.TestCase):
    """The others are numbered to fit with the maps an editor settled, which stay as they are."""
    def test_the_maps_at_its_height_go_with_it_and_the_others_go_on_from_there(self):
        floors = tower(0, 16, 32, 48) | {5: floor(33, x=(20, 30))}
        self.assertEqual(L.propose(floors, {3: 3})[0], {1: 0, 2: 1, 3: 3, 5: 3, 4: 4})
        self.assertEqual(L.propose(floors, {1: 1})[0], {1: 1, 2: 2, 3: 3, 5: 3, 4: 4})

    def test_two_maps_joined(self):
        """Pso'Xja: maps 2 and 6 are one level, though 6 yalm apart."""
        self.assertEqual(L.propose(tower(0, 16, 23, 40), {2: 1, 3: 1}), ({1: 0, 2: 1, 3: 1, 4: 2}, []))

    def test_no_map_goes_over_one_set_lower(self):
        self.assertEqual(L.propose(tower(0, 16, 32, 48), {3: 1})[0], {1: 0, 2: 1, 3: 1, 4: 2})

    def test_one_number_parts_two_maps_of_a_close_call(self):
        self.assertEqual(L.propose(tower(0, 5, 20), {2: 1})[0], {1: 0, 2: 1, 3: 2})
        self.assertEqual(L.propose(tower(0, 5, 20), {1: 0})[0], {1: 0, 2: 0, 3: 1})        # as the guess has it
        self.assertEqual(L.propose(tower(0, 7, 20), {2: 0})[0], {1: 0, 2: 0, 3: 1})        # and together

    def test_the_height_of_the_map_set_by_hand_counts_not_the_group(self):
        floors = {1: floor(0), 2: floor(5, x=(20, 30)), 3: floor(6.5, x=(40, 50)), 4: floor(20)}
        self.assertEqual(L.propose(floors, {2: 0})[0], {1: 0, 2: 0, 3: 0, 4: 1})

    def test_side_by_side_the_others_stay(self):
        self.assertEqual(L.propose({1: floor(0), 2: floor(0, x=(20, 30))}, {2: 1})[0], {1: 0, 2: 1})


class Zone(unittest.TestCase):
    """Zone 900 in a repository of its own."""
    def setUp(self):
        self.repo = self.enterContext(tempfile.TemporaryDirectory())

    def zone(self, heights, **more):
        """Its maps at these heights; None is a map without height maps. `more`: {'m2': fields of map 2}."""
        os.makedirs(os.path.join(self.repo, 'zones', '900'), exist_ok=True)
        with open(zonefile.path(900, self.repo), 'w') as fh:
            json.dump({'format': 'remapster-zone/1', 'zone': 900, 'name': 'Zone', 'maps': [
                {'id': i, 'name': None, **more.get(f'm{i}', {})} for i in heights]}, fh)
        for i, h in heights.items():
            if h is not None:
                b = Bundle(f'900/{i}', self.repo)
                b.write_json(soup.frame(), 'frame.json')
                grid = np.full((256, 256), np.nan, np.float32)
                grid[40:120, 40:120] = h
                imgio.write_height(b.zone, 'heightmap.L0', grid, {'level': 0})
        return L.fill(900, self.repo)

    def file(self):
        return {m['id']: (m.get('level'), m.get('level_by_hand', False)) for m in zonefile.load(900, self.repo)['maps']}

    def mg(self, *argv):
        out, cwd = io.StringIO(), os.getcwd()
        os.chdir(self.repo)
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
                L.main(list(argv))
        finally:
            os.chdir(cwd)
        return out.getvalue()

    def test_from_the_height_maps_into_zone_json(self):
        got = self.zone({1: 0, 2: 16})
        self.assertEqual(self.file(), {1: (0, False), 2: (1, False)})
        self.assertEqual((got.heights[2], got.changed, L.told(got)), ((16.0, 16.0, 16.0), {1: (None, 0), 2: (None, 1)}, []))
        self.assertIn('| 900 Zone | 2 | 2 | 1 | 16.0 | 16.0 | 16.0 |', L.table([got]))
        with open(zonefile.path(900, self.repo)) as fh:
            self.assertIn('{"id": 2, "level": 1, "name": null}', fh.read())
        self.assertEqual(L.fill(900, self.repo).changed, {})

    def test_the_indicator_waits_for_every_map(self):
        got = self.zone({1: 0, 2: 16, 3: None})
        self.assertEqual(self.file()[3], (None, False))
        self.assertEqual(L.of(got.doc, 2), (None, None))
        self.assertIn('not all maps have one yet', L.table([got]))
        self.mg('900/3', '--set', '2')                                        # by hand it counts without heights
        self.assertEqual(L.of(zonefile.load(900, self.repo), 2), (1, 3))

    def test_a_map_drawn_elsewhere_has_none_and_holds_nothing_back(self):
        got = self.zone({1: 0, 2: 16, 3: None}, m3={'empty': True})
        self.assertEqual(L.of(got.doc, 1), (0, 2))
        self.assertEqual(L.of(got.doc, 3), (None, None))

    def test_by_hand_and_back(self):
        self.zone({1: 0, 2: 16, 3: 32})
        self.assertIn('| 2, by hand |', self.mg('900/2', '--set', '2'))
        self.assertEqual(self.file(), {1: (0, False), 2: (2, True), 3: (3, False)})
        L.fill(900, self.repo)
        self.assertEqual(self.file()[2], (2, True))
        self.mg('900/2', '--auto')
        self.assertEqual(self.file(), {1: (0, False), 2: (1, False), 3: (2, False)})

    def test_other_heights_change_no_level_set_by_hand(self):
        """A new setup of the map, or of another."""
        hand = {'level': 1, 'level_by_hand': True}
        self.zone({1: 0, 2: 16}, m1=hand)
        got = self.zone({1: 40, 2: 16}, m1=hand)
        self.assertEqual(self.file(), {1: (1, True), 2: (0, False)})
        self.assertEqual(got.changed, {2: (None, 0)})

    def test_mg_zones_keeps_them(self):
        class Record:
            def __init__(self, i):
                self.map_id, self.file_id = i, i

        class Client:
            def map_records(self):
                return {900: [Record(1), Record(2), Record(3)]}

        self.zone({1: 0, 2: 16}, m2={'level': 5, 'level_by_hand': True})
        doc = zonefile.build(900, Client(), self.repo, {})
        self.assertEqual([[m.get(k) for k in ('id', 'level', 'level_by_hand')] for m in doc['maps']], [[1, 0, None], [2, 5, True], [3, None, None]])
        self.assertEqual(list(doc['maps'][1])[:3], ['id', 'level', 'level_by_hand'])

    def test_a_changed_number_and_an_empty_level_are_said(self):
        got = self.zone({1: 0, 2: 16}, m2={'level': 4})
        self.assertRegex(L.told(got)[0], r'900/2: level 1, it was 4; only `mg levels 900/2 --set 4` keeps')
        got = self.zone({1: 0, 2: 16}, m2={'level': 2, 'level_by_hand': True})
        self.assertEqual(L.told(got), ['zone 900, a close call: no map is on level 1, and the highest is 2'])

    def test_what_is_wrong_in_zone_json_is_said_and_stays(self):
        for wrong in ({'level': -1}, {'level': '1'}, {'level': True}, {'level_by_hand': True}, {'level': 1, 'level_by_hand': 'yes'}):
            with self.assertRaisesRegex(SystemExit, 'map 2: "level" is a whole number from 0'):
                self.zone({1: 0, 2: 16}, m2=wrong)
            self.assertEqual(zonefile.load(900, self.repo)['maps'][1], {'id': 2, 'name': None, **wrong})
        self.zone({1: 0, 2: 16, 3: None}, m3={'part_of': '900/1'})
        with self.assertRaises(SystemExit):
            self.mg('900/3', '--set', '1')
        for argv in (['900/2', '--set', '-1'], ['--set', '1'], ['900/9', '--set', '1'], ['900/2'], ['901']):
            with self.assertRaises(SystemExit, msg=argv):
                self.zone({1: 0, 2: 16})
                self.mg(*argv)

    def test_the_finished_maps_that_need_a_new_title(self):
        self.zone({1: 0, 2: 16, 3: 32})
        for i, shows in ((1, '0/2'), (2, '1/3'), (3, None)):                  # 3 was composed without a title
            with open(os.path.join(Bundle(f'900/{i}', self.repo).zone, 'map.svg'), 'w') as fh:
                fh.write(f'<svg><metadata><rm:mapgen map="900/{i}"' + (f' level="{shows}"' if shows else '') + '/></metadata></svg>')
        self.assertEqual(L.late_maps(900, self.repo), ['900/1'])
        self.assertIn('the levels changed for 900/1, 900/2: run `mg title` and `mg compose` for each', self.mg('900/3', '--set', '3'))
        self.assertEqual(L.needs(900, self.repo, but=['900/1', '900/2']), [])
        self.assertIn('its title shows level 0 of 2, zone.json has level 0 of 4; run `mapgen title 900/1`',
                      L.late_line('900/1', L.late(Bundle('900/1', self.repo))))

    def test_a_run_commits_the_levels_and_no_other_change_of_zone_json(self):
        git = lambda *a: subprocess.run(['git', '-C', self.repo, *a], check=True, capture_output=True, text=True).stdout
        self.zone({1: 0, 2: 16}, m1={'level': 1})
        git('init', '-q')
        git('config', 'user.name', 'E')
        git('config', 'user.email', 'e@example.com')
        git('add', '-A')
        git('commit', '-qm', 'x')
        b = Bundle('900/1', self.repo)
        self.assertEqual(advance.zone_levels(b, self.repo), ([], None))
        self.zone({1: 0, 2: 16, }, m2={'level': 1, 'level_by_hand': True}, m1={'level': 0})
        self.assertEqual(advance.zone_levels(b, self.repo), (['zones/900/zone.json'], None))
        self.zone({1: 0, 2: 16}, m1={'name': 'A Name'}, m2={'level': 1, 'level_by_hand': True})
        self.assertRegex(advance.zone_levels(b, self.repo)[1], 'zones/900/zone.json has new levels and other changes')
        self.assertEqual(advance.zone_levels(b, self.repo)[0], [])


if __name__ == '__main__':
    unittest.main()
