"""The remarks of the map editor: the editors' feedback (SPEC 18), with a pin and drawings on the map (docs/mapgen/EDITOR.md).

A part of the editor's state, as editdoc.PARTS wants it: `files`, `keys`, `load` and `save`. The files are <role>.feedback.json, one
per role; the state has all their remarks in one list. A remark that nobody changed keeps its bytes. One with a pin or drawings gets
a box round them in `applies_to`, and the cell, so that a role, the brief and the reviewer's cells find it like any other remark.

Everything on the map is in px of the 2048 px map. A remark says so (`units`), and layout.px_entry then leaves it as it is.
A role's file that loses its last remark stays, with an empty list: `mg feedback` and the run take it as no feedback. A file of a
wrong form shows no remarks, is named in `problems`, and is never written.
"""
import json
import math
import re
import unicodedata

from . import editdoc
from . import notes as N
from .layout import PX, SIZE, px_box, units_box

files, keys = tuple(f'{r}.feedback.json' for r in N.NOTE_ROLES), ('remarks',)
OWN = ('id', 'by', 'at', 'text', 'pin', 'drawings')          # what the page edits; `_more` has the rest as it is
KIND, WHY = 'draw', 'by hand in the map editor'
ROUND_PIN = 16                              # px: the box of a pin alone, to each side; a box without a size touches no cell


def _read(name, data):
    """(a role's document, None), or (None, what is wrong with its form): then nothing of it is used and nothing written."""
    if not data:
        return {'format': N.NOTES_FORMAT, 'role': name.partition('.')[0], 'remarks': []}, None
    try:
        doc = json.loads(data)
    except ValueError as e:
        return None, str(e)
    rows = doc.get('remarks', []) if isinstance(doc, dict) else None
    if not isinstance(rows, list):
        return None, 'it has no list of remarks'
    seen = set()
    for i, n in enumerate(rows, 1):
        if not isinstance(n, dict) or not isinstance(n.get('id'), str) or not n['id'] or n['id'] in seen:
            return None, f'its remark {i} has no id of its own'
        seen.add(n['id'])
        try:
            fits = isinstance(n.get('text', ''), str) and _placed(n) and (not units_box(n) or len(units_box(n)) == 4 and all(map(_number, units_box(n))))
        except (AttributeError, TypeError, ValueError):
            fits = False
        if not fits:
            return None, f'its remark {i} ({n["id"]}) has a text or a place that is none'
    return doc, None


def problems(data):
    """A sentence for each file of a wrong form."""
    return [f'{name} cannot be read: {wrong}. Its remarks do not show here, and the file is left as it is.' for name in files
            for wrong in [_read(name, data[name])[1]] if wrong]


def in_order(remarks):
    """The remarks in the order of the roles, as a save writes them; within a role as they are."""
    return sorted(remarks, key=lambda r: N.NOTE_ROLES.index(r['role']) if r.get('role') in N.NOTE_ROLES else len(N.NOTE_ROLES))


def load(bundle, data):
    """{'remarks': [Remark]} of all roles, in the order of the roles and of their files. `box`: its place in px where it has no pin."""
    out = []
    for role, name in zip(N.NOTE_ROLES, files):
        for n in (_read(name, data[name])[0] or {}).get('remarks', []):
            box = units_box(n)
            out.append({'id': n.get('id'), 'role': role, 'by': n.get('by'), 'at': n.get('at'), 'text': n.get('text', ''), 'pin': n.get('pin'),
                        'drawings': n.get('drawings', []), 'box': px_box(box) if box else None, '_more': {k: v for k, v in n.items() if k not in OWN}})
    return {'remarks': out}


def save(bundle, data, state):
    """{file: its new bytes} for the remarks of the state."""
    if 'remarks' not in state:
        return {}
    was = {(r['role'], r['id']): r for r in load(bundle, data)['remarks']}
    docs = {role: _read(name, data[name])[0] for role, name in zip(N.NOTE_ROLES, files)}
    old = {(role, n['id']): n for role, doc in docs.items() if doc for n in doc.get('remarks', [])}
    ids, rows = {r.get('id') for r in state['remarks']}, {role: [] for role in N.NOTE_ROLES}
    for number, r in enumerate(state['remarks'], 1):
        key = (r.get('role'), r.get('id'))
        if key in was and _same(r, was[key]):                # nobody touched it, so what is wrong with it stops nobody
            rows[r['role']].append(old[key])
            continue
        wrong = check(r)
        if not wrong and docs[r['role']] is None:
            wrong = [f'the file {r["role"]}.feedback.json is left alone, since it cannot be read. Correct the file first, or say it to somebody else.']
        if wrong:
            raise editdoc.Wrong(f'Remark {number}: {wrong[0]}')
        if not r.get('id') or r['id'].startswith('_'):       # new: the page's own name for it until now
            r = {**r, 'id': new_id(r['text'], ids)}
            ids.add(r['id'])
        new = _entry(r, was.get(key))
        for _, word in N.leaks(new):
            raise editdoc.Wrong(f'Remark {number} has "{word}" in it. The roles must not hear of the hand-drawn maps: use another word.')
        if any(n['id'] == new['id'] for n in rows[r['role']]):
            raise editdoc.Wrong(f'Remark {number}: another remark for the {r["role"]} has the id {new["id"]}.')
        rows[r['role']].append(editdoc.as_was(old.get(key, {}), new))
    out = {}
    for role, name in zip(N.NOTE_ROLES, files):
        if docs[role] is None:
            continue
        doc = {**docs[role], 'remarks': rows[role]}
        if data[name] is None:
            if rows[role]:
                out[name] = N._text(doc).encode('utf-8')
        else:
            out[name] = editdoc.rewrite(data[name], doc)
    return out


def _same(a, b):
    """Whether two remarks of a state say the same. `box` is only told, never taken."""
    plain = lambda r: {**{k: r.get(k) or None for k in (*OWN, 'role')}, '_more': r.get('_more') or {}}
    return plain(a) == plain(b)


def new_id(text, taken):
    """An id from the first words of a remark, one that no role's remark has."""
    plain = unicodedata.normalize('NFKD', text).encode('ascii', 'ignore').decode().lower()
    base = '-'.join(re.findall(r'[a-z0-9]+', plain.replace("'", ''))[:5])[:40].strip('-') or 'remark'
    n = 1
    while (one := base if n == 1 else f'{base}-{n}') in taken:
        n += 1
    return one


def _entry(r, was):
    """The remark as its file has it. `was`: the same one before, None for a new one."""
    more = dict(r.get('_more') or {})
    pin, drawings = _tidy(r.get('pin')), [_drawing(d) for d in r.get('drawings') or []]
    old = was or {}
    had = (old.get('pin') or old.get('drawings')) and more.get('applies_to') == (old.get('_more') or {}).get('applies_to')      # a box worked out from them
    if pin or drawings or had:
        _place(more, pin, drawings)
    out = {'id': r['id'], 'by': r['by'], 'at': r.get('at') or N.today(), 'kind': more.pop('kind', KIND), 'text': r['text'].strip(),
           'why': more.pop('why', WHY), **more}
    return {**out, **({'pin': pin} if pin else {}), **({'drawings': drawings} if drawings else {})}


def _place(more, pin, drawings):
    """Set `applies_to` to where the pin and the drawings are. The tools act on the box of some kinds (an `exclude`): that one stays."""
    from .criteria import grid_ref
    at = dict(more.get('applies_to') or {})
    if more.get('kind') in N.ACTIONS and at.get('box'):
        return
    for k in ('box', 'cell'):
        at.pop(k, None)
    more.pop('units', None)
    box = box_of(pin, drawings)
    if box:
        x, y = pin or ((box[0] + box[2]) / 2, (box[1] + box[3]) / 2)
        more['units'], at = 'px', {**at, 'box': box, 'cell': grid_ref(x / PX, y / PX)}
    more.pop('applies_to', None)
    if at:
        more['applies_to'] = at


def box_of(pin, drawings):
    """The box in whole px round a pin and drawings, None without any."""
    pts = [(pin[0] + d, pin[1] + d) for d in (-ROUND_PIN, ROUND_PIN)] if pin else []
    for d in drawings:
        if d['shape'] == 'circle':
            pts += [(d['at'][0] + s * d['r'], d['at'][1] + s * d['r']) for s in (-1, 1)]
        else:
            pts += {'arrow': lambda: [d['from'], d['to']], 'rectangle': lambda: [d['box'][:2], d['box'][2:]], 'line': lambda: d['points']}[d['shape']]()
    if not pts:
        return None
    lo, hi = [math.floor(min(p[i] for p in pts)) for i in (0, 1)], [math.ceil(max(p[i] for p in pts)) for i in (0, 1)]
    return [min(max(v, 0), SIZE) for v in (*lo, *hi)]


def _tidy(v):
    """Coordinates to a tenth of a px, whole ones without a point."""
    if isinstance(v, (list, tuple)):
        return [_tidy(x) for x in v]
    v = v if v is None else round(v, 1)
    return v if v is None or v != int(v) else int(v)


def _drawing(d):
    """A drawing as the file has it, a rectangle from its top left corner."""
    d = {k: v if k == 'shape' else _tidy(v) for k, v in d.items()}
    if d['shape'] == 'rectangle':
        x0, y0, x1, y1 = d['box']
        d['box'] = [min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)]
    return d


def _number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _point(v):
    return isinstance(v, (list, tuple)) and len(v) == 2 and all(_number(x) and -SIZE < x < 2 * SIZE for x in v)


SHAPES = {'circle': {'at': _point, 'r': lambda v: _number(v) and 0 < v <= SIZE}, 'arrow': {'from': _point, 'to': _point},
          'rectangle': {'box': lambda v: isinstance(v, (list, tuple)) and len(v) == 4 and _point(v[:2]) and _point(v[2:])},
          'line': {'points': lambda v: isinstance(v, (list, tuple)) and len(v) > 1 and all(map(_point, v))}}


def check(r):
    """What is wrong with a remark, as sentences for a person."""
    out = []
    if r.get('role') not in N.NOTE_ROLES:
        out.append(f'say who it is for: {", ".join(N.NOTE_ROLES)}.')
    if not str(r.get('text') or '').strip():
        out.append('it has no text.')
    if not str(r.get('by') or '').strip():
        out.append('it does not say who wrote it.')
    if r.get('pin') is not None and not _point(r['pin']):
        out.append('its pin is not on the map.')
    if not all(map(_drawn, r.get('drawings') or [])):
        out.append(f'a drawing is not a {", ".join(list(SHAPES)[:-1])} or line that can be read.')
    return out


def _drawn(d):
    want = SHAPES.get(d.get('shape')) if isinstance(d, dict) else None
    return bool(want) and set(d) == {'shape', *want} and all(ok(d[k]) for k, ok in want.items())


def _placed(n):
    """Whether the pin and the drawings of a remark in a file can be shown."""
    return (n.get('pin') is None or _point(n['pin'])) and isinstance(n.get('drawings', []), list) and all(map(_drawn, n.get('drawings', [])))
