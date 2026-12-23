"""The `render` stage, tier R0 (SPEC-v1.md 6.9): the collision seen from straight above, cut per level.

Triangles are coloured by height (blue low to orange high), shaded by their normal (light from the north-west),
water tinted blue-green. Walls are near vertical and cover no pixels from above, so their edges are drawn as dark
lines where they are visible. R0_full has no cut (roofs show building footprints). R0_L<k> drops everything above
level k's cut surface: its height raster filled from the nearest floor, smoothed with a 2-yalm box, plus cut_above.

The renders are Square Enix data and stay in build/ (Q6).
"""
import time

import numpy as np
from PIL import Image
from scipy import ndimage

from . import collision
from .heights import fill_nearest
from .raster import cover, zbuffer
from .walkable import projected

LIGHT = np.array([-0.5, 0.5, 0.707])     # from the north-west, 45° up (x east, n north, h up)
WALL_UP = 0.3                            # |normal up| below this draws as a wall line
WALL_RGB = (40, 28, 20)
WATER_RGB = np.array([60, 150, 170])
BACKGROUND = (250, 248, 240, 255)


def cut_surface(level_raster, px_per_yalm, cut_above):
    filled = fill_nearest(level_raster)
    size = max(int(round(2.0 * px_per_yalm)), 1)
    return (ndimage.uniform_filter(filled, size) + cut_above).astype(np.float32)


def colours(tris, sel, lo, hi, water_terrain):
    n = tris['normal'][sel]
    h = (tris['a'][sel, 2] + tris['b'][sel, 2] + tris['c'][sel, 2]) / 3
    t = np.clip((h - lo) / max(hi - lo, 1e-6), 0, 1)
    base = np.stack([60 + 190 * t, 110 + 70 * np.sin(np.pi * t), 210 - 170 * t], axis=1)
    water = tris['terrain'][sel] == water_terrain
    base[water] = WATER_RGB
    lam = 0.55 + 0.45 * np.clip(np.abs(n @ LIGHT), 0, 1)
    return np.clip(base * lam[:, None], 0, 255).astype(np.uint8)


def wall_points(tri2d, h, step=0.5):
    """Points along the projected edges of wall triangles, every `step` px, with their heights."""
    pts, hs = [], []
    for a, b in ((0, 1), (1, 2), (2, 0)):
        p0, p1 = tri2d[:, a], tri2d[:, b]
        n = np.maximum(np.ceil(np.linalg.norm(p1 - p0, axis=1) / step).astype(int), 1)
        t = np.arange(n.sum()) - np.repeat(np.cumsum(n) - n, n)
        f = (t / np.repeat(n, n))[:, None]
        tid = np.repeat(np.arange(len(tri2d)), n)
        pts.append(p0[tid] + (p1[tid] - p0[tid]) * f)
        hs.append(h[tid, a] + (h[tid, b] - h[tid, a]) * f[:, 0])
    return np.concatenate(pts), np.concatenate(hs)


def render(tris, frame, sel, cut=None, lo=None, hi=None):
    """RGBA image of the selected triangles from above; fragments above `cut` (a grid raster) are dropped."""
    grid = frame['grid']
    k = grid / 512.0
    tri2d = projected(tris, frame, sel) * k
    h = np.stack([tris[c][sel, 2] for c in ('a', 'b', 'c')], axis=1)
    up = np.abs(tris['normal'][sel, 2])
    flat = up >= WALL_UP
    t, r, c, z = cover(tri2d[flat], h[flat], (grid, grid))
    if cut is not None:
        keep = z <= cut[r, c]
        t, r, c, z = t[keep], r[keep], c[keep], z[keep]
    zb, ti = zbuffer(t, r, c, z, (grid, grid))
    idx = np.flatnonzero(sel)[flat]
    col = colours(tris, idx, lo, hi, frame['params']['water_terrain'])
    img = np.zeros((grid, grid, 4), np.uint8)
    img[...] = BACKGROUND
    has = ti >= 0
    img[has, :3] = col[ti[has]]
    # wall lines: visible where not under a floor fragment and under the cut
    p, ph = wall_points(tri2d[~flat], h[~flat])
    pc, pr = np.floor(p[:, 0]).astype(int), np.floor(p[:, 1]).astype(int)
    on = (pc >= 0) & (pc < grid) & (pr >= 0) & (pr < grid)
    pc, pr, ph = pc[on], pr[on], ph[on]
    vis = ~(ph < np.nan_to_num(zb[pr, pc], nan=-1e9) - 0.5)
    if cut is not None:
        vis &= ph <= cut[pr, pc]
    img[pr[vis], pc[vis], :3] = WALL_RGB
    return img, zb


def build(bundle):
    t0 = time.time()
    frame = bundle.frame()
    grid = frame['grid']
    params = frame['params']
    tris = collision.load(bundle.path('collision.npz'))
    b = frame['bounds']
    cen = (tris['a'] + tris['b'] + tris['c']) / 3
    sel = (collision.own(tris, frame) & (tris['source'] == 0) & (cen[:, 0] >= b['x'][0]) & (cen[:, 0] <= b['x'][1])
           & (cen[:, 1] >= b['n'][0]) & (cen[:, 1] <= b['n'][1]))
    levels = [lv['level'] for lv in frame['levels']] or [0]
    hs = [lv['h'] for lv in frame['levels'] if lv.get('h')]
    lo = min(h[0] for h in hs) - 2 if hs else float(cen[sel, 2].min())
    hi = max(h[1] for h in hs) + 6 if hs else float(cen[sel, 2].max())
    px_per_yalm = frame['s'] * grid / 512
    img, _ = render(tris, frame, sel, None, lo, hi)
    Image.fromarray(img).save(bundle.path('render', 'R0_full.png'))
    out = {}
    for lev in levels:
        if not bundle.exists('heights', f'L{lev}.npy'):
            continue
        cut = cut_surface(np.load(bundle.path('heights', f'L{lev}.npy')), px_per_yalm, params['cut_above'])
        np.save(bundle.path('render', f'cut_L{lev}.npy'), cut)
        img, zb = render(tris, frame, sel, cut, lo, hi)
        Image.fromarray(img).save(bundle.path('render', f'R0_L{lev}.png'))
        out[f'L{lev}_px'] = int(np.isfinite(zb).sum())
    bundle.log('render', t0, triangles=int(sel.sum()), levels=len(levels), **out)
    return out
