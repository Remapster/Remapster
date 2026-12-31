"""What lies over the ways past the exits (SPEC 39, style guide E-04): whether one runs underground, under an overhang or
through a building or gate. compose dashes the sides of such a way.

It goes by the map's models as the game shows them (`extract.scene`, nothing trimmed). From the floor at the exit the way's
own floor is followed outward, point by point, over the surface nearest in height; a point is covered when any surface lies
HEAD or more over it. Leaves and branches (alpha-tested meshes) are none: a road under trees is open. A way is covered when
most of its points are, of those the models know, and from where its open stretch at the exit ends (`begins`). On a map with
the look of a dungeon it is not when the map's own floor before it is covered too: in a cave rock lies over everything. A gate is told
by a door of the data at the way; a building or an upper floor there the cartographer marks (E-02; Akaden and Spalose, 2026-12-30). The answer stays
in `<cache>/overhead.json`, so only the first compose of a drawing reads the models."""
import functools
import hashlib
import json
import logging
import os

import numpy as np
import shapely
import shapely.geometry

from . import imgio
from .bundle import atomic_write, json_text

log = logging.getLogger('mapgen')

FILE = 'overhead.json'
HEAD = 2.0                # yalm: a surface this far over the floor is no kerb, step or ground beside it
STEP = 4.0                # yalm: from one point to the next the floor changes no more than this
POINTS = 80               # about how many points of a way are looked at
SHARE = 0.6               # of those with any surface have something over them on a covered way: a gate at its start is not enough
OPEN = 4.0                # map units: a shorter open stretch before a tunnel counts to it
GATE = 5.0                # map units: a door of the data this near to the way is the gate it goes through
BEFORE = 10.0             # map units: so far before its mouth the map's own floor tells whether the way is in a cave


def grid(way):
    """Points spread evenly over the way, about POINTS."""
    x0, y0, x1, y1 = way.bounds
    d = max((way.area / POINTS) ** 0.5, 0.05)
    x, y = np.meshgrid(np.arange(x0 + d / 2, x1, d), np.arange(y0 + d / 2, y1, d))
    pts = np.stack([x.ravel(), y.ravel()], 1)
    pts = pts[shapely.contains_xy(way, pts)]
    return pts if len(pts) else np.array([way.representative_point().coords[0]])


def heights_at(tri, h, pts):
    """[the heights of the triangles over or under each point, ascending]; `tri` (T, 3, 2) and `pts` in map units."""
    lo, hi, out = tri.min(1), tri.max(1), []
    for p in pts:
        at = np.flatnonzero(((lo <= p) & (hi >= p)).all(1))
        a, u, v, w = tri[at, 0], tri[at, 1] - tri[at, 0], tri[at, 2] - tri[at, 0], p - tri[at, 0]
        det = u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0]
        flat = np.abs(det) > 1e-9                 # an upright wall has no height over a point
        det = np.where(flat, det, 1)
        s, t = (w[:, 0] * v[:, 1] - w[:, 1] * v[:, 0]) / det, (u[:, 0] * w[:, 1] - u[:, 1] * w[:, 0]) / det
        ok = flat & (s >= -1e-6) & (t >= -1e-6) & (s + t <= 1 + 1e-6)
        z = h[at]
        out.append(np.sort((z[:, 0] * (1 - s - t) + z[:, 1] * s + z[:, 2] * t)[ok]))
    return out


def covered_share(pts, over, start, floor):
    """The share of the points with something over them, of those with any surface: the models often end before the way."""
    under = covered_points(pts, over, start, floor)
    return sum(under.values()) / max(len(under), 1)


def begins(under, start):
    """How far from the exit a covered way's roof begins, 0 when it does so within OPEN: the distance that parts the points
    of `covered_points` best into open ones before it and covered ones from it on. Where the models know nothing before it, that is no open stretch."""
    far = np.array([start[i] for i in under])
    roof = np.array(list(under.values()), bool)
    at = np.unique(far)
    wrong = [(roof & (far < d)).sum() + (~roof & (far >= d)).sum() for d in at]
    d = float(at[int(np.argmin(wrong))]) if len(at) else 0.0
    return d if d > OPEN and (~roof & (far < d)).any() else 0.0


def covered_points(pts, over, start, floor):
    """{number of a point with any surface: whether something lies over it}, from the exit outward. `over`: the heights at each
    (`heights_at`); `start`: how far each lies from the exit; `floor`: the height there."""
    done, under = [], {}
    for i in np.argsort(start):
        if done:
            by = min(done, key=lambda d: np.hypot(*(pts[d[0]] - pts[i])))
            floor = by[1]
        h, here = over[i], floor
        if len(h):
            z = h[np.argmin(np.abs(h - floor))]
            here = z if abs(z - floor) <= STEP else floor
            under[int(i)] = bool(h[-1] > here + HEAD)
        done.append((i, here))
    return under


MODELS = True          # False: ask no models, what the map had stands (the map editor, which never changes a way)


def triangles(bundle, ways):
    """[(tri, h) near each way] from the map's models, all but leaves and branches, in map units and yalm; None without them."""
    if not MODELS:
        return None
    from . import extract as X
    from .frame import project
    try:
        sc = X.scene(bundle)
    except (Exception, SystemExit) as e:          # another computer, without the game or the cache
        if isinstance(e, FileNotFoundError):
            log.warning('compose: the game is not on this computer, so what lies over the ways past the exits stays as the map had it')
        else:
            log.warning(f'compose: no models to tell what lies over the ways past the exits ({type(e).__name__}: {e})')
        return None
    frame, out = bundle.frame(), [([], []) for _ in ways]
    r, k = frame['record'], frame['s']            # the ways' boxes in the world, so that few points have to be projected
    boxes = [((x0 + r['off_x']) / k, -(y1 + r['off_y']) / k, (x1 + r['off_x']) / k, -(y0 + r['off_y']) / k) for x0, y0, x1, y1 in (w.bounds for w in ways)]
    for p in sc.placed:
        if not len(p.xnh) or p.alpha_test:
            continue
        (a0, b0), (a1, b1) = p.xnh[:, :2].min(0), p.xnh[:, :2].max(0)
        for n, (x0, y0, x1, y1) in enumerate(boxes):
            if a0 <= x1 and a1 >= x0 and b0 <= y1 and b1 >= y0:
                t = p.xnh[p.tri]
                lo, hi = t[..., :2].min(1), t[..., :2].max(1)
                t = t[(lo <= (x1, y1)).all(1) & (hi >= (x0, y0)).all(1)]
                if len(t):
                    out[n][0].append(np.stack(project(frame, t[..., 0], t[..., 1]), -1))
                    out[n][1].append(t[..., 2])
    return [(np.concatenate(t).astype(float), np.concatenate(h).astype(float)) if t else (np.zeros((0, 3, 2)), np.zeros((0, 3)))
            for t, h in out]


def floor_beside(read, way, floors, near):
    """The height of the floor the way goes on from: the median of its level's height map within `near` of the way.
    `read(k)`: that height map."""
    from .compose import geom_window, poly_part
    for k in sorted(floors, key=lambda k: floors[k].distance(way)):
        try:
            h = read(k)
        except FileNotFoundError:
            continue
        for reach in (near, 4 * near, 12 * near):
            part = way.buffer(reach)
            win = geom_window(part, len(h))
            got = h[win][poly_part(part, len(h), win)[1] & np.isfinite(h[win])]
            if got.size:
                return float(np.median(got))
    return None


def doors(bundle):
    """The doors of the data, as one shape."""
    found = bundle.read_features('geometry', 'features.geojson') if bundle.exists('geometry', 'features.geojson') else []
    return shapely.union_all([shapely.geometry.shape(f['geometry']) for f in found if f['properties'].get('kind') == 'door'])


def before(way, ground, near):
    """The map's own floor in front of a way's mouth, within BEFORE of it; None without any."""
    parts = [g for g in shapely.get_parts(way.buffer(BEFORE).intersection(ground.buffer(-near))) if g.area > 1]
    return min(parts, key=way.distance, default=None)


def shares(bundle, ways, floors, near, cave=False):
    """[covered share, where that begins (`begins`)] of each of `ways` ([(polygon, floor it goes on from)]), None where nothing
    is known of it. With `cave` a third number: the covered share of the map's own floor before the way (`before`)."""
    if not ways:
        return []
    frame = bundle.frame()
    key = hashlib.sha256(json.dumps([[[round(c, 2) for c in p] for p in w.exterior.coords] for w, _ in ways]
                                    + [frame.get('client'), frame.get('cut'), frame['s'], HEAD, STEP, POINTS, OPEN, 4] + [BEFORE] * cave).encode()).hexdigest()[:24]
    path = os.path.join(bundle.cache, FILE)
    try:
        with open(path, encoding='utf-8') as fh:
            kept = json.load(fh)
        if kept['key'] == key:
            return kept['shares']
    except (OSError, ValueError, KeyError):
        pass
    fronts = [before(w, ground, near) if cave else None for w, ground in ways]
    near_by = triangles(bundle, [w if front is None else shapely.union(w, front) for (w, _), front in zip(ways, fronts)])
    if near_by is None:
        return [None] * len(ways)
    read, out = functools.cache(lambda k: imgio.read_height(bundle.zone, f'heightmap.L{k}')[0]), []
    for (way, ground), front, (tri, h) in zip(ways, fronts, near_by):
        pts = grid(way)
        over = heights_at(tri, h, pts)
        beside = floor_beside(read, way, floors, near)
        if beside is None:
            beside = min((z[0] for z in over if len(z)), default=None)
        if beside is None or not any(map(len, over)):
            out.append(None)
            continue
        start = shapely.distance(shapely.points(pts), ground)
        under = covered_points(pts, over, start, beside)
        out.append([round(sum(under.values()) / len(under), 2), round(begins(under, start), 2)])
        if cave:
            pts = grid(front) if front is not None else []
            out[-1].append(round(covered_share(pts, heights_at(tri, h, pts), shapely.distance(shapely.points(pts), way), beside), 2) if len(pts) else 0.0)
    os.makedirs(bundle.cache, exist_ok=True)
    atomic_write(path, json_text({'key': key, 'shares': out}))
    return out
