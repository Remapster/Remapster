"""Natural walls and cliffs by rays from where a character stands (a candidate next to rock_wall_tracer; the owner's
idea, 2026-12-21). The walkable area only says where to stand and which way to look; every point of a line is where a
ray meets the layer's own textured geometry (the triangles the texture map and the other tracers use), never the
walkable outline itself.

1. outline: the layer's walkable floor (the bake's reached spans its trim targets) on the 2048 px frame, and the
   loops round it. Every setting is in yalm, so a rule means the same on a town of 3.2 px a yalm and on a wide
   outdoor map of 0.8: each loop (its px edges' middles averaged over SMOOTH of them, the raster's staircase out) is
   cut into samples SAMPLE yalm apart along it. A sample looks outward, square to the loop over TANGENT yalm either side. Loops shorter than MIN_LOOP yalm (a speck of floor) are left out, and so are holes in the
   floor under MIN_HOLE yalm round (a rock, a trunk, a lamp, a crate).
2. wall rays (on every solid triangle that reaches under the layer's cut: a mountain's big faces have their
   middles over it): from each sample, BACK yalm inside the floor at WAIST yalm over the floor there, a level ray outward,
   REACH yalm past the outline. The nearest triangle it meets is a wall point: what stands waist high or taller.
   Curbs and steps under WAIST give none. A ray that meets an upright face (PLUMB_DEG or more: a house wall, a
   parapet) gives none either: built walls are the brick tracer's, and rays only speak for natural ground.
3. cliff probes: from the sample outward every STEP yalm (to REACH + HOLE), the highest geometry under waist height
   (detect.Surfaces.top). Where it falls DROP yalm or more under the floor within DROP_RUN yalm of where it last was
   at the floor (within EDGE; ground rising over the waist with nothing under it is no drop), and stays down for HOLE yalm (not a hole, a crack or a thin gap), the floor ends at a
   cliff. The height map (the layer's floor triangles, highest per px, as the heights stage renders them) places the
   cliff's top edge to the px between those two probes: the first px whose floor is gone or EDGE under; where it
   does not drop between them (it disagrees), the probes' midpoint stays. A wall nearer than the cliff wins. A cliff
   whose face (a level ray FACE_UNDER yalm under the floor, out from under the edge) is upright is built: none.
   A line (after step 5) whose faces' slopes spread less than VARIED degrees is a battered wall: built, it goes.
4. join: along each loop, the samples of one kind (wall or cliff) make a run; up to GAP yalm of other samples
   between two of one kind are bridged (a gap in a fence, a missing triangle); a run breaks where two neighbouring
   points are more than JUMP yalm apart. Walls and cliffs join as one edge: a stretch of one kind under KIND yalm
   takes the kind around it, and the line splits into its kinds where
   they change, the two pieces sharing that point (another surface: a doorway's jamb, an overhang's wall behind). Runs under
   MIN_RUN yalm (a post, a trunk, a lamp) go, and so do loops of one kind under MIN_LOOP yalm all round. Where floor
   lies both over and under a bank, the waist ray from under it meets its face and the probe from over it finds
   its edge: the wall line within FACE yalm alongside a cliff line (for FACE yalm or more) goes, the cliff's top edge
   is the line. Near a junction (a wall going on from a cliff's end runs within FACE of it for a while) only a face
   that goes on past FACE counts. An end cut so, or an end that met the cut-out face, goes on to the nearest line
   within FACE: the bank's edge carries on as one edge.
   Pieces of one kind whose ends are within LINK yalm and go on into each other become one (rock_wall_tracer.link).
5. smooth: rock_wall_tracer.smooth (spikes out, corners pinned, a short average along the line, chords within
   CHORD px): enough to make one continuous line of the hits, no more.
6. floorless: a brick line along natural ground (brick_wall_tracer.Lean) with no walkable floor within FAR yalm of
   FLOORLESS of it bounds nothing anyone stands on (a stroke out in a basin, on a slope no one reaches): it goes.
   Built brick lines are never dropped so (239's outer terrain tiles stay, SPEC 30).
7. strays: an open line under STRAY yalm with a free end that bounds no floor, or that one walks across (walkable
   floor on both sides of CROSS of it), is a stray stroke and goes when it is natural (brick_wall_tracer.Lean): a
   root's or a rock's edge. Built ones stay (a hut's side, a low wall one walks round).
8. clutter: on a natural layer (more natural line than long built line) a small group of brick lines
   that is no edge of the walkable floor (none near it, or floor on both sides) is a rock, a crate: it goes, before the two tracers' lines are taken together.
9. close: then free ends that lead into each other join, never across the walkable floor.
"""
import time

import numpy as np

from . import clean as C
from . import detect as D
from . import rock_wall_tracer as R

WAIST = 1.0          # yalm over the floor: a character's waist; walls this tall or taller are hit
BACK = 0.5           # yalm: rays start this far inside the floor (the bake's floor stops short of a wall)
REACH = 2.0          # yalm past the outline a ray looks ...
HOLE_AREA = 40.0     # square yalm: holes in the floor smaller than this are things standing on it
SAMPLE = 0.25        # yalm between samples along the outline, on every map whatever its px a yalm
SMOOTH = 3           # outline points (px edges) averaged before resampling: the raster's staircase out (a px setting:
                     # the floor raster's own grain, not a distance in the world)
TANGENT = 1.0        # yalm each side along the outline for a sample's outward direction
STEP = 0.25          # yalm between cliff probes
DROP = 1.0           # yalm: the ground past the edge this far under the floor is a cliff (owner: drops over ~1 yalm)
DROP_RUN = 1.0       # yalm: ... reached within this of the last probe at the floor (a steep drop, not a hillside)
EDGE = 0.3           # yalm: ground within this of the floor is still the floor
WEAK_RUN = 2.0       # yalm: a drop reached within this carries a cliff's line on where it eases for a while ...
WEAK_SHARE = 0.5     # ... but a line more than this share of such drops is a hillside
HOLE = 1.0           # yalm the drop must last past where it is first found (a crack or a hole does not)
GAP = 3.0            # yalm of other samples bridged inside a run
JUMP = 3.0           # yalm between neighbouring points that breaks a run (a rock face's hits jump about)
KIND = 10.0          # yalm: a stretch of wall among cliff (or cliff among wall) shorter than this takes the kind around it
LINK = 2.0           # yalm: pieces of one kind whose ends are this near and go on into each other join (rock's link)
MIN_RUN = 2.0        # yalm: shorter runs go (posts, trunks, lamps)
MIN_LOOP = 3.0       # yalm round: smaller loops of floor or of one kind go
MIN_HOLE = 10.0      # yalm round: smaller holes in the floor are a rock, a trunk, a lamp, a crate: no wall line
PLUMB_DEG = 87.0     # a face this near upright is built (brick_wall_tracer, rock_wall_tracer): the brick tracer's
VARIED = 3.0         # degrees: the slopes of a line's faces spread at least this much (std), or it is built
                     # (brick_wall_tracer.VARIED, rock_wall_tracer.VARIED)
WINDOW = 5.0         # yalm each side of a sample: built when ...
BUILT = 0.7          # ... this share of its faces there are upright ...
EVEN = 40.0          # yalm each side of a sample: ... or when its faces' slopes there spread under VARIED
BUILT_RUN = 20.0     # yalm: a built stretch in natural ground (or the other way) shorter than this takes what is round it
FACE_UNDER = 0.5     # yalm under the floor where the face under a cliff's edge is read
FACE = 3.0           # yalm: a wall line this near a cliff line, alongside it, is that cliff's face seen from below
CLUTTER = 20.0       # yalm: brick lines touching each other, shorter than this in all, are clutter on natural ground
CLOSE = 12.0         # yalm: free ends this near that lead into each other join, one of them natural ...
NEAR_END = 3.0       # yalm: ... ends nearer than this join whichever way they head
LEAD = 0.3           # cosine between an end's heading and the way to the other end: at most about 70 degrees off
CROSS_IN = 2.0       # yalm inside the walkable floor: a join never crosses it
FAR = 2.0            # yalm: a natural line with no walkable floor this near ...
FLOORLESS = 0.7      # ... along this share of it bounds no floor and goes
STRAY = 8.0          # yalm: an open line shorter than this with a free end ...
SIDE = 1.0           # ... with walkable floor SIDE yalm off both sides of it ...
CROSS = 0.7          # ... along this share of it (one walks across it), or bounding no floor, is a stray stroke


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


_OUT = ((1, 0), (-1, 0), (0, 1), (0, -1))


def outline(walk, step=None):
    """Loops round the walkable px: [(points (K,2) px, outward (K,2), floor h (K,))], one point per px edge (its
    middle), in order with the floor on the left. With `step` (yalm), a px whose neighbour's floor is that much lower
    ends there too (a terrace edge the bake walks down): the outline runs along the step's top."""
    W = np.isfinite(walk)
    G = W.shape[0]
    edges = []
    for ox, oy in _OUT:
        nb = np.zeros_like(W)
        nh = np.full(walk.shape, np.nan, walk.dtype)
        if ox:
            sl = (slice(None), slice(1, None)) if ox > 0 else (slice(None), slice(None, -1))
            src = (slice(None), slice(None, -1)) if ox > 0 else (slice(None), slice(1, None))
        else:
            sl = (slice(1, None), slice(None)) if oy > 0 else (slice(None, -1), slice(None))
            src = (slice(None, -1), slice(None)) if oy > 0 else (slice(1, None), slice(None))
        nb[src] = W[sl]
        nh[src] = walk[sl]
        end = W & ~nb
        if step is not None:
            with np.errstate(invalid='ignore'):
                end |= W & nb & (nh < walk - step)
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


def resample(P, out, h, ppy, step=None):
    """One outline loop (outline's points, outward, floor h) as samples every `step` yalm (SAMPLE) of its length:
    the px edges' middles averaged over SMOOTH of them (the raster's staircase out), then cut at equal steps.
    Returns (points (K,2) px, outward unit (K,2), floor h (K,))."""
    step = SAMPLE if step is None else step
    n = len(P)
    w = min(SMOOTH, n)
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


def lines(layer, frame, walk, hmap=None):
    """(walls, cliffs, probes, stats) of one layer on the 2048 px frame (points px, px, yalm). walk: walk_raster of
    the layer's target floor. hmap: the layer's height map (height_map), made here when not given. probes: the
    cliff points as the probes alone place them (no height map), one short line each, to show what the hint moved."""
    t0 = time.time()
    st = {}
    ppy = frame['s'] * 4
    tri = layer.tri
    _, area = D.normals(tri)
    ok = ~layer.alpha & ~layer.scenery & (area > 1e-6) & D.below_cut(layer, frame, tri.mean(1))
    floor, _ = D.classify(tri)
    if hmap is None:
        hmap = height_map(tri, floor & ok, frame)
    # what rays and probes meet: every solid triangle that reaches under the cut (a mountain's big faces have their
    # middles over it); the probes' own ceiling (waist height, under the cut) does the rest
    reach = ~layer.alpha & ~layer.scenery & (area > 1e-6) & (tri[:, :, 2].min(1) <= D.cut_at(layer, frame, tri.mean(1)))
    solid = tri[reach]
    ground = D.Surfaces(tri, reach)
    loops = [resample(*lp, ppy) for lp in outline(walk)
             if len(lp[0]) >= 3 and _length(lp[0]) >= (MIN_HOLE if _hole(lp[0]) else MIN_LOOP) * ppy]
    st['loops'] = len(loops)
    if not loops:
        return [], [], [], st
    sizes = [len(lp[0]) for lp in loops]
    P = np.concatenate([lp[0] for lp in loops])
    N = np.concatenate([lp[1] for lp in loops])
    H = np.concatenate([lp[2] for lp in loops]).astype(float)
    st['samples'] = len(P)
    w0 = to_world(frame, P)
    dw = np.stack([N[:, 0], -N[:, 1]], 1)                  # px y runs south: world n is up the page
    # 2. wall rays
    O = np.c_[w0 - BACK * dw, H + WAIST]
    reach_y = REACH
    t_wall, wall_tri = _cast(O, np.c_[dw, np.zeros(len(dw))], BACK + reach_y, solid, index=True)
    t_wall = t_wall - BACK                                                           # from the outline
    sn, _ = D.normals(solid)
    plumb = np.degrees(np.arccos(np.clip(np.abs(sn[:, 2]), 0, 1))) >= PLUMB_DEG     # built: the brick tracer's
    st['t_rays'] = round(time.time() - t0, 1)
    # 3. cliff probes
    ks = np.arange(1, int(round((reach_y + HOLE) / STEP)) + 1)
    s = ks * STEP
    Q = (w0[:, None, :] + s[None, :, None] * dw[:, None, :]).reshape(-1, 2)
    ceil = np.repeat(H + WAIST, len(ks))
    cut = D.cut_at(layer, frame, np.c_[Q, ceil])
    g = ground.top(Q, np.minimum(ceil, cut)).reshape(len(P), len(ks))
    above = np.zeros(g.shape, bool)                        # ground over the waist, asked only where none is under it
    none = np.isneginf(g)
    above[none] = ground.top(Q[none.ravel()], np.full(int(none.sum()), np.inf)) > np.repeat(H + WAIST, len(ks))[none.ravel()]
    down = (g < (H - DROP)[:, None]) & ~(np.isneginf(g) & above)      # nothing under waist, ground over it: rising
    at_floor = g >= (H - EDGE)[:, None]
    in_reach = s <= reach_y
    t_cliff = np.full(len(P), np.inf)
    t_probe = np.full(len(P), np.inf)
    weak = np.zeros(len(P), bool)                          # a gentler drop: only ever part of a cliff's line
    n_hint = n_disagree = 0
    shift = []
    for i in np.flatnonzero((down & in_reach).any(1)):
        k = int(np.flatnonzero(down[i] & in_reach)[0])
        if at_floor[i, k:k + int(round(HOLE / STEP)) + 1].any():
            continue                                         # it comes back up: a crack or a hole
        last = np.flatnonzero(at_floor[i, :k])
        s0 = s[last[-1]] if len(last) else 0.0
        if s[k] - s0 > WEAK_RUN:
            continue                                         # a hillside going down, not a cliff
        weak[i] = s[k] - s0 > DROP_RUN
        t_probe[i] = (s0 + s[k]) / 2
        # the height map between the two probes, every px
        u = np.arange(s0, s[k] + 1e-9, 1 / ppy)
        q = P[i] + (u * ppy)[:, None] * N[i]
        r_, c_ = np.clip(q[:, 1].astype(int), 0, 2047), np.clip(q[:, 0].astype(int), 0, 2047)
        hz = hmap[r_, c_]
        gone = ~(hz >= H[i] - EDGE)
        if gone.any():
            t_cliff[i] = u[np.argmax(gone)]
            n_hint += 1
            shift.append(abs(t_cliff[i] - t_probe[i]))
        else:
            t_cliff[i] = t_probe[i]
            n_disagree += 1
    st['t_probes'] = round(time.time() - t0, 1)
    wall = np.isfinite(t_wall) & (t_wall <= np.where(np.isfinite(t_cliff), t_cliff, np.inf))
    cliff = np.isfinite(t_cliff) & ~wall
    # the face under a cliff's edge: a level ray FACE_UNDER yalm under the floor, out from under the edge
    ci = np.flatnonzero(cliff)
    Oc = np.c_[w0[ci] + (t_cliff[ci] - FACE_UNDER)[:, None] * dw[ci], H[ci] - FACE_UNDER]
    _, cliff_tri = _cast(Oc, np.c_[dw[ci], np.zeros(len(ci))], 2 * FACE_UNDER + 1.0, solid, index=True)
    upright = np.zeros(len(P), bool)
    upright[wall] = plumb[wall_tri[wall]]
    upright[ci] = (cliff_tri >= 0) & plumb[np.maximum(cliff_tri, 0)]
    slope = np.full(len(P), np.nan)                       # the slope of the face each sample's point is on
    sdeg = np.degrees(np.arccos(np.clip(np.abs(sn[:, 2]), 0, 1)))
    slope[wall] = sdeg[wall_tri[wall]]
    slope[ci] = np.where(cliff_tri >= 0, sdeg[np.maximum(cliff_tri, 0)], np.nan)
    built = np.zeros(len(P), bool)
    o = 0
    for n in sizes:
        sl = slice(o, o + n)
        o += n
        built[sl] = _built((wall | cliff)[sl], slope[sl], upright[sl])
    st['built_samples'] = int(built.sum())
    wall &= ~built
    cliff &= ~built
    weak &= cliff
    st['wall_samples'], st['cliff_samples'] = int(wall.sum()), int(cliff.sum())
    st['hint_placed'], st['hint_disagreed'] = n_hint, n_disagree
    st['hint_shift_px'] = round(float(np.mean(shift)) * ppy, 2) if shift else 0.0
    kind = np.where(wall, 1, np.where(cliff, 2, 0))
    t = np.where(wall, t_wall, np.where(cliff, t_cliff, 0.0))
    pts = np.c_[P + (t * ppy)[:, None] * N, H]
    probe_pts = np.c_[P + (np.where(cliff, t_probe, 0) * ppy)[:, None] * N, H]
    # 4. join, 5. smooth
    out = {1: [], 2: []}
    probes = []
    o = 0
    for n in sizes:
        sl = slice(o, o + n)
        o += n
        for kd, line_pts in _runs(kind[sl], pts[sl], ppy, weak[sl]):
            out[kd].append(C.Line(line_pts[0], line_pts[1]))
        for p in probe_pts[sl][cliff[sl]]:
            probes.append(C.Line(np.array([p, p + [0.6, 0, 0]]), False))
    st['links'] = 0
    for kd in (1, 2):
        out[kd], n = R.link(out[kd], LINK * ppy)
        st['links'] += n
        sm = [R.smooth(ln) for ln in out[kd]]
        out[kd] = [ln for ln in sm if ln is not None and ln.length() >= (MIN_LOOP if ln.closed else MIN_RUN) * ppy]
    held = _held(out[1] + out[2])
    out[1], st['walls_under_cliffs'] = _under(out[1], out[2], ppy, held)
    st['rejoined'] = _rejoin(out[1], out[2], held, ppy)
    st['ray_walls'], st['ray_cliffs'] = len(out[1]), len(out[2])
    st['seconds'] = round(time.time() - t0, 1)
    return out[1], out[2], probes, st


def _under(walls, cliffs, ppy, held=frozenset()):
    """Walls without the pieces that run beside a cliff line within FACE yalm: the same bank seen from its foot (the
    ray meets its face at waist height) and from its top (the cliff's edge); the cliff's top edge is its line.
    Returns (walls, pieces cut)."""
    if not walls or not cliffs:
        return walls, 0
    import shapely
    from shapely.ops import nearest_points
    cu = shapely.unary_union([shapely.LineString(c.ring()[:, :2]) for c in cliffs])
    out, n = [], 0
    for ln, (P, s, hit, _) in zip(walls, R._beside(walls, cliffs, FACE * ppy)):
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
            if q.length() < MIN_RUN * ppy and not whole_end:   # a short end piece stays: it joins the next piece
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


def _free(lines, tol=1.0):
    """[(line index, 0 or -1, end point)] of the open lines' ends that touch no other line within tol px."""
    import shapely
    geoms = [shapely.LineString(ln.ring()[:, :2]) for ln in lines]
    tree = shapely.STRtree(geoms)
    out = []
    for i, ln in enumerate(lines):
        if ln.closed:
            continue
        for e in (0, -1):
            p = shapely.Point(ln.pts[e, :2])
            if not any(j != i for j in tree.query(p, predicate='dwithin', distance=tol)):
                out.append((i, e, ln.pts[e, :2]))
    return out


def _held(lines):
    """The open lines' ends that touch another line (as px tuples), before _under takes the faces out."""
    free = {(round(p[0], 3), round(p[1], 3)) for _, _, p in _free(lines)}
    return {(round(x, 3), round(y, 3)) for ln in lines if not ln.closed for x, y in (ln.pts[0, :2], ln.pts[-1, :2])} - free


def _rejoin(walls, cliffs, held, ppy):
    """An end that met another line until _under took a face out (the wall under a bank between two pieces of the
    lower floor's edge) goes on to the nearest line within FACE yalm: the bank's top edge carries the edge on.
    Changes the lines in place; returns how many ends it moved."""
    import shapely
    from shapely.ops import nearest_points
    lines = walls + cliffs
    geoms = [shapely.LineString(ln.ring()[:, :2]) for ln in lines]
    tree = shapely.STRtree(geoms)
    n = 0
    for i, e, p in _free(lines):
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


def _stretches(edge):
    """The edge samples of one loop (indices, in order round it) split where more than GAP yalm of others lie between."""
    idx = np.flatnonzero(edge)
    if not len(idx):
        return []
    n = len(edge)
    gap = max(int(round(GAP / SAMPLE)), 1)
    after = np.diff(np.r_[idx, idx[0] + n]) > gap + 1        # a break after this sample
    if after.any():
        first = int(np.flatnonzero(after)[0]) + 1
        idx, after = np.roll(idx, -first), np.roll(after, -first)
    return np.split(idx, np.flatnonzero(after[:-1]) + 1)


def _built(edge, slope, upright):
    """Per sample of one loop: whether it is on a built wall (module notes, 4): the brick tracer's."""
    out = np.zeros(len(edge), bool)
    def windowed(c, w):
        i = np.arange(len(c[0]) - 1)
        a, b = np.maximum(i - w, 0), np.minimum(i + w + 1, len(i))
        return [v[b] - v[a] for v in c]
    for idx in _stretches(edge):
        known = np.isfinite(slope[idx])
        x = np.where(known, slope[idx], 0.0)
        c = [np.r_[0.0, np.cumsum(v)] for v in (known, x, x * x, upright[idx])]
        n_up, _, _, up = windowed(c, max(int(round(WINDOW / SAMPLE)), 1))
        m, s1, s2, _ = windowed(c, max(int(round(EVEN / SAMPLE)), 1))
        m1 = np.maximum(m, 1)
        std = np.sqrt(np.maximum(s2 / m1 - (s1 / m1) ** 2, 0))
        lab = ((n_up >= 3) & (up >= BUILT * n_up)) | ((m >= 3) & (std < VARIED))
        lab = _settle(np.where(lab, 1, 2), np.ones(len(idx), bool), max(int(round(BUILT_RUN / SAMPLE)), 1)) == 1
        out[idx] = lab
    return out


def _runs(kind, pts, ppy, weak=None):
    """[(kind, (points, closed))] along one loop of samples (module notes, 4)."""
    n = len(kind)
    gap, jump = max(int(round(GAP / SAMPLE)), 1), JUMP * ppy                  # samples are SAMPLE yalm apart
    edge = kind > 0
    if not edge.any():
        return []
    member = edge.copy()
    idx = np.flatnonzero(edge)
    if len(idx) > 1:
        for a, b in zip(idx, np.r_[idx[1:], idx[0] + n]):
            if 1 < b - a <= gap + 1 and np.linalg.norm(pts[a % n, :2] - pts[b % n, :2]) <= jump * (b - a):
                member[np.arange(a + 1, b) % n] = True        # bridged: no point of its own
    k = _settle(kind, edge, max(int(round(KIND / SAMPLE)), 1))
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
        if len(sg) < 2 or (weak is not None and weak[sg].mean() > WEAK_SHARE):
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



def floorless(lines, walk, ppy):
    """Per line: whether it bounds no floor (module notes, 6): along FLOORLESS of its length there is no walkable
    floor within FAR yalm of it."""
    from scipy import ndimage
    if not lines:
        return []
    dist = ndimage.distance_transform_edt(~np.isfinite(walk))
    far = FAR * ppy
    G = walk.shape[0]
    out = []
    for ln in lines:
        P = C._samples(ln)[0]
        d = dist[np.clip(P[:, 1].astype(int), 0, G - 1), np.clip(P[:, 0].astype(int), 0, G - 1)]
        out.append(bool(len(d) and (d > far).mean() >= FLOORLESS))
    return out


def strays(lines, walk, ppy):
    """Per line: whether it is a stray stroke (module notes, 7): open, under STRAY yalm, with a free end, and either
    bounding no floor (none within FAR yalm along FLOORLESS of it) or with walkable floor on both sides along CROSS
    of it (SIDE yalm off it)."""
    from scipy import ndimage
    if not lines:
        return []
    import shapely
    dist = ndimage.distance_transform_edt(~np.isfinite(walk))
    far, side = FAR * ppy, SIDE * ppy
    G = walk.shape[0]
    geoms = [shapely.LineString(ln.ring()[:, :2]) for ln in lines]
    tree = shapely.STRtree(geoms)
    out = []
    for i, ln in enumerate(lines):
        if ln.closed or ln.length() >= STRAY * ppy:
            out.append(False)
            continue
        free = any(not any(j != i for j in tree.query(shapely.Point(e), predicate='dwithin', distance=1.0))
                   for e in (ln.pts[0, :2], ln.pts[-1, :2]))
        if not free:
            out.append(False)
            continue
        P, _, Dr = C._samples(ln)
        ix = lambda q: (np.clip(q[:, 1].astype(int), 0, G - 1), np.clip(q[:, 0].astype(int), 0, G - 1))
        if (dist[ix(P)] > far).mean() >= FLOORLESS:
            out.append(True)
            continue
        n = np.stack([-Dr[:, 1], Dr[:, 0]], 1)
        n /= np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]
        both = np.isfinite(walk[ix(P[:, :2] + side * n)]) & np.isfinite(walk[ix(P[:, :2] - side * n)])
        out.append(bool(both.mean() >= CROSS))
    return out


def _filled(walk, ppy):
    """Where the floor is walkable, with holes under HOLE_AREA square yalm (a rock, a crate) filled: (G, G) bool."""
    from scipy import ndimage
    W = np.isfinite(walk)
    lab, n = ndimage.label(~W)
    if n:
        small = np.bincount(lab.ravel()) < HOLE_AREA * ppy ** 2
        small[0] = False
        W = W | small[lab]
    return W


def _at(a, q):
    G = a.shape[0]
    return a[np.clip(q[:, 1].astype(int), 0, G - 1), np.clip(q[:, 0].astype(int), 0, G - 1)]


def _across(P, d, floor, side):
    """Per point of P (px, unit direction d): whether there is floor `side` px off both sides of it."""
    n = np.stack([-d[:, 1], d[:, 0]], 1)
    return _at(floor, P[:, :2] + side * n) & _at(floor, P[:, :2] - side * n)


def _no_edge(lines, floor, ppy):
    """Per line: whether it is no edge of the floor: no floor within FAR yalm along FLOORLESS of it, or floor on both
    sides along CROSS of it."""
    from scipy import ndimage
    far = ndimage.distance_transform_edt(~floor) > FAR * ppy
    out = []
    for ln in lines:
        P, _, d = C._samples(ln)
        out.append(_at(far, P).mean() >= FLOORLESS or _across(P, d, floor, SIDE * ppy).mean() >= CROSS)
    return np.array(out, bool)


def clutter(lines, natural, walk, ppy):
    """Per line: whether it is clutter on natural ground (module notes, 8): not beside a natural line, in a group of
    touching lines under CLUTTER yalm in all, no edge of the walkable floor (_no_edge). Only on a layer with more natural
    line than long built line: in a town the drawing keeps such strokes (a stall, a stair), on natural ground it does not."""
    import shapely
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    if not lines or not natural:
        return [False] * len(lines)
    g = [shapely.LineString(ln.ring()[:, :2]) for ln in lines]
    a, b = shapely.STRtree(g).query(g, predicate='dwithin', distance=1.0)
    n, lab = connected_components(coo_matrix((np.ones(len(a)), (a, b)), shape=(len(g),) * 2), directed=False)
    size = np.array([x.length for x in g])
    total = np.bincount(lab, weights=size, minlength=n)[lab]
    nat = beside(lines, natural)
    small = (total < CLUTTER * ppy) & ~nat & _no_edge(lines, _filled(walk, ppy), ppy)
    if sum(ln.length() for ln in natural) <= size[(total >= CLUTTER * ppy) & ~nat].sum():
        return [False] * len(lines)
    return list(small)


def beside(lines, natural, px=3.0):
    """Per line: whether half of it or more runs within px of a natural line."""
    import shapely
    if not natural:
        return np.zeros(len(lines), bool)
    u = shapely.unary_union([shapely.LineString(ln.ring()[:, :2]) for ln in natural]).buffer(px)
    return np.array([shapely.LineString(ln.ring()[:, :2]).intersection(u).length >= 0.5 * ln.length() for ln in lines],
                    bool)


def _besides(new, lines, owner, but, s):
    """How many pieces clean.check finds side by side among `new` and the current lines near the join s."""
    import shapely
    near = [ln for i, ln in enumerate(lines) if owner[i] == i and i not in but
            and shapely.LineString(ln.ring()[:, :2]).distance(s) <= C.BESIDE]
    return C.check(new + near, [])['beside']


def _corner(p, hp, q, hq, most):
    """Where two ends (points p, q; headings hp, hq) going straight on meet at a corner of 30 to 150 degrees, both
    under `most` px on; else None. A house's corner is carried round, not cut across."""
    det = hp[0] * -hq[1] + hq[0] * hp[1]
    if abs(det) < 0.5:
        return None
    r = q - p
    a, b = (r[0] * -hq[1] + hq[0] * r[1]) / det, (hp[0] * r[1] - hp[1] * r[0]) / det
    return np.round(p + a * hp) if 1.0 < a <= most and 1.0 < b <= most else None


def close(lines, natural, walk, ppy):
    """(lines, gaps closed): free ends within CLOSE yalm of each other that lead into each other join with a straight
    piece, where one of the two lines is natural and the piece crosses neither walkable floor (over CROSS_IN yalm
    inside its edge) nor another line. Nearest pairs first."""
    import shapely
    import shapely.ops
    from scipy import ndimage
    from scipy.spatial import cKDTree
    lines = list(lines)
    if len(lines) < 1 or not natural:
        return lines, 0
    nat = list(beside(lines, natural))
    floor = np.isfinite(walk)
    inside = ndimage.distance_transform_edt(floor)
    geoms = [shapely.LineString(ln.ring()[:, :2]) for ln in lines]
    tree = shapely.STRtree(geoms)

    def heading(ln, e):                                      # out of the line at its end, over 2 yalm of it
        P = ln.pts[:, :2] if e == 0 else ln.pts[::-1, :2]
        s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
        k = min(int(np.searchsorted(s, 2 * ppy)), len(P) - 1)
        d = P[0] - P[max(k, 1)]
        return d / max(np.linalg.norm(d), 1e-9)
    ends = [(i, e, p, heading(lines[i], e)) for i, e, p in _free(lines)]
    if len(ends) < 2:
        return lines, 0
    X = np.array([p for _, _, p, _ in ends])
    pairs = cKDTree(X).query_pairs(CLOSE * ppy, output_type='ndarray')
    d = np.linalg.norm(X[pairs[:, 0]] - X[pairs[:, 1]], axis=1)
    used, n = set(), 0
    owner = list(range(len(lines)))                          # the line a line was joined into

    def find(i):
        while owner[i] != i:
            i = owner[i]
        return i
    for k in np.argsort(d, kind='stable'):
        a, b = pairs[k]
        if a in used or b in used:
            continue
        (i, ei, p, hp), (j, ej, q, hq) = ends[a], ends[b]
        if not (nat[i] or nat[j]):
            continue
        if i == j and d[k] > 0.3 * lines[i].length():
            continue                                         # a line bent back on itself is no loop
        v = (q - p) / max(d[k], 1e-9)
        if d[k] > NEAR_END * ppy and (hp @ v < LEAD or hq @ -v < LEAD):
            continue
        turn = _corner(p, hp, q, hq, CLOSE * ppy)
        way = [p, q] if turn is None else [p, turn, q]
        t, _, td = C._samples(C.Line(np.c_[np.array(way), np.zeros(len(way))], False))
        t = t[:, :2]
        if (_at(inside, t) > CROSS_IN * ppy).any() or (
                d[k] > NEAR_END * ppy and _across(t, td, floor, 1.5 * SIDE * ppy).mean() > 0.3):
            continue                                         # it would shut a way through, or cut a floor in two
        s = shapely.LineString(way)
        s = shapely.ops.substring(s, 0.02, 0.98, normalized=True)
        if any(
                o not in (i, j) and (geoms[o].distance(s) <= 1.0 or
                                     s.intersection(geoms[o].buffer(C.BESIDE)).length > max(C.BESIDE, 0.6 * s.length))
                for o in tree.query(s, predicate='dwithin', distance=C.BESIDE)) or (
                geoms[i].intersects(s) or geoms[j].intersects(s)):
            continue
        ri, rj = find(i), find(j)
        if ri == rj:
            A0 = lines[ri].pts
            if np.linalg.norm(A0[0, :2] - q) > np.linalg.norm(A0[-1, :2] - q):
                A0 = A0[::-1]
            if _besides([C.Line(lines[ri].pts, True, lines[ri].h)], lines, owner, {ri}, s) > _besides(
                    [lines[ri]], lines, owner, {ri}, s):
                continue
            lines[ri] = C.Line(np.vstack([A0, np.r_[turn, A0[-1, 2]]]) if turn is not None else A0, True, lines[ri].h)
            used |= {a, b}
            n += 1
            continue
        A, B_ = lines[ri].pts, lines[rj].pts
        A = A[::-1] if np.linalg.norm(A[0, :2] - p) < np.linalg.norm(A[-1, :2] - p) else A
        B_ = B_[::-1] if np.linalg.norm(B_[-1, :2] - q) < np.linalg.norm(B_[0, :2] - q) else B_
        if turn is not None:
            A = np.vstack([A, np.r_[turn, A[-1, 2]]])
        one = C.Line(np.vstack([A, B_[1:] if np.allclose(A[-1, :2], B_[0, :2]) else B_]), False)
        if _besides([one], lines, owner, {ri, rj}, s) > _besides([lines[ri], lines[rj]], lines, owner, {ri, rj}, s):
            continue
        used |= {a, b}
        n += 1
        lines[ri] = one
        owner[rj] = ri
    return [ln for i, ln in enumerate(lines) if owner[i] == i], n
