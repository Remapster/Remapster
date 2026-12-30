"""How steep and how high people climb (SPEC 55): stairs of just half a yalm, who keeps the limits it was drawn with, and the word on lost floor."""
import json
import os
import re
import subprocess
import tempfile
import unittest
from unittest import mock

import numpy as np
import shapely

from tools.mapgen import alternate, barriers, frame, loss, params as P, reach, reachable as RB, ticket, walkable, ways, zonecut
from tools.mapgen.bundle import Bundle
from tools.mapgen.tests.soup import HAVE_RECAST, FakeClient, Soup, box, run, spans_at

OLD, NEW = dict(P.FORMER), {k: P.DEFAULTS[k] for k in P.LIMITS}


def flight(rise, base=0.0, steps=6):
    """Ground at `base`, and ground on top of the steps, with no other way up."""
    top = base + rise * steps
    return Soup().floor(0, 0, 10, 40, base).stairs(10, 0, 22, 40, base, top, steps).floor(22, 0, 40, 40, top)


class Folder(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = tmp.name


@unittest.skipUnless(HAVE_RECAST, 'Recast not fetched (python -m tools.mapgen build-recast)')
class Climbing(Folder):
    def up(self, soup, **params):
        b = run(self.root, soup, [box('e', 3, 3, soup.tris[0][0][2] + 1)], **params)
        return b, spans_at(b, 35, 20)[1] == [True]

    def test_stairs_of_half_a_yalm_are_a_way(self):
        """At any height: the bake has whole cells of .1 yalm, whose heights are not exact."""
        for base in (0.0, 0.03, 1.27, -13.55, 187.4):
            with self.subTest(base):
                b, up = self.up(flight(.5, base))
                self.assertTrue(up)
                self.assertEqual(barriers.build(b), [])
                lines = [e for e in b.read_features('geometry', 'edges.geojson') if e['properties']['kind'] == 'inner']
                self.assertEqual(lines, [])

    def test_higher_ones_are_not(self):
        self.assertFalse(self.up(flight(.65))[1])
        self.assertTrue(self.up(flight(.65), **OLD)[1])

    def test_a_ramp_of_45_degrees_is_none(self):
        ramp = lambda up: Soup().floor(0, 0, 10, 40, 0).floor(10, 0, 20, 40, 0, h1=up).floor(20, 0, 40, 40, up)
        self.assertTrue(self.up(ramp(9.9))[1])         # 44.7
        self.assertFalse(self.up(ramp(10))[1])
        self.assertTrue(self.up(ramp(10), **OLD)[1])

    def test_the_drops_leave_half_a_yalm_out(self):
        b, _ = self.up(flight(.5))
        with mock.patch.object(ways, 'LARGE', 100.0):
            self.assertEqual(ways.build(b, FakeClient([box('e', 3, 3, 1)])), [])


class Keeps(Folder):
    """frame.limits."""
    def bundle(self, key, limits=None, drawing=False):
        zone, number = key.split('/')
        folder = os.path.join(self.root, 'zones', zone)
        os.makedirs(os.path.join(folder, number), exist_ok=True)
        with open(os.path.join(folder, 'zone.json'), 'w') as fh:
            json.dump({'zone': int(zone), 'type': 'dungeon', 'maps': [{'id': int(number), 'name': 'A', **({alternate.MARK: '901/0'} if key == '900/0' and self.other else {})}]}, fh)
        b = Bundle(key, self.root)
        if limits:
            b.write_json({'params': {**P.DEFAULTS, **limits}}, 'frame.json')
        if drawing:
            with open(os.path.join(b.zone, 'drawing.svg'), 'w') as fh:
                fh.write('<svg/>')
        return b

    def setUp(self):
        super().setUp()
        self.other = False

    def ask(self, b, **asked):
        ticket.save(b.map, {'issue': 7, 'asked': [{'why': None, 'kind': None, **asked}]}, self.root)

    def test_a_map_with_a_drawing(self):
        b = self.bundle('900/0', OLD, drawing=True)
        self.assertEqual(frame.limits(b, self.root), OLD)
        for asked in ({'kind': 'review-loop'}, {'kind': 'compose-only'}):
            self.ask(b, **asked)
            self.assertEqual(frame.limits(b, self.root), OLD)
        for asked in ({'kind': 'full-regeneration'}, {'why': 'the stairs'}):
            self.ask(b, **asked)
            self.assertIsNone(frame.limits(b, self.root))
        ticket.save(b.map, {**ticket.load(b.map, self.root), 'begun': '2026-12-29'}, self.root)      # a run was made for it: this one is another
        self.assertEqual(frame.limits(b, self.root), OLD)

    def test_setup_writes_them(self):
        rec = mock.Mock(scale=5, off_x=0, off_y=0, map_id=0, file_id=1)
        client = mock.Mock(tables_date='x', **{'map_records.return_value': {900: [rec]}, 'file_table.return_value': {}})
        b = self.bundle('900/0', OLD, drawing=True)
        for kind, want in (('review-loop', OLD), ('full-regeneration', NEW), ('review-loop', NEW)):
            self.ask(b, kind=kind)
            with mock.patch.object(frame, 'find_record', return_value=rec):
                frame.build(b, client, self.root)
            self.assertEqual({k: b.frame()['params'][k] for k in P.LIMITS}, want, kind)

    def test_one_without(self):
        self.assertIsNone(frame.limits(self.bundle('900/0'), self.root))
        self.assertIsNone(frame.limits(self.bundle('900/0', OLD), self.root))      # after `mapgen fresh`

    def test_an_alternate_goes_with_its_original(self):
        self.other = True
        b = self.bundle('900/0', OLD)
        for has in (OLD, NEW):
            self.bundle('901/0', has, drawing=True)
            self.assertEqual(frame.limits(b, self.root), has)
            self.ask(b, kind='full-regeneration')
            self.assertEqual(frame.limits(b, self.root), has)

    def test_the_cut_of_a_zone_keeps_the_old_ones(self):
        self.assertEqual({k: zonecut.WALK[k] for k in P.LIMITS}, OLD)

    def test_the_params(self):
        b = self.bundle('900/0')
        got = lambda *a: {k: P.effective(b.map, 900, 1, self.root, None, *a)[k] for k in P.LIMITS}
        self.assertEqual((got(), got(None), got(OLD)), (NEW, NEW, OLD))
        with open(os.path.join(b.zone, 'settings.json'), 'w') as fh:
            json.dump({'params': {'climb': .7}}, fh)
        self.assertEqual(got(OLD), {**OLD, 'climb': .7})


class Snapping(unittest.TestCase):
    def test_as_with_all_the_corners(self):
        """Also where a line creeps from corner to corner, each within the tolerance of the last."""
        rng = np.random.default_rng(3)
        corners = np.concatenate([rng.uniform(0, 12, (900, 2)), np.stack([np.arange(5, 11, .15), np.arange(5, 11, .15)], 1)])
        full = shapely.multipoints(corners)
        for k in range(60):
            ln = shapely.LineString([(5, 5), (4.9, 5.1)] if not k else np.cumsum(rng.normal(0, .5, (5, 2)), 0) + 6)
            self.assertEqual(walkable.snapped(ln, corners, .2).wkb, shapely.snap(ln, full, .2).wkb)
        self.assertEqual(walkable.snapped(ln, np.zeros((0, 2)), .2), ln)


class Lost(Folder):
    """loss.lines."""
    def lines(self, b):
        client = mock.Mock(**{'rid_boxes.return_value': [box('e', 3, 3, 1)]})
        with mock.patch.object(reach, 'zone_boxes', return_value=([reach.Box.from_rid(box('e', 3, 3, 1))], None)):
            return loss.lines(b, client)

    @unittest.skipUnless(HAVE_RECAST, 'Recast not fetched (python -m tools.mapgen build-recast)')
    def test_a_new_map_against_the_old_limits(self):
        b = run(self.root, flight(.65), [box('e', 3, 3, 1)])
        for get, want in ((None, 'people do get there, the map needs a start'), (0, 'gets to none of them'),
                          (1, r"may get, to 1,?\d+ yalm² of it: 1,?\d+ yalm² at \(\d+, \d+\) px, seed {\"x\": [\d.]+, \"n\": [\d.]+, \"h\": [\d.]+}. Look there")):
            with mock.patch.object(loss, 'walked', side_effect=lambda b, c, s, on: get if get is None else on * bool(get)):
                [line] = self.lines(b)
            self.assertRegex(line, r'^900/0: warning: \d\d% of the walkable floor is gone: \d+ yalm², 1,\d\d\d with 50 degrees and 1 yalm. '
                                   r'The largest parts: [\d,]+ yalm² at \(\d+, \d+\) px. ')
            self.assertRegex(line, want)
        self.assertEqual(b.frame()['params']['climb'], .5)
        self.assertEqual(spans_at(b, 35, 20)[1], [False])              # its own bake is untouched
        old = loss.former(b, mock.Mock(**{'rid_boxes.return_value': [box('e', 3, 3, 1)]}))
        b.write_json({**b.frame(), 'params': {**b.frame()['params'], 'reach': 'off'}}, 'frame.json')
        for get, want in ((None, 'Look at them.'), (1, 'Look there.')):       # a start does nothing there
            with mock.patch.object(loss, 'walked', side_effect=lambda b, c, s, on: get if get is None else on):
                text = loss._where(b, None, old)
            self.assertTrue(text.endswith(want), text)
            self.assertNotIn('seed', text)
        self.assertEqual(self.lines(run(self.root, flight(.5), [box('e', 3, 3, 1)])), [])

    @unittest.skipUnless(HAVE_RECAST, 'Recast not fetched (python -m tools.mapgen build-recast)')
    def test_the_start_it_names_brings_the_ground_back(self):
        b = run(self.root, flight(.65), [box('e', 3, 3, 1)])
        with mock.patch.object(loss, 'walked', side_effect=lambda b, c, s, on: on):
            [line] = self.lines(b)
        seed = json.loads(re.search(r'seed ({.*?})', line)[1])
        self.assertAlmostEqual(seed['h'], 3.9, delta=.11)
        self.assertGreater(seed['x'], 22)
        with mock.patch.object(reach, 'zone_boxes', return_value=([reach.Box.from_rid(box('e', 3, 3, 1))], None)):
            reach.build(b, None, {'seeds': [seed]})
        self.assertEqual(spans_at(b, 35, 20)[1], [True])

    @unittest.skipUnless(HAVE_RECAST, 'Recast not fetched (python -m tools.mapgen build-recast)')
    def test_ground_over_ground_that_stays(self):
        """Only the upper storey goes, over a street that stays."""
        s = Soup().floor(0, 0, 40, 40, 0).stairs(4, 0, 16, 30, 0, 6.5, 10).floor(16, 0, 40, 40, 6.5)      # and a way past the stairs
        b = run(self.root, s, [box('e', 1, 20, 1)])
        with mock.patch.object(loss, 'walked', return_value=None):
            old, (new, on) = loss.former(b, mock.Mock(**{'rid_boxes.return_value': [box('e', 1, 20, 1)]})), loss.spans(b)
            text = loss._where(b, None, old)
        self.assertGreater(old[1].sum(), on.sum())
        self.assertRegex(text, r'The largest parts: 1,320 yalm²')

    def test_what_the_walker_says(self):
        kinds = np.array([RB.FOOT, RB.DROP, RB.DOUBT, RB.OUT, 0])
        b = Bundle('900', self.root)
        b.write_json({'s': 1.0, 'zone': 1}, 'frame.json')
        with mock.patch.object(RB, 'Flood'), mock.patch('tools.mapgen.stops.take_ground'), mock.patch.object(RB, 'arrivals', return_value=([], [])), \
                mock.patch.object(RB, 'stops_of'), mock.patch.object(RB, 'of_spans', return_value=kinds), mock.patch.object(RB, 'flood', return_value=['z1']) as flood:
            self.assertEqual(loss.walked(b, None, None, None).tolist(), [True, True, True, False, False])
            flood.return_value = []                                    # nobody is known to come here
            self.assertIsNone(loss.walked(b, None, None, None))
            flood.side_effect = RuntimeError('no memory')
            self.assertIsNone(loss.walked(b, None, None, None))

    def test_what_is_on_master(self):
        b = Bundle('900', self.root)
        b.write_json({'s': 2.0}, 'frame.json')
        self.assertIsNone(loss._on_main(b, 'frame.json'))
        git = lambda *a: subprocess.run(['git', '-C', self.root, '-c', 'user.name=a', '-c', 'user.email=a@b', *a], check=True, capture_output=True)
        git('init', '-q')
        git('add', '-f', os.path.relpath(b.path('frame.json'), self.root))
        git('commit', '-qm', 'x')
        git('update-ref', 'refs/remotes/origin/master', 'HEAD')
        b.write_json({'s': 3.0}, 'frame.json')
        self.assertEqual(loss._on_main(b, 'frame.json'), {'s': 2.0})
        self.assertIsNone(loss._on_main(b, 'walkable.geojson'))

    def test_against_master(self):
        b = Bundle('900', self.root)
        floor = lambda w: {'features': [{'id': 'a', 'geometry': shapely.geometry.mapping(shapely.box(0, 0, w, 100)), 'properties': {'kind': 'walkable', 'level': 0}},
                                        {'id': 'b', 'geometry': None, 'properties': {'kind': 'other'}}]}
        LIMITS = 'its floor is now made with other limits, 44.9 degrees and 0.5 yalm (it was 50 degrees and 1 yalm)'
        for was, limits, want in ((100, NEW, []), (130, NEW, []), (140, OLD, [LIMITS, 'warning: 29% of the walkable floor is gone: 2,500 yalm², 3,500 on origin/master. Where. It stops']),
                                  (100, OLD, [LIMITS])):
            b.write_json({'s': 2.0, 'params': NEW}, 'frame.json')
            b.write_json(floor(100), 'geometry', 'walkable.geojson')
            with mock.patch.object(loss, '_on_main', side_effect=lambda b, name: {'params': limits} if name == 'frame.json' else floor(was)), \
                    mock.patch.object(loss, '_where', return_value='Where.'):
                got = self.lines(b)
            self.assertEqual(len(got), len(want), got)
            for a, w in zip(got, want):
                self.assertTrue(a.startswith(f'900/0: {w}'), a)
        with mock.patch.object(loss, '_on_main', side_effect=lambda b, name: {'params': NEW} if name == 'frame.json' else floor(140)), \
                mock.patch.object(loss, '_where', side_effect=AssertionError):
            self.assertIn('something else took it', self.lines(b)[0])
        b.write_json({'s': 2.0, 'params': OLD}, 'frame.json')
        with mock.patch.object(loss, '_on_main', side_effect=lambda b, name: {'params': OLD} if name == 'frame.json' else floor(100)):
            self.assertIn('keeps the limits it was drawn with', self.lines(b)[0])

    def test_what_fails_stops_nothing(self):
        b = Bundle('900', self.root)
        b.write_json({'s': 2.0, 'params': NEW}, 'frame.json')
        with mock.patch.object(loss, '_on_main', side_effect=subprocess.CalledProcessError(1, 'git')):
            self.assertEqual(self.lines(b), [])
        with open(b.path('log.txt')) as fh:
            self.assertIn('loss-failed', fh.read())


if __name__ == '__main__':
    unittest.main()
