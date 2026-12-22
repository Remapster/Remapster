"""`mapgen ui`: a page that shows what the map pipeline's runs are doing (run.py), as a board: the completed maps, the
maps at work, one row each with its setup, the four roles and its debrief (their times and revisions, the step the setup
is at, the sessions that answered the debrief, the status of the role at work), and the queue for places (places.py), in
its order; a zone run's zone review (zonerun.py) is one more entry, with the zone's cut, the zone reviewer alone and the
zone's debrief, behind the zone's maps in the queue until they are done. Below it the map picked: the SVG its role is editing, live, with each change marked,
every version of it to replay, the pictures the roles made, the findings; and the archived runs. View only. Our own
code.

**One server per machine.** The first `mapgen run` or `mapgen wait` starts it in the background when it is not up;
`mapgen ui` starts it by hand and prints its URL. While it serves it holds `uiLock` (local.settings.json, default
/tmp/remapster-ui.lock), whose text is its URL. It stops IDLE seconds after no run is at work (a role session running, or
a `mapgen run` holding its run.lock), counted from its start. Each checkout that starts it or finds it up adds itself to
the list beside the lock (`.repos`), so the runs of every work root on the machine show. It binds to `uiBind` (default
127.0.0.1) and port `uiPort` (default 8790, any free one when that is taken).

**What it reads.** Where SPEC.md section 33 says the state is. Run folders (run.json, the sandboxes' out/, views/ and preview/, history.jsonl, progress.jsonl,
sessions/), the map's cache (texture maps, the traced walls.svg), the map's zones/ folder in the checkout run.json names
(findings.json, status files, height maps, map.svg), the zone's zone.json; of a zone run its folder runs/<zone>/zone/
(zone-run.json, the zone reviewer's run.json, log and sessions/) and zones/<zone>/review.json; and the tickets of the places folder
(places.look, which also clears the tickets of dead owners, as every look does).

**What it writes.** <run>/history.jsonl (History): every EVERY seconds it looks at the SVGs of each run that has not
ended (slot_files: the traced walls, the cartographer's drawing.svg, the decorator's drawing.svg and decor.svg, the
composed map.svg) and keeps each new version, so the page can replay them; it goes with the run when it is archived.
And an archived run, extracted back into runs/ by its button (refused while that map has a run).

**What it never serves.** Anything outside those folders (a link out of them included), anything under the addon's img/maps
or assets/examples, an art.* file (the cache's ref/art.png), a ref/ folder, a path with `..`, and file types other than
TYPES. Agents in their sandboxes can reach localhost too: the page strips scripts and event attributes from the SVGs it draws.
"""
import base64
import contextlib
import difflib
import functools
import hashlib
import http.server
import io
import json
import logging
import lzma
import os
import re
import shutil
import socket
import subprocess
import sys
import tarfile
import threading
import time
import urllib.parse

from . import advance as A
from . import archive as AR
from . import config as C
from . import findings as F
from . import places as PL
from . import progress as P
from . import review as RV
from . import run as U
from . import sandbox as S
from . import session as SN
from . import zonefile
from . import zonereview as ZV
from . import zonerun as ZR
from .bundle import Bundle, local_settings, map_parts, work_root, zone_dir

log = logging.getLogger('mapgen.ui')

LOCK, BIND, PORT = '/tmp/remapster-ui.lock', '127.0.0.1', 8790
IDLE = 15 * 60                              # seconds with no run at work before the server stops
WAITS = ('lock wait', 'agent wait', 'limit wait')         # the steps of run.json that are waits
WATCH = 30                                  # seconds between two looks for a run at work
DEBRIEF = 'debrief'                         # the phase after the reviews: run.json's state, step and `debrief`
PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ui.html')
TYPES = {'.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.json': 'application/json',
         '.md': 'text/plain; charset=utf-8', '.txt': 'text/plain; charset=utf-8'}
EVERY = 2                                   # seconds between two looks at the map's SVGs (record_runs)
HISTORY = 'history.jsonl'                   # in the run folder: the versions of the map's SVGs (History)
KEY = 20                                    # a full text at least every KEY versions of a slot, else line edits
LZMA = [{'id': lzma.FILTER_LZMA2, 'preset': 6}]
VIEW = {'surveyor': ('walls',), 'cartographer': ('drawing',), 'decorator': ('decor-drawing', 'decor')}  # else map
GALLERY = 48                                # pictures shown, the newest
PICTURES = ('.png', '.webp')
CAMERA = 96                                 # px around a camera view's place, the box the map zooms to
NEVER = re.compile(r'(^|/)(img/maps|assets/examples|ref)(/|$)|(^|/)art\.[^/]*$', re.I)
HEADER = 'X-Remapster'                      # a POST needs it: a page of another site cannot send it without asking
ZONE_KEY = re.compile(r'(\d+)/' + ZR.FOLDER)   # the page's key of a zone run's zone review: its folder runs/<zone>/zone/
AT_WORK = ('cut', 'maps', 'review', 'debrief')   # the states of a zone run that has not ended


# ---- the guard ----------------------------------------------------------------------------------------------------------

def blocked(rel):
    """Whether a path (/ separators) may never be served or extracted: empty, absolute, with `.` or `..` or an empty
    part, under img/maps, assets/examples or a ref/ folder, or an art.* file."""
    parts = rel.split('/')
    return not rel or rel.startswith('/') or '\\' in rel or any(p in ('', '.', '..') for p in parts) or \
        bool(NEVER.search(rel))


def resolve(base, rel):
    """The file `rel` under the folder `base`, or None: blocked, not of a type served, missing, or a link out of `base`
    or into what is blocked."""
    if blocked(rel) or os.path.splitext(rel)[1].lower() not in TYPES:
        return None
    top = os.path.realpath(base)
    p = os.path.realpath(os.path.join(top, *rel.split('/')))
    if not p.startswith(top + os.sep) or blocked(os.path.relpath(p, top).replace(os.sep, '/')) or \
            NEVER.search(p.replace(os.sep, '/')) or not os.path.isfile(p):
        return None
    return p


# ---- the server's lock and its list of checkouts --------------------------------------------------------------------------

def paths(repo='.'):
    """(lock, list of checkouts, log) of the machine's server."""
    lock = os.path.expanduser(local_settings(repo).get('uiLock') or LOCK)
    stem = os.path.splitext(lock)[0]
    return lock, stem + '.repos', stem + '.log'


def register(repo='.', listed=None):
    """Add the checkout to the server's list (or the list `listed`), once."""
    listed = listed or paths(repo)[1]
    me = os.path.abspath(repo)
    if me not in checkouts(listed):
        with open(listed, 'a', encoding='utf-8') as fh:
            fh.write(me + '\n')


def checkouts(listed):
    try:
        with open(listed, encoding='utf-8') as fh:
            return [x.strip() for x in fh if x.strip()]
    except OSError:
        return []


def url(lock):
    """The URL of the server holding `lock`, or None when none does."""
    try:
        import fcntl
        with open(lock, 'a+', encoding='utf-8') as fh:
            try:
                fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                fh.seek(0)
                return fh.read().strip() or None
            fcntl.flock(fh, fcntl.LOCK_UN)
            return None
    except (ImportError, OSError):
        return None


def ensure(repo='.', wait=10.0):
    """The server's URL, started in the background when it is not up, with this checkout on its list. Returns (URL or
    None, whether it was started). Linux and macOS only: on Windows, `mapgen ui --serve` serves in the foreground."""
    if os.name != 'posix':
        return None, False
    lock, _, logfile = paths(repo)
    register(repo)
    got = url(lock)
    if got:
        return got, False
    with open(logfile, 'a', encoding='utf-8') as fh:
        subprocess.Popen([sys.executable, '-m', 'tools.mapgen', 'ui', '--serve'], cwd=os.path.abspath(repo),
                         start_new_session=True, stdin=subprocess.DEVNULL, stdout=fh, stderr=fh)
    t0 = time.time()
    while time.time() - t0 < wait:
        got = url(lock)
        if got:
            return got, True
        time.sleep(0.1)
    return None, True


# ---- what the page shows ------------------------------------------------------------------------------------------------

def roots(listed):
    """{id: (work root, checkout)} of the listed checkouts that are still there, one per work root, in the list's
    order. The id, a hash of the work root's path, names it in the page's links: it holds while checkouts come and go."""
    out = {}
    for repo in checkouts(listed):
        if not os.path.isdir(repo):
            continue
        work = os.path.realpath(work_root(repo))
        out.setdefault(hashlib.sha1(work.encode()).hexdigest()[:8], (work, repo))
    return out


def checkout_of(listed, w):
    """The checkout of the work root whose id is `w`."""
    found = roots(listed).get(w)
    if not found:
        raise LookupError(f'no work root {w!r}: its checkout is gone')
    return found[1]


def lock_held(path):
    """Whether some process holds a lock on `path`, read from /proc/locks so as never to take it (a `mapgen run` that
    found it taken would stop); False where there is no /proc/locks."""
    try:
        st = os.stat(path)
        with open('/proc/locks', encoding='utf-8') as fh:
            text = fh.read()
    except OSError:
        return False
    want = (os.major(st.st_dev), os.minor(st.st_dev), st.st_ino)
    for line in text.splitlines():
        if '->' in line:                          # a process waiting for it
            continue
        m = re.search(r'\s([0-9a-f]+):([0-9a-f]+):(\d+)\s', line)
        if m and (int(m[1], 16), int(m[2], 16), int(m[3])) == want:
            return True
    return False


def session_of(b):
    """The role whose session is at work now, or None."""
    try:
        return U.working(b)
    except (OSError, ValueError, KeyError, TypeError):
        return None


def at_work(b):
    """Whether the run is at work: a role session of it runs, or a `mapgen run` holds its lock."""
    return session_of(b) is not None or lock_held(os.path.join(b.root, 'run.lock'))


def _load(b):
    try:
        return SN.load(b) if os.path.exists(SN.path(b)) else None
    except (OSError, ValueError):
        return None


def _t(stamp):
    try:
        return time.mktime(time.strptime(stamp, '%Y-%m-%dT%H:%M:%S'))
    except (TypeError, ValueError):
        return None


def _runs(doc, role):
    return doc.get('roles', {}).get(role, {}).get('runs') or []


def current(b, doc):
    """(role or 'setup' or None, round, when it began in seconds) of what the run is in now."""
    flight = A.in_flight(b)
    if flight:
        runs = _runs(doc, flight[0]) or [{}]
        return flight[0], runs[-1].get('round'), SN.began(runs[-1]) if runs[-1].get('start') else flight[1]
    if doc.get('state') in SN.SETUP:
        at = (doc.get('setup') or {}).get('start')
        return SN.SETUP[0], None, SN.began({'start': at}) if at else os.path.getmtime(SN.path(b))     # set when it began
    return None, None, None


def setup_phase(doc, live_at=None, now=None):
    """The setup's card on the board: {live, s, at, parts, ok}, or None before it. `live_at`: run.json's `setup` while
    it runs (`at` the step); once over, its steps' time (an older run's 'data')."""
    now = now or time.time()
    if live_at:
        return {'live': True, 's': now - (_t(live_at.get('start')) or now), 'at': live_at.get('at'), 'parts': None,
                'ok': None}
    done = [x for x in doc.get('steps', []) if x.get('step') in SN.SETUP]
    if not done:
        return None
    return {'live': False, 's': sum(x.get('s') or 0 for x in done), 'at': None, 'parts': done[-1].get('parts'),
            'ok': done[-1].get('ok')}


def debrief_phase(d, steps, live, waiting=0, now=None):
    """The debrief's card on the board: {live, state, s, asked, answered, waiting, part, sessions, from_notes, cost,
    error}, or None when there is none. `d`: run.json's `debrief` (`asked` and `answered` as the answers come, `error`
    when it broke); `steps`: its debrief steps, one per part; `live`: whether it runs now; `waiting`: its copies that wait
    for a place. Its time is the steps', else from its start to its end (or to now while live). A finished map of a zone
    run that failed is `due` again after its debrief, with its part's time: the zone run's next debrief is the next part."""
    d = d or {}
    if not d and not steps:
        return None
    now = now or time.time()
    s = (now - (_t(d.get('start')) or now) if live else sum(x.get('s') or 0 for x in steps) if steps else
         _t(d.get('end')) - _t(d.get('start')) if _t(d.get('end')) and _t(d.get('start')) else None)
    add = lambda k: sum(x[k] for x in steps if x.get(k) is not None) if any(x.get(k) is not None for x in steps) else None
    return {'live': live, 'state': d.get('state') or 'done', 's': s, 'asked': d.get('asked'), 'answered': d.get('answered'),
            'waiting': waiting, 'part': d.get('part') or (steps[-1].get('part') if steps else None), 'sessions': add('sessions'),
            'from_notes': add('from_notes'), 'cost': add('cost_usd'), 'error': d.get('error')}


def phases(doc, working, waiting=0):
    """The setup's and the debrief's cards of a map's run. They run only while mg holds the run (`working`): a zone run's
    debrief holds the zone's run and a map's only for moments, so on the map's own row its card fills once it is over,
    and the zone's row shows it at work. `waiting`: the debrief's copies of it that wait for a place."""
    d = doc.get('debrief') or {}
    return {'setup': setup_phase(doc, working and doc.get('state') in SN.SETUP and doc.get('setup')),
            'debrief': debrief_phase(d, [x for x in doc.get('steps', []) if x.get('step') == DEBRIEF],
                                     working and d.get('state') == 'running', waiting)}


def copies_waiting(at, root):
    """How many of the debrief's copies of the run folders in `root` (a run, or a zone's runs/<zone>/) wait for a place:
    their tickets have `debrief` and the root <run>/debrief."""
    top = os.path.abspath(root) + os.sep
    return sum(1 for x in at['waiting'] if x.get('debrief') and (x.get('root') or '').startswith(top))


def places(repo, seen=None):
    """PL.look of the checkout's places folder; `seen` keeps them for one look at every run, one per folder."""
    seen = {} if seen is None else seen
    top = PL.folder(repo)
    if top not in seen:
        try:
            seen[top] = PL.look(repo)
        except (OSError, ValueError):
            seen[top] = {'working': [], 'waiting': []}
    return seen[top]


def ticket_of(b, at):
    """The run's ticket among those waiting for a place (`at`: places'), or None."""
    return next((x for x in at['waiting'] if x.get('root') == os.path.abspath(b.root)), None)


def waiting_for(b, at=None):
    """{since, working, limit, usage} of the run when it waits for a place for its next session, or for a usage limit
    (`usage`: which and until when, in words); else None. `at`: the places now, else read."""
    if at is None:
        try:
            at = PL.look(b.repo)
        except (OSError, ValueError):
            return None
    x = ticket_of(b, at)
    return x and {'since': x.get('since'), 'working': len(at['working']), 'limit': x.get('limit'), 'usage': x.get('usage')}


def changed(b):
    """When the run last changed: its run.json, log and sessions/ (a session that ended or crashed leaves a file there)."""
    sessions = os.path.join(b.root, SN.SESSIONS)
    found = [os.path.join(b.root, 'log.txt'), SN.path(b)]
    with contextlib.suppress(OSError):
        found += [os.path.join(sessions, n) for n in os.listdir(sessions)]
    times = []
    for p in found:
        with contextlib.suppress(OSError):
            times.append(os.path.getmtime(p))
    return max(times, default=os.path.getmtime(b.root))


def queued(b, doc, role, ticket, zone):
    """Where a run that is between two sessions is in the machine's queue: {role, order, rev, retry, until, usage}.
    `role`: the one it waits for; the ticket's, else the role in flight that has not finished (a retry, a usage limit),
    else the phase the run is in ('setup', 'debrief'), else 'setup' when it has not run yet, else the one mg gets ready
    next. Neither phase takes a place. `order` sorts the queue as places.py does: the tickets' names, a retry or a run cut
    off by a usage limit first (0-), then first come, first served (1-); a run with no ticket yet (mg composing, cutting
    cells, or setup) comes after them all (2-), as its ticket will. `rev`, `retry` ({n, of}), `until` (when a
    usage limit ends) and `usage` (it in words) are None where nothing says. A zone's map not in line yet has its place
    from the start of the zone run (`queued` in run.json), as its first ticket will."""
    pending = role in S.ORDER and not SN.is_done(b, role)
    if ticket and ticket.get('role') in S.ORDER:
        waits = ticket['role']
    elif pending or role == SN.SETUP[0]:
        waits = role
    elif doc.get('state') == DEBRIEF:
        waits = DEBRIEF
    elif U.data_due(b):
        waits = 'setup'
    else:                                         # after the role in flight, which has finished, or the last to start
        last = role if role in S.ORDER else max(((SN.began(e), r) for r in S.ORDER for e in _runs(doc, r)
                                                 if e.get('start')), default=(0, None))[1]
        waits = following(last, findings_json(zone))
    e = (_runs(doc, waits) or [{}])[-1] if ticket or pending else {}
    later = f'1-{doc["queued"]:020d}' if doc.get('queued') else f'2-{changed(b) * 1e9:020.0f}'
    return in_line(waits, e, ticket, later)


def in_line(waits, e, ticket, later):
    """queued's dict for the role `waits`, `e` its last run (when in flight), `later` the order without a ticket."""
    retry, limit = e.get('retry') or {}, e.get('limit') or {}
    first = limit.get('ns') or retry.get('ns')
    order = ticket['name'] if ticket else f'0-{first:020d}' if first else later
    until = limit.get('until')
    return {'role': waits, 'order': order, 'rev': _rev((ticket or e).get('round')),
            'retry': {'n': retry['n'], 'of': retry.get('of')} if retry.get('n') else None,
            'until': until if until and until > time.time() else None, 'usage': (ticket or {}).get('usage')}


GRACE = 20                                  # seconds a run that is neither at work nor ended stays in the queue after its
                                            # last change: `mg wait` takes a second to see that a session ended


def lane(doc, session, working, since_change, lined=False, phase=False):
    """Where the board shows a run: 'work' (a role session runs, or its setup or debrief: `phase`), 'queue' (mg is at it
    between two sessions, or was a moment ago, or the zone run at work has it in line: `lined`), 'done' (it ended; a
    zone's map once its reviews are over, its debrief the zone's) or 'idle' (stopped, or no run.json)."""
    if doc is None:
        return 'idle'
    if session or phase:
        return 'work'
    if doc.get('state') == 'ended':
        return 'done'
    return 'queue' if working or lined or since_change < GRACE else 'idle'


def zone_doc(repo, zone, seen=None):
    """The zone's zone.json, or {}; `seen` keeps them for one look at every run."""
    seen = {} if seen is None else seen
    if (repo, zone) not in seen:
        try:
            seen[repo, zone] = zonefile.load(zone, repo) or {}
        except (OSError, ValueError):
            seen[repo, zone] = {}
    return seen[repo, zone]


def lined(b, seen=None):
    """Whether the zone run of the map's zone is at work and has the map waiting or running (zone-run.json)."""
    seen = {} if seen is None else seen
    top = os.path.join(os.path.dirname(b.root), ZR.FOLDER)
    if top not in seen:
        seen[top] = {}
        if lock_held(os.path.join(top, 'run.lock')):
            with contextlib.suppress(OSError, ValueError):
                with open(os.path.join(top, ZR.FILE), encoding='utf-8') as fh:
                    seen[top] = json.load(fh).get('maps') or {}
    return (seen[top].get(b.map) or {}).get('state') in (ZR.WAITING, ZR.RUNNING)


def _seen():
    return {'places': {}, 'zones': {}, 'lined': {}}


def summary(w, b, doc, seen=None):
    """One run, as the board shows it. `seen`: what one look at every run reads once (_seen: places', zone_doc's,
    lined's)."""
    seen = seen or _seen()
    session = session_of(b)
    zone, mid = b.map.split('/')
    names = zone_doc((doc or {}).get('repo') or b.repo, zone, seen['zones'])
    out = {'w': w, 'map': b.map, 'key': b.map, 'root': b.root,
           'working': session is not None or lock_held(os.path.join(b.root, 'run.lock')), 'changed': changed(b),
           'zone': zone, 'zone_name': names.get('name'),
           'name': next((x.get('name') for x in names.get('maps', []) if str(x.get('id')) == mid), None)}
    out['session'] = session
    if doc is None:
        return {**out, 'lane': lane(None, session, out['working'], 0), 'state': 'no run.json'}
    at = places(b.repo, seen['places'])
    out['phases'] = phases(doc, out['working'], copies_waiting(at, b.root))
    out['lane'] = lane(doc, session, out['working'], time.time() - out['changed'], lined(b, seen['lined']),
                       any(x and x['live'] for x in out['phases'].values()))
    ticket = ticket_of(b, at)
    role, k, since = current(b, doc)
    out['retry'] = U.retry_text((_runs(doc, role) or [None])[-1]) if role in S.ORDER else None
    out['waiting'] = waiting_for(b, at) if out['working'] and role in S.ORDER else None
    out['roles'] = role_runs(doc, session, out['waiting'])
    out['status'] = notes_json(b, doc, session)['status'] if session else None
    out['queue'] = queued(b, doc, role, ticket, zone_of(b, doc)) if out['lane'] == 'queue' else None
    out['reviews'] = len(doc.get('rounds', []))           # a line per review (advance.py)
    return {**out, 'state': doc.get('state'), 'role': role, 'rev': _rev(k), 'since': since,
            'checkout': os.path.basename(doc.get('repo') or '') or None, 'end': doc.get('end')}


def runs_json(listed):
    """Every run and archived run of the listed checkouts' work roots, and the places for agents now: {working, limit},
    the sessions at work in all their places folders (one per machine, unless a checkout names its own) and the largest
    of their limits."""
    runs, archived, seen = [], [], _seen()
    found = roots(listed)
    for w, (work, repo) in found.items():
        for b in AR.runs(repo):
            if os.path.isdir(b.root):
                runs.append(summary(w, b, _load(b), seen))
        runs += [zone_summary(w, z, zr, seen) for z, zr in zone_runs(repo)]
        folder = AR.archive_dir(repo)
        for name in sorted(os.listdir(folder), reverse=True) if os.path.isdir(folder) else []:
            of = AR.map_of(name, repo)
            if of:
                there = os.path.isdir(Bundle(of, repo).root)
                archived.append({'w': w, 'name': name, 'date': name[:10], 'map': of,
                                 'size': os.path.getsize(os.path.join(folder, name)), 'restorable': not there})
    runs.sort(key=lambda r: (not r['working'], -r['changed']))
    limits = []
    for _, repo in found.values():
        places(repo, seen['places'])
        with contextlib.suppress(C.Bad, OSError, KeyError, ValueError):
            limits.append(C.value(repo, 'maxAgents'))
    return {'now': time.time(), 'roots': {w: work for w, (work, _) in found.items()}, 'runs': runs, 'archived': archived,
            'places': {'working': sum(len(x['working']) for x in seen['places'].values()),
                       'limit': max(limits, default=None)}}


def _rev(k):
    """A round (1-based, per role) as the page names it: r0 the first pass, r1 after the first return, ..."""
    return k - 1 if isinstance(k, int) else None


def role_runs(doc, session, waiting=None, roles=S.ORDER):
    """Each role's rectangle on the board: {role: {runs: [{r, why, s, live, cost, turns}], s}}, `s` its sessions' wall
    time. `live` marks the run of the session at work now (`session`), counted to now; not while it waits for a place or
    a usage limit (`waiting`, waiting_for's). `roles`: a map's four, or a zone run's zone reviewer."""
    now = time.time()
    out = {r: {'runs': [], 's': 0.0} for r in roles}
    for t, r, e in sorted(((SN.began(e), r, e) for r in roles for e in _runs(doc, r) if e.get('start')), key=lambda x: x[:2]):
        live = not e.get('end') and r == session and not waiting
        s = e['wall_s'] if e.get('wall_s') is not None else now - (_t(e.get('launched_at')) or t) if live else 0.0
        out[r]['runs'].append({'r': _rev(e.get('round')), 'why': e.get('why'), 's': s, 'live': live,
                               'cost': e.get('cost_usd'), 'turns': e.get('num_turns')})
        out[r]['s'] += s
    return out


def following(last, findings=None):
    """The role mg gets ready after `last` (None: before any): the next in order; after the reviewer the first role with
    an open finding, the cartographer when none has one."""
    if last is None:
        return S.ORDER[0]
    if last != S.REVIEWER:
        return S.ORDER[S.ORDER.index(last) + 1]
    open_ = {f.get('agent') for f in (findings or {}).get('items', []) if f.get('status') == 'open'}
    return next((r for r in S.RULES if r in open_), 'cartographer')


def finding_rounds(doc, by=F.REVIEWER):
    """Per review round, in order: [{loop, round, at, summary, raised, closed, reopened, open, sent, end}], from the
    findings' history by the reviewer `by` (`open`: how many were open for anyone after it). `sent` (the maps it sent
    back) and `end` (why no review followed) are a zone review's (zonereview.py)."""
    rounds, marks = {}, []
    for f in doc.get('findings', []):
        was, seen = None, []
        for h in f.get('history', []):
            if 'status' not in h:
                continue
            if 'round' in h and h.get('by') == by:
                k = (h.get('loop', 1), h['round'])
                r = rounds.setdefault(k, {'raised': [], 'closed': [], 'reopened': []})
                if h['status'] == 'open' and was is None:
                    r['raised'].append(f['id'])
                elif h['status'] == 'open' and was != 'open':
                    r['reopened'].append(f['id'])
                elif h['status'] != 'open' and was in (None, 'open'):
                    r['closed'].append(f['id'])
                seen.append((k, h['status']))
            was = h['status']
        marks.append(seen)
    meta = {(x.get('loop', 1), x.get('round')): x for x in doc.get('rounds', [])}
    out = []
    for k in sorted(set(rounds) | {k for k in meta if k[1] is not None}):
        r = rounds.get(k) or {'raised': [], 'closed': [], 'reopened': []}
        still = sum(1 for seen in marks if [s for kk, s in seen if kk <= k][-1:] == ['open'])
        m = meta.get(k, {})
        out.append({'loop': k[0], 'round': k[1], 'at': m.get('at'), 'summary': m.get('summary'), **r, 'open': still,
                    'sent': sorted(m.get('sent') or {}), 'end': m.get('end')})
    return out


SEVERITY = {'critical': 0, 'high': 1, 'med': 2, 'low': 3}


def findings_json(zone, name='findings.json', by=F.REVIEWER):
    """The findings file `name` in the folder `zone`, as the page shows it: {counts, rounds, items}, or None. A zone
    review's is review.json, by the zone reviewer, with the `map` of each finding."""
    p = os.path.join(zone, name)
    try:
        with open(p, encoding='utf-8') as fh:
            doc = json.load(fh)
    except (OSError, ValueError):
        return None
    items = [{k: f.get(k) for k in ('id', 'map', 'agent', 'severity', 'status', 'title', 'cell', 'loop', 'raised')}
             for f in doc.get('findings', [])]
    items.sort(key=lambda f: (f['status'] != 'open', SEVERITY.get(f['severity'], 9), f['id'] or ''))
    counts = {}
    for f in items:
        counts[f['status']] = counts.get(f['status'], 0) + 1
    return {'counts': counts, 'rounds': finding_rounds(doc, by), 'items': items}


def _file(w, b, area, rel, base):
    return {'url': f'/file?{urllib.parse.urlencode({"w": w, "map": b.map, "area": area, "path": rel})}'
                   f'&v={int(os.path.getmtime(os.path.join(base, rel)))}', 'path': rel}


def _levels(folder, pattern):
    """{'L0': name, ...} of the files in `folder` whose names match `pattern` (one group: the level)."""
    names = os.listdir(folder) if os.path.isdir(folder) else []
    return {f'L{m[1]}': n for n in sorted(names) for m in [re.fullmatch(pattern, n)] if m}


TILED = re.compile(r'texturemap\.L(\d+)\.json')    # the sidecar that stands for a texture map stored in tiles
TILED_PX = 4096                             # what the page gets of one: shrunk, as its tiles are up to 32768 px a side


def _tiled(w, b):
    """{'L0': {url, path}} of the level textures stored in tiles, which have no single file: `/tiled` shrinks them."""
    out = {}
    for level, n in _levels(b.cache, TILED.pattern).items():
        if not os.path.exists(os.path.join(b.cache, n[:-len('.json')] + '.webp')):
            f = _file(w, b, 'cache', n, b.cache)
            out[level] = {**f, 'url': f['url'].replace('/file?', '/tiled?', 1)}
    return out


@functools.lru_cache(maxsize=4)
def tiled_picture(path, stamp):
    """A tiled texture map as one WebP of at most TILED_PX a side; `path` its sidecar, `stamp` when it was written."""
    from . import imgio
    buf = io.BytesIO()
    imgio.reduced(os.path.dirname(path), os.path.basename(path)[:-len('.json')], TILED_PX).save(buf, 'WEBP', quality=88)
    return buf.getvalue()


def under(w, b, zone):
    """What can go under the map: the traced walls, the texture and the height maps."""
    return {'walls': _file(w, b, 'cache', 'extract/walls.svg', b.cache)
            if os.path.exists(os.path.join(b.cache, 'extract', 'walls.svg')) else None,
            'texture': {**{k: _file(w, b, 'cache', n, b.cache)
                           for k, n in _levels(b.cache, r'texturemap\.L(\d+)\.webp').items()}, **_tiled(w, b)},
            'height': {k: _file(w, b, 'zones', n, zone) for k, n in _levels(zone, r'heightmap\.L(\d+)\.webp').items()}}


def box_of(path, rel):
    """[x0, y0, x1, y1], the map px a picture shows, or None: its ximap sidecar's box, else the box, cell or camera
    place in its name."""
    with contextlib.suppress(OSError, ValueError, TypeError, KeyError):
        with open(os.path.splitext(path)[0] + '.json', encoding='utf-8') as fh:
            box = json.load(fh)['box']
        if len(box) == 4:
            return [float(v) for v in box]
    name = rel.rsplit('/', 1)[-1]
    if m := re.search(r'-(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)-x\d', name):
        return [float(v) for v in m.groups()]
    if m := re.match(r'view_(-?\d+(?:\.\d+)?)_(-?\d+(?:\.\d+)?)_yaw', name):
        x, y = float(m[1]), float(m[2])
        return [x - CAMERA, y - CAMERA, x + CAMERA, y + CAMERA]
    if m := re.search(r'(?<![A-Za-z])([A-O]-\d{1,2})(?:[/_]([a-d][1-4]))?(?![\d])', rel):
        with contextlib.suppress(ValueError):
            return [float(v) for v in RV.cell_box(m[1] + (f'/{m[2]}' if m[2] else ''))]
    return None


def gallery(w, b, n=GALLERY):
    """The pictures the roles made that are still on disk, newest first, at most `n`: their sandboxes' views/ (but mg's
    cut of the reviewer's cells) and preview/. [{url, path, role, mtime, box}]."""
    found = []
    for role in S.ORDER:
        top = S.folder_of(b, role)
        for sub in ('views', 'preview'):
            for d, dirs, files in os.walk(os.path.join(top, sub)):
                here = os.path.relpath(d, top).replace(os.sep, '/')
                dirs[:] = [x for x in dirs if f'{here}/{x}' not in S.CUT]
                for f in files:
                    if f.lower().endswith(PICTURES):
                        rel = f'{S.ROLES[role].folder}/{here}/{f}'
                        with contextlib.suppress(OSError):
                            found.append((os.path.getmtime(os.path.join(d, f)), role, rel))
    out = []
    for mtime, role, rel in sorted(found, reverse=True)[:n]:
        p = resolve(b.root, rel)
        if p:
            out.append({**_file(w, b, 'run', rel, b.root), 'role': role, 'mtime': mtime, 'box': box_of(p, rel)})
    return out


def zone_of(b, doc):
    """The map's zones/ folder in the checkout run.json names."""
    return zone_dir(b.map, doc['repo']) if (doc or {}).get('repo') else b.zone


def notes_json(b, doc, role):
    """The roles' progress notes (progress.py): {status, earlier}. `status`: the newest of the role at work now, in the
    round it is in, or None; `earlier`: the others of the run, oldest first. [{at, role, rev, text}]."""
    out = [{'at': x['at'], 'role': x['role'], 'rev': _rev(x['round']), 'text': x['text']} for x in P.notes(b.root)]
    runs = doc.get('roles', {}).get(role, {}).get('runs') or [{}]
    now = bool(out) and role is not None and (out[-1]['role'], out[-1]['rev']) == (role, _rev(runs[-1].get('round')))
    return {'status': out[-1] if now else None, 'earlier': out[:-1] if now else out}


def run_json(listed, w, key, history=None):
    """One run, all the page shows of it. `history`: the run's History (the server keeps them)."""
    b = Bundle(key, checkout_of(listed, w))
    if not os.path.isdir(b.root):
        raise LookupError(f'no run of {key}')
    doc = _load(b)
    if doc is None:
        return {'summary': summary(w, b, None)}
    zone = zone_of(b, doc)
    status = {}
    for r in S.ORDER:
        with contextlib.suppress(OSError, ValueError):
            with open(os.path.join(zone, f'{r}.status.json'), encoding='utf-8') as fh:
                status[r] = json.load(fh).get('state')
    head = summary(w, b, doc)
    role = head['role'] if head['working'] else None
    hist = history or History(b.root)
    hist.refresh()
    return {'summary': head, 'now': time.time(), 'lock_waits': [x for x in doc.get('steps', []) if x['step'] in WAITS],
            'notes': notes_json(b, doc, role), 'view': VIEW.get(role, ('map',)), 'history': hist.index(),
            'under': under(w, b, zone), 'gallery': gallery(w, b), 'findings': findings_json(zone), 'status': status,
            'warnings': doc.get('warnings', []), 'decisions': doc.get('decisions', []), 'crash': bool(SN.crash(b)),
            'zone': zone}


# ---- a zone run's zone review (SPEC.md section 33) ---------------------------------------------------------------------

def zone_runs(repo):
    """[(ZoneBundle, zone-run.json)] of the zone runs in the checkout's work root. The bundle is of the checkout the zone
    run names (its zones/<zone>/review.json), its folder the one found."""
    top, out = os.path.join(work_root(repo), 'runs'), []
    for zone in sorted(os.listdir(top)) if os.path.isdir(top) else []:
        p = os.path.join(top, zone, ZR.FOLDER, ZR.FILE)
        if not zone.isdigit() or not os.path.isfile(p):
            continue
        with contextlib.suppress(OSError, ValueError):
            with open(p, encoding='utf-8') as fh:
                zr = json.load(fh)
            z = ZR.ZoneBundle(zone, zr['repo'] if os.path.isdir(zr.get('repo') or '') else repo)
            z.root = os.path.dirname(p)
            out.append((z, zr))
    return out


def zone_lane(zr, session, running, phase=False):
    """Where the board shows the zone review: 'work' (its session runs, or the zone's cut or debrief: `phase`), 'queue'
    (the zone run is at work: behind its maps, or waiting for a place, or between two reviews), 'done' (the zone run
    ended, or the zone review did) or 'idle' (stopped, failed, or killed)."""
    if session or phase:
        return 'work'
    if running and zr.get('state') in AT_WORK:
        return 'queue'
    return 'done' if zr.get('state') == 'ended' or (zr.get('review') or {}).get('end') else 'idle'


def zone_phases(z, zr, running, waiting=0):
    """The cut's and the debrief's cards of a zone run, on its row: the cut is the zone's setup (zone-run.json's `cut`;
    while it runs, its time from when zone-run.json said so); the debrief is the zone's and its maps' together, all of it
    in zone-run.json (the maps' own steps are parts of it), at work while the zone run (or `mapgen debrief <zone>`) holds
    the zone in state debrief. `waiting`: its copies that wait for a place."""
    cut = zr.get('cut') or {}
    if running and zr.get('state') == 'cut':
        since = SN.stamp(os.path.getmtime(os.path.join(z.root, ZR.FILE)))
        setup = setup_phase({}, {'at': 'cut', 'start': since})
    else:
        setup = {'live': False, 's': cut.get('s'), 'at': None, 'parts': None, 'ok': cut.get('ok')} \
            if cut.get('s') is not None else None
    zd, live = zr.get('debrief') or {}, running and zr.get('state') == DEBRIEF
    d = {**zd, 'state': 'running' if live else 'done'} if zd or live else {}
    return {'setup': setup, 'debrief': debrief_phase(d, [zd] if zd.get('s') is not None else [], live, waiting)}


def zone_summary(w, z, zr, seen=None):
    """The zone review of one zone run, as the board shows it: a run with the zone reviewer alone. `review`:
    zone-run.json's (loop, round, of, end); `reviews`: the rounds in review.json; `left`: what the last one ended with."""
    seen = seen or _seen()
    doc = _load(z) or {}
    session = session_of(z)
    running = lock_held(os.path.join(z.root, 'run.lock'))
    stamp = os.path.getmtime(os.path.join(z.root, ZR.FILE)) if os.path.exists(os.path.join(z.root, ZR.FILE)) else 0
    found = findings_json(z.zone, z.findings, ZV.ROLE) or {'rounds': []}
    last = found['rounds'][-1] if found['rounds'] else {}
    review = zr.get('review') or {}
    out = {'w': w, 'map': f'{z.map}/{ZR.FOLDER}', 'key': f'{z.map}/{ZR.FOLDER}', 'kind': 'zone', 'root': z.root,
           'zone': z.map, 'zone_name': zone_doc(z.repo, z.map, seen['zones']).get('name'), 'name': 'zone review',
           'session': session, 'working': session is not None or running, 'changed': max(changed(z), stamp),
           'state': zr.get('state'), 'review': review, 'reviews': len(found['rounds']),
           'left': review.get('end') or last.get('end') or (f'sent back {", ".join(last["sent"])}' if last.get('sent')
                                                            else None)}
    at = places(z.repo, seen['places'])
    out['phases'] = zone_phases(z, zr, running, copies_waiting(at, os.path.dirname(z.root)))
    out['lane'] = zone_lane(zr, session, running, any(x and x['live'] for x in out['phases'].values()))
    ticket = ticket_of(z, at)
    flight = A.in_flight(z)
    e = (_runs(doc, ZV.ROLE) or [{}])[-1] if flight else {}
    out['retry'] = U.retry_text(e) if flight else None
    out['waiting'] = waiting_for(z, at) if running and flight else None
    out['roles'] = role_runs(doc, session, out['waiting'], (ZV.ROLE,))
    out['status'] = notes_json(z, doc, session)['status'] if session else None
    behind = zr.get('state') != 'review'            # the maps first
    out['queue'] = {**in_line(ZV.ROLE, e, ticket,
                              f'3-{int(z.map):020d}' if behind else f'2-{out["changed"] * 1e9:020.0f}'),
                    'behind': behind} if out['lane'] == 'queue' else None
    how = out['left'] or zr.get('why') or zr.get('state')
    return {**out, 'role': ZV.ROLE if flight else None, 'rev': _rev(e.get('round')), 'since': SN.began(e) if e.get('start')
            else None, 'checkout': os.path.basename(zr.get('repo') or '') or None,
            'end': {'at': zr['ended'], 'how': how} if zr.get('ended') and out['lane'] in ('done', 'idle') else None}


def zone_run_json(listed, w, zone):
    """The zone review of a zone run, all the page shows of it: its entry, notes and findings, and the zone run's maps."""
    z, zr = next(((z, zr) for z, zr in zone_runs(checkout_of(listed, w)) if z.map == str(int(zone))), (None, None))
    if z is None:
        raise LookupError(f'no zone run of zone {zone}')
    doc = _load(z) or {}
    head = zone_summary(w, z, zr)
    return {'summary': head, 'now': time.time(), 'notes': notes_json(z, doc, head['session']),
            'findings': findings_json(z.zone, z.findings, ZV.ROLE), 'maps': zr.get('maps') or {}, 'of': ZV.ROUNDS,
            'warnings': doc.get('warnings', []), 'crash': bool(SN.crash(z)), 'cut': zr.get('cut'), 'why': zr.get('why')}


# ---- the history of the map's SVGs -----------------------------------------------------------------------------------

def slot_files(b, doc):
    """{slot: path} of the SVGs whose versions the history keeps."""
    return {'walls': os.path.join(b.cache, 'extract', 'walls.svg'),
            'drawing': os.path.join(S.folder_of(b, 'cartographer'), 'out', 'drawing.svg'),
            'decor-drawing': os.path.join(S.folder_of(b, 'decorator'), 'drawing.svg'),
            'decor': os.path.join(S.folder_of(b, 'decorator'), 'out', 'decor.svg'),
            'map': os.path.join(zone_of(b, doc), 'map.svg')}


def _pack(text):
    return base64.b64encode(lzma.compress(text.encode(), format=lzma.FORMAT_RAW, filters=LZMA)).decode()


def _unpack(z):
    return lzma.decompress(base64.b64decode(z), format=lzma.FORMAT_RAW, filters=LZMA).decode()


def edits(old, new):
    """`new` as edits of `old`, line by line: [[i, j] (old's lines i to j) or 'text', ...]."""
    a, b = old.splitlines(True), new.splitlines(True)
    return [[i1, i2] if tag == 'equal' else ''.join(b[j1:j2])
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
            if tag == 'equal' or j2 > j1]


def apply(old, ops):
    a = old.splitlines(True)
    return ''.join(''.join(a[x[0]:x[1]]) if isinstance(x, list) else x for x in ops)


class History:
    """The versions of one run's SVGs (slot_files), <run>/history.jsonl: a line per version, {slot, at (the file's
    mtime), sha, base, z}, z its text packed (LZMA, base64), or with `base` (the sha of the slot's version before it)
    its line edits of that version; a full text at least every KEY versions of a slot. Only the server writes it, one
    line at a time; a line that does not read (a write cut short) is passed over."""
    def __init__(self, root):
        self.root, self.path = root, os.path.join(root, HISTORY)
        self.lock = threading.Lock()
        self._reset(None)

    def _reset(self, ino):
        self.lines, self.read_to, self.seen, self.texts, self.ino = [], 0, {}, {}, ino

    def refresh(self):
        """Read the lines written since the last look; start again when the file is another or gone (a new run in the
        folder, or none)."""
        with self.lock:
            try:
                st = os.stat(self.path)
            except OSError:
                return self._reset(None)
            if st.st_ino != self.ino or st.st_size < self.read_to:
                self._reset(st.st_ino)
            with open(self.path, 'rb') as fh:
                fh.seek(self.read_to)
                data = fh.read(st.st_size - self.read_to)
            whole = data[:data.rfind(b'\n') + 1]
            for line in whole.splitlines():
                with contextlib.suppress(ValueError):
                    x = json.loads(line)
                    if isinstance(x, dict) and {'slot', 'sha', 'z'} <= set(x):
                        self.lines.append(x)
            self.read_to += len(whole)

    def index(self):
        """[{slot, at, sha}] of every version, in the order they were kept."""
        with self.lock:
            return [{'slot': x['slot'], 'at': x.get('at'), 'sha': x['sha']} for x in self.lines]

    def text(self, i, sha=None):
        """Version i's text, or None (no such version, or not of that sha)."""
        with self.lock:
            if not 0 <= i < len(self.lines) or (sha and self.lines[i]['sha'] != sha):
                return None
            return self._text(i)

    def _text(self, i):
        x = self.lines[i]
        if x['sha'] not in self.texts:
            if x.get('base') is None:
                text = _unpack(x['z'])
            else:
                j = next((j for j in range(i - 1, -1, -1) if self.lines[j]['slot'] == x['slot'] and
                          self.lines[j]['sha'] == x['base']), None)
                if j is None:
                    return None
                old = self._text(j)
                text = None if old is None else apply(old, json.loads(_unpack(x['z'])))
            if len(self.texts) > 64:
                self.texts.clear()
            self.texts[x['sha']] = text
        return self.texts[x['sha']]

    def record(self, slot, path):
        """Keep the file `path` as the slot's next version when it changed. Returns whether it kept one."""
        try:
            st = os.stat(path)
        except OSError:
            return False
        if self.seen.get(slot) == (st.st_mtime_ns, st.st_size):
            return False
        with open(path, 'rb') as fh:
            data = fh.read()
        if not data.rstrip().endswith(b'</svg>'):        # half written: the next look takes it
            return False
        self.refresh()
        self.seen[slot] = (st.st_mtime_ns, st.st_size)
        sha = hashlib.sha1(data).hexdigest()[:16]
        text = data.decode('utf-8', 'replace')
        with self.lock:
            mine = [i for i, x in enumerate(self.lines) if x['slot'] == slot]
            if mine and self.lines[mine[-1]]['sha'] == sha:
                return False
            line = {'slot': slot, 'at': st.st_mtime, 'sha': sha, 'base': None, 'z': _pack(text)}
            chain = next((n for n, i in enumerate(reversed(mine)) if self.lines[i].get('base') is None), len(mine))
            old = self._text(mine[-1]) if mine and chain < KEY - 1 else None
            if old is not None:
                z = _pack(json.dumps(edits(old, text), separators=(',', ':')))
                if len(z) < len(line['z']):
                    line.update(base=self.lines[mine[-1]]['sha'], z=z)
            data = (json.dumps(line, separators=(',', ':')) + '\n').encode()
            try:                                  # never makes the run folder: gone, or being archived, it stays so
                with open(self.path, 'ab') as fh:
                    if fh.tell() and self.read_to != fh.tell():
                        fh.write(b'\n')           # after a line cut short
                    fh.write(data)
                    self.read_to, self.ino = fh.tell(), os.fstat(fh.fileno()).st_ino
            except OSError:
                return False
            self.lines.append(line)
            self.texts[sha] = text
        return True


def record_runs(histories, listed):
    """One look at every run's SVGs: a version kept of each that changed, for the runs that have not ended (and once
    for one that has, when it has no history yet)."""
    for _, repo in roots(listed).values():
        for b in AR.runs(repo):
            doc = _load(b)
            if doc is None or (doc.get('state') == 'ended' and os.path.exists(os.path.join(b.root, HISTORY))):
                continue
            hist = histories(b.root)
            for slot, path in slot_files(b, doc).items():
                try:
                    if hist.record(slot, path):
                        log.info('%s: kept a version of %s', b.map, slot)
                except (OSError, ValueError, lzma.LZMAError) as e:
                    log.warning('%s: no version of %s kept: %s', b.map, slot, e)


def file_path(listed, w, key, area, rel):
    """The file a /file request names, or None (the guard)."""
    if w not in roots(listed) or area not in ('run', 'cache', 'zones'):
        return None
    try:
        map_parts(key)
    except ValueError:
        return None
    b = Bundle(key, checkout_of(listed, w))
    if area == 'zones':
        base = zone_of(b, _load(b))
    else:
        base = b.root if area == 'run' else b.cache
    return resolve(base, rel)


def extract(repo, name):
    """Extract the archived run `name` back into runs/, where it shows as a recent run. Refused while the map has a run
    folder. Returns the run folder."""
    of = AR.map_of(name or '', repo)
    src = os.path.join(AR.archive_dir(repo), name or '')
    if not of or os.path.basename(name) != name or not os.path.isfile(src):
        raise LookupError(f'no archive {name!r}')
    b = Bundle(of, repo)
    n = map_parts(b.map)[1]
    with AR._locked(repo):
        if os.path.exists(b.root):
            raise FileExistsError(f'{b.root} is there already: archive that run first (`mapgen archive {b.map}`)')
        tmp = os.path.join(os.path.dirname(b.root), f'.{n}.extracting')
        shutil.rmtree(tmp, ignore_errors=True)
        os.makedirs(tmp)
        inside = set()                            # the run folder's name in the archive
        try:
            with AR._reading(src) as tf:
                for mem in tf:
                    top = re.match(AR.TOP, mem.name)
                    rel = mem.name[top.end():] if top else ''
                    if top:
                        inside.add(top.group().split('/')[1])
                    if not (mem.isfile() or mem.isdir()) or blocked(rel):
                        continue
                    p = os.path.join(tmp, *rel.split('/'))
                    if mem.isdir():
                        os.makedirs(p, exist_ok=True)
                        continue
                    os.makedirs(os.path.dirname(p), exist_ok=True)
                    with tf.extractfile(mem) as fh, open(p, 'wb') as to:
                        shutil.copyfileobj(fh, to)
                    os.utime(p, (mem.mtime, mem.mtime))
        except (tarfile.TarError, lzma.LZMAError, OSError, EOFError) as e:
            shutil.rmtree(tmp, ignore_errors=True)
            raise OSError(f'{name} could not be read: {e}') from None
        if inside != {n}:                         # archived under the map's old name
            from .movenames import _at, fix_run
            fix_run(_at(of, tmp, repo), os.path.join(os.path.dirname(b.root), min(inside, default=n)), b.root)
        os.replace(tmp, b.root)
    AR._note(repo, f'extracted {name} back to {b.root} (mapgen ui)')
    return b.root


# ---- the server ---------------------------------------------------------------------------------------------------------

class Handler(http.server.BaseHTTPRequestHandler):
    server_version = 'remapster-ui'

    def log_message(self, fmt, *args):            # the page asks every few seconds: no line per request
        pass

    def send(self, code, body, kind='application/json', cache='no-store'):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header('Content-Type', kind)
        self.send_header('Content-Length', str(len(data)))
        self.send_header('Cache-Control', cache)
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        u = urllib.parse.urlsplit(self.path)
        q = {k: v[0] for k, v in urllib.parse.parse_qs(u.query).items()}
        listed = self.server.listed
        try:
            if u.path == '/':
                return self.send(200, self.server.page, 'text/html; charset=utf-8')
            if u.path == '/api/runs':
                return self.send(200, runs_json(listed))
            if u.path == '/api/run' and ZONE_KEY.fullmatch(q.get('map', '')):
                return self.send(200, zone_run_json(listed, q.get('w', ''), q['map'].split('/')[0]))
            if u.path == '/api/run':
                b = self.server.bundle(q.get('w', ''), q.get('map', ''))
                return self.send(200, run_json(listed, q.get('w', ''), q.get('map', ''), self.server.history(b.root)))
            if u.path == '/api/version':              # immutable: its sha is in the URL
                b = self.server.bundle(q.get('w', ''), q.get('map', ''))
                text = self.server.history(b.root).text(int(q.get('i', -1)), q.get('sha'))
                if text is None:
                    return self.send(404, {'error': 'no such version'})
                return self.send(200, text.encode(), 'text/plain; charset=utf-8', 'max-age=31536000, immutable')
            if u.path == '/file':
                p = file_path(listed, q.get('w', ''), q.get('map', ''), q.get('area'), q.get('path', ''))
                if not p:
                    return self.send(404, {'error': 'not served'})
                self.send_response(200)
                self.send_header('Content-Type', TYPES[os.path.splitext(p)[1].lower()])
                self.send_header('Content-Length', str(os.path.getsize(p)))
                self.send_header('Cache-Control', 'no-cache')
                self.send_header('X-Content-Type-Options', 'nosniff')
                self.end_headers()
                with open(p, 'rb') as fh:
                    shutil.copyfileobj(fh, self.wfile)
                return None
            if u.path == '/tiled':
                p = file_path(listed, q.get('w', ''), q.get('map', ''), 'cache', q.get('path', ''))
                if not p or not TILED.fullmatch(os.path.basename(p)):
                    return self.send(404, {'error': 'not served'})
                return self.send(200, tiled_picture(p, os.path.getmtime(p)), 'image/webp', 'no-cache')
            return self.send(404, {'error': 'no such page'})
        except (LookupError, ValueError) as e:
            return self.send(404, {'error': str(e)})
        except (BrokenPipeError, ConnectionResetError):
            return None
        except Exception as e:                    # a run folder half written, say: the page asks again
            log.exception('GET %s', self.path)
            return self.send(500, {'error': f'{type(e).__name__}: {e}'})

    def do_POST(self):
        if urllib.parse.urlsplit(self.path).path != '/api/extract' or self.headers.get(HEADER) != '1':
            return self.send(404, {'error': 'no such action'})
        try:
            body = json.loads(self.rfile.read(min(int(self.headers.get('Content-Length') or 0), 4096)) or b'{}')
            root = extract(checkout_of(self.server.listed, str(body.get('w', ''))), str(body.get('name', '')))
            log.warning('extracted %s to %s', body.get('name'), root)
            return self.send(200, {'root': root})
        except (LookupError, ValueError, FileExistsError, OSError) as e:
            return self.send(409, {'error': str(e)})


class Server(http.server.ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, address, listed):
        super().__init__(address, Handler)
        self.listed = listed
        self.histories, self.lock = {}, threading.Lock()
        with open(PAGE, 'rb') as fh:              # read once: the checkout it came from may go while it serves
            self.page = fh.read()

    def bundle(self, w, key):
        map_parts(key)                            # ValueError for anything but a map key
        return Bundle(key, checkout_of(self.listed, w))

    def history(self, root):
        """The run's History, one per run folder for the server's life."""
        with self.lock:
            return self.histories.setdefault(os.path.realpath(root), History(root))


def keep(server, listed, every=EVERY):
    """Look at every run's SVGs each `every` seconds and keep their new versions (record_runs)."""
    while True:
        try:
            record_runs(server.history, listed)
        except Exception:                         # a run folder half made, say: the next look
            log.exception('keeping the versions')
        time.sleep(every)


def watch(server, listed, idle=IDLE, every=WATCH):
    """Stop the server once no run of the listed work roots, nor zone run, has been at work for `idle` seconds."""
    last = time.time()
    while True:
        time.sleep(every)
        busy = [b.map for _, repo in roots(listed).values()
                for b in [*AR.runs(repo), *(z for z, _ in zone_runs(repo))] if at_work(b)]
        if busy:
            last = time.time()
        elif time.time() - last >= idle:
            log.warning('no run at work for %d min: stopping', idle // 60)
            server.shutdown()
            return


def serve(repo='.', say=print):
    """Serve until no run has been at work for IDLE seconds, holding the machine's lock. Returns an exit code."""
    lock, listed, _ = paths(repo)
    with open(lock, 'a+', encoding='utf-8') as fh:
        try:
            import fcntl
            fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except ImportError:
            pass
        except BlockingIOError:
            fh.seek(0)
            say(f'already serving: {fh.read().strip()}')
            return 0
        register(repo)
        s = local_settings(repo)
        bind = s.get('uiBind') or BIND
        try:
            server = Server((bind, int(s.get('uiPort') or PORT)), listed)
        except OSError:                           # the port is taken
            server = Server((bind, 0), listed)
        host = socket.gethostname() if bind in ('0.0.0.0', '::', '') else bind
        address = f'http://{host}:{server.server_address[1]}/'
        os.ftruncate(fh.fileno(), 0)
        fh.write(address + '\n')
        fh.flush()
        logging.basicConfig(level=logging.WARNING, format='%(asctime)s %(message)s')
        log.warning('serving %s (pid %d) for %s', address, os.getpid(), ', '.join(checkouts(listed)))
        say(address, flush=True)
        threading.Thread(target=watch, args=(server, listed), daemon=True).start()
        threading.Thread(target=keep, args=(server, listed), daemon=True).start()
        try:
            server.serve_forever()
        finally:
            os.ftruncate(fh.fileno(), 0)
            server.server_close()
    return 0


def main(argv):
    """`mapgen ui`: start the server in the background if it is not up, and print its URL; `--serve`: serve in the
    foreground."""
    import argparse
    p = argparse.ArgumentParser(prog='mapgen ui', description=main.__doc__)
    p.add_argument('--serve', action='store_true', help='serve in this process (on Windows, the only way)')
    a = p.parse_args(argv)
    if a.serve or os.name != 'posix':
        return serve()
    got, _ = ensure()
    if not got:
        print(f'the server did not start: see {paths()[2]}', file=sys.stderr)
        return 1
    print(got)
    return 0
