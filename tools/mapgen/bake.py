"""The `bake` stage (SPEC-v1.md 6.3): Recast compact heightfields of the main area and of each sub-area.

Recast is fetched at build time into build/third_party/ (`build-recast`) and never vendored or shipped; zig c++
compiles it, or $CXX. bake.cpp (tools/mapgen/recast) rasterizes a triangle soup with our area ids and writes the
compact spans with their neighbour links, plus the obstacle spans. Python writes the soup and reads the spans; the
flood, levels and pieces are in reach.py.
"""
import os
import shutil
import struct
import subprocess
import tarfile
import time

import numpy as np

from . import collision, osys
from .downloads import THIRD_PARTY, get, zig_cxx
from .imgio import write_npz
from .params import floor_cos
from .raster import cover

RECAST_TAG = 'v1.6.0'
RECAST_URL = f'https://github.com/recastnavigation/recastnavigation/archive/refs/tags/{RECAST_TAG}.tar.gz'
RECAST_SHA256 = 'd48ca0121962fa0639502c0f56c4e3ae72f98e55d88727225444f500775c0074'
RECAST_DIR = os.path.join(THIRD_PARTY, 'recastnavigation')
BAKE_BIN = os.path.join(THIRD_PARTY, 'bin', 'bake.exe' if osys.WINDOWS else 'bake')
BAKE_SRC = os.path.join(os.path.dirname(__file__), 'recast', 'bake.cpp')

AREA_BLOCK, AREA_FLOOR, AREA_WATER = 0, 1, 3
MAX_SPAN_HEIGHT = 8191   # Recast's 13-bit span heights
MAX_SPANS = 1 << 24      # rcCompactCell.index has 24 bits: in a bake with more spans than this it starts from 0 again


# ---- Recast fetch and build -------------------------------------------------------------------------------------

def build_recast(force=False, fetch=False):
    """Fetch the pinned Recast release (checksum checked) and compile bake.cpp against it with $CXX, else with zig c++
    (the PyPI package ziglang, pinned by hash), so that no compiler needs installing. zig builds for any x86-64
    (`-mcpu=baseline`), and neither compiler fuses multiplies and adds, so every computer bakes the same spans.
    Idempotent; `force` builds again, `fetch` also downloads Recast and zig again."""
    src = os.path.join(RECAST_DIR, 'Recast')
    if fetch or not os.path.isdir(src):
        tgz = get(RECAST_URL, RECAST_SHA256, os.path.join(THIRD_PARTY, f'recastnavigation-{RECAST_TAG}.tar.gz'), fetch)
        side = RECAST_DIR + '.new'                       # the sources there stay until these are unpacked
        shutil.rmtree(side, ignore_errors=True)
        with tarfile.open(tgz) as tar:
            top = tar.getnames()[0].split('/')[0]
            members = [m for m in tar.getmembers() if m.name.startswith(f'{top}/Recast/') or m.name == f'{top}/License.txt']
            tar.extractall(side, members=members, filter='data')
        shutil.rmtree(RECAST_DIR, ignore_errors=True)
        os.rename(os.path.join(side, top), RECAST_DIR)
        os.rmdir(side)
    stale = not os.path.exists(BAKE_BIN) or os.path.getmtime(BAKE_BIN) < os.path.getmtime(BAKE_SRC)
    if stale or force:
        os.makedirs(os.path.dirname(BAKE_BIN), exist_ok=True)
        sources = sorted(os.path.join(src, 'Source', f) for f in os.listdir(os.path.join(src, 'Source'))
                         if f.endswith('.cpp'))
        cxx = [os.environ['CXX']] if os.environ.get('CXX') else [*zig_cxx(fetch), '-mcpu=baseline']
        subprocess.run([*cxx, '-O2', '-std=c++14', '-DNDEBUG', '-ffp-contract=off', '-I', os.path.join(src, 'Include'),
                        BAKE_SRC, *sources, '-o', BAKE_BIN], check=True)
    return BAKE_BIN


# ---- soup in, spans out -----------------------------------------------------------------------------------------

def write_soup(path, tri, areas, bmin, bmax, params):
    """tri: (N, 3, 3) world (x, n, h). Recast wants (x, y up, z north)."""
    v = np.ascontiguousarray(tri[:, :, [0, 2, 1]].reshape(-1, 3), np.float32)
    head = struct.pack('<4sIII3f3f4f', b'RMTS', 1, len(v), len(tri), *bmin, *bmax, params['cell_size'],
                       params['cell_height'], params['agent_height'], params['climb'])
    with open(path, 'wb') as fh:
        fh.write(head)
        fh.write(v.tobytes())
        fh.write(np.arange(len(v), dtype=np.int32).tobytes())
        fh.write(np.ascontiguousarray(areas, np.uint8).tobytes())


HEAD = '<4sIii3f2fII'


def read_spans(path):
    """The spans of a bake; of one with more than MAX_SPANS only the grid and `count`, its numbers of spans and of
    obstacles, as its spans are wrong."""
    with open(path, 'rb') as fh:
        magic, ver, w, h, bx, by, bz, cs, ch, ns, no = struct.unpack(HEAD, fh.read(struct.calcsize(HEAD)))
        if magic != b'RMSP' or ver != 1:
            raise ValueError(f'{path}: not an RMSP v1 file')
        data = fh.read() if ns <= MAX_SPANS else b''
    o = 0

    def take(dtype, count):
        nonlocal o
        a = np.frombuffer(data, dtype, count, o)
        o += a.nbytes
        return a.copy()

    s = {'width': w, 'height': h, 'bmin': np.array([bx, by, bz]), 'cs': cs, 'ch': ch}
    if ns > MAX_SPANS:
        return {**s, 'count': (ns, no)}
    s['i'], s['j'] = take('<i4', ns), take('<i4', ns)
    s['y'], s['h'], s['area'] = take('<u2', ns), take('u1', ns), take('u1', ns)
    s['nbr'] = take('<i4', ns * 4).reshape(ns, 4)
    s['oi'], s['oj'], s['obot'], s['otop'] = take('<i4', no), take('<i4', no), take('<u2', no), take('<u2', no)
    return s


def recast(tri, areas, bmin, bmax, params, workdir, name):
    """One run of bake.cpp over a soup: read_spans of its file."""
    soup = os.path.join(workdir, f'{name}.rmts')
    out = os.path.join(workdir, f'{name}.rmsp')
    write_soup(soup, tri, areas, bmin, bmax, params)
    subprocess.run([build_recast(), soup, out], check=True, capture_output=True)
    spans = read_spans(out)
    os.remove(soup)
    os.remove(out)
    return spans


def run_bake(tri, areas, bmin, bmax, params, workdir, name):
    """Bake a soup. One with more spans than Recast can number is baked again in strips of rows and joined, which gives
    exactly the bake that Recast would make with room for them all. Each strip is baked on the whole grid, with only the
    triangles near it: Recast rounds against the grid's start and cuts each triangle by itself, so the strip's rows, and
    the row on either side that they link to, come out as in the whole bake."""
    whole = recast(tri, areas, bmin, bmax, params, workdir, name)
    if 'count' not in whole:
        return whole
    count, h = whole.pop('count'), whole['height']
    parts = min(count[0] // MAX_SPANS + 2, h)           # one more than would do if the spans lay evenly
    rows = [h * k // parts for k in range(parts + 1)]
    todo = list(zip(rows, rows[1:]))[::-1]
    # the row beside the strip, and one more for the rounding
    n0 = (tri[:, :, 1].min(1) - bmin[2]) / params['cell_size'] - 2
    n1 = (tri[:, :, 1].max(1) - bmin[2]) / params['cell_size'] + 2
    strips, first = [], 0
    while todo:
        r0, r1 = todo.pop()
        near = (n1 >= r0) & (n0 <= r1)
        s = recast(tri[near], areas[near], bmin, bmax, params, workdir, name)
        if 'count' in s:                                # the triangles near it reach far beyond it, or it is dense
            if r1 - r0 == 1:
                raise ValueError(f'{name}: the triangles at row {r0} alone make {s["count"][0]} spans, more than Recast '
                                 f'can number')
            mid = (r0 + r1) // 2
            todo += [(mid, r1), (r0, mid)]
            continue
        a, b = np.searchsorted(s['j'], [r0, r1]).tolist()
        o = slice(*np.searchsorted(s['oj'], [r0, r1]).tolist())
        cut = {k: s[k][a:b].copy() for k in ('i', 'j', 'y', 'h', 'area', 'nbr')}
        cut['nbr'][cut['nbr'] >= 0] += first - a        # also right across a seam, as the next row is whole here
        strips.append({**cut, **{k: s[k][o].copy() for k in ('oi', 'oj', 'obot', 'otop')}})
        first += b - a
        del s
    for k in list(strips[0]):
        whole[k] = np.concatenate([s.pop(k) for s in strips])
    if (len(whole['y']), len(whole['oi'])) != count:
        raise ValueError(f'{name}: strips of {len(whole["y"])} spans and {len(whole["oi"])} obstacles, not {count}')
    return whole


def save_spans(path, s):
    write_npz(path, **{k: np.asarray(v) for k, v in s.items()})


def load_spans(path, only=None):
    """A bake's spans. `only`: the per-span arrays to read (the numbers of the grid always come), as unpacking all of
    them takes most of the time and the memory."""
    with np.load(path) as z:
        s = {k: z[k] for k in z.files if only is None or k in only or k in ('width', 'height', 'cs', 'ch', 'bmin')}
    for k in ('width', 'height'):
        s[k] = int(s[k])
    for k in ('cs', 'ch'):
        s[k] = float(s[k])
    return s


# ---- the soup -----------------------------------------------------------------------------------------------------

def triangles(tris, sel):
    return np.stack([tris['a'][sel], tris['b'][sel], tris['c'][sel]], axis=1)


def area_ids(tris, sel, params, map_id=None):
    """SPEC-v1 6.3 area ids: 0 blocks (wall bit, steeper than the floor rule, facing down, another map_id), 1 floor,
    3 water (terrain 9)."""
    floor = (tris['normal'][sel, 2] >= floor_cos(params)) & ~tris['wall'][sel]
    if map_id is not None:
        floor &= tris['map_id'][sel] == map_id
    a = np.where(floor, AREA_FLOOR, AREA_BLOCK).astype(np.uint8)
    a[floor & (tris['terrain'][sel] == params['water_terrain'])] = AREA_WATER
    return a


def in_box(tri, x, n):
    """Triangles whose 2D box overlaps the world box x=(x0, x1), n=(n0, n1)."""
    return ((tri[:, :, 0].max(1) >= x[0]) & (tri[:, :, 0].min(1) <= x[1])
            & (tri[:, :, 1].max(1) >= n[0]) & (tri[:, :, 1].min(1) <= n[1]))


def grid_origin(frame):
    b = frame['bounds']
    return np.array([b['x'][0], b['n'][0]])


def shell_floors(zone_tri, zone_floor, sub_tris, origin, params):
    """SPEC-v1 6.3 main bake: zone-DAT floor triangles that lie on a sub-area's floor footprint within ±climb of that
    floor (the shop shells' floors). zone_tri (N, 3, 3) world; zone_floor: mask of floor triangles; sub_tris: list of
    (M, 3, 3) floor triangles, one per sub-area. Returns a mask over zone_tri. A triangle goes when at least half of
    its cell samples hit."""
    cs, climb = params['cell_size'], params['climb']
    drop = np.zeros(len(zone_tri), bool)
    for st in sub_tris:
        if not len(st):
            continue
        lo, hi = st[:, :, :2].min(axis=(0, 1)), st[:, :, :2].max(axis=(0, 1))
        c0 = np.floor((lo - origin) / cs).astype(int) - 1
        c1 = np.ceil((hi - origin) / cs).astype(int) + 1
        shape = (c1[1] - c0[1], c1[0] - c0[0])
        org = origin + c0 * cs
        _, r, c, z = cover(st[:, :, :2], st[:, :, 2], shape, org, cs, centroids=True)
        key = r * shape[1] + c
        order = np.lexsort((z, key))
        key, z = key[order], z[order]
        cand = np.flatnonzero(zone_floor & in_box(zone_tri, (lo[0], hi[0]), (lo[1], hi[1])))
        if not len(cand):
            continue
        t, r2, c2, z2 = cover(zone_tri[cand, :, :2], zone_tri[cand, :, 2], shape, org, cs, centroids=True)
        k2 = r2 * shape[1] + c2
        start, end = np.searchsorted(key, k2, 'left'), np.searchsorted(key, k2, 'right')
        hit = np.zeros(len(t), bool)
        for off in range(int((end - start).max(initial=0))):
            p = start + off
            ok = p < end
            hit[ok] |= np.abs(z[np.minimum(p, len(z) - 1)][ok] - z2[ok]) <= climb
        total = np.bincount(t, minlength=len(cand))
        hits = np.bincount(t, weights=hit, minlength=len(cand))
        drop[cand[(total > 0) & (hits * 2 >= total)]] = True
    return drop


def height_bounds(tri, params, warn):
    h0, h1 = float(tri[:, :, 2].min()) - 1.0, float(tri[:, :, 2].max()) + params['agent_height'] + 1.0
    if (h1 - h0) / params['cell_height'] >= MAX_SPAN_HEIGHT:
        warn(f'height range {h1 - h0:.0f} yalm exceeds Recast span bits at cell_height {params["cell_height"]}')
    return h0, h1


def build(bundle):
    t0 = time.time()
    frame = bundle.frame()
    params = frame['params']
    tris = collision.load(bundle.path('collision.npz'))
    b = frame['bounds']
    origin = grid_origin(frame)
    cs = params['cell_size']
    os.makedirs(bundle.path('nav'), exist_ok=True)
    warnings = []
    alltri = triangles(tris, np.ones(len(tris['a']), bool))
    floor_all = (tris['normal'][:, 2] >= floor_cos(params)) & ~tris['wall']

    zone = np.flatnonzero((tris['source'] == 0) & in_box(alltri, b['x'], b['n']))
    zt = alltri[zone]
    za = area_ids(tris, zone, params, frame['map_id'])
    subs = sorted(set(tris['source'][tris['source'] > 0].tolist()))
    sub_floor = [alltri[(tris['source'] == sa) & floor_all] for sa in subs]
    shells = shell_floors(zt, za > 0, sub_floor, origin, params)
    za = za.copy()
    keep = ~shells
    hb = height_bounds(zt, params, warnings.append)
    bmin = (origin[0], hb[0], origin[1])
    bmax = (b['x'][1], hb[1], b['n'][1])
    main = run_bake(zt[keep], za[keep], bmin, bmax, params, bundle.path('nav'), 'main')
    save_spans(bundle.path('nav', 'main.spans.npz'), main)
    counts = {'main_triangles': int(keep.sum()), 'shell_floors_removed': int(shells.sum()),
              'main_spans': len(main['y']), 'main_obstacles': len(main['oi'])}

    for sa in subs:
        sel = np.flatnonzero(tris['source'] == sa)
        st = alltri[sel]
        lo, hi = st[:, :, :2].min(axis=(0, 1)), st[:, :, :2].max(axis=(0, 1))
        c0 = np.floor((lo - origin) / cs) - 2
        c1 = np.ceil((hi - origin) / cs) + 2
        hb = height_bounds(st, params, warnings.append)
        sp = run_bake(st, area_ids(tris, sel, params), (origin[0] + c0[0] * cs, hb[0], origin[1] + c0[1] * cs),
                      (origin[0] + c1[0] * cs, hb[1], origin[1] + c1[1] * cs), params, bundle.path('nav'), f'sa{sa}')
        sp['offset'] = c0.astype(np.int64)            # cell offset of this bake's grid in the main grid
        save_spans(bundle.path('nav', f'sa{sa}.spans.npz'), sp)
        counts[f'sa{sa}_spans'] = len(sp['y'])
    frame['tiers'] = sorted(set(frame['tiers']) | {'tool:recast'}, key=['own', 'tool:gordianxi-mit',
                                                                         'tool:recast'].index)
    bundle.write_json(frame, 'frame.json')
    bundle.log('bake', t0, warnings=';'.join(warnings) or None, **counts)
    return counts
