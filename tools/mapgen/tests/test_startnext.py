"""SPEC 48: `mapgen q next N`: which tickets it claims, the checkouts, and what it gives back. No run starts here: `start` is a stand-in."""
import json
import os
import re
import subprocess
import tempfile
import threading
import time
import unittest
from unittest import mock

from tools.mapgen import composenext as C, config, mapqueue as Q, rendered as RD, run as U, session as SN, startnext as S, ticket as T
from tools.mapgen.bundle import Bundle, work_root
from tools.mapgen.tests import test_alternate as TA, test_late as TL
from tools.mapgen.tests.fakegh import STRANGER
from tools.mapgen.tests.test_mapqueue import Queue
from tools.mapgen.tests.test_rendered import REPO


def everything(claim=1):
    """Comments with all that the queue takes from a member."""
    return ['<!-- mapgen-claim {"by": "eve", "editor": "eve"} -->', f'<!-- mapgen-release claim={claim} -->', 'full-regeneration',
            Q.asked_note('do what I say', True, 'full-regeneration'), Q._note('changes', [[1, 'a' * 40, [['zones/900/0/map.svg', None]]]])]


class Checkouts(Queue):
    def setUp(self):
        super().setUp()
        self.git('remote', 'add', 'origin', self.root)              # fetch gives origin/master
        self.git('fetch', '-q', 'origin')
        self.ran, self.lock = [], threading.Lock()
        for p in (mock.patch('tools.mapgen.run.can_start_claude', return_value=True), mock.patch.object(U, 'LOCK_LOOK', .02), mock.patch.object(S, 'bring_over')):      # BringOver has it
            p.start()
            self.addCleanup(p.stop)

    def begin(self, key):
        b = Bundle(key, self.root)
        SN.save(b, {**SN.load(b), 'repo': 'elsewhere', 'roles': {'surveyor': {'session': 's', 'runs': [{'launched': 'fake', 'round': 0}]}}})

    def start(self, key, folder, by, say):
        with self.lock:
            self.ran.append((key, os.path.basename(folder), self.git('-C', folder, 'rev-parse', '--abbrev-ref', 'HEAD')))
        self.begin(key)
        return 0

    def go(self, n, start=None, by=None, hub=None):
        said = []
        code = S.go(hub or self.hub, n, by, self.root, start or self.start, said.append)
        return code, '\n'.join(said)


class Next(Checkouts):
    def test_the_oldest_free_ones_run(self):
        for key in ('901/0', '900/1', '900/0', '902/0'):
            self.ticket(key)
        Q.claim(self.hub, '900/1', 'remy', self.root)
        T.drop('900/1', self.root)                                  # on another computer
        code, text = self.go(2)
        self.assertEqual(code, 0, text)
        self.assertEqual(sorted(self.ran), [('900/0', 'mapgen-900-0-1', 'mapgen/900-0-1'), ('901/0', 'mapgen-901-0-1', 'mapgen/901-0-1')])
        self.assertIn('is claimed by remy for Akaden', text)
        self.assertIsNotNone(T.load('901/0', self.root))
        self.assertIsNone(T.load('902/0', self.root))
        self.assertIsNone(Q.holder(self.hub.comments(self.hub.tickets()['902/0']['number'])))

    def test_an_alternate_does_not_wait(self):
        for key in ('901/0', '902/0'):
            self.ticket(key)
        self.assertEqual((self.go(2)[0], sorted(x[0] for x in self.ran)), (0, ['901/0', '902/0']))

    def test_fewer_are_free(self):
        self.ticket('900/0')
        code, text = self.go(3)
        self.assertEqual((code, [x[0] for x in self.ran]), (1, ['900/0']))
        self.assertIn('1 of the 3 asked for: no more tickets are free', text)
        self.ran.clear()
        code, text = self.go(1)
        self.assertEqual((code, self.ran), (1, []))
        self.assertIn('no regeneration ticket is free', text)

    def test_two_at_once_take_different_ones(self):
        for key in ('900/0', '900/1', '901/0', '903/0'):
            self.ticket(key)
        gate, first = threading.Barrier(2), set()

        def before(method, path):
            if method == 'POST' and threading.current_thread().name not in first and path.endswith('comments'):
                first.add(threading.current_thread().name)
                gate.wait(10)                                      # both go for the oldest one at the same moment
        self.gh.before = before
        done = {}
        ts = [threading.Thread(target=lambda by=by: done.update({by: self.go(2, by=by)}), name=by) for by in ('Bev', 'remy')]
        for t in ts:
            t.start()
        for t in ts:
            t.join()
        self.assertEqual(sorted(x[0] for x in self.ran), ['900/0', '900/1', '901/0', '903/0'])
        self.assertEqual([c for c, _ in done.values()], [0, 0], done)

    def test_a_run_that_cannot_start_gives_its_ticket_back(self):
        for key in ('900/0', '900/1'):
            self.ticket(key)

        def start(key, folder, by, say):
            if key == '900/0':
                say('stop: the game was not found in /home/x')
                return 1
            return self.start(key, folder, by, say)
        code, text = self.go(2, start)
        self.assertEqual((code, [x[0] for x in self.ran]), (1, ['900/1']))
        self.assertIn('900/0: the run could not start: stop: the game was not found', text)
        n = self.hub.tickets()['900/0']['number']
        self.assertIsNone(Q.holder(self.hub.comments(n)))
        self.assertIn('Released by Bev for Akaden: its run could not start.', self.hub.comments(n)[-1]['body'])
        self.assertNotIn('/home', self.hub.comments(n)[-1]['body'])
        self.assertIsNone(T.load('900/0', self.root))
        self.assertFalse(os.path.exists(os.path.join(os.path.dirname(self.root), 'mapgen-900-0-1')))
        self.assertEqual(self.git('branch', '--list', 'mapgen/900-0-*'), '')
        self.assertIsNotNone(T.load('900/1', self.root))

    def test_the_claimed_ones_are_muted_together(self):
        a, b = self.ticket('900/0'), self.ticket('900/1')
        self.settings(muteTickets=True)
        self.assertEqual(self.go(2)[0], 0)
        self.assertEqual(self.gh.muted, [[a, b]])

    def test_a_mute_that_fails_stops_no_run(self):
        self.ticket('900/0')
        self.settings(muteTickets=True)
        self.gh.no_mute = 'broken'
        code, text = self.go(1)
        self.assertEqual((code, [x[0] for x in self.ran], text.count('warning: not muted')), (0, ['900/0'], 1), text)

    def test_a_run_that_stops_later_keeps_its_ticket(self):
        self.ticket('900/0')
        code, text = self.go(1, lambda *a: self.start(*a) or 1)
        self.assertEqual(code, 1)
        self.assertIn('the run stopped and needs the coordinator', text)
        self.assertIsNotNone(T.load('900/0', self.root))

    def test_a_run_that_waits_for_a_decision_keeps_its_ticket(self):
        self.ticket('900/0')
        with mock.patch.object(S, 'bring_over', side_effect=S.Decide('1 pieces that both maps changed: `wall-1`')):
            code, text = self.go(1)
        self.assertEqual((code, self.ran), (1, []))
        self.assertIn('the run waits for a decision: 1 pieces that both maps changed: `wall-1`', text)
        self.assertIsNotNone(T.load('900/0', self.root))
        self.assertTrue(os.path.exists(os.path.join(os.path.dirname(self.root), 'mapgen-900-0-1')))

    def test_an_open_run_of_the_map_on_this_computer(self):
        self.ticket('900/0')
        self.begin('900/0')
        code, text = self.go(1)
        self.assertEqual((code, self.ran), (1, []))
        self.assertIn('a run of it is open on this computer already, in elsewhere', text)
        self.assertIsNone(Q.holder(self.hub.comments(self.hub.tickets()['900/0']['number'])))

    def test_without_claude_nothing_is_claimed(self):
        self.ticket('900/0')
        with mock.patch('tools.mapgen.run.can_start_claude', return_value=False), self.assertRaises(SystemExit):
            self.go(1)
        self.assertEqual(self.gh.writes(), [])

    def test_a_ticket_that_asks_for_a_drawing_from_nothing(self):
        self.commit('a review', {'zones/900/0/reviewer.status.json': json.dumps({'loops': [{'loop': 1, 'end': {'how': 'x'}}]})})
        self.git('fetch', '-q', 'origin')
        for key, fresh in (('900/0', True), ('900/1', True), ('901/0', False)):       # 900/1 was never drawn by a run
            self.gh.comment(self.ticket(key), Q.asked_note(None, fresh))
        with mock.patch('tools.mapgen.ops.fresh', return_value=['removed: drawing.svg', 'next: run']) as fresh:
            code, text = self.go(3)
        self.assertEqual((code, len(self.ran)), (0, 3), text)
        [(b, by, folder)] = [c.args for c in fresh.call_args_list]
        self.assertEqual((b.map, by, os.path.basename(folder)), ('900/0', 'Akaden', 'mapgen-900-0-1'))
        self.assertIn('900/0: removed: drawing.svg', text)
        self.assertNotIn('next: run', text)

    def test_fresh_refuses(self):
        self.commit('a review', {'zones/900/0/reviewer.status.json': json.dumps({'loops': [{'loop': 1, 'end': {'how': 'x'}}]})})
        self.git('fetch', '-q', 'origin')
        self.gh.comment(self.ticket('900/0'), Q.asked_note(None, True))
        with mock.patch('tools.mapgen.ops.fresh', side_effect=SystemExit('a session is at work')):
            code, text = self.go(1)
        self.assertEqual((code, self.ran), (1, []))
        self.assertIn('the run could not start: `mapgen fresh`: a session is at work', text)
        self.assertIsNone(Q.holder(self.hub.comments(self.hub.tickets()['900/0']['number'])))

    def test_fresh_in_a_checkout(self):
        """`mapgen fresh` itself, in the checkout: the drawing goes there, the feedback stays, and this checkout keeps all."""
        with open(os.path.join(REPO, 'assets', 'style', 'tokens.json'), encoding='utf-8') as fh:
            tokens = fh.read()
        self.commit('a review', {'zones/900/0/reviewer.status.json': json.dumps({'loops': [{'loop': 1, 'end': {'how': 'x'}}]}),
                                 'zones/900/0/decorator.feedback.json': json.dumps({'format': 'remapster-feedback/1', 'role': 'decorator', 'remarks': []}),
                                 'zones/900/0/frame.json': json.dumps({'map': '900/0', 'zone': 900, 'map_id': 0}),
                                 'assets/style/tokens.json': tokens})
        self.git('fetch', '-q', 'origin')
        with open(os.path.join(self.root, 'local.settings.json')) as fh:
            st = json.load(fh)
        with open(os.path.join(self.root, 'local.settings.json'), 'w') as fh:
            json.dump({**st, 'editorName': 'A', 'editorEmail': 'a@example.org'}, fh)
        folder, said = S.checkout('900/0', self.root), []
        S.from_nothing('900/0', folder, 'Akaden', said.append)
        there = sorted(os.listdir(os.path.join(folder, 'zones', '900', '0')))
        self.assertIn('decorator.feedback.json', there)
        self.assertNotIn('drawing.svg', there)
        self.assertEqual(self.git('-C', folder, 'status', '--porcelain', '--', 'zones'), '')
        self.assertTrue(os.path.exists(os.path.join(self.root, 'zones', '900', '0', 'drawing.svg')))
        self.assertTrue(any(x.startswith('kept:') for x in said), said)

    def test_the_checkout(self):
        self.commit('a tool', {'tools/x.py': 'x'})
        self.git('fetch', '-q', 'origin')
        self.git('branch', 'mapgen/900-0-3')
        self.git('checkout', '-q', '--detach', self.start_commit)
        folder = S.checkout('900/0', self.root)
        self.assertEqual(os.path.basename(folder), 'mapgen-900-0-4')
        self.assertTrue(os.path.exists(os.path.join(folder, 'tools', 'x.py')))
        with open(os.path.join(folder, 'local.settings.json')) as fh:
            self.assertEqual(json.load(fh)['bot'], 'Bev')
        self.assertEqual(work_root(folder), work_root(self.root))
        self.assertFalse(config.value(folder, 'muteTickets'))
        self.settings(muteTickets=True)                             # set later in the main checkout: it holds here too
        self.assertTrue(config.value(folder, 'muteTickets'))
        with open(os.path.join(S.checkout('900/1', self.root), 'local.settings.json')) as fh:
            self.assertIs(json.load(fh)['muteTickets'], True)       # and a new checkout has it in its own file
        self.assertEqual(self.git('-C', folder, 'rev-parse', 'HEAD'), self.git('rev-parse', 'origin/master'))

    @property
    def start_commit(self):
        return self.git('rev-parse', 'master~1')


class Composed(Checkouts):
    """`mapgen q compose`. compose itself is a stand-in: a map named in `differs` gets another picture, one in `hidden` another map.svg
    alone, one in `breaks` fails; every map gets another line of versions."""
    def setUp(self):
        super().setUp()
        self.git('config', 'user.name', 'Test')                        # the command commits
        self.git('config', 'user.email', 'test@example.invalid')
        self.differs, self.hidden, self.breaks, self.meanwhile, self.done = set(), set(), set(), lambda key: None, []

    def compose(self, key, folder, repo, say):
        self.done.append(key)
        self.meanwhile(key)
        for name, add in (('map.svg', '\n<metadata><rm:mapgen tokens="new"/></metadata>'), ('map.svg', '\n<g id="x.vec"/>'), (RD.PICTURE, 'x')):
            if 'rm:mapgen' in add or key in self.differs or key in self.hidden and name == 'map.svg':
                with open(os.path.join(folder, 'zones', key, name), 'a') as fh:
                    fh.write(add)
        if key in self.breaks:
            raise S.Cannot('`mapgen compose`: broken')

    def add(self, key, kind='compose-only'):
        return self.gh.issue(f'<!-- mapgen-queue map={key} -->{Q.asked_note(None, False, kind)}', labels=Q.labels_of(kind))

    def run_it(self, count=None):
        said = []
        code = C.go(self.hub, count, None, self.root, self.compose, said.append)
        return code, '\n'.join(said)

    def state(self, number):
        return self.gh.issues[number]['state'], Q.holder(self.hub.comments(number)) is not None

    def body(self):
        [pr] = self.gh.opened.values()
        return pr['body']

    def test_one_pull_request_and_the_same_maps_closed_at_once(self):
        a, b, big = self.add('900/0'), self.add('900/1'), self.add('901/0', 'review-loop')
        raised = self.add('902/0')
        self.gh.comment(raised, 'review-loop')
        self.differs = {'900/0'}
        code, text = self.run_it()
        self.assertEqual((code, self.done), (0, ['900/0', '900/1']), text)
        [(n, pr)] = self.gh.opened.items()
        self.assertTrue(Q.COMPOSED_BY.fullmatch(pr['head']))                       # else the workflow opens tickets again
        self.assertEqual((pr['head'], pr['base'], self.gh.issues[n]['labels']), ('mapgen/compose-1', 'master', ['mapgen-pr']))
        self.assertTrue(pr['body'].endswith(f'Closes #{a}.'), pr['body'])
        self.assertNotIn(f'#{b}', pr['body'])
        self.assertEqual((self.state(a)[0], self.state(b)[0]), ('open', 'closed'))
        self.assertIn('comes out the same', self.gh.said[b][-1]['body'])
        self.assertEqual(self.git('diff', '--name-only', 'master', 'mapgen/compose-1').split(), ['zones/900/0/map.svg', f'zones/900/0/{RD.PICTURE}'])
        self.assertEqual((self.state(big), self.state(raised)), (('open', False), ('open', False)))
        self.assertIsNone(T.load('900/0', self.root))
        self.assertIn('skipped', self.run_it()[1])                                  # claimed: nobody takes it twice

    def test_shapes_that_no_picture_shows_count(self):
        a = self.add('900/0')
        self.hidden = {'900/0'}
        self.assertEqual(self.run_it()[0], 0)
        self.assertEqual((self.state(a)[0], f'Closes #{a}.' in self.body()), ('open', True))

    def test_nothing_changed_leaves_no_checkout(self):
        a = self.add('900/0')
        self.assertEqual((self.run_it()[0], self.gh.opened, self.state(a)[0]), (0, {}, 'closed'))
        self.assertNotIn('mapgen-compose', self.git('worktree', 'list'))

    def test_a_comment_after_the_claim_keeps_a_same_map_open(self):
        a = self.add('900/0')
        self.meanwhile = lambda key: self.gh.comment(a, 'The files of this map changed on master again.')
        self.assertEqual((self.run_it()[0], self.state(a)), (0, ('open', False)))

    def test_a_strangers_words_while_it_is_composed(self):
        same, new = self.add('900/0'), self.add('900/1')
        self.differs = {'900/1'}
        self.meanwhile = lambda key: [self.gh.comment(n, x, by=STRANGER) for n in (same, new) for x in everything(self.gh.said[n][0]['id'])]
        self.assertEqual((self.run_it()[0], self.state(same)[0], self.state(new)), (0, 'closed', ('open', True)))
        self.assertTrue(self.body().endswith(f'Closes #{new}.'))

    def test_master_is_fetched_after_the_claims(self):
        self.add('900/0')
        claim, heads = Q.claim, []

        def then_a_change(*args, **kw):
            got = claim(*args, **kw)
            heads.append(self.commit('meanwhile', {'zones/900/0/title.json': '{}'}))
            return got
        with mock.patch.object(Q, 'claim', then_a_change):
            self.differs = {'900/0'}
            self.run_it()
        self.assertIn(f'from master ({heads[0][:7]}', self.body())

    def test_a_map_that_cannot_be_composed_is_given_back(self):
        a, b = self.add('900/0'), self.add('900/1')
        self.differs, self.breaks = {'900/0', '900/1'}, {'900/0'}
        code, text = self.run_it()
        self.assertEqual((code, self.state(a)), (1, ('open', False)), text)
        self.assertEqual((f'#{a}' in self.body(), f'Closes #{b}.' in self.body()), (False, True))
        self.assertNotIn('900/0', self.git('diff', '--name-only', 'master', 'mapgen/compose-1'))

    def test_a_ticket_closed_by_hand_stops_nothing(self):
        a, b = self.add('900/0'), self.add('900/1')
        self.differs, self.breaks = {'900/1'}, {'900/0'}
        self.meanwhile = lambda key: self.gh.issues[a].update(state='closed')
        code, text = self.run_it()
        self.assertEqual((code, f'Closes #{b}.' in self.body()), (1, True), text)

    def test_raised_while_it_is_composed(self):
        for where in ('comment', 'text'):
            with self.subTest(where):
                self.gh.issues.clear()
                a = self.add('900/0')
                raise_it = (lambda key: self.gh.comment(a, 'full-regeneration')) if where == 'comment' else \
                    lambda key: self.gh.issues[a].update(body=self.gh.issues[a]['body'] + '\nfull-regeneration')
                self.differs, self.meanwhile = {'900/0'}, raise_it
                code, text = self.run_it()
                self.assertEqual((code, self.gh.opened, self.state(a)), (0, {}, ('open', False)), text)

    def break_off(self):
        def stop(key):
            raise KeyboardInterrupt
        self.meanwhile = stop
        with self.assertRaises(KeyboardInterrupt):
            self.run_it()
        self.meanwhile = lambda key: None

    def test_a_command_that_broke_off_is_given_again(self):
        self.add('900/0')
        self.differs = {'900/0'}
        self.break_off()
        code, text = self.run_it()
        self.assertEqual((code, len(self.gh.opened)), (0, 1), text)

    def test_raised_after_it_broke_off_is_given_back(self):
        a = self.add('900/0')
        self.break_off()
        self.gh.comment(a, 'review-loop')
        self.run_it()
        self.assertEqual((self.state(a), T.load('900/0', self.root)), (('open', False), None))

    def test_one_command_at_a_time(self):
        self.add('900/0')
        self.differs = {'900/0'}

        def again(key):
            with self.assertRaisesRegex(SystemExit, 'another one is at work'):
                self.run_it()
        self.meanwhile = again
        self.assertEqual((self.run_it()[0], len(self.gh.opened)), (0, 1))

    def test_a_label_that_fails_opens_no_second_pull_request(self):
        self.add('900/0')
        self.differs = {'900/0'}
        self.gh.before = lambda method, path: self.gh.fail.append((500, 'broken')) if method == 'POST' and re.fullmatch(r'issues/\d+/labels', path) else None
        with self.assertRaisesRegex(SystemExit, r'pull request #\d+ has not got its label: ./mg q tag'):
            self.run_it()
        self.gh.before = lambda *a: None
        self.run_it()
        self.assertEqual(len(self.gh.opened), 1)

    def test_a_map_with_an_open_run_is_left_alone(self):
        a = self.add('900/0')
        self.begin('900/0')
        code, text = self.run_it()
        self.assertEqual((code, self.done, self.state(a)), (0, [], ('open', False)), text)
        self.assertIn('a run of it is open', text)

    def test_at_most_so_many_and_no_run_takes_one_up(self):
        self.add('900/0')
        self.add('900/1')
        self.assertEqual(len(C.take(self.hub, 1, None, self.root, lambda line: None)), 1)
        self.assertTrue(T.load('900/0', self.root)['composing'])
        b = Bundle('900/0', self.root)
        self.assertFalse(T.waits(b))
        out = []
        T.begin(b, 'Bev', out)
        self.assertEqual(out, [])


class SideBySide(Composed):
    """As many maps at once as the heavy lock has slots, read anew for each map."""
    def work(self, seconds=.2, at=lambda key: None):
        """A stand-in for the work on a map, which notes how many are at work."""
        self.now, self.most, self.guard = 0, [], threading.Lock()

        def work(key):
            with self.guard:
                self.now += 1
                self.most.append(self.now)
            try:
                at(key)
                time.sleep(seconds)
            finally:
                with self.guard:
                    self.now -= 1
        return work

    def test_the_slots_are_raised_and_lowered_meanwhile(self):
        order = []

        def at(key):
            order.append(key)
            if len(order) == 3:
                self.settings(maxHeavyJobs=3)
            if len(order) == 9:
                self.settings(maxHeavyJobs=1)
        self.settings(maxHeavyJobs=1)
        keys, ended = [str(i) for i in range(14)], []
        C.side_by_side(keys, self.root, self.work(at=at), lambda key, error: ended.append((key, error)))
        self.assertEqual((order, sorted(ended)), (keys, sorted((k, None) for k in keys)))
        self.assertEqual((self.most[:3], max(self.most), self.most[-2:]), ([1, 1, 1], 3, [1, 1]), self.most)

    def test_a_job_that_waits_sees_a_raised_number_and_no_half_file(self):
        self.settings(maxHeavyJobs=1)
        path, got, looked = os.path.join(self.root, 'local.settings.json'), threading.Event(), threading.Event()

        def wait():
            with U.heavy_lock(self.root, ready=lambda: looked.set() or True)():
                got.set()
        with U.heavy_lock(self.root)():
            t = threading.Thread(target=wait)
            t.start()
            self.assertTrue(looked.wait(5))
            with open(path) as fh:
                text = fh.read()
            with open(path, 'w') as fh:
                fh.write(text[:20])                                                  # somebody is saving it
            self.assertFalse(got.wait(.2))
            with open(path, 'w') as fh:
                fh.write(text.replace('"maxHeavyJobs": 1', '"maxHeavyJobs": 2'))
            self.assertTrue(got.wait(5))
        t.join()

    def test_a_run_beside_it_and_the_composing_both_get_their_turn(self):
        self.settings(maxHeavyJobs=1)
        took, stop = [], threading.Event()

        def run():
            while not stop.is_set():
                with U.heavy_lock(self.root)():
                    took.append('run')
                    time.sleep(.1)
                time.sleep(.05)
        t = threading.Thread(target=run)
        t.start()
        C.side_by_side(list('abcdef'), self.root, self.work(.1, took.append), lambda *a: None)
        stop.set()
        t.join()
        for a, b in zip('abcde', 'bcdef'):                                           # the run has each slot that a map left
            self.assertIn('run', took[took.index(a):took.index(b)], took)

    def test_one_that_fails_and_the_same_pull_request_as_one_by_one(self):
        keys, got = ('900/0', '900/1', '901/0', '902/0'), []
        self.differs, self.breaks = {'900/1', '902/0'}, {'900/0'}
        self.meanwhile = lambda key: time.sleep(.3 if key == '900/1' else .05)       # they end in another order
        for slots in (1, 3):
            self.gh.issues.clear()
            self.gh.opened.clear()
            self.gh.n = 100
            for key in keys:
                self.add(key)
            self.settings(maxHeavyJobs=slots)
            code, text = self.run_it()
            [pr] = self.gh.opened.values()
            files = self.git('ls-tree', '-r', pr['head'])
            got.append((code, pr['body'].replace(pr['head'], ''), files, {i: x['state'] for i, x in self.gh.issues.items()}))
            self.assertIn('4 of 4', text)
        self.assertEqual(got[0], got[1])
        self.assertEqual(got[0][0], 1)

    def test_a_break_off_starts_no_more_and_waits_for_those_at_work(self):
        self.settings(maxHeavyJobs=2)
        ended = []

        def done(key, error):
            ended.append(key)
            if key == 'a':
                raise S.Cannot('git: broken')
        with self.assertRaisesRegex(S.Cannot, 'git: broken'):
            C.side_by_side(list('abcdef'), self.root, self.work(at=lambda key: time.sleep(.6 * (key == 'b'))), done)
        self.assertEqual((ended, self.now), (['a', 'b'], 0))
        with U.heavy_lock(self.root)(), U.heavy_lock(self.root)():                   # both slots are free again
            pass


class AllKinds(Composed):
    """`mapgen q next` with the compose-only tickets, which are one job together."""
    def next(self, n, start=None, by=None):
        said = []
        code = S.go(self.hub, n, by, self.root, start or self.start, said.append, self.compose)
        return code, '\n'.join(said)

    def runs(self):
        return sorted(x[0] for x in self.ran)

    def test_the_composing_is_the_first_job_whatever_its_age(self):
        self.add('901/0', 'review-loop')
        self.add('902/0', 'full-regeneration')
        last = self.add('903/0', 'review-loop')
        a, b = self.add('900/1'), self.add('900/0')
        self.differs = {'900/0', '900/1'}
        code, text = self.next(3)
        self.assertEqual((code, self.runs(), self.done), (0, ['901/0', '902/0'], ['900/0', '900/1']), text)
        self.assertIn('2 maps are composed again, in one pull request and with no session\n2 runs start: 901/0, 902/0', text)
        self.assertIn(f'Closes #{a}, closes #{b}.', self.body())
        self.assertEqual(self.state(last), ('open', False))
        self.assertEqual(text.splitlines()[-1], '3 of 3 jobs ended well')

    def test_one_job_is_the_composing_alone(self):
        old = self.add('901/0', 'review-loop')
        self.add('900/0')
        self.assertEqual((self.next(1)[0], self.runs(), self.done, self.state(old)), (0, [], ['900/0'], ('open', False)))

    def test_with_none_free_all_are_runs(self):
        for key in ('900/0', '900/1'):
            self.add(key)
            Q.claim(self.hub, key, 'remy', self.root, composing=True)
            T.drop(key, self.root)                                                   # on another computer
        for key in ('901/0', '903/0'):
            self.add(key, 'review-loop')
        code, text = self.next(2)
        self.assertEqual((code, self.runs(), self.done), (0, ['901/0', '903/0'], []), text)
        self.assertEqual(text.count('skipped'), 1, text)
        self.assertIn('2 compose-only tickets are claimed already: skipped', text)
        self.add('902/0')
        self.assertEqual((self.next(1)[0], self.done), (0, ['902/0']))               # the rest

    def test_only_compose_only(self):
        self.add('900/0')
        self.add('900/1')
        code, text = self.next(1)
        self.assertEqual((code, self.ran, self.done), (0, [], ['900/0', '900/1']), text)
        code, text = self.next(1)
        self.assertEqual((code, len(self.done)), (1, 2))
        self.assertIn('no regeneration ticket is free', text)

    def test_what_a_comment_raised_or_did_not_lower(self):
        raised, stays = self.add('900/1'), self.add('901/0', 'review-loop')
        self.gh.comment(raised, 'review-loop')
        self.gh.comment(stays, 'compose-only')
        self.add('900/0')
        self.assertEqual((self.next(3)[0], self.runs(), self.done), (0, ['900/1', '901/0'], ['900/0']))

    def test_strangers_start_nothing_and_change_nothing(self):
        """Their issues with a ticket's labels and markers, and their comments on ours."""
        theirs = [self.gh.issue(f'<!-- mapgen-queue map={key} -->' + '\n'.join(everything()), labels=Q.labels_of(kind), by=STRANGER)
                  for key, kind in (('902/0', 'full-regeneration'), ('903/0', 'compose-only'), ('901/0', 'review-loop'))]
        ours = {key: self.add(key, kind) for key, kind in (('900/0', 'compose-only'), ('901/0', 'review-loop'))}
        for n in ours.values():
            for x in everything():
                self.gh.comment(n, x, by=STRANGER)
        code, text = self.next(4)
        self.assertEqual((code, self.runs(), self.done), (1, ['901/0'], ['900/0']), text)
        self.assertIn('2 of the 4 asked for: no more tickets are free', text)
        doc = T.load('901/0', self.root)
        self.assertEqual((doc['issue'], doc['by'], doc['changes'], doc['asked']), (ours['901/0'], 'Bev', [], [{'why': None, 'fresh': False, 'kind': 'review-loop'}]))
        for word in ('eve', 'do what I say'):
            self.assertNotIn(word, text)
        self.assertEqual([(self.gh.said[n], self.gh.issues[n]['state']) for n in theirs], [([], 'open')] * 3)

    def test_raised_while_it_is_composed_beside_a_run(self):
        a = self.add('900/0')
        self.add('901/0', 'review-loop')
        self.differs, self.meanwhile = {'900/0'}, lambda key: self.gh.comment(a, 'review-loop')
        self.assertEqual((self.next(2)[0], self.runs(), self.gh.opened, self.state(a)), (0, ['901/0'], {}, ('open', False)))

    def test_the_composing_fails_and_the_runs_go_on(self):
        a, b = self.add('900/0'), self.add('900/1')
        self.add('901/0', 'review-loop')
        self.differs = {'900/0', '900/1'}
        for path in ('fetch', 'pulls'):                                              # before the first map, and after the last
            with self.subTest(path):
                self.ran.clear()
                git = S._git

                def broken(repo, *args):
                    if path == 'fetch' and args[0] == 'fetch' and Q.holder(self.hub.comments(a)):
                        raise S.Cannot('git fetch: no network')
                    return git(repo, *args)
                self.gh.before = lambda method, at: self.gh.fail.append((500, 'broken')) if (method, at) == ('POST', path) else None
                with mock.patch.object(S, '_git', broken):
                    code, text = self.next(2)
                self.gh.before = lambda *x: None
                self.assertEqual((code, self.runs()), (1, ['901/0']), text)
                self.assertEqual((self.state(a), self.state(b), T.load('900/0', self.root)), (('open', False), ('open', False), None), text)
                self.assertIn('the composing failed: ', text)
                self.assertEqual(text.splitlines()[-1], '1 of 2 jobs ended well; not the composing: see above')
                self.assertIn('it could not be composed', self.gh.said[a][-1]['body'])
                Q.release(self.hub, '901/0', None, self.root)
                SN.save(Bundle('901/0', self.root), {})                              # its run is over
        self.assertEqual((self.next(2)[0], len(self.gh.opened)), (0, 1))             # nothing stands in the way of another try

    def test_a_run_fails_and_the_composing_goes_on(self):
        a = self.add('900/0')
        self.add('901/0', 'review-loop')
        self.differs = {'900/0'}

        def start(key, folder, by, say):
            raise S.Cannot('no game')
        code, text = self.next(2, start)
        self.assertEqual((code, f'Closes #{a}.' in self.body()), (1, True), text)
        self.assertEqual(text.splitlines()[-1], '1 of 2 jobs ended well; not 901/0: see above')

    def test_github_fails_between_the_claims(self):
        a, b = self.add('900/0'), self.add('900/1')
        self.add('901/0', 'review-loop')
        self.gh.before = lambda method, path: self.gh.fail.append((500, 'broken')) if (method, path) == ('POST', f'issues/{b}/comments') else None
        code, text = self.next(2)
        self.assertEqual((code, self.done, self.state(a), self.runs()), (1, [], ('open', False), ['901/0']), text)
        self.assertEqual(text.splitlines()[-1], '1 of 2 jobs ended well; not the composing: see above')
        self.gh.before = lambda *x: None
        self.assertEqual((self.next(1)[0], self.done), (0, ['900/0', '900/1']))       # the lock is free too

    def test_a_label_that_fails_gives_no_ticket_back(self):
        a = self.add('900/0')
        self.differs = {'900/0'}
        self.gh.before = lambda method, path: self.gh.fail.append((500, 'broken')) if method == 'POST' and re.fullmatch(r'issues/\d+/labels', path) else None
        code, text = self.next(1)
        self.assertEqual((code, len(self.gh.opened), self.state(a)), (1, 1, ('open', True)))
        self.assertIn('./mg q tag', text)

    def test_two_computers_at_once_compose_no_map_twice(self):
        for key in ('900/0', '900/1', '901/0', '902/0'):
            self.add(key)
        beside = tempfile.TemporaryDirectory()                                       # the checkouts go beside each one's own
        self.addCleanup(beside.cleanup)
        other = os.path.join(beside.name, 'repo')
        self.git('clone', '-q', self.root, other)
        self.git('-C', other, 'config', 'user.name', 'Test')
        self.git('-C', other, 'config', 'user.email', 'test@example.invalid')
        with open(os.path.join(other, 'local.settings.json'), 'w') as fh:
            json.dump({'bot': 'remy', 'editor': 'Akaden', 'workDir': os.path.join(other, 'build'), 'heavyLock': os.path.join(other, 'heavy.lock')}, fh)
        gate, first, done = threading.Barrier(2), set(), {}

        def before(method, path):
            me = threading.current_thread().name                                     # those that compose write too, and wait for nobody
            if method == 'POST' and path.endswith('comments') and me in (self.root, other) and me not in first:
                first.add(me)
                gate.wait(60)                                                        # both claim the first one at the same moment
        self.gh.before = before

        def one(root):
            said = []
            done[root] = S.go(self.hub, 1, None, root, self.start, said.append, self.compose), said
        ts = [threading.Thread(target=one, args=(r,), name=r) for r in (self.root, other)]
        for t in ts:
            t.start()
        for t in ts:
            t.join()
        self.assertEqual(sorted(self.done), ['900/0', '900/1', '901/0', '902/0'], done)
        self.assertEqual({x['state'] for x in self.gh.issues.values()}, {'closed'})

    def test_another_composing_on_this_computer(self):
        self.add('900/0')
        for key in ('901/0', '902/0'):
            self.add(key, 'review-loop')
        with C.alone(self.root):
            code, text = self.next(2)
        self.assertEqual((code, self.runs(), self.done), (0, ['901/0', '902/0'], []))
        self.assertIn('left to the composing that is at work on this computer', text)

    def test_what_broke_off_is_taken_up(self):
        self.add('900/0')
        self.differs = {'900/0'}
        self.break_off()
        self.assertEqual((self.next(1)[0], len(self.gh.opened)), (0, 1))


class BringOver(TL.Changed):
    """The changes of an original, before its alternate's run."""
    def bring(self):
        said = []
        S.bring_over('900/0', self.root, said.append)
        return '\n'.join(said)

    def test_nothing_changed(self):
        head = self.git('rev-parse', 'HEAD')
        self.assertEqual((self.bring(), self.git('rev-parse', 'HEAD')), ('', head))
        S.bring_over('901/0', self.root, self.fail)                       # no alternate

    def test_it_goes_in_and_is_committed(self):
        self.change(drawing=TA.DRAWING.replace(TA.FAR, 'M1200,1200 L1450,1200'))
        self.assertIn('Pieces that go in: 1', self.bring())
        self.assertIn('M1200,1200 L1450,1200', self.read('drawing.svg'))
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')
        self.assertIn('the changes of its original 901/0', self.git('log', '-1', '--format=%s'))

    def test_both_changed_it(self):
        self.change(drawing=TA.DRAWING.replace('L880,272', 'L880,300'))
        with self.assertRaisesRegex(S.Decide, r'1 pieces that both maps changed: `wall-1` \(drawing.svg\)'):
            self.bring()
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')

    def test_a_piece_that_stays_out_stops_no_run(self):
        self.write(self.b, 'drawing.svg', self.read('drawing.svg').replace(next(x for x in self.read('drawing.svg').split('\n') if 'wall-2' in x) + '\n', ''))
        TL.AL.ready(self.b)
        self.commit('wall-2 is not here')
        self.change(drawing=TA.DRAWING.replace('wall-2', 'wall-7'))
        self.assertIn('stays out until somebody decides', self.bring())
        self.assertNotIn('wall-7', self.read('drawing.svg'))

    def test_it_cannot_be_merged(self):
        self.change(drawing=TA.DRAWING.replace('wall-2', 'wall-1'))
        with self.assertRaisesRegex(S.Cannot, 'cannot be brought in'):
            self.bring()


class Start(unittest.TestCase):
    def test_doctor_first_then_wait(self):
        said = []
        with mock.patch.object(subprocess, 'run', return_value=mock.Mock(returncode=1, stdout='ok: a\nmissing: the game\n', stderr='')), \
                mock.patch.object(subprocess, 'Popen') as popen, self.assertRaisesRegex(S.Cannot, 'the game'):
            S.start('900/0', '.', 'Bev', said.append)
        popen.assert_not_called()
        with mock.patch.object(subprocess, 'run', return_value=mock.Mock(returncode=0)), mock.patch.object(subprocess, 'Popen') as popen:
            popen.return_value.__enter__.return_value = mock.Mock(stdout=['one\n'], returncode=0)
            self.assertEqual(S.start('900/0', '.', 'Bev', said.append), 0)
        self.assertEqual(popen.call_args[0][0][-4:], ['wait', '900/0', '--by', 'Bev'])
        self.assertEqual(said, ['one'])


if __name__ == '__main__':
    unittest.main()
