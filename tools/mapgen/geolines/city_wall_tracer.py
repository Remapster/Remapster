"""city-wall-tracer: built walls, from exact meetings of floor and wall in the textured geometry.

A line is where a floor-ish triangle meets a wall-ish one (detect.meetings), kept where a wall stands WALL_UP over the
floor or the floor ends over a drop (a ledge), or where the floor's rim runs out over nothing (detect.open_edges, but
not where a terrain block just stops, detect.block_edges); with floor FLOOR_DEPTH in on one side, not deeper than
Tracing.city_deepest_line_yalm under the top surface (under the cut), or with that floor in the open (a cliff over its
own foot): deeper lines are hidden under the floor above, and a bank's foot on the bed of a lake or the sea
(shore.sunk). The kept meetings are chained (clean.chain), straightened (clean.collinear), columns flattened
(clean.columns), and lines too small to be walls dropped (sized).

It keeps straight walls straight and corners sharp. On natural ground (a bank, a cliff, roots) its meetings come and
go, and ray_tracer.py draws those walls instead; walls.layer_lines puts the two together.
"""
import dataclasses
import logging
import time

import numpy as np
import shapely

from . import clean as C, detect as D, shore
from .settings import Tracing

log = logging.getLogger('mapgen')

# Keep or drop, from the geometry alone.
WALL_UP = 1.5         # yalm: a wall must stand this high over the floor it meets (stairs, kerbs, planters are lower)
WALL_DOWN = 1.5       # yalm: a drop off a floor's edge this deep is a ledge or cliff; a step is not
FLOOR_DEPTH = 1.5     # yalm: a line must have floor this far in on one side (a wall top or rail top has not)
FACE_PROBE = 1.0      # yalm off a line, away from its side-by-side partner, where the face test looks for floor
FLOOR_BAND = 0.5      # yalm: ... at the line's height, give or take this
SPUR = 1.0            # yalm: a dangling stub this short at a junction is a corner's tail or a bump's side
# The four length limits; Tracing.city_shortest_line_yalm scales them together (its default is MIN_ALONE).
MIN_LENGTH = 2.0      # yalm: shorter lines are posts, door jambs, furniture feet
MIN_STUB = 3.0        # yalm: a line with one end on another line and one free: shorter is a jamb, a bench, a tick
MIN_ALONE = 4.0       # yalm: a line touching no other: shorter is a crate side, a cart, a bench
MIN_LOOP = 8.0        # yalm round: smaller closed lines are wells, posts, crates, planters
TOUCH = 1.0           # px: an end this close to another line touches it
NATURAL = 0.5         # share of a line along leaning faces that makes it a natural line
LEAN_NEAR = 4.0       # px: evidence further from a point of a line says nothing about it ...
VARY_NEAR = 10.0      # px: ... but the faces this near it (about 3 yalm) say whether its ground varies (detect.VARIED)
NATURAL_SCALE = 2.0   # a natural line alone or with one free end must be this many times as long as a built one


def sized(lines, ppy, natural=None, scale=1.0):
    """Drop lines too small to be walls, by length and by how they touch other lines. With `natural` (a flag per
    line: it runs along leaning ground), returns (lines, flags), and a natural line must be NATURAL_SCALE times as
    long when it touches one line or none (a tuft, a boulder's foot, a bump in the ground). scale: of the length limits
    (Tracing.city_scale), one for all or one per line."""
    if natural is not None and not lines:
        return lines, []
    if not lines:
        return lines
    geoms = [shapely.LineString(ln.ring()[:, :2]) for ln in lines]
    tree = shapely.STRtree(geoms)
    scale = np.broadcast_to(scale, len(lines))
    out, flags = [], []
    for i, ln in enumerate(lines):
        L = ln.length() / ppy
        if ln.closed:
            if L >= MIN_LOOP * scale[i]:
                out.append(ln)
                flags.append(natural[i] if natural is not None else False)
            continue
        if L < MIN_LENGTH * scale[i]:
            continue
        touch = 0
        for e in (ln.pts[0, :2], ln.pts[-1, :2]):
            near = tree.query(shapely.Point(e), predicate='dwithin', distance=TOUCH)
            touch += any(j != i for j in near)
        k = NATURAL_SCALE if natural is not None and natural[i] and touch < 2 else 1.0
        if L >= (MIN_ALONE, MIN_STUB, MIN_LENGTH)[touch] * k * scale[i]:
            out.append(ln)
            flags.append(natural[i] if natural is not None else False)
    return (out, flags) if natural is not None else out


def buried(layer, frame, solids, pts, want):
    """Mask: the points (x, n, h) lie deeper than Tracing.city_deepest_line_yalm under the layer's top surface there."""
    return pts[:, 2] < solids.top(pts[:, :2], D.cut_at(layer, frame, pts)) - want.city_deepest_line_yalm


def _faces(layer):
    """(floor, wall) masks of the layer's triangles: what this tracer looks at."""
    solid = ~layer.alpha & ~layer.scenery
    floor, wall = D.classify(layer.tri)
    return floor & solid, wall & solid


def floors(layer):
    """The floor's Surfaces, as lines returns them."""
    return D.Surfaces(layer.tri, _faces(layer)[0])


@dataclasses.dataclass
class Built:
    """What a layer's triangles alone say, before its cut, water, settings and frame: the slow part of `lines`. The
    layers of a map often have the same triangles and differ in the cut."""
    m0: np.ndarray        # (M, 3) the meetings of floor and wall
    m1: np.ndarray
    lean: np.ndarray      # (M,) slope of the wall's face, degrees
    up: np.ndarray        # (M,) a wall stands WALL_UP over it
    down: np.ndarray      # (M,) ... or, if not, the floor ends over a drop
    m_floor: np.ndarray   # (M,) one of the two, and it has floor FLOOR_DEPTH in on a side
    e0: np.ndarray        # (E, 3) the open edges with no wall over them
    e1: np.ndarray
    block: np.ndarray     # (E,) only a terrain block's end
    e_floor: np.ndarray   # (E,) none, and it has floor FLOOR_DEPTH in on a side


def _solids(layer):
    return D.Surfaces(layer.tri, ~layer.alpha & (D.normals(layer.tri)[1] > 1e-6))


def built(layer):
    """The Built of a layer: of its `tri`, `alpha` and `scenery`."""
    floor, wall = _faces(layer)
    m = D.meetings(layer.tri, floor, wall)
    walls, floors, solids = D.Walls(layer.tri, wall), D.Surfaces(layer.tri, floor), _solids(layer)

    def some(mask, ask, *arrays):
        """`mask`, where `ask` says yes too: it is asked only there."""
        out = mask.copy()
        out[mask] = ask(*(a[mask] for a in arrays))
        return out
    mid = (m.p0 + m.p1) / 2
    up = D.standing(walls, mid[:, :2], mid[:, 2], WALL_UP)
    down = some(~up, lambda p, q: D.ledge(floors, p, q, WALL_DOWN, WALL_UP), m.p0, m.p1)
    m_floor = some(up | down, lambda p, q: D.floored(floors, p, q, FLOOR_DEPTH, FLOOR_BAND), m.p0, m.p1)
    e0, e1 = D.open_edges(layer.tri, floor, solids, WALL_DOWN, WALL_UP)
    e_mid = (e0 + e1) / 2
    seen = ~D.standing(walls, e_mid[:, :2], e_mid[:, 2], WALL_UP)       # a rim running on under a wall is not seen
    e0, e1 = e0[seen], e1[seen]
    block = D.block_edges(e0, e1, solids, walls)
    e_floor = some(~block, lambda p, q: D.floored(floors, p, q, FLOOR_DEPTH, FLOOR_BAND), e0, e1)
    n, _ = D.normals(layer.tri[m.wall])
    lean = np.degrees(np.arccos(np.clip(np.abs(n[:, 2]), 0, 1)))
    return Built(m.p0, m.p1, lean, up, down, m_floor, e0, e1, block, e_floor)


def lines(layer, frame, want=Tracing(), have=None):
    """(lines, stats, floors, solids, natural, lean) of one layer: the tracer's lines before the clean-up
    rounds, the detect.Surfaces of its floor and of all its surfaces, whether each line is natural, and the Lean of
    its meetings. want: the layer's settings (Tracing.city are those that count here). have: its Built, when known."""
    st = {}
    t0 = time.time()

    def lap(name):
        st.setdefault('t', {})[name] = round(time.time() - t0, 1)
        log.info('  %s %s: %.1f s', layer.name, name, time.time() - t0)
    g = have or built(layer)
    lap('built')
    floors_, solids = floors(layer), _solids(layer)
    m_cut = D.below_cut(layer, frame, g.m0) & D.below_cut(layer, frame, g.m1)
    e_cut = D.below_cut(layer, frame, g.e0) & D.below_cut(layer, frame, g.e1)
    st['meetings'], st['under_cut'] = len(g.m0), int(m_cut.sum())
    st['standing'], st['ledge'] = int((m_cut & g.up).sum()), int((m_cut & g.down).sum())
    st['tall'] = st['standing'] + st['ledge']
    st['block_edges'], st['open_edges'] = int((e_cut & g.block).sum()), int((e_cut & ~g.block).sum())
    m, e = m_cut & g.m_floor, e_cut & g.e_floor
    p0, p1 = np.vstack([g.m0[m], g.e0[e]]), np.vstack([g.m1[m], g.e1[e]])
    lean = np.r_[g.lean[m], np.full(int(e.sum()), 90.0)]     # face slope
    st['bounds_floor'] = len(p0)
    mid = (p0 + p1) / 2
    ok = ~buried(layer, frame, solids, mid, want)
    # a cliff that leans over its own foot covers the line at the foot, but not the ground the line bounds
    for q in D._sides(p0, p1, FLOOR_DEPTH)[1]:
        k = np.flatnonzero(~ok)
        side = np.c_[q[k], mid[k, 2]]
        ok[k] = floors_.near(q[k], mid[k, 2], FLOOR_BAND, FLOOR_BAND) & ~buried(layer, frame, solids, side, want)
    p0, p1, lean = p0[ok], p1[ok], lean[ok]
    st['not_buried'] = int(ok.sum())
    lap('tests')
    ppy = frame['s'] * 4          # px per yalm on the 2048 frame
    a = np.c_[D.to_px(frame, p0), p0[:, 2]]
    b = np.c_[D.to_px(frame, p1), p1[:, 2]]
    inside = np.all((a[:, :2] >= 0) & (a[:, :2] <= 2048) & (b[:, :2] >= 0) & (b[:, :2] <= 2048), axis=1)
    a, b, lean = a[inside], b[inside], lean[inside]     # scenery past the map's frame
    dry = ~shore.sunk(layer, (a + b) / 2) | (lean >= D.PLUMB_DEG)     # a quay's upright wall stands in the water
    a, b, lean = a[dry], b[dry], lean[dry]
    lines = C.chain(a, b, ppy, SPUR * ppy)
    st['chained'] = len(lines)
    lap('chain')
    lines = C.collinear(lines)

    def is_floor(q, h):
        r, sc = frame['record'], frame['s']
        w = np.stack([(q[:, 0] / 4 + r['off_x']) / sc, -(q[:, 1] / 4 + r['off_y']) / sc], 1)
        return floors_.near(w, h, FLOOR_BAND, FLOOR_BAND)
    lines, st['columns_flattened'], st['columns_cornered'] = C.columns(lines, is_floor)
    lap('columns')
    lines = C.collinear(lines)
    ev = Lean(((a + b) / 2)[:, :2], lean)
    lines, nat = sized(lines, ppy, ev.lines(lines), want.city_scale)
    st['sized'] = len(lines)
    st['natural'] = int(sum(nat))
    return lines, st, floors_, solids, nat, ev


class Lean:
    """Where the traced faces lean (ground, a bank, roots) and where they are plumb (built): points on the 2048 px
    frame and the slope of the face there (degrees; nan: known natural, as a ray tracer's line). A line is natural when at
    least NATURAL of its px have leaning evidence (under detect.PLUMB_DEG) nearest (within LEAN_NEAR px) and that evidence
    is known natural, or the leaning faces around it (within VARY_NEAR px) vary in slope (detect.VARIED)."""

    def __init__(self, pts, slope):
        self.pts, self.slope = np.asarray(pts, float).reshape(-1, 2), np.asarray(slope, float)
        self.lean = ~(self.slope >= D.PLUMB_DEG)

    def add(self, lines):
        """More evidence: every px of these lines, known natural."""
        q = [C._samples(ln)[0][:, :2] for ln in lines]
        q = np.vstack(q) if q else np.zeros((0, 2))
        return Lean(np.vstack([self.pts, q]), np.r_[self.slope, np.full(len(q), np.nan)])

    def lines(self, lines):
        if not len(lines) or not len(self.pts):
            return [False] * len(lines)
        from scipy.spatial import cKDTree
        tree = cKDTree(self.pts)
        out = []
        for ln in lines:
            P = C._samples(ln)[0][:, :2]
            d, k = tree.query(P, distance_upper_bound=LEAN_NEAR)
            ok = np.isfinite(d)
            kk = k[ok][self.lean[k[ok]]]
            if not len(kk) or len(kk) < NATURAL * len(d):
                out.append(False)
                continue
            if np.isnan(self.slope[kk]).any():
                out.append(True)
                continue
            around = np.unique(np.concatenate([np.asarray(q, int) for q in tree.query_ball_point(P, VARY_NEAR)]
                                              + [kk]))
            sl = self.slope[around]
            sl = sl[sl < D.PLUMB_DEG]
            out.append(bool(np.isnan(sl).any() or sl.std() >= D.VARIED))
        return out


def specks(lines, lean, ppy, shortest=MIN_ALONE * NATURAL_SCALE):
    """Drop natural lines (Lean) that touch no other line at either end and are shorter than `shortest` yalm (a natural
    line alone: Tracing.shortest_line_yalm): what the clean-up rounds leave of a bank's stray pieces. Returns (lines,
    dropped)."""
    if not lines:
        return lines, 0
    geoms = [shapely.LineString(ln.ring()[:, :2]) for ln in lines]
    tree = shapely.STRtree(geoms)
    nat = lean.lines(lines)
    out = []
    for i, ln in enumerate(lines):
        if not ln.closed and nat[i] and ln.length() < shortest * ppy:
            lone = all(not any(j != i for j in tree.query(shapely.Point(e), predicate='dwithin', distance=TOUCH))
                       for e in (ln.pts[0, :2], ln.pts[-1, :2]))
            if lone:
                continue
        out.append(ln)
    return out, len(lines) - len(out)
