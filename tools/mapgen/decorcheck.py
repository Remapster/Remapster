"""`decorcheck` (SPEC.md 19): the decorator's decor.svg and labels.json against the approved floorplan and the data.
Our own code.

python -m tools.mapgen decorcheck <map> [--dir D] checks D/out/decor.svg and D/out/labels.json against D/drawing.svg
(D defaults to build/mapgen/<map>/decor-in) and writes D/decorcheck.json and D/decorcheck.md. Each run is one of the
decorator's rounds (sandbox.ROUNDS). `check` and agent-out run it without counting; `check` reads zones/ instead.

Errors:
- structure: decor.svg follows the element rules of drawing.svg (drawcheck.validate_elements) and holds exactly the
  groups `landmarks` and `decorations`, with no floor, wall or step class and no id of the drawing's;
- floorplan: the drawing beside it is the one the owner approved (the git blob in cartographer.status.json);
- explained: every piece of floor nobody walks (extract/floor.geojson, as drawcheck reads it) is named in the
  `data-explains` of a decor element within EXPLAIN_NEAR yalm of it; a piece past an exit is explained by the exit's
  own label. Every `draw` note in decorator.notes.json is named the same way, within its box;
- labels: as drawcheck (validate.py, a `note`, no box across a `walls` line), and the note starts with its source
  (SOURCES); a label with a leader is anchored on a floor region (drawn floor or a closed `interiors` shape); a label
  anchored in a room names it in `room`, and a label with `room` is anchored in that room's outline;
- leak: no trace of the art in the decorator's outputs, its notes or (in the sandbox) its inputs (sandbox.verify).
"""
import json
import os
import re
import time

import shapely
from lxml import etree
from shapely.geometry import Point, box

from . import drawcheck as DC
from . import notes as N
from .sandbox import TRACES, git_blob

GROUPS = ['landmarks', 'decorations']
FLOORPLAN = {'rm-f-floor_built', 'rm-f-floor_field', 'rm-m-wall', 'rm-m-wall_built', 'rm-m-step'}
SOURCES = ('gamemap:', 'brief:', 'notes:', 'zone:', 'exits:')
EXPLAIN_NEAR = 2.0                     # yalm: a decoration this close to a piece of floor may explain it
EXIT_NEAR = 3.0                        # yalm: a piece past an exit this close to the exit box is the exit label's
ROOM_SLACK = 1.0                       # yalm round a room's floor where its label may sit
FLOOR_SLACK = 0.25                     # yalm round a floor region where a leader may end


class Decor:
    """decor.svg: its elements per group as (group, element, geometry, explains), and the structure errors."""

    def __init__(self):
        self.items, self.ids, self.errors = [], {}, []


def element_geom(el, sizes):
    """A decor element's shape in map units: closed rings as area, open ones as lines, a <use> as its box."""
    tag = etree.QName(el).localname
    if tag == 'use':
        name = (el.get('href') or el.get(DC.XLINK) or '')[4:]
        w, h = sizes.get(name, (0.0, 0.0))
        x, y = float(el.get('x', 0)), float(el.get('y', 0))
        w, h = float(el.get('width', w)), float(el.get('height', h))
        return box(x, y, x + w, y + h)
    rings = DC.element_rings(el)
    area = DC.area_of([r for r in rings if r[1]], True)
    lines = DC.lines_of([r for r in rings if not r[1]])
    return shapely.union_all([area, *lines])


def read_decor(path, repo='.'):
    d = Decor()
    err = d.errors.append
    if not os.path.exists(path):
        err(('structure', 'no decor.svg', None))
        return d
    try:
        root = etree.parse(path, etree.XMLParser(resolve_entities=False, no_network=True)).getroot()
    except (etree.XMLSyntaxError, OSError) as e:
        err(('structure', f'decor.svg does not parse: {e}', None))
        return d
    vb = [float(t) for t in re.findall(DC._NUM, root.get('viewBox', ''))]
    if etree.QName(root).localname != 'svg' or vb != [0, 0, 512, 512]:
        err(('structure', 'decor.svg must be an <svg> with viewBox "0 0 512 512"', None))
    d.ids = DC.validate_elements(root, err, repo)
    with open(os.path.join(repo, DC.TOKENS)) as fh:
        sizes = {k: (v['size_px'][0] / 4, v['size_px'][1] / 4) for k, v in json.load(fh)['stencils'].items()
                 if k != 'note'}
    names = [g.get('id') for g in root if isinstance(g.tag, str) and etree.QName(g).localname == 'g']
    if names != GROUPS:
        err(('structure', f'top-level groups {names}; want exactly {GROUPS}', None))
    for g in root:
        if not isinstance(g.tag, str) or etree.QName(g).localname != 'g' or g.get('id') not in GROUPS:
            continue
        for el in g.iter():
            if not isinstance(el.tag, str):
                continue
            tag = etree.QName(el).localname
            bad = FLOORPLAN & set(DC._cls(el))
            if bad:
                err(('structure', f'{el.get("id") or tag}: class {sorted(bad)[0]} draws the floorplan, which is the '
                     "cartographer's", None))
            if tag not in DC.SHAPES and tag != 'use':
                continue
            try:
                geom = element_geom(el, sizes)
            except ValueError as e:
                err(('structure', f'{g.get("id")}: {e}', None))
                continue
            d.items.append((g.get('id'), el, geom, (el.get('data-explains') or '').split()))
    return d


def approved_blob(bundle):
    """The git blob of the drawing.svg the owner approved (cartographer.status.json), or None."""
    apps = N.status(bundle, 'cartographer').get('approvals', [])
    return apps[-1].get('inputs', {}).get('drawing.svg') if apps else None


def unwalked(bundle, data=None):
    """The floor nobody walks as drawcheck reads it, each piece with its box and, past an exit, the exit whose label
    explains it."""
    data = data or DC.Data(bundle)
    Y = data.Y
    out = []
    for p in data.unwalked:
        exit_id = None
        if p['context']:
            near = [(f['geometry'].distance(p['geom']), f['id']) for f in data.exits]
            near = [x for x in near if x[0] <= EXIT_NEAR * Y]
            exit_id = min(near)[1] if near else None
        out.append({**p, 'box': [round(v, 1) for v in p['geom'].bounds], 'exit': exit_id})
    return out


def unwalked_doc(bundle, repo='.'):
    """unwalked.json for the decorator's sandbox: each piece of floor nobody walks with its reason, box, the room that
    holds it and how much of it the approved drawing holds. No outlines: the floor is the checks' reference."""
    data = DC.Data(bundle)
    drawing = DC.read_drawing(os.path.join(bundle.zone, 'drawing.svg'), repo)
    held = shapely.union_all([*drawing.floors.values(), drawing.interiors, *drawing.context, *drawing.water])
    pieces = []
    for p in unwalked(bundle, data):
        pieces.append({'id': p['id'], 'level': p['level'], 'room': p['sub_area'], 'area_yalm2': p['area'],
                       'box': p['box'], 'at': DC._at(p['geom']), 'reason': p['reason'], 'note': p['note'],
                       'water': p['water'], 'past_exit': p['context'],
                       'drawn': round(p['geom'].intersection(held).area / p['geom'].area, 2),
                       'explained_by': f'the exit label of {p["exit"]}' if p['exit'] else None})
    return {'about': 'Floor the layers show that nobody walks, from the surveyor, with the reason for each piece. '
                     'Give every piece without `explained_by` a decoration that says why nobody walks there, and name '
                     'the piece in its data-explains (DECORATOR.md). Boxes are [u0, v0, u1, v1] in map units.',
            'pieces': pieces}


def anchor_point(lab, frame):
    from .frame import project
    a = lab.get('anchor') or {}
    if 'map' in a:
        return Point(*a['map'])
    if 'world' in a:
        return Point(*project(frame, a['world']['x'], a['world']['y']))
    return None


def leaks(paths):
    out = []
    for p in paths:
        if not os.path.exists(p):
            continue
        with open(p, encoding='utf-8', errors='replace') as fh:
            for n, line in enumerate(fh, 1):
                m = TRACES.search(line)
                if m:
                    out.append(('leak', f'{os.path.basename(p)}:{n}: "{m.group(0)}" traces the art', None))
    return out


def check(bundle, drawing_path, decor_path, labels_path, repo='.'):
    """{'errors', 'warnings', 'measures'} for decor.svg and labels.json beside the drawing at drawing_path."""
    from . import compose as C
    from .draw import label_box
    errors, warnings, m = [], [], {}
    E = lambda c, msg, at=None: errors.append((c, msg, at))
    data = DC.Data(bundle)
    Y = data.Y
    # the floorplan is the approved one, and the decorator adds to it
    want = approved_blob(bundle)
    have = git_blob(drawing_path) if os.path.exists(drawing_path) else None
    if want is None:
        E('floorplan', "the cartographer's drawing has no owner approval in cartographer.status.json")
    elif have != want:
        E('floorplan', f'drawing.svg ({(have or "missing")[:10]}) is not the approved drawing ({want[:10]})')
    drawing = DC.read_drawing(drawing_path, repo)
    decor = read_decor(decor_path, repo)
    errors += decor.errors
    clash = sorted(set(decor.ids) & set(_ids(drawing_path)))
    if clash:
        E('structure', f'ids of the drawing reused in decor.svg: {clash[:5]}')
    # every piece of floor nobody walks, and every draw note, is explained
    pieces = unwalked(bundle, data)
    draw_notes = [n for n in N.notes(bundle, 'decorator') if n.get('kind') == 'draw']
    known = {p['id'] for p in pieces} | {n['id'] for n in draw_notes}
    named = {}
    for group, el, geom, ex in decor.items:
        for t in ex:
            if t not in known:
                E('explained', f'{el.get("id") or group}: data-explains names {t!r}, which is no piece of floor nobody '
                  'walks and no draw note')
            named.setdefault(t, []).append((el.get('id') or group, geom))
    rows = []
    for p in pieces:
        near = [i for i, g in named.get(p['id'], []) if g.distance(p['geom']) <= EXPLAIN_NEAR * Y]
        by = near or ([f'exit label {p["exit"]}'] if p['exit'] else [])
        rows.append({'id': p['id'], 'reason': p['reason'], 'at': DC._at(p['geom']), 'by': by})
        if not by:
            far = ' (named, but too far from it)' if p['id'] in named else ''
            E('explained', f'{p["id"]} ({p["reason"]}, {p["area"]} yalm²) has no decoration that explains it{far}',
              DC._at(p['geom']))
    m['explained'] = rows
    note_rows = []
    for n in draw_notes:
        b = n.get('applies_to', {}).get('box')
        zone = shapely.box(*b).buffer(EXPLAIN_NEAR * Y) if b else None
        hits = [i for i, g in named.get(n['id'], []) if zone is None or g.intersects(zone)]
        note_rows.append({'id': n['id'], 'by': hits})
        if not hits:
            E('explained', f'note {n["id"]}: no decor element names it in data-explains' + (' within its box' if b else ''),
              DC._at(zone) if zone is not None else None)
    m['notes'] = note_rows
    # labels
    labels = C.read_labels(labels_path)
    errors += DC.label_errors(labels, data, drawing, repo)
    regions = shapely.union_all([*drawing.floors.values(), drawing.interiors])
    rooms = {sa: g for sa, g in data.rooms.items() if not g.is_empty}
    lab_rows = []
    for lab in labels:
        lid = lab.get('id', '?')
        note = str(lab.get('note', '')).strip()
        if note and not note.startswith(SOURCES):
            E('labels', f'{lid}: its note {note[:40]!r} does not start with a source ({", ".join(SOURCES)})')
        a = anchor_point(lab, data.frame)
        if a is None:
            continue
        at = (round(a.x, 2), round(a.y, 2))
        if lab.get('leader') and regions.distance(a) > FLOOR_SLACK * Y:
            E('labels', f'{lid}: its leader ends at {at}, {regions.distance(a) / Y:.1f} yalm off any floor region', at)
        inside = sorted(sa for sa, g in rooms.items() if g.buffer(ROOM_SLACK * Y).contains(a))
        room = lab.get('room')
        if room is not None:
            g = rooms.get(room)
            if g is None or not g.buffer(ROOM_SLACK * Y).contains(a) or drawing.interiors.distance(a) > FLOOR_SLACK * Y:
                E('labels', f'{lid}: room {room}, but its anchor {at} is not in that room as drawn', at)
        elif inside:
            E('labels', f'{lid}: anchored in room {inside[0]}; say so with "room": {inside[0]}', at)
        lab_rows.append({'id': lid, 'at': at, 'room': room, 'leader': bool(lab.get('leader')), 'note': note})
    m['labels'] = lab_rows
    boxes = []
    tokens, names = C.load_tokens(repo), C.zone_namer(repo)
    for lab in labels:
        r = label_box(lab, data.frame, tokens, names)
        if r is None:
            continue
        for other, rb in boxes:
            if r.intersects(rb) and r.intersection(rb).area > 0.1 * min(r.area, rb.area):
                warnings.append(('label overlap', f'{lab.get("id")} overlaps {other}', DC._at(r)))
        boxes.append((lab.get('id'), r))
    # leaks in the decorator's own words and its notes
    errors += leaks([decor_path, labels_path])
    errors += [('leak', p, None) for p in N.problems(bundle) if 'draw on the art' in p]
    m['decor_elements'] = len(decor.items)
    return {'errors': errors, 'warnings': warnings, 'measures': m}


def _ids(path):
    """The ids of the drawing's elements, not its top-level groups (both files have a `decorations` group)."""
    if not os.path.exists(path):
        return []
    root = etree.parse(path, etree.XMLParser(resolve_entities=False, no_network=True)).getroot()
    groups = {g.get('id') for g in root if isinstance(g.tag, str)}
    return [el.get('id') for el in root.iter() if isinstance(el.tag, str) and el.get('id') not in groups | {None}]


def report_md(res):
    lines = [f'# decorcheck: {"pass" if not res["errors"] else "FAIL"}', '',
             f'{len(res["errors"])} errors, {len(res["warnings"])} warnings.', '']
    for title, key in (('Errors', 'errors'), ('Warnings', 'warnings')):
        if res[key]:
            lines += [f'## {title}', '']
            for f in res[key]:
                at = f' at ({f["at"][0]:.1f}, {f["at"][1]:.1f})' if f.get('at') else ''
                lines.append(f'- **{f["check"]}**: {f["message"]}{at}')
            lines.append('')
    m = res['measures']
    lines += ['## Floor nobody walks, explained', '', '| piece | reason | at | explained by |', '|---|---|---|---|']
    lines += [f'| {r["id"]} | {r["reason"]} | {tuple(round(v) for v in r["at"]) if r["at"] else ""} | '
              f'{", ".join(r["by"]) or "**nothing**"} |' for r in m.get('explained', [])]
    lines += ['', '## Notes', '', '| note | answered by |', '|---|---|']
    lines += [f'| {r["id"]} | {", ".join(r["by"]) or "**nothing**"} |' for r in m.get('notes', [])]
    lines += ['', '## Labels', '', '| label | anchor | room | leader | source |', '|---|---|---|---|---|']
    lines += [f'| {r["id"]} | {r["at"]} | {r["room"] or ""} | {"yes" if r["leader"] else ""} | {r["note"]} |'
              for r in m.get('labels', [])]
    return '\n'.join(lines) + '\n'


def _paths(folder):
    return (os.path.join(folder, 'drawing.svg'), os.path.join(folder, 'out', 'decor.svg'),
            os.path.join(folder, 'out', 'labels.json'))


def run(bundle, folder=None, repo='.', count=True):
    """Check the decorator's sandbox outputs; write folder/decorcheck.json and .md. With `count` the run is a round
    (sandbox.count_round). The sandbox's L11 problems (leaks in its inputs, process) are errors too."""
    from . import sandbox
    t0 = time.time()
    folder = folder or sandbox.folder_of(bundle, 'decorator')
    if count:
        sandbox.count_round(folder, 'decorator')
    raw = check(bundle, *_paths(folder), repo)
    raw['errors'] += [('leak', p, None) for p in sandbox.verify(folder, repo, pin=False)]
    res = {'errors': [], 'warnings': [], 'measures': raw['measures']}
    for key in ('errors', 'warnings'):
        res[key] = [{'check': c, 'message': msg, 'at': list(at) if at else None} for c, msg, at in raw[key]]
    res['passed'] = not res['errors']
    with open(os.path.join(folder, 'decorcheck.json'), 'w') as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
    with open(os.path.join(folder, 'decorcheck.md'), 'w') as fh:
        fh.write(report_md(res))
    bundle.log('decorcheck', t0, errors=len(res['errors']), warnings=len(res['warnings']))
    return res


def zone_check(bundle, repo='.'):
    """decorcheck on zones/ (the `check` stage): None when the map has no decor.svg."""
    if not os.path.exists(os.path.join(bundle.zone, 'decor.svg')):
        return None
    return check(bundle, os.path.join(bundle.zone, 'drawing.svg'), os.path.join(bundle.zone, 'decor.svg'),
                 os.path.join(bundle.zone, 'labels.json'), repo)


def preview_check(bundle, folder, repo='.'):
    """The free check of `compose --preview` for the decorator: decorcheck's errors as text lines, nothing written."""
    res = check(bundle, *_paths(folder), repo)
    lines = [f'decor check (free, not a decorcheck round): {len(res["errors"])} errors']
    lines += [f'- {c}: {msg}' + (f' at ({at[0]:.1f}, {at[1]:.1f})' if at else '') for c, msg, at in res['errors']]
    return lines
