"""`mapgen run <map>` and `mapgen wait <map>` (tooling plan B.3, B.4, B.6): the pipeline's loop with role sessions mg
launches itself, and the figures of a run. Our own code.

`run` takes one step (advance.py): it ends the role session that has finished, commits, composes, and launches the next
role, detached, then returns. The first time, on a new run folder, it runs setup (`mapgen setup`'s stages) first. `wait`
repeats that until the run ends or stops; run it in the background, the coordinator stays free. Both can be
stopped and started again at any time: everything they know is in the run folder and the map's status files. One map has
one `run` at a time (`<run>/run.lock`) and at most one role session.

**The launcher** (B.3, step 0). `claude-p`, the default where the claude command is: each role has one session for the
whole run, `claude -p --session-id <uuid>` the first time and `--resume <uuid>` after, always from its sandbox and with
the same `--agents`, `--agent`, `--settings` and `--effort`: `<run>/agents.json`, made once from .claude/agents/, and
`<run>/role-settings.json` (Bash, Read, Write and Edit without prompts, anything else refused). `--effort` is passed
because a session ignores its agent definition's. The message is mg's own (session.py), nothing is added to it. The
session's JSON result goes to `<run>/sessions/<role>-r<k>.json` and its exit code to `<role>.done`. `agent-tool`: the
coordinator starts the agents (advance.ByHand). `fake`: canned outputs, for tests and rehearsals (`--fake DIR`, kept in
run.json): DIR/<role>-r<k>/ holds what the role's k-th run leaves in out/ (and its reply in reply.txt, its exit code in
exit, and the cells whose pictures a reviewer reads in opened.txt: by default all it needs, `no-transcript` for none to be
found); DIR/reviewer-r<k>-2/ is for the reviewer sent back; with no such folder the run changes nothing. DIR/<role>-debrief/
holds in answer.txt what a copy of its session says to the debrief (and exit codes in exit, one per try).

**A session that crashes** (killed, out of memory, an error of the API, a reboot) is started again by the same step, up to
`agentRetries` times (config.py) until it completes; its place is kept for it, and its retry goes before every run that
waits. It is the same session where its transcript is there, and the message says that it was cut off. The count is in
run.json with the role's run (`retry`), the tries that failed in its `failed_launches`, with their own time and cost. After
the last retry, on what only a person can put right (PERSON: a login, a model's name) and after `mapgen stop`, the run stops
with what the session said; `mapgen run` goes on with it and counts from the start.

**A usage limit** (limits.py) is no crash: the step waits, with no place, until the limit is over and goes on with the same
session. The limit holds for every run of the account on the machine. `mapgen run` by a person on a run that waits for one
goes on at once.

**The end.** A run that ended has its debrief (debrief.py) and is over: the next `run` that finds something to do on the map
archives its folder and begins a new one. A run that failed has one too, and goes on in the same sessions.

**The heavy lock.** What loads a zone's geometry (a zone's cut, setup, cover and the trim's replay) runs under
one lock shared by the machine: `heavyLock` in local.settings.json, default /tmp/remapster-heavy.lock. Do not wrap
`mapgen run` or `wait` in that lock yourself: they would wait for each other.
`maxHeavyJobs` (config.py) lets more than one run at once: the second takes <heavyLock>.2, and so on.
The light steps (compose, a zone's review sheets, the reviewer's cells: seconds) do not wait for it. They have a limit of
their own, `maxLightJobs` at once, <heavyLock>.light and <heavyLock>.light.2 (advance.light). The cells of the largest maps
take as much as a heavy step, 4.9 GB on 111, so only one of the light steps at work cuts cells (<heavyLock>.cells).

**Places for agents** (places.py). A claude -p session starts only when fewer than `maxAgents` of all runs on the machine
are at work. `run` waits its turn before it starts one, and the session's shell holds the place until the session ends.
"""
import contextlib
import glob
import json
import os
import re
import shlex
import shutil
import signal
import subprocess
import sys
import time
import uuid

from . import advance as A
from . import config as C
from . import cost
from . import limits as L
from . import notes as N
from . import places as PL
from . import progress as P
from . import review as R
from . import sandbox as S
from . import session as SN
from .bundle import local_settings
from .imgio import atomic_write, json_text

HEAVY_LOCK = '/tmp/remapster-heavy.lock'
POLL = 1                                    # seconds between two looks at a working session (5 until 2026-12-21:
                                            # 243 and 245 lost 22 to 24 s a run noticing a finished one late)
AGENTS_JSON, ROLE_SETTINGS = 'agents.json', 'role-settings.json'
EFFORT = 'medium'                           # for an agent definition that names none
# what a session says when only a person can help: a retry would end the same way
PERSON = re.compile(r'credit balance|not logged in|/login|invalid api key|oauth token|authentication_error|failed to authenticate|'
                    r'issue with the selected model|access to the model', re.I)
HURRY = 'hurry'                             # <run>/hurry: a person's `mapgen run` while the run waits for a usage limit
STOPPED = 'stopped'                         # <run>/stopped: `mapgen stop` was here
TOOLS = ('Bash', 'Read', 'Write', 'Edit')
MAX_ARG = 100_000                           # bytes of a message given as an argument (Linux allows 128 KiB)
# claude's auto-compact window per role, where it is not claude's default. On a model with a 1M context the default
# window is 400K: the session compacts near 367K tokens (https://code.claude.com/docs/en/model-config#set-the-auto-compact-window).
# The reviewer of 230 and 235 compacted there in the middle of its picture pass (2026-12-20); the owner set it to 800K.
# 231's cartographer compacted at 367K in round 2 and slipped after it (2026-12-20); it gets the 800K window too
# (Akaden, 2026-12-21). Cost: each turn past 367K reads its whole context from cache, $0.20 a million tokens on Opus
# 5.5, so about $0.07 a turn more than a compacted session would, against the summary's own cost.
AUTOCOMPACT = {'reviewer': 800_000, 'cartographer': 800_000, S.ZONE_REVIEWER: 800_000}


# ---- locks ------------------------------------------------------------------------------------------------------------

@contextlib.contextmanager
def _flock(path, wait=True):
    """An exclusive lock on a file, as `flock <path>` takes it. Stop when `wait` is off and it is held."""
    try:
        import fcntl
    except ImportError:                           # Windows: no such lock
        yield
        return
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path, 'a') as fh:                   # closed, and so unlocked, whatever happens
        try:
            fcntl.flock(fh, fcntl.LOCK_EX | (0 if wait else fcntl.LOCK_NB))
        except BlockingIOError:
            raise A.Stop(f'another `mapgen run` is at work on this map ({path})') from None
        yield


LOCK_WAIT = 1.0                             # seconds: a shorter wait for the heavy lock is not logged


def heavy_paths(repo='.'):
    """The lock files of the heavy jobs, `maxHeavyJobs` of them. The first is the one `flock` by hand takes."""
    path = os.path.expanduser(local_settings(repo).get('heavyLock') or HEAVY_LOCK)
    return _numbered(path, C.value(repo, 'maxHeavyJobs'))


def light_paths(repo='.'):
    """The lock files of the light steps, `maxLightJobs` of them."""
    return _numbered(heavy_paths(repo)[0] + '.light', C.value(repo, 'maxLightJobs'))


def cells_paths(repo='.'):
    """The lock file of the one light step that may cut a reviewer's cells."""
    return [heavy_paths(repo)[0] + '.cells']


def _numbered(path, n):
    return [path] + [f'{path}.{i}' for i in range(2, n + 1)]


@contextlib.contextmanager
def _any_lock(paths):
    """The lock on one of the files, whichever is free first; yields its path."""
    while len(paths) > 1:
        for path in paths:
            with contextlib.ExitStack() as held:
                try:
                    held.enter_context(_flock(path, wait=False))
                except A.Stop:
                    continue
                yield path
                return
        time.sleep(0.2)
    with _flock(paths[0]):
        yield paths[0]


def lock_holder(path):
    """Who holds the flock on a file, in words: what the holder wrote in it (heavy_lock), else its process's command
    line (`flock <path> <command>`); None when nobody holds it or the system does not say."""
    try:
        st = os.stat(path)
        with open('/proc/locks', encoding='utf-8') as fh:
            rows = [x.split() for x in fh]
        # "1: FLOCK ADVISORY WRITE <pid> <major>:<minor>:<inode> 0 EOF"; a waiter's row has "->" after its number
        pid = next((int(x[4]) for x in rows if len(x) > 5 and x[1] == 'FLOCK'
                    and x[5] == f'{os.major(st.st_dev):02x}:{os.minor(st.st_dev):02x}:{st.st_ino}'), None)
        if pid is None:
            return None
        with open(path, encoding='utf-8', errors='replace') as fh:
            said = ' '.join(fh.read(400).split())
        if said.startswith(f'{pid} '):
            return said[len(str(pid)) + 1:]
        with open(f'/proc/{pid}/cmdline', encoding='utf-8', errors='replace') as fh:
            argv = [x for x in fh.read().split('\0') if x]
        return ' '.join(argv)[:160] or f'process {pid}'
    except (OSError, ValueError, IndexError):
        return None


def heavy_lock(repo='.', bundle=None):
    """The heavy lock as a context factory, `heavy(role)`. While it is held, its file names the holder: pid, map, role
    and since when. A wait for it of LOCK_WAIT or more goes into the bundle's run log and run.json's steps as `lock
    wait`, with the role it was for, if any, and who held the lock when the wait began (`behind`). `heavy.light(role)`
    is the same for a light step, with the light steps' own locks; for the reviewer it is the cut of its cells."""
    heavy, one, cells = (_lock_of(paths, repo, bundle) for paths in (heavy_paths, light_paths, cells_paths))

    @contextlib.contextmanager
    def light(role=None):
        with cells(role) if role == S.REVIEWER else contextlib.nullcontext(), one(role):
            yield
    heavy.light = light
    return heavy


def _lock_of(paths_of, repo, bundle):
    @contextlib.contextmanager
    def lock(role=None):
        paths = paths_of(repo)
        t0, behind = time.time(), lock_holder(paths[0])
        with _any_lock(paths) as path:
            if bundle is not None and time.time() - t0 >= LOCK_WAIT:
                about = {**({'role': role} if role else {}), **({'behind': behind} if behind else {})}
                bundle.log('lock-wait', t0, **about)
                SN.step(bundle, 'lock wait', t0, **about)
            name = f'{os.getpid()} mapgen {bundle.map if bundle else ""} {role or ""}'.rstrip()
            _name_lock(path, f'{name} since {time.strftime("%H:%M:%S")}')
            try:
                yield
            finally:
                _name_lock(path, '')
    return lock


def _name_lock(path, text):
    """Write who holds the lock into its file, in place: the lock is on the file itself. Never a reason to stop."""
    with contextlib.suppress(OSError):
        if os.path.exists(path):
            with open(path, 'r+', encoding='utf-8') as fh:
                fh.truncate(0)
                fh.write(text + '\n' if text else '')


# ---- claude -p ----------------------------------------------------------------------------------------------------------

def roles_of(bundle):
    """The roles that work in the bundle's run folder: a map's four, or the zone reviewer (zonerun.ZoneBundle)."""
    return getattr(bundle, 'roles', S.ORDER)


def agent_definitions(repo='.', roles=S.ORDER):
    """{name: definition} for `claude --agents`, from .claude/agents/remapster-*.md."""
    import yaml
    out = {}
    for role in roles:
        p = os.path.join(repo, SN.AGENT_DEFS, f'remapster-{role}.md')
        if not os.path.exists(p):
            continue
        with open(p, encoding='utf-8') as fh:
            _, head, body = fh.read().split('---\n', 2)
        meta = yaml.safe_load(head)
        tools = meta.get('tools') or ', '.join(TOOLS)
        out[meta['name']] = {'description': meta['description'], 'prompt': body.strip(), 'tools':
                             [t.strip() for t in tools.split(',')] if isinstance(tools, str) else tools,
                             **({'model': meta['model']} if meta.get('model') else {}),
                             'effort': str(meta.get('effort') or EFFORT)}
    return out


def transcript(session):
    """The session's transcript file, or None: Claude Code keeps it under the folder the session ran in."""
    home = os.environ.get('CLAUDE_CONFIG_DIR') or os.path.join(os.path.expanduser('~'), '.claude')
    found = glob.glob(os.path.join(glob.escape(home), 'projects', '*', f'{session}.jsonl')) if session else []
    return found[0] if found else None


def agent_transcript(agent_id):
    """The transcript of an agent the coordinator started itself, by the id `mapgen run note` recorded, or None."""
    home = os.environ.get('CLAUDE_CONFIG_DIR') or os.path.join(os.path.expanduser('~'), '.claude')
    name = f'agent-{glob.escape((agent_id or "").removeprefix("agent-"))}.jsonl'
    found = glob.glob(os.path.join(glob.escape(home), 'projects', '*', '*', 'subagents', name)) if agent_id else []
    return found[0] if found else transcript(agent_id)


def _process(pid):
    """When the process started (Linux: /proc), to tell it from a later one with its number; None when it is gone."""
    with contextlib.suppress(ChildProcessError, OSError):
        if os.waitpid(pid, os.WNOHANG)[0] == pid:  # our own child, ended
            return None
    try:
        with open(f'/proc/{pid}/stat', encoding='utf-8') as fh:
            rest = fh.read().rsplit(')', 1)[1].split()
        return None if rest[0] == 'Z' else rest[19]
    except OSError:
        pass
    if os.path.isdir('/proc/self'):
        return None
    try:
        os.kill(pid, 0)
        return 'unknown'
    except OSError:
        return None


def read_result(bundle, role):
    """(exit code, the JSON result or {}, its path) of the role's last session run."""
    path = os.path.join(bundle.root, SN.SESSIONS, f'{SN.stem(role, SN.last_run(bundle, role) or {})}.json')
    try:
        with open(SN.done_path(bundle, role), encoding='utf-8') as fh:
            code = int(fh.read().strip() or 0)
    except (OSError, ValueError):
        code = None
    try:
        with open(path, encoding='utf-8') as fh:
            got = json.load(fh)
    except (OSError, ValueError):
        got = {}
    return code, got if isinstance(got, dict) else {}, path


def left_pid(bundle, role, e):
    """(pid, when it started, whether it runs) of the session whose shell left its pid for the role's run `e`; (None,
    None, False) without one."""
    try:
        with open(os.path.join(bundle.root, SN.SESSIONS, f'{SN.stem(role, e)}.pid'), encoding='utf-8') as fh:
            pid, _, start = fh.read().strip().partition(' ')
        return int(pid), start or 'unknown', _process(int(pid)) in (start or 'unknown', 'unknown')
    except (OSError, ValueError):
        return None, None, False


def retry_text(e):
    """'retry 2 of 3' of a role's run that is one, or None."""
    t = (e or {}).get('retry')
    return f'retry {t["n"]} of {t["of"]}' if t else None


def _stopped(bundle):
    return os.path.join(bundle.root, STOPPED)


def _not_stopped(bundle):
    if os.path.exists(_stopped(bundle)):
        raise A.Stop(f'the run was stopped on purpose; `mapgen run {bundle.map}` goes on')


def unless_stopped(bundle, heavy):
    """`heavy`, and its light one, but with A.Stop for a run that was stopped while it waited for the lock."""
    def guarded(inner):
        @contextlib.contextmanager
        def lock(role=None):
            with inner(role):
                _not_stopped(bundle)
                yield
        return lock
    lock = guarded(heavy)
    lock.light = guarded(A.light(heavy))
    return lock


def stop(bundle):
    """`mapgen stop <map>`: stop the run on purpose. Its session is ended and not retried, its place is free, and a `run`
    that waits for a place or a `wait` ends; what mg itself is doing now (compose, say) it finishes first. `mapgen run`
    goes on in the same session. Returns a line on what it did."""
    if not os.path.exists(SN.path(bundle)):
        raise SystemExit(f'{bundle.map} has no run')
    atomic_write(_stopped(bundle), SN.now() + '\n')       # first: `wait` looks when the session has gone
    role = working(bundle)
    if role:
        e = SN.last_run(bundle, role)
        pid = e['pid'] if e.get('launched') else left_pid(bundle, role, e)[0]
        start = _process(pid)
        for sig in (signal.SIGTERM, signal.SIGKILL):
            with contextlib.suppress(OSError):
                os.killpg(pid, sig)
            t0 = time.time()
            while time.time() - t0 < 5 and start and _process(pid) == start:
                time.sleep(0.05)
    PL.let_go(bundle.repo, os.path.abspath(bundle.root))
    return f'{bundle.map}: stopped' + (f' the {role}' if role else ', no agent was at work') + \
        f'; `mapgen run {bundle.map}` goes on'


def ended_by_stop(bundle, role):
    """Whether `stop` ended the role's last run: the stop file is there, the run began before it and mg started its agent,
    or was about to, and no session of it is alive. Of an agent started by hand mg cannot tell."""
    e = SN.last_run(bundle, role) or {}
    try:
        if not e or SN.began(e) > os.path.getmtime(_stopped(bundle)):
            return False
    except FileNotFoundError:
        return False
    ours = e['launched'] != A.ByHand.name if e.get('launched') else \
        bool(e.get('failed_launches')) or (SN.load(bundle).get('starting') or {}).get('role') == role
    return ours and working(bundle) is None


def go_on(bundle):
    """A person's `run`, or the start of a `wait`, after `stop`: the session that was stopped is no crash, and starts again."""
    if not os.path.exists(_stopped(bundle)):
        return
    flight = A.in_flight(bundle)
    e = flight and SN.last_run(bundle, flight[0])
    if e and e.get('launched') not in (None, A.ByHand.name) and working(bundle) is None and \
            not SN.is_done(bundle, flight[0]):
        with contextlib.suppress(A.Stop):
            Session()._failed(bundle, flight[0], 'stopped on purpose', person=True)
    os.remove(_stopped(bundle))


class Session:
    """What the launchers that run a session themselves share: its result, and when it failed."""
    def take_place(self, bundle, role, out, repo='.'):
        """Wait for a place for the session about to start, where the launcher's sessions count."""

    def usage_limit(self, bundle, role, got, said):
        """The usage limit the failed session ended on (limits.found), or None."""

    def adopt(self, bundle, role):
        """Take up a session that mg started but was stopped before it wrote that down: its shell left its pid. Returns
        whether there is one."""
        e = SN.last_run(bundle, role) or {}
        if e.get('launched'):
            return True
        pid, start, alive = left_pid(bundle, role, e)
        if pid is None or not alive and not SN.is_done(bundle, role):
            return False
        SN.update_run(bundle, role, launched=self.name, pid=pid, pid_start=start)
        SN.put(bundle, starting=None)
        return True

    def running(self, bundle, role):
        """Whether the role's session is at work. Stop once when it ended without its done file, so that the next
        `mapgen run` starts it again; False when it was never started, or failed before."""
        e = SN.last_run(bundle, role) or {}
        if not e.get('launched'):
            return self.adopt(bundle, role)
        if e['launched'] == A.ByHand.name:
            return A.ByHand().running(bundle, role)
        if e.get('pid') and _process(e['pid']) == e.get('pid_start'):
            return True
        if SN.is_done(bundle, role):              # it ended between the two looks
            return True
        return self._failed(bundle, role, 'it ended without a result (stopped, or the machine went down)')

    def _failed(self, bundle, role, why, person=False, got=None, hit=None):
        """Record the session's failed try, with its time and cost. Crashed while a retry is left, Stop after the last, or
        at once when a `person` has to act (PERSON, or it was stopped on purpose). On the usage limit `hit` it is noted for
        every run, and the session goes on after it (Crashed) without using up a retry."""
        doc = SN.load(bundle)
        r = SN.role_doc(doc, role)
        e, got = r['runs'][-1], got or {}
        done, log = SN.done_path(bundle, role), transcript(r['session'])
        began = e.get('try_s') or SN.began(e)
        base = os.path.join(bundle.root, SN.SESSIONS, SN.stem(role, e))
        # its shell's end; else when `wait` saw it gone, or it last wrote (a role at work is silent for minutes)
        ended = os.path.getmtime(done) if os.path.exists(done) else max(
            (os.path.getmtime(p) for p in (log, base + '.pid') if p and os.path.exists(p)), default=time.time())
        wall = max(0, ended - began)
        api, usd, total = self.own(doc, role, got.get('session_id') or r['session'], got)
        tried = {'at': SN.now(), 'why': why, 'start': SN.stamp(began), 'wall_s': round(wall, 1),
                 'duration_api_ms': api, 'cost_usd': usd, **({'session_total': total} if usd is not None else {}),
                 'files': self.keep(base, len(e.get('failed_launches', [])) + 1), **({'limit': True} if hit else {})}
        if usd is None:                           # killed: claude said nothing
            tokens, usd = cost.of_transcript(log, began)
            tried.update({'usage': tokens, 'cost_usd': usd, 'cost_estimated': True} if tokens else {})
        SN.clear_done(bundle, role)
        if hit:
            x = PL.limit_hit(bundle.repo, L.account(), hit)
            SN.update_run(bundle, role, launched=None, cut=why, failed_launches=e.get('failed_launches', []) + [tried],
                          limit={'ns': time.time_ns(), 'until': x['until']})
            bundle.log('agent-limit', began, role=role, until=SN.stamp(x['until']))
            PL.let_go(bundle.repo, os.path.abspath(bundle.root))
            raise A.Crashed(f'the {role} met a {L.text(x)}')
        n, of = (e.get('retry') or {}).get('n', 0), C.value(bundle.repo, 'agentRetries')
        again = not person and n < of
        now = SN.update_run(bundle, role, launched=None, cut=why, failed_launches=e.get('failed_launches', []) + [tried],
                            retry={'n': n + 1, 'of': of, 'ns': time.time_ns()} if again else None)
        bundle.log('agent-crash', time.time() - wall, role=role, retry=n + 1 if again else 'none', of=of)
        said = f'the {role}\'s session failed: {why}'
        short = ' '.join(why.split())[:80]
        if again:
            P.say(bundle, role, now, f'Crashed ({short}); retry {n + 1} of {of} is next in line',
                  f'Waiting for retry {n + 1} of {of} after a crash ({short})')
            raise A.Crashed(f'{said}. Retry {n + 1} of {of} is next in line')
        PL.let_go(bundle.repo, os.path.abspath(bundle.root))
        P.say(bundle, role, now, f'Stopped: {short}', f'Stopping: {short}')
        if not person:                            # a login that is missing, or a stop on purpose, only interrupts the run
            SN.put(bundle, failed=said)
        raise A.Stop(said + (f' ({n} of {of} retries used)' if n and not person else '') +
                     f'. `mapgen run {bundle.map}` resumes it')

    @staticmethod
    def keep(base, n):
        """The failed try's message and what claude printed, as <role>-r<k>.try<n>.*: the next try writes over the plain
        names. Returns the names' start."""
        with contextlib.suppress(OSError):
            for x in ('.json', '.err', '.msg'):
                if os.path.exists(base + x):
                    shutil.copy2(base + x, f'{base}.try{n}{x}')
        return f'{SN.SESSIONS}/{os.path.basename(base)}.try{n}'

    def result(self, bundle, role):
        code, got, path = read_result(bundle, role)
        self.adopt(bundle, role)
        e = SN.last_run(bundle, role) or {}
        if e.get('launched') in (None, A.ByHand.name):          # started by hand, or said to be done by the coordinator
            return {}
        if code or got.get('is_error') or not got:
            log = path[:-5] + '.err'
            err = ''
            if os.path.exists(log):
                with open(log, encoding='utf-8', errors='replace') as fh:
                    err = fh.read()
            said = str(got.get('result') or got.get('subtype') or err.strip() or 'no result')
            hit = self.usage_limit(bundle, role, got, said)
            self._failed(bundle, role, f'exit {code}: {said[-600:]}', not hit and (
                code in (126, 127) or got.get('api_error_status') == 401 or bool(PERSON.search(said))), got, hit)
        self.completed(bundle, role, e)
        SN.update_run(bundle, role, cut=None, retry=None)       # it completed: the next crash counts from the start
        doc = SN.load(bundle)
        r = SN.role_doc(doc, role)
        r['session'] = got.get('session_id') or r['session']
        r['transcript'] = transcript(r['session']) or r['transcript']
        SN.save(bundle, doc)
        api, usd, total = self.own(doc, role, r['session'], got)
        return {'result': f'{SN.SESSIONS}/{os.path.basename(path)}', 'duration_ms': got.get('duration_ms'),
                'duration_api_ms': api, 'num_turns': got.get('num_turns'), 'cost_usd': usd, 'session_total': total, 'usage': {k: v for k, v in (got.get('usage') or {}).items()
                                                                 if isinstance(v, int)},
                'permission_denials': len(got.get('permission_denials') or [])}


    def completed(self, bundle, role, e):
        """The session of the role's run `e` ended well."""

    @staticmethod
    def own(doc, role, session, got):
        """(API ms, USD, the session's total) of what this start of the session spent itself: claude reports both for the
        whole session so far, so what its earlier starts are recorded with goes off."""
        api, usd = got.get('duration_api_ms'), got.get('total_cost_usd')
        runs, last = doc['roles'][role]['runs'], None
        for e in runs:
            last = None if e.get('new_session') else last
            here = e.get('part', 1) - 1 if e is runs[-1] else None           # this start itself, read again after a stop
            for x in (e.get('parts') or [e])[:here]:
                if 'session_total' in x:
                    last = x['session_total'] if x['session_total']['session'] == session else last
                elif x.get('cost_usd') is not None:                           # of before 2026-12-20: the total itself
                    last = {'api_ms': x.get('duration_api_ms'), 'usd': x['cost_usd']}
            for t in (x.get('session_total') or {} for x in e.get('failed_launches', [])):      # its crashed tries
                if t.get('session') == session and (not last or t['usd'] >= last['usd']):
                    last = t
        total = {'session': session, 'api_ms': api, 'usd': usd}
        if last and usd is not None and usd >= last['usd'] and (api or 0) >= (last['api_ms'] or 0):
            api, usd = (api or 0) - (last['api_ms'] or 0), round(usd - last['usd'], 6)
        return api, usd, total


class ClaudeP(Session):
    """`claude -p`, one session per role, detached."""
    name = 'claude-p'
    hurry = False                                 # a person wants it to start in spite of a usage limit
    place = None                                  # of the session about to start (places.Place)

    def take_place(self, bundle, role, out, repo='.'):
        """Wait until the session may start. A wait is in the run log (`agent-queue` when it begins, `agent-wait` when it
        ends), run.json's steps (`agent wait`), the progress notes and what is printed."""
        self.leave_place()
        e, hurry = SN.last_run(bundle, role) or {}, os.path.join(bundle.root, HURRY)
        waited = []                               # [(for what, since when)]
        with contextlib.suppress(FileNotFoundError):
            os.remove(hurry)                      # of an earlier wait

        def ends():
            if waited:
                what, t = waited[-1]
                mins = f'{(time.time() - t) / 60:.1f} min'
                bundle.log('agent-wait', t, role=role, what=what)       # its time starts here (advance.in_flight)
                SN.step(bundle, 'limit wait' if what == 'limit' else 'agent wait', t, role=role)
                said = f'after waiting {mins} for {"the usage limit" if what == "limit" else "a place"}'
                P.say(bundle, role, e, f'Went on {said}', f'Going on {said}')
                out.append(f'the {role} went on {said}')

        def usage(x):
            ends()
            waited.append(('limit', time.time()))
            print(f'the {role} waits: {L.text(x)} (`mapgen run {bundle.map}` tries at once)', flush=True)
            bundle.log('agent-queue', time.time(), role=role, until=SN.stamp(x['until']))
            SN.update_run(bundle, role, limit={**(e.get('limit') or {}), 'until': x['until']})
            P.say(bundle, role, e, f'Waited: {L.text(x)}', f'Waiting: {L.text(x)}')

        def waits(n, limit, ahead):
            ends()
            waited.append(('place', time.time()))
            text = f'{n} role agent{"s are" if n != 1 else " is"} at work on this PC, {limit} may be' + (
                f', and {ahead} waiting run{"s" * (ahead > 1)} go{"es" * (ahead == 1)} first' if ahead else '')
            print(f'the {role} waits for a place: {text} (`mapgen config` shows them)', flush=True)
            bundle.log('agent-queue', time.time(), role=role, working=n, limit=limit, ahead=ahead)
            P.say(bundle, role, e, f'Waited for a place: {text}', f'Waiting for a place: {text}')
        self.place = PL.take(repo, {'map': bundle.map, 'role': role, 'round': e.get('round', 1), 'root':
                                    os.path.abspath(bundle.root), 'repo': os.path.abspath(repo), 'retry': retry_text(e),
                                    'account': L.account(), 'model': self.model(bundle, role, repo)}, waits,
                             (e.get('limit') or {}).get('ns') or (e.get('retry') or {}).get('ns'),
                             lambda: _not_stopped(bundle), usage, lambda: self.hurry or os.path.exists(hurry),
                             SN.load(bundle).get('queued'))
        SN.put(bundle, queued=None)               # the next one goes to the back of the line
        ends()
        if e.get('limit') or waited:
            SN.update_run(bundle, role, limit=None)

    def model(self, bundle, role, repo='.'):
        with open(self.files(bundle, repo)[0], encoding='utf-8') as fh:
            return (json.load(fh).get(f'remapster-{role}') or {}).get('model')

    def usage_limit(self, bundle, role, got, said):
        e, r = SN.last_run(bundle, role), SN.role_doc(SN.load(bundle), role)
        return L.found(got, said, transcript(got.get('session_id') or r['session']), e.get('try_s') or SN.began(e))

    def completed(self, bundle, role, e):
        PL.limit_over(bundle.repo, L.account(), self.model(bundle, role, bundle.repo), e.get('try_s') or SN.began(e))

    def fork(self, bundle, role, text, look=lambda: None):
        from . import debrief
        return debrief.fork(self, bundle, role, text, look)

    def leave_place(self):
        """Let go of the place here; a session that was started with it has it still."""
        if self.place:
            self.place.close()
        self.place = None

    def transcript(self, bundle, role):
        return transcript(SN.role_doc(SN.load(bundle), role)['session'])

    def is_new(self, bundle, role):
        """Whether the next launch starts a new session: the role has none yet, or its transcript is gone."""
        return not transcript(SN.role_doc(SN.load(bundle), role)['session'])

    def files(self, bundle, repo='.'):
        """agents.json and role-settings.json, written once per run: a resumed session gets the same ones."""
        agents, settings = (os.path.join(bundle.root, n) for n in (AGENTS_JSON, ROLE_SETTINGS))
        if not os.path.exists(agents):
            atomic_write(agents, json_text(agent_definitions(repo, roles_of(bundle))))
        if not os.path.exists(settings):
            atomic_write(settings, json_text({'permissions': {'defaultMode': 'dontAsk', 'allow': list(TOOLS)}}))
        return os.path.abspath(agents), os.path.abspath(settings)

    def command(self, bundle, role, text, session, new, repo='.'):
        agents, settings = self.files(bundle, repo)
        with open(agents, encoding='utf-8') as fh:
            agent = json.load(fh)[f'remapster-{role}']
        if len(text.encode()) > MAX_ARG:
            text = (f'{text.splitlines()[0]}\nThis round\'s message is too long to send: read all of START.md in your '
                    'sandbox, it is that message.')
        window = ['--autocompact', str(AUTOCOMPACT[role])] if role in AUTOCOMPACT else []
        return ['claude', '-p', '--session-id' if new else '--resume', session, '--agents', agents, '--agent',
                f'remapster-{role}', '--settings', settings, '--effort', agent.get('effort') or EFFORT, *window,
                '--output-format', 'json', text]

    def launch(self, bundle, role, text, out, repo='.'):
        doc = SN.load(bundle)
        r = SN.role_doc(doc, role)
        new = self.is_new(bundle, role)
        if new:
            if r['session']:
                doc.setdefault('warnings', []).append({'at': SN.now(), 'what': f'the {role}\'s session {r["session"]} is '
                                                       'gone: a new one was started'})
            r.update(session=str(uuid.uuid4()), transcript=None)
        SN.save(bundle, doc)                      # the id, before there is a session
        e = SN.last_run(bundle, role)
        k, base = e['round'], os.path.abspath(os.path.join(bundle.root, SN.SESSIONS, SN.stem(role, e)))
        done = os.path.abspath(SN.done_path(bundle, role))
        os.makedirs(os.path.dirname(done), exist_ok=True)
        SN.clear_done(bundle, role)
        pid = base + '.pid'
        if os.path.exists(pid):
            os.remove(pid)
        cmd = shlex.join(self.command(bundle, role, text, r['session'], new, repo))
        ticket = f'[ $c = 0 ] && rm -f {shlex.quote(self.place.fh.name)}; ' if self.place else ''
        sh = (f'echo $$ $(cut -d" " -f22 /proc/$$/stat 2>/dev/null) > {shlex.quote(pid)}; '
              # stdin is the place's ticket: the shell alone holds it, and lets go before it says the session is done
              # one that ended well takes the ticket away; another leaves it for its retry (places.py)
              f'{cmd} < /dev/null > {shlex.quote(base + ".json")} 2> {shlex.quote(base + ".err")}; '
              f'c=$?; {ticket}echo $c > {shlex.quote(done + ".tmp")}; exec < /dev/null; mv {shlex.quote(done + ".tmp")} {shlex.quote(done)}')
        p = subprocess.Popen(['sh', '-c', sh], cwd=os.path.abspath(S.folder_of(bundle, role)), start_new_session=True,
                             stdin=self.place.fh if self.place else subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL)
        if self.place:
            self.place.owner(p.pid)
        self.leave_place()
        SN.update_run(bundle, role, launched=self.name, pid=p.pid, pid_start=_process(p.pid), account=L.account())
        out.append(f'launched: the {role}, round {k}, {"new session" if new else "session"} {r["session"]}; '
                   f'`mapgen wait {bundle.map}` goes on when it has finished')


class Fake(Session):
    """Canned outputs (the module's docstring): the whole loop with no agent."""
    name = 'fake'
    asked = {}                                    # how often each role was asked in this process (`fork`)

    def is_new(self, bundle, role):
        return False

    def launch(self, bundle, role, text, out, repo='.'):
        name_ = SN.stem(role, SN.last_run(bundle, role))
        src = os.path.join(SN.load(bundle).get('fake') or '', name_)
        reply, code, cells = 'nothing to change', 0, None
        for name in sorted(os.listdir(src)) if os.path.isdir(src) else []:
            with open(os.path.join(src, name), 'rb') as fh:
                data = fh.read()
            if name == 'reply.txt':
                reply = data.decode()
            elif name == 'exit':                  # one code per try: `1 0` crashes once
                codes = data.split()
                tried = len((SN.last_run(bundle, role) or {}).get('failed_launches', []))
                code = int(codes[min(tried, len(codes) - 1)])
            elif name == 'opened.txt':
                cells = data.decode().split()
            else:
                with open(os.path.join(S.folder_of(bundle, role), 'out', name), 'wb') as fh:
                    fh.write(data)
        doc = SN.load(bundle)
        r = SN.role_doc(doc, role)
        r['session'] = r['session'] or f'fake-{role}'
        SN.save(bundle, doc)
        if role == S.REVIEWER and cells != ['no-transcript']:
            self.open(bundle, cells)
        atomic_write(os.path.join(bundle.root, SN.SESSIONS, f'{name_}.json'), json_text(
            {'result': reply, 'is_error': bool(code), 'session_id': r['session'], 'num_turns': 1, 'duration_ms': 0,
             'duration_api_ms': 0, 'total_cost_usd': 0}))
        SN.update_run(bundle, role, launched=self.name)
        atomic_write(SN.done_path(bundle, role), f'{code}\n')
        out.append(f'launched: the {role}, round {SN.last_run(bundle, role)["round"]} (fake)')

    def fork(self, bundle, role, text, look=lambda: None):
        from .debrief import Bad
        src = os.path.join(SN.load(bundle).get('fake') or '', f'{role}-debrief')
        texts = {}
        for name in os.listdir(src) if os.path.isdir(src) else []:
            with open(os.path.join(src, name), encoding='utf-8') as fh:
                texts[name] = fh.read()
        self.asked[bundle.root, role] = n = self.asked.get((bundle.root, role), 0) + 1
        codes = texts.get('exit', '0').split()
        if codes[min(n, len(codes)) - 1] != '0':
            raise Bad(f'exit {codes[min(n, len(codes)) - 1]}: canned')
        return {'result': texts.get('answer.txt') or json.dumps({'summary': f'The {role} did as it was told.', 'issues': []})}

    def open(self, bundle, cells):
        """Write the transcript of a reviewer that read the pictures of `cells` (None: of every cell it needs); the word
        `compact` among them is a compaction of its context there."""
        from . import looked as L
        folder, at = os.path.abspath(S.folder_of(bundle, S.REVIEWER)), time.strftime('%Y-%m-%dT%H:%M:%S.500Z', time.gmtime())
        need = (SN.last_run(bundle, S.REVIEWER).get('cells_needed') or []) if cells is None else cells
        pics = L.blocks_with(folder, need) if cells is None else []
        pics = pics or [c if c == 'compact' else f'views/cells/{c}/map.webp' for c in need]
        os.makedirs(os.path.dirname(self.transcript(bundle, S.REVIEWER)), exist_ok=True)
        images = any(p != 'compact' for p in pics)
        with open(self.transcript(bundle, S.REVIEWER), 'a', encoding='utf-8') as fh:
            for i, p in enumerate(pics or ['START.md']):
                if p == 'compact':
                    fh.write(json.dumps({'type': 'system', 'subtype': 'compact_boundary', 'timestamp': at,
                                         'content': 'Conversation compacted'}) + '\n')
                    continue
                for kind, c in (('assistant', {'type': 'tool_use', 'id': f'{at}-{i}', 'name': 'Read',
                                               'input': {'file_path': os.path.join(folder, p)}}),
                                ('user', {'type': 'tool_result', 'tool_use_id': f'{at}-{i}', 'content': [
                                    {'type': 'image' if images else 'text'}]})):
                    fh.write(json.dumps({'type': kind, 'timestamp': at, 'cwd': folder, 'message': {'content': [c]}}) + '\n')

    def transcript(self, bundle, role):
        return os.path.join(bundle.root, SN.SESSIONS, f'fake-{role}.jsonl')


LAUNCHERS = {x.name: x for x in (ClaudeP, A.ByHand, Fake)}


def launcher_of(bundle, name=None, fake=None, repo='.'):
    """The run's launcher, kept in run.json: the one asked for, the run's own, or claude -p where there is one."""
    had = os.path.exists(SN.path(bundle))
    doc = SN.ensure(bundle, repo)
    name = name or ('fake' if fake else None) or (doc.get('launcher') if had and doc.get('launched_by_run') else None) or \
        (ClaudeP.name if os.name == 'posix' and shutil.which('claude') else A.ByHand.name)
    if name == Fake.name and not (fake or doc.get('fake')):
        raise SystemExit('--launcher fake needs --fake DIR')
    doc.update({'launcher': name, 'launched_by_run': True, **({'fake': os.path.abspath(fake)} if fake else {})})
    SN.save(bundle, doc)
    return LAUNCHERS[name]()


# ---- the run ------------------------------------------------------------------------------------------------------------

def data_due(bundle):
    """Whether setup comes first: a run folder no role has worked in, and no setup done for it yet."""
    doc = SN.load(bundle)
    return not (any(x['step'] in SN.SETUP and x.get('ok') for x in doc.get('steps', []))
                or any(x.get('runs') for x in doc.get('roles', {}).values())
                or any(os.path.isdir(S.folder_of(bundle, r)) for r in S.ORDER))


def run_setup(bundle, out, repo='.', heavy=contextlib.nullcontext):
    """Setup: the stages frame to brief, in a process of their own (its memory goes with it). While it runs, run.json's
    `setup` says at which part it is (cli.run_all)."""
    from . import zonefile, zonerun
    SN.set_state(bundle, 'setup', failed=None, setup={'at': 'geometry', 'since': SN.now(), 'start': SN.now()})
    zone, t0 = bundle.map.split('/')[0], time.time()
    try:
        if zonefile.several(zone, repo) and not os.path.exists(os.path.join(os.path.dirname(bundle.cache), 'geometry.json')):
            SN.put(bundle, setup={**SN.load(bundle)['setup'], 'at': 'cut'})
            out.append(zonerun.cut(zone, repo, heavy))          # `mapgen run 9/3` on a zone nobody has cut here
        with heavy():
            t0 = time.time()
            r = subprocess.run([sys.executable, '-c', 'import sys; from tools.gatherers.dat import Client; from tools.mapgen.cli '
                                'import run_all; run_all(sys.argv[1], Client(None), told=True)', bundle.map], cwd=repo,
                               capture_output=True, text=True, stdin=subprocess.DEVNULL)
        parts = (SN.load(bundle).get('setup') or {}).get('parts')
        SN.step(bundle, 'setup', t0, ok=r.returncode == 0, **({'parts': parts} if parts else {}))
        if r.returncode:
            raise A.Stop('setup failed:\n  ' + '\n  '.join(r.stderr.strip().splitlines()[-12:]))
    except A.Stop as e:
        if not os.path.exists(_stopped(bundle)):
            SN.put(bundle, failed=str(e))
        raise
    finally:
        SN.put(bundle, setup=None)
    out.append(f'setup: frame to brief in {time.time() - t0:.0f} s')


def run(bundle, repo='.', launcher=None, pin=True, done=None, by='runner', heavy=None, person=False, lean=False):
    """`mapgen run`: one step. Returns (exit code, [lines]). `person`: not a step of `wait`; a run that waits for a usage
    limit then goes on at once, whoever does its waiting. `lean` (a zone's maps): the step ends with advance.AGAIN after what
    fills its memory, so that the process that then waits for a place is a small one."""
    out, heavy = [], unless_stopped(bundle, heavy or contextlib.nullcontext)
    if person and any(x.get('usage') and x.get('root') == os.path.abspath(bundle.root) for x in PL.look(repo)[PL.WAITING]):
        atomic_write(os.path.join(bundle.root, HURRY), SN.now() + '\n')
        return 0, ['the run waited for a usage limit; it tries now']
    try:
        from . import debrief
        said = debrief.map_again(bundle)
        out += [said] if said else []
        with _flock(os.path.join(bundle.root, 'run.lock'), wait=False):
            SN.ensure(bundle, repo)
            go_on(bundle) if person else _not_stopped(bundle)       # a step never undoes a stop
            if data_due(bundle):
                try:
                    run_setup(bundle, out, repo, heavy)
                except A.Stop as e:
                    out.append(f'stop: {e}')
                    debrief.of_failed(bundle, out)
                    return e.code, out
                if lean:
                    return A.AGAIN, out
            launcher = launcher or launcher_of(bundle, repo=repo)
            flight = A.in_flight(bundle)
            e = flight and SN.last_run(bundle, flight[0]) or {}
            launcher.hurry = bool(person and e.get('limit') and not e.get('launched'))
            code, lines = A.advance(bundle, repo, launcher, by, pin, done, heavy, lean)
            out += lines
            if code not in (0, A.AGAIN):
                debrief.of_failed(bundle, out)
            return code, out
    except A.Stop as e:
        return e.code, out + [f'stop: {e}']


QUIET = 600                                 # seconds between `wait`'s lines on a session at work


def at_work(bundle, role):
    """One line on the session in flight: since when, and how long its transcript has not grown (no time limit: the
    owner decides)."""
    doc = SN.load(bundle)
    e, log = SN.last_run(bundle, role), transcript(SN.role_doc(doc, role)['session'])
    since = SN.began(e)
    quiet = f', quiet for {(time.time() - os.path.getmtime(log)) / 60:.0f} min' if log else ''
    return f'the {role}, round {e["round"]}: {(time.time() - since) / 60:.0f} min since agent-in{quiet}'


def working(bundle):
    """The role whose session, started by mg, is at work now, or None; the one in flight first. One that mg was stopped
    before it wrote down counts too."""
    flight = A.in_flight(bundle)
    for role in sorted(roles_of(bundle), key=lambda r: not flight or r != flight[0]):
        e = SN.last_run(bundle, role) or {}
        if e.get('end') or SN.is_done(bundle, role) or e.get('launched') == A.ByHand.name:
            continue
        if _process(e['pid']) == e.get('pid_start') if e.get('launched') and e.get('pid') else \
                not e.get('launched') and left_pid(bundle, role, e)[2]:
            return role
    return None


def wait(bundle, step, poll=POLL, say=print):
    """`mapgen wait`: `step()` (a `run`, returning its exit code) each time the role session in flight has ended, until
    the run ends or stops. Returns the last exit code."""
    if os.path.exists(_stopped(bundle)):          # of a stop before this `wait`: it goes on from there
        with _flock(os.path.join(bundle.root, 'run.lock')):
            go_on(bundle)
    while True:
        flight = A.in_flight(bundle)
        if flight:
            role, told = flight[0], time.time()
            seen = False
            while working(bundle) == role:
                seen = True
                time.sleep(poll)
                if time.time() - told > QUIET:
                    told = time.time()
                    say(at_work(bundle, role), flush=True)
            if seen:                              # it was alive until now: a dead one's time ends here (_failed)
                with contextlib.suppress(OSError):
                    os.utime(os.path.join(bundle.root, SN.SESSIONS, f'{SN.stem(role, SN.last_run(bundle, role))}.pid'))
        if os.path.exists(_stopped(bundle)):
            say(f'stop: the run was stopped on purpose; `mapgen run {bundle.map}` goes on', flush=True)
            return 1
        code = step()
        if code == A.AGAIN:
            continue
        if code or not A.in_flight(bundle):
            return code
        e = SN.last_run(bundle, A.in_flight(bundle)[0]) or {}
        if e.get('launched') == A.ByHand.name:    # the coordinator's to start
            return 0


# ---- the coordinator's and the PR's --------------------------------------------------------------------------------------

def decide(bundle, what, why, by):
    """`mapgen decide`: the coordinator's log for the owner. It reaches no role. On a run that has ended the PR's text is
    written again with it."""
    if not (what and what.strip() and why and why.strip() and by):
        raise SystemExit('decide <map> --what ... --why ... --by WHO')
    doc = SN.load(bundle)
    d = {'at': SN.now(), 'by': by, 'what': what.strip(), 'why': why.strip()}
    doc.setdefault('decisions', []).append(d)
    SN.save(bundle, doc)
    if doc.get('state') == 'ended':
        write_pr(bundle)
    return d


def note_agent(bundle, role, agent_id):
    """`mapgen run note`: the id of an agent the coordinator started itself."""
    doc = SN.load(bundle)
    SN.role_doc(doc, role)['agent_id'] = agent_id
    SN.save(bundle, doc)


COLUMNS = ('start', 'what', 'round', 'why', 'wall_s', 'session_s', 'api_s', 'turns', 'cost_usd')


def timing_rows(bundle):
    """One row per role run and per mg step, in the order they started: COLUMNS."""
    doc = SN.load(bundle)
    sec = lambda ms: '' if ms is None else round(ms / 1000, 1)
    rows = []
    for role, x in doc.get('roles', {}).items():
        for e, (api, usd) in zip(x.get('runs', []), SN.spent(x.get('runs', []))):
            for f in e.get('failed_launches', []):
                rows.append((f.get('start') or f['at'], f'{role} (cut off)', e['round'], ' '.join(f['why'].split())[:60],
                             f.get('wall_s', ''), '', sec(f.get('duration_api_ms')), '',
                             '' if f.get('cost_usd') is None else round(f['cost_usd'], 2)))
            for i, p in enumerate(e.get('parts') or [{**e, 'duration_api_ms': api, 'cost_usd': usd}]):
                began = p.get('start', '') if i else e.get('launched_at') or e.get('start', '')    # not agent-in's
                rows.append((began, role, e['round'] if not i else f'{e["round"]}, sent back',
                             e.get('why', '') if not i else 'cells', p.get('wall_s', ''), sec(p.get('duration_ms')),
                             sec(p.get('duration_api_ms')), p.get('num_turns') or '',
                             '' if p.get('cost_usd') is None else round(p['cost_usd'], 2)))
    rows += [(x['start'], 'mg ' + (SN.SETUP[0] if x['step'] in SN.SETUP else x['step']) + (f' ({x["role"]})' if x.get('role') else ''),
              '', '', x['s'], '', '', '', '' if x.get('cost_usd') is None else round(x['cost_usd'], 2)) for x in doc.get('steps', [])]
    return sorted(rows, key=lambda r: r[0])


def timings_md(bundle):
    """The run's time as markdown: per role and per mg step, and the reviews."""
    doc, rows = SN.load(bundle), timing_rows(bundle)
    num = lambda v: v if isinstance(v, (int, float)) else 0
    groups = {}
    for r in rows:
        g = groups.setdefault(r[1], [0, 0, 0, 0, 0])
        for i, v in enumerate((0 if isinstance(r[2], str) and r[2] else 1, r[4], r[6], r[7], r[8])):      # a part is no run
            g[i] += num(v)
    out = ['| What | Runs | Minutes | API minutes | Turns | Cost (USD) |', '|---|---|---|---|---|---|']
    order = sorted(groups, key=lambda k: (k.startswith('mg '), S.ORDER.index(k.split(' (')[0]) if k.split(' (')[0] in S.ORDER else 0, k))
    for k in order:
        n, wall, api, turns, cost = groups[k]
        out.append(f'| {k} | {n} | {wall / 60:.1f} | ' + (f'{api / 60:.1f} | {turns} | {cost:.2f} |' if not k.startswith('mg ')
                                                          else f' | | {f"{cost:.2f} " if cost else ""}|'))
    total = [sum(groups[k][i] for k in groups) for i in range(5)]
    out.append(f'| all | | {total[1] / 60:.1f} | {total[2] / 60:.1f} | {total[3]} | {total[4]:.2f} |')
    dead = [f for x in doc.get('roles', {}).values() for e in x.get('runs', []) for f in e.get('failed_launches', [])
            if f.get('cost_estimated')]
    known = [f['cost_usd'] for f in dead if f.get('cost_usd') is not None]
    unknown = [sum(f['usage'].values()) for f in dead if f.get('cost_usd') is None]
    if known:
        out += ['', f'${sum(known):.2f} of the cost is an estimate, for sessions that were cut off before claude gave a figure: '
                'the tokens in their transcripts at list prices.']
    if unknown:
        out += ['', f'Not in the cost: {sum(unknown):,} tokens of sessions that were cut off, at a price mg does not know.']
    p = P.totals(bundle.root)
    if p:
        out += ['', f'Progress notes, not in the table: {p["calls"]} model calls ({p["failed"]} failed), '
                f'{p["s"] / 60:.1f} min beside the roles, ${p["cost_usd"]:.3f}.']
    if doc.get('rounds'):
        out += ['', '| Loop | Review | Cells looked at | Open for the roles after it | Sent back from | Cells s | Compose s |',
                '|---|---|---|---|---|---|---|']
        for x in doc['rounds']:
            c = ', '.join(f'{v} {s}' for s, v in x['review']['counts'].items() if v) or 'none'
            seen = x.get('cells')
            seen = f'{seen["opened"]} of {seen["needed"]}' + (', sent back for the rest' if seen['sent_back'] else '') \
                if seen else ''
            out.append(f'| {x.get("loop", 1)} | {x["n"]}{" (sent again)" if x.get("sends", 1) > 1 else ""} | {seen} | {c} | '
                       f'{(x.get("route") or {}).get("first", "")} | {x.get("cells_s", "")} | {x.get("compose_s", "")} |')
        first = min(x.get('loop', 1) for x in doc['rounds'])
        if first > 1:
            out += ['', f'This run begins with loop {first}. ' + ('Loop 1 was the earlier run.' if first == 2 else
                                                                  f'Loops 1 to {first - 1} were the earlier runs.')]
    return '\n'.join(out) + '\n'


def write_timings(bundle):
    """timings.tsv and pr/timings.md in the run folder. Returns their paths."""
    tsv, md = os.path.join(bundle.root, 'timings.tsv'), os.path.join(bundle.root, 'pr', 'timings.md')
    os.makedirs(os.path.dirname(md), exist_ok=True)
    atomic_write(tsv, ''.join('\t'.join(str(v) for v in r) + '\n' for r in [COLUMNS, *timing_rows(bundle)]))
    atomic_write(md, timings_md(bundle))
    return tsv, md


def tracing_md(bundle):
    """The pull request's section on the trim's wall-tracing settings: nothing when every layer has the defaults."""
    from .extract import TRIM
    from .geolines import settings as TS
    path = os.path.join(bundle.zone, TRIM)
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8') as fh:
        got = TS.trim_changes(json.load(fh))
    return ['', '### Wall tracing settings', '', *(f'- {k}: {TS.text(v)} (the rest as the defaults)'
                                                  for k, v in got.items())] if got else []


def write_pr(bundle):
    """pr/body.md: what the map's pull request says of the run (B.4): how it ended, the findings, what the coordinator
    let through or decided, the times and the session ids. Returns its path."""
    from . import findings as F
    doc = SN.load(bundle)
    write_timings(bundle)
    out = [f'The run ended: {(doc.get("end") or {}).get("how", "not yet")}.', '', F.render_pr(F.load(bundle)).rstrip()]
    acc = R.accepted_md(bundle)
    if acc:
        out += ['', '### Failures let through', '', *acc]
    if R.raised_md(bundle):
        out += ['', '### More extra runs', '', *R.raised_md(bundle)]
    told = [(r, e) for r in N.ROLES for e in N.handoff(bundle, r) if N.OWNER in e.get('for', [])]
    if told:
        out += ['', '### From the roles, for the owner', ''] + [f'- {r}, {e["id"]}: {e["text"]}' for r, e in told]
    if doc.get('decisions'):
        out += ['', '### Decisions', ''] + [f'- {d["by"]}, {d["at"]}: {d["what"]} ({d["why"]})' for d in doc['decisions']]
    out += tracing_md(bundle)
    out += ['', '### Time', '', timings_md(bundle).rstrip(), '', '### Sessions', '']
    out += [f'- {role}: {x.get("session") or x.get("agent_id") or "not recorded"}, {len(x["runs"])} runs'
            for role, x in sorted(doc.get('roles', {}).items(), key=lambda kv: S.ORDER.index(kv[0]))]
    out += [f'- {w["at"]}: {w["what"]}' for w in doc.get('warnings', [])]
    path = os.path.join(bundle.root, 'pr', 'body.md')
    atomic_write(path, '\n'.join(out) + '\n')
    return path
