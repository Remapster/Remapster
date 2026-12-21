"""Natural walls (rock, bank, cliff, root edges) from the textured geometry: the floor's own outline where the ground
past it rises or falls away a wall's height. One continuous line per wall, following its curve.

The brick tracer (brick_wall_tracer) chains the meetings of floor-ish and wall-ish triangles that pass its tests.
On natural ground those meetings come and go along one bank (a triangle of 35 to 60 degrees between floor and face
meets nothing; a sloping floor fails the brick tracer's floor test; the chain breaks at every fan of triangles), and
what is left is a scatter of short pieces, most dropped as too short. Here a wall is read off the floor's outline:

1. rim: the edges of floor-ish triangles (detect.FLOOR_MAX_DEG) that no other floor-ish triangle shares, after
   welding the layer's vertices (within detect.CONTACT), under the layer's cut. An edge leans where a non-floor
   triangle welded to it is under PLUMB_DEG: ground leans, a built wall is plumb.
2. profile: from each rim edge's middle, outward (away from its triangle), the top surface's height at PROBES yalm.
   The edge is a wall where the ground rises at least WALL_UP, or falls at least WALL_DOWN (or ends over nothing),
   within RUN yalm and at least AVG_DEG steep on average from the edge, having climbed or dropped STEEP yalm by the
   first probe. A rim where floor goes on at the same height (a patch of steeper triangles in a lawn) is no wall.
   The foot of a bank with floor on top (TOP_PROBES out, TOP_LO to TOP_HI up) is no wall either: the top's rim is
   that bank's one line. A rim with no floor FLOOR_DEPTH yalm in (a wall's top, a rail, a crate) and a rim BURIED
   under the floor above are not walls.
3. runs: the rim chained through its welded points, broken at junctions. Along it, the natural edges (walls that
   lean) make runs; a stretch between two of them is closed when its edges that are no wall come to at most FILL
   yalm and it is at most FILL_SHEER yalm in all (a cliff's plumb bit). A run is kept where the slopes of its
   leaning faces vary (a std of at least VARIED degrees: ground is uneven, a battered wall or a moulding has one
   slope all along). Runs whose ends are within LINK yalm and go on into each other (link) become one line.
4. smooth: a rim of triangles saw-tooths and steps along a curve. Spikes (the rim stepping round one triangle and
   back) go; the line is resampled every px and averaged PASSES times over SMOOTH px either side along it, never
   across a corner (a turn of CORNER_DEG over CORNER_SPAN px either side; a staircase keeps one heading over that
   span and is no corner) or an end; then Douglas-Peucker at CHORD px. A straight run stays straight, a corner stays
   sharp and where it was, a curve keeps chords within CHORD px of the smoothed line. Lines under MIN_LENGTH yalm go.
5. take (walls.layer_lines): a rock line that a brick line already traces well (at least COVERED of its length
   has brick beside it, in few pieces) goes: built places keep their brick lines as they were. Any other rock line
   stays, and the pieces of brick lines beside it (within clean.BESIDE, parallel; NEAR yalm for a brick line along
   leaning faces shorter than PIECE yalm: a long one is a wall of its own, as a curb's other edge) go; but beside a
   built brick line (not along leaning faces) PIECE yalm or longer, the rock line gives way instead (all of it when
   BUILT of it runs beside such lines). Both then go through clean.py's rounds together.
"""

import numpy as np
import shapely
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

from . import clean as C, detect as D

WALL_UP = 1.5             # yalm: as the brick tracer's
WALL_DOWN = 1.5           # yalm
STEEP = 0.4               # yalm the ground climbs or drops by the first probe
PROBES = (0.5, 1.0, 1.5, 2.0, 3.0)   # yalm out from a rim edge
RUN = 3.0                 # yalm: the rise or drop must come within this far out ...
AVG_DEG = 35.0            # ... at least this steep on average from the rim (steeper than any floor)
HEADROOM = 4.0            # yalm: surfaces higher than this over the rim (a bridge, a roof) are not its ground
TOP_PROBES = (1.0, 1.5, 2.0, 3.0, 4.0, 5.0)   # yalm out from a rise's foot where floor on top means a walkable top
TOP_LO, TOP_HI = 1.0, 10.0   # yalm over the foot: the floor on top of a bank
FLOOR_DEPTH = 1.5         # yalm in from the rim where there must be floor (a wall's top, a rail, a crate have none)
DEPTH_BAND = 1.2          # yalm: ... at the rim's height, give or take this (a 35-degree floor climbs 1 in 1.5)
BURIED = 8.0              # yalm under the top surface: a rim further down is under the floor above
PLUMB_DEG = 87.0          # a face this near upright is built (a house wall, a parapet); ground leans ...
VARIED = 3.0              # degrees: ... and varies: the slopes of a run's leaning faces spread at least this much (std);
                          # a battered wall or a moulding has one slope all along (239: 77% of run length passes, 235:
                          # 11%, 243: 3%)
FILL = 3.0                # yalm of rim that is no wall (triangles that test otherwise) closed between natural edges
FILL_SHEER = 8.0          # yalm: ... and at most this much in all (a cliff's plumb bit between leaning ones)
LINK = 3.0                # yalm: two rock lines whose ends are this close and go on into each other become one
LINK_TURN = 45.0          # degrees: ... turning at most this from either line into the gap
LINK_LOOK = 6.0           # px back from an end where its heading is read
SPIKE = 8.0               # px: a turn back between two segments this short is the rim round one triangle
SPIKE_DEG = 100.0         # degrees
SMOOTH = 6.0              # px each side along the line (about two yalm: a terrain triangle's step)
PASSES = 3                # rounds of averaging (near enough a Gaussian)
CORNER_DEG = 50.0         # a turn this sharp over CORNER_SPAN px is a corner and stays where it is
CORNER_SPAN = 10.0        # px (about 3 yalm)
CHORD = 0.75              # px: as clean.JOG
MIN_LENGTH = 4.0          # yalm
COVERED = 0.8             # share of a rock line with brick lines beside it ...
PIECE = 10.0              # yalm: ... in at most one brick line, and one more per this length: the brick lines stay
BUILT = 0.3               # share of a rock line beside long built brick lines: it is in a built place and goes whole
NEAR = 3.0                # yalm: a natural brick line this near a rock line is the same bank, traced again


def rim(tri, ok, floor):
    """(p0, p1, out, ends, nodes, leaning) of the rim edges: floor triangle edges no other floor triangle shares; out
    is the outward plan unit vector of each (away from its own triangle), ends (E, 2) its two welded points, nodes
    (K, 3) their places, leaning the slope (degrees) of the steepest non-floor triangle welded to it that is under
    PLUMB_DEG (nan where none is)."""
    ti = np.flatnonzero(ok)
    if not len(ti):
        z = np.zeros((0, 3))
        return z, z, np.zeros((0, 2)), np.zeros((0, 2), int), z, np.zeros(0, bool)
    T = tri[ti]
    V = T.reshape(-1, 3)
    pr = cKDTree(V).query_pairs(D.CONTACT, output_type='ndarray')
    nv, vid = connected_components(coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(len(V),) * 2),
                                   directed=False)
    nodes = np.zeros((nv, 3))
    np.add.at(nodes, vid, V)
    nodes /= np.bincount(vid, minlength=nv)[:, None]
    vid = vid.reshape(-1, 3)
    fl = floor[ti]
    ks, own, ij = [], [], []
    for i, j in ((0, 1), (1, 2), (2, 0)):
        a, b = vid[:, i], vid[:, j]
        ks.append(np.minimum(a, b).astype(np.int64) * nv + np.maximum(a, b))
        own.append(np.arange(len(ti)))
        ij.append(np.full(len(ti), i))
    ks, own, ij = np.concatenate(ks), np.concatenate(own), np.concatenate(ij)
    degenerate = (ks // nv) == (ks % nv)
    f = fl[own] & ~degenerate
    uk, inv = np.unique(ks[f], return_inverse=True)
    nfloor = np.bincount(inv, minlength=len(uk))
    sel = np.flatnonzero(f)[nfloor[inv] == 1]
    # what leans on each rim edge: a welded non-floor triangle that is not plumb (ground, not a built wall)
    n, _ = D.normals(T)
    slope = np.degrees(np.arccos(np.clip(np.abs(n[:, 2]), 0, 1)))
    o = ~fl[own] & ~degenerate & (slope[own] < PLUMB_DEG)
    # the steepest leaning one's slope per rim edge (nan: none leans)
    lk, ls = ks[o], slope[own[o]]
    order = np.lexsort((ls, lk))
    lk, ls = lk[order], ls[order]
    last = np.r_[lk[1:] != lk[:-1], True] if len(lk) else np.zeros(0, bool)
    lk, ls = lk[last], ls[last]
    at = np.searchsorted(lk, ks[sel])
    at = np.minimum(at, max(len(lk) - 1, 0))
    leaning = np.full(len(sel), np.nan)
    if len(lk):
        at = np.minimum(np.searchsorted(lk, ks[sel]), len(lk) - 1)
        hit = lk[at] == ks[sel]
        leaning[hit] = ls[at[hit]]
    t, i = own[sel], ij[sel]
    p0, p1, p2 = T[t, i], T[t, (i + 1) % 3], T[t, (i + 2) % 3]
    d = (p1 - p0)[:, :2]
    nrm = np.stack([-d[:, 1], d[:, 0]], 1) / np.maximum(np.linalg.norm(d, axis=1), 1e-12)[:, None]
    side = np.einsum('ij,ij->i', nrm, p2[:, :2] - p0[:, :2])
    nrm = np.where(side[:, None] > 0, -nrm, nrm)
    return p0, p1, nrm, np.stack([vid[t, i], vid[t, (i + 1) % 3]], 1), nodes, leaning


def walls_of(p0, p1, out, solids, floors, cut_at):
    """Mask of the rim edges that are walls (module notes, 2). solids, floors: Surfaces of every surface and of the
    floor; cut_at(points) the layer's cut over each point."""
    if not len(p0):
        return np.zeros(0, bool)
    m = (p0 + p1) / 2
    h = m[:, 2]
    dh = []
    for r in PROBES:
        q = m[:, :2] + r * out
        ceil = np.minimum(cut_at(np.c_[q, h]), h + HEADROOM)
        dh.append(solids.top(q, ceil) - h)
    dh = np.stack(dh, 1)                          # -inf: nothing under the probe
    r = np.array(PROBES)
    steep = np.maximum(r * np.tan(np.radians(AVG_DEG)), 0)[None] * (r <= RUN + 1e-9)[None]
    far = np.where(r <= RUN + 1e-9, 0, np.inf)[None]
    rise = (dh[:, 0] >= STEEP) & ((dh >= WALL_UP) & (dh >= steep + far)).any(1)
    drop = (dh[:, 0] <= -STEEP) & ((dh <= -WALL_DOWN) & (dh <= -(steep + far))).any(1)
    # the foot of a bank whose top is floor: the top's rim (a drop) is that bank's line
    up_floor = np.zeros(len(h), bool)
    for r in TOP_PROBES:
        up_floor[rise] |= floors.near(m[rise, :2] + r * out[rise], h[rise] + (TOP_LO + TOP_HI) / 2,
                                      (TOP_HI - TOP_LO) / 2, (TOP_HI - TOP_LO) / 2)
    rise &= ~up_floor
    inner = floors.near(m[:, :2] - FLOOR_DEPTH * out, h, DEPTH_BAND, DEPTH_BAND)
    top = solids.top(m[:, :2], cut_at(m))
    return (rise | drop) & inner & (h >= top - BURIED)


def runs(ends, nodes, wall, lean, fill, fill_sheer, least):
    # lean: per rim edge, the slope of its leaning face (nan: none)
    """Polylines (node index lists) of the natural walls along the rim (module notes, 3): the rim chained through its
    points (broken at junctions); along it, a stretch between two natural edges (walls that lean) is closed when its
    edges that are no wall come to at most `fill` px and it is at most `fill_sheer` px in all (a sheer bit of a
    cliff); the runs at least `least` px long whose leaning faces vary in slope (VARIED) are kept."""
    out = []
    if not len(ends):
        return out
    chains, _ = C._chains(ends, len(nodes))
    nat = wall & np.isfinite(lean)
    for path, ks in chains:
        ks = np.array(ks)
        P = nodes[path]
        L = np.linalg.norm(np.diff(P[:, :2], axis=0), axis=1)
        w = nat[ks].copy()
        k = 0
        while k < len(w):
            if w[k]:
                k += 1
                continue
            j = k
            while j < len(w) and not w[j]:
                j += 1
            if 0 < k and j < len(w) and L[k:j][~wall[ks[k:j]]].sum() <= fill and L[k:j].sum() <= fill_sheer:
                w[k:j] = True
            k = j
        k = 0
        while k < len(w):
            if not w[k]:
                k += 1
                continue
            j = k
            while j < len(w) and w[j]:
                j += 1
            sl, lw = lean[ks[k:j]], L[k:j]
            f = np.isfinite(sl)
            if lw.sum() >= least and f.any():
                mu = (sl[f] * lw[f]).sum() / lw[f].sum()
                sd = np.sqrt(((sl[f] - mu) ** 2 * lw[f]).sum() / lw[f].sum())
                if sd >= VARIED:
                    out.append(path[k:j + 1])
            k = j
    return out


def link(lines, gap, turn=LINK_TURN, level_dh=C.LEVEL_DH):
    """Lines whose ends are at most `gap` px apart (one level) and go on into each other (the bridge between them turns
    at most `turn` degrees from either line's end) become one line, nearest pairs first. Returns (lines, links)."""
    made = 0
    lines = list(lines)
    while True:
        ends, who = [], []
        for i, ln in enumerate(lines):
            if not ln.closed and len(ln.pts) >= 2:
                ends += [ln.pts[0], ln.pts[-1]]
                who += [(i, 0), (i, -1)]
        if len(ends) < 2:
            return lines, made
        E = np.array(ends)
        pr = cKDTree(E[:, :2]).query_pairs(gap, output_type='ndarray')

        def heading(k):
            """Unit vector out of the line at end k (the way it would go on)."""
            i, e = who[k]
            P = lines[i].pts[:, :2]
            L = C.Line(lines[i].pts).length()
            # the direction over the last few px, not the last (possibly tiny) segment
            Q = P if e == -1 else P[::-1]
            acc, j = 0.0, len(Q) - 1
            while j > 0 and acc < min(LINK_LOOK, L):
                acc += float(np.hypot(*(Q[j] - Q[j - 1])))
                j -= 1
            d = Q[-1] - Q[j]
            return d / max(np.hypot(*d), 1e-12)
        cand = []
        for a, b in pr:
            if who[a][0] == who[b][0] or abs(E[a, 2] - E[b, 2]) > level_dh:
                continue
            g = E[b, :2] - E[a, :2]
            dist = float(np.hypot(*g))
            if dist > 1e-9:
                u = g / dist
                ta = np.degrees(np.arccos(np.clip(np.dot(heading(a), u), -1, 1)))
                tb = np.degrees(np.arccos(np.clip(np.dot(heading(b), -u), -1, 1)))
                if max(ta, tb) > turn:
                    continue
            cand.append((dist, a, b))
        if not cand:
            return lines, made
        cand.sort()
        used, merged = set(), []
        for _, a, b in cand:
            i, j = who[a][0], who[b][0]
            if i in used or j in used:
                continue
            used |= {i, j}
            merged.append((who[a], who[b]))
        new = [ln for k, ln in enumerate(lines) if k not in used]
        for (i, ei), (j, ej) in merged:
            Pi = lines[i].pts if ei == -1 else lines[i].pts[::-1]
            Pj = lines[j].pts if ej == 0 else lines[j].pts[::-1]
            new.append(C.Line(np.vstack([Pi, Pj]), False))
            made += 1
        lines = new


def _corners(P, closed):
    """Mask of P's real corners: where the line's heading CORNER_SPAN px before and after a point differs by at least
    CORNER_DEG (a staircase of short steps keeps one heading over that span: no corner), the sharpest point of each
    such stretch."""
    n = len(P)
    pin = np.zeros(n, bool)
    if n < 3:
        return pin
    R = np.vstack([P, P[:1]]) if closed else P
    seg = np.linalg.norm(np.diff(R, axis=0), axis=1)
    cum = np.r_[0, np.cumsum(seg)]
    total = cum[-1]

    def at(s):
        if closed:
            s = s % total
        s = np.clip(s, 0, total)
        i = np.clip(np.searchsorted(cum, s, 'right') - 1, 0, len(seg) - 1)
        t = np.where(seg[i] > 0, (s - cum[i]) / np.maximum(seg[i], 1e-12), 0)
        return R[i] + t[:, None] * (R[i + 1] - R[i])
    s = cum[:n]
    a, b = at(s - CORNER_SPAN), at(s + CORNER_SPAN)
    u, v = P - a, b - P
    lu, lv = np.linalg.norm(u, axis=1), np.linalg.norm(v, axis=1)
    c = np.einsum('ij,ij->i', u, v) / np.maximum(lu * lv, 1e-12)
    turn = np.degrees(np.arccos(np.clip(c, -1, 1)))
    turn[(lu < CORNER_SPAN / 2) | (lv < CORNER_SPAN / 2)] = 0          # an end: no span to read
    sharp = turn >= CORNER_DEG
    for k in np.flatnonzero(sharp):
        ds = np.abs(s - s[k])
        if closed:
            ds = np.minimum(ds, total - ds)
        near = sharp & (ds < CORNER_SPAN)
        if turn[k] >= turn[near].max() and not pin[near].any():
            pin[k] = True
    return pin


def despike(P, closed):
    """P without its spikes: a point where the line turns back (more than SPIKE_DEG) between two segments under
    SPIKE px (the rim stepping round one triangle and back)."""
    P = np.asarray(P)
    changed = True
    while changed and len(P) > (3 if closed else 2):
        changed = False
        n = len(P)
        for k in range(n) if closed else range(1, n - 1):
            a, b, c = P[k - 1, :2], P[k, :2], P[(k + 1) % n, :2]
            u, v = b - a, c - b
            lu, lv = np.hypot(*u), np.hypot(*v)
            if lu < SPIKE and lv < SPIKE and np.dot(u, v) < np.cos(np.radians(SPIKE_DEG)) * lu * lv:
                P = np.delete(P, k, 0)
                changed = True
                break
    return P


def smooth(ln, step=1.0):
    """A line's saw-tooth taken out (module notes, 4); ends and corners stay where they are."""
    P = despike(ln.pts, ln.closed)
    closed = ln.closed
    if closed and len(P) < 3:
        return None
    pin = _corners(P[:, :2], closed)
    if not closed:
        pin[[0, -1]] = True
    # resample every `step` px, keeping the original points
    R = np.vstack([P, P[:1]]) if closed else P
    pts, pinned = [], []
    for k in range(len(R) - 1):
        a, b = R[k], R[k + 1]
        L = float(np.hypot(*(b - a)[:2]))
        n = max(1, int(np.ceil(L / step)))
        t = np.arange(n) / n
        pts.append(a + t[:, None] * (b - a))
        pinned.append(np.r_[pin[k % len(P)], np.zeros(n - 1, bool)])
    if not closed:
        pts.append(R[-1:])
        pinned.append(np.array([True]))
    Q, S = np.vstack(pts), np.concatenate(pinned)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.vstack([Q, Q[:1]]) if closed else Q, axis=0)[:, :2], axis=1))]
    total = s[-1]
    s = s[:len(Q)]
    piv = np.flatnonzero(S)
    win = []
    for k in range(len(Q)):
        if S[k]:
            continue
        ds = s - s[k]
        if closed:
            ds = (ds + total / 2) % total - total / 2
        w = np.abs(ds) <= SMOOTH
        # never average across a pinned point: the window stops at the nearest pins either side
        if len(piv):
            dp = ds[piv]
            lo = dp[dp < 0].max(initial=-np.inf)
            hi = dp[dp > 0].min(initial=np.inf)
            w &= (ds >= lo) & (ds <= hi)
        win.append((k, np.flatnonzero(w)))
    out = Q.copy()
    for _ in range(PASSES):
        prev = out.copy()
        for k, w in win:
            out[k] = prev[w].mean(0)
    keep = C._dp_pinned(np.vstack([out, out[:1]]) if closed else out, CHORD, piv)
    if closed:
        keep = keep[keep < len(out)]
        if len(keep) < 3:
            return None
    return C.Line(out[keep], closed)


def lines(layer, frame, solids, floors):
    """(lines, stats) of one layer's natural walls on the 2048 px frame (points px, px, yalm). solids, floors:
    detect.Surfaces of the layer's surfaces and of its floor."""
    st = {}
    tri = layer.tri
    _, area = D.normals(tri)
    ok = ~layer.alpha & ~layer.scenery & (area > 1e-6) & D.below_cut(layer, frame, tri.mean(1))
    floor, _ = D.classify(tri)
    p0, p1, out, ends, nodes, leaning = rim(tri, ok, floor & ok)
    st['rim'] = len(p0)
    wall = walls_of(p0, p1, out, solids, floors, lambda q: D.cut_at(layer, frame, q))
    st['rim_walls'] = int(wall.sum())
    ppy = frame['s'] * 4
    px = np.c_[D.to_px(frame, nodes), nodes[:, 2]]
    raw = []
    for path in runs(ends, px, wall, leaning, FILL * ppy, FILL_SHEER * ppy, MIN_LENGTH * ppy / 2):
        P = px[path]
        if not np.all((P[:, :2] >= 0) & (P[:, :2] <= 2048)):
            continue                                     # scenery past the map's frame
        closed = len(path) > 3 and path[0] == path[-1]
        raw.append(C.Line(P[:-1] if closed else P, closed))
    raw, st['rock_links'] = link(raw, LINK * ppy)
    res = []
    for ln in raw:
        ln = smooth(ln)
        if ln is not None and ln.length() >= MIN_LENGTH * ppy:
            res.append(ln)
    st['rock_lines'] = len(res)
    return res, st


def _beside(lines, others, reach=C.BESIDE):
    """Per line of `lines`: (samples (K,3), arc length (K,), mask of samples with a line of `others` beside them
    (within reach px, parallel within clean.PARALLEL_DEG), [index of the other line beside each such sample])."""
    out = []
    if not others:
        return [(*C._samples(ln)[:2], None, None) for ln in lines]
    segs, own, A, B = C._segments(others)
    tree = shapely.STRtree(segs)
    cos_par = np.cos(np.radians(C.PARALLEL_DEG))
    for ln in lines:
        P, s, Dr = C._samples(ln)
        si, sj = tree.query(shapely.points(P[:, :2]), predicate='dwithin', distance=reach)
        d = (B[sj] - A[sj])[:, :2]
        L = np.maximum(np.linalg.norm(d, axis=1), 1e-12)
        par = np.abs(np.einsum('ij,ij->i', Dr[si], d)) / L >= cos_par
        si, sj = si[par], sj[par]
        hit = np.zeros(len(P), bool)
        hit[si] = True
        out.append((P, s, hit, own[sj]))
    return out


def take(rock, brick, ppy, natural=None):
    """(rock lines kept, brick lines kept, stats) where the two tracers meet (module notes, 5). natural: per brick
    line, whether it runs along leaning ground; such a line, if shorter than PIECE yalm, gives way to a rock line further
    off (NEAR yalm)."""
    st = {'rock_dropped': 0, 'brick_cut': 0}
    if not rock:
        return rock, brick, st
    keep = []
    for ln, (P, s, hit, who) in zip(rock, _beside(rock, brick)):
        if hit is not None and hit.mean() >= COVERED and len(set(who.tolist())) <= 1 + s[-1] / (PIECE * ppy):
            st['rock_dropped'] += 1
            continue
        keep.append(ln)
    if not keep:
        return keep, brick, st
    natural = natural if natural is not None else [False] * len(brick)
    # a long built brick line is a wall: where a rock line runs beside it, the rock line gives way
    built = [ln for ln, nat in zip(brick, natural) if not nat and ln.length() >= PIECE * ppy]
    if built:
        rest = []
        for ln, (P, s, hit, _) in zip(keep, _beside(keep, built)):
            if hit is None or not hit.any():
                rest.append(ln)
                continue
            if hit.mean() >= BUILT:
                st['rock_dropped'] += 1                  # it runs along a built place: its brick lines have it
                continue
            st['rock_cut'] = st.get('rock_cut', 0) + 1
            rest += [q for q in C._pieces(ln, [(max(0.0, a - C.GAP / 2), min(s[-1], b + C.GAP / 2))
                                               for a, b in C._runs(hit, s)], s[-1])
                     if q.length() >= MIN_LENGTH * ppy]
        keep = rest
        if not keep:
            return keep, brick, st
    near = _beside(brick, keep)
    far = _beside(brick, keep, NEAR * ppy)
    out = []
    for ln, nat, (P, s, hit, _), (_, _, hit_far, _) in zip(brick, natural, near, far):
        if nat and s[-1] < PIECE * ppy:
            hit = hit_far                                # a long brick line is a wall of its own (a curb's other edge)
        if not hit.any():
            out.append(ln)
            continue
        st['brick_cut'] += 1
        out += C._pieces(ln, [(max(0.0, a - C.GAP / 2), min(s[-1], b + C.GAP / 2)) for a, b in C._runs(hit, s)], s[-1])
    return keep, out, st
