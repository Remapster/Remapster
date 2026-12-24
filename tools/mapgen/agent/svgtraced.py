"""svgq traced: the lines traced from the geometry (walls.svg) and what the drawing made of them (plan D, F.1 #2), and
`svgq diff --traced`.

    svgq traced list [--box X0 Y0 X1 Y1] [--trim L] [--unused | --used | --moved] [--walls FILE] [-f DRAWING]
        each traced line: id, layer, height, the floor round it (its layer's height map 3 px each side, the lower
        side), length, bounds, and what the drawing made of it; first, the lines more than 1.5 yalm under the floor
        round them (a room or passage below, a wall under a deck: look before you copy them). Then:
          unused         no live piece of the drawing carries its id or joined it: what copy --all adds, but for the
                         lines listed with an old piece in the way (marked data-trace-gone, or with the id in its
                         data-joined-gone), which copy leaves out
          as traced      one piece carries it, where it was traced (within 0.5 px)
          moved N px     one piece carries it, its furthest point N px off the traced line
          cut into K     K pieces carry it (wall-t3f9a.1, .2, ...), "moved N px" too when one lies off it
          joined into ID another piece took it in (its data-joined names it), "moved N px" too when it lies off it
        then the totals by status (lines and px), and the drawing's traced ids that walls.svg no longer has (a retrace
        changed those lines).
    svgq traced copy (ID ... | --box X0 Y0 X1 Y1 | --all) --area AREA [--trim L] [--hidden] [--dry-run]
        adds traced lines to the drawing (out/drawing.svg, or -f out/FILE) in the area group AREA, each as it was traced,
        with its traced id, class rm-s-wall_built, data-layer walls (walls-hidden with --hidden), and its data-trace and
        data-h. Its first line names those added that lie more than 1.5 yalm under the floor round them. Left out
        and listed: a line the drawing already carries or a live piece joined (data-joined), one whose
        id, cut or as a ledge too, a piece marked data-trace-gone still has, and one in a live piece's data-joined-gone.
        For the last two it says what to do first. --box takes the lines that touch the box.
    svgq traced remap [OLD NEW] [-f DRAWING] [--max PX] [--dry-run]
        after a retrace: gives the drawing's traced ids the names the new walls.svg has for the same lines. OLD and NEW
        default to previous/walls.svg and walls.svg beside svgq.py. A line of OLD and a line of NEW are the same when
        neither has a point more than --max px (2) from the other and their heights are within 2 yalm. A changed
        line keeps its id in the drawing and gets data-trace-gone="1": from then on it counts as no traced line. A line
        whose ends and length stay and only its middle moves keeps its id, however far. A joined line that changed goes
        from data-joined to data-joined-gone. The drawing's root records the trace it was remapped to (data-trace-sha),
        and a second remap to that trace changes nothing. agent-in runs this when it refreshes the cartographer's
        sandbox with a new walls.svg, and START.md lists the result.
    svgq traced adopt [--walls FILE] [-f DRAWING] [--max PX] [--dry-run]
        once for a map drawn before traced ids: the hand-numbered walls and ledges (wall-57) that lie on a traced line
        (within --max px, 2, and 2 yalm of the piece's data-h) get its id; a piece on part
        of a line gets .1, .2, ... along it. Needs a fresh walls.svg. Writes out/drawing.svg, or the -f
        file: in out/, or a map's drawing.svg in the repository.
    svgq diff --traced [WALLS DRAWING]
        by place first: how much of the drawn wall length lies within 3 and 8 px of a traced line, whatever its id, how
        much of the traced length is drawn, and the traced lines no line is drawn along, the longest first. Then per
        traced id what became of it: as traced, moved N px (extended: it still covers its line and runs on), cut into K,
        joined into ID, dropped (or drawn under another id: that line runs along it); the pieces that carry an id
        but lie elsewhere; the totals by length, the lines drawn by hand, and the pieces whose traced line a retrace
        changed.

A traced line's id is `wall-t<5 hex>` (`x2`, `x3` after it on a hash collision); it comes from the line's layer, ends
and length, so a retrace keeps the ids of the lines it does not change. A drawing piece carries a traced line when its
id is that id with any kind (wall-, ledge-) and any cut suffix (.1, .2.1). Keep the id when you copy, move or
straighten a traced line or make it a ledge; a cut gives .1, .2; a join keeps the first id and names the other in
data-joined. Pieces you draw yourself are wall-<n>.

walls.svg: --walls FILE, else out/walls.svg or walls.svg beside svgq.py. The drawing: -f FILE, else out/drawing.svg or
drawing.svg beside svgq.py; copy, remap and adopt write out/drawing.svg.

This module is a part of svgq (svgq.py loads it from beside itself and hands itself over as Q); run it as `svgq traced`.
"""
import hashlib
import math
import os
import re

import numpy as np
import shapely
from lxml import etree
from shapely.geometry import box

Q = None                                         # svgq, set by svgq when it loads this module

TRACED = re.compile(r'(?:wall|ledge|floor)-(t[0-9a-f]+(?:x\d+)?)((?:\.\d+)*)$')
TRACED_REF = re.compile(r'\b(wall|ledge|floor)-(t[0-9a-f]+(?:x\d+)?)(?![\w-])')     # a traced id inside data-joined
HAND = re.compile(r'(wall|ledge)-\d+(?:\.\d+)*$')
TOL = 0.5                                        # px: a piece this close to its traced line everywhere is "as traced"
SAME = 2.0                                       # px: two lines this close everywhere are one line (remap, adopt)
LEVEL_DH = 2.0                                   # yalm: lines on two layers further apart in height are not one line
SHA = 'data-trace-sha'                           # on walls.svg: which trace it is; on the drawing: the last remapped to
TOLD_DH = 0.1                                    # yalm: a line over this much higher or lower after a retrace is told
GONE = 'data-trace-gone'                         # on a piece whose traced line a retrace changed
JOINED_GONE = 'data-joined-gone'                 # data-joined's lines that a retrace changed, with their height: ID@5.0
UNDER = 1.5                                      # yalm: a line this far under the floor on both sides of it lies under
#                                                  that floor (a room or passage below, a wall under a deck; 243, 2026-12-20)
SIDE = 3.0                                       # px each side of a line where the floor round it is read


def key_of(ident):
    """'t3f9a' for wall-t3f9a, ledge-t3f9a.2, ...; None for any other id."""
    m = TRACED.match(ident or '')
    return m.group(1) if m else None


# ---- reading ---------------------------------------------------------------------------------------------------------

class Line:
    """One line of walls.svg."""

    def __init__(self, it):
        self.id, self.el = it.id, it.el
        self.key = key_of(it.id)
        self.layer = it.el.get('data-trace') or (it.area_id or '').removeprefix('walls-') or None
        self.layers = {self.layer, *it.el.get('data-also', '').split()}     # ... and those that have the same line
        self.h = it.el.get('data-h')
        self.height = float(self.h) if self.h else None
        self.geom = _line(it)
        self.path = max(it.lines, key=lambda g: g.length, default=shapely.LineString())     # its points in order
        self.closed = any(c for _, c in it.rings)
        self.length = round(self.geom.length, 1)
        self.bounds = it.bounds()


def floor_round(lines, folder):
    """{key: the height of the floor round a traced line, in yalm}, read in its layer's height map beside walls.svg
    (heightmap.<layer>.webp) SIDE px each side of it, every 4 px along it: the lower side's median, or the one side
    that shows floor. None where there is no height map or no floor beside the line."""
    import numpy as np
    try:
        import ximap
    except ImportError:
        return {}
    maps, out = {}, {}
    for ln in lines:
        if ln.layer not in maps:
            maps[ln.layer] = None
            name = f'heightmap.{ln.layer}'
            if ln.layer and os.path.exists(os.path.join(folder, f'{name}.json')):
                import json
                with open(os.path.join(folder, f'{name}.json'), encoding='utf-8') as fh:
                    side = json.load(fh)
                w, h = side['size']
                arr = ximap.read_window(folder, name, 0, 0, w, h, side)
                lo, hi = side['height']['min'], side['height']['max']
                f = lo + arr[..., 0].astype(float) / 255 * (hi - lo)
                f[arr[..., 3] == 0] = np.nan
                maps[ln.layer] = (f, w / ximap.SIZE)
        got = maps[ln.layer]
        path = ln.path
        if got is None or path.is_empty or path.length == 0:
            out[ln.key] = None
            continue
        f, k = got
        sides = ([], [])
        n = max(2, int(path.length // 4) + 1)
        for t in np.linspace(0, path.length, n):
            p = path.interpolate(t)
            a, b = path.interpolate(max(t - 1, 0)), path.interpolate(min(t + 1, path.length))
            dx, dy = b.x - a.x, b.y - a.y
            d = math.hypot(dx, dy)
            if d == 0:
                continue
            nx, ny = -dy / d, dx / d
            for i, s in enumerate((1, -1)):
                c, r = int((p.x + s * SIDE * nx) * k), int((p.y + s * SIDE * ny) * k)
                if 0 <= r < f.shape[0] and 0 <= c < f.shape[1] and np.isfinite(f[r, c]):
                    sides[i].append(f[r, c])
        meds = [float(np.median(v)) for v in sides if v]
        out[ln.key] = round(min(meds), 1) if meds else None
    return out


def under(ln, floor):
    """yalm a traced line lies under the floor round it, when that is over UNDER; else None."""
    if floor is None or ln.height is None or floor - ln.height <= UNDER:
        return None
    return round(floor - ln.height, 1)


def walls_file(a):
    if getattr(a, 'walls', None):
        return Q.find(a.walls)
    p = Q.placed('walls.svg')
    if p is None:
        raise Q.Wrong(f'no walls.svg beside {Q.HERE}: give it with --walls')
    return p


def traced_lines(a):
    return read_walls(walls_file(a))


def read_walls(path):
    """The Doc of a walls.svg and its [Line]."""
    d = Q.Doc(path, Q.show_path(path))
    lines = [Line(it) for it in d.items if key_of(it.id)]
    if not lines:
        raise Q.Wrong(f'{d.label} has no traced lines (ids wall-t...): it was traced before traced ids; retrace it')
    return d, lines


def off(piece, line):
    """px: the furthest point of the piece from the traced line."""
    if piece.is_empty:
        return 0.0
    if line.is_empty:
        return float('inf')
    return float(shapely.distance(line, shapely.points(shapely.get_coordinates(shapely.segmentize(piece, 1.0)))).max())


def apart(a, b):
    """px: the furthest any point of either line lies from the other."""
    return max(off(a, b), off(b, a))


def made_of(lines, pieces):
    """What the drawing made of the traced lines: the one place that tells, for svgq and ximap --ids.

    lines: [(key, geometry)] of walls.svg. pieces: [(id, geometry, data-joined, gone)] of the drawing, `gone` its
    data-trace-gone: such a piece carries no line and joined none. Returns ({key: {status, moved (px, None when
    unused), by [index of a piece carrying it], joined (index of the piece that took it in, or None)}}, [px each piece
    lies off its traced lines: None for a piece with no traced id, inf for a gone one])."""
    at = dict(lines)
    carriers, joined, offs = {}, {}, []
    for n, (ident, geom, took, gone) in enumerate(pieces):
        k = key_of(ident)
        others = [] if gone else [m.group(2) for m in TRACED_REF.finditer(took or '') if m.group(2) in at]
        for o in others:
            joined.setdefault(o, n)
        if not k:
            offs.append(None)
            continue
        if gone or k not in at:
            offs.append(float('inf'))
            continue
        carriers.setdefault(k, []).append(n)
        offs.append(off(geom, shapely.union_all([at[k], *(at[o] for o in others)])))
    rows = {}
    for k, geom in lines:
        mine, into = carriers.get(k, []), joined.get(k)
        whole = len(mine) == 1 and not TRACED.match(pieces[mine[0]][0]).group(2)
        if whole:
            offs[mine[0]] = max(offs[mine[0]], off(geom, pieces[mine[0]][1]))  # a whole copy covers the whole line
        moved = None
        if mine:
            moved = round(max(offs[n] for n in mine), 1)
            st = [] if whole else [f'cut into {len(mine)}']
        elif into is not None:
            moved = round(off(geom, pieces[into][1]), 1)
            st = [f'joined into {pieces[into][0]}']
        else:
            st = ['unused']
        if moved is not None and moved > TOL:
            st.append(f'moved {moved:g} px')
        rows[k] = {'status': ', '.join(st) or 'as traced', 'moved': moved, 'by': mine,
                   'joined': None if mine else into}
    return rows, offs


def _line(it):
    return shapely.union_all(it.lines) if it.lines else shapely.LineString()


def status(lines, drawing):
    """{traced key: row} and the ids of the drawing's pieces whose traced line walls.svg no longer has."""
    items = drawing.items
    made, offs = made_of([(ln.key, ln.geom) for ln in lines],
                         [(it.id, _line(it), it.el.get('data-joined'), it.el.get(GONE)) for it in items])
    old, over = {}, {}                           # {key: gone pieces with its id}, {key: live ones with it in JOINED_GONE}
    for it in items:
        if it.el.get(GONE):
            old.setdefault(key_of(it.id), []).append(it.id)
            continue
        for k in dict.fromkeys(key_of(t.partition('@')[0]) for t in (it.el.get(JOINED_GONE) or '').split()):
            over.setdefault(k, []).append(it.name)
    rows = {}
    for ln in lines:
        m = made[ln.key]
        rows[ln.key] = {'id': ln.id, 'layer': ln.layer, 'h': ln.height, 'length': ln.length, 'bounds': ln.bounds,
                        'status': m['status'], 'moved': m['moved'], 'carried_by': [items[n].id for n in m['by']],
                        'joined_by': items[m['joined']].name if m['joined'] is not None else None,
                        'old_pieces': old.get(ln.key, []), 'joined_gone_in': over.get(ln.key, []),
                        'drawn': round(sum(_line(items[n]).length for n in m['by']), 1)}
    return rows, sorted(it.id for it, d in zip(items, offs) if d == float('inf'))


def total(rows):
    """{kind: [lines, px]}: unused, as traced, moved, cut, joined."""
    out = {}
    for r in rows:
        t = out.setdefault('as traced' if r['status'] == 'as traced' else r['status'].split()[0], [0, 0.0])
        t[0] += 1
        t[1] += r['length']
    return out


# ---- list ------------------------------------------------------------------------------------------------------------

def layers_wanted(a):
    return {x for v in (a.trim or []) for x in v.split(',') if x}


def select(lines, a):
    want = layers_wanted(a)
    q = box(*a.box) if a.box else None
    return [ln for ln in lines if (not want or ln.layers & want) and (q is None or ln.geom.intersects(q))]


def cmd_list(a):
    wd, lines = traced_lines(a)
    dr = Q.drawing(a)
    rows, stale = status(lines, dr)
    picked = select(lines, a)
    floors = floor_round(picked, os.path.dirname(wd.path))
    for ln in picked:
        rows[ln.key]['floor'], rows[ln.key]['under'] = floors.get(ln.key), under(ln, floors.get(ln.key))
    out = []
    for ln in picked:
        r = rows[ln.key]
        used = bool(r['carried_by']) or r['status'].startswith('joined')
        if (a.unused and used) or (a.used and not used) or (a.moved and not (r['moved'] or 0) > TOL):
            continue
        out.append(r)
    totals = total(out)
    text = []
    for r in sorted(out, key=lambda r: (r['status'] != 'unused', -r['length'])):    # what is not drawn first, the longest first
        b = Q.fmt_box(r['bounds']) if r['bounds'] else '-'
        by = f'  ({", ".join(r["carried_by"])})' if r['carried_by'] and r['carried_by'] != [r['id']] else ''
        if r['status'] == 'unused' and (r['old_pieces'] or r['joined_gone_in']):
            by = f'  (in the way: {", ".join(r["old_pieces"] + r["joined_gone_in"])})'
        fl = f'  floor {r["floor"]:g}' if r.get('floor') is not None else ''
        low = f'  {r["under"]:g} yalm UNDER the floor round it' if r.get('under') else ''
        text.append(f'{r["id"]}  {r["layer"] or "-"}  h {r["h"] if r["h"] is not None else "-"}{fl}  {r["length"]:g} px  '
                    f'bounds {b}  {r["status"]}{by}{low}')
    low = [r for r in out if r.get('under')]
    if low:
        text.insert(0, f'{len(low)} of these {len(out)} lines lie more than {UNDER:g} yalm under the floor round them '
                       '(a room or passage below, a wall under a deck): ' + ', '.join(r['id'] for r in low))
    text.append(f'{len(out)} traced lines in {wd.label} against {dr.label}' + (f' in {Q.fmt_box(a.box)}' if a.box else '')
                + ': ' + ', '.join(f'{k} {n} ({L:.0f} px)' for k, (n, L) in sorted(totals.items())))
    if stale:
        text.append(f'{len(stale)} pieces of the drawing carry a traced id walls.svg no longer has (retraced): '
                    + ', '.join(stale))
    Q.emit(a, {'walls': wd.label, 'drawing': dr.label, 'lines': out,
               'totals': {k: {'lines': n, 'px': round(L, 1)} for k, (n, L) in totals.items()}, 'gone': stale}, text)


# ---- copy ------------------------------------------------------------------------------------------------------------

def _append(group, els):
    """Put elements at the end of a group, indented like its other children."""
    kids = [c for c in group if isinstance(c.tag, str)]
    indent = (group.text if not kids or kids[0].getprevious() is None else kids[0].getprevious().tail) or '\n  '
    last = group[-1] if len(group) else None
    closing = (last.tail if last is not None else group.text) or '\n'
    if last is not None:
        last.tail = indent
    else:
        group.text = indent
    for n, c in enumerate(els):
        c.tail = closing if n == len(els) - 1 else indent
        group.append(c)


def target(a):
    """The drawing an edit writes: -f FILE in an out/ folder, else out/drawing.svg whatever the sandbox's role."""
    if a.file:
        return Q.writable(Q.find(a.file[0]))
    p = os.path.join(Q.HERE, 'out', 'drawing.svg')
    if not os.path.exists(p):
        raise Q.Wrong('out/drawing.svg is not there: traced lines go in the drawing. Copy drawing.svg into out/ and '
                      'edit that, or give a file with -f out/FILE')
    return p


def cmd_copy(a):
    if bool(a.ids) + bool(a.box) + bool(a.all) != 1:
        raise Q.Wrong('give the traced ids, or --box X0 Y0 X1 Y1, or --all (one of them)')
    wd, lines = traced_lines(a)
    path = target(a)
    d = Q.Doc(path, Q.show_path(path))
    group = d.by_id.get(a.area)
    if group is None or Q.local(group) != 'g' or group.getparent() is not d.root:
        raise Q.Wrong(f'no area group {a.area} in {d.label}: name the area the lines go in')
    if a.ids:
        by = {ln.id: ln for ln in lines}
        missing = [i for i in a.ids if i not in by]
        if missing:
            raise Q.Wrong(f'no traced line {", ".join(missing)} in {wd.label}: nothing copied')
        picked = [by[i] for i in dict.fromkeys(a.ids)]
        want = layers_wanted(a)
        other = [ln for ln in picked if want and not ln.layers & want]
        picked = [ln for ln in picked if ln not in other]
    else:
        picked, other = select(lines, a), []
    rows, _ = status(lines, d)
    have = [ln for ln in picked if rows[ln.key]['carried_by']]
    joined = [ln for ln in picked if rows[ln.key]['joined_by']]
    rest = [ln for ln in picked if ln not in have + joined]
    held = [ln for ln in rest if rows[ln.key]['old_pieces'] or ln.id in d.by_id]
    over = [ln for ln in rest if ln not in held and rows[ln.key]['joined_gone_in']]
    new = [ln for ln in rest if ln not in held + over]
    els = []
    for ln in new:
        el = etree.Element(f'{{{Q.NS}}}path')
        el.set('id', ln.id)
        el.set('class', 'rm-s-wall_built')
        el.set('data-layer', 'walls-hidden' if a.hidden else 'walls')
        if ln.layer:
            el.set('data-trace', ln.layer)
        if ln.h:
            el.set('data-h', ln.h)
        el.set('d', ln.el.get('d'))
        els.append(el)
    if els and not a.dry_run:
        _append(group, els)
        Q.save(d)
    verb = 'would add' if a.dry_run else 'added'
    floors = floor_round(new, os.path.dirname(wd.path))
    low = {ln.id: under(ln, floors.get(ln.key)) for ln in new if under(ln, floors.get(ln.key))}
    text = [f'{d.label}: {verb} {len(new)} traced lines to {a.area} ({sum(ln.length for ln in new):.0f} px)'
            + (f': {", ".join(ln.id for ln in new)}' if new else '')]
    if low:
        text.insert(0, f'{len(low)} of the {len(new)} lines {"it would add" if a.dry_run else "added"} lie more than {UNDER:g} yalm under the floor round '
                       'them (a room or passage below, a wall under a deck): '
                       + ', '.join(f'{i} ({v:g} under)' for i, v in low.items()))
    if have:
        text.append('already in the drawing, left out: ' + ', '.join(
            f'{ln.id} ({rows[ln.key]["status"]})' for ln in have))
    if joined:
        text.append('part of a joined piece already, left out: ' + ', '.join(
            f'{ln.id} (joined into {rows[ln.key]["joined_by"]})' for ln in joined))
    for ln in held:
        old = rows[ln.key]['old_pieces']
        why = f'marked {GONE}, not on this line' if old else 'not a piece on this line'
        old = old or [ln.id]
        text.append(f'left out: {ln.id}, still the id of {", ".join(old)} ({why}). Delete (svgq rm {" ".join(old)}) or '
                    f'rename ({", ".join(f"svgq set {i} id=NEW" for i in old)}) first, then copy again')
    for ln in over:
        for i in rows[ln.key]['joined_gone_in']:
            el = d.by_id.get(i)
            tokens = [] if el is None else el.get(JOINED_GONE).split()
            left = [t for t in tokens if key_of(t.partition('@')[0]) != ln.key]
            at = lambda h: f'{h} yalm' if h else 'no height'
            text.append(f'left out: {ln.id}, in {JOINED_GONE} of {i}, which is still drawn there. First delete {i} '
                        f'(svgq rm {i}), or, when {i} is no longer drawn on this line (cut or reshape it) or when it '
                        f'is a wall on another level ({i}: {at(el.get("data-h") if el is not None else None)}, '
                        f'{ln.id}: {at(ln.h)}), take the id off it: svgq set {i} "{JOINED_GONE}={" ".join(left)}"')
    if other:
        text.append('on another trim than --trim, left out: ' + ', '.join(f'{ln.id} ({ln.layer})' for ln in other))
    Q.emit(a, {'file': d.label, 'area': a.area, 'added' if not a.dry_run else 'would_add': [ln.id for ln in new],
               'under_floor': low,
               'left_out': [ln.id for ln in have + joined + held + over],
               'joined': {ln.id: rows[ln.key]['joined_by'] for ln in joined}, 'id_held': [ln.id for ln in held],
               'joined_gone': {ln.id: rows[ln.key]['joined_gone_in'] for ln in over},
               'other_layer': [ln.id for ln in other]}, text)


# ---- diff --traced ---------------------------------------------------------------------------------------------------

NEAR, FAR = 3.0, 8.0                              # px: drawn on the line; drawn by it
LEFT_TOP = 30                                     # the left-out lines diff --traced prints
COVERED = 0.7                                     # of a line's length: drawn along it, under whatever id


def _points(geom, step=2.0):
    """Points every `step` px along the lines of a geometry, each for as much length."""
    out = []
    for ln in getattr(geom, 'geoms', [geom]):
        n = max(int(round(ln.length / step)), 1)
        out.append(shapely.line_interpolate_point(ln, (np.arange(n) + 0.5) / n, normalized=True))
    return np.concatenate(out) if out else np.zeros(0, object)


def _nearest(geoms, others):
    """For the points along each of `geoms`: (index of the geometry, px to the nearest of `others`, which one)."""
    pts = [_points(g) if not g.is_empty else np.zeros(0, object) for g in geoms]
    of = np.repeat(np.arange(len(pts)), [len(p) for p in pts])
    if not len(of) or not others:
        return of, np.full(len(of), np.inf), np.full(len(of), -1)
    (i, j), d = shapely.STRtree(others).query_nearest(np.concatenate(pts), return_distance=True, all_matches=False)
    px, which = np.full(len(of), np.inf), np.full(len(of), -1)
    px[i], which[i] = d, j
    return of, px, which


def by_place(lines, rows, drawing):
    """What the drawing made of the traced lines by where its lines lie, whatever their ids. Adds to each row `on_map`
    (the share of the line with a drawn one within NEAR px) and `as` (the drawn pieces along it that carry another id);
    returns the totals."""
    drawn = [it for it in drawing.items if it.layer in ('walls', 'walls-hidden', 'interiors') and it.lines]
    walls = [it for it in drawn if it.layer != 'interiors']
    geoms = [_line(it) for it in drawn]
    of, px, which = _nearest([ln.geom for ln in lines], geoms)
    for n, ln in enumerate(lines):
        r, mine = rows[ln.key], of == n
        near_ = mine & (px <= NEAR)
        r['on_map'] = round(float(near_.sum() / max(mine.sum(), 1)), 2)
        ids, k = np.unique(which[near_], return_counts=True)
        r['as'] = [drawn[i].id for i, c in sorted(zip(ids, k), key=lambda t: -t[1])
                   if c >= 0.2 * mine.sum() and key_of(drawn[i].id) != ln.key]
    of, px, _ = _nearest([_line(it) for it in walls], [ln.geom for ln in lines])
    length = sum(_line(it).length for it in walls) or 1.0
    at = {ln.key: ln.geom for ln in lines}
    strays = []
    for it in walls:
        g = at.get(key_of(it.id) or '')
        if g is None:
            continue
        pts = _points(_line(it))
        own = float((shapely.distance(g, pts) <= NEAR).mean())
        r = rows[key_of(it.id)]
        r['extended'] = own < 1 and len(r['carried_by']) == 1 and float(
            (shapely.distance(_line(it), _points(g)) <= NEAR).mean()) >= 0.9
        if own < 0.5 and not r['extended']:
            strays.append({'id': it.id, 'on_its_line': round(own, 2)})
    whole = sum(ln.length for ln in lines) or 1.0
    return {'drawn_px': round(length, 1), 'near': round(float((px <= NEAR).mean()), 3) if len(px) else 0.0,
            'far': round(float((px <= FAR).mean()), 3) if len(px) else 0.0,
            'traced_drawn': round(sum(r['on_map'] * r['length'] for r in rows.values()) / whole, 3), 'strays': strays}


def cmd_diff(a):
    """svgq diff --traced [WALLS DRAWING]."""
    if a.files and len(a.files) != 2:
        raise Q.Wrong('diff --traced WALLS DRAWING: two files, or none for walls.svg and the drawing')
    wd, lines = read_walls(Q.find(a.files[0])) if a.files else traced_lines(a)
    dr = Q.Doc(Q.find(a.files[1]), a.files[1]) if a.files else Q.drawing(a)
    rows, gone = status(lines, dr)
    for r in rows.values():
        if r['status'] == 'unused':
            r['status'] = 'dropped'
    place = by_place(lines, rows, dr)
    left = sorted((r for r in rows.values() if r['on_map'] < 1 - COVERED), key=lambda r: -r['length'])
    order = ['moved', 'cut', 'joined', 'dropped', 'as traced']
    kind = lambda r: 'as traced' if r['status'] == 'as traced' else r['status'].split()[0]
    out = sorted(rows.values(), key=lambda r: order.index(kind(r)))
    totals = total(out)
    whole = sum(t[1] for t in totals.values()) or 1.0
    hand = [it for it in dr.items if it.layer in ('walls', 'walls-hidden') and not key_of(it.id)]
    hand_px = sum(_line(it).length for it in hand)
    text = [f'{wd.label} -> {dr.label}',
            f'by position: {100 * place["near"]:.0f}% of the {place["drawn_px"]:.0f} px of drawn walls lies within {NEAR:g} px '
            f'of a traced line, {100 * place["far"]:.0f}% within {FAR:g} px; {100 * place["traced_drawn"]:.0f}% of the traced '
            f'length has a drawn line within {NEAR:g} px',
            f'traced, and no line drawn along it: {len(left)} lines, {sum(r["length"] for r in left):.0f} px, the longest '
            'first']
    text += [f'  {r["id"]}  {r["layer"] or "-"}  {r["length"]:g} px  bounds {Q.fmt_box(r["bounds"]) if r["bounds"] else "-"}'
             for r in left[:LEFT_TOP]]
    text += [f'  and {len(left) - LEFT_TOP} more, {left[LEFT_TOP]["length"]:g} px or shorter'] if len(left) > LEFT_TOP else []
    if place['strays']:
        text.append(f'{len(place["strays"])} pieces carry a traced id but lie on that line for under half their length: '
                    + ', '.join(f'{x["id"]} {100 * x["on_its_line"]:.0f}%' for x in place['strays']))
    text.append('by id:')
    for r in out:
        drawn = f', {r["drawn"]:g} px drawn' if kind(r) == 'cut' else ''
        ids = f'  ({", ".join(r["carried_by"])})' if r['carried_by'] and r['carried_by'] != [r['id']] else ''
        more = (f', but {100 * r["on_map"]:.0f}% of it is drawn, by {", ".join(r["as"][:3])}'
                if r['status'] == 'dropped' and r['on_map'] >= COVERED and r['as'] else
                ' (extended)' if kind(r) == 'moved' and r.get('extended') else '')
        text.append(f'  {r["id"]}  {r["layer"] or "-"}  {r["length"]:g} px{drawn}  '
                    f'bounds {Q.fmt_box(r["bounds"]) if r["bounds"] else "-"}  {r["status"]}{more}{ids}')
    text.append(f'{len(out)} traced lines, {whole:.0f} px: ' + ', '.join(
        f'{k} {totals[k][0]} ({totals[k][1]:.0f} px, {100 * totals[k][1] / whole:.0f}%)' for k in order if k in totals))
    text.append(f'drawn by hand: {len(hand)} walls ({hand_px:.0f} px)')
    if gone:
        text.append(f'{len(gone)} pieces carry a traced id of a line a retrace changed: ' + ', '.join(gone))
    Q.emit(a, {'walls': wd.label, 'drawing': dr.label, 'by_place': place, 'left_out': [r['id'] for r in left],
               'lines': out, 'totals': {k: {'lines': totals[k][0], 'px': round(totals[k][1], 1)} for k in order if k in totals},
               'hand': {'lines': len(hand), 'px': round(hand_px, 1)}, 'gone': gone}, text)


# ---- remap -----------------------------------------------------------------------------------------------------------

def _ends(ln):
    """What a line's id is hashed from but its length: its two ends, or a closed line's bounds."""
    pts = shapely.get_coordinates(ln.path)
    return tuple(ln.bounds) if ln.closed else tuple(sorted((tuple(pts[0]), tuple(pts[-1]))))


def _dh(a, b):
    """yalm between two heights; 0 when either is unknown."""
    return abs(a - b) if a is not None and b is not None else 0.0


def _height(el):
    """A drawn piece's data-h, None when it has none (or no number)."""
    try:
        return float(el.get('data-h'))
    except (TypeError, ValueError):
        return None


def _here(h, ln):
    """Whether a traced line is at the height h a lost piece had: what its coming back goes by."""
    if ln is None or None in (h, ln.height):
        return ln is not None and h == ln.height
    return round(abs(h - ln.height), 2) <= TOLD_DH


def _near_miss(h, ln):
    """Whether a lost piece's line is traced again near its height h, not at it: it stays lost, and remap tells."""
    return ln is not None and not _here(h, ln) and ln.height is not None and _dh(h, ln.height) <= LEVEL_DH


def match(old, new, most=SAME):
    """{key of an old line: the new Line that is the same one}: at most one each way, nowhere more than `most` px apart
    and never more than LEVEL_DH apart in height. The nearest in height first, to 0.1 yalm, whatever its layer's name:
    the surveyor may insert, rename or reorder layers, and stacked walls then swap names. Then on the same layer, under
    the same id, the nearest."""
    tree = shapely.STRtree([ln.geom for ln in new])
    found = []
    for i, o in enumerate(old):
        for j in sorted(tree.query(o.geom, predicate='dwithin', distance=most)):
            n = new[j]
            dh = _dh(o.height, n.height)
            if dh > LEVEL_DH:
                continue
            d = apart(o.geom, n.geom)
            if d <= most:
                found.append((round(dh, 1), o.layer != n.layer, o.key != n.key, round(d, 2), dh, i, int(j)))
    out, taken = {}, set()
    for *_, i, j in sorted(found):
        if old[i].key not in out and j not in taken:
            out[old[i].key] = new[j]
            taken.add(j)
    # the tracer's own id says it is the same line when its ends, length, layer and height are: only its middle moved
    for o in old:
        for j, n in enumerate(new):
            if (o.key == n.key and o.key not in out and j not in taken and o.layer == n.layer
                    and _dh(o.height, n.height) <= LEVEL_DH and _ends(o) == _ends(n)):
                out[o.key] = n
                taken.add(j)
    return out


def near(geom, height, new, most=SAME):
    """Where a line that is gone was, in words: the new lines that run along a part of it, the longest part first (of
    stacked ones the nearest in height), else the nearest new line; each with the height before and now."""
    def said(n, px=0.0):
        hs = f'{height:g} -> {n.height:g} yalm' if height is not None and n.height is not None else ''
        far = f'{px:.0f} px away' if px else ''
        told = ', '.join(x for x in (far, hs) if x)
        return n.id + (f' ({told})' if told else '')
    if geom.is_empty or not new:
        return []
    out = []
    for n in new:
        if n.geom.dwithin(geom, most):
            along = n.geom.intersection(geom.buffer(most)).length
            if along > max(4 * most, 0.25 * min(n.length, geom.length)):
                out.append((-round(along), _dh(height, n.height), n.id, n))
    if out:
        return [said(n) for *_, n in sorted(out, key=lambda t: t[:3])[:4]]
    px, _, _, n = min(((n.geom.distance(geom), _dh(height, n.height), n.id, n) for n in new), key=lambda t: t[:3])
    return [said(n, px)]


def remap(old, new, doc, most=SAME):
    """Rename the Doc's traced ids from the old trace's to the new one's (in place, not saved). Returns the report."""
    same = match(old, new, most)
    was, now = {ln.key: ln for ln in old}, {ln.key: ln for ln in new}
    items = {it.el: it for it in doc.items}
    els = [el for el in doc.root.iter() if isinstance(el.tag, str) and el.get('id')]
    to, height = {}, {}                          # {element: its new Line, None: gone}, {element: the height before}
    back, again = [], []                         # again: the gone lines traced again near their height, not at it
    for el in els:
        k = key_of(el.get('id'))
        if not k:
            continue
        h = _height(el)
        if el.get(GONE):
            # back when the line with its id is at its height again, and the old trace's was another one
            if _here(h, now.get(k)) and not _here(h, was.get(k)):
                to[el], height[el] = now[k], h
                back.append(el)
            elif _near_miss(h, now.get(k)):
                again.append({'id': el.get('id'), 'was': h, 'now': now[k].height})
        elif k in was:
            to[el], height[el] = same.get(k), was[k].height
        else:                                    # an id of neither trace, or one the new trace made
            to[el], height[el] = now[k] if k in now and _dh(h, now[k].height) <= LEVEL_DH else None, h

    def named(el):
        ln = to.get(el)
        if ln is None or ln.key == key_of(el.get('id')):
            return el.get('id')
        return f'{el.get("id").split("-", 1)[0]}-{ln.key}{TRACED.match(el.get("id")).group(2)}'
    # An id is free when nothing keeps it: when another element holds a new name, the line's pieces all stay unmapped.
    taken = {}
    while True:
        holds = {}
        for el in els:
            holds.setdefault(named(el), []).append(el)
        clash = {key_of(el.get('id')) for es in holds.values() if len(es) > 1 for el in es if named(el) != el.get('id')}
        if not clash:
            break
        for el, ln in to.items():
            if ln is not None and key_of(el.get('id')) in clash and named(el) != el.get('id'):
                taken[el] = ln.id
        for el in taken:
            to[el] = None
    names = {el: named(el) for el in to}
    renamed, gone, heights = {}, {}, {}          # heights: {id now: [yalm before, after]} of lines over TOLD_DH apart
    kept = 0
    for el, name in names.items():
        ident, ln, h = el.get('id'), to[el], height[el]
        if ln is None:
            geom = was[key_of(ident)].geom if key_of(ident) in was else _line(items[el]) if el in items else None
            gone[ident] = ([f'its new id {taken[el]} is taken'] if el in taken
                           else near(geom, h, new, most) if geom is not None else [])
            el.set(GONE, '1')
            if h is not None:
                el.set('data-h', f'{h:.2f}')     # what a later retrace compares to tell that the line is back
            continue
        if round(_dh(h, ln.height), 2) > TOLD_DH:
            heights[name] = [h, ln.height]
        kept += name == ident
        if name != ident:
            renamed[ident] = name
            el.set('id', name)
        for attr, v in (('data-trace', ln.layer), ('data-h', ln.h)):
            if el.get(attr) is not None and v is not None:
                el.set(attr, v)
        if el in back:
            del el.attrib[GONE]
    lost = _remap_joined(els, same, was, now, heights, again)
    used = {ln.key for ln in same.values()}
    return {'kept': kept, 'renamed': renamed, 'gone': gone, 'back': [names[el] for el in back if to[el] is not None],
            'again': again, 'joined_gone': lost, 'heights': heights,
            'new': [ln.id for ln in new if ln.key not in used]}


def _remap_joined(els, same, was, now, heights, again):
    """data-joined under the same rules: a line the retrace changed moves to JOINED_GONE with its height, so that a new
    line under its id is not taken for it, and comes back when it is traced at that height again. Returns {id of a
    joined piece: the lines in it that the retrace changed}."""
    lost = {}
    for el in els:
        took = [t for t in re.split(r'[\s,]+', el.get('data-joined') or '') if t]
        away = (el.get(JOINED_GONE) or '').split()
        if not took and not away:
            continue
        stay, out = [], []
        for t in took:
            m = TRACED_REF.match(t)
            k = m.group(2) if m else None
            if k not in was:
                stay.append(t)
            elif k in same:
                stay.append(f'{m.group(1)}-{same[k].key}{t[m.end():]}')
                if round(_dh(was[k].height, same[k].height), 2) > TOLD_DH:
                    heights[stay[-1]] = [was[k].height, same[k].height]
            else:
                lost.setdefault(el.get('id'), []).append(t)
                out.append(t + (f'@{was[k].height:.2f}' if was[k].height is not None else ''))
        for t in away:
            ident, _, h = t.partition('@')
            m = TRACED_REF.match(ident)
            k = m.group(2) if m else None
            try:
                h = float(h) if h else None
            except ValueError:
                h = None
            if _here(h, now.get(k)) and not _here(h, was.get(k)):
                stay.append(ident)
            else:
                out.append(t)
                if _near_miss(h, now.get(k)):
                    again.append({'id': ident, 'was': h, 'now': now[k].height, 'joined_by': el.get('id')})
        for attr, v, before in (('data-joined', stay, took), (JOINED_GONE, out, away)):
            if v and v != before:
                el.set(attr, ' '.join(dict.fromkeys(v)))
            elif not v and el.get(attr) is not None:
                del el.attrib[attr]
    return lost


def report(r):
    """remap's report as lines (svgq traced remap; START.md after a refresh)."""
    if r['already']:
        return [f'already remapped to this trace ({r["trace"]}): nothing changed']
    some = lambda ids: ', '.join(ids[:40]) + (f' and {len(ids) - 40} more' if len(ids) > 40 else '')
    out = [f'{r["kept"]} drawn pieces keep their traced ids, {len(r["renamed"])} renamed, {len(r["gone"])} on lines '
           'the retrace changed']
    if r['renamed']:
        out.append('renamed: ' + ', '.join(f'{a} -> {b}' for a, b in r['renamed'].items()))
    if r['gone']:
        out.append(f'changed by the retrace, id kept and marked {GONE}="1": ' + '; '.join(
            f'{i}, now there: {", ".join(w) or "nothing"}' for i, w in r['gone'].items()))
    if r['heights']:
        out.append(f'over {TOLD_DH:g} yalm higher or lower than before (before -> now): ' + ', '.join(
            f'{i} ({a:g} -> {b:g} yalm)' for i, (a, b) in r['heights'].items()))
    if r['back']:
        out.append(f'traced again as before, {GONE} removed: ' + ', '.join(r['back']))
    for a in r['again']:
        old = f'was {a["was"]:g}' if a['was'] is not None else 'its old height is not known'
        still = f'in {JOINED_GONE} of {a["joined_by"]}' if 'joined_by' in a else 'marked gone'
        out.append(f'{a["id"]} is traced again at {a["now"]:g} ({old}), still {still}')
    if r['joined_gone']:
        out.append('joined pieces with a line the retrace changed: ' + ', '.join(
            f'{i} ({", ".join(w)})' for i, w in r['joined_gone'].items()))
    if r['new']:
        out.append(f'{len(r["new"])} new lines in walls.svg: {some(r["new"])}')
    return out


def remap_files(old_walls, new_walls, drawing, most=SAME, dry_run=False):
    """remap on files. The drawing records the new trace (SHA on its root), also when no id changes; one that records it
    already is left as it is: its ids are the new trace's, and reading them as the old one's would rename them again."""
    (od, old), (nd, new) = read_walls(old_walls), read_walls(new_walls)
    d = Q.Doc(drawing, Q.show_path(drawing))
    sha = trace_sha(nd)
    r = {'file': d.label, 'trace': sha, 'already': d.root.get(SHA) == sha or trace_sha(od) == sha}
    if r['already']:
        return r
    r.update(remap(old, new, d, most))
    d.root.set(SHA, sha)
    if not dry_run:
        Q.save(d)
    return r


def trace_sha(walls):
    """Which trace a walls.svg is: its data-trace-sha, else a hash of the file."""
    if walls.root.get(SHA):
        return walls.root.get(SHA)
    with open(walls.path, 'rb') as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:12]


def remap_hook(old_walls, new_walls, drawing):
    """For agent-in's refresh (sandbox.remap_traced): the report's lines for START.md; [] when there is nothing to
    remap (no drawing yet, or none of its ids is a traced one). Never fails the refresh: a file it cannot read is a
    line of the report, and the drawing stays as it was."""
    if not all(os.path.exists(p) for p in (old_walls, new_walls, drawing)):
        return []
    try:
        d = Q.Doc(drawing, Q.show_path(drawing))
        ids = [*d.by_id, *(it.el.get('data-joined') or '' for it in d.items)]
        if not d.root.get(SHA) and not any(TRACED_REF.search(i) for i in ids):
            return []
        return report(remap_files(old_walls, new_walls, drawing))
    except (Q.Wrong, OSError, ValueError, IndexError, shapely.errors.ShapelyError) as e:
        return [f'not remapped, out/drawing.svg is as it was: {e}']


def cmd_remap(a):
    if a.walls_files and len(a.walls_files) != 2:
        raise Q.Wrong('traced remap OLD NEW: two walls.svg files, or none for previous/walls.svg and walls.svg')
    old, new = a.walls_files or (os.path.join('previous', 'walls.svg'), 'walls.svg')
    r = remap_files(Q.find(old), Q.find(new), target(a), a.max, a.dry_run)
    Q.emit(a, r, [r['file'] + (' (dry run, nothing written)' if a.dry_run else '') + ':'] + report(r))


# ---- adopt -----------------------------------------------------------------------------------------------------------

def adopt(lines, doc, most=SAME):
    """Give the Doc's hand-numbered walls and ledges that lie on a traced line its id (in place, not saved); never a
    line over LEVEL_DH from the piece's data-h.
    Returns {old id: new id}."""
    had = {key_of(i) for i in doc.by_id}
    free = [ln for ln in lines if ln.key not in had]
    tree = shapely.STRtree([ln.geom for ln in free])
    whole, part = [], []
    items = [it for it in doc.items if HAND.match(it.id or '') and it.lines]
    for n, it in enumerate(items):
        geom = _line(it)
        h = _height(it.el)
        for j in tree.query(geom, predicate='dwithin', distance=most):
            ln = free[j]
            d = off(geom, ln.geom)
            if d > most:
                continue
            dh = _dh(h, ln.height)
            if dh > LEVEL_DH:
                continue
            back = off(ln.geom, geom)
            if back <= most:
                whole.append((round(max(d, back), 2), dh, n, int(j)))
            elif geom.length > 3 * most:         # a shorter piece may only stand across the line
                part.append((round(d, 2), dh, n, int(j)))
    names, taken = {}, set()
    for *_, n, j in sorted(whole):
        if n not in names and j not in taken:
            names[n] = free[j], ''
            taken.add(j)
    cuts = {}
    for *_, n, j in sorted(part):
        if n not in names and j not in taken:
            names[n] = free[j], None
            cuts.setdefault(j, []).append(n)
    for j, ns in cuts.items():
        along = free[j].path
        ns.sort(key=lambda n: min(along.project(shapely.Point(c)) for c in shapely.get_coordinates(_line(items[n]))))
        for c, n in enumerate(ns):
            names[n] = free[j], f'.{c + 1}'
    out = {}
    for n, (ln, cut) in sorted(names.items()):
        it = items[n]
        out[it.id] = f'{it.id.split("-", 1)[0]}-{ln.key}{cut}'
        it.el.set('id', out[it.id])
        if ln.layer:
            it.el.set('data-trace', ln.layer)
    return out


def cmd_adopt(a):
    wd, lines = traced_lines(a)
    path = Q.find(a.file[0]) if a.file else target(a)
    if not (a.file and os.path.basename(path) == 'drawing.svg'
            and os.path.basename(os.path.dirname(os.path.dirname(os.path.dirname(path)))) == 'zones'):
        path = Q.writable(path)                  # a map's drawing.svg in the repository, or an output
    d = Q.Doc(path, Q.show_path(path))
    hand = [it for it in d.items if HAND.match(it.id or '') and it.lines]
    px = {it.id: _line(it).length for it in hand}
    ids = adopt(lines, d, a.max)
    if ids and not a.dry_run:
        Q.save(d)
    left = [i for i in px if i not in ids]
    text = [f'{d.label}: {"would give" if a.dry_run else "gave"} {len(ids)} of {len(px)} hand-numbered walls and '
            f'ledges the id of their line in {wd.label} ({sum(px[i] for i in ids):.0f} of {sum(px.values()):.0f} px)']
    text += [f'  {i} -> {n}' for i, n in ids.items()]
    if left:
        text.append(f'on no traced line, left as they are: {", ".join(left)}')
    Q.emit(a, {'file': d.label, 'walls': wd.label, 'renamed': ids, 'left': left}, text)


# ---- the command line ------------------------------------------------------------------------------------------------

def add_parser(sub, common):
    """`traced` and its commands, in svgq's parser."""
    t = sub.add_parser('traced', help='the lines traced from the geometry (walls.svg): list, copy, remap, adopt')
    ts = t.add_subparsers(dest='traced_cmd', required=True)
    s = ts.add_parser('list', parents=[common], help='each traced line and what the drawing made of it')
    s.add_argument('--box', type=float, nargs=4, metavar=('X0', 'Y0', 'X1', 'Y1'), help='only lines touching this box')
    s.add_argument('--trim', action='append', help='only lines traced from these trims (street, cellars; comma-separated '
                   'or repeated)')
    g = s.add_mutually_exclusive_group()
    g.add_argument('--unused', action='store_true', help='only lines no piece carries')
    g.add_argument('--used', action='store_true', help='only lines the drawing carries (or joined)')
    g.add_argument('--moved', action='store_true', help=f'only lines a piece carries more than {TOL:g} px off')
    s.add_argument('--walls', help='the walls.svg (default out/walls.svg, else walls.svg)')
    s = ts.add_parser('copy', parents=[common], help='add traced lines to the drawing (out/ files only)')
    s.add_argument('ids', nargs='*', help='the traced ids (wall-t...)')
    s.add_argument('--box', type=float, nargs=4, metavar=('X0', 'Y0', 'X1', 'Y1'), help='or every line touching this box')
    s.add_argument('--all', action='store_true', help='or every line')
    s.add_argument('--area', required=True, help='the area group they go in')
    s.add_argument('--trim', action='append', help='only lines traced from these trims')
    s.add_argument('--hidden', action='store_true', help='as walls-hidden (under a floor drawn over them)')
    s.add_argument('--dry-run', action='store_true', help='print what would be added, change nothing')
    s.add_argument('--walls', help='the walls.svg (default out/walls.svg, else walls.svg)')

    s = ts.add_parser('remap', parents=[common], help='after a retrace: the drawing\'s traced ids as the new walls.svg '
                      'names them')
    s.add_argument('walls_files', nargs='*', metavar='OLD NEW', help='the walls.svg the drawing\'s ids come from, and '
                   'the new one (default previous/walls.svg and walls.svg)')
    s.add_argument('--max', type=float, default=SAME, help=f'px: lines this close everywhere are one line ({SAME:g})')
    s.add_argument('--dry-run', action='store_true', help='print what would change, change nothing')
    s = ts.add_parser('adopt', parents=[common], help='once for an older map: hand-numbered walls on a traced line get '
                      'its id')
    s.add_argument('--walls', help='a fresh walls.svg (default out/walls.svg, else walls.svg)')
    s.add_argument('--max', type=float, default=SAME, help=f'px a wall may lie off its traced line ({SAME:g})')
    s.add_argument('--dry-run', action='store_true', help='print what would be renamed, change nothing')


def run(a):
    {'list': cmd_list, 'copy': cmd_copy, 'remap': cmd_remap, 'adopt': cmd_adopt}[a.traced_cmd](a)
