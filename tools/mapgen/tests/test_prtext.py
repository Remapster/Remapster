"""The text of a pull request (prtext.py): the pictures and their links, the time, and what goes first when it is long."""
import json
import os
import subprocess
import tempfile
import unittest
from unittest import mock

from tools.mapgen import findings as F, prtext as T, session as SN, zonerun as ZR
from tools.mapgen.bundle import Bundle

ME = {'GIT_AUTHOR_NAME': 'a', 'GIT_AUTHOR_EMAIL': 'a@example.org', 'GIT_COMMITTER_NAME': 'a',
      'GIT_COMMITTER_EMAIL': 'a@example.org'}


def at(minute):
    return f'2026-12-22T{10 + minute // 60}:{minute % 60:02d}:00'


def step(name, start, minutes, **kw):
    return {'step': name, 'start': at(start), 's': minutes * 60.0, **kw}


def session(start, minutes, usd, k=1, **kw):
    return {'round': k, 'start': at(start), 'launched_at': at(start), 'wall_s': minutes * 60.0, 'cost_usd': usd, **kw}


class Repo(unittest.TestCase):
    """Zone 900 with maps in a repository whose origin/master has them all."""
    IDS = (1, 2, 3)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = tmp.name
        with open(os.path.join(self.root, 'local.settings.json'), 'w') as fh:
            json.dump({'workDir': os.path.join(self.root, 'build')}, fh)
        os.makedirs(os.path.join(self.root, 'zones', '900'))
        with open(os.path.join(self.root, 'zones', '900', 'zone.json'), 'w') as fh:
            json.dump({'format': 'remapster-zone/1', 'zone': 900, 'name': 'Test Zone', 'maps': [
                {'id': i, 'name': f'Floor {i}', 'remapster': i, 'image': None} for i in self.IDS]}, fh)
        self.git('init', '-q')
        for i in self.IDS:
            self.map(i, 'old')
        self.commit('start')
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')
        for p in (mock.patch.object(Bundle, 'frame', lambda b: {'zone': 900, 'map': b.map}),
                  mock.patch('tools.mapgen.brief.zone_title', return_value='Test Zone')):
            p.start()
            self.addCleanup(p.stop)

    def git(self, *args):
        return subprocess.run(['git', '-C', self.root, *args], capture_output=True, text=True, check=True,
                              env={**os.environ, **ME}).stdout.strip()

    def commit(self, what):
        self.git('add', '-A', '--', 'zones')
        self.git('commit', '-q', '-m', what)
        return self.git('rev-parse', 'HEAD')

    def b(self, i):
        return Bundle(f'900/{i}', self.root)

    def map(self, i, text, picture=True):
        os.makedirs(os.path.join(self.b(i).zone, 'renders'), exist_ok=True)
        for name in ['map.svg'] + ['renders/map.webp'] * picture:
            with open(os.path.join(self.b(i).zone, name), 'w') as fh:
                fh.write(f'{name} {text}')

    def ran(self, i, **kw):
        SN.save(self.b(i), {**SN.load(self.b(i)), 'state': 'ended', 'end': {'at': at(60), 'how': 'review 1: no open med+'},
                            'roles': {'surveyor': {'session': 'secret-id', 'runs': [session(1, 5, 1.5)]}},
                            'steps': [step('data', 0, 1), step('picture', 6, 0, ok=True)], **kw})

    def find(self, i, *severities, title='a wall is missing'):
        doc = F.new(f'900/{i}')
        F.merge_delta(doc, {'format': F.DELTA_FORMAT, 'summary': 's', 'changes': [], 'new': [
            {'agent': 'cartographer', 'cell': f'{"ABCDEFGHIJKLMNO"[k % 15]}-{k // 15 + 1}', 'severity': s, 'category': 'missing',
             'title': title, 'text': f'{title} {k}'} for k, s in enumerate(severities)]}, 1, 1)
        F.save(self.b(i), doc)

    def body(self, i=1):
        with open(T.write_map(self.b(i)), encoding='utf-8') as fh:
            return fh.read()

    def zone(self, **state):
        z = ZR.ZoneBundle('900', self.root)
        maps = ZR.maps_of('900', self.root)
        state = {'maps': {b.map: {'state': 'finished', 'why': None} for b in maps}, **state}
        with open(T.write_zone(z, maps, state), encoding='utf-8') as fh:
            return fh.read()


class Pictures(Repo):
    def test_the_link_is_the_commit_that_made_the_picture(self):
        self.ran(1)
        self.map(1, 'new')
        c = self.commit('picture')
        want = f'![Test Zone (900/1)](../blob/{c}/zones/900/1/renders/map.webp?raw=true)'
        self.assertIn(want, self.body())
        with open(os.path.join(self.b(1).zone, 'note.md'), 'w') as fh:
            fh.write('x')
        self.commit('a later one')
        self.assertIn(want, self.body())

    def test_after_the_merge_it_is_the_same(self):
        self.ran(1, base=self.git('rev-parse', 'HEAD'))
        self.map(1, 'new')
        self.commit('picture')
        before = self.body()
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')
        self.assertEqual(self.body(), before)

    def test_no_picture(self):
        self.ran(1)
        self.assertIn('The map did not change.', self.body())
        self.map(1, 'new', picture=False)
        self.commit('x')
        self.assertIn('It looks the same as before.', self.body())
        self.ran(1, steps=[step('picture', 6, 0, ok=False)])                 # the old one is there still
        self.assertIn('No picture: it could not be made.', self.body())
        self.assertNotIn('![', self.body())
        self.ran(1, state='review')
        self.assertIn('No picture: the map is not finished.', self.body())

    def test_a_zone_shows_the_maps_that_changed(self):
        for i in self.IDS:
            self.ran(i)
        self.map(2, 'new')
        self.commit('picture')
        self.find(3, 'low')
        body = self.zone()
        self.assertEqual(body.count('!['), 1)
        self.assertIn('### 900/2 (Floor 2)\n\n![Test Zone, 900/2 (Floor 2)](../blob/', body)
        self.assertIn('### Not changed\n\n900/1 (Floor 1); 900/3 (Floor 3), 1 open.', body)


class Times(Repo):
    def test_waiting_and_what_the_locks_took(self):
        """Work 0 to 1, 3 to 13 with a lock's 2 minutes in it, 20 to 25; the run had ended at 13."""
        self.ran(1, roles={'surveyor': {'runs': [session(3, 5, 1.5), session(20, 5, 0.5, k=2)]}},
                 steps=[step('data', 0, 1), step('agent-out', 8, 5, role='surveyor'), step('lock wait', 9, 2)], ends=[at(13), at(25)])
        t = T.times([self.b(1)], ends=T.ended(SN.load(self.b(1))))
        self.assertEqual((t.total / 60, t.idle / 60, t.waiting / 60, t.cost), (25, 7, 4, 2))
        self.assertEqual({k: (n, s / 60, usd) for k, (n, s, usd) in t.phases.items()}, {'setup': (0, 1, 0), 'surveyor': (2, 13, 2)})
        body = self.body()
        self.assertIn('| Surveyor | 2 | 13.0 | 2.00 |', body)
        self.assertIn('**25 min**, of it waiting 4 min and 7 min after it had ended, before it went on. Total cost: **$2.00**.', body)

    def test_the_maps_of_a_zone_work_side_by_side(self):
        for i in self.IDS:
            self.ran(i)
        body = self.zone(cut={'at': at(0), 's': 60.0, 'ok': True})
        self.assertIn('| Setup |  | 4.0 |  |', body)
        self.assertIn('Total from start to end: **6 min**, of it waiting 0 min. Total cost: **$4.50**.', body)

    def test_a_run_that_did_nothing(self):
        self.assertIsNone(T.times([self.b(1)]))


class Sections(Repo):
    def test_what_is_in_and_what_is_out(self):
        self.find(1, 'low', 'med')
        self.ran(1, decisions=[{'at': at(3), 'by': 'Bev', 'what': 'left the pier out', 'why': 'no floor'}],
                 caps=[{'n': 5, 'by': 'Bev', 'at': '2026-12-22'}], warnings=[{'at': at(1), 'what': 'the session other-id is gone'}])
        body = self.body()
        self.assertIn('Of 2 findings in this run: 2 open.', body)
        self.assertLess(body.index('**F002** (med, cartographer, B-1): a wall is missing'), body.index('**F001** (low'))
        self.assertIn('- left the pier out (no floor) Bev, 2026-12-22', body)
        self.assertIn('set to 5, by Bev', body)
        for out in ('secret-id', 'other-id', 'Cells', 'mg commit', '### Failures', '### History', 'tracing'):
            self.assertNotIn(out, body)

    def test_failures_and_history_have_their_places(self):
        self.ran(1)
        with mock.patch.object(T, 'failures', return_value=['- it crashed']), \
                mock.patch.object(T, 'history', return_value=['- surveyor: cut the roofs']):
            for body, head in ((self.body(), '### {}'), (self.zone(), '**{}**')):
                self.assertIn(f'{head.format("Failures")}\n\n- it crashed', body)
                self.assertIn(f'{head.format("History")}\n\n- surveyor: cut the roofs', body)


class Length(Repo):
    IDS = tuple(range(1, 17))

    def test_sixteen_long_maps_keep_every_picture(self):
        for i in self.IDS:
            self.ran(i, decisions=[{'at': at(3), 'by': 'Bev', 'what': f'decision {i} ' + 'x' * 1500, 'why': 'y'}])
            self.map(i, 'new')
            self.find(i, *['med'] * 5, *['low'] * 40, title='a long title ' + 'z' * 60)
        self.commit('pictures')
        with mock.patch.object(T, 'history', return_value=['- ' + 'h' * 900] * 4):
            body = self.zone()
        self.assertLessEqual(len(body), T.BODY)
        self.assertEqual(body.count('!['), 16)
        self.assertEqual(body.count('- decision '), 16)
        self.assertEqual(body.count('(med, '), 80)
        self.assertGreater(body.count('(low, '), 0)                           # no more goes than has to
        self.assertRegex(body, r'Left out for length: times of single maps \(16\), history \(16\), low findings \(\d+\)\.\n$')

    def test_the_least_important_goes_first(self):
        parts = [T.Part(T.KEEP, 'k' * 50), *(T.Part(r, r + 'x' * 100) for r in reversed(T.LEAST_FIRST))]
        left = [r for r in T.LEAST_FIRST if r + 'x' in T.fit(parts, 500)]
        self.assertEqual(left, list(T.LEAST_FIRST)[-len(left):])
        self.assertIn('k' * 50, T.fit(parts, 10))
        self.assertNotIn('Left out', T.fit(parts))


if __name__ == '__main__':
    unittest.main()
