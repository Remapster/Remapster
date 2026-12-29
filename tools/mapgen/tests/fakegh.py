"""A stand-in for the `gh` command: the parts of GitHub that mapqueue.py asks, in memory. Nothing here reaches the network."""
import json
import re
import threading
from types import SimpleNamespace
from urllib.parse import parse_qs, urlsplit

WHEN = '2026-12-24T10:00:00Z'
OWNER, WORKFLOW, STRANGER = ('OWNER', 'AkadenTK'), ('NONE', 'github-actions[bot]'), ('NONE', 'somebody')      # (author_association, name)


class FakeGh:
    """Give `run` to mapqueue.GitHub. `pulls`: {commit: [pull requests]}; `before(method, path)` is called ahead of each request."""
    def __init__(self):
        self.issues, self.said, self.labels, self.pulls, self.calls, self.fail = {}, {}, {}, {}, [], []
        self.files, self.bodies, self.opened = {}, {}, {}              # {pull request: its files}, {pull request: its text}
        self.muted, self.no_mute = [], None           # [the tickets of each request]; what gh says, or raises, when muting fails
        self.before, self.n, self.lock = lambda method, path: None, 100, threading.RLock()
        self.me = OWNER                               # whose account `gh` runs as

    def new(self):
        with self.lock:
            self.n += 1
            return self.n

    def issue(self, body, title='t', state='open', labels=('mapgen-queue',), by=OWNER):
        i = self.new()
        self.issues[i] = {'number': i, 'node_id': f'I_{i}', 'title': title, 'body': body, 'state': state, 'labels': list(labels), 'created_at': WHEN,
                          'locked': False, **self.author(by)}
        self.said[i] = []
        return i

    def author(self, by):
        return {'author_association': by[0], 'user': {'login': by[1]}}

    def comment(self, issue, body, by=OWNER):
        x = {'id': self.new(), 'body': body, 'created_at': WHEN, **self.author(by)}
        self.said[issue].append(x)
        return x

    def pr(self, number, commit, labels=(), message_only=False):
        doc = {'number': number, 'merged_at': WHEN, 'base': {'ref': 'master'}, 'merge_commit_sha': commit, 'labels': [{'name': x} for x in labels]}
        self.pulls[number] = doc
        if not message_only:
            self.pulls.setdefault(commit, []).append(doc)

    def writes(self):
        return [(m, p) for m, p, _ in self.calls if m != 'GET']

    def run(self, cmd, input='', **kw):
        if cmd == ['gh', 'api', 'graphql', '--input', '-']:
            return self.graphql(json.loads(input)['query'])
        assert cmd[:3] == ['gh', 'api', '--method'], cmd
        method, path = cmd[3], cmd[4].removeprefix('repos/{owner}/{repo}/')
        body = json.loads(input) if input else None
        self.before(method, path)
        with self.lock:
            self.calls.append((method, path, body))
            status, got = self.fail.pop(0) if self.fail else self.answer(method, path, body)
        if status >= 400:
            return SimpleNamespace(returncode=1, stdout=json.dumps(got), stderr=f'gh: {got} (HTTP {status})')
        return SimpleNamespace(returncode=0, stdout='' if got is None else json.dumps(got), stderr='')

    def graphql(self, query):
        """The one mutation that mapqueue.py sends."""
        if isinstance(self.no_mute, Exception):
            raise self.no_mute
        if self.no_mute:
            return SimpleNamespace(returncode=1, stdout='{"data": null}', stderr=self.no_mute)
        one = r'a(\d+): updateSubscription\(input: \{subscribableId: "I_\1", state: IGNORED\}\) \{subscribable \{viewerSubscription\}\}'
        assert re.sub(one, '', query).replace(' ', '') == 'mutation{}', query
        self.muted.append([int(n) for n in re.findall(one, query)])
        return SimpleNamespace(returncode=0, stdout='{"data": {}}', stderr='')

    def answer(self, method, path, body):
        at = urlsplit(path)
        q = {k: v[0] for k, v in parse_qs(at.query).items()}
        page = lambda xs: xs[(int(q.get('page', 1)) - 1) * int(q.get('per_page', 30)):][:int(q.get('per_page', 30))]
        if (method, at.path) == ('GET', 'issues'):
            return 200, page([{**x, 'comments': len(self.said[i])} for i, x in sorted(self.issues.items(), reverse=True)
                              if x['state'] == q['state'] and q['labels'] in x['labels']])
        if (method, at.path) == ('POST', 'issues'):
            return 201, self.issues[self.issue(body['body'], body['title'], labels=body['labels'], by=self.me)]
        if method == 'GET' and (m := re.fullmatch(r'issues/(\d+)', at.path)):
            return (200, self.issues[int(m[1])]) if int(m[1]) in self.issues else (404, 'Not Found')
        if m := re.fullmatch(r'issues/(\d+)/comments', at.path):
            if method == 'POST' and self.issues[int(m[1])]['locked'] and self.me != OWNER:
                return 403, 'Unable to create comment because issue is locked.'
            return (200, page(self.said[int(m[1])])) if method == 'GET' else (201, self.comment(int(m[1]), body['body'], self.me))
        if m := re.fullmatch(r'issues/(\d+)/lock', at.path):
            self.issues[int(m[1])]['locked'] = {'PUT': True, 'DELETE': False}[method]
            return 204, None
        if m := re.fullmatch(r'issues/comments/(\d+)', at.path):
            for xs in self.said.values():
                xs[:] = [x for x in xs if x['id'] != int(m[1])]
            return 204, None
        if m := re.fullmatch(r'issues/(\d+)/labels', at.path):
            if int(m[1]) in self.issues:
                have = self.issues[int(m[1])]['labels']
                have += [x for x in body['labels'] if x not in have]
            return 200, [{'name': x} for x in body['labels']]
        if m := re.fullmatch(r'issues/(\d+)/labels/(.+)', at.path):
            have = self.issues[int(m[1])]['labels']
            if m[2] not in have:
                return 404, 'Label does not exist'
            have.remove(m[2])
            return 200, []
        if method == 'PATCH' and (m := re.fullmatch(r'issues/(\d+)', at.path)):
            self.issues[int(m[1])].update(body)
            return 200, self.issues[int(m[1])]
        if (method, at.path) == ('POST', 'pulls'):
            n = self.new()
            self.opened[n] = body
            self.issues.setdefault(n, {'number': n, 'labels': [], 'state': 'pr', 'body': body['body'], **self.author(self.me)})
            return 201, {'number': n, 'html_url': f'https://example.invalid/pull/{n}'}
        if m := re.fullmatch(r'pulls/(\d+)/files', at.path):
            return 200, page(self.files.get(int(m[1]), []))
        if method == 'PATCH' and (m := re.fullmatch(r'pulls/(\d+)', at.path)):
            self.bodies[int(m[1])] = body['body']
            return 200, {}
        if method == 'GET' and (m := re.fullmatch(r'pulls/(\d+)', at.path)) and int(m[1]) in self.bodies:
            return 200, {'body': self.bodies[int(m[1])]}
        if m := re.fullmatch(r'labels/(.+)', at.path):
            return (200, {'name': m[1]}) if m[1] in self.labels else (404, 'Not Found')
        if (method, at.path) == ('POST', 'labels'):
            self.labels[body['name']] = body
            return 201, body
        if m := re.fullmatch(r'commits/(\w+)/pulls', at.path):
            return 200, self.pulls.get(m[1], [])
        if m := re.fullmatch(r'pulls/(\d+)', at.path):
            return (200, self.pulls[int(m[1])]) if int(m[1]) in self.pulls else (404, 'Not Found')
        raise AssertionError(f'{method} {path}')
