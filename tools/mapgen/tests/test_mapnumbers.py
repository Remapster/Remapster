"""SPEC 51: the number of a map that players see, and the second line of an exit."""
import json
import os
import unittest

from tools.mapgen import compose, draw, mapnumbers as MN

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
ZONE = {'zone': 9, 'maps': [{'id': 1, 'visual_id': 11}, {'id': 2, 'visual_id': 12}, {'id': 3, 'remapster': 4}, {'id': 4, 'visual_id': 7, 'part_of': '9/1'}]}


def leads(line, to, x=0, zone=9, mid=0):
    return {'map': mid, 'x': x, 'y': 0, 'ref': f'{line}->{zone}/a', 'to': {'zone': zone, **({} if to is None else {'map': to})}}


def label(line, text='Tower', at=(0, 0), **more):
    return {'id': MN.EXIT + line, 'type': 'exit', 'anchor': {'map': list(at)}, 'label': {'text': text, **more}}


def lines(exits, labels, removed=()):
    got = MN.targets(0, exits, lambda z: ZONE if z == 9 else None)
    return {i[len(MN.EXIT):]: s for i, s in MN.second_lines(got, labels, removed).items()}


class Numbers(unittest.TestCase):
    def test_only_the_field_counts(self):
        self.assertEqual([MN.of(ZONE, i) for i in (1, 3, 4, 8)], [11, None, 11, None])       # 4 is drawn in 1
        self.assertIsNone(MN.of(None, 1))

    def test_a_line_where_exits_lead_to_different_maps(self):
        two = [label('z1'), label('z2')]
        self.assertEqual(lines([leads('z1', 1), leads('z2', 2)], two), {'z1': 'Map #11', 'z2': 'Map #12'})
        self.assertEqual(lines([leads('z1', 1), leads('z2', 1)], two), {})
        self.assertEqual(lines([leads('z1', 1), leads('z2', 4)], two), {})                   # one drawing
        self.assertEqual(lines([leads('z1', 1), leads('z2', None)], two), {})
        self.assertEqual(lines([leads('z1', 1), leads('z2', 3)], two), {})                   # 3 has no number
        self.assertEqual(lines([leads('z1', 1), leads('z2', 2, mid=5)], two), {})            # the exit of another map
        self.assertEqual(lines([leads('z1', 1), leads('z2', 2, zone=8)], two), {})

    def test_exits_that_share_a_name(self):
        exits = [leads('z1', 1), leads('z2', 2, 10), leads('z3', 1, 500)]
        self.assertEqual(lines(exits, [label('z1'), label('z3')]), {'z1': 'Map #11, #12', 'z3': 'Map #11'})      # z2 has no label
        self.assertEqual(lines(exits, [label('z1'), label('z3')], {MN.EXIT + 'z2'}), {'z1': 'Map #11', 'z3': 'Map #11'})
        arrow = label('z2', '', at=(90, 0))                                                  # an arrow alone, by its place on the map
        self.assertEqual(lines(exits, [label('z1'), arrow, label('z3', at=(100, 0))]), {'z1': 'Map #11', 'z3': 'Map #11, #12'})

    def test_one_place_of_several_zone_lines(self):
        both = {**leads('z1', 1), 'ref': 'z1->9/a, z4->9/b'}
        self.assertEqual(lines([both, leads('z2', 2)], [label('z1'), label('z4'), label('z2')]), {'z1': 'Map #11', 'z4': 'Map #11', 'z2': 'Map #12'})

    def test_the_towers_of_beaucedine(self):
        """The game's number of the map behind each tower, and what players see (Akaden, 2026-12-28)."""
        with open(os.path.join(REPO, 'zones', '111', MN.EXITS), encoding='utf-8') as fh:
            found = {e['ref'][:4]: e['to']['map'] for e in json.load(fh)['exits'] if e['to']['zone'] == 9}
        self.assertEqual(found, {'z33i': 12, 'z33c': 3, 'z33g': 8, 'z33e': 6, 'z338': 1, 'z33a': 2})
        self.assertEqual({line: n for ls, _, n, _ in MN.of_map('111/0', REPO) for line in ls},
                         {'z33i': 1, 'z33c': 8, 'z33g': 10, 'z33e': 6, 'z338': 11, 'z33a': 12})

    def test_the_zone_files(self):
        """A map of a zone with several has a number, but for the ships' lower decks, and no two of a zone have the same.
        No map has 0, also none that is not drawn (Akaden, 2026-12-29)."""
        without = set()
        for z in filter(str.isdigit, os.listdir(os.path.join(REPO, 'zones'))):
            doc = MN._read(os.path.join(REPO, 'zones', z, 'zone.json'))
            for m in (doc or {}).get('maps', []):
                self.assertGreater(m.get(MN.FIELD, 1), 0, f'{z}/{m["id"]}')
            maps = [m for m in (doc or {}).get('maps', []) if not any(m.get(k) for k in ('same_as', 'part_of', 'empty'))]
            if len(maps) < 2:
                continue
            ns = [m[MN.FIELD] for m in maps if MN.FIELD in m]
            self.assertEqual(len(ns), len(set(ns)), z)
            without |= {m['id'] for m in maps if MN.FIELD not in m}
            self.assertTrue(all(MN.FIELD in m for m in maps if MN.UNCERTAIN in m), z)
        self.assertLessEqual(without, {101})


class Drawn(unittest.TestCase):
    def test_the_line_is_never_kept(self):
        """An exit's old second line goes, the label given stays as it was, and other labels keep theirs."""
        old, shop = label('z1', sub='Map #3'), {'id': 'shop', 'label': {'text': 'Shop', 'sub': 'Goods'}}
        got = MN.with_lines('900/0', [old, shop], '/nowhere')
        self.assertEqual((got[0]['label'], old['label']['sub'], got[1]), ({'text': 'Tower'}, 'Map #3', shop))
        seeded, _ = compose.exit_labels({'labels': []}, {'exits': [old]})
        self.assertNotIn('sub', seeded['labels'][0]['label'])

    def test_its_look_is_the_tokens(self):
        tokens = compose.load_tokens(REPO)
        o = {**label('z1', 'Tower', at=(100, 100), sub='Map #3'), 'style': 'label.exit'}
        svg = draw.label_svg(o, {}, tokens, lambda z: '')
        look = tokens['labels']['exit']
        self.assertIn(f'style="font-size:{look["sub_size_px"] / 4:.2f}px;font-style:italic;font-weight:500;fill-opacity:{look["sub_opacity"]}">Map #3<', svg)


if __name__ == '__main__':
    unittest.main()
