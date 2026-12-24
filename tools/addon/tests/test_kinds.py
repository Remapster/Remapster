"""The table of marker kinds: how it is read, and that it has an answer for every marker git has."""
import os
import re
import unittest

from tools.addon.kinds import ICONS, LEFT_OUT, TABLE, Kinds
from tools.addon.pack import REPO
from tools.addon.rules import Atlas, Stop, is_exit
from tools.addon.tests.test_rules import Repo


def entry(key, icon='book', layer='travel', name='Name', **more):
    return f'[{key}]\nicon = "{icon}"\nlayer = "{layer}"\nname = "{name}"\n' + ''.join(f'{k} = {v}\n' for k, v in more.items())


class Table(unittest.TestCase):
    def kinds(self, *entries):
        repo = Repo(self)
        repo.text(TABLE, ''.join(entries))
        repo.text(f'{ICONS}/book.svg', '')
        return Kinds(repo.root)

    def test_a_family_and_one_that_is_written_out(self):
        k = self.kinds(entry('waypoint_N', name='Waypoint #{N}'), entry('waypoint_fs', name='Station'), entry('gate_N', name='Gate {N}, {NN}'))
        for kind, name in (('waypoint_12', 'Waypoint #12'), ('waypoint_fs', 'Station'), ('gate_b', 'Gate B, 0b'), ('gate_3', 'Gate 3, 03')):
            self.assertEqual(k.of_marker(7, {'marker': kind}), kind)
            self.assertEqual(k.shown[kind], {'icon': 'book', 'layer': 'travel', 'name': name})
        self.assertRaises(Stop, k.of_marker, 7, {'marker': 'waypoint'})

    def test_a_marker_that_means_something_else_in_some_zones(self):
        k = self.kinds(entry('gate_N'), entry('ingress_N', name='Ingress #{N}', marker='"gate_N"', zones=[8]))
        self.assertEqual([k.of_marker(z, {'marker': 'gate_2'}) for z in (7, 8)], ['gate_2', 'ingress_2'])
        self.assertEqual(k.of_exit(8, 'gate_2'), 'ingress_2')
        self.assertEqual(k.shown['ingress_2']['name'], 'Ingress #2')
        self.assertRaises(Stop, k.of_marker, 8, {'marker': 'ingress_2'})

    def test_what_is_left_out_is_counted_and_an_exit_never_is(self):
        k = self.kinds(entry('gate'))
        for marker in ({'marker': 'chest'}, {'marker': 'chest'}, {'marker': 'map_to_e'}, {'marker': 'gate', 'layer': 'services', 'tooltip': 'Other'}):
            self.assertIsNone(k.of_marker(7, marker))
        self.assertEqual([k.of_exit(7, kind) for kind in ('chest', 'zone_1', 'drop_aa')], ['chest', 'zone_1', 'drop_aa'])
        self.assertEqual({kind: n for (kind, _), n in k.left.items()}, {'chest': 2, 'map_to_e': 1, 'gate': 1})
        self.assertEqual(k.shown, {})

    def test_a_kind_that_nobody_has_settled(self):
        k = self.kinds(entry('gate'))
        for ask in (lambda: k.of_marker(7, {'marker': 'new'}), lambda: k.of_exit(7, 'new')):
            with self.assertRaisesRegex(Stop, 'zone 7: nobody has said what to do with the marker new'):
                ask()

    def test_mistakes_in_the_table(self):
        for why, text in (('not travel or shops', entry('gate', layer='npcs')), ('there is no .*/moon.svg', entry('gate', icon='moon')),
                          ('needs icon', '[gate]\nicon = "book"\n'), ('needs icon', 'gate = 1\n'), ('needs icon', entry('gate', colour=1)),
                          ('both or not at all', entry('gate', zones=[7])), ('also in the list', entry('chest')),
                          ('line 1', '[gate\n')):
            with self.assertRaisesRegex(Stop, why):
                self.kinds(text)


class AllZones(unittest.TestCase):
    """What git has: also the floors that no new map answers to yet, so that a later map brings no surprise."""

    @classmethod
    def setUpClass(cls):
        cls.kinds, cls.all = Kinds(REPO), []
        atlas = Atlas(REPO)
        marks = [(z, a) for z, doc in atlas.old.items() for f in doc.get('maps', []) for a in f.get('markers') or ()]
        marks += [(m.zone, p.doc) for m in atlas.maps.values() for p in m.markers]         # the generated ones too
        for zone, a in marks:                                                              # a new kind stops here
            kind = cls.kinds.of_exit(zone, a['marker']) if is_exit(a) else cls.kinds.of_marker(zone, a)
            cls.all.append((zone, a, kind))

    def test_every_entry_and_every_kind_left_out_is_still_there(self):
        entries = set(self.kinds.shown) | {re.sub(r'_(\d+|[a-z])$', '_N', kind) for kind in self.kinds.shown}
        self.assertEqual(set(self.kinds.table) - entries, set())
        self.assertEqual(set(LEFT_OUT) - {a['marker'] for _, a, _ in self.all}, set())
        for key, e in self.kinds.table.items():
            for zone in e.get('zones', ()):
                self.assertTrue(any(z == zone and kind and re.sub(r'_\d+$', '_N', kind) == key for z, _, kind in self.all), (key, zone))

    def test_the_geomagnetic_founts(self):
        founts = {z for z, a, kind in self.all if kind == 'geomagnetic_fount'}
        self.assertEqual(founts, {5, 7, 11, 29, 100, 102, 104, 106, 108, 109, 115, 117, 119, 142, 143, 147, 149, 150, 151, 153, 159, 162, 176, 208})
        self.assertEqual(self.kinds.shown['geomagnetic_fount'], {'icon': 'fount', 'layer': 'travel', 'name': 'Geomagnetic Fount'})

    def test_a_marker_with_a_name_of_its_own_keeps_it(self):
        named = {(a['tooltip'], self.kinds.shown[kind]['name'].replace('#', '')) for _, a, kind in self.all if kind and 'tooltip' in a}
        self.assertGreater(len(named), 10)
        self.assertEqual([pair for pair in named if pair[0] != pair[1]], [])

    def test_the_icons_are_square_and_easy_to_replace(self):
        for icon in {e['icon'] for e in self.kinds.table.values()}:
            with open(os.path.join(REPO, ICONS, f'{icon}.svg'), encoding='utf-8') as fh:
                self.assertIn('viewBox="0 0 64 64"', fh.read(), icon)
