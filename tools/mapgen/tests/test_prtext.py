"""The text of a pull request (prtext.py): the pictures and their links, the time, and what goes first when it is long."""
import json
import os
import subprocess
import tempfile
import unittest
from unittest import mock

from tools.mapgen import findings as F, history as H, prtext as T, session as SN, zonerun as ZR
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
        SN.save(self.b(i), {**SN.load(self.b(i)), 'state': 'ended', 'end': {'at': at(60), 'how': 'r0: no open medium+'},
                            'roles': {'surveyor': {'session': 'secret-id', 'runs': [session(1, 5, 1.5)]}},
                            'steps': [step('setup', 0, 1), step('picture', 6, 0, ok=True)], **kw})

    def find(self, i, *severities, title='a wall is missing'):
        doc = F.new(f'900/{i}')
        F.merge_delta(doc, {'format': F.DELTA_FORMAT, 'summary': 's', 'changes': [], 'new': [
            {'role': 'cartographer', 'cell': f'{"ABCDEFGHIJKLMNO"[k % 15]}-{k // 15 + 1}', 'severity': s, 'category': 'missing',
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
    def test_waiting_and_standing_still_are_apart(self):
        """Work 0 to 1 and 3 to 13 with a lock's 2 minutes in it; then hours of nothing; a place's 3 and a limit's 4 minutes, work
        to 325, and half a minute between two steps."""
        self.ran(1, roles={'surveyor': {'runs': [session(3, 5, 1.5), session(320, 5, 0.5, k=2)]}},
                 steps=[step('setup', 0, 1), step('agent wait', 1, 2, role='surveyor'), step('agent-out', 8, 5, role='surveyor'),
                        step('lock wait', 9, 2), step('agent wait', 313, 3, role='surveyor'), step('limit wait', 316, 4, role='surveyor'),
                        {**step('commit', 325, 0.5), 'start': at(325)[:-2] + '30'}])
        t = T.times([self.b(1)])
        self.assertEqual((t.total / 60, t.still / 60, t.waiting / 60, t.cost), (326, 300, 11, 2))
        self.assertEqual({k: (n, s / 60, usd) for k, (n, s, usd) in t.phases.items()},
                         {'setup': (0, 1, 0), 'surveyor': (2, 13, 2), 'rest': (0, 0.5, 0)})
        body = self.body()
        self.assertIn('| Surveyor | 2 | 13.0 | 2.00 |', body)
        self.assertIn('**5 h 26 min**. Total cost: **$2.00**.\n\n- Waiting for a lock, a slot or a usage limit: 11 min.\n'
                      '- Standing still: 5 h 00 min. The run had ended or stopped', body)
        self.assertIn('waiting 11 min, standing still between its rounds 5 h 00 min. $2.00.', T.times_line(t))

    def test_one_map_waits_while_another_works(self):
        """That is no waiting of the zone."""
        self.ran(1, steps=[step('setup', 0, 1), step('lock wait', 6, 6)])
        self.ran(2, roles={'surveyor': {'runs': [session(1, 9, 1)]}})
        t = T.times([self.b(1), self.b(2)])
        self.assertEqual((t.total / 60, t.waiting / 60, t.still), (12, 2, 0))

    def test_the_maps_of_a_zone_work_side_by_side(self):
        for i in self.IDS:
            self.ran(i)
        body = self.zone(cut={'at': at(0), 's': 60.0, 'ok': True})
        self.assertIn('| Setup |  | 4.0 |  |', body)
        self.assertIn('Total from start to end: **6 min**. Total cost: **$4.50**. The minutes in the table', body)
        self.assertNotIn('Standing still', body)

    def test_a_run_that_did_nothing(self):
        self.assertIsNone(T.times([self.b(1)]))


class Sections(Repo):
    def test_what_is_in_and_what_is_out(self):
        self.find(1, 'low', 'medium')
        self.ran(1, decisions=[{'at': at(3), 'by': 'Bev', 'what': 'left the pier out', 'why': 'no floor'}],
                 caps=[{'n': 5, 'by': 'Bev', 'at': '2026-12-22'}], warnings=[{'at': at(1), 'what': 'the session other-id is gone'}])
        body = self.body()
        self.assertIn('Of 2 findings in this run: 2 open.', body)
        self.assertLess(body.index('**F002** (medium, cartographer, B-1): a wall is missing'), body.index('**F001** (low'))
        self.assertIn('- left the pier out (no floor) Bev, 2026-12-22', body)
        self.assertIn('set to 5, by Bev', body)
        for out in ('secret-id', 'other-id', 'Cells', 'mg commit', '### Issues', '### Role history', 'tracing'):
            self.assertNotIn(out, body)


class Debrief(Repo):
    """Issues and Role history, from the files of the debrief."""
    RUN, ZONE_RUN = at(0), at(30)

    def issue(self, severity, what, m='900/1', by='surveyor', **kw):
        return {'severity': severity, 'map': m, 'by': by, 'what': what, 'where': None, 'cost': None, **kw}

    def issues(self, *found, run=None, maps=('900/1',), **kw):
        H.add_issues(900, {'run': run or self.RUN, 'part': 1, 'maps': list(maps), 'sessions': 4, 'from_reports': 0, 'issues': list(found), **kw},
                     self.root)

    def told(self, b, role, summary, run=None, **kw):
        H.add(b, role, {'run': run or self.RUN, 'part': 1, 'outcome': 'ended', 'from': 'session', 'summary': summary, **kw})

    def test_a_map(self):
        self.ran(1, started=self.RUN)
        self.issues(self.issue('low', 'an old one'), run=at(-60))
        self.issues(self.issue('low', 'a slow tool', where='`mg view`', cost='2 min.'), self.issue('high', 'the <path> of a\nwall', by='mg'))
        self.issues(self.issue('low', 'of another map', '900/2'), run=at(5), maps=['900/2'])
        self.told(self.b(1), 'surveyor', 'of the run before', at(-60))
        self.told(self.b(1), 'reviewer', 'Two reviews.')
        self.told(self.b(1), 'surveyor', 'Cut the `<use>` roofs.')
        H.mark_fresh(self.b(1), 'A')                                          # a line that is no entry
        body = self.body()
        self.assertIn('### Issues\n\n- **high** (mg): the &lt;path> of a wall.\n'
                      '- **low** (surveyor): a slow tool. Where: `mg view`. Cost: 2 min.\n\n', body)
        self.assertIn('### Role history\n\n- Surveyor: Cut the `<use>` roofs.\n- Reviewer: Two reviews.\n\n', body)
        for out in ('old one', 'another map', 'run before'):
            self.assertNotIn(out, body)

    def test_the_least_severe_are_cut_and_counted(self):
        self.ran(1, started=self.RUN)
        self.issues(*(self.issue(s, f'{s} {i}') for i in range(4) for s in ('low', 'medium', 'high')))
        body = self.body()
        self.assertEqual([body.count(f'- **{s}**') for s in ('high', 'medium', 'low')], [4, 4, 0])
        self.assertIn('Left out, the least severe: 4 low. `zones/900/debrief.json` has them all.', body)

    def test_every_critical_one_has_its_line(self):
        self.ran(1, started=self.RUN)
        self.issues(self.issue('high', 'x'), *(self.issue('critical', f'c{i}') for i in range(T.MOST_OF_MAP + 2)))
        self.assertEqual(self.body().count('- **critical**'), T.MOST_OF_MAP + 2)
        self.assertIn('Left out, the least severe: 1 high.', self.body())

    def test_an_entry_from_notes_says_so(self):
        self.ran(1, started=self.RUN)
        b = self.b(1)
        b.roles = ('surveyor', 'cartographer', 'decorator')
        self.issues(sessions=4, from_reports=3)
        mg = 'mg wrote this from the notes'
        self.told(b, 'surveyor', mg, **{'from': 'report', 'why': 'a usage limit', 'report': '# Notes\n\n- Two layers.\n', 'handoff': ['x']})
        self.told(b, 'cartographer', mg, **{'from': 'report', 'why': None, 'report': None, 'handoff': ['The pier is moved.']})
        self.told(b, 'decorator', mg, **{'from': 'report', 'why': 'gone', 'report': None, 'handoff': [], 'outcome': 'failed'})
        body = self.body()
        self.assertIn('- Surveyor (from its report, as its session could not be asked: a usage limit): Two layers.\n'
                      '- Cartographer (from its report, as its session could not be asked): The pier is moved.\n'
                      '- Decorator (until the run stopped; from its report, as its session could not be asked: gone): it left none', body)
        self.assertIn('3 of the 4 sessions could not be asked: what got in their way is missing here.', body)
        self.assertNotIn(mg, body)

    def test_a_zone(self):
        """One list for all maps, also of a map whose own run ended before the zone's began; the history at its map."""
        for i in self.IDS:
            self.ran(i, started=at(i))
        z = ZR.ZoneBundle('900', self.root)
        SN.save(z, {**SN.load(z), 'started': at(31), 'state': 'ended'})
        self.issues(self.issue('low', 'a wait', '900', 'mg'), self.issue('high', 'a dark cellar', '900/2'), run=self.ZONE_RUN,
                    maps=['900/2', '900/3'])
        self.issues(self.issue('medium', 'alone before'), run=at(1))
        self.issues(self.issue('low', 'long ago'), run=at(-60))
        self.told(self.b(2), 'surveyor', 'Two cuts.', at(2))
        self.told(z, 'zone-reviewer', 'Sent one map back.', at(31))
        body = self.zone(started=self.ZONE_RUN)
        self.assertEqual(body.count('### Issues'), 1)
        self.assertIn('### Issues\n\n- **high** (900/2, surveyor): a dark cellar.\n- **medium** (900/1, surveyor): alone before.\n'
                      '- **low** (900, mg): a wait.\n\n', body)
        self.assertNotIn('long ago', body)
        self.assertIn('**Role history**\n\n- Zone reviewer: Sent one map back.', body[:body.index('### 900/2')])
        self.assertIn('**Role history**\n\n- Surveyor: Two cuts.', body[body.index('### 900/2'):])

    def test_time_and_cost(self):
        """A zone's debrief: one time for all maps, the cost of each; it takes nothing of a map's own time."""
        late = lambda usd, s, n: [step('setup', 0, 1), step('debrief', 100, s / 60, cost_usd=usd, sessions=n, from_reports=0)]
        for i in self.IDS:
            self.ran(i, steps=late(0.2, 9, 4), decisions=[{'at': at(3), 'by': 'B', 'what': 'x', 'why': 'y'}])
        z = ZR.ZoneBundle('900', self.root)
        SN.save(z, {**SN.load(z), 'steps': late(0.1, 60, 1)[1:]})
        body = self.zone()
        self.assertIn('| Debrief | 13 | 1.0 | 0.70 |', body)
        self.assertIn('Total cost: **$5.20**.', body)
        self.assertIn('From start to end 6 min, waiting 0 min. $1.70.', body)
        self.ran(1, steps=late(0.2, 60, 4))
        self.assertIn('| Debrief | 4 | 1.0 | 0.20 |', self.body())
        self.assertIn('| Setup |  | 1.0 |  |', self.body())
        self.assertIn('**1 h 41 min**', self.body())

    def test_a_file_that_cannot_be_read_stops_no_text(self):
        self.ran(1, started=self.RUN, debrief={'state': 'done', 'error': 'OSError: disk full'})
        for name in ('debrief.json', '1/surveyor.history.json'):
            with open(os.path.join(self.root, 'zones', '900', name), 'w') as fh:
                fh.write('{"entries": [{')
        body = self.body()
        self.assertIn('- `zones/900/debrief.json` cannot be read (JSONDecodeError).\n- The debrief itself failed: OSError: disk full. `mapgen debrief 900/1` tries again.', body)
        self.assertIn('- `surveyor.history.json` cannot be read', body)


class Parts(Repo):
    def test_a_file_merged_by_hand_is_read(self):
        """Both branches made the file: the comma between their entries is missing."""
        self.ran(1, started=at(0))
        for i in (0, 1):
            H.add_issues(900, {'run': at(0), 'part': i + 1, 'maps': ['900/1'], 'issues': [
                {'severity': 'low', 'map': '900/1', 'by': 'mg', 'what': f'part {i}', 'where': None, 'cost': None}]}, self.root)
        path = H.issues_path(900, self.root)
        with open(path) as fh:
            text = fh.read()
        self.assertIn('\n,{', text)
        with open(path, 'w') as fh:
            fh.write(text.replace('\n,{', '\n{'))
        self.assertIn('- **low** (mg): part 0.\n- **low** (mg): part 1.', self.body())

    def test_a_map_that_waits_for_a_decision(self):
        self.ran(1, state='review', failed='too few cells', decision='too few cells')
        body = self.zone(maps={'900/1': {'state': 'failed', 'why': 'too few cells'}, '900/2': {'state': 'failed', 'why': 'a trim'},
                               '900/3': {'state': 'finished', 'why': None}})
        self.assertIn('- **900/1 (Floor 1)**: waits for the coordinator to decide: too few cells\n'
                      '- **900/2 (Floor 2)**: failed: a trim', body)


class Length(Repo):
    IDS = tuple(range(1, 17))

    def test_sixteen_long_maps_keep_every_picture(self):
        for i in self.IDS:
            self.ran(i, decisions=[{'at': at(3), 'by': 'Bev', 'what': f'decision {i} ' + 'x' * 1500, 'why': 'y'}])
            self.map(i, 'new')
            self.find(i, *['medium'] * 5, *['low'] * 40, title='a long title ' + 'z' * 60)
        self.commit('pictures')
        with mock.patch.object(T, 'history', return_value=['- ' + 'h' * 900] * 4):
            body = self.zone()
        self.assertLessEqual(len(body), T.BODY)                               # the history: the zone reviewer's too
        self.assertEqual(body.count('!['), 16)
        self.assertEqual(body.count('- decision '), 16)
        self.assertEqual(body.count('(medium, '), 80)
        self.assertGreater(body.count('(low, '), 0)                           # no more goes than has to
        self.assertRegex(body, r'Left out for length: times of single maps \(16\), role history \(17\), low findings \(\d+\)\.\n$')

    def test_the_least_important_goes_first(self):
        parts = [T.Part(T.KEEP, 'k' * 50), *(T.Part(r, r + 'x' * 100) for r in reversed(T.LEAST_FIRST))]
        left = [r for r in T.LEAST_FIRST if r + 'x' in T.fit(parts, 500)]
        self.assertEqual(left, list(T.LEAST_FIRST)[-len(left):])
        self.assertIn('k' * 50, T.fit(parts, 10))
        self.assertNotIn('Left out', T.fit(parts))


if __name__ == '__main__':
    unittest.main()
