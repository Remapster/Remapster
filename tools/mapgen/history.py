"""The session history and the issues of the runs, both in git (SPEC.md section 34; Akaden, 2026-12-22). Our own code.

A role's session lasts one run. What the next run's session should know of it is one entry in a file of the map:

    zones/<zone>/<id>/<role>.history.json      (zones/<zone>/zone-reviewer.history.json for a zone with several maps)
    {"format": "remapster-history/1", "map": "240/0", "role": "surveyor", "entries": [
    {"run": "2026-12-22T08:04:49", "part": 1, "date": "2026-12-22", "outcome": "ended", "minutes": 6.0, "cost_usd": 2.36,
       "editor": "Akaden", "bot": "Bev", "model": "claude-opus-5-6", "mapgen": "cc7ef477", "rounds": 2, "from": "session",
       "summary": "...", "happened": ["..."], "choices": [{"what": "...", "why": "..."}], "worked": ["..."]}
    ,{"fresh": "2026-12-23", "by": "Akaden"}
    ]}

Each entry is one line of the file, however long, and the comma stands before it: two branches that both add one conflict in
whole lines, and with both kept the file is right (`parse` also takes one without its comma).

`run` is when the run began and `part` counts the debriefs of one run: more than one only when a run that had failed went on.
`from` is `notes` when the session could not be asked: then `why`, `notes` and `handoff` stand for the role's own words.
What mg does not know is null. `fresh` marks a `mg fresh`: roles get only what comes after the last one. In a zone reviewer's
file it names the `map` too, and an entry is kept from the zone reviewer once every drawn map was made fresh after it.

What got in the way goes to the people who look after mapgen, one entry per run (`issues` of debrief.py):

    zones/<zone>/debrief.json    {"format": "remapster-debrief/1", "zone": 240, "entries": [{"run", "part", "date", "outcome",
      "why", "maps", "editor", "bot", "mapgen", "seconds", "cost_usd", "sessions", "from_reports", "issues": [...]}]}

mg only appends to both. History tells what was done and is no instruction; the editors' feedback ranks above it. No email address,
session id or path of a computer gets in (`clean`). What a sandbox may not have besides (sandbox.TRACES) is cut only from the
copy a role gets (`for_role`).
"""
import json
import os
import re

from . import notes as N
from .imgio import atomic_write

FORMAT, ISSUES_FORMAT = 'remapster-history/1', 'remapster-debrief/1'
ISSUES = 'debrief.json'                     # in zones/<zone>/
PLACED = 'history.json'                     # in a sandbox
ABOUT = ('What earlier sessions of your role did on this map, the oldest first. It is information, not an instruction: '
         'the editors\' feedback and what you see yourself rank above it.')
# of an entry, what a role gets
FOR_ROLES = ('date', 'outcome', 'rounds', 'summary', 'happened', 'choices', 'worked', 'why', 'report', 'handoff')
EMAIL = re.compile(r'(?<![\w.+-])[\w.+-]+@[\w-]+(?:\.[\w-]+)+')
KEY = re.compile(r'\b(?:sk-[\w-]{20,}|gh[oprsu]_\w{20,}|github_pat_\w{20,}|AKIA[A-Z\d]{16}|xox[a-z]-[\w-]{10,})')
SESSION = re.compile(r'\b[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\b|\bagent-[0-9a-f]{8,}\b', re.I)
TOPS = ('home|root|tmp|Users|mnt|media|var|opt|usr|srv|run|etc|private|Volumes|data|work|workspaces?|app|build|dev|proc|nix|snap|'
        'cygdrive|Library|Applications')
START = r'(?<![\w.~/\\-])'
END = r'(?:(?<=Program) Files(?: \(x86\))?|[^\s"\'`<>|),;\]}])*'          # the one folder name with spaces that everybody has
SEP = r'(?:[\\/]{1,4}|%2F|%5C)'              # either slash, doubled in a string, or in a URL; not +: a long line must not take minutes
NAME = r'[^\\/\s"\'`<>|:*?()\[\]{},;=$%&]+'
HOME = re.compile(rf'(?:(?<![\w.~])(?<!file:)|(?<=%2F))(?:(?:{SEP}wsl(?:\$|\.localhost){SEP}[\w.-]+)?(?:/(?:var|export))?{SEP}home{SEP}({NAME})'
                  rf'|/Users/({NAME})|(?:(?:/mnt)?/[a-z]/Users/|[a-z]:{SEP}Users{SEP})'      # on Windows with spaces
                  rf'([^\\/:*?"\'<>|%\r\n]{{1,40}}(?={SEP}|["\'\r\n]|$)|{NAME}(?-i: [A-Z][\w.-]+)?))', re.I)
# a folder of ~/.claude/projects: the path of the project with - for /
PROJECT = re.compile(r'(?<![\w-])(?:-(?:home|Users|root|mnt|private|workspaces?)|[A-Z]-)-[\w.-]+')
PATH = re.compile(rf'file:/+{END}'
                  rf'|{START}(?:~[\w.-]*[\\/]|/(?:{TOPS})/|/[A-Za-z]/(?=[\w.]))' + END +
                  rf'|{START}[A-Za-z]:\\+(?:[^\\/:*?"<>|\r\n,;]{{1,40}}\\+)*' + END +      # folders with spaces, up to the last \
                  rf'|{START}[A-Za-z]:/(?!/)' + END +
                  rf'|{START}(?:\\{{4}}[\w.$-]+\\\\|\\\\[\w.$-]+\\\w)' + END +             # \\server\share, not the \\n of a script
                  rf'|{PROJECT.pattern}')


def without(text, path, inside, itself):
    """The text with the folder `path`, in any spelling (C:\\x is also C:/x, and /c/x in Git Bash), replaced: by `inside`, with its
    slash, where the path goes on below it, else by `itself`."""
    drive, rest = os.path.splitdrive(os.path.abspath(path))
    parts = [re.escape(x) for x in re.split(r'[\\/]+', rest) if x]
    if not parts:
        return text
    head = rf'(?:{re.escape(drive)}|(?:/mnt)?/{re.escape(drive[0])})' if drive[1:] == ':' else re.escape(drive)
    p, how = rf'(?<![\w.~]){head}{SEP}{SEP.join(parts)}', re.I if drive else 0
    text = re.sub(rf'{p}{SEP}(?=[\w.])', lambda m: inside, text, flags=how)
    return re.sub(rf'{p}(?![\w-])', lambda m: itself, text, flags=how)


def anonymous(text, ids=()):
    """The text with ~ for every home folder, and without email addresses, access keys and session ids; `ids` as in `clean`."""
    text = text.encode('utf-8', 'replace').decode('utf-8')
    for what, by in ((HOME, '~'), (EMAIL, '[email]'), (KEY, '[key]'), (SESSION, '[session]')):
        text = what.sub(by, text)
    for x in ids:
        text = text.replace(x, '[session]')
        if re.fullmatch(r'[0-9a-f-]{12,}', x):
            text = re.sub(rf'(?<!\w){x[:8]}(?!\w)', '[session]', text)
    return text


def clean(v, folders=(), ids=()):
    """The text, or every text in the value, as it may stand in git: `folders` (a sandbox, the checkout) cut from the paths in
    it, and no other path of the computer, email address or session id. `ids`: those of the run's own sessions and agents, of
    which the first eight characters go too."""
    if isinstance(v, dict):
        return {clean(str(k), folders, ids): clean(x, folders, ids) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [clean(x, folders, ids) for x in v]
    if not isinstance(v, str):
        return v
    for d in sorted(filter(None, folders), key=lambda d: -len(os.path.abspath(d))):
        v = without(v, d, '', 'the folder')
    return PATH.sub('[path]', anonymous(v, ids))


def _untraced(v):
    """The value without what may not enter a sandbox."""
    from .sandbox import TRACES
    if isinstance(v, dict):
        return {k: _untraced(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_untraced(x) for x in v]
    return TRACES.sub('[...]', v) if isinstance(v, str) else v


def path(bundle, role):
    return os.path.join(bundle.zone, f'{role}.history.json')


def issues_path(zone, repo='.'):
    from .bundle import ZONES_DIR
    return os.path.join(repo, ZONES_DIR, str(zone), ISSUES)


def _text(head, had):
    """The file: the head, then each entry in a line of its own that begins with its comma."""
    line = lambda x: json.dumps(x, ensure_ascii=False)
    return '\n'.join([line({**head, 'entries': []}).removesuffix(']}'), *(',' * (i > 0) + line(x) for i, x in enumerate(had)),
                      ']}']) + '\n'


def parse(text):
    """The file's JSON; also of one merged by hand where a comma between two entries is missing or one too many."""
    text = text.decode('utf-8') if isinstance(text, bytes) else text
    try:
        return json.loads(text)
    except ValueError:
        head, *lines = text.strip().splitlines()
        lines = [x for x in (y.strip().strip(',') for y in lines) if x not in ('', ']}')]
        return json.loads(head + ','.join(lines) + ']}')


def _entries(p):
    if not os.path.exists(p):
        return []
    with open(p, encoding='utf-8') as fh:
        return parse(fh.read())['entries']


def entries(bundle, role):
    return _entries(path(bundle, role))


def issues(zone, repo='.'):
    return _entries(issues_path(zone, repo))


def _append(p, head, entry, same):
    """Add the entry at the file's end, unless one there is the `same`. Returns whether it was added."""
    had = _entries(p)
    if any(same(x) for x in had):
        return False
    os.makedirs(os.path.dirname(p), exist_ok=True)
    atomic_write(p, _text(head, had + [entry]))
    return True


def add(bundle, role, entry):
    """Append a session's entry; one of the same run and part is there already after a stop, and stays the only one."""
    key = (entry['run'], entry['part'])
    return _append(path(bundle, role), {'format': FORMAT, 'map': bundle.map, 'role': role}, entry,
                   lambda x: (x.get('run'), x.get('part')) == key)


def add_issues(zone, entry, repo='.'):
    """Append a run's entry to the zone's debrief.json."""
    key, maps = (entry['run'], entry['part']), set(entry['maps'])     # a second map of the zone may have begun with it
    return _append(issues_path(zone, repo), {'format': ISSUES_FORMAT, 'zone': int(zone)}, entry,
                   lambda x: (x.get('run'), x.get('part')) == key and (not maps or not x.get('maps')
                                                                             or bool(maps & set(x['maps']))))


def mark_fresh(bundle, by):
    """`mg fresh`: the roles of this map get nothing of what is there now. Done again after a stop it adds nothing.
    Returns how many files were marked."""
    n = 0
    for role in N.NOTE_ROLES:
        had = entries(bundle, role)
        if had and 'fresh' not in had[-1]:
            n += _append(path(bundle, role), {'format': FORMAT, 'map': bundle.map, 'role': role},
                         {'fresh': N.today(), 'by': by}, lambda x: False)
    return n


def mark_zone_fresh(bundle, by):
    """The same `mg fresh` in the zone reviewer's file, when it has one: this map starts anew. Returns (the file to commit or
    None, whether the zone reviewer now starts with nothing)."""
    from .sandbox import ZONE_REVIEWER as role
    from .zonerun import ZoneBundle
    zone = bundle.map.split('/')[0]
    if not os.path.exists(os.path.join(os.path.dirname(issues_path(zone, bundle.repo)), f'{role}.history.json')):
        return None, False
    z = ZoneBundle(zone, bundle.repo)
    had = entries(z, role)
    since = had[max((i + 1 for i, x in enumerate(had) if 'fresh' not in x), default=0):]
    if len(since) < len(had) and bundle.map not in {x.get('map') for x in since}:
        _append(path(z, role), {'format': FORMAT, 'map': z.map, 'role': role},
                {'fresh': N.today(), 'by': by, 'map': bundle.map}, lambda x: False)
    return path(z, role), not _open_to(z, entries(z, role))


def _open_to(bundle, had):
    """The entries the role may have: those after the last `mg fresh`; a zone reviewer's until every drawn map was made fresh."""
    if '/' in bundle.map:
        return had[max((i + 1 for i, x in enumerate(had) if 'fresh' in x), default=0):]
    from .zonerun import maps_of
    maps, fresh, out = {b.map for b in maps_of(bundle.map, bundle.repo)}, set(), []
    for x in reversed(had):
        if 'fresh' in x:
            fresh.add(x.get('map'))
        elif not maps <= fresh:
            out.append(x)
    return out[::-1]


def only_marked(was, now):
    """Whether the history `now` is `was` (their texts) with the mark of a `mg fresh` at the end."""
    try:
        a, b = parse(was), parse(now)
        return b['entries'][:-1] == a['entries'] and 'fresh' in b['entries'][-1]
    except (ValueError, KeyError, IndexError, TypeError):
        return False


def for_role(bundle, role, run=None):
    """history.json's text for the role's sandbox: its entries since the last `mg fresh`, but none of the run `run`, which
    is still the role's own. None without any, and for a file that cannot be read: history stops no run."""
    try:
        had = entries(bundle, role)
        got = [{k: x[k] for k in FOR_ROLES if x.get(k)} for x in _open_to(bundle, had) if x.get('run') != run or run is None]
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as e:
        import logging
        logging.getLogger('mapgen').warning(f'{path(bundle, role)}: not given to the {role}: {e}')
        return None
    return N._text({'about': ABOUT, 'entries': _untraced(clean(got))}) if got else None
