"""ray-tracer: natural walls and cliffs, by rays from where a character stands (the owner's idea, 2026-12-21).

The walkable area only says where to stand and which way to look. Every point of a line is where a ray meets the
layer's own textured geometry (the triangles the texture map and the city wall tracer use), never the walkable outline
itself. Lengths are in yalm, so a rule means the same on a town of 3.2 px a yalm and on a wide outdoor map of 0.8.
Names in `code` are the layer's settings (settings.py), with their defaults.

1. outline: the loops round the layer's walkable floor (the bake's reached spans its trim targets), the raster's
   staircase averaged out, cut into samples every `ray_spacing_yalm` (0.25). A sample looks outward, square to the
   loop. Small loops of floor send out no rays, nor do holes in it that are a thing standing there
   (`ignore_objects_sq_yalm`, 40).
2. walls: a level ray from BACK yalm inside the floor, `waist_yalm` (1) over it, to `reach_yalm` (2) past the outline,
   on every solid triangle that reaches under the layer's cut. The nearest triangle it meets is a wall point. Curbs
   and steps lower than the waist give none.
3. cliffs: from the sample outward every STEP yalm, the highest geometry under waist height. Where it falls
   `cliff_drop_yalm` (1) or more under the floor within `cliff_run_yalm` (1) of where it last was at the floor, and
   stays down for HOLE yalm (no crack), the floor ends at a cliff. The layer's height map places the top edge to the
   px between those two probes; where it shows no drop there, the probes' middle stays. A nearer wall wins. Where
   a terrain block stops over nothing (detect.block_edges) there is no cliff.
4. built or natural: a stretch of the outline whose faces are upright (detect.PLUMB_DEG), or all lean at one slope, is a
   built wall and the city wall tracer's; the rays leave it (_built).
5. lines: along each loop the samples of one kind (wall or cliff) make a run, over gaps of up to `gap_yalm` (3),
   broken where neighbours are more than `jump_yalm` (3) apart. Where a kind changes the two pieces share a point.
   Pieces that go on into each other join, and smooth.smooth makes each one continuous line (`smoothing_px`, 6).
   Where floor lies both over and under a bank, the rays from under it meet its face and those from over it find its
   edge: the cliff's top edge is the line and the face's goes (_under), its cut ends going on to that edge (_rejoin).

combine.py then puts these lines together with the city wall tracer's.
"""
import time

import numpy as np
import shapely
from shapely.ops import nearest_points

from . import clean as C, combine as K, detect as D
from .settings import Tracing
from .smooth import link, smooth

STEEP = 2.0          # yalm up per yalm across: steeper than any walkable ground (63 degrees; people climb 44.9, SPEC 55) ...
STEP_UP = 2.0        # yalm: ... and at least this high: a bank between two floors
BACK = 0.5           # yalm: rays start this far inside the floor (the bake's floor stops short of a wall)
OUTLINE_PX = 3       # outline points (px edges) averaged before resampling: the raster's staircase out (a px setting:
                     # the floor raster's own grain, not a distance in the world)
TANGENT = 1.0        # yalm each side along the outline for a sample's outward direction
STEP = 0.25          # yalm between cliff probes
EDGE = 0.3           # yalm: ground within this of the floor is still the floor
EASED = 0.5          # a line with more than this share of eased drops (over cliff_run_yalm) is a hillside
HOLE = 1.0           # yalm the drop must last past where it is first found (a crack or a hole does not)
KIND = 10.0          # yalm: a stretch of wall among cliff (or cliff among wall) shorter than this takes the kind around it
LINK = 2.0           # yalm: pieces of one kind whose ends are this near and go on into each other join
WINDOW = 5.0         # yalm each side of a sample: built when ...
BUILT = 0.7          # ... this share of its faces there are upright ...
EVEN = 40.0          # yalm each side of a sample: ... or when its faces' slopes there spread under detect.VARIED
BUILT_RUN = 20.0     # yalm: a built stretch in natural ground (or the other way) shorter than this takes what is round it
FACE_UNDER = 0.5     # yalm under the floor where the face under a cliff's edge is read
ON_LINE = 0.5        # yalm (or a px): a cliff this near a line between terrain blocks, looking across it ...
FACING = 0.5         # ... (cosine), may be a block's end (detect.block_edges)
FACE = 3.0           # yalm: a wall line this near a cliff line, alongside it, is that cliff's face seen from below


def walk_raster(sp, mask, grid=2048):
    """Floor height per px of the walkable floor (the spans in mask), NaN off it: (grid, grid) float32."""
    k = grid / 512
    c = np.clip((sp['u'][mask] * k).astype(int), 0, grid - 1)
    r = np.clip((sp['v'][mask] * k).astype(int), 0, grid - 1)
    a = np.full((grid, grid), -np.inf, np.float32)
    np.maximum.at(a, (r, c), sp['h'][mask].astype(np.float32))
    a[np.isinf(a)] = np.nan
    return a


def height_map(tri, mask, frame, grid=2048):
    """The layer's floor triangles' highest height per px (the heights stage's raster), NaN off its floor."""
    from ..heights import level_raster
    T = tri[mask]
    if not len(T):
        return np.full((grid, grid), np.nan, np.float32)
    t2 = D.to_px(frame, T.reshape(-1, 3), 512).reshape(-1, 3, 2)
    return level_raster(t2, T[:, :, 2], grid)


def slit(walk, ppy):
    """walk without the px at the foot of a step: the lower of two neighbours whose heights are further apart than any
    ground one walks up (STEEP a yalm across, and STEP_UP yalm). On a map of more than a yalm a px the floor over a bank
    and the floor under it touch, and without this gap the bank would be no edge of the floor. A finer map shows the
    bank itself: there walk stays as it is."""
    if ppy >= 1:
        return walk
    out = walk.copy()
    least = max(STEEP / ppy, STEP_UP)
    for ax in (0, 1):
        d = np.diff(walk, axis=ax)                           # NaN beside no floor: compares False
        a, b = (out[:-1], out[1:]) if ax == 0 else (out[:, :-1], out[:, 1:])
        a[d > least] = np.nan
        b[d < -least] = np.nan
    return out


_OUT = ((1, 0), (-1, 0), (0, 1), (0, -1))


def outline(walk):
    """Loops round the walkable px: [(points (K,2) px, outward (K,2), floor h (K,))], one point per px edge (its
    middle), in order with the floor on the left."""
    W = np.isfinite(walk)
    G = W.shape[0]
    edges = []
    for ox, oy in _OUT:
        nb = np.zeros_like(W)
        if ox:
            sl = (slice(None), slice(1, None)) if ox > 0 else (slice(None), slice(None, -1))
            src = (slice(None), slice(None, -1)) if ox > 0 else (slice(None), slice(1, None))
        else:
            sl = (slice(1, None), slice(None)) if oy > 0 else (slice(None, -1), slice(None))
            src = (slice(None, -1), slice(None)) if oy > 0 else (slice(1, None), slice(None))
        nb[src] = W[sl]
        end = W & ~nb
        r, c = np.nonzero(end)
        mx, my = c + 0.5 + 0.5 * ox, r + 0.5 + 0.5 * oy
        dx, dy = oy, -ox                                   # outward is (-dy, dx): floor on the left
        edges.append(np.stack([mx - 0.5 * dx, my - 0.5 * dy, mx + 0.5 * dx, my + 0.5 * dy,
                               np.full(len(r), ox), np.full(len(r), oy), walk[r, c]], 1))
    E = np.concatenate(edges) if edges else np.zeros((0, 7))
    if not len(E):
        return []
    key = lambda x, y: (np.round(x).astype(np.int64) * (G + 2) + np.round(y).astype(np.int64))
    start = key(E[:, 0], E[:, 1])
    order = np.argsort(start, kind='stable')
    s_sorted = start[order]
    end = key(E[:, 2], E[:, 3])
    lo = np.searchsorted(s_sorted, end, 'left')
    hi = np.searchsorted(s_sorted, end, 'right')
    d = np.stack([E[:, 2] - E[:, 0], E[:, 3] - E[:, 1]], 1)
    nxt = np.full(len(E), -1)
    one = hi - lo == 1
    nxt[one] = order[lo[one]]
    for i in np.flatnonzero(hi - lo > 1):                 # two loops touch at a corner: turn left, toward the floor
        left = (d[i, 1], -d[i, 0])
        cand = order[lo[i]:hi[i]]
        best = [j for j in cand if (d[j, 0], d[j, 1]) == left]
        nxt[i] = best[0] if best else cand[0]
    seen = np.zeros(len(E), bool)
    loops = []
    for i0 in range(len(E)):
        if seen[i0]:
            continue
        path, i = [], i0
        while i >= 0 and not seen[i]:
            seen[i] = True
            path.append(i)
            i = nxt[i]
        P = (E[path, 0:2] + E[path, 2:4]) / 2
        out = E[path, 4:6]
        loops.append((P, out, E[path, 6]))
    return loops


def _hole(P):
    """Whether an outline loop goes round a hole in the floor (floor on its left: a hole turns the other way)."""
    x, y = P[:, 0], P[:, 1]
    return 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y) > 0


def _length(P):
    """Length round a closed loop of points, px."""
    return float(np.linalg.norm(np.roll(P, -1, 0) - P, axis=1).sum())


def resample(P, out, h, ppy, step=Tracing.ray_spacing_yalm):
    """One outline loop (outline's points, outward, floor h) as samples every `step` yalm of its length:
    the px edges' middles averaged over OUTLINE_PX of them (the raster's staircase out), then cut at equal steps.
    Returns (points (K,2) px, outward unit (K,2), floor h (K,))."""
    n = len(P)
    w = min(OUTLINE_PX, n)
    k = (np.arange(n)[:, None] + np.arange(w)[None, :] - w // 2) % n
    S = P[k].mean(1)
    seg = np.linalg.norm(np.roll(S, -1, 0) - S, axis=1)
    cum = np.r_[0.0, np.cumsum(seg)]
    total = cum[-1]
    m = max(int(round(total / (step * ppy))), 3)
    u = np.arange(m) * (total / m)
    j = np.clip(np.searchsorted(cum, u, 'right') - 1, 0, n - 1)
    f = ((u - cum[j]) / np.maximum(seg[j], 1e-12))[:, None]
    Q = S[j] * (1 - f) + S[(j + 1) % n] * f
    near = np.where(f[:, 0] < 0.5, j, (j + 1) % n)
    return Q, _directions(Q, out[near], max(int(round(TANGENT / step)), 1)), h[near]


def _directions(P, out, tangent):
    """Outward unit directions: the loop's tangent over `tangent` samples either side, turned to the outside."""
    n = len(P)
    k = np.arange(n)
    a, b = (k - tangent) % n, (k + tangent) % n
    t = P[b] - P[a]
    nrm = np.stack([-t[:, 1], t[:, 0]], 1)
    L = np.linalg.norm(nrm, axis=1)
    bad = L < 1e-9
    nrm[bad] = out[bad]
    L[bad] = 1
    nrm /= L[:, None]
    flip = np.einsum('ij,ij->i', nrm, out) < 0
    nrm[flip] *= -1
    return nrm


def to_world(frame, q):
    r, s = frame['record'], frame['s']
    return np.stack([(q[:, 0] / 4 + r['off_x']) / s, -(q[:, 1] / 4 + r['off_y']) / s], 1)


def _cast(O, Dr, L, tri, index=False):
    """Nearest hit distance of each level ray (origin O (N,3), unit direction Dr (N,3), length L) on triangles tri;
    inf where none. With index, also the triangle hit (-1 where none)."""
    out = np.full(len(O), np.inf)
    idx = np.full(len(O), -1)
    if not len(O) or not len(tri):
        return (out, idx) if index else out
    E = O + Dr * L
    lo, hi = np.minimum(O, E), np.maximum(O, E)
    a, b = D.pairs((lo, hi), D.boxes(tri, 0.0))
    if not len(a):
        return (out, idx) if index else out
    for s in range(0, len(a), 2_000_000):
        ai, bi = a[s:s + 2_000_000], b[s:s + 2_000_000]
        v0, v1, v2 = tri[bi, 0], tri[bi, 1], tri[bi, 2]
        d = Dr[ai]
        e1, e2 = v1 - v0, v2 - v0
        p = np.cross(d, e2)
        det = np.einsum('ij,ij->i', e1, p)
        ok = np.abs(det) > 1e-9
        inv = 1 / np.where(ok, det, 1)
        tv = O[ai] - v0
        u = np.einsum('ij,ij->i', tv, p) * inv
        q = np.cross(tv, e1)
        v = np.einsum('ij,ij->i', d, q) * inv
        t = np.einsum('ij,ij->i', e2, q) * inv
        ok &= (u >= 0) & (v >= 0) & (u + v <= 1) & (t > 1e-6) & (t <= L)
        np.minimum.at(out, ai[ok], t[ok])
        if index:
            hit = ok.copy()
            hit[ok] = t[ok] <= out[ai[ok]]
            idx[ai[hit]] = bi[hit]
    return (out, idx) if index else out


def lines(layer, frame, walk, want=Tracing()):
    """(walls, cliffs, stats) of one layer on the 2048 px frame (points px, px, yalm). walk: walk_raster of the layer's
    target floor; want: the layer's settings."""
    t0 = time.time()
    st = {}
    ppy = frame['s'] * 4
    tri = layer.tri
    normal, area = D.normals(tri)
    slopes = np.degrees(np.arccos(np.clip(np.abs(normal[:, 2]), 0, 1)))
    mid = tri.mean(1)
    under = D.cut_at(layer, frame, mid)
    ok = ~layer.alpha & ~layer.scenery & (area > 1e-6) & (mid[:, 2] <= under)
    floor = slopes <= D.FLOOR_MAX_DEG
    hmap = height_map(tri, floor & ok, frame)
    # what rays and probes meet: every solid triangle that reaches under the cut (a mountain's big faces have their
    # middles over it); the probes' own ceiling (waist height, under the cut) does the rest
    reach = ~layer.alpha & ~layer.scenery & (area > 1e-6) & (tri[:, :, 2].min(1) <= under)
    solid = tri[reach]
    ground = D.Surfaces(tri, reach)
    loops = [resample(*lp, ppy, want.ray_spacing_yalm) for lp in outline(slit(walk, ppy))
             if len(lp[0]) >= 3 and _length(lp[0]) >= (want.min_hole if _hole(lp[0]) else want.min_loop) * ppy]
    st['loops'] = len(loops)
    if not loops:
        return [], [], st
    sizes = [len(lp[0]) for lp in loops]
    P = np.concatenate([lp[0] for lp in loops])
    N = np.concatenate([lp[1] for lp in loops])
    H = np.concatenate([lp[2] for lp in loops]).astype(float)
    st['samples'] = len(P)
    w0 = to_world(frame, P)
    dw = np.stack([N[:, 0], -N[:, 1]], 1)                  # px y runs south: world n is up the page
    # 2. wall rays
    O = np.c_[w0 - BACK * dw, H + want.waist_yalm]
    reach_y = want.reach_yalm
    t_wall, wall_tri = _cast(O, np.c_[dw, np.zeros(len(dw))], BACK + reach_y, solid, index=True)
    t_wall = t_wall - BACK                                                           # from the outline
    sdeg = slopes[reach]
    plumb = sdeg >= D.PLUMB_DEG                                                      # built: the city wall tracer's
    st['t_rays'] = round(time.time() - t0, 1)
    # 3. cliff probes
    ks = np.arange(1, int(round((reach_y + HOLE) / STEP)) + 1)
    s = ks * STEP
    Q = (w0[:, None, :] + s[None, :, None] * dw[:, None, :]).reshape(-1, 2)
    ceil = np.repeat(H + want.waist_yalm, len(ks))
    cut = D.cut_at(layer, frame, np.c_[Q, ceil])
    g = ground.top(Q, np.minimum(ceil, cut)).reshape(len(P), len(ks))
    above = np.zeros(g.shape, bool)                        # ground over the waist, asked only where none is under it
    none = np.isneginf(g)
    above[none] = ground.top(Q[none.ravel()], np.full(int(none.sum()), np.inf)) > np.repeat(H + want.waist_yalm, len(ks))[none.ravel()]
    down = (g < (H - want.cliff_drop_yalm)[:, None]) & ~(np.isneginf(g) & above)      # nothing under waist, ground over it: rising
    at_floor = g >= (H - EDGE)[:, None]
    in_reach = s <= reach_y
    empty = np.logical_and.accumulate((none & ~above)[:, ::-1], axis=1)[:, ::-1]        # nothing from here outward
    void = np.zeros(len(P), bool)                          # ... where the drop was found
    t_cliff = np.full(len(P), np.inf)
    t_probe = np.full(len(P), np.inf)
    weak = np.zeros(len(P), bool)                          # a gentler drop: only ever part of a cliff's line
    i, s0, sk = _drops(down & in_reach, at_floor, s, want)
    void[i] = empty[i, np.argmax((down & in_reach)[i], 1)]
    weak[i] = sk - s0 > want.cliff_run_yalm
    t_probe[i] = (s0 + sk) / 2
    t_cliff[i], placed = _edge(hmap, P[i], N[i], H[i] - EDGE, s0, sk, ppy)
    t_cliff[i] = np.where(placed, t_cliff[i], t_probe[i])
    shift = np.abs(t_cliff[i] - t_probe[i])[placed]
    n_hint, n_disagree = int(placed.sum()), int((~placed).sum())
    st['t_probes'] = round(time.time() - t0, 1)
    wall = np.isfinite(t_wall) & (t_wall <= np.where(np.isfinite(t_cliff), t_cliff, np.inf))
    cliff = np.isfinite(t_cliff) & ~wall
    # the face under a cliff's edge: a level ray FACE_UNDER yalm under the floor, out from under the edge
    ci = np.flatnonzero(cliff)
    Oc = np.c_[w0[ci] + (t_cliff[ci] - FACE_UNDER)[:, None] * dw[ci], H[ci] - FACE_UNDER]
    _, cliff_tri = _cast(Oc, np.c_[dw[ci], np.zeros(len(ci))], 2 * FACE_UNDER + 1.0, solid, index=True)
    # where a terrain block ends over nothing, with no face under it, the model stops and not the ground
    edge = w0[ci] + t_cliff[ci][:, None] * dw[ci]
    off = np.abs(edge - np.round(edge / D.BLOCK) * D.BLOCK)
    block = void[ci] & (cliff_tri < 0) & ((off <= max(ON_LINE, 1 / ppy)) & (np.abs(dw[ci]) >= FACING)).any(1)
    st['block_edges'] = int(block.sum())
    cliff[ci[block]] = False
    ci, cliff_tri = ci[~block], cliff_tri[~block]
    upright = np.zeros(len(P), bool)
    upright[wall] = plumb[wall_tri[wall]]
    upright[ci] = (cliff_tri >= 0) & plumb[np.maximum(cliff_tri, 0)]
    slope = np.full(len(P), np.nan)                       # the slope of the face each sample's point is on
    slope[wall] = sdeg[wall_tri[wall]]
    slope[ci] = np.where(cliff_tri >= 0, sdeg[np.maximum(cliff_tri, 0)], np.nan)
    built = np.zeros(len(P), bool)
    o = 0
    for n in sizes:
        sl = slice(o, o + n)
        o += n
        built[sl] = _built((wall | cliff)[sl], slope[sl], upright[sl], want)
    st['built_samples'] = int(built.sum())
    wall &= ~built
    cliff &= ~built
    weak &= cliff
    st['wall_samples'], st['cliff_samples'] = int(wall.sum()), int(cliff.sum())
    st['hint_placed'], st['hint_disagreed'] = n_hint, n_disagree
    st['hint_shift_px'] = round(float(np.mean(shift)) * ppy, 2) if len(shift) else 0.0
    kind = np.where(wall, 1, np.where(cliff, 2, 0))
    t = np.where(wall, t_wall, np.where(cliff, t_cliff, 0.0))
    pts = np.c_[P + (t * ppy)[:, None] * N, H]
    # 4. join, 5. smooth
    out = {1: [], 2: []}
    o = 0
    for n in sizes:
        sl = slice(o, o + n)
        o += n
        for kd, line_pts in _runs(kind[sl], pts[sl], ppy, weak[sl], want):
            out[kd].append(C.Line(line_pts[0], line_pts[1]))
    st['links'] = 0
    for kd in (1, 2):
        out[kd], n = link(out[kd], LINK * ppy)
        st['links'] += n
        sm = [smooth(ln, width=want.smoothing_px) for ln in out[kd]]
        out[kd] = [ln for ln in sm if ln is not None and ln.length() >= (want.min_loop if ln.closed else want.min_run) * ppy]
    held = _held(out[1] + out[2])
    out[1], st['walls_under_cliffs'] = _under(out[1], out[2], ppy, held, want.min_run)
    st['rejoined'] = _rejoin(out[1], out[2], held, ppy)
    st['ray_walls'], st['ray_cliffs'] = len(out[1]), len(out[2])
    st['seconds'] = round(time.time() - t0, 1)
    return out[1], out[2], st


def _drops(down, at_floor, s, want):
    """(samples, s0, sk): the samples whose floor ends at a cliff, the last probe still at the floor (0 for none) and
    the first one down (module notes, 3). down, at_floor: per sample and probe; s: the probes' distances."""
    i = np.flatnonzero(down.any(1))
    k = np.argmax(down[i], 1)
    at, n = at_floor[i], np.arange(len(s))
    back = (at & (n >= k[:, None]) & (n <= k[:, None] + int(round(HOLE / STEP)))).any(1)   # a crack or a hole
    before = at & (n < k[:, None])
    last = len(s) - 1 - np.argmax(before[:, ::-1], 1)
    s0, sk = np.where(before.any(1), s[last], 0.0), s[k]
    ok = ~back & ~(sk - s0 > want.cliff_ease_yalm)           # further apart: a hillside going down, not a cliff
    return i[ok], s0[ok], sk[ok]


def _edge(hmap, P, N, least, s0, sk, ppy):
    """(t, found): per sample the distance from its outline point of the first px of the height map between s0 and sk
    that is not at least as high as `least`, asked every px."""
    if not len(P):
        return np.zeros(0), np.zeros(0, bool)
    n = np.ceil((sk + 1e-9 - s0) * ppy + 1).astype(int)
    j = np.arange(n.max())
    u = s0[:, None] + j * ((s0 + 1 / ppy) - s0)[:, None]     # as np.arange(s0, sk + 1e-9, 1 / ppy) has them
    asked = j < np.ceil((sk + 1e-9 - s0) / (1 / ppy))[:, None]
    q = P[:, None] + (u * ppy)[:, :, None] * N[:, None]
    r, c = np.clip(q[..., 1].astype(int), 0, 2047), np.clip(q[..., 0].astype(int), 0, 2047)
    gone = asked & ~(hmap[r, c] >= least[:, None])
    k = np.argmax(gone, 1)
    return u[np.arange(len(P)), k], gone.any(1)


def _under(walls, cliffs, ppy, held=frozenset(), min_run=Tracing().min_run):
    """Walls without the pieces that run beside a cliff line within FACE yalm: the same bank seen from its foot (the
    ray meets its face at waist height) and from its top (the cliff's edge); the cliff's top edge is its line.
    Returns (walls, pieces cut)."""
    if not walls or not cliffs:
        return walls, 0
    cu = shapely.unary_union([shapely.LineString(c.ring()[:, :2]) for c in cliffs])
    out, n = [], 0
    for ln, (P, s, hit, _) in zip(walls, K._beside(walls, cliffs, FACE * ppy)):
        spans = []
        if hit is not None:
            face = FACE * ppy
            # a wall going on from a cliff's end runs within FACE of it for a while: near such a junction only a
            # face that goes on past it counts (the span then takes the end with it)
            junction = [not ln.closed and cu.distance(shapely.Point(ln.pts[k, :2])) <= 1.0 for k in (0, -1)]
            h = hit.copy()
            if junction[0]:
                h &= s > face
            if junction[1]:
                h &= s < s[-1] - face
            for a, b in C._runs(h, s):
                if b - a < face:
                    continue
                if junction[0] and hit[s <= a].all():
                    a = 0.0
                if junction[1] and hit[s >= b].all():
                    b = s[-1]
                spans.append((a, b))
        if not spans:                                        # a cliff piece the wall goes on from touches it only
            out.append(ln)
            continue
        n += 1
        ends = [] if ln.closed else [ln.pts[0, :2], ln.pts[-1, :2]]
        kept = [x for x in ends if (round(x[0], 3), round(x[1], 3)) in held]
        for q in C._pieces(ln, spans, s[-1]):
            pts = q.pts
            whole_end = any(np.linalg.norm(pts[k, :2] - x) < 1e-6 for k in (0, -1) for x in kept)
            if q.length() < min_run * ppy and not whole_end:   # a short end piece stays: it joins the next piece
                continue
            for first in (True, False):                      # a cut end goes on to the cliff's edge: one edge
                e = pts[0] if first else pts[-1]
                if any(np.linalg.norm(e[:2] - x) < 1e-6 for x in ends):
                    continue
                c = np.array(nearest_points(cu, shapely.Point(e[:2]))[0].coords[0])
                if np.linalg.norm(c - e[:2]) <= FACE * ppy:
                    add = np.r_[c, e[2]][None]
                    pts = np.vstack([add, pts]) if first else np.vstack([pts, add])
            out.append(C.Line(pts, False, q.h))
    return out, n


def _held(lines):
    """The open lines' ends that touch another line (as px tuples), before _under takes the faces out."""
    free = {(round(p[0], 3), round(p[1], 3)) for _, _, p in K._free(lines)}
    return {(round(x, 3), round(y, 3)) for ln in lines if not ln.closed for x, y in (ln.pts[0, :2], ln.pts[-1, :2])} - free


def _rejoin(walls, cliffs, held, ppy):
    """An end that met another line until _under took a face out (the wall under a bank between two pieces of the
    lower floor's edge) goes on to the nearest line within FACE yalm: the bank's top edge carries the edge on.
    Changes the lines in place; returns how many ends it moved."""
    lines = walls + cliffs
    geoms = [shapely.LineString(ln.ring()[:, :2]) for ln in lines]
    tree = shapely.STRtree(geoms)
    n = 0
    for i, e, p in K._free(lines):
        if (round(p[0], 3), round(p[1], 3)) not in held:
            continue
        pt = shapely.Point(p)
        near = [j for j in tree.query(pt, predicate='dwithin', distance=FACE * ppy) if j != i]
        if not near:
            continue
        j = min(near, key=lambda j: geoms[j].distance(pt))
        c = np.array(nearest_points(geoms[j], pt)[0].coords[0])
        ln = lines[i]
        add = np.r_[c, ln.pts[e, 2]][None]
        ln.pts = np.vstack([add, ln.pts]) if e == 0 else np.vstack([ln.pts, add])
        n += 1
    return n


def _stretches(edge, want):
    """The edge samples of one loop (indices, in order round it) split where more than `gap_yalm` of others lie between."""
    idx = np.flatnonzero(edge)
    if not len(idx):
        return []
    n = len(edge)
    gap = max(int(round(want.gap_yalm / want.ray_spacing_yalm)), 1)
    after = np.diff(np.r_[idx, idx[0] + n]) > gap + 1        # a break after this sample
    if after.any():
        first = int(np.flatnonzero(after)[0]) + 1
        idx, after = np.roll(idx, -first), np.roll(after, -first)
    return np.split(idx, np.flatnonzero(after[:-1]) + 1)


def _built(edge, slope, upright, want=Tracing()):
    """Per sample of one loop: whether it is on a built wall (module notes, 4): the city wall tracer's."""
    out = np.zeros(len(edge), bool)
    def windowed(c, w):
        i = np.arange(len(c[0]) - 1)
        a, b = np.maximum(i - w, 0), np.minimum(i + w + 1, len(i))
        return [v[b] - v[a] for v in c]
    for idx in _stretches(edge, want):
        known = np.isfinite(slope[idx])
        x = np.where(known, slope[idx], 0.0)
        c = [np.r_[0.0, np.cumsum(v)] for v in (known, x, x * x, upright[idx])]
        n_up, _, _, up = windowed(c, max(int(round(WINDOW / want.ray_spacing_yalm)), 1))
        m, s1, s2, _ = windowed(c, max(int(round(EVEN / want.ray_spacing_yalm)), 1))
        m1 = np.maximum(m, 1)
        std = np.sqrt(np.maximum(s2 / m1 - (s1 / m1) ** 2, 0))
        lab = ((n_up >= 3) & (up >= BUILT * n_up)) | ((m >= 3) & (std < D.VARIED))
        lab = _settle(np.where(lab, 1, 2), np.ones(len(idx), bool), max(int(round(BUILT_RUN / want.ray_spacing_yalm)), 1)) == 1
        out[idx] = lab
    return out


def _runs(kind, pts, ppy, weak=None, want=Tracing()):
    """[(kind, (points, closed))] along one loop of samples (module notes, 5)."""
    n = len(kind)
    gap, jump = max(int(round(want.gap_yalm / want.ray_spacing_yalm)), 1), want.jump_yalm * ppy                  # samples are ray_spacing_yalm apart
    edge = kind > 0
    if not edge.any():
        return []
    member = edge.copy()
    idx = np.flatnonzero(edge)
    if len(idx) > 1:
        for a, b in zip(idx, np.r_[idx[1:], idx[0] + n]):
            if 1 < b - a <= gap + 1 and np.linalg.norm(pts[a % n, :2] - pts[b % n, :2]) <= jump * (b - a):
                member[np.arange(a + 1, b) % n] = True        # bridged: no point of its own
    k = _settle(kind, edge, max(int(round(KIND / want.ray_spacing_yalm)), 1))
    if member.all():
        stretches, whole = [np.arange(n)], True
    else:
        start = int(np.flatnonzero(~member)[0])
        order = (np.arange(n) + start) % n
        stretches, cur, whole = [], [], False
        for j in order:
            if member[j]:
                cur.append(j)
            elif cur:
                stretches.append(np.array(cur))
                cur = []
        if cur:
            stretches.append(np.array(cur))
    out = []
    for sg in stretches:
        sg = sg[edge[sg]]                                    # the samples with a point
        if len(sg) < 2 or (weak is not None and weak[sg].mean() > EASED):
            continue
        Q = pts[sg]
        d = np.linalg.norm(np.diff(Q[:, :2], axis=0), axis=1)
        parts = np.split(np.arange(len(sg)), np.flatnonzero(d > jump) + 1)
        loop = whole and len(parts) == 1 and np.linalg.norm(Q[0, :2] - Q[-1, :2]) <= jump
        for pr in parts:
            kk = k[sg[pr]]
            if loop and (kk == kk[0]).all():
                out.append((int(kk[0]), (Q[pr], True)))
                continue
            cuts = np.flatnonzero(kk[1:] != kk[:-1]) + 1
            bounds = np.r_[0, cuts, len(pr)]
            for a, b in zip(bounds[:-1], bounds[1:]):
                hi = min(b + 1, len(pr))                     # share the point where the kind changes
                if hi - a >= 2:
                    out.append((int(kk[a]), (Q[pr[a:hi]], False)))
    return out


def _settle(kind, edge, least):
    """Kinds along a loop's edge samples with every stretch of one kind under `least` samples taken into the longer
    stretch beside it (a ray grazing the rim between probes that fall away: one edge, one kind)."""
    k = kind.copy()
    idx = np.flatnonzero(edge)
    if len(idx) < 2:
        return k
    for _ in range(3):
        seq = k[idx]
        cuts = np.flatnonzero(seq[1:] != seq[:-1]) + 1
        bounds = np.r_[0, cuts, len(seq)]
        lens = np.diff(bounds)
        if len(lens) < 2 or lens.min() >= least:
            break
        for r in np.argsort(lens, kind='stable'):
            if lens[r] >= least:
                break
            left = r - 1 if r > 0 else None
            right = r + 1 if r + 1 < len(lens) else None
            nb = max([x for x in (left, right) if x is not None], key=lambda x: lens[x])
            seq[bounds[r]:bounds[r + 1]] = seq[bounds[nb]]
        k[idx] = seq
    return k



