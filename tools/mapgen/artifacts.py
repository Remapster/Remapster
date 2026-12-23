"""The scripts and data files the roles made in a run, and the run's record, in git with the map (SPEC.md section 34; Akaden,
2026-12-23). Our own code.

    zones/<zone>/<id>/mapgen-artifacts/run.json           the record of the last run (`record`)
    zones/<zone>/<id>/mapgen-artifacts/<role>/...         what the role's session made in scratch/, as it was at the end
    zones/<zone>/mapgen-artifacts/                        the same of the zone review

The debrief writes and commits them (`collect`, debrief._go_on), also when it broke. No session is asked, and nothing waits for
them: a file or a map that cannot be collected is a line. A role that ran again replaces its own files; those of a role that did
not run stay. `mapgen artifacts <map>` does the same by hand, without a commit, for a run that ended before 2026-12-23.

**What is taken** (`_gather`): text the role made. Not what mg writes in scratch/ (MADE_BY_MG), not a file that is also elsewhere
in the sandbox (a copy of an input or of an output), no whole SVG (copies of the drawing), no picture or binary file, and no
name that git ignores in zones/: .gitignore lists the names of the game's own data. FILE_MAX and MAP_MAX keep dumps out; what is
too large is named in the run's output and in the record.

**Nothing personal** (`Private`): paths into the sandbox become relative, those of the checkout, the work root and a home folder
begin with [repo], [work] and ~; email addresses, session ids, the account's and the computer's name go. Names of files too: one
that has any of it is left out.

**The next run** (`place`): a new sandbox gets the role's own files in mapgen-artifacts/, and its first message says so in a
line. They are the role's to read or not. MANIFEST.txt does not list them, so they are no input: they make nothing stale, are no
change, and no check looks at what is in them. `mapgen fresh` removes the folder (`fresh`, `fresh_zone`).
"""
import argparse
import contextlib
import copy
import getpass
import json
import logging
import os
import platform
import re
import subprocess
import tempfile

from . import history as H
from . import osys
from . import session as SN
from .imgio import atomic_write

log = logging.getLogger('mapgen')

FOLDER = 'mapgen-artifacts'
RECORD = 'run.json'
FORMAT = 'remapster-run-record/1'
FILE_MAX, MAP_MAX = 100_000, 500_000        # bytes, of a file and of a map's files together
MADE_BY_MG = ('cover-history', 'probe.txt')         # in scratch/: extract_tools.history_dir, `extract probe`
SCRIPTS = ('.py', '.sh', '.js', '.mjs', '.ps1', '.bat', '.cmd', '.awk', '.sed', '.jq', '.pl', '.rb')     # first in line for room
OTHER = re.compile(r'\.(?:png|webp|jpe?g|gif|bmp|tiff?|ico|pdf|npy|npz|pkl|bin|dat|gz|xz|zip|7z|tar|pyc|so|dll|exe|db|sqlite|'
                   r'obj|ply|stl|glb|gltf|tmp\d+)$', re.I)       # pictures, binary files, 3D geometry, a torn write
DRAWN = re.compile(r'img[\\/]+maps|assets[\\/]+examples|art\.png', re.I)          # the hand-drawn maps
WINDOWS_BAD = re.compile(r'[<>:"\\|?*\x00-\x1f]|[. ]$|^(?:con|prn|aux|nul|com\d|lpt\d)(?:\.|$)', re.I)     # no checkout there
NAME_MAX = 120                              # characters of a file's path below the role's folder


# ---- nothing personal -----------------------------------------------------------------------------------------------------

_SEP = r'[\\/]{1,4}'                       # not +: a long line must not take minutes
_NAME = r'[^\\/\s"\'`<>|:*?()\[\]{},;=$]+'
HOME = re.compile(rf'(?<![\w.~])(?:(?:/var)?/home/({_NAME})|/Users/({_NAME})|(?:(?:/mnt)?/[a-z]/Users/|[a-z]:{_SEP}Users{_SEP})'
                  rf'([^\\/:*?"\'<>|\r\n]{{1,40}}(?=[\\/])|{_NAME}))', re.I)                 # on Windows with spaces
ROOT = re.compile(r'(?<![\w.~/])/root(?![\w-])')
PROJECT = re.compile(r'(?<![\w-])(?:-(?:home|Users)|[A-Z]--Users)-[\w.-]+')       # ~/.claude/projects: a path with - for /
SYSTEM = re.compile(r'(?:file:/+)?~/|/(?:usr|etc|dev|proc|tmp|var|opt|nix|snap|app|build)/|[A-Za-z]:\\+\w?$')   # says nothing of a person
SHARE = re.compile(r'\\{4}[\w.-]+\\\\|\\\\[\w.-]+\\\w')               # \\server\share, not the \\n or \\d of a script
COMMON = {'root', 'user', 'users', 'admin', 'administrator', 'runner', 'home', 'public', 'default', 'guest', 'ubuntu', 'shared',
          'localhost', 'remapster', 'mapgen', 'claude', 'python', 'test', 'map', 'zone'}       # account names that are words here


def _path_re(path):
    """The path as it may stand in a text or a script: either slash, doubled in a string, C: also as /c."""
    drive, rest = os.path.splitdrive(path)
    if re.match(r'[A-Za-z]:', path) and not drive:                      # a path of Windows, seen elsewhere
        drive, rest = path[:2], path[2:]
    body = _SEP.join(map(re.escape, filter(None, re.split(r'[\\/]+', rest))))
    head = rf'(?:{re.escape(drive)}|(?:/mnt)?/{re.escape(drive[0])})' if drive[1:] == ':' else ''
    return re.compile(rf'(?<![\w.~]){head}{_SEP}{body}(?![\w-])', re.I if drive else 0)


class Private:
    """Takes out of a text what is of the computer or the person (`clean`): of the map's run `doc` in the sandbox `box`."""
    def __init__(self, b, doc, box):
        from .bundle import local_settings, work_root
        try:
            st = local_settings(b.repo)
        except Exception:                         # noqa: BLE001 - settings nobody can read name nobody
            st = {}
        self.ids = sorted({str(i) for r in doc.get('roles', {}).values() for i in (r.get('session'), r.get('agent_id'), *(
            x for e in r.get('runs', []) for x in (e.get('account'), *((t.get('session_total') or {}).get('session') for t in (
                e, *(e.get('parts') or []), *e.get('failed_launches', [])))))) if i})
        zone, name = b.map.split('/')[0], os.path.basename(box)
        self.box = _path_re(os.path.abspath(box))
        # of a run that has moved since, or of another computer; the lookbehind: from the start of a word only
        self.moved = re.compile(rf'(?<![^\s"\'`<>|=(,;:])(?:[a-z]:)?[^\s"\'`<>|=(,;:]*{_SEP}runs{_SEP}{zone}{_SEP}(?:\.?\w+){_SEP}{re.escape(name)}(?![\w-])', re.I)
        self.places = []
        for path, by in ((b.repo, '[repo]'), (work_root(b.repo), '[work]'), (os.path.expanduser('~'), '~')):
            path = os.path.abspath(path)
            if len(re.split(r'[\\/]+', path.strip('\\/'))) > 1 or by == '[work]':       # /root is no unusual word: ROOT
                self.places.append((_path_re(path), by))
        users = {os.path.basename(os.path.expanduser('~')), *(m[m.lastindex] for m in HOME.finditer(json.dumps(doc, ensure_ascii=False)))}
        with contextlib.suppress(Exception):      # an account without a name
            users.add(getpass.getuser())
        public = COMMON | {str(st.get(k) or '').strip().casefold() for k in ('editor', 'bot')}      # in git by their own wish
        words = [(u, '[user]') for u in users] + [(h, '[computer]') for h in {platform.node(), platform.node().split('.')[0]}] + \
            [(str(st.get('editorName') or ''), '[name]')]
        self.words = [(re.compile(rf'(?<![^\W_]){re.escape(w)}(?![^\W_])', re.I), by)
                      for w, by in sorted(words, key=lambda x: -len(x[0])) if len(w) > 2 and w.casefold() not in public]

    def clean(self, text):
        relative = lambda p, text: p.sub('.', re.sub(rf'(?:{p.pattern}){_SEP}(?=[\w.])', '', text, flags=p.flags))
        text = relative(self.box, text)
        for p, by in self.places:
            text = p.sub(lambda m, by=by: by, text)
        text = relative(self.moved, ROOT.sub('~', HOME.sub('~', text)))
        text = PROJECT.sub('[path]', text)
        text = H.anonymous(text, self.ids)
        for p, by in self.words:
            text = p.sub(lambda m, by=by: by, text)
        return H.PATH.sub(lambda m: m[0] if SYSTEM.match(m[0]) or m[0][0] == '\\' and not SHARE.match(m[0]) else '[path]', text)


# ---- the files of a role ----------------------------------------------------------------------------------------------------

def _copies(b, role, box, sizes):
    """The hashes of everything in the sandbox beside scratch/ that has one of these sizes, and of all mg ever placed there."""
    from .sandbox import PREVIOUS, sha
    out = {h for hs in SN.written(b, role).values() for h in hs}
    for d, dirs, files in os.walk(box):
        if d == box:
            dirs[:] = [n for n in dirs if n not in ('scratch', 'views', 'preview', '.git', FOLDER)]
        for n in files:
            p = os.path.join(d, n)
            with contextlib.suppress(OSError):
                if os.path.getsize(p) in sizes:
                    out.add(sha(p))
    return out


def _text(data):
    """The file's text with LF line ends, or None when it is no text."""
    if data[:2] in (b'\xff\xfe', b'\xfe\xff'):                          # what PowerShell's > writes
        return data.decode('utf-16').replace('\r\n', '\n')
    if b'\0' in data:
        return None
    try:
        return data.decode('utf-8-sig').replace('\r\n', '\n')
    except UnicodeDecodeError:
        return None


def _bad_name(rel):
    from .sandbox import _bad_names
    return bool(_bad_names([rel], None, writable=True)) or DRAWN.search(rel) or len(rel) > NAME_MAX or \
        any(WINDOWS_BAD.search(p) or p.startswith('.') for p in rel.split('/'))


def _gather(b, role, private, problems):
    """([(rel, text)], [(rel, bytes)] too large) of what the role made in scratch/. A file that cannot be read goes to
    `problems`."""
    from .sandbox import folder_of, sha
    box = folder_of(b, role)
    top, found = os.path.join(box, 'scratch'), []
    for d, dirs, files in os.walk(top):
        dirs[:] = sorted(n for n in dirs if n != '__pycache__' and not n.startswith('.') and not os.path.islink(os.path.join(d, n))
                         and not (d == top and n in MADE_BY_MG))
        names = {os.path.splitext(n)[0] for n in files if OTHER.search(n)}
        for n in sorted(files):
            p = os.path.join(d, n)
            rel = os.path.relpath(p, top).replace(os.sep, '/')
            if rel in MADE_BY_MG or OTHER.search(n) or os.path.islink(p) or n.endswith('.json') and n[:-5] in names:
                continue                          # the last: a picture's sidecar, from xi or mg view
            with contextlib.suppress(OSError):
                if os.path.isfile(p) and os.path.getsize(p):
                    found.append((rel, p, os.path.getsize(p)))
    copies, out, large, seen = _copies(b, role, box, {s for _, _, s in found}), [], [], set()
    for rel, p, size in found:
        try:
            if _bad_name(rel) or private.clean(rel) != rel:
                problems.append(f'{role}/{private.clean(rel)}: its name cannot be in git')
                continue
            if size > 4 * FILE_MAX:               # its head says whether it is text
                with open(p, 'rb') as fh:
                    head = fh.read(8000)
                if b'\0' not in head and b'<svg' not in head[:2000]:
                    large.append((rel, size))
                continue
            with open(p, 'rb') as fh:
                text = _text(fh.read())
            if text is None or not text.strip() or re.search(r'<svg[\s>]', text[:2000]) and not rel.endswith(SCRIPTS) or \
                    'data:image/' in text or sha(p) in copies or rel.casefold() in seen:
                continue
            if DRAWN.search(text):
                problems.append(f'{role}/{rel}: it names the folders of the hand-drawn maps')
                continue
            text = private.clean(text)
            n = len(text.encode('utf-8'))
            if n > FILE_MAX:
                large.append((rel, n))
                continue
            seen.add(rel.casefold())              # one of the two could not be checked out on Windows
            out.append((rel, text))
        except (OSError, ValueError) as e:
            problems.append(f'{role}/{rel}: {type(e).__name__}')
    return out, large


def _ignored(b, rels):
    """Those of the paths below the map's mapgen-artifacts/ that git ignores: `git add` would leave them out without a word."""
    at = {os.path.relpath(os.path.join(b.zone, FOLDER, r), b.repo).replace(os.sep, '/'): r for r in rels}
    if not at:
        return set()
    p = subprocess.run(['git', '-C', b.repo, 'check-ignore', '--no-index', '-z', '--stdin'], input='\0'.join(at).encode('utf-8'),
                       capture_output=True)
    return {at[x] for x in p.stdout.decode('utf-8', 'replace').split('\0') if x in at} if p.returncode == 0 else set()


# ---- the record of the run --------------------------------------------------------------------------------------------------

def began(doc):
    """When the run began, its name; of one from before run.json said so: its first agent-in or step."""
    first = [x['runs'][0]['start'] for x in doc.get('roles', {}).values() if x.get('runs')] + [x['start'] for x in doc.get('steps', [])]
    return doc.get('started') or min(first, default=None)


def _result(b, rel):
    """claude's result of a session, {} without one."""
    try:
        with open(os.path.join(b.root, rel), encoding='utf-8') as fh:
            got = json.load(fh)
        return got if isinstance(got, dict) else {}
    except (OSError, ValueError, TypeError):
        return {}


def _tokens(usage, got):
    """Tokens by kind; `thinking` is a part of `output`. None where nobody counted."""
    if not usage:
        return None
    more = ((got.get('usage') or {}).get('output_tokens_details') or {}).get('thinking_tokens')
    return {'input': usage.get('input_tokens', 0), 'cache_write': usage.get('cache_creation_input_tokens', 0),
            'cache_read': usage.get('cache_read_input_tokens', 0), 'output': usage.get('output_tokens', 0), 'thinking': more}


def _model(got):
    used = got.get('modelUsage') or {}
    return max(used, key=lambda m: (used[m] or {}).get('costUSD') or 0, default=None)


_sec = lambda ms: None if ms is None else round(ms / 1000, 1)
_usd = lambda v: None if v is None else round(v, 4)


def _sessions(b, doc, clean):
    """A row per start of a session that ended: a round has a second one (`part` 2) when it was sent back for the rest."""
    out = []
    for role, x in doc.get('roles', {}).items():
        for e, (api, usd) in zip(x.get('runs', []), SN.spent(x.get('runs', []))):
            for i, p in enumerate(e.get('parts') or [{**e, 'duration_api_ms': api, 'cost_usd': usd}]):
                got = _result(b, p.get('result'))
                crashed = []
                for f in e.get('failed_launches', []) if not i else []:
                    tried = _result(b, f'{f["files"]}.json') if f.get('files') else {}
                    crashed.append({'start': f.get('start') or f.get('at'), 's': f.get('wall_s'), 'cost_usd': _usd(f.get('cost_usd')),
                                    'estimated': bool(f.get('cost_estimated')), 'turns': tried.get('num_turns'),
                                    'tokens': _tokens(f.get('usage') or tried.get('usage'), tried), 'limit': bool(f.get('limit')),
                                    'why': clean(' '.join(str(f.get('why')).split()))[:160]})
                out.append({'role': role, 'round': e.get('round'), 'part': i + 1, 'why': clean(e['why']) if e.get('why') else None,
                            'new_session': bool(e.get('new_session') or e.get('fresh') or e.get('round') == 0) and not i,
                            'model': _model(got), 'start': p.get('start') if i else e.get('launched_at') or e.get('start'),
                            's': p.get('wall_s'), 'api_s': _sec(p.get('duration_api_ms')), 'turns': p.get('num_turns'),
                            'tokens': _tokens(p.get('usage'), got), 'cost_usd': _usd(p.get('cost_usd')),
                            'refused': bool(e.get('refused')), 'crashed': crashed})
    return sorted(out, key=lambda r: r['start'] or '')


def _rounds(b, doc):
    """The reviews, with what each left open and the role it sent the map back to; a zone review's, with the maps it sent back."""
    if '/' not in b.map:
        from . import findings as F
        from .sandbox import ZONE_REVIEWER
        mine = {(e.get('loop'), e.get('review')) for e in doc['roles'].get(ZONE_REVIEWER, {}).get('runs', [])}
        return [{'loop': x.get('loop'), 'round': x.get('round'), 'open': None, 'sent_back_to': None, 'maps_sent_back':
                 sorted(x.get('sent') or {}), 'sends': None, 'cells_needed': None, 'cells_opened': None}
                for x in F.load(b).get('rounds', []) if (x.get('loop'), x.get('round')) in mine]
    return [{'loop': x.get('loop', 1), 'round': x.get('n'), 'open': {{'med': 'medium'}.get(k, k): v for k, v in (
        (x.get('review') or {}).get('counts') or {}).items()}, 'sent_back_to': (x.get('route') or {}).get('first'), 'maps_sent_back': None,
        'sends': x.get('sends', 1), 'cells_needed': (x.get('cells') or {}).get('needed'),
        'cells_opened': (x.get('cells') or {}).get('opened')} for x in doc.get('rounds', [])]


def record(b, doc, clean, how, at, debrief=None):
    """The run for later studies of tokens and time. A field that is not known is null; one is only ever added, or FORMAT
    goes up. Seconds are of the clock, times are the computer's own."""
    from . import progress
    steps = [x for x in doc.get('steps', []) if not (debrief and x.get('step') == 'debrief' and x.get('part') == debrief['part'])]
    keep = ('role', 'start', 's', 'ok', 'parts', 'cost_usd', 'sessions', 'from_reports', 'part')
    end = doc.get('end') or {}
    if not end and '/' in b.map:
        from . import review as R
        with contextlib.suppress(Exception, SystemExit):
            end = {'how': R.record(b)['loops'][-1]['end']['how']}
    notes = None
    with contextlib.suppress(Exception):
        notes = progress.totals(b.root)
    return {'format': FORMAT, 'map': b.map, 'run': began(doc), 'ended': end.get('at') or at, 'outcome': how,
            'end': clean(str(end['how'])) if end.get('how') else None, 'mapgen': (doc.get('base') or '')[:8] or None,
            'launcher': doc.get('launcher'), 'sessions': _sessions(b, doc, clean),
            'steps': [{'step': x['step'], **{k: x[k] for k in keep if k in x}} for x in [*steps, *([debrief] if debrief else [])]],
            'rounds': _rounds(b, doc),
            'progress_notes': {'calls': notes['calls'], 's': round(notes['s'], 1), 'cost_usd': _usd(notes['cost_usd'])} if notes else None}


def _record_text(doc):
    """JSON with a line per session, step, round and role, so that a person can read it and git compare it."""
    line = lambda v: json.dumps(v, ensure_ascii=False)
    rows = []
    for k, v in doc.items():
        if v and k in ('sessions', 'steps', 'rounds'):
            rows.append(f'{line(k)}: [\n' + ',\n'.join('  ' + line(x) for x in v) + '\n ]')
        elif v and k == 'files':
            rows.append(f'{line(k)}: {{\n' + ',\n'.join(f'  {line(r)}: {line(x)}' for r, x in v.items()) + '\n }')
        else:
            rows.append(f'{line(k)}: {line(v)}')
    return '{\n ' + ',\n '.join(rows) + '\n}\n'


def read_record(folder):
    """run.json of a mapgen-artifacts/ folder; {} when there is none that can be read."""
    try:
        with open(os.path.join(folder, RECORD), encoding='utf-8') as fh:
            doc = json.load(fh)
        return doc if isinstance(doc, dict) and isinstance(doc.get('files'), dict) else {}
    except (OSError, ValueError):
        return {}


# ---- collecting ------------------------------------------------------------------------------------------------------------

def collect(b, how, at=None, debrief=None):
    """Write the map's (or zone's) mapgen-artifacts/ from its run folder. Returns (the folder, or None when nothing was written;
    what there is to say). Never raises: what cannot be collected holds up no run. `how`: ended or failed. `at`: when it ended,
    and `debrief`: its step, when run.json does not say so yet."""
    try:
        return _collect(b, how, at or SN.now(), debrief)
    except (Exception, SystemExit) as e:          # noqa: BLE001
        said = f'{b.map}: {FOLDER} not collected, the run goes on without: {type(e).__name__}: {e}'
        log.warning(said)
        return None, [said]


def _collect(b, how, at, debrief):
    from .sandbox import ROLES, folder_of
    doc = SN.load(b)
    roles = [r for r in ROLES if doc.get('roles', {}).get(r, {}).get('runs')]
    if not roles or not os.path.isdir(b.zone):    # no session had anything to do
        return None, []
    dest, run, problems, out = os.path.join(b.zone, FOLDER), began(doc), [], []
    had = read_record(dest)
    files, new = {r: x for r, x in had.get('files', {}).items() if r in ROLES and isinstance(x, dict)}, []
    for role in roles:
        if (files.get(role) or {}).get('run', '') > run:                # by hand, from an older run
            continue
        got, large = _gather(b, role, Private(b, doc, folder_of(b, role)), problems)
        worked = any(e.get('finished') or e.get('end') for e in doc['roles'][role]['runs'])
        if not (got or large or worked) and role in files:              # it never came to work: what it had stays
            continue
        files[role] = {'run': run, 'files': {}, 'too_large': dict(large)}
        new += [(role, rel, text) for rel, text in got]
    ignored = _ignored(b, [f'{role}/{rel}' for role, rel, _ in new])
    problems += [f'{x}: .gitignore keeps such names out of zones/' for x in sorted(ignored)]
    room = MAP_MAX - sum(n for x in files.values() for n in x.get('files', {}).values())
    size = lambda x: len(x[2].encode('utf-8'))
    for role, rel, text in sorted(new, key=lambda x: (not x[1].endswith(SCRIPTS), size(x), x[:2])):
        n = size((role, rel, text))
        if f'{role}/{rel}' in ignored:
            continue
        if n > room:
            files[role]['too_large'][rel] = n
            continue
        try:
            atomic_write(os.path.join(dest, role, *rel.split('/')), text)
            files[role]['files'][rel] = n
            room -= n
        except OSError as e:
            problems.append(f'{role}/{rel}: {e.strerror or type(e).__name__}')
    for role, x in files.items():
        x['files'], x['too_large'] = (dict(sorted(x.get(k, {}).items())) for k in ('files', 'too_large'))
        if x['run'] == run:
            _drop_others(os.path.join(dest, role), set(x['files']))
    clean = Private(b, doc, b.root).clean
    head = {k: v for k, v in had.items() if k not in ('files', 'fresh')} if (had.get('run') or '') > run else \
        record(b, doc, clean, how, at, debrief)
    kept = {'fresh': had['fresh']} if had.get('fresh') and not any(x['run'] == run for x in files.values()) else {}
    atomic_write(os.path.join(dest, RECORD), _record_text({**head, 'files': dict(sorted(files.items())), **kept}))
    mine = {r: x for r, x in files.items() if x['run'] == run}
    n, total = sum(len(x['files']) for x in mine.values()), sum(s for x in mine.values() for s in x['files'].values())
    out.append(f'{b.map}: {FOLDER}: {n} files of the roles, {total / 1000:.0f} KB, and the run\'s record')
    large = [f'{r}/{rel} ({s / 1000:.0f} KB)' for r, x in mine.items() for rel, s in x['too_large'].items()]
    if large:
        out.append(f'{b.map}: {FOLDER}: left out for their size: {", ".join(large)}')
    for x in problems:
        log.warning(f'{b.map}: {FOLDER}: left out: {x}')
    return dest, out


def _drop_others(folder, keep):
    """Remove the files of a role's earlier run, and the folders that are empty then."""
    for d, _, files in os.walk(folder, topdown=False):
        for n in files:
            p = os.path.join(d, n)
            if os.path.relpath(p, folder).replace(os.sep, '/') not in keep:
                with contextlib.suppress(OSError):
                    osys.remove(p)
        with contextlib.suppress(OSError):        # not empty
            os.rmdir(d)


# ---- the next run ------------------------------------------------------------------------------------------------------------

def place(b, role, folder, run=None):
    """Put the role's files of an earlier run into its new sandbox `folder`, but not those of the run `run`, which is still its
    own. Returns what its first message says of them, {run: date, files: n}, or None. Never raises."""
    from .sandbox import TRACES
    try:
        src = os.path.join(b.zone, FOLDER)
        was, n = read_record(src).get('files', {}).get(role), 0
        if not was or was.get('run') == run:
            return None
        for d, _, files in os.walk(os.path.join(src, role)):
            for name in files:
                rel = os.path.relpath(os.path.join(d, name), os.path.join(src, role)).replace(os.sep, '/')
                if _bad_name(rel):
                    continue
                with open(os.path.join(d, name), encoding='utf-8') as fh:
                    atomic_write(os.path.join(folder, FOLDER, *rel.split('/')), TRACES.sub('[...]', fh.read()))
                n += 1
        return {'run': str(was.get('run'))[:10], 'files': n} if n else None
    except Exception as e:                        # noqa: BLE001 - they are optional
        log.warning(f'{b.map}: {FOLDER} not given to the {role}: {type(e).__name__}: {e}')
        with contextlib.suppress(OSError):
            osys.rmtree(os.path.join(folder, FOLDER))
        return None


def line(e):
    """The line on them in the role's first message, as a list."""
    x = e.get('artifacts')
    return [f'{FOLDER}/: scripts and data files your role made in the run of {x["run"]}. Reading them is optional; they may be '
            'out of date or wrong.'] if x else []


def fresh(b):
    """`mapgen fresh`: the next run starts without them; git has them. Returns whether there were any."""
    p = os.path.join(b.zone, FOLDER)
    if not os.path.isdir(p):
        return False
    osys.rmtree(p)
    return True


def fresh_zone(b):
    """The same `mapgen fresh` for the zone reviewer's: they go once every drawn map of the zone was made fresh after them, as
    its history does. Returns the paths to commit."""
    from .zonerun import ZoneBundle, maps_of
    zone = b.map.split('/')[0]
    folder = os.path.join(os.path.dirname(b.zone), FOLDER)
    doc = read_record(folder)
    if not doc:
        return []
    done = sorted({*doc.get('fresh', []), b.map})
    if {x.map for x in maps_of(zone, b.repo)} <= set(done):
        fresh(ZoneBundle(zone, b.repo))
    else:
        atomic_write(os.path.join(folder, RECORD), _record_text({**doc, 'fresh': done}))
    rel = os.path.relpath(folder, b.repo).replace(os.sep, '/')
    known = subprocess.run(['git', '-C', b.repo, 'ls-files', '--', rel], capture_output=True).stdout
    return [rel] if known or os.path.isdir(folder) else []


# ---- by hand -----------------------------------------------------------------------------------------------------------------

def _archives(b):
    """The archives of the map's (or zone review's) runs, the oldest first."""
    from . import archive
    folder, zone = archive.archive_dir(b.repo), b.map.split('/')[0]
    of_zone = re.compile(rf'\d{{4}}-\d\d-\d\d-{zone}-zone(?:-[\w.-]+)?\.tar\.xz')
    mine = lambda n: archive.map_of(n, b.repo) == b.map if '/' in b.map else of_zone.fullmatch(n)
    number = lambda n: int((re.fullmatch(r'[\d-]{10}-\d+-\w+-(\d+)\.tar\.xz', n) or [0, 1])[1])
    return [os.path.join(folder, n) for n in sorted(filter(mine, os.listdir(folder) if os.path.isdir(folder) else []),
                                                    key=lambda n: (n[:10], number(n)))]


def _unpack(path, to):
    """What `collect` reads of an archived run, into the folder `to`: no pictures, views or repositories."""
    from . import archive
    with archive._reading(path) as tf:
        for m in tf:
            parts = m.name.split('/')[2:]         # <zone>/<id>/
            if not m.isfile() or not parts or any(p in ('', '.', '..') or ':' in p or '\\' in p for p in parts) or \
                    {'.git', 'views', 'preview', '__pycache__'} & set(parts) or OTHER.search(parts[-1]) and 'scratch' not in parts[1:2]:
                continue
            p = os.path.join(to, *parts)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, 'wb') as fh, tf.extractfile(m) as src:
                fh.write(b'' if OTHER.search(parts[-1]) else src.read())      # a picture's name alone, for its sidecar


def _over(b):
    """(how the run in b.root ended: ended or failed; when, if run.json does not say). None while it is not over."""
    from . import zonerun
    doc = SN.load(b)
    if doc.get('state') == 'ended' and (doc.get('debrief') or {}).get('state') not in ('due', 'running'):
        last = max((e.get('end') or e.get('finished') or '' for r in doc.get('roles', {}).values() for e in r.get('runs', [])), default='')
        return 'failed' if str((doc.get('end') or {}).get('how')).startswith('closed before') else 'ended', last or None
    if '/' not in b.map and os.path.exists(os.path.join(b.root, zonerun.FILE)):       # of before 2026-12-22
        with open(os.path.join(b.root, zonerun.FILE), encoding='utf-8') as fh:
            run = json.load(fh)
        return ('ended', run.get('ended')) if run.get('state') == 'ended' else None
    return None


def by_hand(b, source=None):
    """Collect for a run that is over, from its run folder, else its newest archive, or from `source` (a folder or an archive).
    Reads the run only and commits nothing. Returns the lines to print; SystemExit when there is no such run."""
    source = source or (b.root if os.path.exists(SN.path(b)) else next(reversed(_archives(b)), None))
    if not source or not os.path.exists(source):
        raise SystemExit(f'{b.map}: {source or "no run and no archive of one"}{" is not there" if source else ""}')
    with tempfile.TemporaryDirectory() as tmp:
        b = copy.copy(b)
        b.root = source
        if not os.path.isdir(source):
            b.root = os.path.join(tmp, 'run')
            _unpack(source, b.root)
        if not os.path.exists(SN.path(b)):
            raise SystemExit(f'{b.map}: {source} has no {SN.RUN}')
        if SN.load(b).get('map') not in (b.map, None) and not re.search(r'map\d', str(SN.load(b)['map'])):
            raise SystemExit(f'{b.map}: {source} is a run of {SN.load(b)["map"]}')
        over = _over(b)
        if not over:
            raise SystemExit(f'{b.map}: its run is not over; its debrief collects them')
        dest, out = collect(b, *over)
        return out or [f'{b.map}: no session worked in it: nothing to collect']


def main(argv):
    from . import zonerun
    from .bundle import Bundle
    p = argparse.ArgumentParser(prog='mapgen artifacts', description='Write zones/<zone>/<id>/mapgen-artifacts/ from a run that is '
                                'over (SPEC 34). A run does it itself; this is for those of before 2026-12-23. It commits nothing.')
    p.add_argument('maps', nargs='+', help='maps (246, 9/3), or a zone with several maps: its zone review and every map with a run '
                                           'or an archive')
    p.add_argument('--from', dest='source', help='the run folder or archive (.tar.xz) to read, for one map; default: the run folder, '
                                                 'else the newest archive')
    a = p.parse_args(argv)
    if a.source and len(a.maps) > 1:
        p.error('--from goes with one map')
    code = 0
    for key in a.maps:
        units = [Bundle(key)] if not zonerun.is_zone(key) else [zonerun.ZoneBundle(key)]
        if zonerun.is_zone(key) and not a.source:
            units = [u for u in [*units, *zonerun.maps_of(key)] if os.path.exists(SN.path(u)) or _archives(u)]
        for b in units:
            try:
                print('\n'.join(by_hand(b, os.path.abspath(a.source) if a.source else None)))
            except SystemExit as e:
                print(e)
                code = 1
    return code
