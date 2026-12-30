"""Agentic extraction of the texture and height maps (SPEC.md section 16).

An agent trims the zone's visual geometry (zone and sub-area meshes, as `texture` renders them) until every walkable
floor is visible from above, one layer at a time. Its decisions live in zones/<zone>/<id>/trim.json; `build` replays
them without the agent. The visibility target is our own Recast bake: every reached floor span of the main bake and
of the sub-area bakes. A span is visible in a layer when the top surface over it is at most TOL above the span's floor.

trim.json:
    {"format": "remapster-trim/2",
     "trims": [{"name": "L0", "why": "...",
                 "target": [selector, ...], "exclude": [selector, ...],
                 "ops": [{"op": "cut", "above": 3.0, "box": [u0, v0, u1, v1], "why": "..."},
                         {"op": "cut", "h": 12.0, ...},
                         {"op": "drop", "ids": ["0:17"], "box": [...], "h": [lo, hi], "why": "..."},
                         {"op": "keep", "ids": [...], "box": [...], "h": [...], "why": "..."}]}]}

A selector picks reached floor spans: any of "source" ("main", "sub" or "sa<id>"), "level" (the bake's own level),
"box" (map units) and "h" (floor height range, yalm); all given keys must hold. A layer's floor surface is the
highest target floor per pixel, filled from the nearest floor and smoothed over 2 yalm.
- `cut` drops every fragment above the floor surface + `above`, or above the fixed height `h`, inside `box` (or
  everywhere). Several cuts take the lowest.
- `drop` removes triangles of the meshes `ids` (or of every mesh), limited to those whose centroid is in `box` and `h`.
  `names` (mesh name globs, as `["north_*"]`) picks meshes by name as well as by id; `"overlap": true` takes the
  triangles whose footprint overlaps `box` instead of those whose centroid is in it (big floor and roof triangles).
- `keep` spares triangles (same keys) from every drop and cut.
- `scenery` marks meshes (`ids`) as scenery: context that renders but is not part of the place, such as the Upper
  Jeuno rampart band at +122. It changes no pixel. The height range below never comes from geometry, so scenery cannot
  stretch it; the tag is recorded for the later steps and in the height map's sidecar. With a `box` (and `h`) it
  marks a vehicle's deck instead (an airship, a boat): floor there is not floor to draw, so coverage, the floor
  nobody walks and the criteria leave it out (SPEC 23).
- `notfloor` marks floor that is not floor: carts, crates, roof ornaments, canopy tops the bake walked onto. It takes
  a `box`, a `source` (main, sub, sa<id>), `ids` or `names` (the floor lying on those meshes), all given keys must
  hold, with `h` and `why`, and it holds for the whole map, whichever layer it is in. The spans leave `reached` as a
  vehicle's do, and the `walkable` stage leaves them out too, so they leave the level height maps, compose's tone and
  the brief; `build` reruns `walkable` and `heights` when these ops changed. The editors' `exclude` remarks on a sub-area
  or a box count as such ops (tools/mapgen/notfloor.py). It changes no pixel: add a `drop` to take the object away.
A mesh id is "<source>:<placement>": source 0 is the zone DAT, otherwise the sub-area; the placement indexes the DAT's
object list. Box is (u0, v0, u1, v1) in map units, h in yalm, up positive.

Outputs (build), in the map's cache folder <work root>/cache/<zone>/<id>/extract/ (Bundle.extract, not in git: they
are rebuilt from trim.json and the DATs): texturemap.<layer>.webp (texture grid) and
heightmap.<layer>.webp (height grid, the trimmed visual mesh's height) with sidecars holding the layer's coverage.
A height map's range is its layer's walkable floor range (the target spans) widened by PAD_BELOW and PAD_ABOVE, the
same for every zone; heights outside it are clamped to its ends, and the sidecar records the range and what was clamped.
It also writes extract/floor.geojson, the surveyor's floor that nobody walks (SPEC 18, `survey`),
extract/water.webp, the water seen from above with the floor over it (SPEC 23, `water`), and extract/walls.svg, the
wall lines of each layer traced from the same trimmed geometry (SPEC 30, `walls`; tools/mapgen/geolines).
The scene cache goes to the map's cache folder, views and overlays to the run's extract/ (<work root>/runs/<zone>/<id>/),
and the review sheet to the run's review/extract/.
"""
import argparse
import contextlib
import dataclasses
import glob
import hashlib
import json
import logging
import os
import pickle
import tempfile
import time

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from . import bake as B, imgio, reach as R
from . import leftout as LO
from . import made as MADE
from . import notfloor as NF
from . import osys
from . import zonefile
from .agent import ximap as XI
from .bundle import Bundle
from .frame import grids, project
from .heights import fill_nearest
from .params import over

log = logging.getLogger('mapgen')

TOL = 1.5                 # yalm a surface may stand over a floor span and still count it visible (below agent height)
COVER_GRID = 4096         # coverage render: 0.16 yalm a pixel on 245, finer than a 0.25-yalm span
GOAL = 0.98               # share of each layer's target floor that must be visible
NO_CUT = 1e6
# Height map range around a layer's walkable floor. Below: 8 yalm reaches a pit or channel bed a storey (about 6 yalm,
# 245's street to sunken middle) under the lowest floor. Above: 16 yalm holds a two-storey building with its roof
# (245's shops reach +11 to +14 over a +6 floor) at the map's normal zoom; anything higher (ramparts, towers) is
# clamped to the top colour.
PAD_BELOW, PAD_ABOVE = 8.0, 16.0
SMOOTH_YALM = 2.0
VIEW_PX = 1200
CUTS = 4                    # layer cuts kept for the next picture (kept_cut)
TRIM = 'trim.json'
FORMAT = 'remapster-trim/2'                 # trim.json's
OUT_DIR = 'extract'
FLOOR = 'floor.geojson'     # the surveyor's floor that is not walkable (SPEC 18), next to the layer maps
FLOOR_MIN = 9.0             # yalm²: smaller unreached pieces are furniture, posts and kerbs (svgread's hole size)
EXIT_NEAR = 3.0             # yalm from an exit box: unreached floor there is the way on past the exit (the brief's rule)
JOINED = 1.0                # yalm: floor nobody walks must lie this close to walkable floor or a room to be this place's
TRACES = ('geometry', 'traces')     # in the map's cache: the layers traced before (geolines.walls.trace)
WATER = 'water'             # extract/water.webp: the water seen from above, under the floor and walkways
WATER_TOL = 1.0             # yalm a layer's top surface may stand over the water and still show it (the water mesh)
WALLS = 'walls.svg'         # extract/walls.svg: each layer's wall lines from its trimmed geometry (SPEC 30)


# ---- data --------------------------------------------------------------------------------------------------------

@dataclasses.dataclass
class Scene:
    placed: list            # mmb.Placed
    lookup: dict            # texture name -> RGBA
    ids: list               # "<source>:<placement>" per placed
    cent: list              # (T, 3) float32 triangle centroids per placed: u, v (map units), h (yalm)


def mesh_id(p):
    return f'{p.source}:{p.placement}'


def scene(bundle, client=None, of=None):
    """Every placed submesh of the map (zonecut.py, SPEC 32), cached in the map's cache folder as scene.pkl. `of`: of another
    map of the zone, by its number, or of the whole zone (`zone`), in this map's frame."""
    path = bundle.path('scene.pkl')
    frame = bundle.frame()
    cut = frame.get('cut') or {'whole': True}        # no cut: a map from before it, drawn from the whole zone
    if of is not None and cut['whole'] and str(of) in ('zone', str(frame['map_id'])):
        of = None                                    # the same thing
    key = (frame['client'].get('zone_dat'), sorted(frame['client'].get('sub_area_dats', {})),
           *([] if cut['whole'] else [cut['input']]))
    if of is None and os.path.exists(path):
        with open(path, 'rb') as fh:
            cached = pickle.load(fh)
        if cached['key'] == key:
            sc = cached['scene']
            sc.frame = frame                    # not pickled: extract_tools needs it for corner positions
            return sc
    from . import zonecut
    placed, lookup = zonecut.scene(bundle, client, of)
    cent = []
    for p in placed:
        c = p.xnh[p.tri].mean(axis=1)
        u, v = project(frame, c[:, 0], c[:, 1])
        cent.append(np.stack([u, v, c[:, 2]], axis=1).astype(np.float32))
    sc = Scene(placed, lookup, [mesh_id(p) for p in placed], cent)
    if of is None:
        with open(path, 'wb') as fh:
            pickle.dump({'key': key, 'scene': sc}, fh, protocol=pickle.HIGHEST_PROTOCOL)
    sc.frame = frame
    return sc


def floor_spans(bundle, trim=None, sc=None):
    """Every floor and water span of the main and sub-area bakes: dict of u, v (map units), h, source name, level,
    reached (dry floor only), was_reached (the same before the marks below), water, vehicle, notfloor and the bake cell
    i, j. Floor on a vehicle (the `trim`'s scenery boxes) is not reached: it is not the place's floor. Nor is what a
    `notfloor` op or an `exclude` remark marks (notfloor.mark; only with a trim, {'trims': []} for the notes alone). `sc`
    saves loading the scene for ops by mesh."""
    frame = bundle.frame()
    rz = R.load(bundle, ('level', 'reached'))
    names = ['main'] + [f'sa{k}' for k in sorted(int(k) for k in frame['client'].get('sub_area_dats', {}))]
    parts = {k: [] for k in ('u', 'v', 'h', 'source', 'level', 'reached', 'water', 'i', 'j')}
    for nm in names:
        s = B.load_spans(bundle.path('nav', f'{nm}.spans.npz'), ('i', 'j', 'y', 'area'))
        dry = (s['area'] == B.AREA_FLOOR) | (s['area'] == B.AREA_WATER)
        # a big map has 14 million spans: only the dry ones go on, and each array goes once it is used
        s = {k: a[dry] if isinstance(a, np.ndarray) and a.shape == dry.shape else a for k, a in s.items()}
        u, v = project(frame, *R.centres(s))
        parts['u'].append(u)
        parts['v'].append(v)
        parts['h'].append(R.floor_h(s))
        parts['source'].append(np.broadcast_to(np.array(nm), len(u)))     # one word, however many spans
        parts['level'].append(rz.pop(f'{nm}_level')[dry])
        parts['reached'].append(rz.pop(f'{nm}_reached')[dry] & (s['area'] == B.AREA_FLOOR))
        parts['water'].append(s['area'] == B.AREA_WATER)
        parts['i'].append(s['i'])
        parts['j'].append(s['j'])
        cs = s['cs']
        del s, u, v, dry
    out = {}
    for k in list(parts):
        a = parts.pop(k)
        out[k] = a[0] if len(a) == 1 else np.concatenate(a)
    out['cell_u2'] = (float(cs) * frame['s']) ** 2
    out['step'] = over(frame['params'])
    out['was_reached'] = out['reached'].copy()
    out['vehicle'] = np.zeros(len(out['u']), bool)
    for op in vehicles(trim or {'trims': []}):
        out['vehicle'] |= in_box(out['u'], out['v'], op['box']) & (
            (out['h'] >= op['h'][0]) & (out['h'] <= op['h'][1]) if 'h' in op else True)
    out['reached'] &= ~out['vehicle']
    if trim is None:
        return {**out, 'notfloor': np.zeros(len(out['u']), bool), 'notfloor_by': []}
    return NF.mark(bundle, trim, out, sc)


def vehicles(trim):
    """The scenery ops that mark floor in a box (and h range) as a vehicle's deck: an airship, a boat."""
    return [op for lay in trim['trims'] for op in lay.get('ops', []) if op['op'] == 'scenery' and 'box' in op]


def read_trim(bundle, path=None):
    """The trim at `path`, by default zones/<zone>/<id>/trim.json; no layers when there is none."""
    p = path or os.path.join(bundle.zone, TRIM)
    if not os.path.exists(p):
        return {'format': FORMAT, 'trims': []}
    with open(p, encoding='utf-8') as fh:
        return json.load(fh)


def working_trim(bundle):
    """The trim the surveyor is working on: out/trim.json in its sandbox (agent-in --role surveyor) once it has one,
    else zones'. The surveyor's tools (view, meshes, cover) read it; build, floor and sheet read zones' only."""
    from .sandbox import folder_of
    p = os.path.join(folder_of(bundle, 'surveyor'), 'out', TRIM)
    return p if os.path.exists(p) else os.path.join(bundle.zone, TRIM)


def layer_named(trim, name):
    for lay in trim['trims']:
        if lay['name'] == name:
            return lay
    raise SystemExit(f'no trim {name!r} in {TRIM}; trims: {", ".join(x["name"] for x in trim["trims"]) or "none"}')


# ---- selection -----------------------------------------------------------------------------------------------------

def in_box(u, v, box):
    return (u >= box[0]) & (u <= box[2]) & (v >= box[1]) & (v <= box[3])


def select(sel, sp):
    """Spans matching one selector (reached spans only)."""
    m = sp['reached'].copy()
    src = sel.get('source')
    if src == 'sub':
        m &= sp['source'] != 'main'
    elif src is not None:
        m &= sp['source'] == src
    if 'level' in sel:
        m &= sp['level'] == sel['level']
    if 'box' in sel:
        m &= in_box(sp['u'], sp['v'], sel['box'])
    if 'h' in sel:
        m &= (sp['h'] >= sel['h'][0]) & (sp['h'] <= sel['h'][1])
    return m


def targets(layer, sp):
    m = np.zeros(len(sp['u']), bool)
    for sel in layer.get('target', []):
        m |= select(sel, sp)
    for sel in layer.get('exclude', []):
        m &= ~select(sel, sp)
    return m


def floor_surface(sp, mask, frame, g):
    """Highest target floor per pixel of a g grid, filled from the nearest floor and smoothed over 2 yalm."""
    from scipy import ndimage
    k = g / 512
    c = np.clip((sp['u'][mask] * k).astype(int), 0, g - 1)
    r = np.clip((sp['v'][mask] * k).astype(int), 0, g - 1)
    a = np.full((g, g), -np.inf, np.float32)
    np.maximum.at(a, (r, c), sp['h'][mask].astype(np.float32))
    a[np.isinf(a)] = np.nan
    if np.isnan(a).all():
        return np.zeros((g, g), np.float32)
    size = max(int(round(SMOOTH_YALM * frame['s'] * k)), 1)
    return ndimage.uniform_filter(fill_nearest(a), size).astype(np.float32)


def cut_raster(layer, sp, frame, g=2048, surf=None, mask=None):
    """The layer's cut on a g grid (NO_CUT where nothing is cut), or None when the layer has no cut. `surf`: the layer's
    floor_surface on that grid, and `mask`: its `targets`, when the caller has them."""
    cuts = [op for op in layer.get('ops', []) if op['op'] == 'cut']
    if not cuts:
        return None
    out = np.full((g, g), NO_CUT, np.float32)
    centres = (np.arange(g) + 0.5) * 512 / g
    for op in cuts:
        if 'above' in op:
            if surf is None:
                surf = floor_surface(sp, targets(layer, sp) if mask is None else mask, frame, g)
            s = surf + op['above']
        else:
            s = np.full((g, g), op['h'], np.float32)
        if 'box' in op:
            region = in_box(centres[None, :], centres[:, None], op['box'])
            s = np.where(region, s, NO_CUT)
        out = np.minimum(out, s)
    return out


def stamp(paths):
    """What says a file is the same one as before: its size and date, None where there is none."""
    return [[s.st_size, s.st_mtime_ns] if s else None for s in (os.stat(p) if os.path.exists(p) else None for p in paths)]


def slashes(path):
    """The path as agents get it, with / on every system: Git Bash takes \\ for something else."""
    return str(path).replace(os.sep, '/')


def kept_cut(bundle, trim, layer):
    """cut_raster of a layer for a picture, without the floor spans when it was worked out before: a round of views
    between two edits, or after a new drop or keep, has the same cut. Kept in the cache's geometry/cuts/ (16 MB each, the
    CUTS newest) by all it is made from: the layer's floor and cuts, what is not floor, the bakes, the scene, this code."""
    if not any(op['op'] == 'cut' for op in layer.get('ops', [])):
        return None
    nav = sorted(glob.glob(os.path.join(glob.escape(os.path.dirname(bundle.path('nav', '-'))), '*.npz')))
    if not nav:                                       # nothing to tell a changed bake by
        return cut_raster(layer, floor_spans(bundle, trim), bundle.frame())
    # any module of mapgen: which ones the floor goes through is easy to get wrong, and a new cut takes a second
    code = sorted(glob.glob(os.path.join(glob.escape(os.path.dirname(os.path.abspath(__file__))), '*.py')))
    of = [layer.get('target'), layer.get('exclude'), [op for op in layer['ops'] if op['op'] == 'cut'], vehicles(trim),
          [{k: v for k, v in op.items() if k not in ('by', 'why')} for op in NF.ops(bundle, trim)], bundle.frame(),
          [os.path.basename(p) for p in nav], stamp(nav + [bundle.path('scene.pkl')] + code)]
    name = hashlib.sha256(json.dumps(of, sort_keys=True).encode()).hexdigest()[:20]
    path = os.path.join(os.path.dirname(bundle.path('geometry', '-')), 'cuts', f'{name}.npz')
    try:
        with open(path, 'rb') as fh, np.load(fh) as z:        # a zip: its checksum finds a damaged file
            cut = z['cut']
        with contextlib.suppress(OSError):
            os.utime(path)
        return cut
    except Exception:                                 # none yet, or damaged in whatever way: made again
        pass
    cut = cut_raster(layer, floor_spans(bundle, trim), bundle.frame())
    with contextlib.suppress(OSError):                # a cut that cannot be kept is made again
        keep_cut(path, cut)
    return cut


def keep_cut(path, cut):
    """Writes a cut under a name of its own, then renames it, so views at once never read or leave half a file; removes
    all but the CUTS newest, and what a stopped view left."""
    folder = os.path.dirname(path)
    os.makedirs(folder, exist_ok=True)
    fd, tmp = tempfile.mkstemp('.tmp', dir=folder)
    try:
        with os.fdopen(fd, 'wb') as fh:
            np.savez(fh, cut=cut)
        osys.replace(tmp, path)
    except BaseException:
        with contextlib.suppress(OSError):
            os.remove(tmp)
        raise
    kept = []
    for p in os.scandir(folder):
        with contextlib.suppress(OSError):            # another view may have removed it
            kept.append((p.stat().st_mtime, p.path))
    cuts = sorted((x for x in kept if x[1].endswith('.npz')), reverse=True)
    for _, p in cuts[CUTS:] + [x for x in kept if x[1].endswith('.tmp') and x[0] < time.time() - 3600]:
        with contextlib.suppress(OSError):
            os.remove(p)


def tri_match(op, sc, k):
    """Triangles of placed k an op's ids or names, box and h select."""
    if 'ids' in op or 'names' in op:
        from .extract_tools import names_match
        if sc.ids[k] not in op.get('ids', ()) and not names_match(op, sc.placed[k].mesh):
            return None
    c = sc.cent[k]
    m = np.ones(len(c), bool)
    if 'box' in op and op.get('overlap'):
        from .extract_tools import tri_boxes
        u0, v0, u1, v1 = tri_boxes(sc, k)
        b = op['box']
        m &= (u1 >= b[0]) & (u0 <= b[2]) & (v1 >= b[1]) & (v0 <= b[3])
    elif 'box' in op:
        m &= in_box(c[:, 0], c[:, 1], op['box'])
    if 'h' in op:
        m &= (c[:, 2] >= op['h'][0]) & (c[:, 2] <= op['h'][1])
    return m


def trimmed(sc, layer):
    """(placed, meta) after the layer's drops and keeps; meta per triangle is (instance index, spared by keep).
    layer None is the whole scene, untrimmed."""
    ops = [] if layer is None else layer.get('ops', [])
    drops = [op for op in ops if op['op'] == 'drop']
    keeps = [op for op in ops if op['op'] == 'keep']
    placed, meta = [], []
    for k, p in enumerate(sc.placed):
        n = len(p.tri)
        gone, kept = np.zeros(n, bool), np.zeros(n, bool)
        for op in drops:
            m = tri_match(op, sc, k)
            if m is not None:
                gone |= m
        for op in keeps:
            m = tri_match(op, sc, k)
            if m is not None:
                kept |= m
        stay = ~gone | kept
        if not stay.any():
            continue
        placed.append(p if stay.all() else dataclasses.replace(p, tri=p.tri[stay]))
        meta.append(np.stack([np.full(stay.sum(), k, np.float32), kept[stay].astype(np.float32)], axis=1))
    return placed, meta


def window_cut(cut, view):
    """The part of a 512-frame cut raster under the view (u0, v0, side)."""
    if cut is None:
        return None
    k = cut.shape[0] / 512
    x0, y0 = max(int(view[0] * k), 0), max(int(view[1] * k), 0)
    x1 = min(int(np.ceil((view[0] + view[2]) * k)), cut.shape[0])
    y1 = min(int(np.ceil((view[1] + view[2]) * k)), cut.shape[0])
    return cut[y0:y1, x0:x1]


def render_layer(sc, layer, sp, frame, size, view=(0.0, 0.0, 512.0), ctx=None, cut=None):
    """(rgb, height, top instance index) of a layer over a square view; layer None renders everything."""
    from .texture import render
    placed, meta = trimmed(sc, layer)
    if cut is None and layer is not None and sp is not None:       # no spans: the caller knows there is no cut
        cut = cut_raster(layer, sp, frame)
    rgb, h, _, top = render(placed, sc.lookup, frame, size, view, window_cut(cut, view), ctx, meta=meta)
    return rgb, h, top


def height_range(layer, sp):
    """(floor (lo, hi), stored (lo, hi)) of a layer's height map: its target floor's range, padded."""
    h = sp['h'][targets(layer, sp)]
    lo, hi = (float(h.min()), float(h.max())) if len(h) else (0.0, 0.0)
    return (round(lo, 2), round(hi, 2)), (round(lo - PAD_BELOW, 2), round(hi + PAD_ABOVE, 2))


def scenery(layer):
    return sorted({i for op in layer.get('ops', []) if op['op'] == 'scenery' for i in op.get('ids', [])})


# ---- coverage ------------------------------------------------------------------------------------------------------

def bare_heights(sc, sp, frame, ctx=None, g=COVER_GRID):
    """The heights of the whole scene, untrimmed: the same for every layer's `coverage`."""
    return render_layer(sc, None, sp, frame, g, ctx=ctx)[1]


class Status:
    """A word per span (coverage), kept as a number: as text a large outdoor map's 30 million take 900 MB a trim.
    Compares and slices as an array of the words does."""

    WORDS = ('', 'outside', 'empty', 'hidden', 'visible', 'bare')
    __hash__ = None

    def __init__(self, code):
        self.code = code

    def __eq__(self, word):
        return self.code == self.WORDS.index(word)

    def __ne__(self, word):
        return self.code != self.WORDS.index(word)

    def __getitem__(self, at):
        code = self.code[at]
        return Status(code) if isinstance(code, np.ndarray) else self.WORDS[code]

    def __len__(self):
        return len(self.code)

    def tolist(self):
        return np.asarray(self).tolist()

    def __array__(self, dtype=None, copy=None):
        return np.array(self.WORDS)[self.code].astype(dtype or '<U7')


def coverage(sc, layer, sp, frame, ctx=None, g=COVER_GRID, h_all=None):
    """Per target span: 'visible', 'hidden' (a surface over TOL above it), 'empty' (nothing drawn), 'bare' (nothing
    drawn even untrimmed: collision with no visual mesh, such as an airship's gangway, which no trim can show and
    the shares leave out), 'outside' (off the frame). Returns (summary, status over all spans ('' off target), hider
    index per span, visible over all spans, render). `h_all`: bare_heights, when the caller has them."""
    tmask = targets(layer, sp)
    rgb, h, top = render_layer(sc, layer, sp, frame, g, ctx=ctx, cut=cut_raster(layer, sp, frame, mask=tmask))
    h_all = bare_heights(sc, sp, frame, ctx, g) if h_all is None else h_all
    k = g / 512
    c, r = np.floor(sp['u'] * k).astype(int), np.floor(sp['v'] * k).astype(int)
    inside = (c >= 0) & (c < g) & (r >= 0) & (r < g)
    cc, rr = np.clip(c, 0, g - 1), np.clip(r, 0, g - 1)
    surf, hid = h[rr, cc], top[rr, cc]
    # within one span of the centre also counts: the bake's cells reach a little past wall tops and floor edges
    d = max(int(round(sp['cell_u2'] ** 0.5 * k)), 1)
    near = np.zeros(len(c), bool)
    for dc, dr in ((0, 0), (d, 0), (-d, 0), (0, d), (0, -d)):
        hs = h[np.clip(rr + dr, 0, g - 1), np.clip(cc + dc, 0, g - 1)]
        near |= np.abs(hs - sp['h']) <= TOL
    code = np.zeros(len(sp['u']), np.int8)              # Status.WORDS, by number
    code[tmask & ~inside] = 1
    on = tmask & inside
    code[on & np.isnan(surf)] = 2
    code[on & (surf > sp['h'] + TOL)] = 3
    vis = inside & ((surf <= sp['h'] + TOL) | near)
    code[on & vis] = 4
    code[on & np.isnan(h_all[rr, cc])] = 5
    status = Status(code)
    count = dict(zip(Status.WORDS, np.bincount(code, minlength=len(Status.WORDS)).tolist()))
    hider = np.where(code == 3, hid, -1).astype(np.int32)
    a = sp['cell_u2']
    n = max(int(tmask.sum()) - count['bare'], 1)
    summ = {'layer': layer['name'], 'target_u2': round(tmask.sum() * a, 1),
            'bare_u2': round(float(count['bare'] * a), 1),
            **{f'{s}_share': round(float(count[s] / n), 4) for s in ('visible', 'hidden', 'empty', 'outside')},
            'unreached_floor_visible_u2': round(float((vis & ~sp['reached']).sum() * a), 1),
            'hiders': hiders(sc, sp, status, hider, surf)}
    return summ, status, hider, vis, (rgb, h, top)


def hiders(sc, sp, status, hider, surf, top_n=15):
    """The meshes over hidden target floor, largest hidden area first."""
    out = []
    at = np.flatnonzero(status == 'hidden')
    at = at[np.argsort(hider[at], kind='stable')]
    ks, first = np.unique(hider[at], return_index=True)
    for k, m in zip(ks, np.split(at, first[1:])):          # each mesh's own spans, not a scan of all of them per mesh
        p = sc.placed[k]
        out.append({'id': sc.ids[k], 'mesh': p.mesh, 'hidden_u2': round(float(len(m) * sp['cell_u2']), 1),
                    'box': [round(float(f(x)), 1) for f, x in ((np.min, sp['u'][m]), (np.min, sp['v'][m]),
                                                               (np.max, sp['u'][m]), (np.max, sp['v'][m]))],
                    'floor_h': [round(float(sp['h'][m].min()), 1), round(float(sp['h'][m].max()), 1)],
                    'surface_h': [round(float(np.nanmin(surf[m])), 1), round(float(np.nanmax(surf[m])), 1)]})
    out.sort(key=lambda d: -d['hidden_u2'])
    return out[:top_n]


def overall(sp, statuses):
    """Reached floor visible in at least one layer that targets it, and what no layer targets; bare floor (nothing
    drawn over it even untrimmed) is left out and reported apart."""
    reached = sp['reached'].copy()
    visible = np.zeros(len(reached), bool)
    targeted = np.zeros(len(reached), bool)
    bare = np.zeros(len(reached), bool)
    for st in statuses:
        visible |= st == 'visible'
        targeted |= st != ''
        bare |= st == 'bare'
    bare_u2 = round(float((reached & bare).sum() * sp['cell_u2']), 1)
    reached &= ~bare
    n = max(int(reached.sum()), 1)
    by_source = {}
    for src in np.unique(sp['source'][reached]):
        m = reached & (sp['source'] == src)
        by_source[str(src)] = round(float((visible & m).sum() / m.sum()), 4)
    return {'reached_u2': round(reached.sum() * sp['cell_u2'], 1), 'bare_u2': bare_u2,
            'visible_share': round(float((visible & reached).sum() / n), 4),
            'untargeted_share': round(float((reached & ~targeted).sum() / n), 4),
            'by_source': by_source}


# ---- the surveyor's floor (SPEC 18) --------------------------------------------------------------------------------

def survey(bundle, sp, per, trim):
    """Floor that nobody reaches but the layers show (SPEC 18): unreached floor and water spans visible in a layer,
    within the agent height of that layer's floor surface (so not the top of a wall, a crate or a roof), in pieces of
    at least FLOOR_MIN yalm², joined to walkable floor or a room (within JOINED yalm). Each piece gets a level, the sub-area whose room holds it, and a reason; pieces at an
    exit (and those joined to them) are the way on past it, context rather than floor, and water is drawn as water. Walkable floor stays in
    walkable.geojson. Returns the features of floor.geojson."""
    import shapely
    from .bundle import feature, polygons, stable_id
    from .walkable import CellFrame
    frame = bundle.frame()
    Y, near = frame['s'], frame['params']['agent_height']
    k = 2048 / 512
    rr = np.clip((sp['v'] * k).astype(int), 0, 2047)
    cc = np.clip((sp['u'] * k).astype(int), 0, 2047)
    pick = np.zeros(len(sp['u']), bool)
    layers_of = np.zeros(len(sp['u']), np.int64)
    off = sp['vehicle'] | sp.get('notfloor', False)
    names = [lay['name'] for lay in trim['trims']]
    for bit, lay in enumerate(trim['trims']):
        surf = floor_surface(sp, targets(lay, sp), frame, 2048)
        m = per[lay['name']][2] & ~sp['reached'] & ~off & (np.abs(sp['h'] - surf[rr, cc]) <= near)
        pick |= m
        layers_of[m] |= 1 << bit
    walk = bundle.read_features('geometry', 'walkable.geojson')
    rooms = [f for f in walk if f['properties']['kind'] == 'interior']
    levels = [f for f in walk if f['properties']['kind'] == 'walkable']
    lines = [f for f in bundle.read_features('geometry', 'features.geojson')
             if f['properties']['kind'] == 'zone_line' and f['properties'].get('dest_zone')]
    exits = shapely.union_all([f['geometry'] for f in lines] or [shapely.Polygon()])
    roads = shapely.union_all([f['geometry'] for f in lines if f['properties'].get('role') != 'residential']
                              or [shapely.Polygon()])   # a residential exit leads to the Mog House, not a road
    pieces = []
    for src in np.unique(sp['source'][pick]):
        sel = pick & (sp['source'] == src)
        cf = CellFrame(B.load_spans(bundle.path('nav', f'{src}.spans.npz')), frame)
        at = np.flatnonzero(sel)                    # the piece's spans are among these: test only them, in its box
        su, sv = sp['u'][at], sp['v'][at]
        for poly in polygons(cf.mask_polygon(sp['i'][sel], sp['j'][sel])):
            if poly.area / (Y * Y) < FLOOR_MIN:
                continue
            grown = poly.buffer(0.01 * Y)
            x0, y0, x1, y1 = grown.bounds
            inbox = np.flatnonzero((su >= x0) & (su <= x1) & (sv >= y0) & (sv <= y1))
            inside = at[inbox[shapely.contains_xy(grown, su[inbox], sv[inbox])]]
            h = sp['h'][inside]
            pieces.append({'geom': poly, 'src': str(src), 'h': [round(float(h.min()), 2), round(float(h.max()), 2)],
                           'mid': float(np.median(h)), 'water': bool(sp['water'][inside].mean() > 0.5),
                           'layers': [n for b, n in enumerate(names) if np.bitwise_or.reduce(layers_of[inside]) >> b & 1]})
    for p in pieces:
        g, mid = p['geom'], p['mid']
        p['sub_area'] = int(p['src'][2:]) if p['src'] != 'main' else next(
            (f['properties']['sub_area'] for f in rooms if f['geometry'].intersection(g).area > 0.5 * g.area
             and f['properties']['h'][0] - near <= mid <= f['properties']['h'][1] + near), None)
        touch, grown = {}, None
        for f in levels:
            lo, hi = f['properties']['h']
            if lo - near <= mid <= hi + near:
                grown = g.buffer(Y) if grown is None else grown       # once a piece, not once a level piece
                a = f['geometry'].intersection(grown).area
                if a > 0:
                    touch[f['properties']['level']] = touch.get(f['properties']['level'], 0.0) + a
        p['level'] = max(touch, key=touch.get) if touch else 0
        p['context'] = p['sub_area'] is None and g.distance(exits) <= EXIT_NEAR * Y
        p['home'] = p['context'] and (roads.is_empty or g.distance(roads) > EXIT_NEAR * Y)
    grew = True
    while grew:                     # floor joined to the way past an exit is the way on too
        grew = False
        for p in pieces:
            joined = [q for q in pieces if q['context'] and q['level'] == p['level']
                      and q['geom'].distance(p['geom']) <= 0.5 * Y] if not p['context'] and p['sub_area'] is None else []
            if joined:
                p['context'] = grew = True
                p['home'] = all(q['home'] for q in joined)
    # floor joined to no walkable floor or room (an island: ground outside the place, a roof at floor height) is not
    # this place's floor, unless it is the way past an exit
    placed = shapely.union_all([f['geometry'] for f in walk if f['properties']['kind'] in ('walkable', 'interior')])
    out = []
    for p in pieces:
        if not p['context'] and p['geom'].distance(placed) > JOINED * Y:
            continue
        reason = ('water' if p['water'] else
                  'past a residential exit: the way to the Mog House, not a road; nothing is drawn there' if p['home']
                  else 'past an exit: the way on beyond the zone line' if p['context'] else
                  'in a room but not reached: behind a counter, or on furniture' if p['sub_area'] is not None else
                  'not reached: raised, blocked or closed off')
        props = {'level': p['level'], 'h': p['h'], 'area_yalm2': round(p['geom'].area / (Y * Y), 1),
                 'layers': p['layers'], 'source': p['src'], 'reason': reason, 'context': p['context'],
                 'water': p['water'], 'walkable': False}
        if p['sub_area'] is not None:
            props['sub_area'] = p['sub_area']
        out.append(feature(stable_id('floor', p['level'], p['geom']), 'floor', p['geom'], **props))
    return sorted(out, key=lambda f: f['id'])


def write_floor(bundle, sp, per, trim):
    from .bundle import write_geojson
    feats = survey(bundle, sp, per, trim)
    os.makedirs(bundle.extract, exist_ok=True)
    write_geojson(os.path.join(bundle.extract, FLOOR), feats)
    return feats


# ---- water ---------------------------------------------------------------------------------------------------------

def water_surface(bundle, g):
    """The water of the map's collision (terrain `water_terrain`) on a g grid: the highest water per pixel, NaN where none. The
    zone's water is its collision: some zones have no water mesh at all (246's docks), and the blended (0x8000)
    surfaces are decals as often as water."""
    from . import collision
    from .heights import level_raster
    from .walkable import in_frame, projected
    frame = bundle.frame()
    tris = collision.load(bundle.path('collision.npz'))
    sel = np.flatnonzero((tris['terrain'] == frame['params']['water_terrain']) & ~tris['wall'] & collision.own(tris, frame))
    tri2d = projected(tris, frame, sel)
    ok = in_frame(tri2d)
    if not ok.any():
        return np.full((g, g), np.nan, np.float32)
    h = np.stack([tris[k][sel[ok], 2] for k in ('a', 'b', 'c')], axis=1)
    return level_raster(tri2d[ok], h, g)


def write_water(bundle, tops):
    """extract/water.webp: the water that shows from above in some layer, with the floor and walkways over it
    (the layer's top surface more than WATER_TOL over the water hides it), and the open view down to it: pixels where
    no layer draws anything, joined to that water (246's airship docks, whose water the collision holds only in part).
    `tops` is {layer: top surface height on the height grid}. Stored as a height map (the water's height, nodata where
    no water shows); removed when none does. Returns the share of the frame that is water."""
    folder = bundle.extract
    os.makedirs(folder, exist_ok=True)
    frame = bundle.frame()
    g = grids(frame['s'])['height']
    w = water_surface(bundle, g)
    shows, open_ = np.zeros(w.shape, bool), np.ones(w.shape, bool)
    for h in tops.values():
        shows |= np.isfinite(w) & ~(h > w + WATER_TOL)
        open_ &= np.isnan(h)
    from scipy import ndimage
    lab, _ = ndimage.label(shows | open_)
    shows = np.isin(lab, np.unique(lab[shows]))
    if not shows.any():
        imgio.remove_image(folder, WATER)
        return 0.0
    imgio.write_height(folder, WATER, np.where(shows, fill_nearest(w), np.nan), {
        'frame': '../frame.json', 'grid': g, 'px_per_yalm': round(frame['s'] * g / 512, 4), 'level': None,
        'layers': sorted(tops), 'tol_yalm': WATER_TOL,
        'source': {'tiers': frame['tiers'], 'tool': 'tools/mapgen extract', 'trim': TRIM}})
    return round(float(shows.mean()), 4)


# ---- walls ---------------------------------------------------------------------------------------------------------

def write_walls(bundle, sc, sp, trim):
    """extract/walls.svg: the wall lines of each layer of the trim (geolines). Returns {layer: the tracer's stats}."""
    from .extract_tools import resolve_names
    from . import watersurface as WS
    from .geolines import walls
    return walls.write(os.path.join(bundle.extract, WALLS), sc, sp, resolve_names(trim, sc), bundle.frame(),
                       cache=bundle.path(*TRACES), water=WS.raster(WS.surfaces(bundle), bundle.frame()))


def layer_tops(bundle, sc, sp, trim, ctx):
    """{layer: its top surface height on the height grid}, as build writes them."""
    frame = bundle.frame()
    g = grids(frame['s'])['height']
    return {lay['name']: render_layer(sc, lay, sp, frame, g, ctx=ctx)[1] for lay in trim['trims']}


# ---- pictures ------------------------------------------------------------------------------------------------------

def font(size=14):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:                                   # Pillow < 10.1
        return ImageFont.load_default()


def ruled(img, view, margin=34):
    """The picture with a map-unit ruler on its border and a faint grid every `step` map units."""
    w = img.width
    step = next(s for s in (1, 2, 4, 8, 16, 32, 64) if view[2] / s <= 12)
    out = Image.new('RGB', (w + 2 * margin, w + 2 * margin), (255, 255, 255))
    out.paste(img, (margin, margin))
    d = ImageDraw.Draw(out, 'RGBA')
    f = font(13)
    first = int(np.ceil(view[0] / step)) * step
    for t in np.arange(first, view[0] + view[2] + 1e-6, step):
        x = margin + (t - view[0]) / view[2] * w
        d.line([(x, margin), (x, margin + w)], fill=(0, 0, 0, 40))
        d.text((x, margin / 2), f'{t:g}', fill=(0, 0, 0), font=f, anchor='mm')
        d.text((x, margin * 1.5 + w), f'{t:g}', fill=(0, 0, 0), font=f, anchor='mm')
    first = int(np.ceil(view[1] / step)) * step
    for t in np.arange(first, view[1] + view[2] + 1e-6, step):
        y = margin + (t - view[1]) / view[2] * w
        d.line([(margin, y), (margin + w, y)], fill=(0, 0, 0, 40))
        d.text((margin / 2, y), f'{t:g}', fill=(0, 0, 0), font=f, anchor='mm')
        d.text((margin * 1.5 + w, y), f'{t:g}', fill=(0, 0, 0), font=f, anchor='mm')
    return out


def depth_picture(h, lo=None, hi=None):
    """Height: dark blue low to pale yellow high, grey checks where nothing is drawn."""
    ok = np.isfinite(h)
    lo = float(np.nanmin(h)) if lo is None and ok.any() else (lo or 0.0)
    hi = float(np.nanmax(h)) if hi is None and ok.any() else (hi or 1.0)
    a, b = np.array([20, 30, 90]), np.array([255, 240, 170])
    rgb = np.empty(h.shape + (3,), np.uint8)
    cols = np.arange(h.shape[1]) // 8
    for y in range(0, h.shape[0], 512):              # in rows: whole, its float64 colours took 3.4 GB at 8192 px
        hs, oks = h[y:y + 512], ok[y:y + 512]
        t = np.clip((np.nan_to_num(hs, nan=lo) - lo) / max(hi - lo, 1e-6), 0, 1)[..., None]
        part = (a + (b - a) * t).astype(np.uint8)
        check = (np.arange(y, y + len(hs))[:, None] // 8 + cols) % 2 == 0
        part[~oks] = np.where(check[~oks, None], 205, 230)
        rgb[y:y + 512] = part
    return rgb, lo, hi


STATUS_RGB = {'visible': (40, 200, 70), 'hidden': (230, 30, 30), 'empty': (255, 150, 0), 'bare': (120, 120, 120),
              'outside': (150, 0, 200)}


def cover_picture(rgb, view, sp, status, hider, sc, vis, label=True):
    """The render faded, target spans coloured by status, the largest hiders in the view named. Reached floor this
    layer does not target is blue, unreached floor left visible (context) cyan."""
    g = rgb.shape[0]
    base = (rgb.astype(np.float32) * 0.45 + 255 * 0.55).astype(np.uint8)
    k = g / view[2]
    c = ((sp['u'] - view[0]) * k).astype(int)
    r = ((sp['v'] - view[1]) * k).astype(int)
    inside = (c >= 0) & (c < g) & (r >= 0) & (r < g)
    for m, col in ((inside & sp['reached'] & (status == ''), (110, 140, 230)),
                   (inside & ~sp['reached'] & vis, (60, 210, 230))):
        base[r[m], c[m]] = col
    rad = max(int(np.ceil(0.25 * 0.8 * k / 2)), 0)
    for s, col in STATUS_RGB.items():
        m = inside & (status == s)
        for dy in range(-rad, rad + 1):
            for dx in range(-rad, rad + 1):
                base[np.clip(r[m] + dy, 0, g - 1), np.clip(c[m] + dx, 0, g - 1)] = col
    img = Image.fromarray(base)
    if label:
        d = ImageDraw.Draw(img)
        f = font(14)
        m = inside & (status == 'hidden')
        ids, counts = np.unique(hider[m], return_counts=True)
        for k_, _ in sorted(zip(ids, counts), key=lambda t: -t[1])[:12]:
            sel = m & (hider == k_)
            x, y = float(np.median(c[sel])), float(np.median(r[sel]))
            d.text((x, y), sc.ids[k_], fill=(0, 0, 0), font=f, anchor='mm', stroke_width=2, stroke_fill=(255, 255, 255))
    return img


def parse_view(box):
    """(u0, v0, side) of a square view from a box (u0, v0, u1, v1); the whole frame by default."""
    if box is None:
        return (0.0, 0.0, 512.0)
    u0, v0, u1, v1 = box
    side = max(u1 - u0, v1 - v0)
    return (u0 + (u1 - u0 - side) / 2, v0 + (v1 - v0 - side) / 2, side)


def tiles_at(start, side, n):
    """The places of n pixels along `side` map units from `start`, in local contrast's tiles of the map."""
    return (start + (np.arange(n) + 0.5) * side / n) * (XI.SIZE / 512) / XI.TILE


def filtered(filt, rgb, at, whole, paper=True):
    """A picture of the map with the ximap.Filter on it (None: as it is). `at`: its pixels' tiles_at (ys, xs);
    `whole()`: the whole map at XI.SIZE px, whose tones local contrast reads, so a place looks the same in any box.
    `paper`: a texture picture, whose empty background stays as it is."""
    if filt is None:
        return rgb
    nothing = lambda a: (a == XI.EMPTY).all(-1)
    luts = None
    if 'local_contrast' in filt.values:
        w = whole()
        luts = XI.tile_luts(w, ~nothing(w) if paper else None, filt.values['local_contrast'])
    out = filt.apply(rgb, luts, at)
    return np.where(nothing(rgb)[..., None], rgb, out) if paper else out


def filtered_layer(filt, rgb, v, sc, layer, sp, frame, ctx, cut=None):
    """`filtered` for a render_layer picture of the square view v."""
    n = len(rgb)
    return filtered(filt, rgb, (tiles_at(v[1], v[2], n), tiles_at(v[0], v[2], n)),
                    lambda: render_layer(sc, layer, sp, frame, XI.SIZE, ctx=ctx, cut=cut)[0])


def filter_line(img, filt):
    """The picture with the filter named in its bottom-left corner."""
    return XI.sourced(img, f'{filt.text}, not the real colours') if filt else img


def view(bundle, layer_name, kind, box=None, px=VIEW_PX, client=None, trim_path=None, views=None, filt=None, of=None):
    """Writes a view PNG to `views` (default the run's extract/views/) and returns (path, text). `filt`: the
    ximap.Filter on the texture (kinds tex and cover), under cover's marks. `of`: scene's."""
    from .texture import context
    frame = bundle.frame()
    sc = scene(bundle, client, of)
    trim = read_trim(bundle, trim_path)
    layer = None if layer_name in (None, 'none') else layer_named(trim, layer_name)
    sp = floor_spans(bundle, trim) if kind == 'cover' else None
    cut = kept_cut(bundle, trim, layer) if sp is None and layer else None
    v = parse_view(box)
    ctx = context()
    text = ''
    try:
        if kind == 'cover':
            if layer is None:
                raise SystemExit('cover needs a trim')
            summ, status, hider, vis, _ = coverage(sc, layer, sp, frame, ctx)
            rgb, _, _ = render_layer(sc, layer, sp, frame, px, v, ctx)
            rgb = filtered_layer(filt, rgb, v, sc, layer, sp, frame, ctx)
            img = cover_picture(rgb, v, sp, status, hider, sc, vis)
            text = summary_text([summ])
        else:
            rgb, h, _ = render_layer(sc, layer, sp, frame, px, v, ctx, cut)
            if kind == 'depth':
                d, lo, hi = depth_picture(h)
                img = Image.fromarray(d)
                text = f'height {lo:.1f} (dark) to {hi:.1f} (pale) yalm'
            else:
                img = Image.fromarray(filtered_layer(filt, rgb, v, sc, layer, sp, frame, ctx, cut))
    finally:
        ctx.release()
    tag = '-'.join(f'{x:g}' for x in v)
    if box is not None and box[2] - box[0] != box[3] - box[1]:
        text = (f'view: square u0 {v[0]:g} v0 {v[1]:g} side {v[2]:g} (from your box {" ".join(f"{x:g}" for x in box)}; '
                '--kind compare and gamemap keep its aspect)\n' + text).rstrip()
    name = f'{layer_name or "none"}-{kind}-{tag}{"-" + filt.tag if filt else ""}.png'
    path = os.path.join(views, name) if views else bundle.path(OUT_DIR, 'views', name)
    ruled(filter_line(img, filt), v).save(path, compress_level=1)
    return path, text


def meshes(bundle, layer_name=None, box=None, at=None, client=None, trim_path=None, of=None):
    """Text table of the meshes with triangles in a box (or within 0.5 map units of a point), highest first."""
    sc = scene(bundle, client, of)
    trim = read_trim(bundle, trim_path)
    layer = None if layer_name in (None, 'none') else layer_named(trim, layer_name)
    if at is not None:
        box = [at[0] - 0.5, at[1] - 0.5, at[0] + 0.5, at[1] + 0.5]
    box = box or [0, 0, 512, 512]
    cut = None
    if layer is not None:
        cut = kept_cut(bundle, trim, layer)
    _, meta = trimmed(sc, layer)
    alive = {}
    for m in meta:
        k = int(m[0, 0])
        alive[k] = (len(m), int(m[:, 1].sum()))
    rows = []
    for k, c in enumerate(sc.cent):
        m = in_box(c[:, 0], c[:, 1], box)
        if not m.any():
            continue
        p = sc.placed[k]
        n_alive, n_kept = alive.get(k, (0, 0))
        above = ''
        if cut is not None:
            g = cut.shape[0]
            cc = np.clip((c[m, 0] * g / 512).astype(int), 0, g - 1)
            rr = np.clip((c[m, 1] * g / 512).astype(int), 0, g - 1)
            above = int((c[m, 2] > cut[rr, cc]).sum())
        rows.append((float(c[m, 2].max()), sc.ids[k], p.mesh, len(c), int(m.sum()), len(c) - n_alive, n_kept, above,
                     [round(float(c[:, i].min()), 1) for i in (0, 1)] + [round(float(c[:, i].max()), 1) for i in (0, 1)],
                     (round(float(c[m, 2].min()), 1), round(float(c[m, 2].max()), 1))))
    rows.sort(key=lambda r: -r[0])
    lines = [f'meshes with triangles in {box} (layer {layer_name or "none"}), highest first',
             'id | mesh | tris | in box | dropped | kept | above cut (in box) | mesh box u0 v0 u1 v1 | h in box']
    for r in rows:
        lines.append(f'{r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} | {r[8]} | {r[9][0]} to {r[9][1]}')
    return '\n'.join(lines)


def rooms_summary(rooms):
    """Lines of cover's room table (R5): rooms by visible share, lowest first, those under 95% flagged."""
    from .extract_tools import FLAG, room_tag
    if not rooms:
        return []
    bad = [r for r in rooms if r['flag']]
    lines = [f'\nrooms (the reached floor of each): visible in some trim, lowest first; {len(bad)} under '
             f'{FLAG:.0%} (FLAG, report only: say why in handoff.json). Per trim: share of the room shown there. '
             '`extract rooms` has more.']
    for r in rooms:
        tag = room_tag(r)
        st = r['stacked']
        stack = (f', upper over {",".join(map(str, st["over"]))}' if st['over'] else '') + \
            (f', lower under {",".join(map(str, st["under"]))}' if st['under'] else '')
        th = r.get('top_hider')
        lines.append(f'  {r["room"]} {r["visible_share"]:.3f}{tag}: ' +
                     (', '.join(f'{k} {v["visible"]:.3f}' for k, v in r['layers'].items()) or 'in no trim') + stack +
                     (f'; hidden most by {th["id"]} {th["mesh"]} in {th["layer"]}' if th and r['flag'] else ''))
    return lines


def summary_text(summs, tot=None, rooms=None):
    lines = ['trim | target m.u.² | bare m.u.² | visible | hidden | empty | outside | unreached floor visible m.u.²',
             '---|---|---|---|---|---|---|---']
    for s in summs:
        lines.append(f'{s["layer"]} | {s["target_u2"]} | {s["bare_u2"]} | {s["visible_share"]:.4f} | '
                     f'{s["hidden_share"]:.4f} | {s["empty_share"]:.4f} | {s["outside_share"]:.4f} | '
                     f'{s["unreached_floor_visible_u2"]}')
    lines.append('bare (grey): floor with nothing drawn over it even untrimmed, which no trim can show; the shares '
                 'leave it out')
    if tot:
        lines.append(f'all reached floor: {tot["reached_u2"]} m.u.² (bare {tot["bare_u2"]} left out), visible in a '
                     f'layer {tot["visible_share"]:.4f}, '
                     f'in no trim\'s target {tot["untargeted_share"]:.4f}; by bake {tot["by_source"]}; unreached floor '
                     f'visible in a trim {tot["unreached_floor_visible_share"]:.4f}')
    for s in summs:
        if s['hiders']:
            lines.append(f'\n{s["layer"]}: largest hiders (id, mesh, hidden m.u.², hidden box u0 v0 u1 v1, floor h, '
                         'surface h)')
            for h in s['hiders']:
                lines.append(f'  {h["id"]} {h["mesh"]} {h["hidden_u2"]} {h["box"]} floor {h["floor_h"]} '
                             f'surface {h["surface_h"]}')
    lines += rooms_summary(rooms)
    return '\n'.join(lines)


def cover_all(bundle, client=None, sc=None, sp=None, ctx=None, trim=None, keep=None, rooms=True):
    """Coverage of every layer of `trim` (default zones' trim.json) and overall: (text, report dict, per-layer
    (status, hider, visible, (render colour, None, None))). `rooms`: with the room table and the floor no picture
    shows (leftout.py). `keep`, a dict, gets all of it, for a `build` of the same trim."""
    from .texture import context
    frame = bundle.frame()
    sc = sc or scene(bundle, client)
    trim = trim or read_trim(bundle)
    sp = sp or floor_spans(bundle, trim, sc)
    own = ctx is None
    ctx = ctx or context()
    summs, per, left = [], {}, None
    try:
        h_all = bare_heights(sc, sp, frame, ctx) if trim['trims'] else None
        seen = np.zeros(len(sp['u']), bool)
        for lay in trim['trims']:
            s, st, hd, vis, (rgb, h, _) = coverage(sc, lay, sp, frame, ctx, h_all=h_all)
            summs.append(s)
            if rooms:
                seen |= LO.shown(h, sp, TOL)
            per[lay['name']] = (st, hd, vis, (rgb, None, None))      # build draws the colour; the rest is 134 MB
        if rooms and trim['trims']:
            try:
                left = LO.report(sp, seen, frame['s'], h_all, TOL)
            except Exception:                         # a report: a fault in it stops no surveyor
                log.warning('no list of the floor no picture shows', exc_info=True)
    finally:
        if own:
            ctx.release()
    text, report = cover_report(bundle, sc, sp, per, trim, summs, rooms, left)
    if keep is not None:
        keep.update(trim=trim, sc=sc, sp=sp, text=text, report=report, per=per)
    return text, report, per


def cover_report(bundle, sc, sp, per, trim, summs, rooms=True, left=None):
    """cover_all's (text, report) from its per-layer runs and summaries. The rooms are walkable.geojson's; `left`:
    leftout.report's, which has no say in `passed`."""
    tot = overall(sp, [v[0] for v in per.values()])
    un = ~sp['reached']
    seen = np.any([v[2] for v in per.values()], axis=0) if per else np.zeros(len(un), bool)
    tot['unreached_floor_visible_share'] = round(float((seen & un).sum() / max(un.sum(), 1)), 4)
    report = {'layers': summs, 'overall': tot, 'tol_yalm': TOL, 'goal': GOAL,
              'passed': all(s['visible_share'] >= GOAL for s in summs) and tot['visible_share'] >= GOAL}
    if rooms and bundle.exists('geometry', 'walkable.geojson'):
        from .extract_tools import room_report
        report['rooms'] = room_report(bundle, sc, sp, per, trim)
    report['notfloor'] = NF.rows(sp)
    report['notfloor_u2'] = round(sp.get('notfloor_reached', 0) * sp['cell_u2'], 1)
    if left:
        report['left_out'] = left
    # the floor no picture shows comes first, not under the hiders and rooms: a pass does not speak for it
    text = (LO.text(left) + '\n\n' if left else '') + summary_text(summs, tot, report.get('rooms')) + \
        NF.text(report['notfloor']) + f'\npassed (each layer and all floor at least {GOAL}): {report["passed"]}'
    return text, report


# ---- build ---------------------------------------------------------------------------------------------------------

def build(bundle, client=None, measured=None):
    """Replays trim.json: texture and height map per layer in the map's cache folder (Bundle.extract),
    coverage in the sidecars, overlays and cover.json in the run's extract/. `measured`: what cover_all kept a moment
    ago (agent-out's check), used as it is when it is of this very trim and the data's floor did not change since."""
    from .texture import BACKGROUND, Drawing, context
    t0 = time.time()
    MADE.forget(bundle, 'extract')
    frame = bundle.frame()
    trim = read_trim(bundle)
    if not trim['trims']:
        raise SystemExit(f'{os.path.join(bundle.zone, TRIM)} has no trims')
    redone = NF.refresh(bundle, trim, client)          # the data's floor without what is not floor, before anything reads it
    if not measured or measured['trim'] != trim:
        measured = None
    sc = measured['sc'] if measured else scene(bundle, client)
    sp = measured['sp'] if measured else floor_spans(bundle, trim, sc)
    notfloor = NF.sidecar(bundle, sp)
    gr = grids(frame['s'])
    folder = bundle.extract
    os.makedirs(folder, exist_ok=True)
    ctx = context()
    tops = {}
    from .extract_tools import resolve_names
    named = {lay['name']: lay for lay in resolve_names(trim, sc)['trims']}
    try:
        text, report, per = [measured[k] for k in ('text', 'report', 'per')] if measured else \
            cover_all(bundle, sc=sc, sp=sp, ctx=ctx)
        if measured and redone:     # the spans and renders do not read walkable.geojson; only the rooms do
            text, report = cover_report(bundle, sc, sp, per, trim, report['layers'], left=report.get('left_out'))
        by_name = {s['layer']: s for s in report['layers']}
        with imgio.Encoders() as encoders:                       # one layer's maps encode while the next is drawn
            finish = []
            for lay in trim['trims']:
                name = lay['name']
                placed, meta = trimmed(sc, lay)
                cut = cut_raster(lay, sp, frame)
                cov = {k: v for k, v in by_name[name].items() if k.endswith('_share') or k == 'target_u2'}
                src = {'tiers': frame['tiers'], 'tool': 'tools/mapgen extract', 'trim': TRIM}
                g = gr['texture']

                drawing = Drawing(placed, sc.lookup, frame, ctx, meta=meta)      # once for all the tiles

                def part(x, y, w, h, cut=cut, g=g, drawing=drawing):
                    v = (512 * x / g, 512 * y / g, 512 * w / g)
                    if drawing.empty(v, w):
                        return None
                    rgb, covered = drawing.picture(w, v, window_cut(cut, v))
                    return rgb if covered.any() else None

                finish.append(imgio.start_parts(folder, f'texturemap.{name}', (g, g), 3, part, {
                    'frame': '../frame.json', 'grid': g, 'px_per_yalm': round(frame['s'] * g / 512, 4), 'level': None,
                    'layer': name, 'coverage': cov, 'source': src}, encoders, BACKGROUND, imgio.TEXTURE, imgio.SMALL))
                gd = gr['height']
                h = drawing.heights(gd, cut=window_cut(cut, (0.0, 0.0, 512.0)))
                drawing.release()
                tops[name] = h
                floor, rng = height_range(lay, sp)
                ok = np.isfinite(h)
                n = max(int(ok.sum()), 1)
                imgio.write_height(folder, f'heightmap.{name}', h, {
                    'frame': '../frame.json', 'grid': gd, 'px_per_yalm': round(frame['s'] * gd / 512, 4), 'level': None,
                    'layer': name, 'coverage': cov, 'source': src, 'scenery': scenery(named[name]),
                    **({'notfloor': notfloor} if notfloor else {}),
                    'range': {'floor': list(floor), 'pad_below': PAD_BELOW, 'pad_above': PAD_ABOVE,
                              'yalm_per_step': round((rng[1] - rng[0]) / 255, 4),
                              'clamped_below_share': round(float((h[ok] < rng[0]).sum() / n), 4),
                              'clamped_above_share': round(float((h[ok] > rng[1]).sum() / n), 4)}}, rng)
                st, hd, vis, (rgb, _, _) = per[name]
                img = cover_picture(rgb, (0.0, 0.0, 512.0), sp, st, hd, sc, vis)
                img.resize((2048, 2048), Image.LANCZOS).save(bundle.path(OUT_DIR, f'{name}.cover.png'))
                Image.fromarray(depth_picture(h, *rng)[0]).save(bundle.path(OUT_DIR, f'{name}.height.png'))
            for f in finish:
                f()
    finally:
        ctx.release()
    report['water_share'] = write_water(bundle, tops)
    keep = {f'{kind}.{lay["name"]}' for lay in trim['trims'] for kind in ('texturemap', 'heightmap')} | {WATER}
    for p in glob.glob(os.path.join(glob.escape(folder), '*.json')):
        if os.path.basename(p)[:-5] not in keep:
            imgio.remove_image(folder, os.path.basename(p)[:-5])
    report['floor'] = len(write_floor(bundle, sp, per, trim))
    from .geolines import settings as TS
    report['walls'] = write_walls(bundle, sc, sp, trim)
    bundle.write_json(report, OUT_DIR, 'cover.json')
    with open(bundle.path(OUT_DIR, 'cover.md'), 'w', encoding='utf-8') as fh:
        fh.write(text + '\n')
    MADE.record(bundle, 'extract')
    tracing = TS.trim_changes(trim)
    bundle.log('extract', t0, layers=len(trim['trims']), visible=report['overall']['visible_share'],
               passed=report['passed'], **({'tracing': json.dumps(tracing)} if tracing else {}),
               **({'walkable': 'redone'} if redone else {}))
    return text, report


# ---- review sheet --------------------------------------------------------------------------------------------------

# The fixed cut that `texture` uses (SPEC 7), as layers: before the agent's trim.
BEFORE = [{'name': 'L0', 'target': [{'source': 'main', 'level': 0}, {'source': 'sub'}], 'ops': [{'op': 'cut', 'above': 3.0}]},
          {'name': 'L1', 'target': [{'source': 'main', 'level': 1}], 'ops': [{'op': 'cut', 'above': 3.0}]}]


def captioned(img, text, h=26):
    out = Image.new('RGB', (img.width, img.height + h), (255, 255, 255))
    out.paste(img, (0, h))
    ImageDraw.Draw(out).text((6, h / 2), text, fill=(0, 0, 0), font=font(15), anchor='lm')
    return out


def row(imgs, gap=8):
    w = sum(i.width for i in imgs) + gap * (len(imgs) - 1)
    out = Image.new('RGB', (w, max(i.height for i in imgs)), (255, 255, 255))
    x = 0
    for i in imgs:
        out.paste(i, (x, 0))
        x += i.width + gap
    return out


def stack(rows, gap=12):
    out = Image.new('RGB', (max(r.width for r in rows), sum(r.height for r in rows) + gap * (len(rows) - 1)),
                    (255, 255, 255))
    y = 0
    for r in rows:
        out.paste(r, (0, y))
        y += r.height + gap
    return out


def sheet(bundle, client=None, px=560):
    """Review images in the run's review/extract/: per layer the texture map, height map and coverage; per
    review spot (the `review` remarks, SPEC 18) texture and coverage before (BEFORE) and after (trim.json).
    The layers drawn for a spot are those with target floor in it. Returns the paths."""
    from .notes import review_spots
    from .texture import context
    frame = bundle.frame()
    trim = read_trim(bundle)
    sc, sp = scene(bundle, client), floor_spans(bundle, trim)
    folder = bundle.extract
    paths = []
    ctx = context()
    try:
        cov, h_all = {}, bare_heights(sc, sp, frame, ctx)
        for tag, layers in (('before', BEFORE), ('after', trim['trims'])):
            for lay in layers:
                summ, st, hd, vis, _ = coverage(sc, lay, sp, frame, ctx, h_all=h_all)
                cov[tag, lay['name']] = (lay, summ, st, hd, vis)
        for lay in trim['trims']:
            name = lay['name']
            _, summ, st, hd, vis = cov['after', name]
            tex = imgio.reduced(folder, f'texturemap.{name}', 4096).resize((1400, 1400), Image.LANCZOS)
            h, side = imgio.read_height(folder, f'heightmap.{name}')
            dp, lo, hi = depth_picture(h, side['height']['min'], side['height']['max'])
            hm = Image.fromarray(dp).resize((1400, 1400), Image.LANCZOS)
            cv = Image.open(bundle.path(OUT_DIR, f'{name}.cover.png')).convert('RGB').resize((1400, 1400), Image.LANCZOS)
            img = row([captioned(tex, f'{name}: texture map'),
                       captioned(hm, f'{name}: height map, {lo:.1f} (dark) to {hi:.1f} (pale) yalm'),
                       captioned(cv, f'{name}: target floor visible {summ["visible_share"]:.1%} (green), hidden '
                                     f'{summ["hidden_share"]:.1%} (red), empty {summ["empty_share"]:.1%} (orange)')])
            p = bundle.path('review', OUT_DIR, f'layer-{name}.png')
            img.save(p)
            paths.append(p)
        for spot in review_spots(bundle):
            v = parse_view(spot['box'])
            rows = []
            for tag in ('before', 'after'):
                tiles = []
                for (t, name), (lay, summ, st, hd, vis) in cov.items():
                    if t != tag:
                        continue
                    m = (st != '') & in_box(sp['u'], sp['v'], spot['box'])
                    if not m.any():
                        continue
                    rgb, h, _ = render_layer(sc, lay, sp, frame, px, v, ctx)
                    share = f', {(st[m] == "visible").mean():.0%} of its floor here visible'
                    tiles.append(captioned(ruled(Image.fromarray(rgb), v), f'{tag} {name}: texture'))
                    lo, hi = height_range(lay, sp)[1]
                    tiles.append(captioned(ruled(Image.fromarray(depth_picture(h, lo, hi)[0]), v),
                                           f'{tag} {name}: height {lo:g} to {hi:g}'))
                    tiles.append(captioned(ruled(cover_picture(rgb, v, sp, st, hd, sc, vis), v),
                                           f'{tag} {name}: cover{share}'))
                rows.append(row(tiles))
            img = captioned(stack(rows), f'{spot["name"]}: {spot["why"]}. Top: before (fixed cut, floor + 3 yalm); '
                                         'bottom: after (trim.json)', h=34)
            p = bundle.path('review', OUT_DIR, f'spot-{spot["name"]}.png')
            img.save(p)
            paths.append(p)
    finally:
        ctx.release()
    return paths


# ---- command line --------------------------------------------------------------------------------------------------

def views_folder(bundle):
    """The surveyor's views/ when it has a sandbox, else None (the run's extract/views/)."""
    from .sandbox import folder_of
    box = folder_of(bundle, 'surveyor')
    return os.path.join(box, 'views') if os.path.isdir(box) else None


def trim_arg(bundle, which):
    """--trim-file: out (the surveyor's out/trim.json), zones, or a path; None: the working trim."""
    from .sandbox import folder_of
    if which is None:
        return working_trim(bundle)
    if which == 'out':
        p = os.path.join(folder_of(bundle, 'surveyor'), 'out', TRIM)
        if not os.path.exists(p):
            raise SystemExit(f'no {p}')
        return p
    if which == 'zones':
        which = os.path.join(bundle.zone, TRIM)
    if not os.path.isfile(which):                 # without a trim every floor would count as in no layer: 0% visible
        raise SystemExit(f'--trim-file: no file {which}' + ('' if os.path.isabs(which) else
                         f' in {os.getcwd()}: give the full path, or `out` for the surveyor\'s out/{TRIM}'))
    return which


ACTIONS = ['view', 'meshes', 'cover', 'floor', 'water', 'walls', 'build', 'sheet', 'probe', 'rooms', 'floors',
           'hidden', 'bare', 'trim']


def parse(argv):
    """The command line. `walls --diff` takes exactly two files; elsewhere --diff takes at most one value, and since
    the map is always needed, a lone value after it is the map: `cover --diff 230` is `cover 230 --diff prev`."""
    walls = argv[:1] == ['walls']
    p = argparse.ArgumentParser(prog='python -m tools.mapgen extract', description=__doc__.split('\n\n')[0],
                                epilog='The surveyor\'s helpers (probe, rooms, floors, hidden, bare, meshes --name, '
                                'view --kind compare|gamemap, walls --preview|--diff, cover --diff, trim): '
                                'tools/mapgen/extract_tools.py. `extract trim -h` for trim edits.')
    p.add_argument('action', choices=ACTIONS)
    p.add_argument('map', nargs='?', help='the map key (walls --diff needs none)')
    p.add_argument('--trim', metavar='NAME', help='a trim of trim.json, or none for the untrimmed scene (view, meshes)')
    p.add_argument('--kind', default='tex', choices=['tex', 'depth', 'cover', 'compare', 'gamemap'],
                   help='view: texture, height, coverage, the game map, or game map | untrimmed | trimmed')
    p.add_argument('--box', type=float, nargs=4, metavar=('U0', 'V0', 'U1', 'V1'), help='map units (default: whole map)')
    p.add_argument('--at', type=float, nargs='+', metavar='U V', help='meshes, probe: this point; probe takes many '
                   '(U V U V ...): a line for each, and the whole text of all in a file')
    p.add_argument('--r', type=float, default=1.0, help='probe: floor spans within this many map units')
    p.add_argument('--px', type=int, default=VIEW_PX, help='view: picture size in pixels')
    p.add_argument('--of', metavar='MAP|zone', help='view (not compare and gamemap), meshes: the geometry of another map of '
                   'the zone, by its number, or of the whole zone (default: this map\'s own)')
    p.add_argument('--trim-file', help='the trim.json to read: out (the surveyor\'s out/trim.json), zones, or a path '
                   '(default: out/trim.json when there is one, else zones\')')
    p.add_argument('--json', action='store_true', help='cover, rooms: the report as JSON')
    p.add_argument('--diff', **({'nargs': 2, 'metavar': ('OLD', 'NEW')} if walls else
                                {'nargs': '?', 'const': 'prev', 'metavar': 'N|prev'}),
                   help='cover: compare with cover run N or the previous one (default prev); '
                   'walls: compare two walls.svg files OLD NEW (lines kept, moved, removed and added, and the line '
                   'quality of each)')
    p.add_argument('--history', action='store_true', help='cover: list the kept cover runs')
    p.add_argument('--no-history', action='store_true', help='cover: do not keep this run in the history')
    p.add_argument('--preview', action='store_true', help='walls: trace into views/ (not the cache) with a PNG')
    p.add_argument('--try', dest='tries', action='append', metavar='NAME=VALUE', help='walls --preview: a tracing '
                   'setting to try without saving it, as waist_yalm=0.6 (again for more); prints what it changed '
                   'against the defaults. The settings: mg trim -h')
    p.add_argument('--small', action='store_true', help='rooms: also list walkable pieces above level 0 under '
                   '20 yalm² (carts, crates, canopy tops: notfloor candidates), with an op to paste')
    p.add_argument('--flagged', action='store_true', help='rooms: only the rooms under 95%%')
    p.add_argument('--level', type=int, help='floors: only this level')
    p.add_argument('--min-area', type=float, default=2.0, help='hidden: smallest cluster, map units²')
    p.add_argument('--as-selectors', action='store_true', help='hidden: JSON selectors and drops to paste')
    p.add_argument('--name', help='meshes: a regex on the mesh name')
    p.add_argument('--ids', action='store_true', help='meshes --name: print only a JSON list of ids')
    XI.add_filters(p, 'view, kinds tex, cover, compare and gamemap: ')
    a = p.parse_args(argv)
    try:
        a.filt = XI.filter_of(a)
    except XI.Wrong as e:
        p.error(str(e))
    if a.action != 'view' and any(getattr(a, k) is not None for k in ('filter', *XI.FILTERS)):
        p.error('--filter and its single values are for `extract view`')
    if a.of and (a.action not in ('view', 'meshes') or a.kind in ('compare', 'gamemap')):
        p.error('--of is for `extract view` (--kind tex, depth or cover) and `extract meshes`')
    if a.diff is not None and not walls:
        if not a.map and a.diff != 'prev':
            a.map, a.diff = a.diff, 'prev'
        if a.diff != 'prev' and not a.diff.isdigit():
            p.error(f'--diff takes a cover run number or prev, not {a.diff!r}')
    if a.at and (len(a.at) % 2 or (len(a.at) > 2 and a.action != 'probe')):
        p.error('--at takes U V' + (' pairs' if a.action == 'probe' else ''))
    if not a.map and not (walls and a.diff):
        p.error('the map key is required')
    return a


def main(argv=None):
    import sys
    argv = sys.argv[1:] if argv is None else list(argv)
    if argv[:1] == ['trim']:
        from .extract_tools import trim_main
        return trim_main(argv[1:])
    a = parse(argv)
    if a.json or a.action not in LISTS or getattr(a, 'ids', False) or getattr(a, 'as_selectors', False):
        return _run(a)
    from .agent import ximap
    return ximap.short_output(lambda: _run(a), f'extract-{a.action}', ' '.join(['mg extract', *map(str, argv)]))


# shortened when a role reads them (ximap.shorten); not cover, whose verdict comes last
LISTS = ('meshes', 'probe', 'rooms', 'floors', 'hidden')


def _run(a):
    logging.basicConfig(level=logging.WARNING, format='%(message)s')
    from . import extract_tools as XT
    if a.action == 'walls' and a.diff:
        from .geolines import measure
        print(XT.walls_diff(*a.diff)[0])
        for name, path in zip(('old', 'new'), a.diff):
            print(f'line quality, {name} (geolines.measure):\n' + measure.text(measure.svg_quality(path)))
        return 0
    from .geolines import settings as TS
    tries = TS.parse(a.tries)
    b = Bundle(zonefile.told(a.map))
    work = trim_arg(b, a.trim_file) if a.action in ('view', 'meshes', 'cover', 'probe', 'rooms', 'hidden', 'bare') or \
        (a.action == 'walls' and a.preview) else None
    if work and not a.json:
        print(f'trim: {slashes(work)}')
    if a.action == 'view':
        views = views_folder(b)
        filt = None if a.kind == 'depth' else a.filt
        if a.kind in ('compare', 'gamemap'):
            path, text = XT.compare_view(b, a.trim, a.kind, a.box, min(a.px, 800), trim_path=work, views=views,
                                         filt=filt)
        else:
            path, text = view(b, a.trim, a.kind, a.box, a.px, trim_path=work, views=views, filt=filt, of=a.of)
        print(path)
        if text:
            print(text)
        if a.filt and not filt:
            print('no filter on the height picture: its colours are heights')
        if filt:
            box = a.box or [0.0, 0.0, 512.0, 512.0]
            if a.kind not in ('compare', 'gamemap'):
                u, v, side = parse_view(a.box)
                box = [u, v, u + side, v + side]
            layer = '' if a.kind == 'gamemap' else f':{a.trim or "none"}'
            XI.log_use_of(b, 'extract view', filt, types=[a.kind + layer], box=[round(4 * x) for x in box],
                          zoom=round((min(a.px, 800) if a.kind in ('compare', 'gamemap') else a.px)
                                     / max(box[2] - box[0], box[3] - box[1]) / 4, 2))
    elif a.action == 'meshes':
        if a.name:
            rows = XT.mesh_ids(scene(b, of=a.of), a.name, a.box)
            if a.ids:
                print(json.dumps([r[0] for r in rows]))
            else:
                print('id | mesh | tris | mesh box u0 v0 u1 v1')
                print('\n'.join(f'{r[0]} | {r[1]} | {r[2]} | {r[3]}' for r in rows) or 'no mesh matches')
        else:
            print(meshes(b, a.trim, a.box, a.at, trim_path=work, of=a.of))
            box = a.box or ([a.at[0] - 0.5, a.at[1] - 0.5, a.at[0] + 0.5, a.at[1] + 0.5] if a.at else None)
            if box:
                miss = XT.overlap_only(scene(b, of=a.of), box)
                if miss:
                    print(f'also over the box by footprint, centred outside it (an op needs "overlap": true or a '
                          f'bigger box for these): {", ".join(miss)}')
    elif a.action == 'cover':
        folder = XT.history_dir(b)
        if a.history:
            print(XT.history_text(folder))
            return 0
        trim = read_trim(b, work)
        text, report, _ = cover_all(b, trim=trim)
        n = None if a.no_history else XT.save_history(folder, trim, report, work)
        old = XT.load_history(folder, a.diff, n) if a.diff else None
        if a.json:
            print(json.dumps({**report, 'diff': XT.cover_changes(report, old[1], old[0])} if old else report, indent=1))
            return 0
        print(text)
        if n is not None:
            kept = os.path.join(folder, f'{n:03d}', 'cover.txt')     # 230's surveyor ran it twice to cut its text
            with open(kept, 'w', encoding='utf-8') as fh:
                fh.write(text + '\n')
            print(f'cover run {n} kept in {folder} (`--diff` compares, `mg trim <map> restore {n}` brings it back); '
                  f'this text is in {slashes(kept)}: read or grep it there rather than run cover again')
        if old:
            print(XT.cover_diff(report, old[1], old[0]))
    elif a.action == 'probe':
        if not (a.trim and a.at):
            raise SystemExit('probe needs --trim and --at U V')
        if len(a.at) == 2:
            print(XT.probe(b, a.trim, a.at[0], a.at[1], a.r, trim_path=work))
            return 0
        rows, texts = XT.probes(b, a.trim, list(zip(a.at[::2], a.at[1::2])), a.r, trim_path=work)
        path = os.path.join(os.path.dirname(XT.history_dir(b)), 'probe.txt')      # scratch/ in the surveyor's sandbox
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write('\n\n'.join(texts) + '\n')
        print('\n'.join(rows) + f'\nevery surface over each point: {path}')
    elif a.action == 'rooms':
        trim = read_trim(b, work)
        sc = scene(b)
        sp = floor_spans(b, trim, sc)
        _, _, per = cover_all(b, sc=sc, sp=sp, trim=trim, rooms=False)
        rooms = XT.room_report(b, sc, sp, per, trim, ceilings=True)
        small = NF.candidates(b, sp, XT.small_pieces(b), sc) if a.small else None
        if a.json:
            print(json.dumps({'rooms': rooms, 'small': small} if a.small else rooms, indent=1))
        else:
            print(XT.rooms_text(rooms, a.trim, a.flagged))
        if a.small and not a.json:
            print(f'\nwalkable pieces above level 0 under {XT.SMALL_YALM2:g} yalm² (notfloor candidates: carts, crates, '
                  'canopy tops)')
            print(NF.candidates_text(small))
    elif a.action == 'floors':
        print(XT.floors_text(b, a.level, a.box))
    elif a.action == 'hidden':
        from .texture import context
        if not a.trim:
            raise SystemExit('hidden needs --trim')
        trim = read_trim(b, work)
        sc, frame = scene(b), b.frame()
        sp = floor_spans(b, trim)
        ctx = context()
        try:
            _, st, hd, _, (_, h, _) = coverage(sc, layer_named(trim, a.trim), sp, frame, ctx)
        finally:
            ctx.release()
        print(XT.hidden_text(a.trim, XT.hidden_blobs(sc, sp, st, hd, h, a.min_area), a.as_selectors))
    elif a.action == 'bare':
        from .texture import context
        trim = read_trim(b, work)
        sc, sp = scene(b), floor_spans(b, trim)
        ctx = context()
        try:
            pieces = XT.bare_pieces(sc, sp, b.frame(), ctx)
        finally:
            ctx.release()
        print('reached floor with no visual mesh over it, even untrimmed (no trim shows it; cover leaves it out):')
        print('n | bake | box u0 v0 u1 v1 | floor h | m.u.² | beside | suggested op')
        print('\n'.join(f'{x["n"]} | {x["source"]} | {x["box"]} | {x["h"][0]} to {x["h"][1]} | {x["area_u2"]} | '
                        f'{", ".join(x["beside"]) or "-"} | {json.dumps(x["suggest"])}' for x in pieces) or 'none')
    elif a.action == 'floor':
        trim = read_trim(b)
        sp = floor_spans(b, trim)
        _, _, per = cover_all(b, sp=sp, trim=trim)
        feats = write_floor(b, sp, per, trim)
        print(f'{os.path.join(b.extract, FLOOR)}: {len(feats)} pieces of floor nobody reaches')
        for f in feats:
            pr = f['properties']
            print(f'  {f["id"]} L{pr["level"]} {pr.get("sub_area", "")} {pr["area_yalm2"]} yalm² h {pr["h"]} '
                  f'{[round(t) for t in f["geometry"].bounds]}: {pr["reason"]}')
    elif a.action == 'water':
        from .texture import context
        trim = read_trim(b)
        ctx = context()
        try:
            share = write_water(b, layer_tops(b, scene(b), floor_spans(b, trim), trim, ctx))
        finally:
            ctx.release()
        print(f'{os.path.join(b.extract, WATER)}.webp: water {share:.2%} of the map' if share else
              f'{b.map}: no water shows from above')
    elif a.action == 'walls':
        if a.preview:
            text, svg_path, pngs = XT.walls_preview(b, read_trim(b, work), a.trim, a.box, views_folder(b), tries=tries)
            print(text)
            print('\n'.join([svg_path] + pngs))
            return 0
        if a.trim_file or a.trim or a.box or tries:
            raise SystemExit('walls with --trim, --trim-file, --box or --try traces a preview: add --preview (the cache\'s '
                             'walls.svg comes from zones\' trim only)')
        trim = read_trim(b)
        for name, st in write_walls(b, scene(b), floor_spans(b, trim), trim).items():
            print(f'{name}: {st["lines"]} lines, {st["length_px"]:.0f} px, {st["clean_rounds"]} clean-up rounds, '
                  f'check {st["check"]}')
        print(os.path.join(b.extract, WALLS))
    elif a.action == 'sheet':
        print('\n'.join(sheet(b)))
    else:
        print(build(b)[0])
    return 0
