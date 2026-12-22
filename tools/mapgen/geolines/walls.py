"""One map's wall lines from its textured geometry: walls.svg beside the surveyor's layer maps (extract build, SPEC 30).

walls.svg is on the 2048 px frame, one group `walls-<layer>` per trim layer, each line a <path> with its median height
in yalm as data-h, its layer as data-trace and data-kind="cliff" where the ground falls away past it, "shore" where it
meets the zone's water. A layer's lines come from two tracers: city-wall-tracer (built walls, from exact meetings of
floor and wall) and ray-tracer (natural walls and cliffs, from ray hits; the shores, shore.py), put together by
combine.py and cleaned by clean.py's rounds. A wall that several layers show is there once, on the layer whose floor it
bounds, and data-also names the others (combine.once): a layer's lines are its group and those that name it. A layer's
`tracing` in the trim changes how (settings.py). The lines are where the geometry puts them (straightened and rounded
to whole pixels by geolines.clean; a natural line smoothed along its curve); the cartographer copies, moves, cuts or
adds them.

Ids are made from each line's content, not its place in the file: `wall-t<h>`, where <h> is 5 hex digits of a hash of
the layer, the line's two ends (in either order; a closed line: its bounds) and its length to the pixel. The same trim
traces to the same ids, and a retrace that changes some lines leaves the others' ids as they were. Lines whose hashes
collide get `x2`, `x3`, ... after the first (ordered by their points, not by trace order). The drawing keeps a traced
line's id (layout.PIECE), so `wall-t3f9a` in drawing.svg is that line of walls.svg. The root carries
data-trace-sha, the first 12 hex digits of the sha256 of the file after its first line: which trace a copy is.

The layers are traced in parallel, one process each (forked, where the platform forks); the file is the same as a
serial trace's, byte for byte. A layer traced before from the very same triangles, cut, frame and code comes from the
map's cache (`geometry/traces/`, trace_digest): the surveyor's last preview and agent-out's replay trace it once. The
city wall tracer's part is kept on its own too (city_lines), and previews near a box in a folder of their own.
"""
import concurrent.futures
import dataclasses
import glob
import hashlib
import logging
import multiprocessing
import os
import pickle
import time

import numpy as np
import shapely

from . import city_wall_tracer as CW, clean as C, combine as K, detect as D, ray_tracer as RT, settings as S, \
    shore as SH, smooth
from .settings import Tracing
from ..imgio import atomic_write

log = logging.getLogger('mapgen')

# Clean-up, after both tracers.
CLEAN_ROUNDS = 6      # most rounds of dedupe, uncross, join, square and tidy (rounding can bring a cut end back beside)
FACE_PROBE = CW.FACE_PROBE
RAY_NEAR = 3.0        # px: a line with half its length this near the ray tracer's lines is one (near its cliffs: a cliff)


def _want(layer):
    return getattr(layer, 'tracing', None) or Tracing()


def layer_lines(layer, frame, city=None):
    """(lines, stats) of one layer: the city wall tracer's and the ray tracer's lines, put together (combine) and
    cleaned (clean.py's rounds) until the hard checks pass. layer.tracing says how (settings.Tracing). city: what
    city_wall_tracer.lines gave for this layer and its Tracing.city, when it is known."""
    t0 = time.time()
    want = _want(layer)
    lines, st, floors, solids, nat, lean = city or CW.lines(layer, frame, want)
    st = {**st, 't': dict(st.get('t', {}))}
    ppy = frame['s'] * 4
    walk = getattr(layer, 'walk', None)
    floor = getattr(layer, 'floor', None)
    floor = walk if floor is None else floor

    def lap(name):
        st['t'][name] = round(time.time() - t0, 1)
        log.info('  %s %s: %.1f s', layer.name, name, time.time() - t0)
    kept_rays = None                                         # where the ray tracer's lines run, once put together
    natural, cliffs, built, shores = [], [], [], []          # what the rays found, as found: evidence for the steps below
    if want.rays and walk is not None:
        ray_walls, cliffs, rst = RT.lines(layer, frame, walk, want)
        st['rays'] = rst
        shores, st['shore'] = SH.lines(layer, frame, want)
        rays, st['shore']['banks_cut'] = SH.without_banks(ray_walls + cliffs, shores, ppy, want.min_kept)
        rays = [C.Line(ln.pts.copy(), ln.closed) for ln in shores] + rays
        natural = [C.Line(ln.pts.copy(), ln.closed) for ln in rays]
        dry = natural[len(shores):]                          # a town on a lake is still a town
        built = K.houses(lines, nat, ppy, want)
        town = K.built_layer(lines, dry, ppy, want, K.TOWN)
        bad = K.clutter(lines, natural, floor, ppy, want, built)
        st['clutter'] = int(sum(bad))
        lines, nat = [ln for ln, b in zip(lines, bad) if not b], [n for n, b in zip(nat, bad) if not b]
        rays, lines, tst = K.take(rays, lines, ppy, nat, want.min_kept, town)
        st.update(tst)
        rays, st['closed'] = K.close(rays, natural, floor, ppy)
        lean = lean.add(rays)
        lines = rays + lines
        if want.city_scale != 1:
            kept_rays = _near(rays)

    def sized(lines):
        """CW.sized; the trim's city_shortest_line_yalm is not for the ray tracer's lines."""
        if kept_rays is None:
            return CW.sized(lines, ppy, scale=want.city_scale)
        return CW.sized(lines, ppy, scale=[1.0 if _along(ln, kept_rays) else want.city_scale for ln in lines])
    lines = sized(lines)
    st['taken'] = len(lines)
    lap('rays')

    def is_floor(q, h):
        r, sc = frame['record'], frame['s']
        w = np.stack([(q[:, 0] / 4 + r['off_x']) / sc, -(q[:, 1] / 4 + r['off_y']) / sc], 1)
        return floors.near(w, h, CW.FLOOR_BAND, CW.FLOOR_BAND)
    # Rounds until the hard checks pass: a round's joins and squaring can bring lines side by side or cross them, and
    # its cuts leave new ends to join.
    for k in ('beside_cut', 'crossing_pieces_dropped', 'joins', 'corners_refused', 'clean_rounds'):
        st[k] = 0
    st['tidy'] = {'stubs': 0, 'corners': 0, 'jogs': 0, 'tees': 0, 'collapsed': 0, 'move_px': 0.0}

    def rounds(lines, most, straighten):
        """The lines after at most `most` clean-up rounds, and their checks."""
        for r in range(most):
            st['clean_rounds'] += 1
            lines, n = C.duplicates(lines, is_floor, FACE_PROBE * ppy, CW.MIN_STUB * want.city_scale * ppy)
            st['beside_cut'] += n
            lines, n = C.uncross(lines)
            st['crossing_pieces_dropped'] += n
            lines, n = C.joins(lines)
            st['joins'] += n
            lines = C.collinear(lines)
            lines, squared, n = C.square(lines)
            st['corners_refused'] += n
            lines = sized(lines)
            errs = C.square_errs(lines, squared)
            st['squared'], st['square_err_deg'] = len(errs), max(errs, default=0.0)
            # whole pixels last, so the checks below hold for the lines as written
            lines, t = C.tidy(lines, straighten=straighten and r == 0)
            for k, v in t.items():
                st['tidy'][k] = max(st['tidy'][k], v) if k == 'move_px' else st['tidy'][k] + v
            ck = C.check(lines, [])
            if not (ck['crossings'] or ck['beside'] or ck['loose_ends']):
                break
        return lines
    lines = rounds(lines, CLEAN_ROUNDS, True)
    lines, st['specks'] = CW.specks(lines, lean, ppy, want.shortest_line_yalm)   # removing lines keeps the hard checks
    if natural:
        bad = K.clutter(lines, natural, floor, ppy, want, built)
        lines, n = K.close([ln for ln, b in zip(lines, bad) if not b], natural, floor, ppy)
        st['clutter'] += int(sum(bad))
        st['closed'] += n
        ck = C.check(lines, []) if n else {}
        if any(ck.get(k) for k in ('crossings', 'beside', 'loose_ends')):   # a join can bring two lines side by side
            lines = rounds(lines, CLEAN_ROUNDS, False)
    lap('clean')
    _mark(lines, cliffs, 'cliff')
    _mark(lines, shores, 'shore')
    st['shores'] = sum(ln.kind == 'shore' for ln in lines)
    st['cliffs'] = sum(ln.kind == 'cliff' for ln in lines)
    st['lines'] = len(lines)
    st['length_px'] = round(sum(ln.length() for ln in lines), 1)
    st['check'] = C.check(lines, [])
    st['tracing'] = want.changed()
    st['seconds'] = round(time.time() - t0, 1)
    return lines, st


def _near(rays):
    """The places within RAY_NEAR px of these lines of the ray tracer."""
    return shapely.unary_union([shapely.LineString(ln.ring()[:, :2]) for ln in rays]).buffer(RAY_NEAR)


def _along(ln, near):
    return shapely.LineString(ln.ring()[:, :2]).intersection(near).length >= 0.5 * ln.length()


def _mark(lines, found, kind):
    """`kind` on every line that half its length or more follows the lines found: 'cliff', the ground falls away past
    it, where a wall stands up; 'shore', the ground meets the water there."""
    if not found:
        return
    near = _near(found)
    for ln in lines:
        if _along(ln, near):
            ln.kind = kind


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
                       + (f'data-also="{" ".join(ln.also)}" ' if ln.also else '') +
                       f'data-h="{round(ln.height(), 2) + 0.0:.2f}"' + (f' data-kind="{ln.kind}"' if ln.kind else '')
                       + f' d="{d}"/>')
        out.append('</g>')
    out.append('</svg>')
    body = '\n'.join(out) + '\n'
    sha = hashlib.sha256(body.encode()).hexdigest()[:12]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048" viewBox="0 0 2048 2048" '
            f'data-trace-sha="{sha}">\n' + body)


def once(groups, layers, frame):
    """The layers' lines, each wall that several of them have only once (combine.once)."""
    groups, n = K.once(groups, [lay.walk for lay in layers], frame['s'] * 4)
    log.info('walls: %d lines another layer has too are left out', n)
    return groups


_LAYERS = None          # the layers a forked worker traces (set in the parent before the fork; never pickled)
_BUILT = {}             # ... and the Built of each, by index


def _built_one(k, path=None):
    """CW.built of layer k; with `path` kept there, after the sha256 of what is kept."""
    got = CW.built(_LAYERS[k])
    if path:
        data = pickle.dumps([getattr(got, f.name) for f in dataclasses.fields(got)], pickle.HIGHEST_PROTOCOL)
        try:
            atomic_write(path, hashlib.sha256(data).digest() + data)
        except OSError as e:                      # a full disk: the next trace makes it again
            log.warning('walls: %s was not kept: %s', path, e)
    return got


def _kept_built(path):
    """The Built kept at `path`; None when there is none, or the file is not whole."""
    try:
        with open(path, 'rb') as fh:
            sha, data = fh.read(32), fh.read()
        if hashlib.sha256(data).digest() != sha:
            return None
        os.utime(path)
        return CW.Built(*pickle.loads(data))
    except OSError:
        return None


def _trace_one(ks, frame, cache=None):
    """The layers ks, which share one geometry and the city wall tracer's settings, and differ in the ray tracer's at
    most: the city wall tracer, the slow part, runs once for them, or not at all when `cache` has its lines."""
    city = city_lines(_LAYERS[ks[0]], frame, cache, _BUILT.get(ks[0]))
    return [layer_lines(_LAYERS[k], frame, city) for k in ks]


def _alike(layers):
    """The layers' indexes, those that share their triangles and Tracing.city together."""
    by = {}
    for k, lay in enumerate(layers):
        by.setdefault((id(getattr(lay, 'tri', lay)), _want(lay).city), []).append(k)
    return list(by.values())


def _city_path(layer, frame, cache):
    return os.path.join(cache, f'{_digest(layer, frame, _want(layer).city, CITY_ARRAYS)}{CITY}')


def city_lines(layer, frame, cache=None, have=None):
    """CW.lines of a layer. With `cache` what it found is kept there and read back for the same triangles, cut, water,
    frame, Tracing.city and code: a preview that only tries the ray tracer's settings does not repeat the slow part."""
    want = _want(layer)
    if not cache:
        return CW.lines(layer, frame, want, have)
    path = _city_path(layer, frame, cache)
    try:
        with open(path, 'rb') as fh:
            lines, st, nat, pts, slope = pickle.load(fh)
        os.utime(path)
        return [C.Line(*x) for x in lines], {**st, 't': {}}, CW.floors(layer), None, nat, CW.Lean(pts, slope)
    except (OSError, ValueError, TypeError, EOFError, pickle.UnpicklingError):
        pass
    got = lines, st, _, _, nat, lean = CW.lines(layer, frame, want, have)
    atomic_write(path, pickle.dumps(([(ln.pts, ln.closed, ln.h, ln.kind) for ln in lines], st, nat, lean.pts,
                                     lean.slope)))
    return got


KEPT = 12               # traces kept per map: two or three layers, a few trims back
CITY = '.city'          # ... and as many of the city wall tracer's part alone, under this ending ...
BUILT = '.built'        # ... and of what it says of the triangles alone (CW.Built, 10 to 40 MB): KEPT_BUILT of these
KEPT_BUILT = 3
ARRAYS = ('tri', 'alpha', 'scenery', 'cut', 'walk', 'floor', 'water')
BUILT_ARRAYS = ('tri', 'alpha', 'scenery')
CITY_ARRAYS = ('tri', 'alpha', 'scenery', 'cut', 'water')     # it never looks at the walkable floor


def trace_digest(layer, frame):
    """What layer_lines' result depends on, as a digest: the layer's arrays (its walkable floor and every
    layer's among them), its settings, the frame's place and scale, the code."""
    return _digest(layer, frame, layer.tracing, ARRAYS)


def _digest(layer, frame, settings, arrays):
    """The digest of a layer's arrays, the settings, the frame's place and scale (frame None: of neither) and the code."""
    r = frame and frame['record']
    h = hashlib.sha256(repr((frame['s'], r['off_x'], r['off_y'], settings) if frame else ()).encode())
    for a in (getattr(layer, k, None) for k in arrays):
        a = np.zeros(0) if a is None else np.ascontiguousarray(a)
        h.update(f'{a.dtype}{a.shape}'.encode() + a.tobytes())
    for p in (__file__, *(m.__file__ for m in (CW, C, K, D, RT, S, SH, smooth))):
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
    for k, (lines, st) in zip(todo, _trace([layers[k] for k in todo], frame, workers, cache) if todo else ()):
        got[k] = (lines, st)
        atomic_write(paths[k], pickle.dumps(([(ln.pts, ln.closed, ln.h, ln.kind) for ln in lines], st)))
    def mtime(p):
        try:
            return os.path.getmtime(p)
        except OSError:                           # another trace of the map removed it
            return 0.0
    for ending, most in (('.pkl', KEPT), (CITY, KEPT), (BUILT, KEPT_BUILT)):
        old = sorted(glob.glob(os.path.join(glob.escape(cache), '*' + ending)), key=mtime)[:-most]
        for p in set(old) - set(paths):
            try:
                os.remove(p)
            except FileNotFoundError:
                pass
    return got


def _trace(layers, frame, workers=None, cache=None):
    """[(lines, stats)] per layer, in order. Two rounds, each of one process a job where the platform forks, else one
    after another: the Built of each set of triangles (layers often share one), then the layers."""
    global _LAYERS, _BUILT
    jobs = _alike(layers)
    n = min(len(jobs), workers or os.cpu_count() or 1)
    fork = n > 1 and 'fork' in multiprocessing.get_all_start_methods()

    def run(f, *args):
        if not fork or len(args[0]) < 2:
            return [f(*a) for a in zip(*args)]
        with concurrent.futures.ProcessPoolExecutor(n, mp_context=multiprocessing.get_context('fork')) as ex:
            return list(ex.map(f, *args))
    _LAYERS = layers
    try:
        sets = {}                                                # digest of the triangles -> the jobs' first layers
        for k in [ks[0] for ks in jobs]:
            if not (cache and os.path.exists(_city_path(layers[k], frame, cache))):
                sets.setdefault(_digest(layers[k], None, None, BUILT_ARRAYS), []).append(k)
        paths = {d: cache and os.path.join(cache, d + BUILT) for d in sets}
        got = {d: _kept_built(p) if p else None for d, p in paths.items()}
        todo = [d for d in sets if got[d] is None]
        if todo:
            got.update(zip(todo, run(_built_one, [sets[d][0] for d in todo], [paths[d] for d in todo])))
        _BUILT = {k: got[d] for d, ks in sets.items() for k in ks}
        done = run(_trace_one, jobs, [frame] * len(jobs), [cache] * len(jobs))
    finally:
        _LAYERS, _BUILT = None, {}
    got = {k: g for ks, res in zip(jobs, done) for k, g in zip(ks, res)}
    return [got[k] for k in range(len(layers))]


def write(path, sc, sp, trim, frame, workers=None, cache=None, water=None):
    """Trace every layer of the trim and write walls.svg at `path`. Returns {layer: stats} (counts per step, seconds,
    and the hard checks: crossings, beside, loose_ends all 0 when the clean-up converged). `workers`: most processes
    (default one a layer, up to the CPUs; 1 traces in this process); `cache`: as trace's; `water`: the zone's
    (watersurface.raster)."""
    layers = D.load_layers(sc, sp, trim, frame, water=water)
    groups, stats = [], {}
    for lay, (lines, st) in zip(layers, trace(layers, frame, workers, cache)):
        log.info('walls %s: %d lines, %.0f px, check %s', lay.name, st['lines'], st['length_px'], st['check'])
        groups.append((lay.name, lines))
        stats[lay.name] = st
    groups = once(groups, layers, frame)
    for name, lines in groups:
        stats[name] = {**stats[name], 'copies': stats[name]['lines'] - len(lines)}
    atomic_write(path, svg(groups))
    return stats
