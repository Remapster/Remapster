"""svgq's path editing: one line's points, cuts, moves, joins (plan D.3, F.1 #1, #3, #14).

    svgq path ID [ID ...]
        each subpath with its points numbered (0, 1, ... through the whole element), the segment that leads to each, and
        the other lines that meet it there. The numbers are the i of `cut --points` and `move --point`.
    svgq cut ID [ID ...] (--box X0 Y0 X1 Y1 | --door FEATURE | --exit ID | --points I:J) [--keep] [--band PX]
        takes out the part in the box, across the door or the exit's zone line (as wide as its box, --band px either side
        of it, default 1 yalm), or between two points. --points I:I cuts at the point and takes nothing out. --keep keeps
        the inner part as a piece of its own. A room outline (interiors) stays one element with an opening.
    svgq move ID [ID ...] (--point I X Y [--point ...] | --dx DX --dy DY)
        moves points of one line, or whole elements (groups too) by DX, DY.
    svgq straighten ID [ID ...] [--tol PX] [--axis]
        drops the points that lie within --tol px (default 0.75, the tracer's) of the line without them; ends, curves and
        the points where another line ends stay. --axis also makes the segments at most 5 degrees and 1 px (or --tol, when
        larger) off upright or level exactly so.
    svgq join ID1 ID2 [--gap PX]
        one line of two whose nearest ends are within --gap px (default 2 yalm): a corner where they cross when extended,
        else a straight piece between the ends. `join ID ID` closes a line on itself.
    svgq snap [--box X0 Y0 X1 Y1] [--gap PX] [--layer L] [--apply]
        the wall ends within --gap px (default 2 yalm) of another wall that do not meet it; --apply moves them so they do.
        Every element stays its own. Listed but never moved: ends either side of a door, and ends running beside the other
        line (the two faces of a wall).
    svgq split-hidden [ID ... | --box X0 Y0 X1 Y1] [--under L1]
        cuts walls where they run under a drawn upper floor and puts the parts under it on walls-hidden. A traced line goes
        under the floors above the layer it was traced from (data-trace). A line drawn by hand has no known level: it is
        listed, and split when you name it.
    svgq nextid KIND [-n N]
        the next free id: wall-<n>, ledge-<n> (one count for both), floor-<n>. `svgq add` takes id="auto" for it.

The edits write only the role's own file in out/ (or -f out/FILE) and print what changed as `svgq diff` does; --dry-run
prints the same and writes nothing (with -f it reads any file).

Ids. Moving and straightening keep the id. A cut that leaves several pieces names them ID.1, ID.2, ...; with one piece left
the id stays. A join keeps the first id and names the other in data-joined, or, when a retrace
changed its line (data-trace-gone), in data-joined-gone with its height. The pieces keep every attribute (data-trace,
data-h, class). A line of several subpaths keeps those a cut does not split together, as one piece. New points are on
whole px, or on tenths where a whole px would bend a line or leave a gap; the points an edit does not touch stay as they
are.

This module is a part of svgq (svgq.py loads it from beside itself and hands itself over as Q); run it as `svgq cut` etc.
"""
import copy
import glob
import math
import os
import re
import tempfile

import shapely
from shapely.geometry import LineString, Point, Polygon, box

Q = None                                         # svgq, set by svgq when it loads this module

TOL = 0.75                                       # px: straighten, the tracer's (geolines.clean.JOG)
AXIS, AXIS_DEG = 1.0, 5.0                        # px, degrees: straighten --axis, the tracer's
TOUCH = 0.15                                     # px: ends this near meet (new points may be on tenths of a px)
MEET = 0.5                                       # px: a joint looser than this is named in the notes
STRAIGHT = 0.05                                  # px: a line this near upright or level is so, and stays so
BEND = 0.1                                       # px: a cut point this near the line does not bend it
CRUMB = 0.5                                      # px: a shorter leftover of a cut is dropped
EDGE = 1.0                                       # px: a wall no deeper under a floor than this runs along its edge
SHORT = 2.0                                      # px: split-hidden makes no shorter piece
GEOMETRY = ('d', 'points', 'x', 'y', 'width', 'height', 'x1', 'y1', 'x2', 'y2', 'cx', 'cy', 'r', 'rx', 'ry')
L = ('L',)                                       # a straight segment; others: ('A', rx, ry, phi, large, sweep),
#                                                  ('Q', x, y), ('C', x1, y1, x2, y2), with absolute control points


def num(v):
    v = round(float(v), 4) + 0.0
    return str(int(v)) if v == int(v) else repr(v)


def tenth(p):
    return (round(p[0], 1), round(p[1], 1))


def whole(x, *fits):
    """The new point for x: the nearest whole px that fits, else whole one way and on tenths the other, else on tenths.
    `fits` say whether a point keeps the lines it is on as they run."""
    across, down = ({float(math.floor(t)), float(math.ceil(t))} for t in x)
    u, v = tenth(x)
    near = lambda cs: sorted((c for c in cs if math.dist(c, x) <= 0.75), key=lambda c: math.dist(c, x))
    tries = near((i, j) for i in across for j in down) + near([(i, v) for i in across] + [(u, j) for j in down])
    return next((c for c in tries if all(fit(c) for fit in fits)), (u, v))


def straight_way(p, q):
    """0 for an upright line (one x), 1 for a level one (one y), None for a slanted one."""
    return next((ax for ax in (0, 1) if abs(p[ax] - q[ax]) <= STRAIGHT < abs(p[1 - ax] - q[1 - ax])), None)


def end_fits(a, p):
    """Whether the end p of the segment a-p may go to a point: an upright or level one stays so, a slanted one hardly
    turns."""
    ax, d = straight_way(a, p), math.dist(a, p) or 1.0
    if ax is not None:
        return lambda c: abs(c[ax] - p[ax]) <= STRAIGHT
    return lambda c: abs((p[0] - a[0]) * (c[1] - a[1]) - (p[1] - a[1]) * (c[0] - a[0])) / d <= MEET


def cut_fits(p, seg, q):
    """Whether a point is on the segment, so the two parts of it run as the whole did."""
    ln = LineString([p, *flat(p, seg, q, 128)])
    tol = STRAIGHT if seg[0] == 'L' and straight_way(p, q) is not None else BEND
    return lambda c: ln.distance(Point(c)) <= tol


def at_text(p):
    return f'{Q.fmt(p[0])},{Q.fmt(p[1])}'


# ---- segments ----------------------------------------------------------------------------------------------------------------

def arc_centre(p0, seg, p1):
    """(cx, cy, rx, ry, phi, start angle, turn) of an arc segment (SVG 1.1 F.6.5), angles in radians."""
    rx, ry, phi, large, sweep = seg[1:]
    c, s = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    dx, dy = (p0[0] - p1[0]) / 2, (p0[1] - p1[1]) / 2
    a, b = c * dx + s * dy, -s * dx + c * dy
    grow = math.sqrt(max((a / rx) ** 2 + (b / ry) ** 2, 1.0))
    rx, ry = rx * grow, ry * grow
    q = (a / rx) ** 2 + (b / ry) ** 2
    k = math.sqrt(max(1 / q - 1, 0.0)) * (1 if bool(large) != bool(sweep) else -1)
    ca, cb = k * rx * b / ry, -k * ry * a / rx
    t0 = math.atan2((b - cb) / ry, (a - ca) / rx)
    turn = math.atan2((-b - cb) / ry, (-a - ca) / rx) - t0
    if sweep and turn <= 0:
        turn += 2 * math.pi
    elif not sweep and turn >= 0:
        turn -= 2 * math.pi
    return (c * ca - s * cb + (p0[0] + p1[0]) / 2, s * ca + c * cb + (p0[1] + p1[1]) / 2, rx, ry, phi, t0, turn)


def lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def halves(p0, seg, p1, t):
    """(segment, point, segment): a segment cut at t in 0..1."""
    if seg[0] == 'L':
        return L, lerp(p0, p1, t), L
    if seg[0] == 'A':
        cx, cy, rx, ry, phi, t0, turn = arc_centre(p0, seg, p1)
        c, s = math.cos(math.radians(phi)), math.sin(math.radians(phi))
        u, v = rx * math.cos(t0 + turn * t), ry * math.sin(t0 + turn * t)
        part = lambda f: ('A', rx, ry, phi, int(abs(turn) * f > math.pi), seg[5])
        return part(t), (cx + c * u - s * v, cy + s * u + c * v), part(1 - t)
    rows = [[p0, *zip(seg[1::2], seg[2::2]), p1]]           # de Casteljau
    while len(rows[-1]) > 1:
        rows.append([lerp(a, b, t) for a, b in zip(rows[-1], rows[-1][1:])])
    first, second = [r[0] for r in rows], [r[-1] for r in rows][::-1]
    return ((seg[0], *(v for p in first[1:-1] for v in p)), rows[-1][0], (seg[0], *(v for p in second[1:-1] for v in p)))


def flat(p0, seg, p1, n=32):
    """The points of a segment after p0, curves in n pieces."""
    return [p1] if seg[0] == 'L' else [halves(p0, seg, p1, k / n)[1] for k in range(1, n)] + [p1]


def turned(seg):
    """The segment drawn the other way."""
    if seg[0] == 'A':
        return (*seg[:5], 1 - int(seg[5]))
    return ('C', *seg[3:5], *seg[1:3]) if seg[0] == 'C' else seg


class Sub:
    """A subpath: its points, the segment from each to the next (a closed one also from the last to the first)."""

    def __init__(self, pts, segs, closed=False):
        self.pts, self.segs, self.closed = list(pts), list(segs), closed

    def ends_of(self, i):
        return self.pts[i], self.segs[i], self.pts[(i + 1) % len(self.pts)]

    def line(self):
        out = [self.pts[0]]
        for i in range(len(self.segs)):
            out += flat(*self.ends_of(i))
        return LineString(out) if len(out) > 1 else LineString()

    @property
    def length(self):
        return self.line().length

    def reversed(self):
        return Sub(self.pts[::-1], [turned(s) for s in self.segs[::-1]])

    def part(self, s0, s1):
        """The open subpath from s0 to s1 (a point's number plus the fraction of the segment after it)."""
        pts, segs = [], []
        for i in range(int(math.floor(s0)), int(math.ceil(s1))):
            p, seg, q = self.ends_of(i)
            a, b = max(s0 - i, 0.0), min(s1 - i, 1.0)
            fits = cut_fits(p, seg, q) if a > 0 or b < 1 else None
            start, end = p, q
            if b < 1:
                seg, q, _ = halves(p, seg, q, b)
                end = whole(q, fits)
            if a > 0:
                _, start, seg = halves(p, seg, q, a / b)
                start = whole(start, fits)
            pts += [start] if not pts else []
            if fits and start == end:          # a part that rounds to a point
                continue
            segs.append(seg)
            pts.append(end)
        return Sub(pts, segs)

    def within(self, region):
        """The stretches [(s0, s1)] of the subpath inside a region, in order."""
        out = []
        for i in range(len(self.segs)):
            p, seg, q = self.ends_of(i)
            if seg[0] == 'L':
                d = math.dist(p, q)
                if not d:
                    continue
                cut = LineString([p, q]).intersection(region)
                found = [sorted(math.dist(p, c) / d for c in (g.coords[0], g.coords[-1]))
                         for g in getattr(cut, 'geoms', [cut]) if g.geom_type == 'LineString' and g.length > 1e-6]
            else:
                found, inside = [], lambda t: region.covers(Point(halves(p, seg, q, t)[1]))
                ts = [k / 64 for k in range(65)]
                was = [inside(t) for t in ts]
                for k, (t, yes) in enumerate(zip(ts, was)):
                    if yes and (k == 0 or not was[k - 1]):
                        found.append([0.0 if k == 0 else self._edge(inside, ts[k - 1], t), 1.0])
                    if yes and k < 64 and not was[k + 1]:
                        found[-1][1] = self._edge(inside, ts[k + 1], t)
            for a, b in sorted(found):
                a, b = (round(t) if abs(t - round(t)) < 1e-6 else t for t in (a, b))
                if out and abs(out[-1][1] - (i + a)) < 1e-6:
                    out[-1][1] = i + b
                elif b > a:
                    out.append([i + a, i + b])
        return out

    @staticmethod
    def _edge(inside, out, into):
        for _ in range(40):
            m = (out + into) / 2
            out, into = (out, m) if inside(m) else (m, into)
        return into

    def split(self, spans):
        """[(open subpath, in a span?)] in order along the subpath; the piece over a closed one's start is whole."""
        n, out, at = len(self.segs), [], 0
        for a, b in spans:
            if a > at:
                out.append((at, a, False))
            out.append((a, b, True))
            at = b
        if at < n:
            out.append((at, n, False))
        pieces = [(self.part(a, b), yes) for a, b, yes in out]
        if self.closed and len(pieces) > 1 and pieces[0][1] == pieces[-1][1]:
            last, first = pieces.pop()[0], pieces.pop(0)
            pieces.insert(0, (Sub(last.pts + first[0].pts[1:], last.segs + first[0].segs), first[1]))
        return pieces


# ---- elements -----------------------------------------------------------------------------------------------------------------

def matrix(el):
    """The element's own and its groups' transforms as one matrix."""
    m = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
    for e in [*reversed(list(el.iterancestors())), el]:
        if e.get('transform'):
            m = Q.compose(m, Q.transform_matrix(e.get('transform')))
    return m


def name_of(el):
    return el.get('id') or f'<{Q.local(el)}>'


def subpaths(el, transformed=False):
    """The element's subpaths, in px; Wrong for one that has no points of its own."""
    if not transformed and any(abs(a - b) > 1e-9 for a, b in zip(matrix(el), (1, 0, 0, 1, 0, 0))):
        raise Q.Wrong(f'{name_of(el)} has a transform: only `move --dx --dy` works on it')
    tag = Q.local(el)
    f = lambda k: float(el.get(k) or 0)
    if tag in ('polygon', 'polyline', 'line'):
        pts = list(Q.element_rings(el)[0][0]) if Q.element_rings(el) else []
        subs = [Sub(pts, [L] * (len(pts) - (tag != 'polygon')), tag == 'polygon')] if len(pts) > 1 else []
    elif tag == 'rect' and not f('rx') and not f('ry'):
        x, y, w, h = f('x'), f('y'), f('width'), f('height')
        subs = [Sub([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], [L] * 4, True)]
    elif tag in ('circle', 'ellipse'):
        cx, cy = f('cx'), f('cy')
        rx, ry = (f('r'), f('r')) if tag == 'circle' else (f('rx'), f('ry'))
        subs = [Sub([(cx + rx, cy), (cx - rx, cy)], [('A', rx, ry, 0, 0, 1)] * 2, True)]
    elif tag == 'path':
        try:
            subs = path_subs(el.get('d', ''))
        except ValueError as e:
            raise Q.Wrong(f'{name_of(el)}: {e}')
    else:
        raise Q.Wrong(f'{name_of(el)} is a <{tag}>: it has no points to edit (`move --dx --dy` works on it)')
    for s in subs:                             # a closed ring that also draws its first point last: that point once
        if s.closed and len(s.pts) > 2 and math.dist(s.pts[0], s.pts[-1]) < 1e-6:
            s.pts.pop()
            s.segs.pop()
    if not subs:
        raise Q.Wrong(f'{name_of(el)} draws nothing: no points')
    return subs


def path_subs(d):
    """Path data as [Sub], with absolute points; H, V are lines, S and T are C and Q."""
    out, pts, segs = [], [], []
    x = y = sx = sy = 0.0
    last = None                                # (command, control point) for S and T

    def flush(closed=False):
        if segs:
            out.append(Sub(pts, segs + ([L] if closed else []), closed))
        pts.clear()
        segs.clear()
    for cmd, v in Q.path_commands(d):
        rel, c = cmd.islower(), cmd.upper()
        if c == 'Z':
            flush(True)
            x, y, last = sx, sy, None
            continue
        if c == 'H':
            v = [v[0] + (x if rel else 0), y]
        elif c == 'V':
            v = [x, v[0] + (y if rel else 0)]
        elif rel and c == 'A':
            v = [*v[:5], v[5] + x, v[6] + y]
        elif rel:
            v = [t + (y if k % 2 else x) for k, t in enumerate(v)]
        if c == 'M':
            flush()
            (x, y), last = v, None
            sx, sy = x, y
            continue
        if not pts:
            pts.append((x, y))
        mirror = lambda kinds: (2 * x - last[1][0], 2 * y - last[1][1]) if last and last[0] in kinds else (x, y)
        if c == 'A':
            seg = ('A', abs(v[0]), abs(v[1]), v[2], int(v[3]), int(v[4])) if v[0] and v[1] and (v[5], v[6]) != (x, y) else L
            last = None
        elif c in 'CS':
            ctrl = v[:4] if c == 'C' else [*mirror('C'), *v[:2]]
            seg, last = ('C', *ctrl), ('C', ctrl[2:])
        elif c in 'QT':
            ctrl = v[:2] if c == 'Q' else mirror('Q')
            seg, last = ('Q', *ctrl), ('Q', ctrl)
        else:
            seg, last = L, None
        x, y = v[-2:]
        pts.append((x, y))
        segs.append(seg)
    flush()
    return out


def path_data(subs):
    pair = lambda p: f'{num(p[0])},{num(p[1])}'
    out = []
    for s in subs:
        out.append('M' + pair(s.pts[0]))
        for i in range(len(s.segs)):
            _, seg, q = s.ends_of(i)
            if seg[0] == 'L':
                out.append('L' + pair(q) if not (s.closed and i == len(s.pts) - 1) else '')
            elif seg[0] == 'A':
                out.append(f'A{num(seg[1])},{num(seg[2])} {num(seg[3])} {int(seg[4])} {int(seg[5])} {pair(q)}')
            else:
                out.append(seg[0] + ' '.join(pair(p) for p in [*zip(seg[1::2], seg[2::2]), q]))
        out.append('Z' if s.closed else '')
    return ' '.join(t for t in out if t)


def write(el, subs):
    """Put the subpaths into the element: the tag it has when that can draw them, else polyline, polygon or path."""
    tag, one = Q.local(el), subs[0]
    if tag != 'path':
        if len(subs) > 1 or any(g[0] != 'L' for g in one.segs):
            tag = 'path'
        else:
            tag = 'polygon' if one.closed else 'line' if tag == 'line' and len(one.pts) == 2 else 'polyline'
    if tag != Q.local(el):
        for k in GEOMETRY:
            el.attrib.pop(k, None)
        el.tag = f'{{{Q.NS}}}{tag}'
    if tag == 'path':
        el.set('d', path_data(subs))
    elif tag == 'line':
        for k, v in zip(('x1', 'y1', 'x2', 'y2'), (*one.pts[0], *one.pts[1])):
            el.set(k, num(v))
    else:
        el.set('points', ' '.join(f'{num(x)},{num(y)}' for x, y in one.pts))


# ---- the file edited ------------------------------------------------------------------------------------------------------------

class Edit:
    """The file an edit works on: its Doc (changed in place), the notes to print, and the end: the diff, the write."""

    def __init__(self, a):
        self.a, self.dry, self.notes = a, a.dry_run, []
        path = self._readable(a) if self.dry else Q.edit_target(a)
        self.path, self.label = path, Q.show_path(path)
        self.d = Q.Doc(path, self.label)
        if not self.d.px:
            raise Q.Wrong(f'{self.label} is not in px (its viewBox is not 0 0 2048 2048): edit only your px outputs')

    @staticmethod
    def _readable(a):
        if a.file:
            return Q.find(a.file[0])
        p = Q.placed('decor.svg' if Q.role() == 'decorator' else 'drawing.svg')
        if p is None:
            raise Q.Wrong(f'no drawing beside {Q.HERE}: give the file with -f')
        return p

    def el(self, ident):
        el = self.d.by_id.get(ident)
        if el is None:
            raise Q.Wrong(f'no element {ident} in {self.label}: nothing changed')
        return el

    def item(self, ident):
        el = self.el(ident)
        it = next((it for it in self.d.items if it.el is el), None)
        if it is None:
            raise Q.Wrong(f'{ident} is a group: name its elements')
        return it

    def replace(self, el, groups):
        """The element as one element per (subpaths, attributes): alone it keeps the id, else ID.1, ID.2, ..."""
        ident = el.get('id')
        if len(groups) == 1:
            new = [el]
        else:
            new, k = [], 0
            for _ in groups:
                k += 1
                while f'{ident}.{k}' in self.d.by_id:
                    k += 1
                c = copy.deepcopy(el)
                for sub in list(c.iter())[1:]:
                    sub.attrib.pop('id', None)
                c.set('id', f'{ident}.{k}')
                self.d.by_id[c.get('id')] = c
                new.append(c)
            parent, prev = el.getparent(), el.getprevious()
            indent = (prev.tail if prev is not None else parent.text) or '\n'
            pos = list(parent).index(el)
            for n, c in enumerate(new):
                c.tail = el.tail if n == len(new) - 1 else indent
                parent.insert(pos + n, c)
            parent.remove(el)
            del self.d.by_id[ident]
        for c, (subs, attrs) in zip(new, groups):
            write(c, subs)
            for k, v in attrs.items():
                c.set(k, v)
        return [c.get('id') for c in new]

    def finish(self, touched=(), **data):
        """Print the diff rows (and the joints the edit opened), then write the file unless --dry-run."""
        old = Q.Doc(self.path, self.label)
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, os.path.basename(self.path))
            self.d.tree.write(p, encoding='utf-8')
            new = Q.Doc(p, self.label)
        r = Q.diff(old, new)
        changed = bool(r['added'] or r['removed'] or r['changed'] or any(r['anonymous'].values()))
        self.notes += loosened(old, new, set(touched))
        if changed and not self.dry:
            Q.save(self.d)
        head = f'{self.label}: ' + ('nothing to change' if not changed else 'would change (dry run, nothing written)'
                                    if self.dry else 'changed')
        Q.emit(self.a, {'file': self.label, 'dry_run': self.dry, 'changed': changed, **data, 'notes': self.notes, 'diff': r},
               [head] + (Q.diff_text(r)[1:] if changed else []) + [f'  note: {n}' for n in self.notes])


LINES = ('walls', 'walls-hidden', 'interiors')


def ends(item):
    """The free ends of an item's open lines."""
    return [Point(c) for ln in item.lines if not ln.is_ring for c in (ln.coords[0], ln.coords[-1])]


def loosened(old, new, touched):
    """Notes on the lines an edit did not touch that ended on one it did, and now end on nothing."""
    was = [it.geom for it in old.items if it.id in touched]
    if not was:
        return []
    was, known, out = shapely.union_all(was), {it.id for it in old.items}, []
    for it in new.items:
        if it.layer not in LINES or it.id in touched or it.id not in known or it.id is None:
            continue
        for p in ends(it):
            if was.distance(p) <= MEET:
                far = min((o.geom.distance(p) for o in new.items if o is not it and o.layer in LINES and o.lines),
                          default=math.inf)
                if far > MEET:
                    out.append(f'{it.id} met it at {at_text((p.x, p.y))} and now ends on nothing')
    return out


# ---- path -----------------------------------------------------------------------------------------------------------------------

def meets(doc, item, p):
    """The ids of the other lines with an end or a point at p."""
    return sorted({o.name for o in doc.items if o is not item and o.layer in LINES
                   and any(math.dist(p, q) <= MEET for pts, _ in o.rings for q in pts)})


def cmd_path(a):
    ds = Q.docs(a)
    data, text = [], []
    for ident in a.ids:
        found = [(d, it) for d in ds for it in d.items if it.id == ident]
        if not found:
            raise Q.Wrong(f'no element {ident} in {", ".join(d.label for d in ds)}')
        d, it = found[0]
        if not d.px:
            raise Q.Wrong(f'{d.label} is not in px: its points cannot be edited')
        subs, k = subpaths(it.el), 0
        row = {'id': ident, 'file': d.label, 'element': it.tag, 'layer': it.layer, 'subpaths': []}
        text.append(f'{d.label}: {ident}  <{it.tag}>  {it.layer}  {len(subs)} subpath{"s" if len(subs) > 1 else ""}')
        for n, s in enumerate(subs):
            length = round(s.length, 1)
            text.append(f'  subpath {n}: {"closed" if s.closed else "open"}, {len(s.pts)} points, {length:g} px')
            rows = []
            for i, p in enumerate(s.pts):
                r = {'i': k + i, 'x': p[0], 'y': p[1], 'meets': meets(d, it, p)}
                how = ''
                if i or s.closed:              # the segment that leads here; a closed one's first from its last point
                    q, seg, _ = s.ends_of(i - 1 if i else len(s.segs) - 1)
                    r['by'] = {'L': 'line', 'A': 'arc'}.get(seg[0], 'curve')
                    r['px'] = round(LineString([q, *flat(q, seg, p)]).length, 1)
                    how = f'  {r["by"]}{" r " + Q.fmt(seg[1]) if seg[0] == "A" else ""} {r["px"]:g} px from {k + (i - 1) % len(s.pts)}'
                rows.append(r)
                text.append(f'    {k + i:3}  {at_text(p)}{how}' + (f'  meets {", ".join(r["meets"])}' if r['meets'] else ''))
            row['subpaths'].append({'closed': s.closed, 'length': length, 'points': rows})
            k += len(s.pts)
        data.append(row)
    Q.emit(a, data, text)


def place(subs, i, ident):
    """(subpath number, point number in it) of the point numbered i through the element."""
    n = i
    for k, s in enumerate(subs):
        if 0 <= n < len(s.pts):
            return k, n
        n -= len(s.pts)
    raise Q.Wrong(f'{ident} has no point {i}: its points are 0 to {sum(len(s.pts) for s in subs) - 1} (`svgq path {ident}`)')


# ---- cut ------------------------------------------------------------------------------------------------------------------------

def feature_region(a, path, geom):
    """(what, region): the strip across the door or zone line `a` names; of several, the one nearest the line."""
    R = Q.extension('svgreach')
    kind, want = ('door', a.door) if a.door else ('zone_line', a.exit)
    key, _, nth = want.partition('#')
    key = re.split(r'[:.]', key)[-1]           # door._6t6, exit.zone_line:z6j4
    feats = [(f, g) for f, g in R.features(path, a.features and Q.find(a.features))
             if (f.get('properties') or {}).get('kind') == kind]
    mine = [(n, g) for n, (f, g) in enumerate([t for t in feats if R.fid(t[0]) == key], 1)]
    if nth:
        mine = [t for t in mine if str(t[0]) == nth]
    if not mine:
        near = sorted(feats, key=lambda t: t[1].distance(geom))[:5]
        raise Q.Wrong(f'no {"door" if a.door else "exit zone line"} {want}; nearest to the line: '
                      + (', '.join(R.fid(f) for f, _ in near) or 'none'))
    g = min(mine, key=lambda t: t[1].distance(geom))[1]
    (cx, cy), (ux, uy), w, depth = R.door_axis(g)
    band = max(depth / 2, Q.px_per_yalm(path) if a.band is None else a.band)
    corner = lambda s, t: (cx + ux * s * w / 2 - uy * t * band, cy + uy * s * w / 2 + ux * t * band)
    return (f'{"door" if a.door else "exit"} {key} ({w:.1f} px wide at {at_text((cx, cy))})',
            Polygon([corner(-1, -1), corner(1, -1), corner(1, 1), corner(-1, 1)]))


def point_cut(subs, text, ident):
    """(subpath number, its pieces) of `cut --points I:J`."""
    m = re.fullmatch(r'(\d+):(\d+)', text)
    if not m:
        raise Q.Wrong(f'--points {text}: give two point numbers, I:J (`svgq path {ident}` lists them)')
    (k, i), (kj, j) = (place(subs, int(t), ident) for t in m.groups())
    if k != kj:
        raise Q.Wrong(f'--points {text}: the two points are on different subpaths')
    s = subs[k]
    n = len(s.segs)
    if i == j:                                 # at the point, nothing taken out
        if s.closed:
            return k, [(Sub([*s.pts[i:], *s.pts[:i + 1]], [*s.segs[i:], *s.segs[:i]]), False)]
        if i in (0, n):
            raise Q.Wrong(f'--points {text}: that is the line\'s end, nothing to cut')
        return k, [(s.part(0, i), False), (s.part(i, n), False)]
    if i > j and not s.closed:
        i, j = j, i
    return k, s.split([(i, j)] if i < j else [(0, j), (i, n)] if j else [(i, n)])


def cmd_cut(a):
    e = Edit(a)
    items = [e.item(i) for i in dict.fromkeys(a.ids)]
    if a.points and len(items) > 1:
        raise Q.Wrong('--points cuts one element: its numbers are its own')
    for it in items:
        if Q.FLOOR_LAYER.match(it.layer) or it.layer in ('context', 'water', 'buildings'):
            raise Q.Wrong(f'{it.id} is a filled area on {it.layer}: cut works on lines (walls, ledges, room outlines); '
                          'change an area\'s edge with move --point or set d=')
    what, region = f'points {a.points}', None
    if a.box:
        x0, y0, x1, y1 = a.box
        what, region = f'the box {Q.fmt_box(a.box)}', box(min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1))
    elif not a.points:
        what, region = feature_region(a, e.path, shapely.union_all([it.geom for it in items]))
    made, missed = {}, []
    for it in items:
        subs = subpaths(it.el)
        hit = []                               # [pieces of each subpath, in order]
        if a.points:
            k, pieces = point_cut(subs, a.points, it.id)
            hit = [pieces if n == k else [(s, False)] for n, s in enumerate(subs)]
        else:
            for s in subs:
                spans = s.within(region)
                hit.append(s.split(spans) if spans else [(s, False)])
            if not any(yes for pieces in hit for _, yes in pieces):
                missed.append(it)
                continue
        own, rest, crumbs = [], [], 0          # pieces of the subpaths cut in several; the other subpaths, together
        for pieces in hit:
            kept = [s for s, yes in pieces if a.keep or not yes]
            if len(pieces) > 1:
                crumbs += sum(s.length < CRUMB for s in kept)
                kept = [s for s in kept if s.length >= CRUMB]
            apart = len(kept) > 1 or (a.keep and any(yes for _, yes in pieces))
            (own if apart and (it.layer != 'interiors' or a.keep) else rest).extend(kept)
        if not own and not rest:
            raise Q.Wrong(f'{it.id} lies wholly in {what}: remove it with `svgq rm {it.id}`; nothing changed')
        if crumbs:
            e.notes.append(f'{it.id}: left out {crumbs} leftover{"s" if crumbs > 1 else ""} under {CRUMB:g} px')
        made[it.id] = e.replace(it.el, [([s], {}) for s in own] + ([(rest, {})] if rest else []))
        if own and rest:
            e.notes.append(f'{made[it.id][-1]} holds the rest of {it.id}: {len(rest)} subpath{"s" if len(rest) > 1 else ""} '
                           'not cut in pieces')
    if not made:
        far = min(it.geom.distance(region) for it in missed)
        raise Q.Wrong(f'{", ".join(it.id for it in missed)} does not run through {what}: it is {far:.1f} px away'
                      + (' (--band reaches further from the door)' if a.door or a.exit else '') + '; nothing cut')
    e.notes += [f'{it.id} does not run through {what}: left as it is' for it in missed]
    e.finish(made, cut=what, pieces=made)


# ---- move ------------------------------------------------------------------------------------------------------------------------

def shift(el, dx, dy):
    """Move one shape by dx, dy px, whatever its transform."""
    a, b, c, d, _, _ = matrix(el)
    det = a * d - b * c
    if abs(det) < 1e-12:
        raise Q.Wrong(f'{name_of(el)} has a flat transform: it cannot be moved')
    dx, dy = (d * dx - c * dy) / det, (a * dy - b * dx) / det
    tag = Q.local(el)
    keys = {'line': ('x1', 'y1', 'x2', 'y2'), 'circle': ('cx', 'cy'), 'ellipse': ('cx', 'cy'), 'rect': ('x', 'y'),
            'use': ('x', 'y')}.get(tag)
    if keys:
        for k in keys:
            el.set(k, num(float(el.get(k) or 0) + (dy if 'y' in k else dx)))
        return
    subs = subpaths(el, transformed=True)
    for s in subs:
        s.pts = [(x + dx, y + dy) for x, y in s.pts]
        s.segs = [g if g[0] in 'LA' else (g[0], *(v + (dy if k % 2 else dx) for k, v in enumerate(g[1:]))) for g in s.segs]
    write(el, subs)


def cmd_move(a):
    if bool(a.point) == (a.dx is not None or a.dy is not None):
        raise Q.Wrong('give --point I X Y, or --dx and --dy')
    e = Edit(a)
    if a.point:
        if len(a.ids) > 1:
            raise Q.Wrong('--point moves points of one element')
        it = e.item(a.ids[0])
        subs = subpaths(it.el)
        for i, x, y in a.point:
            if i != int(i):
                raise Q.Wrong(f'--point {Q.fmt(i)}: the point\'s number comes first (`svgq path {it.id}`)')
            k, n = place(subs, int(i), it.id)
            subs[k].pts[n] = (x, y)
        write(it.el, subs)
    else:
        els = [e.el(i) for i in dict.fromkeys(a.ids)]
        shapes = {id(x): x for el in els for x in el.iter() if Q.local(x) in Q.SHAPES}
        for x in shapes.values():
            shift(x, a.dx or 0.0, a.dy or 0.0)
        a.ids = [x.get('id') for x in shapes.values() if x.get('id')]
    e.finish(a.ids)


# ---- straighten --------------------------------------------------------------------------------------------------------------------

def thin(pts, tol):
    """Douglas-Peucker: which of the points to keep ([bool]), the ends always."""
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        if j - i < 2:
            continue
        chord = LineString([pts[i], pts[j]]) if pts[i] != pts[j] else Point(pts[i])
        far, m = max((chord.distance(Point(pts[k])), k) for k in range(i + 1, j))
        if far > tol:
            keep[m] = True
            stack += [(i, m), (m, j)]
    return keep


def straighten(s, tol, fixed):
    """The subpath without the points within tol of the line through the others; `fixed` points stay."""
    n = len(s.pts)
    pins = set(fixed) | {i for k, g in enumerate(s.segs) if g[0] != 'L' for i in (k, (k + 1) % n)}
    if not s.closed:
        pins |= {0, n - 1}
    elif len(pins) < 2:
        a = min(pins, default=max(range(n), key=lambda i: math.dist(s.pts[i], s.line().centroid.coords[0])))
        pins |= {a, max(range(n), key=lambda i: math.dist(s.pts[i], s.pts[a]))}
    pins, keep = sorted(pins), set(pins)
    for a, b in zip(pins, pins[1:] + ([pins[0] + n] if s.closed else [])):
        run = [k % n for k in range(a, b + 1)]
        keep |= {i for i, yes in zip(run, thin([s.pts[i] for i in run], tol)) if yes}
    keep = sorted(keep)
    if s.closed and len(keep) < 3 and all(g[0] == 'L' for g in s.segs):
        return s
    nexts = keep[1:] + ([keep[0] + n] if s.closed else [])
    return Sub([s.pts[i] for i in keep], [s.segs[i] if j == i + 1 else L for i, j in zip(keep, nexts)], s.closed)


def axis(s, off, fixed):
    """Make the nearly upright and level lines exactly so: their points share an x (or y), that of a `fixed` point when one
    is among them, else the middle one on a whole px. A run any point of which would move more than `off` stays."""
    n = len(s.pts)
    for ax in (0, 1):                          # 0: upright lines, equal x; 1: level lines, equal y
        group = list(range(n))

        def root(i):
            while group[i] != i:
                i = group[i]
            return i
        if not s.closed and math.dist(s.pts[0], s.pts[-1]) <= TOUCH:
            group[n - 1] = 0                   # a ring drawn open: its two ends stay together
        for i, g in enumerate(s.segs):
            p, _, q = s.ends_of(i)
            across, along = abs(p[ax] - q[ax]), abs(p[1 - ax] - q[1 - ax])
            if g[0] == 'L' and along and across <= off and math.degrees(math.atan2(across, along)) <= AXIS_DEG:
                group[root((i + 1) % n)] = root(i)
        runs = {}
        for i in range(n):
            runs.setdefault(root(i), []).append(i)
        for run in runs.values():
            vals = [s.pts[i][ax] for i in run]
            held = {s.pts[i][ax] for i in run if i in fixed}
            if len(run) < 2 or max(vals) == min(vals) or len(held) > 1:
                continue
            v = held.pop() if held else float(round((max(vals) + min(vals)) / 2))
            if max(abs(v - t) for t in vals) <= off:
                for i in run:
                    s.pts[i] = (v, s.pts[i][1]) if ax == 0 else (s.pts[i][0], v)
    return s


def cmd_straighten(a):
    e = Edit(a)
    for ident in dict.fromkeys(a.ids):
        it = e.item(ident)
        others = [p for o in e.d.items if o is not it and o.layer in LINES for p in ends(o)]
        joints = lambda s: {i for i, p in enumerate(s.pts) if any(Point(p).distance(q) <= MEET for q in others)}
        subs = []
        for s in subpaths(it.el):
            held = joints(s)
            t = straighten(s, a.tol, held)
            if a.axis:
                t = straighten(axis(t, max(AXIS, a.tol), joints(t)), 0.05, joints(t))
            subs.append(t)
            if held and len(t.pts) < len(s.pts):
                e.notes.append(f'{ident}: kept the points other lines end on: ' + ', '.join(at_text(s.pts[i])
                                                                                           for i in sorted(held)))
        write(it.el, subs)
    e.finish(a.ids)


# ---- join ------------------------------------------------------------------------------------------------------------------------

def crossing(a, p, q, b, gap):
    """Where the line a-p, carried on, meets the line b-q: the corner of two ends p and q within gap of both, or None."""
    ux, uy, vx, vy = p[0] - a[0], p[1] - a[1], q[0] - b[0], q[1] - b[1]
    lu, lv = math.hypot(ux, uy), math.hypot(vx, vy)
    det = ux * vy - uy * vx
    if not lu or not lv or abs(det) < 0.1 * lu * lv:             # nearly parallel
        return None
    t = ((b[0] - a[0]) * vy - (b[1] - a[1]) * vx) / det
    s = ((b[0] - a[0]) * uy - (b[1] - a[1]) * ux) / det
    x = (a[0] + ux * t, a[1] + uy * t)
    ok = t * lu > CRUMB and s * lv > CRUMB and math.dist(x, p) <= gap and math.dist(x, q) <= gap
    return whole(x, end_fits(a, p), end_fits(b, q)) if ok else None


def corner(s, t, gap):
    """The corner of the end of s and the start of t, when both end in straight segments."""
    if s.segs[-1][0] != 'L' or t.segs[0][0] != 'L':
        return None
    return crossing(s.pts[-2], s.pts[-1], t.pts[0], t.pts[1], gap)


def on_line(a, p, b):
    """p is on the straight line from a to b, so it is no corner."""
    return a != b and LineString([a, b]).distance(Point(p)) <= 0.05


def chain(s, t, gap):
    """One subpath: s, then t, through a corner, a shared end, or a straight piece between the two ends."""
    pts, rest, k = list(s.pts), list(t.pts), len(s.pts) - 1
    x = corner(s, t, gap)
    if math.dist(pts[-1], rest[0]) <= TOUCH or x:
        pts[-1] = x or pts[-1]
        out, new = Sub(pts + rest[1:], s.segs + t.segs), [k]
    else:
        out, new = Sub(pts + rest, [*s.segs, L, *t.segs]), [k + 1, k]
    for i in new:
        if 0 < i < len(out.pts) - 1 and out.segs[i - 1] == out.segs[i] == L and on_line(*out.pts[i - 1:i + 2]):
            del out.pts[i], out.segs[i]
    return out


def close(s, gap):
    """The line closed on itself: through the corner of its ends, or a straight piece between them."""
    x = corner(s, s, gap) if len(s.pts) > 3 else None
    if len(s.pts) > 3 and (x or math.dist(s.pts[0], s.pts[-1]) <= TOUCH):
        return Sub([x or s.pts[0], *s.pts[1:-1]], s.segs, True)
    return Sub(s.pts, [*s.segs, L], True)


def cmd_join(a):
    e = Edit(a)
    gap = 2 * Q.px_per_yalm(e.path) if a.gap is None else a.gap
    one, two = e.item(a.id1), e.item(a.id2)
    s1 = subpaths(one.el)
    s2 = s1 if two is one else subpaths(two.el)
    found = []                                 # (distance, subpath, its end, other subpath, its end)
    for i, s in enumerate(s1):
        for j, t in enumerate(s2):
            if s.closed or t.closed or (s is t and len(s.pts) < 3) or (two is one and j < i):
                continue
            for p in ((-1,) if s is t else (-1, 0)):
                for q in ((0,) if s is t else (0, -1)):
                    found.append((math.dist(s.pts[p], t.pts[q]), i, p, j, q))
    if not found:
        raise Q.Wrong(f'{one.id} and {two.id} have no two open ends to join')
    far, i, p, j, q = min(found)
    s, t = s1[i], s2[j]
    if far > gap:
        raise Q.Wrong(f'the nearest ends of {one.id} and {two.id} are {far:.1f} px apart ({at_text(s.pts[p])} and '
                      f'{at_text(t.pts[q])}), over --gap {gap:g}: give a larger --gap to join them; nothing changed')
    if s is t:
        s1[i] = close(s, gap)
    else:
        if p == -1:
            line = chain(s, t if q == 0 else t.reversed(), gap)
        else:
            line = chain(t if q == -1 else t.reversed(), s, gap)
        if len(line.pts) > 3 and math.dist(line.pts[0], line.pts[-1]) <= TOUCH:
            line = close(line, gap)
        s1[i] = line
        if two is one:
            del s1[j]
        else:
            s1 += [u for k, u in enumerate(s2) if k != j]
    write(one.el, s1)
    if two is not one:
        # a second piece whose traced line a retrace changed joins as such (svgtraced: ID@its height), or the new wall
        # under its id would count as joined
        lost = two.id if two.el.get('data-trace-gone') else None
        h = two.el.get('data-h')
        for k, own in (('data-joined', None if lost else two.id),
                       ('data-joined-gone', lost and lost + (f'@{h}' if h else ''))):
            ids = [t for x in (one.el.get(k), own, two.el.get(k)) for t in re.split(r'[\s,]+', x or '') if t]
            if ids:
                one.el.set(k, ' '.join(dict.fromkeys(ids)))
        for k, what in (('layer', 'layer'), ('area_id', 'area')):
            if getattr(one, k) != getattr(two, k):
                e.notes.append(f'{two.id} was on the {what} {getattr(two, k)}; the joined line is on {getattr(one, k)}')
        Q._remove(two.el)
    e.finish({one.id, two.id}, id=one.id, gap_px=round(far, 1))


# ---- snap ------------------------------------------------------------------------------------------------------------------------

class End:
    """One end of an open subpath, and how to move it."""

    def __init__(self, name, sub, last):
        self.name, self.sub, self.last = name, sub, last

    @property
    def p(self):
        return self.sub.pts[-1 if self.last else 0]

    @property
    def before(self):
        """The point before the end, or None when a curve leads to it."""
        s = self.sub
        return (s.pts[-2] if self.last else s.pts[1]) if s.segs[-1 if self.last else 0][0] == 'L' else None

    def heading(self):
        """The unit vector the line runs out of its end in."""
        pts = self.sub.line().coords
        (x0, y0), (x1, y1) = (pts[-2], pts[-1]) if self.last else (pts[1], pts[0])
        d = math.hypot(x1 - x0, y1 - y0) or 1.0
        return (x1 - x0) / d, (y1 - y0) / d

    def to(self, x):
        """Take the end to x: the last segment goes on (or stops) there when x is on its line, else one more leads to x."""
        s, b = self.sub, self.before
        if math.dist(x, self.p) <= (1.0 if b is None else 1e-9):      # a curve's end takes a rounding step
            s.pts[-1 if self.last else 0] = x
            return
        if b is not None:
            d = math.dist(b, self.p) or 1.0
            off = abs((self.p[0] - b[0]) * (x[1] - b[1]) - (self.p[1] - b[1]) * (x[0] - b[0])) / d
            ahead = ((self.p[0] - b[0]) * (x[0] - b[0]) + (self.p[1] - b[1]) * (x[1] - b[1])) / d
            if off <= MEET and ahead > CRUMB:
                s.pts[-1 if self.last else 0] = x
                return
        if self.last:
            s.pts.append(x)
            s.segs.append(L)
        else:
            s.pts.insert(0, x)
            s.segs.insert(0, L)


def snap_rows(subs, gap, near, doors, apply):
    """[{from, to, at, gap, how, meet}] of the near ends; `subs` is [(name, Sub)]. With apply each is moved as it is
    found, so the ones after it see it. how: corner, straight, onto, or why it is not moved: beside, door NAME."""
    rows, done = [], set()
    open_ = [End(n, s, last) for n, s in subs if not s.closed and s.length > gap for last in (False, True)]

    def door(p, q):
        mid = LineString([p, q]) if p != q else Point(p)
        return next((name for name, g in doors if g.distance(mid) <= 1.0), None)

    def free(end):
        p = Point(end.p)
        other = end.sub.pts[0 if end.last else -1]
        return p.distance(Point(other)) > TOUCH and all(s is end.sub or s.line().distance(p) > TOUCH for _, s in subs)

    def add(a, to, q, how, x):
        rows.append({'from': a.name, 'to': to, 'at': list(a.p), 'gap': round(math.dist(a.p, q), 1), 'how': how,
                     'meet': list(x) if x else None})

    loose = [e for e in open_ if free(e)]
    pairs = sorted(((math.dist(a.p, b.p), i, j) for i, a in enumerate(loose) for j, b in enumerate(loose[:i])),
                   key=lambda t: t[0])
    for far, i, j in pairs:
        a, b = loose[i], loose[j]
        if far > gap or i in done or j in done or not (near(a.p) or near(b.p)):
            continue
        done |= {i, j}
        (ax, ay), (bx, by) = a.heading(), b.heading()
        x = crossing(a.before, a.p, b.p, b.before, gap) if a.before and b.before else None
        name = door(a.p, b.p)
        if name or (ax * bx + ay * by > 0.9 and not x):
            add(a, b.name, b.p, f'door {name}' if name else 'beside', None)
            continue
        x0 = x or whole(b.p, *([end_fits(b.before, b.p)] if b.before else []))
        add(a, b.name, b.p, 'corner' if x else 'straight', x0)
        if apply:
            a.to(x0)
            b.to(x0)
    for i, a in enumerate(loose):              # the ends left: onto the nearest line
        if i in done or not near(a.p) or not free(a):
            continue
        p = Point(a.p)
        far, name, to = min(((s.line().distance(p), n, s) for n, s in subs if s is not a.sub),
                            key=lambda t: t[0], default=(math.inf, None, None))
        if far > gap:
            continue
        ln = to.line()
        q = ln.interpolate(ln.project(p)).coords[0]
        hx, hy = a.heading()
        back = min(gap, math.dist(a.before, a.p) - CRUMB) if a.before else 0.0
        ray = LineString([(a.p[0] - hx * max(back, 0.0), a.p[1] - hy * max(back, 0.0)), (a.p[0] + hx * gap, a.p[1] + hy * gap)])
        hit = ray.intersection(ln)
        cs = [c for g in getattr(hit, 'geoms', [hit]) if not g.is_empty for c in g.coords] if a.before else []
        x = min(cs, key=lambda c: math.dist(c, a.p), default=None)
        shut = door(a.p, q)
        if shut or (x is None and far and abs(hx * (q[0] - a.p[0]) + hy * (q[1] - a.p[1])) < 0.26 * far):
            add(a, name, q, f'door {shut}' if shut else 'beside', None)
            continue
        fits = [end_fits(a.before, a.p)] if x else []
        x = x or q
        v = min(to.pts, key=lambda c: math.dist(c, x))
        x = v if math.dist(v, x) <= MEET else whole(x, lambda c: ln.distance(Point(c)) <= BEND, *fits)
        add(a, name, q, 'onto', x)
        if apply:
            a.to(x)
    return rows


def cmd_snap(a):
    a.dry_run = a.dry_run or not a.apply
    e = Edit(a)
    gap = 2 * Q.px_per_yalm(e.path) if a.gap is None else a.gap
    layers = [w for x in (a.layer or ['walls']) for w in x.split(',') if w]
    q = box(min(a.box[0::2]), min(a.box[1::2]), max(a.box[0::2]), max(a.box[1::2])) if a.box else None
    mine = []
    for it in e.d.items:
        if it.layer in layers and it.lines:
            try:
                mine.append((it, subpaths(it.el)))
            except Q.Wrong as err:
                e.notes.append(f'left out: {err}')
    doors = [((n or '?').split('.', 1)[-1], g) for kind, n, g in Q.exit_points(e.path) if kind == 'door']
    before = {id(it): path_data(subs) for it, subs in mine}
    rows = snap_rows([(it.name, s) for it, subs in mine for s in subs], gap,
                     lambda p: q is None or q.covers(Point(p)), doors, True)
    changed = [(it, subs) for it, subs in mine if path_data(subs) != before[id(it)]]
    text = [f'{r["from"]} ends {r["gap"]:g} px from {r["to"]} at {at_text(r["at"])}: '
            + (f'{r["how"]}, meets at {at_text(r["meet"])}' if r['meet'] else f'{r["how"]}, left as it is') for r in rows]
    n = sum(1 for r in rows if r['meet'])
    text.append(f'{len(rows)} near ends within {gap:g} px' + (f' in {Q.fmt_box(a.box)}' if a.box else '')
                + f', {n} to snap' + ('' if a.apply else ' (--apply moves them)' if n else ''))
    if not a.json:
        print('\n'.join(text))
    if a.apply or a.json:
        for it, subs in changed:
            write(it.el, subs)
        e.finish([it.id for it, _ in changed], gap_px=gap, ends=rows)


# ---- split-hidden --------------------------------------------------------------------------------------------------------------------

def level(layer):
    m = re.search(r'L(\d+)$', layer or '')
    return int(m.group(1)) if m else None


def hidden_spans(s, floor):
    """The stretches of the subpath under the floor: not those along its edge, none shorter than SHORT, and no shorter
    gap between them."""
    inner, spans = floor.buffer(-0.01), []
    size = lambda a, b: s.part(a, b).length if b > a else 0.0
    edge = floor.boundary
    for a, b in s.within(inner):
        ln = s.part(a, b).line()
        if ln.length >= SHORT and max(edge.distance(ln.interpolate(t, normalized=True)) for t in (k / 20 for k in range(21))) >= EDGE:
            if spans and size(spans[-1][1], a) < SHORT:
                spans[-1][1] = b
            else:
                spans.append([a, b])
    if spans and not s.closed:                 # no crumbs at the line's ends
        n = len(s.segs)
        if size(0, spans[0][0]) < SHORT:
            spans[0][0] = 0
        if size(spans[-1][1], n) < SHORT:
            spans[-1][1] = n
    return spans


def cmd_split_hidden(a):
    if a.ids and a.box:
        raise Q.Wrong('give the ids, or --box, not both')
    e = Edit(a)
    floors = {}
    for it in e.d.items:
        if Q.FLOOR_LAYER.match(it.layer) and level(it.layer) and not it.area.is_empty:
            floors.setdefault(level(it.layer), []).append(it.area)
    floors = {k: shapely.union_all(g) for k, g in floors.items()}
    only = None
    if a.under:
        only = level(a.under)
        if only not in floors:
            raise Q.Wrong(f'--under {a.under}: no floor drawn on it (upper floors drawn: '
                          + (', '.join(f'L{k}' for k in sorted(floors)) or 'none') + ')')
    if not floors:
        raise Q.Wrong(f'{e.label} has no upper floor (floor-L1, ...): nothing lies under one')
    if a.ids:
        items = [e.item(i) for i in dict.fromkeys(a.ids)]
        wrong = [it.id for it in items if it.layer != 'walls']
        if wrong:
            raise Q.Wrong(f'{", ".join(wrong)}: not on the layer walls; nothing changed')
    else:
        q = box(min(a.box[0::2]), min(a.box[1::2]), max(a.box[0::2]), max(a.box[1::2])) if a.box else None
        items = [it for it in e.d.items if it.layer == 'walls' and it.id and it.lines and (q is None or it.geom.intersects(q))]
    made, unknown = {}, []
    for it in items:
        own = level(it.el.get('data-trace'))
        over = [g for k, g in floors.items() if (only is None or k == only)
                and (own is None or k > own or (a.ids and only is not None))]
        over = shapely.union_all(over) if over else None
        if over is None or not it.geom.intersects(over):
            if a.ids:
                e.notes.append(f'{it.id} does not run under an upper floor' + (f' above L{own}' if own is not None else ''))
            continue
        parts, rest = [], {False: [], True: []}  # pieces of the subpaths cut; the other subpaths, seen and hidden
        for s in subpaths(it.el):
            spans = hidden_spans(s, over)
            if spans and spans != [[0, len(s.segs)]]:
                parts += s.split(spans)
            else:
                rest[bool(spans)].append(s)
        pieces = parts + [(s, yes) for yes in rest for s in rest[yes]]
        under = sum(s.length for s, yes in pieces if yes)
        if not under:
            if a.ids:
                e.notes.append(f'{it.id} runs along the edge of the upper floor, not under it')
            continue
        if own is None and not a.ids:
            unknown.append(it.id)
            e.notes.append(f'{it.id}: {under:.0f} px under an upper floor; drawn by hand, so its level is not known: '
                           f'name it to split it')
            continue
        hide = {False: {}, True: {'data-layer': 'walls-hidden'}}
        groups = [([s], hide[yes]) for s, yes in parts] + [(rest[yes], hide[yes]) for yes in rest if rest[yes]]
        made[it.id] = e.replace(it.el, groups)
    e.finish(made, pieces=made, by_hand=unknown)


# ---- nextid ------------------------------------------------------------------------------------------------------------------------

def used_numbers(path, kind, d=None):
    """The numbers taken for a kind of id in the file, its placed copy and the copies in previous/ (an id a finding names
    is not used again), cut pieces and joined lines included. Walls and ledges share one count: either may become the other."""
    kinds = 'wall|ledge' if kind in ('wall', 'ledge') else re.escape(kind)
    pattern = re.compile(rf'(?:{kinds})-(\d+)(?:\.\d+)*')
    name, base = os.path.basename(path), os.path.dirname(os.path.abspath(path))
    up = os.path.dirname(base) if os.path.basename(base) == 'out' else base
    files = [path, os.path.join(up, name), os.path.join(up, 'previous', name),
             *glob.glob(os.path.join(glob.escape(up), 'previous', '*', name))]
    ds, seen = [d] if d else [], {os.path.abspath(path)} if d else set()
    for f in files:
        if os.path.exists(f) and os.path.abspath(f) not in seen:
            seen.add(os.path.abspath(f))
            ds.append(Q.Doc(f))
    ids = {t for x in ds for el in x.root.iter() if isinstance(el.tag, str)
           for t in (el.get('id') or '', *re.split(r'[\s,]+', el.get('data-joined') or ''))}
    return {int(m.group(1)) for m in map(pattern.fullmatch, ids) if m}


def next_ids(path, kind, n=1, d=None):
    if not re.fullmatch(r'[a-z][a-z0-9-]*', kind):
        raise Q.Wrong(f'nextid {kind}: give a kind of piece: wall, ledge or floor')
    first = max(used_numbers(path, kind, d), default=0) + 1
    return [f'{kind}-{first + k}' for k in range(n)]


def kind_of(d, el):
    """The kind of an element with id="auto", from its layer and class."""
    layer = el.get('data-layer') or d.default_layer(el)
    if d.kind == 'decor':
        return {'landmarks': 'landmark', 'decorations': 'decoration'}.get(layer, layer)
    return 'floor' if Q.FLOOR_LAYER.match(layer) or layer in ('interiors', 'context') else 'wall'


def auto_ids(d, path, els):
    """Give each new element with id="auto" (or "ledge-auto", "wall-auto", "floor-auto") the next free id."""
    given = {}
    for el in els:
        m = re.fullmatch(r'(?:([a-z]+)-)?auto', el.get('id') or '')
        if not m or Q.local(el) == 'g':
            continue
        kind = m.group(1) or kind_of(d, el)
        count = 'wall' if kind == 'ledge' else kind
        if count not in given:
            own = [int(t.group(1)) for x in els for t in [re.fullmatch(
                r'(?:wall|ledge)-(\d+)' if count == 'wall' else rf'{count}-(\d+)', x.get('id') or '')] if t]
            given[count] = max([int(next_ids(path, kind, d=d)[0].rsplit('-', 1)[1]) - 1, *own])
        given[count] += 1
        el.set('id', f'{kind}-{given[count]}')


def cmd_nextid(a):
    path = Edit._readable(a)
    if a.n < 1:
        raise Q.Wrong('-n: give 1 or more')
    ids = next_ids(path, a.kind, a.n)
    Q.emit(a, {'file': Q.show_path(path), 'ids': ids}, ids)


# ---- the command line ------------------------------------------------------------------------------------------------------------

def add_parser(sub, common):
    edit = [common]
    box_ = dict(type=float, nargs=4, metavar=('X0', 'Y0', 'X1', 'Y1'))

    def command(name, text):
        s = sub.add_parser(name, parents=edit, help=text + ' (svgedit.py)')
        if name not in ('path', 'nextid'):
            s.add_argument('--dry-run', action='store_true', help='print what would change, write nothing')
        return s
    s = command('path', 'a line\'s subpaths and numbered points')
    s.add_argument('ids', nargs='+')
    s = command('cut', 'take a part out of lines, or cut them in pieces')
    s.add_argument('ids', nargs='+')
    g = s.add_mutually_exclusive_group(required=True)
    g.add_argument('--box', help='the part in this box', **box_)
    g.add_argument('--door', metavar='FEATURE', help='across this door (_6t6; _6t6#2 the second of that name)')
    g.add_argument('--exit', metavar='ID', help='across this exit\'s zone line (z6u0)')
    g.add_argument('--points', metavar='I:J', help='between two points (`svgq path` numbers them); I:I cuts at one')
    s.add_argument('--keep', action='store_true', help='keep the inner part as a piece of its own')
    s.add_argument('--band', type=float, help='px either side of the door or zone line the cut reaches (default 1 yalm)')
    s.add_argument('--features', help='the features.geojson (default beside the drawing, else beside svgq)')
    s = command('move', 'move points of a line, or whole elements')
    s.add_argument('ids', nargs='+')
    s.add_argument('--point', type=float, nargs=3, action='append', metavar=('I', 'X', 'Y'), help='put point I at X, Y '
                   '(repeatable)')
    s.add_argument('--dx', type=float, help='px east')
    s.add_argument('--dy', type=float, help='px south')
    s = command('straighten', 'drop the points a line does not need')
    s.add_argument('ids', nargs='+')
    s.add_argument('--tol', type=float, default=TOL, help=f'px the line may move ({TOL:g})')
    s.add_argument('--axis', action='store_true', help='also make nearly upright and level segments exactly so')
    s = command('join', 'one line of two')
    s.add_argument('id1')
    s.add_argument('id2')
    s.add_argument('--gap', type=float, help='px: the furthest apart the two ends may be (default 2 yalm)')
    s = command('snap', 'wall ends that nearly meet another wall')
    s.add_argument('--box', help='only ends in this box', **box_)
    s.add_argument('--gap', type=float, help='px: nearer ends nearly meet (default 2 yalm)')
    s.add_argument('--layer', action='append', help='the layers to look at (default walls; comma-separated or repeated)')
    s.add_argument('--apply', action='store_true', help='move the ends so they meet (default: only list them)')
    s = command('split-hidden', 'put the parts of walls under an upper floor on walls-hidden')
    s.add_argument('ids', nargs='*', help='these walls (default every wall, or those in --box)')
    s.add_argument('--box', help='only walls touching this box', **box_)
    s.add_argument('--under', metavar='L1', help='only under this floor (default every upper floor)')
    s = command('nextid', 'the next free id of a kind')
    s.add_argument('kind', help='wall, ledge or floor')
    s.add_argument('-n', type=int, default=1, help='how many (1)')


def run(a):
    for name, v in vars(a).items():            # argparse takes nan and inf for numbers
        stack = [v]
        while stack:
            v = stack.pop()
            if isinstance(v, (list, tuple)):
                stack += v
            elif isinstance(v, float) and not math.isfinite(v):
                raise Q.Wrong(f'--{name.replace("_", "-")}: {v} is not a number of px; nothing changed')
    for name in ('gap', 'tol', 'band'):
        if (getattr(a, name, None) or 0) < 0:
            raise Q.Wrong(f'--{name}: give 0 px or more; nothing changed')
    {'path': cmd_path, 'cut': cmd_cut, 'move': cmd_move, 'straighten': cmd_straighten, 'join': cmd_join, 'snap': cmd_snap,
     'split-hidden': cmd_split_hidden, 'nextid': cmd_nextid}[a.cmd](a)
