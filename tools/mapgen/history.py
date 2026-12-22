"""The session history and the issues of the runs, both in git (SPEC.md section 34; Akaden, 2026-12-22). Our own code.

A role's session lasts one run. What the next run's session should know of it is one entry in a file of the map:

    zones/<zone>/<id>/<role>.history.json      (zones/<zone>/zone-reviewer.history.json for a zone with several maps)
    {"format": "remapster-history/1", "map": "240/0", "role": "surveyor", "entries": [
      {"run": "2026-12-22T08:04:49", "part": 1, "date": "2026-12-22", "outcome": "ended", "minutes": 6.0, "cost_usd": 2.36,
       "owner": "Akaden", "bot": "Bev", "model": "claude-opus-5-6", "pipeline": "cc7ef477", "rounds": 2, "from": "session",
       "summary": "...", "happened": ["..."], "choices": [{"what": "...", "why": "..."}], "worked": ["..."]},
      {"fresh": "2026-12-23", "by": "Akaden"}]}

`run` is when the run began and `part` counts the debriefs of one run: more than one only when a run that had failed went on.
`from` is `notes` when the session could not be asked: then `why`, `notes` and `handoff` stand for the role's own words.
What mg does not know is null. `fresh` marks a `mg fresh`: roles get only what comes after the last one.

What got in the way goes to the people who look after the pipeline, one entry per run (`issues` of debrief.py):

    zones/<zone>/debrief.json    {"format": "remapster-debrief/1", "zone": 240, "entries": [{"run", "part", "date", "outcome",
      "why", "maps", "owner", "bot", "pipeline", "seconds", "cost_usd", "sessions", "from_notes", "issues": [...]}]}

mg only appends to both. History tells what was done and is no instruction; people's notes rank above it. No email address,
session id or path of a computer gets in (`clean`).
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
         'people\'s notes and what you see yourself rank above it.')
# of an entry, what a role gets
FOR_ROLES = ('date', 'outcome', 'rounds', 'summary', 'happened', 'choices', 'worked', 'why', 'notes', 'handoff')
EMAIL = re.compile(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+')
SESSION = re.compile(r'\b[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\b', re.I)
END = r'[^\s"\'`<>|),;\]}]*'
PATH = re.compile(r'(?<![\w.~/\\-])(?:~[\w.-]*/|/(?:home|root|tmp|Users|mnt|media|var|opt|usr|srv|run|etc|private|Volumes)/'
                  r'|[A-Za-z]:[\\/](?!/)|\\\\\w)' + END)


def clean(v, folders=()):
    """The text, or every text in the value, as it may stand in git and in a sandbox: `folders` (a sandbox, the checkout)
    cut from the paths in it, and no other path of the computer, email address, session id or trace of the art."""
    from .sandbox import TRACES
    if isinstance(v, dict):
        return {clean(str(k), folders): clean(x, folders) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [clean(x, folders) for x in v]
    if not isinstance(v, str):
        return v
    for d in sorted({os.path.abspath(d) for d in folders if d}, key=len, reverse=True):
        v = v.replace(d + os.sep, '').replace(d, 'the folder')
    v = v.encode('utf-8', 'replace').decode('utf-8')
    for what, by in ((EMAIL, '[email]'), (SESSION, '[session]'), (PATH, '[path]'), (TRACES, '[...]')):
        v = what.sub(by, v)
    return v


def path(bundle, role):
    return os.path.join(bundle.zone, f'{role}.history.json')


def issues_path(zone, repo='.'):
    from .bundle import ZONES_DIR
    return os.path.join(repo, ZONES_DIR, str(zone), ISSUES)


def _entries(p):
    if not os.path.exists(p):
        return []
    with open(p, encoding='utf-8') as fh:
        return json.load(fh)['entries']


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
    atomic_write(p, N._text({**head, 'entries': had + [entry]}))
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


def only_marked(was, now):
    """Whether the history `now` is `was` (their texts) with the mark of a `mg fresh` at the end."""
    try:
        a, b = json.loads(was), json.loads(now)
        return b['entries'][:-1] == a['entries'] and 'fresh' in b['entries'][-1]
    except (ValueError, KeyError, IndexError, TypeError):
        return False


def for_role(bundle, role, run=None):
    """history.json's text for the role's sandbox: its entries since the last `mg fresh`, but none of the run `run`, which
    is still the role's own. None without any, and for a file that cannot be read: history stops no run."""
    try:
        had = entries(bundle, role)
        last = max((i for i, x in enumerate(had) if 'fresh' in x), default=-1)
        got = [{k: x[k] for k in FOR_ROLES if x.get(k)} for x in had[last + 1:] if x.get('run') != run or run is None]
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as e:
        import logging
        logging.getLogger('mapgen').warning(f'{path(bundle, role)}: not given to the {role}: {e}')
        return None
    return N._text({'about': ABOUT, 'entries': clean(got)}) if got else None
