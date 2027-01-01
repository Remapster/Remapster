"""Regeneration tickets: GitHub issues that say a map needs to be generated again (SPEC 48). Our own code.

On a push to master .github/workflows/mapgen-queue.yml runs

    python3 -m tools.mapgen.mapqueue --before SHA --after SHA [--dry-run]

It opens a ticket for each map whose files changed (rendered.py), or comments on the map's open one. It leaves out a map whose
change came in through a pull request with the label `mapgen-pr` that also remade the map's picture, or that is a run of the map with
the same picture, but for a remark that no run has answered. For the coordinator:

    mapgen q [--count N]                  the open tickets in the order of `q next`: map, age, who has claimed it
    mapgen q next N [--by WHO]            take the first N free jobs: the compose-only tickets together, then a run
                                          for each other ticket, the oldest first (startnext.py)
    mapgen q compose [N] [--by WHO]       claim the free compose-only tickets and compose their maps, in one pull request
                                          (composenext.py)
    mapgen q claim <map> [--by WHO]       claim one ticket, and start nothing
    mapgen q release <map> [--by WHO]     give it back
    mapgen q regen <maps or zones> ...    open tickets by hand (regen.py)
    mapgen q tag <pull request's number>  put the label `mapgen-pr` on a pull request that has generated maps again

**The kind of work** (KINDS): compose-only (no role works), review-loop (compose, the review, a role when a finding sends the map
back) or full-regeneration (all roles). The workflow gives it by what changed (`kind_of_change`), `regen --kind` names it, and a member
may ask for one with its name on a line of its own in a comment, such as `review-loop` (BY_HAND).
It is worked out from the ticket and all its comments that count, when it is asked (`kind_of`): the largest wins, whatever the order.
A label and a line of the text show it. Every ticket has the label `mapgen-queue` as well, whatever its kind.

**A ticket belongs to a map** by its label and a hidden marker in its text, so its title may be edited. A second marker has what
changed, for the run (ticket.py), a third what somebody asked for by hand. A claim is a comment with a marker: everybody here uses one GitHub account, so an assignee would
say nothing. Of two claims the one with the lower comment id holds, until a release names it. A claim made while another held is void,
also after that one's release. A claimed ticket is never claimed again.

**Only members count.** In a public repository everybody can comment, and what a ticket says reaches agents with a shell. So `GitHub`
gives out only the tickets and comments of the repository's members and of the workflow (`ours`), and locks each ticket when it opens it:
GitHub then takes comments only from those who may write to the repository.

**Muted.** `gh` runs as a person's account, and GitHub subscribes that account to every ticket it opens or comments on. With `muteTickets`
in local.settings.json these commands set such tickets to "ignored" for it (`mute`). The workflow never does: it is nobody's account.

Everything goes through `gh api`, which finds the repository by GH_REPO or git's remote. Only the standard library is used at the
top: the workflow has nothing installed.
"""
import argparse
import contextlib
import datetime
import json
import os
import re
import subprocess
import sys
import time

from . import rendered as RD

KINDS = ('compose-only', 'review-loop', 'full-regeneration')     # the smallest first
KIND_LABELS = {k: f'mapgen-{k}' for k in KINDS}
QUEUE, PR, COMPOSE = 'mapgen-queue', 'mapgen-pr', KIND_LABELS['compose-only']
KIND_LINE = re.compile(r'^Kind of work: .*$', re.M)
BY_HAND = re.compile(rf'^ {{0,3}}({"|".join(KINDS)})[ \t\r]*$', re.M | re.I)   # a line of its own: a mention in a sentence is none
QUOTE = re.compile(r'^ {0,3}>.*(\n(?![ \t\r]*$).*)*', re.M)                                # with the lines that Markdown draws into it
FENCE = re.compile(r'^ {0,3}(```|~~~).*?(^ {0,3}\1|\Z)', re.M | re.S)                  # quoted as code, it is none either
LABELS = {QUEUE: ('d4a72c', 'Regeneration ticket: a map that needs to be generated again'),
          PR: ('1f6feb', 'A pull request that has generated maps with mapgen'),
          COMPOSE: ('c2e0c6', 'Regeneration ticket, compose-only: no role works'),
          'mapgen-review-loop': ('fbca04', 'Regeneration ticket, review-loop: compose, then the review'),
          'mapgen-full-regeneration': ('d93f0b', 'Regeneration ticket, full-regeneration: all roles work')}
OF_MAP = re.compile(r'<!-- mapgen-queue map=(\d+/\d+) -->')
CLAIM = re.compile(r'<!-- mapgen-claim (\{.*?\}) -->')
CHANGES = re.compile(r'<!-- mapgen-changes (\[.*?\]) -->')
ASKED = re.compile(r'<!-- mapgen-asked (\{.*?\}) -->')
RELEASE = re.compile(r'<!-- mapgen-release claim=(\d+) -->')
MERGE = re.compile(r'Merge pull request #(\d+) ')
COMPOSED_BY = re.compile(r'mapgen/compose-\d+')   # the branch of a pull request of `q compose` (composenext.py)
MASTER = 'master'
MEMBERS = {'OWNER', 'MEMBER', 'COLLABORATOR'}       # what GitHub calls the author of an issue or comment (`author_association`)
WORKFLOW = 'github-actions[bot]'            # it calls the workflow's own account NONE. No person's name can have brackets
UNLOCKS = 3                                 # times a comment unlocks its ticket before it gives up
WHY_MOST = 2000                             # letters of a reason
FILES_MOST = 30                             # named in an issue or comment
PAUSE = 1.0                                 # seconds after each write: GitHub's advice against its limit for new content
WAITS = (60, 120, 240)                      # seconds before another try when GitHub says it was too much
TIMEOUT = 60
MUTE_MOST = 20                              # tickets muted with one request
MUTE_TIMEOUT = 15                           # seconds; a mute is tried once


def seen(sha):
    """The marker of a push in an issue or comment: a workflow that runs again says nothing twice."""
    return f'<!-- mapgen-queue push={sha} -->'


# ---- GitHub ---------------------------------------------------------------------------------------------------------

class GhError(Exception):
    def __init__(self, said):
        super().__init__(said)
        m = re.search(r'HTTP (\d{3})', said)
        self.status = int(m[1]) if m else None


def ours(x):
    """Whether a member of the repository wrote this issue or comment, or the workflow."""
    return x.get('author_association') in MEMBERS or (x.get('user') or {}).get('login') == WORKFLOW


def from_here(pr):
    """Whether a pull request's branch is one of this repository, which only those who may write to it can make. A fork's branch has
    whatever name its owner likes. GitHub gives no repository for a fork that is gone."""
    home = lambda side: ((pr.get(side) or {}).get('repo') or {}).get('id')
    return home('head') is not None and home('head') == home('base')


class GitHub:
    """What the queue asks of GitHub. With `dry` every write is only noted in `wrote`."""
    def __init__(self, dry=False, run=subprocess.run, sleep=time.sleep):
        self.dry, self.run, self.sleep, self.wrote = dry, run, sleep, []
        self.nodes, self.touched = {}, []         # {ticket: its id in GraphQL}; the tickets written on and not muted since

    def api(self, method, path, body=None):
        if self.dry and method != 'GET':
            self.wrote.append((method, path, body))
            return {'number': 0, 'id': 0}
        cmd = ['gh', 'api', '--method', method, f'repos/{{owner}}/{{repo}}/{path}'] + ['--input', '-'] * (body is not None)
        for wait in (*WAITS, None):
            try:
                p = self.run(cmd, input='' if body is None else json.dumps(body), capture_output=True, text=True, encoding='utf-8',
                             errors='replace', timeout=TIMEOUT)
            except (OSError, subprocess.SubprocessError) as e:
                raise GhError(f'gh: {type(e).__name__}: {e}') from None
            if not p.returncode:
                break
            said = f'{p.stderr.strip()} {p.stdout.strip()}'.strip()
            if wait is None or not re.search('rate limit|HTTP 429', said, re.I):
                raise GhError(said or f'gh: exit {p.returncode}')
            self.sleep(wait)
        if method != 'GET':
            self.sleep(PAUSE)
        return json.loads(p.stdout) if p.stdout.strip() else None

    def all(self, path):
        """Every page of a list."""
        out, n = [], 1
        while True:
            got = self.api('GET', f'{path}{"&" if "?" in path else "?"}per_page=100&page={n}')
            out += got
            if len(got) < 100:
                return out
            n += 1

    def tickets(self):
        """{map: its open ticket}, the lowest number first; of two for one map the older one. A stranger's issue is none, whatever its label."""
        out = {}                                  # every ticket has QUEUE; one from before 2026-12-29 may have only COMPOSE
        found = {x['number']: x for label in (QUEUE, COMPOSE) for x in self.all(f'issues?state=open&labels={label}')}
        for x in sorted(found.values(), key=lambda x: x['number']):
            m = OF_MAP.search(x.get('body') or '')
            if m and 'pull_request' not in x and ours(x):
                self.nodes[x['number']] = x.get('node_id')
                out.setdefault(m[1], x)
        return out

    def comments(self, number):
        """A ticket's comments by members and the workflow, the oldest first."""
        return sorted(filter(ours, self.all(f'issues/{number}/comments')), key=lambda x: x['id'])

    def comment(self, number, text):
        unlocked = False
        try:
            for left in reversed(range(UNLOCKS + 1)):
                try:
                    got = self.api('POST', f'issues/{number}/comments', {'body': text})
                    break
                except GhError as e:              # GitHub lets the workflow unlock a ticket, but not comment on a locked one
                    if not left or e.status != 403 or 'issue is locked' not in str(e):
                        raise
                self.api('DELETE', f'issues/{number}/lock')           # again, when another command locked it in between
                unlocked = True
        finally:
            if unlocked:
                self.lock(number)
        self.touched.append(number)
        return got

    def open(self, title, body, labels=(QUEUE,)):
        """Open a ticket, and lock it."""
        got = self.api('POST', 'issues', {'title': title, 'body': body, 'labels': list(labels)})
        self.nodes[got['number']] = got.get('node_id')
        self.touched.append(got['number'])
        if not self.dry:
            self.lock(got['number'])
        return got

    def lock(self, number):
        """Let only those comment who may write to the repository. A failure is a warning: `ours` leaves strangers out all the same."""
        try:
            self.api('PUT', f'issues/{number}/lock')
        except GhError as e:
            print(f'warning: ticket #{number} is not locked: {one_line(str(e))[:300]}', file=sys.stderr)

    def ignore(self, numbers):
        """Set these tickets to "ignored" for the account of `gh`: silent through later comments too, which "unsubscribed" is not. One
        request, tried once, with no wait: nothing may hang on it."""
        each = ' '.join(f'a{n}: updateSubscription(input: {{subscribableId: {json.dumps(self.nodes[n])}, state: IGNORED}}) '
                        '{subscribable {viewerSubscription}}' for n in numbers)
        p = self.run(['gh', 'api', 'graphql', '--input', '-'], input=json.dumps({'query': f'mutation {{{each}}}'}), capture_output=True,
                     text=True, encoding='utf-8', errors='replace', timeout=MUTE_TIMEOUT)
        if p.returncode:
            raise GhError(p.stderr.strip() or p.stdout.strip() or f'gh: exit {p.returncode}')

    def label(self, name):
        """Make a label when it is missing."""
        try:
            self.api('GET', f'labels/{name}')
        except GhError as e:
            if e.status != 404:
                raise
            colour, what = LABELS[name]
            try:
                self.api('POST', 'labels', {'name': name, 'color': colour, 'description': what})
            except GhError as e:
                if e.status != 422:               # somebody made it meanwhile
                    raise

    def show(self, issue, kind):
        """Make a ticket's labels and its line of text say this kind of work. It writes only what is not so yet."""
        have = labels_on(issue)
        n, want = issue['number'], labels_of(kind)
        for name in want:                         # first the new ones: a ticket is never left without its label
            if name not in have:
                self.label(name)
                self.api('POST', f'issues/{n}/labels', {'labels': [name]})
        for name in sorted(have & {QUEUE, *KIND_LABELS.values()} - set(want)):
            try:
                self.api('DELETE', f'issues/{n}/labels/{name}')
            except GhError as e:
                if e.status != 404:
                    raise
        body, line = issue.get('body') or '', f'Kind of work: {kind}'
        new = KIND_LINE.sub(line, body, 1) if KIND_LINE.search(body) else body.replace('<!-- mapgen-queue map=', f'{line}\n\n<!-- mapgen-queue map=', 1)
        if new != body:
            self.api('PATCH', f'issues/{n}', {'body': new})

    def merged(self, sha, message=''):
        """The merged pull request that brought a commit to master, or None."""
        try:
            got = self.api('GET', f'commits/{sha}/pulls')
        except GhError as e:
            if e.status not in (404, 422):        # GitHub has no such commit: a dry run on one made here
                raise
            return None
        for pr in got:
            if pr.get('merged_at') and pr['base']['ref'] == MASTER:
                return pr
        m = MERGE.match(message)                  # GitHub has not joined the two yet: by the merge's own words, if it says the same
        pr = self.api('GET', f'pulls/{m[1]}') if m else None
        return pr if pr and pr.get('merge_commit_sha') == sha else None


# ---- a push to master -----------------------------------------------------------------------------------------------

def plan(repo, gh, before, after, labelled=()):
    """([(map, [(the pull request's number or None, the commit, [Reason])])], [(map, number)] of those left out) of a push.
    `labelled`: numbers of pull requests to take as if they had the label (a dry run)."""
    last = repo.commit(after)
    if not last:
        raise SystemExit(f'{after}: no such commit here')
    first = repo.commit(before)
    if first:
        commits = repo.git('rev-list', '--first-parent', '--reverse', f'{first}..{last}').split()
    else:                                         # a first push, or one whose `before` is gone: its last commit alone
        commits, first = [last], repo.commit(f'{last}^')
    net = repo.changed(first, last)               # what a push changed and changed back is no change
    groups, at = {}, {}                           # {pull request, or a commit without one: [touched, remade]}
    for c in commits:
        parent = repo.commit(f'{c}^')
        found, pictures = RD.touched(repo, parent, c), RD.remade(repo, parent, c)
        if not found and not pictures:
            continue
        pr = gh.merged(c, repo.git('log', '-1', '--format=%B', c))
        key = pr['number'] if pr else c
        at[key] = c, bool(pr) and (key in labelled or any(x['name'] == PR for x in pr['labels']))
        reasons, remade = groups.setdefault(key, ({}, set()))
        remade |= pictures
        # `q compose` may change what no picture shows (the addon's shapes). Anywhere else a new map.svg alone may be a hand's work.
        # GitHub keeps the branch's name in a merged pull request, also once the branch is deleted
        if pr and from_here(pr) and COMPOSED_BY.fullmatch(pr['head']['ref']):
            remade |= RD.remade(repo, parent, c, 'map.svg')
        for m, why in found.items():
            reasons.setdefault(m, set()).update(why)
    out, left = {}, []
    for key, (reasons, remade) in groups.items():
        c, ours = at[key]
        for m, why in reasons.items():
            why = sorted((r for r in why if r.path in net), key=lambda r: (r.path, r.original or ''))
            if not why:
                continue
            if ours and (m in remade or _ran(repo, c, m)):
                why = [r for r in why if _asks(repo, c, m, r.path)]
                for x, more in _meanwhile(repo, c, m):
                    pr = gh.merged(x, repo.git('log', '-1', '--format=%B', x))
                    out.setdefault(m, []).append((pr['number'] if pr else None, x, more))
            if why:
                out.setdefault(m, []).append((key if isinstance(key, int) else None, c, why))
            elif m not in out:
                left.append((m, key))
    return sorted(out.items(), key=lambda x: RD.key_order(x[0])), sorted(left, key=lambda x: RD.key_order(x[0]))


def _ran(repo, commit, key):
    """Whether what `commit` brings in is a run of the map that ended well, with nothing the map is made of changed after it: its picture
    can come out as it was (92/15 in #636). A change by hand after the run keeps its ticket."""
    run = repo.git('log', '-1', '--format=%H', f'{commit}^..{commit}', '--', f'zones/{key}/{RD.RUN}').strip()
    if not run or (repo.doc(run, f'zones/{key}/{RD.RUN}') or {}).get('outcome') != 'ended':
        return False
    return not any(p.startswith(f'zones/{key}/') and RD.is_input(p) and not p.endswith('.feedback.json') for p in repo.changed(run, commit))


def _asks(repo, commit, key, path):
    """Whether a feedback file has a new or changed remark that no run has answered: one "for next time" after the last run in the pull
    request that `commit` brings in, or any in a pull request without a run of the map, such as one from the map editor."""
    if not path.endswith('.feedback.json'):
        return False
    before = repo.commit(f'{commit}^')
    run = repo.git('log', '-1', '--format=%H', f'{before}..{commit}', '--', f'zones/{key}/{RD.RUN}').strip()
    was = RD.remarks(repo.doc(run or before, path))
    return any(was.get(i) != r for i, r in RD.remarks(repo.doc(commit, path)).items())


def _meanwhile(repo, merge, key):
    """[(commit, [Reason])]: what touched a map on master while the run was at work whose branch this merge brings in. The run did not
    have it, and the ticket that got a comment on it is closed by the merge."""
    ours, theirs = repo.commit(f'{merge}^1'), repo.commit(f'{merge}^2')
    base = theirs and (repo.git('merge-base', ours, theirs, check=False) or '').strip()
    if not base or base == ours:
        return []
    net, out = repo.changed(base, ours), []
    for x in repo.git('rev-list', '--first-parent', '--reverse', f'{base}..{ours}').split():
        why = sorted((r for r in RD.touched(repo, repo.commit(f'{x}^'), x).get(key, ()) if r.path in net), key=lambda r: (r.path, r.original or ''))
        out += [(x, why)] if why else []
    return out


def plain(text):
    """A name for Markdown, with nothing in it that GitHub would take for a mention, a link or HTML."""
    return re.sub(r'([\\`*_\[\]<>#|~$])', r'\\\1', str(text).replace('&', '&amp;')).replace('@', '(at)')


def one_line(text):
    """Text of somebody's as one line, without control characters and what else does not show."""
    return ' '.join(''.join(c if c.isprintable() else ' ' for c in text).split())


def name_of(repo, at, key):
    """(the zone's name, the map's own name or None) at a commit."""
    zone, mid = key.split('/')
    doc = repo.zone(at, zone) or {}
    own = next((m.get('name') for m in doc.get('maps', []) if str(m.get('id')) == mid), None)
    return doc.get('name') or f'Zone {zone}', own if own != doc.get('name') else None


def changes_md(changes):
    """The changes of a map as lines: where each came from, and its files."""
    out = []
    for number, commit, why in changes:
        out.append(f'- In {f"#{number}, commit " if number else ""}{commit}:')
        for r in why[:FILES_MOST]:
            path = r.path if re.fullmatch(r'[\w./-]+', r.path) else r.path.encode('unicode_escape').decode().replace('`', "'")
            out.append(f'  - `{path}`' + (f', of its original {r.original}'
                                          if r.original else ''))
        if len(why) > FILES_MOST:
            out.append(f'  - and {len(why) - FILES_MOST} more files')
    return '\n'.join(out)


def _note(name, doc):
    """A marker with a value in it that cannot end the comment, hold another marker or mention anybody."""
    return f'<!-- mapgen-{name} ' + json.dumps(doc).replace('--', '-\\u002d').replace('@', '\\u0040').replace('&', '\\u0026') + ' -->'


def changes_note(changes):
    """The changes for the run that takes the ticket: a marker with [[pull request, commit, [[file, original]]]]."""
    return _note('changes', [[n, c, [[r.path, r.original] for r in why]] for n, c, why in changes])


def asked(why, fresh, kind=None):
    """What somebody asked for, as the marker holds it. Without `kind` it is as older code wrote it. With less than full the reason is
    a `note`: older code takes a `why` to mean that all roles work."""
    out = {'why': why, 'fresh': bool(fresh)}
    if kind:
        out['kind'] = kind
        if why and kind != 'full-regeneration':
            out.update(why=None, note=why)
    return out


def asked_note(why, fresh, kind=None):
    """What somebody asked for with `mapgen q regen`, for the run: the reason or None, whether the drawing starts from nothing, and the
    kind of work when one was named."""
    return _note('asked', asked(why, fresh, kind))


def told_asked(text):
    """[{why, fresh, and kind and note where there are any}] of a ticket's or comment's markers. Any member may edit the text, so it is taken as `asked_note` would have had it."""
    out = []
    for m in ASKED.finditer(text or ''):
        try:
            got = json.loads(m[1])
        except ValueError:
            continue
        said = lambda k: (one_line(got[k])[:WHY_MOST] or None) if isinstance(got.get(k), str) else None
        out.append({'why': said('why'), 'fresh': got.get('fresh') is True,
                    **({'kind': got['kind']} if got.get('kind') in KINDS else {}), **({'note': said('note')} if said('note') else {})})
    return out


def kind_asked(a):
    """The kind of work of one request: the one it names, else what mapgen does with it."""
    return a.get('kind') or ('full-regeneration' if a['why'] or a['fresh'] else 'review-loop')


def by_hand(text):
    """The kinds of work that somebody wrote as a line of their own, `review-loop` say."""
    return [k.lower() for k in BY_HAND.findall(QUOTE.sub('', FENCE.sub('', text or '')))]


def asked_of(text):
    """All that one text asks for: its markers, and its lines by hand as requests with a kind alone."""
    return told_asked(text) + [{'why': None, 'fresh': False, 'kind': k} for k in by_hand(text)]


def kind_of_change(path, original=None):
    """The kind of work that a file that changed on master needs. What compose reads needs compose alone. An editor's remark needs a
    review loop. So does map.svg, since compose would draw over what was changed by hand in it, and a file of an alternate's original:
    the alternate's patch keeps the version it was made from, so composing alone would bring nothing in."""
    return 'review-loop' if original or path.endswith(('.feedback.json', '/map.svg')) else 'compose-only'


def kind_of(texts):
    """The kind of work a ticket needs, by its text and comments (`ours` alone): the largest of what was asked for and of what changed
    on master, in any order. None: it says neither."""
    found = []
    for x in texts:
        text = x.get('body') or ''
        found += [kind_asked(a) for a in asked_of(text)]
        found += [kind_of_change(p, of) for _, _, files in told_changes(text) for p, of in files]
    return max(found, key=KINDS.index, default=None)


def labels_on(issue):
    return {x if isinstance(x, str) else x['name'] for x in issue.get('labels', ())}


def has_kind(issue):
    """Whether a ticket shows a kind of work."""
    return bool(labels_on(issue) & set(KIND_LABELS.values()))


def labels_of(kind):
    """The labels of a ticket of this kind."""
    return [QUEUE, *([KIND_LABELS[kind]] if kind else [])]


def told_changes(text):
    """The changes of a ticket's or comment's marker; what does not look like one is left out: any member may edit the text."""
    out = []
    for m in CHANGES.finditer(text or ''):
        try:
            got = json.loads(m[1])
            out += [[n, c, [[p, of] for p, of in files if RD.is_input(p) and (of is None or re.fullmatch(r'\d+/\d+', of))]]
                    for n, c, files in got if re.fullmatch(r'[0-9a-f]{40}', c)]
        except (ValueError, TypeError):
            pass
    return out


def original_md(of, issue):
    """What a ticket says of the map's original: `of`, and its open ticket, if it has one."""
    if not of:
        return ''
    first = f' It has the ticket #{issue["number"]}.' if issue and issue['number'] else ''
    return f'\n\nThis map is an alternate of {of}.{first} `./mg q next` first brings what changed in its drawing, decoration and names into this map (SPEC 46).'


def head(repo, at, key):
    """(title, the lines of the text that say which map) of a map's ticket."""
    zone, own = name_of(repo, at, key)
    return f'Regeneration ticket: {zone.replace("@", "(at)")} ({key})', [
        f'- Zone: {key.split("/")[0]}, {plain(zone)}', f'- Map: {key}' + (f', {plain(own)}' if own else '')]


def how_taken(kind):
    """The line of a ticket that says how one of this kind is taken."""
    taken = 'Compose-only tickets need no role and no run: they are finished many at a time, in one pull request.' if kind == 'compose-only' else \
        '`./mg q next` claims the oldest free tickets and starts their runs.'
    return taken + ' To ask for a larger kind of work, a member comments with its name, such as `review-loop`, on a line of its own.'


def issue_text(repo, before, after, key, changes, parent=''):
    """(title, body) of a map's ticket. `parent`: original_md."""
    title, which = head(repo, after, key)
    kind = kind_of([{'body': changes_note(changes)}])
    new = before and not repo.has(before, key)
    return title, '\n'.join([
        ('This map is new on master, and its files did not come from a run of mapgen.' if new else
         'Something that this map is made from changed on master, so it needs to be generated again.'), '',
        *which, '', f'Kind of work: {kind}', '', 'What changed:', '',
        changes_md(changes) + parent, '', how_taken(kind), '',
        f'<!-- mapgen-queue map={key} -->', changes_note(changes), seen(after)])


def push(repo, gh, before, after, labelled=(), say=print):
    """Open and comment on the issues for a push. Returns {map: 'opened', 'commented', 'said before' or 'gone'}."""
    todo, left = plan(repo, gh, before, after, labelled)
    after, before = repo.commit(after), repo.commit(before) or repo.commit(f'{after}^')
    for key, number in left:
        say(f'{key}: left out, #{number} generated it again')
    did = {}
    if not todo:
        say('no map needs to be generated again')
        return did
    if not gh.dry:
        gh.label(QUEUE)
        gh.label(PR)
    have, originals, made = gh.tickets(), repo.originals(after), set()

    def show_kind(issue, said):
        """The ticket's kind of work, on a ticket that shows one or that nobody has claimed (a run's ticket from before stays as it is)."""
        if has_kind(issue) or not holder(said):
            try:                                   # the markers say it all the same: a label must not stop the other maps
                gh.show(issue, kind_of([issue, *said]))
            except GhError as e:
                print(f'warning: ticket #{issue["number"]} does not show its kind of work: {one_line(str(e))[:300]}', file=sys.stderr)
    for key, changes in sorted(todo, key=lambda x: x[0] in originals):     # an original's ticket has the lower number
        of = originals.get(key) if any(r.original for _, _, why in changes for r in why) else None
        parent = original_md(of, have.get(of))
        there, issue = repo.drawn_here(after, key), have.get(key)
        said = gh.comments(issue['number']) if issue and issue.get('comments') else []
        if issue and any(seen(after) in (x.get('body') or '') for x in [issue, *said]):
            did[key] = 'said before'
            show_kind(issue, said)                 # a run that broke off between the comment and the label
        elif issue:
            text = 'The files of this map changed on master again:' if there else \
                'This map is gone from master, or zone.json says that it is not drawn. The ticket can be closed if that is meant so.'
            was, now = kind_of([issue, *said]), kind_of([{'body': changes_note(changes)}])
            if there and was and KINDS.index(now) > KINDS.index(was):
                parent += f'\n\nThe kind of work was {was} and is now {now}, which this change needs.'
            new = gh.comment(issue['number'], f'{text}\n\n{changes_md(changes)}{parent}\n\n{changes_note(changes)}\n{seen(after)}')
            did[key] = 'commented'
            if there:
                show_kind(issue, [*said, new if new.get('body') else {'body': changes_note(changes)}])
        elif not there:
            did[key] = 'gone'
        else:
            title, body = issue_text(repo, before, after, key, changes, parent)
            labels = labels_of(kind_of([{'body': body}]))
            for name in labels:
                if name != QUEUE and name not in made and not gh.dry:
                    gh.label(name)
                    made.add(name)
            issue = have[key] = gh.open(title, body, labels)
            did[key] = 'opened'
        say(f'{key}: {did[key]}{f" #{issue["number"]}" if issue and issue["number"] else ""}, '
            + ', '.join(sorted({f"#{n}" if n else c[:10] for n, c, _ in changes})))
    say('; '.join(f'{sum(v == w for v in did.values())} {w}' for w in dict.fromkeys(did.values())))
    return did


# ---- claims ---------------------------------------------------------------------------------------------------------

def holder(comments):
    """The comment of the claim that holds, with its `claim` read, or None. In the order of their ids."""
    held = None
    for x in comments:
        text = x.get('body') or ''
        if m := RELEASE.search(text):
            held = None if held and held['id'] == int(m[1]) else held
        elif not held and (m := CLAIM.search(text)):
            try:
                held = {**x, 'claim': json.loads(m[1])}
            except ValueError:
                pass
    return held


def who(claim):
    by, editor = claim.get('by') or 'somebody', claim.get('editor')
    return f'{by} for {editor}' if editor and editor != by else by


def _me(by, repo):
    """The claim of whoever asks: `--by`, else `bot`, else `editor` of this computer's settings."""
    from . import config
    editor = config.name(repo, 'editor')
    by = by or config.name(repo, 'bot') or editor
    if not by:
        raise SystemExit('q: say who claims, with --by, or set "bot" in local.settings.json')
    if '@' in by or '--' in by:
        raise SystemExit('q: --by is a name, with no @ and no --')
    return {'by': by, 'editor': editor}


def age(stamp, now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    h = (now - datetime.datetime.fromisoformat(stamp.replace('Z', '+00:00'))).total_seconds() / 3600
    return f'{h * 60:.0f} min' if h < 1 else f'{h:.0f} h' if h < 48 else f'{h / 24:.0f} days'


def listed(gh, count=None, repo='.'):
    """The lines of `mapgen q`, in the order of `q next`: compose-only first, then the lowest number. `count` cuts by the labels, since
    the kind itself takes a request for each ticket."""
    from . import zonefile
    tickets = sorted(gh.tickets().items(), key=lambda x: COMPOSE not in labels_on(x[1]))
    rows = []
    for key, x in tickets[:count]:
        zone, mid = key.split('/')
        doc = zonefile.load(zone, repo) or {}
        own = next((m.get('name') for m in doc.get('maps', []) if str(m['id']) == mid), None)
        name = doc.get('name') or f'Zone {zone}'
        said = gh.comments(x['number']) if x.get('comments') else []
        held, kind = holder(said), kind_of([x, *said])
        rows.append((kind != 'compose-only', x['number'],
                     f'#{x["number"]}  {key}  {name}' + (f', {own}' if own and own != name else '') + (f'  {kind}' if kind else '')
                     + f'  open for {age(x["created_at"])}  '
                     + (f'claimed by {who(held["claim"])}, {age(held["created_at"])} ago' if held else 'free')))
    out = [line for *_, line in sorted(rows)]
    if len(tickets) > len(out):
        out.append(f'{len(out)} of {len(tickets)} open')
    return out or ['no regeneration ticket is open']


def _ticket(gh, key):
    found = gh.tickets().get(key)
    if not found:
        raise SystemExit(f'{key}: no open regeneration ticket. A run needs none: ./mg run {key}')
    return found


def claim(gh, key, by=None, repo='.', ticket=None, composing=False):
    """Claim a map's ticket. Returns (whether this claim holds, lines). `composing`: for `q compose`, which takes compose-only
    tickets and no other; every other claim is for a run."""
    from . import notes as N
    from . import ticket as T
    me, ticket = _me(by, repo), ticket or _ticket(gh, key)
    n = ticket['number']

    def taken(held):
        here = (T.load(key, repo) or {}).get('claim') == held['id']
        return False, [f'{key}: ticket #{n} is claimed by {who(held["claim"])}, {age(held["created_at"])} ago'
                       + (', on this computer' if here else '')]
    said = gh.comments(n)
    if (kind_of([ticket, *said]) == 'compose-only') != composing:
        return False, [f'{key}: ticket #{n} asks for more than compose' if composing else
                       f'{key}: ticket #{n} is compose-only: no role works and there is no run; `./mg q next` and `./mg q compose` do it']
    held = holder(said)
    if held:
        return taken(held)
    mine = gh.comment(n, f'Claimed by {plain(who(me))}.\n\n<!-- mapgen-claim {json.dumps(me)} -->')['id']
    said = gh.comments(n)
    held = holder(said)                           # another may have claimed it at the same moment: the lower id holds
    if not held or held['id'] != mine:
        with contextlib.suppress(GhError):        # void anyway; without it the ticket reads better
            gh.api('DELETE', f'issues/comments/{mine}')
        return taken(held) if held else (False, [f'{key}: GitHub does not show the claim of ticket #{n} yet; try again'])
    asked = [a for x in [ticket, *said] for a in asked_of(x.get('body'))]
    kind = kind_of([ticket, *said])
    lines = [f'{key}: ticket #{n} is claimed by {who(me)}' + (f', {kind}' if kind else '')]
    if has_kind(ticket) or any(by_hand(x.get('body')) for x in [ticket, *said]):
        try:                                      # a line by hand changes no label by itself
            gh.show(ticket, kind)
        except GhError as e:
            print(f'warning: ticket #{n} does not show its kind of work: {one_line(str(e))[:300]}', file=sys.stderr)
    for a in asked:                               # somebody may have edited the ticket
        for k in ('why', 'note'):
            if a.get(k) and N.leaks(a[k]):
                lines.append(f'{key}: warning: a reason in ticket #{n} names the hand-drawn maps, so no role gets it')
                a[k] = None
    T.save(key, {'map': key, 'issue': n, 'claim': mine, **me, 'changes': [c for x in [ticket, *said] for c in told_changes(x.get('body'))],
                 'asked': asked, **({'composing': True} if composing else {})}, repo)
    return True, lines


def release(gh, key, by=None, repo='.', why=None):
    """Give a claim back, whoever's it is. Returns the lines. `why`: for the ticket, with nothing of this computer in it."""
    from . import ticket as T
    me, ticket = _me(by, repo), _ticket(gh, key)
    held = holder(gh.comments(ticket['number']))
    if held:
        gh.comment(ticket['number'], f'Released by {plain(who(me))}{f": {plain(why)}" if why else ""}.\n\n'
                                     f'<!-- mapgen-release claim={held["id"]} -->')
    T.drop(key, repo)
    return [f'{key}: ticket #{ticket["number"]} is free' + (f' again; {who(held["claim"])} had it' if held else ', nobody had claimed it')]


def tag(gh, number):
    """Put the label of a run's pull request on it."""
    gh.label(PR)
    gh.api('POST', f'issues/{number}/labels', {'labels': [PR]})
    return [f'#{number} has the label {PR}']


def mute(gh, repo='.', say=print):
    """Mute the tickets that `gh` has written on, if this computer's settings want it. A failure is one line, never an error."""
    todo = set()
    while gh.touched:                             # `q next` gives tickets back in several threads
        with contextlib.suppress(IndexError):
            todo.add(gh.touched.pop())
    if not todo or gh.dry:
        return
    todo = sorted(todo)
    try:
        from . import config
        if not config.value(repo, 'muteTickets'):
            return
        while todo:
            gh.ignore(todo[:MUTE_MOST])
            del todo[:MUTE_MOST]
    except Exception as e:                        # whatever it is, the command itself has done its work
        say(f'warning: not muted for your GitHub account: {", ".join(f"#{n}" for n in todo)}: {one_line(str(e))[:300] or type(e).__name__}')


# ---- the commands ---------------------------------------------------------------------------------------------------

def main(argv, gh=None, repo='.', start=None):
    """`mapgen q`."""
    if argv[:1] == ['regen']:
        from . import regen
        return regen.main(argv[1:], gh, repo)
    p = argparse.ArgumentParser(prog='mapgen q', description='Regeneration tickets: GitHub issues with the label '
                                f'{QUEUE}, opened when a map\'s files change on master, or by hand.')
    p.add_argument('what', nargs='?', default='list', choices=['list', 'next', 'compose', 'claim', 'release', 'regen', 'tag'],
                   help='list (default); next: take the first N free jobs and stay until they end. All free compose-only tickets together are the first job, '
                   'composed into one pull request; each other job is the run of one ticket, the oldest first, in a checkout of its own; compose: that composing alone; claim or release the ticket of one map, starting nothing; '
                   'regen: open tickets by hand, see `q regen -h`; '
                   f'tag: put the label {PR} on a pull request')
    p.add_argument('key', nargs='?', help='next: how many (default 1); compose: at most how many (default all); claim, release: the map (246, 9/3); tag: the pull request\'s number')
    p.add_argument('--count', type=int, metavar='N', help='list: only the first N')
    p.add_argument('--by', metavar='WHO', help='next, compose, claim, release: who does it (default: "bot" in local.settings.json, else "editor")')
    a = p.parse_args(argv)
    gh = gh or GitHub()
    try:
        return _do(p, a, gh, repo, start)
    finally:
        mute(gh, repo)


def _do(p, a, gh, repo, start):
    if a.what == 'list' and a.key or a.what in ('claim', 'release', 'tag') and not a.key:
        p.error(f'{a.what}: ' + ('takes no map' if a.what == 'list' else 'give the pull request\'s number' if a.what == 'tag' else 'name the map'))
    if a.count is not None and (a.count < 1 or a.what != 'list'):
        p.error('--count: 1 or more, for the list')
    if a.what in ('next', 'compose', 'tag') and not re.fullmatch(r'#?[1-9]\d*', a.key or '1'):
        p.error(f'{a.what}: {a.key} is no number from 1')
    code = 0
    try:
        if a.what == 'list':
            lines = listed(gh, a.count, repo)
        elif a.what == 'next':
            from . import startnext
            return startnext.go(gh, int((a.key or '1').lstrip('#')), a.by, repo, **({'start': start} if start else {}))
        elif a.what == 'compose':
            from . import composenext
            return composenext.go(gh, int(a.key.lstrip('#')) if a.key else None, a.by, repo, **({'compose': start} if start else {}))
        elif a.what == 'tag':
            lines = tag(gh, int(a.key.lstrip('#')))
        else:
            from . import zonefile
            key = zonefile.told(a.key, repo, build=False)
            if a.what == 'release':
                lines = release(gh, key, a.by, repo)
            else:
                from . import ticket as T
                held, lines = claim(gh, key, a.by, repo)
                code = 0 if held else 1
                if held and any(x['fresh'] for x in T.load(key, repo)['asked']):
                    lines.append(f'  it asks for a drawing from nothing: on that branch, before the run, ./mg fresh {key} --by WHO, if the map has a drawing')
                lines += [f'  its run, on a branch of its own (skill remapster-coordinator, "Run a map"): ./mg run {key}'] if held else []
    except GhError as e:
        raise SystemExit(f'q: GitHub did not answer as it should: {e}') from None
    print('\n'.join(lines))
    return code


def on_push(argv=None):
    """What the workflow runs."""
    p = argparse.ArgumentParser(prog='python3 -m tools.mapgen.mapqueue', description='Open the issues for a push to master.')
    p.add_argument('--before', default='', help='the commit master was at; empty, zeros or unknown: only the last commit of the push')
    p.add_argument('--after', required=True)
    p.add_argument('--dry-run', action='store_true', help='write nothing on GitHub, only say what would be written')
    p.add_argument('--labelled', type=int, action='append', default=[], metavar='N', help='with --dry-run: as if pull request N had the '
                   f'label {PR}')
    a = p.parse_args(argv)
    if a.labelled and not a.dry_run:
        p.error('--labelled is for --dry-run')
    push(RD.Repo(), GitHub(dry=a.dry_run), a.before, a.after, a.labelled)
    return 0


if __name__ == '__main__':
    sys.exit(on_push())
