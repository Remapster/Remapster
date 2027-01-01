"""SPEC 48: the regeneration tickets of a push to master, and their claims, against a stand-in for `gh`."""
import contextlib
import io
import json
import os
import re
import subprocess
import sys
import threading
import unittest
from unittest import mock

from tools.mapgen import mapqueue as Q, rendered as RD, ticket as T
from tools.mapgen.tests.fakegh import OWNER, STRANGER, WORKFLOW, FakeGh
from tools.mapgen.tests.test_rendered import MAP, REPO, Repository, zone_doc

ZEROS = '0' * 40


class Queue(Repository):
    def setUp(self):
        super().setUp()
        with open(os.path.join(self.root, 'local.settings.json'), 'w') as fh:
            json.dump({'bot': 'Bev', 'editor': 'Akaden', 'workDir': os.path.join(self.root, 'build'), 'heavyLock': os.path.join(self.root, 'build', 'heavy.lock')}, fh)
        self.gh = FakeGh()
        self.hub = Q.GitHub(run=self.gh.run, sleep=lambda s: None)

    def settings(self, **more):
        path = os.path.join(self.root, 'local.settings.json')
        with open(path) as fh:
            doc = json.load(fh)
        with open(path, 'w') as fh:
            json.dump({**doc, **more}, fh)

    def push(self, before, after, **kw):
        self.said = []
        return Q.push(RD.Repo(self.root), kw.pop('hub', self.hub), before, after, say=self.said.append, **kw)

    def ticket(self, key='900/0', **kw):
        return self.gh.issue(f'<!-- mapgen-queue map={key} -->', **kw)


class Pushes(Queue):
    def test_a_ticket_says_what_and_where(self):
        c = self.commit('by hand', {'zones/900/1/decor.svg': 'new', 'zones/900/1/labels.json': '{"labels": []}', 'readme.md': 'y'})
        self.gh.pr(12, c)
        self.assertEqual(self.push(self.at, c), {'900/1': 'opened'})
        [x] = self.gh.issues.values()
        self.assertEqual((x['title'], x['labels']), ('Regeneration ticket: Test Zone (900/1)', ['mapgen-queue', 'mapgen-compose-only']))
        for part in ('Zone: 900, Test Zone', 'Map: 900/1, Floor 1', f'In #12, commit {c}:', '`zones/900/1/decor.svg`', '`zones/900/1/labels.json`'):
            self.assertIn(part, x['body'])
        self.assertNotIn('readme', x['body'])
        self.assertEqual(Q.told_changes(x['body']), [[12, c, [['zones/900/1/decor.svg', None], ['zones/900/1/labels.json', None]]]])
        self.assertEqual(sorted(self.gh.labels), ['mapgen-compose-only', 'mapgen-pr', 'mapgen-queue'])

    def test_one_ticket_a_map_and_nothing_twice(self):
        a = self.commit('one', {'zones/900/1/decor.svg': '1'})
        self.push(self.at, a)
        self.assertEqual(self.push(self.at, a), {'900/1': 'said before'})                  # the workflow run again
        next(iter(self.gh.issues.values()))['title'] = 'renamed by hand'
        b = self.commit('two', {'zones/900/1/decor.svg': '2'})
        self.assertEqual(self.push(a, b), {'900/1': 'commented'})
        self.assertEqual(self.push(a, b), {'900/1': 'said before'})
        self.assertEqual((len(self.gh.issues), [len(x) for x in self.gh.said.values()]), (1, [1]))
        self.assertIn(b, next(iter(self.gh.said.values()))[0]['body'])
        next(iter(self.gh.issues.values()))['state'] = 'closed'
        c = self.commit('three', {'zones/900/1/decor.svg': '3'})
        self.assertEqual(self.push(b, c), {'900/1': 'opened'})

    def test_an_issue_of_somebody_else_is_no_ticket(self):
        self.gh.issue('Regeneration ticket: Test Zone (900/1), please')
        c = self.commit('one', {'zones/900/1/decor.svg': '1'})
        self.assertEqual(self.push(self.at, c), {'900/1': 'opened'})

    def test_a_strangers_issue_is_no_ticket(self):
        theirs = self.ticket('900/1', by=STRANGER)                                       # with the label, however it got it
        self.assertEqual(self.hub.tickets(), {})
        c = self.commit('one', {'zones/900/1/decor.svg': '1'})
        self.assertEqual(self.push(self.at, c), {'900/1': 'opened'})
        self.assertEqual(self.gh.said[theirs], [])
        self.assertNotEqual(self.hub.tickets()['900/1']['number'], theirs)

    def test_a_stranger_cannot_say_that_a_change_is_known(self):
        n = self.ticket('900/1')
        c = self.commit('one', {'zones/900/1/decor.svg': '1'})
        self.gh.comment(n, Q.seen(c), by=STRANGER)
        self.assertEqual(self.push(self.at, c), {'900/1': 'commented'})

    def test_the_workflow_locks_its_tickets_and_comments_on_them(self):
        self.gh.me = WORKFLOW
        a = self.commit('one', {'zones/900/1/decor.svg': '1'})
        self.assertEqual(self.push(self.at, a), {'900/1': 'opened'})
        [x] = self.gh.issues.values()
        self.assertTrue(x['locked'])
        b = self.commit('two', {'zones/900/1/decor.svg': '2'})
        self.assertEqual(self.push(a, b), {'900/1': 'commented'})
        self.assertEqual(self.push(a, b), {'900/1': 'said before'})                      # it knows its own comment
        self.assertEqual((len(self.gh.said[x['number']]), x['locked']), (1, True))

    def test_a_ticket_that_cannot_be_locked(self):
        answer, said = self.gh.answer, io.StringIO()
        self.gh.answer = lambda method, path, body: (403, 'Forbidden') if path.endswith('/lock') else answer(method, path, body)
        c = self.commit('one', {'zones/900/1/decor.svg': '1'})
        with contextlib.redirect_stderr(said):
            self.assertEqual(self.push(self.at, c), {'900/1': 'opened'})
        self.assertRegex(said.getvalue(), r'^warning: ticket #\d+ is not locked: .*HTTP 403\)[^\n]*\n$')

    def test_what_mapgen_generated_again_opens_nothing(self):
        both = {'zones/900/0/map.svg': MAP + ' ', f'zones/900/0/{RD.PICTURE}': 'new', 'zones/900/1/map.svg': MAP + ' '}
        c = self.commit('a run', both)
        self.gh.pr(12, c, ['mapgen-pr'])
        self.assertEqual(self.push(self.at, c), {'900/1': 'opened'})                      # labelled, but no new picture
        self.assertIn('900/0: left out, #12 generated it again', self.said)
        d = self.commit('no label', {'zones/900/0/map.svg': MAP, f'zones/900/0/{RD.PICTURE}': 'newer'})
        self.gh.pr(13, d)
        self.assertEqual(self.push(c, d), {'900/0': 'opened'})                               # a new picture, but no label

    def test_a_new_map_svg_alone_counts_only_from_q_compose(self):
        """A map changed by hand in map.svg, or composed without its picture, keeps its ticket: else the next compose draws over it."""
        here, fork = {'id': 1}, {'id': 2}
        for n, (what, branch, repo, got) in enumerate((
                ('by hand', 'work', here, 'opened'), ('no picture', 'mapgen/900-1-1', here, 'opened'), ('not the command', 'mapgen/compose-by-hand', here, 'opened'),
                ("a fork's branch", 'mapgen/compose-1', fork, 'opened'), ('of a fork that is gone', 'mapgen/compose-1', None, 'opened'),
                ('q compose', 'mapgen/compose-1', here, None))):
            with self.subTest(what):
                self.gh.issues.clear()
                a = self.git('rev-parse', 'HEAD')
                c = self.commit(what, {'zones/900/1/map.svg': MAP + ' ' * (n + 1)})
                self.gh.pr(20 + n, c, ['mapgen-pr'], branch=branch, repo=repo)
                self.assertEqual(self.push(a, c).get('900/1'), got)

    def test_a_run_whose_picture_came_out_the_same(self):
        """92/15 in #636. A run that failed, a change by hand after the run, and a pull request without the label keep their tickets."""
        svg, run = 'zones/900/1/map.svg', f'zones/900/1/{RD.RUN}'
        for n, (what, outcome, after, labels, got) in enumerate((
                ('ended', 'ended', {}, ['mapgen-pr'], None), ('failed', 'failed', {}, ['mapgen-pr'], 'opened'),
                ('by hand after it', 'ended', {'zones/900/1/decor.svg': 'by hand'}, ['mapgen-pr'], 'opened'),
                ('other files after it', 'ended', {'zones/900/1/findings.json': '{}'}, ['mapgen-pr'], None), ('no label', 'ended', {}, [], 'opened'))):
            with self.subTest(what):
                self.gh.issues.clear()
                a = self.git('rev-parse', 'HEAD')
                self.git('checkout', '-q', '-b', f'run{n}')
                self.commit('compose', {svg: MAP + ' ' * (n + 1)})
                self.commit('debrief', {run: json.dumps({'outcome': outcome, 'run': n})})
                if after:
                    self.commit('after it', after)
                self.git('checkout', '-q', 'master')
                self.git('merge', '-q', '--no-ff', '-m', what, f'run{n}')
                c = self.git('rev-parse', 'HEAD')
                self.gh.pr(30 + n, c, labels, branch=f'mapgen/900-1-{n}')
                self.assertEqual(self.push(a, c).get('900/1'), got)

    def test_the_label_covers_only_its_own_pull_request(self):
        a = self.commit('a run', {'zones/900/0/map.svg': MAP + ' ', f'zones/900/0/{RD.PICTURE}': 'new'})
        self.gh.pr(12, a, ['mapgen-pr'])
        b = self.commit('by hand', {'zones/900/0/decor.svg': 'moved', 'zones/900/1/decor.svg': 'moved'})
        self.assertEqual(self.push(self.at, b), {'900/0': 'opened', '900/1': 'opened'})
        self.assertEqual({c for x in self.gh.issues.values() for _, c, _ in Q.told_changes(x['body'])}, {b})

    def test_a_merge_counts_as_one_change(self):
        self.git('checkout', '-q', '-b', 'work')
        self.commit('draw', {'zones/900/0/map.svg': MAP + ' '})
        self.commit('picture', {f'zones/900/0/{RD.PICTURE}': 'new'})
        self.git('checkout', '-q', 'master')
        self.git('merge', '-q', '--no-ff', '-m', 'Merge pull request #12 from x/work', 'work')
        c = self.git('rev-parse', 'HEAD')
        self.gh.pr(12, c, ['mapgen-pr'], message_only=True)               # GitHub has not joined the two yet
        self.assertEqual(self.push(self.at, c), {})
        self.assertEqual(self.gh.writes(), [])
        self.gh.pulls[12]['merge_commit_sha'] = self.at                # a message that names another one's number
        self.assertEqual(self.push(self.at, c), {'900/0': 'opened'})

    def test_changed_and_changed_back(self):
        self.commit('one', {'zones/900/1/decor.svg': '1'})
        c = self.commit('back', {'zones/900/1/decor.svg': 'd'})
        self.assertEqual(self.push(self.at, c), {})

    def test_no_before(self):
        self.commit('one', {'zones/900/1/decor.svg': '1'})
        c = self.commit('two', {'zones/900/0/decor.svg': '2'})
        for before in ('', ZEROS, 'f' * 40):                               # a first push; one whose `before` is gone
            with self.subTest(before):
                self.gh.issues.clear()
                self.assertEqual(self.push(before, c), {'900/0': 'opened'})
        self.assertEqual(set(self.push('', self.first)), set())            # a commit without a parent

    def test_new_and_deleted_maps(self):
        n = self.ticket('900/1')
        c = self.commit('both', {**{f'zones/900/1/{f}': None for f in ('map.svg', 'labels.json', RD.PICTURE, 'drawing.svg', 'decor.svg')},
                                 **{f'zones/901/0/{f}': None for f in ('map.svg', 'labels.json', RD.PICTURE, 'drawing.svg', 'decor.svg')},
                                 'zones/900/zone.json': zone_doc(900, (0, {}), (2, {})), 'zones/900/2/map.svg': MAP})
        did = self.push(self.at, c)
        self.assertEqual({k: did.get(k) for k in ('900/1', '901/0', '900/2')}, {'900/1': 'commented', '901/0': 'gone', '900/2': 'opened'})
        self.assertIn('This map is gone from master', self.gh.said[n][0]['body'])
        self.assertIn('This map is new on master', [x for x in self.gh.issues.values() if '900/2' in x['title']][0]['body'])

    def test_an_alternate_names_its_original(self):
        c = self.commit('the original', {'zones/901/0/drawing.svg': 'new', f'zones/901/0/{RD.PICTURE}': 'new'})
        self.gh.pr(12, c, ['mapgen-pr'])
        self.assertEqual(self.push(self.at, c), {'902/0': 'opened'})
        [x] = self.gh.issues.values()
        self.assertIn('`zones/901/0/drawing.svg`, of its original 901/0', x['body'])
        d = self.commit('both', {'zones/901/0/drawing.svg': 'newer', f'zones/901/0/{RD.PICTURE}': 'newer', f'zones/902/0/{RD.PICTURE}': 'new'})
        self.gh.pr(13, d, ['mapgen-pr'])
        self.assertEqual(self.push(c, d), {})

    def test_an_original_and_its_alternate_have_a_ticket_each(self):
        c = self.commit('both', {'zones/901/0/drawing.svg': 'new', 'zones/902/0/labels.json': '{"labels": []}', 'zones/902/zone.json': zone_doc(
            902, (0, {'alternate_of': '901/0', 'name': 'Other'}))})
        self.assertEqual(self.push(self.at, c), {'901/0': 'opened', '902/0': 'opened'})
        a, b = (self.gh.issues[i] for i in sorted(self.gh.issues))
        self.assertIn('(901/0)', a['title'])                       # the original has the lower number
        self.assertIn(f'This map is an alternate of 901/0. It has the ticket #{a["number"]}.', b['body'])
        self.assertEqual(sorted(p for _, _, files in Q.told_changes(b['body']) for p, _ in files), [
            'zones/901/0/drawing.svg', 'zones/902/0/labels.json'])
        d = self.commit('again', {'zones/901/0/drawing.svg': 'newer'})
        self.assertEqual(self.push(c, d), {'901/0': 'commented', '902/0': 'commented'})
        self.assertIn(f'#{a["number"]}', self.gh.said[b['number']][0]['body'])

    def test_a_remark_for_next_time_in_the_pull_request_of_a_run(self):
        said = lambda *ids: json.dumps({'remarks': [{'id': i, 'text': i} for i in ids]})
        p = 'zones/900/0/decorator.feedback.json'
        self.git('checkout', '-q', '-b', 'work')
        self.commit('feedback for this run', {p: said('one')})
        self.commit('run', {'zones/900/0/map.svg': MAP + ' ', f'zones/900/0/{RD.PICTURE}': 'new', f'zones/900/0/{RD.RUN}': '1'})
        self.git('checkout', '-q', 'master')
        self.git('merge', '-q', '--no-ff', '-m', 'a', 'work')
        a = self.git('rev-parse', 'HEAD')
        self.gh.pr(12, a, ['mapgen-pr'])
        self.assertEqual(self.push(self.at, a), {})
        self.git('checkout', '-q', '-b', 'work2')
        self.commit('run', {'zones/900/0/map.svg': MAP, f'zones/900/0/{RD.PICTURE}': 'newer', f'zones/900/0/{RD.RUN}': '2'})
        self.commit('for next time', {p: said('one', 'two')})
        self.git('checkout', '-q', 'master')
        self.git('merge', '-q', '--no-ff', '-m', 'b', 'work2')
        b = self.git('rev-parse', 'HEAD')
        self.gh.pr(13, b, ['mapgen-pr'])
        self.assertEqual(self.push(a, b), {'900/0': 'opened'})
        [x] = self.gh.issues.values()
        self.assertEqual(Q.told_changes(x['body']), [[13, b, [[p, None]]]])

    def test_remarks_and_names_from_the_map_editor_in_one_commit(self):
        """No run of the map has seen the remark: a ticket for it alone, with the label too. A remark that is gone asks for nothing."""
        said = lambda **r: json.dumps({'remarks': [{'id': i, 'text': t} for i, t in r.items()]})
        p, at = 'zones/900/0/decorator.feedback.json', self.at
        for n, (now, asks) in enumerate(((said(one='x'), True), (said(one='x'), False), (said(one='y'), True), (said(), False))):
            c = self.commit(f'by hand {n}', {p: now, 'zones/900/0/labels.json': json.dumps({'n': n}), f'zones/900/0/{RD.PICTURE}': f'hand {n}'})
            self.gh.pr(20 + n, c, ['mapgen-pr'])
            got = self.push(at, c)
            self.assertEqual(set(got), {'900/0'} if asks else set(), now)
            if n == 0:
                [x] = self.gh.issues.values()
                self.assertEqual(Q.told_changes(x['body']), [[20, c, [[p, None]]]])
            at = c

    def test_the_original_changed_while_its_alternate_was_at_work(self):
        """The alternate's pull request closes its ticket, and does not have the change: a new ticket."""
        self.git('checkout', '-q', '-b', 'work')
        self.commit('the run', {'zones/902/0/map.svg': MAP + ' ', f'zones/902/0/{RD.PICTURE}': 'new'})
        self.git('checkout', '-q', 'master')
        a = self.commit('the original', {'zones/901/0/drawing.svg': 'new', f'zones/901/0/{RD.PICTURE}': 'new'})
        self.gh.pr(12, a, ['mapgen-pr'])
        self.git('merge', '-q', '--no-ff', '-m', 'b', 'work')
        b = self.git('rev-parse', 'HEAD')
        self.gh.pr(13, b, ['mapgen-pr'])
        self.assertEqual(self.push(a, b), {'902/0': 'opened'})
        [x] = self.gh.issues.values()
        self.assertEqual(Q.told_changes(x['body']), [[12, a, [['zones/901/0/drawing.svg', '901/0']]]])

    def test_a_name_cannot_do_anything_on_github(self):
        c = self.commit('names', {'zones/900/zone.json': zone_doc(900, (0, {'name': 'x --> <b>@akaden</b> #1'}), (1, {}), name='@zone [a](b)')})
        self.push(self.at, c)
        for x in self.gh.issues.values():
            self.assertNotIn('@', x['title'] + x['body'])
            self.assertNotIn('<b>', x['body'])
            self.assertEqual(len(Q.told_changes(x['body'])), 1)

    def test_a_dry_run_writes_nothing(self):
        c = self.commit('one', {'zones/900/1/decor.svg': '1', f'zones/900/1/{RD.PICTURE}': 'x'})
        self.gh.pr(12, c)
        hub = Q.GitHub(dry=True, run=self.gh.run)
        self.assertEqual(self.push(self.at, c, hub=hub), {'900/1': 'opened'})
        self.assertEqual(self.push(self.at, c, hub=hub, labelled=[12]), {})
        self.assertEqual((self.gh.writes(), len(hub.wrote)), ([], 1))

    def test_each_change_gives_its_kind(self):
        of = {'zones/900/0/decor.svg': 'compose-only', 'zones/900/0/labels.json': 'compose-only', 'zones/900/0/title.json': 'compose-only',
              'zones/900/0/heightmap.L0.json': 'compose-only', 'zones/900/zone.json': 'compose-only', RD.WORLD: 'compose-only',
              'zones/900/0/reviewer.feedback.json': 'review-loop', 'zones/900/0/map.svg': 'review-loop'}
        for path, kind in of.items():
            with self.subTest(path):
                self.assertEqual(Q.kind_of_change(path), kind)
        self.assertEqual(Q.kind_of_change('zones/901/0/drawing.svg', '901/0'), 'review-loop')           # the alternate's ticket

    def test_a_push_shows_the_kind(self):
        said = json.dumps({'remarks': [{'id': 'a', 'text': 'b'}]})
        c = self.commit('one', {'zones/900/1/decor.svg': '1', 'zones/900/0/decorator.feedback.json': said})
        self.push(self.at, c)
        got = {Q.OF_MAP.search(x['body'])[1]: (x['labels'], re.search(r'Kind of work: (.*)', x['body'])[1]) for x in self.gh.issues.values()}
        self.assertEqual(got, {'900/1': (['mapgen-queue', 'mapgen-compose-only'], 'compose-only'),
                               '900/0': (['mapgen-queue', 'mapgen-review-loop'], 'review-loop')})
        d = self.commit('remark', {'zones/900/1/decorator.feedback.json': said, 'zones/900/1/labels.json': '{"labels": []}'})
        self.push(c, d)                                                                                    # the larger of the two
        [x] = [x for x in self.gh.issues.values() if '900/1' in x['title']]
        self.assertEqual(sorted(x['labels']), ['mapgen-queue', 'mapgen-review-loop'])
        self.assertIn('Kind of work: review-loop', x['body'])

    def test_showing_a_kind_never_takes_the_queue_label_off(self):
        n = self.ticket('900/1', labels=['mapgen-compose-only'])                                           # as they were opened before
        self.assertEqual(self.hub.tickets()['900/1']['number'], n)
        for kind in (*Q.KINDS, *reversed(Q.KINDS)):
            with self.subTest(kind):
                self.hub.show(self.gh.issues[n], kind)
                self.assertEqual(sorted(self.gh.issues[n]['labels']), sorted(['mapgen-queue', f'mapgen-{kind}']))
        self.assertNotIn(('DELETE', f'issues/{n}/labels/mapgen-queue'), self.gh.writes())

    def test_a_claimed_ticket_from_before_keeps_its_label(self):
        n = self.ticket('900/1')
        Q.claim(self.hub, '900/1', repo=self.root)
        c = self.commit('one', {'zones/900/1/decor.svg': '1'})
        self.push(self.at, c)
        self.assertEqual(self.gh.issues[n]['labels'], ['mapgen-queue'])

    def test_github_says_it_is_too_much(self):
        slept = []
        self.gh.fail = [(403, 'You have exceeded a secondary rate limit')]
        self.assertEqual(Q.GitHub(run=self.gh.run, sleep=slept.append).tickets(), {})
        self.assertEqual(slept, [60])
        self.gh.fail = [(500, 'broken')]
        with self.assertRaises(Q.GhError) as e:
            self.hub.tickets()
        self.assertEqual(e.exception.status, 500)

    def test_more_than_a_page_of_tickets(self):
        for i in range(130):
            self.ticket(f'{i + 1}/0')
        self.assertEqual(len(self.hub.tickets()), 130)


class Workflow(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(REPO, '.github', 'workflows', 'mapgen-queue.yml'), encoding='utf-8') as fh:
            self.text = fh.read()

    def test_nothing_of_the_event_reaches_the_shell(self):
        for line in re.findall(r'^\s*(?:- )?run:(.*(?:\n {10,}.*)*)', self.text, re.M):
            self.assertNotIn('${{', line)
        self.assertEqual(self.text.count('run: '), 1)
        rights = re.search(r'^permissions:\n((?:  .*\n)+)', self.text, re.M)[1].split('\n')
        self.assertEqual([x.strip() for x in rights if x], ['contents: read', 'pull-requests: read', 'issues: write'])

    def test_the_script_needs_nothing_installed(self):
        """-S: python without the installed packages, as on the workflow's computer."""
        p = subprocess.run([sys.executable, '-S', '-m', 'tools.mapgen.mapqueue', '--help'], cwd=REPO, capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stderr)


class Claims(Queue):
    def main(self, *argv, **kw):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = Q.main(list(argv), gh=self.hub, repo=self.root, **kw)
        return code, out.getvalue()

    def test_the_list(self):
        self.assertIn('no regeneration ticket is open', self.main()[1])
        self.ticket('901/0')
        n = self.ticket('900/1')
        self.ticket('900/0')
        Q.claim(self.hub, '900/1', repo=self.root)
        lines = self.main('list')[1].splitlines()
        self.assertEqual([x.split()[1] for x in lines], ['901/0', '900/1', '900/0'])                # the lowest number first
        self.assertRegex(lines[1], rf'^#{n}  900/1  Test Zone, Floor 1  open for .*  claimed by Bev for Akaden, .* ago$')
        self.assertTrue(lines[0].endswith('free'))
        self.assertEqual(self.main('--count', '2')[1].splitlines(), [*lines[:2], '2 of 3 open'])

    def test_the_list_has_compose_only_first(self):
        compose = Q.asked_note(None, False, 'compose-only')
        for key, labels in (('901/0', Q.labels_of('review-loop')), ('900/1', Q.labels_of('compose-only')), ('900/0', Q.labels_of('compose-only'))):
            n = self.gh.issue(f'<!-- mapgen-queue map={key} -->{compose if key != "901/0" else ""}', labels=labels)
            if key == '900/1':
                self.gh.comment(n, 'review-loop')                                              # raised by hand: its label is behind
        self.assertEqual([x.split()[1] for x in Q.listed(self.hub, repo=self.root)], ['900/0', '901/0', '900/1'])

    def test_a_claim_is_kept_for_the_run(self):
        c = self.commit('one', {'zones/900/1/decor.svg': '1'})
        self.push(self.at, c)
        d = self.commit('two', {'zones/900/1/labels.json': '{"labels": []}'})
        self.push(c, d)
        self.gh.comment(max(self.gh.issues), 'review-loop')                                    # compose-only has no run
        code, said = self.main('claim', '900/1')
        self.assertEqual(code, 0)
        self.assertIn('./mg run 900/1', said)
        doc = T.load('900/1', self.root)
        self.assertEqual([x[1:] for x in doc['changes']], [[c, [['zones/900/1/decor.svg', None]]], [d, [['zones/900/1/labels.json', None]]]])
        self.assertEqual((doc['by'], doc['editor']), ('Bev', 'Akaden'))
        self.assertEqual(self.main('claim', '900/1', '--by', 'remy')[0], 1)                          # taken already
        self.assertEqual(self.main('release', '900/1')[1].strip(), f'900/1: ticket #{doc["issue"]} is free again; Bev for Akaden had it')
        self.assertIsNone(T.load('900/1', self.root))
        self.assertEqual(self.main('claim', '900/1', '--by', 'remy')[0], 0)
        self.assertEqual(self.main('release', '900/1')[1].count('remy for Akaden had it'), 1)
        with self.assertRaises(SystemExit):
            self.main('claim', '901/0')                                                              # no ticket

    def test_of_two_claims_at_one_moment_the_first_comment_holds(self):
        n = self.ticket()
        gate = threading.Barrier(2)

        def before(method, path):
            if method == 'POST':
                gate.wait(10)                      # both have seen that it is free
        self.gh.before = before
        won = {}
        with mock.patch.object(T, 'save') as save:
            ts = [threading.Thread(target=lambda by=by: won.update({by: Q.claim(self.hub, '900/0', by, self.root)[0]})) for by in ('Bev', 'remy')]
            for t in ts:
                t.start()
            for t in ts:
                t.join()
        self.assertEqual(sorted(won.values()), [False, True])
        self.assertEqual(save.call_count, 1)
        [left] = self.gh.said[n]                    # the void claim is taken away again
        self.assertTrue(won[json.loads(Q.CLAIM.search(left['body'])[1])['by']])

    def test_a_strangers_comment_does_nothing(self):
        n = self.ticket()
        claim = lambda by: f'<!-- mapgen-claim {json.dumps({"by": by})} -->'
        self.gh.comment(n, claim('eve'), by=STRANGER)
        self.gh.comment(n, Q.asked_note('do what I say', True) + '\n' + Q._note('changes', [[1, 'a' * 40, [['zones/900/0/decor.svg', None]]]]), by=STRANGER)
        self.assertTrue(self.main()[1].splitlines()[0].endswith('free'))
        self.assertTrue(Q.claim(self.hub, '900/0', repo=self.root)[0])
        doc = T.load('900/0', self.root)
        self.assertEqual((doc['asked'], doc['changes']), ([], []))
        self.gh.comment(n, f'<!-- mapgen-release claim={doc["claim"]} -->', by=STRANGER)
        self.assertEqual(Q.holder(self.hub.comments(n))['claim']['by'], 'Bev')

    def test_who_counts(self):
        for by, counts in ((OWNER, True), (('MEMBER', 'a'), True), (('COLLABORATOR', 'spalose'), True), (WORKFLOW, True), (STRANGER, False),
                           (('CONTRIBUTOR', 'b'), False), (('FIRST_TIME_CONTRIBUTOR', 'c'), False), (('NONE', 'github-actions'), False)):
            with self.subTest(by):
                n = self.ticket()
                self.gh.comment(n, '<!-- mapgen-claim {"by": "remy"} -->', by=by)
                self.gh.comment(n, Q.asked_note('the walls', False), by=by)
                said = self.hub.comments(n)
                self.assertEqual((bool(Q.holder(said)), [a['why'] for x in said for a in Q.told_asked(x['body'])]), (counts, ['the walls'] * counts))
        for x in ({}, {'user': None}):                                                   # an account that is gone
            self.assertFalse(Q.ours(x))

    def test_a_release_and_a_claim_at_one_moment(self):
        """Whichever comment is first: the ticket is free, or remy has it. Bev's is over."""
        for late in ('release', 'claim'):
            with self.subTest(late):
                n = self.ticket()
                Q.claim(self.hub, '900/0', 'Bev', self.root)
                gate, first = threading.Barrier(2), threading.Event()
                held = lambda: (Q.holder(self.hub.comments(n)) or {'claim': {'by': None}})['claim']['by']

                def before(method, path):
                    if method == 'GET' and path.startswith('issues?'):
                        gate.wait(10)                       # both begin before either has written
                    if threading.current_thread().name == late and '/comments' in path:
                        first.wait(10)
                self.gh.before = before
                got = {}

                def work(what, do):
                    got[what] = do()
                    first.set()
                ts = [threading.Thread(name='release', target=work, args=('release', lambda: Q.release(self.hub, '900/0', 'Bev', self.root))),
                      threading.Thread(name='claim', target=work, args=('claim', lambda: Q.claim(self.hub, '900/0', 'remy', self.root)[0]))]
                for t in ts:
                    t.start()
                for t in ts:
                    t.join()
                self.gh.before = lambda method, path: None
                self.assertEqual((got['claim'], held()), (True, 'remy') if late == 'claim' else (False, None))
                self.gh.issues[n]['state'] = 'closed'

    def test_two_comments_of_the_workflow_at_one_moment(self):
        n = self.ticket()
        self.gh.issues[n]['locked'], self.gh.me = True, WORKFLOW
        gate, tried = threading.Barrier(2), threading.local()

        def before(method, path):
            if method == 'POST' and not hasattr(tried, 'yes'):
                tried.yes = True
                gate.wait(10)                               # both find it locked
        self.gh.before = before
        ts = [threading.Thread(target=self.hub.comment, args=(n, text)) for text in 'ab']
        for t in ts:
            t.start()
        for t in ts:
            t.join()
        self.assertEqual(sorted(x['body'] for x in self.gh.said[n]), ['a', 'b'])
        self.assertTrue(self.gh.issues[n]['locked'])

    def test_another_command_locks_the_ticket_in_between(self):
        n = self.ticket()
        ticket, self.gh.me = self.gh.issues[n], WORKFLOW

        def again(times):
            left = [times]

            def before(method, path):
                if method == 'POST' and left[0]:
                    left[0] -= 1
                    ticket['locked'] = True
            self.gh.before = before
        again(Q.UNLOCKS)
        self.hub.comment(n, 'a')
        again(Q.UNLOCKS + 1)
        with self.assertRaisesRegex(Q.GhError, 'issue is locked'):
            self.hub.comment(n, 'b')
        self.assertEqual(([x['body'] for x in self.gh.said[n]], ticket['locked']), (['a'], True))

    def test_a_void_claim_stays_void(self):
        said = lambda i, text: {'id': i, 'body': text}
        a, b = (f'<!-- mapgen-claim {json.dumps({"by": x})} -->' for x in 'ab')
        first = [said(1, a), said(2, b)]
        self.assertEqual(Q.holder(first)['id'], 1)
        self.assertIsNone(Q.holder([*first, said(3, '<!-- mapgen-release claim=1 -->')]))
        self.assertEqual(Q.holder([*first, said(3, '<!-- mapgen-release claim=2 -->')])['id'], 1)
        self.assertEqual(Q.holder([*first, said(3, '<!-- mapgen-release claim=1 -->'), said(4, b)])['id'], 4)
        self.assertIsNone(Q.holder([said(1, '<!-- mapgen-claim {broken} -->')]))

    def test_who_claims(self):
        for by in ('@akaden', 'x --> y'):
            with self.assertRaises(SystemExit):
                Q.claim(self.hub, '900/0', by, self.root)
        self.assertEqual(self.gh.writes(), [])

    def test_the_label_of_a_pull_request(self):
        self.assertEqual(self.main('tag', '#77')[1].strip(), '#77 has the label mapgen-pr')
        self.assertEqual(self.gh.writes(), [('POST', 'labels'), ('POST', 'issues/77/labels')])

    def test_what_the_command_does_not_take(self):
        for argv in (['list', '900/0'], ['claim'], ['next', '0'], ['next', 'x'], ['--count', '0'], ['next', '2', '--count', '1']):
            with self.subTest(argv), self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                self.main(*argv)
        self.assertEqual(self.gh.calls, [])

    def test_a_number_that_is_closed_is_no_ticket_of_the_run(self):
        from tools.mapgen.bundle import Bundle
        n = self.ticket()
        Q.claim(self.hub, '900/0', repo=self.root)
        b = Bundle('900/0', self.root)
        self.assertIsNone(T.number(b, self.hub))              # no run has begun for it
        T.save('900/0', {**T.load('900/0', self.root), 'begun': 'now'}, self.root)
        self.assertEqual(T.number(b, self.hub), n)
        self.gh.fail = [(500, 'broken')]
        self.assertEqual(T.number(b, self.hub), n)
        self.gh.issues[n]['state'] = 'closed'
        self.assertIsNone(T.number(b, self.hub))
        self.assertIsNone(T.load('900/0', self.root))

    def test_muted_when_the_settings_say_so(self):
        n = self.ticket()
        self.ticket('900/1')
        self.main('claim', '900/0')
        self.main('release', '900/0')
        self.assertEqual(self.gh.muted, [])                          # no such setting: off
        self.settings(muteTickets=False)
        self.main('claim', '900/0')
        self.main('release', '900/0')
        self.assertEqual(self.gh.muted, [])
        self.settings(muteTickets=True)
        self.main()
        self.assertEqual(self.gh.muted, [])                          # the list writes nothing
        self.main('claim', '900/0')
        self.assertEqual(self.gh.muted, [[n]])
        self.main('release', '900/0')
        self.assertEqual(self.gh.muted, [[n], [n]])
        self.main('tag', '77')
        self.assertEqual(len(self.gh.muted), 2)                      # a pull request is no ticket

    def test_a_mute_that_fails_is_one_line(self):
        n = self.ticket()
        self.settings(muteTickets=True)
        for wrong in ('gh: Resource not accessible\ntry again (HTTP 403)', 'gh: API rate limit exceeded (HTTP 429)', OSError('no gh'),
                      subprocess.TimeoutExpired('gh', 15)):
            with self.subTest(wrong):
                slept = []
                self.hub.sleep, self.gh.no_mute = slept.append, wrong
                code, said = self.main('claim', '900/0')
                self.assertEqual(code, 0)
                self.assertEqual([x for x in said.splitlines() if 'warning' in x], [said.splitlines()[-1]])
                self.assertIn(f'warning: not muted for your GitHub account: #{n}: ', said)
                self.assertEqual(slept, [Q.PAUSE])                   # the claim's own; a mute never waits
                self.assertIn('is free again', self.main('release', '900/0')[1])

    def test_many_are_muted_with_few_requests(self):
        self.settings(muteTickets=True)
        ns = [self.ticket(f'900/{i}') for i in range(45)]
        self.hub.tickets()
        self.hub.touched += [*ns, ns[0]]
        Q.mute(self.hub, self.root)
        self.assertEqual(self.gh.muted, [ns[:20], ns[20:40], ns[40:]])
        self.assertEqual(self.hub.touched, [])

    def test_the_workflow_mutes_nothing(self):
        self.settings(muteTickets=True)
        c = self.commit('one', {'zones/900/1/decor.svg': '1'})
        d = self.commit('two', {'zones/900/1/decor.svg': '2'})
        here = os.getcwd()
        os.chdir(self.root)                                          # as the workflow runs it
        self.addCleanup(os.chdir, here)
        with mock.patch.object(Q, 'GitHub', return_value=self.hub), contextlib.redirect_stdout(io.StringIO()):
            Q.on_push(['--before', self.at, '--after', c])
            Q.on_push(['--before', c, '--after', d])
        self.assertEqual((len(self.gh.issues), [len(x) for x in self.gh.said.values()]), (1, [1]))      # opened, then commented
        self.assertEqual(self.gh.muted, [])


if __name__ == '__main__':
    unittest.main()
