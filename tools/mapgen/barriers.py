"""Rock faces and thin walls that walkable.geojson runs across (SPEC 52). Our own code.

walkable.geojson closes gaps of up to twice `close` in the floor, and joins the floor triangles in plan, where an upright wall has no
area. So a steep rock face a few px wide, and a wall between two floors, read as floor people cross. `find` looks for both in the bake:
places that the floor's shape covers, where the bake has no floor or floor that does not join, between floor on two sides. It makes a
list beside the floor and changes nothing of it, so no map that is finished goes out of date for it.

A barrier is a `face` (the floor on one side lies more than a step higher) or a `wall` (about as high on both sides, with something
between that nobody steps over). What is short, or small and round, is a post, a pillar, a boulder or a hut, and is left out. So is floor too
narrow to walk on: the shelves of a rock and the tops of walls.
"""
import importlib
import math
import os
import time

import numpy as np
from scipy import ndimage

from . import bake as B
from . import notfloor as NF
from . import reach as R
from . import walkable as W
from .bundle import feature
from .params import over as step_over

FILE = 'barriers.geojson'                         # in the map's cache, geometry/: made again by every setup, never in git
WAYS = ((0, 1), (1, 0), (1, 1), (1, -1))          # (row, column): the four ways across a cell
LONG = 8.0                                        # yalm: a shorter one is a post, a pillar, a boulder
ROUND = 20.0                                      # yalm: one about as wide as long is a rock or a hut up to this
LOW = 2.0                                         # yalm: a face under ROUND long and lower than this is a bump in the ground
NARROW = 1.0                                      # yalm: floor of which no point lies this far from its edge is no way
JOIN = 0.75                                       # yalm: pieces with gaps up to twice this are one barrier
MANY = 25                                         # rows of the brief's table
LINE = 4                                          # px of the map: how far apart the points of a barrier in the file lie


def floors(s, reached, level):
    """({level: the height of the reached floor in each cell, nan without}, (column, row) of their corner in the bake)."""
    i0, j0 = int(s['i'][reached].min()), int(s['j'][reached].min())
    shape = int(s['j'][reached].max()) - j0 + 1, int(s['i'][reached].max()) - i0 + 1
    fh, out = R.floor_h(s), {}
    for lev in sorted(set(level[reached].tolist())):
        at = reached & (level == lev)
        h = np.full(shape, np.nan, np.float32)
        h[s['j'][at] - j0, s['i'][at] - i0] = fh[at]
        out[lev] = h
    return out, (i0, j0)


def without_strips(h, climb, r):
    """The heights without floor that is under about 2 `r` cells wide between what has no floor and steps higher than `climb`."""
    cut = np.isnan(h)
    for axis in (0, 1):
        with np.errstate(invalid='ignore'):
            step = np.abs(np.diff(h, axis=axis)) > climb
        a, b = ((slice(1, None),), (slice(None, -1),)) if axis == 0 else ((slice(None), slice(1, None)), (slice(None), slice(None, -1)))
        cut[a] |= step
        cut[b] |= step
    deep = ndimage.distance_transform_edt(np.pad(~cut, 1))[1:-1, 1:-1] >= r
    if not deep.any():
        return np.full_like(h, np.nan)
    out = h.copy()
    out[ndimage.distance_transform_edt(~deep) > r + 1.5] = np.nan
    return out


def across(h, r, c, wide):
    """For each cell (r, c) the heights of the floor on two opposite sides of it, within `wide` cells: of the four ways across it the
    one where the two lie nearest each other. nan where no way has floor on both sides."""
    best, got = np.full(len(r), np.inf), np.full((2, len(r)), np.nan, np.float32)
    for dr, dc in WAYS:
        ends, far = np.full((2, len(r)), np.nan, np.float32), np.zeros(len(r))
        for side, sign in enumerate((-1, 1)):
            left = np.arange(len(r))
            for n in range(1, wide + 1):
                rr, cc = r[left] + sign * n * dr, c[left] + sign * n * dc
                v = np.where((rr >= 0) & (rr < h.shape[0]) & (cc >= 0) & (cc < h.shape[1]),
                             h[np.clip(rr, 0, h.shape[0] - 1), np.clip(cc, 0, h.shape[1] - 1)], np.nan)
                hit = np.isfinite(v)
                ends[side, left[hit]] = v[hit]
                far[left[hit]] += n
                left = left[~hit]
        far = np.where(np.isfinite(ends).all(axis=0), far * math.hypot(dr, dc), np.inf)
        new = far < best
        best[new], got[:, new] = far[new], ends[:, new]
    return got


def tops(s, corner, r, c, base, headroom):
    """For each cell the top of the highest thing in it that starts under `headroom` over `base`; -inf where there is none."""
    ob = W.Obstacles(s)
    want = (r.astype(np.int64) + corner[1]) * s['width'] + c + corner[0]
    lo, hi = np.searchsorted(ob.key, want, 'left'), np.searchsorted(ob.key, want, 'right')
    out = np.full(len(r), -np.inf)
    for off in range(int((hi - lo).max(initial=0))):
        q = np.minimum(lo + off, len(ob.key) - 1)
        on = (lo + off < hi) & (ob.bot[q] < base + headroom)
        out[on] = np.maximum(out[on], ob.top[q][on])
    return out


def covered(polys, cf, corner, shape):
    """The cells whose centre lies in the polygons (map units)."""
    from PIL import Image, ImageDraw
    from .bundle import polygons
    rec, k = cf.frame['record'], cf.frame['s']

    def cells(ring):
        xy = np.asarray(ring.coords)
        x, n = (xy[:, 0] + rec['off_x']) / k, -(xy[:, 1] + rec['off_y']) / k
        return [*map(tuple, np.stack([(x - cf.x0) / cf.cs - corner[0] - .5, (n - cf.n0) / cf.cs - corner[1] - .5], axis=1))]
    im = Image.new('1', shape[::-1])
    d = ImageDraw.Draw(im)
    parts = [p for g in polys for p in polygons(g)]
    for p in sorted(parts, key=lambda p: -p.envelope.area):       # an island in a hole of another one comes after it
        d.polygon(cells(p.exterior), fill=1)
        for q in p.interiors:
            d.polygon(cells(q), fill=0)
    return np.asarray(im)


def of_level(h, inside, s, corner, params, mu):
    """(kind, height) of each cell of one level: 0 none, 1 face, 2 wall. `inside`: the cells its shape in walkable.geojson covers."""
    climb = step_over(params)
    kind, high = np.zeros(h.shape, np.int8), np.zeros(h.shape, np.float32)
    r, c = np.nonzero(inside & np.isnan(h))
    a, b = across(h, r, c, math.ceil(2 * params['close'] / mu) + 2)
    on = np.isfinite(a)
    r, c, a, b = r[on], c[on], a[on], b[on]
    upper, drop = np.maximum(a, b), np.abs(a - b)
    over = tops(s, corner, r, c, upper, params['agent_height']) - upper
    for k, m, v in ((2, (drop <= climb) & (over > climb), over), (1, drop > climb, drop)):
        kind[r[m], c[m]], high[r[m], c[m]] = k, v[m]
    for axis in (0, 1):                           # a step between two cells that both have floor
        with np.errstate(invalid='ignore'):
            d = np.abs(np.diff(h, axis=axis))
            r, c = np.nonzero((d > climb) & (inside[:-1] if axis == 0 else inside[:, :-1]))
        kind[r, c], high[r, c] = 1, np.maximum(high[r, c], d[r, c])
    return kind, high


def pieces(kind, high, cs):
    """The barriers of one level: [(rows, columns, {kind, long, drop, most})], long (yalm) from end to end."""
    near = ndimage.distance_transform_edt(kind == 0) <= JOIN / cs
    lab, _ = ndimage.label(near, structure=np.ones((3, 3)))
    lab[kind == 0] = 0
    out = []
    for n, w in enumerate(ndimage.find_objects(lab), 1):
        if w is None or math.hypot(*(x.stop - x.start for x in w)) * cs < LONG:
            continue
        r, c = np.nonzero(lab[w] == n)
        k, v = kind[w][r, c], high[w][r, c]
        r, c = r + w[0].start, c + w[1].start
        q = np.stack([c, r], axis=1) - [c.mean(), r.mean()]
        wide, long = (np.ptp(q @ np.linalg.eigh(q.T @ q)[1], axis=0) + 1) * cs
        bump = long < ROUND and np.median(v) < LOW and (k == 1).mean() >= .5
        if long >= (LONG if wide <= long / 2 else ROUND) and not bump:
            out.append((r, c, {'kind': 'face' if (k == 1).mean() >= .5 else 'wall', 'long': round(float(long), 1),
                               'drop': round(float(np.median(v)), 1), 'most': round(float(v.max()), 1)}))
    return out


def find(s, reached, level, polys, frame):
    """[(points in map units, properties)] of the barriers, the longest and highest first. `polys`: {level: the polygons that
    walkable.geojson has for it}."""
    if not reached.any():
        return []
    cf, params, out = W.CellFrame(s, frame), frame['params'], []
    by_level, corner = floors(s, reached, level)
    for lev in sorted(by_level):
        h = by_level.pop(lev)
        if lev not in polys:
            continue
        inside = covered(polys[lev], cf, corner, h.shape)
        h = without_strips(h, step_over(params), NARROW / cf.cs)
        for r, c, props in pieces(*of_level(h, inside, s, corner, params, cf.mu), cf.cs):
            u, v = cf.uv(c + corner[0] + .5, r + corner[1] + .5)
            out.append((np.stack([u, v], axis=1), {'level': int(lev), **props}))
    return sorted(out, key=lambda x: -x[1]['long'] * min(x[1]['drop'], 6))


def build(bundle):
    """barriers.geojson: a MultiPoint for each barrier, its points LINE px apart."""
    from shapely.geometry import MultiPoint
    t0, frame = time.time(), bundle.frame()
    s, rc = B.load_spans(bundle.path('nav', 'main.spans.npz')), R.load(bundle, ('reached', 'level'))
    reached = rc['main_reached'] & (s['area'] == B.AREA_FLOOR)
    off = NF.by_bake(bundle)[0].get('main')
    polys = {}
    for f in bundle.read_features('geometry', 'walkable.geojson'):
        if f['properties']['kind'] == 'walkable':
            polys.setdefault(f['properties']['level'], []).append(f['geometry'])
    feats = []
    for n, (uv, props) in enumerate(find(s, reached if off is None else reached & ~off, rc['main_level'], polys, frame), 1):
        step = LINE / 4                           # map units
        feats.append(feature(f'barrier-{n}', props.pop('kind'), MultiPoint(np.unique(np.round(uv / step) * step, axis=0)), **props))
    bundle.write_features(feats, 'geometry', FILE)
    bundle.log('barriers', t0, faces=sum(f['properties']['kind'] == 'face' for f in feats), barriers=len(feats))
    return feats


def advice(stage, bundle, client=None):
    """`build` here, the drops' (ways.py), the stops' (stops.py) or the reachable floor's (reachable.py). All only help the roles: when one fails, the log says so and setup
    goes on without its list."""
    from . import ways
    t0, name = time.time(), {'barriers': FILE, 'drops': ways.FILE, 'stops': 'stops.geojson', 'reachable': 'reachable.geojson'}[stage]
    try:
        if stage == 'barriers':
            return build(bundle)
        from tools.gatherers.dat import Client
        if stage in ('stops', 'reachable'):       # here, since they need numba
            return importlib.import_module(f'.{stage}', __package__).build(bundle, client or Client())
        return ways.build(bundle, client or Client())
    except (Exception, SystemExit) as e:          # zonecut ends the program where the game has no records of a zone
        bundle.log(f'{stage}-failed', t0, error=f'{type(e).__name__}:{e}'.replace(' ', '_')[:200])
        if bundle.exists('geometry', name):       # of an older floor
            os.remove(bundle.path('geometry', name))
        return []


def lines(bundle):
    """The section of the brief: the longest and highest."""
    feats = bundle.read_features('geometry', FILE) if bundle.exists('geometry', FILE) else []
    if not feats:
        return []
    from .ways import cell
    rows = []
    for f in feats[:MANY]:
        p, pts = f['properties'], np.array([(g.x, g.y) for g in f['geometry'].geoms]) * 4
        mid = pts[np.argmin(np.hypot(*(pts - np.median(pts, axis=0)).T))]
        (x0, y0), (x1, y1) = pts.min(0), pts.max(0)
        rows.append(f'| {cell(mid)} | ({mid[0]:.0f}, {mid[1]:.0f}) | {x0:.0f},{y0:.0f} to {x1:.0f},{y1:.0f} | {p["kind"]} | {p["level"]} | {p["long"]:.0f} | {p["drop"]} |')
    return ['', '## Barriers the floor hides', '', f'`walkable.geojson` runs across these {len(feats)}, though nobody walks over them: a `face` is steep rock or a ledge, a `wall` '
            'stands between floor on both sides and may be invisible in the game. They are the red lines in `walkable.floor-L<k>.png` and `--maps walkable`. Most need a line; '
            'a few are rough ground or a row of things, so look before you draw one.' + (f' The {MANY} longest and highest:' if len(feats) > MANY else ''), '',
            '| cell | middle (px) | box (px) | kind | level | long (yalm) | high (yalm) |', '|---|---|---|---|---|---|---|', *rows]
