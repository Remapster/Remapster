"""The places for role agents on this PC: at most `maxAgents` (config.py) sessions of all runs in all workspaces at once
(Akaden, 2026-12-21; SPEC 29). Our own code.

Each session, and each `mapgen run` that waits to start one, has a ticket: a file in one folder per machine (`agentPlaces`
in local.settings.json, default /tmp/remapster-agents) that its owner holds an flock on. A ticket whose lock is free is
of a dead owner and counts for nothing, so a run or session that crashed or was killed gives its place back by itself.
The waiting run holds its own; when it starts the session, the session's shell takes the lock over (run.ClaudeP.launch)
and has it until the session ends. Tickets are read and written under one short lock, the folder's `lock`.

A run may start when fewer sessions than its own limit are at work, in the order of the tickets. Workspaces may have
different limits: each counts all sessions and keeps to its own, and one held back only by its own lower limit holds up
nobody behind it.
"""
import contextlib
import json
import os
import time

from . import config as C

FOLDER = '/tmp/remapster-agents'
POLL = 1.0                                  # seconds between two looks for a place
WORKING, WAITING = 'working', 'waiting'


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
        with open(path, 'r+', encoding='utf-8') as fh:
            try:
                fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                try:
                    x = json.load(fh)
                except ValueError:
                    x = {}
                out.append({'state': WORKING, **x, 'name': name})       # one that does not read still has its owner
            else:
                os.remove(path)
    return out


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
    def __init__(self, top, about):
        import fcntl
        self.top, self.about = top, about
        with _mutex(top):
            self.name = f'{time.time_ns():020d}-{os.getpid()}.json'
            self.fh = open(os.path.join(top, self.name), 'w+', encoding='utf-8')
            fcntl.flock(self.fh, fcntl.LOCK_EX)
            self._put(state=WAITING, since=time.time(), pid=os.getpid())

    def _put(self, **now):
        self.about.update(now)
        self.fh.seek(0)
        self.fh.truncate()
        self.fh.write(json.dumps(self.about))
        self.fh.flush()

    def turn(self, limit):
        """Take the place if it is this ticket's turn. Returns (whether it did, sessions at work, runs ahead)."""
        with _mutex(self.top):
            found = _scan(self.top)
            n = sum(x['state'] == WORKING for x in found)
            ahead = sum(x['state'] == WAITING and x['name'] < self.name and x.get('limit', limit) > min(n, limit - 1)
                        for x in found)          # not those that only a lower limit of their own holds back
            go = n + ahead < limit
            if go or self.about.get('limit') != limit:
                self._put(limit=limit, **({'state': WORKING, 'since': time.time()} if go else {}))
            return go, n, ahead

    def owner(self, pid):
        """The session's process has the ticket now."""
        with _mutex(self.top):
            self._put(pid=pid)

    def close(self):
        """Let go of this process's copy of the ticket."""
        self.fh.close()


def take(repo, about, waits=lambda n, limit, ahead: None):
    """A Place for a session, once it is its turn; None where there are no locks (Windows). `about`: what the ticket says
    ({map, role, round, root, repo}). `waits` is called once if there is none free. The limit is read again at every
    look: a change of it holds at once."""
    try:
        import fcntl                              # noqa: F401
    except ImportError:
        return None
    limit, told = C.value(repo, 'maxAgents'), False
    place = Place(folder(repo), dict(about))
    try:
        while True:
            go, n, ahead = place.turn(limit)
            if go:
                return place
            if not told:
                waits(n, limit, ahead)
                told = True
            time.sleep(POLL)
            with contextlib.suppress(C.Bad):      # a file being edited: the limit it had
                limit = C.value(repo, 'maxAgents')
    except BaseException:
        place.close()
        raise
