"""`mapgen ui`: a page that shows what the map pipeline's runs are doing (run.py): the role at work and its last tool
calls, each role's rounds with their times and costs, the composed map after each commit, the findings per review round,
each sandbox's outputs, and the archived runs. View only. Our own code.

**One server per machine.** The first `mapgen run` or `mapgen wait` starts it in the background when it is not up;
`mapgen ui` starts it by hand and prints its URL. While it serves it holds `uiLock` (local.settings.json, default
/tmp/remapster-ui.lock), whose text is its URL. It stops IDLE seconds after no run is at work (a role session running, or
a `mapgen run` holding its run.lock), counted from its start. Each checkout that starts it or finds it up adds itself to
the list beside the lock (`.repos`), so the runs of every work root on the machine show. It binds to `uiBind` (default
127.0.0.1) and port `uiPort` (default 8790, any free one when that is taken).

**What it reads.** Run folders (run.json, sessions/, the sandboxes' out/, maps/: advance.keep_map's copy of map.svg after
each commit that changed it, pr/, check/, review/), the role transcripts, the map's cache (texture maps, the traced
walls.svg) and the map's zones/ folder in the checkout run.json names (findings.json, status files, height maps).

**What it writes.** Only an archived run, extracted back into runs/ by its button (refused while that map has a run).

**What it never serves.** Anything outside those folders (a link out of them included), anything under img/maps, an
art.* file (the cache's ref/art.png), a ref/ folder, a path with `..`, and file types other than TYPES. Agents in their
sandboxes can reach localhost too.
"""
import contextlib
import hashlib
import http.server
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
from . import findings as F
from . import run as U
from . import sandbox as S
from . import session as SN
from .bundle import Bundle, local_settings, map_parts, work_root, zone_dir

log = logging.getLogger('mapgen.ui')

LOCK, BIND, PORT = '/tmp/remapster-ui.lock', '127.0.0.1', 8790
IDLE = 15 * 60                              # seconds with no run at work before the server stops
WATCH = 30                                  # seconds between two looks for a run at work
PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ui.html')
TYPES = {'.svg': 'image/svg+xml', '.webp': 'image/webp', '.png': 'image/png', '.json': 'application/json',
         '.md': 'text/plain; charset=utf-8', '.txt': 'text/plain; charset=utf-8'}
CALLS = 8                                   # tool calls shown of the session at work
TAIL = 512 * 1024                           # bytes read from a transcript's end
ARCHIVED = re.compile(r'(\d{4}-\d{2}-\d{2})-(\d+)-map(\d+)(?:-[\w.-]+)?\.tar\.xz')
NEVER = re.compile(r'(^|/)(img/maps|ref)(/|$)|(^|/)art\.[^/]*$', re.I)
HEADER = 'X-Remapster'                      # a POST needs it: a page of another site cannot send it without asking


# ---- the guard ----------------------------------------------------------------------------------------------------------

def blocked(rel):
    """Whether a path (/ separators) may never be served or extracted: empty, absolute, with `.` or `..` or an empty
    part, under img/maps or a ref/ folder, or an art.* file."""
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


def register(repo='.'):
    """Add the checkout to the server's list, once."""
    _, listed, _ = paths(repo)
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


def at_work(b):
    """Whether the run is at work: a role session of it runs, or a `mapgen run` holds its lock."""
    try:
        return U.working(b) is not None or lock_held(os.path.join(b.root, 'run.lock'))
    except (OSError, ValueError, KeyError, TypeError):
        return False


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


def current(b, doc):
    """(role or 'data' or None, round, when it began in seconds) of what the run is in now."""
    flight = A.in_flight(b)
    if flight:
        runs = doc['roles'].get(flight[0], {}).get('runs') or [{}]
        return flight[0], runs[-1].get('round'), SN.began(runs[-1]) if runs[-1].get('start') else flight[1]
    if doc.get('state') == 'data':
        return 'data', None, os.path.getmtime(SN.path(b))       # set when the data stages began
    return None, None, None


def summary(w, b, doc):
    """One run, as the list shows it."""
    out = {'w': w, 'map': b.map, 'key': (doc or {}).get('map') or b.map, 'root': b.root, 'working': at_work(b),
           'changed': max((os.path.getmtime(p) for p in (SN.path(b), os.path.join(b.root, 'log.txt'))
                           if os.path.exists(p)), default=os.path.getmtime(b.root))}
    if doc is None:
        return {**out, 'state': 'no run.json'}
    role, k, since = current(b, doc)
    return {**out, 'state': doc.get('state'), 'role': role, 'round': k, 'since': since,
            'checkout': os.path.basename(doc.get('repo') or '') or None, 'end': doc.get('end')}


def runs_json(listed):
    """Every run and archived run of the listed checkouts' work roots."""
    runs, archived = [], []
    found = roots(listed)
    for w, (work, repo) in found.items():
        for b in AR.runs(repo):
            if os.path.isdir(b.root):
                runs.append(summary(w, b, _load(b)))
        folder = AR.archive_dir(repo)
        for name in sorted(os.listdir(folder), reverse=True) if os.path.isdir(folder) else []:
            m = ARCHIVED.fullmatch(name)
            if m:
                there = os.path.isdir(Bundle(f'{m[2]}_{int(m[3])}', repo).root)
                archived.append({'w': w, 'name': name, 'date': m[1], 'map': f'{m[2]}_{int(m[3])}',
                                 'size': os.path.getsize(os.path.join(folder, name)), 'restorable': not there})
    runs.sort(key=lambda r: (not r['working'], -r['changed']))
    return {'now': time.time(), 'roots': {w: work for w, (work, _) in found.items()}, 'runs': runs, 'archived': archived}


def _what(inp, folder):
    """A tool call's input in one line."""
    if not isinstance(inp, dict):
        return ''
    for k in ('description', 'command', 'file_path', 'pattern', 'path', 'prompt'):
        v = inp.get(k)
        if isinstance(v, str) and v.strip():
            v = v.strip().splitlines()[0]
            return (v.replace(folder + os.sep, '') if folder else v)[:200]
    return ''


def calls(path, folder=None, n=CALLS):
    """The last `n` tool calls of a transcript, [{at, tool, what}], and the last text its agent wrote."""
    size = os.path.getsize(path)
    with open(path, 'rb') as fh:
        fh.seek(max(0, size - TAIL))
        lines = fh.read().split(b'\n')[1 if size > TAIL else 0:]
    out, said = [], ''
    for line in lines:
        try:
            x = json.loads(line)
        except ValueError:
            continue
        if not isinstance(x, dict) or x.get('type') != 'assistant':
            continue
        for c in (x.get('message') or {}).get('content') or []:
            if isinstance(c, dict) and c.get('type') == 'tool_use':
                out.append({'at': x.get('timestamp'), 'tool': c.get('name'), 'what': _what(c.get('input'), folder)})
            elif isinstance(c, dict) and c.get('type') == 'text' and str(c.get('text', '')).strip():
                said = str(c['text']).strip()
    return out[-n:], said[-600:]


def transcript_of(b, doc, role):
    """The role's transcript, whichever launcher started it, or None."""
    r = doc.get('roles', {}).get(role) or {}
    launched = ((r.get('runs') or [{}])[-1].get('launched')) or doc.get('launcher')
    if launched == U.Fake.name:
        p = os.path.join(b.root, SN.SESSIONS, f'fake-{role}.jsonl')
        return p if os.path.exists(p) else None
    if launched == A.ByHand.name:
        return U.agent_transcript(r.get('agent_id')) if r.get('agent_id') else None
    return U.transcript(r.get('session'))


def activity(b, doc, role):
    """The role's session: its last tool calls, what it last said, how long its transcript has been quiet."""
    if role not in S.ORDER:
        started = [(SN.began(r['runs'][-1]), x) for x, r in doc.get('roles', {}).items() if r.get('runs')]
        if not started:
            return None
        role = max(started)[1]                    # the last one that ran
    path = transcript_of(b, doc, role)
    out = {'role': role, 'session': (doc.get('roles', {}).get(role) or {}).get('session')}
    if not path:
        return out
    got, said = calls(path, os.path.abspath(S.folder_of(b, role)))
    return {**out, 'calls': got, 'said': said, 'quiet': time.time() - os.path.getmtime(path)}


def timeline(b, doc, role, since):
    """The bars of the run's timeline: [{lane, label, start, s, now, cost, turns}], lanes data, the roles and mg."""
    rows, out, now = U.timing_rows(b), [], time.time()
    open_ = {(x, (r.get('runs') or [{}])[-1].get('round')) for x, r in doc.get('roles', {}).items()
             if r.get('runs') and not r['runs'][-1].get('end')}
    for start, what, k, why, wall, _, api, turns, cost in rows:
        t = _t(start)
        if t is None:
            continue
        if what in S.ORDER:
            live = isinstance(k, int) and what == role and (what, k) in open_
            out.append({'lane': what, 'label': f'r{k}'.replace(',', ''), 'why': why, 'start': t, 's': wall if wall != '' else
                        (now - t if live else 0), 'now': live, 'cost': cost if cost != '' else None,
                        'turns': turns or None, 'api_s': api if api != '' else None})
        else:
            step = what.removeprefix('mg ')
            out.append({'lane': 'data' if step == 'data' else 'mg', 'label': step, 'start': t, 's': wall or 0})
    if role == 'data' and since:
        out.append({'lane': 'data', 'label': 'data', 'start': since, 's': now - since, 'now': True})
    return out


def finding_rounds(doc):
    """Per review round, in order: [{loop, round, at, summary, raised, closed, reopened, open}], from the findings'
    history (`open`: how many were open for anyone after it)."""
    rounds, marks = {}, []
    for f in doc.get('findings', []):
        was, seen = None, []
        for h in f.get('history', []):
            if 'status' not in h:
                continue
            if 'round' in h and h.get('by') == F.REVIEWER:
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
        out.append({'loop': k[0], 'round': k[1], 'at': meta.get(k, {}).get('at'), 'summary': meta.get(k, {}).get('summary'),
                    **r, 'open': still})
    return out


SEVERITY = {'critical': 0, 'high': 1, 'med': 2, 'low': 3}


def findings_json(zone):
    p = os.path.join(zone, 'findings.json')
    try:
        with open(p, encoding='utf-8') as fh:
            doc = json.load(fh)
    except (OSError, ValueError):
        return None
    items = [{k: f.get(k) for k in ('id', 'agent', 'severity', 'status', 'title', 'cell', 'loop', 'raised')}
             for f in doc.get('findings', [])]
    items.sort(key=lambda f: (f['status'] != 'open', SEVERITY.get(f['severity'], 9), f['id'] or ''))
    counts = {}
    for f in items:
        counts[f['status']] = counts.get(f['status'], 0) + 1
    return {'counts': counts, 'rounds': finding_rounds(doc), 'items': items}


def _file(w, b, area, rel, base):
    return {'url': f'/file?{urllib.parse.urlencode({"w": w, "map": b.map, "area": area, "path": rel})}'
                   f'&v={int(os.path.getmtime(os.path.join(base, rel)))}', 'path': rel}


def _levels(folder, pattern):
    """{'L0': name, ...} of the files in `folder` whose names match `pattern` (one group: the level)."""
    names = os.listdir(folder) if os.path.isdir(folder) else []
    return {f'L{m[1]}': n for n in sorted(names) for m in [re.fullmatch(pattern, n)] if m}


def pictures(w, b, doc, zone, role):
    """The map after each commit (run.json `maps`), the live outputs of a drawing role at work, and what can go under
    them: the traced walls, the texture and the height maps."""
    frames = [{**_file(w, b, 'run', m['file'], b.root), 'label': f'{m["what"]}', 'commit': m.get('commit'),
               'at': m.get('at'), 'layers': None} for m in doc.get('maps', [])
              if os.path.exists(os.path.join(b.root, m['file']))]
    if not frames and os.path.exists(os.path.join(zone, 'map.svg')):
        frames.append({**_file(w, b, 'zones', 'map.svg', zone), 'label': 'map.svg in zones/ now', 'layers': None})
    out = os.path.join(S.folder_of(b, role), 'out') if role in ('cartographer', 'decorator') else None
    if out:
        layers = ([_file(w, b, 'zones', 'drawing.svg', zone)] if role == 'decorator' and
                  os.path.exists(os.path.join(zone, 'drawing.svg')) else [])
        rel = f'{S.ROLES[role].folder}/out/{"drawing.svg" if role == "cartographer" else "decor.svg"}'
        if os.path.exists(os.path.join(b.root, rel)):
            frames.append({**_file(w, b, 'run', rel, b.root), 'label': f'{role} at work: {rel}', 'live': True,
                           'layers': layers + [_file(w, b, 'run', rel, b.root)]})
    under = {'walls': _file(w, b, 'cache', 'extract/walls.svg', b.cache)
             if os.path.exists(os.path.join(b.cache, 'extract', 'walls.svg')) else None,
             'texture': {k: _file(w, b, 'cache', n, b.cache)
                         for k, n in _levels(b.cache, r'texturemap\.L(\d+)\.webp').items()},
             'height': {k: _file(w, b, 'zones', n, zone) for k, n in _levels(zone, r'heightmap\.L(\d+)\.webp').items()}}
    return frames, under


def artifacts(w, b):
    """[{group, files: [{path, size, mtime, url}]}]: each sandbox's out/, and pr/, check/ and review/ (no deeper)."""
    groups = [(f'{S.ROLES[r].folder}/out', r) for r in S.ORDER] + [('pr', None), ('check', None), ('review', None)]
    out = []
    for rel, role in groups:
        folder = os.path.join(b.root, rel)
        files = []
        for n in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
            p = f'{rel}/{n}'
            if resolve(b.root, p):
                st = os.stat(os.path.join(folder, n))
                files.append({**_file(w, b, 'run', p, b.root), 'size': st.st_size, 'mtime': st.st_mtime})
        if files:
            out.append({'group': rel, 'role': role, 'files': files})
    return out


def run_json(listed, w, key):
    """One run, all the page shows of it."""
    b = Bundle(key, checkout_of(listed, w))
    if not os.path.isdir(b.root):
        raise LookupError(f'no run of {key}')
    doc = _load(b)
    if doc is None:
        return {'summary': summary(w, b, None)}
    role, k, since = current(b, doc)
    zone = zone_dir(b.map, doc['repo']) if doc.get('repo') else b.zone
    frames, under = pictures(w, b, doc, zone, role)
    status = {}
    for r in S.ORDER:
        with contextlib.suppress(OSError, ValueError):
            with open(os.path.join(zone, f'{r}.status.json'), encoding='utf-8') as fh:
                status[r] = json.load(fh).get('state')
    steps = doc.get('steps', [])
    return {'summary': summary(w, b, doc), 'now': time.time(), 'timeline': timeline(b, doc, role, since),
            'rows': [dict(zip(U.COLUMNS, r)) for r in U.timing_rows(b)],
            'lock_waits': [x for x in steps if x['step'] == 'lock wait'],
            'activity': activity(b, doc, role), 'frames': frames, 'under': under, 'findings': findings_json(zone),
            'status': status, 'artifacts': artifacts(w, b), 'warnings': doc.get('warnings', []),
            'decisions': doc.get('decisions', []), 'crash': bool(SN.crash(b)), 'zone': zone}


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
        doc = _load(b) or {}
        base = zone_dir(key, doc['repo']) if doc.get('repo') else b.zone
    else:
        base = b.root if area == 'run' else b.cache
    return resolve(base, rel)


def extract(repo, name):
    """Extract the archived run `name` back into runs/, where it shows as a recent run. Refused while the map has a run
    folder. Returns the run folder."""
    m = ARCHIVED.fullmatch(name or '')
    src = os.path.join(AR.archive_dir(repo), name or '')
    if not m or os.path.basename(name) != name or not os.path.isfile(src):
        raise LookupError(f'no archive {name!r}')
    b = Bundle(f'{m[2]}_{int(m[3])}', repo)
    zone, n = map_parts(b.map)
    top = f'{zone}/{n}/'
    with AR._locked(repo):
        if os.path.exists(b.root):
            raise FileExistsError(f'{b.root} is there already: archive that run first (`mapgen archive {b.map}`)')
        tmp = os.path.join(os.path.dirname(b.root), f'.{n}.extracting')
        shutil.rmtree(tmp, ignore_errors=True)
        os.makedirs(tmp)
        try:
            with AR._reading(src) as tf:
                for mem in tf:
                    rel = mem.name[len(top):] if mem.name.startswith(top) else ''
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
            if u.path == '/api/run':
                return self.send(200, run_json(listed, q.get('w', ''), q.get('map', '')))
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
        with open(PAGE, 'rb') as fh:              # read once: the checkout it came from may go while it serves
            self.page = fh.read()


def watch(server, listed, idle=IDLE, every=WATCH):
    """Stop the server once no run of the listed work roots has been at work for `idle` seconds."""
    last = time.time()
    while True:
        time.sleep(every)
        busy = [b.map for _, repo in roots(listed).values() for b in AR.runs(repo) if at_work(b)]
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
