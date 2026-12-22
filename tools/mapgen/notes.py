"""Feedback and status files of the three drawing roles (SPEC.md section 18). Our own code.

Each map's folder (zones/<zone>/<id>/) holds, per role (surveyor, cartographer, decorator):
- <role>.feedback.json: instructions and things to look at for that role on this map, written by the editors only (SPEC 21);
  reviewer.feedback.json holds the editors' feedback for the reviewer. What the reviewer finds is in findings.json (findings.py);
- <role>.status.json: the role's state, decisions, handoff, its runs and the role's history, for the role's next session;
- reports/<role>.md: the report the role keeps for itself and for the editors (its out/report.md), from its last run.

    feedback: {"format": "remapster-feedback/1", "role": "cartographer",
             "remarks": [{"id": "tenshodo-hall", "by": "editor", "at": "2026-12-15", "kind": "draw",
                        "applies_to": {"box": [10, 20, 30, 40]}, "units": "map", "text": "...", "why": "...",
                        "refs": ["F012"]}]}
    status: {"format": "remapster-status/2", "role": "surveyor", "state": "approved",
             "approvals": [{"by": "editor", "at": "2026-12-15", "what": "...", "pr": "<PR URL>", "commit": "<sha>",
                            "inputs": {"surveyor.feedback.json": "<git blob>", "frame.json": "<git blob>", ...},
                            "outputs": {"trim.json": "<git blob>", ...}}],
             "decisions": [{"at": ..., "by": ..., "text": ..., "applies_to": ...}],
             "handoff": [{"id": ..., "at": ..., "by": ..., "for": ["decorator"], "text": ..., "applies_to": ...}],
             "history": [{"at": ..., "by": ..., "what": ..., "commit": ...}],
             "pending": [{"at": ..., "by": ..., "what": ..., "outputs": {"drawing.svg": "<git blob>"}}]}

`applies_to` names what a remark is about: any of `sub_area` (an id), `box` ([u0, v0, u1, v1] map units), `feature`
(a feature id of features.geojson) and `name`. `units` says what a box is in: `map` (`add_note` writes it, and a remark
without `units` is the same) or `px`; the surveyor's sandbox has `box_mu`, the box in map units, beside it. Remark
kinds that tools act on:
- `exclude`: no floor, room or door is expected there (the brief, the criteria). On a `sub_area` (the whole
  room; a `box` beside it only says where it is, and an `h` is ignored: `problems` reports it) or a `box` (`h`,
  [lo, hi] yalm, limits it to those heights), in the surveyor's or the cartographer's feedback (`excludes`), it counts
  as a `notfloor` op of the trim (notfloor.py): the next `extract build` takes the floor out of walkable.geojson and
  the level height maps;
- `floor`: floor there is not walkable, for the reason in `reason`; the brief lists it with that reason;
- `review`: a spot (`name`, `box`) that `drawsheet` and `extract sheet` show close up.
Other kinds (`draw`, `confirm`, `note`, ...) are read by the role and by the editors.

`refs` names findings of findings.json the remark is about (`feedback add --finding F012`).

An editor's `text` is an instruction in their own words: it may give px of the 2048 px map, map units or only
directions. Nothing converts it (layout.px_gloss adds the px of a position marked as map units in the sandboxes).

Feedback is input to the roles, so it passes the same leak check as the agent's sandbox (sandbox.TRACES): none of the
hand-drawn maps and no description of one. An editor's name is no leak.

The editor approves by merging the map's pull request (SPEC 21): a role's outputs that are the files on origin/master are
approved, others are pending (`pending`). Nothing records that. `approve` is for the editor, to approve outputs no merge
has brought there yet.

A run records the git blobs of the role's real inputs (`inputs`: its feedback and every zones/ file it reads,
sandbox.Role.reads) and of what it made (`outputs`), under `pending` (`mark_pending`). A role is stale when its inputs
are not those of its last record, and every later role is stale after it (`stale`); skill or tool edits never make a role
stale. Only the files the role reads or makes today count: older records also have the extraction's files (extract/*),
which are no longer committed (trim.json stands for them), and those entries are ignored.
`record_run` is agent-out's entry: the run in the history and the role's `handoff` (its out/handoff.json), which is how
a role hands facts to the later ones (the brief prints them), to the reviewer (round.json) and to the editor. An entry's
`for` says whom: roles, `reviewer` or `editor`; without it, everyone later. A status file written before 2026-12-19 has
`findings` instead, until the role's next run.
"""
import fnmatch
import glob
import json
import os
import subprocess
import time

from .imgio import json_text

ROLES = ('surveyor', 'cartographer', 'decorator')
EDITOR = 'editor'
MAIN = 'origin/master'                      # where the map's pull request merges: what is there is approved
NOTE_ROLES = ROLES + ('reviewer',)          # reviewer.feedback.json: what the editors ask the reviewer to look at (SPEC 27)
NOTES_FORMAT = 'remapster-feedback/1'
STATUS_FORMAT = 'remapster-status/2'
EXCLUDE_ROLES = ('surveyor', 'cartographer')    # whose `exclude` remarks count
ACTIONS = ('exclude', 'floor', 'review')


def notes_path(bundle, role):
    return os.path.join(bundle.zone, f'{role}.feedback.json')


def status_path(bundle, role):
    return os.path.join(bundle.zone, f'{role}.status.json')


def _read(path):
    if not os.path.exists(path):
        return None
    with open(path, encoding='utf-8') as fh:
        return json.load(fh)


def notes(bundle, role=None):
    """The notes of one role, or of every role (each with its `role`)."""
    out = []
    for r in ([role] if role else ROLES):
        doc = _read(notes_path(bundle, r)) or {}
        out += [{**n, 'role': r} for n in doc.get('remarks', [])]
    return out


def status(bundle, role):
    return _read(status_path(bundle, role)) or {'format': STATUS_FORMAT, 'role': role}


def excludes(bundle):
    """The `exclude` remarks that count, for the checks (`excluded`) and for the floor (notfloor.ops) alike."""
    return [n for r in EXCLUDE_ROLES for n in notes(bundle, r) if n.get('kind') == 'exclude']


def excluded(bundle):
    """(sub-area ids, boxes, feature ids) that the `exclude` remarks take out of the checks, as notfloor.ops reads
    them: a note on a sub-area takes the room, and its box only says where that is, so the street floor in the box stays.
    The checks cut a box at every height, so one with an `h` is not returned: only the floor at those heights goes,
    with the next `extract build`."""
    from .layout import units_box
    sas, boxes, feats = set(), [], set()
    for n in excludes(bundle):
        a = n.get('applies_to') or {}
        if 'sub_area' in a:
            sas.add(int(a['sub_area']))
        elif 'box' in a and 'h' not in a and 'feature' not in a:      # a door's or an exit's box says where it is
            boxes.append(units_box(n))
        if 'feature' in a:
            feats.add(a['feature'])
    return sas, boxes, feats


def in_map_units(note):
    """What a note applies to, its box in map units."""
    from .layout import units_box
    a = note.get('applies_to', {})
    return {**a, 'box': units_box(note)} if a.get('box') else a


def for_surveyor(text):
    """The surveyor's notes as its sandbox holds them: `box_mu`, the box in map units, beside every box."""
    doc = json.loads(text)
    for n in doc.get('remarks', []):
        box = in_map_units(n).get('box')
        if box:
            n['applies_to'] = {**n['applies_to'], 'box_mu': box}
    return _text(doc)


def floor_reasons(bundle):
    """[(applies_to, reason, note id)] from every role's `floor` remarks."""
    return [(in_map_units(n), n.get('reason') or n.get('text', ''), n['id'])
            for n in notes(bundle) if n.get('kind') == 'floor']


def review_spots(bundle):
    """[{name, why, box}] from every role's `review` remarks, in file order."""
    return [{'name': n['applies_to'].get('name', n['id']), 'why': n.get('text', ''), 'box': in_map_units(n)['box']}
            for n in notes(bundle) if n.get('kind') == 'review' and 'box' in n.get('applies_to', {})]


def handoff(bundle, role):
    """What the role handed on: its status file's `handoff`, or the `findings` of before 2026-12-19."""
    doc = status(bundle, role)
    return doc.get('handoff', doc.get('findings', []))


def meant_for(entry, role, reader):
    """Whether a handoff entry of `role` is for `reader`: named in its `for`, or without one, anyone after the role."""
    to = entry.get('for')
    if to:
        return reader in to
    return reader == EDITOR or NOTE_ROLES.index(reader) > NOTE_ROLES.index(role)


def handoffs_to_reviewer(bundle):
    """[{from, id, for, at, text, applies_to}] for round.json: the handoff entries the brief does not show the reviewer,
    those for it and those for an earlier role (a decorator's word on the drawing, say), which only the reviewer can
    raise as a finding. In px. Not the `findings` of before 2026-12-19, which the reviewer of their run had."""
    from .layout import px_entry
    out = []
    for role in ROLES:
        for e in status(bundle, role).get('handoff', []):
            to = e.get('for') or (['reviewer'] if role == ROLES[-1] else [])
            if any(x in NOTE_ROLES and (x == 'reviewer' or ROLES.index(x) <= ROLES.index(role)) for x in to):
                e = px_entry(e)
                out.append({'from': role, **{k: e[k] for k in ('id', 'for', 'at', 'text', 'applies_to') if k in e}})
    return out


def findings(bundle):
    """{id: text} of what every role handed on."""
    return {f['id']: f['text'] for r in ROLES for f in handoff(bundle, r)}


def blobs(bundle, patterns):
    """{path relative to the map's folder: git blob} of the files there matching the patterns, as checked out. frame.json
    counts without its `cut`, which says what the map was made from and is nothing a role reads: a finished map that only
    gains it is not out of date (`stale_data` looks at it)."""
    from .sandbox import blob_of, git_blob
    out = {}
    for pat in patterns:
        for p in glob.glob(os.path.join(bundle.zone, pat)):
            if os.path.isfile(p):
                out[os.path.relpath(p, bundle.zone).replace(os.sep, '/')] = \
                    git_blob(p) if os.path.basename(p) != 'frame.json' else blob_of(_without_cut(p))
    return dict(sorted(out.items()))


def _without_cut(path):
    with open(path, 'rb') as fh:
        data = fh.read()
    try:
        doc = json.loads(data)
    except ValueError:
        return data
    if not isinstance(doc, dict) or 'cut' not in doc:
        return data
    del doc['cut']
    return json_text(doc).encode('utf-8')


def stale_data(bundle, client=None):
    """Whether the map's data is of the geometry the game and the rules of the cut give today (zonecut.py, SPEC 32), as a
    line. frame.json says what it was made from, so this needs no cache; it cuts the zone again only when the game or the
    rules or the patch are others than then. Else whether the code of the data stages changed since (`made.data_late`)."""
    from . import geopatch, made, zonecut
    if not bundle.exists('frame.json'):
        return 'not done yet'
    frame = bundle.frame()
    cut = frame.get('cut')
    if not cut:
        return 'made before the cut of its zone, from the whole zone\'s geometry'
    try:
        if client is None:
            from tools.gatherers.dat import Client
            client = Client()
    except FileNotFoundError as e:
        return f'cannot tell: {e}'
    patch = zonecut.patch_hash(geopatch.load(frame['zone'], bundle.repo))
    same = (cut['version'], cut.get('patch'), frame['client']['tables_date']) == (zonecut.VERSION, patch, client.tables_date)
    if same or zonecut.part(bundle, client)['input'] == cut['input']:
        late = made.data_late(bundle)
        if late:
            return f'stale (the code that makes it changed since: {", ".join(d.split(" ", 1)[1] for d in late)})'
        return 'up to date' + ('' if same else ' (the game, the rules of the cut or its patch changed, its geometry did not)')
    return f'stale (its geometry changed since the game files of {frame["client"]["tables_date"]}, cut version {cut["version"]})'


def _diff(recorded, now):
    """['changed x', 'new y', 'missing z'] between two {path: blob}."""
    return ([f'changed {k}' for k in sorted(recorded) if k in now and now[k] != recorded[k]] +
            [f'new {k}' for k in sorted(set(now) - set(recorded))] +
            [f'missing {k}' for k in sorted(set(recorded) - set(now))])


def _current(recorded, patterns):
    """The entries of a recorded {path: blob} that the patterns still name."""
    return {k: v for k, v in recorded.items() if any(fnmatch.fnmatchcase(k, p) for p in patterns)}


def stale(bundle):
    """[(role, reasons)] in the roles' order; no reasons means the role is up to date. A role is stale when it has no
    record (review.records: an approval, a run, the end of a review loop) of its inputs as they are checked out (HEAD in
    a clean checkout), and every later role is stale after it. Whether the editor approved it is another matter
    (`pending`)."""
    from .review import records
    from .sandbox import ROLES as R
    out, before = [], None
    for role in ROLES:
        now = blobs(bundle, R[role].reads)
        diffs = [_diff(_current(r['inputs'], R[role].reads), now) for r in records(bundle, role)]
        why = ['it has no run on record'] if not diffs else [] if [] in diffs else list(diffs[-1])
        if before:
            why.append(f'after the {before}')
        if why:
            before = before or role
        out.append((role, why))
    return out


def on_main(bundle, ref=MAIN):
    """{path relative to the map's folder: git blob} of the map's files at `ref` (no network), {} without any."""
    p = subprocess.run(['git', '-C', bundle.zone, 'ls-tree', '-r', '-z', ref], capture_output=True, text=True,
                       encoding='utf-8')
    rows = [x.split('\t', 1) for x in p.stdout.split('\0') if x] if not p.returncode else []
    return {path: meta.split()[2] for meta, path in rows}


def pending(bundle):
    """{role: [outputs]} that wait for the editor, who approves by merging the map's pull request: those that are not the
    files on origin/master, deleted ones too, unless the role's last approval by hand (`approve`) holds them all. Also
    `compose`: map.svg, which people draw in."""
    from .sandbox import ROLES as R
    out, main = {}, on_main(bundle) if os.path.isdir(bundle.zone) else {}
    for role in ROLES:
        now = blobs(bundle, R[role].made)
        apps = status(bundle, role).get('approvals', [])
        if now and apps and not _diff(_current(apps[-1].get('outputs', {}), R[role].made), now):
            continue
        was = _current(main, R[role].made)
        left = sorted(k for k in set(now) | set(was) if now.get(k) != was.get(k))
        if left:
            out[role] = left
    if blobs(bundle, ['map.svg']) != _current(main, ['map.svg']):
        out['compose'] = ['map.svg']
    return out


def _git(bundle, *args):
    return subprocess.run(['git', '-C', bundle.zone, *args], capture_output=True, text=True,
                          encoding='utf-8', check=True).stdout.strip()


def _text(doc):
    """A notes or status file as the editors write them: one-space indent, keys in their order, UTF-8."""
    return json.dumps(doc, indent=1, ensure_ascii=False) + '\n'


def _write_status(bundle, role, doc):
    from .imgio import atomic_write
    atomic_write(status_path(bundle, role), _text(doc))


def today():
    return time.strftime('%Y-%m-%d')


def approve(bundle, role, by, what=None, pr=None):
    """Record the editor's approval by hand of the role's current outputs, before a merge: the blobs of its inputs and outputs, the commit, and
    the answer (`what`) or the pull request whose merge is the approval (`pr`). Every file it records must be
    committed, so the approval names what is in git. Returns the approval."""
    from .sandbox import ROLES as R
    if not (what or pr):
        raise SystemExit('approve: give the editor\'s answer (--what) or the pull request (--pr)')
    ins, outs = blobs(bundle, R[role].reads), blobs(bundle, R[role].made)
    if not outs:
        raise SystemExit(f'{bundle.map}: the {role} has no outputs in {bundle.zone} to approve')
    dirty = _git(bundle, 'status', '--porcelain', '--', *sorted(set(ins) | set(outs)))
    if dirty:
        raise SystemExit(f'approve: commit these first, an approval records what is in git:\n{dirty}')
    app = {'by': by, 'at': today(), 'commit': _git(bundle, 'rev-parse', '--short', 'HEAD'), 'inputs': ins,
           'outputs': outs}
    app.update({k: v for k, v in (('what', what), ('pr', pr)) if v})
    doc = status(bundle, role)
    doc['approvals'] = doc.get('approvals', []) + [app]
    doc.pop('pending', None)                      # the approval covers what was pending
    doc['state'] = 'approved'
    doc['history'] = doc.get('history', []) + [{'by': by, 'at': app['at'], 'commit': app['commit'],
                                                'what': f'approved: {pr or what}'}]
    _write_status(bundle, role, doc)
    return app


def mark_pending(bundle, role, by, what):
    """Record the role's current outputs, with the blobs of its inputs and outputs, for `stale` and `next`. Returns the
    entry."""
    from .sandbox import ROLES as R
    outs = blobs(bundle, R[role].made)
    if not outs:
        raise SystemExit(f'{bundle.map}: the {role} has no outputs in {bundle.zone} to mark pending')
    entry = {'by': by, 'at': today(), 'what': what, 'inputs': blobs(bundle, R[role].reads), 'outputs': outs}
    doc = status(bundle, role)
    doc['pending'] = doc.get('pending', []) + [entry]
    doc['state'] = 'pending'
    doc['history'] = doc.get('history', []) + [{'by': by, 'at': entry['at'], 'what': f'pending: {what}'}]
    _write_status(bundle, role, doc)
    return entry


def add_note(bundle, role, note):
    """Append an editor's remark (id, kind, text, why, applies_to, ...) to <role>.feedback.json, stamped with today's date;
    `by` says who. Refuses an id the file already has, and `refs` to findings the map has not. Returns the note as
    written."""
    if not all(note.get(k) for k in ('id', 'by', 'kind', 'text', 'why')):
        raise SystemExit('feedback add: give --id, --by, --kind, --text and --why')
    if note['kind'] in ACTIONS and not note.get('applies_to'):
        raise SystemExit(f'feedback add: a {note["kind"]} remark needs what it applies to (--box, --room or --feature)')
    from . import findings as F
    known = F.load(bundle) if note.get('refs') else None
    for fid in note.get('refs') or ():
        if F.find(known, fid) is None:
            raise SystemExit(f'feedback add: {bundle.map} has no finding {fid}')
    path = notes_path(bundle, role)
    doc = _read(path) or {'format': NOTES_FORMAT, 'role': role, 'remarks': []}
    if any(n.get('id') == note['id'] for n in doc['remarks']):
        raise SystemExit(f'{path}: a remark {note["id"]!r} is there already')
    if (note.get('applies_to') or {}).get('box'):
        note = {**note, 'units': note.get('units') or 'map'}
    note = {'id': note['id'], 'by': note['by'], 'at': today(),
            **{k: v for k, v in note.items() if k not in ('id', 'by') and v not in (None, {}, '', [])}}
    for where, m in leaks(note):
        raise SystemExit(f'feedback add: {where[1:]}: "{m}": feedback reaches the roles, they must not draw on the art')
    doc['remarks'].append(note)
    from .imgio import atomic_write
    atomic_write(path, _text(doc))
    return note


def _stamped(items, old, role):
    """The run's handoff, each entry with by and at; one that says what an `old` entry said keeps its date."""
    bare = lambda x: {k: v for k, v in x.items() if k not in ('by', 'at')}
    since = {json.dumps(bare(x), sort_keys=True): x.get('at') for x in old}
    return [{**bare(x), 'by': role, 'at': since.get(json.dumps(bare(x), sort_keys=True)) or today()} for x in items]


def record_run(bundle, role, what, handoff=None, accepted=None):
    """agent-out's record of a run (SPEC 21): a history entry with the blobs of the role's inputs (so `mapgen next`
    knows the run covers them, SPEC 27), state `review`, and the role's handoff, its whole word: it replaces the earlier
    one (None: the run left no file, so the earlier one stands). Notes are the editors', never a role's. A run the
    coordinator accepted despite its check's errors (`mapgen accept`) carries `accepted` (who, when, why, the errors),
    in its history entry and in the `accepted` list the report and the PR show."""
    from .sandbox import ROLES as R
    doc = status(bundle, role)
    doc['state'] = 'review'
    entry = {'by': accepted['by'] if accepted else role, 'at': today(), 'what': what,
             'inputs': blobs(bundle, R[role].reads)}
    if accepted:
        entry['accepted'] = accepted
        doc['accepted'] = doc.get('accepted', []) + [accepted]
    doc['history'] = doc.get('history', []) + [entry]
    if handoff is not None:
        doc['handoff'] = _stamped(handoff, doc.get('handoff', doc.pop('findings', [])), role)
    _write_status(bundle, role, doc)


def leaks(doc, where=''):
    """[(where, match)] for each string in a notes or status document that draws on the art (sandbox.TRACES), keys
    included. The `by` fields are skipped: whoever signs an entry (SPEC 21)."""
    from .sandbox import TRACES
    out = []
    if isinstance(doc, dict):
        for k, v in doc.items():
            if k == 'by':
                continue
            m = TRACES.search(str(k))
            if m:
                out.append((f'{where}.{k}', m.group(0)))
            out += leaks(v, f'{where}.{k}')
    elif isinstance(doc, list):
        for i, v in enumerate(doc):
            out += leaks(v, f'{where}[{i}]')
    elif isinstance(doc, str):
        m = TRACES.search(doc)
        if m:
            out.append((where, m.group(0)))
    return out


def problems(bundle):
    """Format and leak problems of a map's notes, status and findings files; [] when clean."""
    from . import findings as F
    out, found = [], _read(F.path(bundle)) if os.path.exists(F.path(bundle)) else None
    if found is not None:
        out += [f'{F.FILE}: {p}' for p in F.problems(found)]
        out += [f'{F.FILE}: {where[1:]}: "{m}": findings reach the roles, they must not draw on the art'
                for where, m in leaks(found)]
    cited = {f.get('id') for f in (found or {}).get('findings', []) if isinstance(f, dict)}
    for role in NOTE_ROLES:
        for path, fmt, key in ((notes_path(bundle, role), NOTES_FORMAT, 'remarks'),
                               (status_path(bundle, role), STATUS_FORMAT, None) if role in ROLES else (None,) * 3):
            if not path or not os.path.exists(path):
                continue
            rel = os.path.relpath(path, bundle.zone)
            doc = _read(path)
            for where, m in leaks(doc):
                out.append(f'{rel}: {where[1:]}: "{m}": feedback and status files reach the roles, they must not draw on '
                           'the art')
            if doc.get('format') != fmt or doc.get('role') != role:
                out.append(f'{rel}: want format {fmt} and role {role}')
            for n in doc.get(key, []) if key else []:
                miss = [k for k in ('id', 'by', 'at', 'kind', 'text') if not n.get(k)]
                if miss:
                    out.append(f'{rel}: remark {n.get("id", "?")} lacks {", ".join(miss)}')
                out += [f'{rel}: remark {n.get("id", "?")} cites {x}, which is not in {F.FILE}'
                        for x in n.get('refs', []) if x not in cited]
                if n.get('kind') == 'fix' and n.get('by') == 'reviewer':
                    out.append(f'{rel}: remark {n.get("id", "?")} is a review finding of before 2026-12-19: it '
                               'belongs in findings.json')
                if n.get('kind') in ACTIONS and not n.get('applies_to'):
                    out.append(f'{rel}: remark {n["id"]} ({n["kind"]}) says nothing about what it applies to')
                at = n.get('applies_to') or {}
                if role in EXCLUDE_ROLES and n.get('kind') == 'exclude' and 'sub_area' in at and 'h' in at:
                    out.append(f'{rel}: remark {n.get("id", "?")}: h is ignored on a room, the whole room is left '
                               'out; use a box, or a notfloor op with source and h')
    from .review import problems as loop_problems
    return out + loop_problems(bundle)
