"""Shores: where the ground a layer shows meets the water on it (watersurface.py), at the water's own height.

The other two tracers find a bank's top (its floor ends there) or its foot (on the bed, under water). A map's shore is
neither: it is the line where bank and water meet, and the bank's other edge goes where the shore runs beside it. Every
ground triangle that crosses the water's surface is cut by it; the cuts, noded where they cross, are kept where one sees
water on one side and ground on the other from above, under the layer's cut (not under a bridge, not where one rock
stands inside another), and joined into lines. Foliage, props that stand in the water and rocks smaller than
Tracing.ignore_objects_sq_yalm give none.
"""
import numpy as np
import shapely
import shapely.ops
from scipy import ndimage

from . import clean as C, combine as K, detect as D
from .settings import Tracing
from .smooth import link, smooth

OUT = 0.75           # yalm off a cut to the water side where one must see water (a bank may lean out this far)
IN = 0.3             # yalm off it to the land side where ground must stand over the water
OVER = 0.05          # yalm: what stands this far over the water is over it
JOIN = 1.5           # yalm: ends this near that go on into each other are one shore (seams between meshes)
BANK = 2.5           # yalm: a natural line this near a shore, alongside it, is the same bank's top edge or its foot ...
STEP = 8.0           # yalm: ... when it is no further than this over or under the water: a high sea cliff keeps both
SUNK = 0.5           # yalm: a line this far under the water is on the bed: nobody sees it
SHORT = 8.0          # yalm: a shorter piece that touches nothing goes (Tracing.shortest_line_yalm scales it)


def cuts(tri, water, frame):
    """The segments (N, 2, 3), px px yalm on the map frame, where triangles cross the water's raster surface."""
    G = water.shape[0]
    near = ndimage.distance_transform_edt(~np.isfinite(water), return_distances=False, return_indices=True)
    level = water[tuple(near)]                                    # a bank's far corner reads the water beside it
    px = D.to_px(frame, tri.reshape(-1, 3), G)
    at = np.clip(px.astype(int), 0, G - 1)
    w = level[at[:, 1], at[:, 0]].reshape(-1, 3).astype(float)
    over = tri[:, :, 2] - w
    over = np.where(np.abs(over) < 1e-4, 1e-4, over)              # a corner on the water counts as just over it
    cross = (over > 0).any(1) & (over < 0).any(1)
    p, o = np.concatenate([px.reshape(-1, 3, 2) * (2048 / G), w[..., None]], 2)[cross], over[cross]
    if not len(p):
        return np.zeros((0, 2, 3))
    pts, hit = [], []
    for i, j in ((0, 1), (1, 2), (2, 0)):
        x = o[:, i] * o[:, j] < 0
        t = np.where(x, o[:, i] / np.where(x, o[:, i] - o[:, j], 1.0), 0.0)
        pts.append(p[:, i] + t[:, None] * (p[:, j] - p[:, i]))
        hit.append(x)
    pts, hit = np.stack(pts, 1), np.stack(hit, 1)
    order = np.argsort(~hit, axis=1, kind='stable')[:, :2]        # two of a crossed triangle's three sides
    seg = np.take_along_axis(pts, order[:, :, None], 1)
    return seg[np.linalg.norm(seg[:, 1, :2] - seg[:, 0, :2], axis=1) > 1e-3]


def lines(layer, frame, want=Tracing()):
    """(shore lines, stats) of one layer; none without water."""
    water = getattr(layer, 'water', None)
    st = {'shores': 0}
    if water is None or not want.rays:
        return [], st
    from .ray_tracer import to_world
    ppy = frame['s'] * 4
    G = water.shape[0]
    _, area = D.normals(layer.tri)
    ground = ~layer.alpha & ~layer.scenery & (area > 1e-6)
    seg = cuts(layer.tri[ground], water, frame)
    st['cuts'] = len(seg)
    if not len(seg):
        return [], st
    noded = shapely.node(shapely.multilinestrings(shapely.linestrings(np.round(seg[:, :, :2], 2))))
    parts = np.unique(np.array([np.array(g.coords)[[0, -1]] for g in shapely.get_parts(noded)]).round(2), axis=0)
    parts = parts[np.linalg.norm(parts[:, 1] - parts[:, 0], axis=1) > 1e-3]
    mid, d = parts.mean(1), parts[:, 1] - parts[:, 0]
    n = np.stack([-d[:, 1], d[:, 0]], 1) / np.linalg.norm(d, axis=1)[:, None]
    seen = D.Surfaces(layer.tri, ground)

    def level(q):
        c, r = (np.clip((q[:, k] * G / 2048).astype(int), 0, G - 1) for k in (0, 1))
        return water[r, c]

    def top(q):
        w = to_world(frame, q)
        return seen.top(w, D.cut_at(layer, frame, w))
    inside = np.all((mid >= 0) & (mid < 2048), axis=1)
    keep = np.zeros(len(mid), bool)
    for side in (1, -1):
        a, b = mid + side * OUT * ppy * n, mid - side * IN * ppy * n
        wa, wb = level(a), level(b)
        wb = np.where(np.isfinite(wb), wb, wa)
        keep |= inside & np.isfinite(wa) & (top(a) < wa + OVER) & (top(b) > wb + OVER)
    parts = parts[keep]
    st['seen'] = len(parts)
    if not len(parts):
        return [], st
    merged = shapely.line_merge(shapely.multilinestrings(shapely.linestrings(parts)))
    out, middle = [], np.nanmedian(water)
    for g in shapely.get_parts(merged):
        P = np.array(g.coords)
        closed = len(P) > 3 and np.allclose(P[0], P[-1])
        P = P[:-1] if closed else P
        h = level(P)
        out.append(C.Line(np.c_[P, np.where(np.isfinite(h), h, middle)], closed))
    out, st['joined'] = link(out, JOIN * ppy)
    least = want.ignore_objects_sq_yalm * ppy ** 2
    kept = []
    for ln in out:
        ring = np.linalg.norm(ln.pts[0, :2] - ln.pts[-1, :2]) <= JOIN * ppy and len(ln.pts) > 3
        if (ln.closed or ring) and shapely.Polygon(ln.pts[:, :2]).buffer(0).area < least:
            continue                                              # a stump, a plant, a post in the water
        ln = smooth(C.Line(ln.pts, ln.closed or ring), width=want.smoothing_px / 2)
        if ln is not None and ln.length() >= SHORT * want.scale * ppy:
            ln.kind = 'shore'
            kept.append(ln)
    st['shores'] = len(kept)
    st['shore_px'] = round(sum(ln.length() for ln in kept), 1)
    return kept, st


def sunk(layer, pts):
    """Mask: the points (px, px, yalm) lie on the bed, more than SUNK yalm under the layer's water."""
    water = getattr(layer, 'water', None)
    if water is None or not len(pts):
        return np.zeros(len(pts), bool)
    G = water.shape[0]
    c, r = (np.clip((pts[:, k] * G / 2048).astype(int), 0, G - 1) for k in (0, 1))
    return pts[:, 2] < water[r, c] - SUNK                         # NaN: no water, not sunk


def without_banks(rays, shores, ppy, shortest):
    """(ray lines, pieces cut): the ray tracer's lines without the stretches where a shore is the same bank's line."""
    if not shores or not rays:
        return rays, 0
    out, n = [], 0
    for ln, (P, s, hit, who) in zip(rays, K._beside(rays, shores, BANK * ppy)):
        if hit is None or not hit.any():
            out.append(ln)
            continue
        level = np.median([shores[j].height() for j in set(who.tolist())])
        hit &= np.abs(P[:, 2] - level) <= STEP
        if not hit.any():
            out.append(ln)
            continue
        n += 1
        out += [q for q in C._pieces(ln, [(a, b) for a, b in C._runs(hit, s)], s[-1]) if q.length() >= shortest * ppy]
    return out, n
