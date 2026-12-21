"""Natural banks from the slope band (a candidate next to ray_wall_tracer; the owner's idea, 2026-12-21). On natural
ground the triangles between floor and wall (detect.FLOOR_MAX_DEG to detect.WALL_MIN_DEG) are not small jogs: they
are the bank itself, a band one or two triangles wide between the floor and the face (the simplification report,
plans/simplify-2026-12-21). Floor-wall meetings stop wherever that band lies between them; the band's own edge with
the floor does not. Every point of a line is a vertex of the layer's own geometry.

1. weld: the layer's solid triangles under its cut, vertices within detect.CONTACT made one (as rock_wall_tracer.rim).
2. walkable floor: the floor-ish triangles the layer's walkable floor (the bake's reached spans its trim targets,
   ray_wall_tracer.walk_raster) covers: their middle or an edge's middle on a walkable px within WALK_DH yalm of it.
3. banks: the non-floor triangles (band and wall) joined through shared edges into connected pieces. A piece's
   height from its lowest to its highest point says what it is beside the floor.
4. edges: an edge between one walkable floor triangle and a bank piece is a bank edge where the bank goes down
   from it (the third corner of the bank triangle on it is under it) and the piece falls DROP yalm or more under it
   (a cliff: the bank's top edge), or goes up and the piece rises WAIST yalm or more over it (a wall: its foot).
   A piece that does neither (a bump, a rock under the waist) gives none.
5. lines: the bank edges chained through their welded points (broken at junctions), one kind per line by length.
   Closed loops under MIN_HOLE yalm round (a rock, a trunk) and open lines under MIN_RUN yalm go. Pieces whose ends
   are within LINK yalm and go on into each other join (rock_wall_tracer.link); then rock_wall_tracer.smooth.
6. built: an edge on an upright face (ray_wall_tracer.PLUMB_DEG) is the brick tracer's, and so is a line whose bank
   triangles all have one slope (spread under ray_wall_tracer.VARIED degrees: a battered wall, a moulding).
7. a bank with walkable floor over and under it has a foot (a wall line from under) and a top edge (a cliff line):
   the foot beside the top goes, as in ray_wall_tracer (its _under, _rejoin).
"""
import time

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

from . import clean as C
from . import detect as D
from . import ray_wall_tracer as Y
from . import rock_wall_tracer as R

WALK_DH = 1.0        # yalm: a floor triangle within this of the walkable floor over it is walkable floor
DROP = 1.0           # yalm a bank piece falls under the edge: a cliff (as ray_wall_tracer.DROP)
WAIST = 1.0          # yalm a bank piece rises over the edge: a wall (as ray_wall_tracer.WAIST)
MIN_RUN = 2.0        # yalm
MIN_HOLE = 10.0      # yalm round
LINK = 2.0           # yalm


def _weld(T):
    """(vertex id per corner (N,3), node places (K,3)) of triangles T (N,3,3), welded within detect.CONTACT."""
    V = T.reshape(-1, 3)
    pr = cKDTree(V).query_pairs(D.CONTACT, output_type='ndarray')
    nv, vid = connected_components(coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(len(V),) * 2),
                                   directed=False)
    nodes = np.zeros((nv, 3))
    np.add.at(nodes, vid, V)
    nodes /= np.bincount(vid, minlength=nv)[:, None]
    return vid.reshape(-1, 3), nodes


def _walkable(T, frame, walk):
    """Per triangle: whether the walkable floor covers it (module notes, 2)."""
    G = walk.shape[0]
    pts = [T.mean(1)] + [(T[:, i] + T[:, (i + 1) % 3]) / 2 for i in range(3)]
    out = np.zeros(len(T), bool)
    for p in pts:
        q = D.to_px(frame, p, G)
        c, r = np.clip(q[:, 0].astype(int), 0, G - 1), np.clip(q[:, 1].astype(int), 0, G - 1)
        w = walk[r, c]
        with np.errstate(invalid='ignore'):
            out |= np.abs(w - p[:, 2]) <= WALK_DH
    return out


def lines(layer, frame, walk):
    """(walls, cliffs, probes (none), stats) of one layer on the 2048 px frame (points px, px, yalm), as
    ray_wall_tracer.lines."""
    t0 = time.time()
    st = {}
    ppy = frame['s'] * 4
    tri = layer.tri
    _, area = D.normals(tri)
    ok = ~layer.alpha & ~layer.scenery & (area > 1e-6) & D.below_cut(layer, frame, tri.mean(1))
    floor, _ = D.classify(tri)
    ti = np.flatnonzero(ok)
    if not len(ti):
        return [], [], [], st
    T = tri[ti]
    fl = floor[ti]
    vid, nodes = _weld(T)
    nv = len(nodes)
    wf = fl & _walkable(T, frame, walk)
    st['walk_floor_tris'] = int(wf.sum())
    # edges of every triangle: key, owner
    ks, own = [], []
    for i, j in ((0, 1), (1, 2), (2, 0)):
        a, b = vid[:, i], vid[:, j]
        ks.append(np.minimum(a, b).astype(np.int64) * nv + np.maximum(a, b))
        own.append(np.arange(len(T)))
    ks, own = np.concatenate(ks), np.concatenate(own)
    good = (ks // nv) != (ks % nv)
    ks, own = ks[good], own[good]
    order = np.argsort(ks, kind='stable')
    ks, own = ks[order], own[order]
    uk, start, cnt = np.unique(ks, return_index=True, return_counts=True)
    grp = np.repeat(np.arange(len(uk)), cnt)
    # 3. bank pieces: non-floor triangles joined through shared edges
    bank = ~fl
    bi = np.flatnonzero(bank[own])
    bg, bo = grp[bi], own[bi]
    first = np.r_[True, bg[1:] != bg[:-1]] if len(bg) else np.zeros(0, bool)
    head = np.maximum.accumulate(np.where(first, np.arange(len(bg)), 0)) if len(bg) else np.zeros(0, int)
    pair = bo[head] != bo
    n_t = len(T)
    _, comp = connected_components(coo_matrix((np.ones(int(pair.sum())), (bo[head][pair], bo[pair])),
                                              shape=(n_t, n_t)), directed=False)
    z = T[:, :, 2]
    zmin = np.full(n_t, np.inf)
    zmax = np.full(n_t, -np.inf)
    np.minimum.at(zmin, comp[bank], z[bank].min(1))
    np.maximum.at(zmax, comp[bank], z[bank].max(1))
    # 4. edges between exactly one walkable floor triangle and a bank piece
    nwf = np.bincount(grp, weights=wf[own], minlength=len(uk))
    nfl = np.bincount(grp, weights=fl[own], minlength=len(uk))
    has_bank = np.bincount(grp, weights=bank[own], minlength=len(uk)) > 0
    sel = np.flatnonzero((nwf == 1) & (nfl == 1) & has_bank)
    # the bank piece each such edge belongs to: its first bank triangle (pieces through one edge are one piece)
    bfirst = np.full(len(uk), -1)
    bfirst[bg[::-1]] = bo[::-1]
    c = comp[bfirst[sel]]
    a, b = uk[sel] // nv, uk[sel] % nv
    h = (nodes[a, 2] + nodes[b, 2]) / 2
    drop, rise = h - zmin[c], zmax[c] - h
    # which way the bank goes from the edge: the triangle on it, its third corner over or under the edge
    t = bfirst[sel]
    down = z[t].sum(1) - nodes[a, 2] - nodes[b, 2] < h
    kind = np.where(down & (drop >= DROP), 2, np.where(~down & (rise >= WAIST), 1, 0))
    tn, _ = D.normals(T)
    tslope = np.degrees(np.arccos(np.clip(np.abs(tn[:, 2]), 0, 1)))
    built = tslope[t] >= Y.PLUMB_DEG                     # an upright face: the brick tracer's
    st['built_edges'] = int((built & (kind > 0)).sum())
    keep = (kind > 0) & ~built
    eslope = tslope[t][keep]
    st['bank_edges'] = int(keep.sum())
    E = np.stack([a[keep], b[keep]], 1)
    K = kind[keep]
    px = np.c_[D.to_px(frame, nodes), nodes[:, 2]]
    out = {1: [], 2: []}
    chains, _ = C._chains(E, nv)
    for path, eks in chains:
        P = px[path]
        if not np.all((P[:, :2] >= 0) & (P[:, :2] <= 2048)):
            continue
        closed = len(path) > 3 and path[0] == path[-1]
        L = np.linalg.norm(np.diff(P[:, :2], axis=0), axis=1)
        kk = K[np.array(eks)]
        kd = 2 if L[kk == 2].sum() >= L[kk == 1].sum() else 1
        if len(eks) >= 3 and np.std(eslope[np.array(eks)]) < Y.VARIED:
            st['uniform'] = st.get('uniform', 0) + 1     # one slope all along: a battered wall, built
            continue
        ln = C.Line(P[:-1] if closed else P, closed)
        if ln.length() < (MIN_HOLE if closed else MIN_RUN) * ppy:
            continue
        out[kd].append(ln)
    st['links'] = 0
    for kd in (1, 2):
        out[kd], n = R.link(out[kd], LINK * ppy)
        st['links'] += n
        sm = [R.smooth(ln) for ln in out[kd]]
        out[kd] = [ln for ln in sm if ln is not None and ln.length() >= (MIN_HOLE if ln.closed else MIN_RUN) * ppy]
    # a bank with walkable floor over and under it: its foot (a wall line, from under) and its top edge (a cliff line)
    # are one bank; the top edge is its line (ray_wall_tracer._under)
    held = Y._held(out[1] + out[2])
    out[1], st['walls_under_cliffs'] = Y._under(out[1], out[2], ppy, held)
    st['rejoined'] = Y._rejoin(out[1], out[2], held, ppy)
    st['band_walls'], st['band_cliffs'] = len(out[1]), len(out[2])
    st['seconds'] = round(time.time() - t0, 1)
    return out[1], out[2], [], st
