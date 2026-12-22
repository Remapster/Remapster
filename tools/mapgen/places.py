"""The places for role agents on this PC: at most `maxAgents` (config.py) sessions of all runs in all workspaces at once
(Akaden, 2026-12-21; SPEC 29). Our own code.

Each session, and each `mapgen run` that waits to start one, has a ticket: a file in one folder per machine (`agentPlaces`
in local.settings.json, default /tmp/remapster-agents) that its owner holds an flock on. A ticket whose lock is free is
of a dead owner and counts for nothing, so a run or session that crashed or was killed gives its place back by itself.
The waiting run holds its own; when it starts the session, the session's shell takes the lock over (run.ClaudeP.launch)
and has it until the session ends. A session that ends well removes its ticket. Of one that crashed the ticket stays, and
keeps the place for that run's retry for GRACE seconds: longer than `mapgen wait` takes to start it, and not for ever when
nobody does. Tickets are read and written under one short lock, the folder's `lock`.

The tickets of retries come before all others, in the order of the crashes; those of the debrief's copies (debrief.py) after
all others.

A run may start when fewer sessions than its own limit are at work, in the order of the tickets. Workspaces may have
different limits: each counts all sessions and keeps to its own, and one held back only by its own lower limit holds up
nobody behind it. A run whose account is at a usage limit (limits.py) waits with its ticket and holds up nobody either;
after the reset the tickets go in their order.
"""
import contextlib
import json
import os
import time

from . import config as C
from . import limits as L

FOLDER = '/tmp/remapster-agents'
POLL = 1.0                                  # seconds between two looks for a place
GRACE = 30.0                                # seconds a crashed session's place is kept for its retry
WORKING, WAITING, KEPT = 'working', 'waiting', 'kept'


def folder(repo='.'):
    return os.path.expanduser(C.local(repo, 'agentPlaces', FOLDER))


@contextlib.contextmanager
def _mutex(top):
    import fcntl
    os.makedirs(top, exist_ok=True)
    with open(os.path.join(top, 'lock'), 'a') as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        yield


def _scan(top):
    """The live tickets in their order, those of dead owners removed. Under _mutex."""
    import fcntl
    out = []
    for name in sorted(os.listdir(top)):
        if not name.endswith('.json'):
            continue
        path = os.path.join(top, name)
        with contextlib.suppress(FileNotFoundError), open(path, 'r+', encoding='utf-8') as fh:      # just ended well
            try:
                x = json.load(fh)
            except ValueError:
                x = {}
            try:
                fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                out.append({'state': WORKING, **x, 'name': name})       # one that does not read still has its owner
                continue
            x.setdefault('ended', time.time_ns())
            if x.get('session') and time.time_ns() - x['ended'] < GRACE * 1e9:
                fh.seek(0)
                fh.truncate()
                fh.write(json.dumps(x))
                out.append({**x, 'state': KEPT, 'name': _name(x['ended'], True), 'file': path})
            else:
                os.remove(path)
    return out


def _name(ns, first=False, last=False):
    return f'{0 if first else 2 if last else 1}-{ns:020d}'


def let_go(repo, root):
    """Give up the place kept for the run's crashed session: nobody retries it now."""
    top = folder(repo)
    if os.path.isdir(top):
        with _mutex(top):
            _drop(top, root)


def _drop(top, root):
    """When the crashed session of the run ended, its kept ticket removed; None without one. Under _mutex."""
    for x in _scan(top):
        if x['state'] == KEPT and x.get('root') == root:
            os.remove(x['file'])
            return x['ended']
    return None


def limit_hit(repo, who, hit):
    """Note the usage limit `hit` (limits.found) of the account for every run of the machine. Returns its entry."""
    top = folder(repo)
    with _mutex(top):
        entries, x = L.add(L.load(top), who, hit)
        L.save(top, entries)
    return x


def limit_over(repo, who, model, since):
    """A session of the account that started at `since` completed."""
    top = folder(repo)
    if os.path.exists(os.path.join(top, L.FILE)):
        with _mutex(top):
            L.save(top, L.without(L.load(top), who, model, since))


def limited(repo='.', who=None, model=None):
    """The entry of the usage limit that holds up the account (and model) now, or None."""
    return L.active(L.load(folder(repo)), who or L.account(), model)


def look(repo='.'):
    """{working: [ticket], waiting: [ticket, the next first]} of the machine now."""
    try:
        import fcntl                              # noqa: F401
    except ImportError:                           # Windows: mg starts no session there
        return {WORKING: [], WAITING: []}
    top = folder(repo)
    found = []
    if os.path.isdir(top):
        with _mutex(top):
            found = _scan(top)
    return {k: [x for x in found if x['state'] == k] for k in (WORKING, WAITING)}


class Place:
    """A ticket of this process. `fh` is its open file: whoever has a copy of it holds the ticket."""
    def __init__(self, top, about, first=None, queued=None, last=False):
        import fcntl
        self.top, self.about = top, about
        with _mutex(top):
            ended = _drop(top, about.get('root')) if first else None
            self.name = f'{_name(ended or first or queued or time.time_ns(), bool(first), last)}-{os.getpid()}.json'
            self.fh = open(os.path.join(top, self.name), 'w+', encoding='utf-8')
            fcntl.flock(self.fh, fcntl.LOCK_EX)
            self._put(state=WAITING, since=time.time(), pid=os.getpid())

    def _put(self, **now):
        self.about.update(now)
        self.fh.seek(0)
        self.fh.truncate()
        self.fh.write(json.dumps(self.about))
        self.fh.flush()

    def turn(self, limit, hurry=False):
        """Take the place if it is this ticket's turn. Returns (whether it did, sessions at work, runs ahead, the usage limit
        that holds it up or None). `hurry`: a person wants it to try in spite of one."""
        with _mutex(self.top):
            found, known, now = _scan(self.top), L.load(self.top), self.about
            held = lambda x: None if x.get('hurry') else L.active(known, x.get('account'), x.get('model'))
            if 'account' in now:
                now['account'] = L.account()      # another login since the last look
            now['hurry'] = hurry
            usage = held(now)
            n = sum(x['state'] == WORKING for x in found)
            ahead = [x for x in found if x['name'] < self.name and (
                x['state'] == KEPT or x['state'] == WAITING and x.get('limit', limit) > min(n, limit - 1) and not held(x))]
            # (not those that only a limit of their own holds back)
            tries = L.untried(known, now.get('account'), now.get('model'))        # one tries whether it is over: the first
            go = not usage and n + len(ahead) < limit and (hurry or not tries or not any(
                x['state'] == WAITING and x.get('account') == now['account'] for x in ahead))
            if go and known:
                L.save(self.top, L.probed(known, now.get('account'), now.get('model')))
            self._put(limit=limit, usage=usage and L.text(usage), **({'state': WORKING, 'since': time.time()} if go else {}))
            return go, n, len(ahead), usage

    def owner(self, pid):
        """The session's process has the ticket now."""
        with _mutex(self.top):
            self._put(pid=pid, session=True)

    def close(self):
        """Let go of this process's copy of the ticket."""
        self.fh.close()


def take(repo, about, waits=lambda n, limit, ahead: None, first=None, look=lambda: None, usage=lambda x: None,
         hurry=lambda: False, queued=None, last=False):
    """A Place for a session, once it is its turn; None where there are no locks (Windows). `about`: what the ticket says
    ({map, role, round, root, repo}, and account and model where a usage limit counts). `first`: for a retry, when its session crashed (time_ns); it goes before all who wait.
    `queued`: its place in the line (time_ns) when that is not now: a zone's maps are in line since their run began.
    `last`: behind every role agent, also those that come later (the debrief's copies).
    `waits` is called when it begins to wait for a place, `usage` with the entry when it begins to wait for a usage limit,
    and `look` before every look: what it raises ends the wait. `hurry()`: try in spite of a usage limit. `maxAgents` is
    read again at every look: a change of it holds at once."""
    try:
        import fcntl                              # noqa: F401
    except ImportError:
        return None
    limit, told = C.value(repo, 'maxAgents'), None
    look()
    place = Place(folder(repo), dict(about), first, queued, last)
    try:
        while True:
            look()
            go, n, ahead, x = place.turn(limit, hurry())
            if go:
                return place
            why = ('usage', x['until']) if x else 'place'
            if why != told:
                usage(x) if x else waits(n, limit, ahead)
                told = why
            time.sleep(POLL)
            with contextlib.suppress(C.Bad):      # a file being edited: the limit it had
                limit = C.value(repo, 'maxAgents')
    except BaseException:
        place.close()
        raise
