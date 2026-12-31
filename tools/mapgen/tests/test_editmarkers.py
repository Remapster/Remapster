"""The shop and travel markers in the map editor (editmarkers.py): the places in the game's coordinates and on the map, the file but for the numbers
that changed, floors, alternates, two people."""
import copy
import glob
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from unittest import mock

from tools.addon.rules import Frame
from tools.mapgen import edit, editdoc as E, editmarkers as M, editwork as W, osys, targets
from tools.mapgen.bundle import Bundle
from tools.mapgen.tests.test_editdoc import REPO, from_js

# by hand, with what an editor or a tool may leave in such a file: other spaces, a letter that is no ASCII, `x` in a text, no line end
TOWN = '''{
 "format": "remapster-markers/1",
 "zone": 238,
 "markers": [
  {"marker": "restaurant", "map": 1, "x": 10.0, "y": -20.125, "position": "calculated"},
  {"marker": "restaurant", "map": 2, "x": 10.0, "y": -20.125, "position": "calculated"},
  {"marker": "restaurant", "map": 1, "x":  -30, "y": 41.5,  "position": "calculated", "note": "\\"x\\": 5, caf\u00e9"},
  {"marker": "inn", "map": 1, "x": 5.5, "y": 6.0, "position": "calculated"},
  {"marker": "homepoint_1", "map": 1, "x": 0.0, "y": 0.0, "z": -1.25, "position": "exact"},
  {"marker": "coffer", "map": null, "position": "not converted", "old_floor": 3, "old_x": 1, "old_y": 2}
 ]
}'''
GUIDE = '{{"format": "remapster-markers/1", "zone": {}, "markers": [\n{{"marker": "survival_guide", "map": 1, "x": {}, "y": -25.0, "position": "calculated"}}]}}\n'
MAPS = '238/1', '238/2', '161/1', '138/1'


class Case(unittest.TestCase):
    def setUp(self):
        self.repo = tempfile.mkdtemp()
        self.addCleanup(osys.rmtree, self.repo)
        for f in ('assets/style', 'assets/stencils', 'addons/remapster2/themes/paper/paper/icons'):
            shutil.copytree(os.path.join(REPO, f), os.path.join(self.repo, f))
        for f in ('addons/remapster2/data/markers.toml', 'zones/world.json', *(f'zones/{z}/zone.json' for z in (238, 161, 138)), *(f'zones/{m}/frame.json' for m in MAPS)):
            os.makedirs(os.path.dirname(os.path.join(self.repo, f)), exist_ok=True)
            shutil.copy(os.path.join(REPO, f), os.path.join(self.repo, f))
        for zone, text in ((238, TOWN), (161, GUIDE.format(161, 371.875)), (138, GUIDE.format(138, 371.875))):
            self.write(zone, text)
        self.b, self.up = Bundle('238/1', self.repo), Bundle('238/2', self.repo)

    def write(self, zone, text):
        with open(os.path.join(self.repo, 'zones', str(zone), M.FILE), 'wb') as fh:
            fh.write(text.encode())

    def text(self, zone=238):
        with open(os.path.join(self.repo, 'zones', str(zone), M.FILE), 'rb') as fh:
            return fh.read().decode()

    def move(self, to, b=None, base=None):
        """A save of the page that has markers at other places. Returns the files."""
        b = b or self.b
        base = base or E.read(b)
        state = from_js(copy.deepcopy(base['state']))
        state['markers'].update(to)
        return E.save(b, state, base)

    def shown(self, b=None):
        b = b or self.b
        return M.shown(b, E.data_of(M.path(b)))


class Files(Case):
    def test_a_map_has_its_own_floor_alone(self):
        self.assertEqual(E.read(self.b)['state']['markers'], {'restaurant': [10.0, -20.125], 'restaurant#2': [-30, 41.5], 'inn': [5.5, 6.0], 'homepoint_1': [0.0, 0.0]})
        self.assertEqual(E.read(self.up)['state']['markers'], {'restaurant': [10.0, -20.125]})

    def test_nothing_moved_writes_nothing(self):
        self.assertEqual((self.move({}), self.text()), ([], TOWN))

    def test_only_the_numbers_of_the_moved_one_change(self):
        self.assertEqual(self.move({'restaurant#2': [-30, 42.1239]}), [M.FILE])
        self.assertEqual(self.text(), TOWN.replace('"x":  -30, "y": 41.5', '"x":  -30, "y": 42.124'))
        self.move({'restaurant': [11, -20.125]}, self.up)          # the same kind and place on the other floor
        self.assertEqual(self.text(), TOWN.replace('"y": 41.5', '"y": 42.124').replace('"map": 2, "x": 10.0', '"map": 2, "x": 11.0'))
        self.move({'homepoint_1': [-1.5, 0]})
        self.assertIn('{"marker": "homepoint_1", "map": 1, "x": -1.5, "y": 0.0, "z": -1.25, "position": "exact"}', self.text())

    def test_moved_and_put_back_is_the_file_as_it_was(self):
        self.move({'restaurant': [12.5, 3]})
        self.move({'restaurant': [10, -20.125]})
        self.assertEqual(self.text(), TOWN)

    def test_line_ends_of_windows_stay(self):
        self.write(238, TOWN.replace('\n', '\r\n'))
        self.move({'inn': [7, 6]})
        self.assertEqual(self.text(), TOWN.replace('"x": 5.5', '"x": 7.0').replace('\n', '\r\n'))

    def test_every_file_of_the_zones_can_be_written(self):
        """Each marker of each zone by itself, on the text of the file: all other lines stay."""
        n = 0
        for p in glob.glob(os.path.join(REPO, 'zones', '*', M.FILE)):
            with open(p, 'rb') as fh:
                text = fh.read().decode()
            entries = [e for e, _, _ in M._entries(text)]
            self.assertEqual(entries, json.loads(text)['markers'], p)
            to = {i: (e['x'] + 1, e['y'] - 1) for i, e in enumerate(entries) if 'x' in e}
            for i in list(to)[:2] + list(to)[-2:]:
                a, b = text.splitlines(), M._moved(text, {i: to[i]}).splitlines()
                self.assertEqual((len(a), sum(x != y for x, y in zip(a, b))), (len(b), 1), p)
            got = json.loads(M._moved(text, to))
            self.assertEqual(got, {**json.loads(text), 'markers': [{**e, 'x': to[i][0], 'y': to[i][1]} if i in to else e for i, e in enumerate(entries)]})
            n += len(to)
        self.assertGreater(n, 2000)

    def test_what_cannot_be_is_said_before_a_write(self):
        for to, says in (({'inn': [9999, 0]}, 'inn is off the map'), ({'inn': [None, 0]}, 'not two numbers'), ({'inn': 5}, 'not two numbers'), ({'gone': [0, 0]}, 'does not have any more')):
            with self.assertRaisesRegex(E.Wrong, says):
                self.move({'homepoint_1': [1, 1], **to})
        self.assertEqual(self.text(), TOWN)

    def test_an_alternate_has_it_at_the_same_place(self):
        a, b = (Bundle(k, self.repo) for k in ('161/1', '138/1'))
        self.assertEqual([self.shown(x)['markers']['survival_guide']['also'] for x in (a, b)], [['138/1'], ['161/1']])
        self.move({'survival_guide': [370, -24]}, b)
        self.assertEqual((self.text(161), self.text(138)), tuple(GUIDE.format(z, 370.0).replace('-25.0', '-24.0') for z in (161, 138)))
        self.move({'survival_guide': [360, -24]}, a)
        self.assertEqual(self.text(161).replace('161', '138'), self.text(138))

    def test_an_alternate_that_has_it_elsewhere_keeps_it(self):
        self.write(138, was := GUIDE.format(138, 300.0))
        a = Bundle('161/1', self.repo)
        self.assertEqual(self.shown(a)['markers']['survival_guide']['also'], [])
        self.move({'survival_guide': [370, -24]}, a)
        self.assertEqual(self.text(138), was)


class Places(Case):
    def test_from_the_game_to_the_map_and_back(self):
        """As the page does it: px of the map from the frame that it gets, and the game's coordinates to three places."""
        for m in MAPS:
            b = Bundle(m, self.repo)
            f = self.shown(b)['frame']
            px = lambda x, y: (4 * (f['s'] * x - f['x']), 4 * (-f['s'] * y - f['y']))
            game = lambda u, v: (round((u / 4 + f['x']) / f['s'], 3), round(-(v / 4 + f['y']) / f['s'], 3))
            r = b.frame()['record']
            for u, v in ((0, 0), (1024, 1024), (2047.99, 3.21), (700.5, 1999)):
                x, y = game(u, v)
                self.assertEqual(game(*px(x, y)), (x, y))
                for got, want in zip(px(x, y), (u, v)):
                    self.assertAlmostEqual(got, want, delta=.01)
                for got, want in zip(px(x, y), Frame(r['scale'] / 5, r['off_x'], r['off_y']).units(x, y)):
                    self.assertAlmostEqual(got, 4 * want, 6)

    def test_they_are_where_and_as_large_as_the_target_draws_them(self):
        from lxml import etree
        from tools.addon.rules import Atlas
        target = targets.load('dat')
        for size in (target['icon_size'], {'layer:travel': 1, 'layer:shops': .5}):
            with self.subTest(size), mock.patch.object(targets, 'load', return_value={**target, 'icon_size': size}):
                got = self.shown()
                self.assertEqual(sorted(got['markers']), ['homepoint_1', 'restaurant', 'restaurant#2'])        # no inn
                root = etree.fromstring('<svg xmlns="http://www.w3.org/2000/svg"><g id="labels"/></svg>')
                targets.add_markers(root, 238, Atlas(self.repo).maps['238/1'].markers, targets.Icons(targets.load('dat'), self.repo))
                want = [[4 * float(e.get(k)) for k in ('x', 'y', 'width', 'height')] + [e.get('href')] for e in root[0]]
                f, state = got['frame'], E.read(self.b)['state']['markers']
                for (x, y, w, h, href), (i, m) in zip(want, got['markers'].items(), strict=True):
                    at = 4 * (f['s'] * state[i][0] - f['x']), 4 * (-f['s'] * state[i][1] - f['y'])
                    for a, b in zip([v + at[k % 2] for k, v in enumerate(m['box'])], (x, y, x + w, y + h)):
                        self.assertAlmostEqual(a, b, delta=.05)
                    self.assertEqual(m['href'], href)
        self.assertEqual([(m['name'], m['layer']) for m in got['markers'].values()], [('Restaurant', 'shops'), ('Restaurant', 'shops'), ('Home Point #1', 'travel')])

    def test_a_way_to_another_map_shows_and_is_no_part_of_the_state(self):
        with open(os.path.join(self.repo, 'zones/238/exits.json'), 'w') as fh:
            json.dump({'zone': 238, 'exits': [{'marker': 'ferry', 'map': 1, 'x': 0.0, 'y': 0.0, 'position': 'calculated', 'to': {'zone': 161}}]}, fh)
        f = self.shown()['frame']
        self.assertEqual([(m['name'], m['at']) for m in self.shown()['fixed']], [('Ferry Dock', [-4 * f['x'], -4 * f['y']])])
        self.assertNotIn('ferry', E.read(self.b)['state']['markers'])

    def test_a_map_without_markers(self):
        os.remove(M.path(self.b))
        self.assertIsNone(self.shown())
        got = E.read(self.b)
        self.assertEqual((got['files'][M.FILE], 'markers' in got['state']), (None, False))


class People(Case):
    def test_another_floor_is_no_change_here(self):
        base = E.read(self.b)
        self.move({'restaurant': [11, 0]}, self.up)
        self.assertEqual(E.behind(self.b, base), [])
        self.move({'inn': [0, 0]}, base=base)
        self.assertEqual([(e['map'], e['x']) for e in json.loads(self.text())['markers'][1:4]], [(2, 11.0), (1, -30), (1, 0.0)])

    def test_the_change_of_a_second_person_and_mine(self):
        base = E.read(self.b)
        self.move({'restaurant': [0, 0], 'inn': [1, 1]})
        mine = {**copy.deepcopy(base['state']), 'markers': {**base['state']['markers'], 'inn': [2, 2], 'homepoint_1': [3, 3]}}
        with self.assertRaises(E.Behind) as e:
            E.save(self.b, mine, base)
        self.assertEqual(e.exception.files, [M.FILE])
        now = E.read(self.b)
        got, both = E.rebase(mine, base['state'], now['state'])
        self.assertEqual((got['markers'], both), ({'restaurant': [0.0, 0.0], 'restaurant#2': [-30, 41.5], 'inn': [2, 2], 'homepoint_1': [3, 3]}, ['markers.inn']))
        E.save(self.b, got, now)

    def test_where_markers_of_a_kind_went_nobody_guesses_which_was_moved(self):
        base = E.read(self.b)
        mine = {**copy.deepcopy(base['state']), 'markers': {**base['state']['markers'], 'restaurant#2': [2, 2], 'inn': [1, 1]}}
        self.write(238, '\n'.join(x for x in TOWN.split('\n') if '"x": 10.0' not in x or '"map": 2' in x))
        got, both = E.rebase(mine, base['state'], E.read(self.b)['state'])
        self.assertEqual((got['markers'], both), ({'restaurant': [-30, 41.5], 'inn': [1, 1], 'homepoint_1': [0.0, 0.0]}, ['markers.lost.restaurant#2']))

    def test_a_draft_from_before_the_editor_had_markers(self):
        now = E.read(self.b)
        old = {'files': {k: v for k, v in now['files'].items() if k != M.FILE}, 'state': {k: v for k, v in now['state'].items() if k != 'markers'}}
        self.assertEqual(E.behind(self.b, old), [])
        self.assertEqual(E.save(self.b, copy.deepcopy(old['state']), old), [])
        self.assertEqual(E.rebase(old['state'], old['state'], now['state'])[0]['markers'], now['state']['markers'])

    def test_who_moved_markers_has_nothing_to_compose(self):
        run = lambda *a: subprocess.run(['git', '-C', self.repo, '-c', 'user.name=t', '-c', 'user.email=t@example.com', *a], check=True, capture_output=True)
        run('init', '-q'), run('add', 'zones'), run('commit', '-qm', 'x')
        was = W.before(self.b)
        self.move({'inn': [0, 0]})
        W.saved(self.b, 'Akaden', was)
        self.assertEqual(W.states(self.repo, edit.changed(self.repo)), {'Akaden': {'238/1': 'markers'}})


if __name__ == '__main__':
    unittest.main()
