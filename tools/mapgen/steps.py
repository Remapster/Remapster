"""The `steps` stage (SPEC.md 6.7): thin lines for height changes a player walks over, and flights of stairs.

A riser is a non-floor triangle of the zone (wall bit or steeper than the floor rule, not facing down) whose vertical
extent is between MIN_RISE and `climb`, with an edge along its top. Its projected top edge is a step line when the
level height raster holds floor within FLOOR_TOL of the top on one side and of the bottom on the other, at most
points along it. Taller risers are not steps: a player cannot walk up them, so they are inner edges (6.4), drawn
thick.

Step lines are merged per level, clipped to the walkable area shrunk by one 2048 px and kept clear of the thick
lines by the same margin, and dropped under `min_step_len` yalms. With `loose_steps` off (the default in fields,
where rocks and tree bases make risers) only lines that belong to a flight are kept. Three or more near-parallel lines (within
FLIGHT_DEG), each within FLIGHT_GAP yalms of the next and overlapping along their length, form a `flight` with its
rectangle and climbing direction (the agent may draw it with the stairs stencil).

Writes geometry/steps.geojson (kinds `step` and `flight`).
"""
import math
import time

import numpy as np
import shapely
from shapely.geometry import LineString

from . import collision
from .bundle import feature, stable_id, union
from .frame import project
from .walkable import floor_mask, lines_of, unique_id

MIN_RISE = 0.1            # yalms: lower than this is a seam, not a step
FLOOR_TOL = 0.5           # yalms: floor this close to the riser's top or bottom counts as its tread
PROBE = 0.5               # yalms out from the top edge where the floor is read on each side
SAMPLES = (0.2, 0.5, 0.8)  # positions along the top edge that are probed
CLEAR_PX = 1.0            # 2048 px kept clear of the walkable border and of the thick lines
FLIGHT_DEG = 10.0
FLIGHT_GAP = 1.5          # yalms between neighbouring steps of a flight
MIN_FLIGHT = 3


def riser_candidates(tris, params):
    """Indices of zone triangles that can be risers, with their top edge (2 vertices) and their h range."""
    H = np.stack([tris['a'][:, 2], tris['b'][:, 2], tris['c'][:, 2]], axis=1)
    lo, hi = H.min(axis=1), H.max(axis=1)
    ext = hi - lo
    cand = (~floor_mask(tris, params) & (tris['source'] == 0) & (tris['normal'][:, 2] > -0.2)
            & (ext >= MIN_RISE) & (ext <= params['climb']))
    top = np.abs(H - hi[:, None]) < 0.05
    cand &= top.sum(axis=1) == 2
    idx = np.flatnonzero(cand)
    V = np.stack([tris['a'], tris['b'], tris['c']], axis=1)[idx]          # (n, 3, 3) x, n, h
    t = top[idx]
    order = np.argsort(~t, axis=1, kind='stable')[:, :2]                   # the two top vertices first
    ends = np.take_along_axis(V, order[:, :, None], axis=1)              # (n, 2, 3)
    return idx, ends, lo[idx], hi[idx]


def sample(raster, u, v, grid):
    """Raster value at map points (NaN off the raster)."""
    k = grid / 512.0
    r, c = np.floor(v * k).astype(int), np.floor(u * k).astype(int)
    ok = (r >= 0) & (r < raster.shape[0]) & (c >= 0) & (c < raster.shape[1])
    out = np.full(len(u), np.nan, np.float32)
    out[ok] = raster[r[ok], c[ok]]
    return out


def classify(ends, lo, hi, rasters, frame):
    """For each candidate: (level, climb sign) where the treads fit, or (-1, 0). The sign is +1 when the floor at
    the top lies on the left of the edge (map axes, v down) and -1 when it lies on the right."""
    s, grid = frame['s'], frame['grid']
    u0, v0 = project(frame, ends[:, 0, 0], ends[:, 0, 1])
    u1, v1 = project(frame, ends[:, 1, 0], ends[:, 1, 1])
    du, dv = u1 - u0, v1 - v0
    ln = np.maximum(np.hypot(du, dv), 1e-9)
    nu, nv = -dv / ln, du / ln                                        # left normal in map axes
    off = PROBE * s
    level = np.full(len(lo), -1, np.int64)
    sign = np.zeros(len(lo), np.int64)
    best = np.full(len(lo), np.inf)
    for lev, ras in rasters:
        for sg in (1, -1):
            votes = np.zeros(len(lo), np.int64)
            err = np.zeros(len(lo))
            for t in SAMPLES:
                pu, pv = u0 + t * du, v0 + t * dv
                top = sample(ras, pu + sg * off * nu, pv + sg * off * nv, grid)
                bot = sample(ras, pu - sg * off * nu, pv - sg * off * nv, grid)
                e = np.nan_to_num(np.abs(top - hi) + np.abs(bot - lo), nan=np.inf)
                votes += (np.abs(top - hi) <= FLOOR_TOL) & (np.abs(bot - lo) <= FLOOR_TOL)
                err += e
            # a riser lower than twice FLOOR_TOL fits both ways round: the side with the smaller error is the top
            hit = (votes * 2 > len(SAMPLES)) & (err < best)
            level[hit], sign[hit], best[hit] = lev, sg, err[hit]
    return level, sign, (u0, v0, u1, v1), (nu, nv)


def climb_angle(nu, nv, sign):
    """Map angle (degrees, 0 east, clockwise) of the climbing direction: towards the top tread."""
    return math.degrees(math.atan2(sign * nv, sign * nu)) % 360


def axis_angle(line):
    (x0, y0), (x1, y1) = line.coords[0], line.coords[-1]
    return math.degrees(math.atan2(y1 - y0, x1 - x0)) % 180


def angle_diff(a, b, period=180.0):
    d = abs(a - b) % period
    return min(d, period - d)


def flights(lines, gap, min_count=MIN_FLIGHT, max_deg=FLIGHT_DEG):
    """Groups of near-parallel lines, neighbours closer than `gap` and overlapping along their length. lines:
    list of LineString. Returns lists of indices, each at least min_count long."""
    n = len(lines)
    ang = [axis_angle(l) for l in lines]
    adj = [[] for _ in range(n)]
    for i in range(n):
        a = math.radians(ang[i])
        d = (math.cos(a), math.sin(a))
        for j in range(i + 1, n):
            if angle_diff(ang[i], ang[j]) > max_deg:
                continue
            if lines[i].distance(lines[j]) >= gap:
                continue
            pi = [x * d[0] + y * d[1] for x, y in lines[i].coords]
            pj = [x * d[0] + y * d[1] for x, y in lines[j].coords]
            if min(max(pi), max(pj)) - max(min(pi), min(pj)) <= 0:      # no overlap along the steps
                continue
            perp = abs(-(lines[j].centroid.x - lines[i].centroid.x) * d[1]
                       + (lines[j].centroid.y - lines[i].centroid.y) * d[0])
            if perp < 0.02:                                              # collinear pieces of one step
                continue
            adj[i].append(j)
            adj[j].append(i)
    seen, out = set(), []
    for i in range(n):
        if i in seen or not adj[i]:
            continue
        comp, stack = [], [i]
        seen.add(i)
        while stack:
            k = stack.pop()
            comp.append(k)
            for m in adj[k]:
                if m not in seen:
                    seen.add(m)
                    stack.append(m)
        if len(comp) >= min_count:
            out.append(sorted(comp))
    return out


def build(bundle):
    t0 = time.time()
    frame = bundle.frame()
    params = frame['params']
    s, grid = frame['s'], frame['grid']
    tris = collision.load(bundle.path('collision.npz'))
    levels = [lv['level'] for lv in frame.get('levels', [])] or [0]
    rasters = [(lev, np.load(bundle.path('heights', f'L{lev}.npy'))) for lev in levels
               if bundle.exists('heights', f'L{lev}.npy')]
    idx, ends, lo, hi = riser_candidates(tris, params)
    level, sign, (u0, v0, u1, v1), (nu, nv) = classify(ends, lo, hi, rasters, frame)
    feats = bundle.read_features('geometry', 'walkable.geojson')
    edges = bundle.read_features('geometry', 'edges.geojson')
    clear = CLEAR_PX * 512 / grid
    thick = shapely.union_all([e['geometry'] for e in edges if e['properties']['line_class'] not in ('exit',)])
    keep_out = thick.buffer(clear) if not thick.is_empty else None
    seen, out = set(), []
    counts = {'candidates': int(len(idx)), 'risers': int((level >= 0).sum())}
    for lev in sorted(set(level[level >= 0].tolist())):
        area = union([f for f in feats if f['properties']['kind'] == 'walkable'
                      and f['properties']['level'] == lev], {'walkable'}).buffer(-clear)
        if keep_out is not None:
            area = area.difference(keep_out)
        sel = np.flatnonzero(level == lev)
        segs = [LineString([(u0[k], v0[k]), (u1[k], v1[k])]) for k in sel]
        ups = {k: climb_angle(nu[k], nv[k], sign[k]) for k in sel}
        tops = {k: (float(lo[k]), float(hi[k])) for k in sel}
        merged = shapely.line_merge(shapely.union_all(segs)).intersection(area)
        lines = [ln for ln in lines_of(shapely.line_merge(merged)) if ln.length >= params['min_step_len'] * s]
        # per line: climbing direction and heights from the risers under it
        tree = shapely.STRtree(segs)
        props = []
        for ln in lines:
            near = tree.query(ln.buffer(0.05))
            ks = [sel[j] for j in near] or [sel[0]]
            x = sum(math.cos(math.radians(ups[k])) for k in ks)
            y = sum(math.sin(math.radians(ups[k])) for k in ks)
            props.append({'up': round(math.degrees(math.atan2(y, x)) % 360, 1),
                          'h': [round(min(tops[k][0] for k in ks), 2), round(max(tops[k][1] for k in ks), 2)]})
        groups = flights(lines, FLIGHT_GAP * s)
        flight_of = {}
        for g in groups:
            rect = shapely.union_all([lines[k] for k in g]).minimum_rotated_rectangle
            hs = [props[k]['h'] for k in g]
            x = sum(math.cos(math.radians(props[k]['up'])) for k in g)
            y = sum(math.sin(math.radians(props[k]['up'])) for k in g)
            fid = unique_id(seen, stable_id('flight', lev, rect))
            out.append(feature(fid, 'flight', rect, level=lev, count=len(g),
                               up=round(math.degrees(math.atan2(y, x)) % 360, 1),
                               h=[min(h[0] for h in hs), max(h[1] for h in hs)]))
            for k in g:
                flight_of[k] = fid
        loose = params.get('loose_steps', True)
        for k, ln in enumerate(lines):
            if k not in flight_of and not loose:
                continue
            fid = unique_id(seen, stable_id('step', lev, ln))
            out.append(feature(fid, 'step', ln, level=lev, flight=flight_of.get(k), **props[k]))
        counts[f'L{lev}_steps'] = len(lines)
        if not loose:
            counts[f'L{lev}_loose_dropped'] = sum(1 for k in range(len(lines)) if k not in flight_of)
        counts[f'L{lev}_flights'] = len(groups)
    bundle.write_features(out, 'geometry', 'steps.geojson')
    bundle.log('steps', t0, **counts)
    return out
