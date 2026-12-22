"""Where floor-ish triangles meet wall-ish triangles, as 3D segments (world x, n, h in yalm).

Source: the visual meshes of the map's scene (extract.scene), trimmed per layer exactly as the texture map was, by
the surveyor's trim.json (drops, keeps, cuts; extract.py). Blended submeshes (water, decals) are not surfaces anyone
stands on or walks into; they are left out.

Classes, by the angle between a triangle's normal and the vertical (winding is not consistent in these meshes, so the
sign of the normal is ignored):
    floor-ish  slope <= FLOOR_MAX_DEG
    wall-ish   slope >= WALL_MIN_DEG
    in between neither (roof pitches, steep banks): they make no line.

A floor triangle F and a wall triangle W meet where W comes within CONTACT of F's plane inside F's footprint:
- W crosses F's plane: the meeting is W's cut by the plane (a wall sunk into the floor, or a wall the floor runs up to);
- W lies over the plane by at most CONTACT: its lowest edge (a wall standing on the floor, an inside corner);
- W lies under the plane by at most CONTACT: its highest edge (the floor's edge over a drop, an outside edge).
The segment is then clipped to F's triangle widened by CONTACT in plan. The meshes are not welded, so edges that only
coincide within CONTACT count as meeting.
"""
import dataclasses

import numpy as np

from .settings import Tracing, of as settings_of

FLOOR_MAX_DEG = 35.0      # streets and ramps are under 20 degrees, rough ground under 30
WALL_MIN_DEG = 60.0       # house walls are 90, cliffs and rock banks 60 to 85
PLUMB_DEG = 87.0          # a wall face this near upright is built (a house, a parapet); ground leans ...
VARIED = 3.0              # degrees: ... and varies: the slopes of its faces spread this much (std); a battered wall or a
                          # moulding leans at one slope all along and is built
CONTACT = 0.02            # yalm: touching faces sit within 0.001 (float noise); past that, gaps are just nearby faces
EPS = 1e-4                # yalm: a vertex this close to the level is on it
CELL = 4.0                # yalm: pairing grid
PAIR_BLOCK = 500_000      # candidate pairs (boxes, or a point and a triangle, in one grid cell) held at once: 0.1 GB


@dataclasses.dataclass
class Layer:
    name: str
    tri: np.ndarray       # (N, 3, 3) world x, n, h
    alpha: np.ndarray     # (N,) alpha-tested submesh (foliage, lattices, railings)
    scenery: np.ndarray   # (N,) the trim's scenery: meshes that are context, not this place, and vehicle decks
    cut: np.ndarray       # (2048, 2048) cut height over the map frame (512 units), over what `keep` spares; or None
    walk: np.ndarray = None    # (2048, 2048) height of the layer's walkable floor per px, NaN off it (the ray tracer)
    floor: np.ndarray = None   # (2048, 2048) ... of every layer's: a line never crosses floor, whichever layer has it
    tracing: Tracing = Tracing()   # the trim's settings for its walls
    water: np.ndarray = None   # (G, G) height of the zone's water over the map, NaN off it (watersurface.raster)


def _triangles(placed, frame, layer, ids):
    """(tri, alpha, scenery) of the placed submeshes; ids[k] is placed k's mesh id."""
    ops = [op for op in layer.get('ops', []) if op['op'] == 'scenery']
    tri, alpha, scen = [], [], []
    for k, p in enumerate(placed):
        if p.blend:
            continue
        T = p.xnh[p.tri]
        tri.append(T)
        alpha.append(np.full(len(T), bool(p.alpha_test)))
        m = np.zeros(len(T), bool)
        for op in ops:
            if 'box' not in op:
                m |= ids[k] in op.get('ids', [])
                continue
            c = T.mean(axis=1)
            u, v = to_px(frame, c, 512).T
            b = op['box']
            inb = (u >= b[0]) & (u <= b[2]) & (v >= b[1]) & (v <= b[3])
            if 'h' in op:
                inb &= (c[:, 2] >= op['h'][0]) & (c[:, 2] <= op['h'][1])
            m |= inb
        scen.append(m)
    return np.concatenate(tri), np.concatenate(alpha), np.concatenate(scen)


KEPT_OVER = 0.05          # yalm over kept geometry that the cut is lifted to
THROUGH = 0.1             # share of a kept mesh's corners under the cut: land that rises through it (240: 0.16 to 0.94;
#                           the roofs of 241's houses 0 to 0.06)


def lifted(cut, placed, meta, frame):
    """The layer's cut raised over what its `keep` ops spare: the texture map's cut leaves those triangles whole
    (texture.FRAG), so a cliff kept over the cut must stand for the tracers too, not end in a false edge at the cut.
    Only what comes up through the cut (THROUGH) counts: a kept roof lies over the walls it covers, and those are the
    lines."""
    if cut is None:
        return None
    g = cut.shape[0]

    def through(t):
        q = np.clip(to_px(frame, t.reshape(-1, 3), g).astype(int), 0, g - 1)
        return (t[:, :, 2].ravel() <= cut[q[:, 1], q[:, 0]]).mean() >= THROUGH
    spared = [p.xnh[p.tri[m[:, 1] > 0]] for p, m in zip(placed, meta) if not p.blend and (m[:, 1] > 0).any()]
    spared = [t for t in spared if through(t)]
    if not spared:
        return cut
    from scipy import ndimage
    from ..heights import level_raster
    T = np.concatenate(spared)
    top = level_raster(to_px(frame, T.reshape(-1, 3), 512).reshape(-1, 3, 2), T[:, :, 2], g)
    top = ndimage.maximum_filter(np.where(np.isfinite(top), top, -np.inf), 3)       # a face at a pixel's edge is on it too
    return np.where(top > cut, top + KEPT_OVER, cut).astype(np.float32)


def load_layers(sc, sp, trim, frame, only=None, water=None):
    """[Layer] of the map, one per trim layer (or the one named `only`). sc: extract.scene; sp: extract.floor_spans,
    read to rebuild the very cut the texture map was rendered with (the trim's cuts sit on its target floor surface),
    and for where one walks: where the ray tracer's rays start, and what no joined line may cross. Never a line's place.
    water: watersurface.raster, for the shores."""
    from .. import extract as X
    from .ray_tracer import walk_raster
    masks = {lay['name']: X.targets(lay, sp) for lay in trim['layers']}
    walks = {name: walk_raster(sp, m) for name, m in masks.items()}
    every = np.fmax.reduce(list(walks.values())) if walks else None
    out = []
    for lay in trim['layers']:
        if only and lay['name'] != only:
            continue
        placed, meta = X.trimmed(sc, lay)
        ids = [sc.ids[int(m[0, 0])] for m in meta]
        out.append(Layer(lay['name'], *_triangles(placed, frame, lay, ids),
                         lifted(X.cut_raster(lay, sp, frame, mask=masks[lay['name']]), placed, meta, frame),
                         walks[lay['name']], every, settings_of(lay), water))
    return out


# ---- classes -------------------------------------------------------------------------------------------------------

def normals(tri):
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    a = np.linalg.norm(n, axis=1)
    return n / np.maximum(a, 1e-12)[:, None], a / 2


def classify(tri):
    """(floor, wall) masks."""
    n, area = normals(tri)
    slope = np.degrees(np.arccos(np.clip(np.abs(n[:, 2]), 0, 1)))
    ok = area > 1e-6
    return ok & (slope <= FLOOR_MAX_DEG), ok & (slope >= WALL_MIN_DEG)


# ---- pairing -------------------------------------------------------------------------------------------------------

def _bins(lo, hi):
    i0, i1 = np.floor(lo / CELL).astype(np.int64), np.floor(hi / CELL).astype(np.int64)
    nx, ny = i1[:, 0] - i0[:, 0] + 1, i1[:, 1] - i0[:, 1] + 1
    cnt = nx * ny
    idx = np.repeat(np.arange(len(lo)), cnt)
    k = np.arange(cnt.sum()) - np.repeat(np.cumsum(cnt) - cnt, cnt)
    cx = i0[idx, 0] + k // ny[idx]
    cy = i0[idx, 1] + k % ny[idx]
    return (cx + (1 << 20)) * (1 << 21) + (cy + (1 << 20)), idx


def _runs(cnt):
    """(i, j) ranges over the counts `cnt`, in order, each summing to at most PAIR_BLOCK (a range of one may be more)."""
    end = np.cumsum(cnt)
    i = 0
    while i < len(cnt):
        done = end[i - 1] if i else 0
        j = max(int(np.searchsorted(end, done + PAIR_BLOCK, 'right')), i + 1)
        yield i, j
        i = j


def _spread(start, cnt):
    """start[k], start[k] + 1, ... (cnt[k] of them) for each k, end to end."""
    return np.repeat(start, cnt) + np.arange(cnt.sum()) - np.repeat(np.cumsum(cnt) - cnt, cnt)


def pairs(boxA, boxB):
    """(a, b) index pairs whose 3D boxes (lo (N,3), hi (N,3)) overlap, sorted. Boxes sharing a grid cell are compared in
    blocks, and only the overlapping pairs are kept (once, whatever cells they share)."""
    ka, ia = _bins(boxA[0][:, :2], boxA[1][:, :2])
    kb, ib = _bins(boxB[0][:, :2], boxB[1][:, :2])
    o = np.argsort(kb, kind='stable')
    kb, ib = kb[o], ib[o]
    lo, hi = np.searchsorted(kb, ka, 'left'), np.searchsorted(kb, ka, 'right')
    cnt = hi - lo
    keys = [np.zeros(0, np.int64)]
    for i, j in _runs(cnt):
        a, b = np.repeat(ia[i:j], cnt[i:j]), ib[_spread(lo[i:j], cnt[i:j])]
        ok = np.all((boxA[0][a] <= boxB[1][b]) & (boxB[0][b] <= boxA[1][a]), axis=1)
        keys.append(a[ok].astype(np.int64) * len(boxB[0]) + b[ok])
    key = np.unique(np.concatenate(keys))
    return key // len(boxB[0]), key % len(boxB[0])


def boxes(tri, pad):
    return tri.min(axis=1) - pad, tri.max(axis=1) + pad


# ---- meeting segments ----------------------------------------------------------------------------------------------

def _meet(F, W):
    """Per pair (P): (ok, p0 (P,3), p1 (P,3), gmin, gmax) of wall W against floor F; g is height over F's plane."""
    n, _ = normals(F)
    v0 = F[:, 0]

    def plane_h(x, y):
        return v0[:, None, 2] - (n[:, None, 0] * (x - v0[:, None, 0]) + n[:, None, 1] * (y - v0[:, None, 1])) / n[:, None, 2]
    g = W[:, :, 2] - plane_h(W[:, :, 0], W[:, :, 1])
    gmin, gmax = g.min(axis=1), g.max(axis=1)
    c = np.where((gmin <= 0) & (gmax >= 0), 0.0, np.where(gmin > 0, gmin, gmax))
    ok = (gmin <= CONTACT) & (gmax >= -CONTACT)
    d = g - c[:, None]
    on = np.abs(d) <= EPS
    cand, valid = [], []
    for k in range(3):
        cand.append(W[:, k])
        valid.append(on[:, k])
    for i, j in ((0, 1), (1, 2), (2, 0)):
        cross = (d[:, i] * d[:, j] < 0) & ~on[:, i] & ~on[:, j]
        t = np.where(cross, d[:, i] / np.where(cross, d[:, i] - d[:, j], 1.0), 0.0)
        cand.append(W[:, i] + t[:, None] * (W[:, j] - W[:, i]))
        valid.append(cross)
    cand, valid = np.stack(cand, 1), np.stack(valid, 1)
    dist = np.linalg.norm(cand[:, :, None] - cand[:, None], axis=3)
    dist[~(valid[:, :, None] & valid[:, None])] = -1
    best = dist.reshape(len(F), -1).argmax(axis=1)
    i, j = best // 6, best % 6
    r = np.arange(len(F))
    ok &= dist[r, i, j] > EPS
    p0, p1 = cand[r, i], cand[r, j]
    # Clip to F's plan triangle widened by CONTACT (Cyrus-Beck against its three edges).
    a2 = F[:, :, :2]
    e1, e2 = a2[:, 1] - a2[:, 0], a2[:, 2] - a2[:, 0]
    sgn = np.sign(e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0])
    tlo, thi = np.zeros(len(F)), np.ones(len(F))
    for e0, e1 in ((0, 1), (1, 2), (2, 0)):
        A, B = a2[:, e0], a2[:, e1]
        ed = B - A
        L = np.maximum(np.linalg.norm(ed, axis=1), 1e-12)
        inward = sgn[:, None] * np.stack([-ed[:, 1], ed[:, 0]], 1) / L[:, None]
        f0 = np.einsum('ij,ij->i', inward, p0[:, :2] - A) + CONTACT
        f1 = np.einsum('ij,ij->i', inward, p1[:, :2] - A) + CONTACT
        ok &= ~((f0 < 0) & (f1 < 0))
        den = np.where(f0 != f1, f0 - f1, 1.0)
        tlo = np.where(f0 < 0, np.maximum(tlo, f0 / den), tlo)
        thi = np.where(f1 < 0, np.minimum(thi, f0 / den), thi)
    ok &= thi - tlo > 1e-6
    q0 = p0 + tlo[:, None] * (p1 - p0)
    q1 = p0 + thi[:, None] * (p1 - p0)
    ok &= np.linalg.norm(q1 - q0, axis=1) > 1e-3
    return ok, q0, q1, gmin, gmax


@dataclasses.dataclass
class Meetings:
    p0: np.ndarray        # (M, 3)
    p1: np.ndarray
    floor: np.ndarray     # (M,) floor triangle index
    wall: np.ndarray      # (M,) wall triangle index
    gmin: np.ndarray      # wall triangle's lowest and highest point over the floor's plane
    gmax: np.ndarray


def meetings(tri, floor, wall, chunk=100_000):
    """The Meetings of every floor and wall triangle pair, `chunk` pairs at a time (_meet holds some 2.5 KB a pair)."""
    fi, wi = np.flatnonzero(floor), np.flatnonzero(wall)
    a, b = pairs(boxes(tri[fi], CONTACT), boxes(tri[wi], CONTACT))
    if not len(a):                                # a layer without walls, or without floor
        return Meetings(np.zeros((0, 3)), np.zeros((0, 3)), a, b, np.zeros(0), np.zeros(0))
    out = []
    for s in range(0, len(a), chunk):
        F, W = fi[a[s:s + chunk]], wi[b[s:s + chunk]]
        ok, q0, q1, gmin, gmax = _meet(tri[F], tri[W])
        out.append((q0[ok], q1[ok], F[ok], W[ok], gmin[ok], gmax[ok]))
    return Meetings(*[np.concatenate(x) for x in zip(*out)])


def cut_at(layer, frame, pts):
    """The layer's cut height over each point (x, n, ...): inf without a cut."""
    if layer.cut is None:
        return np.full(len(pts), np.inf)
    r, s = frame['record'], frame['s']
    g = layer.cut.shape[0]
    u = (s * pts[:, 0] - r['off_x']) * g / 512
    v = (-s * pts[:, 1] - r['off_y']) * g / 512
    return layer.cut[np.clip(v.astype(int), 0, g - 1), np.clip(u.astype(int), 0, g - 1)]


def below_cut(layer, frame, pts):
    """Mask: the points (x, n, h) are at or under the layer's cut (all True without a cut)."""
    return pts[:, 2] <= cut_at(layer, frame, pts)


def to_px(frame, pts, grid=2048):
    """World (x, n, ...) -> map px on a grid-px frame (the cartographer's 2048 px frame by default)."""
    r, s = frame['record'], frame['s']
    k = grid / 512
    return np.stack([(s * pts[:, 0] - r['off_x']) * k, (-s * pts[:, 1] - r['off_y']) * k], 1)


# ---- how tall, how deep -----------------------------------------------------------------------------------------

SAMPLE = 0.25             # yalm between wall sample points
COLUMN_SLACK = 0.3        # yalm: walls are built of pieces set a little in or out (trim, pilasters, a facade over a base)
BAND = 0.25               # yalm: half the height band a probe looks in
BEYOND = 0.5              # yalm out from a meeting where the ledge test looks for floor


def surface_samples(tri, spacing=SAMPLE):
    """Points spread over triangles, at most `spacing` apart along each edge."""
    L = np.linalg.norm(tri[:, [1, 2, 0]] - tri, axis=2).max(1)
    n = np.maximum(np.ceil(L / spacing).astype(int), 1)
    out = []
    for k in np.unique(n):
        T = tri[n == k]
        i, j = np.meshgrid(np.arange(k + 1), np.arange(k + 1), indexing='ij')
        m = i + j <= k
        a, b = (i[m] / k), (j[m] / k)
        w = np.stack([1 - a - b, a, b], 1)                  # (S, 3) barycentric
        out.append(np.einsum('sk,tkd->tsd', w, T).reshape(-1, 3))
    return np.concatenate(out) if out else np.zeros((0, 3))


class Walls:
    """Wall surface sample points, to ask whether a wall stands over (or drops under) a point."""

    def __init__(self, tri, wall):
        self.pts = surface_samples(tri[wall])
        self.trees = {}

    def reaches(self, xy, h, dh):
        """Mask: wall surface at height h + dh (within BAND) within reach of xy (an ellipsoid: reach across, BAND up
        and down); reach grows with |dh| so a 60-degree cliff face, which leans back as it rises, still counts."""
        from scipy.spatial import cKDTree
        r = COLUMN_SLACK + abs(dh) / np.tan(np.radians(WALL_MIN_DEG))
        k = r / BAND
        if k not in self.trees:
            self.trees[k] = cKDTree(self.pts * [1, 1, k])
        d, _ = self.trees[k].query(np.c_[xy, (h + dh) * k], distance_upper_bound=r)
        return np.isfinite(d)


def standing(walls, xy, h, tall):
    """Mask: a wall rises at least `tall` over (xy, h), with no gap at half of it either."""
    return walls.reaches(xy, h, tall / 2) & walls.reaches(xy, h, tall)


class Surfaces:
    """Triangles binned once on the pairing grid, to ask what surface lies under a plan point."""

    def __init__(self, tri, mask):
        self.T = tri[mask]
        lo, hi = self.T.min(axis=1), self.T.max(axis=1)
        key, idx = _bins(lo[:, :2], hi[:, :2])
        o = np.argsort(key, kind='stable')
        self.key, self.idx = key[o], idx[o]
        self.hlo, self.hhi = lo[:, 2], hi[:, 2]

    def _blocks(self, q):
        """(point index, triangle index) of every triangle in each plan point's grid cell, in blocks of whole points,
        in order, with at most PAIR_BLOCK pairs each (more only where one point alone has more). A big map has tens of
        millions of these pairs, at some 0.2 KB each: never hold them all."""
        c = np.floor(q / CELL).astype(np.int64)
        k = (c[:, 0] + (1 << 20)) * (1 << 21) + (c[:, 1] + (1 << 20))
        s0, s1 = np.searchsorted(self.key, k, 'left'), np.searchsorted(self.key, k, 'right')
        cnt = s1 - s0
        for i, j in _runs(cnt):
            n = cnt[i:j]
            yield np.repeat(np.arange(i, j), n), self.idx[_spread(s0[i:j], n)]

    def _heights(self, q, a, b):
        """(mask, height) per pair: whether triangle b lies over or under plan point a, and its height there."""
        P = self.T[b]
        v0, v1, v2 = P[:, 0], P[:, 1], P[:, 2]
        e1, e2, d = v1[:, :2] - v0[:, :2], v2[:, :2] - v0[:, :2], q[a] - v0[:, :2]
        den = e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0]
        ok = np.abs(den) > 1e-12
        den = np.where(ok, den, 1)
        u = (d[:, 0] * e2[:, 1] - d[:, 1] * e2[:, 0]) / den
        v = (e1[:, 0] * d[:, 1] - e1[:, 1] * d[:, 0]) / den
        ok &= (u >= -1e-6) & (v >= -1e-6) & (u + v <= 1 + 1e-6)
        return ok, v0[:, 2] + u * (v1[:, 2] - v0[:, 2]) + v * (v2[:, 2] - v0[:, 2])

    def top(self, q, ceiling):
        """Highest surface under each plan point at or below its ceiling (the layer's cut there); -inf where none."""
        q = np.asarray(q, float)
        out = np.full(len(q), -np.inf)
        if len(q) and len(self.T):
            for a, b in self._blocks(q):
                ok, hz = self._heights(q, a, b)
                ok &= hz <= ceiling[a]
                np.maximum.at(out, a[ok], hz[ok])
        return out

    def near(self, q, h, lo, hi):
        """Mask: a triangle lies under the plan point q (Q,2) at a height within [h - lo, h + hi] there."""
        q = np.asarray(q, float)
        out = np.zeros(len(q), bool)
        if not len(q) or not len(self.T):
            return out
        hq = np.asarray(h, float)
        for a, b in self._blocks(q):
            m = (self.hhi[b] >= hq[a] - lo) & (self.hlo[b] <= hq[a] + hi)
            a, b = a[m], b[m]
            ok, hz = self._heights(q, a, b)
            ok &= (hz >= hq[a] - lo) & (hz <= hq[a] + hi)
            out[a[ok]] = True
        return out


def _sides(p0, p1, dist):
    m = (p0 + p1) / 2
    d = (p1 - p0)[:, :2]
    nrm = np.stack([-d[:, 1], d[:, 0]], 1) / np.maximum(np.linalg.norm(d, axis=1), 1e-12)[:, None]
    return m, [m[:, :2] + side * dist * nrm for side in (1, -1)]


def floored(floors, p0, p1, depth, band):
    """Mask: floor at the meeting's height (within band) `depth` yalm off at least one side of it: the line bounds
    floor someone can stand on, not the top of a wall or a rail."""
    m, qs = _sides(p0, p1, depth)
    out = np.zeros(len(m), bool)
    for q in qs:
        out |= floors.near(q, m[:, 2], band, band)
    return out


def ledge(floors, p0, p1, drop, climb):
    """Mask: off one side of the meeting p0-p1 (BEYOND yalm out, at its middle) there is no floor from `drop` below
    to `climb` above its height: the floor ends there over a drop (or over nothing)."""
    m, qs = _sides(p0, p1, BEYOND)
    out = np.zeros(len(m), bool)
    for q in qs:
        out |= ~floors.near(q, m[:, 2], drop, climb)
    return out


# ---- open floor edges ------------------------------------------------------------------------------------------------

def open_edges(tri, floor, solids, drop, climb):
    """(p0, p1) of floor edges where the floor ends: an edge no other floor triangle shares (ends within CONTACT), with
    no surface of any kind (`solids`, a Surfaces) BEYOND yalm past it from `drop` below to `climb` above. The floor's own
    rim where it falls away and no wall was modelled (the edge of the built world, a walkway over nothing)."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    from scipy.spatial import cKDTree
    fi = np.flatnonzero(floor)
    V = tri[fi].reshape(-1, 3)
    pr = cKDTree(V).query_pairs(CONTACT, output_type='ndarray')
    _, vid = connected_components(coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(len(V),) * 2),
                                  directed=False)
    vid = vid.reshape(-1, 3)
    e = np.concatenate([vid[:, [0, 1]], vid[:, [1, 2]], vid[:, [2, 0]]])
    ends = np.concatenate([np.stack([tri[fi][:, i], tri[fi][:, j]], 1) for i, j in ((0, 1), (1, 2), (2, 0))])
    key = np.sort(e, 1)
    ok = key[:, 0] != key[:, 1]
    _, inv, cnt = np.unique(key[:, 0].astype(np.int64) * len(V) + key[:, 1], return_inverse=True, return_counts=True)
    lone = ok & (cnt[inv] == 1)
    p0, p1 = ends[lone, 0], ends[lone, 1]
    m, qs = _sides(p0, p1, BEYOND)
    open_ = np.zeros(len(m), bool)
    for q in qs:
        open_ |= ~solids.near(q, m[:, 2], drop, climb)
    return p0[open_], p1[open_]


BLOCK = 40.0              # yalm: a zone's ground is laid in square blocks of this size, on multiples of it in x and n
ON_BLOCK = 0.1            # yalm: an edge this near a block line runs along it
SKIRT = 1.0               # yalm under an edge where a face going down from it makes it a real one


def block_edges(p0, p1, solids, walls):
    """Mask: the edge p0-p1 is only where the modelled ground stops: it runs along a line between two terrain blocks,
    there is nothing past it at any height, and no face goes down from it. A built rim or a cliff on such a line has a
    face, or ground below."""
    on = np.zeros(len(p0), bool)
    for ax in (0, 1):
        k = np.round(p0[:, ax] / BLOCK) * BLOCK
        on |= (np.abs(p0[:, ax] - k) <= ON_BLOCK) & (np.abs(p1[:, ax] - k) <= ON_BLOCK)
    i = np.flatnonzero(on)
    if not len(i):
        return on
    mid, sides = _sides(p0[i], p1[i], BEYOND)
    void = np.zeros(len(i), bool)
    for q in sides:
        void |= np.isneginf(solids.top(q, np.full(len(q), np.inf)))
    on[i] = void & ~walls.reaches(mid[:, :2], mid[:, 2], -SKIRT)
    return on
