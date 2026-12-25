"""Which cells of the map the reviewer really looked at (SPEC 27). Our own code.

When the reviewer's session ends, mg reads its transcript and counts the cells whose pictures were opened: the image
results of Read. What the reviewer lists, logs or says does not count. A picture read before the session's last
compaction does not count either: the compaction took it out of the reviewer's context (2026-12-20, review 2 of 230 and
235 credited 12 blocks the reviewer no longer had). Those cells go through the send-back like any other missing ones.

**A picture counts** when it shows the finished map (ximap's `map` or `roles`, alone or as a panel) at ZOOM or closer, as
it reached the session. It counts for every cell it shows whole, if those are WIDE at most: about 2 by 2. A wider one, as a
single cell's picture with its 8 neighbours, counts for the cell in its middle. Where a picture lies is in ximap's sidecar.

**The cells a review needs** (`needed`, kept in run.json when the pictures are cut): every drawn cell in the first review of
a run, or when there is nothing to compare the map with (sandbox.why_all); in every later one the changed cells and their
neighbours, and the places of the open findings (a finding's own cell and the drawn cells in its box) and of the editors'
new remarks. The places of new handoffs are named to the reviewer (`handed`) and not counted (Akaden, 2026-12-23).
**An alternate** needs spots instead of cells where another map needs every cell (Akaden, 2026-12-24; differs.spots): S1, S2, ...
are the listed places, the exits, what the roles changed, and the open findings and new remarks. `whole` is one look at the
whole map beside its original, a picture of each. A spot's name stands wherever a cell's does.

**What follows** (`verdict`). With every needed cell opened the review goes on. The first time one is missing, mg sends the
same session back with the list. After that ENOUGH of them is enough; below it, or without a transcript, the run stops for
the coordinator, who accepts the review as it is or sends it back once more. All of it is one review: the cells add up over
its parts, and over its further runs while the map is the same, and nothing is merged before the count is through.
One transcript is read from the review's first part on, so a compaction in a later part takes out the
cells of the earlier ones too; cells counted in another transcript (another session, or an agent-tool part) stay counted."""
import calendar
import hashlib
import json
import math
import os
import re
import time

from .review import CELL, CELLS, ORIGIN, ROLE, cell_box

ZOOM = 4                                    # px of the picture per px of the map
WIDE = 6                                    # cells one picture may count for
ENOUGH = 0.9                                # of the needed cells, once the reviewer has been sent back
SHOWS = ('map', 'roles')
SENDS = 1                                   # times a review is sent back for its cells
BLOCKS = 'views/blocks'                     # the larger pictures (skill/cells.py)
SPOTS = 'views/spots.json'                  # {name: {box, for}} of an alternate's first review
WHOLE = 'whole'
ALL = [ORIGIN, ORIGIN, ORIGIN + CELLS * CELL, ORIGIN + CELLS * CELL]


def _json(path):
    try:
        with open(path, encoding='utf-8') as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def order(cell):
    at = cell.partition('-')[2]
    return (int(at), cell[0]) if at else (99, f'{cell[1:]:>4}')          # the spots of an alternate last


# ---- the cells a review needs -----------------------------------------------------------------------------------------

def box_cells(box):
    """The cells a px box touches."""
    out = []
    for r in range(CELLS):
        for c in range(CELLS):
            x, y = ORIGIN + c * CELL, ORIGIN + r * CELL
            if box[0] < x + CELL and box[2] > x and box[1] < y + CELL and box[3] > y:
                out.append(f'{chr(65 + c)}-{r + 1}')
    return out


def _bounds(geometry):
    pts = []

    def walk(v):
        if v and isinstance(v[0], (int, float)):
            pts.append(v)
        else:
            for x in v:
                walk(x)
    walk((geometry or {}).get('coordinates') or [])
    return [min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts)] if pts else None


def is_box(v):
    """Four finite numbers, as an editor or a role writes a box."""
    return isinstance(v, (list, tuple)) and len(v) == 4 and all(
        isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) for x in v)


def place_of(folder, entry):
    """The px box of a note or handoff in the reviewer's sandbox: its box, its room's floor or its feature; None when it
    names no place."""
    a = entry.get('applies_to') or {}
    if a.get('box'):
        return a['box'] if is_box(a['box']) else None
    for key, name, prop in (('sub_area', 'rooms.geojson', 'sub_area'), ('feature', 'features.geojson', 'rid')):
        if a.get(key) is None:
            continue
        want = str(a[key]).removeprefix('sa') if key == 'sub_area' else str(a[key])
        boxes = [_bounds(f.get('geometry')) for f in (_json(os.path.join(folder, name)) or {}).get('features', [])
                 if want in (str((f.get('properties') or {}).get(prop)), str(f.get('id')), str(f.get('id')).split('.', 1)[-1])]
        boxes = [b for b in boxes if b]
        if boxes:
            return [min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)]
    return None


def needed(folder, drawn, changed):
    """The cells the review in this sandbox needs, sorted; None when nobody knows which are drawn. `changed`: agent-in's
    changed cells with their neighbours, or 'all'."""
    if drawn is None:
        return None
    if changed == 'all':
        return sorted(drawn, key=order)
    return sorted(set(changed).union(*places(folder, drawn).values()), key=order)


def places(folder, drawn):
    """{an open finding's id, or a new remark's key: its cells}: what a later review looks at beside the changed cells."""
    out = {}
    for f in open_findings(folder):
        # its own cell, where something may be missing, and the drawn cells in its box: not the empty paper under a
        # large box (244's F003 made 81 cells of 34; 2026-12-21)
        own = set(box_cells(cell_box(f['cell']))) if f.get('cell') else set()
        inside = set(box_cells(f['box'])) & set(drawn) if f.get('box') else set()
        out[f.get('id')] = own | inside or set(box_cells(f['box']))
    return {**out, **{key: set(box_cells(box)) & set(drawn) for key, box in new_remarks(folder)}}


def open_findings(folder):
    """The open findings that name a place."""
    return [f for f in (_json(os.path.join(folder, 'findings.json')) or {}).get('findings', [])
            if f.get('status') == 'open' and (f.get('box') or f.get('cell'))]


def new_remarks(folder):
    """[(key, box)] of the editors' new remarks that name a place."""
    asked, out = _json(os.path.join(folder, 'round.json')) or {}, []
    for key in asked.get('new_remarks', []):
        role, _, nid = key.partition(':')
        for n in (_json(os.path.join(folder, f'{role}.feedback.json')) or {}).get('remarks', []):
            box = place_of(folder, n) if n.get('id') == nid else None
            if box:
                out.append((key, box))
    return out


def handed(folder, drawn, need, new=None):
    """['cartographer:h (box 1, 2, 3, 4)'] of the handoffs whose place has drawn cells this review does not need. `new`: the
    keys (handoff_key) of those that are new, None for every one."""
    out = []
    for h in (_json(os.path.join(folder, 'round.json')) or {}).get('handoffs', []):
        box = place_of(folder, h) if new is None or handoff_key(h) in new else None
        if box and set(box_cells(box)) & set(drawn) - set(need):
            out.append(f'{h.get("from")}:{h.get("id")} (box {", ".join(str(round(v)) for v in box)})')
    return out


def handoff_key(h):
    said_ = json.dumps([h.get('from'), h.get('id'), h.get('text'), h.get('applies_to')], sort_keys=True)
    return hashlib.sha1(said_.encode()).hexdigest()[:12]


# ---- the pictures a session opened ---------------------------------------------------------------------------------------

def cells_in(side, shrunk=1.0, spots={}):
    """The cells a picture counts for, from its ximap sidecar, and those of an alternate's `spots` that it shows whole;
    `shrunk`: how much smaller it reached the session."""
    box, panels = side.get('box'), side.get('panels') or []
    if not box or not any(str(p.get('type', '')).split(':')[0] in SHOWS and p.get('scale', 0) * shrunk >= ZOOM - 0.01
                          for p in panels):
        return []
    shows = lambda b: all(x <= y for x, y in zip(box[:2], b[:2])) and all(x >= y for x, y in zip(box[2:], b[2:]))
    whole = [c for c in box_cells(box) if shows(cell_box(c))]
    across = [(b - ORIGIN) // CELL - -((ORIGIN - a) // CELL) for a, b in zip(box[:2], box[2:])]      # also off the map's edge
    if (box[2] - box[0]) * (box[3] - box[1]) <= WIDE * CELL ** 2:
        whole += [n for n, s in spots.items() if shows(s['box'])]
    if across[0] * across[1] <= WIDE:
        return whole
    u, v = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    return [c for c in whole if cell_box(c)[0] < u < cell_box(c)[2] and cell_box(c)[1] < v < cell_box(c)[3]]


def _when(text):
    """A transcript's time (UTC, 2026-12-20T18:58:26.876Z) in seconds, or None."""
    m = re.match(r'(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)', text if isinstance(text, str) else '')
    return calendar.timegm(time.strptime(m.group(1), '%Y-%m-%dT%H:%M:%S')) if m else None


def compaction(d):
    """Whether a transcript line is a compaction of the session's context."""
    return d.get('type') == 'system' and d.get('subtype') == 'compact_boundary'


def native(path, nt=os.name == 'nt'):
    """A path as a session wrote it, in the system's own spelling: Git Bash on Windows says /c/rw for C:/rw."""
    m = re.match(r'/(?:cygdrive/)?([A-Za-z])(?=/|$)', path) if nt else None
    return f'{m[1].upper()}:{path[m.end():] or "/"}' if m else path


def inside(path, folder, at=os.path):
    """Whether the path is of something in the folder, however both are spelled."""
    return at.normcase(at.realpath(path)).startswith(at.normcase(at.realpath(folder)) + at.sep)


def read_pictures(transcript, since):
    """([(path, how much smaller it was shown)] of the pictures a session opened with Read from `since` (seconds) on and
    still had after its last compaction, whether there was a compaction from `since` on); None when the transcript is
    missing or says nothing of that time. A compaction keeps the last few messages as they were (`preservedMessages`
    in its line): a picture read in one of them still counts."""
    if not transcript or not os.path.exists(transcript):
        return None
    reads, out, any_of_it, compacted = {}, [], False, False
    with open(transcript, encoding='utf-8', errors='replace') as fh:
        for line in fh:
            try:
                d = json.loads(line)
            except ValueError:                    # a line cut short
                continue
            if not isinstance(d, dict):
                continue
            at = _when(d.get('timestamp'))
            if compaction(d) and at is not None and at >= since:       # what was read before is out of its context,
                kept = set((((d.get('compactMetadata') or {}).get('preservedMessages') or {}).get('uuids')) or ())
                out, compacted = [(x, u) for x, u in out if u in kept], True    # but the last few messages it keeps
                continue
            if d.get('type') not in ('assistant', 'user'):              # the rest repeats them
                continue
            if at is None or at < since:
                continue
            any_of_it = any_of_it or d['type'] == 'assistant'
            content = (d.get('message') or {}).get('content')
            for b in content if isinstance(content, list) else []:
                if not isinstance(b, dict):
                    continue
                if b.get('type') == 'tool_use' and b.get('name') == 'Read':
                    path = (b.get('input') or {}).get('file_path')
                    if path:
                        reads[b.get('id')] = os.path.join(native(d.get('cwd') or ''), native(path))
                elif b.get('type') == 'tool_result' and not b.get('is_error') and b.get('tool_use_id') in reads and any(
                        isinstance(x, dict) and x.get('type') == 'image' for x in b.get('content') or []):
                    got = d.get('toolUseResult')
                    dim = ((got.get('file') or {}).get('dimensions') or {}) if isinstance(got, dict) else {}
                    full, shown = dim.get('originalWidth'), dim.get('displayWidth')
                    out.append(((reads[b['tool_use_id']], shown / full if full and shown else 1.0), d.get('uuid')))
    return ([x for x, _ in out], compacted) if any_of_it else None


def pictures(transcript, since):
    """read_pictures' pictures alone; None as there."""
    got = read_pictures(transcript, since)
    return None if got is None else got[0]


def opened(transcript, since, folder, compacted=None):
    """The cells whose pictures the session opened from `since` on and still had after its last compaction, sorted;
    None without a record of it. `compacted`, a list: True is appended when there was a compaction."""
    got = read_pictures(transcript, since)
    if got is None:
        return None
    pics, squeezed = got
    if compacted is not None and squeezed:
        compacted.append(True)
    out, spots, both = set(), _json(os.path.join(folder, SPOTS)) or {}, set()
    for path, shrunk in pics:
        path = os.path.realpath(path)
        side = _json(os.path.splitext(path)[0] + '.json') if inside(path, folder) else None
        if isinstance(side, dict):
            out |= set(cells_in(side, shrunk, spots))
            if side.get('box') == ALL:
                both |= {p.get('type') for p in side.get('panels') or [] if p.get('scale', 0) * shrunk > .9}
    if {'map', 'original'} <= both:
        out.add(WHOLE)
    return sorted(out, key=order)


# ---- the count ----------------------------------------------------------------------------------------------------------

def of_review(bundle):
    """The reviewer's runs for the review its last run is for, on the same map, that one last. After an editor's edit of the
    map the cells are looked at anew, and nobody has accepted that yet."""
    from . import session as SN
    runs = SN.runs(bundle, ROLE)
    if not runs:
        return []
    key_of = lambda e: (e.get('loop'), e.get('review'), e.get('map'))
    out = []
    for e in reversed(runs):
        if key_of(e) != key_of(runs[-1]):
            break
        out.insert(0, e)
    return out


def count(bundle, transcript):
    """Count the last run's cells and write them into run.json (`looked`). Returns {needed, opened, missing, share,
    problem, compacted}: `opened` are the needed cells opened in any part of this review and not lost to a compaction
    since, `problem` why it cannot be said."""
    from . import session as SN
    from .sandbox import folder_of
    e = SN.last_run(bundle, ROLE)
    folder = folder_of(bundle, ROLE)
    want = e.get('cells_needed')
    if want is None:                              # the cut failed: the reviewer may have made the pictures itself
        drawn = (_json(os.path.join(folder, 'views', 'cells', 'index.json')) or {}).get('drawn')
        want = needed(folder, drawn, e.get('cells_changed', 'all'))
    session = SN.role_doc(SN.load(bundle), ROLE).get('session')
    parts = [x for x in of_review(bundle) if x.get('spots') == e.get('spots')]      # S1 of another list is another place
    first = min([SN.began(x) for x in parts if x.get('start')] or [SN.began(e)])
    squeezed = []
    now = opened(transcript, first, folder, squeezed) if want != [] else []
    # this transcript is read from the review's first run on; what another transcript counted stays (claude-p's
    # session id is not enough: an agent-tool part has its own transcript under the same id)
    here = os.path.realpath(transcript) if transcript else None
    elsewhere = [x['looked']['opened'] for x in parts if x.get('looked')
                 and (x['looked'].get('transcript') or x['looked'].get('session')) != here]
    seen = set(now or []).union(*(elsewhere or [()]))
    if now is None:                               # no transcript now: what was counted before stands
        seen |= set().union(*([x['looked']['opened'] for x in parts if x.get('looked')] or [()]))
    problem = None
    if want is None:
        problem = 'nobody knows which cells are drawn (the cell pictures failed)'
    elif now is None:
        problem = 'there is no transcript of its session, so nobody knows which cells it opened'
    want = want or []
    out = {'needed': want, 'opened': sorted(seen, key=order), 'missing': [c for c in want if c not in seen],
           'problem': problem, 'session': session, 'transcript': here}
    if squeezed:
        out['compacted'] = True
    SN.update_run(bundle, ROLE, looked=out)
    return out


def sent(bundle):
    """How often the review was sent back for its cells."""
    return sum(e.get('part', 1) - 1 for e in of_review(bundle))


def verdict(bundle, got):
    """'on', 'back' (send the session back) or 'stop' (the coordinator's)."""
    runs = of_review(bundle)
    if any(e.get('cells_accepted') for e in runs):
        return 'on'
    asked = max(e.get('once_more', 0) for e in runs)            # sends in all the coordinator has allowed
    # without a transcript only the coordinator sends it back
    if (got['missing'] or got['problem']) and sent(bundle) < (asked if got['problem'] else max(SENDS, asked)):
        return 'back'
    if got['problem']:
        return 'stop'
    # The look at the whole map is the only one at what the list of an alternate's places may lack: no share makes up for it.
    return 'on' if not got['missing'] or WHOLE not in got['missing'] and len(got['needed']) - len(got['missing']) >= ENOUGH * len(got['needed']) else 'stop'


def said(got):
    """One line on the count."""
    n, k = len(got['needed']), len(got['missing'])
    if got['problem']:
        return got['problem']
    return (f'{n - k} of {n} needed cells opened' + (f'; not: {", ".join(got["missing"])}' if k else '')
            + ('; the session was compacted: pictures read before it do not count' if got.get('compacted') else ''))


def why_stopped(bundle):
    """What holds the reviewer's finished run back for the coordinator, or None."""
    from . import session as SN
    e = SN.last_run(bundle, ROLE) or {}
    got = e.get('looked')
    if not got or e.get('end') or not SN.is_done(bundle, ROLE) or SN.part_due(e) or verdict(bundle, got) != 'stop':
        return None
    return (f'the reviewer did not look at enough of the map (loop {e.get("loop")} r{e.get("review")}'
            f'{", sent back " + str(sent(bundle)) + " time" + "s" * (sent(bundle) > 1) if sent(bundle) else ""}): {said(got)}')


def commands(bundle):
    from . import session as SN
    from .review import mapgen
    e = SN.last_run(bundle, ROLE) or {}
    by_hand = e.get('launched') == 'agent-tool' and (e.get('looked') or {}).get('problem')
    note = [f'record the id of the session you started, so that its transcript is found: '
            f'{mapgen("run", "note", bundle.map, "--role", ROLE, "--agent-id", "ID")}, then '
            + mapgen('advance', bundle.map, '--done', ROLE)] if by_hand else []
    return note + [f'send it back once more: {mapgen("review", bundle.map, "--again", "--by", "WHO")}, then '
            + mapgen('wait', bundle.map),
            f'or take the review as it is: {mapgen("accept", bundle.map, ROLE, "--by", "WHO", "--why")} \'...\', then '
            + mapgen('wait', bundle.map)]


def blocks_with(folder, cells):
    """The larger pictures (their map.webp, relative) that show these cells, few and in order."""
    doc, left, out = _json(os.path.join(folder, BLOCKS, 'index.json')) or {}, set(cells), []
    for b in doc.get('blocks', []):
        if left & set(b['cells']):
            left -= set(b['cells'])
            out += [f'{BLOCKS}/{b["name"]}/{n}.webp' for n in (('map', 'original') if b['name'] == WHOLE else ('map',))]
    return out


def back_text(bundle, got):
    """What the reviewer is told when it is sent back."""
    from .sandbox import folder_of
    what = 'spots' if WHOLE in got['needed'] else 'cells'
    if not got['missing']:
        return f'SENT BACK: {got["problem"]}. Look at every {"spot" if what == "spots" else "drawn cell"} again. It is still the same review.'
    pics = blocks_with(folder_of(bundle, ROLE), got['missing'])
    lost = (' Your context was compacted since you read some of them: a picture read before that no longer counts, and '
            'what you noted of it from memory may be wrong.' if got.get('compacted') else '')
    return (f'SENT BACK: you opened no picture of {len(got["missing"])} of the {len(got["needed"])} {what} this review needs: '
            f'{", ".join(got["missing"])}.{lost}'
            + (f' These show them: {", ".join(pics)}.' if pics else '')
            + ' Read a picture of each, one at a time, and write its cells\' words in out/review-delta.json at once; listing a '
              'cell does not count. Keep what is in the file, add what you find. It is still the same review.')
