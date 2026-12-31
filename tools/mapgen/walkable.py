"""The `collision` and `walkable` stages (SPEC-v1.md 6.2, 6.4).

`walkable` turns the bake and its flood (bake.py, reach.py) into geometry:

1. Each floor triangle samples the bake cells under it (every cell centre inside it plus its centroid) and looks up
   a reached span within ±climb of the triangle there. It is kept if at least half its samples hit, and takes their
   majority piece.
2. Per piece: the POC union (weld, closing, simplify, specks), intersected with the piece's cells grown by one cell,
   minus the wall-between-floors cells. Sub-area bakes give one `interior` per sub-area the same way.
   With reach off (zones with three or more maps) there is one union of every floor triangle instead: each part has
   the lowest level in it, and the floors over that come on top, one union per level.
   Floor the trim's `notfloor` ops or the editors' `exclude` remarks mark (notfloor.py) counts as not reached
   throughout, and summary.json's `notfloor` lists it.
3. Water triangles are kept if their water spans touch reached floor in 3D (within NEAR), or are reached (`wade`).
   The water at the bottom of a hollow touches no floor people reach. Where it lies open below the floor beside it, it is
   kept as `water_bed` (water_beds): neither floor nor `water`, and only the brief reads it.
4. Hidden edges: level-0 outline and inner edges under level-1+ pieces.
5. Edges: piece outlines with a `side` from what lies beyond, and inner edges from the span grid (unlinked
   neighbours more than climb apart; walls between floors at one height). Outline stretches along an inner edge
   are dropped.

Also writes `geometry/summary.json` (pieces, interiors, unreached components, water components) for the check.
"""
import os
import time

import numpy as np
import shapely
import shapely.affinity
import shapely.ops
from scipy import ndimage
from shapely.geometry import LineString, MultiLineString, MultiPolygon, Polygon, box
from shapely.ops import linemerge

from . import bake as B
from . import collision
from . import features as F
from . import notfloor as NF
from . import reach as R
from . import zonecut
from .bundle import feature, polygons, stable_id
from .frame import project
from .params import NEAR, floor_cos, over
from .raster import cover


def decode(bundle, client):
    """`collision` stage: the collision of the zone DAT and of the sub-area DATs its RID `m` records name, as the zone's cut
    has it (zonecut.py, SPEC 32)."""
    # The whole zone, every map's floors with their `map_id`: map_floor below and bake.area_ids choose the map's floors by
    # it, and the rest of the zone's collision stays, as what blocks the way. Of the sub-areas only the map's own are its.
    t0 = time.time()
    frame = bundle.frame()
    mine, tris = zonecut.part(bundle, client), zonecut.collision(bundle, client)
    collision.save(bundle.path('collision.npz'), tris)
    loaded = {k: os.path.relpath(client.path(collision.interior_file_id(k)), client.root) for k in mine['sub_areas']}
    frame['client']['sub_area_dats'] = {str(k): v for k, v in loaded.items()}
    frame['cut'] = {k: mine[k] for k in ('version', 'patch', 'input', 'whole')}
    bundle.write_json(frame, 'frame.json')
    bundle.log('collision', t0, triangles=len(tris['a']), placements=tris['pairs'], sub_areas=len(loaded),
               map_ids=','.join(map(str, sorted(set(tris['map_id'].tolist())))))
    return tris


def floor_mask(tris, params):
    return (tris['normal'][:, 2] >= floor_cos(params)) & ~tris['wall']


def projected(tris, frame, sel):
    """(N, 3, 2) map-unit triangles of the selected triangles."""
    out = []
    for k in ('a', 'b', 'c'):
        u, v = project(frame, tris[k][sel, 0], tris[k][sel, 1])
        out.append(np.stack([u, v], axis=1))
    return np.stack(out, axis=1)


def in_frame(tri2d, margin=0.0):
    """Triangles whose projected centroid lies on the 512 map image (drops distant scenery)."""
    c = tri2d.mean(axis=1)
    return (c[:, 0] >= -margin) & (c[:, 0] <= 512 + margin) & (c[:, 1] >= -margin) & (c[:, 1] <= 512 + margin)


def union_polygon(tri2d, params):
    """POC walkable_polygon: weld, union, closing, simplify, drop specks. Returns a MultiPolygon, largest first."""
    if not len(tri2d):
        return MultiPolygon()
    weld, close = params['weld'], params['close']
    polys = shapely.polygons(tri2d)
    polys = polys[shapely.area(polys) > 1e-9]                    # degenerate (vertical) triangles
    merged = shapely.union_all(shapely.buffer(polys, weld, quad_segs=2))
    merged = merged.buffer(close - weld, quad_segs=4).buffer(-close, quad_segs=4)  # closing; keeps convex corners
    merged = merged.simplify(params['simplify'], preserve_topology=True)
    return clean_polygons(merged, params['min_area'])


def clean_polygons(geom, min_area):
    clean = []
    for p in polygons(geom):
        if p.area < min_area:
            continue
        holes = [h for h in p.interiors if Polygon(h).area >= min_area]
        clean.append(Polygon(p.exterior, holes))
    return MultiPolygon(sorted(clean, key=lambda p: -p.area))


def map_floor(tris, frame):
    """(indices, projected triangles, off-frame count) of the map's floor triangles inside the frame (POC rule)."""
    params = frame['params']
    on_map = (tris['map_id'] == frame['map_id']) & floor_mask(tris, params)
    tri2d = projected(tris, frame, on_map)
    keep = in_frame(tri2d, params['frame_margin'])
    return np.flatnonzero(on_map)[keep], tri2d[keep], int((~keep).sum())


def poc_polygon(tris, frame):
    """All floor of the map (walkable, interiors and water) in one union: the POC's unfiltered geometry. Used by the
    check's POC-comparable row; separate unions per kind leave seams that a single union does not have."""
    _, tri2d, _ = map_floor(tris, frame)
    return union_polygon(tri2d, frame['params'])


def default_line_class(theme_kind, side='void'):
    """SPEC-v1 6.4 step 5: towns use wall_built for every side but water; elsewhere wall (cliff for field drops)."""
    if side == 'water':
        return 'water_edge'
    if theme_kind == 'town':
        return 'wall_built'
    if side == 'drop' and theme_kind == 'field':
        return 'cliff'
    return 'wall'


# ---- span lookups -----------------------------------------------------------------------------------------------

def nearest_in_columns(s, cols, i, j, h, target, limit=np.inf):
    """Per query: the `target` span in column (i, j) whose floor is nearest h, within limit; -1 if none."""
    lo, hi = cols.range(i, j)
    fh = cols.fh
    n = len(fh)
    best = np.full(len(lo), -1, np.int64)
    bestd = np.full(len(lo), np.inf)
    for off in range(int((hi - lo).max(initial=0))):
        p = lo + off
        q = np.minimum(p, n - 1)
        d = np.abs(fh[q] - h)
        m = (p < hi) & target[q] & (d <= limit) & (d < bestd)
        best[m], bestd[m] = q[m], d[m]
    return best


ASSIGN_TRIS = 1 << 16       # triangles whose samples are held at once: a large outdoor map has 30 million samples


def assign(s, tri3d, label, target, climb, min_share=0.1, cols=None):
    """Triangles to labels through their cell samples (a `target` span within climb of the triangle in the sample's
    column). Returns (majority label per triangle, -1 when under half the samples hit; hit share; and the
    (triangle, label) pairs that hold at least min_share of a kept triangle's samples). A large triangle that spans
    several pieces belongs to each of them; each piece's fill is clipped to its own cells afterwards."""
    cols, got = cols or R.Columns(s), []
    for a in range(0, max(len(tri3d), 1), ASSIGN_TRIS):
        out, share, pairs = _assign(s, tri3d[a:a + ASSIGN_TRIS], label, target, climb, min_share, cols)
        got.append((out, share, pairs + [a, 0]))
    return tuple(np.concatenate(x) for x in zip(*got))


def _assign(s, tri3d, label, target, climb, min_share, cols):
    org = (s['bmin'][0], s['bmin'][2])
    t, r, c, z = cover(tri3d[:, :, :2], tri3d[:, :, 2], (s['height'], s['width']), org, s['cs'], centroids=True)
    sp = nearest_in_columns(s, cols, c, r, z, target, climb)
    total = np.bincount(t, minlength=len(tri3d))
    hit = sp >= 0
    share = np.bincount(t[hit], minlength=len(tri3d)) / np.maximum(total, 1)
    out = np.full(len(tri3d), -1, np.int64)
    pairs = np.zeros((0, 2), np.int64)
    if hit.any():
        lab = label[sp[hit]].astype(np.int64)
        l0 = int(lab.min())
        n = int(lab.max()) - l0 + 1                 # one int64 key per (triangle, label), sorted as the pairs
        keys, cnt = np.unique(t[hit].astype(np.int64) * n + (lab - l0), return_counts=True)
        uniq = np.stack([keys // n, keys % n + l0], axis=1)
        order = np.lexsort((-cnt, uniq[:, 0]))
        uniq, cnt = uniq[order], cnt[order]
        first = np.r_[True, uniq[1:, 0] != uniq[:-1, 0]]
        out[uniq[first, 0]] = uniq[first, 1]
        keep = cnt >= np.maximum(1, min_share * total[uniq[:, 0]])
        pairs = uniq[keep]
    out[share < 0.5] = -1
    pairs = pairs[out[pairs[:, 0]] >= 0] if len(pairs) else pairs
    return out, share, pairs


# ---- cells to map-unit shapes -----------------------------------------------------------------------------------

class CellFrame:
    """Converts bake cells to map units. Cell (i, j) spans world x [x0 + i cs, + cs], n [n0 + j cs, + cs]."""

    def __init__(self, s, frame):
        self.x0, self.n0, self.cs = float(s['bmin'][0]), float(s['bmin'][2]), float(s['cs'])
        self.frame = frame
        self.mu = self.cs * frame['s']                 # one cell in map units

    def uv(self, i, j):
        """Map units of cell corner (i, j) (the corner at world x0 + i cs, n0 + j cs)."""
        return project(self.frame, self.x0 + np.asarray(i) * self.cs, self.n0 + np.asarray(j) * self.cs)

    def cell_of(self, u, v):
        """Cell (i, j) containing map-unit points."""
        r, s = self.frame['record'], self.frame['s']
        x = (np.asarray(u) + r['off_x']) / s
        n = -(np.asarray(v) + r['off_y']) / s
        return np.floor((x - self.x0) / self.cs).astype(np.int64), np.floor((n - self.n0) / self.cs).astype(np.int64)

    def mask_polygon(self, i, j, grow=0):
        """Union of the cells (i, j), dilated by `grow` cells, as polygons in map units."""
        if not len(i):
            return Polygon()
        i0, j0 = int(i.min()) - grow - 1, int(j.min()) - grow - 1
        m = np.zeros((int(j.max()) - j0 + grow + 2, int(i.max()) - i0 + grow + 2), bool)
        m[j - j0, i - i0] = True
        if grow:
            m = ndimage.binary_dilation(m, np.ones((3, 3), bool), iterations=grow)
        rects = []
        for row in np.flatnonzero(m.any(axis=1)):
            d = np.diff(np.r_[0, m[row].astype(np.int8), 0])
            for a, b_ in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)):
                rects.append(box(i0 + a, j0 + row, i0 + b_, j0 + row + 1))
        if not rects:
            return Polygon()
        return self.to_map(shapely.union_all(rects))

    def to_map(self, geom):
        """Cell-corner coordinates to map units (an affine map: u = s (x0 + i cs) - off_x, v = -s (n0 + j cs) - off_y)."""
        r, s = self.frame['record'], self.frame['s']
        return shapely.affinity.affine_transform(
            geom, [s * self.cs, 0, 0, -s * self.cs, s * self.x0 - r['off_x'], -s * self.n0 - r['off_y']])

    def border(self, i, j, d):
        """Map-unit segment of the border of cell (i, j) toward Recast direction d."""
        a, b_ = {0: ((i, j), (i, j + 1)), 2: ((i + 1, j), (i + 1, j + 1)),
                 3: ((i, j), (i + 1, j)), 1: ((i, j + 1), (i + 1, j + 1))}[d]
        return self.uv(*a), self.uv(*b_)


def merge_segments(segs, simplify, min_len):
    """Unit borders to merged, simplified lines, dropping lines shorter than min_len."""
    if not segs:
        return []
    merged = linemerge(MultiLineString([[tuple(map(float, a)), tuple(map(float, b))] for a, b in segs]))
    out = []
    for ln in (list(merged.geoms) if hasattr(merged, 'geoms') else [merged]):
        ln = ln.simplify(simplify)
        if ln.length >= min_len:
            out.append(ln)
    return out


# ---- inner edges ------------------------------------------------------------------------------------------------

class Obstacles:
    """Obstacle spans by column, heights in world yalms."""

    def __init__(self, s):
        key = s['oj'].astype(np.int64) * s['width'] + s['oi']
        order = np.argsort(key, kind='stable')
        self.key = key[order]
        self.bot = s['bmin'][1] + s['obot'][order] * s['ch']
        self.top = s['bmin'][1] + s['otop'][order] * s['ch']
        self.width = s['width']

    def blocking(self, i, j, f, climb, agent_height):
        """Per query: an obstacle in column (i, j) that rises more than climb above floor f, starting below f plus
        the agent height (fences, railings and walls; not beams overhead)."""
        out = np.zeros(len(f), bool)
        if not len(self.key):
            return out
        k = np.asarray(j, np.int64) * self.width + i
        lo, hi = np.searchsorted(self.key, k, 'left'), np.searchsorted(self.key, k, 'right')
        for off in range(int((hi - lo).max(initial=0))):
            q = np.minimum(lo + off, len(self.key) - 1)
            out |= (lo + off < hi) & (self.bot[q] < f + agent_height) & (self.top[q] > f + climb)
        return out

    def below(self, i, j, f, climb):
        out = np.zeros(len(f), bool)
        if not len(self.key):
            return out
        k = np.asarray(j, np.int64) * self.width + i
        lo, hi = np.searchsorted(self.key, k, 'left'), np.searchsorted(self.key, k, 'right')
        for off in range(int((hi - lo).max(initial=0))):
            q = np.minimum(lo + off, len(self.key) - 1)
            out |= (lo + off < hi) & (self.top[q] < f - climb)
        return out


def low_floor(s, cols, i, j, f, climb, agent_height):
    """Per query: a span in column (i, j) whose floor lies between climb and the agent height above f: the top of
    something too high to step onto and too low to pass under (a fence or kerb wall with a flat top)."""
    lo, hi = cols.range(i, j)
    fh = cols.fh
    out = np.zeros(len(f), bool)
    for off in range(int((hi - lo).max(initial=0))):
        q = np.minimum(lo + off, len(fh) - 1)
        out |= (lo + off < hi) & (fh[q] > f + climb) & (fh[q] < f + agent_height)
    return out


def border_key(i, j, d):
    return {0: (i - 1, j, 'x'), 2: (i, j, 'x'), 3: (i, j - 1, 'n'), 1: (i, j, 'n')}[d]


def inner_edges(s, sel, level, params, cols=None):
    """SPEC-v1 6.4 step 5 inner edges over the selected (reached dry) spans.

    (a) step: the span has no link toward a neighbour column that holds a selected span more than climb away (the
        nearest in height counts). The border is recorded once, from the lower floor's view (`rise`).
    (b) wall: the neighbour column holds an obstacle rising more than climb above this floor, and within 2 cells
        beyond it lies a selected span within climb of this floor. One line per wall, on its west or south face.

    Returns (edge records {i, j, d, level, side, h, type}, wall cells (i, j))."""
    climb, ah = params['climb'], params['agent_height']
    cols = cols or R.Columns(s)
    fh = cols.fh
    obst = Obstacles(s)
    idx = np.flatnonzero(sel)
    found = {}
    walls_i, walls_j = [], []
    for d, (di, dj) in enumerate(R.DIRS):
        p = idx[s['nbr'][idx, d] < 0]
        if not len(p):
            continue
        ni, nj = s['i'][p] + di, s['j'][p] + dj
        best = nearest_far(s, cols, ni, nj, fh[p], sel, climb)
        for k in np.flatnonzero(best >= 0):
            a, q = int(p[k]), int(best[k])
            low = a if fh[a] <= fh[q] else q
            key = border_key(int(s['i'][a]), int(s['j'][a]), d) + (min(a, q), max(a, q))
            found[key] = {'i': int(s['i'][a]), 'j': int(s['j'][a]), 'd': d, 'level': int(level[low]),
                          'side': 'rise', 'h': round(float(fh[low]), 2), 'type': 'step'}
        rest = p[best < 0]
        if not len(rest):
            continue
        ri, rj = s['i'][rest] + di, s['j'][rest] + dj
        blocks = obst.blocking(ri, rj, fh[rest], climb, ah) | low_floor(s, cols, ri, rj, fh[rest], climb, ah)
        beyond = np.zeros(len(rest), bool)
        for step in (2, 3):
            q = nearest_in_columns(s, cols, s['i'][rest] + di * step, s['j'][rest] + dj * step, fh[rest], sel, climb)
            beyond |= q >= 0
        w = blocks & beyond
        walls_i.append(ri[w])
        walls_j.append(rj[w])
        if d in (1, 2):
            for a in rest[w]:
                a = int(a)
                key = border_key(int(s['i'][a]), int(s['j'][a]), d) + (a, -1)
                found[key] = {'i': int(s['i'][a]), 'j': int(s['j'][a]), 'd': d, 'level': int(level[a]),
                              'side': 'rise', 'h': round(float(fh[a]), 2), 'type': 'wall'}
    wi = np.concatenate(walls_i) if walls_i else np.zeros(0, np.int64)
    wj = np.concatenate(walls_j) if walls_j else np.zeros(0, np.int64)
    if len(wi):
        cells = np.unique(np.stack([wi, wj], axis=1), axis=0)
        wi, wj = cells[:, 0], cells[:, 1]
    return list(found.values()), (wi, wj)


def snapped(ln, corners, tolerance):
    """shapely.snap of a line to the lines whose `corners` (N, 2) are given. With all of them 33/0 took over 15 minutes, so it gets those round
    the line: a line that takes a corner up may come near the next, so wider about until none it could take lies outside."""
    pad = 10 * tolerance
    while True:
        (x0, y0), (x1, y1) = np.array(ln.bounds[:2]) - pad, np.array(ln.bounds[2:]) + pad
        near = (corners[:, 0] >= x0) & (corners[:, 0] <= x1) & (corners[:, 1] >= y0) & (corners[:, 1] <= y1)
        if not near.any():
            return ln
        out = shapely.snap(ln, shapely.multipoints(corners[near]), tolerance)
        a, b, c, d = out.bounds
        if near.all() or min(a - x0, b - y0, x1 - c, y1 - d) > tolerance:
            return out
        pad *= 2


def nearest_far(s, cols, i, j, h, target, climb):
    """Per query: the target span in column (i, j) more than climb from h and nearest to it; -1 if none."""
    lo, hi = cols.range(i, j)
    fh = cols.fh
    n = len(fh)
    best = np.full(len(lo), -1, np.int64)
    bestd = np.full(len(lo), np.inf)
    for off in range(int((hi - lo).max(initial=0))):
        q = np.minimum(lo + off, n - 1)
        d = np.abs(fh[q] - h)
        m = (lo + off < hi) & target[q] & (d > climb) & (d < bestd)
        best[m], bestd[m] = q[m], d[m]
    return best


def wall_polygon(cf, wi, wj, min_area):
    """Wall-between-floors cells as polygons, components under min_area dropped (lamp posts, pillar slivers)."""
    if not len(wi):
        return Polygon()
    kept = [p for p in polygons(cf.mask_polygon(wi, wj)) if p.area >= min_area]
    return shapely.union_all(kept) if kept else Polygon()


# ---- outline sides ----------------------------------------------------------------------------------------------

def classify_sides(ring, s, sel, cf, params, inside_h, obst=None, cols=None):
    """Split a ring into runs with one `side` each: rise, drop, water or void (SPEC-v1 6.4 step 5).

    Points every cell along the ring look half a cell inward for the floor height (the selected span nearest
    inside_h) and 1.5 cells outward for what lies beyond."""
    climb, ah = params['climb'], params['agent_height']
    obst = obst or Obstacles(s)
    cols = cols or R.Columns(s)
    line = LineString(ring.coords)
    step = cf.mu
    count = max(int(line.length / step), 4)
    dist = np.linspace(0, line.length, count, endpoint=False)
    coords = np.asarray(line.coords)
    pts = along(coords, dist)
    nxt = along(coords, np.minimum(dist + step / 2, line.length))
    tan = nxt - pts
    tan /= np.maximum(np.linalg.norm(tan, axis=1, keepdims=True), 1e-9)
    normal = np.stack([tan[:, 1], -tan[:, 0]], axis=1)
    poly = Polygon(ring)
    test = pts + normal * step * 0.5
    normal[shapely.contains_xy(poly, test[:, 0], test[:, 1])] *= -1
    fh = cols.fh
    ii, ij = cf.cell_of(*(pts - normal * step * 0.5).T)
    q = nearest_in_columns(s, cols, ii, ij, np.full(len(pts), inside_h), sel)
    f = np.where(q >= 0, fh[np.maximum(q, 0)], inside_h)
    rise = np.zeros(len(pts), bool)
    drop = np.zeros(len(pts), bool)
    water = np.zeros(len(pts), bool)
    n = len(fh)
    for dist_out in (-0.5, 0.5, 1.5):          # the boundary cell itself (walls rasterize into it) and beyond
        oi, oj = cf.cell_of(*(pts + normal * step * dist_out).T)
        rise |= obst.blocking(oi, oj, f, climb, ah)
        drop |= obst.below(oi, oj, f, climb)
        lo, hi = cols.range(oi, oj)
        for off in range(int((hi - lo).max(initial=0))):
            qq = np.minimum(lo + off, n - 1)
            has = (lo + off < hi) & ~sel[qq]
            rise |= has & (fh[qq] > f + climb) & (fh[qq] < f + ah)
            drop |= has & (fh[qq] < f - climb)
            water |= has & (s['area'][qq] == B.AREA_WATER) & (fh[qq] <= f + climb)
    side = np.full(len(pts), 'void', object)
    side[drop] = 'drop'
    side[water] = 'water'
    side[rise] = 'rise'          # a wall between the floor and water is a wall
    side = smooth_runs(side, max(int(1.0 / step), 1))
    out = []
    start = 0
    for k in range(1, len(side) + 1):
        if k == len(side) or side[k] != side[start]:
            seg = shapely.ops.substring(line, dist[start], dist[k] if k < len(side) else line.length)
            if seg.geom_type == 'LineString' and seg.length > 0:
                out.append((str(side[start]), seg))
            start = k
    return out


def along(coords, dist):
    """The points at distances 0 <= dist <= length along a line: shapely.line_interpolate_point to the bit, but GEOS
    walks the line from its start for every distance, which is quadratic on a long ring (111's glacier)."""
    d = np.diff(coords, axis=0)
    seg = np.sqrt(d[:, 0] * d[:, 0] + d[:, 1] * d[:, 1])
    end = np.cumsum(seg)                            # summed in order, as GEOS sums them
    k = np.searchsorted(end, dist, 'right')         # the first segment that ends past the distance
    out = np.repeat(coords[-1:], len(dist), axis=0)  # past the last one: the line's end
    on = (k < len(seg)) & (dist > 0)
    k = k[on]
    with np.errstate(divide='ignore', invalid='ignore'):
        frac = (dist[on] - np.where(k > 0, end[k - 1], 0.0)) / seg[k]
    p0, p1 = coords[k], coords[k + 1]
    out[on] = np.where((frac <= 0)[:, None], p0, np.where((frac >= 1)[:, None], p1, (p1 - p0) * frac[:, None] + p0))
    out[dist <= 0] = coords[0]
    return out


def smooth_runs(side, minrun):
    """Runs shorter than minrun samples take the previous run's value (the next one's for the first run)."""
    side = side.copy()
    for _ in range(3):
        bounds = np.flatnonzero(np.r_[True, side[1:] != side[:-1], True])
        runs = list(zip(bounds[:-1], bounds[1:]))
        if len(runs) <= 1:
            break
        changed = False
        for k, (a, b_) in enumerate(runs):
            if b_ - a < minrun:
                src = runs[k - 1] if k > 0 else runs[k + 1]
                side[a:b_] = side[src[0]]
                changed = True
        if not changed:
            break
    return side


# ---- the stage --------------------------------------------------------------------------------------------------

def unique_id(seen, fid):
    if fid not in seen:
        seen.add(fid)
        return fid
    k = 2
    while f'{fid}.{k}' in seen:
        k += 1
    seen.add(f'{fid}.{k}')
    return f'{fid}.{k}'


SHALLOW = 8             # the terrain of shallow water; `water_terrain` is deep water
RIM = 12.0              # yalm: how far the floor people reach may be from the water of a hollow, over its side
BED_MIN = 2.0           # yalm²: a smaller patch is no bed
BED_MOST = 1000.0       # yalm²: a larger sheet of water is a lake, a river or the sea ...
BED_FAR = 6.0           # yalm: ... and sheets this near count as one
BED_GAP = 2.0           # yalm: patches of water this near are one hollow, such as on both sides of a root over it


def on_terrain(s, cols, tris, idx, climb):
    """The spans under the given triangles, as a mask."""
    out = np.zeros(len(s['y']), bool)
    if len(idx):
        t3 = tri3d_of(tris, idx)
        t, r, c, z = cover(t3[:, :, :2], t3[:, :, 2], (s['height'], s['width']), (s['bmin'][0], s['bmin'][2]), s['cs'], centroids=True)
        sp = nearest_in_columns(s, cols, c, r, z, np.ones(len(out), bool), climb)
        out[sp[sp >= 0]] = True
    return out


def open_above(s, tris, cells, low, high):
    """Which of the cells (span indices) have nothing of the collision between the heights `low` and `high` over their middle."""
    w = s['width']
    key = s['j'][cells].astype(np.int64) * w + s['i'][cells]
    keys, at = np.unique(key, return_inverse=True)
    x, n = R.centres({**s, 'i': s['i'][cells], 'j': s['j'][cells]})
    xy = np.stack([tris[k][:, :2] for k in 'abc'], axis=1)
    lo, hi = xy.min(axis=1), xy.max(axis=1)
    top = np.max([tris[k][:, 2] for k in 'abc'], axis=0)
    near = np.flatnonzero((hi[:, 0] >= x.min()) & (lo[:, 0] <= x.max()) & (hi[:, 1] >= n.min()) & (lo[:, 1] <= n.max()) & (top > low.min()))
    shut = np.zeros(len(cells), bool)
    order = np.argsort(at, kind='stable')
    first = np.searchsorted(at[order], np.arange(len(keys) + 1))
    for a in range(0, len(near), ASSIGN_TRIS):
        t3 = tri3d_of(tris, near[a:a + ASSIGN_TRIS])
        _, r, c, z = cover(t3[:, :, :2], t3[:, :, 2], (s['height'], w), (s['bmin'][0], s['bmin'][2]), s['cs'], centroids=False)
        k = r.astype(np.int64) * w + c
        p = np.minimum(np.searchsorted(keys, k), len(keys) - 1)
        hit = keys[p] == k
        p, z = p[hit], z[hit]
        for off in range(int(np.diff(first).max(initial=0))):          # cells one over the other: seldom more than one
            q = first[p] + off
            some = q < first[p + 1]
            q, zz = order[q[some]], z[some]
            shut[q[(zz > low[q]) & (zz < high[q])]] = True
    return ~shut


def water_beds(s, tris, idx, rc, reached_dry, frame, cols):
    """[(cells, terrain, height of the floor beside it, height of the water)] of the water at the bottom of hollows, each a patch that
    joins in plan (over BED_GAP): deep water, and shallow water (SHALLOW) that nobody reaches, in sheets of at most BED_MOST (joined over BED_FAR); a
    larger one is a lake, a river or the sea. Every cell lies more than a step under the nearest higher floor that people reach, which
    is at most RIM away, and nothing lies over it up to that floor: the data's water often runs on under the ground round a hollow. With reach off all dry
    floor counts as reached, so there a piece of floor that is mostly shallow water, and nobody steps to from other floor, is a bed too."""
    from scipy.spatial import cKDTree
    params = frame['params']
    fh, step, terrain, cell = cols.fh, over(params), tris['terrain'][idx], s['cs'] ** 2
    deep = s['area'] == B.AREA_WATER
    if deep.any():
        dry = np.ones((s['height'], s['width']), bool)
        dry[s['j'][deep], s['i'][deep]] = False
        sheets = ndimage.label(ndimage.distance_transform_edt(dry) * s['cs'] <= BED_FAR / 2, np.ones((3, 3)))[0]
        area = np.bincount(sheets[~dry]) * cell
        deep &= area[sheets[s['j'], s['i']]] <= BED_MOST if len(area) else False
    shallow = on_terrain(s, cols, tris, idx[(terrain == SHALLOW) & (tris['source'][idx] == 0)], params['climb']) & (s['area'] == B.AREA_FLOOR)
    if params['reach'] == 'off' and shallow.any():
        joined, size = R.components(s, reached_dry)
        wet = np.bincount(joined[shallow & (joined >= 0)], minlength=len(size)) >= 0.5 * np.maximum(size, 1)
        shallow &= (joined < 0) | wet[joined]
        reached_dry = reached_dry & ~shallow
    else:
        shallow &= ~reached_dry
    if shallow.any():
        joined, size = R.components(s, shallow)
        shallow &= size[joined] * cell <= BED_MOST
    at, ground = np.flatnonzero(deep | shallow), np.flatnonzero(reached_dry)
    if not len(at) or not len(ground):
        return []
    # the nearest floor in plan that is higher by more than a step, among the nearest few: a floor may run under the hollow too
    x, n = R.centres(s)
    dist, k = cKDTree(np.c_[x[ground], n[ground]]).query(np.c_[x[at], n[at]], k=min(8, len(ground)), distance_upper_bound=RIM)
    dist, k = dist.reshape(len(at), -1), k.reshape(len(at), -1)
    rise = np.where(np.isfinite(dist), fh[ground[np.minimum(k, len(ground) - 1)]] - fh[at][:, None], -np.inf)
    higher = rise > step
    some, col = higher.any(axis=1), higher.argmax(axis=1)
    at, rim = at[some], (fh[at] + rise[np.arange(len(at)), col])[some]
    if not len(at):
        return []
    clear = open_above(s, tris, at, fh[at] + step, rim + s['ch'])
    at, rim = at[clear], rim[clear]
    # one water over the other, as in sheets that make a hole look deep: the uppermost of each cell
    order = np.lexsort((-fh[at], R.cell_key(s, s['i'][at], s['j'][at])))
    first = np.r_[True, np.diff(R.cell_key(s, s['i'][at], s['j'][at])[order]) != 0][:len(order)]
    at, rim = at[order][first], rim[order][first]
    if not len(at):
        return []
    wide = int(round(BED_GAP / s['cs'] / 2))
    i, j = s['i'][at] - s['i'][at].min() + wide, s['j'][at] - s['j'][at].min() + wide
    grid = np.ones((int(j.max()) + 1 + wide, int(i.max()) + 1 + wide), bool)
    grid[j, i] = False
    patch = ndimage.label(ndimage.distance_transform_edt(grid) <= wide, np.ones((3, 3)))[0][j, i]
    out = []
    for c in np.flatnonzero(np.bincount(patch) * cell >= BED_MIN):
        q = patch == c
        out.append((at[q], params['water_terrain'] if deep[at[q]].mean() >= 0.5 else SHALLOW, float(np.median(rim[q])), float(np.median(fh[at[q]]))))
    return out


def tri3d_of(tris, idx):
    return np.stack([tris['a'][idx], tris['b'][idx], tris['c'][idx]], axis=1)


def tri_area(t2):
    e1, e2 = t2[:, 1] - t2[:, 0], t2[:, 2] - t2[:, 0]
    return np.abs(e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0]) / 2


def h_range(t3):
    return [round(float(t3[:, :, 2].min()), 2), round(float(t3[:, :, 2].max()), 2)] if len(t3) else None


def lines_of(geom):
    if geom.is_empty:
        return []
    parts = list(geom.geoms) if hasattr(geom, 'geoms') else [geom]
    return [p for p in parts if p.geom_type == 'LineString']


def nearest_piece(tri2d, piece_of):
    """With reach off, floor triangles that hit no span (low headroom, merged columns) join the piece of the nearest
    assigned triangle, so the walkable area stays the POC's."""
    from scipy.spatial import cKDTree
    have = piece_of >= 0
    if have.all() or not have.any():
        return piece_of
    c = tri2d.mean(axis=1)
    _, k = cKDTree(c[have]).query(c[~have])
    out = piece_of.copy()
    out[~have] = piece_of[have][k]
    return out


def level_of_piece(rc, sel):
    """Each piece's level (all its spans share one after the cleanup; the majority is taken to be safe)."""
    p, lev = rc['main_piece'][sel], rc['main_level'][sel]
    out = np.zeros(int(p.max(initial=-1)) + 1, np.int64)
    if len(p):
        p0, l0 = int(p.min()), int(lev.min())
        n = int(lev.max()) - l0 + 1                 # one int64 key per (piece, level), sorted as the pairs
        keys, cnt = np.unique((p.astype(np.int64) - p0) * n + (lev - l0), return_counts=True)
        pairs = np.stack([keys // n + p0, keys % n + l0], axis=1)
        order = np.lexsort((-cnt, pairs[:, 0]))
        pairs = pairs[order]
        first = np.r_[True, pairs[1:, 0] != pairs[:-1, 0]]
        out[pairs[first, 0]] = pairs[first, 1]
    return out


def piece_polygons(pairs, piece_of, pieces, levels, tri2d, reach_off, params):
    """Yields (piece, level, triangle mask, piece cells, polygon). `levels`: each piece's level. With reach on, one
    union per piece. With reach off, one union of every floor triangle, as the POC draws it (its closing bridges the
    seams between pieces and levels): each part has the lowest level that lies in it, and goes to that level's piece
    with most triangles there. The floors above it in the part (a bridge, a storey over it) come as well, one union per
    level, on top of it: the part itself loses nothing to them."""
    if not reach_off:
        for p in sorted(set(pairs[:, 1].tolist())):
            sel = np.zeros(len(piece_of), bool)
            sel[pairs[pairs[:, 1] == p, 0]] = True
            poly = union_polygon(tri2d[sel], params)
            if not poly.is_empty:
                yield p, int(levels[p]), sel, pieces == p, poly
        return
    on = piece_of >= 0
    if not on.any():
        return
    level = np.where(on, levels[np.maximum(piece_of, 0)], -1)
    cent = shapely.points(tri2d.mean(axis=1))
    owner = {}

    def give(part, among):
        inside = among & shapely.contains(part, cent)
        ps = piece_of[inside] if inside.any() else piece_of[among]
        p = int(np.bincount(ps).argmax())
        owner.setdefault((int(levels[p]), p), []).append(part)
    for part in union_polygon(tri2d[on], params).geoms:
        inside = on & shapely.contains(part, cent)
        here = sorted(set(level[inside].tolist())) or [int(level[on].min())]
        give(part, (inside if inside.any() else on) & (level == here[0]))
        for lev in here[1:]:
            mine = inside & (level == lev)
            for upper in union_polygon(tri2d[mine], params).geoms:
                give(upper, mine)
    for (lev, p), parts in sorted(owner.items()):
        yield p, lev, on & (piece_of == p), pieces == p, MultiPolygon(parts)


class FloorNear:
    """Is there reached floor at a map point within a height range? Reached span centres in a KD tree."""

    def __init__(self, s, reached, frame, radius):
        from scipy.spatial import cKDTree
        x, n = R.centres(s)
        self.h = R.floor_h(s)[reached]
        self.tree = cKDTree(np.stack([x[reached], n[reached]], axis=1)) if reached.any() else None
        self.frame, self.radius = frame, radius

    def __call__(self, u, v, lo, hi):
        if self.tree is None:
            return False
        r, s = self.frame['record'], self.frame['s']
        x, n = (u + r['off_x']) / s, -(v + r['off_y']) / s
        k = self.tree.query_ball_point((x, n), self.radius)
        return bool(len(k)) and bool(((self.h[k] >= lo) & (self.h[k] <= hi)).any())


def cut_edges(edges, cuts, floor_at, seen, min_len=0.05, min_cut=0.25):
    """SPEC-v1 6.4 step 6: the part of an edge line inside a door or exit cut, running along the opening's width and
    lying at its floor height, becomes its own edge with line_class `door` or `exit` and the id `door.<rid>` or
    `exit.<rid>`; the rest of the line keeps its class. Returns the new edge list and the cut length per kind."""
    out, lengths = [], {}
    for e in edges:
        ln, p = e['geometry'], e['properties']
        taken = []
        for c in cuts:
            if not ln.intersects(c.poly):
                continue
            segs = [LineString(pq) for part in lines_of(ln.intersection(c.poly))
                    for pq in zip(part.coords[:-1], part.coords[1:])]
            segs = [g for g in segs if F.along(g, c.axis)]       # per segment: a U of cap and sides keeps the cap
            for part in lines_of(shapely.line_merge(shapely.union_all(segs))) if segs else []:
                if part.length < min_cut:
                    continue
                mid = part.interpolate(0.5, normalized=True)
                if floor_at(mid.x, mid.y, *c.h_range):
                    taken.append((c, part))
        if not taken:
            out.append(e)
            continue
        rest = ln.difference(shapely.union_all([part for _, part in taken]).buffer(1e-4))
        for piece in lines_of(shapely.line_merge(rest)):
            if piece.length >= min_len:
                out.append(feature(unique_id(seen, stable_id('edge', p['level'], piece)), p['kind'], piece,
                                   **{k: v for k, v in p.items() if k != 'kind'}))
        for c, part in taken:
            props = {k: v for k, v in p.items() if k != 'kind'}
            props.update(line_class=c.kind, cut=c.kind, rid=c.rid, was=p['line_class'])
            out.append(feature(unique_id(seen, f'{c.kind}.{c.rid}'), p['kind'], part, **props))
            lengths[c.kind] = round(lengths.get(c.kind, 0.0) + part.length, 2)
    return out, lengths


def build(bundle):
    t0 = time.time()
    frame = bundle.frame()
    params = frame['params']
    theme = params['theme_kind']
    climb = params['climb']
    tris = collision.load(bundle.path('collision.npz'))
    main = B.load_spans(bundle.path('nav', 'main.spans.npz'))
    rc = R.load(bundle)
    cf = CellFrame(main, frame)
    cols = R.Columns(main)                          # the main bake's lookups, for every step below
    idx, tri2d, off_frame = map_floor(tris, frame)
    source, terrain = tris['source'][idx], tris['terrain'][idx]
    water = terrain == params['water_terrain']
    fh = cols.fh
    seen = set()
    feats, edges = [], []
    off, listed = NF.by_bake(bundle)                  # what the trim and the notes say is not floor (notfloor.py)
    off_main = off.get('main', np.zeros(len(fh), bool))
    summary = {'pieces': [], 'interiors': [], 'unreached': [], 'water': [], 'notfloor': listed}

    # 1-2. pieces
    zsel = np.flatnonzero((source == 0) & ~water)
    zt3 = tri3d_of(tris, idx[zsel])
    reached_dry = rc['main_reached'] & (main['area'] == B.AREA_FLOOR) & ~off_main
    piece_of, _, pairs = assign(main, zt3, rc['main_piece'], reached_dry, climb, cols=cols)
    reach_off = params['reach'] == 'off'
    if reach_off:
        piece_of = nearest_piece(tri2d[zsel], piece_of)
        if off_main.any():
            piece_of[assign(main, zt3, np.zeros(len(fh), np.int64), off_main, climb, cols=cols)[0] >= 0] = -1
        pairs = np.stack([np.arange(len(piece_of)), piece_of], axis=1)[piece_of >= 0]
    summary['triangles'] = {'floor': int(len(zsel)), 'kept': int((piece_of >= 0).sum()),
                            'dropped': int((piece_of < 0).sum()), 'off_frame': off_frame}
    kept = piece_of >= 0
    piece_levels = level_of_piece(rc, reached_dry)
    un = rc['main_unreached']                         # the floor nobody reaches, in large pieces: heights.py keeps its height
    beyond = (assign(main, zt3, un, un >= 0, climb, cols=cols)[0] >= 0) & ~kept if (un >= 0).any() else np.zeros(len(zsel), bool)
    np.savez_compressed(bundle.path('geometry', 'kept.npz'), tri=idx[zsel][kept], piece=piece_of[kept],
                        level=piece_levels[piece_of[kept]], unreached=idx[zsel][beyond])
    edge_recs, (wi, wj) = inner_edges(main, reached_dry, rc['main_level'], params, cols)
    walls = wall_polygon(cf, wi, wj, params['min_wall'])
    pieces = np.where(off_main, -1, rc['main_piece'])
    by_level = {}
    for p, lev, sel, cells, poly in piece_polygons(pairs, piece_of, pieces, piece_levels, tri2d[zsel], reach_off,
                                                  params):
        if not reach_off:       # with reach off every floor triangle counts (the POC polygon, SPEC-v1 6.4 tests)
            poly = poly.intersection(cf.mask_polygon(main['i'][cells], main['j'][cells], grow=1))
        poly = clean_polygons(poly.difference(walls), params['min_area'])
        if poly.is_empty:
            continue
        hs = [round(float(fh[cells].min()), 2), round(float(fh[cells].max()), 2)]
        for part in poly.geoms:
            fid = unique_id(seen, stable_id('walkable', lev, part))
            feats.append(feature(fid, 'walkable', part, level=lev, piece=p, h=hs))
            by_level.setdefault(lev, []).append(part)
        summary['pieces'].append({'piece': p, 'level': lev, 'area_u2': round(poly.area, 1), 'h': hs,
                                  'cells': int(cells.sum()), 'triangles': int(sel.sum()),
                                  'bbox': [round(v, 1) for v in poly.bounds]})

    # 3. water: kept where its spans touch reached floor in 3D or are reached (wade)
    wsel = np.flatnonzero((source == 0) & water)
    if len(wsel):
        wt3 = tri3d_of(tris, idx[wsel])
        comp_of, _, _ = assign(main, wt3, rc['main_water'], main['area'] == B.AREA_WATER, climb, cols=cols)
        touch_comp = {int(c) for c in np.unique(rc['main_water'][rc['main_water_touch']]) if c >= 0}
        for c in sorted(set(comp_of[comp_of >= 0].tolist())):
            sel = comp_of == c
            poly = union_polygon(tri2d[wsel[sel]], params)
            if poly.is_empty:
                continue
            touches = c in touch_comp
            hs = h_range(wt3[sel])
            summary['water'].append({'component': c, 'area_u2': round(poly.area, 1), 'h': hs, 'touches': touches,
                                     'bbox': [round(v, 1) for v in poly.bounds]})
            if touches:
                for part in poly.geoms:
                    fid = unique_id(seen, stable_id('water', 0, part))
                    feats.append(feature(fid, 'water', part, level=0, component=c, h=hs))

    # the water at the bottom of hollows, a kind of its own: nothing that asks for floor or for water gets it
    for c, (cells, code, rim, level) in enumerate(sorted(water_beds(main, tris, idx, rc, reached_dry, frame, cols), key=lambda b: -len(b[0]))):
        poly = clean_polygons(cf.mask_polygon(main['i'][cells], main['j'][cells]).simplify(cf.mu), 0)
        hs = [round(float(fh[cells].min()), 2), round(float(fh[cells].max()), 2)]
        for part in poly.geoms:
            fid = unique_id(seen, stable_id('water_bed', 0, part))
            feats.append(feature(fid, 'water_bed', part, level=0, component=c, h=hs, terrain=code, rim=round(rim, 2), water=round(level, 2)))

    # interiors, one bake per sub-area
    for sa in sorted(set(source[source > 0].tolist())):
        if not bundle.exists('nav', f'sa{sa}.spans.npz'):
            continue
        s = B.load_spans(bundle.path('nav', f'sa{sa}.spans.npz'))
        sel = source == sa
        t3 = tri3d_of(tris, idx[sel])
        rd = rc[f'sa{sa}_reached'] & (s['area'] != 0)
        if f'sa{sa}' in off and (rd & off[f'sa{sa}']).any():
            rd &= ~off[f'sa{sa}']
            if not rd.any():
                continue                             # the whole room is not floor
        lab, _, _ = assign(s, t3, np.zeros(len(s['y']), np.int64), rd, climb)
        keep = lab >= 0
        poly = union_polygon(tri2d[sel][keep], params)
        hs = h_range(t3[keep])
        # G6: interior floor that duplicates reached street floor (same place, within NEAR), not just 2D overlap
        _, dup, _ = assign(main, t3[keep], np.zeros(len(main['y']), np.int64), reached_dry, NEAR, cols=cols)
        summary['interiors'].append({'sub_area': int(sa), 'reached_spans': int(rd.sum()),
                                     'triangles': int(sel.sum()), 'kept': int(keep.sum()),
                                     'area_u2': round(poly.area, 1), 'h': hs,
                                     'same_floor_u2': round(float((tri_area(tri2d[sel][keep]) * dup).sum()), 2)})
        for part in poly.geoms:
            fid = unique_id(seen, stable_id('interior', 0, part))
            feats.append(feature(fid, 'interior', part, level=0, sub_area=int(sa), h=hs))

    # unreached components (candidates in step 4)
    for c in range(int(un.max(initial=-1)) + 1):
        cells = un == c
        poly = cf.mask_polygon(main['i'][cells], main['j'][cells]).simplify(cf.mu)
        ct = poly.centroid
        if poly.is_empty or not (0 <= ct.x <= 512 and 0 <= ct.y <= 512):
            continue
        hs = [round(float(fh[cells].min()), 2), round(float(fh[cells].max()), 2)]
        summary['unreached'].append({'component': c, 'area_u2': round(poly.area, 1), 'h': hs,
                                     'bbox': [round(v, 1) for v in poly.bounds]})
        for part in polygons(poly):
            fid = unique_id(seen, stable_id('unreached', 0, part))
            feats.append(feature(fid, 'unreached', part, level=0, component=c, h=hs, area_u2=round(part.area, 1)))

    # 5. edges: inner edges from the span grid, then outlines minus their stretches along inner edges
    groups = {}
    for e in edge_recs:
        groups.setdefault((e['level'], e['side'], e['type']), []).append(cf.border(e['i'], e['j'], e['d']))
    inner_lines = [(lev, side, typ, ln) for (lev, side, typ), segs in sorted(groups.items())
                   for ln in merge_segments(segs, params['simplify'], params['min_inner_edge'])]
    near_inner = shapely.union_all([ln for *_, ln in inner_lines]).buffer(cf.mu + params['close']) \
        if inner_lines else Polygon()
    obst = Obstacles(main)
    outline_all = []
    for f in [f for f in feats if f['properties']['kind'] == 'walkable']:
        p = f['properties']
        cells = (pieces == p['piece']) & reached_dry
        inside_h = float(np.median(fh[cells]))
        for ring in [f['geometry'].exterior, *f['geometry'].interiors]:
            for side, seg in classify_sides(ring, main, cells, cf, params, inside_h, obst, cols):
                outline_all.append(seg)
                for ln in lines_of(seg.difference(near_inner)):
                    if ln.length < params['min_inner_edge'] / 2:
                        continue
                    fid = unique_id(seen, stable_id('edge', p['level'], ln))
                    edges.append(feature(fid, 'outline', ln, level=p['level'], piece=p['piece'], side=side,
                                         line_class=default_line_class(theme, side)))
    outlines = shapely.union_all(outline_all) if outline_all else LineString()
    corners = shapely.get_coordinates(outlines)
    for lev, side, typ, ln in inner_lines:
        ln = snapped(ln, corners, cf.mu)
        fid = unique_id(seen, stable_id('edge', lev, ln))
        edges.append(feature(fid, 'inner', ln, level=lev, side=side, inner=typ,
                             line_class=default_line_class(theme, side)))

    # 6. doors and zone lines cut the edges, inner edges included
    summary['cuts'] = {}
    if bundle.exists('geometry', 'features.geojson'):
        cuts = F.cuts_from_features(frame, bundle.read_features('geometry', 'features.geojson'), NEAR)
        at = FloorNear(main, reached_dry, frame, 2 * params['cell_size'])
        edges, summary['cuts'] = cut_edges(edges, cuts, at, seen)

    # 4. hidden edges: level-0 outline and inner edges under level-1+ pieces
    upper = shapely.union_all([g for lev, gs in by_level.items() if lev > 0 for g in gs] or [Polygon()])
    lower = shapely.union_all(by_level.get(0) or [Polygon()])
    if not upper.is_empty and not lower.is_empty:
        under = shapely.union_all([lower.boundary] + [ln for lev, _, _, ln in inner_lines if lev == 0])
        for ln in lines_of(shapely.line_merge(under.intersection(upper))):
            if ln.length >= params['min_inner_edge']:
                fid = unique_id(seen, stable_id('hidden', 0, ln))
                feats.append(feature(fid, 'hidden_edge', ln, level=0))

    bundle.write_features(feats, 'geometry', 'walkable.geojson')
    bundle.write_features(edges, 'geometry', 'edges.geojson')
    frame['levels'] = []
    for lev in sorted(by_level):
        ps = [p for p in summary['pieces'] if p['level'] == lev]
        frame['levels'].append({'level': lev, 'h': [min(p['h'][0] for p in ps), max(p['h'][1] for p in ps)],
                                'area_u2': round(sum(g.area for g in by_level[lev]), 1), 'pieces': len(ps)})
    frame.pop('notfloor', None)
    if listed:
        frame['notfloor'] = NF.digest(listed)         # which ops this walkable.geojson was made with (NF.out_of_date)
    bundle.write_json(frame, 'frame.json')
    summary['levels'] = frame['levels']
    summary['inner_edges_u'] = {t: round(sum(ln.length for _, _, tt, ln in inner_lines if tt == t), 1)
                                for t in ('step', 'wall')}
    summary['wall_cells_u2'] = round(walls.area, 1)
    bundle.write_json(summary, 'geometry', 'summary.json')
    bundle.log('walkable', t0, pieces=len(summary['pieces']), levels=len(frame['levels']),
               interiors=len(summary['interiors']), unreached=len(summary['unreached']),
               water=len(summary['water']), **{f'tri_{k}': v for k, v in summary['triangles'].items()},
               edges=len(edges), inner=len(inner_lines))
    return feats, edges
