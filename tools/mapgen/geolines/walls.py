"""One map's wall lines from its textured geometry: walls.svg beside the surveyor's layer maps (extract build, SPEC 30).

walls.svg is on the 2048 px frame, one group `walls-<layer>` per trim layer, each line a <path> with its median height
in yalm as data-h. The lines are where the geometry puts them: the cartographer keeps, cuts or adds them, and never
nudges one.
"""
import logging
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
    st['tidy'] = {'stubs': 0, 'corners': 0, 'tees': 0, 'collapsed': 0, 'move_px': 0.0}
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


def svg(groups):
    """walls.svg as text: [(layer, [Line])] -> one group per layer, lines numbered across the file."""
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048">']
    k = 0
    for name, lines in groups:
        out.append(f'<g id="walls-{name}" fill="none" stroke="#e020c0">')
        for ln in lines:
            d = 'M' + ' L'.join(f'{num(x)},{num(y)}' for x, y in ln.pts[:, :2]) + (' Z' if ln.closed else '')
            out.append(f'<path id="wall-{k + 1}" class="rm-s-wall_built" data-layer="walls" '
                       f'data-h="{ln.height():.2f}" d="{d}"/>')
            k += 1
        out.append('</g>')
    out.append('</svg>')
    return '\n'.join(out) + '\n'


def write(path, sc, sp, trim, frame):
    """Trace every layer of the trim and write walls.svg at `path`. Returns {layer: stats} (counts per step, seconds,
    and the hard checks: crossings, beside, loose_ends all 0 when the clean-up converged)."""
    groups, stats = [], {}
    for lay in D.load_layers(sc, sp, trim, frame):
        lines, st = layer_lines(lay, frame)
        log.info('walls %s: %d lines, %.0f px, check %s', lay.name, st['lines'], st['length_px'], st['check'])
        groups.append((lay.name, lines))
        stats[lay.name] = st
    atomic_write(path, svg(groups))
    return stats
