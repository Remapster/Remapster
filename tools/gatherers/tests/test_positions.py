import json
import os
import tempfile
import unittest

from tools.gatherers import positions
from tools.gatherers.dat import Entity
from tools.gatherers.rules import Matcher

SAMPLE = os.path.join(os.path.dirname(__file__), 'data', 'sample_capture.json')
HP1 = Entity(230, 17719431, 135, 'Home Point #1')
ANY = Matcher('dat_name', 'exact', 'x')


def write_json(path, doc):
    with open(path, 'w') as fh:
        json.dump(doc, fh)


def fake_lsb(root, zone, npcs):
    """A synthetic LSB-shaped tree (not LSB data) for join tests."""
    d = os.path.join(root, 'data', 'zones', f'zone_{zone}')
    os.makedirs(d)
    lines = ['npcs:', '']
    for eid, name, at in npcs:
        lines += [f'  {eid}:', f'    script: {name.replace(" ", "_")}', f"    display_name: '{name}'", f'    at: {at}', '']
    with open(os.path.join(d, 'npcs.yaml'), 'w') as fh:
        fh.write('\n'.join(lines))


class Captures(unittest.TestCase):
    def test_sample(self):
        c = positions.LiveCaptures([SAMPLE])
        p = c.lookup(HP1, ANY)
        self.assertEqual((p.x, p.y, p.z, p.map_id, p.tier), (-85.3, -66.25, 0.0, 0, 'own'))
        self.assertIsNone(c.lookup(Entity(230, 1, 1, 'x'), ANY))

    def test_newest_wins_and_fields_required(self):
        with tempfile.TemporaryDirectory() as t:
            with open(SAMPLE) as fh:
                base = json.load(fh)
            e = dict(base['entities'][0], x=1.0, captured_at='2027-01-01T00:00:00Z')
            write_json(os.path.join(t, 'b.json'), dict(base, entities=[e]))
            c = positions.LiveCaptures([SAMPLE, t])
            self.assertEqual(c.lookup(HP1, ANY).x, 1.0)
            del e['model']
            write_json(os.path.join(t, 'b.json'), dict(base, entities=[e]))
            with self.assertRaises(ValueError):
                positions.LiveCaptures([t])


class Lsb(unittest.TestCase):
    def test_join_by_name_then_rank(self):
        with tempfile.TemporaryDirectory() as t:
            # LSB ids lag the DAT by one; names agree
            fake_lsb(t, 256, [(17825973, 'Waypoint', [1, 2, 3]), (17825974, 'Waypoint', [4, 5, 6])])
            src = positions.LsbNpcs(t)
            dat = [Entity(256, 17825974, 182, 'Waypoint'), Entity(256, 17825975, 183, 'Waypoint')]
            p = src.lookup(dat[1], ANY, dat)
            self.assertEqual((p.x, p.y, p.z, p.tier), (4, 6, 5, 'fallback_2'))
            # rank beats a coincidental id match (DAT 17825974 is LSB's second Waypoint, not its 17825974)
            self.assertEqual(src.lookup(dat[0], ANY, dat).x, 1)
            # counts differ: only the exact id joins
            extra = dat + [Entity(256, 17825976, 184, 'Waypoint')]
            self.assertEqual(src.lookup(dat[0], ANY, extra).x, 4)
            self.assertIsNone(src.lookup(extra[1], ANY, extra))

    def test_filters(self):
        with tempfile.TemporaryDirectory() as t:
            fake_lsb(t, 230, [(17719431, 'Home Point #1', [1, 2, 3])])
            src = positions.LsbNpcs(t)
            self.assertIsNotNone(src.lookup(HP1, Matcher('dat_name', 'exact', 'x', lsb={'script': 'Home_Point_#1'})))
            self.assertIsNone(src.lookup(HP1, Matcher('dat_name', 'exact', 'x', lsb={'script': 'Other'})))

    def test_layer_order(self):
        with tempfile.TemporaryDirectory() as t:
            fake_lsb(t, 230, [(17719431, 'Home Point #1', [1, 2, 3])])
            layer = positions.PositionLayer([positions.LiveCaptures([SAMPLE]), positions.LsbNpcs(t)])
            self.assertEqual(layer.lookup(HP1, ANY).source, 'live_capture')
            self.assertEqual(positions.PositionLayer([positions.LsbNpcs(t)]).lookup(HP1, ANY).source, 'lsb_npc_at')


if __name__ == '__main__':
    unittest.main()
