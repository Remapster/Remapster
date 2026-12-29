"""The scripts and data files the roles made in a run, and the run's record, in git with the map: zones/<zone>/<id>/
mapgen-artifacts/<role>/... and run.json, for a zone review in zones/<zone>/ (SPEC.md section 34; Akaden, 2026-12-23). Our own code.

The debrief collects them (debrief._go_on), also when it broke: `gather` reads, before the commit lock is taken, and `write` only
writes. Nothing waits for them, and neither raises: what cannot be collected is a line. `place` gives a role its own files of an
earlier run, which are no input: MANIFEST.txt does not list them and no check reads them.
"""
import argparse
import builtins
import contextlib
import copy
import getpass
import json
import keyword
import logging
import os
import platform
import re
import shutil
import subprocess

from . import history as H
from . import osys
from . import session as SN
from .imgio import atomic_write

log = logging.getLogger('mapgen')

FOLDER = 'mapgen-artifacts'
RECORD = 'run.json'
FORMAT = 'remapster-run-record/1'
FILE_MAX, MAP_MAX = 100_000, 500_000        # bytes, of a file and of a map's files together
COUNT = 100                                 # files of a role that are looked at, the scripts first, then the small ones
NAMED = 10                                  # of the files left out, the others are counted
# in scratch/: extract_tools.history_dir, `extract probe`, the full texts of long outputs (agent/ximap.FULL)
MADE_BY_MG = ('cover-history', 'probe.txt', 'full')
SCRIPTS = ('.py', '.sh', '.js', '.mjs', '.ps1', '.bat', '.cmd', '.awk', '.sed', '.jq', '.pl', '.rb')
PACKAGES = ('__pycache__', 'venv', 'site-packages', 'node_modules')
OTHER = re.compile(r'\.(?:png|webp|jpe?g|gif|bmp|tiff?|ico|p[bgnp]m|x[bp]m|svgz|b64|pdf|npy|npz|pkl|bin|dat|gz|xz|zip|7z|tar|pyc|so|'
                   r'dll|exe|db|sqlite|obj|off|ply|stl|dae|fbx|wkt|glb|gltf|tmp\d+)$', re.I)     # pictures, binary files, 3D geometry
PICTURE = re.compile(r'data:image/|[A-Za-z\d+/]{1000}')                           # in base64
NEVER = re.compile(r'^(?:claude(?:\.local)?|agents)\.md$|\.env(?:\.|$)', re.I)     # Claude Code would obey the first; keys
DRAWN = re.compile(r'img[\\/]+maps|assets[\\/]+examples|remapster2[\\/]+routes|art\.png', re.I)  # the hand-drawn maps
WINDOWS_BAD = re.compile(r'[<>:"\\|?*\x00-\x1f]|[. ]$|^(?:con|prn|aux|nul|com\d|lpt\d)(?:\.|$)', re.I)     # no checkout there
NAME_MAX = 120                              # characters of a file's path below the role's folder


# ---- nothing personal -----------------------------------------------------------------------------------------------------

SYSTEM = re.compile(r'(?:file:/+)?~[\\/]|/(?:usr|etc|dev|proc|tmp|var|opt|nix|snap|app|build)/|[A-Za-z]:\\+\w?$')   # says nothing of a person
COMMON = {'root', 'user', 'users', 'admin', 'administrator', 'runner', 'home', 'public', 'default', 'guest', 'ubuntu', 'shared',
          'localhost', 'remapster', 'mapgen', 'claude', 'python', 'test', 'map', 'zone',
          *(x.casefold() for x in (*dir(builtins), *keyword.kwlist))}                # account names that are words in a script


class Private:
    """Takes out of a text what is of the computer or the person (`clean`): of the map's run `doc` in the sandbox `box`."""
    def __init__(self, b, doc, box):
        from . import advance
        from .bundle import local_settings, work_root
        st, name = {}, ''
        with contextlib.suppress(Exception):      # settings nobody can read name nobody
            st = local_settings(b.repo)
        with contextlib.suppress(Exception):
            name = advance.owner(b.repo)[0]
        self.ids = sorted({str(i) for r in doc.get('roles', {}).values() for i in (r.get('session'), r.get('agent_id'), *(
            x for e in r.get('runs', []) for x in (e.get('account'), *((t.get('session_total') or {}).get('session') for t in (
                e, *(e.get('parts') or []), *e.get('failed_launches', [])))))) if i})
        self.places = [(box, '', '.'), (b.repo, '[repo]/', '[repo]'), (work_root(b.repo), '[work]/', '[work]'),
                       (os.path.expanduser('~'), '~/', '~')]
        # the sandbox of a run that has moved since, or of another computer; the lookbehind: from the start of a word only
        self.moved = re.compile(rf'(?<![^\s"\'`<>|=(,;:])(?:[a-z]:)?[^\s"\'`<>|=(,;:]*{H.SEP}runs{H.SEP}{b.map.split("/")[0]}{H.SEP}(?:\.?\w+)'
                                rf'{H.SEP}{re.escape(os.path.basename(box))}(?:{H.SEP}(?=[\w.])|(?![\w-]))', re.I)
        users = {os.path.basename(os.path.expanduser('~')), *(m[m.lastindex] for m in H.HOME.finditer(json.dumps(doc, ensure_ascii=False)))}
        with contextlib.suppress(Exception):      # an account without a name
            users.add(getpass.getuser())
        public = COMMON | {str(st.get(k) or '').strip().casefold() for k in ('editor', 'bot')}      # in git by their own wish
        words = [(name, '[name]'), *((u, '[user]') for u in users), *((h, '[computer]') for h in (platform.node(), platform.node().split('.')[0]))]
        self.words = [(re.compile(rf'(?<![^\W_]){re.escape(w)}(?![^\W_])', re.I), by)
                      for w, by in sorted(words, key=lambda x: -len(x[0])) if len(w) > 2 and w.casefold() not in public]

    def clean(self, text):
        for place in self.places:
            text = H.without(text, *place)
        text = self.moved.sub(lambda m: '' if re.search(r'(?:[\\/]|%2F|%5C)$', m[0], re.I) else '.', H.anonymous(text, self.ids))
        text = H.PATH.sub(lambda m: H.PROJECT.sub('[path]', m[0]) if SYSTEM.match(m[0]) else '[path]', text)
        for p, by in self.words:
            text = p.sub(by, text)
        return text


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
        any(WINDOWS_BAD.search(p) or NEVER.search(p) or p.startswith('.') for p in rel.split('/'))


def _found(box):
    """[(rel, path, bytes)] of the files in the sandbox's scratch/ that may be the role's own, by their names alone."""
    top, out = os.path.join(box, 'scratch'), []
    if os.path.islink(top) or os.path.isjunction(top):
        return out
    for d, dirs, files in os.walk(top):
        dirs[:] = [n for n in dirs if n not in PACKAGES and not n.startswith('.') and not (d == top and n in MADE_BY_MG)]
        names = {os.path.splitext(n)[0] for n in files if OTHER.search(n)}
        for n in files:
            p = os.path.join(d, n)
            rel = os.path.relpath(p, top).replace(os.sep, '/')
            if rel in MADE_BY_MG or OTHER.search(n) or os.path.islink(p) or n.endswith('.json') and n[:-5] in names:
                continue                          # the last: a picture's sidecar, from xi or mg view
            with contextlib.suppress(OSError):
                if os.path.isfile(p) and os.path.getsize(p):
                    out.append((rel, p, os.path.getsize(p)))
    return sorted(out, key=lambda x: (not x[0].endswith(SCRIPTS), x[2], x[0]))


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
        mine = {(e.get('loop'), e.get('review')) for r in doc['roles'].values() for e in r['runs']}
        return [{'loop': x.get('loop'), 'round': x.get('round'), 'maps_sent_back': sorted(x.get('sent') or {})}
                for x in F.load(b).get('rounds', []) if (x.get('loop'), x.get('round')) in mine]
    return [{'loop': x.get('loop', 1), 'round': x.get('n'), 'open': {{'med': 'medium'}.get(k, k): v for k, v in (
        (x.get('review') or {}).get('counts') or {}).items()}, 'sent_back_to': (x.get('route') or {}).get('first'),
        'sends': x.get('sends', 1), 'cells_needed': (x.get('cells') or {}).get('needed'),
        'cells_opened': (x.get('cells') or {}).get('opened')} for x in doc.get('rounds', [])]


def record(b, doc, clean, how, at, debrief=None):
    """The run for later studies of tokens and time. A field that is not known is null; one is only ever added, or FORMAT
    goes up. Seconds are of the clock, times are the computer's own."""
    steps = [x for x in doc.get('steps', []) if not (debrief and x.get('step') == 'debrief' and x.get('part') == debrief['part'])]
    keep = ('role', 'start', 's', 'ok', 'parts', 'cost_usd', 'sessions', 'from_reports', 'part')
    end = doc.get('end') or {}
    if not end and '/' in b.map:
        from . import review as R
        with contextlib.suppress(Exception, SystemExit):
            end = {'how': R.record(b)['loops'][-1]['end']['how']}
    return {'format': FORMAT, 'map': b.map, 'run': began(doc), 'ended': end.get('at') or at, 'outcome': how,
            'end': clean(str(end['how'])) if end.get('how') else None, 'mapgen': (doc.get('base') or '')[:8] or None,
            'launcher': doc.get('launcher'), 'sessions': _sessions(b, doc, clean),
            'steps': [{'step': x['step'], **{k: x[k] for k in keep if k in x}} for x in [*steps, *([debrief] if debrief else [])]],
            'rounds': _rounds(b, doc)}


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

def _some(names):
    names = list(names)
    return ', '.join(names[:NAMED]) + (f' and {len(names) - NAMED} more' if len(names) > NAMED else '')


def _failed(b, e, out):
    out.append(f'{b.map}: {FOLDER} not collected, the run goes on without: {type(e).__name__}: {e}')
    log.warning(out[-1])


def gather(b, how, out, at=None, debrief=None):
    """Read what the map's (or zone's) run folder has for its mapgen-artifacts/, for `write`; None when there is nothing or it
    failed. `how`: ended or failed. `at`: when it ended, and `debrief`: its step, when run.json does not say so yet. `out` gets
    what there is to say."""
    try:
        return _gather(b, how, at or SN.now(), debrief)
    except (Exception, SystemExit) as e:          # noqa: BLE001
        return _failed(b, e, out)


def _gather(b, how, at, debrief):
    from .sandbox import ROLES, folder_of, sha
    _put_back(os.path.join(b.zone, FOLDER))       # a run was killed there
    doc = SN.load(b)
    roles = [r for r in ROLES if doc.get('roles', {}).get(r, {}).get('runs')]
    if not roles or not os.path.isdir(b.zone):    # no session had anything to do
        return None
    run, problems, new, found, tools, seen = began(doc), [], [], [], {}, set()
    had = read_record(os.path.join(b.zone, FOLDER))
    files = {r: x for r, x in had.get('files', {}).items() if r in ROLES and isinstance(x, dict)}
    for role in roles:
        some, box = _found(folder_of(b, role)), folder_of(b, role)
        worked = some or any(e.get('finished') or e.get('end') for e in doc['roles'][role]['runs'])
        # by hand, from an older run; or it never came to work: what it had stays
        if (files.get(role) or {}).get('run', '') > run or not worked and role in files:
            continue
        files[role] = {'run': run, 'files': {}, 'left_out': {}, 'left_out_n': max(0, len(some) - COUNT)}
        found += [(role, *x) for x in some[:COUNT]]
        tools[role] = Private(b, doc, box).clean, _copies(b, role, box, {x[2] for x in some[:COUNT]})
    ignored = _ignored(b, [f'{role}/{rel}' for role, rel, _, _ in found])
    room = MAP_MAX - sum(n for x in files.values() for n in x.get('files', {}).values())
    for role, rel, p, size in sorted(found, key=lambda x: (not x[1].endswith(SCRIPTS), x[3], x[:2])):
        (clean, copies), name, most = tools[role], f'{role}/{rel}', min(FILE_MAX, room)
        if name in ignored or _bad_name(rel) or clean(rel) != rel:
            problems.append(f'{clean(name)} (its name)')
            continue
        try:
            with open(p, 'rb') as fh:
                data = fh.read(8000 if size > most else -1)            # the head says whether it is text
            text = data.decode('latin-1') if size > most and b'\0' not in data else _text(data)
            if text is None or not text.strip() or re.search(r'<svg[\s>]', text[:2000]) and not rel.endswith(SCRIPTS) or \
                    PICTURE.search(text) or size <= most and sha(p) in copies or name.casefold() in seen:
                continue
            if DRAWN.search(text):
                problems.append(f'{name} (it names the folders of the hand-drawn maps)')
                continue
            text = clean(text) if size <= most else text
        except (OSError, ValueError) as e:
            problems.append(f'{name} ({type(e).__name__})')
            continue
        n = max(size, most + 1) if size > most else len(text.encode('utf-8'))
        if n > most:
            files[role]['left_out_n'] += 1
            if len(files[role]['left_out']) < NAMED:
                files[role]['left_out'][rel] = n
            continue
        seen.add(name.casefold())                 # one of two that differ in case only could not be checked out on Windows
        files[role]['files'][rel] = n
        new.append((role, rel, text))
        room -= n
    head = {k: v for k, v in had.items() if k != 'files'} if (had.get('run') or '') > run else \
        record(b, doc, Private(b, doc, b.root).clean, how, at, debrief)
    return b, new, {**head, 'files': dict(sorted(files.items()))}, run, problems


def write(got, out):
    """Write what `gather` read. Returns [the folder to commit]; [] with nothing changed when the record could not be written."""
    if not got:
        return []
    try:
        return _write(*got, out)
    except Exception as e:                        # noqa: BLE001
        _failed(got[0], e, out)
        return []


def _put_back(dest):
    """The old folder, when `_write` had moved it away and the new one did not come."""
    if os.path.isdir(f'{dest}.old') and not os.path.isdir(dest):
        osys.rename(f'{dest}.old', dest)


def _write(b, new, doc, run, problems, out):
    dest = os.path.join(b.zone, FOLDER)
    made, old = f'{dest}.new', f'{dest}.old'      # made beside it: when a write fails, the old one is as it was
    mine = {r: x for r, x in doc['files'].items() if x['run'] == run}
    try:
        for d in (made, old):                     # of a run that was killed here
            osys.rmtree(d, ignore_errors=True)
        if os.path.isdir(dest):
            shutil.copytree(dest, made, ignore=lambda d, names: set(mine) & set(names) if d == dest else ())
        for role, rel, text in new:
            try:
                atomic_write(os.path.join(made, role, *rel.split('/')), text)
            except OSError as e:
                del doc['files'][role]['files'][rel]
                problems.append(f'{role}/{rel} ({e.strerror or type(e).__name__})')
        atomic_write(os.path.join(made, RECORD), _record_text(doc))
        if os.path.isdir(dest):
            osys.rename(dest, old)
        try:
            osys.rename(made, dest)
        except BaseException:
            _put_back(dest)
            raise
        osys.rmtree(old, ignore_errors=True)
    finally:
        osys.rmtree(made, ignore_errors=True)
    sizes = [n for x in mine.values() for n in x['files'].values()]
    out.append(f'{b.map}: {FOLDER}: {len(sizes)} files of the roles, {sum(sizes) / 1000:.0f} KB, and the run\'s record')
    n, large = sum(x['left_out_n'] for x in mine.values()), [f'{r}/{rel} ({s / 1000:.0f} KB)' for r, x in mine.items()
                                                             for rel, s in x['left_out'].items()][:NAMED]
    if n:
        out.append(f'{b.map}: {FOLDER}: left out for their size or number: {", ".join(large)}' + (
            f'{" and " * bool(large)}{n - len(large)} more' if n > len(large) else ''))
    if problems:
        log.warning(f'{b.map}: {FOLDER}: left out: {_some(problems)}')
    return [dest]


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


def fresh(folder):
    """`mapgen fresh`: the next run starts without those of the map's or zone's `folder`; git has them. Whether there were any."""
    p = os.path.join(folder, FOLDER)
    if os.path.isdir(p):
        osys.rmtree(p)
        return True
    return False


# ---- by hand -----------------------------------------------------------------------------------------------------------------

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
    """Collect for a run that is over, from its run folder or the folder `source`. Reads the run only and commits nothing.
    Returns the lines to print; SystemExit when there is no such run."""
    b = copy.copy(b)
    b.root = source or b.root
    if not os.path.exists(SN.path(b)):
        raise SystemExit(f'{b.map}: no run in {b.root}')
    of = str(SN.load(b).get('map'))
    if of != b.map and not re.search(r'map\d', of):                     # the names of before 2026-12-22
        raise SystemExit(f'{b.map}: {b.root} is a run of {of}')
    over, out = _over(b), []
    if not over:
        raise SystemExit(f'{b.map}: its run is not over; its debrief collects them')
    if write(gather(b, over[0], out, over[1]), out):
        out.append(f'{b.map}: commit the folder: until then `mapgen fresh` refuses')
    return out or [f'{b.map}: no session worked in it: nothing to collect']


def main(argv):
    from . import zonefile, zonerun
    from .bundle import Bundle
    p = argparse.ArgumentParser(prog='mapgen artifacts', description='Write zones/<zone>/<id>/mapgen-artifacts/ from a run that is '
                                'over (SPEC 34). A run does it itself; this is for those of before 2026-12-23. It commits nothing.')
    p.add_argument('maps', nargs='+', help='maps (246, 9/3), or a zone with several maps: its zone review and every map with a run')
    p.add_argument('--from', dest='source', help='the run folder to read, for one map: that of an archive you unpacked, say')
    a = p.parse_args(argv)
    if a.source and len(a.maps) > 1:
        p.error('--from goes with one map')
    code = 0
    for key in a.maps:
        try:
            if zonerun.is_zone(key):              # first: no Bundle is of several maps
                units = [zonerun.ZoneBundle(key)]
                units += [] if a.source else [u for u in zonerun.maps_of(key) if os.path.exists(SN.path(u))]
            else:
                units = [Bundle(zonefile.told(key))]
        except SystemExit as e:                   # it names no map; the others are still collected
            print(e)
            code = 1
            continue
        for b in units:
            try:
                print('\n'.join(by_hand(b, a.source and os.path.abspath(a.source))))
            except SystemExit as e:
                print(e)
                code = 1
    return code
