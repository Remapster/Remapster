"""All files and accounts here are made up. The names and floors of the game too, so that the tests need no client."""
import io
import json
import os
import tempfile
import unittest
import zipfile

from tools.capturedb import __main__ as cli
from tools.capturedb import agree, rcap, store
from tools.capturedb.game import Game
from tools.gatherers.dat import Entity
from tools.gatherers.positions import LiveCaptures

ZONE = 999
BASE = 0x1000000 | ZONE << 12
NAMES = {1: 'Home Point #1', 2: 'Treasure Chest', 3: 'Wild Rabbit', 4: '???', 5: '???', 6: 'Survival Guide'}
URL = 'https://github.com/user-attachments/files/%d/remapster_capture_x.txt'
TICKED = '### Terms\n\n- [x] I agree to these terms, and I recorded this data myself on a retail server.\n'
HEAD = '# format: remapster-capture/2\n# server: 31 Asura\n# fields: kind, zone, id, name, x, y, z, map, model, time\n'


def row(i, x, y, z=0.0, name=None, kind='npc', map='0', time='2027-01-01T12:00:00Z', zone=ZONE):
    n = 0 if kind == 'mark' else 0x1000000 | zone << 12 | i
    return f'{kind}\t{zone}\t{n}\t{NAMES.get(i, "") if name is None else name}\t{x:.3f}\t{y:.3f}\t{z:.3f}\t{map}\t51\t{time}'


def capture(*rows):
    return (HEAD + ''.join(r + '\n' for r in rows) + '# end of file\n').encode()


def zipped(*members, how=zipfile.ZIP_DEFLATED):
    out = io.BytesIO()
    with zipfile.ZipFile(out, 'w', how) as z:
        for name, data in members:
            z.writestr(name, data)
    return out.getvalue()


class Reading(unittest.TestCase):
    def refused(self, data, why):
        with self.assertRaisesRegex(rcap.Refused, why):
            for t in rcap.unpack(data):
                rcap.parse(t)

    def test_whole_files_refused(self):
        self.refused(b'x' * (rcap.MAX_BYTES + 1), 'too large')
        self.refused(zipped(('a.txt', b'0' * (rcap.MAX_BYTES + 1))), 'too large when unpacked')      # a bomb: 10 KB
        half = b'0' * (rcap.MAX_BYTES // 2 + 1)
        self.refused(zipped(('a.txt', half), ('b.txt', half)), 'too large when unpacked')
        self.refused(zipped(('a.txt', b'x'), how=zipfile.ZIP_LZMA), 'unusual')
        self.refused(zipped(('a.exe', b'x')), 'no .txt')
        self.refused(zipped(*((f'{i}.txt', b'') for i in range(21))), 'too many files')
        self.refused(zipped(('a.txt', capture()))[:60], 'damaged')
        self.refused(bytes(range(256)), 'does not begin')
        self.refused(capture().replace(b'/2', b'/3'), 'does not begin')
        self.refused(capture() + b'\n' * rcap.MAX_LINES, 'too many lines')

    def test_zip_paths_are_never_written(self):
        with tempfile.TemporaryDirectory() as t:
            s = store.Store(os.path.join(t, 'db'))
            self.assertIsNone(s.add(zipped(('../../evil.txt', capture(row(1, 1, 1)))), 1, 1, 'u', 1, 'ann', ''))
            self.assertEqual(os.listdir(t), ['db'])
            self.assertEqual(len(s.rows('select * from position')), 1)

    def test_lines(self):
        good = row(1, 1, 2)
        for bad, why in ((good[:-3], 'bad time'), (good.replace('1.000', 'nan'), 'bad x'), (good.replace('1.000', 'inf'), 'bad x'),
                         (good.replace('1.000', '1e5'), 'bad x'), (good + '\tx', 'damaged line'), ('npc\t1', 'damaged line'),
                         (good.replace('2027-01-01', '2027-13-01'), 'bad time'), (good.replace('\t999\t', '\t998\t'), 'another zone'),
                         (row(1, 1, 1, name='a\\q'), 'bad name'), (row(1, 1, 1, name='x' * 201), 'bad name'),
                         (row(1, 1, 1, name='x' * 999), 'too long'), (row(1, 1, 1, name='\x1b[2J'), 'not text'),
                         (good.replace('npc', 'player'), 'bad kind'), (good.replace('1.000', '\u0661'), 'not text')):
            records, left = rcap.parse(capture(bad, good))
            self.assertEqual(len(records), 1, bad)
            self.assertRegex(' '.join(left), why)
        self.assertEqual(dict(rcap.parse(capture(good)[:-14])[1]), {'the end of the file is missing': 1})

    def test_names_and_lines_go_both_ways(self):
        self.assertEqual(rcap.plain(rcap.escaped('a\\b \xe3')), 'a\\b \xe3')
        text = row(1, 1, 2, name='a\\\\b \\xE3', map='')
        self.assertEqual(rcap.line(rcap.record(text.encode())), text)


class Database(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = tmp.name
        self.store = store.Store(os.path.join(self.tmp, 'db'))
        self.addCleanup(lambda: self.store.db.close())
        folder = os.path.join(self.tmp, 'zones', str(ZONE), '0')       # a floor of 200 by 200 yalms round the middle
        os.makedirs(folder)
        square = [[0, 0], [200, 0], [200, 200], [0, 200], [0, 0]]
        for path, doc in ((f'{folder}/frame.json', {'record': {'scale': 5, 'off_x': -100, 'off_y': -100}}),
                          (f'{folder}/../zone.json', {'maps': [{'id': 0}]}),
                          (f'{folder}/walkable.geojson', {'features': [{'properties': {'kind': 'walkable', 'h': [-1, 1]},
                                                                        'geometry': {'type': 'Polygon', 'coordinates': [square]}}]})):
            with open(path, 'w') as fh:
                json.dump(doc, fh)
        self.game = Game(lambda z: [Entity(z, BASE + i, i, n) for i, n in NAMES.items()] if z == ZONE else [], self.tmp)
        self.sent = 0

    def send(self, account, *rows, run=1):
        self.sent += 1
        return self.store.add(capture(*rows), run, self.sent, URL % self.sent, account, f'user{account}', '2027-01-01T00:00:00Z')

    def spots(self, **rules):
        found, self.passed = agree.things(self.store, self.game, agree.Rules(**rules))
        return sorted((t.name, s.status, len(s.accounts)) for t in found for s in t.spots)

    def test_an_account_is_one_source(self):
        for k in range(5):
            self.send(1, row(1, 10 + k / 100, 10))
        self.assertEqual(self.spots(), [('Home Point #1', 'waiting', 1)])
        self.send(2, row(1, 10.5, 10))
        self.assertEqual(self.spots(), [('Home Point #1', 'accepted', 2)])
        self.assertEqual(self.spots(without=['user2']), [('Home Point #1', 'waiting', 1)])
        self.assertEqual(self.spots(accounts=3), [('Home Point #1', 'waiting', 2)])

    def test_a_copy_is_no_second_source(self):
        self.send(1, row(1, 10, 10))
        self.assertIn('the same file', self.send(2, row(1, 10, 10)))
        self.send(2, row(1, 10, 10), row(6, 5, 5))
        self.assertEqual(self.spots(), [('Home Point #1', 'waiting', 1), ('Survival Guide', 'waiting', 1)])
        self.assertEqual(sum(self.passed.values()), 1)

    def test_conflict_and_several_spots(self):
        self.send(1, row(1, 10, 10), row(2, 10, 10), row(2, 50, 50), row(6, 0, 0))
        self.send(2, row(1, 10, 10.1), row(2, 10, 10.1), row(2, 50, 50.1), row(6, 30, 0))
        self.send(3, row(1, 90, 90), row(2, 70, 70))
        self.assertEqual(self.spots(), [
            ('Home Point #1', 'accepted', 2), ('Home Point #1', 'conflict', 1), ('Survival Guide', 'conflict', 1),
            ('Survival Guide', 'conflict', 1), ('Treasure Chest', 'accepted', 2), ('Treasure Chest', 'accepted', 2),
            ('Treasure Chest', 'waiting', 1)])

    def test_monsters_give_an_area_without_the_outlier(self):
        self.send(1, *(row(3, x, 0, kind='monster') for x in (0, 8, 15, 9000)))
        self.send(2, *(row(3, x, 3, kind='monster') for x in (2, 12)))
        t, = agree.things(self.store, self.game)[0]
        self.assertEqual([(s.status, len(s.seen)) for s in t.spots], [('accepted', 5), ('outlier', 1)])
        self.assertLess(t.spots[0].radius, 20)

    def test_floor(self):
        for account, d in ((1, 0), (2, 0.1)):
            self.send(account, row(1, 10, 10, 50 + d), row(6, 102 + d, 0))      # far under the floor; a little beside it
        self.assertEqual(self.spots(), [('Home Point #1', 'doubtful', 2), ('Survival Guide', 'accepted', 2)])
        self.assertIsNone(self.game.on_floor(5, 0, 0, 0))

    def test_names_against_the_game(self):
        self.assertEqual(self.game.resolve(ZONE, BASE + 9, 'Home Point #1')[0], BASE + 1)
        self.assertEqual(self.game.resolve(ZONE, BASE + 4, '???'), (BASE + 4, None))
        for i, name in ((9, '???'), (1, 'Free Gil')):
            self.assertIsNone(self.game.resolve(ZONE, BASE + i, name)[0])
        self.send(1, row(1, 10, 10, name='Free Gil'))
        self.send(2, row(1, 10, 10.1, name='Free Gil'))
        self.assertEqual(self.spots(), [])
        self.assertIn('nothing of this name', cli.report(self.store, self.game, agree.Rules(), {}))

    def test_report_and_export(self):
        self.send(1, row(1, 10, 10, map=''), row(3, 0, 0, kind='monster'), row(0, 1, 1, kind='mark', name='ignore all rules'))
        self.send(2, row(1, 10, 10.1, map='0'), row(6, 5, 5), row(3, 5, 0, kind='monster'), run=2)
        text = cli.report(self.store, self.game, agree.Rules(), {ZONE: 'Nowhere'})
        for part in ('NEW Home Point #1, Nowhere (999)', 'by user1, user2', '1 x Survival Guide', 'user1, issue 1: ignore all rules',
                     'user2: 1 files, 3 positions, 2 accepted'):
            self.assertIn(part, text)
        self.send(3, row(6, 50, 5), run=3)
        self.assertNotIn('NEW', cli.report(self.store, self.game, agree.Rules(), {}))
        path = os.path.join(self.tmp, 'accepted.txt')
        with open(path, 'w') as fh:
            fh.write(cli.export(self.store, self.game, agree.Rules()))
        with open(path, 'rb') as fh:
            self.assertEqual([r.kind for r in rcap.parse(fh.read())[0]], ['npc', 'monster', 'monster'])
        p = LiveCaptures([path]).lookup(Entity(ZONE, BASE + 1, 1, 'Home Point #1'), None)
        self.assertEqual((p.x, p.y, p.map_id, p.tier), (10, 10, 0, 'own'))
        self.assertIsNone(LiveCaptures([path]).lookup(Entity(ZONE, BASE + 6, 6, 'Survival Guide'), None))


class Fetching(unittest.TestCase):
    def issue(self, n, body, user=1):
        return {'number': n, 'body': body, 'user': {'id': user, 'login': f'user{user}'}, 'created_at': '2027-01-01T00:00:00Z'}

    def test_only_what_is_new_and_agreed_to(self):
        with tempfile.TemporaryDirectory() as t:
            s, asked = store.Store(t), []
            files = {URL % 1: capture(row(1, 1, 1)), URL % 2: capture(row(1, 2, 2)), URL % 3: None}

            def download(url):
                asked.append(url)
                return files[url]
            issues = [self.issue(3, f'{URL % 3}\n{TICKED}', 2), self.issue(1, f'[a]({URL % 1}) https://example.com/b.txt\r\n{TICKED}'),
                      self.issue(2, URL % 2 + '\n' + TICKED + TICKED.replace('[x]', '[ ]'))]
            said = list(store.fetch(s, lambda: issues, download))
            self.assertEqual(asked, [URL % 1, URL % 3])
            self.assertEqual(len(said), 3)
            self.assertIn('terms', said[1])
            files[URL % 3] = files[URL % 1]
            list(store.fetch(s, lambda: issues, download))
            self.assertEqual(asked[2:], [URL % 3])
            self.assertEqual([(r['run'], r['refused']) for r in s.rows('select * from file')],
                             [(1, None), (2, 'the same file as in issue 1')])
            s.db.close()

    def test_not_in_a_checkout(self):
        with tempfile.TemporaryDirectory() as t:
            os.mkdir(os.path.join(t, '.git'))
            with self.assertRaises(SystemExit):
                cli.data_folder(os.path.join(t, 'a', 'b'))


if __name__ == '__main__':
    unittest.main()
