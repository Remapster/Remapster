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
import shapely

from .settings import Tracing, of as settings_of

FLOOR_MAX_DEG = 35.0      # streets and ramps are under 20 degrees, rough ground under 30
WALL_MIN_DEG = 60.0       # house walls are 90, cliffs and rock banks 60 to 85
PLUMB_DEG = 87.0          # a wall face this near upright is built (a house, a parapet); ground leans ...
VARIED = 3.0              # degrees: ... and varies: the slopes of its faces spread this much (std); a battered wall or a
                          # moulding leans at one slope all along and is built
CONTACT = 0.02            # yalm: touching faces sit within 0.001 (float noise); past that, gaps are just nearby faces
EPS = 1e-4                # yalm: a vertex this close to the level is on it
CELL = 4.0                # yalm: a triangle is not seen from another cell of this grid than those its box is in, though
                          # a point there may be a hair outside it (the lines traced so far were found with this rule)
PAIR_BLOCK = 500_000      # candidate pairs of a point and a triangle held at once: 0.1 GB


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

QUERY = 20_000            # boxes or points looked up in a search tree at once


def _tree(lo, hi):
    """A search tree of plan boxes (their corners (N, 2+))."""
    return shapely.STRtree(shapely.box(lo[:, 0], lo[:, 1], hi[:, 0], hi[:, 1]))


def _runs(cnt):
    """(i, j) ranges over the counts `cnt`, in order, each summing to at most PAIR_BLOCK (a range of one may be more)."""
    end = np.cumsum(cnt)
    i = 0
    while i < len(cnt):
        done = end[i - 1] if i else 0
        j = max(int(np.searchsorted(end, done + PAIR_BLOCK, 'right')), i + 1)
        yield i, j
        i = j


def pairs(boxA, boxB):
    """(a, b) index pairs whose 3D boxes (lo (N,3), hi (N,3)) overlap, sorted."""
    tree, n = _tree(*boxA), len(boxB[0])
    keys = [np.zeros(0, np.int64)]
    for s in range(0, n, QUERY):
        lo, hi = boxB[0][s:s + QUERY], boxB[1][s:s + QUERY]
        b, a = tree.query(shapely.box(lo[:, 0], lo[:, 1], hi[:, 0], hi[:, 1]))
        ok = (boxA[0][a, 2] <= hi[b, 2]) & (lo[b, 2] <= boxA[1][a, 2])
        keys.append(a[ok].astype(np.int64) * n + b[ok] + s)
    key = np.sort(np.concatenate(keys))
    return key // max(n, 1), key % max(n, 1)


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


def _touches(F, W):
    """Mask of the pairs whose wall comes within CONTACT of the floor's plane (_meet's first test): one in three."""
    n, _ = normals(F)
    v0 = F[:, 0]
    g = W[:, :, 2] - (v0[:, None, 2] - (n[:, None, 0] * (W[:, :, 0] - v0[:, None, 0])
                                        + n[:, None, 1] * (W[:, :, 1] - v0[:, None, 1])) / n[:, None, 2])
    return (g.min(axis=1) <= CONTACT) & (g.max(axis=1) >= -CONTACT)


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
        near = _touches(tri[F], tri[W])
        F, W = F[near], W[near]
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
STRIP = 20_000            # points asked about at once ...
STRIP_PAD = 3.0           # yalm: ... and the walls this near them (more than any reach)
SAMPLE_BLOCK = 100_000    # sample points made at once
COLUMN_SLACK = 0.3        # yalm: walls are built of pieces set a little in or out (trim, pilasters, a facade over a base)
BAND = 0.25               # yalm: half the height band a probe looks in
BEYOND = 0.5              # yalm out from a meeting where the ledge test looks for floor


def _lattices(tri, spacing):
    """(points a side, the triangles of that size) of surface_samples, few enough at a time for SAMPLE_BLOCK points."""
    L = np.linalg.norm(tri[:, [1, 2, 0]] - tri, axis=2).max(1)
    n = np.maximum(np.ceil(L / spacing).astype(int), 1)
    o = np.argsort(n, kind='stable')
    sizes, first = np.unique(n[o], return_index=True)
    for k, i, j in zip(sizes, first, np.r_[first[1:], len(o)]):
        step = max(1, SAMPLE_BLOCK // ((k + 1) * (k + 2) // 2))
        for s in range(i, j, step):
            yield k, tri[o[s:min(s + step, j)]]


def surface_samples(tri, spacing=SAMPLE, wanted=(None,)):
    """Points spread over triangles, at most `spacing` apart along each edge: one array for each of `wanted`, a mask
    function of points (None: all of them)."""
    out = [[np.zeros((0, 3))] for _ in wanted]
    for k, T in _lattices(tri, spacing):
        i, j = np.meshgrid(np.arange(k + 1), np.arange(k + 1), indexing='ij')
        m = i + j <= k
        a, b = (i[m] / k), (j[m] / k)
        w = np.stack([1 - a - b, a, b], 1)                  # (S, 3) barycentric
        p = np.matmul(w, T).reshape(-1, 3)
        for got, want in zip(out, wanted):
            got.append(p if want is None else p[want(p)])
    return [np.concatenate(got) for got in out]


class _Near:
    """Which places can matter to questions at points (x, n, z): those within r across and dz up or down of one, and a
    little more (a grid of cells r wide, each with the heights asked for in and around it)."""

    def __init__(self, q, r, dz):
        self.r, self.at = r, np.floor(q[:, :2].min(0) / r) - 2
        c = (np.floor(q[:, :2] / r) - self.at).astype(np.int64)
        shape = tuple(c.max(0) + 3)
        lo, hi = np.full(shape, np.inf, np.float32), np.full(shape, -np.inf, np.float32)
        np.minimum.at(lo, (c[:, 0], c[:, 1]), q[:, 2].astype(np.float32))
        np.maximum.at(hi, (c[:, 0], c[:, 1]), q[:, 2].astype(np.float32))
        from scipy import ndimage
        dz = dz + 1e-3                                      # the heights are kept as float32
        self.lo, self.hi = ndimage.minimum_filter(lo, 3) - dz, ndimage.maximum_filter(hi, 3) + dz
        self.n = np.zeros((shape[0] + 1, shape[1] + 1), np.int32)       # marked cells up to each corner
        self.n[1:, 1:] = (self.lo <= self.hi).cumsum(0).cumsum(1)

    def _cells(self, xy):
        c = np.floor(xy / self.r) - self.at
        return np.clip(c, 0, np.array(self.lo.shape) - 1).astype(np.int64)     # the outermost cells hold nothing

    def points(self, p):
        """Mask: the points that matter."""
        c = self._cells(p[:, :2])
        return (p[:, 2] >= self.lo[c[:, 0], c[:, 1]]) & (p[:, 2] <= self.hi[c[:, 0], c[:, 1]])

    def boxes(self, lo, hi):
        """Mask: the plan boxes that may hold such points."""
        a, b = self._cells(lo), self._cells(hi) + 1
        n = self.n
        return (n[b[:, 0], b[:, 1]] - n[a[:, 0], b[:, 1]] - n[b[:, 0], a[:, 1]] + n[a[:, 0], a[:, 1]]) > 0


class Walls:
    """The wall surfaces, to ask whether a wall stands over (or drops under) a point. They are sampled only where a
    question can reach: a big map's walls have 20 million sample points, and all of them in search trees took 3 GB."""

    def __init__(self, tri, wall):
        self.tri = tri[wall]
        a, b, c = (self.tri[:, k, :2] for k in range(3))         # faster than min(1) of three
        self.lo, self.hi = np.minimum(np.minimum(a, b), c), np.maximum(np.maximum(a, b), c)

    def reaches(self, xy, h, *dhs):
        """Mask: for each dh, wall surface at height h + dh (within BAND) within reach of xy (an ellipsoid: reach across,
        BAND up and down); reach grows with |dh| so a 60-degree cliff face, which leans back as it rises, still counts."""
        out = np.zeros(len(xy), bool)
        o = np.argsort(xy[:, 0], kind='stable')                  # in strips of the map, so the samples stay few
        for s in range(0, len(o) if len(self.tri) else 0, STRIP):
            q = o[s:s + STRIP]
            by = np.flatnonzero((self.hi[:, 0] >= xy[q[0], 0] - STRIP_PAD) & (self.lo[:, 0] <= xy[q[-1], 0] + STRIP_PAD))
            out[q] = self._strip(by, xy[q], h[q], dhs)
        return out

    def _strip(self, by, xy, h, dhs):
        """`reaches`, of the triangles `by` alone."""
        from scipy.spatial import cKDTree
        out = np.ones(len(xy), bool)
        rs = [COLUMN_SLACK + abs(dh) / np.tan(np.radians(WALL_MIN_DEG)) for dh in dhs]
        near = [_Near(np.c_[xy, h + dh], r, BAND) for dh, r in zip(dhs, rs)]
        some = by[np.any([n.boxes(self.lo[by], self.hi[by]) for n in near], axis=0)]
        for dh, r, pts in zip(dhs, rs, surface_samples(self.tri[some], wanted=[n.points for n in near])):
            if not len(pts):
                return np.zeros(len(xy), bool)
            k = r / BAND
            q = np.flatnonzero(out)
            tree = cKDTree(pts * [1, 1, k], balanced_tree=False, compact_nodes=False)
            d, _ = tree.query(np.c_[xy[q], (h[q] + dh) * k], distance_upper_bound=r)
            out[q] = np.isfinite(d)
        return out


def standing(walls, xy, h, tall):
    """Mask: a wall rises at least `tall` over (xy, h), with no gap at half of it either."""
    return walls.reaches(xy, h, tall / 2, tall)


class Surfaces:
    """Triangles in a search tree, to ask what surface lies under a plan point."""

    def __init__(self, tri, mask):
        self.T = tri[mask]
        lo, hi = self.T.min(axis=1), self.T.max(axis=1)
        pad = 1e-6 + 1e-5 * (hi - lo)                            # _heights takes a point a hair outside a triangle too
        self.tree = _tree(lo - pad, hi + pad)
        self.cells = np.floor(lo[:, :2] / CELL), np.floor(hi[:, :2] / CELL)
        self.hlo, self.hhi = lo[:, 2], hi[:, 2]

    def _blocks(self, q):
        """(point index, triangle index) of every triangle whose box holds each plan point, in blocks of whole points,
        in order, with at most PAIR_BLOCK pairs each (more only where one point alone has more)."""
        for s in range(0, len(q), QUERY):
            a, b = self.tree.query(shapely.points(q[s:s + QUERY]))
            c = np.floor(q[s:s + QUERY] / CELL)[a]
            ok = np.all((c >= self.cells[0][b]) & (c <= self.cells[1][b]), axis=1)
            a, b = a[ok], b[ok]
            end = np.r_[0, np.cumsum(np.bincount(a, minlength=1))]
            for i, j in _runs(np.diff(end)):
                if end[j] > end[i]:
                    yield a[end[i]:end[j]] + s, b[end[i]:end[j]]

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
    # corners at the very same place are one before the search: n of them would make n * n / 2 pairs
    _, first, at = np.unique(np.ascontiguousarray(V).view(f'V{V.itemsize * 3}').ravel(), return_index=True,
                             return_inverse=True)
    U = V[first]
    pr = cKDTree(U).query_pairs(CONTACT, output_type='ndarray')
    _, vid = connected_components(coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(len(U),) * 2),
                                  directed=False)
    vid = vid[at].reshape(-1, 3)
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
