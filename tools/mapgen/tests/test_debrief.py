"""SPEC 34: the history, the debrief at the end of a run and after a failed one, what brings a finished map back, and setup's
record, with fake agents; the copy of a claude session with a stand-in for claude."""
import contextlib
import io
import json
import ntpath
import os
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

from tools.mapgen import advance as A, archive, cli, config, debrief as D, history as H, notes as N, ops, osys, places as PL
from tools.mapgen import review as R, run as U
from tools.mapgen import sandbox as S, session as SN, zonereview as Z, zonerun as ZR
from tools.mapgen.tests import standin
from tools.mapgen.tests import test_review as TV
from tools.mapgen.tests import test_run as TR
from tools.mapgen.tests import test_zonerun as TZ

SAID = {'summary': 'Drew the floor.', 'happened': ['Drew it.'], 'choices': [{'what': 'left the well out', 'why': 'it is a prop'}],
        'worked': ['xi crop first'],
        'issues': [{'severity': 'Critical', 'what': 'walls.svg had no south wall', 'where': 'walls.svg', 'cost': 'null'},
                   {'severity': 'low', 'what': 'mail me at someone@example.org about /home/me/x.py', 'where': None, 'cost': '1 min'}]}


def read(p):
    with open(p, encoding='utf-8') as fh:
        return json.load(fh)


def until(ok, s=60):
    """Wait for it, on a computer that is busy too."""
    end = time.time() + s
    while not ok():
        if time.time() > end:
            raise AssertionError('it did not come')
        time.sleep(0.01)


def clock(test):
    """A run's name is the second it began (SN.now): a clock the test moves on (`test.ahead += 1.1`) where it would
    otherwise wait for the next second."""
    test.ahead = 0.0
    p = mock.patch.object(SN, 'now', side_effect=lambda: SN.stamp(time.time() + test.ahead))
    p.start()
    test.addCleanup(p.stop)


class Base(TR.Base):
    def setUp(self):
        super().setUp()
        self.settings(editor='Akaden', bot='Bev')
        U.Fake.asked.clear()

    def settings(self, **more):
        p = os.path.join(self.root, 'local.settings.json')
        own = read(p)
        with open(p, 'w') as fh:
            json.dump({**own, **more}, fh)

    def says(self, role, answer=None, **files):
        d = os.path.join(self.canned.name, f'{role}-debrief')
        os.makedirs(d, exist_ok=True)
        for name, text in {**({'answer.txt': json.dumps(answer)} if answer else {}), **files}.items():
            with open(os.path.join(d, name.replace('__', '.')), 'w') as fh:
                fh.write(text)

    def history(self, role, b=None):
        return H.entries(b or self.b, role)

    def issues(self):
        return H.issues('900', self.root)

    def asked(self, role):
        return U.Fake.asked.get((self.b.root, role), 0)


class Ended(Base):
    def test_a_run_that_ends(self):
        self.says('cartographer', SAID)
        self.says('decorator', exit='1')                                # both tries
        self.can('decorator', 1, **{'report__md': 'Fountains need a rim.'})
        self.review(1)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        doc = SN.load(self.b)
        self.assertEqual((doc['state'], doc['debrief']['state'], doc['debrief']['asked'], doc['debrief']['answered']),
                         ('ended', 'done', 4, 3))
        self.assertTrue(D.closed(self.b))
        e = self.history('cartographer')[0]
        self.assertEqual({k: e[k] for k in ('run', 'part', 'outcome', 'editor', 'bot', 'rounds', 'from', 'summary', 'choices')},
                         {'run': doc['started'], 'part': 1, 'outcome': 'ended', 'editor': 'Akaden', 'bot': 'Bev', 'rounds': 1,
                          'from': 'session', 'summary': 'Drew the floor.', 'choices': SAID['choices']})
        self.assertNotIn('issues', e)
        d = self.history('decorator')[0]
        self.assertEqual((d['from'], d['why'], d['report'], self.asked('decorator')),
                         ('report', 'exit 1: canned', 'Fountains need a rim.', 2))
        got = self.issues()
        self.assertEqual((len(got), got[0]['maps'], got[0]['run'], got[0]['sessions'], got[0]['from_reports']),
                         (1, ['900/0'], doc['started'], 4, 1))
        self.assertEqual([(x['severity'], x['by'], x['cost']) for x in got[0]['issues']][:1], [('critical', 'cartographer', None)])
        self.assertIn('[email]', json.dumps(got))
        self.assertNotRegex(json.dumps([got, e, d]), r'example\.org|/home/|/tmp/|fake-')
        # the coordinator hears of the critical one, with a text for GitHub
        self.assertIn('CRITICAL (900/0, cartographer): walls.svg had no south wall', text)
        with open(os.path.join(self.b.root, 'pr', 'issue-1.md')) as fh:
            self.assertTrue(fh.read().startswith('Map 900/0: walls.svg had no south wall\n\nwalls.svg had'))
        # its time and cost are a phase's, no role's
        step = doc['steps'][-1]
        self.assertEqual((step['step'], step['sessions'], step['part']), ('debrief', 4, 1))
        self.assertTrue(all(len(x['runs']) == 1 for x in doc['roles'].values()))
        self.assertIn('| mg debrief | 1 |', U.timings_md(self.b))
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')
        self.assertIn('debrief', self.git('log', '--format=%s', '-1'))
        self.assertEqual(self.go()[0], 0)                               # again: nothing more to say
        self.assertEqual((len(self.issues()), len(self.history('cartographer'))), (1, 1))

    def test_stopped_in_the_debrief_it_writes_no_entry_twice(self):
        self.review(1)
        points = [(H, 'add'), (H, 'add_issues'), (D, '_commit'), (SN, 'step')]
        for mod, name in points:
            real = getattr(mod, name)

            def die(*a, **kw):
                got = real(*a, **kw)
                if name != 'step' or a[1] == 'debrief':
                    raise KeyboardInterrupt
                return got
            with mock.patch.object(mod, name, side_effect=die), self.assertRaises(KeyboardInterrupt):
                self.go()
            self.assertFalse(D.closed(self.b), name)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual([len(self.history(r)) for r in S.ORDER], [1] * 4)
        self.assertEqual((len(self.issues()), self.asked('surveyor')), (1, 1))      # asked once: the answer was kept
        self.assertTrue(D.closed(self.b))
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')

    def test_a_debrief_that_breaks_stops_nothing(self):
        self.review(1)
        with mock.patch.object(D, 'known', side_effect=ValueError('a bug')):
            code, text = self.go()
        self.assertEqual((code, SN.load(self.b)['state']), (0, 'ended'), text)
        self.assertIn('debrief failed, the run goes on without it: ValueError: a bug', text)
        self.assertTrue(os.path.exists(os.path.join(self.b.root, 'pr', 'body.md')))
        self.assertTrue(D.closed(self.b))
        self.assertIn('`mapgen debrief 900/0` tries again', text)
        # and it does, with the answers that were there
        out = []
        D.close(self.b, out)
        self.assertEqual(([x['outcome'] for x in self.issues()], self.asked('surveyor')), (['ended'], 1), out)
        self.assertEqual([len(self.history(x)) for x in S.ORDER], [1] * 4)
        doc = SN.load(self.b)
        self.assertEqual((doc['state'], doc['end']['how'].startswith('closed before'), doc['debrief'].get('error')), ('ended', False, None))
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')
        out = []
        D.close(self.b, out)
        self.assertEqual(out, ['900/0: its run is over already'])

    def test_a_file_that_was_broken_and_is_repaired(self):
        self.review(1)
        p = H.path(self.b, 'cartographer')
        with open(p, 'w') as fh:
            fh.write('<<<<<<< HEAD\n{}\n=======\n')
        code, text = self.go()
        self.assertEqual((code, len(self.issues())), (0, 0), text)
        os.remove(p)
        out = []
        D.close(self.b, out)
        self.assertEqual(([len(self.history(x)) for x in S.ORDER], len(self.issues()), self.asked('surveyor')), ([1] * 4, 1, 1), out)

    def test_a_broken_one_is_tried_again_before_the_next_run(self):
        clock(self)
        for again, want in ((True, 0), (False, 1)):
            with self.subTest(again):
                self.review(1)
                n = len(self.issues())
                with mock.patch.object(D, 'known', side_effect=ValueError('a bug')):
                    self.assertEqual(self.go()[0], 0)
                R.begin(self.b, 'Akaden', 'look again')
                real, calls = D.known, []

                def known(*a):
                    calls.append(a)
                    if not again and len(calls) == 1:
                        raise ValueError('a bug')
                    return real(*a)
                run = SN.load(self.b)['started']
                self.ahead += 1.1                                       # a run's name is the second it began
                with mock.patch.object(D, 'known', known):
                    code, text = self.go()
                self.assertEqual((code, self.ran()), (0, ['reviewer1']), text)
                self.assertIn('it is tried again before the new run', text)
                self.assertEqual('the new run begins without it' in text, not again)
                self.assertEqual([x['run'] == run for x in self.issues()[n:]], [True, False] if again else [False])
                self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')
                ops.fresh(self.b, 'Akaden', self.root)
                self.ahead += 1.1

    def test_a_run_that_ended_well_is_no_failed_one(self):
        """Its debrief broke when it had failed, and again at its end before it had begun."""
        self.settings(agentRetries=0)
        self.can('cartographer', 1, exit='1', **{'drawing.svg': TR.TS.PX_DRAWING})
        with mock.patch.object(D, 'known', side_effect=ValueError('a bug')):
            self.assertEqual(self.go()[0], 1)
        os.remove(os.path.join(self.canned.name, 'cartographer-r0', 'exit'))
        self.review(1)
        with mock.patch.object(D, '_go_on', side_effect=ValueError('a bug')):
            self.assertEqual(self.go()[0], 0)
        D.close(self.b, [])
        self.assertEqual([x['outcome'] for x in self.issues()], ['ended'])

    def test_stopped_while_a_broken_one_is_tried_again(self):
        self.review(1)
        with mock.patch.object(D, 'known', side_effect=ValueError('a bug')):
            self.assertEqual(self.go()[0], 0)
        with mock.patch.object(D, '_answers', side_effect=A.Stop('on purpose')), self.assertRaises(SystemExit):
            D.close(self.b, [])
        self.assertTrue(D.broken(self.b))

    def test_a_commit_that_failed_is_made_up_for(self):
        for again in (self.go, lambda: D.close(self.b, [])):
            with self.subTest(again):
                self.review(1)
                with mock.patch.object(D, '_commit', side_effect=A.Stop('git commit failed')):
                    code, text = self.go()
                self.assertEqual(code, 0, text)
                self.assertIn('debrief.json', self.git('status', '--porcelain', '--', 'zones'))
                again()
                self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')
                self.assertNotIn('uncommitted', SN.load(self.b))
                ops.fresh(self.b, 'Akaden', self.root)

    def test_whose_name_and_words_stay_in_git(self):
        self.settings(editor='Spalose', bot='art')
        self.says('cartographer', {**SAID, 'summary': 'The game art shows a bridge.'})
        self.review(1)
        self.go()
        e = self.history('cartographer')[0]
        self.assertEqual((e['editor'], e['bot'], e['summary']), ('Spalose', 'art', 'The game art shows a bridge.'))
        self.assertIn('The game [...] shows a bridge.', H.for_role(self.b, 'cartographer'))       # a sandbox may not have it
        self.settings(editor='', bot=' ')
        self.assertEqual(D._who(self.root), {'editor': None, 'bot': None})
        self.assertIn('null', ops._history(self.root)[1])

    def test_ids_of_its_sessions(self):
        self.says('cartographer', {**SAID, 'summary': 'Session 01f58eb2 and agent a1b2c3d4e5f6a7b8c, at 2f80c0f2.'})
        self.review(1)
        SN.ensure(self.b, self.root)
        doc = SN.load(self.b)
        SN.role_doc(doc, 'cartographer').update(session='01f58eb2-b063-4589-8c33-201ee02025ed', agent_id='a1b2c3d4e5f6a7b8c')
        SN.save(self.b, doc)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.history('cartographer')[0]['summary'], 'Session [session] and agent [session], at 2f80c0f2.')

    def test_the_answers_are_counted_as_they_come(self):
        self.settings(maxAgents=1)
        self.review(1)
        seen, real = [], U.Fake.fork

        def fork(how, b, role, *a):
            until(lambda: SN.load(b)['debrief'].get('answered') == len(seen))         # it is told a moment after the answer
            seen.append({k: SN.load(b)['debrief'].get(k) for k in ('state', 'asked', 'answered')})
            return real(how, b, role, *a)
        with mock.patch.object(U.Fake, 'fork', fork):
            self.go()
        self.assertEqual(seen, [{'state': 'running', 'asked': 4, 'answered': n} for n in range(4)])

    def test_what_only_mg_knows(self):
        self.can('surveyor', 1, exit='1 0', **{'trim.json': TR.TRIM})
        self.can('cartographer', 1, **{'drawing.svg': 'no svg'})
        self.can('cartographer', 2, **{'drawing.svg': TR.TS.PX_DRAWING})
        self.fail_with = ['decor.svg: broken']
        self.can('decorator', 2)
        self.review(1, [TR.MED])
        self.review(2, changes=TR.FIXED)
        SN.ensure(self.b, self.root)
        for s in (400, 500):
            SN.step(self.b, 'lock wait', time.time() - s, role='surveyor', behind='4711 mapgen 111')
        code, text = self.go()
        self.assertEqual(code, 0, text)
        got = {x['what'].split(':')[0]: x for x in self.issues()[0]['issues']}
        self.assertIn("The surveyor's session crashed", got)
        self.assertIn("mg refused the cartographer's output", got)
        self.assertIn('compose failed', got)
        self.assertIn('Review r0 sent the map back to the cartographer', got)
        wait = got["Waited for mg's lock for heavy or light steps 2 times"]
        self.assertEqual((wait['severity'], wait['cost'], wait['by']), ('medium', '15.0 min', 'mg'))
        self.assertNotIn('4711', json.dumps(got))


class Back(Base):
    """A finished map comes back: a new run, whose roles have the history and nothing else of the old one."""
    def note(self, role='cartographer'):
        N.add_note(self.b, role, {'id': 'gate', 'by': 'Akaden', 'kind': 'note', 'why': 'x', 'text': 'The gate is open.'})

    def test_the_next_run_gets_the_history(self):
        self.says('cartographer', SAID)
        self.review(1)
        self.assertEqual(self.go()[0], 0)
        first = SN.load(self.b)
        self.assertFalse(os.path.exists(os.path.join(S.folder_of(self.b, 'cartographer'), 'history.json')))
        with open(os.path.join(S.folder_of(self.b, 'cartographer'), 'scratch', 'old.py'), 'w') as fh:
            fh.write('print(1)')
        SN.put(self.b, started='2026-12-01T10:00:00')                   # else both began in one second
        p = H.path(self.b, 'cartographer')
        with open(p) as fh:
            text = fh.read()
        with open(p, 'w') as fh:
            fh.write(text.replace(first['started'], '2026-12-01T10:00:00'))
        self.note()
        self.review(1, remarks={'cartographer:gate': 'followed'})
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual(len([n for n in os.listdir(archive.archive_dir(self.root)) if n.endswith('.tar.xz')]), 1)
        box = S.folder_of(self.b, 'cartographer')
        got = read(os.path.join(box, 'history.json'))
        self.assertEqual([e['summary'] for e in got['entries']], ['Drew the floor.'])
        self.assertFalse({'editor', 'bot', 'cost_usd', 'model', 'run'} & set(got['entries'][0]))
        self.assertEqual(os.listdir(os.path.join(box, 'scratch')), [])
        self.assertIn('history.json: what earlier sessions of your role did', self.message('cartographer', 1))
        self.assertEqual(SN.load(self.b)['launcher'], 'fake')           # as the last run
        self.assertEqual(len(self.history('cartographer')), 2)
        self.assertEqual([len(self.history(r)) for r in ('surveyor', 'decorator')], [1, 2])      # who worked in it

    def test_a_run_from_before_the_debrief_is_over_too(self):
        self.review(1)
        self.assertEqual(self.go()[0], 0)
        SN.put(self.b, debrief=None, started=None)
        n = len(self.issues())
        self.assertEqual(self.go()[0], 0)                               # nothing to do: nothing is asked
        self.assertEqual((len(self.issues()), self.asked('surveyor')), (n, 1))
        self.note()
        self.assertIn('a new run', D.map_again(self.b))

    def test_review_leaves_it_over_and_run_begins_anew(self):
        self.review(1)
        self.assertEqual(self.go()[0], 0)
        R.begin(self.b, 'Akaden', 'look again')
        self.assertTrue(D.closed(self.b))
        code, text = self.go()
        self.assertEqual((code, self.ran()), (0, ['reviewer1']), text)

    def test_fresh_keeps_the_history_from_the_roles(self):
        self.review(1)
        self.assertEqual(self.go()[0], 0)
        ops.fresh(self.b, 'Akaden', self.root)
        self.assertEqual([sorted(x) for x in self.history('surveyor')][1], ['by', 'fresh'])
        self.assertIsNone(H.for_role(self.b, 'surveyor'))
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')
        H.add(self.b, 'surveyor', {'run': 'later', 'part': 1, 'date': '2026-12-23', 'summary': 'After it.'})
        self.assertEqual([e['summary'] for e in json.loads(H.for_role(self.b, 'surveyor'))['entries']], ['After it.'])
        self.assertEqual(H.mark_fresh(self.b, 'Akaden'), 1)
        self.assertEqual(H.mark_fresh(self.b, 'Akaden'), 0)

    def test_a_history_nobody_can_read_stops_nothing(self):
        with open(H.path(self.b, 'surveyor'), 'w') as fh:
            fh.write('{')
        with self.assertLogs('mapgen', 'WARNING'):
            self.assertIsNone(H.for_role(self.b, 'surveyor'))


class Failed(Base):
    def test_a_failed_run_is_debriefed_and_goes_on(self):
        self.settings(agentRetries=0)
        self.can('cartographer', 1, exit='1', **{'drawing.svg': TR.TS.PX_DRAWING})
        code, text = self.go()
        self.assertEqual(code, 1, text)
        doc = SN.load(self.b)
        self.assertEqual((doc['debrief']['state'], doc['debrief']['how'], doc['state']), ('done', 'failed', 'build'))
        self.assertFalse(D.closed(self.b))
        e = self.issues()[0]
        self.assertEqual((e['outcome'], e['issues'][0]['severity'], e['issues'][0]['by']), ('failed', 'critical', 'mg'))
        self.assertEqual(sum(x['severity'] == 'critical' for x in e['issues']), 1)
        os.remove(os.path.join(self.canned.name, 'cartographer-r0', 'exit'))
        self.review(1)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertNotIn('failed', SN.load(self.b))
        self.assertEqual([(x['part'], x['outcome']) for x in self.issues()], [(1, 'failed'), (2, 'ended')])
        self.assertEqual([(x['part'], x['outcome'], x['rounds']) for x in self.history('decorator')], [(2, 'ended', 1)])
        self.assertEqual([x['part'] for x in self.history('surveyor')], [1])        # nothing new to tell
        self.assertTrue(D.closed(self.b))

    def test_the_role_that_failed_tells_what_it_then_did(self):
        self.settings(agentRetries=0)
        self.can('cartographer', 1, exit='1', **{'drawing.svg': TR.TS.PX_DRAWING})
        self.assertEqual(self.go()[0], 1)
        self.assertIn('after your session was cut off in r0', D.prompt(self.b, 'cartographer'))
        os.remove(os.path.join(self.canned.name, 'cartographer-r0', 'exit'))
        self.says('cartographer', SAID)
        self.review(1)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertEqual([(x['part'], x['rounds'], x['summary']) for x in self.history('cartographer')],
                         [(1, 1, 'The cartographer did as it was told.'), (2, 1, 'Drew the floor.')])
        self.assertIsNotNone(self.history('cartographer')[1]['minutes'])
        self.assertIn('walls.svg had no south wall', [x['what'] for x in self.issues()[1]['issues']])

    def test_a_kill_between_writing_and_noting_loses_nothing(self):
        clock(self)
        for name in ('_commit', 'add_issues', 'step'):
            with self.subTest(name):
                self.settings(agentRetries=0)
                n = len(self.issues())
                self.can('cartographer', 1, exit='1', **{'drawing.svg': TR.TS.PX_DRAWING})
                mod = {'_commit': D, 'add_issues': H, 'step': SN}[name]
                real = getattr(mod, name)

                def die(*a, **kw):
                    got = real(*a, **kw)
                    if name != 'step' or a[1] == 'debrief':
                        raise KeyboardInterrupt
                    return got
                with mock.patch.object(mod, name, side_effect=die), self.assertRaises(KeyboardInterrupt):
                    self.go()
                os.remove(os.path.join(self.canned.name, 'cartographer-r0', 'exit'))
                self.review(1)
                code, text = self.go()
                self.assertEqual(code, 0, text)
                self.assertEqual([(x['part'], x['outcome']) for x in self.issues()[n:]], [(1, 'failed'), (2, 'ended')])
                self.assertEqual([x['part'] for x in SN.load(self.b)['steps'] if x['step'] == 'debrief'], [1, 2])
                self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')
                ops.fresh(self.b, 'Akaden', self.root)
                self.ahead += 1.1                                       # a run's name is the second it began

    def test_an_ordinary_decision_is_not_critical(self):
        SN.ensure(self.b, self.root)
        for more, want in (({'decision': 'the reviewer did not look'}, 'medium'), ({'decision': 'an older one'}, 'critical'), ({}, 'critical')):
            SN.put(self.b, **{'failed': 'the reviewer did not look', 'decision': None, **more})
            got = [x['severity'] for x in D.known(self.b, SN.load(self.b))]
            self.assertEqual(got, [want])
        with mock.patch.object(A, 'next_step', return_value={'step': 'coordinator', 'why': 'sent 9 times', 'commands': []}):
            A.advance(self.b, self.root)
        self.assertEqual(SN.load(self.b)['decision'], SN.load(self.b)['failed'])

    def test_the_same_failure_is_told_once(self):
        self.can('cartographer', 1, **{'drawing.svg': 'no svg'})
        for k in range(2, 6):
            self.can('cartographer', k, **{'drawing.svg': 'no svg'})
        self.assertEqual(self.go()[0], 1)
        self.assertEqual(self.go()[0], 1)
        self.assertEqual((len(self.issues()), len(self.history('cartographer'))), (1, 1))

    def test_a_missing_login_and_a_stop_only_interrupt(self):
        self.can('surveyor', 1, exit='1', **{'reply.txt': 'Not logged in', 'trim.json': TR.TRIM})
        self.assertEqual(self.go()[0], 1)
        self.assertEqual((self.issues(), self.asked('surveyor')), ([], 0))

    def next(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            cli.print_next(self.b)
        return out.getvalue()

    def test_a_run_that_will_not_go_on_is_closed(self):
        self.can('surveyor', 1, exit='1', **{'reply.txt': 'Not logged in', 'trim.json': TR.TRIM})
        self.assertEqual(self.go()[0], 1)
        out = []
        U.stop(self.b)
        self.assertIn('stopped on purpose', self.next())
        D.close(self.b, out)
        self.assertTrue(D.closed(self.b), out)
        self.assertNotIn('goes on', self.next())
        self.assertEqual(len(self.issues()), 1)
        os.remove(os.path.join(self.canned.name, 'surveyor-r0', 'exit'))
        self.review(1)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.assertIn('a new run', text)

    def test_setup(self):
        mock.patch.stopall()
        said, seen = [], []

        def stages(cmd, **kw):
            said.append(SN.load(self.b)['setup']['at'])
            return mock.Mock(returncode=0, stdout='', stderr='')
        with mock.patch('subprocess.run', side_effect=stages):
            U.run_setup(self.b, [], self.root)
        self.assertEqual((said, SN.load(self.b)['state'], 'setup' in SN.load(self.b)), (['geometry'], 'setup', False))
        with mock.patch.object(cli, 'run_stage', side_effect=lambda s, b, c: seen.append((SN.load(self.b)['setup']['at'], s))), \
                mock.patch.object(cli, 'Bundle', return_value=self.b), mock.patch('tools.mapgen.made.record'), \
                mock.patch('tools.mapgen.made.forget'):
            with mock.patch('tools.mapgen.loss.lines', side_effect=lambda b, c: seen.append((SN.load(b)['setup']['at'], 'loss')) or []):
                cli.run_all('900', None, told=True)
        self.assertEqual(seen.pop([s for _, s in seen].index('loss')), ('floor', 'loss'))
        self.assertEqual([s for _, s in seen], cli.STAGES[:cli.STAGES.index('brief') + 1])
        self.assertEqual(list(SN.load(self.b)['setup']['parts']), ['brief', 'floor', 'geometry', 'texture'])
        for f in (SN.ONE_BASED, SN.FORMAT):      # a run.json of before 2026-12-22, `data` its setup; a /2 one if mg saved it since
            doc = {**SN.load(self.b), 'format': f, 'state': 'data', 'steps': [{'step': 'data', 'start': 'x', 's': 1, 'ok': True}]}
            with open(SN.path(self.b), 'w', encoding='utf-8') as fh:
                json.dump(doc, fh)
            with self.subTest(f):
                self.assertEqual((SN.load(self.b)['state'], SN.load(self.b)['steps'][0]['step']), ('setup', 'setup'))
                self.assertFalse(U.data_due(self.b))


class Reading(unittest.TestCase):
    def test_the_answer(self):
        got = D.read('Here it is:\n```json\n' + json.dumps(SAID) + '\n```')
        self.assertEqual([x['severity'] for x in got['issues']], ['critical', 'low'])
        self.assertIsNone(got['issues'][0]['cost'])
        self.assertEqual(D.read('{"summary": "x", "issues": ["slow"], "choices": null}')['issues'],
                         [{'severity': 'medium', 'what': 'slow', 'where': None, 'cost': None}])
        for bad in ('', None, 'no', '{"summary": ""}', '[1]', '{"summary": "x"'):
            with self.assertRaises(D.Bad):
                D.read(bad)

    def test_clean(self):
        box = os.path.abspath('/work/box').replace(os.sep, '/')                # with its drive on Windows
        for said, want in (('/work/box/out/a.svg in /work/box', 'out/a.svg in the folder'),
                           ('see /home/me/x.py, or C:\\Users\\me\\y', 'see [path], or [path]'),
                           ('session 01f58eb2-b063-4589-8c33-201ee02025ed', 'session [session]'),
                           ('a wall at (400, 200) / 3 of 4, out/a.svg', 'a wall at (400, 200) / 3 of 4, out/a.svg'),
                           ('https://example.org/home/x', 'https://example.org/home/x'), ('me@example.org', '[email]'),
                           ('file:///home/me/x!', '[path]'), ('at /c/Users/Me/x now', 'at [path] now'), ('in /data/work/x', 'in [path]'),
                           ('in /workspace/x', 'in [path]'), ('-home-me-orca-workspaces is', '[path] is'),
                           ('C--Users-Me-x', '[path]'), ('by agent-a1b2c3d4e5f6a7b8c', 'by [session]'),
                           ('C:\\Program Files (x86)\\PlayOnline\\FFXI\\ROM\\1.DAT is', '[path] is'),
                           ('/mnt/c/Program Files (x86)/PlayOnline/x is', '[path] is'), ('C:\\Users\\Me Too\\x', '[path]'),
                           ('C:/Users/Me Too/x is 3/4', '[path] is 3/4'), ('the top-home-end, well-data', 'the top-home-end, well-data'),
                           ('F001: /svg/g[2]/path, 1/2 of out/data/x', 'F001: /svg/g[2]/path, 1/2 of out/data/x')):
            self.assertEqual(H.clean(said.replace('/work/box', box), ('/work/box',)), want)
        with mock.patch.object(H.os, 'path', ntpath), mock.patch.object(H.os, 'sep', '\\'):
            for at in ('C:\\work\\box\\', 'C:/work/box/', '/c/work/box/'):
                self.assertEqual(H.clean(f'{at}out in {at[:-1]}', ('C:\\work\\box',)), 'out in the folder')
        self.assertIn('Do not quote the game', D.PROMPT)

    def test_an_entry_is_a_line_and_two_branches_keep_both(self):
        with tempfile.TemporaryDirectory() as d:
            git = lambda *a, ok=True: subprocess.run(['git', '-C', d, '-c', 'user.name=x', '-c', 'user.email=x@example.org', *a],
                                                     capture_output=True, text=True, check=ok).stdout
            b = mock.Mock(zone=os.path.join(d, 'zones', '900', '0'), map='900/0')
            for first in (True, False):           # the file is new on both branches; then it was there
                git('init', '-q', '-b', f'main{first}') if first else git('checkout', '-q', '-b', 'mainFalse')
                git('commit', '-q', '--allow-empty', '-m', 'x')
                for side in 'ab':
                    git('checkout', '-q', '-b', f'{side}{first}', f'main{first}')
                    H.add(b, 'surveyor', {'run': f'{side}{first}', 'part': 1, 'summary': 'one\ntwo'})
                    H.add_issues(900, {'run': f'{side}{first}', 'part': 1, 'maps': [f'900/{side}']}, d)
                    git('add', '-A')
                    git('commit', '-q', '-m', side)
                git('merge', f'a{first}', ok=False)
                for p in (H.path(b, 'surveyor'), H.issues_path(900, d)):
                    with open(p) as fh:
                        text = fh.read()
                    self.assertIn('<<<<<<<', text)
                    text = ''.join(x for x in text.splitlines(True) if x[:7] not in ('<<<<<<<', '=======', '>>>>>>>'))
                    with open(p, 'w') as fh:
                        fh.write(text)
                    want = ['bTrue', 'aTrue'] + ([] if first else ['bFalse', 'aFalse'])
                    self.assertEqual([x['run'] for x in H._entries(p) if x['run'] != 'later'], want)
                    if not first:                 # with its commas in place, no repair is needed
                        json.loads(text)
                H.add(b, 'surveyor', {'run': 'later', 'part': 1})
                read(H.path(b, 'surveyor'))       # written right again
                H._append(H.path(b, 'surveyor'), {}, {}, lambda x: True)
                with open(H.path(b, 'surveyor')) as fh:
                    lines = fh.read().splitlines()
                self.assertEqual(len(lines), 2 + len(H.entries(b, 'surveyor')))
                git('checkout', '-q', '--', H.path(b, 'surveyor'), ok=False)
                git('add', '-A')
                git('commit', '-q', '-m', 'merged')

    def test_a_file_of_the_first_layout_is_read(self):
        doc = {'format': H.FORMAT, 'entries': [{'run': 'x', 'part': 1}]}
        self.assertEqual(H.parse(N._text(doc)), doc)


class Zone(TZ.Zone):
    IDS = (1, 2)

    def setUp(self):
        super().setUp()
        U.Fake.asked.clear()

    def test_one_entry_for_the_zone_after_its_review(self):
        clock(self)
        self.zone_says(1, [TZ.on('900/1', TZ.MED)])
        self.can('reviewer', 2, 1, **{'review-delta.json': json.dumps(TV.delta(changes=TR.FIXED))})
        self.zone_says(2, changes=[{'id': 'F001', 'status': 'fixed', 'why': 'they meet'}])
        self.assertEqual(self.zone(), 0, '\n'.join(self.lines))
        doc = ZR.load(self.z)
        got = H.issues('900', self.root)
        self.assertEqual([(x['run'], x['maps'], x['outcome'], x['sessions']) for x in got],
                         [(doc['started'], ['900/1', '900/2'], 'ended', 9)])
        self.assertEqual((doc['state'], doc['debrief']['sessions'], doc['debrief']['s'] >= 0), ('ended', 9, True))
        self.assertEqual(max(U.Fake.asked.values()), 1)                 # the map that was sent back too: one debrief
        self.assertEqual([len(H.entries(self.map(i), 'cartographer')) for i in (1, 2)], [1, 1])
        self.assertEqual(H.entries(self.map(1), 'cartographer')[0]['rounds'], 2)
        self.assertEqual(len(H.entries(self.z, Z.ROLE)), 1)
        self.assertTrue(all(D.closed(b) for b in (self.map(1), self.map(2), self.z)))
        self.assertIn('| mg debrief |', U.timings_md(self.map(1)))
        # again with nothing to do: the same run; with a note: a new one, for that map and the zone review
        self.assertEqual(self.zone(), 0)
        self.assertEqual((len(H.issues('900', self.root)), ZR.load(self.z)['started']), (1, doc['started']))
        with open(os.path.join(self.map(2).zone, 'map.svg')) as fh:
            before = fh.read()
        N.add_note(self.map(2), 'cartographer', {'id': 'gate', 'by': 'Akaden', 'kind': 'note', 'why': 'x', 'text': 'Open.'})
        self.can('cartographer', 1, 2, **{'drawing.svg': TR.TS.PX_DRAWING.replace('L80,320', 'L80,330')})
        self.can('reviewer', 1, 2, **{'review-delta.json': json.dumps(TV.delta(remarks={'cartographer:gate': 'followed'}))})
        self.zone_says(1)
        self.launched = []
        self.ahead += 1.1                                               # a run's name is the second it began
        self.assertEqual(self.zone(), 0, '\n'.join(self.lines))
        self.assertEqual(self.launched[:3], ['900/2:cartographer1', '900/2:decorator1', '900/2:reviewer1'])
        self.assertEqual(self.launched[3:], ['900:zone-reviewer1'] if before else [])
        self.assertEqual([x['maps'] for x in H.issues('900', self.root)], [['900/1', '900/2'], ['900/2']])
        names = os.listdir(archive.archive_dir(self.root))
        self.assertEqual(sorted(n.split('-', 3)[3] for n in names if n.endswith('.tar.xz')), ['900-2.tar.xz', '900-zone.tar.xz'])

    def test_a_map_of_an_open_zone_run_waits_for_its_debrief(self):
        self.can('decorator', 1, 2, exit='1')
        self.assertEqual(self.zone(), 1)
        got = H.issues('900', self.root)
        self.assertEqual([(x['outcome'], x['maps']) for x in got], [('failed', ['900/1', '900/2'])])
        self.assertEqual((D.closed(self.map(1)), D.closed(self.map(2)), D.closed(self.z)), (False, False, False))
        self.assertEqual(SN.load(self.map(1))['debrief']['state'], 'due')
        self.assertTrue(D.zone_open(self.map(2)))
        self.assertEqual(self.zone(), 1)                                # the same failure with more tries: the next part
        ZR.stop('900', self.root)
        self.assertEqual(ZR.status('900', self.root)[-1], 'the run was stopped on purpose; `mapgen run 900` goes on')
        out = ZR.close('900', self.root)
        self.assertTrue(all(D.closed(b) for b in (self.map(1), self.map(2), self.z)), out)
        self.assertEqual(ZR.status('900', self.root)[-1], 'its run is closed; `mapgen run 900` begins a new one')
        self.assertFalse(D.zone_open(self.map(2)))

    def sent_back(self, k):
        """The zone reviewer's looks from its `k`th on: map 1 goes back once."""
        self.zone_says(k, [TZ.on('900/1', TZ.MED)])
        self.can('reviewer', 2, 1, **{'review-delta.json': json.dumps(TV.delta(changes=TR.FIXED))})
        self.zone_says(k + 1, changes=[{'id': 'F001', 'status': 'fixed', 'why': 'they meet'}])

    def went_on(self, launched):
        run = SN.load(self.map(1))['started']
        self.launched = []
        self.assertEqual(self.zone(), 0, '\n'.join(self.lines))
        self.assertEqual(self.launched, launched)
        self.assertEqual(SN.load(self.map(1))['started'], run)
        self.assertFalse(os.path.isdir(archive.archive_dir(self.root)) and os.listdir(archive.archive_dir(self.root)))
        self.assertTrue(all(D.closed(b) for b in (self.map(1), self.map(2), self.z)))

    def test_a_finished_map_goes_on_in_its_sessions_after_another_failed(self):
        self.can('decorator', 1, 2, exit='1')
        self.zone_says(1)
        self.assertEqual(self.zone(), 1)
        os.remove(os.path.join(self.canned.name, '2', 'decorator-r0', 'exit'))
        k = 1 + len(SN.runs(self.z, Z.ROLE))
        self.sent_back(k)
        self.went_on(['900/2:decorator1', '900/2:reviewer1', f'900:zone-reviewer{k}', '900/1:cartographer2', '900/1:decorator2',
                      '900/1:reviewer2', f'900:zone-reviewer{k + 1}'])
        self.assertEqual([(x['part'], x['rounds']) for x in H.entries(self.map(1), 'cartographer')], [(1, 1), (2, 1)])

    def test_and_after_the_zone_reviewer_failed(self):
        self.can(Z.ROLE, 1, 'zone', exit='1')
        self.assertEqual(self.zone(), 1)
        self.assertFalse(D.closed(self.map(1)))
        os.remove(os.path.join(self.canned.name, 'zone', 'zone-reviewer-r0', 'exit'))
        self.sent_back(1)
        self.went_on(['900:zone-reviewer1', '900/1:cartographer2', '900/1:decorator2', '900/1:reviewer2', '900:zone-reviewer2'])
        self.assertEqual([x['part'] for x in H.entries(self.map(2), 'cartographer')], [1])

    def test_the_zone_reviewer_starts_with_nothing_once_every_map_does(self):
        self.zone_says(1)
        self.assertEqual(self.zone(), 0)
        has = lambda: H.for_role(self.z, Z.ROLE) is not None
        self.assertTrue(has())
        ops.fresh(self.map(1), 'Akaden', self.root)
        self.assertTrue(has())
        H.mark_zone_fresh(self.map(1), 'Akaden')                        # again: nothing more
        self.assertEqual(len(H.entries(self.z, Z.ROLE)), 2)
        said = ops.fresh(self.map(2), 'Akaden', self.root)
        self.assertFalse(has(), said)
        self.assertIn('the zone reviewer starts without', '\n'.join(said))
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')
        H.add(self.z, Z.ROLE, {'run': 'later', 'part': 1, 'summary': 'After it.'})
        ops.fresh(self.map(1), 'Akaden', self.root)
        self.assertEqual([e['summary'] for e in json.loads(H.for_role(self.z, Z.ROLE))['entries']], ['After it.'])

    def test_debrief_of_a_zone_that_will_not_go_on(self):
        """The state and the count for the watch page; the maps' runs are free, and what one does meanwhile is untold."""
        self.settings(maxAgents=1)
        self.can('decorator', 1, 2, exit='1')
        seen, real, b = [], U.Fake.fork, self.map(2)
        with mock.patch.object(D, 'debrief', return_value=None):
            self.assertEqual(self.zone(), 1)
        self.assertEqual(H.issues('900', self.root), [])
        first = []

        def free():                               # the debrief has the map's lock for moments only
            try:
                with U._flock(osys.run_lock(b.root), wait=False):
                    if len(seen) == 1:
                        SN.start_run(b, 'cartographer', None)
                    return True
            except A.Stop:
                return False

        def fork(how, bundle, role, *a):
            if not seen:
                first.append(ZR.load(self.z)['debrief'])
            until(lambda: ZR.load(self.z)['debrief']['answered'] == len(seen))        # it is told a moment after the answer
            doc = ZR.load(self.z)
            seen.append((doc['state'], doc['debrief']['asked'], doc['debrief']['answered']))
            until(free)
            return real(how, bundle, role, *a)
        with mock.patch.object(U.Fake, 'fork', fork):
            out = ZR.close('900', self.root)
        self.assertEqual(seen, [('debrief', len(seen), n) for n in range(len(seen))])
        self.assertEqual((first[0]['asked'], first[0]['answered']), (len(seen), 0))   # there before the first copy starts
        doc = ZR.load(self.z)
        self.assertEqual((doc['state'], doc['debrief']['asked'], doc['debrief']['answered']), ('ended', len(seen), len(seen)))
        self.assertIn('900/2: its run went on meanwhile and stays open', out)
        self.assertEqual((D.closed(self.map(1)), D.closed(b), D.to_ask(b)), (True, False, ['cartographer']))

    def settings(self, **more):
        p = os.path.join(self.root, 'local.settings.json')
        own = read(p)
        with open(p, 'w') as fh:
            json.dump({**own, **more}, fh)

    def test_a_zones_debrief_that_broke_is_tried_again(self):
        self.zone_says(1)
        with mock.patch.object(D, 'known', side_effect=ValueError('a bug')):
            self.assertEqual(self.zone(), 0)
        self.assertEqual((H.issues('900', self.root), ZR.load(self.z)['debrief']['error']), ([], 'ValueError: a bug'))
        out = ZR.close('900', self.root)
        self.assertEqual([(x['outcome'], x['maps'], x['sessions']) for x in H.issues('900', self.root)],
                         [('ended', ['900/1', '900/2'], 9)], out)
        self.assertEqual(max(U.Fake.asked.values()), 1)

    def test_and_before_the_next_zone_run(self):
        clock(self)
        self.zone_says(1)
        with mock.patch.object(D, 'known', side_effect=ValueError('a bug')):
            self.assertEqual(self.zone(), 0)
        run = ZR.load(self.z)['started']
        N.add_note(self.map(2), 'cartographer', {'id': 'gate', 'by': 'Akaden', 'kind': 'note', 'why': 'x', 'text': 'Open.'})
        self.can('reviewer', 1, 2, **{'review-delta.json': json.dumps(TV.delta(remarks={'cartographer:gate': 'followed'}))})
        self.ahead += 1.1
        self.assertEqual(self.zone(), 0, '\n'.join(self.lines))
        got = H.issues('900', self.root)
        self.assertEqual([(x['run'] == run, x['outcome'], x['maps']) for x in got],
                         [(True, 'ended', ['900/1', '900/2']), (False, 'ended', ['900/2'])])

    def test_what_was_ready_does_not_cover_a_maps_new_run(self):
        self.zone_says(1)
        with mock.patch.object(D, '_commit_ready', side_effect=ValueError('a bug')):
            self.assertEqual(self.zone(), 0)
        doc = SN.load(self.map(2))
        SN.save(self.map(2), {**doc, 'started': 'a new run', 'state': 'review'})
        ZR.close('900', self.root)
        self.assertEqual([len(H.entries(self.map(i), 'cartographer')) for i in (1, 2)], [1, 2])
        self.assertEqual(H.entries(self.map(2), 'cartographer')[1]['run'], 'a new run')

    def test_early_answers_hold_while_the_map_stands(self):
        b = self.map(1)
        U.launcher_of(b, 'fake', os.path.join(self.canned.name, '1'), self.root)
        SN.start_run(b, 'surveyor', None)
        SN.update_run(b, 'surveyor', launched='fake', finished=SN.stamp(time.time()), end=SN.now())
        SN.set_state(b, 'ended', debrief={'state': 'due'})
        early = D.Early([b], every=9)
        now = time.time()
        self.assertEqual([early.look(now + 60 * m) for m in (10, 61, 52, 53)], [[], [], [('900/1', 'surveyor')], []])
        self.assertIsNotNone(D.saved(b, 'surveyor'))
        self.assertEqual(D.told(b), {})
        SN.set_state(b, 'review', end=None)                             # sent back
        self.assertNotIn('debrief', SN.load(b))
        SN.start_run(b, 'surveyor', None)
        self.assertIsNone(D.saved(b, 'surveyor'))                       # asked again at the end


FORK = r'''#!{python}
import json, os, sys, time
a = sys.argv[1:]
top = os.environ['CLAUDE_CONFIG_DIR']
with open(os.path.join(top, 'forks'), 'a') as fh:
    fh.write(json.dumps(dict(args=a, cwd=os.getcwd())) + '\n')
how = open(os.path.join(top, 'how')).read()
if how == 'slow':
    time.sleep(30)
if how == 'limit':
    print(json.dumps(dict(result="You've hit your 5-hour limit", is_error=True, api_error='usage_limit_reached')))
    sys.exit(1)
if how == 'error':
    sys.exit('overloaded')
print(json.dumps(dict(result=json.dumps(dict(summary='Done.', issues=[])), is_error=False, total_cost_usd=1.25, usage=dict(
    input_tokens=2, cache_read_input_tokens=100000, output_tokens=1000, cache_creation_input_tokens=0),
    modelUsage={{'claude-opus-5-6': dict(costUSD=1.24), 'claude-haiku-5-5': dict(costUSD=0.01)}})))
'''


class Fork(Base):
    def setUp(self):
        super().setUp()
        self.home = os.path.join(self.root, 'claude')
        os.makedirs(os.path.join(self.home, 'bin'))
        os.makedirs(os.path.join(self.home, 'projects', 'x'))
        exe = os.path.join(self.home, 'bin', 'claude')
        standin.program(exe, FORK.replace('{python}', sys.executable).replace('{{', '{').replace('}}', '}'))
        p = mock.patch.dict(os.environ, {'PATH': os.path.join(self.home, 'bin') + os.pathsep + os.environ['PATH'],
                                         'CLAUDE_CONFIG_DIR': self.home})
        p.start()
        self.addCleanup(p.stop)
        SN.ensure(self.b, self.root)
        SN.put(self.b, launcher='claude-p')
        SN.start_run(self.b, 'surveyor', None)
        SN.update_run(self.b, 'surveyor', launched='claude-p', cost_usd=1.2, wall_s=60, account=U.L.account(),
                      session_total={'session': 'an-id', 'usd': 1.2, 'api_ms': 1})
        doc = SN.load(self.b)
        doc['roles']['surveyor']['session'] = 'an-id'
        SN.save(self.b, doc)
        self.log = os.path.join(self.home, 'projects', 'x', 'an-id.jsonl')
        with open(self.log, 'w') as fh:
            fh.write('{}\n')
        os.makedirs(S.folder_of(self.b, 'surveyor'))
        self.how('')

    def how(self, text):
        with open(os.path.join(self.home, 'how'), 'w') as fh:
            fh.write(text)

    def forks(self):
        p = os.path.join(self.home, 'forks')
        if not os.path.exists(p):
            return []
        with open(p) as fh:
            return [json.loads(x) for x in fh]

    def test_a_copy_is_asked_with_the_flags_of_its_session(self):
        before = SN.load(self.b)
        x = D.ask(self.b, 'surveyor')
        self.assertEqual((x['answer']['summary'], x['cost_usd'], x['model']), ('Done.', 0.040008, 'claude-opus-5-6'))
        self.assertEqual(SN.load(self.b), before)                       # no run, session or cost of the role
        a, own = self.forks()[0], U.ClaudeP().command(self.b, 'surveyor', D.prompt(self.b, 'surveyor'), 'an-id', False, self.root)
        i = own.index('--settings') + 1
        rules = read(a['args'][i - 1])
        self.assertEqual(a['args'][:i - 1] + a['args'][i:], own[1:i] + own[i + 1:-1] + ['--fork-session', '--no-session-persistence',
                                                                                         own[-1]])
        self.assertEqual(rules['permissions'], read(own[i])['permissions'])
        self.assertIn('exit 2', rules['hooks']['PreToolUse'][0]['hooks'][0]['command'])
        self.assertEqual(a['cwd'], os.path.realpath(S.folder_of(self.b, 'surveyor')))

    def test_a_copy_waits_for_a_place_in_its_turn(self):
        self.settings(maxAgents=1)
        busy, order, poll = PL.take(self.root, {'map': '1', 'role': 'reviewer'}), [], mock.patch.object(PL, 'POLL', 0.02)
        poll.start()
        self.addCleanup(poll.stop)
        copy = threading.Thread(target=lambda: order.append(D.ask(self.b, 'surveyor').get('answer') and 'copy'))
        copy.start()
        until(lambda: PL.look(self.root)['waiting'])

        def role():                               # it comes later, so it goes after the copy
            p = PL.take(self.root, {'map': '2', 'role': 'reviewer'})
            order.append(len(self.forks()))
            p.close()
        t = threading.Thread(target=role)
        t.start()
        until(lambda: len(PL.look(self.root)['waiting']) == 2)
        self.assertEqual([x['map'] for x in PL.look(self.root)['waiting']], ['900/0', '2'])
        self.assertEqual(self.forks(), [])
        busy.close()
        t.join(60), copy.join(60)
        self.assertEqual(sorted(order, key=str), [1, 'copy'])
        # no place in time: the notes; stopped on purpose: the run stops in its debrief, and goes on in it
        busy = PL.take(self.root, {'map': '1', 'role': 'reviewer'})
        self.addCleanup(busy.close)
        said = []
        with mock.patch('builtins.print', side_effect=lambda *a, **kw: said.append(a[0])), mock.patch.object(D, 'SAY_WAIT', 0.1):
            look = D._looker(self.b, time.time(), 0.8)
            for _ in range(2):
                self.assertEqual(D.ask(self.b, 'surveyor', look)['why'], 'no slot was free for 0 min')
        self.assertEqual([x.split(', until')[0] for x in said], ['900/0: the debrief waits for a slot'])
        os.remove(D._saved_path(self.b, 'surveyor'))
        stop = threading.Thread(target=lambda: (until(lambda: PL.look(self.root)['waiting']), U.stop(self.b)))
        stop.start()
        with mock.patch.object(D, 'PLACE_WAIT', 60), self.assertRaises(A.Stop):
            D.debrief(self.b, [(self.b, D.ENDED)], [])
        stop.join()
        busy.close()                              # before the folder goes: Windows removes no open file

    def test_when_it_cannot_be_asked(self):
        def why():
            n = len(self.forks())
            return D.ask(self.b, 'surveyor')['why'], len(self.forks()) - n
        self.how('error')
        self.assertEqual(why(), ('exit 1: overloaded', 2))              # one retry at most
        self.how('limit')
        self.assertEqual(why(), ('a usage limit', 1))
        self.how('slow')
        with mock.patch.object(D, 'TIMEOUT', 0.5), mock.patch.object(D, 'TRIES', 1):
            t0 = time.time()
            self.assertEqual(why()[0], 'it gave no answer in 0.5 s')
            self.assertLess(time.time() - t0, 10)
        self.how('')
        with mock.patch('tools.mapgen.limits.account', return_value='other'):
            self.assertEqual(why(), ("its session was another claude account's", 0))
        os.remove(self.log)
        self.assertEqual(why(), ('the transcript of its session is gone', 0))
        SN.update_run(self.b, 'surveyor', launched='agent-tool')
        self.assertEqual(why(), ('its session was started by hand', 0))


class Settings(unittest.TestCase):
    def test_a_name_is_no_address(self):
        ok = config.SETTINGS['editor'][0]
        self.assertEqual([ok(v) for v in (None, 'Akaden', '', 'me@example.org', 3)], [True, True, True, False, False])


if __name__ == '__main__':
    unittest.main()
