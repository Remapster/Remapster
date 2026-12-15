"""The `compose` stage (SPEC.md 10, 11): the agent's drawing.svg, the height maps and the labels into map.svg.

`python -m tools.mapgen compose <map>` reads zones/<zone>/map<N>/drawing.svg (the cartographer's), decor.svg and
labels.json (the decorator's, SPEC 19) and writes map.svg and map.png beside them. decor.svg's `landmarks` and
`decorations` go to buildings.gen.landmarks and decorations.gen.decor, above the drawing's. It writes the layer contract (every layer of the tokens with its `.gen` groups and, for owner
`both`, an `.art` sublayer), moves the drawing's groups into it (table below), then adds:

- the height shading of SPEC 10 in `shading.gen`: flat tone regions between the drawn walls in towns and dungeons
  (ramps on the stair regions, isobands where a region spans more than one band), 12-band isobands in fields, a drop
  shadow on steep falls with no drawn wall and on natural edges in fields, and the hillshade in fields;
- the token wobble on natural `rm-m-wall` lines in fields;
- the grid, and the labels with leaders and line breaks: the exit ornaments of metadata/ornaments/<map>.json plus the
  agent's labels, which are written into its `generated` section with the rule `mapgen.agent`.

Then, from the previous map.svg: every `.art` subtree, unknown top-level layers, `<defs>` children not named `rm-*`
and Inkscape's namedview are copied through, and the hide hook (`hidden` in metadata/mapgen/<map>.json) sets
display="none" on the generated elements it lists.

`--preview` reads a role's sandbox instead (the cartographer's agent-in/out/drawing.svg; the decorator's
decor-in/drawing.svg with decor-in/out/decor.svg and labels.json), skips the copy-through and the hide hook, and
writes only <sandbox>/preview/map.png: nothing in zones/ or metadata/.
"""
import base64
import copy
import functools
import importlib.util
import io
import json
import math
import os
import subprocess
import sys
import tempfile
import time
from xml.sax.saxutils import escape, quoteattr

import numpy as np
import shapely
from lxml import etree
from PIL import Image, ImageDraw
from scipy import ndimage
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import nearest_points

from . import draw as D
from . import heights as H
from . import imgio
from .bundle import file_hash, polygons
from .params import load_settings

TOKENS = 'docs/style/tokens.json'
TOKENS_CSS = 'docs/style/tokens.css'
VALIDATE = 'docs/ornaments/validate.py'
NS = {'svg': 'http://www.w3.org/2000/svg', 'inkscape': 'http://www.inkscape.org/namespaces/inkscape',
      'sodipodi': 'http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd', 'rm': 'urn:remapster',
      'xlink': 'http://www.w3.org/1999/xlink'}
INK = '{%s}' % NS['inkscape']
SVG = '{%s}' % NS['svg']

# Fixed .gen groups per layer. Level-numbered groups are added per drawn level.
GEN_GROUPS = {
    'paper': ['fill'],
    'terrain': ['walkable-L{level}', 'context'],
    'shading': ['tone', 'drop', 'hillshade'],
    'water': ['fill', 'edge'],
    'walls': ['L{level}', 'hidden', 'interiors'],
    'steps': ['stairs'],
    'buildings': ['blocks', 'doors', 'landmarks'],
    'decorations': ['stencils', 'decor'],
    'grid': [],
    'labels': [],
    'ornaments': [],
}
# drawing.svg group -> map.svg group (SPEC 11); `walls` goes to walls.gen.L<k> by the floor it bounds, and water
# outlines (stroke-only classes) to water.gen.edge
GROUP_MAP = {'context': 'terrain.gen.context', 'water': 'water.gen.fill', 'interiors': 'walls.gen.interiors',
             'buildings': 'buildings.gen.blocks', 'walls-hidden': 'walls.gen.hidden', 'doors': 'buildings.gen.doors',
             'stairs': 'steps.gen.stairs', 'decorations': 'decorations.gen.stencils'}
# decor.svg group (the decorator's, SPEC 19) -> map.svg group, above the cartographer's
DECOR_MAP = {'landmarks': 'buildings.gen.landmarks', 'decorations': 'decorations.gen.decor'}
CLOSE_GAP = 2.0           # yalm: wall ends this close to another wall or the floor edge are joined for the tone
WALL_STRIP = 0.25         # yalm: walls buffered by this split the tone regions
FALL_SLOPE = 0.5          # yalm per yalm, over FALL_RUN yalm: a steep fall
FALL_RUN = 2.0
NEAR_WALL = 1.0           # yalm: falls this close to a drawn wall are the wall's (no shadow)
STAIR_CLEAR = 1.0         # yalm around stair regions with no shadow
SIDE_PROBE = 1.5          # yalm each side of a natural edge where the heights are read
MIN_DROP = 0.5            # yalm: smaller height differences across an edge cast no shadow
FIELD_SIMPLIFY = 0.5      # yalm
HIDDEN_DASH = {'stroke-dasharray': '1 1.5', 'stroke-opacity': '0.8'}   # square caps add 0.75 to each dash


def load_tokens(repo='.'):
    with open(os.path.join(repo, TOKENS)) as fh:
        return json.load(fh)


def layer_ids(repo='.'):
    return [(l['id'], l['owner']) for l in load_tokens(repo)['layers']]


def gen_ids(levels, repo='.'):
    """Every layer, `.gen`, `.art` and fixed group id of the contract for these levels."""
    out = []
    for lid, owner in layer_ids(repo):
        out += [lid, f'{lid}.gen'] + ([f'{lid}.art'] if owner == 'both' else [])
        for g in GEN_GROUPS[lid]:
            out += [f'{lid}.gen.{g.format(level=l)}' for l in levels] if '{level}' in g else [f'{lid}.gen.{g}']
    return out


def merge_patch(target, patch):
    """RFC 7386, as docs/ornaments/validate.py."""
    if not isinstance(patch, dict):
        return copy.deepcopy(patch)
    out = copy.deepcopy(target) if isinstance(target, dict) else {}
    for k, v in patch.items():
        if v is None:
            out.pop(k, None)
        else:
            out[k] = merge_patch(out.get(k), v)
    return out


# ---- labels ---------------------------------------------------------------------------------------------------------

LOCAL_KEYS = ('note', 'room')     # labels.json keys for the checks (its source, the room it names), not the ornament's


def agent_ornament(lab):
    """An entry of labels.json as the ornament compose writes into `generated` (SPEC 9.2, 19): no `note` or `room`, a
    generated source with the rule mapgen.agent."""
    o = {k: copy.deepcopy(v) for k, v in lab.items() if k not in LOCAL_KEYS}
    o['id'] = lab['id'] if ':' in lab['id'] else f'agent:{lab["id"]}'
    o['source'] = {'kind': 'generated', 'rule': 'mapgen.agent', 'key': lab['id'], 'confidence': 'medium'}
    return o


@functools.lru_cache(maxsize=None)
def ornament_validator(path):
    spec = importlib.util.spec_from_file_location('ornament_validate', path)
    mod = importlib.util.module_from_spec(spec)
    keep, sys.dont_write_bytecode = sys.dont_write_bytecode, True      # docs/ornaments/__pycache__ is committed
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = keep
    return mod.sub_validator('ornament')


def zone_namer(repo='.'):
    from tools.gatherers.cli import zone_name
    cache = {}

    def name(z):
        if z is None:
            return ''
        if z not in cache:
            cache[z] = zone_name(repo, z)
        return cache[z]
    return name


def read_labels(path):
    if not os.path.exists(path):
        return []
    with open(path) as fh:
        doc = json.load(fh)
    return doc.get('labels', []) if isinstance(doc, dict) else doc


def ornaments(bundle, labels, repo='.', write=False):
    """The ornament document with the agent's labels in `generated` (replacing earlier mapgen.agent entries).
    With `write`, saved as the features stage saves it (bundle copy, and the committed file for maps with one)."""
    from . import features
    committed = os.path.join(repo, features.ORNAMENTS_DIR, f'{bundle.map}.json')
    if os.path.exists(committed):
        with open(committed) as fh:
            doc = json.load(fh)
    elif bundle.exists('ornaments.json'):
        doc = bundle.read_json('ornaments.json')
    else:
        doc = {'generator': {}, 'generated': [], 'manual': [], 'overrides': {}}
        if not labels:
            return None
        write = False                    # no ornament file to keep them in: drawn only
    gen = [o for o in doc['generated'] if o.get('source', {}).get('rule') != 'mapgen.agent']
    gen += [agent_ornament(lab) for lab in labels]
    if write:
        return features.save_ornaments(bundle, bundle.frame(), gen, doc.get('generator', {}).get('client'), repo)
    return {**doc, 'generated': gen}


def label_items(doc):
    merged = [merge_patch(o, doc.get('overrides', {}).get(o['id'], {})) for o in doc['generated']] + doc['manual']
    return [o for o in merged if not o.get('hidden') and o['type'] in D.TYPE_CLASS]


# ---- the drawing ----------------------------------------------------------------------------------------------------

class Drawing:
    """drawing.svg: the root, the floor per level and, per top-level group, its child elements."""

    def __init__(self, path, repo='.'):
        from . import drawcheck as DC
        d = DC.read_drawing(path, repo)
        if d.errors:
            raise SystemExit(f'{path}: not a valid drawing (run drawcheck):\n  '
                             + '\n  '.join(m for _, m, _ in d.errors[:20]))
        self.floors = {k: shapely.make_valid(g) for k, g in d.floors.items()}
        self.levels = sorted(self.floors) or [0]
        self.root = etree.parse(path, etree.XMLParser(resolve_entities=False, no_network=True)).getroot()
        self.groups = {g.get('id'): [c for c in g if isinstance(c.tag, str)] for g in self.root
                       if isinstance(g.tag, str) and etree.QName(g).localname == 'g'}

    def lines(self, group):
        """(element, [LineString]) of a group's shapes."""
        from . import drawcheck as DC
        out = []
        for el in self.groups.get(group, []):
            for sub in el.iter():
                if isinstance(sub.tag, str) and etree.QName(sub).localname in DC.SHAPES:
                    out.append((sub, DC.lines_of(DC.element_rings(sub))))
        return out

    def stencils(self):
        names = set()
        for el in self.root.iter(f'{SVG}use'):
            href = el.get('href') or el.get('{%s}href' % NS['xlink']) or ''
            if href.startswith('#rm-'):
                names.add(href[4:])
        return names


def wall_level(lines, floors, Y=1.0):
    """The level whose drawn floor the wall bounds: among the levels whose floor (grown by half a yalm) holds most of
    the wall, the one whose edge is nearest; the lowest level when none holds it."""
    pts = [ln.interpolate(t, normalized=True) for ln in lines for t in (0.1, 0.3, 0.5, 0.7, 0.9)]
    if not pts or len(floors) < 2:
        return min(floors) if floors else 0
    holds = [k for k, g in floors.items() if np.mean([g.buffer(0.5 * Y).contains(p) for p in pts]) >= 0.6]
    if not holds:
        return min(floors)
    return min(holds, key=lambda k: (np.mean([floors[k].boundary.distance(p) for p in pts]), k))


def cls_of(el):
    return (el.get('class') or '').split()


# ---- rasters --------------------------------------------------------------------------------------------------------

def poly_mask(geom, size):
    """Boolean (size, size) mask of a polygon geometry in map units."""
    k = size / 512.0
    img = Image.new('1', (size, size), 0)
    dr = ImageDraw.Draw(img)
    for p in polygons(geom):
        dr.polygon([(x * k, y * k) for x, y in p.exterior.coords], fill=1)
        for r in p.interiors:
            dr.polygon([(x * k, y * k) for x, y in r.coords], fill=0)
    return np.array(img, bool)


def line_mask(lines, size, width_px=1):
    k = size / 512.0
    img = Image.new('1', (size, size), 0)
    dr = ImageDraw.Draw(img)
    for ln in lines:
        dr.line([(x * k, y * k) for x, y in ln.coords], fill=1, width=width_px)
    return np.array(img, bool)


def mask_polygons(mask, size):
    """The pixels of a mask as polygons in map units (row runs merged)."""
    k = 512.0 / size
    boxes = []
    for r in np.flatnonzero(mask.any(axis=1)):
        row = np.concatenate([[False], mask[r], [False]])
        edges = np.flatnonzero(row[1:] != row[:-1])
        boxes += [box(a * k, r * k, b * k, (r + 1) * k) for a, b in zip(edges[0::2], edges[1::2])]
    return shapely.union_all(boxes) if boxes else Polygon()


def png_uri(rgba):
    buf = io.BytesIO()
    Image.fromarray(rgba).save(buf, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()


def hex_rgb(c):
    c = c.lstrip('#')
    return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], float)


def colour_of(tokens, value):
    """A palette name or a #rrggbb."""
    return tokens['palette'][value]['value'] if value in tokens['palette'] else value


# ---- tone by height (SPEC 10.1) -------------------------------------------------------------------------------------

class Heights:
    """The height raster per drawn level, its grid, and the tone scale (5th to 95th percentile of all levels)."""

    def __init__(self, folder, levels, bands):
        self.h = {}
        for k in levels:
            try:
                self.h[k], side = imgio.read_height(folder, f'heightmap.L{k}')
            except FileNotFoundError:
                continue
        self.size = next(iter(self.h.values())).shape[0] if self.h else 512
        vals = np.concatenate([v[np.isfinite(v)] for v in self.h.values()]) if self.h else np.zeros(1)
        vals = vals if vals.size else np.zeros(1)
        self.lo, self.hi = (float(np.percentile(vals, 5)), float(np.percentile(vals, 95)))
        self.bands = bands

    def band(self, v):
        """Band 0 (lowest) .. bands-1. A flat map is all in the top band, which is left untinted."""
        if self.hi - self.lo < 1e-3:
            return np.full(np.shape(v), self.bands - 1, int) if np.ndim(v) else self.bands - 1
        t = (np.asarray(v, float) - self.lo) / (self.hi - self.lo)
        b = np.clip(np.floor(t * self.bands), 0, self.bands - 1).astype(int)
        return b if np.ndim(v) else int(b)

    def values(self, level, geom):
        h = self.h.get(level)
        if h is None or geom.is_empty:
            return np.zeros(0)
        m = poly_mask(geom, self.size) & np.isfinite(h)
        return h[m]

    def samples(self, level, geom):
        """(heights, (n, 2) map-unit centres) of the finite pixels inside geom."""
        h = self.h.get(level)
        if h is None or geom.is_empty:
            return np.zeros(0), np.zeros((0, 2))
        m = poly_mask(geom, self.size) & np.isfinite(h)
        r, c = np.nonzero(m)
        k = 512.0 / self.size
        return h[r, c], np.stack([(c + 0.5) * k, (r + 0.5) * k], axis=1)

    def at(self, level, x, y):
        h = self.h.get(level)
        if h is None:
            return float('nan')
        k = self.size / 512.0
        c, r = int(x * k), int(y * k)
        return float(h[r, c]) if 0 <= r < self.size and 0 <= c < self.size else float('nan')


def tone_colour(tokens, band, bands):
    sh = tokens['shading']['height']
    lo, hi = hex_rgb(colour_of(tokens, sh['low'])), hex_rgb(colour_of(tokens, sh['high']))
    t = band / (bands - 1) if bands > 1 else 1.0
    r, g, b = np.rint(lo + (hi - lo) * t).astype(int)
    return f'#{r:02x}{g:02x}{b:02x}'


def bridges(lines, edge, gap):
    """Short segments joining each wall end to the nearest other wall or the floor edge within `gap`."""
    out = []
    for i, ln in enumerate(lines):
        others = shapely.union_all([o for j, o in enumerate(lines) if j != i] + [edge])
        for end in (Point(ln.coords[0]), Point(ln.coords[-1])):
            if others.is_empty:
                continue
            near = nearest_points(end, others)[1]
            if 1e-6 < end.distance(near) < gap:
                out.append(LineString([end, near]))
    return out


def tone_regions(floor, walls, stairs, Y):
    """SPEC 10.1, towns: the drawn floor less the walls (gaps under CLOSE_GAP closed, buffered by WALL_STRIP) and
    the stair polygons; its connected parts."""
    edge = floor.boundary
    joins = bridges(walls, edge, CLOSE_GAP * Y) if walls else []
    barrier = shapely.union_all(walls + joins).buffer(WALL_STRIP * Y) if walls else Polygon()
    cut = floor.difference(barrier)
    if stairs:
        cut = cut.difference(shapely.union_all(stairs))
    return [p for p in polygons(cut) if p.area > 0.05 * Y * Y]


def isobands(heights, level, region, Y, simplify=0.0):
    """(band, polygon) inside `region` from the raster's bands."""
    h = heights.h.get(level)
    if h is None:
        return []
    m = poly_mask(region.buffer(Y), heights.size) & np.isfinite(h)
    bands = np.where(m, heights.band(np.nan_to_num(h)), -1)
    out = []
    for b in sorted(set(np.unique(bands)) - {-1}):
        g = mask_polygons(bands == b, heights.size)
        if simplify:
            g = g.simplify(simplify * Y)
        g = shapely.make_valid(g).intersection(region)
        if not g.is_empty and g.area > 0:
            out.append((int(b), g))
    return out


def stair_ramp(sid, poly, up, regions, heights, level, Y, tokens, bands):
    """A linear gradient across a stair polygon along `up`, between the tones of the two regions it joins, or from
    the raster at its two ends. Returns (defs, path)."""
    if up is None:
        rect = poly.minimum_rotated_rectangle
        c = list(rect.exterior.coords)
        a = max(((c[i], c[i + 1]) for i in range(4)), key=lambda s: math.dist(*s))
        up = math.degrees(math.atan2(a[1][1] - a[0][1], a[1][0] - a[0][0]))
    d = np.array([math.cos(math.radians(up)), math.sin(math.radians(up))])
    pts = np.asarray(poly.exterior.coords)
    proj = pts @ d
    c = np.asarray(poly.centroid.coords[0])
    p0, p1 = c + d * (proj.min() - c @ d), c + d * (proj.max() - c @ d)
    touch = [(b, g) for b, g in regions if g.distance(poly) < 0.3 * Y]
    if len(touch) == 2:
        touch.sort(key=lambda bg: np.asarray(bg[1].intersection(poly.buffer(0.3 * Y)).centroid.coords[0]) @ d)
        b0, b1 = touch[0][0], touch[1][0]
    else:
        v, xy = heights.samples(level, poly)
        if v.size:
            t = xy @ d
            lo_t, hi_t = np.percentile(t, 20), np.percentile(t, 80)
            b0 = heights.band(float(np.median(v[t <= lo_t])))
            b1 = heights.band(float(np.median(v[t >= hi_t])))
        else:
            b0 = b1 = bands - 1
    gid = f'rm-ramp-{sid}'
    defs = (f'<linearGradient id={quoteattr(gid)} gradientUnits="userSpaceOnUse" x1="{p0[0]:.2f}" y1="{p0[1]:.2f}" '
            f'x2="{p1[0]:.2f}" y2="{p1[1]:.2f}"><stop offset="0" stop-color="{tone_colour(tokens, b0, bands)}"/>'
            f'<stop offset="1" stop-color="{tone_colour(tokens, b1, bands)}"/></linearGradient>')
    return defs, f'<path id={quoteattr("tone." + sid)} fill="url(#{gid})" d="{D.poly_d(poly)}"/>', (b0, b1)


def tone(drawing, walls_by_level, stairs, heights, frame, tokens):
    """SPEC 10.1: (defs, paths, info). Paths go lighter first so darker tones win where buffered regions overlap,
    and level by level so an upper floor's tone covers the floor under it."""
    Y = frame['s']
    town = frame['params']['theme_kind'] in ('town', 'dungeon')
    bands = heights.bands
    defs, paths, info = [], [], {'regions': 0, 'ramps': 0, 'isoband_regions': 0}
    for k in drawing.levels:
        floor = drawing.floors.get(k)
        if floor is None or floor.is_empty:
            continue
        if not town:
            parts = isobands(heights, k, floor, Y, FIELD_SIMPLIFY)
            for b, g in sorted(parts, key=lambda bg: -bg[0]):
                paths.append(f'<path id="tone.L{k}.b{b}" fill="{tone_colour(tokens, b, bands)}" d="{D.poly_d(g)}"/>')
            info['regions'] += len(parts)
            continue
        st = [(s['id'], s['geom'].intersection(floor), s['up']) for s in stairs if s['level'] == k]
        st = [(i, g, u) for i, g, u in st if not g.is_empty and g.area > 0]
        flat, banded = [], []
        for n, reg in enumerate(tone_regions(floor, walls_by_level.get(k, []), [g for _, g, _ in st], Y)):
            v = heights.values(k, reg)
            if not v.size:
                v = heights.values(k, reg.buffer(Y))
            if not v.size:
                continue
            b10, b90 = heights.band(float(np.percentile(v, 10))), heights.band(float(np.percentile(v, 90)))
            grown = reg.buffer(WALL_STRIP * Y + 0.01).intersection(floor)
            if b10 != b90:
                info['isoband_regions'] += 1
                banded += [(b, g, f'tone.L{k}.r{n}.b{b}') for b, g in isobands(heights, k, grown, Y)]
            flat.append((heights.band(float(np.median(v))), grown, f'tone.L{k}.r{n}'))
        info['regions'] += len(flat)
        for b, g, fid in sorted(flat + banded, key=lambda t: -t[0]):
            paths.append(f'<path id={quoteattr(fid)} fill="{tone_colour(tokens, b, bands)}" d="{D.poly_d(g)}"/>')
        for sid, g, up in st:
            for p in polygons(g):
                dfs, pth, _ = stair_ramp(sid if len(polygons(g)) == 1 else f'{sid}.{len(defs)}', p, up,
                                         [(b, g2) for b, g2, _ in flat], heights, k, Y, tokens, bands)
                defs.append(dfs)
                paths.append(pth)
                info['ramps'] += 1
    return defs, paths, info


# ---- drop shadow (SPEC 10.2) ----------------------------------------------------------------------------------------

DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]


def shifted(a, dr, dc):
    """a[r + dr, c + dc], NaN off the raster."""
    out = np.full(a.shape, np.nan, np.float32)
    n, m = a.shape
    rs, rd = (slice(dr, n), slice(0, n - dr)) if dr >= 0 else (slice(0, n + dr), slice(-dr, n))
    cs, cd = (slice(dc, m), slice(0, m - dc)) if dc >= 0 else (slice(0, m + dc), slice(-dc, m))
    out[rd, cd] = a[rs, cs]
    return out


def fall_seeds(h, px_y, keep):
    """Top-of-fall pixels of steep falls: (rows, cols, top height, Δh). A pixel is steep when the ground FALL_RUN
    yalm away in one of 8 directions is more than FALL_SLOPE per yalm lower; the seed is the first steep pixel whose
    next pixel down is already lower at that slope, and Δh is the lowest ground within 8 yalm down that direction."""
    run = max(1, int(round(FALL_RUN * px_y)))
    best, best_dir = np.zeros(h.shape, np.float32), np.full(h.shape, -1)
    for i, (dr, dc) in enumerate(DIRS):
        dist = FALL_RUN * math.hypot(dr, dc)
        f = np.nan_to_num((h - shifted(h, dr * run, dc * run)) / dist, nan=0.0)
        better = f > best
        best[better], best_dir[better] = f[better], i
    steep = (best > FALL_SLOPE) & keep
    seeds = np.zeros(h.shape, bool)
    for i, (dr, dc) in enumerate(DIRS):
        # the ground starts to fall here: the next pixel down is already lower at the steep slope
        step = math.hypot(dr, dc) / px_y
        falling = steep & (best_dir == i) & (np.nan_to_num((h - shifted(h, dr, dc)) / step) > FALL_SLOPE)
        behind = shifted(falling.astype(np.float32), -dr, -dc)
        seeds |= falling & ~(np.nan_to_num(behind) > 0)
    r, c = np.nonzero(seeds)
    top = h[r, c]
    drop = np.zeros(len(r), np.float32)
    steps = int(math.ceil(8 * px_y))
    for i, (dr, dc) in enumerate(DIRS):
        sel = best_dir[r, c] == i
        if not sel.any():
            continue
        rr, cc = r[sel], c[sel]
        low = top[sel].copy()
        for s in range(1, steps + 1):
            r2, c2 = np.clip(rr + dr * s, 0, h.shape[0] - 1), np.clip(cc + dc * s, 0, h.shape[1] - 1)
            v = h[r2, c2]
            low = np.where(np.isfinite(v), np.minimum(low, v), low)
        drop[sel] = top[sel] - low
    return r, c, top, drop


def edge_seeds(lines, h, size, Y):
    """Seeds on natural edges: points every pixel along each line, the heights SIDE_PROBE yalm either side. Returns
    (rows, cols, top height, Δh) where the two sides differ by MIN_DROP or more."""
    k = size / 512.0
    rows, cols, tops, drops = [], [], [], []
    for ln in lines:
        n = max(2, int(ln.length * k))
        for t in np.linspace(0, ln.length, n):
            p = ln.interpolate(t)
            q = ln.interpolate(min(t + 0.25, ln.length)) if t < ln.length else p
            a = ln.interpolate(max(t - 0.25, 0))
            dx, dy = q.x - a.x, q.y - a.y
            ln_ = math.hypot(dx, dy)
            if ln_ < 1e-9:
                continue
            nx, ny = -dy / ln_, dx / ln_
            side = []
            for sgn in (1, -1):
                x, y = p.x + sgn * nx * SIDE_PROBE * Y, p.y + sgn * ny * SIDE_PROBE * Y
                c, r = int(x * k), int(y * k)
                side.append(float(h[r, c]) if 0 <= r < size and 0 <= c < size else float('nan'))
            if not all(np.isfinite(side)) or abs(side[0] - side[1]) < MIN_DROP:
                continue
            rows.append(min(max(int(p.y * k), 0), size - 1))
            cols.append(min(max(int(p.x * k), 0), size - 1))
            tops.append(max(side))
            drops.append(abs(side[0] - side[1]))
    return (np.array(rows, int), np.array(cols, int), np.array(tops, np.float32), np.array(drops, np.float32))


def drop_alpha(h, seeds, px_y, tokens, floor_mask, town=False):
    """Alpha (0..1) of the drop shadow: opacity · min(1, Δh/6), full on the edge, zero at w = clamp(1.5·Δh, 1, 8)
    yalm from it (at most `max_yalm_town` in towns and dungeons); only on ground lower than the top by half the drop,
    inside the drawn floor."""
    dr = tokens['shading']['drop']
    wmax = dr.get('max_yalm_town', dr['max_yalm']) if town else dr['max_yalm']
    r, c, top, drop = seeds
    if not len(r):
        return np.zeros(h.shape, np.float32)
    idx = np.full(h.shape, -1, np.int64)
    order = np.argsort(drop)                     # where two seeds share a pixel, the larger drop wins
    idx[r[order], c[order]] = order
    has = idx >= 0
    dist, (ir, ic) = ndimage.distance_transform_edt(~has, return_indices=True)
    s = idx[ir, ic]
    d_y = dist / px_y
    w = np.clip(dr['width_per_yalm'] * drop[s], dr['min_yalm'], wmax)
    a = dr['opacity'] * np.minimum(1.0, drop[s] / 6.0) * np.clip(1.0 - d_y / w, 0, 1)
    lower = np.isfinite(h) & (np.nan_to_num(h) <= top[s] - 0.5 * drop[s])
    return np.where(lower & floor_mask, a, 0.0).astype(np.float32)


def drop_shadow(drawing, walls_by_level, stairs, heights, frame, tokens):
    """SPEC 10.2: one RGBA raster per level ({level: rgba}), and the seed counts."""
    Y = frame['s']
    size = heights.size
    px_y = size / 512.0 * Y
    field = frame['params']['theme_kind'] == 'field'
    built = tokens['shading']['drop'].get('built', False)
    colour = hex_rgb(colour_of(tokens, tokens['shading']['drop']['colour'])).astype(np.uint8)
    out, info = {}, {}
    for k in drawing.levels:
        h = heights.h.get(k)
        floor = drawing.floors.get(k)
        if h is None or floor is None or floor.is_empty:
            continue
        fmask = poly_mask(floor, size)
        above = [drawing.floors[j] for j in drawing.levels if j > k and j in drawing.floors]
        if above:
            fmask &= ~poly_mask(shapely.union_all(above), size)
        st = [s['geom'] for s in stairs if s['level'] == k]
        no_go = poly_mask(shapely.union_all(st).buffer(STAIR_CLEAR * Y), size) if st else np.zeros(h.shape, bool)
        all_walls = [ln for _, lns in walls_by_level.get(('all', k), []) for ln in lns]
        near = (ndimage.distance_transform_edt(~line_mask(all_walls, size)) <= NEAR_WALL * px_y
                if all_walls else np.zeros(h.shape, bool))
        keep = ~no_go & ~near & poly_mask(floor.buffer(NEAR_WALL * Y), size)
        seeds = [fall_seeds(h, px_y, keep)]
        natural = [ln for el, lns in walls_by_level.get(('all', k), [])
                   for ln in lns if ('rm-m-wall' in cls_of(el) and field) or ('rm-m-wall_built' in cls_of(el) and built)]
        if natural:
            seeds.append(edge_seeds(natural, h, size, Y))
        r, c, top, drop = (np.concatenate(p) for p in zip(*seeds))
        ok = drop >= MIN_DROP
        alpha = drop_alpha(h, (r[ok], c[ok], top[ok], drop[ok]), px_y, tokens, fmask & ~no_go, not field)
        info[f'L{k}'] = int(ok.sum())
        if alpha.max() > 0:
            rgba = np.zeros(h.shape + (4,), np.uint8)
            rgba[..., :3] = colour
            rgba[..., 3] = np.rint(alpha * 255).astype(np.uint8)
            out[k] = rgba
    return out, info


def hillshade(drawing, heights, frame):
    from .heights import fill_nearest, hillshade as hs
    k = min(heights.h) if heights.h else None
    if k is None:
        return None
    g = hs(fill_nearest(heights.h[k]), heights.size / 512.0 * frame['s'])
    return np.stack([g, g, g, np.full(g.shape, 255, np.uint8)], axis=-1)


# ---- the document ---------------------------------------------------------------------------------------------------

def skeleton(meta, levels, css, defs, repo):
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           f'<svg xmlns="{NS["svg"]}" xmlns:inkscape="{NS["inkscape"]}" xmlns:sodipodi="{NS["sodipodi"]}" '
           f'xmlns:xlink="{NS["xlink"]}" xmlns:rm="{NS["rm"]}" width="2048" height="2048" viewBox="0 0 512 512">',
           '<metadata><rm:mapgen ' + ' '.join(f'{k}={quoteattr(str(v))}' for k, v in meta.items()) + '/></metadata>',
           f'<defs><style id="rm-tokens">{escape(css)}</style>{defs}</defs>']
    for lid, owner in layer_ids(repo):
        out.append(f'<g id="{lid}" inkscape:groupmode="layer" inkscape:label="{lid}"><g id="{lid}.gen">')
        for g in GEN_GROUPS[lid]:
            for name in ([g.format(level=l) for l in levels] if '{level}' in g else [g]):
                out.append(f'<g id="{lid}.gen.{name}"/>')
        out.append('</g>')
        if owner == 'both':
            out.append(f'<g id="{lid}.art" inkscape:groupmode="layer" inkscape:label="{lid}.art"/>')
        out.append('</g>')
    out.append('</svg>')
    return '\n'.join(out) + '\n'


def fragment(text):
    """Elements of an SVG fragment string."""
    root = etree.fromstring(f'<g xmlns="{NS["svg"]}" xmlns:xlink="{NS["xlink"]}" xmlns:rm="{NS["rm"]}">{text}</g>',
                            etree.XMLParser(huge_tree=True))
    return list(root)


def by_id(root, i):
    return next((el for el in root.iter() if isinstance(el.tag, str) and el.get('id') == i), None)


def is_layer(el):
    return el.tag == f'{SVG}g' and el.get(INK + 'groupmode') == 'layer'


def carry_over(new_root, old_root, known):
    """SPEC v1 9.4: copy `.art` subtrees, unknown top-level layers (at their old position), non-rm defs and the
    sodipodi:namedview from the previous SVG. Returns what was copied."""
    copied = {'art': [], 'layers': [], 'defs': [], 'namedview': False}
    new_layers = {el.get('id'): el for el in new_root if is_layer(el)}
    prev_known = None
    for el in old_root:
        if not is_layer(el):
            continue
        lid = el.get('id')
        if lid in known:
            prev_known = lid
            art = el.find(f'svg:g[@id="{lid}.art"]', NS)
            mine = new_layers.get(lid)
            if art is None or mine is None:
                continue
            slot = mine.find(f'svg:g[@id="{lid}.art"]', NS)
            twin = copy.deepcopy(art)
            if slot is not None:
                mine.replace(slot, twin)
            else:
                mine.append(twin)
            copied['art'].append(lid)
        else:
            twin = copy.deepcopy(el)
            if prev_known is not None and prev_known in new_layers:
                new_layers[prev_known].addnext(twin)
            else:
                first = next((c for c in new_root if is_layer(c)), None)
                if first is not None:
                    first.addprevious(twin)
                else:
                    new_root.append(twin)
            new_layers[lid] = twin
            prev_known = lid
            copied['layers'].append(lid)
    old_defs, new_defs = old_root.find('svg:defs', NS), new_root.find('svg:defs', NS)
    if old_defs is not None and new_defs is not None:
        for d in old_defs:
            did = d.get('id') if isinstance(d.tag, str) else None
            if did and not did.startswith('rm-'):
                new_defs.append(copy.deepcopy(d))
                copied['defs'].append(did)
    nv = old_root.find('sodipodi:namedview', NS)
    if nv is not None:
        new_root.insert(1, copy.deepcopy(nv))
        copied['namedview'] = True
    return copied


def apply_hidden(root, hidden):
    """The hide hook: generated elements (inside a `.gen` group) whose id is listed get display="none" and
    rm:hidden="1". Returns the listed ids that point at nothing generated."""
    found = set()
    for el in root.iter():
        eid = el.get('id') if isinstance(el.tag, str) else None
        if eid in hidden and any(a.get('id', '').endswith('.gen') for a in el.iterancestors()):
            el.set('display', 'none')
            el.set('{%s}hidden' % NS['rm'], '1')
            found.add(eid)
    return sorted(hidden - found)


def hidden_ids(map_key, repo='.'):
    """The hide hook's ids: `hidden: []` in metadata/mapgen/<map>.json."""
    return set(load_settings(map_key, repo).get('hidden', []))


def stair_list(bundle):
    if not bundle.exists('geometry', 'stairs.geojson'):
        return []
    return [{'id': f['id'], 'geom': f['geometry'], 'up': f['properties'].get('up'),
             'level': f['properties'].get('level', 0)} for f in bundle.read_features('geometry', 'stairs.geojson')]


def place_drawing(root, drawing, frame, tokens, walls_by_level):
    """Copy the drawing's groups into their map.svg groups. Elements with no id get <group>.<n>."""
    field = frame['params']['theme_kind'] == 'field'
    for gid, els in drawing.groups.items():
        for n, el in enumerate(els):
            if etree.QName(el).localname in ('desc', 'title'):
                continue
            if not el.get('id'):
                el.set('id', f'{gid}.{n}')
    for k in drawing.levels:
        dest = by_id(root, f'terrain.gen.walkable-L{k}')
        for el in drawing.groups.get(f'floor-L{k}', []):
            dest.append(copy.deepcopy(el))
    for gid, target in GROUP_MAP.items():
        for el in drawing.groups.get(gid, []):
            twin = copy.deepcopy(el)
            if gid == 'water' and all(c.startswith('rm-m-') for c in cls_of(el)) and cls_of(el):
                by_id(root, 'water.gen.edge').append(twin)
            else:
                by_id(root, target).append(twin)
    for k in drawing.levels:
        for el, lns in walls_by_level.get(('all', k), []):
            if el.getparent() is not None and any(a.get('id') == 'walls-hidden' for a in el.iterancestors()):
                continue
            place_wall(root, el, lns, k, frame, tokens, field)
    by_id(root, 'walls.gen.hidden').attrib.update(HIDDEN_DASH)


def read_decor(path, repo='.'):
    """decor.svg's groups as {group: [elements]}, {} when there is none. decorcheck has checked it."""
    if not os.path.exists(path):
        return {}
    root = etree.parse(path, etree.XMLParser(resolve_entities=False, no_network=True)).getroot()
    return {g.get('id'): [c for c in g if isinstance(c.tag, str)] for g in root
            if isinstance(g.tag, str) and g.get('id') in DECOR_MAP}


def stencils_of(decor):
    names = set()
    for els in decor.values():
        for el in els:
            for u in el.iter(f'{SVG}use'):
                href = u.get('href') or u.get('{%s}href' % NS['xlink']) or ''
                if href.startswith('#rm-'):
                    names.add(href[4:])
    return names


def place_decor(root, decor):
    """The decorator's groups into their map.svg groups (DECOR_MAP). Elements with no id get decor.<group>.<n>."""
    for gid, els in decor.items():
        dest = by_id(root, DECOR_MAP[gid])
        for n, el in enumerate(els):
            if etree.QName(el).localname in ('desc', 'title'):
                continue
            twin = copy.deepcopy(el)
            if not twin.get('id'):
                twin.set('id', f'decor.{gid}.{n}')
            dest.append(twin)


def place_wall(root, el, lns, k, frame, tokens, field):
    """A wall into walls.gen.L<k>; natural walls in fields as the token wobble (a filled outline)."""
    dest = by_id(root, f'walls.gen.L{k}')
    if field and 'rm-m-wall' in cls_of(el) and lns:
        seed = D.wobble_seed(frame, el.get('id'))
        d = ' '.join(D.wobble_d(list(ln.coords), tokens, f'{seed}.{i}') for i, ln in enumerate(lns))
        for e in fragment(D.path(el.get('id'), 'rm-f-ink', d)):
            dest.append(e)
    else:
        dest.append(copy.deepcopy(el))


def walls_index(drawing, Y):
    """{'walls': [(el, lines)] of the `walls` group, k: [lines bounding level k, hidden walls on the lowest level],
    ('all', k): [(el, lines)]}. Shapes with no id get walls.<n>."""
    out = {'walls': drawing.lines('walls')}
    for n, (el, lns) in enumerate(out['walls']):
        if not el.get('id'):
            el.set('id', f'walls.{n}')
        k = wall_level(lns, drawing.floors, Y)
        out.setdefault(k, []).extend(lns)
        out.setdefault(('all', k), []).append((el, lns))
    lo = min(drawing.levels)
    for el, lns in drawing.lines('walls-hidden'):
        out.setdefault(lo, []).extend(lns)
        out.setdefault(('all', lo), []).append((el, lns))
    return out


def render_png(svg_path, png_path, size):
    subprocess.run(['rsvg-convert', '-w', str(size), '-h', str(size), svg_path, '-o', png_path], check=True)


def build(bundle, repo='.', preview=False, previous=None, folder=None, png_size=None, labels=True, role='cartographer'):
    """Compose map.svg (and map.png) from the drawing and the decor. Returns the svg path, or None when there is no
    drawing. `folder` holds drawing.svg, decor.svg and labels.json (default: zones/...; with preview, the role's
    sandbox: agent-in/out, or decor-in for the drawing and decor-in/out for the decor and labels). With labels=False
    (the walkable drawing step, SPEC 16) no label is drawn, exits included, and the ornament file is left alone."""
    from .sandbox import folder_of
    with_labels = labels
    t0 = time.time()
    sandbox = folder_of(bundle, role)
    if preview and role == 'decorator':
        folder, decor_folder = folder or sandbox, os.path.join(folder or sandbox, 'out')
    else:
        folder = folder or (os.path.join(sandbox, 'out') if preview else bundle.zone)
        decor_folder = folder
    src = os.path.join(folder, 'drawing.svg')
    if not os.path.exists(src):
        bundle.log('compose', t0, skipped='no drawing.svg')
        return None
    frame = bundle.frame()
    tokens = load_tokens(repo)
    town = frame['params']['theme_kind'] in ('town', 'dungeon')
    drawing = Drawing(src, repo)
    decor = read_decor(os.path.join(decor_folder, 'decor.svg'), repo)
    levels = drawing.levels
    sh = tokens['shading']['height']
    heights = Heights(H.level_folder(bundle), levels, sh['bands_town'] if town else sh['bands_field'])
    stairs = stair_list(bundle)
    walls = walls_index(drawing, frame['s'])
    labels = read_labels(os.path.join(decor_folder, 'labels.json')) if with_labels else []

    defs, tone_paths, tone_info = tone(drawing, walls, stairs, heights, frame, tokens)
    drops, drop_info = drop_shadow(drawing, walls, stairs, heights, frame, tokens)
    floor_all = shapely.union_all(list(drawing.floors.values())) if drawing.floors else Polygon()
    defs.append(f'<clipPath id="rm-clip-floor"><path d="{D.poly_d(floor_all)}"/></clipPath>')
    defs += [D.symbol(s, repo) for s in sorted(drawing.stencils() | stencils_of(decor))]
    with open(os.path.join(repo, TOKENS_CSS)) as fh:
        css = fh.read()
    meta = {'map': frame['map'], 'zone': frame['zone'], 'map_id': frame['map_id'], **frame['record'],
            'tool': 'tools/mapgen compose', 'drawing': file_hash(src), 'tokens': file_hash(os.path.join(repo, TOKENS))}
    root = etree.fromstring(skeleton(meta, levels, css, ''.join(defs), repo).encode('utf-8'),
                            etree.XMLParser(huge_tree=True))

    def add(gid, text):
        dest = by_id(root, gid)
        for e in fragment(text):
            dest.append(e)

    add('paper.gen.fill', '<rect id="paper.fill" class="rm-f-paper" x="0" y="0" width="512" height="512"/>')
    place_drawing(root, drawing, frame, tokens, walls)
    place_decor(root, decor)
    if tone_paths:
        add('shading.gen.tone', f'<g id="tone" opacity="{sh["opacity"]}" clip-path="url(#rm-clip-floor)">'
            + ''.join(tone_paths) + '</g>')
    for k, rgba in sorted(drops.items()):
        add('shading.gen.drop', f'<image id="drop.L{k}" x="0" y="0" width="512" height="512" '
            f'preserveAspectRatio="none" href="{png_uri(rgba)}"/>')
    if not town:
        hs = hillshade(drawing, heights, frame)
        if hs is not None:
            t = tokens['shading']['hillshade']
            add('shading.gen.hillshade', f'<image id="hillshade" x="0" y="0" width="512" height="512" '
                f'preserveAspectRatio="none" opacity="{t["opacity"]}" clip-path="url(#rm-clip-floor)" '
                f'href="{png_uri(hs)}"/>')
    add('grid.gen', D.path('grid.lines', 'rm-m-grid', D.grid_lines()))
    doc = ornaments(bundle, labels, repo, write=not preview) if with_labels else None
    if doc:
        name = zone_namer(repo)
        add('labels.gen', ''.join(D.label_svg(o, frame, tokens, name) for o in label_items(doc)))

    copied, missing = {'art': [], 'layers': [], 'defs': [], 'namedview': False}, []
    zone_svg = os.path.join(bundle.zone, 'map.svg')
    if not preview:
        prev = previous if previous is not None else (zone_svg if os.path.exists(zone_svg) else None)
        if prev:
            copied = carry_over(root, etree.parse(prev, etree.XMLParser(huge_tree=True)).getroot(),
                                {lid for lid, _ in layer_ids(repo)})
        missing = apply_hidden(root, hidden_ids(bundle.map, repo))
    size = png_size or (max(4096, heights.size) if preview else frame['grid'])
    if preview:
        os.makedirs(os.path.join(sandbox, 'preview'), exist_ok=True)
        png_path = os.path.join(sandbox, 'preview', 'map.png')
        with tempfile.TemporaryDirectory() as d:
            svg_path = os.path.join(d, 'map.svg')
            etree.ElementTree(root).write(svg_path, xml_declaration=True, encoding='UTF-8')
            render_png(svg_path, png_path, size)
        out = png_path
    else:
        svg_path = zone_svg
        tmp = svg_path + '.tmp'
        etree.ElementTree(root).write(tmp, xml_declaration=True, encoding='UTF-8')
        os.replace(tmp, svg_path)
        render_png(svg_path, os.path.join(bundle.zone, 'map.png'), size)
        out = svg_path
    info = {'preview': preview, 'role': role, 'decor': sum(len(v) for v in decor.values()), 'copied': copied, 'hidden_missing': missing, 'tone': tone_info, 'drop': drop_info,
            'labels': len(labels), 'levels': levels, 'height_range': [round(heights.lo, 2), round(heights.hi, 2)]}
    bundle.write_json(info, 'compose', 'preview.json' if preview else 'compose.json')
    bundle.log('compose', t0, preview=preview, levels=len(levels), regions=tone_info['regions'],
               ramps=tone_info['ramps'], drop_levels=len(drops), labels=len(labels), art=len(copied['art']))
    return out
