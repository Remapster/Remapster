"""`mg edit [map ...]`: the map editor, a page in the browser for the labels, title and compass of the maps in this checkout. Our own code.

It starts a server for this computer alone and opens its page (edit.html). docs/mapgen/EDITOR.md is the interface between the two;
the files of a map are read and written by editdoc.py, its pictures and labels drawn by editpic.py. editsend.py sends maps to GitHub as
one branch when a person asks for it, and else nothing commits. It needs rsvg-convert and the fonts of the maps, and neither the game nor
claude nor Recast.

**What it answers.** The calls of EDITOR.md and nothing else. Each needs the token in a header (a picture or font: `?t=`), which only the
page has, a Host of this server and, where there is one, its Origin. A map is one of the list of finished maps, never a path. What it
serves besides are the pictures of our own maps in build/edit/, the fonts and the sheets of paper (Editor.assets), and for a comparison the
four kinds of editcompare.py: the game map, the hand-drawn map, the texture map and the height map, by their kind and never by a path. The browser keeps
none of those four, and nothing here writes one anywhere.

**What it writes.** On save the files of a map (editdoc.save); build/edit/ (drafts, open.json, server.json, work.json, pictures). Compose runs as a
process of its own (Jobs, `compose`), which writes map.svg and renders/map.webp.
"""
import argparse
import base64
import contextlib
import hashlib
import hmac
import http.server
import io
import json
import logging
import os
import re
import secrets
import shutil
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser

from . import alternate, editdecor, editcompare, editdoc, editmarkers, editsend, editwork, osys, paper, picture, zonefile
from .bundle import Bundle
from .imgio import atomic_write

log = logging.getLogger('mapgen.edit')

PORT = 8791
PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'edit.html')
HEADER, SIGN = 'X-Edit-Token', 'X-Edit-Checkout'         # SIGN: on every answer, which checkout the server is of
BODY = 32 * 2 ** 20                         # bytes of a request at most
AT_ONCE = 2                                 # composes at a time
KEEP = 5                                    # befores and afters of a map that are kept
FONTS = [f'addons/remapster2/themes/paper/paper/fonts/{n}.ttf' for n in ('CrimsonPro[wght]', 'CrimsonPro-Italic[wght]', 'UncialAntiqua-Regular')]
TYPES = {'.png': 'image/png', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.ttf': 'font/ttf'}
FOREVER = 'private, max-age=31536000, immutable'
MAP = r'(\d+/\d+)'


class Refused(Exception):
    """An answer that is an error: its code, a sentence for a person, and what else the answer has."""
    def __init__(self, code, text, **more):
        super().__init__(text)
        self.code, self.more = code, more


def pic():
    """editpic, when it is first needed: it loads compose."""
    from . import editpic
    return editpic


# ---- the lists -------------------------------------------------------------------------------------------------------------

def changed(repo='.'):
    """[{map, files}] of what is not committed below zones/, by map; a file of a whole zone is under the zone's number."""
    p = subprocess.run(['git', '--no-optional-locks', '-C', repo, 'status', '--porcelain', '-z', '--no-renames', '-uall', '--', 'zones'],
                       capture_output=True, stdin=subprocess.DEVNULL)
    out = {}
    for row in p.stdout.decode('utf-8', 'replace').split('\0'):
        m = re.match(r'zones/(\d+)/(?:(\d+)/)?(.+)', row[3:])
        if m:
            out.setdefault(m[1] + (f'/{m[2]}' if m[2] else ''), []).append(m[3])
    return [{'map': k, 'files': sorted(v)} for k, v in sorted(out.items(), key=lambda x: [int(n) for n in x[0].split('/')])]


# ---- compose ----------------------------------------------------------------------------------------------------------------

def said(output):
    """The end of what a process that failed printed; of a crash of Python only what it was, not where."""
    lines = [x.strip() for x in output.rpartition('Traceback (most recent call last):')[2].splitlines() if x.strip()]
    return '\n'.join(lines[-1:] if 'Traceback (' in output else lines[-6:]) or 'It ended without a word.'


class Jobs:
    """Composes maps, each as a process of its own: at most AT_ONCE at a time, and one map never twice at once."""

    def __init__(self, repo):
        self.repo = repo
        self.jobs, self.lock = {}, threading.Lock()
        self.slots, self.maps = threading.Semaphore(AT_ONCE), {}

    def folder(self, key):
        """Where the befores and afters of a map are."""
        return editdoc.folder(self.repo, 'composed', editdoc.flat(key))

    def start(self, key):
        """The id of a job for the map: a new one, or one that still waits, which will read the files as they are by then."""
        with self.lock:
            waits = next((i for i, j in self.jobs.items() if j['map'] == key and j['state'] == 'waits'), None)
            if waits:
                return waits
            i = str(len(self.jobs) + 1)
            job = self.jobs[i] = {'map': key, 'state': 'waits', 'seconds': 0, 'said': '', 'before': None, 'after': None}
            turn = self.maps.setdefault(key, threading.Lock())
        threading.Thread(target=self._run, args=(job, turn), daemon=True).start()
        return i

    def get(self, i):
        with self.lock:
            job = self.jobs.get(i)
            if not job:
                raise Refused(404, 'There is no such job: the editor was started again since.')
            t0 = job.get('since')
            return {k: v for k, v in job.items() if k != 'since'} | ({'seconds': round(time.time() - t0, 1)} if t0 else {})

    def busy(self):
        """The maps that are composed now or wait for it."""
        with self.lock:
            return {j['map'] for j in self.jobs.values() if j['state'] in ('waits', 'runs')}

    def _run(self, job, turn):
        with turn, self.slots:
            t0, since = time.time(), time.time_ns()
            with self.lock:
                job.update(state='runs', since=t0)
            try:
                got = {'state': 'done', **self._compose(job)}
                editwork.composed(Bundle(job['map'], self.repo), since)
            except Exception as e:
                if not isinstance(e, Refused):
                    log.exception('composing %s', job['map'])
                got = {'state': 'failed', 'said': str(e) or type(e).__name__}
            with self.lock:
                job.pop('since')
                job.update(got, seconds=round(time.time() - t0, 1))
            log.info('%s: compose %s after %.1f s', job['map'], got['state'], time.time() - t0)

    def _compose(self, job):
        b = Bundle(job['map'], self.repo)
        name = f'job-{time.time_ns()}'
        folder = os.path.join(self.folder(b.map), name)
        os.makedirs(folder)
        old = sorted(n for n in os.listdir(self.folder(b.map)) if n.startswith('job-'))
        for n in old[:-KEEP]:
            osys.rmtree(os.path.join(self.folder(b.map), n), ignore_errors=True)
        before = before_of(b)
        if before:
            atomic_write(os.path.join(folder, 'before.webp'), before)
            with self.lock:
                job['before'] = f'/pic/{b.map}/{name}/before.webp'
        p = subprocess.run([sys.executable, '-m', 'tools.mapgen', 'edit', '--compose', b.map], cwd=self.repo, stdin=subprocess.DEVNULL,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env={**os.environ, 'PYTHONUTF8': '1'})
        text = p.stdout.decode('utf-8', 'replace')
        if p.returncode:
            log.warning('composing %s failed:\n%s', b.map, text)
            raise Refused(500, said(text))
        shutil.copyfile(picture.path(b), os.path.join(folder, 'after.webp'))
        return {'said': text.strip(), 'after': f'/pic/{b.map}/{name}/after.webp'}


def compose(bundle):
    """What the process of a job does: `mapgen compose` and `mapgen picture`. Not those commands themselves, for a compose that fails
    there sends the roles back to work, in the map's status file, and here a person mends it. Nor does it ask the game's models what
    lies over the ways past the exits: that is in map.svg, and in a zone with several maps it would cut the zone and build Recast first.
    Returns what compose has to say."""
    from . import compose as C
    from . import overhead, review
    from .cli import addon_line
    overhead.MODELS = False
    if not C.build(bundle, bundle.repo):
        raise SystemExit(f'{bundle.map} has no drawing.svg')
    review.passed(bundle, 'compose')
    review.step_done(bundle, 'compose')
    picture.build(bundle)
    return '\n'.join(x.strip() for x in addon_line(bundle).splitlines() if x.strip())


def before_of(bundle):
    """The picture of a map as it is now, as `picture` makes it: its renders/map.webp, unless a map.svg that git does not have came
    after it. None for a map without a map.svg."""
    svg, webp = os.path.join(bundle.zone, 'map.svg'), picture.path(bundle)
    if not os.path.exists(svg):
        return None
    if os.path.exists(webp) and (os.path.getmtime(svg) <= os.path.getmtime(webp) or
                                 not any(c['map'] == bundle.map and 'map.svg' in c['files'] for c in changed(bundle.repo))):
        return editdoc.data_of(webp)
    data = io.BytesIO()
    picture.render(editdoc.data_of(svg), bundle.repo).save(data, 'WEBP', quality=picture.QUALITY)
    return data.getvalue()


# ---- the answers ------------------------------------------------------------------------------------------------------------

class Editor:
    """What the calls do, without HTTP: each takes what the URL has and the body, and gives the answer."""

    def __init__(self, repo='.', token=None, show=None):
        self.repo, self.token = repo, token or kept_token(repo)
        self.show = show or (lambda url: None)   # opens an address in the browser
        self.sign = sign(repo)
        self.jobs = Jobs(repo)
        self.tabs = threading.Lock()             # one list of open maps at a time is written
        with open(os.path.join(repo, 'assets/style/tokens.json'), encoding='utf-8') as fh:
            self.themes = paper.themes(json.load(fh))
        self.assets = {os.path.basename(f): f for f in [*FONTS, *(f for t in self.themes for _, _, f in paper.files(t))]}
        self._maps = (0, [])
        self.maps()

    def maps(self):
        """The list of maps, read again when it is older than a few seconds (a git pull may bring one)."""
        at, got = self._maps
        if time.time() - at > 10:
            got = editdoc.maps(self.repo)
            self._maps = time.time(), got
        return got

    def bundle(self, key):
        if not any(m['map'] == key for m in self.maps()):
            raise Refused(404, f'{key} is no finished map of this checkout.')
        return Bundle(key, self.repo)

    def open(self):
        """The maps that were open."""
        try:
            got = json.loads(editdoc.data_of(editdoc.folder(self.repo, 'open.json')) or b'[]')
        except ValueError:
            got = []
        have = {m['map'] for m in self.maps()}
        return [k for k in dict.fromkeys(got) if k in have]

    def start(self, _):
        with open(os.path.join(self.repo, 'assets/style/tokens.css'), encoding='utf-8') as fh:
            css = fh.read()
        wanted = editdoc.folder(self.repo, 'show.json')
        show = json.loads(editdoc.data_of(wanted) or b'null')
        if show:
            os.remove(wanted)                    # once: a page that is loaded again stays where it was
        return {'maps': self.maps(), 'open': self.open(), 'show': show, 'styles': pic().styles(self.repo), 'themes': self.themes, 'css': css,
                'stencils': editdecor.stencils(self.repo), 'kinds': editdecor.kinds(), 'gives_way': editdecor.gives_way(self.repo), **self.lists(None)}

    def lists(self, _):
        got = changed(self.repo)
        return {'drafts': editdoc.drafts(self.repo), 'changed': got, 'work': editwork.states(self.repo, got)}

    def who(self, body):
        if not isinstance(body.get('who'), str) or not body['who']:
            raise Refused(400, 'No name came with that.')
        editwork.claim(self.repo, body['who'], lambda: changed(self.repo))
        return {}

    def put_open(self, body):
        got = body.get('open')
        if not isinstance(got, list) or not all(isinstance(k, str) for k in got):
            raise Refused(400, 'No list of maps came with that.')
        with self.tabs:
            atomic_write(editdoc.folder(self.repo, 'open.json'), json.dumps(got))
        return {}

    def pics(self, bundle):
        """Doc's `pics`: editpic's names as URLs. They have the token, for an <image> can send no header."""
        P, got = pic(), pic().pics(bundle)
        def to(v):
            if isinstance(v, dict):
                return {k: to(x) for k, x in v.items()}
            at = f'/pic/{bundle.map}/{got["stamp"]}/{v}' if v in P.PICTURES else f'/asset/{os.path.basename(v)}'
            return f'{at}?t={self.token}'
        return {k: to(v) if v and k not in ('stamp', 'size', 'css', 'glow', 'line_fade') else v for k, v in got.items()}

    def picture(self, key, stamp, name):
        """The file of a picture's URL, or None."""
        b = self.bundle(key)
        if JOB.fullmatch(f'{stamp}/{name}'):
            return os.path.join(self.jobs.folder(b.map), stamp, name)
        return pic().path(b, stamp, name)

    def doc(self, key, _=None):
        b = self.bundle(key)
        problems = []
        try:
            for line in alternate.ready(b):
                log.info(line)
        except SystemExit as e:
            problems.append(str(e))
        maps = self.maps()
        m = next(m for m in maps if m['map'] == key)
        base, draft = editdoc.read(b), editdoc.draft(b)
        problems += editdoc.problems(b)
        try:
            markers = editmarkers.shown(b, editdoc.data_of(editmarkers.path(b)))
        except (SystemExit, Exception) as e:
            markers = None
            problems.append(f'The markers cannot be shown: {e}')
        return {**{k: m[k] for k in ('map', 'name', 'line', 'alternate_of')}, 'alternates': [x['map'] for x in maps if x['alternate_of'] == key],
                'base': base, 'draft': draft and {**{k: draft[k] for k in ('state', 'base', 'at')}, 'rev': editdoc.rev(draft)},
                'behind': editdoc.behind(b, draft['base']) if draft else [],
                'drawn': self.drawn(b, base['state']), 'generated': editdoc.generated(b), 'pics': self.pics(b), 'markers': markers, 'problems': problems}

    def others(self, key, _):
        """The other pictures of a map that ours can be compared with."""
        got = editcompare.offers(self.bundle(key))
        for kind in got:
            for f in kind['floors']:
                f['url'] = f'/other/{key}/{kind["id"]}/{f["id"]}?t={self.token}'
        return {'kinds': got}

    def drawn(self, bundle, what):
        return pic().draw(bundle, labels=what.get('labels') or [], title=what.get('title'), compass=what.get('compass'), signs=what.get('signs'))

    def draw(self, key, body):
        return self.drawn(self.bundle(key), body)

    def crossed(self, key, body):
        stamp, arrows = body.get('stamp'), body.get('arrows')
        if not isinstance(stamp, str) or not isinstance(arrows, list):
            raise Refused(400, 'No red arrows came with that.')
        got = pic().crossed(self.bundle(key), stamp, arrows)
        if got is None:
            raise Refused(404, 'There is no such picture.')
        return {'crossed': got}

    def put_draft(self, key, body):
        try:
            return {'saved': editdoc.keep_draft(self.bundle(key), *state_of(body), *signed(body), body.get('over'))}
        except editdoc.Elsewhere as e:
            raise Refused(409, str(e), other=True, rev=e.rev) from None

    def drop_draft(self, key, body):
        editdoc.put_away(self.bundle(key), *signed(body or {}), (body or {}).get('over'))
        return {}

    def rebase(self, key, body):
        state, base = state_of(body)
        doc = self.doc(key)
        got, both = editdoc.rebase(state, base['state'], doc['base']['state'])
        return {'doc': doc, 'state': got, 'both': both}

    def save(self, key, body):
        b, who = self.bundle(key), body.get('who')
        was = editwork.before(b)
        try:
            wrote = editdoc.save(b, *state_of(body))
        except editdoc.Behind as e:
            raise Refused(409, str(e), files=e.files) from None
        log.info('%s: saved %s', key, ', '.join(wrote) or 'nothing new')
        try:
            editwork.saved(b, who if isinstance(who, str) else None, was)
        except OSError:                          # the map is saved, and only the filter of the list goes without it
            log.exception('%s: who saved it could not be kept', key)
        editdoc.put_away(b, *signed(body), body.get('over'))
        return {'doc': self.doc(key), **(self.compose(key) if body.get('compose') else {'job': None})}

    def compose(self, key, _=None):
        return {'job': self.jobs.start(self.bundle(key).map)}

    def sendable(self, _):
        return {'maps': editsend.sendable(self.repo, self.maps(), changed(self.repo), self.jobs.busy()), 'account': editsend.known(self.repo)}

    def account(self, body):
        return editsend.account(self.repo, body.get('login'))

    def send(self, body):
        keys, who = body.get('maps'), editsend.known(self.repo)
        if not isinstance(keys, list) or not all(isinstance(k, str) for k in keys):
            raise Refused(400, 'No list of maps came with that.')
        if not who:
            raise Refused(400, 'Say first which GitHub account is yours.')
        got = editsend.send(self.repo, self.maps(), lambda: changed(self.repo), keys, who, self.jobs.busy)
        log.info('sent %s as the branch %s', ', '.join(got['maps']), got['branch'])
        self.show(got['url'])
        return got

    def job(self, i, _):
        got = self.jobs.get(i)
        return got | {k: got[k] and f'{got[k]}?t={self.token}' for k in ('before', 'after')}


def state_of(body):
    """(state, base) of a request."""
    state, base = body.get('state'), body.get('base')
    if not isinstance(state, dict) or not isinstance(base, dict) or not isinstance(base.get('files'), dict) or not isinstance(base.get('state'), dict):
        raise Refused(400, 'The changes did not arrive whole. Nothing was written.')
    return state, base


def signed(body):
    """(the window a request came from, its number there); (None, None) of one that does not say."""
    by, n = body.get('by'), body.get('n')
    return (by, n) if isinstance(by, str) and by and isinstance(n, int) else (None, None)


# ---- the server -------------------------------------------------------------------------------------------------------------

CALLS = [(method, re.compile(url), what) for method, url, what in (
    ('GET', '/api/start', Editor.start), ('GET', '/api/lists', Editor.lists), ('POST', '/api/who', Editor.who), ('PUT', '/api/open', Editor.put_open),
    ('GET', f'/api/map/{MAP}', Editor.doc), ('GET', f'/api/others/{MAP}', Editor.others), ('PUT', f'/api/draft/{MAP}', Editor.put_draft), ('DELETE', f'/api/draft/{MAP}', Editor.drop_draft),
    ('POST', f'/api/rebase/{MAP}', Editor.rebase), ('POST', f'/api/draw/{MAP}', Editor.draw), ('POST', f'/api/crossed/{MAP}', Editor.crossed),
    ('POST', f'/api/save/{MAP}', Editor.save), ('POST', f'/api/compose/{MAP}', Editor.compose), ('GET', r'/api/job/(\d+)', Editor.job),
    ('GET', '/api/send', Editor.sendable), ('POST', '/api/account', Editor.account), ('POST', '/api/send', Editor.send))]
PIC = re.compile(rf'/pic/{MAP}/([\w-]+)/([\w-]+\.(?:png|webp))')
OTHER = re.compile(rf'/other/{MAP}/([a-z]+)/(\w+)')
JOB = re.compile(r'job-\d+/(?:before|after)\.webp')


def kept_token(repo):
    """The checkout's token, the same at every start: a page that was open when the editor stopped goes on with the next one, and what
    was not yet in its draft is not lost. Whoever can read the file can ask this server for the page too."""
    path = editdoc.folder(repo, 'token')
    got = (editdoc.data_of(path) or b'').decode('ascii', 'replace')
    if not re.fullmatch(r'[\w-]{32}', got):
        got = secrets.token_urlsafe(24)
        atomic_write(path, got)
    return got


def sign(repo):
    """What tells the server of one checkout from that of another."""
    return hashlib.sha256(os.path.realpath(repo).encode()).hexdigest()[:16]


def page(token):
    """(the page with its token, its Content-Security-Policy: the page's own scripts by their hash, and what this server serves)."""
    with open(PAGE, encoding='utf-8') as fh:
        text = fh.read().replace('__TOKEN__', token)
    own = ' '.join(f"'sha256-{base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()}'"
                   for s in re.findall(r'<script[^>]*>(.*?)</script>', text, re.S))
    return text.encode(), (f"default-src 'none'; script-src {own or chr(39) + 'none' + chr(39)}; style-src 'unsafe-inline'; "
                           "img-src 'self' data: blob:; font-src 'self'; connect-src 'self'; base-uri 'none'; form-action 'none'; "
                           "frame-ancestors 'none'")


class Handler(http.server.BaseHTTPRequestHandler):
    server_version, sys_version = 'remapster-edit', ''
    protocol_version = 'HTTP/1.1'
    disable_nagle_algorithm = True          # else an answer on a kept connection waits 40 ms for the browser's word

    def log_message(self, fmt, *args):
        pass

    def send(self, code, body, kind='application/json', cache='no-store', **headers):
        data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode()
        self.send_response(code)
        for k, v in {'Content-Type': kind, 'Content-Length': str(len(data)), 'Cache-Control': cache, 'X-Content-Type-Options': 'nosniff',
                     'Referrer-Policy': 'no-referrer', SIGN: self.server.editor.sign, **headers}.items():
            self.send_header(k, v)
        if self.close_connection:
            self.send_header('Connection', 'close')
        self.end_headers()
        self.wfile.write(data)

    def guard(self, given):
        """Refused unless the request is the page's own."""
        port = self.server.server_address[1]
        hosts = {f'127.0.0.1:{port}', f'localhost:{port}'}
        origin = self.headers.get('Origin')
        if self.headers.get('Host') not in hosts or origin is not None and origin not in {f'http://{h}' for h in hosts}:
            raise Refused(403, 'This server answers its own page only.')
        if given is not None and not hmac.compare_digest(given.encode('utf-8', 'replace'), self.server.editor.token.encode()):
            raise Refused(403, 'This page is not of this editor any more. Reload it: your drafts are kept.')

    def body(self):
        """The request's JSON, {} without one."""
        size = self.headers.get('Content-Length') or '0'
        if not size.isdigit() or int(size) > BODY or self.headers.get('Transfer-Encoding'):
            raise Refused(413, 'That is too much for one map.')
        data = self.rfile.read(int(size))
        self.close_connection = self.headers.get('Connection', '').lower() == 'close'
        try:
            got = json.loads(data or b'{}', parse_constant=lambda name: float('x' + name))      # NaN is no JSON: ValueError
        except ValueError:
            raise Refused(400, 'What the page sent cannot be read.') from None
        if not isinstance(got, dict):
            raise Refused(400, 'What the page sent cannot be read.')
        return got

    def file(self, path):
        """Send a picture or a font of this checkout."""
        real = os.path.realpath(path) if path else ''
        kind = TYPES.get(os.path.splitext(real)[1])
        data = editdoc.data_of(real) if kind and real.startswith(os.path.realpath(self.server.editor.repo) + os.sep) else None
        if data is None:
            raise Refused(404, 'There is no such picture.')
        self.send(200, data, kind, FOREVER)

    def answer(self):
        editor, u = self.server.editor, urllib.parse.urlsplit(self.path)
        path = urllib.parse.unquote(u.path)
        self.close_connection = True              # until the body is read: what is left of it is no request
        if self.command == 'GET' and path == '/':
            self.guard(None)
            text, policy = page(editor.token)
            return self.send(200, text, 'text/html; charset=utf-8', **{'Content-Security-Policy': policy})
        if self.command == 'GET' and path.startswith(('/pic/', '/asset/', '/other/')):
            self.guard(urllib.parse.parse_qs(u.query).get('t', [''])[0])
            self.body()
            other = OTHER.fullmatch(path)
            if other:
                got = editcompare.picture(editor.bundle(other[1]), other[2], other[3])
                if got is None:
                    raise Refused(404, 'There is no such picture.')
                return self.send(200, *got)
            m, asset = PIC.fullmatch(path), editor.assets.get(path[len('/asset/'):])
            return self.file(editor.picture(*m.groups()) if m else asset and os.path.join(editor.repo, asset))
        self.guard(self.headers.get(HEADER) or '')
        for method, url, what in CALLS:
            m = url.fullmatch(path)
            if m and method == self.command:
                return self.send(200, what(editor, *m.groups(), self.body()))
        raise Refused(404, 'The editor has no such call.')

    def handle_call(self):
        try:
            self.answer()
        except Refused as e:
            self.fail(e.code, str(e), **e.more)
        except (editdoc.Wrong, zonefile.NoMap) as e:
            self.fail(400, str(e))
        except editsend.Cannot as e:
            self.fail(409, str(e))
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):      # the page went away
            self.close_connection = True
        except (Exception, SystemExit) as e:      # the tools say what is wrong with a file by SystemExit
            if not isinstance(e, SystemExit):
                log.exception('%s %s', self.command, self.path.split('?')[0])
            self.fail(500, str(e) if isinstance(e, SystemExit) else f'Something went wrong in the editor: {type(e).__name__}: {e}')

    def fail(self, code, text, **more):
        with contextlib.suppress(OSError):
            self.send(code, {'error': text, **more})

    do_GET = do_PUT = do_POST = do_DELETE = handle_call


class Server(http.server.ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = not osys.WINDOWS      # there it would let two servers have one port

    def __init__(self, port, editor):
        super().__init__(('127.0.0.1', port), Handler)
        self.editor = editor
        self.url = f'http://127.0.0.1:{self.server_address[1]}/'

    def handle_error(self, request, client_address):
        """A page that is closed or loaded again drops what it asked for. That is no fault, and a traceback looks like a crash."""
        if not isinstance(sys.exc_info()[1], ConnectionError):
            super().handle_error(request, client_address)


# ---- the command ------------------------------------------------------------------------------------------------------------

def running(repo='.'):
    """The address of the editor of this checkout that is already there, or None."""
    try:
        url = json.loads(editdoc.data_of(editdoc.folder(repo, 'server.json')) or b'{}')['url']
        if not re.fullmatch(r'http://127\.0\.0\.1:\d+/', url):
            return None
        try:
            urllib.request.build_opener(urllib.request.ProxyHandler({})).open(url + 'api/lists', timeout=3)
        except urllib.error.HTTPError as e:       # it wants the token, and says whose it is
            return url if e.code == 403 and e.headers.get(SIGN) == sign(repo) else None
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return None


def missing():
    """What this computer lacks, as lines with the command that installs it."""
    from . import downloads
    out = []
    if not shutil.which('rsvg-convert'):
        out.append('rsvg-convert is missing: without it there are no pictures of the maps. Install it with `mg install rsvg`')
    fonts = downloads.fonts_missing()
    if fonts:
        out.append(f'These fonts of the maps are missing: {", ".join(fonts)}. A composed map would look wrong. Install them with `mg install fonts`')
    return out


def main(argv, repo='.'):
    p = argparse.ArgumentParser(prog='mapgen edit', description='Edit the labels, the title and the compass of finished maps in the browser.')
    p.add_argument('maps', nargs='*', help='maps to open: 230, 9/3')
    p.add_argument('--port', type=int, help=f'the port of the page (default: {PORT}, or any free one)')
    p.add_argument('--compose', metavar='MAP', help=argparse.SUPPRESS)       # the process of a job (Jobs)
    p.add_argument('--no-browser', action='store_true', help='only print the address')
    a = p.parse_args(argv)
    if a.compose:
        print(compose(Bundle(a.compose, repo)))
        return 0
    logging.basicConfig(level=logging.INFO, format='%(asctime)s %(message)s', datefmt='%H:%M:%S')
    keys = [zonefile.told(m, repo, build=False) for m in a.maps]
    editor = Editor(repo, show=None if a.no_browser else webbrowser.open)
    for k in keys:
        if not any(m['map'] == k for m in editor.maps()):
            raise SystemExit(f'{k} is no finished map: the editor needs its drawing and its map.svg')
    if keys:
        editor.put_open({'open': list(dict.fromkeys([*editor.open(), *keys]))})
        atomic_write(editdoc.folder(repo, 'show.json'), json.dumps(keys[0]))
    show = lambda url: None if a.no_browser else threading.Thread(target=webbrowser.open, args=(url,), daemon=not there).start()
    there = running(repo)
    if there:
        print(f'The editor is already open: {there}')
        show(there)
        return 0
    for line in missing():
        print(line)
    try:
        server = Server(PORT if a.port is None else a.port, editor)
    except OSError as e:
        if a.port is not None:
            raise SystemExit(f'The port {a.port} cannot be used: {e}') from None
        server = Server(0, editor)
    note = editdoc.folder(repo, 'server.json')
    atomic_write(note, json.dumps({'url': server.url, 'pid': os.getpid()}))
    print(f'The map editor: {server.url}\nClose this window or press Ctrl+C to stop.', flush=True)
    show(server.url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('Stopped. What was not saved is kept as a draft.')
    finally:
        server.server_close()
        with contextlib.suppress(OSError):
            os.remove(note)
    return 0
