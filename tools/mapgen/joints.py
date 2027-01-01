"""Where drawn lines meet (SPEC 40). A line that meets another ends inside it: nothing pokes out on its far side, and no
notch or gap stays between them, whatever the angle, the widths and the kinds of the two.

`plan` works on the lines as they are drawn at last, natural ones after their corners are rounded and they have been
shifted. First it brings the ends that stop a little short of another line, or run a little past it, to that line; then
it puts each end on the middle of the line it meets and gives it a round cap no wider than that line. Two straight lines
that meet at their ends get a proper corner. `faults` looks at a finished map.svg for both faults, on its own.
"""
import math
import re

import numpy as np
import shapely
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import substring

from . import draw as D

SAME = 0.4            # map units (1.6 px): ends this close to one another, or to a line, meet
REACH = 1.6           # map units (6.4 px): an end that points at the side of another line from this near is brought to it
PAST = 1.0            # map units (4 px): an end that comes out this far beyond another line is cut; what goes on for longer is drawn so
SLIT = 0.25           # map units (1 px): so little paper between an end and a line is no opening
CLOSE = 0.6           # map units (2.4 px): any end this near to a line is brought to it; two ends farther apart are an opening
MOUTH = 1.2           # map units: so near to the end of the other line, its side does not count: that is the mouth of a tunnel
DOOR = 6.0            # map units: so wide is an opening whose two sides are short pieces of a line
ALONG = 15.0          # degrees: lines that cross at less than this run along one another, and do not meet there
FACING = 150.0        # degrees: two ends that look at each other across a gap are the two sides of an opening
BLEND = 3.0           # map units: over this length the end of an uneven line moves over to where it meets the other
CORNER = 0.8          # map units: how far a corner piece reaches along each of its two lines


class Line:
    """One drawn line: `key` its place (id of its element, number of the line, number of the part), `pts` its points,
    `stroke` its class among the tokens' strokes, `uneven` the seed of a natural line, `px` a width of its own for that one (`data-width`),
    `taper` its open ends. `plan` sets
    `middle` and `half` (half its width at each point), `cap` at each end ('round', 'square', or '' where it tapers) and
    `corners`: the bends that join it to another straight line."""

    def __init__(self, key, pts, stroke, tokens, uneven=None, taper=(False, False), fixed=False, px=None):
        pts = [tuple(map(float, p[:2])) for p in pts]
        self.key, self.stroke, self.uneven, self.taper, self.fixed, self.px = key, stroke, uneven, taper, fixed, px
        self.pts = [p for i, p in enumerate(pts) if not i or p != pts[i - 1]]
        self.closed = len(self.pts) > 2 and self.pts[0] == self.pts[-1]
        self.wide = tokens['strokes'][stroke]['width_px'] / 2 / tokens['units']['px_per_map_unit']
        self.middle = self.half = None
        self.cap, self.corners, self.moved = ['square', 'square'], [], False

    def end(self, side):
        return self.pts[-side]

    def geom(self):
        """The line as it is now, as a LineString."""
        return LineString(self.pts if self.middle is None else np.r_[self.middle, self.middle[:1]] if self.closed else self.middle)


def thinner(ln, tokens):
    """How much thinner a natural line is drawn: one with a width of its own, and the outline of a tiny hole, a tree trunk say, which
    would else be all ink (W-01)."""
    wb, k = tokens['wobble'], tokens['units']['px_per_map_unit']
    size = np.ptp(np.array(ln.pts), axis=0).max() * k
    usual = (wb['width_min_px'] + wb['width_max_px']) / 2
    return min((ln.px or usual) / usual, wb['tiny_width_px'] / usual if ln.closed and size <= wb['tiny_px'] else 1.0)


def _unit(v):
    return v / max(float(np.hypot(*v)), 1e-9)


def _out(pts, side, back=1.0):
    """The direction in which a line leaves at its end, over its last `back` map units."""
    ln = LineString(pts)
    a = ln.interpolate(ln.length - min(back, ln.length / 2)) if side else ln.interpolate(min(back, ln.length / 2))
    return _unit(np.array(pts[-side][:2], float) - (a.x, a.y))


def _jamb(p, u, others):
    """Whether an end at `p` that leaves in the direction `u` is a side of an opening: another end of `others` [(point,
    direction)] looks at it from ahead."""
    for q, v in others:
        d = np.array(q) - p
        far = float(np.hypot(*d))
        if 0.3 < far <= DOOR and u @ v < math.cos(math.radians(120)) and d @ u > far * math.cos(math.radians(40)):
            return True
    return False


def _points(g):
    """The points where two lines cross. Where they run together they do not."""
    return [p for p in shapely.get_parts(g) if p.geom_type == 'Point']


def _way(line, at):
    """The direction of a LineString around its point `at`."""
    m = line.project(at)
    return _unit(np.subtract(line.interpolate(m + 0.2).coords[0], line.interpolate(max(m - 0.2, 0)).coords[0]))


def _cross(ends):
    """Where the first two of `ends` [(point, direction)] that do not run the same way cross, near all of them; None if nowhere."""
    for i, (p, u) in enumerate(ends):
        for q, v in ends[i + 1:]:
            turn = u[0] * v[1] - u[1] * v[0]
            if abs(turn) > math.sin(math.radians(ALONG)):
                d = np.subtract(q, p)
                at = np.array(p) + u * (d[0] * v[1] - d[1] * v[0]) / turn
                if all(math.dist(at, r) < 2 * SAME for r, _ in ends):
                    return float(at[0]), float(at[1])
    return None


def _put(line, side, p, add=False):
    """Moves an end of a line to `p`, or adds that point to it."""
    p, pts = (float(p[0]), float(p[1])), line.pts[::-1] if side else line.pts[:]
    rest = pts if add else pts[1:]
    while len(rest) > 1 and math.dist(rest[0], p) < 0.02:
        rest = rest[1:]
    line.pts = ([p] + rest)[::-1] if side else [p] + rest
    line.moved = True


def _cut(line, side, at):
    """Cuts a line off at the distance `at` from one of its ends."""
    ln = LineString(line.pts)
    ln = substring(ln, 0, ln.length - at) if side else substring(ln, at, ln.length)
    line.pts, line.moved = [tuple(c[:2]) for c in ln.coords], True


def _ahead(line, side, other, far, back=True):
    """Where the end of a line, going on along its last stretch (or `back`), crosses `other` within `far`; None if nowhere."""
    p, u = np.array(line.end(side)), _out(line.pts, side, 0.5)
    ray = LineString([p - u * min(far, LineString(line.pts).length / 2) * back, p + u * far])
    hits = _points(ray.intersection(other)) if ray.intersects(other) else []
    hits = [h for h in hits if abs(_way(other, h) @ u) < math.cos(math.radians(ALONG))]
    return min(((h.x, h.y) for h in hits), key=lambda h: math.dist(h, p), default=None)


def plan(lines, tokens):
    """Sets how each of `lines` ([Line]) is drawn, so that all ends meet what they meet. Returns {key: Line}."""
    lines = [ln for ln in lines if len(ln.pts) > 1]
    tree = shapely.STRtree([LineString(ln.pts) for ln in lines])
    near = {}
    for n, ln in enumerate(lines):
        if not ln.closed and not ln.fixed:
            for side in (0, 1):
                if not ln.taper[side]:
                    near[n, side] = [int(j) for j in tree.query(Point(ln.end(side)), 'dwithin', 2 * REACH) if j != n]
    ends_at = [(np.array(ln.end(s)), _out(ln.pts, s)) for ln in lines if not ln.closed for s in (0, 1)]
    end_tree = shapely.STRtree([Point(p) for p, _ in ends_at])
    meets = {}                                    # (line, side): the number of the line whose length it ends on
    for (n, side), others in near.items():        # 1. short of a line, or past it
        line, p = lines[n], Point(lines[n].end(side))
        ends = [(p.distance(Point(lines[j].end(s))), j, s) for j in others if not lines[j].closed for s in (0, 1)]
        ends += [(p.distance(Point(line.end(1 - side))), n, 1 - side)] if LineString(line.pts).length > 3 * REACH else []
        if any(d <= SAME for d, _, _ in ends):
            continue
        whole, best = LineString(line.pts), None
        tail = substring(whole, max(whole.length - PAST, whole.length / 2), whole.length) if side else substring(whole, 0, min(PAST, whole.length / 2))
        on = [j for j in others if p.distance(lines[j].geom()) <= SAME / 2]
        for j in others if not on else ():
            g = lines[j].geom()
            for h in _points(tail.intersection(g)) if tail.intersects(g) else ():
                if abs(_way(g, h) @ _way(tail, h)) > math.cos(math.radians(ALONG)):
                    continue
                at = whole.project(h)
                at = whole.length - at if side else at
                best = max(best or (0, j), (at, j))
        if best and best[0] > SAME and _jamb(np.array(line.end(side)), _out(line.pts, side), [ends_at[i] for i in end_tree.query(p, 'dwithin', DOOR)]):
            continue
        if best and best[0] > 0.02:
            _cut(line, side, best[0])
            meets[n, side] = best[1]
            continue
        d, j = min(((p.distance(lines[j].geom()), j) for j in others), default=(9, None))
        de, je, se = min(ends, default=(9, None, None))
        if min(d, de) > REACH:
            continue
        if de <= CLOSE and de <= d + 0.05:        # two ends that nearly touch
            turn = float(np.degrees(np.arccos(np.clip(_out(line.pts, side) @ _out(lines[je].pts, se), -1, 1))))
            if turn < FACING:
                _put(line, side, lines[je].end(se), add=True)
            continue
        toward = lines[j].geom().interpolate(lines[j].geom().project(p)).coords[0] if j is not None else p.coords[0]
        slit = d < line.wide + lines[j].wide + SLIT and _unit(np.subtract(toward, line.end(side))) @ _out(line.pts, side) > 0.25 \
            and (lines[j].closed or min(math.dist(toward, lines[j].end(s)) for s in (0, 1)) > MOUTH) if j is not None else False
        if d <= CLOSE or slit:
            hit = _ahead(line, side, lines[j].geom(), REACH)
            q = lines[j].geom().interpolate(lines[j].geom().project(p))
            if d > SAME or hit:
                last = math.dist(*(line.pts[-1:-3:-1] if side else line.pts[:2]))
                _put(line, side, hit or (q.x, q.y), add=not hit and last < 6 * d)
            meets[n, side] = j
            continue
        hits = [(math.dist(h, line.end(side)), h, j) for j in others for h in [_ahead(line, side, lines[j].geom(), REACH, back=False)] if h]
        if hits:                                  # it points at the side of another line
            _, hit, j = min(hits)
            if lines[j].closed or min(math.dist(hit, lines[j].end(s)) for s in (0, 1)) > MOUTH:
                _put(line, side, hit)
                meets[n, side] = j
    spots = []                                    # 2. ends that meet: [their common point, [(line, side)]]
    for n, side in near:
        if (n, side) in meets:
            continue
        p = lines[n].end(side)
        spot = next((s for s in spots if math.dist(s[0], p) <= SAME), None)
        spot[1].append((n, side)) if spot else spots.append([p, [(n, side)]])
    for p, group in spots:
        on = [j for j in {j for n, s in group for j in near[n, s]} - {n for n, _ in group}
              if LineString(lines[j].pts).distance(Point(p)) <= SAME]
        if on:                                    # on the length of another: each of them ends there
            meets.update({e: on[0] for e in group})
    joined = [(p, g) for p, g in spots if len(g) > 1 and g[0] not in meets]
    spots_at = {}
    for p, group in joined:                       # where the straight ones cross, or at the end of the only one
        ends = [(n, s) for n, s in group if lines[n].uneven is None]
        p = spots_at[id(group)] = _cross([(lines[n].end(s), _out(lines[n].pts, s, 0.5)) for n, s in ends]) or (lines[ends[0][0]].end(ends[0][1]) if ends else p)
        for n, s in ends:
            off = np.subtract(p, lines[n].end(s))
            if math.hypot(*off) > 0.01 and (abs(off @ _out(lines[n].pts, s, 0.5)) > 0.99 * math.hypot(*off) or math.hypot(*off) < 0.1):
                _put(lines[n], s, p)              # along its own way only: a straight line keeps its direction
    for ln in lines:
        if ln.uneven is not None:
            ln.middle, ln.half = D.wobble_line(ln.pts, tokens, ln.uneven, thinner(ln, tokens), closed=ln.closed, taper=ln.taper)
        if ln.middle is None:
            ln.uneven = None
    for p, group in joined:
        p = spots_at[id(group)]
        ways = [_out(lines[n].pts, s, 0.3) for n, s in group]
        if min(float(a @ ways[0]) for a in ways) > 0.95:
            continue                              # they run along one another, a room's line along a wall at a door
        half = max(lines[n].wide if lines[n].uneven is None else lines[n].half[-s] for n, s in group)
        for n, s in group:                        # as wide as one another there, so that their round ends are one
            lines[n].cap[s] = 'round'
            if lines[n].uneven is not None:
                _move(lines[n], s, p, half)
        straight = [(n, s) for n, s in group if lines[n].uneven is None]
        for i, (a, sa) in enumerate(straight):    # and a corner like the bend of one line
            for b, sb in straight[i + 1:]:
                if lines[a].stroke == lines[b].stroke and math.dist(lines[a].end(sa), p) < 0.02 > math.dist(lines[b].end(sb), p) and min(math.dist(*(lines[n].pts[-1:-3:-1] if s else lines[n].pts[:2])) for n, s in ((a, sa), (b, sb))) > CORNER:
                    ua, ub = _out(lines[a].pts, sa, CORNER), _out(lines[b].pts, sb, CORNER)
                    lines[a].corners.append([tuple(np.array(p) - ua * CORNER), p, tuple(np.array(p) - ub * CORNER)])
    for _ in range(2):                            # 3. ends on another line; twice, as that one's end may move as well
        for (n, side), j in meets.items():
            _land(lines[n], side, lines[j])
    return {ln.key: ln for ln in lines}


def _move(line, side, p, half=None):
    """Moves the end of a finished line to `p`: an uneven one bends over to it, and to the width `half` there; a straight
    one gets a new end."""
    if line.uneven is None:
        if math.dist(line.end(side), p) > 0.01:
            _put(line, side, p)
        return
    m = line.middle[::-1] if side else line.middle
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(m, axis=0).T))]
    share = np.clip(1 - s / min(BLEND, s[-1] / 2), 0, 1)
    share = share * share * (3 - 2 * share)
    m = m + share[:, None] * (np.array(p, float) - m[0])
    if half:
        h = line.half[::-1] if side else line.half
        h = h + share * (half - h[0])
        line.half = h[::-1] if side else h
    line.middle = m[::-1] if side else m


def _land(line, side, other):
    """Ends a line inside `other`: on its middle, or as far before that as it is wider, so that its round end stays in."""
    g = other.geom()
    now = line.middle[-side] if line.uneven is not None else line.end(side)
    hit = _ahead(line, side, g, REACH) if line.uneven is None else None
    if hit is None:
        q = g.interpolate(g.project(Point(now)))
        if line.uneven is None and math.dist(now, (q.x, q.y)) < other.wide + line.wide:
            if math.dist(now, (q.x, q.y)) < 0.15:
                line.cap[side] = 'round'
            return                                # at a bend, or along the other one: moved over, it would lean
        hit = q.x, q.y
    mine = line.half[-side] if line.uneven is not None else line.wide
    theirs = other.half[np.argmin(np.hypot(*(other.middle - hit).T))] if other.uneven is not None else other.wide
    if mine > theirs:
        at = g.project(Point(hit))
        a, b = g.interpolate(max(at - 0.3, 0)), g.interpolate(min(at + 0.3, g.length))
        across = _unit(np.array([a.y - b.y, b.x - a.x]))
        back = -_out(line.pts, side, 1.0)         # to the side the line comes from
        hit = tuple(np.array(hit) + back * (mine - theirs) / max(abs(float(across @ back)), 0.5))        # along its own way
    line.cap[side] = 'round'
    _move(line, side, hit)


# --- the check of a finished map ------------------------------------------------------------------

INK = 'wall', 'wall_built', 'building', 'room'      # the classes of the lines that `faults` looks at
TURNED = 168.0       # degrees: so far the outline of a line turns at its end
SEEN = 0.08           # map units (0.3 px): what is smaller than this is no fault


def _bands(ring):
    """The ends of a line drawn as a filled outline: [(its end, the direction it leaves in, half its width)]. An end is where
    the outline turns back (`TURNED`) within the width of a line. None where it ends in a point."""
    pts = np.array(ring[:-1] if tuple(ring[0]) == tuple(ring[-1]) else ring, float)
    pts = pts[np.hypot(*(pts - np.roll(pts, 1, 0)).T) > 1e-6]
    if len(pts) < 4:
        return []
    if Polygon(pts).exterior.is_ccw is False:
        pts = pts[::-1]
    step = np.roll(pts, -1, 0) - pts
    long, way = np.hypot(*step.T), np.arctan2(step[:, 1], step[:, 0])
    turn = (np.diff(np.r_[way[-1], way]) + math.pi) % (2 * math.pi) - math.pi
    out, n, i = [], len(pts), 0
    best = []
    for i in range(n):                            # from corner i on, over at most 1.6 map units
        total, far, j = turn[i], 0.0, i
        while total < math.radians(TURNED) and far + long[j % n] < 1.6 and j < i + n - 1:
            far += long[j % n]
            j += 1
            total += turn[j % n]
        if total >= math.radians(TURNED):
            best.append((far, i, j))
    for far, i, j in sorted(best):
        if all((i - a) % n > 12 and (a - i) % n > 12 for _, a, _ in out):
            out.append((far, i, j))
    ends = []
    for far, i, j in out:
        a, b = pts[i], pts[j % n]
        half = math.dist(a, b) / 2
        if half < 0.2:
            continue                              # tapered, a short wall to half its width
        u = _unit(np.array([(b - a)[1], -(b - a)[0]]))
        ends.append(((a + b) / 2, u, half))
    return ends


def faults(svg):
    """What is wrong where the lines of a finished map.svg (its path or root) meet, from its ink alone: [(kind, x, y, the
    line's id, how much)] in map units. 'poke': the end of a line comes out on the far side of another. 'gap': an end stops
    short of another line, by less than REACH, and is no side of an opening. 'notch': where an end
    meets another line, ink is missing that a round end would have (the share of it)."""
    from lxml import etree
    from . import svgread as SR
    root = etree.parse(str(svg)).getroot() if not hasattr(svg, 'iter') else svg
    css = ''.join(el.text or '' for el in root.iter('{*}style'))
    style = {m[1]: dict(p.split(':', 1) for p in m[2].split(';') if ':' in p) for m in re.finditer(r'\.rm-m-(\w+)\{([^}]*)\}', css)}
    lines, bits = [], []                          # [id, ink, its ends, looked at]; the small pieces that belong to a line
    for top in root.iter():
        gid = top.get('id') or ''
        if gid not in ('walls', 'steps', 'buildings', 'decorations'):
            continue
        for el in top.iter():
            if not isinstance(el.tag, str) or etree.QName(el).localname not in SR.SHAPES or any(a.get('transform') for a in (el, *el.iterancestors())):
                continue
            up = [a.get('id') or '' for a in (el, *el.iterancestors())]
            if any(a.startswith(('decorations.gen.stencils', 'defs')) or a.endswith(('.art', '.vec')) for a in up):       # .vec: vectors.py
                continue
            classes = (el.get('class') or '').split()
            own = next((a for a in up if a), '')
            kind = next((c[5:] for c in classes if c[5:] in INK or c == 'rm-m-room_below' or c == 'rm-m-detail' and 'walls.gen.interiors' in up), None)
            if kind:
                w = float(style[kind]['stroke-width'])
                cap = dict(p.split(':', 1) for p in (el.get('style') or '').split(';') if ':' in p).get('stroke-linecap', style[kind]['stroke-linecap'])
                for ln in SR.lines_of(SR.element_rings(el)):
                    if ln.length < 1e-6:
                        continue
                    ink = ln.buffer(w / 2, cap_style={'butt': 'flat'}.get(cap, cap), join_style='round' if style[kind]['stroke-linejoin'] == 'round' else 'mitre', mitre_limit=4)
                    ends = [] if ln.is_closed else [(np.array(ln.coords[-s]), _out(ln.coords, s, 0.4), w / 2) for s in (0, 1)]
                    if '.joint' in own or 'stroke-linecap:butt' in (el.get('style') or '') and len(ln.coords) == 3 and ln.length <= 2 * CORNER + 0.01:
                        bits.append(ink)
                    else:
                        lines.append([own, ink, ends, kind != 'room_below' and 'walls.gen.hidden' not in up, cap == 'flat'])
            elif 'rm-f-ink' in classes and (own.startswith(('deco.', 'wall', 'ledge', 'cliff')) or 'walls.gen' in up or '.joint' in own):
                shapes = []
                for r in (pts for pts, _ in SR.element_rings(el) if len(pts) > 3):
                    p = shapely.make_valid(Polygon(r))
                    if shapes and shapes[-1][0].contains(p) and not _bands(r):       # a closed line: its inner side
                        shapes[-1] = shapes[-1][0].difference(p), []
                    else:
                        shapes.append((p, _bands(r)))
                for p, ends in shapes:
                    if p.area < 3.0 and p.length < 14 and len(ends) < 2:
                        bits.append(p)
                    else:
                        lines.append([own, p, ends, True, False])
    tips = []
    if bits:                                      # caps and corners count to the lines they lie on; a tip ends its line in the open
        tree = shapely.STRtree(bits)
        for ln in lines:
            keep = []
            for p, u, h in ln[2]:
                mine = [bits[i] for i in tree.query(Point(p), 'dwithin', 0.03)]
                ahead = max((float(np.max((np.array(b.exterior.coords if b.geom_type == 'Polygon' else b.convex_hull.exterior.coords) - p) @ u)) for b in mine), default=0)
                if ahead > 2.5 * h:
                    tips.append((p, u))
                    continue
                keep.append((p, u, h))
                ln[1] = shapely.union_all([ln[1], *mine])
            ln[2] = keep
    lines = [ln for ln in lines if ln[3]]         # dashed ones hide under something, nothing has to reach them
    inks = [ln[1] for ln in lines]
    tree, out = shapely.STRtree(inks), []
    all_ends = [(p, u, n) for n, ln in enumerate(lines) for p, u, _ in ln[2]] + [(p, u, -1) for p, u in tips]
    end_tree = shapely.STRtree([Point(p) for p, _, _ in all_ends])
    for n, (own, ink, ends, _, _) in enumerate(lines):
        for p, u, h in ends:
            at = Point(p)
            spot = at.buffer(2 * REACH)
            others = [int(j) for j in tree.query(spot, 'intersects') if j != n]
            near = shapely.union_all([inks[j].intersection(spot) for j in others]) if others else Point()
            if near.is_empty or not others:
                continue
            mine = ink.intersection(spot)
            d = mine.intersection(at.buffer(1.5 * h + 0.1)).distance(near)
            if d > 0.02:                          # touches nothing
                ends = [all_ends[i] for i in end_tree.query(at, 'dwithin', 2 * REACH) if all_ends[i][2] != n]
                hit = near.intersection(LineString([p, p + u * REACH]))
                aims = not hit.is_empty and all(hit.distance(Point(q)) > MOUTH for q, _, _ in ends)
                facing = any(math.degrees(math.acos(np.clip(float(v @ u), -1, 1))) > FACING and math.dist(q, p) < REACH for q, v, _ in ends)
                beside = Point(shapely.shortest_line(at, near).coords[1])
                if aims and d < REACH - 2.5 * h or d < SLIT and not facing and all(beside.distance(Point(q)) > MOUTH for q, _, _ in ends):
                    out.append(('gap', float(p[0]), float(p[1]), own, round(d, 3)))
                continue
            jamb = _jamb(p, u, [all_ends[i][:2] for i in end_tree.query(at, 'dwithin', DOOR)])
            rest = [] if jamb else [g for g in shapely.get_parts(mine.difference(near.buffer(0.005))) if g.area > 0.004]
            for g in rest:                        # what is left of the end beyond the others
                if len(rest) > 1 and g.distance(at) < 2 * h + 0.1 and g.area < REACH * 2 * h and not g.intersects(spot.exterior):
                    if (np.array(g.centroid.coords[0]) - p) @ u < 0 and g.distance(at) > 0.01:
                        continue                  # behind the end: the two run side by side there
                    far = shapely.hausdorff_distance(g, near.intersection(g.buffer(0.05)))
                    if SEEN < far < PAST + h and g.buffer(-0.03).area > 0.002:
                        out.append(('poke', float(g.centroid.x), float(g.centroid.y), own, round(far, 3)))
            strip = LineString([p - u * 3 * h, p - u * 0.2 * h]).buffer(0.5 * h, cap_style='flat')
            front = LineString([p + u * 0.15 * h, p + u * h]).buffer(h, cap_style='flat')
            if near.intersection(strip).area > 0.8 * strip.area or near.intersection(front).area < 0.05 * front.area or not near.intersects(LineString([p - u * h, p + u * (h + 0.1)])):
                continue                          # it runs along another line, or ends in the open beyond one: a room's along a wall at a door
            disc = at.buffer(0.95 * h)
            miss = disc.difference(shapely.union_all([mine, near])).area / disc.area
            if miss > 0.08:                       # below that, only the corners of the two outlines
                out.append(('notch', float(p[0]), float(p[1]), own, round(miss, 3)))
    return out


def main():
    import sys
    for path in sys.argv[1:]:
        found = faults(path)
        print(path, {k: sum(f[0] == k for f in found) for k in ('poke', 'gap', 'notch')})
        for kind, x, y, own, much in found:
            print(f'  {kind} at {x * 4:.0f},{y * 4:.0f} px: {own} ({f'{much:.0%}' if kind == 'notch' else f'{much * 4:.1f} px'})')


if __name__ == '__main__':
    main()
