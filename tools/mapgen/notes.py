"""Notes and status files of the three map agents (SPEC.md section 18). Our own code.

Each map's folder (zones/<zone>/map<N>/) holds, per role (surveyor, cartographer, decorator):
- <role>.notes.json: instructions and things to look at for that role on this map, written by anyone (the owner, or an
  earlier role for a later one);
- <role>.status.json: the role's state, decisions, findings, the owner's approvals and the revision history, for the
  next agent.

    notes:  {"format": "remapster-notes/1", "role": "cartographer",
             "notes": [{"id": "tenshodo-hall", "by": "owner", "at": "2026-12-15", "kind": "draw",
                        "applies_to": {"sub_area": 456}, "text": "...", "why": "..."}]}
    status: {"format": "remapster-status/1", "role": "surveyor", "state": "approved",
             "approvals": [{"by": "owner", "at": "2026-12-15", "what": "...", "commit": "<sha>",
                            "inputs": {"trim.json": "<git blob>"}}],
             "decisions": [{"at": ..., "by": ..., "text": ..., "applies_to": ...}],
             "findings": [{"id": ..., "at": ..., "by": ..., "text": ..., "applies_to": ...}],
             "history": [{"at": ..., "by": ..., "what": ..., "commit": ...}],
             "pending": [{"at": ..., "by": ..., "what": ..., "inputs": {"drawing.svg": "<git blob>"}}]}

`applies_to` names what a note is about: any of `sub_area` (an id), `box` ([u0, v0, u1, v1] map units), `feature`
(a feature id of features.geojson) and `name`. Note kinds that tools act on:
- `exclude`: checks expect no floor, room or door there (drawcheck, the brief);
- `floor`: floor there is not walkable, for the reason in `reason`; drawcheck lists it for the decorator with that reason;
- `review`: a spot (`name`, `box`) the review sheets crop.
Other kinds (`draw`, `confirm`, `note`, ...) are read by the agent and by people.

Notes are inputs to agents, so they pass the same leak check as the agent's sandbox (sandbox.TRACES): no Spalose art
and no description of his map of the zone. An approval records the git blobs of the inputs it approved, so a rerun
can tell whether they changed since (`stale`). A change made after the approval on purpose, which the owner has
yet to check, is recorded under `pending` with its reason and the new blobs: it is not a problem, and the decorator
may build on it (`pending`).
"""
import json
import os
import subprocess

ROLES = ('surveyor', 'cartographer', 'decorator')
NOTES_FORMAT = 'remapster-notes/1'
STATUS_FORMAT = 'remapster-status/1'
ACTIONS = ('exclude', 'floor', 'review')


def notes_path(bundle, role):
    return os.path.join(bundle.zone, f'{role}.notes.json')


def status_path(bundle, role):
    return os.path.join(bundle.zone, f'{role}.status.json')


def _read(path):
    if not os.path.exists(path):
        return None
    with open(path) as fh:
        return json.load(fh)


def notes(bundle, role=None):
    """The notes of one role, or of every role (each with its `role`)."""
    out = []
    for r in ([role] if role else ROLES):
        doc = _read(notes_path(bundle, r)) or {}
        out += [{**n, 'role': r} for n in doc.get('notes', [])]
    return out


def status(bundle, role):
    return _read(status_path(bundle, role)) or {'format': STATUS_FORMAT, 'role': role}


def excluded(bundle):
    """(sub-area ids, boxes, feature ids) that the cartographer's `exclude` notes take out of the checks."""
    sas, boxes, feats = set(), [], set()
    for n in notes(bundle, 'cartographer'):
        if n.get('kind') != 'exclude':
            continue
        a = n.get('applies_to', {})
        if 'sub_area' in a:
            sas.add(int(a['sub_area']))
        if 'box' in a:
            boxes.append(a['box'])
        if 'feature' in a:
            feats.add(a['feature'])
    return sas, boxes, feats


def floor_reasons(bundle):
    """[(applies_to, reason, note id)] from every role's `floor` notes."""
    return [(n.get('applies_to', {}), n.get('reason') or n.get('text', ''), n['id'])
            for n in notes(bundle) if n.get('kind') == 'floor']


def review_spots(bundle):
    """[{name, why, box}] from every role's `review` notes, in file order."""
    return [{'name': n['applies_to'].get('name', n['id']), 'why': n.get('text', ''), 'box': n['applies_to']['box']}
            for n in notes(bundle) if n.get('kind') == 'review' and 'box' in n.get('applies_to', {})]


def findings(bundle):
    """{id: text} of every role's status findings."""
    return {f['id']: f['text'] for r in ROLES for f in status(bundle, r).get('findings', [])}


def git_blob(path):
    r = subprocess.run(['git', 'hash-object', path], capture_output=True, text=True, check=True)
    return r.stdout.strip()


def stale(bundle, role):
    """The inputs of the role's last approval that changed since: [(path, approved blob, current blob or None)]."""
    apps = status(bundle, role).get('approvals', [])
    if not apps:
        return []
    out = []
    for rel, blob in sorted(apps[-1].get('inputs', {}).items()):
        p = os.path.join(bundle.zone, rel)
        now = git_blob(p) if os.path.exists(p) else None
        if now != blob:
            out.append((rel, blob, now))
    return out


def pending(bundle, role):
    """{input: blob} of the role's last pending change (recorded, awaiting the owner's re-check), {} when none."""
    p = status(bundle, role).get('pending', [])
    return dict(p[-1].get('inputs', {})) if p else {}


def problems(bundle):
    """Format, leak and approval problems of a map's notes and status files; [] when clean."""
    from .sandbox import TRACES
    out = []
    for role in ROLES:
        for path, fmt, key in ((notes_path(bundle, role), NOTES_FORMAT, 'notes'),
                               (status_path(bundle, role), STATUS_FORMAT, None)):
            if not os.path.exists(path):
                continue
            rel = os.path.relpath(path, bundle.zone)
            with open(path) as fh:
                text = fh.read()
            for i, line in enumerate(text.splitlines(), 1):
                m = TRACES.search(line)
                if m:
                    out.append(f'{rel}:{i}: "{m.group(0)}": notes are agent inputs, they must not draw on the art')
            doc = json.loads(text)
            if doc.get('format') != fmt or doc.get('role') != role:
                out.append(f'{rel}: want format {fmt} and role {role}')
            for n in doc.get(key, []) if key else []:
                miss = [k for k in ('id', 'by', 'at', 'kind', 'text') if not n.get(k)]
                if miss:
                    out.append(f'{rel}: note {n.get("id", "?")} lacks {", ".join(miss)}')
                if n.get('kind') in ACTIONS and not n.get('applies_to'):
                    out.append(f'{rel}: note {n["id"]} ({n["kind"]}) says nothing about what it applies to')
        waiting = pending(bundle, role)
        for rel, was, now in stale(bundle, role):
            if now is not None and waiting.get(rel) == now:
                continue                          # a recorded change, pending the owner's re-check
            out.append(f'{role}: approved input {rel} changed since its approval ({was[:10]} -> '
                       f'{(now or "missing")[:10]})')
    return out
