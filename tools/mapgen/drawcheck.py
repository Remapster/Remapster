"""`drawcheck` (SPEC.md 9.3): the agent's drawing.svg and labels.json against the data. Our own code.

python -m tools.mapgen drawcheck <map> [--dir D] checks D/out/drawing.svg and D/out/labels.json (D defaults to
build/mapgen/<map>/agent-in) and writes D/drawcheck.json, D/drawcheck.md and a crop for every error or warning location in
D/views/drawcheck/. Errors stop agent-out and compose; warnings go to the report. Nothing here reads Spalose's art.

Geometry is compared per level with the surveyor's floor (SPEC 18: the walkable area of walkable.geojson plus the floor
nobody walks of extract/floor.geojson, less what the cartographer's `exclude` notes take out), through two derived
shapes, so a simplified drawing passes and a trace is not required: the core (the floor eroded by CORE yalm) and the
reference outline (closed at CLOSE yalm, holes under HOLE yalm² filled). A wall on a ledge of the extracted height
maps (a step over `climb`) counts as on the edge. All tolerances are in yalm, converted with
the frame's `s` (map units per yalm). TOL holds them; build step 2 calibrated them on 245 (docs/mapgen/SPEC.md 9.3).
"""
import json
import math
import os
import re
import time

import numpy as np
import shapely
from lxml import etree
from shapely.geometry import LineString, MultiLineString, Point, Polygon

from .bundle import polygons, read_geojson, union

SVG_NS = 'http://www.w3.org/2000/svg'
XLINK = '{http://www.w3.org/1999/xlink}href'
GROUPS_FIXED = ['water', 'context', 'interiors', 'buildings', 'walls', 'walls-hidden', 'doors', 'stairs', 'decorations']
SHAPES = {'path', 'polygon', 'polyline', 'line', 'rect', 'circle', 'ellipse'}
ALLOWED = SHAPES | {'g', 'use', 'desc', 'title'}
FORBIDDEN = {'image', 'foreignObject', 'script', 'style', 'iframe', 'video', 'audio', 'a', 'text', 'filter', 'pattern',
             'mask', 'clipPath', 'linearGradient', 'radialGradient', 'font', 'font-face'}
TOKENS_CSS = 'docs/style/tokens.css'
TOKENS = 'docs/style/tokens.json'
MARKERS_REQUIRED = ('homepoint', 'waypoint', 'survival')

# Tolerances in yalm (lengths), yalm² (areas) or shares. Calibrated in build step 2 (see the module docstring).
TOL = {
    'core': 0.5, 'close': 1.5, 'hole': 9.0,
    'coverage_min': 0.97,
    'spill_grow': 1.0, 'spill_max': 0.02, 'roof_max': 4.0,
    'wall_p95': 1.0, 'wall_max': 2.5,
    'edge_p95': 1.5,
    'door_near': 1.0, 'door_gap': 0.5,
    'marker_slack': 0.5,
    'hidden_inset': 0.1, 'hidden_max': 1.0,
    'tread_slack': 1.0, 'tread_angle': 15.0, 'tread_spacing_mu': 2.0, 'tread_count_off': 0.25,
    'detail_vpm': 40.0, 'detail_short': 0.10, 'short_seg': 1.0,
    'long_seg': 8.0, 'long_min': 0.5, 'crossing_hidden': 0.5, 'label_gap': 2.0,
    'axis_deg': 2.0,
    'sample_mu': 0.5, 'seam': 1.0,
    'room_min': 0.85, 'room_spill_max': 0.10,
}


# ---- SVG geometry ------------------------------------------------------------------------------------------------

_NUM = r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?'
_TOKEN = re.compile(rf'([MmLlHhVvZzCcSsQqTtAa])|({_NUM})')


def path_rings(d, curve_steps=8):
    """Subpaths of an SVG path `d` as (points, closed). Curves are flattened; arcs are refused (ValueError)."""
    toks = [(m.group(1), m.group(2)) for m in _TOKEN.finditer(d or '')]
    out, pts, closed = [], [], False
    x = y = sx = sy = 0.0
    cmd, i = None, 0
    last_ctrl = None

    def nums(n):
        nonlocal i
        vals = []
        for _ in range(n):
            if i >= len(toks) or toks[i][1] is None:
                raise ValueError(f'path: command {cmd} needs {n} numbers')
            vals.append(float(toks[i][1]))
            i += 1
        return vals

    def flush():
        nonlocal pts, closed
        if len(pts) >= 2:
            out.append((pts, closed))
        pts, closed = [], False

    while i < len(toks):
        if toks[i][0]:
            cmd = toks[i][0]
            i += 1
            if cmd in 'Zz':
                closed = True
                x, y = sx, sy
                flush()
                continue
        elif cmd is None:
            raise ValueError('path: number before a command')
        rel = cmd.islower()
        c = cmd.upper()
        if c == 'A':
            raise ValueError('path: arcs (A) are not supported; use lines or curves')
        if c == 'M':
            flush()
            dx, dy = nums(2)
            x, y = (x + dx, y + dy) if rel else (dx, dy)
            sx, sy = x, y
            pts = [(x, y)]
            cmd = 'l' if rel else 'L'
        elif c == 'L':
            dx, dy = nums(2)
            x, y = (x + dx, y + dy) if rel else (dx, dy)
            pts.append((x, y))
        elif c == 'H':
            v, = nums(1)
            x = x + v if rel else v
            pts.append((x, y))
        elif c == 'V':
            v, = nums(1)
            y = y + v if rel else v
            pts.append((x, y))
        elif c in 'CSQT':
            n = {'C': 6, 'S': 4, 'Q': 4, 'T': 2}[c]
            v = nums(n)
            if rel:
                v = [v[k] + (x if k % 2 == 0 else y) for k in range(n)]
            if c == 'C':
                ctrl = [(x, y), (v[0], v[1]), (v[2], v[3]), (v[4], v[5])]
            elif c == 'S':
                c1 = (2 * x - last_ctrl[0], 2 * y - last_ctrl[1]) if last_ctrl else (x, y)
                ctrl = [(x, y), c1, (v[0], v[1]), (v[2], v[3])]
            elif c == 'Q':
                ctrl = [(x, y), (v[0], v[1]), (v[2], v[3])]
            else:
                c1 = (2 * x - last_ctrl[0], 2 * y - last_ctrl[1]) if last_ctrl else (x, y)
                ctrl = [(x, y), c1, (v[0], v[1])]
            ts = np.linspace(0, 1, curve_steps + 1)[1:]
            cp = np.array(ctrl)
            k = len(cp) - 1
            for t in ts:
                b = sum(math.comb(k, j) * (1 - t) ** (k - j) * t ** j * cp[j] for j in range(k + 1))
                pts.append((float(b[0]), float(b[1])))
            last_ctrl = tuple(cp[-2])
            x, y = pts[-1]
            continue
        last_ctrl = None
    flush()
    return out


def element_rings(el):
    """(points, closed) rings of a shape element, in its own coordinates."""
    tag = etree.QName(el).localname
    f = lambda k, d=0.0: float(el.get(k, d))
    if tag == 'path':
        return path_rings(el.get('d', ''))
    if tag in ('polygon', 'polyline'):
        v = [float(t) for t in re.findall(_NUM, el.get('points', ''))]
        pts = list(zip(v[0::2], v[1::2]))
        return [(pts, tag == 'polygon')] if len(pts) >= 2 else []
    if tag == 'line':
        return [([(f('x1'), f('y1')), (f('x2'), f('y2'))], False)]
    if tag == 'rect':
        x, y, w, h = f('x'), f('y'), f('width'), f('height')
        return [([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], True)]
    if tag in ('circle', 'ellipse'):
        cx, cy = f('cx'), f('cy')
        rx = f('r') if tag == 'circle' else f('rx')
        ry = f('r') if tag == 'circle' else f('ry')
        t = np.linspace(0, 2 * np.pi, 33)[:-1]
        return [(list(zip(cx + rx * np.cos(t), cy + ry * np.sin(t))), True)]
    return []


def area_of(rings, evenodd=True):
    """A polygon from closed rings: even-odd (symmetric difference) or nonzero approximated as a union."""
    geom = Polygon()
    for pts, _ in rings:
        if len(pts) < 3:
            continue
        p = shapely.make_valid(Polygon(pts))
        geom = geom.symmetric_difference(p) if evenodd else geom.union(p)
    return shapely.make_valid(geom)


def lines_of(rings):
    out = []
    for pts, closed in rings:
        if closed and pts[0] != pts[-1]:
            pts = pts + [pts[0]]
        if len(pts) >= 2:
            out.append(LineString(pts))
    return out


# ---- reading a drawing -------------------------------------------------------------------------------------------

class Drawing:
    def __init__(self):
        self.floors = {}          # level -> geometry
        self.walls, self.hidden = [], []
        self.treads = []          # LineStrings in `stairs`
        self.stair_stencils = []  # Points of <use href="#rm-stairs">
        self.doors = []           # Points of <use href="#rm-door">
        self.interiors = Polygon()  # the closed shapes in `interiors` (shops, floor behind doors)
        self.buildings = Polygon()  # the closed shapes in `buildings`
        self.context = []           # the filled shapes in `context`
        self.water = []             # the filled shapes in `water`
        self.desc = {}            # group id -> [desc text]
        self.groups = []
        self.errors = []
        self.wall_vertices = 0


def _cls(el):
    return (el.get('class') or '').split()


def css_classes(repo='.'):
    with open(os.path.join(repo, TOKENS_CSS)) as fh:
        return set(re.findall(r'\.(rm-[A-Za-z0-9_-]+)', fh.read()))


def stencil_anchors(repo='.'):
    """{name: (ax, ay)}: each stencil's anchor in map units (anchor_px / 4), the offset from a <use>'s x, y to the
    point it is placed at."""
    with open(os.path.join(repo, TOKENS)) as fh:
        st = json.load(fh)['stencils']
    return {k: tuple(a / 4 for a in v.get('anchor_px', (0, 0))) for k, v in st.items() if k != 'note'}


def use_point(el, anchor=(0.0, 0.0)):
    """The point a <use> places its stencil at: x, y plus the anchor, then its transform (translate, and rotate
    about a centre, which leaves the point where it is when the centre is the anchor)."""
    x, y = float(el.get('x', 0)) + anchor[0], float(el.get('y', 0)) + anchor[1]
    tf = el.get('transform', '')
    for kind, args in reversed(re.findall(r'(translate|rotate)\s*\(([^)]*)\)', tf)):
        v = [float(t) for t in re.findall(_NUM, args)]
        if kind == 'translate':
            x, y = x + v[0], y + (v[1] if len(v) > 1 else 0.0)
        elif v:
            cx, cy = (v[1], v[2]) if len(v) >= 3 else (0.0, 0.0)
            a = math.radians(v[0])
            dx, dy = x - cx, y - cy
            x, y = cx + dx * math.cos(a) - dy * math.sin(a), cy + dx * math.sin(a) + dy * math.cos(a)
    return Point(x, y)


def read_drawing(path, repo='.'):
    """Parse drawing.svg into a Drawing, collecting the structure errors (SPEC 9.3)."""
    d = Drawing()
    err = d.errors.append
    try:
        root = etree.parse(path, etree.XMLParser(resolve_entities=False, no_network=True)).getroot()
    except (etree.XMLSyntaxError, OSError) as e:
        err(('structure', f'drawing.svg does not parse: {e}', None))
        return d
    if etree.QName(root).localname != 'svg':
        err(('structure', 'the root element is not <svg>', None))
        return d
    vb = [float(t) for t in re.findall(_NUM, root.get('viewBox', ''))]
    if vb != [0, 0, 512, 512]:
        err(('structure', f'viewBox must be "0 0 512 512", is {root.get("viewBox")!r}', None))
    classes, anchors = css_classes(repo), stencil_anchors(repo)
    stencils = set(anchors)
    ids = {}
    for el in root.iter():
        if not isinstance(el.tag, str):
            continue
        tag = etree.QName(el).localname
        if tag in FORBIDDEN or (tag not in ALLOWED and el is not root):
            err(('structure', f'<{tag}> is not allowed', None))
        if el.get('id'):
            if el.get('id') in ids:
                err(('structure', f'duplicate id {el.get("id")!r}', None))
            ids[el.get('id')] = el
        for k, v in el.attrib.items():
            name = etree.QName(k).localname
            if name.startswith('on'):
                err(('structure', f'event attribute {name} on <{tag}>', None))
            if name == 'style':
                err(('structure', f'inline style on <{tag}> (use token classes)', None))
            if name in ('filter', 'mask', 'clip-path'):
                err(('structure', f'{name} on <{tag}> (compose adds effects)', None))
            if name == 'href':
                if tag != 'use' or not v.startswith('#rm-') or v[4:] not in stencils:
                    err(('structure', f'<{tag}> href {v!r} is not a token stencil', None))
            if name == 'transform' and tag != 'use':
                err(('structure', f'transform on <{tag}> (write map-unit coordinates)', None))
        for c in _cls(el):
            if c not in classes:
                err(('structure', f'class {c!r} on <{tag}> is not in tokens.css', None))
    top = [g for g in root if isinstance(g.tag, str)]
    names = []
    for g in top:
        tag = etree.QName(g).localname
        if tag in ('desc', 'title'):
            continue
        if tag != 'g':
            err(('structure', f'top-level <{tag}> outside the groups', None))
            continue
        names.append(g.get('id'))
    floors = [n for n in names if n and re.fullmatch(r'floor-L\d+', n)]
    expected = sorted(floors, key=lambda n: int(n[7:])) + [n for n in GROUPS_FIXED if n in names]
    unknown = [n for n in names if n not in floors and n not in GROUPS_FIXED]
    if unknown:
        err(('structure', f'unknown top-level groups {unknown}', None))
    if [n for n in names if n in expected] != expected:
        err(('structure', f'groups out of order: {names}; want floor-L0, floor-L1, ..., then {GROUPS_FIXED}', None))
    d.groups = names
    for g in top:
        gid = g.get('id')
        if etree.QName(g).localname != 'g':
            continue
        d.desc[gid] = [x.text or '' for x in g.iter(f'{{{SVG_NS}}}desc')]
        for el in g.iter():
            if not isinstance(el.tag, str):
                continue
            tag = etree.QName(el).localname
            if tag == 'use':
                name = (el.get('href') or el.get(XLINK) or '')[4:]
                if name == 'door':
                    d.doors.append(use_point(el, anchors.get(name, (0.0, 0.0))))
                elif name == 'stairs':
                    d.stair_stencils.append(use_point(el, anchors.get(name, (0.0, 0.0))))
                continue
            if tag not in SHAPES:
                continue
            try:
                rings = element_rings(el)
            except ValueError as e:
                err(('structure', f'{gid}: {e}', None))
                continue
            if gid and gid.startswith('floor-L'):
                lev = int(gid[7:])
                a = area_of(rings, el.get('fill-rule', 'evenodd') != 'nonzero')
                d.floors[lev] = d.floors.get(lev, Polygon()).union(a)
            elif gid in ('walls', 'walls-hidden'):
                ls = lines_of(rings)
                (d.walls if gid == 'walls' else d.hidden).extend(ls)
                d.wall_vertices += sum(len(pts) for pts, _ in rings)
            elif gid == 'stairs':
                d.treads.extend(lines_of(rings))
            elif gid in ('interiors', 'buildings'):
                a = area_of([r for r in rings if r[1]], True)
                setattr(d, gid, getattr(d, gid).union(a))
            elif gid in ('context', 'water'):
                getattr(d, gid).append(area_of([r for r in rings if r[1]], el.get('fill-rule', 'evenodd') != 'nonzero'))
    return d


# ---- the data ----------------------------------------------------------------------------------------------------

def fill_holes(geom, max_area):
    out = []
    for p in polygons(geom):
        keep = [r for r in p.interiors if Polygon(r).area >= max_area]
        out.append(Polygon(p.exterior, keep))
    return shapely.union_all(out) if out else Polygon()


class Data:
    """The surveyor's floor per level (SPEC 18) and the shapes and features drawcheck measures against.

    floor[k] is the walkable area (kind `walkable`) of level k plus the floor nobody reaches that the layers show
    (extract/floor.geojson), less what the cartographer's `exclude` notes take out. Coverage, spill and the edge are
    measured on it; the walkable area stays for levels, exits and doors. Without floor.geojson, floor is the walkable
    area."""

    def __init__(self, bundle, tol=None):
        from . import notes as N
        self.tol = t = {**TOL, **(tol or {})}
        self.frame = bundle.frame()
        self.Y = Y = self.frame['s']                      # map units per yalm
        feats = bundle.read_features('geometry', 'walkable.geojson')
        ex_sa, ex_boxes, ex_feats = N.excluded(bundle)
        cut = shapely.union_all([shapely.box(*b) for b in ex_boxes] or [Polygon()])
        less = lambda g: g.difference(cut) if not cut.is_empty else g
        self.levels = sorted({f['properties']['level'] for f in feats if f['properties']['kind'] == 'walkable'})
        self.walk = {k: less(union([f for f in feats if f['properties']['level'] == k], {'walkable'}))
                     for k in self.levels}
        self.rooms = {}                                   # sub-area id -> its floor (kind interior and its unreached floor)
        self.excluded = cut                               # what the notes take out: boxes and excluded rooms
        for f in feats:
            if f['properties']['kind'] == 'interior':
                sa = f['properties'].get('sub_area')
                if sa in ex_sa:
                    self.excluded = self.excluded.union(f['geometry'])
                    continue
                self.rooms[sa] = self.rooms.get(sa, Polygon()).union(less(f['geometry']))
        self.unwalked = unwalked(bundle, ex_sa, cut, N.floor_reasons(bundle))
        self.floor = dict(self.walk)
        self.context = Polygon()                          # the way past exits and water: allowed, never required
        for p in self.unwalked:
            if p['context'] or p['water']:
                self.context = self.context.union(p['geom'])
            elif p['sub_area'] is not None:
                self.rooms[p['sub_area']] = self.rooms.get(p['sub_area'], Polygon()).union(p['geom'])
            elif p['level'] in self.floor:
                self.floor[p['level']] = self.floor[p['level']].union(p['geom'])
        self.core = {k: g.buffer(-t['core'] * Y) for k, g in self.floor.items()}
        r = t['close'] * Y / 2
        self.ref = {k: fill_holes(g.buffer(r, join_style='mitre').buffer(-r, join_style='mitre').union(g),
                                  t['hole'] * Y * Y) for k, g in self.floor.items()}
        ff = bundle.read_features('geometry', 'features.geojson')
        self.exits = [f for f in ff if f['properties']['kind'] == 'zone_line' and f['properties'].get('dest_zone')]
        self.doors = [f for f in ff if f['properties']['kind'] == 'door' and f['id'] not in ex_feats]
        self.markers = [f for f in ff if f['properties']['kind'] == 'marker'
                        and any(k in f['properties'].get('marker', '') for k in MARKERS_REQUIRED)]
        self.stairs = stair_regions(bundle)
        self.axes = main_axes(shapely.union_all(list(self.ref.values())) if self.ref else Polygon())
        self.ledge = ledge_distance(bundle, self.frame['params']['climb'], Y)
        from . import structure as ST
        self.feats = feats
        self.edges = (bundle.read_features('geometry', 'edges.geojson') if bundle.exists('geometry', 'edges.geojson')
                      else [])
        self.overlaps = ST.overlaps(feats, self.edges)
        self.town = self.frame['params'].get('theme_kind') in ('town', 'dungeon')


def unwalked(bundle, ex_sa=(), cut=Polygon(), reasons=()):
    """The surveyor's floor that nobody walks (extract/floor.geojson), less excluded rooms and boxes, as dicts with
    id, geom, level, sub_area, context, water, area (yalm²) and reason. A `floor` note covering a piece gives its reason."""
    from .extract import FLOOR, OUT_DIR
    path = os.path.join(bundle.zone, OUT_DIR, FLOOR)
    if not os.path.exists(path):
        return []
    Y = bundle.frame()['s']
    out = []
    for f in read_geojson(path):
        pr = f['properties']
        if pr.get('sub_area') in ex_sa:
            continue
        g = f['geometry'].difference(cut) if not cut.is_empty else f['geometry']
        if g.is_empty:
            continue
        reason, note = pr['reason'], None
        for at, why, nid in reasons:
            if ('sub_area' in at and at['sub_area'] == pr.get('sub_area')) or \
                    ('box' in at and shapely.box(*at['box']).intersection(g).area > 0.5 * g.area):
                reason, note = why, nid
        out.append({'id': f['id'], 'geom': g, 'level': pr['level'], 'sub_area': pr.get('sub_area'),
                    'context': pr['context'], 'water': pr.get('water', False), 'area': round(g.area / (Y * Y), 1), 'reason': reason, 'note': note})
    return out


def ledge_distance(bundle, climb, Y):
    """Distance in yalm, on the height grid, to the nearest height step over `climb` in any extracted layer height map
    (or to the edge of what it shows): a wall drawn on a ledge is on an edge (SPEC 18). None without layers."""
    from scipy import ndimage
    from . import imgio
    from .extract import OUT_DIR
    folder = os.path.join(bundle.zone, OUT_DIR)
    names = sorted(n[len('heightmap.'):-len('.json')] for n in (os.listdir(folder) if os.path.isdir(folder) else [])
                   if n.startswith('heightmap.') and n.endswith('.json'))
    step = None
    for n in names:
        h, _ = imgio.read_height(folder, f'heightmap.{n}')
        f = np.where(np.isfinite(h), h, -1e4)
        m = np.zeros(h.shape, bool)
        m[:, 1:] |= np.abs(np.diff(f, axis=1)) > climb
        m[1:, :] |= np.abs(np.diff(f, axis=0)) > climb
        step = m if step is None else step | m
    if step is None:
        return None
    return ndimage.distance_transform_edt(~step) * (512.0 / step.shape[0]) / Y


def stair_regions(bundle):
    """Stair regions of stairs.geojson with `up` (map degrees, 0 east, clockwise as y runs south, or None) and
    `treads`; none before the `stairs` stage has run."""
    if not bundle.exists('geometry', 'stairs.geojson'):
        return []
    return [{'id': f['id'], 'geom': f['geometry'], 'up': f['properties'].get('up'),
             'treads': f['properties'].get('treads', 0), 'level': f['properties'].get('level', 0)}
            for f in bundle.read_features('geometry', 'stairs.geojson')]


# ---- measures ----------------------------------------------------------------------------------------------------

def segments(lines):
    """(lengths, angles in degrees mod 180) of every segment of the lines."""
    ls, ang = [], []
    for ln in lines:
        c = np.asarray(ln.coords)
        if len(c) < 2:
            continue
        d = np.diff(c, axis=0)
        ls.append(np.hypot(d[:, 0], d[:, 1]))
        ang.append(np.degrees(np.arctan2(d[:, 1], d[:, 0])) % 180)
    if not ls:
        return np.zeros(0), np.zeros(0)
    return np.concatenate(ls), np.concatenate(ang)


def main_axes(geom):
    """The main axis (degrees mod 90) of a geometry's edges: the length-weighted peak of their angles mod 90."""
    lines = []
    for p in polygons(geom):
        lines += [LineString(p.exterior.coords)] + [LineString(r.coords) for r in p.interiors]
    ln, ang = segments(lines)
    if not len(ln):
        return 0.0
    h, edges = np.histogram(ang % 90, bins=180, range=(0, 90), weights=ln)
    h = h + np.roll(h, 1) + np.roll(h, -1)               # a little smoothing, wrapping at 90
    k = int(np.argmax(h))
    return float((edges[k] + edges[k + 1]) / 2)


def angle_off(a, b, period=90.0):
    d = (a - b) % period
    return np.minimum(d, period - d)


def simplicity(lines, Y, axis=None, vertices=None, short=1.0, axis_deg=2.0, long=8.0):
    """SPEC 13: wall vertices per 100 yalm, the share of segments shorter than `short` yalm, the share of wall
    length in segments of `long` yalm or more, and the share of wall length within `axis_deg` of the main axes. The
    same code measures the drawing and attempt 1's edges."""
    ln, ang = segments(lines)
    total = ln.sum() / Y
    nv = vertices if vertices is not None else sum(len(x.coords) for x in lines)
    out = {'length_yalm': round(float(total), 1), 'vertices': int(nv),
           'vertices_per_100_yalm': round(float(nv / total * 100), 1) if total else 0.0,
           'short_share': round(float((ln / Y < short).mean()), 4) if len(ln) else 0.0,
           'long_share': round(float(ln[ln / Y >= long].sum() / ln.sum()), 4) if len(ln) and ln.sum() else 0.0}
    if axis is not None and len(ln):
        out['axis_share'] = round(float(ln[angle_off(ang, axis) <= axis_deg].sum() / ln.sum()), 4)
    return out


def sample(lines, step):
    pts = []
    for ln in lines:
        n = max(int(math.ceil(ln.length / step)), 1)
        pts += [ln.interpolate(i / n, normalized=True) for i in range(n + 1)]
    return pts


def boundary_lines(geom):
    out = []
    for p in polygons(geom):
        out += [LineString(p.exterior.coords)] + [LineString(r.coords) for r in p.interiors]
    return out


def dist_to(points, geom):
    if not points:
        return np.zeros(0)
    return shapely.distance(np.array(points, dtype=object), geom)


def pieces(geom):
    if geom.is_empty:
        return []
    return list(geom.geoms) if hasattr(geom, 'geoms') else [geom]


# ---- the checks --------------------------------------------------------------------------------------------------

def check(drawing, data, labels=None, repo='.'):
    """{'errors': [...], 'warnings': [...], 'measures': {...}}; each finding is (check, message, (u, v) or None)."""
    t, Y = data.tol, data.Y
    errors, warnings = list(drawing.errors), []
    m = {}
    E = lambda c, msg, at=None: errors.append((c, msg, at))
    W = lambda c, msg, at=None: warnings.append((c, msg, at))
    walls_all = drawing.walls + drawing.hidden
    wall_geom = shapely.union_all(walls_all) if walls_all else MultiLineString()
    floors = drawing.floors
    all_floor = shapely.union_all(list(floors.values())) if floors else Polygon()
    # coverage, spill, roofs; level 0 floor left out because it is drawn in `interiors` (shops, back passages) counts
    for k in data.levels:
        core, f = data.core[k], floors.get(k, Polygon())
        held = f.union(drawing.interiors) if k == 0 else f
        cov = core.intersection(held).area / core.area if core.area else 1.0
        spill = f.difference(shapely.union_all([data.ref[k], data.floor[k], data.context, data.excluded])
                             .buffer(t['spill_grow'] * Y))
        share = spill.area / f.area if f.area else 0.0
        big = max(pieces(spill), key=lambda g: g.area, default=None)
        roof = big.area / (Y * Y) if big is not None else 0.0
        m[f'L{k}'] = {'coverage': round(cov, 4), 'spill_share': round(share, 4), 'largest_spill_yalm2': round(roof, 2)}
        if cov < t['coverage_min']:
            miss = core.difference(held)
            big_miss = max(pieces(miss), key=lambda g: g.area, default=None)
            E('coverage', f'L{k}: {cov:.3f} of the core is drawn (want {t["coverage_min"]})',
              _at(big_miss))
        if share > t['spill_max']:
            E('spill', f'L{k}: {share:.3f} of the drawn floor is off the floor (max {t["spill_max"]})', _at(big))
        if roof > t['roof_max']:
            E('no roofs', f'L{k}: a {roof:.1f} yalm² piece of floor where the layers show no floor (max {t["roof_max"]})',
              _at(big))
    for k in floors:
        if k not in data.levels:
            E('levels', f'floor-L{k} is drawn but the data has no level {k}', _at(floors[k]))
    # walls on the edge
    edge_ref = shapely.union_all([*(b for g in data.walk.values() for b in boundary_lines(g)),
                                  *(b for g in data.floor.values() for b in boundary_lines(g)),
                                  *(b for g in data.ref.values() for b in boundary_lines(g))] or [LineString()])
    pts = sample(walls_all, t['sample_mu'])
    dw = dist_to(pts, edge_ref) / Y
    if data.ledge is not None and len(dw):                # a ledge (a height step over climb) is an edge too
        g = data.ledge.shape[0]
        xy = np.array([(p.x, p.y) for p in pts]) * g / 512.0
        c, r = np.clip(xy[:, 0].astype(int), 0, g - 1), np.clip(xy[:, 1].astype(int), 0, g - 1)
        dw = np.minimum(dw, data.ledge[r, c])
    if len(dw):
        m['walls_on_edge'] = {'p95': round(float(np.percentile(dw, 95)), 3), 'max': round(float(dw.max()), 3),
                              'points': len(dw)}
        if np.percentile(dw, 95) > t['wall_p95'] or dw.max() > t['wall_max']:
            worst = pts[int(np.argmax(dw))]
            E('walls on the edge', f'wall distance to the walkable edge p95 {np.percentile(dw, 95):.2f}, max '
              f'{dw.max():.2f} yalm (max p95 {t["wall_p95"]}, max {t["wall_max"]})', (worst.x, worst.y))
    # edge covered
    gaps = shapely.union_all([f['geometry'] for f in data.exits + data.doors] or [Polygon()]).buffer(t['door_near'] * Y)
    ref_pts, seam_skip = [], 0
    for k in data.levels:
        others = shapely.union_all([data.floor[j] for j in data.levels if j != k] or [Polygon()])
        others = others.buffer(t['seam'] * Y) if not others.is_empty else others
        for p in sample(boundary_lines(data.ref[k]), t['sample_mu']):
            if gaps.contains(p) or (not others.is_empty and others.contains(p)):
                seam_skip += 1
                continue
            ref_pts.append(p)
    # a closed shape in `interiors` (a room, a back passage) is bounded by its own outline: no wall needed round it
    cover = shapely.union_all([wall_geom, *boundary_lines(drawing.interiors)])
    de = dist_to(ref_pts, cover) / Y if not cover.is_empty else np.full(len(ref_pts), np.inf)
    if len(de):
        m['edge_covered'] = {'p95': round(float(np.percentile(de, 95)), 3), 'points': len(de), 'skipped': seam_skip}
        if np.percentile(de, 95) > t['edge_p95']:
            far = np.argsort(-de)[:1]
            E('edge covered', f'reference outline to the nearest drawn wall p95 {np.percentile(de, 95):.2f} yalm '
              f'(max {t["edge_p95"]})', (ref_pts[far[0]].x, ref_pts[far[0]].y))
    # rooms: each sub-area's floor drawn as a closed shape in `interiors`, and `interiors` kept to rooms and level-0 floor
    rooms = {}
    for sa, g in sorted(data.rooms.items()):
        core = g.buffer(-t['core'] * Y)
        share = core.intersection(drawing.interiors).area / core.area if core.area else 1.0
        rooms[str(sa)] = round(share, 3)
        if share < t['room_min']:
            E('rooms', f'sub-area {sa}: {share:.2f} of its floor is inside a closed shape in `interiors` (want '
              f'{t["room_min"]}): draw the room\'s own floor outline', _at(core.difference(drawing.interiors)))
    if rooms:
        m['rooms'] = rooms
    if not drawing.interiors.is_empty:
        allowed = shapely.union_all([*data.rooms.values(), data.floor.get(0, Polygon()), data.ref.get(0, Polygon()),
                                     data.excluded])
        out_i = drawing.interiors.difference(allowed.buffer(t['spill_grow'] * Y))
        share = out_i.area / drawing.interiors.area
        m['interiors_spill_share'] = round(share, 4)
        if share > t['room_spill_max']:
            E('rooms', f'{share:.2f} of the `interiors` shapes lie where there is no room or floor (max '
              f'{t["room_spill_max"]})', _at(max(pieces(out_i), key=lambda g: g.area, default=None)))
    # exits
    for f in data.exits:
        box = f['geometry']
        touch = box.intersects(all_floor)
        across = touch and blocked(box, f['properties'].get('dir'), wall_geom, all_floor, Y)
        if not touch or across:
            E('exits', f'{f["id"]} (to zone {f["properties"]["dest_zone"]}): '
              + ('no drawn floor touches it' if not touch else 'a wall runs across it'), _at(box))
    # doors
    for f in data.doors:
        box = f['geometry']
        near = any(box.distance(p) <= t['door_near'] * Y for p in drawing.doors)
        through = wall_geom.intersection(box).length / Y if not wall_geom.is_empty else 0.0
        if not near and through > t['door_gap']:
            E('doors', f'{f["id"]}: no door stencil within {t["door_near"]} yalm and a wall runs through it '
              f'({through:.1f} yalm)', _at(box))
    # markers
    slack = all_floor.buffer(t['marker_slack'] * Y)
    for f in data.markers:
        if not slack.contains(f['geometry']):
            E('markers', f'{f["id"]} is outside the drawn floor', _at(f['geometry']))
    # levels: level-0 walls under drawn upper floors must be hidden
    upper = shapely.union_all([g for k, g in floors.items() if k > 0] or [Polygon()]).buffer(-t['hidden_inset'] * Y)
    if not upper.is_empty and drawing.walls:
        under = shapely.union_all(drawing.walls).intersection(upper)
        for g in pieces(shapely.line_merge(under) if under.geom_type == 'MultiLineString' else under):
            if g.length / Y > t['hidden_max']:
                E('levels', f'a {g.length / Y:.1f} yalm wall under an upper floor is in `walls`, not `walls-hidden`',
                  _at(g))
    # stairs and tread counts
    has_note = bool(''.join(drawing.desc.get('stairs', [])).strip())
    counts = {r['id']: 0 for r in data.stairs}
    outside = 0
    for tr in drawing.treads:
        mid = tr.interpolate(0.5, normalized=True)
        a = math.degrees(math.atan2(tr.coords[-1][1] - tr.coords[0][1], tr.coords[-1][0] - tr.coords[0][0])) % 180
        hit = [r for r in data.stairs if r['geom'].buffer(t['tread_slack'] * Y).contains(mid)]
        if not hit:
            outside += 1
            continue
        r = hit[0]
        counts[r['id']] += 1
        if r['up'] is not None:
            off = float(angle_off(a, (r['up'] + 90) % 180, 180.0))
            if off > t['tread_angle']:
                E('stairs', f'tread at ({mid.x:.1f}, {mid.y:.1f}) in {r["id"]} is {off:.0f}° off across `up` '
                  f'(max {t["tread_angle"]})', (mid.x, mid.y))
    if outside:
        W('stairs', f'{outside} treads outside every stair region' + ('' if has_note else
          ' and no <desc> note in `stairs` says what shows them'), None)
    m['treads'] = {'drawn': len(drawing.treads), 'outside': outside, 'regions': len(data.stairs)}
    for r in data.stairs:
        stencil = any(r['geom'].buffer(t['tread_slack'] * Y).contains(p) for p in drawing.stair_stencils)
        across = extent_along(r['geom'], r['up'])
        want = min(r['treads'], int(across / t['tread_spacing_mu'])) if r['up'] is not None else r['treads']
        got = counts[r['id']]
        if got == 0 and not stencil:
            if not has_note:
                W('tread count', f'{r["id"]} ({r["treads"]} treads) is not drawn and no <desc> note says why',
                  _at(r['geom']))
        elif not stencil and want and abs(got - want) / want > t['tread_count_off']:
            W('tread count', f'{r["id"]}: {got} treads drawn, expected about {want}', _at(r['geom']))
    # over-detail and simplicity
    simp = simplicity(walls_all, Y, data.axes, drawing.wall_vertices or None, t['short_seg'], t['axis_deg'],
                      t['long_seg'])
    m['simplicity'] = simp
    if data.town and walls_all and simp['long_share'] < t['long_min']:
        W('long walls', f'{simp["long_share"]:.0%} of wall length is in straight runs of {t["long_seg"]} yalm or '
          f'more (want {t["long_min"]:.0%} in towns): rule long walls as single lines', None)
    # crossings: the street edge under an upper floor drawn in walls-hidden (SPEC 13 L7)
    from . import criteria as CR
    rows = CR.crossings(data.feats, data.edges, data.overlaps, drawing.floors, drawing.hidden, drawing.walls, Y)
    m['crossings'] = [{k: r[k] for k in ('id', 'cover', 'hidden', 'in_walls')} for r in rows]
    for r in rows:
        if r['hidden'] is not None and r['hidden'] < t['crossing_hidden']:
            W('crossings', f'the street edge under the upper floor at ({r["at"][0]}, {r["at"][1]}) is not in '
              f'`walls-hidden` ({r["hidden"]:.0%} of it is): draw it dashed under the bridge', tuple(r['at']))
    if simp['vertices_per_100_yalm'] > t['detail_vpm'] or simp['short_share'] > t['detail_short']:
        W('over-detail', f'{simp["vertices_per_100_yalm"]} wall vertices per 100 yalm (max {t["detail_vpm"]}), '
          f'{simp["short_share"]:.0%} of segments under {t["short_seg"]} yalm (max {t["detail_short"]:.0%})', None)
    # the floor nobody walks, listed for the decorator with its reason, and how much of it is drawn
    held = shapely.union_all([all_floor, drawing.interiors, *drawing.context, *drawing.water])
    m['not_walkable'] = [{'id': p['id'], 'level': p['level'], 'sub_area': p['sub_area'], 'area_yalm2': p['area'],
                          'at': _at(p['geom']), 'reason': p['reason'], 'note': p['note'], 'context': p['context'],
                          'drawn': round(p['geom'].intersection(held).area / p['geom'].area, 2)}
                         for p in data.unwalked]
    # labels
    if labels is not None:
        errors += label_errors(labels, data, drawing, repo)
        drawn = shapely.union_all([all_floor, drawing.interiors, drawing.buildings])
        for lab in labels:
            a = (lab.get('anchor') or {}).get('map')
            if not a or drawn.is_empty:
                continue
            gap = drawn.distance(Point(a)) / Y
            if gap > t['label_gap']:
                W('label anchor', f'{lab.get("id", "?")}: its anchor ({a[0]}, {a[1]}) is {gap:.1f} yalm from anything '
                  f'drawn (max {t["label_gap"]}): anchor it on what it names', (float(a[0]), float(a[1])))
    m['main_axis_deg'] = round(data.axes, 1)
    return {'errors': errors, 'warnings': warnings, 'measures': m}


def blocked(box, direction, walls, floor, Y):
    """A wall runs across the exit: inside the box, a wall run over 1 yalm long within 45° of square to the exit's
    direction (`dir`, world x/n), or, without a direction, walls that split the box's floor in two."""
    if walls.is_empty:
        return False
    inside = walls.intersection(box)
    if direction:
        dx, dy = direction[0], -direction[1]                 # world north is map up
        across = 0.0
        for ln in pieces(inside):
            for g in ([ln] if ln.geom_type == 'LineString' else list(getattr(ln, 'geoms', []))):
                c = np.asarray(g.coords)
                for a, b in zip(c[:-1], c[1:]):
                    d = b - a
                    n = np.hypot(*d)
                    if n and abs(d @ (dx, dy)) / n / math.hypot(dx, dy) < math.cos(math.radians(45)):
                        across += n
        return across / Y > 1.0
    inner = box.intersection(floor)
    cut = inner.difference(walls.buffer(0.05 * Y))
    return len([g for g in pieces(cut) if g.area > 0.05 * inner.area]) > 1


def extent_along(geom, up):
    if up is None:
        return 0.0
    a = math.radians(up)
    d = np.array([math.cos(a), math.sin(a)])
    c = np.asarray(geom.exterior.coords) if geom.geom_type == 'Polygon' else np.asarray(geom.envelope.exterior.coords)
    proj = c @ d
    return float(proj.max() - proj.min())


def _at(geom):
    if geom is None or geom.is_empty:
        return None
    p = geom.representative_point() if geom.geom_type in ('Polygon', 'MultiPolygon') else geom.centroid
    return (round(p.x, 2), round(p.y, 2))


def label_errors(labels, data, drawing, repo='.'):
    """Labels pass validate.py (as written into `generated`), carry a source `note`, and cross no `walls` line."""
    from . import compose as C
    from .draw import label_box
    out = []
    v = C.ornament_validator(os.path.realpath(os.path.join(repo, C.VALIDATE)))
    tokens = C.load_tokens(repo)
    names = C.zone_namer(repo)
    walls = shapely.union_all(drawing.walls) if drawing.walls else None
    seen = set()
    for lab in labels:
        lid = lab.get('id', '?')
        if lid in seen:
            out.append(('labels', f'duplicate label id {lid}', None))
        seen.add(lid)
        bare = {k: v2 for k, v2 in lab.items() if k != 'note'}        # the note is drawcheck's, not the ornament's
        for e in v.iter_errors(C.agent_ornament(bare)):
            out.append(('labels', f'{lid}: {e.message}', None))
        if not str(lab.get('note', '')).strip():
            out.append(('labels', f'{lid}: no `note` saying where its name comes from', None))
        r = label_box(lab, data.frame, tokens, names)
        if r is not None and walls is not None and r.intersects(walls):
            out.append(('labels', f'{lid}: its box crosses a `walls` line', _at(r)))
    return out


# ---- reports and crops -------------------------------------------------------------------------------------------

def crop(drawing, data, at, path, size=24.0, px=768):
    """A crop around `at` (map units): the surveyor's floor grey, the reference outline dashed, the drawn floor blue,
    walls red, hidden walls orange dashed. Rendered with rsvg-convert."""
    import subprocess
    import tempfile
    u0, v0 = at[0] - size / 2, at[1] - size / 2

    def d_of(geom):
        out = []
        for p in polygons(geom):
            for r in [p.exterior, *p.interiors]:
                out.append('M' + ' L'.join(f'{x:.3f},{y:.3f}' for x, y in r.coords) + 'Z')
        return ' '.join(out)

    def d_lines(lines):
        return ' '.join('M' + ' L'.join(f'{x:.3f},{y:.3f}' for x, y in ln.coords) for ln in lines)
    w = size / px
    body = ''.join(f'<path d="{d_of(g)}" fill="#ccc" fill-rule="evenodd"/>' for g in data.floor.values())
    body += ''.join(f'<path d="{d_of(g)}" fill="none" stroke="#777" stroke-width="{2 * w}" '
                    f'stroke-dasharray="{6 * w}"/>' for g in data.ref.values())
    body += ''.join(f'<path d="{d_of(g)}" fill="#3a6fd8" fill-opacity="0.25" fill-rule="evenodd"/>'
                    for g in drawing.floors.values())
    body += f'<path d="{d_lines(drawing.walls)}" fill="none" stroke="#d22" stroke-width="{3 * w}"/>'
    body += (f'<path d="{d_lines(drawing.hidden)}" fill="none" stroke="#e80" stroke-width="{3 * w}" '
             f'stroke-dasharray="{8 * w}"/>')
    body += f'<circle cx="{at[0]}" cy="{at[1]}" r="{10 * w}" fill="none" stroke="#000" stroke-width="{2 * w}"/>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{px}" height="{px}" viewBox="{u0} {v0} {size} {size}">'
           f'<rect x="{u0}" y="{v0}" width="{size}" height="{size}" fill="#fff"/>{body}</svg>')
    with tempfile.TemporaryDirectory() as d:
        src = os.path.join(d, 'c.svg')
        with open(src, 'w') as fh:
            fh.write(svg)
        subprocess.run(['rsvg-convert', '-w', str(px), '-h', str(px), src, '-o', path], check=True)


def report_md(res):
    lines = [f'# drawcheck: {"pass" if not res["errors"] else "FAIL"}', '',
             f'{len(res["errors"])} errors, {len(res["warnings"])} warnings.', '']
    for title, key in (('Errors', 'errors'), ('Warnings', 'warnings')):
        if res[key]:
            lines.append(f'## {title}')
            lines.append('')
            for f in res[key]:
                at = f' at ({f["at"][0]:.1f}, {f["at"][1]:.1f})' if f.get('at') else ''
                crop_note = f' [crop]({f["crop"]})' if f.get('crop') else ''
                lines.append(f'- **{f["check"]}**: {f["message"]}{at}{crop_note}')
            lines.append('')
    nw = res['measures'].get('not_walkable') or []
    if nw:
        lines += ['## Floor nobody walks', '', 'Floor the layers show that is not walkable. It is floor: draw it '
                  '(the way past an exit in `context`). The decorator explains each one later.', '',
                  '| piece | level | room | yalm² | at | drawn | reason |', '|---|---|---|---|---|---|---|']
        lines += [f'| {p["id"]} | {p["level"]} | {p["sub_area"] or ""} | {p["area_yalm2"]} | '
                  f'{tuple(round(v) for v in p["at"]) if p["at"] else ""} | {p["drawn"]:.0%} | {p["reason"]} |'
                  for p in nw]
        lines.append('')
    lines += ['## Measures', '', '```json', json.dumps(res['measures'], indent=1, sort_keys=True), '```', '']
    return '\n'.join(lines)


GEOMETRY = ('structure', 'coverage', 'spill', 'no roofs', 'levels', 'walls on the edge', 'edge covered', 'exits', 'doors',
            'markers', 'stairs', 'rooms')


def preview_check(bundle, folder, repo='.'):
    """The free geometry check of `compose --preview` (SPEC 18): drawcheck's geometry errors on folder/out/drawing.svg,
    as text lines. Not a round: nothing is logged or written, and there are no crops or warnings."""
    res = check(read_drawing(os.path.join(folder, 'out', 'drawing.svg'), repo), Data(bundle), None, repo)
    errs = [(c, msg, at) for c, msg, at in res['errors'] if c in GEOMETRY]
    lines = [f'geometry check (free, not a drawcheck round): {len(errs)} errors']
    lines += [f'- {c}: {msg}' + (f' at ({at[0]:.1f}, {at[1]:.1f})' if at else '') for c, msg, at in errs]
    return lines


class RoundLimit(SystemExit):
    """The agent has used its drawcheck rounds (sandbox.ROUNDS)."""


def run(bundle, folder=None, repo='.', tol=None, crops=True, count=True):
    """Check folder/out/drawing.svg and labels.json; write folder/drawcheck.json, .md and the error crops.

    With `count` (the agent's runs) the run is a round: it is appended to folder/drawcheck.log, and a run past the
    limit is refused before anything is checked. agent-out and check run it with count=False."""
    from . import sandbox
    t0 = time.time()
    folder = folder or os.path.join(bundle.root, 'agent-in')
    if count:
        used = sandbox.rounds_used(folder)
        if used >= sandbox.ROUNDS:
            raise RoundLimit(f'drawcheck: all {sandbox.ROUNDS} rounds are used ({used} runs in '
                             f'{os.path.join(folder, sandbox.RUN_LOG)}). Finish with the drawing as it is and write '
                             'what is left in out/notes.md.')
        with open(os.path.join(folder, sandbox.RUN_LOG), 'a') as fh:
            fh.write(f'{time.strftime("%Y-%m-%dT%H:%M:%S")} round {used + 1} of {sandbox.ROUNDS}\n')
    data = Data(bundle, tol)
    drawing = read_drawing(os.path.join(folder, 'out', 'drawing.svg'), repo)
    lp = os.path.join(folder, 'out', 'labels.json')
    labels = None
    if os.path.exists(lp):
        with open(lp) as fh:
            doc = json.load(fh)
        labels = doc.get('labels', []) if isinstance(doc, dict) else doc
    raw = check(drawing, data, labels, repo)
    res = {'errors': [], 'warnings': [], 'measures': raw['measures'], 'tolerances': data.tol}
    for key in ('errors', 'warnings'):
        for i, (c, msg, at) in enumerate(raw[key]):
            f = {'check': c, 'message': msg, 'at': list(at) if at else None}
            if crops and at:
                rel = os.path.join('views', 'drawcheck', f'{key[0]}{i:02d}-{c.replace(" ", "-")}.png')
                os.makedirs(os.path.join(folder, 'views', 'drawcheck'), exist_ok=True)
                crop(drawing, data, at, os.path.join(folder, rel))
                f['crop'] = rel
            res[key].append(f)
    res['passed'] = not res['errors']
    with open(os.path.join(folder, 'drawcheck.json'), 'w') as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
    with open(os.path.join(folder, 'drawcheck.md'), 'w') as fh:
        fh.write(report_md(res))
    bundle.log('drawcheck', t0, errors=len(res['errors']), warnings=len(res['warnings']))
    return res
