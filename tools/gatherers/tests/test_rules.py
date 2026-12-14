import unittest

from tools.gatherers import rules
from tools.gatherers.dat import Entity, RidBox


def rule(match, key='k'):
    return rules.parse({'version': 1, 'icons': {key: {'gather': 'entity', 'match': match}}})[key]


def ents(zone, *pairs):
    return [Entity(zone, 0x01000000 | zone << 12 | i, i, n) for i, n in pairs]


class Matching(unittest.TestCase):
    def test_name_types(self):
        m = rules._matcher
        self.assertTrue(m({'source': 'dat_name', 'name': {'type': 'exact', 'value': 'Waypoint'}}).accepts_name('Waypoint'))
        self.assertFalse(m({'source': 'dat_name', 'name': {'type': 'exact', 'value': 'Waypoint'}}).accepts_name('Waypoint '))
        self.assertTrue(m({'source': 'dat_name', 'name': {'type': 'prefix', 'value': 'Home'}}).accepts_name('Home Point #2'))
        self.assertTrue(m({'source': 'dat_name', 'name': {'type': 'regex', 'value': '^ ?Veridical Conflux #01$'}})
                        .accepts_name(' Veridical Conflux #01'))
        self.assertTrue(m({'source': 'dat_name', 'name': {'type': 'empty'}}).accepts_name(''))

    def test_zone_filters(self):
        r = rule([{'source': 'dat_name', 'name': {'type': 'exact', 'value': 'X'}, 'zones': [1], 'zones_exclude': [2]}])
        self.assertEqual(len(rules.match_entities(r, 1, ents(1, (5, 'X')))), 1)
        self.assertEqual(rules.match_entities(r, 3, ents(3, (5, 'X'))), [])

    def test_pick_by_index_order(self):
        r = rule([{'source': 'dat_name', 'name': {'type': 'exact', 'value': 'Waypoint'},
                   'number': {'from': 'index_order', 'pick': 2}}])
        hits = rules.match_entities(r, 256, ents(256, (189, 'Waypoint'), (181, 'Waypoint'), (182, 'Waypoint')))
        self.assertEqual([e.index for e, _ in hits], [182])

    def test_first_matcher_claims(self):
        r = rule([{'source': 'dat_name', 'name': {'type': 'prefix', 'value': 'A'}},
                  {'source': 'dat_name', 'name': {'type': 'exact', 'value': 'Ab'}}])
        self.assertEqual(len(rules.match_entities(r, 1, ents(1, (1, 'Ab')))), 1)

    def test_match_rid(self):
        r = rule([{'source': 'dat_rid', 'name': {'type': 'regex', 'value': '^z[0-9a-z]{3}$'}}])
        boxes = [RidBox(230, i, '', 0, 0, 0, 0, ()) for i in ('z6e4', '_6e0', 'zmr0')]
        self.assertEqual([b.id for b in rules.match_rid(r, 230, boxes)], ['z6e4', 'zmr0'])

    def test_select_globs(self):
        rs = {k: None for k in ('homepoint', 'homepoint_1', 'zone', 'zone_to')}
        self.assertEqual(set(rules.select(rs, ['homepoint_*'])), {'homepoint_1'})
        self.assertEqual(set(rules.select(rs, [])), set(rs))


class RealRules(unittest.TestCase):
    def test_yaml_loads_and_keeps_spellings(self):
        rs = rules.load()
        self.assertIn('verdical_conflux_1', rs)
        self.assertIn('geomagnetic_fount', rs)
        self.assertEqual(rs['homepoint_1'].position['primary'], 'live_capture')
        self.assertEqual(rs['zone'].raw['destination'], 'rid_link')


if __name__ == '__main__':
    unittest.main()
