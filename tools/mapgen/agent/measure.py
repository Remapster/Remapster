"""Measure and trace the height map of a layer (SPEC 22: tracing is allowed).

    python measure.py outline <u0> <v0> <u1> <v1> [--layer L] [--tol 0.5] [--climb C] [--at U V] [--min-area 4]
    python measure.py line    <u0> <v0> <u1> <v1> [--layer L] [--climb C]
    python measure.py profile <u0> <v0> <u1> <v1> [--layer L[,L...]|all] [--n N] [--json]
    python measure.py treads  <u0> <v0> <u1> <v1> [--layer L] [--every PX] [--curved] [--id flight.NAME]
                              [--into out/decor.svg --area AREA] [--json]

outline  the floors in the box as straight runs. A floor is a stretch of the height map whose neighbouring pixels differ
         by at most --climb yalm (default: the frame's climb), so its outline runs along walls, ledges and the edge of
         what the layer shows. Each floor over --min-area yalm² (or only the one under --at U V) is printed with its
         heights, area and box, then its outline and holes (over --min-area) as straight runs simplified at --tol yalm: from and to in
         px, length in yalm, bearing in degrees (0 east, 90 south) and residual, the farthest the height map's
         edge strays from the run, in yalm. Runs along the box's border are marked: the floor goes on past the box.
         Last comes an SVG path of the outline, on whole px. The runs are a measurement: choose which to keep, join
         and straighten, the way the game map draws the place.
line     the heights along a line, as stretches of floor (neighbouring samples within --climb) with where each starts
         and ends, its height range, and the steps between them.
profile  the height of each layer at N + 1 points evenly along a line (default 20 steps; `--layer all` or several
         layers, comma-separated): the place along the line, how far along it is in yalm, and each layer's height
         (- where the layer shows nothing).
treads   the treads of a flight of stairs in a box (the flight and as little else as you can): a plane fitted to
         the layer's heights in the box gives the way it climbs; the treads run square to it every --every px (at
         least 8) across the stretch that climbs, each cut to the drawn floor (floors, rooms and context of
         drawing.svg, as decorcheck counts it) and to the box. --curved follows the height contours instead, for a
         flight that turns or fans: each tread is a straight piece of a contour, square to the climb where it lies.
         Each tread is then checked as decorcheck checks it (the plane fitted round its middle: at least 0.1 yalm
         per yalm, its normal within 15 degrees of the climb, on the drawn floor) and dropped when it fails. Prints
         each tread and its measures, then the flight as SVG for the `stairs` layer; with --into and --area it
         writes the flight into that area group of an out/ file instead; a flight of the same --id is replaced (where
         it is, without --area).

Treads read drawing.svg through svgq.py (beside this file), out/drawing.svg first when there is one.

Coordinates are px of the 2048 px map, as in drawing.svg (u east, v south). Reads only files in this folder: the
height maps (heightmap.<L>.webp and their sidecars) and frame.json. Needs numpy, scipy and shapely.
"""
import argparse
import json
import math
import os
import sys

sys.dont_write_bytecode = True                    # no __pycache__ in the sandbox
import numpy as np                                # noqa: E402

import ximap                                      # noqa: E402  (beside this file)

FLAT_SLOPE = 0.1                                  # yalm per yalm: decorcheck's flat floor under a tread
TREAD_ANGLE = 15.0                                # degrees: decorcheck's most a tread's normal may be off the climb
TREAD_NEAR = 1.5                                  # yalm: decorcheck's widest strip either side of a tread
ON_FLOOR = 0.9                                    # share of a tread on the drawn floor

HERE = os.path.dirname(os.path.abspath(__file__))


def frame():
    with open(os.path.join(HERE, 'frame.json'), encoding='utf-8') as fh:
        return json.load(fh)


def sidecar(name):
    with open(os.path.join(HERE, f'{name}.json'), encoding='utf-8') as fh:
        return json.load(fh)


def heights(layer, u0, v0, u1, v1):
    """(height in yalm with NaN where the layer shows nothing, image pixels per px, (u, v) of pixel (0, 0)'s corner)."""
    name = f'heightmap.{layer}'
    side = sidecar(name)
    k = side['size'][0] / ximap.SIZE
    x, y = math.floor(u0 * k), math.floor(v0 * k)
    arr = ximap.read_window(HERE, name, x, y, max(1, round((u1 - u0) * k)), max(1, round((v1 - v0) * k)), side)
    h = side['height']
    f = h['min'] + arr[..., 0].astype(float) / 255 * (h['max'] - h['min'])
    f[arr[..., 3] == 0] = np.nan
    return f, k, (math.floor(u0 * k) / k, math.floor(v0 * k) / k)


def floors(f, climb):
    """Labels of the floors: 4-connected pixels whose heights differ by at most `climb`; -1 where there is nothing."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    rows, cols = f.shape
    ids = np.arange(f.size).reshape(f.shape)
    a, b = [], []
    for p, q, ip, iq in ((f[:, :-1], f[:, 1:], ids[:, :-1], ids[:, 1:]), (f[:-1], f[1:], ids[:-1], ids[1:])):
        ok = np.abs(p - q) <= climb                   # False where either is NaN
        a.append(ip[ok])
        b.append(iq[ok])
    a, b = np.concatenate(a), np.concatenate(b)
    _, lab = connected_components(coo_matrix((np.ones(len(a)), (a, b)), shape=(f.size, f.size)), directed=False)
    lab = lab.reshape(f.shape)
    lab[~np.isfinite(f)] = -1
    return lab


def mask_polygon(mask, k, origin):
    """The pixels of a mask as a polygon in px: one box per run of pixels in a row, joined."""
    import shapely
    boxes = []
    for r in range(mask.shape[0]):
        row = np.concatenate(([0], mask[r].astype(np.int8), [0]))
        d = np.diff(row)
        for s, e in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
            boxes.append(shapely.box(origin[0] + s / k, origin[1] + r / k, origin[0] + e / k, origin[1] + (r + 1) / k))
    return shapely.union_all(boxes)


def simplify(pts, eps):
    """Indices of the points Douglas-Peucker keeps from an open polyline."""
    keep = {0, len(pts) - 1}
    stack = [(0, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        if j <= i + 1:
            continue
        d = seg_dist(pts[i + 1:j], pts[i], pts[j])
        m = int(np.argmax(d))
        if d[m] > eps:
            keep.add(i + 1 + m)
            stack += [(i, i + 1 + m), (i + 1 + m, j)]
    return sorted(keep)


def seg_dist(p, a, b):
    ab = b - a
    n = ab @ ab
    t = np.clip(((p - a) @ ab) / n, 0, 1) if n else np.zeros(len(p))
    return np.hypot(*(p - (a + t[:, None] * ab)).T)


def runs(ring, eps):
    """A closed ring as straight runs: [(start, end, residual)], the residual the farthest a ring point between
    them lies from the run."""
    pts = np.asarray(ring.coords)[:-1]
    if len(pts) < 3:
        return []
    far = int(np.argmax(np.hypot(*(pts - pts[0]).T)))   # split the ring at its two far ends
    out = []
    for part in (np.vstack([pts[:far + 1]]), np.vstack([pts[far:], pts[:1]])):
        idx = simplify(part, eps)
        for i, j in zip(idx[:-1], idx[1:]):
            res = seg_dist(part[i:j + 1], part[i], part[j]).max() if j > i + 1 else 0.0
            out.append((part[i], part[j], res))
    return out


def outline(a):
    from shapely.geometry import Polygon
    s = frame()['px_per_yalm']
    climb = a.climb if a.climb is not None else frame()['params']['climb']
    u0, v0, u1, v1 = a.box
    f, k, origin = heights(a.layer, u0, v0, u1, v1)
    lab = floors(f, climb)
    want = None
    if a.at:
        c, r = int((a.at[0] - origin[0]) * k), int((a.at[1] - origin[1]) * k)
        if not (0 <= r < f.shape[0] and 0 <= c < f.shape[1]) or lab[r, c] < 0:
            raise SystemExit(f'--at {a.at[0]} {a.at[1]}: no floor there in layer {a.layer}')
        want = lab[r, c]
    ids, counts = np.unique(lab[lab >= 0], return_counts=True)
    order = [i for _, i in sorted(zip(-counts, ids)) if want is None or i == want]
    eps = a.tol * s
    edge = 0.5 / k
    print(f'layer {a.layer}, box {u0:g} {v0:g} {u1:g} {v1:g}, climb {climb} yalm, runs simplified at {a.tol} yalm '
          f'({s:g} px per yalm)')
    shown = small = 0
    for n, i in enumerate(order):
        m = lab == i
        area = m.sum() / (k * k) / (s * s)
        if want is None and area < a.min_area:
            small += 1
            continue
        shown += 1
        poly = mask_polygon(m, k, origin)
        hv = f[m]
        b = poly.bounds
        print(f'\nfloor {n + 1}: {np.nanmin(hv):.1f} to {np.nanmax(hv):.1f} yalm (median {np.nanmedian(hv):.1f}), '
              f'{area:.1f} yalm², box {b[0]:.0f} {b[1]:.0f} {b[2]:.0f} {b[3]:.0f}')
        paths, posts = [], 0
        for p in getattr(poly, 'geoms', [poly]):
            holes = [r for r in p.interiors if Polygon(r).area >= a.min_area * s * s]
            posts += len(p.interiors) - len(holes)
            for kind, ring in [('outline', p.exterior)] + [('hole', r) for r in holes]:
                rs = runs(ring, eps)
                if not rs:
                    continue
                print(f'  {kind}: from -> to (px), length (yalm), bearing (°), residual (yalm)')
                for p0, p1, res in rs:
                    border = (all(abs(x - u0) < edge for x in (p0[0], p1[0])) or all(abs(x - u1) < edge for x in (p0[0], p1[0]))
                              or all(abs(y - v0) < edge for y in (p0[1], p1[1])) or all(abs(y - v1) < edge for y in (p0[1], p1[1])))
                    d = p1 - p0
                    print(f'    ({p0[0]:.1f}, {p0[1]:.1f}) -> ({p1[0]:.1f}, {p1[1]:.1f})  {math.hypot(*d) / s:5.1f}  '
                          f'{math.degrees(math.atan2(d[1], d[0])) % 360:5.1f}  {res / s:4.2f}'
                          + ('  box edge' if border else ''))
                paths.append('M' + ' L'.join(f'{q[0]:.0f},{q[1]:.0f}' for q, _, _ in rs) + ' Z')
        if posts:
            print(f'  {posts} holes under {a.min_area} yalm² left out (posts, planters)')
        print(f'  d="{" ".join(paths)}"')
    print(f'\n{shown} floors shown' + (f', {small} under {a.min_area} yalm² left out' if small else ''))


def line(a):
    s = frame()['px_per_yalm']
    climb = a.climb if a.climb is not None else frame()['params']['climb']
    u0, v0, u1, v1 = a.box
    name = f'heightmap.{a.layer}'
    side = sidecar(name)
    k = side['size'][0] / ximap.SIZE
    n = max(2, int(math.hypot(u1 - u0, v1 - v0) * k) + 1)
    t = np.linspace(0, 1, n)
    us, vs = u0 + t * (u1 - u0), v0 + t * (v1 - v0)
    lo_u, lo_v = min(u0, u1) - 4, min(v0, v1) - 4
    f, kk, origin = heights(a.layer, lo_u, lo_v, max(u0, u1) + 4, max(v0, v1) + 4)
    c = np.clip(((us - origin[0]) * kk).astype(int), 0, f.shape[1] - 1)
    r = np.clip(((vs - origin[1]) * kk).astype(int), 0, f.shape[0] - 1)
    h = f[r, c]
    print(f'layer {a.layer}, line ({u0:g}, {v0:g}) -> ({u1:g}, {v1:g}), {n} samples, climb {climb} yalm')
    i = 0
    while i < n:
        j = i
        if np.isfinite(h[i]):
            while j + 1 < n and np.isfinite(h[j + 1]) and abs(h[j + 1] - h[j]) <= climb:
                j += 1
            seg = h[i:j + 1]
            print(f'  floor ({us[i]:.1f}, {vs[i]:.1f}) -> ({us[j]:.1f}, {vs[j]:.1f})  '
                  f'{math.hypot(us[j] - us[i], vs[j] - vs[i]) / s:5.1f} yalm  {seg.min():.1f} to {seg.max():.1f} yalm')
            if j + 1 < n and np.isfinite(h[j + 1]):
                print(f'  step at ({us[j + 1]:.1f}, {vs[j + 1]:.1f}): {h[j]:.1f} -> {h[j + 1]:.1f} yalm')
        else:
            while j + 1 < n and not np.isfinite(h[j + 1]):
                j += 1
            print(f'  nothing ({us[i]:.1f}, {vs[i]:.1f}) -> ({us[j]:.1f}, {vs[j]:.1f})')
        i = j + 1


def px_per_yalm():
    return frame()['px_per_yalm']


def lookup(layer, us, vs):
    """Heights of a layer at points (NaN where it shows nothing)."""
    f, k, origin = heights(layer, min(us) - 2, min(vs) - 2, max(us) + 2, max(vs) + 2)
    c = np.floor((np.asarray(us) - origin[0]) * k).astype(int)
    r = np.floor((np.asarray(vs) - origin[1]) * k).astype(int)
    ok = (r >= 0) & (r < f.shape[0]) & (c >= 0) & (c < f.shape[1])
    out = np.full(len(c), np.nan)
    out[ok] = f[r[ok], c[ok]]
    return out


def profile(a):
    s = px_per_yalm()
    layers = (ximap.Sandbox(HERE).layers('heightmap') if a.layer in ('all', None)
              else [x for x in a.layer.split(',') if x])
    u0, v0, u1, v1 = a.box
    t = np.linspace(0, 1, a.n + 1)
    us, vs = u0 + t * (u1 - u0), v0 + t * (v1 - v0)
    along = t * math.hypot(u1 - u0, v1 - v0) / s
    cols = {L: lookup(L, us, vs) for L in layers}
    rows = [{'u': round(float(u), 1), 'v': round(float(v), 1), 'yalm': round(float(d), 2),
             **{L: (None if not np.isfinite(cols[L][i]) else round(float(cols[L][i]), 2)) for L in layers}}
            for i, (u, v, d) in enumerate(zip(us, vs, along))]
    if a.json:
        print(json.dumps({'line': [u0, v0, u1, v1], 'layers': layers, 'samples': rows}, indent=1))
        return
    print(f'line ({u0:g}, {v0:g}) -> ({u1:g}, {v1:g}), {a.n + 1} samples, heights in yalm')
    print('       u       v   yalm  ' + '  '.join(f'{L:>7}' for L in layers))
    for r in rows:
        print(f'  {r["u"]:6.1f}  {r["v"]:6.1f}  {r["yalm"]:5.1f}  '
              + '  '.join(f'{"-" if r[L] is None else format(r[L], ".2f"):>7}' for L in layers))


def fit_plane(xy, h):
    """(a, b) of the plane h = a u + b v + c through the samples, refitted once without outliers (as decorcheck), or
    None with fewer than 6."""
    if len(h) < 6:
        return None
    A = np.column_stack([xy, np.ones(len(h))])
    p, *_ = np.linalg.lstsq(A, h, rcond=None)
    res = np.abs(A @ p - h)
    keep = res <= max(0.2, 2.5 * float(np.median(res)))
    if keep.sum() >= 6:
        p, *_ = np.linalg.lstsq(A[keep], h[keep], rcond=None)
    return float(p[0]), float(p[1])


class Field:
    """The heights of a layer round a box: values, pixels per px and the px of pixel (0, 0)'s corner."""

    def __init__(self, layer, box, pad=8):
        u0, v0, u1, v1 = box
        self.f, self.k, self.o = heights(layer, u0 - pad, v0 - pad, u1 + pad, v1 + pad)
        rows, cols = self.f.shape
        self.u = self.o[0] + (np.arange(cols) + 0.5) / self.k
        self.v = self.o[1] + (np.arange(rows) + 0.5) / self.k

    def under(self, geom):
        """(heights, px centres) of the pixels whose centres lie in geom."""
        import shapely
        uu, vv = np.meshgrid(self.u, self.v)
        x0, y0, x1, y1 = geom.bounds
        m = (uu >= x0) & (uu <= x1) & (vv >= y0) & (vv <= y1) & np.isfinite(self.f)
        if not m.any():
            return np.zeros(0), np.zeros((0, 2))
        pts = np.column_stack([uu[m], vv[m]])
        inside = shapely.contains_xy(geom, pts[:, 0], pts[:, 1])
        return self.f[m][inside], pts[inside]


def tread_check(t, field, floor, gap, s):
    """decorcheck's measures of one tread: (slope in yalm per yalm, degrees off square to the climb, share on floor)."""
    from shapely.ops import substring
    half = min(gap, TREAD_NEAR * s)
    strip = substring(t, 0.2, 0.8, normalized=True).buffer(half, cap_style='flat')
    h, xy = field.under(strip)
    p = fit_plane(xy, h)
    share = t.intersection(floor.buffer(0.5 * s)).length / t.length if t.length else 0.0
    if p is None:
        return None, None, share
    slope = math.hypot(*p) * s
    grad = math.degrees(math.atan2(p[1], p[0])) % 180
    (x0, y0), (x1, y1) = t.coords[0], t.coords[-1]
    normal = (math.degrees(math.atan2(y1 - y0, x1 - x0)) + 90) % 180
    off = abs(normal - grad) % 180
    return slope, min(off, 180 - off), share


def drawn_floor():
    import svgq                                   # beside this file
    p = svgq.placed('drawing.svg', HERE)
    if not p:
        raise SystemExit('treads: no drawing.svg here')
    return svgq.Doc(p).floor('all')


def straight_treads(field, region, every, s, snap=5.0):
    """Treads square to the plane through the box's heights, every `every` px across the part that climbs."""
    from shapely.geometry import LineString
    h, xy = field.under(region)
    p = fit_plane(xy, h)
    if p is None or math.hypot(*p) * s < FLAT_SLOPE:
        raise SystemExit('treads: the floor in the box is flat (it rises under 0.1 yalm per yalm): no stairs here')
    g = np.array(p) / math.hypot(*p)                         # uphill, a unit vector
    way = math.degrees(math.atan2(g[1], g[0]))
    near = round(way / 45) * 45                                # square to the map or diagonal when it nearly is
    if abs(way - near) <= snap:
        g = np.array([math.cos(math.radians(near)), math.sin(math.radians(near))])
    t = xy @ g
    order = np.argsort(t)
    ts, hs = t[order], h[order]
    lo, hi = np.percentile(h, 5), np.percentile(h, 95)
    rise = hi - lo
    # the stretch that climbs: where the running median of the heights is past 5% and short of 95% of the rise
    from scipy.ndimage import median_filter
    hm = median_filter(hs, size=max(3, len(hs) // 50))
    inside = (hm > lo + 0.05 * rise) & (hm < hi - 0.05 * rise)
    t0, t1 = (ts[inside].min(), ts[inside].max()) if inside.any() else (ts.min(), ts.max())
    n = max(1, int((t1 - t0) // every) + 1)
    first = (t0 + t1) / 2 - (n - 1) * every / 2
    c = np.array(region.centroid.coords[0])
    w = np.array([-g[1], g[0]])
    reach = math.hypot(*(np.array(region.bounds[2:]) - region.bounds[:2]))
    out = []
    for i in range(n):
        m = c + (first + i * every - c @ g) * g
        out.append(LineString([tuple(m - reach * w), tuple(m + reach * w)]))
    return out, (float(lo), float(hi)), math.degrees(math.atan2(g[1], g[0])) % 360


def curved_treads(field, region, every, s, snap=None):
    """Treads along the height contours: each level's contour, simplified, in straight pieces."""
    import shapely
    from scipy.ndimage import gaussian_filter
    h, xy = field.under(region)
    if len(h) < 6:
        raise SystemExit('treads: no heights in the box')
    lo, hi = np.percentile(h, 5), np.percentile(h, 95)
    f = field.f.copy()
    bad = ~np.isfinite(f)
    f[bad] = np.nanmedian(h)
    f = gaussian_filter(f, max(1.0, 1.5 * field.k))
    f[bad] = np.nan
    gy, gx = np.gradient(f, 1 / field.k)
    slope = np.hypot(gx, gy) * s
    mid = np.nanmedian(slope[np.isfinite(slope) & (slope >= FLAT_SLOPE)]) if np.any(slope >= FLAT_SLOPE) else 0
    if mid < FLAT_SLOPE or hi - lo < 0.2:
        raise SystemExit('treads: the floor in the box is flat (it rises under 0.1 yalm per yalm): no stairs here')
    run = (hi - lo) / mid * s                                # px the flight runs, along the climb
    n = max(1, int(run // every))
    inner = region.buffer(-1.0)
    out = []
    for level in np.linspace(lo, hi, n + 2)[1:-1]:
        m = np.isfinite(f) & (f >= level)
        if not m.any():
            continue
        edge = mask_polygon(m, field.k, field.o).boundary.intersection(inner)
        for part in getattr(edge, 'geoms', [edge]):
            if part.geom_type != 'LineString' or part.length < 2:
                continue
            simple = part.simplify(1.5)
            pts = list(simple.coords)
            for p, q in zip(pts, pts[1:]):
                out.append(shapely.geometry.LineString([p, q]))
    return out, (float(lo), float(hi)), None


def treads(a):
    import shapely
    from shapely.geometry import box as sbox
    s = px_per_yalm()
    layer = a.layer or ximap.Sandbox(HERE).layers('heightmap')[0]
    if a.every < 8:
        raise SystemExit('treads: --every is at least 8 px (the skill: treads at least 8 px apart)')
    floor = drawn_floor()
    region = sbox(*a.box).intersection(floor)
    if region.is_empty:
        raise SystemExit('treads: no drawn floor in the box')
    field = Field(layer, a.box)
    lines, (lo, hi), way = (curved_treads if a.curved else straight_treads)(field, region, a.every, s, a.snap)
    pieces = []
    for ln in lines:
        cut = ln.intersection(region)
        for part in getattr(cut, 'geoms', [cut]):
            if part.geom_type == 'LineString' and part.length >= a.min_len * s:
                pieces.append(shapely.geometry.LineString([part.coords[0], part.coords[-1]]))
    rows, kept = [], []
    for i, t in enumerate(pieces):
        mids = [o.interpolate(0.5, normalized=True) for o in pieces if o is not t]
        gap = min((t.interpolate(0.5, normalized=True).distance(m) for m in mids), default=2 * s)
        slope, off, share = tread_check(t, field, floor, gap, s)
        why = ('no heights under it' if slope is None else 'flat floor' if slope < FLAT_SLOPE
               else f'{off:.0f}° off square' if off > TREAD_ANGLE else 'off the drawn floor' if share < ON_FLOOR else '')
        (x0, y0), (x1, y1) = t.coords[0], t.coords[-1]
        row = {'from': [round(x0, 1), round(y0, 1)], 'to': [round(x1, 1), round(y1, 1)],
               'length_yalm': round(t.length / s, 1), 'slope': None if slope is None else round(slope, 2),
               'off_deg': None if off is None else round(off, 1), 'on_floor': round(share, 2), 'dropped': why or None}
        rows.append(row)
        if not why:
            kept.append(row)
    lines_svg = ''.join(f'<line class="rm-s-step" x1="{svgnum(r["from"][0])}" y1="{svgnum(r["from"][1])}" '
                        f'x2="{svgnum(r["to"][0])}" y2="{svgnum(r["to"][1])}"/>' for r in kept)
    fid = a.id or 'flight.new'
    desc = f'<desc>{escape_xml(a.desc)}</desc>' if a.desc else ''
    group = f'<g id="{fid}" data-layer="stairs">{desc}{lines_svg}</g>'
    result = {'layer': layer, 'box': a.box, 'from_yalm': round(lo, 2), 'to_yalm': round(hi, 2),
              'uphill_deg': None if way is None else round(way, 1), 'treads': rows, 'kept': len(kept), 'svg': group}
    if a.into:
        if not kept:
            raise SystemExit('treads: no tread passed, nothing written')
        write_flight(a.into, a.area, fid, group)
        result['written'] = {'file': a.into, 'area': a.area, 'id': fid}
    if a.json:
        print(json.dumps(result, indent=1))
        return
    print(f'layer {layer}, box {" ".join(f"{v:g}" for v in a.box)}: climbs from {lo:.1f} to {hi:.1f} yalm'
          + (f', uphill {way:.0f}° (0 east, 90 south)' if way is not None else ', following the contours'))
    print('  tread: from -> to (px), length (yalm), slope (yalm per yalm), off square (°), share on floor')
    for i, r in enumerate(rows):
        print(f'  {i + 1:3d}: ({r["from"][0]:.1f}, {r["from"][1]:.1f}) -> ({r["to"][0]:.1f}, {r["to"][1]:.1f})  '
              f'{r["length_yalm"]:5.1f}  {"-" if r["slope"] is None else format(r["slope"], ".2f"):>5}  '
              f'{"-" if r["off_deg"] is None else format(r["off_deg"], ".0f"):>3}  {r["on_floor"]:.2f}'
              + (f'  dropped: {r["dropped"]}' if r['dropped'] else ''))
    print(f'{len(kept)} of {len(rows)} treads kept')
    if a.into:
        print(f'written into {a.into} as {fid}' + (f', in {a.area}' if a.area else ''))
    else:
        print(group)


def svgnum(v):
    v = round(float(v), 1)
    return str(int(v)) if v == int(v) else f'{v:g}'


def escape_xml(text):
    from xml.sax.saxutils import escape
    return escape(text)


def write_flight(path, area, fid, group):
    """Put the flight into an area group of an out/ file, in place of a flight with the same id."""
    import svgq
    from lxml import etree
    try:
        p = svgq.writable(svgq.find(path, HERE))
        d = svgq.Doc(p, path)
        new = etree.fromstring(group.replace('<g ', f'<g xmlns="{svgq.NS}" ', 1))
        old = d.by_id.get(fid)
        g = d.by_id.get(area) if area else None
        if old is None and (g is None or svgq.local(g) != 'g'):
            raise svgq.Wrong(f'no area group {area} in {path}' if area else
                             f'no flight {fid} in {path} to replace: name the area group it goes in with --area')
        if old is not None and g is not None and old.getparent() is not g:
            svgq._remove(old)
            old = None
        if old is not None:
            new.tail = old.tail
            old.getparent().replace(old, new)
        else:
            kids = list(g)
            indent = (kids[-2].tail if len(kids) > 1 else g.text) or '\n  '
            if kids:
                new.tail, kids[-1].tail = kids[-1].tail, indent
            else:
                new.tail, g.text = '\n', indent
            g.append(new)
        svgq.save(d)
    except svgq.Wrong as e:
        raise SystemExit(f'treads: {e}')


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('what', choices=['outline', 'line', 'profile', 'treads'])
    p.add_argument('box', type=float, nargs=4, metavar='N', help='u0 v0 u1 v1 in px of the 2048 px map')
    p.add_argument('--layer', help='the layer (default the one that shows the most floor, as in ximap); profile: '
                   'several, comma-separated, or all')
    p.add_argument('--tol', type=float, default=0.5, help='outline: simplify the runs at this many yalm')
    p.add_argument('--climb', type=float, help='the largest step within one floor in yalm (default the frame\'s)')
    p.add_argument('--at', type=float, nargs=2, metavar=('U', 'V'), help='outline: only the floor under this point')
    p.add_argument('--min-area', type=float, default=4.0, help='outline: leave out floors under this many yalm²')
    p.add_argument('--n', type=int, default=20, help='profile: steps along the line (20)')
    p.add_argument('--json', action='store_true', help='profile, treads: print JSON')
    p.add_argument('--every', type=float, default=8.0, help='treads: px between treads (8, the least)')
    p.add_argument('--min-len', type=float, default=1.5, help='treads: leave out treads shorter than this, yalm')
    p.add_argument('--snap', type=float, default=5.0, help='treads: turn a climb this near (degrees) to a side of the '
                   'map or a diagonal onto it (5; 0 keeps the fitted way)')
    p.add_argument('--curved', action='store_true', help='treads: follow the height contours (a flight that turns)')
    p.add_argument('--id', help='treads: the flight\'s id (flight.<name>)')
    p.add_argument('--desc', help='treads: the flight\'s <desc>, what the texture map shows there')
    p.add_argument('--into', help='treads: write the flight into this out/ file (out/decor.svg) ...')
    p.add_argument('--area', help='treads: ... into this area group (a flight of the same --id is replaced where it is)')
    ximap.safe_output()                           # ° and ² on a Windows console that lacks them
    a = p.parse_args(argv)
    if a.what == 'profile':
        return profile(a)
    a.layer = a.layer or ximap.Sandbox(HERE).layers('heightmap')[0]
    if a.what in ('outline', 'treads') and (a.box[2] <= a.box[0] or a.box[3] <= a.box[1]):
        raise SystemExit(f'{a.what}: the box is u0 v0 u1 v1 with u1 > u0 and v1 > v0')
    {'outline': outline, 'line': line, 'treads': treads}[a.what](a)


if __name__ == '__main__':
    main()
