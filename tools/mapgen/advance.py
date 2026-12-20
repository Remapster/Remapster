"""`mapgen advance <map>` (SPEC 29): one command that drives a pipeline run from one agent to the next.

The coordinator runs it once to start, and once each time an agent it started has finished. In order:

1. The agent in flight, if any (the role whose last agent-in in the run log has no agent-out, accept or agent-time
   line after it), once it has finished: its done file (`<run>/sessions/<role>.done`, the launcher's) is there, or
   the coordinator says so with `--done <role>`. Its wall time, from agent-in to now, goes into the run log
   (`agent <s> role=R`), and agent-out takes its outputs. A refused attempt (the surveyor's cover) is recorded as usual (review.fail).
2. The roles' outputs not yet recorded as pending or approved are recorded as pending the owner's check (the owner
   approves at the PR), and the map's files (zones/<zone>/map<N>/ and its ornament file) are committed with the owner
   as author and committer: `ownerName` and `ownerEmail` in local.settings.json, else the repository's git config
   user.name and user.email, never a name written here. `commitTrailer` in local.settings.json, if set, ends each
   message.
3. Then what `mapgen next` names: compose runs here and is committed; a role or the review gets its sandbox (made
   on its first run, refreshed after: never discarded; the reviewer's with its changed cells cut), and the round
   message to start or resume its agent with is printed (session.py; START.md in the sandbox says the same).
   `check` is not in the loop: it is a report for the owner, run once after the loop ends (`mapgen check`).

It stops, and shows `mapgen next`'s decide step, on a failed stage: the coordinator has the final say (SPEC 22.7),
`mapgen advance <map> --rerun` refreshes the failed role's sandbox (out/ still holds its attempt) and prints the message
with the errors verbatim (after a failed compose, the first role its errors name), and `mapgen accept` takes a role's
attempt as it is. Every step's time goes into run.json. It stops too when a review loop ends.
"""
import os
import re
import subprocess
import time

from . import notes as N
from . import review as R
from . import sandbox as S
from .bundle import local_settings

LOG_LINE = re.compile(r'^(\S+) (\S+) [\d.]+s(.*)$')
DONE_EVENTS = ('agent-out', 'accept', 'agent')


class Stop(Exception):
    """advance stops here; the message says why. code is the exit code."""
    def __init__(self, msg, code=1):
        super().__init__(msg)
        self.code = code


# ---- the run log ----------------------------------------------------------------------------------------------------

def events(bundle):
    """[(time, stage, {key: value})] of the run log."""
    p = os.path.join(bundle.root, 'log.txt')
    out = []
    if not os.path.exists(p):
        return out
    with open(p, encoding='utf-8') as fh:
        for line in fh:
            m = LOG_LINE.match(line.strip())
            if not m:
                continue
            kv = dict(x.split('=', 1) for x in m.group(3).split() if '=' in x)
            try:
                t = time.mktime(time.strptime(m.group(1), '%Y-%m-%dT%H:%M:%S'))
            except ValueError:
                continue
            out.append((t, m.group(2), kv))
    return out


def in_flight(bundle):
    """(role, when its agent could start) of the agent in flight, or None: the last agent event in the run log is an
    agent-in (the reviewer's starts once its cells are cut)."""
    last = None
    for t, stage, kv in events(bundle):
        if stage == 'agent-in' and kv.get('role'):
            last = (kv['role'], t)
        elif stage == 'cells' and last:
            last = (last[0], t)
        elif stage in DONE_EVENTS and kv.get('role'):
            last = None
    return last


# ---- the owner's commits --------------------------------------------------------------------------------------------

def _git(repo, *args, env=None, check=True):
    return subprocess.run(['git', '-C', repo, *args], capture_output=True, text=True, check=check,
                          env=env, stdin=subprocess.DEVNULL)


def owner(repo='.'):
    """(name, email) of the owner for the run's commits: local.settings.json's ownerName and ownerEmail, else the
    repository's git config. Stop when neither names them."""
    st = local_settings(repo)
    name, email = st.get('ownerName'), st.get('ownerEmail')
    if not (name and email):
        name = name or _git(repo, 'config', 'user.name', check=False).stdout.strip()
        email = email or _git(repo, 'config', 'user.email', check=False).stdout.strip()
    if not (name and email):
        raise Stop('no owner to commit as: set "ownerName" and "ownerEmail" in local.settings.json, or git config '
                   'user.name and user.email in this repository')
    return name, email


def stage_paths(bundle, repo='.'):
    """The map's files a stage changes: its zones/ folder and its ornament file."""
    from .features import ORNAMENTS_DIR
    paths = [os.path.relpath(bundle.zone, repo)]
    orn = os.path.join(ORNAMENTS_DIR, f'{bundle.map}.json')
    if os.path.exists(os.path.join(repo, orn)):
        paths.append(orn)
    return [p.replace(os.sep, '/') for p in paths]


def commit(bundle, what, repo='.'):
    """Commit the map's files as the owner, when they changed. Returns the short hash, or None."""
    paths = stage_paths(bundle, repo)
    _git(repo, 'add', '-A', '--', *paths)
    if not _git(repo, 'diff', '--cached', '--name-only', '--', *paths).stdout.strip():
        return None
    name, email = owner(repo)
    env = {**os.environ, 'GIT_AUTHOR_NAME': name, 'GIT_AUTHOR_EMAIL': email, 'GIT_COMMITTER_NAME': name,
           'GIT_COMMITTER_EMAIL': email}
    from .brief import zone_title
    msg = f'Map generation: {zone_title(bundle.frame(), repo)} {what}'
    trailer = local_settings(repo).get('commitTrailer')
    if trailer:
        msg += f'\n\n{trailer}'
    _git(repo, 'commit', '-q', '-m', msg, '--', *paths, env=env)
    return _git(repo, 'rev-parse', '--short', 'HEAD').stdout.strip()


def mark_pending(bundle, by='runner'):
    """Record as pending the owner's check every role's outputs that no pending entry or approval holds. Returns the
    roles."""
    out = []
    for role in R.AGENTS:
        now = N.blobs(bundle, S.ROLES[role].made)
        if not now:
            continue
        doc = N.status(bundle, role)
        held = [x.get('outputs', {}) for x in doc.get('approvals', [])[-1:] + doc.get('pending', [])[-1:]]
        if any(not N._diff(N._current(h, S.ROLES[role].made), now) for h in held):
            continue
        N.mark_pending(bundle, role, by, 'pipeline run')
        out.append(role)
    return out


# ---- the steps ------------------------------------------------------------------------------------------------------

def prompt(bundle, role, repo='.'):
    """The message to start or resume a role's agent with: session.message, the same words as its START.md."""
    from . import session as SN
    return SN.message(bundle, role, os.path.abspath(S.folder_of(bundle, role)), repo)


def start_agent(bundle, role, feedback, out, repo='.', pin=True, failed=False):
    """agent-in for the role (its sandbox made, or refreshed: never discarded), the reviewer's cells, and the message
    to start or resume its agent with. A `failed` stage's errors go into the message verbatim; other `feedback` says
    why a review sent the role back."""
    from . import session as SN
    SN.clear_done(bundle, role)
    folder = S.build(bundle, repo, role=role, by='runner', pin=pin)
    out.append(f'agent-in: {folder}')
    e = SN.last_run(bundle, role) or {}
    out += [f'warning: {w}' for w in e.get('pin_warnings', [])]
    cells = None
    if role == S.REVIEWER:
        line, cells = S.cut_cells(bundle, folder, repo=repo)
        out.append(line)
    if feedback:
        SN.update_run(bundle, role, feedback=feedback, failed=failed, why='failed stage' if failed else 'findings')
    if feedback or cells is not None:
        S.set_start(bundle, role, folder, repo, cells)
    out.append(f'next: start (or resume) the remapster-{role} agent with this message, then run '
               f'`mapgen advance {bundle.map} --done {role}` when it has finished:')
    out.append(prompt(bundle, role, repo))


def finish_agent(bundle, role, started, out, repo='.', done=None):
    """The agent's time into the run log, then agent-out. The agent has finished when its done file is there (the
    launcher's) or the coordinator says so (`done`, `--done <role>`): Stop otherwise, and when agent-out cannot take
    anything."""
    from . import session as SN
    if done != role and not SN.is_done(bundle, role):
        raise Stop(f'the {role} is in flight: run `mapgen advance {bundle.map} --done {role}` once its agent has '
                   'finished')
    SN.clear_done(bundle, role)
    ended = time.time()

    def log_time():                               # from agent-in to the agent's end, logged once agent-out is through
        bundle.log('agent', started + (time.time() - ended), role=role)
        out.append(f'{role}: agent time {ended - started:.0f} s (in the run log)')
    try:
        took = S.take_out(bundle, repo, role=role)
    except SystemExit as e:
        if 'Recorded as' not in str(e):           # nothing taken, nothing recorded: the agent stays in flight
            raise Stop(str(e))
        log_time()
        out.append(f'agent-out: {e}')
        return f'{role} refused by agent-out'
    log_time()
    if role == S.REVIEWER:
        _review_round(bundle)
        out.append(f'agent-out: {R.summary(bundle)}' + (f'; fix notes added to {", ".join(took)}' if took else ''))
        loop = R.active(R.record(bundle)) or R.record(bundle)['loops'][-1]
        r = loop['rounds'][-1] if loop.get('rounds') else {}
        sev = ', '.join(f'{sum(f["severity"] == s for f in r.get("findings", []))} {s}' for s in R.SEVERITIES
                        if any(f['severity'] == s for f in r.get('findings', [])))
        return (f'review loop {loop["loop"]}, review {r.get("round", "?")} ({sev or "no findings"})'
                + (': fix notes to ' + ', '.join(sorted({f['agent'] for f in r['findings']}, key=R.AGENTS.index))
                   if r.get('sent_back') else ': loop completed' if 'end' in loop else ''))
    out.append(f'agent-out: copied {", ".join(took) or "nothing"} to zones/')
    return role


def _review_round(bundle):
    """run.json's line for the review just taken: its time, its findings by severity and where they went."""
    from . import session as SN
    doc = R.record(bundle)
    loop = R.active(doc) or doc['loops'][-1]
    r = loop['rounds'][-1]
    counts = {s: sum(f['severity'] == s for f in r['findings']) for s in R.SEVERITIES}
    e = SN.last_run(bundle, S.REVIEWER) or {}
    run = SN.load(bundle)
    run.setdefault('rounds', []).append({
        'n': r['round'], 'loop': loop['loop'], 'review': {'start': e.get('start'), 'end': e.get('end'), 'counts': counts},
        'route': {'first': R.redo(r)[0], 'rerun': [x for x in R.redo(r) if x in R.AGENTS]} if r.get('sent_back') else None})
    run['round'] = r['round']
    SN.save(bundle, run)


def run_compose(bundle, out):
    from .cli import final_compose
    ok, line = final_compose(bundle)
    out.append(line)
    return 'compose' + ('' if ok else ' failed')


def advance(bundle, repo='.', rerun=False, by='runner', pin=True, done=None):
    """Advance the map's run (the module's docstring). `done` names the role whose agent has finished. Returns
    (exit code, [lines to print])."""
    from . import session as SN
    out = []
    try:
        flight = in_flight(bundle)
        if flight and rerun:
            raise Stop(f'the {flight[0]} is still in flight: run `mapgen advance {bundle.map}` when it has finished')
        if flight:
            did = finish_agent(bundle, flight[0], flight[1], out, repo, done)
            settle(bundle, did, out, repo, by)
        else:
            settle(bundle, 'files', out, repo, by)
        if rerun:
            n = R.next_step(bundle)
            if n['step'] != 'decide' or not n['feedback']:
                raise Stop(f'--rerun: no failed role to rerun; next: {n["step"]} ({n["why"]})')
            role = next(r for r in R.AGENTS if r in n['feedback'])     # a failed compose: the first role it names
            start_agent(bundle, role, n['feedback'][role], out, repo, pin=pin, failed=True)
            return 0, out
        for _ in range(8):                        # compose, then an agent or a stop
            n = R.next_step(bundle)
            if n['step'] == 'decide':
                out.append(f'stop: {n["why"]}')
                out += [f'  errors: {e}' for e in n['errors'][:10]]
                out += [f'  {c}' for c in n['commands']]
                if n['feedback']:
                    out.append(f'  (to rerun: `mapgen advance {bundle.map} --rerun` refreshes the role\'s sandbox and '
                               'prints the message with the errors'
                               + ('; after an accept, `mapgen advance` goes on)' if n['stage'] in R.AGENTS else ')'))
                return 1, out
            if n['step'] == 'done':
                SN.set_state(bundle, 'ended', end={'at': SN.now(), 'how': n['why']})
                out.append(f'stop: {n["why"]}')
                out += [f'  {c}' for c in n['commands']]
                return 0, out
            if n['step'] == 'compose':
                t0 = time.time()
                did = run_compose(bundle, out)
                SN.step(bundle, 'compose', t0, ok=did == 'compose')
                settle(bundle, did, out, repo, by)
            else:
                role = S.REVIEWER if n['step'] == 'review' else n['step']
                SN.set_state(bundle, 'review' if role == S.REVIEWER else 'fix' if R.active(R.record(bundle))
                             else 'build')
                start_agent(bundle, role, (n.get('feedback') or {}).get(role, ''), out, repo, pin=pin)
                return 0, out
        raise Stop('advance went round 8 steps without reaching an agent or a stop; run `mapgen next`')
    except Stop as e:
        out.append(f'stop: {e}')
        return e.code, out


def settle(bundle, what, out, repo='.', by='runner'):
    """Pending entries for new outputs, then the owner's commit of the map's files."""
    roles = mark_pending(bundle, by)
    if roles:
        out.append(f'pending the owner\'s check: {", ".join(roles)}')
    h = commit(bundle, what, repo)
    if h:
        out.append(f'committed {h} as the owner: {what}')
