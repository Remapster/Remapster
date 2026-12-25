"""One step of a map's run (SPEC 29, tooling plan B.4): from the end of one agent to the start of the next. `mapgen run`
and `mapgen wait` (run.py) drive it with role sessions mg launches itself; `mapgen advance <map> [--done ROLE]` is the
same step for a coordinator that starts the agents by hand (the fallback). In order:

1. The agent in flight, if any (the role whose last agent-in in the run log has no agent-out, accept or agent-time
   line after it), once it has finished: its done file (`<run>/sessions/<role>.done`, the launcher's) is there, or
   the coordinator says so with `--done <role>`. Its wall time goes into the run log and run.json, and agent-out takes
   its outputs (the reviewer's are merged into findings.json).
2. The roles' outputs not yet recorded are recorded with their inputs (pending: the editor approves by merging the
   PR), and the map's files (zones/<zone>/<id>/ and its ornament file) are committed with the editor
   as author and committer: `editorName` and `editorEmail` in local.settings.json, else the repository's git config
   user.name and user.email, never a name written here. `commitTrailer` in local.settings.json, if set, ends each
   message.
3. Then what `review.next_step` names: compose runs here and is committed; a role or the review gets its sandbox (made
   on its first run, refreshed after: never discarded; the reviewer's with its changed cells cut), and its agent is
   started or resumed with the round message (session.py; START.md in the sandbox says the same).

Nothing waits for a decision: an attempt agent-out refuses (a missing or broken output, a trim that fails its cover)
goes back to the same session with the refusal verbatim, and a compose that fails goes to the role whose file it could
not read, then through every later role again. After review.RERUNS extra rounds it stops for the coordinator. When the review
loop ends, the map's picture and the PR's text are made (`wrap_up`); `mapgen check <map>`, a report for the editor, runs
only when asked for. Every step's time goes into
run.json.
"""
import contextlib
import json
import os
import re
import subprocess
import sys
import time

from . import notes as N
from . import osys
from . import progress as P
from . import review as R
from . import sandbox as S
from . import sandgit as SG
from .bundle import local_settings

LOG_LINE = re.compile(r'^(\S+) (\S+) [\d.]+s(.*)$')
DONE_EVENTS = ('agent-out', 'accept', 'agent')
AGAIN = 75                                  # exit code of a lean step: nothing failed, the next step goes on


class Stop(Exception):
    """The step stops here; the message says why. code is the exit code."""
    def __init__(self, msg, code=1):
        super().__init__(msg)
        self.code = code


class Crashed(Stop):
    """A role's session crashed and has a retry left: the step goes on with it."""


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
    agent-in (the reviewer's starts once its cells are cut, and any once it has waited for its place, or was started
    again)."""
    last = None
    for t, stage, kv in events(bundle):
        if stage == 'agent-in' and kv.get('role'):
            last = (kv['role'], t)
        elif stage in ('cells', 'agent-wait', 'agent-retry') and last:
            last = (last[0], t)
        elif stage in DONE_EVENTS and kv.get('role'):
            last = None
    return last


# ---- the editor's commits --------------------------------------------------------------------------------------------

def _git(repo, *args, env=None, check=True):
    return subprocess.run(['git', '-C', repo, *args], capture_output=True, text=True, check=check,
                          encoding='utf-8', env=env, stdin=subprocess.DEVNULL)


def owner(repo='.'):
    """(name, email) of the editor for the run's commits: local.settings.json's editorName and editorEmail, else the
    repository's git config. Stop when neither names them."""
    st = local_settings(repo)
    name, email = st.get('editorName'), st.get('editorEmail')
    if not (name and email):
        name = name or _git(repo, 'config', 'user.name', check=False).stdout.strip()
        email = email or _git(repo, 'config', 'user.email', check=False).stdout.strip()
    if not (name and email):
        raise Stop('no editor to commit as: set "editorName" and "editorEmail" in local.settings.json, or git config '
                   'user.name and user.email in this repository')
    return name, email


def stage_paths(bundle, repo='.'):
    """The map's files a stage changes: its zones/ folder."""
    return [os.path.relpath(bundle.zone, repo).replace(os.sep, '/')]


def zone_levels(bundle, repo='.'):
    """([the zone's zone.json], None) when it differs from the last commit in nothing but the maps' levels, which the title's step
    works out (levels.py): it goes along with the map. Any other change there is an editor's to commit: ([], a line that says so)
    when it has new levels too."""
    from . import zonefile
    zone = bundle.map.split('/')[0]
    name = os.path.relpath(zonefile.path(zone, repo), repo).replace(os.sep, '/')
    was = _git(repo, 'show', f'HEAD:./{name}', check=False)
    now = zonefile.load(zone, repo)
    if was.returncode or not now:
        return [], None
    bare = lambda doc: {**doc, 'maps': [zonefile.with_level(m, None) for m in doc['maps']]}
    try:
        old = json.loads(was.stdout)
    except ValueError:
        return [], None
    levels = lambda doc: [[m.get(k) for k in ('id', *zonefile.LEVELS)] for m in doc['maps']]
    if levels(old) == levels(now):
        return [], None
    return ([name], None) if bare(old) == bare(now) else ([], f'{name} has new levels and other changes, not committed: commit it by hand')


def commit(bundle, what, repo='.', extra=()):
    """Commit the map's files (and the `extra` paths) as the editor, when they changed. Returns the short hash, or
    None."""
    with _committing(repo):
        return _commit(bundle, what, repo, stage_paths(bundle, repo) + list(extra))


GIT_TRIES, GIT_WAIT = 20, 1.5               # for a git at work in the checkout that is not mg's


@contextlib.contextmanager
def _committing(repo):
    """One commit at a time in a checkout: two maps may run in it."""
    from .run import _flock
    folder = _git(repo, 'rev-parse', '--absolute-git-dir').stdout.strip()
    with _flock(os.path.join(folder, 'mapgen-commit.lock')):
        yield


def _git_lock(repo, text):
    """The lock that git's words name, when it is there and in git's own folder (a worktree has two), or None: a commit hook may
    name a file such as uv.lock."""
    real = lambda p: os.path.normcase(os.path.realpath(os.path.join(repo, p)))
    own = [real(p) for p in _git(repo, 'rev-parse', '--absolute-git-dir', '--git-common-dir', check=False).stdout.splitlines() if p]
    return next((p for p in re.findall(r"'([^'\n]+\.lock)'", text)
                 if os.path.exists(os.path.join(repo, p)) and any(real(p).startswith(d + os.sep) for d in own)), None)


def _git_write(repo, *args, env=None):
    """git add or commit, again while another git holds one of the checkout's locks. Stop with git's words, and
    with what to do about a lock that stays."""
    for left in reversed(range(GIT_TRIES)):
        p = _git(repo, *args, env=env, check=False)
        if not p.returncode:
            return
        if not left or '.lock' not in p.stderr:
            held = _git_lock(repo, p.stderr)
            said = f'git {args[0]} failed, nothing committed: '
            if held:
                said += f'{held} is still there, and a git that was killed leaves it behind. When no git is at work in ' \
                        'this checkout, delete that file and run this again. git said:\n'
            raise Stop(said + (p.stderr or p.stdout).strip())
        time.sleep(GIT_WAIT)


def _clear_torn(bundle):
    """Remove what an mg that was stopped while it wrote a file of the map left beside it (<name>.tmp<pid>)."""
    for d, _, files in os.walk(bundle.zone):
        for name in files:
            m = re.search(r'.\.tmp(\d+)$', name)
            if m and (int(m[1]) == os.getpid() or osys.started(int(m[1])) is None):
                osys.remove(os.path.join(d, name))


def _several(bundle, repo):
    from . import zonefile
    return zonefile.several(bundle.map.split('/')[0], repo)


def _commit(bundle, what, repo, paths):
    from . import alternate
    _clear_torn(bundle)
    try:
        alternate.ready(bundle)                   # git sees an alternate's drawing and decor in its patch alone
    except SystemExit as e:
        raise Stop(str(e)) from None
    from .brief import zone_title
    which = f' {bundle.map}' if _several(bundle, repo) and '/' in bundle.map else ''      # one branch has them all
    return commit_paths(repo, paths, f'Map generation: {zone_title(bundle.frame(), repo)}{which} {what}')


def as_editor(repo, msg):
    """(the message with the settings' trailer, the environment) of a commit by the editor."""
    name, email = owner(repo)
    trailer = local_settings(repo).get('commitTrailer')
    return msg + (f'\n\n{trailer}' if trailer else ''), {
        **os.environ, 'GIT_AUTHOR_NAME': name, 'GIT_AUTHOR_EMAIL': email, 'GIT_COMMITTER_NAME': name, 'GIT_COMMITTER_EMAIL': email}


def commit_paths(repo, paths, msg):
    """Commit these paths and nothing else of the checkout, whatever else is staged or half written in it, as the editor.
    Under _committing. Returns the short hash, or None when none changed."""
    _git_write(repo, 'add', '-A', '--', *paths)
    if not _git(repo, 'diff', '--cached', '--name-only', '--', *paths).stdout.strip():
        return None
    msg, env = as_editor(repo, msg)
    _git_write(repo, 'commit', '-q', '-m', msg, '--', *paths, env=env)
    return _git(repo, 'rev-parse', '--short', 'HEAD').stdout.strip()


def mark_pending(bundle, by='coordinator'):
    """Record as pending every role's outputs that no pending entry or approval holds. Returns the
    roles. An alternate starts with its original's files: a role with no record there has its work before it."""
    from . import alternate
    out = []
    for role in R.AGENTS:
        now = N.blobs(bundle, S.ROLES[role].made)
        if not now or alternate.is_one(bundle) and not R.records(bundle, role):
            continue
        doc = N.status(bundle, role)
        held = [x.get('outputs', {}) for x in doc.get('approvals', [])[-1:] + doc.get('pending', [])[-1:]]
        if any(not N._diff(N._current(h, S.ROLES[role].made), now) for h in held):
            continue
        N.mark_pending(bundle, role, by, 'mapgen run')
        out.append(role)
    return out


# ---- launching by hand ----------------------------------------------------------------------------------------------

class ByHand:
    """The fallback launcher: the coordinator starts or resumes the role's agent itself with the message printed, and
    says when it has finished (`mapgen advance <map> --done ROLE`). `mapgen run note` records the agent's id."""
    name = 'agent-tool'

    def take_place(self, bundle, role, out, repo='.'):
        """An agent started by hand has no place: mg cannot tell when it has gone."""

    def is_new(self, bundle, role):
        return False

    def launch(self, bundle, role, text, out, repo='.'):
        from . import session as SN
        SN.clear_done(bundle, role)
        SN.update_run(bundle, role, launched=self.name)
        if role == S.REVIEWER:                    # its transcript is read for the cells it opened
            out.append(f'the reviewer\'s session: record its id once it has one, `mapgen run note {bundle.map} --role {role} '
                       '--agent-id ID`, so that the cells it opens can be counted')
        out.append(f'next: start (or resume) the remapster-{role} agent with this message, then run '
                   f'`mapgen advance {bundle.map} --done {role}` when it has finished:')
        out.append(text)

    def adopt(self, bundle, role):
        return False

    def running(self, bundle, role):
        raise Stop(f'the {role} is in flight: run `mapgen advance {bundle.map} --done {role}` once its session has '
                   'finished')

    def result(self, bundle, role):
        return {}

    def fork(self, bundle, role, text, look=None):
        from .debrief import Lost
        raise Lost('its session was started by hand')

    def transcript(self, bundle, role):
        from .run import agent_transcript
        from . import session as SN
        return agent_transcript(SN.role_doc(SN.load(bundle), role)['agent_id'])


# ---- the steps ------------------------------------------------------------------------------------------------------

def _verbatim(n):
    """A failed stage's errors as the role's message quotes them; what may not enter a sandbox is blanked."""
    if not n.get('errors'):
        return ''
    head = {'cover': 'extract cover failed on your last trim: ', 'compose': 'compose failed: '}.get(
        n.get('cause'), 'agent-out refused your last attempt: ')
    return S.TRACES.sub('[...]', head + '; '.join(n['errors']))


def light(heavy):
    """The lock of a light step (run.py): `heavy`'s own for them, or `heavy` itself where it has none."""
    return getattr(heavy, 'light', heavy)


def start_agent(bundle, role, n, launcher, out, repo='.', pin=True, heavy=contextlib.nullcontext, built=False,
                lean=False):
    """agent-in for the role `n` (review.next_step's, or a refusal's) names: its sandbox made, or refreshed (never
    discarded), the reviewer's cells, and its agent started or resumed with the round message. run.json's `starting`
    holds `n` until the agent is started: stopped anywhere on the way, the next step goes on from here (`built`: the
    sandbox stands) with the same words for the role. `lean`: all but the start, which is the next step's; returns AGAIN."""
    from . import session as SN
    folder = S.folder_of(bundle, role)
    if not built:
        SN.clear_done(bundle, role)
        new = launcher.is_new(bundle, role) and bool(SN.runs(bundle, role))
        SN.put(bundle, starting={'role': role, 'n': n, 'new': new})
        folder = S.build(bundle, repo, role=role, by='coordinator', pin=pin)
    else:
        new = _lost(bundle, role, launcher) or SN.load(bundle)['starting'].get('new', False)
    out.append(f'agent-in: {folder}')
    e = SN.last_run(bundle, role) or {}
    out += [f'warning: {w}' for w in e.get('pin_warnings', [])]
    cells, found = None, e.get('findings') or []
    if role == S.REVIEWER:
        with light(heavy)(S.REVIEWER):
            line, cells = S.cut_cells(bundle, folder, repo=repo)
        out.append(line)
    why = n.get('cause') or ('review' if role == S.REVIEWER else 'findings' if found else 'build'
                             if len(SN.runs(bundle, role)) == 1 else 'upstream')
    SN.update_run(bundle, role, why=why, feedback=_verbatim(n), failed=bool(n.get('errors')), new_session=new,
                  finding_ids=[f['id'] for f in found if f.get('id')])
    S.set_start(bundle, role, folder, repo, cells)
    if lean:
        SN.put(bundle, starting={**SN.load(bundle)['starting'], 'ready': True})
        return AGAIN
    launch(bundle, role, launcher, out, repo)
    return 0


def launch(bundle, role, launcher, out, repo='.'):
    from . import session as SN
    launcher.take_place(bundle, role, out, repo)
    e = SN.last_run(bundle, role) or {}
    if e.get('cut'):                              # its time starts again: the crashed try has its own
        t = e.get('retry') or {'n': 0, 'of': 0}
        bundle.log('agent-retry', time.time(), role=role, retry=t['n'], of=t['of'])
        if t['n']:
            P.say(bundle, role, e, f'Started retry {t["n"]} of {t["of"]}', f'Starting retry {t["n"]} of {t["of"]}')
            out.append(f'the {role}: retry {t["n"]} of {t["of"]}')
    SN.update_run(bundle, role, try_s=time.time())
    if SN.part_due(e) and (e.get('cut') or not e.get('part_start')):
        SN.update_run(bundle, role, part_start=SN.now(), part_start_s=int(time.time()))
    elif e.get('cut') or not e.get('launched_at'):     # its time starts here, not at agent-in: cells between
        SN.update_run(bundle, role, launched_at=SN.now())
    text = SN.message(bundle, role, os.path.abspath(S.folder_of(bundle, role)), repo)
    part = f', part {e["part"]}' if e.get('part', 1) > 1 else ''
    SG.commit(S.folder_of(bundle, role), f'r{e.get("round", 0)}{part}: the sandbox as the {role} gets it')
    base = SG.head(S.folder_of(bundle, role))
    launcher.launch(bundle, role, text, out, repo)
    SN.put(bundle, starting=None, failed=None)
    P.start(bundle, role, base, repo)


def _lost(bundle, role, launcher):
    """Whether the role had a session and it is gone: the next launch starts another."""
    from . import session as SN
    return bool(SN.role_doc(SN.load(bundle), role)['session']) and launcher.is_new(bundle, role)


def relaunch(bundle, role, launcher, out, repo='.'):
    """Start the agent of a standing sandbox again: its session failed, or the machine went down. When the session is
    gone with it, the message says so, and that it was cut off."""
    from . import session as SN
    lost = _lost(bundle, role, launcher)
    if lost:
        SN.update_run(bundle, role, new_session=True)
    if lost or (SN.last_run(bundle, role) or {}).get('cut'):
        S.set_start(bundle, role, S.folder_of(bundle, role), repo)
    launch(bundle, role, launcher, out, repo)


def finish_agent(bundle, role, started, launcher, out, repo='.', heavy=contextlib.nullcontext):
    """The agent has finished: its time and the launcher's figures into run.json, then agent-out. Returns what the
    commit is called, or None when the reviewer went back to its session for cells it did not look at (looked.py): its
    run goes on, nothing is taken yet. An attempt agent-out refuses is noted in run.json (`refused`), for `refusal`."""
    from . import session as SN
    SN.put(bundle, starting=None)
    p = SN.done_path(bundle, role)
    ended = os.path.getmtime(p) if os.path.exists(p) else time.time()
    e = SN.last_run(bundle, role) or {}
    if e.get('part_start'):                       # sent back: its first part has its own time
        started = SN.began(e, 'part_start')
    got = launcher.result(bundle, role)           # Stop when the session itself failed: nothing is taken
    e = SN.figures(bundle, role, start=SN.stamp(started), finished=SN.stamp(ended), wall_s=round(ended - started, 1),
                   **got) if e.get('part', 1) > 1 else SN.figures(bundle, role, finished=SN.stamp(ended),
                                                                  wall_s=round(ended - started, 1), **got)
    wall = e['wall_s']
    if role == S.REVIEWER and not e.get('end') and not looked_enough(bundle, launcher, out, repo):
        return None

    def log_time():                               # from agent-in to the agent's end, logged once agent-out is through
        SN.clear_done(bundle, role)
        bundle.log('agent', time.time() - wall, role=role)
        out.append(f'{role}: session time {wall:.0f} s (in the run log)')
    try:
        with heavy(role) if role == 'surveyor' else contextlib.nullcontext():      # cover, and the trim's replay
            took = S.take_out(bundle, repo, role=role)
    except SystemExit as e:
        out.append(f'agent-out: {e}')
        if 'Recorded as' not in str(e):           # no stage failed: nothing was taken
            SN.update_run(bundle, role, refused=str(e))
        log_time()
        return f'{role} refused by agent-out'
    except Stop:
        raise
    except Exception as e:                        # output nobody foresaw, or a bug here: the role gets the error, as
        said = SN.crashed(bundle, e)              # often as for a refusal, then the editor the traceback
        out.append(f'agent-out crashed: {said}')
        SN.update_run(bundle, role, refused=f'agent-out could not read your output, it crashed with {said}', crashed=True)
        log_time()
        return f'{role} refused by agent-out'
    SN.crashed(bundle, None)
    log_time()
    if role == S.REVIEWER:
        r = _review_round(bundle)
        out.append(f'agent-out: {R.summary(bundle)}')
        what = f'review loop {r["loop"]}, r{r["n"]}' + (' again' if r.get('sends', 1) > 1 else '')
        sev = ', '.join(f'{v} {k}' for k, v in r['review']['counts'].items() if v)
        return f'{what} ({f"open: {sev}" if sev else "nothing open"})' + (
            f': open findings to {", ".join(took)}' if took else '')
    out.append(f'agent-out: {S.took_line(bundle, role, took)}')
    return role


def looked_enough(bundle, launcher, out, repo='.'):
    """Count the cells the reviewer opened, before anything of its review is taken. True to go on; False once its session
    was resumed for the missing ones (send_back). Stop when the coordinator decides: its done file stays, so the next
    step counts again, and goes on once the review is accepted or sent back once more."""
    from . import looked as L
    from . import session as SN
    from .run import LAUNCHERS
    e = SN.last_run(bundle, S.REVIEWER)
    by = LAUNCHERS[e['launched']]() if e.get('launched') in LAUNCHERS else launcher       # who ran it, not who goes on
    got = L.count(bundle, by.transcript(bundle, S.REVIEWER))
    what = L.verdict(bundle, got)
    out.append(f'cells: {L.said(got)}')
    if what == 'on':
        return True
    if what == 'stop':
        if not SN.is_done(bundle, S.REVIEWER):    # started by hand: finished all the same
            from .imgio import atomic_write
            os.makedirs(os.path.dirname(SN.done_path(bundle, S.REVIEWER)), exist_ok=True)
            atomic_write(SN.done_path(bundle, S.REVIEWER), '0\n')
        if by.name != ByHand.name:                # by hand without a transcript this is how every review ends
            why = L.why_stopped(bundle)
            SN.put(bundle, failed=why, decision=why)
        raise Stop(f'{L.why_stopped(bundle)}: the coordinator decides\n  ' + '\n  '.join(L.commands(bundle)))
    send_back(bundle, got, launcher, out, repo)
    return False


def send_back(bundle, got, launcher, out, repo='.'):
    """The reviewer's finished session goes on with the same review, as the next part of the same run: told once which
    cells it has not looked at. run.json has the part before anything else happens: stopped after that, the next step
    starts it (session.part_due)."""
    from . import looked as L
    from . import session as SN
    role, e = S.REVIEWER, SN.last_run(bundle, S.REVIEWER)
    first = {k: e[k] for k in ('start', 'finished', 'result', 'usage', 'session_total', *SN.ADDED) if k in e}
    SN.update_run(bundle, role, parts=e.get('parts') or [first], part=e.get('part', 1) + 1, launched=None, pid=None,
                  part_start=None, new_session=False, feedback=L.back_text(bundle, got), failed=False)
    out.append(f'the reviewer goes back to its session, the same review: {len(got["missing"])} cells not looked at')
    go_back(bundle, launcher, out, repo)


def go_back(bundle, launcher, out, repo='.'):
    from . import session as SN
    SN.clear_done(bundle, S.REVIEWER)             # its last part's
    S.set_start(bundle, S.REVIEWER, S.folder_of(bundle, S.REVIEWER), repo)
    relaunch(bundle, S.REVIEWER, launcher, out, repo)


def refusal(bundle):
    """The attempt agent-out refused, while nothing came after it: a step as review.next_step's, the same role again
    with the refusal verbatim (or nothing, when only an editor's edit stood in the way: the refresh settles that), the
    coordinator's after its extra rounds. None otherwise."""
    from . import session as SN
    doc = SN.load(bundle)
    last = [(x['runs'][-1]['start'], role) for role, x in doc.get('roles', {}).items() if x.get('runs')]
    for _, role in sorted(last, reverse=True):
        e = SN.last_run(bundle, role)
        if not e.get('refused') or e.get('end') or any(t > e['start'] and r != role for t, r in last):
            continue
        if role == S.REVIEWER and R.next_step(bundle)['step'] != 'review':
            return None                           # the review was taken, whatever went wrong after
        n = 0
        for x in reversed(SN.runs(bundle, role)):
            if not x.get('refused') and not x.get('end') and not x.get('launched'):
                continue                          # stopped before its agent was started
            if not x.get('refused') or x.get('end'):
                break
            n += not S.is_stale(x['refused'])
        step = {'step': 'review' if role == S.REVIEWER else role, 'commands': [R.mapgen('run', bundle.map)]}
        if S.is_stale(e['refused']):
            return {**step, 'cause': 'edited', 'why': f'an editor changed the map while the {role} worked'}
        why = f'agent-out refused the {role}\'s attempt {n} time{"s" * (n > 1)} running'
        if n > R.cap(bundle):
            return {**R._owner(bundle, why, []), 'errors': [e['refused']]}
        return {**step, 'cause': 'refused', 'why': why, 'errors': [e['refused']]}
    return None


def next_step(bundle):
    """What comes next: the coordinator's word on a review that stopped for its cells, the refused attempt again, else
    review.next_step."""
    from . import looked as L
    if (in_flight(bundle) or [None])[0] == S.REVIEWER and L.why_stopped(bundle):
        return {'step': 'coordinator', 'why': L.why_stopped(bundle) + ': the coordinator decides',
                'commands': L.commands(bundle)}
    return refusal(bundle) or R.next_step(bundle)


def _review_round(bundle):
    """run.json's line for the review just taken: its time, what is open by severity and where it went. Returns it."""
    from . import looked as L
    from . import session as SN
    doc = R.record(bundle)
    loop = R.active(doc) or doc['loops'][-1]
    r = loop['rounds'][-1]
    counts = {s: sum(f['severity'] == s and f['role'] in R.AGENTS for f in r['findings']) for s in R.SEVERITIES}
    e = SN.last_run(bundle, S.REVIEWER) or {}
    run = SN.load(bundle)
    cells = [x['s'] for x in run.get('steps', []) if x['step'] == 'cells' and x['start'] >= e.get('start', '')]
    line = {'n': r['round'], 'loop': loop['loop'], 'sends': r.get('sends', 1),
            'review': {'start': e.get('start'), 'end': e.get('end'), 'counts': counts},
            'route': {'first': R.redo(r)[0], 'rerun': [x for x in R.redo(r) if x in R.AGENTS]}
            if r.get('sent_back') else None, 'cells_s': sum(cells)}
    if run.get('compose_s_next') is not None:
        line['compose_s'] = run.pop('compose_s_next')
    got = e.get('looked') or {}
    if got.get('needed'):
        line['cells'] = {'needed': len(got['needed']), 'opened': len(got['needed']) - len(got['missing']),
                         'sent_back': L.sent(bundle)}
    run.setdefault('rounds', []).append(line)
    run['round'] = r['round']
    SN.save(bundle, run)
    return line


def run_compose(bundle, out, heavy=contextlib.nullcontext):
    from . import session as SN
    from .cli import final_compose
    t0 = time.time()
    with light(heavy)():
        t1 = time.time()
        ok, line = final_compose(bundle)
    SN.step(bundle, 'compose', t0 if t1 - t0 < 1 else t1, ok=ok)           # not the wait for the lock
    # for the line of the review that reads this map (_review_round): rounds[-1] is the review before it (234, 2026-12-20)
    SN.put(bundle, compose_s_next=round(time.time() - t1, 1))
    out.append(line)
    return 'compose' + ('' if ok else ' failed')


def _flight(bundle, flight, launcher, out, repo, by, pin, done, heavy):
    """The step for the agent in flight. Returns whether it goes on (at work, or started again); False once its outputs
    are taken."""
    from . import session as SN
    role = flight[0]
    if SN.part_due(SN.last_run(bundle, role) or {}) and not launcher.adopt(bundle, role):
        go_back(bundle, launcher, out, repo)              # sent back, but stopped before its session went on
        return True
    if done != role and not SN.is_done(bundle, role):
        begun = SN.load(bundle).get('starting') or {}
        if begun.get('role') == role and not launcher.adopt(bundle, role):      # stopped before the launch
            if begun.get('ready'):
                relaunch(bundle, role, launcher, out, repo)
            else:
                start_agent(bundle, role, begun['n'], launcher, out, repo, pin, heavy, built=True)
        elif launcher.running(bundle, role):
            out.append(f'the {role} is working; `mapgen wait {bundle.map}` goes on when it has finished')
        else:                             # its sandbox is ready, but its session was never started, or failed
            relaunch(bundle, role, launcher, out, repo)
        return True
    what = finish_agent(bundle, role, flight[1], launcher, out, repo, heavy)
    if what is None:
        return True
    settle(bundle, what, out, repo, by)
    return False


def advance(bundle, repo='.', launcher=None, by='coordinator', pin=True, done=None, heavy=contextlib.nullcontext,
            lean=False):
    """One step of the map's run (the module's docstring), until an agent is started (or still works) or the run stops.
    `done` names the role whose agent has finished; `heavy` is the lock around what loads a zone's geometry, `lean` as run.run's. Returns
    (exit code, [lines to print])."""
    from . import session as SN
    launcher, out = launcher or ByHand(), []
    if os.path.exists(SN.path(bundle)):           # the checkout whose zones/ hold the run's map, for `mapgen ui`
        SN.put(bundle, repo=os.path.abspath(repo))
    try:
        flight = in_flight(bundle)
        try:
            flown = flight and _flight(bundle, flight, launcher, out, repo, by, pin, done, heavy)
        except Crashed as e:
            out.append(str(e))
            relaunch(bundle, flight[0], launcher, out, repo)
            flown = True
        if flown:
            return 0, out
        if not flight:
            settle(bundle, 'files', out, repo, by)
        while True:                               # compose, then an agent or a stop
            n = next_step(bundle)
            if n['step'] == 'coordinator':
                why = '; '.join([n['why'], *n.get('errors', [])[:3]])
                SN.put(bundle, failed=why, decision=None if n.get('errors') else why)      # with no error it is only asked
                out.append(f'stop: {n["why"]}')
                out += [f'  errors: {e}' for e in n.get('errors', [])[:10]] + [f'  {c}' for c in n['commands']]
                trace = SN.crash(bundle)
                if trace:
                    out += ['the last crash, in case the fault is mg\'s:', trace.rstrip()]
                return 1, out
            if n['step'] == 'done':
                out.append(f'stop: {n["why"]}')
                if SN.load(bundle).get('state') != 'ended':
                    wrap_up(bundle, n, out, repo, heavy)
                out += [f'  {c}' for c in n['left'] + n['commands']]
                return 0, out
            if n.get('cause'):
                out.append(n['why'])
            if n['step'] == 'compose':
                settle(bundle, run_compose(bundle, out, heavy), out, repo, by)
                if lean:
                    return AGAIN, out
                continue
            role = S.REVIEWER if n['step'] == 'review' else n['step']
            begun = SN.load(bundle).get('starting') or {}
            if begun.get('role') == role and not n.get('errors'):     # stopped in agent-in: for the reason it had then
                n = begun['n']
            loop = R.active(R.record(bundle))
            SN.set_state(bundle, 'review' if role == S.REVIEWER else
                         'fix' if loop and (loop['rounds'] or loop.get('zone')) else 'build')
            return start_agent(bundle, role, n, launcher, out, repo, pin, heavy, lean=lean), out
    except Stop as e:
        out.append(f'stop: {e}')
        return e.code, out


def settle(bundle, what, out, repo='.', by='coordinator'):
    """Pending entries for new outputs, then the editor's commit of the map's files."""
    from . import session as SN
    roles = mark_pending(bundle, by)
    if roles:
        out.append(f'pending an editor\'s check: {", ".join(roles)}')
    t0 = time.time()
    levels, held = zone_levels(bundle, repo)
    if held:
        out.append(held)
    h = commit(bundle, what, repo, levels)
    if h:
        SN.step(bundle, 'commit', t0)
        out.append(f'committed {h} as the editor: {what}')


def report(bundle, name, repo='.'):
    """`mapgen check` or `picture` on the map, in a process of its own."""
    return subprocess.run([sys.executable, '-m', 'tools.mapgen', name, bundle.map], cwd=repo, capture_output=True,
                          text=True, encoding='utf-8', errors='replace', stdin=subprocess.DEVNULL)


def before_and_after(bundle, out, repo='.'):
    """The comparison picture of a run for a regeneration ticket (compare.py). Its failure stops nothing: the text then has the map's
    own picture."""
    from . import compare, prtext, ticket
    from . import session as SN
    if not ticket.load(bundle.map, bundle.repo):
        return
    t0 = time.time()
    try:
        made = compare.make(bundle, prtext.base(bundle), repo)
    except (Exception, Stop) as e:
        SN.step(bundle, 'compare', t0, ok=False)
        out.append(f'comparison picture failed: {type(e).__name__}: {e}')
        return
    SN.put(bundle, compare=made)
    SN.step(bundle, 'compare', t0, ok=True)
    out.append(f'comparison picture: {made["commit"][:8]}' if made else 'comparison picture: none, the map had no other picture before')


def wrap_up(bundle, n, out, repo='.', heavy=contextlib.nullcontext):
    """The end of a run (B.4): the map's picture, whose failure stops nothing, the debrief (debrief.py), run.json's end
    and the PR's text in <run>/pr/, which quotes the debrief. Opening the pull request is the coordinator's."""
    from . import debrief
    from . import session as SN
    from .run import write_pr
    with light(heavy)() if _several(bundle, repo) else contextlib.nullcontext():        # where many maps may end together
        t0 = time.time()
        r = report(bundle, 'picture', repo)       # a process of its own: its memory goes with it
    SN.step(bundle, 'picture', t0, ok=r.returncode == 0)
    said = (r.stdout if r.returncode == 0 else r.stderr).strip().splitlines()[-1:] or ['']
    out.append(f'picture{"" if r.returncode == 0 else " failed"}: {said[0]}')
    h = commit(bundle, 'picture', repo)
    if h:
        out.append(f'committed {h} as the editor: picture')
    if r.returncode == 0:
        before_and_after(bundle, out, repo)
    SN.put(bundle, failed=None)
    more = debrief.of_map(bundle, out, repo)
    SN.set_state(bundle, 'ended', **more, end={'at': SN.now(), 'how': R.record(bundle)['loops'][-1]['end']['how']})
    out.append(f'the PR\'s text: {write_pr(bundle)}')
