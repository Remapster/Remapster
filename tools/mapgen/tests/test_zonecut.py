"""The cut of a zone into its maps (zonecut.py): the rules on small made-up zones, and the files `ensure` keeps."""
import json
import os
import tempfile
import threading
import unittest
from types import SimpleNamespace
from unittest import mock

import numpy as np

from tools.mapgen import frame as F, geopatch as G, made, notes, zonecut as Z, zonefile
from tools.mapgen.bundle import Bundle
from tools.mapgen.mmb import Placed
from tools.mapgen.tests.soup import HAVE_RECAST


def quad(x, n, h, w=2.0, d=None, down=False):
    """Two triangles of a flat square, w by d yalms round (x, n) at height h. The game's visible meshes wind the other way
    round than its collision does, so there a floor is `down`."""
    a, b = w / 2, (d or w) / 2
    p = np.array([(x - a, n - b, h), (x + a, n - b, h), (x + a, n + b, h), (x - a, n + b, h)], float)
    t = p[[[0, 1, 2], [0, 2, 3]]]
    return t[:, ::-1] if down else t


class Made:
    """A zone put together by hand."""

    def __init__(self, ids):
        self.ids, self.c, self.v = ids, [], []

    def floor(self, number, x, n, h=0.0, w=2.0, room=0, d=None):
        self.c.append((quad(x, n, h, w, d), {'src': 0, 'tf': len(self.c), 'number': number, 'room': room,
                                             'm': self.at(x, n, h), 'hash': f'c{len(self.c)}'}))
        return len(self.c) - 1

    def mesh(self, x, n, h=0.0, w=2.0, room=0, down=False, as_=None):
        self.v.append((quad(x, n, h, w, down=not down), {'src': 0, 'index': len(self.v), 'name': f'mesh{len(self.v)}', 'room': room,
                                                     'm': self.at(x, n, h) if as_ is None else self.c[as_][1]['m'],
                                                     'hash': f'v{len(self.v)}'}))
        return len(self.v) - 1

    @staticmethod
    def at(x, n, h):
        m = np.eye(4)
        m[3, :3] = x, -h, n
        return m

    def zone(self, ours=(), partial=()):
        t = np.concatenate([c[0] for c in self.c])
        k = len(t)
        own = np.repeat(np.arange(len(self.c)), 2)
        tris = {'a': t[:, 0], 'b': t[:, 1], 'c': t[:, 2], 'normal': np.tile([0., 0., 1.], (k, 1)), 'wall': np.zeros(k, bool),
                'terrain': np.zeros(k, np.int8), 'map_id': np.array([self.c[i][1]['number'] for i in own], np.int8),
                'roofed': np.zeros(k, bool), 'source': np.zeros(k, np.int32), 'pairs': len(self.c)}
        return Z.Zone(self.ids, tris, own, [c[1] for c in self.c], [v[1] for v in self.v],
                      np.concatenate([v[0] for v in self.v]).astype(np.float32) if self.v else np.zeros((0, 3, 3), np.float32),
                      np.repeat(np.arange(len(self.v)), 2), ours, partial)


def grid(z):
    """The walkable floor without Recast: a cell every half yalm on each floor object, no links."""
    x, num = [], []
    for i in range(z.M):
        g = np.stack(np.meshgrid(np.arange(z.clo[i, 0] + .25, z.chi[i, 0], .5), np.arange(z.clo[i, 1] + .25, z.chi[i, 1], .5)),
                     -1).reshape(-1, 2)
        x.append(np.c_[g, np.full(len(g), z.clo[i, 2])])
        num.append(np.full(len(g), z.num[i]))
    z.wx, z.wnum = np.concatenate(x).astype(np.float32), np.concatenate(num)


def cut(m):
    z = m.zone()
    return z, Z.cut(z, lambda: grid(z))


class Rules(unittest.TestCase):
    def test_number_and_strays(self):
        m = Made([1, 2])
        a, b = m.floor(1, 0, 0, room=7), m.floor(2, 50, 0, room=8)
        lone, lost = m.floor(0, 0, 3, room=7), m.floor(0, 200, 0)
        lift = [m.floor(0, 100 + 2 * k, 0, room=8) for k in range(5)]        # five in a row, in a room of map 2
        z, c = cut(m)
        self.assertEqual([c.cmap[i] for i in (a, b, lone, lost)], [1, 2, 1, 0])
        self.assertEqual(c.cstep[lone], 11)
        self.assertEqual({int(c.cmap[i]) for i in lift}, {0})                # more than four: floor of no map
        self.assertEqual(c.group[lift[0]], 5)

    def test_same_place_then_room(self):
        m = Made([1, 2])
        m.floor(1, 0, 0, room=7)
        two = m.floor(2, 50, 0, room=8)
        placed, roomed = m.mesh(0, 0, room=7, as_=two), m.mesh(54, 0, room=7)
        _, c = cut(m)
        self.assertEqual((c.vmap[placed], c.vstep[placed]), (2, 2))          # its room says 1, its place 2
        self.assertEqual((c.vmap[roomed], c.vstep[roomed]), (1, 3))

    def test_nearest_floor_with_height(self):
        m = Made([1, 2])
        m.floor(1, 0, 0, 0, 20)
        m.floor(2, 0, 0, 10, 20)
        low, high, far = m.mesh(0, 0, 1), m.mesh(3, 0, 8), m.mesh(60, 0, 0)
        z, c = cut(m)
        self.assertEqual([int(c.vmap[i]) for i in (low, high, far)], [1, 2, 0])
        self.assertEqual(c.vstep[far], 0)
        self.assertIn('no walkable floor', c.why[far])
        self.assertEqual(Z.doubtful(z, c)[0], ('no step placed it', far))

    def test_a_ceiling_goes_to_the_floor_below(self):
        m = Made([1, 2])
        m.floor(1, 0, 0, 0, 20)
        m.floor(2, 0, 0, 10, 20)
        roof = m.mesh(0, 0, 9, 8, down=True)
        _, c = cut(m)
        self.assertEqual(c.vmap[roof], 1)
        self.assertIn('ceiling', c.why[roof])

    def test_floor_of_no_map_counts_and_a_stray_does_not(self):
        m = Made([1, 2])
        m.floor(1, 0, 0, 0, 10)
        m.floor(2, 90, 0, 0, 10)
        for k in range(5):
            m.floor(0, 40 + 2 * k, 0)
        m.floor(0, 0, 14)                                                    # a stray without a room
        by_lift, by_stray = m.mesh(44, 0, 1), m.mesh(0, 12, 1)
        _, c = cut(m)
        self.assertEqual((c.vmap[by_lift], c.vstep[by_lift]), (0, 4))
        self.assertEqual((c.vmap[by_stray], c.vstep[by_stray]), (1, 4))

    def test_one_map_has_everything(self):
        m = Made([0])
        m.floor(0, 0, 0)
        hill = m.mesh(500, 0)
        z = m.zone()
        c = Z.cut(z, lambda: self.fail('no bake is needed'))
        self.assertEqual((c.vmap[hill], c.whole()), (0, 0))

    def test_no_map_beside_a_real_map_0(self):
        m = Made([0])
        m.floor(0, 0, 0, 0, 10)
        other = [m.floor(3, 60 + 2 * k, 0) for k in range(5)]
        near, beside, hill = m.mesh(0, 0, 1), m.mesh(64, 0, 1), m.mesh(500, 0)
        _, c = cut(m)
        self.assertEqual({int(c.cmap[i]) for i in other}, {Z.NONE})
        self.assertEqual([int(c.vmap[i]) for i in (near, beside, hill)], [0, Z.NONE, 0])     # far scenery: the one map's
        self.assertIsNone(c.whole())

    def test_listed_far_from_the_rest(self):
        m = Made([1, 2])
        one = m.floor(1, 0, 0, room=7)
        m.floor(2, 30, 0, room=8)
        for k in range(30):
            m.mesh(k % 5, k // 5, room=7)
        away = m.mesh(100, 0, room=7)
        z, c = cut(m)
        self.assertEqual([i for why, i in Z.doubtful(z, c) if 'from the rest' in why], [away])
        self.assertEqual(c.cmap[one], 1)

    @unittest.skipUnless(HAVE_RECAST, 'Recast not built')
    def test_bake_and_connections(self):
        m = Made([1, 2])
        m.floor(1, 0, 0, 0, 10)
        m.floor(2, 10, 0, 0, 10)
        z = m.zone()
        with tempfile.TemporaryDirectory() as d:
            Z.walk(z, d)
            self.assertEqual(os.listdir(d), [])
        self.assertEqual(set(z.wnum.tolist()), {1, 2})
        record = SimpleNamespace(off_x=0, off_y=0, scale=5)
        got = Z.connections(z, {1: record, 2: record}, [])
        self.assertEqual([(c['maps'], c['kind']) for c in got], [([1, 2], 'floor')])
        self.assertAlmostEqual(got[0]['at'][0], 5, delta=.5)
        self.assertGreater(got[0]['width'], 7)
        self.assertEqual(got[0]['px']['1'][0], round(4 * got[0]['at'][0]))


class Client:
    tables_date = '2026-01-01'

    def __init__(self, root, ids=(1, 2)):
        self.root, self.ids = root, ids
        with open(os.path.join(root, 'zone.DAT'), 'wb') as fh:
            fh.write(b'zone')

    def rid_boxes(self, zone):
        return []

    def path(self, fid):
        return os.path.join(self.root, 'zone.DAT')

    def map_records(self):
        return {9: [SimpleNamespace(map_id=i, scale=5, off_x=0, off_y=0) for i in self.ids]}


class Files(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = tmp.name
        os.makedirs(os.path.join(self.repo, 'zones', '9'))
        with open(os.path.join(self.repo, 'zones', '9', 'zone.json'), 'w') as fh:
            json.dump({'zone': 9, 'maps': [{'id': 1}, {'id': 2}]}, fh)
        self.client, self.reads = Client(self.repo), 0
        self.m = Made([1, 2])
        self.m.floor(1, 0, 0, room=7)
        self.m.floor(2, 50, 0, room=8)
        self.m.mesh(0, 0, room=7)
        self.m.mesh(50, 0, room=8)
        for p in (mock.patch.object(Z, 'read', self.read), mock.patch.object(Z, 'walk', lambda z, *a, **k: grid(z))):
            p.start()
            self.addCleanup(p.stop)

    def read(self, client, zone, ids, subs, ours, partial):
        self.reads += 1
        z = self.m.zone(sorted(ours), partial)
        placed = [Placed(z.vtri[z.vown == i].reshape(-1, 3), None, None, np.arange(6).reshape(2, 3), 't', False, 'm', 0, False, i)
                  for i in range(z.N)]
        return z, placed, {'t': None}

    def bundle(self, m='9/1'):
        b = Bundle(m, self.repo)
        cut = Z.part(b, self.client)
        b.write_json({'map': b.map, 'zone': 9, 'client': {'tables_date': '2026-01-01'},
                      'cut': {k: cut[k] for k in ('version', 'patch', 'input', 'whole')}}, 'frame.json')
        return b

    def test_made_once_and_again_when_the_game_changes(self):
        runs = [threading.Thread(target=Z.ensure, args=(9, self.client, self.repo)) for _ in range(4)]
        [t.start() for t in runs]
        [t.join() for t in runs]
        self.assertEqual(self.reads, 1)
        with open(self.client.path(0), 'wb') as fh:
            fh.write(b'zone, newer')
        Z.ensure(9, self.client, self.repo)
        self.assertEqual(self.reads, 2)
        os.remove(os.path.join(Z.folder(9, self.repo), '2', 'cut.json'))     # a lost file only costs the time
        Z.ensure(9, self.client, self.repo)
        self.assertEqual(self.reads, 3)
        self.assertFalse([n for n in os.listdir(Z.folder(9, self.repo)) if 'tmp' in n])

    def test_a_stray_in_a_zone_with_one_map_stays_no_floor(self):
        self.m, self.client = Made([0]), Client(self.repo, (0,))
        self.m.floor(0, 0, 0, room=7)
        self.m.floor(1, 5, 0, room=7)
        self.m.mesh(0, 0, room=7)
        doc = Z.ensure(9, self.client, self.repo)
        self.assertTrue(doc['maps']['0']['whole'])
        b = Bundle('9/0', self.repo)
        self.assertEqual(Z.collision(b, self.client)['map_id'].tolist(), [0, 0, 1, 1])

    def test_a_map_that_is_part_of_another_shows_there_too(self):
        with open(os.path.join(self.repo, 'zones', '9', 'zone.json'), 'w') as fh:
            json.dump({'zone': 9, 'maps': [{'id': 1}, {'id': 2, 'part_of': '9/1'}]}, fh)
        self.m.mesh(900, 0)                                                  # far scenery: the zone has one map to draw
        one, two = (Z.part(Bundle(m, self.repo), self.client) for m in ('9/1', '9/2'))
        self.assertEqual([one['visible'], one['whole'], two['visible'], two['whole']], [['0:0', '0:1', '0:2'], True, ['0:1'], False])
        self.assertEqual(sorted(set(Z.collision(self.bundle(), self.client)['map_id'].tolist())), [1, 2])

    def test_each_map_gets_its_own_and_can_ask_for_the_others(self):
        b = self.bundle()
        ids = lambda of=None: [p.placement for p in Z.scene(b, self.client, of)[0]]
        self.assertEqual([ids(), ids(2), ids(0), ids('zone')], [[0], [1], [], [0, 1]])
        self.assertEqual(sorted(set(Z.collision(b, self.client)['map_id'].tolist())), [1, 2])      # all of it blocks the way
        with self.assertRaises(SystemExit):
            ids(5)
        b.write_json({'map': '9/1'}, 'frame.json')                           # from before the cut: as it was
        self.assertEqual(ids(), [0, 1])

    def test_a_map_is_stale_by_its_input_alone(self):
        import shutil
        b = self.bundle()
        self.assertEqual(notes.stale_data(b, self.client), 'up to date')
        shutil.rmtree(Z.folder(9, self.repo))
        self.assertEqual(notes.stale_data(b, self.client), 'up to date')
        with mock.patch.object(made, 'data_late', return_value=['changed walkable.py']):
            self.assertEqual(notes.stale_data(b, self.client), 'stale (the code that makes it changed since: walkable.py)')
        self.client.tables_date = '2026-02-02'
        self.assertIn('its geometry did not', notes.stale_data(b, self.client))
        shutil.rmtree(Z.folder(9, self.repo))
        self.m.v[0][1]['hash'] = 'moved'
        self.assertTrue(notes.stale_data(b, self.client).startswith('stale'))
        self.assertIn('its geometry did not', notes.stale_data(self.bundle('9/2'), self.client))

    def test_the_cut_in_frame_json_is_no_change_for_a_role(self):
        b = self.bundle()
        with_cut = notes.blobs(b, ['frame.json'])
        frame = b.frame()
        self.assertEqual(made._inputs(b, 'extract')['cut'], frame.pop('cut')['input'])
        b.write_json(frame, 'frame.json')
        self.assertEqual(notes.blobs(b, ['frame.json']), with_cut)

    def cut_cmd(self, *argv):
        import contextlib, io
        with contextlib.redirect_stdout(io.StringIO()) as out:
            G.main(9, list(argv), self.client, self.repo)
        return out.getvalue()

    def test_moves(self):
        hashes = [f'{k:016x}' for k in range(4)]
        for (_, o), h in zip(self.m.c + self.m.v, hashes):
            o['hash'] = h
        b = self.bundle()
        self.cut_cmd('move', '0:1', '--to', '1', '--by', 'me', '--why', 'a test')            # the visible one of map 2
        self.assertEqual(Z.part(b, self.client)['visible'], ['0:0', '0:1'])
        self.assertTrue(notes.stale_data(b, self.client).startswith('stale'))
        self.cut_cmd('move', hashes[1], '--to', '1', '--by', 'me', '--why', 'its floor')     # and its floor
        self.assertEqual(set(Z.collision(b, self.client)['map_id'].tolist()), {1})
        with open(G.path(9, self.repo)) as fh:
            rows = [x for x in fh.read().splitlines() if '"hash"' in x]
        self.assertEqual([h for x in rows for h in hashes if h in x], [hashes[1], hashes[3]])    # sorted, one a line
        self.m.v[1][1]['hash'] = 'f' * 16                                    # the game changed it
        doc = Z.ensure(9, self.client, self.repo, force=True)
        self.assertEqual([(m['hash'], m['left']) for m in doc['moves_left']], [(hashes[3], 'the game has no such object any more')])
        self.assertIn('not applied', Z.report(doc))
        self.assertEqual(Z.part(b, self.client)['collision'], 2)             # the rest applies
        self.cut_cmd('unmove', hashes[1], hashes[3])
        self.assertFalse(os.path.exists(G.path(9, self.repo)))
        self.assertEqual(Z.part(b, self.client)['collision'], 1)
        with self.assertRaises(SystemExit):
            self.cut_cmd('move', hashes[0], '--to', '7', '--by', 'me', '--why', 'no such map')

    def test_the_command_line(self):
        with mock.patch('tools.gatherers.dat.Client'), mock.patch.object(Z, 'ensure') as ensure, mock.patch.object(G, 'main') as patch, \
                mock.patch.object(Z, 'report', return_value=''), mock.patch('builtins.print'):
            Z.main(['9', '--force'])
            self.assertEqual((ensure.call_args.args[0], ensure.call_args.kwargs), (9, {'force': True}))
            Z.main(['9', 'move', '0:1', '--to', '3'])
            self.assertEqual(patch.call_args.args[:2], (9, ['move', '0:1', '--to', '3']))

    def test_a_map_of_our_own(self):
        hashes = [f'{k:016x}' for k in range(4)]
        for (_, o), h in zip(self.m.c + self.m.v, hashes):
            o['hash'] = h
        self.cut_cmd('map', '101', '--name', 'Lift', '--scale', '5', '--off', '-256', '-256', '--box', '45', '55', '-5', '5', '-5', '5')
        self.assertEqual(Z.part(self.bundle('9/101'), self.client)['visible'], ['0:1'])
        self.assertEqual(Z.part(self.bundle('9/2'), self.client)['visible'], [])
        self.assertEqual(F.find_record(self.client, 9, 101, self.repo).off_x, -256)
        self.assertEqual([m['name'] for m in zonefile.load(9, self.repo)['maps'] if m['id'] == 101], ['Lift'])
        self.cut_cmd('move', hashes[3], '--to', '2', '--by', 'me', '--why', 'a move wins over a box')
        self.assertEqual(Z.part(self.bundle('9/2'), self.client)['visible'], ['0:1'])
        self.cut_cmd('unmap', '101')
        self.assertEqual([m['id'] for m in zonefile.load(9, self.repo)['maps']], [1, 2])
        with self.assertRaises(SystemExit):
            self.cut_cmd('map', '40', '--scale', '5', '--off', '0', '0')


if __name__ == '__main__':
    unittest.main()
