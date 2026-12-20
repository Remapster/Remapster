"""svgq traced: the lines traced from the geometry (walls.svg) and what the drawing made of them (plan D, F.1 #2).

    svgq traced list [--box X0 Y0 X1 Y1] [--layer L] [--unused | --used | --moved] [--walls FILE] [-f DRAWING]
        each traced line: id, layer, height, length, bounds, and what the drawing made of it:
          unused         no piece of the drawing carries its id
          as traced      one piece carries it, where it was traced (within --tol px, default 0.5)
          moved N px     one piece carries it, its furthest point N px off the traced line
          cut into K     K pieces carry it (wall-t3f9a.1, .2, ...), "moved N px" too when one lies off it
          joined into ID another piece took it in (its data-joined names it)
        then the totals by status (lines and px), and the drawing's traced ids that walls.svg no longer has (a retrace
        changed those lines).
    svgq traced copy (ID ... | --box X0 Y0 X1 Y1 | --all) --area AREA [--layer L] [--hidden] [--dry-run]
        adds traced lines to the drawing (out/drawing.svg, or -f out/FILE) in the area group AREA, each as it was traced,
        with its traced id, class rm-s-wall_built, data-layer walls (walls-hidden with --hidden), and its data-trace and
        data-h. A line the drawing already carries is left out and listed. --box takes the lines that touch the box.

A traced line's id is `wall-t<5 hex>` (`x2`, `x3` after it on a hash collision); it comes from the line's layer, ends
and length, so a retrace keeps the ids of the lines it does not change. A drawing piece carries a traced line when its
id is that id with any kind (wall-, ledge-) and any cut suffix (.1, .2.1). Keep the id when you copy, move or
straighten a traced line or make it a ledge; a cut gives .1, .2; a join keeps the first id and names the other in
data-joined. Pieces you draw yourself are wall-<n>.

walls.svg: --walls FILE, else out/walls.svg or walls.svg beside svgq.py. The drawing: -f FILE, else out/drawing.svg or
drawing.svg beside svgq.py.

This module is a part of svgq (svgq.py loads it from beside itself and hands itself over as Q); run it as `svgq traced`.
"""
import re

import shapely
from lxml import etree
from shapely.geometry import box

Q = None                                         # svgq, set by svgq when it loads this module

TRACED = re.compile(r'(?:wall|ledge|floor)-(t[0-9a-f]+(?:x\d+)?)((?:\.\d+)*)$')
TOL = 0.5                                        # px: a piece this close to its traced line everywhere is "as traced"


def key_of(ident):
    """'t3f9a' for wall-t3f9a, ledge-t3f9a.2, ...; None for any other id."""
    m = TRACED.match(ident or '')
    return m.group(1) if m else None


# ---- reading ---------------------------------------------------------------------------------------------------------------

class Line:
    """One line of walls.svg."""

    def __init__(self, it):
        self.id, self.el = it.id, it.el
        self.key = key_of(it.id)
        self.layer = it.el.get('data-trace') or (it.area_id or '').removeprefix('walls-') or None
        self.h = it.el.get('data-h')
        self.geom = shapely.union_all(it.lines) if it.lines else shapely.LineString()
        self.length = round(self.geom.length, 1)
        self.bounds = it.bounds()


def walls_file(a):
    if getattr(a, 'walls', None):
        return Q.find(a.walls)
    p = Q.placed('walls.svg')
    if p is None:
        raise Q.Wrong(f'no walls.svg beside {Q.HERE}: give it with --walls')
    return p


def traced_lines(a):
    path = walls_file(a)
    d = Q.Doc(path, Q.show_path(path))
    lines = [Line(it) for it in d.items if key_of(it.id)]
    if not lines:
        raise Q.Wrong(f'{d.label} has no traced lines (ids wall-t...): it was traced before traced ids; retrace it')
    return d, lines


def off(piece, line):
    """px: the furthest point of the piece from the traced line."""
    if piece.is_empty:
        return 0.0
    pts = shapely.get_coordinates(shapely.segmentize(piece, 1.0))
    return float(max(line.distance(shapely.points(pts)))) if len(pts) else 0.0


def status(lines, drawing):
    """{traced key: row} and the drawing's traced ids with no traced line."""
    carriers, joined = {}, {}
    for it in drawing.items:
        k = key_of(it.id)
        if k:
            carriers.setdefault(k, []).append(it)
        for other in re.split(r'[\s,]+', it.el.get('data-joined') or ''):
            if key_of(other):
                joined.setdefault(key_of(other), it.id)
    known = {ln.key for ln in lines}
    rows = {}
    for ln in lines:
        mine = carriers.get(ln.key, [])
        geom = [shapely.union_all(it.lines) if it.lines else shapely.LineString() for it in mine]
        moved = round(max((off(g, ln.geom) for g in geom), default=0.0), 1)
        whole = len(mine) == 1 and not TRACED.match(mine[0].id).group(2)
        if whole:
            moved = round(max(moved, off(ln.geom, geom[0])), 1)    # a whole copy also covers the whole traced line
        if not mine:
            st = f'joined into {joined[ln.key]}' if ln.key in joined else 'unused'
        elif whole:
            st = 'as traced' if moved <= TOL else f'moved {moved:g} px'
        else:
            st = f'cut into {len(mine)}' + (f', moved {moved:g} px' if moved > TOL else '')
        rows[ln.key] = {'id': ln.id, 'layer': ln.layer, 'h': float(ln.h) if ln.h else None, 'length': ln.length,
                        'bounds': ln.bounds, 'status': st, 'moved': moved if mine else None,
                        'carried_by': [it.id for it in mine]}
    stale = sorted(it.id for k, its in carriers.items() if k not in known for it in its)
    return rows, stale


# ---- list ------------------------------------------------------------------------------------------------------------------

def layers_wanted(a):
    return {x for v in (a.layer or []) for x in v.split(',') if x}


def select(lines, a):
    want = layers_wanted(a)
    q = box(*a.box) if a.box else None
    return [ln for ln in lines if (not want or ln.layer in want) and (q is None or ln.geom.intersects(q))]


def cmd_list(a):
    wd, lines = traced_lines(a)
    dr = Q.drawing(a)
    rows, stale = status(lines, dr)
    out = []
    for ln in select(lines, a):
        r = rows[ln.key]
        used = bool(r['carried_by']) or r['status'].startswith('joined')
        if (a.unused and used) or (a.used and not used) or (a.moved and not (r['moved'] or 0) > TOL):
            continue
        out.append(r)
    totals = {}
    for r in out:
        kind = r['status'].split()[0] if not r['status'].startswith('as') else 'as traced'
        t = totals.setdefault(kind, [0, 0.0])
        t[0] += 1
        t[1] += r['length']
    text = []
    for r in out:
        b = Q.fmt_box(r['bounds']) if r['bounds'] else '-'
        by = f'  ({", ".join(r["carried_by"])})' if r['carried_by'] and r['carried_by'] != [r['id']] else ''
        text.append(f'{r["id"]}  {r["layer"] or "-"}  h {r["h"] if r["h"] is not None else "-"}  {r["length"]:g} px  '
                    f'bounds {b}  {r["status"]}{by}')
    text.append(f'{len(out)} traced lines in {wd.label} against {dr.label}' + (f' in {Q.fmt_box(a.box)}' if a.box else '')
                + ': ' + ', '.join(f'{k} {n} ({L:.0f} px)' for k, (n, L) in sorted(totals.items())))
    if stale:
        text.append(f'{len(stale)} pieces of the drawing carry a traced id walls.svg no longer has (retraced): '
                    + ', '.join(stale))
    Q.emit(a, {'walls': wd.label, 'drawing': dr.label, 'lines': out,
               'totals': {k: {'lines': n, 'px': round(L, 1)} for k, (n, L) in totals.items()}, 'gone': stale}, text)


# ---- copy ------------------------------------------------------------------------------------------------------------------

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


def cmd_copy(a):
    if bool(a.ids) + bool(a.box) + bool(a.all) != 1:
        raise Q.Wrong('give the traced ids, or --box X0 Y0 X1 Y1, or --all (one of them)')
    wd, lines = traced_lines(a)
    path = Q.edit_target(a)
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
        other = [ln for ln in picked if want and ln.layer not in want]
        picked = [ln for ln in picked if ln not in other]
    else:
        picked, other = select(lines, a), []
    rows, _ = status(lines, d)
    have = [ln for ln in picked if rows[ln.key]['carried_by'] or ln.id in d.by_id]
    new = [ln for ln in picked if ln not in have]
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
    text = [f'{d.label}: {verb} {len(new)} traced lines to {a.area} ({sum(ln.length for ln in new):.0f} px)'
            + (f': {", ".join(ln.id for ln in new)}' if new else '')]
    if have:
        text.append(f'already in the drawing, left out: ' + ', '.join(
            f'{ln.id} ({rows[ln.key]["status"]})' for ln in have))
    if other:
        text.append('on another layer than --layer, left out: ' + ', '.join(f'{ln.id} ({ln.layer})' for ln in other))
    Q.emit(a, {'file': d.label, 'area': a.area, 'added' if not a.dry_run else 'would_add': [ln.id for ln in new],
               'left_out': [ln.id for ln in have], 'other_layer': [ln.id for ln in other]}, text)


# ---- the command line ------------------------------------------------------------------------------------------------------

def add_parser(sub, common):
    """`traced` and its two commands, in svgq's parser."""
    t = sub.add_parser('traced', help='the lines traced from the geometry (walls.svg): list, copy')
    ts = t.add_subparsers(dest='traced_cmd', required=True)
    s = ts.add_parser('list', parents=[common], help='each traced line and what the drawing made of it')
    s.add_argument('--box', type=float, nargs=4, metavar=('X0', 'Y0', 'X1', 'Y1'), help='only lines touching this box')
    s.add_argument('--layer', action='append', help='only lines traced from these layers (L0, L1, ...; comma-separated '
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
    s.add_argument('--layer', action='append', help='only lines traced from these layers')
    s.add_argument('--hidden', action='store_true', help='as walls-hidden (under a floor drawn over them)')
    s.add_argument('--dry-run', action='store_true', help='print what would be added, change nothing')
    s.add_argument('--walls', help='the walls.svg (default out/walls.svg, else walls.svg)')


def run(a):
    {'list': cmd_list, 'copy': cmd_copy}[a.traced_cmd](a)
