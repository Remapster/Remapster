"""A zone run (zonerun.py) and the zone review (zonereview.py) with fake agents: five maps with a crash, a send-back, a
stop and a restart; the queue with 16 maps; commits of several maps at once in one worktree."""
import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import tempfile
import threading
import time
import unittest
from unittest import mock

from tools.mapgen import advance as A
from tools.mapgen import cli, findings as F, geopatch, osys, places as PL, review as R, run as U, sandbox as S, session as SN
from tools.mapgen import view as V, zonereview as Z, zonerun as ZR
from tools.mapgen.brief import doors_section
from tools.mapgen.bundle import Bundle
from tools.mapgen.tests import test_review as TV
from tools.mapgen.tests import test_run as TR
from tools.mapgen.tests import test_sandbox as TS
from tools.mapgen.tests.test_advance import ME

MED, LOW = TV.finding(severity='medium'), TV.finding('decorator', 'low', 'D-4')
CUT = ZR.cut                               # the real one: a zone's setUp puts a stand-in there
ROLES = ('surveyor', 'cartographer', 'decorator', 'reviewer')


def on(key, f):
    """The finding as the zone reviewer writes it, for one map."""
    return {'map': key, **f}


def zone_json(root, ids, **marks):
    os.makedirs(os.path.join(root, 'zones', '900'), exist_ok=True)
    with open(os.path.join(root, 'zones', '900', 'zone.json'), 'w') as fh:
        json.dump({'format': 'remapster-zone/1', 'zone': 900, 'name': 'Test Zone', 'maps': [
            {'id': i, 'name': f'Floor {i}', 'remapster': i, 'image': f'900_{i}.png', **marks.get(f'm{i}', {})}
            for i in ids]}, fh)


class Zone(TR.Base):
    IDS = (1, 2, 3, 4, 5)

    def setUp(self):
        super().setUp()
        settings = os.path.join(self.root, 'local.settings.json')
        with open(settings) as fh:
            own = json.load(fh)
        with open(settings, 'w') as fh:           # not the machine's lock: real work holds it for minutes
            json.dump({**own, 'heavyLock': os.path.join(self.root, 'heavy.lock')}, fh)
        for i in self.IDS:                        # the made-up map, once per map of the zone
            for top in (os.path.join(self.root, 'zones', '900'), os.path.dirname(self.b.cache)):
                shutil.copytree(os.path.join(top, '0'), os.path.join(top, str(i)))
            b = Bundle(f'900/{i}', self.root)
            b.write_json({**b.frame(), 'map': b.map, 'zone': 900, 'map_id': i, 'remapster_map': i}, 'frame.json')
            for role, k, files in (('surveyor', 1, {'trim.json': TR.TRIM}), ('cartographer', 1, {'drawing.svg': TS.PX_DRAWING}),
                                   ('decorator', 1, {'decor.svg': TR.DECOR, 'labels.json': TR.LABELS}),
                                   ('reviewer', 1, {'review-delta.json': json.dumps(TV.delta())})):
                self.can(role, k, i, **files)
        shutil.rmtree(os.path.join(self.root, 'zones', '900', '0'))
        zone_json(self.root, (*self.IDS, 6), m6={'empty': True})
        self.git('add', '-A', '--', 'zones')
        self.git('commit', '-q', '-m', 'the zone', env={**os.environ, **ME})
        cut = mock.patch.object(ZR, 'cut', return_value='zone 900: cut')           # the game has no zone 900
        cut.start()
        self.addCleanup(cut.stop)
        self.launched, self.lines, self.hook, self.guard = [], [], lambda b, role: None, threading.Lock()

    def can(self, role, k, i=None, **files):
        if i is None:                             # Base's, of its one map
            return
        d = os.path.join(self.canned.name, str(i), f'{role}-r{k - 1}')
        os.makedirs(d, exist_ok=True)
        for name, text in files.items():
            with open(os.path.join(d, name), 'w') as fh:
                fh.write(text)

    def zone_says(self, k, new=(), changes=()):
        new = [{**{x: v for x, v in f.items() if x != 'description'}, 'text': f['description']} for f in new]
        self.can(Z.ROLE, k, 'zone', **{'review-delta.json': json.dumps(
            {'format': F.DELTA_FORMAT, 'summary': f'look {k}', 'new': new, 'changes': list(changes)})})

    def fake(self):
        test = self

        class Fake(U.Fake):
            def launch(self, bundle, role, text, out, repo='.'):
                with test.guard:
                    test.launched.append(f'{bundle.map}:{role}{SN.last_run(bundle, role)["round"] + 1}')
                test.hook(bundle, role)
                super().launch(bundle, role, text, out, repo)
        return Fake()

    def step(self, b, say):
        code, lines = U.run(b, self.root, launcher=self.fake(), pin=False, lean=True)
        for x in lines:
            say(x)
        return code

    def zone(self):
        for b in [*ZR.maps_of('900', self.root), ZR.ZoneBundle('900', self.root)]:
            U.launcher_of(b, 'fake', os.path.join(self.canned.name, os.path.basename(b.root)), self.root)
        self.lines = []
        return ZR.run('900', self.root, step=self.step, launcher=self.fake(), pin=False, poll=0.02,
                      say=lambda text, **kw: self.lines.append(text))

    def map(self, i):
        return Bundle(f'900/{i}', self.root)

    def states(self):
        return {m.split('/')[1]: x['state'] for m, x in ZR.load(self.z).get('maps', {}).items()}

    @property
    def z(self):
        return ZR.ZoneBundle('900', self.root)

    def of(self, i):
        return [x.split(':')[1] for x in self.launched if x.startswith(f'900/{i}:')]

    def body(self):
        with open(os.path.join(self.z.root, 'pr', 'body.md')) as fh:
            return fh.read()


BUILD = [f'{r}1' for r in ROLES]
AGAIN = BUILD + ['cartographer2', 'decorator2', 'reviewer2']


class Runs(Zone):
    def test_five_maps_a_crash_a_failure_a_send_back_and_a_restart(self):
        self.can('surveyor', 1, 2, exit='1 0')                          # crashes once
        self.can('reviewer', 1, 3, **{'review-delta.json': json.dumps(TV.delta([MED]))})
        self.can('reviewer', 2, 3, **{'review-delta.json': json.dumps(TV.delta(changes=TR.FIXED))})
        self.can('decorator', 1, 4, exit='1')                           # crashes each time
        self.zone_says(1, [on('900/1', MED), on('900/3', LOW)])
        self.can('reviewer', 2, 1, **{'review-delta.json': json.dumps(TV.delta(changes=TR.FIXED))})
        self.can('reviewer', 3, 3, **{'review-delta.json': json.dumps(TV.delta())})
        self.zone_says(2, changes=[{'id': 'F001', 'status': 'fixed', 'why': 'they meet'}])
        text = lambda: '\n'.join(self.lines)
        self.assertEqual(self.zone(), 1, text())
        self.assertEqual(self.states(), {'1': 'finished', '2': 'finished', '3': 'finished', '4': 'failed', '5': 'finished',
                                         '6': 'no run'})
        self.assertEqual(self.of(1), AGAIN)                             # one round of fixes and one review
        self.assertEqual(self.of(2), ['surveyor1', *BUILD])
        self.assertEqual((self.of(3), self.of(5)), (AGAIN + ['decorator3', 'reviewer3'], BUILD))     # its low one goes along
        self.assertEqual(self.of(4), BUILD[:2] + ['decorator1'] * 4)    # not again after each zone review
        doc = F.load(self.z)
        self.assertEqual([(r['loop'], r['round'], r.get('sent'), r.get('end')) for r in doc['rounds']],
                         [(1, 0, {'900/1': 2, '900/3': 2}, None), (1, 1, None, Z.NOTHING)])
        self.assertEqual(sorted(doc['rounds'][0]['reviewed']), ['900/1', '900/2', '900/3', '900/5'])
        loop = R.record(self.map(1))['loops'][-1]
        self.assertEqual((loop['zone'], len(loop['rounds']), loop['end']['how']), ([1, 0], 1, 'r0: no open medium+'))
        its = F.load(self.map(1))['findings'][0]
        self.assertEqual((its['zone_finding'], its['status']), ('F001', 'fixed'))
        with open(os.path.join(self.map(1).root, 'sessions', 'cartographer-r1.msg')) as fh:
            self.assertIn('"zone_finding": "F001"', fh.read())
        with open(os.path.join(self.map(1).root, 'sessions', 'reviewer-r1.msg')) as fh:
            self.assertIn('Review r0 of map 900/1 (at most 1 in a loop', fh.read())
        with open(os.path.join(self.z.root, 'sessions', 'zone-reviewer-r1.msg')) as fh:
            said = fh.read()
        self.assertIn('Zone: 900 (', said)
        self.assertIn('Changed since your last review: 900/1, 900/3. New: none.', said)
        self.assertIn('Not finished, so not here: 900/4.', said)
        body = self.body()
        self.assertLess(body.index('**900/4 (Floor 4)**: failed: '), body.index('### Zone review'))
        self.assertIn('- **F002** (900/3, low, decorator, D-4): ', body)
        self.assertIn('- 900/6 (Floor 6): no geometry of its own', body)
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')
        # again: only the map that failed, then a new look at the zone
        with open(os.path.join(self.canned.name, '4', 'decorator-r0', 'exit'), 'w') as fh:
            fh.write('0')
        self.zone_says(3)
        self.launched = []
        self.assertEqual(self.zone(), 0, text())
        self.assertEqual(self.launched, ['900/4:decorator1', '900/4:reviewer1', '900:zone-reviewer3'])
        self.assertEqual(set(self.states().values()), {'finished', 'no run'})
        self.assertNotIn('### Not finished', self.body())
        self.assertEqual(self.zone(), 0)                                # and nothing more to do
        self.assertEqual(len(self.launched), 3)
        # each commit has files of one map, or the zone's own
        for row in self.git('log', '--format=%H', 'HEAD~30..HEAD').split():
            files = [] if self.git('show', '-s', '--format=%s', row).split(' of ')[0].endswith('debrief') else \
                self.git('show', '--format=', '--name-only', row).splitlines()             # one for all of them
            self.assertLessEqual(len({f.split('/')[2] for f in files if f.startswith('zones/')}), 1, files)

    def test_a_stopped_zone_goes_on(self):
        self.zone_says(1)

        def hook(b, role):
            if (b.map, role) == ('900/3', 'cartographer') and not os.path.exists(os.path.join(self.root, 'once')):
                open(os.path.join(self.root, 'once'), 'w').close()
                ZR.stop('900', self.root)
        self.hook = hook
        self.assertEqual(self.zone(), 1)
        self.assertEqual(ZR.load(self.z)['state'], 'stopped')
        self.assertIn('stopped', self.states().values())
        self.assertFalse(os.path.exists(F.path(self.z)))
        self.assertEqual(ZR.status('900', self.root)[-1], 'the run was stopped on purpose; `mapgen run 900` goes on')
        self.assertEqual(self.zone(), 0, '\n'.join(self.lines))
        self.assertEqual(ZR.status('900', self.root)[-1], '`mapgen run 900` goes on')
        self.assertEqual(set(self.states().values()), {'finished', 'no run'})
        ZR.stop('900', self.root)                                       # it is over: there is nothing to stop
        self.assertEqual(ZR.status('900', self.root)[-1], '`mapgen run 900` goes on')
        for i in self.IDS:
            self.assertEqual(sorted(set(self.of(i))), sorted(BUILD))    # nothing was drawn twice
            self.assertEqual({r: len(SN.runs(self.map(i), r)) for r in ROLES}, dict.fromkeys(ROLES, 1))

    def test_one_map_is_stopped_and_the_others_go_on(self):
        self.zone_says(1)
        self.hook = lambda b, role: (b.map, role) == ('900/2', 'cartographer') and U.stop(b)
        self.assertEqual(self.zone(), 1)
        self.assertEqual(self.states()['2'], 'stopped')
        self.assertEqual(sorted(F.load(self.z)['rounds'][0]['reviewed']), [f'900/{i}' for i in (1, 3, 4, 5)])
        self.assertIn('**900/2 (Floor 2)**: stopped', self.body())

    def test_the_zone_review_ends_after_its_rounds_with_what_is_open(self):
        self.zone_says(1, [on('900/1', MED)])
        for k in range(2, 4):
            self.zone_says(k, changes=[{'id': 'F001', 'why': 'still apart'}])
        for k in range(2, 4):                     # its own reviewer finds the same: no second review of it
            self.can('reviewer', k, 1, **{'review-delta.json': json.dumps(TV.delta(changes=[
                {'id': 'F001', 'why': 'not yet'}]))})
        with mock.patch.object(Z, 'ROUNDS', 3):
            self.assertEqual(self.zone(), 0, '\n'.join(self.lines))
        self.assertEqual(self.of(1).count('cartographer3'), 1)
        self.assertNotIn('cartographer4', self.of(1))
        self.assertEqual(F.load(self.z)['rounds'][-1]['end'], '3 zone reviews')
        self.assertEqual([h['text'] for h in F.load(self.map(1))['findings'][0]['history'] if h['by'] == Z.ROLE],
                         ['raised', 'still apart'])
        self.assertIn('- **F001** (900/1, medium, cartographer, ', self.body())

    def test_a_zone_review_that_cannot_be_read_goes_back_and_holds_up_nothing(self):
        self.can(Z.ROLE, 1, 'zone', **{'review-delta.json': '{"new": ['})
        self.assertEqual(self.zone(), 1)                                # the later rounds leave the file as it is
        self.assertEqual(len(SN.runs(self.z, Z.ROLE)), Z.REFUSED + 1)
        with open(os.path.join(self.z.root, 'sessions', 'zone-reviewer-r1.msg')) as fh:
            self.assertIn('Sent back: out/review-delta.json cannot be read', fh.read())
        self.assertEqual((ZR.load(self.z)['state'], set(self.states().values())), ('failed', {'finished', 'no run'}))
        self.assertIn('5 of 5 maps finished', self.body())

    def test_what_a_person_settled_on_the_map_holds_for_the_zone(self):
        self.zone_says(1, [on('900/1', MED)])

        def hook(b, role):
            if b.map == '900/1' and role == 'reviewer' and len(self.of(1)) > 5:
                doc = F.load(b)
                F.person(doc, 'F001', 'Akaden', 'fine as it is', status='accepted')
                F.save(b, doc)
        self.hook = hook
        self.can('reviewer', 2, 1, **{'review-delta.json': json.dumps(TV.delta())})
        self.zone_says(2)
        self.assertEqual(self.zone(), 0, '\n'.join(self.lines))
        self.assertEqual(F.load(self.z)['findings'][0]['status'], 'accepted')

    def test_the_zone_is_cut_once_before_any_map(self):
        self.zone_says(1)
        seen = []
        with mock.patch.object(ZR, 'cut', side_effect=lambda *a: seen.append(list(self.launched)) or 'cut'):
            self.hook = lambda b, role: b.map == '900/1' and role == 'decorator' and not seen[1:] and ZR.stop('900', self.root)
            self.zone()
            self.hook = lambda b, role: None
            self.assertEqual(self.zone(), 0)
        self.assertEqual(seen, [[]])

    def test_a_cut_that_fails_starts_no_map(self):
        with mock.patch.object(ZR, 'cut', side_effect=A.Stop('no room')):
            self.assertEqual(self.zone(), 1)
        self.assertEqual((self.launched, ZR.load(self.z)['why']), ([], 'no room'))

    def test_the_sandbox_of_the_zone_reviewer(self):
        self.zone_says(1)
        layers = ('heightmap.street.webp', 'heightmap.street.json', 'texturemap.street.webp', 'texturemap.street.json')
        for i in self.IDS:
            os.makedirs(self.map(i).extract)
            for n in (*layers, 'walls.svg'):
                with open(os.path.join(self.map(i).extract, n), 'w') as fh:
                    fh.write('<svg xmlns="http://www.w3.org/2000/svg"/>' if n == 'walls.svg' else '{}')
        self.assertEqual(self.zone(), 0, '\n'.join(self.lines))
        box = S.folder_of(self.z, Z.ROLE)
        for rel in ('skill/SKILL.md', 'guides/reviewer/SKILL.md', 'style-guide/exits.html', 'zone.webp', 'findings.json', 'maps/1/map.svg',
                    'maps/5/gamemap.webp', 'maps/3/walkable.geojson'):
            self.assertTrue(os.path.exists(os.path.join(box, rel)), rel)
        with open(os.path.join(box, 'maps', '1', 'doors.md')) as fh:                # the Doors of the map's brief
            self.assertEqual(fh.read().split('\n', 1)[1].rstrip('\n').split('\n'),
                             doors_section(self.map(1).read_features('geometry', 'features.geojson')))
        with open(os.path.join(box, 'xi')) as fh:
            self.assertIn('*/*) m="${2#*/}"', fh.read())             # `xi crop 900/3 ...` takes map 3's too
        with open(os.path.join(box, 'round.json')) as fh:
            m = json.load(fh)['maps'][0]
        self.assertEqual((m['map'], m['name'], m['world_to_px']), ('900/1', 'Floor 1', {'x': [4.0, 0.0], 'y': [-4.0, 2048.0]}))
        with open(os.path.join(box, 'maps', '1', 'map.svg')) as fh:
            self.assertNotRegex(fh.read(), S.TRACES)
        for i in self.IDS:                        # what its own reviewer sees of the place
            self.assertLessEqual({*layers, 'walls.svg', 'drawing.svg', 'decor.svg'},
                                 set(os.listdir(os.path.join(box, 'maps', str(i)))))
        views = os.path.join(box, 'maps', '3', 'views')
        self.assertEqual(V.sandbox_out(self.map(3), 'v.png', folder=box), os.path.join(views, 'v.png'))
        self.assertEqual(V.sandbox_out(self.map(3), 'v.png', 'scratch/a.png', folder=box), os.path.join(box, 'scratch', 'a.png'))
        with self.assertRaises(ValueError):
            V.sandbox_out(self.map(3), 'v.png', 'out/a.png', folder=box)
        with self.assertRaises(ValueError):
            V.sandbox_out(Bundle('901/3', self.root), 'v.png', folder=box)


class LowFindings(Zone):
    """A low finding of the zone review goes to its role once, when a round of fixes runs anyway (Akaden, 2026-12-22)."""
    IDS = (1, 2, 3)

    def message(self, i, role, k):
        with open(os.path.join(self.map(i).root, 'sessions', f'{role}-r{k - 1}.msg')) as fh:
            return fh.read()

    def test_they_go_along_once_and_stay_for_the_report(self):
        self.zone_says(1, [on('900/1', MED), on('900/1', LOW), on('900/2', LOW)])
        self.zone_says(2, [on('900/2', {**MED, 'cell': 'K-9'})], [{'id': 'F001', 'status': 'fixed', 'why': 'they meet'},
                                                *({'id': f, 'why': 'still there'} for f in ('F002', 'F003'))])
        self.zone_says(3, changes=[{'id': 'F004', 'status': 'fixed', 'why': 'they meet'}])
        for i, k in ((1, 2), (2, 2), (2, 3)):
            self.can('reviewer', k, i, **{'review-delta.json': json.dumps(TV.delta())})
        self.assertEqual(self.zone(), 0, '\n'.join(self.lines))
        self.assertEqual([r.get('sent') for r in F.load(self.z)['rounds']], [{'900/1': 2, '900/2': 2}, {'900/2': 3}, None])
        self.assertEqual(self.of(1), AGAIN)
        self.assertEqual(self.of(2), BUILD + ['decorator2', 'reviewer2', 'cartographer2', 'decorator3', 'reviewer3'])
        self.assertEqual(self.of(3), BUILD)
        self.assertIn('"zone_finding": "F002"', self.message(1, 'decorator', 2))
        self.assertIn('"zone_finding": "F003"', self.message(2, 'decorator', 2))
        self.assertIn('"zone_finding": "F004"', self.message(2, 'cartographer', 2))
        self.assertNotIn('"zone_finding": "F003"', self.message(2, 'decorator', 3))         # it had its turn
        self.assertNotIn('no reply from', ' '.join(SN.last_run(self.map(2), 'decorator').get('report') or []))
        for fid, i in (('F002', 1), ('F003', 2)):
            self.assertIn(f'- **{fid}** (900/{i}, low, decorator, ', self.body())
        its = F.load(self.map(2))
        self.assertEqual((F.open_for(its, 'decorator'), F.select(its, open_only=True)[-1]['zone_finding']), ([], 'F003'))

    def test_alone_they_start_no_round(self):
        self.zone_says(1, [on('900/1', LOW), on('900/2', {**MED, 'role': 'data'})])
        self.assertEqual(self.zone(), 0, '\n'.join(self.lines))
        self.assertEqual([(r.get('sent'), r.get('end')) for r in F.load(self.z)['rounds']], [(None, Z.NOTHING)])
        self.assertEqual([self.of(i) for i in self.IDS], [BUILD] * 3)

    def test_a_send_back_that_was_stopped_sends_the_same(self):
        doc = {**F.new('900'), 'rounds': [{'loop': 1, 'round': 0}]}
        maps = [self.map(1), self.map(2)]
        for n, (m, f) in enumerate((('900/1', MED), ('900/1', LOW), ('900/2', LOW)), 1):
            doc['findings'].append({'id': f'F00{n}', 'map': m, **{('text' if k == 'description' else k): v for k, v in f.items()},
                                    'title': f['description'],
                                    'status': 'open', 'loop': 1, 'raised': 0, 'history': []})
        ids = lambda: {m: [f['id'] for f in found] for m, found in Z.to_send(doc, maps).items()}
        both = {'900/1': ['F001', 'F002'], '900/2': ['F003']}
        self.assertEqual(ids(), both)
        Z._give(maps[0], Z.to_send(doc, maps)['900/1'], [1, 0], doc)                       # and stopped here
        self.assertEqual(ids(), both)
        doc['rounds'].append({'loop': 1, 'round': 1})
        self.assertEqual(ids(), {'900/1': ['F001'], '900/2': ['F003']})
        # a worse one that was sent and is low now had its turn; one that is worse now goes again
        doc['findings'][0]['severity'], doc['findings'][1]['severity'] = 'low', 'medium'
        self.assertEqual(ids(), {'900/1': ['F002'], '900/2': ['F003']})
        Z._give(maps[0], Z.to_send(doc, maps)['900/1'], [1, 1], doc)
        its = F.load(maps[0])
        self.assertEqual([f['severity'] for f in its['findings']], ['low', 'medium'])
        self.assertEqual((F.open_for(its, 'cartographer', [1, 1]), [f['id'] for f in F.open_for(its, 'decorator', [1, 1])]),
                         ([], ['F002']))


class PeopleAndStops(Zone):
    """What an editor does while a zone runs, or between two runs of it."""
    IDS = (1, 2)

    def first(self):
        return F.load(self.z)['findings'][0]

    def says(self, b, **kw):
        doc = F.load(b)
        F.person(doc, 'F001', 'a person', 'it is fine', **kw)
        F.save(b, doc)

    def test_a_severity_a_person_lowers_on_the_map_sends_it_back_no_more(self):
        self.zone_says(1, [on('900/1', MED)])
        for k in range(2, 5):
            self.zone_says(k, changes=[{'id': 'F001', 'why': 'still apart', **({'severity': 'high'} if k == 2 else {})}])
            self.can('reviewer', k, 1, **{'review-delta.json': json.dumps(TV.delta(changes=[{'id': 'F001', 'why': 'not yet'}]))})
        said = []

        def hook(b, role):
            if (b.map, role) == ('900/1', 'reviewer') and 'reviewer2' in self.of(1) and not said:
                said.append(self.says(b, severity='low'))
        self.hook = hook
        self.assertEqual(self.zone(), 0, '\n'.join(self.lines))
        self.assertEqual((self.first()['severity'], self.first()['status']), ('low', 'open'))
        self.assertEqual(self.of(1), AGAIN)
        self.assertEqual(len(F.load(self.z)['rounds']), 2)
        self.assertFalse(Z.people_first(self.z, [self.map(1)]))         # once
        self.says(self.z, severity='medium')                               # and a later word on the zone's own holds
        self.assertFalse(Z.people_first(self.z, [self.map(1)]))
        self.assertEqual(self.first()['severity'], 'medium')

    def test_what_a_person_settles_on_a_map_after_the_run_is_in_the_text(self):
        self.zone_says(1, [on('900/1', MED)])
        self.zone_says(2, changes=[{'id': 'F001', 'why': 'still apart'}])
        self.can('reviewer', 2, 1, **{'review-delta.json': json.dumps(TV.delta())})
        with mock.patch.object(Z, 'ROUNDS', 2):
            self.assertEqual(self.zone(), 0)
            self.assertIn('- **F001** (900/1, medium, ', self.body())
            self.says(self.map(1), status='accepted')
            launched = list(self.launched)
            self.assertEqual(self.zone(), 0)
        self.assertEqual((self.launched, self.first()['status']), (launched, 'accepted'))
        self.assertNotIn('- **F001** (900/1, medium, ', self.body())
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones/900/review.json'), '')

    def test_a_map_drawn_again_while_the_zone_review_stood_still_is_reviewed_as_it_is_now(self):
        self.zone_says(1)
        self.zone_says(2)
        self.can('reviewer', 2, 1, **{'review-delta.json': json.dumps({**TV.delta(), 'remarks': {'decorator:n1': 'followed'}})})
        # drawn again: with another decoration
        self.can('decorator', 2, 1, **{'decor.svg': TR.DECOR.replace('</svg>', '<!-- again --></svg>'), 'labels.json': TR.LABELS})
        stops = []

        def hook(b, role):
            if role == Z.ROLE and not stops:
                stops.append(ZR.stop('900', self.root))
        self.hook = hook
        self.assertEqual(self.zone(), 1)
        was = Z.blobs([self.map(1), self.map(2)])
        with open(os.path.join(self.map(1).zone, 'decorator.feedback.json'), 'w') as fh:
            json.dump({'format': 'remapster-feedback/1', 'role': 'decorator', 'remarks': [
                {'id': 'n1', 'by': 'a person', 'at': '2026-12-22', 'kind': 'fix', 'text': 'move it', 'why': 'x'}]}, fh)
        self.assertEqual(self.zone(), 0, '\n'.join(self.lines))
        last = F.load(self.z)['rounds'][-1]
        self.assertNotEqual(last['reviewed'], was)
        self.assertEqual(last['reviewed'], Z.blobs([self.map(1), self.map(2)]))
        self.assertEqual((last['loop'], last['round'], last['summary']), (1, 0, 'look 2'))

    def test_a_stop_just_before_a_step_holds(self):
        """The wait has looked for a stop, the step's process starts, and only then the stop comes."""
        self.zone_says(1)
        real, stops, after = self.step, [], []

        def step(b, say):
            if not stops and b.map == '900/1' and 'surveyor1' in self.of(1):
                stops.append(ZR.stop('900', self.root))
                after.append(len(self.of(1)))
            return real(b, say)
        self.step = step
        self.assertEqual(self.zone(), 1)
        self.assertEqual(ZR.load(self.z)['state'], 'stopped')
        self.assertEqual([len(self.of(1))], after)                      # nothing started after it
        self.assertTrue(os.path.exists(U._stopped(self.map(1))))
        self.assertEqual(self.zone(), 0, '\n'.join(self.lines))         # the next run goes on

    def test_the_launcher_leaves_a_map_finished_elsewhere_finished(self):
        self.zone_says(1, [on('900/1', MED)])
        self.can('reviewer', 2, 1, **{'review-delta.json': json.dumps(TV.delta(changes=TR.FIXED))})
        self.zone_says(2, changes=[{'id': 'F001', 'status': 'fixed', 'why': 'they meet'}])
        self.assertEqual(self.zone(), 0)
        for i in self.IDS:                        # as on a computer that has only the repository
            S._unlock(self.map(i).root)
            shutil.rmtree(self.map(i).root)
        there = os.getcwd()
        self.addCleanup(os.chdir, there)
        os.chdir(self.root)
        with mock.patch.object(ZR, 'run', return_value=0), mock.patch.object(cli, 'start_ui', return_value=None), \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(cli.main(['run', '900', '--launcher', 'fake', '--fake', self.canned.name]), 0)
        os.chdir(there)
        self.assertEqual([ZR.finished(self.map(i)) for i in self.IDS], [True, True])
        self.assertEqual(SN.load(self.z)['launcher'], 'fake')
        r = ZR.ZoneRun('900', self.root, launcher=self.fake(), say=lambda *a, **kw: None)
        with mock.patch.object(r, '_map'):        # one that runs after all has the zone's launcher
            r.run_maps([self.map(1)])
        self.assertEqual((SN.load(self.map(1))['launcher'], SN.load(self.map(1))['fake']),
                         ('fake', os.path.join(self.canned.name, '1')))


class Texts(Zone):
    def test_the_zone_has_its_name(self):
        from tools.gatherers.cli import zone_name
        here = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
        self.assertEqual([zone_name(here, z) for z in (173, 9, 172, 99999)], ['Korroloka Tunnel', "Pso'Xja", 'Zeruhn Mines', ''])
        # svgq has the names of the old addon's files, and those they misspell or lack from its own list: these are the same here
        with open(os.path.join(here, 'tools', 'gatherers', 'zone_names.json'), encoding='utf-8') as fh:
            ours = json.load(fh)
        for z, name in ours.items():
            with open(os.path.join(here, 'zones', z, 'zone.json'), encoding='utf-8') as fh:
                doc = json.load(fh)
            self.assertEqual((zone_name(here, int(z)), doc['name']), (name, name))
            # Beside a map of our own, as the lower deck of a ship, the maps have names of their own.
            if all(m['id'] < geopatch.FIRST for m in doc['maps']):
                self.assertLessEqual({m['name'] for m in doc['maps']}, {name, None})
        self.zone_says(1)
        path = os.path.join(self.root, 'zones', 'world.json')
        os.remove(path)                               # a link to the real one
        with open(path, 'w') as fh:
            fh.write('{"regions": [{"group": "a", "children": [{"zone": 900, "name": "Made-up Tunnel"}]}], "other": []}')
        self.assertEqual(self.zone(), 0)
        self.assertTrue(self.body().startswith('Made-up Tunnel (zone 900): 2 of 2 maps finished.'), self.body()[:80])
        with open(os.path.join(S.folder_of(self.z, Z.ROLE), S.START)) as fh:
            self.assertIn('Zone: 900 (Made-up Tunnel)', fh.read())
        with open(os.path.join(S.folder_of(self.map(1), 'reviewer'), S.START)) as fh:
            self.assertIn('Map key: 900/1 (Made-up Tunnel)', fh.read())
        self.assertIn('Made-up Tunnel (900) zone review r0', self.git('log', '--format=%s', '-20'))

    IDS = (1, 2)

    def test_the_zone_reviewer_is_started_as_every_role(self):
        U.launcher_of(self.z, 'claude-p', repo=self.root)
        cmd = U.ClaudeP().command(self.z, Z.ROLE, 'hello', 'an-id', True, self.root)
        self.assertEqual(cmd[cmd.index('--agent') + 1], 'remapster-zone-reviewer')
        with open(cmd[cmd.index('--agents') + 1]) as fh:
            self.assertEqual(list(json.load(fh)), ['remapster-zone-reviewer'])
        self.assertNotIn(Z.ROLE, S.ORDER)

    def test_one_map_of_a_zone_that_is_not_cut_has_it_cut_first(self):
        b = self.map(1)
        with mock.patch.object(ZR, 'cut', return_value='cut') as cut, \
                mock.patch('subprocess.run', return_value=mock.Mock(returncode=0, stdout='')):
            U.run_setup(b, [], self.root)
            open(os.path.join(os.path.dirname(b.cache), 'geometry.json'), 'w').close()
            U.run_setup(b, [], self.root)
        self.assertEqual(cut.call_count, 1)

    def test_the_cut_says_what_a_person_should_look_at(self):
        said = 'zone 900: cut in 7 s\nfor an editor to look at (4):\n  a1b2 0:7 crate at [1, 2, 3], in 2 (nearest floor): far'
        with mock.patch('subprocess.run', return_value=mock.Mock(returncode=0, stdout=said)):
            self.assertRegex(CUT('900', self.root), r'^zone 900: cut in 0 s; 4 objects for an editor to look at')

    def test_a_cut_that_fails_says_why(self):
        with mock.patch('subprocess.run', return_value=mock.Mock(returncode=2, stderr='no such zone')), \
                self.assertRaisesRegex(A.Stop, 'no such zone'):
            CUT('900', self.root)

    def test_the_commands(self):
        with contextlib.chdir(self.root) if hasattr(contextlib, 'chdir') else mock.patch('os.curdir'):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(cli.main(['next', '900']), 0)
            self.assertIn('900/2: not started, next: surveyor', out.getvalue())
            self.assertFalse(ZR.is_zone('900/1'))
            with self.assertRaisesRegex(SystemExit, 'zone 900 has no run'):
                cli.main(['stop', '900'])
            zone_json(self.root, (1, 2), m2={'same_as': '900/1'})
            self.assertFalse(ZR.is_zone('900'))                         # one to draw: as every zone with one map


class Queue(unittest.TestCase):
    """The tickets with 16 maps at once: threads stand for the maps, each with its own lock on its ticket."""
    def test_every_first_role_goes_before_a_second_one(self):
        with tempfile.TemporaryDirectory() as root, \
                mock.patch.object(PL, 'POLL', 0.2 if osys.WINDOWS else 0.01):     # there a lock is asked for again and again
            with open(os.path.join(root, 'local.settings.json'), 'w') as fh:
                json.dump({'agentPlaces': os.path.join(root, 'agents'), 'maxAgents': 4}, fh)
            order, most, at_work, guard, t0 = [], [0], [0], threading.Lock(), time.time_ns()

            def one(i):
                queued, crashed = t0 + i, i == 3
                for role in ROLES:
                    first = None
                    while True:
                        p = PL.take(root, {'map': f'9/{i}', 'role': role, 'root': f'/9/{i}', 'account': None},
                                    first=first, queued=queued)
                        queued = None
                        with guard:
                            order.append((i, role))
                            at_work[0] += 1
                            most[0] = max(most[0], at_work[0])
                        time.sleep(1 if osys.WINDOWS else 0.05)       # longer than all need to get in line
                        with guard:
                            at_work[0] -= 1
                        name = p.fh.name
                        p.close()
                        with contextlib.suppress(FileNotFoundError):
                            osys.remove(name)
                        if not crashed:
                            break
                        crashed, first = False, time.time_ns()
            threads = [threading.Thread(target=one, args=(i,)) for i in range(16)]
            for t in reversed(threads):           # whoever is quicker to ask
                t.start()
            for t in threads:
                t.join(60)
        self.assertEqual(len(order), 65)
        self.assertLessEqual(most[0], 4)
        firsts = [i for i, role in order if role == 'surveyor']
        self.assertEqual(sorted(set(firsts)), list(range(16)))
        last_first = max(n for n, x in enumerate(order) if x[1] == 'surveyor')
        second = min(n for n, x in enumerate(order) if x[1] == 'cartographer')
        self.assertLess(last_first, second + 4, order)                  # those four took the places together
        again = [n for n, x in enumerate(order) if x == (3, 'surveyor')]
        self.assertLessEqual(again[1] - again[0], 8, order)             # the retry went before the waiting


class Commits(Zone):
    IDS = (1, 2, 3, 4)

    def test_maps_committed_at_once_take_only_their_own_files(self):
        half = os.path.join(self.map(4).zone, 'drawing.svg')
        with open(half, 'w') as fh:
            fh.write('<svg half')                 # map 4 is writing
        subprocess.run(['git', '-C', self.root, 'add', '--', half], check=True)        # even staged

        def many(i):
            b = self.map(i)
            for n in range(5):
                with open(os.path.join(b.zone, 'drawing.svg'), 'w') as fh:
                    fh.write(f'{i} {n}')
                A.commit(b, f'step {n}', self.root)
        before = self.git('rev-parse', 'HEAD')
        threads = [threading.Thread(target=many, args=(i,)) for i in (1, 2, 3)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        rows = self.git('log', '--format=%H %s', f'{before}..HEAD').splitlines()
        self.assertEqual(len(rows), 15)
        for row in rows:
            h, subject = row.split(' ', 1)
            mid = re.search(r' 900/(\d) step', subject)[1]
            self.assertEqual({f.split('/')[2] for f in self.git('show', '--format=', '--name-only', h).splitlines()}, {mid})





if __name__ == '__main__':
    unittest.main()
