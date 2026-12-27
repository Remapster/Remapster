"""The names of the maps and zones/<zone>/zone.json (zonefile.py), and what git keeps out of zones/."""
import collections
import glob
import json
import os
import subprocess
import tempfile
import unittest

from tools.mapgen import draw, zonefile as Z
from tools.mapgen.bundle import Bundle
from tools.mapgen.tests import REPO

Record = collections.namedtuple('Record', 'map_id file_id')


class Keys(unittest.TestCase):
    def test_the_game_s_number(self):
        for key in ('9/3', '9-3'):
            self.assertEqual(Z.resolve(key, REPO), (9, 3))
        self.assertEqual((Z.key_of('239', REPO), Z.key_of('239/0', REPO), Z.key_of('239_1', REPO)), ('239/0',) * 3)
        self.assertEqual(Bundle('9-3', REPO).map, '9/3')

    def test_remapsters_number_is_looked_up_and_said(self):
        self.assertEqual(Z.key_of('151_1', REPO), '151/1')
        self.assertEqual(Z.key_of('151_7', REPO), '151/15')
        said = []
        self.assertEqual(Z.told('9_3', REPO, said.append), '9/2')
        self.assertEqual(said, ["9_3 is Remapster's map 3: the game's map 9/2"])
        self.assertEqual((Z.told('9/2', REPO, said.append), len(said)), ('9/2', 1))

    def test_a_key_of_no_one_map(self):
        for key, why in (('238', r'2 maps: name one, 238/1 .*238/2'), ('9_16', r'shows 2 maps.*9/8.*9/9'),
                         ('9_2', 'the game has no map for it'), ('9_77', 'there is none'), ('x', 'map key'),
                         ('246/a', 'map key'), ('133', 'no map to draw.*the same as 275/1')):
            with self.assertRaisesRegex(Z.NoMap, why, msg=key):
                Z.resolve(key, REPO)
        with self.assertRaises(SystemExit):
            Z.told('238', REPO)

    def test_a_marked_map_is_not_the_zones(self):
        self.assertEqual(Z.key_of('50', REPO), '50/0')
        said = []
        self.assertEqual(Z.told('50/1', REPO, said.append), '50/1')       # still a map one can name
        self.assertEqual(said, ['50/1 is part of 50/0 (zone.json)'])

    def test_a_zone_with_no_zone_json(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual((Z.key_of('900', d), Z.key_of('900_1', d), Z.key_of('900/4', d)), ('900/0', '900/0', '900/4'))
            with self.assertRaises(Z.NoMap):
                Z.key_of('900_2', d)

    def test_the_addons_pictures_keep_remapsters_names(self):
        self.assertEqual([Z.data_name(k, REPO) for k in ('245', '151/1', '238/1', '9/2')], ['245', '151_1', '238_1', '9_3'])
        self.assertEqual([Z.data_name(k, REPO) for k in ('9/8', '9/16')], ['9-8', '9-16'])      # one picture for two; none

    def test_old_names(self):
        self.assertEqual([Z.old_id(*x, REPO) for x in ((239, 1), (238, 1), (151, 7), (9, 16), (9, 2))], [0, 1, 15, 8, None])


class Writing(unittest.TestCase):
    def test_links(self):
        rec = [Record(1, 10), Record(2, 20), Record(3, 30)]
        got = Z.links(rec, [{'id': 2}, {'dats': [{'dat': 'a/3.DAT'}]}, {'id': [2, 1]}, {}], {'a/3.DAT': 30})
        self.assertEqual(got, {2: (1, 'zone file id'), 3: (2, 'zone file dat path'), 1: (3, 'zone file id')})
        self.assertEqual(Z.links(rec[:1], [{}], {}), {1: (1, 'only record')})

    def test_what_people_wrote_stays(self):
        client = type('C', (), {'map_records': lambda s: {900: [Record(1, 1), Record(0, 2)]}, 'file_table': lambda s: {}})()
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(Z.write(client, [900], d), [Z.path(900, d)])
            doc = Z.load(900, d)
            self.assertEqual([m['id'] for m in doc['maps']], [0, 1])
            doc['maps'][0]['name'] = 'the yard'
            doc['maps'][1]['part_of'] = '900/0'
            doc['maps'].append({'id': 101, 'name': 'the boat'})
            doc['decks'] = [{'map': 101, 'x': [-10, 10], 'n': [-24, 21], 'h': [0, None]}]
            with open(Z.path(900, d), 'w', encoding='utf-8') as fh:
                fh.write(Z.text(doc))
            self.assertEqual(Z.write(client, [900], d), [])
            self.assertEqual(Z.load(900, d), doc)
            self.assertIs(doc['wade'], True)                                 # written once, by the number of maps
            Z.set_style('900', 'battlefield', 'city', False, repo=d)
            Z.set_style('900/101', 'world', repo=d)
            self.assertEqual(Z.write(client, [900], d), [])
            self.assertEqual([Z.style_of(k, d)[:2] for k in ('900/1', '900/101')], [('battlefield', 'city'), ('world', 'world')])

    def test_every_zone_has_a_type(self):
        for p in glob.glob(os.path.join(REPO, 'zones', '*', 'zone.json')):
            doc = Z.load(int(p.split(os.sep)[-2]), REPO)
            for x in (doc, *doc['maps']):
                if x is doc or 'type' in x:
                    self.assertIn(x.get('type'), Z.TYPES, p)
                    self.assertEqual(x.get('type') == Z.BATTLEFIELD, 'look' in x, p)
                    self.assertIn(x.get('look', 'city'), Z.LOOKS, p)
            self.assertIsInstance(doc.get('wade'), bool, p)

    def test_the_committed_ones(self):
        """Every zone.json is as it is written, each map once, and every mark names a map there is."""
        docs = {}
        for p in glob.glob(os.path.join(REPO, 'zones', '*', Z.FILE)):
            with open(p, encoding='utf-8') as fh:
                text = fh.read()
            doc = docs[int(os.path.basename(os.path.dirname(p)))] = json.loads(text)
            self.assertEqual(text, Z.text(doc), p)
        for zone, doc in docs.items():
            ids = [m['id'] for m in doc['maps']]
            self.assertEqual((doc['zone'], len(set(ids))), (zone, len(ids)))
            for to in [m[k] for m in doc['maps'] for k in ('same_as', 'part_of') if m.get(k)]:
                other, mid = map(int, to.split('/'))
                self.assertIn(mid, [m['id'] for m in Z.to_draw(docs[other])], f'{zone}: {to}')
        for p in glob.glob(os.path.join(REPO, 'zones', '*', '*', 'frame.json')):
            zone, mid = p.split(os.sep)[-3:-1]
            with open(p, encoding='utf-8') as fh:
                frame = json.load(fh)
            m = next(m for m in docs[int(zone)]['maps'] if m['id'] == int(mid))
            self.assertEqual((frame['map'], frame['map_id'], frame['remapster_map']), (f'{zone}/{mid}', int(mid), m['remapster']))


class Wobble(unittest.TestCase):
    def test_the_seed_is_the_one_the_finished_maps_were_drawn_with(self):
        self.assertEqual(draw.wobble_seed({'zone': 238, 'map_id': 1, 'remapster_map': 1}, 'a'), '23801:a')
        self.assertEqual(draw.wobble_seed({'zone': 9, 'map_id': 10, 'remapster_map': None}, 'a'), '9/10:a')


class Ignored(unittest.TestCase):
    """Nothing of the game's own data gets into git from zones/."""

    GAME = ('texturemap.L0.webp', 'texturemap.full.0_1.webp', 'texturemap.L0.json', 'gamemap.webp', 'gamemap.json', 'map.png',
            'extract/texturemap.street.webp', 'extract/walls.svg', 'extract/floor.geojson', 'extract/water.webp',
            'geometry.json', 'geometry/kept.npz', 'collision.npz', 'scene.pkl', 'passages.json', 'nav/main.spans.npz',
            'nav/reach.json', 'render/R0_L0.png', 'render/cut_L0.npy', 'heights/L0.npy', 'ref/art.png', 'ref/game.png',
            'water.webp', 'walls.svg', 'views/a.webp', 'agent-in/texturemap.L0.webp', 'made/refs.json', '1.DAT', '1.dat',
            'renders/texturemap.webp', 'renders/a.webp', 'renders/map.png', 'renders/sub/map.webp', 'extract/renders/map.webp')

    def ignored(self, paths):
        r = subprocess.run(['git', 'check-ignore', '--no-index', '--stdin'], cwd=REPO,
                           input='\n'.join(paths).encode(), capture_output=True)            # bytes: \n stays \n on Windows
        return set(r.stdout.decode().split('\n')) - {''}

    def test_game_data(self):
        paths = [f'zones/{at}/{name}' for at in ('239/0', '9/12', '9/101') for name in self.GAME]
        self.assertEqual(set(paths) - self.ignored(paths), set())

    def test_nothing_committed_is_ignored(self):
        got = subprocess.run(['git', 'ls-files', 'zones', 'assets/examples/gallery'], cwd=REPO, capture_output=True, text=True)
        paths = got.stdout.split('\n')[:-1]
        self.assertGreater(len(paths), 200)
        self.assertEqual(self.ignored(paths), set())
        own = [f'zones/9/3/{n}' for n in ('frame.json', 'heightmap.L0.webp', 'heightmap.L0.json', 'walkable.geojson',
                                          'drawing.svg', 'decor.svg', 'map.svg', 'trim.json', 'reports/surveyor.md', 'renders/map.webp', 'settings.json', 'ornaments.json')]
        self.assertEqual(self.ignored([*own, 'zones/9/zone.json']), set())
