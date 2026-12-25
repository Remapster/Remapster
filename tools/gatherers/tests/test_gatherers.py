import unittest

from tools.gatherers import gatherers, maps, report, rules
from tools.gatherers.dat import RidBox

ZONE_RULES = rules.parse({'version': 1, 'icons': {
    k: {'gather': 'dat_rid', 'match': [{'source': 'dat_rid', 'name': {'type': 'regex', 'value': '^z[0-9a-z]{3}$'}}]}
    for k in ('zone',)}})


def box(zone, bid, link, x=0.0, n=0.0):
    return RidBox(zone, bid, link, x, 0.0, n, 0.0, ())


class FakeClient:
    def __init__(self, boxes):
        self.boxes = boxes

    def rid_boxes(self, zone):
        return [b for b in self.boxes if b.zone == zone]


class FakeAtlas:
    def zone(self, z):
        return maps.Zone(z)


class ZoneLines(unittest.TestCase):
    def setUp(self):
        self.links = gatherers.RidLinks(FakeClient([
            box(1, 'za00', 'zb01'), box(1, 'za02', 'zb03', x=5),  # two boxes of one exit 1 -> 2
            box(2, 'zb01', ''), box(2, 'zb03', ''), box(2, 'zb02', 'za01'), box(1, 'za01', ''),
            box(3, 'zc00', 'za09'), box(1, 'za09', ''),  # one-way 3 -> 1
            box(1, 'zmr0', 'zmr1'), box(1, 'zmr1', ''),  # Mog House: same zone
        ]), zones=(1, 2, 3))

    def test_exits_clustered_and_only_zone_key(self):
        out, _ = gatherers.zonelines(1, ZONE_RULES, self.links, FakeAtlas())
        self.assertEqual([(m.key, m.dest_zone) for m in out], [('zone', 2)])  # no marker for the 3 -> 1 arrival
        self.assertEqual(out[0].world[0], 2.5)

    def test_one_way_departure_is_plain_zone(self):
        out, _ = gatherers.zonelines(3, ZONE_RULES, self.links, FakeAtlas())
        self.assertEqual([(m.key, m.dest_zone) for m in out], [('zone', 1)])

    def test_rule_not_selected(self):
        self.assertEqual(gatherers.zonelines(1, {}, self.links, FakeAtlas()), ([], []))

    def test_cluster_radius(self):
        groups = gatherers.cluster([(0, 0, 0, 'a'), (10, 0, 0, 'b'), (100, 0, 0, 'c')])
        self.assertEqual(sorted(len(g) for g in groups), [1, 2])


class Validation(unittest.TestCase):
    def test_statuses(self):
        hand = [{'marker': 'homepoint_1', 'x': 100, 'y': 100}, {'marker': 'homepoint_2', 'x': 500, 'y': 500},
                {'marker': 'zone_1', 'x': 900, 'y': 900, 'to': {'zone': 100}}]
        gen = [{'marker': 'homepoint_1', 'x': 110, 'y': 100}, {'marker': 'homepoint_2', 'x': 600, 'y': 500},
               {'marker': 'zone', 'x': 905, 'y': 900, 'to': {'zone': 101}}, {'marker': 'homepoint_3', 'x': 1, 'y': 1}]
        got = sorted((p.status, p.key) for p in report.compare_map(1, 1, hand, gen, lambda e: (e['x'], e['y']), 40, 250))
        self.assertEqual(got, [('matched', 'homepoint_1'), ('missing', 'zone_1'), ('moved', 'homepoint_2'),
                               ('new', 'homepoint_3'), ('new', 'zone')])

    def test_zone_family(self):
        self.assertEqual({report.family(k) for k in ('zone', 'zone_3', 'zone_to', 'zone_from_2')}, {'zone'})
        self.assertEqual(report.family('zone_line_x'), 'zone_line_x')
        self.assertTrue(report.in_scope('zone_2', {'zone'}))
        self.assertFalse(report.in_scope('homepoint_2', {'homepoint_1'}))


if __name__ == '__main__':
    unittest.main()
