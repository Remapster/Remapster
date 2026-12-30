"""SPEC 48: `mapgen q next N`: which tickets it claims, the checkouts, and what it gives back. No run starts here: `start` is a stand-in."""
import json
import os
import re
import subprocess
import threading
import unittest
from unittest import mock

from tools.mapgen import composenext as C, config, mapqueue as Q, rendered as RD, session as SN, startnext as S, ticket as T
from tools.mapgen.bundle import Bundle, work_root
from tools.mapgen.tests import test_alternate as TA, test_late as TL
from tools.mapgen.tests.test_mapqueue import Queue
from tools.mapgen.tests.test_rendered import REPO


class Checkouts(Queue):
    def setUp(self):
        super().setUp()
        self.git('remote', 'add', 'origin', self.root)              # fetch gives origin/master
        self.git('fetch', '-q', 'origin')
        self.ran, self.lock = [], threading.Lock()
        for p in (mock.patch('tools.mapgen.run.can_start_claude', return_value=True), mock.patch.object(S, 'bring_over')):      # BringOver has it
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

    def test_compose_only_tickets_get_no_run(self):
        compose, review = Q.asked_note(None, False, 'compose-only'), Q.asked_note(None, False, 'review-loop')
        add = lambda key, note: self.gh.issue(f'<!-- mapgen-queue map={key} -->{note}', labels=['mapgen-queue', 'mapgen-compose-only'])
        add('900/0', compose)
        raised, lowered = add('900/1', compose), add('901/0', review)
        self.gh.comment(raised, 'review-loop')
        self.gh.comment(lowered, compose)
        self.ticket('902/0')
        code, text = self.go(5)
        self.assertEqual(sorted(x[0] for x in self.ran), ['900/1', '901/0', '902/0'], text)
        self.assertIn('left 1 compose-only tickets', text)
        self.assertIn('./mg q compose', text)
        self.assertIn('900/0', text)
        self.assertEqual(self.gh.said[min(self.gh.issues)], [])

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
