"""Measure and trace the height map of a layer (SPEC 22: tracing is allowed).

    python measure.py outline <u0> <v0> <u1> <v1> [--layer L] [--tol 0.5] [--climb C] [--at U V] [--min-area 4]
    python measure.py line    <u0> <v0> <u1> <v1> [--layer L] [--climb C]
    python measure.py profile <u0> <v0> <u1> <v1> [--layer L[,L...]|all] [--n N] [--json]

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


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('what', choices=['outline', 'line', 'profile'])
    p.add_argument('box', type=float, nargs=4, metavar='N', help='u0 v0 u1 v1 in px of the 2048 px map')
    p.add_argument('--layer', help='the layer (default the one that shows the most floor, as in ximap); profile: '
                   'several, comma-separated, or all')
    p.add_argument('--tol', type=float, default=0.5, help='outline: simplify the runs at this many yalm')
    p.add_argument('--climb', type=float, help='the largest step within one floor in yalm (default the frame\'s)')
    p.add_argument('--at', type=float, nargs=2, metavar=('U', 'V'), help='outline: only the floor under this point')
    p.add_argument('--min-area', type=float, default=4.0, help='outline: leave out floors under this many yalm²')
    p.add_argument('--n', type=int, default=20, help='profile: steps along the line (20)')
    p.add_argument('--json', action='store_true', help='profile: print JSON')
    ximap.safe_output()                           # ° and ² on a Windows console that lacks them
    a = p.parse_args(argv)
    if a.what == 'profile':
        return profile(a)
    a.layer = a.layer or ximap.Sandbox(HERE).layers('heightmap')[0]
    if a.what == 'outline' and (a.box[2] <= a.box[0] or a.box[3] <= a.box[1]):
        raise SystemExit(f'{a.what}: the box is u0 v0 u1 v1 with u1 > u0 and v1 > v0')
    {'outline': outline, 'line': line}[a.what](a)


if __name__ == '__main__':
    main()
