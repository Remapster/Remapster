"""SPEC 13: the criteria for an agent's drawing (L1 to L12; L13 is the owner's review). `measure` reads the data, the
drawing in zones/.../, map.png and the art, and returns rows for check's report; nothing here writes outside the work root.

L1 judges the drawn walls against the art's wall mask at the art's best chamfer shift when the four quadrants of the
drawing agree on it (within QUAD_AGREE px of the whole drawing's shift), else at zero shift."""
import os

import numpy as np
import shapely
from PIL import Image
from scipy import ndimage
from shapely.geometry import Polygon

from . import compose as C
from . import drawcheck as DC
from . import structure as ST
from .bundle import union

ROI = 64              # px around the drawing's box that the art is read in
QUAD_AGREE = 3        # px at 2048
QUAD_MIN = 0.10       # share of the drawn wall pixels a quadrant needs to count in the offset rule
QUAD_LIMIT = 16       # px: check.SHIFT_RANGE, the search limit
NEAR, CAP = 4, 24     # px: L1's "within" and "beyond"
L1_PASS = {'within': 0.60, 'p90': 8.0, 'beyond': 0.05}
ROOF_MAX = 4.0        # yalm²: L5
HIDDEN_NEAR = 1.0     # yalm: a street edge under a crossbar counts as drawn hidden this close to walls-hidden
SAMPLE_UNDER = 0.25   # yalm between L7's samples along the street edge under a crossing
ON_EDGE = 0.25        # yalm: a `walls` line this close runs along the street edge
INSET = 0.25          # yalm: the crossing piece shrinks by this before taking the street edge under it
COVER_MIN = 0.5       # share of a crossing piece that floor-L1+ must cover (L7)
LUM_SLACK = 3         # 0..255: "not darker" allows this much
SAMPLE_STEP = 1.0     # yalm between L9's sample points along a wall, and its steps out from the wall
WALL_OK = 0.8         # share of a wall's L9 points that must be in order
SIMPLE = {'vpm': 40, 'short': 0.10, 'axis': 0.60}   # L12


def grid_ref(x, y, cell=32.0, origin=16.0):
    """The map's grid square of a point in map units, such as G-7 (columns lettered, rows numbered)."""
    c, r = int((x - origin) // cell), int((y - origin) // cell)
    return f'{chr(65 + max(0, min(c, 14)))}-{max(0, min(r, 14)) + 1}'


def line_stats(mask, wall_dist, dxdy=(0, 0)):
    if dxdy != (0, 0):
        mask = np.roll(mask, (dxdy[1], dxdy[0]), axis=(0, 1))
    dist = wall_dist[mask]
    if not dist.size:
        return None
    near = dist[dist <= CAP]
    return {'px': int(dist.size), 'within_4px': round(float((dist <= NEAR).mean()), 4),
            'p90': round(float(np.percentile(near, 90)), 2) if near.size else None,
            'beyond_24px': round(float((dist > CAP).mean()), 4)}


def l1_pass(s):
    return bool(s and s['within_4px'] >= L1_PASS['within'] and s['p90'] is not None and s['p90'] <= L1_PASS['p90']
                and s['beyond_24px'] <= L1_PASS['beyond'])


def quadrant_shifts(mask, wall_dist, chamfer):
    """(best chamfer shift or None, share of the drawn wall pixels) of each quadrant of the drawn walls, split at
    their median x and y: NW, NE, SW, SE."""
    ys, xs = np.nonzero(mask)
    if not len(xs):
        return []
    mx, my = int(np.median(xs)), int(np.median(ys))
    out = []
    for qy in (slice(None, my), slice(my, None)):
        for qx in (slice(None, mx), slice(mx, None)):
            q = np.zeros_like(mask)
            q[qy, qx] = mask[qy, qx]
            n = int(q.sum())
            out.append((tuple(chamfer(q, wall_dist)[1:]) if n else None, n / len(xs)))
    return out


def judged_quadrants(quads):
    """The quadrants the offset rule uses: at least QUAD_MIN of the drawn wall pixels and a best shift inside the
    search range (one at the limit has found no fit, only the edge of the search)."""
    return [q for q, share in quads if q is not None and share >= QUAD_MIN
            and abs(q[0]) < QUAD_LIMIT and abs(q[1]) < QUAD_LIMIT]


def drawing_vs_art(walls, floor, art_floor, art_walls, render_svg, chamfer, size=2048):
    """L1: the drawn `walls` against the art's wall mask, and the drawn floor's IoU with the art's floor, at zero
    shift and at the art's offset; the offset is used when the quadrants agree. Per wall, its share within 4 px at
    the judged shift (for naming the regions that cause a miss)."""
    mask = ST.line_mask(walls, render_svg, size)
    geo = C.poly_mask(floor, size) if not floor.is_empty else np.zeros((size, size), bool)
    ys, xs = np.nonzero(geo | mask)
    if len(xs):     # the art's legend, title and border lie outside the drawing's box (as check.compare's ROI)
        roi = np.zeros_like(geo)
        roi[max(ys.min() - ROI, 0):ys.max() + ROI, max(xs.min() - ROI, 0):xs.max() + ROI] = True
        art_floor, art_walls = art_floor & roi, art_walls & roi
    wall_dist = ndimage.distance_transform_edt(~art_walls)
    _, dx, dy = chamfer(mask, wall_dist)
    quads = quadrant_shifts(mask, wall_dist, chamfer)
    used = judged_quadrants(quads)
    consistent = len(used) >= 2 and all(abs(q[0] - dx) <= QUAD_AGREE and abs(q[1] - dy) <= QUAD_AGREE for q in used)
    judged = (dx, dy) if consistent else (0, 0)

    def iou(dxdy):
        g = np.roll(geo, (dxdy[1], dxdy[0]), axis=(0, 1))
        return round(float((g & art_floor).sum() / max((g | art_floor).sum(), 1)), 4)

    per_wall = []
    for i, ln in enumerate(walls):
        s = line_stats(ST.line_mask([ln], render_svg, size), wall_dist, judged)
        if s:
            c = ln.interpolate(0.5, normalized=True)
            per_wall.append({'wall': i, 'length_u': round(ln.length, 1), **s, 'at': [round(c.x, 1), round(c.y, 1)],
                             'grid': grid_ref(c.x, c.y)})
    return {'shift': [dx, dy], 'quadrant_shifts': [list(q) if q else None for q, _ in quads],
            'quadrant_shares': [round(sh, 3) for _, sh in quads], 'quadrants_used': len(used),
            'consistent': consistent, 'judged_at': list(judged),
            'zero': line_stats(mask, wall_dist), 'at_shift': line_stats(mask, wall_dist, (dx, dy)),
            'judged': line_stats(mask, wall_dist, judged),
            'iou_zero': iou((0, 0)), 'iou_shift': iou((dx, dy)), 'per_wall': per_wall}


def miss_regions(per_wall, top=8):
    """Grid squares whose walls carry the most off-art length (px beyond 4 px at the judged shift)."""
    by = {}
    for w in per_wall:
        off = w['px'] * (1 - w['within_4px'])
        g = by.setdefault(w['grid'], {'grid': w['grid'], 'off_px': 0.0, 'px': 0, 'walls': 0})
        g['off_px'] += off
        g['px'] += w['px']
        g['walls'] += 1
    rows = sorted(by.values(), key=lambda g: -g['off_px'])[:top]
    total = sum(w['px'] * (1 - w['within_4px']) for w in per_wall) or 1.0
    return [{**g, 'off_px': int(g['off_px']), 'share_of_miss': round(g['off_px'] / total, 3),
             'within_4px': round(1 - g['off_px'] / max(g['px'], 1), 3)} for g in rows]


def crossings(feats, edges, overlaps, floors, hidden, walls, Y):
    """L7 per crossing: the share of the crossing piece in floor-L1+; of the level-0 edge under it (sampled every
    SAMPLE_UNDER yalm), the share within HIDDEN_NEAR yalm of `walls-hidden`, and the share that a `walls` line runs
    along (within ON_EDGE yalm: the street wall drawn across the bar, which it should not be). Sampling, not
    overlays: GEOS fails on some drawn line sets."""
    upper = shapely.make_valid(shapely.union_all([shapely.make_valid(g) for k, g in floors.items() if k > 0]
                                                 or [Polygon()]))
    lower = union([f for f in feats if f['properties']['kind'] == 'walkable' and f['properties']['level'] == 0],
                  {'walkable'})
    inner0 = [e['geometry'] for e in edges if e['properties']['kind'] == 'inner' and e['properties']['level'] == 0]
    street = shapely.union_all([lower.boundary, *inner0])
    hidden, walls = [g for g in hidden if g.length > 0], [g for g in walls if g.length > 0]
    hid = shapely.union_all(hidden) if hidden else None
    vis = shapely.union_all(walls) if walls else None
    byid = {f['id']: f['geometry'] for f in feats}

    def near(pts, geom, d):
        if geom is None or not len(pts):
            return 0.0
        return float(np.mean(shapely.distance(pts, geom) <= d))

    rows = []
    for o in overlaps:
        if o['kind'] != 'crossing' or o['cover'] != 'piece':
            continue
        piece = byid[o['id']]
        inset = piece.buffer(-INSET * Y)        # the bar's own sides run along street edges and its walls
        under = street.intersection(inset)
        parts = [g for g in getattr(under, 'geoms', [under]) if g.geom_type == 'LineString' and g.length > 0]
        pts = np.array([g.interpolate(t) for g in parts
                        for t in np.arange(0, g.length + 1e-9, SAMPLE_UNDER * Y)], dtype=object)
        rows.append({'id': o['id'], 'at': o['at'], 'grid': grid_ref(*o['at']),
                     'cover': round(piece.intersection(upper).area / piece.area, 3) if piece.area else 0.0,
                     'edge_u': round(under.length, 1),
                     'hidden': round(near(pts, hid, HIDDEN_NEAR * Y), 3) if len(pts) else None,
                     'in_walls': round(near(pts, vis, ON_EDGE * Y), 3) if len(pts) else None})
    for r in rows:
        r['ok'] = r['cover'] >= COVER_MIN and (r['hidden'] is None or r['hidden'] >= 0.5)
    return rows


def lum(png):
    rgb = np.asarray(Image.open(png).convert('RGB')).astype(float)
    return rgb @ np.array([0.299, 0.587, 0.114])


def lum_at(L, x, y, r=1, mask=None):
    """Mean luminance of the (2r+1)² window at map point (x, y), leaving out pixels where `mask` is True (near a
    drawn line, whose ink would be read as the floor's tone); None when nothing is left."""
    k = L.shape[0] / 512.0
    c, rr = int(x * k), int(y * k)
    sl = (slice(max(rr - r, 0), rr + r + 1), slice(max(c - r, 0), c + r + 1))
    win = L[sl]
    if mask is not None:
        win = win[~mask[sl]]
    return float(win.mean()) if win.size else None


def line_mask(lines, shape, Y, near=1.0):
    """True where a pixel of an image `shape` (covering 512 map units) is within `near` yalm of any of `lines`."""
    from PIL import ImageDraw
    k = shape[0] / 512.0
    im = Image.new('1', (shape[1], shape[0]), 0)
    dr = ImageDraw.Draw(im)
    for ln in lines:
        for g in getattr(ln, 'geoms', [ln]):
            dr.line([(x * k, y * k) for x, y in g.coords], fill=1, width=1)
    ink = np.asarray(im, dtype=bool)
    if not ink.any():
        return np.zeros(shape, dtype=bool)
    return ndimage.distance_transform_edt(~ink) <= near * Y * k


def top_level(floors, pt):
    """The highest drawn level whose floor holds the point (the tone map.png shows there), or None."""
    return next((k for k in sorted(floors, reverse=True) if floors[k].contains(pt)), None)


def side_sample(floors, heights, p, n, h_near, k, Y, D, climb):
    """Walk out from the wall along n to D map units in SAMPLE_STEP-yalm steps while the point stays on level k's
    tone and within climb of h_near; (strict point at D or None, the terrace's centre or None). A terrace narrower
    than D is judged at its centre, half way to the farthest such point, away from the line at its far side."""
    far, t = None, 1.0 * Y
    while t <= D + 1e-9:
        q = shapely.Point(p.x + n[0] * t, p.y + n[1] * t)
        if top_level(floors, q) != k or not abs(heights.at(k, q.x, q.y) - h_near) <= climb:
            break
        far = q
        t += SAMPLE_STEP * Y
    strict = far if far is not None and t > D else None
    centre = None
    if far is not None:
        h = (t - SAMPLE_STEP * Y) / 2
        centre = shapely.Point(p.x + n[0] * max(h, Y), p.y + n[1] * max(h, Y))
    return strict, centre


def height_order(floors, walls, heights, L, Y, climb, drop, mask=None):
    """L9 along each drawn wall (SPEC 13): at points every SAMPLE_STEP yalm, the floor 1 yalm to each side (on the
    level map.png shows there); where the rise is over `climb`, the luminance of each side at w + 1 yalm out (w the
    drop-shadow width for that rise), on the same terrace. ok: in different bands the higher side is lighter, else
    it is not darker (LUM_SLACK). Points where a side is narrower than w + 1 are judged at the centre of that terrace
    instead and counted apart (`near`). Pixels where `mask` is True (within 1 yalm of a drawn line) are not read;
    a point with nothing left to read is skipped. One row per wall with judged points."""
    rows = []
    for i, (ln, k_wall) in enumerate(walls):
        strict_ok = strict_n = near_ok = near_n = 0
        dh_max, where = 0.0, None
        steps = max(int(ln.length / (SAMPLE_STEP * Y)), 1)
        for s in range(steps):
            t = (s + 0.5) / steps
            p = ln.interpolate(t, normalized=True)
            a, b = ln.interpolate(max(t - 0.01, 0), normalized=True), ln.interpolate(min(t + 0.01, 1), normalized=True)
            dx, dy = b.x - a.x, b.y - a.y
            m = (dx * dx + dy * dy) ** 0.5
            if m == 0:
                continue
            n = (-dy / m, dx / m)
            sides = []
            for sg in (1, -1):
                q = shapely.Point(p.x + sg * n[0] * Y, p.y + sg * n[1] * Y)
                k = top_level(floors, q)
                h = heights.at(k, q.x, q.y) if k is not None else float('nan')
                sides.append((sg, k, h))
            if any(k is None or not np.isfinite(h) for _, k, h in sides):
                continue
            dh = abs(sides[0][2] - sides[1][2])
            if dh <= climb:
                continue
            w = min(drop['max_yalm'], max(drop['min_yalm'], drop['width_per_yalm'] * dh))
            got = []
            for sg, k, h in sides:
                strict, far = side_sample(floors, heights, p, (sg * n[0], sg * n[1]), h, k, Y, (w + 1) * Y, climb)
                got.append((strict, far, h))
            (hi, lo) = sorted(got, key=lambda g: -g[2])
            same = heights.band(hi[2]) == heights.band(lo[2])

            def judge(pa, pb):
                la, lb = lum_at(L, pa.x, pa.y, mask=mask), lum_at(L, pb.x, pb.y, mask=mask)
                if la is None or lb is None:
                    return None
                return la >= lb - LUM_SLACK if same else la > lb

            if hi[0] is not None and lo[0] is not None:
                ok = judge(hi[0], lo[0])
                if ok is not None:
                    strict_n += 1
                    strict_ok += ok
            elif hi[1] is not None and lo[1] is not None:
                ok = judge(hi[1], lo[1])
                if ok is not None:
                    near_n += 1
                    near_ok += ok
            if dh > dh_max:
                dh_max, where = dh, p
        if strict_n or near_n:
            rows.append({'wall': i, 'level': k_wall, 'dh_max': round(dh_max, 2), 'at': [round(where.x, 1), round(where.y, 1)],
                         'grid': grid_ref(where.x, where.y), 'strict': [strict_ok, strict_n], 'near': [near_ok, near_n],
                         'ok': (strict_ok + near_ok) >= WALL_OK * (strict_n + near_n)})
    return rows


def interiors_drawn(drawing_path, repo='.'):
    d = C.Drawing(drawing_path, repo)
    return sum(len(lns) for _, lns in d.lines('interiors'))


def simplicity_of_edges(edges, Y, axis):
    """L12's numbers for attempt 1: the generated edge lines (cuts left out), with each LineString's own vertices."""
    lines = [e['geometry'] for e in edges if not e['properties'].get('cut')]
    lines = [g for ln in lines for g in (ln.geoms if ln.geom_type == 'MultiLineString' else [ln])]
    return DC.simplicity(lines, Y, axis, sum(len(ln.coords) for ln in lines))


def measure(bundle, art, art_style, result, render_svg, chamfer, art_masks, repo='.', sandbox=None, folder=None):
    """SPEC 13 rows for the drawing in bundle.zone; None when there is none. `result` is check's result so far
    (interiors, overlaps). `folder` holds drawing.svg, labels.json and map.png (default bundle.zone)."""
    from . import sandbox as SB
    folder = folder or bundle.zone
    path = os.path.join(folder, 'drawing.svg')
    if not os.path.exists(path):
        return None
    frame = bundle.frame()
    Y, size = frame['s'], frame['grid']
    data = DC.Data(bundle)
    drawing = DC.read_drawing(path, repo)
    lp = os.path.join(folder, 'labels.json')
    labels = C.read_labels(lp) if os.path.exists(lp) else None
    dc = DC.check(drawing, data, labels, repo, finished=True)
    names = lambda key: sorted({c for c, _, _ in dc[key]})
    out = {'drawcheck': {'errors': [m for _, m, _ in dc['errors']], 'warnings': [m for _, m, _ in dc['warnings']],
                         'error_checks': names('errors'), 'warning_checks': names('warnings'),
                         'measures': dc['measures']}}
    geometry = set(DC.GEOMETRY)
    out['L2'] = {'failed': sorted(set(out['drawcheck']['error_checks']) & geometry),
                 'ok': not (set(out['drawcheck']['error_checks']) & geometry)}
    out['L3'] = {'errors': [m for c, m, _ in dc['errors'] if c == 'exits'],
                 'exits': [f'{f["id"]} → {f["properties"]["dest_zone"]}' for f in data.exits]}
    out['L3']['ok'] = not out['L3']['errors']
    out['L4'] = {'errors': [m for c, m, _ in dc['errors'] if c == 'markers'],
                 'markers': [f['properties'].get('marker', f['id']) for f in data.markers]}
    out['L4']['ok'] = not out['L4']['errors']
    spill = {k: v['largest_spill_yalm2'] for k, v in dc['measures'].items() if k.startswith('L')
             and isinstance(v, dict) and 'largest_spill_yalm2' in v}
    out['L5'] = {'largest_spill_yalm2': spill, 'ok': all(v <= ROOF_MAX for v in spill.values())}
    its = result.get('interiors', [])
    rooms = dc['measures'].get('rooms', {})
    out['L6'] = {'reached': sum(i['reached_spans'] > 0 for i in its), 'sub_areas': len(its),
                 'drawn_shapes': interiors_drawn(path, repo), 'room_floor_drawn': rooms,
                 'interiors_spill_share': dc['measures'].get('interiors_spill_share'),
                 'room_errors': [m for c, m, _ in dc['errors'] if c == 'rooms']}
    out['L6']['ok'] = (out['L6']['reached'] == len(its) and out['L6']['drawn_shapes'] > 0
                       and not out['L6']['room_errors'])
    feats = bundle.read_features('geometry', 'walkable.geojson')
    edges = bundle.read_features('geometry', 'edges.geojson')
    floors = {k: shapely.make_valid(g) for k, g in drawing.floors.items()}
    rows = crossings(feats, edges, result.get('overlaps', []), floors, drawing.hidden, drawing.walls, Y)
    out['L7'] = {'rows': rows, 'ok': all(r['ok'] for r in rows)}
    from . import decorcheck
    dk = decorcheck.zone_check(bundle, repo) if folder == bundle.zone else None
    if dk is None:
        out['L8'] = {'ok': None, 'note': "no decor.svg: stairs are the decorator's (SPEC 20)"}
    else:
        out['L8'] = {'flights': dk['measures']['stairs'], 'errors': [m for c, m, _ in dk['errors'] if c == 'stairs']}
        out['L8']['ok'] = not out['L8']['errors']
    decor_svg = os.path.join(folder, 'decor.svg')
    treads = ([t for _, ts in decorcheck.read_decor(decor_svg, repo).flights for t in ts]
              if os.path.exists(decor_svg) else [])
    png = os.path.join(folder, 'map.png')
    if os.path.exists(png):
        tokens = C.load_tokens(repo)
        town = frame['params']['theme_kind'] in ('town', 'dungeon')
        sh = tokens['shading']['height']
        lv = sorted(floors) or [0]
        heights = C.Heights(bundle.zone, lv, sh['bands_town'] if town else sh['bands_field'])
        cd = C.Drawing(path, repo)
        walls = [(ln, C.wall_level(lns, floors, Y)) for _, lns in cd.lines('walls') for ln in lns]
        L = lum(png)
        drawn = [ln for ln, _ in walls] + list(drawing.hidden) + treads
        rows = height_order(floors, walls, heights, L, Y, frame['params']['climb'], tokens['shading']['drop'],
                            mask=line_mask(drawn, L.shape, Y))
        tot = lambda key, j: sum(r[key][j] for r in rows)
        out['L9'] = {'walls': len(rows), 'ok_walls': sum(r['ok'] for r in rows),
                     'strict': [tot('strict', 0), tot('strict', 1)], 'near': [tot('near', 0), tot('near', 1)],
                     'misses': [r for r in rows if not r['ok']]}
        out['L9']['ok'] = bool(rows) and all(r['ok'] for r in rows)
    else:
        out['L9'] = {'ok': None, 'note': 'no map.png (run compose)'}
    if art is not None:
        floor, walls = art_masks(art, art_style)
        allf = shapely.union_all(list(floors.values())) if floors else Polygon()
        a = drawing_vs_art(drawing.walls, allf, floor, walls, render_svg, chamfer, size)
        a['miss_regions'] = miss_regions(a['per_wall'])
        a['ok'] = l1_pass(a['judged'])
        out['L1'] = a
    sim = dc['measures'].get('simplicity', {})
    att1 = simplicity_of_edges(edges, Y, data.axes)
    town = frame['params']['theme_kind'] in ('town', 'dungeon')
    out['L12'] = {'drawing': sim, 'attempt_1': att1, 'town': town}
    out['L12']['ok'] = (sim.get('vertices_per_100_yalm', 1e9) <= SIMPLE['vpm'] and sim.get('short_share', 1) <= SIMPLE['short']
                        and (not town or (sim.get('axis_share') or 0) >= SIMPLE['axis'])
                        and bool(out.get('L1', {}).get('ok', True)) and out['L2']['ok'])
    box = sandbox or os.path.join(bundle.root, 'agent-in')
    if os.path.isdir(box):
        problems = SB.verify(box, repo, pin=False)
        out['L11'] = {'problems': problems, 'ok': not problems}
    if dk is not None:                            # the decorator's layers and labels (SPEC 19)
        dbox = SB.folder_of(bundle, 'decorator')
        problems = SB.verify(dbox, repo, pin=False) if os.path.isdir(dbox) else []
        out['decor'] = {'errors': [m for _, m, _ in dk['errors']], 'warnings': [m for _, m, _ in dk['warnings']],
                        'sandbox': problems, 'elements': dk['measures']['decor_elements'],
                        'labels': len(dk['measures']['labels']),
                        'explained': sum(bool(r['by']) for r in dk['measures']['explained'] if not r['in_room']),
                        'pieces': sum(not r['in_room'] for r in dk['measures']['explained'])}
        out['decor']['ok'] = not dk['errors'] and not problems
    return out
