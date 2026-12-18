"""`mapgen advance <map>` (SPEC 28): one command that drives a pipeline run from one agent to the next.

The coordinator runs it once to start, and once each time an agent it started has finished. In order:

1. The agent in flight, if any (the role whose last agent-in in the run log has no agent-out, accept or agent-time
   line after it): its wall time, from agent-in to now, goes into the run log (`agent <s> role=R`), and agent-out
   takes its outputs. A refused attempt is recorded as usual (review.fail).
2. The roles' outputs not yet recorded as pending or approved are recorded as pending the owner's check (the owner
   approves at the PR), and the map's files (zones/<zone>/map<N>/ and its ornament file) are committed with the owner
   as author and committer: `ownerName` and `ownerEmail` in local.settings.json, else the repository's git config
   user.name and user.email, never a name written here. `commitTrailer` in local.settings.json, if set, ends each
   message.
3. Then what `mapgen next` names: compose and check run here, each committed; a role or the review gets its sandbox
   (agent-in --force; the reviewer's with its cell pictures), and the prompt to start its agent with is printed.

It stops, and shows `mapgen next`'s decide step, on a failed stage: the coordinator has the final say (SPEC 22.7),
`mapgen advance <map> --rerun` reruns the failed role from its attempt (agent-in --from-failed) and prints its prompt,
and `mapgen accept` takes it as it is. It stops too when a review loop ends.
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

def prompt(bundle, role, feedback='', repo='.'):
    """The prompt to start a role's agent with."""
    from .brief import zone_title
    folder = S.folder_of(bundle, role)
    text = (f"Map key: {bundle.map} ({zone_title(bundle.frame(), repo)}). Your sandbox: {folder}{os.sep}. Run every "
            'command through the wrappers in it (mg, xi, mgpy; .cmd on Windows), from any folder.')
    if role == S.REVIEWER:
        return text + ' The cell pictures are cut already, in views/cells/.'
    if os.path.isdir(os.path.join(folder, S.PREVIOUS)):
        return text + f' This is a send-back after agent-out refused your last attempt. Feedback: {feedback}'
    if feedback:
        return text + f' This is a send-back. Feedback: {feedback} Start from the files out/ holds (writable copies of ' \
                      'your previous outputs) and fix what the feedback names; do not start over.'
    return text + ' This is a first run (no send-back).'


def start_agent(bundle, role, feedback, out, repo='.', from_failed=False, pin=True):
    """agent-in for the role, and the prompt to start its agent with."""
    folder = S.build(bundle, repo, force=not from_failed, role=role, from_failed=from_failed, by='runner', pin=pin)
    out.append(f'agent-in: {folder}')
    if role == S.REVIEWER:
        out.append(S.cut_cells(bundle, folder))
    out.append(f'next: start a remapster-{role} agent with this prompt, then run `mapgen advance {bundle.map}` when '
               'it has finished:')
    out.append(prompt(bundle, role, feedback, repo))


def finish_agent(bundle, role, started, out, repo='.'):
    """The agent's time into the run log, then agent-out. Stop when agent-out cannot take anything."""
    folder = S.folder_of(bundle, role)
    if role != S.REVIEWER and not S.holds_work(folder):
        raise Stop(f'{folder}{os.sep}out holds only what agent-in put there: the {role} has not finished. Run '
                   f'`mapgen advance {bundle.map}` again when it has')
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


def run_compose(bundle, out):
    from .cli import final_compose
    ok, line = final_compose(bundle)
    out.append(line)
    return 'compose' + ('' if ok else ' failed')


def run_check(bundle, out, client):
    from .cli import final_check
    passed, line = final_check(bundle, client)
    out.append(line)
    return 'check' + (' passed' if passed else ' failed')


def advance(bundle, repo='.', rerun=False, client=None, by='runner', pin=True):
    """Advance the map's run (the module's docstring). Returns (exit code, [lines to print])."""
    out = []
    try:
        flight = in_flight(bundle)
        if flight and rerun:
            raise Stop(f'the {flight[0]} is still in flight: run `mapgen advance {bundle.map}` when it has finished')
        if flight:
            did = finish_agent(bundle, flight[0], flight[1], out, repo)
            settle(bundle, did, out, repo, by)
        else:
            settle(bundle, 'files', out, repo, by)
        if rerun:
            n = R.next_step(bundle)
            if n['step'] != 'decide' or n['stage'] not in R.AGENTS or not R.reruns_left(bundle, n['stage']):
                raise Stop(f'--rerun: no failed role to rerun; next: {n["step"]} ({n["why"]})')
            start_agent(bundle, n['stage'], n['feedback'].get(n['stage'], ''), out, repo, from_failed=True, pin=pin)
            return 0, out
        for _ in range(8):                        # compose and check, then an agent or a stop
            n = R.next_step(bundle)
            if n['step'] == 'decide':
                out.append(f'stop: {n["why"]}')
                out += [f'  errors: {e}' for e in n['errors'][:10]]
                out += [f'  {c}' for c in n['commands']]
                if n['stage'] in R.AGENTS and R.reruns_left(bundle, n['stage']):
                    out.append(f'  (to rerun: `mapgen advance {bundle.map} --rerun` runs agent-in --from-failed and '
                               'prints the prompt; after an accept, `mapgen advance` goes on)')
                return 1, out
            if n['step'] == 'done':
                out.append(f'stop: {n["why"]}')
                out += [f'  {c}' for c in n['commands']]
                return 0, out
            if n['step'] == 'compose':
                settle(bundle, run_compose(bundle, out), out, repo, by)
            elif n['step'] == 'check':
                if client is None:
                    from tools.gatherers.dat import Client
                    client = Client(None)
                settle(bundle, run_check(bundle, out, client), out, repo, by)
            else:
                role = S.REVIEWER if n['step'] == 'review' else n['step']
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
