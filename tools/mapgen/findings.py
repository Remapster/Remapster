"""A map's findings file (tooling plan 2026-12-19, section C). Our own code.

zones/<zone>/<id>/findings.json is committed with the map. It holds every finding the reviewer ever raised on the
map, with its history, across review loops, runs and `mg fresh`:

    {"format": "remapster-findings/1", "map": "246", "next_id": 11,
     "rounds": [{"loop": 1, "round": 1, "at": "2026-12-19T20:41Z",
                 "reviewed": {"drawing.svg": "<blob>", ...}, "coverage": {"drawn": 46, "opened": ["G-4"], ...},
                 "notes": {"cartographer:westgate": "followed"}, "summary": "1 critical, 5 med, 3 low"}],
     "findings": [{"id": "F007", "agent": "decorator", "cell": "G-5/d3", "box": [1100, 610, 1180, 650],
                   "ids": ["label.east-gate"], "severity": "med", "category": "readability", "status": "open",
                   "loop": 1, "raised": 1, "title": "East Gate label crosses the gangway", "text": "...",
                   "history": [{"loop": 1, "round": 1, "by": "reviewer", "status": "open", "text": "raised"},
                               {"loop": 1, "round": 1, "by": "decorator", "reply": "fixed", "text": "...",
                                "changed": ["label.east-gate"]},
                               {"by": "Akaden", "at": "...", "text": "a leader across the gate wall is fine here"}]}]}

- `agent`: surveyor, cartographer, decorator, data or compose. Data and compose findings go to the owner and the PR:
  they start no rerun and never hold the loop open.
- `box`: px of the 2048 px map (the cell's box when the reviewer gives none). `ids`: element ids, optional.
- A history entry with `fresh` is `mg fresh`'s: the map was started over there.
- `status`: open, fixed, withdrawn or accepted. Only the reviewer (`merge_delta`) or a person (`person`) sets it.
  `accepted` is "looked at, it is OK". A repeat reopens the same id; it never gets a new one.
- Role replies (`add_replies`) are history entries with `reply` (fixed, partly, refused, question). They never change
  `status`: a role's "fixed" stays open until the reviewer or a person rules. One answers the round it carries.
- Ids are F<nnn> from `next_id`, unique per map and never reused. `migrated` ({"review-1-2-03": "F007"}) maps the ids
  of before 2026-12-19, the reviewer's `fix` notes, to them (findings_migrate.py).
- `loop` and `raised` are the loop and round a finding was first raised in; every history entry from a review or a
  role carries its loop and round (round numbers restart with each loop).

The reviewer never writes this file. It writes only its round, out/review-delta.json:

    {"format": "remapster-review-delta/1",
     "reviewed": {...}, "coverage": {...}, "notes": {"<role>:<note id>": "<answer>"}, "summary": "...",
     "new": [{"agent", "cell", "box"?, "ids"?, "severity", "category", "title"?, "text"}],
     "changes": [{"id": "F007", "why": "<reason, required>", "status"?, "severity"?, "category"?, "agent"?,
                  "cell"?, "box"?, "ids"?, "title"?, "text"?}]}

`merge_delta` appends it: new ids from `next_id`, one history entry per change. Nothing is refused: an entry that
cannot be taken (an unknown id, a bad cell, a leak) is skipped and listed in the report the reviewer gets next round.
A change with only `why` is a comment ("still open, because ..."). `open_medplus` is what the loop-end rule reads.
What a person settled stays: the reviewer may comment on a finding a person accepted or withdrew, not change its
status, and may not change a severity a person set.

A round's entry lists what was `skipped`: [{"entry": "new finding 2", "why": "...", "medplus": true}]. `medplus` says
the entry was, or may have been, an open med+ finding for a role; while the latest round has one, `loop_done` is False
even with nothing open, and the reviewer has to send it again. Unknown field names are reported, and a delta with no
known content at all is refused (SystemExit, nothing written), so the reviewer can be resumed to resend it. A delta
whose `new` is missing or no list holds the loop too: it does not say that nothing new was found. A resend is merged
into the round it completes (`resend`), so it uses up no review.

What agents write is untrusted: `merge_delta` and `add_replies` check every type, replace broken characters, blank
what leaks in a round's or a reply's free fields (the round or reply is kept), and work on a copy that replaces the
document only at the end, so odd output never loses a round and never half-applies one. The report goes back into a
sandbox, so it never repeats a leak either.
"""
import copy
import json
import math
import os
import re
import time
from typing import NamedTuple

from . import notes as N
from .review import AGENTS as ROLES, CATEGORIES, SEVERITIES, cell_box

FORMAT = 'remapster-findings/1'
DELTA_FORMAT = 'remapster-review-delta/1'
FILE = 'findings.json'
DELTA = 'review-delta.json'                 # the reviewer's out/ file for one round
REVIEWER = 'reviewer'
AGENTS = ROLES + ('data', 'compose')        # data and compose: the owner's, never a rerun (plan G17)
STATUSES = ('open', 'fixed', 'withdrawn', 'accepted')
REPLIES = ('fixed', 'partly', 'refused', 'question')
MEDPLUS = ('critical', 'high', 'med')       # an open one of these for a role keeps the loop going (plan C.4)
SIZE = 2048                                 # px of the map
ID_RE = re.compile(r'F(\d{3,})$')
EDITABLE = ('agent', 'cell', 'box', 'ids', 'severity', 'category', 'title', 'text')   # what a change may set
CONTENT = ('reviewed', 'coverage', 'notes', 'summary', 'new', 'changes')     # a delta's fields, besides `format`
CHANGE = ('id', 'why', 'status')            # a change's, besides what it sets (fields)
REPLY = ('id', 'reply', 'text', 'changed')                                   # a role reply's
ENUMS = ('agent', 'severity', 'category', 'status', 'reply')                 # written in any case, kept in lower
TITLE_MAX = 80
EARLIER = 'history: about an older drawing of this map, no order for this one'     # for_agents' mark
DEPTH = 20                                  # nesting kept in what an agent writes
LEAK = 'names a source no agent may know of'            # worded to pass the leak check itself
SURROGATE = re.compile('[\ud800-\udfff]')    # half a character: JSON can hold one, UTF-8 cannot


# ---- the file -------------------------------------------------------------------------------------------------------

def new(map_key):
    return {'format': FORMAT, 'map': map_key, 'next_id': 1, 'rounds': [], 'findings': []}


def path(bundle):
    return os.path.join(bundle.zone, getattr(bundle, 'findings', FILE))       # a zone's: review.json (zonerun.ZoneBundle)


def load(bundle):
    """The map's findings, or an empty file when it has none. SystemExit when the file is broken."""
    p = path(bundle)
    if not os.path.exists(p):
        return new(bundle.map)
    with open(p, encoding='utf-8') as fh:
        doc = json.load(fh)
    bad = problems(doc)
    if bad:
        raise SystemExit(f'{p}: ' + '; '.join(bad))
    return doc


def text(doc):
    """The file as written: one-space indent, keys in their order, UTF-8 (as the notes files)."""
    return N._text(doc)


def save(bundle, doc):
    bad = problems(doc)
    if bad:
        raise SystemExit(f'{path(bundle)}: not written: ' + '; '.join(bad))
    from .imgio import atomic_write
    atomic_write(path(bundle), text(doc))


def now():
    return time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime())


def number(fid):
    m = ID_RE.match(fid) if isinstance(fid, str) else None
    return int(m.group(1)) if m else None


def take_id(doc):
    """The next id, F<nnn>; `next_id` moves past it, and past any id already in the file, so none is reused."""
    n = max([doc.get('next_id', 1)] + [number(f.get('id')) + 1 for f in doc['findings'] if number(f.get('id'))])
    doc['next_id'] = n + 1
    return f'F{n:03d}'


def find(doc, fid):
    return next((f for f in doc['findings'] if f.get('id') == fid), None)


# ---- what agents write ----------------------------------------------------------------------------------------------

def _clean(v, where, report, depth=0):
    """A JSON value that can be written: lone surrogates replaced, NaN, infinities and over-deep nesting null."""
    if isinstance(v, str):
        if SURROGATE.search(v):
            report.append(f'{where}: a broken character was replaced')
            return SURROGATE.sub('\ufffd', v)
        return v
    if v is None or isinstance(v, (bool, int)) or (isinstance(v, float) and math.isfinite(v)):
        return v
    if isinstance(v, (dict, list, tuple)) and depth < DEPTH:
        if isinstance(v, dict):
            return {_clean(str(k), where, report): _clean(x, f'{where}.{k}', report, depth + 1) for k, x in v.items()}
        return [_clean(x, f'{where}[{i}]', report, depth + 1) for i, x in enumerate(v, 1)]
    report.append(f'{where}: a value that cannot be kept was dropped')
    return None


def _blank(v, where, report):
    """The value with every leaking string blanked, and every entry with a leaking key dropped."""
    if isinstance(v, str):
        if N.leaks(v):
            report.append(f'{where}: {LEAK}; left blank')
            return ''
        return v
    if isinstance(v, dict):
        out = {}
        for k, x in v.items():
            if N.leaks(k):
                report.append(f'{where}: a key {LEAK}; dropped')
            else:
                out[k] = _blank(x, f'{where}.{k}', report)
        return out
    if isinstance(v, list):
        return [_blank(x, f'{where}[{i}]', report) for i, x in enumerate(v, 1)]
    return v


def _free_text(v, where, report):
    """A free text field: '' when absent, not text, or leaking."""
    if v is None:
        return ''
    if not isinstance(v, str):
        report.append(f'{where}: {_show(v)} is not text; left blank')
        return ''
    return _blank(v.strip(), where, report)


def _items(v, where, report):
    """A list field: [] when absent or no list."""
    if v is None:
        return []
    if not isinstance(v, list):
        report.append(f'{where}: want a list; nothing taken from it')
        return []
    return v


def _present(d):
    """An entry's fields, text stripped, fixed words in lower case; null is the same as absent."""
    out = {k: (v.strip() if isinstance(v, str) else v) for k, v in d.items() if v is not None}
    out.update({k: out[k].lower() for k in ENUMS if isinstance(out.get(k), str)})
    return out


def _unknown(d, known):
    """'' or what to say about the fields nobody reads."""
    odd = [_show(k) for k in d if k not in known]
    return f'unknown field {", ".join(odd)} (known: {", ".join(known)})' if odd else ''


def _good_box(d, where, report):
    """The entry without its box when that is bad: the place falls back to the cell's box."""
    p = _box_problem(d['box']) if 'box' in d else None
    if not p:
        return d
    report.append(f'{where}: {p}; taken without it')
    return {k: v for k, v in d.items() if k != 'box'}


def _show(v):
    s = repr(v)
    return s if len(s) <= TITLE_MAX else s[:TITLE_MAX] + '…'


def _reported(report):
    """The report as it may enter a sandbox: no broken characters, no leaks."""
    from .sandbox import TRACES
    return [TRACES.sub('[...]', SURROGATE.sub('\ufffd', line)) for line in report]


# ---- checks ---------------------------------------------------------------------------------------------------------

def _box_problem(box):
    if not (isinstance(box, list) and len(box) == 4 and all(
            isinstance(v, (int, float)) and not isinstance(v, bool) for v in box)):
        return f'box {_show(box)} is not [x0, y0, x1, y1]'
    x0, y0, x1, y1 = box
    if not (0 <= x0 < x1 <= SIZE and 0 <= y0 < y1 <= SIZE):
        return f'box {_show(box)} is not a box inside the {SIZE} px map'
    return None


def _cell_problem(cell):
    if cell is not None and not isinstance(cell, str):
        return f'{_show(cell)} is no cell'
    try:
        cell_box(cell)
    except ValueError as e:
        return str(e)
    return None


def finding_problems(f, new_one=True, leaks=True, maps=None):
    """What is wrong with one finding's fields (agent, cell, box, ids, severity, category, title, text); [] when
    fine. `new_one` is False for a change, which gives only the fields it sets. `leaks` runs the art leak check, which
    only text being written now gets: a committed file is not locked by a stricter check later. `maps`: a zone's (fields)."""
    out = []
    if maps is not None and (new_one or 'map' in f) and f.get('map') not in maps:
        out.append(f'map {_show(f.get("map"))} is not one of {", ".join(maps)}')
    want = {'agent': AGENTS, 'severity': SEVERITIES, 'category': CATEGORIES}
    for k, allowed in want.items():
        if (new_one or k in f) and f.get(k) not in allowed:
            out.append(f'{k} {_show(f.get(k))} is not one of {", ".join(allowed)}')
    if f.get('cell') is not None or (new_one and f.get('agent') in ROLES):
        p = _cell_problem(f.get('cell'))
        if p:
            out.append(p)
    if f.get('box') is not None:
        p = _box_problem(f['box'])
        if p:
            out.append(p)
    if 'ids' in f and not (isinstance(f['ids'], list) and all(isinstance(i, str) and i for i in f['ids'])):
        out.append(f'ids {_show(f["ids"])} is not a list of element ids')
    for k in ('title', 'text'):
        if k in f and not (isinstance(f[k], str) and f[k].strip()):
            out.append(f'{k} is empty or no text')
    if new_one and 'text' not in f:
        out.append('no text')
    for where, _ in (N.leaks({k: f[k] for k in EDITABLE if k in f}) if leaks else ()):
        out.append(f'{where[1:]} {LEAK}')
    return out


def problems(doc):
    """Format problems of a findings file; [] when it is fine."""
    if not isinstance(doc, dict) or doc.get('format') != FORMAT:
        return [f'format is not {FORMAT}']
    out = []
    if not isinstance(doc.get('map'), str):
        out.append('no map')
    if not isinstance(doc.get('next_id'), int) or doc['next_id'] < 1:
        out.append('next_id is not a positive number')
    if not isinstance(doc.get('rounds'), list) or not isinstance(doc.get('findings'), list):
        return out + ['rounds and findings must be lists']
    if not all(isinstance(r, dict) for r in doc['rounds']):
        out.append('a round is not an object')
    elif not all(isinstance(r.get('skipped', []), list) and all(isinstance(x, dict) for x in r.get('skipped', []))
                 for r in doc['rounds']):
        out.append("a round's skipped is not a list of objects")
    seen = set()
    for f in doc['findings']:
        fid = f.get('id') if isinstance(f, dict) else None
        n = number(fid)
        if n is None:
            out.append(f'finding id {fid!r} is not F<nnn>')
            continue
        if fid in seen:
            out.append(f'{fid} is there twice')
        seen.add(fid)
        if isinstance(doc.get('next_id'), int) and n >= doc['next_id']:
            out.append(f'{fid} is not below next_id {doc["next_id"]}')
        out += [f'{fid}: {p}' for p in finding_problems(f, leaks=False, maps=doc.get('maps'))]
        if not isinstance(f.get('title'), str) or not f['title'].strip():
            out.append(f'{fid}: no title')
        if f.get('status') not in STATUSES:
            out.append(f'{fid}: status {f.get("status")!r} is not one of {", ".join(STATUSES)}')
        if not isinstance(f.get('history'), list) or not f['history']:
            out.append(f'{fid}: no history')
            continue
        for i, h in enumerate(f['history'], 1):
            if not isinstance(h, dict) or not h.get('by'):
                out.append(f'{fid}: history entry {i} says nobody')
            elif 'reply' in h and h['reply'] not in REPLIES:
                out.append(f'{fid}: history entry {i}: reply {h["reply"]!r} is not one of {", ".join(REPLIES)}')
            elif 'status' in h and h['status'] not in STATUSES:
                out.append(f'{fid}: history entry {i}: status {h["status"]!r} is not one of {", ".join(STATUSES)}')
    return out


# ---- writing --------------------------------------------------------------------------------------------------------

def fields(doc):
    """What a finding may set in this file: with `map` in the zone review's, which has the zone's maps in `maps`."""
    return EDITABLE + (('map',) if 'maps' in doc else ())


def _title(f):
    if f.get('title'):
        return f['title'].strip()
    first = re.split(r'(?<=[.!?])\s', f['text'].strip(), maxsplit=1)[0]
    if len(first) <= TITLE_MAX:
        return first
    title = first[:TITLE_MAX - 1].rsplit(None, 1)[0] + '…'           # at a word's end
    return f'{f["category"]} finding' if N.leaks(title) else title   # a cut word may read as a leak


def _counts(findings):
    return {s: sum(1 for f in findings if f['severity'] == s) for s in SEVERITIES}


def counts_text(c):
    return ', '.join(f'{n} {s}' for s, n in c.items() if n) or 'none'


def _overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def _commit(target, doc):
    """Put the finished copy in the caller's document."""
    target.clear()
    target.update(doc)


def _settled(f):
    """Did a person set the finding's present `accepted` or `withdrawn`? Only a person's entry has no round; a
    `mg fresh` withdrawal (`fresh`) settles nothing."""
    now_ = f['status']
    if now_ not in ('accepted', 'withdrawn'):
        return False
    for h in reversed(f['history']):
        if h.get('status', now_) != now_:
            return False
        if 'status' in h and 'round' not in h and not h.get('fresh'):
            return True
    return False


def _severity_settled(f):
    return any('severity' in h and 'round' not in h for h in f['history'])


def _new_maybe_medplus(n):
    """May this entry, which was not taken, have been a med+ finding for a role? Yes unless it clearly was not."""
    if not isinstance(n, dict):
        return True
    n = _present(n)
    if n.get('severity') in SEVERITIES and n['severity'] not in MEDPLUS:
        return False
    return n.get('agent') not in AGENTS or n['agent'] in ROLES


def _change_maybe_medplus(f, c, unknown):
    """May this change, not taken or taken without its `unknown` fields, have left a med+ finding open for a role?
    f is None for an id the file does not have."""
    if f is not None and _settled(f):
        return False

    def meant(k, allowed):                             # the value meant, None when there is no telling
        if k in c:
            return c[k] if c[k] in allowed else None
        return None if f is None or unknown else f[k]

    severity = f['severity'] if f is not None and _severity_settled(f) else meant('severity', SEVERITIES)
    return (meant('status', STATUSES) in (None, 'open') and severity in (None, *MEDPLUS)
            and meant('agent', AGENTS) in (None, *ROLES))


class Merged(NamedTuple):
    """What merge_delta did: `report`, the lines for the reviewer's next round (the skipped entries included), and
    `skipped`, [{entry, why, medplus}], as the round's entry keeps it."""
    report: list
    skipped: list

    @property
    def medplus(self):
        """Was a skipped entry, or may it have been, an open med+ finding for a role?"""
        return any(x['medplus'] for x in self.skipped)


def merge_delta(doc, delta, loop, rnd, at=None, by=REVIEWER, resend=False):
    """Append one review's delta to the findings file (doc changes only once the whole delta is merged). Returns a
    Merged: the report and the skipped entries. SystemExit, with doc untouched, on a delta that is no delta or has
    none of its known fields, or on a round the file already has. `resend`: the reviewer sends what the file's latest
    round skipped again: the same round gets the rest, its `skipped` is what this delta leaves, and `sends` counts."""
    if not isinstance(delta, dict) or delta.get('format') not in (None, DELTA_FORMAT):
        raise SystemExit(f'{DELTA}: want a {DELTA_FORMAT} object with {", ".join(CONTENT)}')
    if all(delta.get(k) is None for k in CONTENT):
        raise SystemExit(_reported([f'{DELTA}: nothing in it that is known: it has {_show(list(delta))}, want '
                                    f'{", ".join(CONTENT)} ("new": [] for a review that found nothing)'])[0])
    latest = doc['rounds'][-1] if doc['rounds'] else {}
    if resend and (latest.get('loop'), latest.get('round')) != (loop, rnd):
        raise SystemExit(f'{doc["map"]}: loop {loop} review {rnd} is not the latest in {FILE}: nothing to send again')
    if not resend and any(r.get('loop') == loop and r.get('round') == rnd for r in doc['rounds']):
        raise SystemExit(f'{doc["map"]}: loop {loop} review {rnd} is in {FILE} already')
    target, doc = doc, copy.deepcopy(doc)
    at = at or now()
    report, skipped = [], []
    stamp = {'loop': loop, 'round': rnd}
    delta = _clean(delta, 'delta', report)

    def skip(entry, why, medplus, tail='; skipped'):
        report.append(f'{entry}: {why}{tail}')
        skipped.append({'entry': entry, 'why': _reported([why])[0], 'medplus': bool(medplus)})

    def entries_of(key):
        v = delta.get(key)
        if v is None and key == 'new':            # no word on new findings is not a clean review
            skip(key, 'missing: "new" must be a list ([] for a review that found nothing new)', True, '')
        if v is None or isinstance(v, list):
            return v or []
        skip(key, 'want a list', v or key == 'new', '; nothing taken from it')
        return []

    for k, v in delta.items():
        if k not in CONTENT + ('format',):
            held = any(_new_maybe_medplus(x) for x in v) if isinstance(v, list) else \
                bool(v.strip() if isinstance(v, str) else isinstance(v, dict) and v)
            skip(f'field {_reported([_show(k)])[0]}', f'unknown (known: {", ".join(CONTENT)})', held)

    touched = set()
    for i, c in enumerate(entries_of('changes'), 1):
        if not isinstance(c, dict):
            skip(f'change {i}', 'not an object', True)
            continue
        c = _present(c)
        unknown = _unknown(c, CHANGE + fields(doc))
        f = find(doc, c.get('id'))
        if f is None:
            why = f'no finding {_show(c.get("id"))}' + (f'; {unknown}' if unknown else '')
            skip(f'change {i}', why, _change_maybe_medplus(None, c, unknown))
            continue
        where = f'change {i} ({f["id"]})'
        if f['id'] in touched:
            report.append(f'{where}: a second change to {f["id"]} in one delta; both are read, in order')
        touched.add(f['id'])
        maybe = _change_maybe_medplus(f, c, unknown)
        c = _good_box(c, where, report)
        if 'severity' in c and c['severity'] != f['severity'] and _severity_settled(f):
            skip(where, f'a person set the severity to {f["severity"]}, which settles it', False,
                 '; severity not changed')
            del c['severity']
        why = c.get('why')
        sets = {k: c[k] for k in fields(doc) if k in c}
        bad = finding_problems(sets, new_one=False, maps=doc.get('maps'))
        if not isinstance(why, str) or not why:
            bad.append('no why')
        elif N.leaks(why):
            bad.append(f'why {LEAK}')
        if 'status' in c and c['status'] not in STATUSES:
            bad.append(f'status {_show(c["status"])} is not one of {", ".join(STATUSES)}')
        elif c.get('status', f['status']) != f['status'] and _settled(f):
            bad.append(f'a person set it to {f["status"]}, which settles it')
        if not bad:
            if 'cell' in sets and 'box' not in sets:
                sets['box'] = cell_box(sets['cell'])
            bad = finding_problems({**f, **sets}, leaks=False, maps=doc.get('maps'))       # the finding as the change would leave it
        if bad:
            skip(where, '; '.join(bad + ([unknown] if unknown else [])), maybe)
            continue
        if unknown:
            skip(where, unknown, maybe, '; the rest taken')
        changed = {k: [f.get(k), v] for k, v in sets.items() if f.get(k) != v}
        if 'status' in c:
            f['status'] = c['status']
        f.update({k: v for k, (_, v) in changed.items()})
        entry = {**stamp, 'by': by, 'status': f['status'], 'text': why}
        if changed:
            entry['set'] = changed
        f['history'].append(entry)
        if 'status' not in c and f['status'] != 'open' and {'severity', 'text'} & set(changed):
            report.append(f'{where}: its {" and ".join(k for k in ("severity", "text") if k in changed)} changed, but it '
                          f'is {f["status"]} and stays so' + ('; a person settled it' if _settled(f) else
                                                              ': send "status": "open" with it to reopen it'))

    raised = []
    for i, n in enumerate(entries_of('new'), 1):
        where = f'new finding {i}'
        if not isinstance(n, dict):
            skip(where, 'not an object', True)
            continue
        n = _good_box(_present(n), where, report)
        unknown = _unknown(n, fields(doc))
        bad = finding_problems(n, maps=doc.get('maps'))
        if bad:
            skip(where, '; '.join(bad + ([unknown] if unknown else [])), _new_maybe_medplus(n))
            continue
        if unknown:
            report.append(f'{where}: {unknown}; the rest taken')
        twin = next((g for g in doc['findings'] if resend and (g['loop'], g['raised']) == (loop, rnd) and (
            g['status'] == 'open' or _settled(g)) and all(
            g.get(k) == n.get(k) for k in ('map', 'agent', 'cell', 'category', 'text'))), None)
        if twin:
            was = twin['severity']
            report.append(f'{where}: taken the first time, as {twin["id"]}')
            if n['severity'] != was and _severity_settled(twin):
                report[-1] += f'; a person set its severity to {was}, which settles it'
            elif n['severity'] != was:
                twin['severity'] = n['severity']
                twin['history'].append({**stamp, 'by': by, 'status': twin['status'], 'text': 'sent again with another '
                                        'severity', 'set': {'severity': [was, n['severity']]}})
                report[-1] += f'; its severity is {n["severity"]} now'
            continue
        box = n.get('box') or (cell_box(n['cell']) if n.get('cell') else None)
        f = {'id': take_id(doc), **({'map': n['map']} if 'maps' in doc else {}), 'agent': n['agent']}
        if n.get('cell'):
            f['cell'] = n['cell']
        if box:
            f['box'] = box
        if n.get('ids'):
            f['ids'] = n['ids']
        f.update({'severity': n['severity'], 'category': n['category'], 'status': 'open', 'loop': loop,
                  'raised': rnd, 'title': _title(n), 'text': n['text'],
                  'history': [{**stamp, 'by': by, 'status': 'open', 'text': 'raised'}]})
        if box:
            near = [g['id'] for g in doc['findings'] if g['agent'] == f['agent'] and g.get('map') == f.get('map') and g.get('box')
                    and (g['status'] in ('fixed', 'accepted') or _settled(g)) and not earlier_run(g)
                    and _overlap(g['box'], box)]
            if near:
                report.append(f'{f["id"]} lies on {", ".join(near)} (dealt with this run): if it is the same point, '
                              f'it is a duplicate: reopen that one with every point {f["id"]} makes, and set '
                              f'{f["id"]} withdrawn, why "duplicate of {near[0]}"; unless a person settled it')
        doc['findings'].append(f)
        raised.append(f)

    entry = {**stamp, 'at': at}
    if resend:
        entry = {**{k: v for k, v in latest.items() if k != 'skipped'}, 'at': at, 'sends': latest.get('sends', 1) + 1}
    for k in ('reviewed', 'coverage', 'notes'):
        if isinstance(delta.get(k), dict):
            kept = _blank(delta[k], k, report)
            if kept:
                entry[k] = {**entry.get(k, {}), **kept}
        elif delta.get(k) is not None:
            report.append(f'{k}: want an object; left out')
    entry['summary'] = _free_text(delta.get('summary'), 'summary', report) or \
        f'{len(raised)} new ({counts_text(_counts(raised))}); open med+: {len(open_medplus(doc))}' + \
        (f'; skipped: {len(skipped)}' if skipped else '')
    if skipped:
        entry['skipped'] = skipped
    if resend:
        doc['rounds'].pop()
    doc['rounds'].append(entry)
    silent = [f['id'] for f in doc['findings'] if f['status'] == 'open' and f['agent'] in ROLES
              and not any(h.get('loop') == loop and h.get('round') == rnd and h.get('by') == by
                          for h in f['history'])]
    if silent:
        report.append(f'open findings you gave no word on this round: {", ".join(silent)}')
    _commit(target, doc)
    return Merged(_reported(report), skipped)


def latest(doc):
    """(loop, round) of the file's latest review, which a role's replies answer; (0, 0) before any."""
    last = doc['rounds'][-1] if doc['rounds'] else {}
    return last.get('loop', 0), last.get('round', 0)


def add_replies(doc, role, replies, loop, rnd, comments=False, zone=None):
    """Append a role's replies, [{id, reply, text, changed}], verbatim as history entries (doc changes only once all
    are in; a reply the round already has is not doubled). Status never changes. `comments`: an entry may lack `reply`
    (a role's out/findings.json of before 2026-12-19, which only says what was done). Returns the report: what was
    skipped or blanked, and the role's open findings it did not answer (`zone`: open_for's)."""
    target, doc = doc, copy.deepcopy(doc)
    report = []
    answered = set()
    for i, r in enumerate(_items(_clean(replies, 'replies', report), 'replies', report), 1):
        if not isinstance(r, dict):
            report.append(f'reply {i}: not an object; skipped')
            continue
        r = _present(r)
        f = find(doc, r.get('id'))
        if f is None:
            report.append(f'reply {i}: no finding {_show(r.get("id"))}; skipped')
            continue
        where = f'reply {i} ({f["id"]})'
        unknown = _unknown(r, REPLY)
        if unknown:
            report.append(f'{where}: {unknown}')
        if r.get('reply') not in REPLIES and not (comments and 'reply' not in r):
            report.append(f'{where}: reply {_show(r.get("reply"))} is not one of {", ".join(REPLIES)}; skipped')
            continue
        entry = {'loop': loop, 'round': rnd, 'by': role, **({'reply': r['reply']} if 'reply' in r else {}),
                 'text': _free_text(r.get('text'), f'{where}: text', report)}
        changed = []
        for x in _items(r.get('changed'), f'{where}: changed', report):
            x = _free_text(x, f'{where}: changed', report)
            if x:
                changed.append(x)
        if changed:
            entry['changed'] = changed
        if f['agent'] != role:
            report.append(f'{where}: it is for the {f["agent"]}; taken as a comment')
        if entry not in f['history']:
            f['history'].append(entry)
        answered.add(f['id'])
    missing = [f['id'] for f in open_for(doc, role, zone) if f['id'] not in answered]
    if missing:
        report.append(f'no reply from the {role} to {", ".join(missing)}')
    _commit(target, doc)
    return _reported(report)


def person(doc, fid, by, text, status=None, severity=None, at=None):
    """A person's word on a finding (`mg findings reply`): a history entry, and the status or severity it sets.
    A person's entry settles the point. Returns the entry. SystemExit, with nothing written, on text that leaks: the
    person is there to reword it (as `notes add`)."""
    f = find(doc, fid)
    if f is None:
        raise SystemExit(f'{doc["map"]}: no finding {fid}')
    if status is not None and status not in STATUSES:
        raise SystemExit(f'status {status!r} is not one of {", ".join(STATUSES)}')
    if severity is not None and severity not in SEVERITIES:
        raise SystemExit(f'severity {severity!r} is not one of {", ".join(SEVERITIES)}')
    if not (by and text and text.strip()):
        raise SystemExit('findings reply: give who (--by) and the text')
    by, text = (SURROGATE.sub('\ufffd', v).strip() for v in (by, text))
    for _, m in N.leaks(text):
        raise SystemExit(f'findings reply: "{m}": findings reach the agents, they must not draw on the art')
    entry = {'by': by, 'at': at or now(), 'text': text}
    if status:
        f['status'] = entry['status'] = status
    if severity:
        entry['severity'] = severity                   # also when it stays: the person settled it
    if severity and severity != f['severity']:
        entry['set'] = {'severity': [f['severity'], severity]}
        f['severity'] = severity
    f['history'].append(entry)
    return entry


def withdraw_open(doc, by, why, at=None):
    """Withdraw every open finding (`mg fresh`); a repeat can still reopen one. The findings and next_id stay, so
    notes that cite ids still resolve and no id is reused. Every other finding gets a `fresh` entry too, without a
    status: what the roles said before it was about a map that is gone (`for_agents`). Returns the ids withdrawn."""
    out = []
    for f in doc['findings']:
        entry = {'by': by, 'at': at or now(), 'text': why, 'fresh': True}
        if f['status'] == 'open':
            f['status'] = entry['status'] = 'withdrawn'
            out.append(f['id'])
        elif f['history'][-1].get('fresh'):
            continue
        f['history'].append(entry)
    return out


def since_fresh(f):
    """The finding's history after the last `mg fresh`, or None when there was none since it was raised."""
    for i in range(len(f['history']) - 1, -1, -1):
        if f['history'][i].get('fresh'):
            return f['history'][i + 1:]
    return None


def earlier_run(f):
    """Whether the finding is of a run before the last `mg fresh` and only the roles spoke on it since (for_agents
    marks such a closed one `earlier_run`): a new finding on the same place is no duplicate of it."""
    new_ = since_fresh(f)
    return new_ is not None and all(h['by'] in ROLES for h in new_)


def for_agents(doc):
    """The document as the agents get it: without what the roles answered before the last `mg fresh`. They draw anew;
    what people and the reviewer said stays. A finding nobody but a role spoke on since, and no person ruled on, is
    marked `earlier_run`: its "fixed" is about a drawing that is gone, and no order for this one. The reviewer's words on each cell stay here too."""
    doc = copy.deepcopy(doc)
    for r in doc['rounds']:
        r.pop('coverage', None)
    for i, f in enumerate(doc['findings']):
        new_ = since_fresh(f)
        if new_ is not None:
            old = f['history'][:len(f['history']) - len(new_)]
            f['history'] = [h for h in old if h['by'] not in ROLES] + new_
            if f['status'] != 'open' and not _settled(f) and earlier_run(f):
                f = doc['findings'][i] = {'id': f['id'], 'earlier_run': EARLIER, **f}
    return doc


def taken(doc):
    """['F003 (<title>)'] of the findings the latest round raised or spoke on: what a resend need not repeat."""
    at = [(r['loop'], r['round']) for r in doc['rounds'][-1:]]
    return [f'{f["id"]} ({f["title"]})' for f in doc['findings']
            if any(h.get('by') == REVIEWER and (h.get('loop'), h.get('round')) in at for h in f['history'])]


def replies_since(doc):
    """The ids of the findings a role answered, or a person spoke on, since the latest review."""
    at = latest(doc)
    when = doc['rounds'][-1].get('at', '') if doc['rounds'] else ''
    return [f['id'] for f in doc['findings'] if any(
        (h.get('loop'), h.get('round')) == at if h['by'] in ROLES else
        'round' not in h and h.get('at', '') >= when for h in (f['history'] if since_fresh(f) is None else since_fresh(f)))]


# ---- reading --------------------------------------------------------------------------------------------------------

def open_medplus(doc):
    """The loop-end rule (plan C.4): the open critical, high and med findings for a role. Empty: the loop is done."""
    return [f for f in doc['findings']
            if f['agent'] in ROLES and f['severity'] in MEDPLUS and f['status'] == 'open']


def skipped_medplus(doc):
    """What the latest round skipped that was, or may have been, an open med+ finding for a role."""
    return [x for x in (doc['rounds'][-1].get('skipped') or [] if doc['rounds'] else []) if x.get('medplus')]


def loop_done(doc):
    """No open med+ finding for a role, and none that may have been lost on the way in. When only a skipped entry
    holds the loop, `route` is empty: the reviewer goes again, with the report, before any role does."""
    return not open_medplus(doc) and not skipped_medplus(doc)


def had_its_turn(f, zone=None):
    """Whether this finding, a map's copy of a low one of the zone review, was sent to its role before: it goes once, then
    stays open for the report. `zone`: the zone review ([loop, round]) whose fixes run now; what it sent goes."""
    at = [h['zone'] for h in f['history'] if 'zone' in h]
    return f['severity'] not in MEDPLUS and bool(at) and zone not in at


def open_for(doc, role, zone=None):
    """Every open finding for one role, lows included, worst first; without those that `had_its_turn`."""
    return sorted((f for f in doc['findings'] if f['agent'] == role and f['status'] == 'open'
                   and not had_its_turn(f, zone)), key=_order)


def route(doc):
    """The roles to rerun after a review, the earliest with an open finding first and every later role after it;
    [] when no med+ finding is open (see loop_done: that alone does not end the loop)."""
    if not open_medplus(doc):
        return []
    first = min(ROLES.index(f['agent']) for f in doc['findings'] if f['agent'] in ROLES and f['status'] == 'open'
                and not had_its_turn(f))
    return list(ROLES[first:])


def _order(f):
    return SEVERITIES.index(f['severity']), number(f['id'])


def _in_cell(f, cell):
    if f.get('cell') == cell or (f.get('cell') or '').startswith(cell + '/'):
        return True
    return bool(f.get('box')) and _overlap(f['box'], cell_box(cell))


def select(doc, agent=None, open_only=False, cell=None, status=None):
    """`mg findings list`: findings by agent, open only or a status, and cell (a cell or sub-cell: its own and every
    finding whose box overlaps it), worst first."""
    if cell:
        cell_box(cell)                                  # ValueError on a bad cell
    out = [f for f in doc['findings']
           if (agent is None or f['agent'] == agent) and (not open_only or f['status'] == 'open')
           and (status is None or f['status'] == status) and (cell is None or _in_cell(f, cell))]
    return sorted(out, key=_order)


def entries(findings):
    """Findings verbatim, as the round messages quote them: one JSON object per line, history left out."""
    return '\n'.join(json.dumps({k: v for k, v in f.items() if k != 'history'}, ensure_ascii=False)
                     for f in findings)


# ---- review.md and the PR section -----------------------------------------------------------------------------------

def _cell(s):
    return str(s).replace('|', '\\|').replace('\n', ' ')


def _table(findings):
    rows = ['| Id | Severity | For | Cell | Category | Status | Finding |', '|---|---|---|---|---|---|---|']
    rows += [f'| {f["id"]} | {f["severity"]} | {f["agent"]} | {f.get("cell", "")} | {f["category"]} | '
             f'{f["status"]} | {_cell(f["title"])} |' for f in findings]
    return rows


def _who(h):
    when = f'loop {h["loop"]} review {h["round"]}' if 'round' in h else h.get('at', '')
    what = h.get('reply') or h.get('status') or 'note'
    return f'{when}, {h["by"]} ({what})'


def _skips(doc):
    return [f'- {x.get("entry", "")}: {x.get("why", "")}' for x in skipped_medplus(doc)]


def render(doc):
    """review.md: the latest round, what is open, and every finding with its history."""
    out = [f'# Review of map {doc["map"]}', '']
    if doc['rounds']:
        r = doc['rounds'][-1]
        out += [f'Latest: loop {r["loop"]} review {r["round"]}, {r["at"]}. {r.get("summary", "")}', '']
    med = open_medplus(doc)
    out.append(f'Open med+ for the roles: {len(med)}' + (' (the loop is done)' if loop_done(doc) else '') + '.')
    if skipped_medplus(doc):
        out += ['', 'Skipped in the latest round and possibly med+, so the loop is not done:', ''] + _skips(doc)
    out.append('')
    now_ = [f for f in doc['findings'] if this_run(f)]
    by_status = {s: [f for f in now_ if f['status'] == s] for s in STATUSES}
    for s in STATUSES:
        if by_status[s]:
            out += [f'## {s.capitalize()} ({counts_text(_counts(by_status[s]))})', '']
            out += _table(sorted(by_status[s], key=_order)) + ['']
    before = [f for f in doc['findings'] if not this_run(f)]
    if before:                                    # as render_pr: their fixes are not this run's
        c = {s: sum(1 for f in before if f['status'] == s) for s in STATUSES}
        out += [f'## Earlier runs, before the last `mg fresh` ({counts_text(c)})', '']
        out += _table(sorted(before, key=lambda f: (STATUSES.index(f['status']), _order(f)))) + ['']
    if doc['rounds']:
        out += ['## Rounds', '']
        for r in doc['rounds']:
            cov = r.get('coverage') or {}
            extra = f' Coverage: {json.dumps(cov, ensure_ascii=False)}.' if cov else ''
            out.append(f'- Loop {r["loop"]} review {r["round"]} ({r["at"]}): {r.get("summary", "")}{extra}')
        out.append('')
    if doc['findings']:
        out += ['## Findings', '']
        for f in sorted(doc['findings'], key=_order):
            place = ' '.join(x for x in (f.get('cell'), f'box {f["box"]}' if f.get('box') else '') if x)
            out += [f'### {f["id"]}: {f["title"]}', '',
                    f'{f["severity"]} {f["category"]} for the {f["agent"]}, {f["status"]}. {place}'.rstrip(), '',
                    f['text'], '']
            if f.get('ids'):
                out += ['Elements: ' + ', '.join(f['ids']), '']
            out += [f'- {_who(h)}: {h.get("text", "")}' for h in f['history']] + ['']
    return '\n'.join(out).rstrip() + '\n'


def this_run(f):
    """Whether the finding is this run's: raised since the last `mg fresh`, or ruled on again since (reopened, say)."""
    since = since_fresh(f)
    return since is None or any('status' in h for h in since)


def render_pr(doc):
    """The PR body's findings section: counts, the open lows left for the owner, the data and compose findings. The
    counts are this run's: the findings raised since the last `mg fresh`, and an older one the reviewer or a person
    ruled on again since (reopened, say). Those of the runs before it get one line of their own, so their fixes are not
    read as this run's."""
    out = ['### Findings', '']
    now_ = [f for f in doc['findings'] if this_run(f)]
    before = [f for f in doc['findings'] if not this_run(f)]
    out.append(f'{len(now_)} findings, ' + ', '.join(f'{sum(1 for f in now_ if f["status"] == s)} {s}'
                                                    for s in STATUSES) + '.')
    if before:
        c = {s: sum(1 for f in before if f['status'] == s) for s in STATUSES}
        out.append(f'Before the last `mg fresh`, earlier runs: {len(before)} findings, {counts_text(c)}; not counted '
                   'above.')
    med = open_medplus(doc)
    if med:
        out += ['', 'Open med+ (the loop ended on its review limit):', ''] + _table(sorted(med, key=_order))
    if skipped_medplus(doc):
        out += ['', 'Skipped in the last review and possibly med+:', ''] + _skips(doc)
    lows = [f for f in doc['findings'] if f['agent'] in ROLES and f['status'] == 'open' and f['severity'] == 'low']
    if lows:
        out += ['', 'Open lows, for the owner:', ''] + _table(sorted(lows, key=_order))
    owner = [f for f in doc['findings'] if f['agent'] not in ROLES and f['status'] == 'open']
    if owner:
        out += ['', 'Data and compose findings, for the owner:', ''] + _table(sorted(owner, key=_order))
    return '\n'.join(out) + '\n'
