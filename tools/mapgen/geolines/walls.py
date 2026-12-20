"""One map's wall lines from its textured geometry: walls.svg beside the surveyor's layer maps (extract build, SPEC 30).

walls.svg is on the 2048 px frame, one group `walls-<layer>` per trim layer, each line a <path> with its median height
in yalm as data-h and its layer as data-trace. The lines are where the geometry puts them (straightened and rounded to
whole pixels by geolines.clean); the cartographer copies, moves, cuts or adds them.

Ids are made from each line's content, not its place in the file: `wall-t<h>`, where <h> is 5 hex digits of a hash of
the layer, the line's two ends (in either order; a closed line: its bounds) and its length to the pixel. The same trim
traces to the same ids, and a retrace that changes some lines leaves the others' ids as they were. Lines whose hashes
collide get `x2`, `x3`, ... after the first (ordered by their points, not by trace order). The drawing keeps a traced
line's id (layout.PIECE), so `wall-t3f9a` in drawing.svg is that line of walls.svg. The root carries
data-trace-sha, the first 12 hex digits of the sha256 of the file after its first line: which trace a copy is.

The layers are traced in parallel, one process each (forked, where the platform forks); the file is the same as a
serial trace's, byte for byte. A layer traced before from the very same triangles, cut, frame and code comes from the
map's cache (`geometry/traces/`, trace_digest): the surveyor's last preview and agent-out's replay trace it once.
"""
import concurrent.futures
import glob
import hashlib
import logging
import multiprocessing
import os
import pickle
import time

import numpy as np
import shapely

from . import clean as C, detect as D
from ..imgio import atomic_write

log = logging.getLogger('mapgen')

# Keep or drop, from the geometry alone.
WALL_UP = 1.5         # yalm: a wall must stand this high over the floor it meets (stairs, kerbs, planters are lower)
WALL_DOWN = 1.5       # yalm: a drop off a floor's edge this deep is a ledge or cliff; a step is not
FLOOR_DEPTH = 1.5     # yalm: a line must have floor this far in on one side (a wall top or rail top has not)
BURIED = 8.0          # yalm under the top surface (under the cut): deeper lines are hidden under the floor above
FACE_PROBE = 1.0      # yalm off a line, away from its side-by-side partner, where the face test looks for floor
FLOOR_BAND = 0.5      # yalm: ... at the line's height, give or take this
SPUR = 1.0            # yalm: a dangling stub this short at a junction is a corner's tail or a bump's side
MIN_LENGTH = 2.0      # yalm: shorter lines are posts, door jambs, furniture feet
MIN_STUB = 3.0        # yalm: a line with one end on another line and one free: shorter is a jamb, a bench, a tick
MIN_ALONE = 4.0       # yalm: a line touching no other: shorter is a crate side, a cart, a bench
CLEAN_ROUNDS = 6      # most rounds of dedupe, uncross, join, square and tidy (rounding can bring a cut end back beside)
MIN_LOOP = 8.0        # yalm round: smaller closed lines are wells, posts, crates, planters
TOUCH = 1.0           # px: an end this close to another line touches it


def sized(lines, ppy):
    """Drop lines too small to be walls, by length and by how they touch other lines."""
    if not lines:
        return lines
    geoms = [shapely.LineString(ln.ring()[:, :2]) for ln in lines]
    tree = shapely.STRtree(geoms)
    out = []
    for i, ln in enumerate(lines):
        L = ln.length() / ppy
        if ln.closed:
            if L >= MIN_LOOP:
                out.append(ln)
            continue
        if L < MIN_LENGTH:
            continue
        touch = 0
        for e in (ln.pts[0, :2], ln.pts[-1, :2]):
            near = tree.query(shapely.Point(e), predicate='dwithin', distance=TOUCH)
            touch += any(j != i for j in near)
        if L >= (MIN_ALONE, MIN_STUB, MIN_LENGTH)[touch]:
            out.append(ln)
    return out


def layer_lines(layer, frame):
    """(lines, stats) of one layer."""
    st = {}
    t0 = time.time()

    def lap(name):
        st.setdefault('t', {})[name] = round(time.time() - t0, 1)
        log.info('  %s %s: %.1f s', layer.name, name, time.time() - t0)
    floor, wall = D.classify(layer.tri)
    floor &= ~layer.alpha & ~layer.scenery
    wall &= ~layer.alpha & ~layer.scenery
    m = D.meetings(layer.tri, floor, wall)
    st['meetings'] = len(m.p0)
    lap('meetings')
    keep = D.below_cut(layer, frame, m.p0) & D.below_cut(layer, frame, m.p1)
    st['under_cut'] = int(keep.sum())
    idx = np.flatnonzero(keep)
    mid = (m.p0[idx] + m.p1[idx]) / 2
    walls = D.Walls(layer.tri, wall)
    up = D.standing(walls, mid[:, :2], mid[:, 2], WALL_UP)
    st['standing'] = int(up.sum())
    rest = idx[~up]
    floors = D.Surfaces(layer.tri, floor)
    down = D.ledge(floors, m.p0[rest], m.p1[rest], WALL_DOWN, WALL_UP)
    st['ledge'] = int(down.sum())
    keep[:] = False
    keep[idx[up]] = True
    keep[rest[down]] = True
    st['tall'] = int(keep.sum())
    solids = D.Surfaces(layer.tri, ~layer.alpha & (D.normals(layer.tri)[1] > 1e-6))
    e0, e1 = D.open_edges(layer.tri, floor, solids, WALL_DOWN, WALL_UP)
    e_mid = (e0 + e1) / 2
    e_keep = D.below_cut(layer, frame, e0) & D.below_cut(layer, frame, e1) & \
        ~D.standing(walls, e_mid[:, :2], e_mid[:, 2], WALL_UP)       # a rim running on under a wall is not seen
    e0, e1 = e0[e_keep], e1[e_keep]
    st['open_edges'] = len(e0)
    p0, p1 = np.vstack([m.p0[keep], e0]), np.vstack([m.p1[keep], e1])
    ok = D.floored(floors, p0, p1, FLOOR_DEPTH, FLOOR_BAND)
    p0, p1 = p0[ok], p1[ok]
    st['bounds_floor'] = int(ok.sum())
    mid = (p0 + p1) / 2
    ok = mid[:, 2] >= solids.top(mid[:, :2], D.cut_at(layer, frame, mid)) - BURIED
    p0, p1 = p0[ok], p1[ok]
    st['not_buried'] = int(ok.sum())
    lap('tests')
    ppy = frame['s'] * 4          # px per yalm on the 2048 frame
    a = np.c_[D.to_px(frame, p0), p0[:, 2]]
    b = np.c_[D.to_px(frame, p1), p1[:, 2]]
    inside = np.all((a[:, :2] >= 0) & (a[:, :2] <= 2048) & (b[:, :2] >= 0) & (b[:, :2] <= 2048), axis=1)
    a, b = a[inside], b[inside]                      # scenery past the map's frame
    lines = C.chain(a, b, ppy, SPUR * ppy)
    st['chained'] = len(lines)
    lap('chain')
    lines = C.collinear(lines)

    def is_floor(q, h):
        r, sc = frame['record'], frame['s']
        w = np.stack([(q[:, 0] / 4 + r['off_x']) / sc, -(q[:, 1] / 4 + r['off_y']) / sc], 1)
        return floors.near(w, h, FLOOR_BAND, FLOOR_BAND)
    lines, st['columns_flattened'], st['columns_cornered'] = C.columns(lines, is_floor)
    lap('columns')
    lines = C.collinear(lines)
    lines = sized(lines, ppy)
    st['sized'] = len(lines)
    # Rounds until the hard checks pass: a round's joins and squaring can bring lines side by side or cross them, and
    # its cuts leave new ends to join.
    for k in ('beside_cut', 'crossing_pieces_dropped', 'joins', 'corners_refused'):
        st[k] = 0
    st['tidy'] = {'stubs': 0, 'corners': 0, 'jogs': 0, 'tees': 0, 'collapsed': 0, 'move_px': 0.0}
    for st['clean_rounds'] in range(1, CLEAN_ROUNDS + 1):
        lines, n = C.duplicates(lines, is_floor, FACE_PROBE * ppy, MIN_STUB * ppy)
        st['beside_cut'] += n
        lines, n = C.uncross(lines)
        st['crossing_pieces_dropped'] += n
        lines, n = C.joins(lines)
        st['joins'] += n
        lines = C.collinear(lines)
        lines, squared, n = C.square(lines)
        st['corners_refused'] += n
        lines = sized(lines, ppy)
        errs = C.square_errs(lines, squared)
        st['squared'], st['square_err_deg'] = len(errs), max(errs, default=0.0)
        # whole pixels last, so the checks below hold for the lines as written
        lines, t = C.tidy(lines, straighten=st['clean_rounds'] == 1)
        for k, v in t.items():
            st['tidy'][k] = max(st['tidy'][k], v) if k == 'move_px' else st['tidy'][k] + v
        ck = C.check(lines, [])
        if not (ck['crossings'] or ck['beside'] or ck['loose_ends']):
            break
    lap('clean')
    st['lines'] = len(lines)
    st['length_px'] = round(sum(ln.length() for ln in lines), 1)
    st['check'] = ck
    st['seconds'] = round(time.time() - t0, 1)
    return lines, st


def num(v):
    """A coordinate as written: whole pixels bare (tidy rounds every point), anything else to 4 decimals."""
    return str(int(v)) if float(v).is_integer() else f'{v:.4f}'.rstrip('0').rstrip('.')


TRACED_ID = 'wall-t'
HASH_HEX = 5


def _points(ln):
    return [(num(x), num(y)) for x, y in ln.pts[:, :2]]


def trace_key(layer, ln):
    """The text a traced line's id is hashed from: layer, ends (sorted; a closed line its bounds), length to 1 px."""
    pts = ln.pts[:, :2]
    if ln.closed:
        ends = 'c:' + ','.join(num(v) for v in (*pts.min(0), *pts.max(0)))
    else:
        a, b = sorted([(num(x), num(y)) for x, y in (pts[0], pts[-1])], key=lambda p: (float(p[0]), float(p[1])))
        ends = f'o:{a[0]},{a[1]};{b[0]},{b[1]}'
    return f'{layer}|{ends}|{round(ln.length())}'


def trace_ids(groups):
    """[[id]] for [(layer, [Line])]: `wall-t<h>`, then `x2`, `x3`, ... on lines whose hash another line has too."""
    tags = [[hashlib.sha1(trace_key(name, ln).encode()).hexdigest()[:HASH_HEX] for ln in lines]
            for name, lines in groups]
    by = {}
    for g, (name, lines) in enumerate(groups):
        for k, ln in enumerate(lines):
            pts = _points(ln)
            order = (name, min(pts, key=lambda p: (float(p[0]), float(p[1]))), pts if pts <= pts[::-1] else pts[::-1],
                     ln.closed)
            by.setdefault(tags[g][k], []).append((str(order), g, k))
    out = [[None] * len(lines) for _, lines in groups]
    for h, same in by.items():
        for n, (_, g, k) in enumerate(sorted(same)):
            out[g][k] = f'{TRACED_ID}{h}' + (f'x{n + 1}' if n else '')
    return out


def svg(groups):
    """walls.svg as text: [(layer, [Line])] -> one group per layer, each line's id from its content (trace_ids)."""
    ids = trace_ids(groups)
    out = []
    for (name, lines), names in zip(groups, ids):
        out.append(f'<g id="walls-{name}" fill="none" stroke="#e020c0">')
        for ln, ident in zip(lines, names):
            d = 'M' + ' L'.join(f'{num(x)},{num(y)}' for x, y in ln.pts[:, :2]) + (' Z' if ln.closed else '')
            out.append(f'<path id="{ident}" class="rm-s-wall_built" data-layer="walls" data-trace="{name}" '
                       f'data-h="{round(ln.height(), 2) + 0.0:.2f}" d="{d}"/>')
        out.append('</g>')
    out.append('</svg>')
    body = '\n'.join(out) + '\n'
    sha = hashlib.sha256(body.encode()).hexdigest()[:12]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048" '
            f'data-trace-sha="{sha}">\n' + body)


_LAYERS = None          # the layers a forked worker traces (set in the parent before the fork; never pickled)


def _trace_one(k, frame):
    return layer_lines(_LAYERS[k], frame)


KEPT = 12               # traces kept per map: two or three layers, a few trims back


def trace_digest(layer, frame):
    """What layer_lines' result depends on, as a digest: the layer's arrays, the frame's place and scale, the code."""
    r = frame['record']
    h = hashlib.sha256(repr((frame['s'], r['off_x'], r['off_y'])).encode())
    for a in (layer.tri, layer.alpha, layer.scenery, layer.cut):
        a = np.zeros(0) if a is None else np.ascontiguousarray(a)
        h.update(f'{a.dtype}{a.shape}'.encode() + a.tobytes())
    for p in (__file__, C.__file__, D.__file__):
        with open(p, 'rb') as fh:
            h.update(fh.read())
    return h.hexdigest()[:32]


def _kept(path):
    try:
        with open(path, 'rb') as fh:
            lines, st = pickle.load(fh)
        os.utime(path)                            # used: among the newest again
        return [C.Line(*x) for x in lines], {**st, 'seconds': 0.0, 't': {}, 'kept': True}   # no time spent this run
    except (OSError, ValueError, TypeError, EOFError, pickle.UnpicklingError):
        return None


def trace(layers, frame, workers=None, cache=None):
    """[(lines, stats)] per layer, in order. With `cache` (a folder) a layer traced before comes from there."""
    if not cache:
        return _trace(layers, frame, workers)
    os.makedirs(cache, exist_ok=True)
    paths = [os.path.join(cache, f'{trace_digest(lay, frame)}.pkl') for lay in layers]
    got = [_kept(p) for p in paths]
    todo = [k for k, g in enumerate(got) if g is None]
    for k, (lines, st) in zip(todo, _trace([layers[k] for k in todo], frame, workers) if todo else ()):
        got[k] = (lines, st)
        atomic_write(paths[k], pickle.dumps(([(ln.pts, ln.closed, ln.h) for ln in lines], st)))
    def mtime(p):
        try:
            return os.path.getmtime(p)
        except OSError:                           # another trace of the map removed it
            return 0.0
    old = sorted(glob.glob(os.path.join(glob.escape(cache), '*.pkl')), key=mtime)[:-KEPT]
    for p in set(old) - set(paths):
        try:
            os.remove(p)
        except FileNotFoundError:
            pass
    return got


def _trace(layers, frame, workers=None):
    """[(lines, stats)] per layer, in order: one process a layer where the platform forks, else one after another."""
    global _LAYERS
    n = min(len(layers), workers or os.cpu_count() or 1)
    if n < 2 or 'fork' not in multiprocessing.get_all_start_methods():
        return [layer_lines(lay, frame) for lay in layers]
    _LAYERS = layers
    try:
        with concurrent.futures.ProcessPoolExecutor(n, mp_context=multiprocessing.get_context('fork')) as ex:
            return list(ex.map(_trace_one, range(len(layers)), [frame] * len(layers)))
    finally:
        _LAYERS = None


def write(path, sc, sp, trim, frame, workers=None, cache=None):
    """Trace every layer of the trim and write walls.svg at `path`. Returns {layer: stats} (counts per step, seconds,
    and the hard checks: crossings, beside, loose_ends all 0 when the clean-up converged). `workers`: most processes
    (default one a layer, up to the CPUs; 1 traces in this process); `cache`: as trace's."""
    layers = D.load_layers(sc, sp, trim, frame)
    groups, stats = [], {}
    for lay, (lines, st) in zip(layers, trace(layers, frame, workers, cache)):
        log.info('walls %s: %d lines, %.0f px, check %s', lay.name, st['lines'], st['length_px'], st['check'])
        groups.append((lay.name, lines))
        stats[lay.name] = st
    atomic_write(path, svg(groups))
    return stats
