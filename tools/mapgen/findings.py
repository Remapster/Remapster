"""A map's findings file (tooling plan 2026-12-19, section C). Our own code.

zones/<zone>/map<N>/findings.json is committed with the map. It holds every finding the reviewer ever raised on the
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
- `status`: open, fixed, withdrawn or accepted. Only the reviewer (`merge_delta`) or a person (`person`) sets it.
  `accepted` is "looked at, it is OK". A repeat reopens the same id; it never gets a new one.
- Role replies (`add_replies`) are history entries with `reply` (fixed, partly, refused, question). They never change
  `status`: a role's "fixed" stays open until the reviewer or a person rules.
- Ids are F<nnn> from `next_id`, unique per map and never reused.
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
A finding a person accepted stays accepted: the reviewer may comment on it, not reopen it.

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
TITLE_MAX = 80
DEPTH = 20                                  # nesting kept in what an agent writes
LEAK = 'names a source no agent may know of'            # worded to pass the leak check itself
SURROGATE = re.compile('[\ud800-\udfff]')    # half a character: JSON can hold one, UTF-8 cannot


# ---- the file -------------------------------------------------------------------------------------------------------

def new(map_key):
    return {'format': FORMAT, 'map': map_key, 'next_id': 1, 'rounds': [], 'findings': []}


def path(bundle):
    return os.path.join(bundle.zone, FILE)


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
    """An entry's fields, text stripped; null is the same as absent."""
    return {k: (v.strip() if isinstance(v, str) else v) for k, v in d.items() if v is not None}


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


def finding_problems(f, new_one=True, leaks=True):
    """What is wrong with one finding's fields (agent, cell, box, ids, severity, category, title, text); [] when
    fine. `new_one` is False for a change, which gives only the fields it sets. `leaks` runs the art leak check, which
    only text being written now gets: a committed file is not locked by a stricter check later."""
    out = []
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
        out += [f'{fid}: {p}' for p in finding_problems(f, leaks=False)]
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


def _person_accepted(f):
    """Did a person set the finding's present `accepted`? (Only a person's entry has no round.)"""
    for h in reversed(f['history']):
        if h.get('status', 'accepted') != 'accepted':
            return False
        if 'status' in h and 'round' not in h:
            return f['status'] == 'accepted'
    return False


def merge_delta(doc, delta, loop, rnd, at=None, by=REVIEWER):
    """Append one review's delta to the findings file (doc changes only once the whole delta is merged). Returns the
    report: a list of lines about what was skipped or needs the reviewer's eye next round ([] when everything was
    taken). SystemExit, with doc untouched, on a delta that is no delta, or on a round the file already has."""
    if not isinstance(delta, dict) or delta.get('format') not in (None, DELTA_FORMAT):
        raise SystemExit(f'{DELTA}: want a {DELTA_FORMAT} object')
    if any(r.get('loop') == loop and r.get('round') == rnd for r in doc['rounds']):
        raise SystemExit(f'{doc["map"]}: loop {loop} review {rnd} is in {FILE} already')
    target, doc = doc, copy.deepcopy(doc)
    at = at or now()
    report = []
    stamp = {'loop': loop, 'round': rnd}
    delta = _clean(delta, 'delta', report)

    for i, c in enumerate(_items(delta.get('changes'), 'changes', report), 1):
        if not isinstance(c, dict):
            report.append(f'change {i}: not an object; skipped')
            continue
        c = _present(c)
        f = find(doc, c.get('id'))
        if f is None:
            report.append(f'change {i}: no finding {_show(c.get("id"))}; skipped')
            continue
        why = c.get('why')
        if not isinstance(why, str) or not why:
            report.append(f'change {i} ({f["id"]}): no why; skipped')
            continue
        sets = {k: c[k] for k in EDITABLE if k in c}
        bad = finding_problems(sets, new_one=False) + ([f'why {LEAK}'] if N.leaks(why) else [])
        if 'status' in c and c['status'] not in STATUSES:
            bad.append(f'status {_show(c["status"])} is not one of {", ".join(STATUSES)}')
        elif c.get('status', 'accepted') != 'accepted' and _person_accepted(f):
            bad.append('a person accepted it, which settles it')
        if not bad:
            if 'cell' in sets and 'box' not in sets:
                sets['box'] = cell_box(sets['cell'])
            bad = finding_problems({**f, **sets}, leaks=False)       # the finding as the change would leave it
        if bad:
            report.append(f'change {i} ({f["id"]}): {"; ".join(bad)}; skipped')
            continue
        changed = {k: [f.get(k), v] for k, v in sets.items() if f.get(k) != v}
        if 'status' in c:
            f['status'] = c['status']
        f.update({k: v for k, (_, v) in changed.items()})
        entry = {**stamp, 'by': by, 'status': f['status'], 'text': why}
        if changed:
            entry['set'] = changed
        f['history'].append(entry)

    raised = []
    for i, n in enumerate(_items(delta.get('new'), 'new', report), 1):
        if not isinstance(n, dict):
            report.append(f'new finding {i}: not an object; skipped')
            continue
        n = _present(n)
        bad = finding_problems(n)
        if bad:
            report.append(f'new finding {i}: {"; ".join(bad)}; skipped')
            continue
        box = n.get('box') or (cell_box(n['cell']) if n.get('cell') else None)
        f = {'id': take_id(doc), 'agent': n['agent']}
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
            near = [g['id'] for g in doc['findings'] if g['agent'] == f['agent'] and g.get('box')
                    and g['status'] in ('fixed', 'accepted') and _overlap(g['box'], box)]
            if near:
                report.append(f'{f["id"]} lies on {", ".join(near)} (fixed or accepted): if it is the same point, '
                              f'withdraw {f["id"]} and reopen that one, unless a person accepted it')
        doc['findings'].append(f)
        raised.append(f)

    entry = {**stamp, 'at': at}
    for k in ('reviewed', 'coverage', 'notes'):
        if isinstance(delta.get(k), dict):
            kept = _blank(delta[k], k, report)
            if kept:
                entry[k] = kept
        elif delta.get(k) is not None:
            report.append(f'{k}: want an object; left out')
    entry['summary'] = _free_text(delta.get('summary'), 'summary', report) or \
        f'{len(raised)} new ({counts_text(_counts(raised))}); open med+: {len(open_medplus(doc))}'
    doc['rounds'].append(entry)
    silent = [f['id'] for f in doc['findings'] if f['status'] == 'open' and f['agent'] in ROLES
              and not any(h.get('loop') == loop and h.get('round') == rnd and h.get('by') == by
                          for h in f['history'])]
    if silent:
        report.append(f'open findings you gave no word on this round: {", ".join(silent)}')
    _commit(target, doc)
    return _reported(report)


def add_replies(doc, role, replies, loop, rnd):
    """Append a role's replies, [{id, reply, text, changed}], verbatim as history entries (doc changes only once all
    are in; a reply the round already has is not doubled). Status never changes. Returns the report: what was skipped
    or blanked, and the role's open findings it did not answer."""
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
        if r.get('reply') not in REPLIES:
            report.append(f'{where}: reply {_show(r.get("reply"))} is not one of {", ".join(REPLIES)}; skipped')
            continue
        entry = {'loop': loop, 'round': rnd, 'by': role, 'reply': r['reply'],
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
    missing = [f['id'] for f in open_for(doc, role) if f['id'] not in answered]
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
    if severity and severity != f['severity']:
        entry['set'] = {'severity': [f['severity'], severity]}
        f['severity'] = severity
    f['history'].append(entry)
    return entry


def withdraw_open(doc, by, why, at=None):
    """Withdraw every open finding (`mg fresh`). The findings and next_id stay, so notes that cite ids still resolve
    and no id is reused. Returns the ids withdrawn."""
    out = []
    for f in doc['findings']:
        if f['status'] == 'open':
            f['status'] = 'withdrawn'
            f['history'].append({'by': by, 'at': at or now(), 'status': 'withdrawn', 'text': why})
            out.append(f['id'])
    return out


# ---- reading --------------------------------------------------------------------------------------------------------

def open_medplus(doc):
    """The loop-end rule (plan C.4): the open critical, high and med findings for a role. Empty: the loop is done."""
    return [f for f in doc['findings']
            if f['agent'] in ROLES and f['severity'] in MEDPLUS and f['status'] == 'open']


def loop_done(doc):
    return not open_medplus(doc)


def open_for(doc, role):
    """Every open finding for one role, lows included, worst first."""
    return sorted((f for f in doc['findings'] if f['agent'] == role and f['status'] == 'open'), key=_order)


def route(doc):
    """The roles to rerun after a review, the earliest with an open finding first and every later role after it;
    [] when the loop is done."""
    if loop_done(doc):
        return []
    first = min(ROLES.index(f['agent']) for f in doc['findings'] if f['agent'] in ROLES and f['status'] == 'open')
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


def render(doc):
    """review.md: the latest round, what is open, and every finding with its history."""
    out = [f'# Review of map {doc["map"]}', '']
    if doc['rounds']:
        r = doc['rounds'][-1]
        out += [f'Latest: loop {r["loop"]} review {r["round"]}, {r["at"]}. {r.get("summary", "")}', '']
    med = open_medplus(doc)
    out.append(f'Open med+ for the roles: {len(med)}' + (' (the loop is done)' if not med else '') + '.')
    out.append('')
    by_status = {s: [f for f in doc['findings'] if f['status'] == s] for s in STATUSES}
    for s in STATUSES:
        if by_status[s]:
            out += [f'## {s.capitalize()} ({counts_text(_counts(by_status[s]))})', '']
            out += _table(sorted(by_status[s], key=_order)) + ['']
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


def render_pr(doc):
    """The PR body's findings section: counts, the open lows left for the owner, the data and compose findings."""
    out = ['### Findings', '']
    total = len(doc['findings'])
    out.append(f'{total} findings, ' + ', '.join(f'{sum(1 for f in doc["findings"] if f["status"] == s)} {s}'
                                                for s in STATUSES) + '.')
    med = open_medplus(doc)
    if med:
        out += ['', 'Open med+ (the loop ended on its review limit):', ''] + _table(sorted(med, key=_order))
    lows = [f for f in doc['findings'] if f['agent'] in ROLES and f['status'] == 'open' and f['severity'] == 'low']
    if lows:
        out += ['', 'Open lows, for the owner:', ''] + _table(sorted(lows, key=_order))
    owner = [f for f in doc['findings'] if f['agent'] not in ROLES and f['status'] == 'open']
    if owner:
        out += ['', 'Data and compose findings, for the owner:', ''] + _table(sorted(owner, key=_order))
    return '\n'.join(out) + '\n'
