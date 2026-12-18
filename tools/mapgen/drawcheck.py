"""`drawcheck` (SPEC.md 9.3): the cartographer's drawing.svg against the data. Our own code. Labels are the
decorator's (decorcheck).

python -m tools.mapgen drawcheck <map> [--dir D] checks D/out/drawing.svg (D defaults to
<work root>/runs/<zone>/map<N>/agent-in) and writes D/drawcheck.json, a short D/drawcheck.md (one line per problem with its place),
D/drawcheck-details.md (the measures and the floor nobody walks) and a crop for every problem with a place in
D/views/drawcheck/. Errors stop agent-out and compose; warnings go to the report. Nothing here reads Spalose's art.

Geometry is compared per level with the surveyor's floor (SPEC 18: the walkable area of walkable.geojson plus the floor
nobody walks of extract/floor.geojson, less what the cartographer's `exclude` notes take out and the vehicles' decks
the trim marks as scenery), through two derived
shapes, so a simplified drawing passes and a trace is not required: the core (the floor eroded by CORE yalm) and the
reference outline (closed at CLOSE yalm, holes under HOLE yalm² filled). A wall on a step of the extracted height maps
(over RAISE yalm, outside rooms) counts as on the edge. The drawing holds walls and floors only (`walls and floors`,
`empty rooms`), leaves an opening at every door (a room's outline in `interiors` is open at its doors and nowhere
else: close_at_doors), and has a line where a cliff edge or walkway drops suddenly to another
level beside or under it (`ledges`, SPEC 18). All tolerances are in yalm, converted with the frame's `s` (map units per
yalm). TOL holds them; build step 2 calibrated them on 245 (docs/mapgen/SPEC.md 9.3).
"""
import json
import math
import os
import re
import shutil
import time

import numpy as np
import shapely
from lxml import etree
from shapely.geometry import LineString, MultiLineString, Point, Polygon

from . import layout as LY
from .bundle import polygons, read_geojson, union

SVG_NS = 'http://www.w3.org/2000/svg'
XLINK = '{http://www.w3.org/1999/xlink}href'
GROUPS_FIXED = ['context', 'interiors', 'buildings', 'walls', 'walls-hidden', 'doors', 'decorations']
STAIRS = 'stairs are the decorator\'s (decor.svg, SPEC 20): a height change with no wall is plain floor here'
NOT_OURS = {'doors': 'door symbols', 'buildings': 'blocks, posts, signs and porches', 'decorations': 'decor'}
WATER = 'water is the decorator\'s (decor.svg, SPEC 23): draw only the floor and walkways over it'
SHAPES = {'path', 'polygon', 'polyline', 'line', 'rect', 'circle', 'ellipse'}
ALLOWED = SHAPES | {'g', 'use', 'desc', 'title'}
FORBIDDEN = {'image', 'foreignObject', 'script', 'style', 'iframe', 'video', 'audio', 'a', 'text', 'filter', 'pattern',
             'mask', 'clipPath', 'linearGradient', 'radialGradient', 'font', 'font-face'}
TOKENS_CSS = 'docs/style/tokens.css'
TOKENS = 'docs/style/tokens.json'
MARKERS_REQUIRED = ('homepoint', 'waypoint', 'survival')
EDGE_AT = (1.5, 2.0, 2.5, 3.0)                  # yalm: the shares of the edge within these of a wall (calibration)
DETAILS = 'drawcheck-details.md'                # the measures and the floor nobody walks, read on demand

# Tolerances in yalm (lengths), yalm² (areas) or shares. Calibrated in build step 2 (see the module docstring).
TOL = {
    'core': 0.5, 'close': 1.5, 'hole': 9.0,
    'coverage_min': 0.97,
    'spill_grow': 1.0, 'spill_max': 0.02, 'roof_max': 4.0,
    'wall_p95': 1.0, 'wall_max': 2.5,
    'edge_p95': 2.0,          # 1.5 until the 2026-12-16 calibration on 230, 235, 245 and 246 (SPEC 22)
    'door_near': 1.0, 'door_gap': 0.5,
    'marker_slack': 0.5,
    'hidden_inset': 0.1, 'hidden_max': 1.0,
    'detail_vpm': 40.0, 'detail_short': 0.10, 'short_seg': 1.0,
    'long_seg': 8.0, 'long_min': 0.5, 'crossing_hidden': 0.5,
    'axis_deg': 2.0,
    'sample_mu': 0.5, 'seam': 1.0,
    'room_min': 0.85, 'room_spill_max': 0.10,
    'raise': 0.5,                                 # a height step over this, outside rooms, may carry a line (SPEC 18)
    'room_inset': 1.0, 'room_line': 1.0,          # a line this far inside a room, and longer than this, is furniture
    'ledge_width': 1.8, 'ledge_near': 2.0, 'ledge_min': 2.0,
    'ledge_post': 9.0, 'ledge_porch': 60.0,       # yalm²: a raised piece this small is a post or sign; a porch roof
}


# ---- SVG geometry ------------------------------------------------------------------------------------------------

_NUM = r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?'


def path_rings(d, curve_steps=8):
    """Subpaths of an SVG path `d` as (points, closed). Curves are flattened, each to `curve_steps` pieces, an arc to
    4 * curve_steps a full turn (with curve_steps 1, every curve or arc is its one chord)."""
    out, pts, closed = [], [], False
    x = y = sx = sy = 0.0
    last_ctrl = None

    def flush():
        nonlocal pts, closed
        if len(pts) >= 2:
            out.append((pts, closed))
        pts, closed = [], False

    for cmd, v in LY.path_commands(d):
        if cmd in 'Zz':
            closed = True
            x, y = sx, sy
            flush()
            last_ctrl = None
            continue
        rel = cmd.islower()
        c = cmd.upper()
        if c == 'M':
            flush()
            x, y = (x + v[0], y + v[1]) if rel else v
            sx, sy = x, y
            pts = [(x, y)]
            last_ctrl = None
            continue
        if not pts:                                       # drawn on from where the last subpath closed
            pts = [(x, y)]
        if c == 'L':
            x, y = (x + v[0], y + v[1]) if rel else v
            pts.append((x, y))
        elif c == 'H':
            x = x + v[0] if rel else v[0]
            pts.append((x, y))
        elif c == 'V':
            y = y + v[0] if rel else v[0]
            pts.append((x, y))
        elif c == 'A':
            end = (x + v[5], y + v[6]) if rel else (v[5], v[6])
            pts += LY.arc_points((x, y), [*v[:5], *end], 4 * curve_steps) if curve_steps > 1 else [end]
            x, y = end
        else:
            if rel:
                v = [t + (x if k % 2 == 0 else y) for k, t in enumerate(v)]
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


def element_rings(el, curve_steps=8):
    """(points, closed) rings of a shape element, in its own coordinates. With curve_steps 1, curves as the points they
    are drawn with: an arc's ends, an oval's four quarters."""
    tag = etree.QName(el).localname
    f = lambda k, d=0.0: float(el.get(k, d))
    if tag == 'path':
        return path_rings(el.get('d', ''), curve_steps)
    if tag in ('polygon', 'polyline'):
        v = [float(t) for t in re.findall(_NUM, el.get('points', ''))]
        pts = list(zip(v[0::2], v[1::2]))
        return [(pts, tag == 'polygon')] if len(pts) >= 2 else []
    if tag == 'line':
        return [([(f('x1'), f('y1')), (f('x2'), f('y2'))], False)]
    if tag == 'rect':
        x, y, w, h = f('x'), f('y'), f('width'), f('height')
        rx, ry = f('rx', el.get('ry', 0)), f('ry', el.get('rx', 0))       # one given stands for both
        rx, ry = min(rx, w / 2), min(ry, h / 2)
        if rx > 0 and ry > 0:
            arc = f'a{rx!r},{ry!r} 0 0 1 '
            return path_rings(f'M{x + rx!r},{y!r} H{x + w - rx!r} {arc}{rx!r},{ry!r} V{y + h - ry!r} {arc}{-rx!r},{ry!r} '
                              f'H{x + rx!r} {arc}{-rx!r},{-ry!r} V{y + ry!r} {arc}{rx!r},{-ry!r} Z', curve_steps)
        return [([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], True)]
    if tag in ('circle', 'ellipse'):
        cx, cy = f('cx'), f('cy')
        rx = f('r') if tag == 'circle' else f('rx')
        ry = f('r') if tag == 'circle' else f('ry')
        t = np.linspace(0, 2 * np.pi, 4 * curve_steps + 1)[:-1]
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
        self.doors = []           # Points of <use href="#rm-door">
        self.interiors = Polygon()  # the closed shapes in `interiors` (shops, floor behind doors)
        self.buildings = Polygon()  # the closed shapes in `buildings`
        self.context = []           # the filled shapes in `context`
        self.shapes = []            # (group, element id or tag, geometry, closed) of every ring outside the walls
        self.open_at_doors = {}     # index in shapes -> the line of a room outline open only at doors (close_at_doors)
        self.uses = []              # (group, stencil, Point) of every <use>
        self.groups = []
        self.errors = []
        self.wall_vertices = 0
        self.plain = []             # area layout: the walls by the points they are drawn with, curves as chords
        self.root = None            # the document in map units, its layers as top-level groups (layout.read)
        self.px = False             # drawn in the area layout: its reports and messages are in px
        self.whole = [0, 0]         # area layout: coordinates on whole px, all coordinates


def put(at, px):
    """A point or box (map units) in the drawing's own space: px for the area layout."""
    return LY.px_box(at) if px else at


def _cls(el):
    return (el.get('class') or '').split()


def css_classes(repo='.'):
    with open(os.path.join(repo, TOKENS_CSS), encoding='utf-8') as fh:
        return set(re.findall(r'\.(rm-[A-Za-z0-9_-]+)', fh.read()))


def stencil_anchors(repo='.'):
    """{name: (ax, ay)}: each stencil's anchor in map units (anchor_px / 4), the offset from a <use>'s x, y to the
    point it is placed at."""
    with open(os.path.join(repo, TOKENS), encoding='utf-8') as fh:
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


def validate_elements(root, err, repo='.'):
    """The element rules of SPEC 9.2 for a drawing.svg or decor.svg: allowed tags, unique ids, no events, inline
    styles, effects or transforms (except on <use>), token stencils and token classes only. Returns {id: element}."""
    classes, stencils = css_classes(repo), set(stencil_anchors(repo))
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
                err(('structure', f'transform on <{tag}> (write its coordinates out)', None))
        for c in _cls(el):
            if c not in classes:
                err(('structure', f'class {c!r} on <{tag}> is not in tokens.css', None))
    return ids


def read_drawing(path, repo='.'):
    """Parse drawing.svg into a Drawing, collecting the structure errors (SPEC 9.3)."""
    d = Drawing()
    err = d.errors.append
    try:
        doc = LY.read(path)
    except (etree.XMLSyntaxError, OSError) as e:
        err(('structure', f'drawing.svg does not parse: {e}', None))
        return d
    root = d.root = doc.root
    d.px, d.whole = doc.px, doc.whole
    if etree.QName(root).localname != 'svg':
        err(('structure', 'the root element is not <svg>', None))
        return d
    vb = [float(t) for t in re.findall(_NUM, root.get('viewBox', ''))]
    if vb != [0, 0, 512, 512]:
        err(('structure', f'viewBox must be "0 0 2048 2048", is {root.get("viewBox")!r}', None))
    anchors = stencil_anchors(repo)
    validate_elements(doc.source, err, repo)
    d.errors += doc.errors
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
    for gid, why in (('stairs', STAIRS), ('water', WATER)):
        if gid in names:
            if gid == 'stairs' or any(isinstance(c.tag, str) for g in top if g.get('id') == gid for c in g):
                err(('structure', f'a `{gid}` group: {why}', None))  # an empty `water` group, as drawings before
            names = [n for n in names if n != gid]                 # SPEC 23 had, is dropped silently
            top = [g for g in top if g.get('id') != gid]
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
        for el in g.iter():
            if not isinstance(el.tag, str):
                continue
            tag = etree.QName(el).localname
            if tag == 'use':
                name = (el.get('href') or el.get(XLINK) or '')[4:]
                d.uses.append((gid, name, use_point(el, anchors.get(name, (0.0, 0.0)))))
                if name == 'door':
                    d.doors.append(use_point(el, anchors.get(name, (0.0, 0.0))))
                elif name == 'stairs':
                    err(('structure', f'a stairs stencil in `{gid}`: {STAIRS}', None))
                continue
            if tag not in SHAPES:
                continue
            if 'rm-m-step' in _cls(el):
                err(('structure', f'{el.get("id") or tag} in `{gid}` is drawn as a step: {STAIRS}', None))
                continue
            try:
                rings = element_rings(el)
            except ValueError as e:
                err(('structure', f'{gid}: {e}', None))
                continue
            if gid not in ('walls', 'walls-hidden'):
                name = el.get('id') or tag
                for pts, closed in rings:
                    g = area_of([(pts, True)]) if closed else LineString(pts)
                    if not g.is_empty:
                        d.shapes.append((gid, name, g, closed))
            if gid and gid.startswith('floor-L'):
                lev = int(gid[7:])
                a = area_of(rings, el.get('fill-rule', 'evenodd') != 'nonzero')
                d.floors[lev] = d.floors.get(lev, Polygon()).union(a)
            elif gid in ('walls', 'walls-hidden'):
                ls = lines_of(rings)
                (d.walls if gid == 'walls' else d.hidden).extend(ls)
                if d.px:                                  # an oval is one simple shape, not 32 short walls
                    rings = element_rings(el, 1)
                    d.plain += lines_of(rings)
                d.wall_vertices += sum(len(pts) for pts, _ in rings)
            elif gid in ('interiors', 'buildings'):
                a = area_of([r for r in rings if r[1]], True)
                setattr(d, gid, getattr(d, gid).union(a))
            elif gid == 'context':
                d.context.append(area_of([r for r in rings if r[1]], el.get('fill-rule', 'evenodd') != 'nonzero'))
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
    (extract/floor.geojson), less what the cartographer's `exclude` notes take out and the vehicles' decks (boxes the
    trim marks as scenery, SPEC 23). Coverage, spill and the edge are
    measured on it; the walkable area stays for levels, exits and doors. Without floor.geojson, floor is the walkable
    area."""

    def __init__(self, bundle, tol=None):
        from . import notes as N
        self.tol = t = {**TOL, **(tol or {})}
        self.frame = bundle.frame()
        self.Y = Y = self.frame['s']                      # map units per yalm
        feats = bundle.read_features('geometry', 'walkable.geojson')
        from .extract import read_trim, vehicles
        ex_sa, ex_boxes, ex_feats = N.excluded(bundle)
        ex_boxes += [op['box'] for op in vehicles(read_trim(bundle))]
        cut = shapely.union_all([shapely.box(*b) for b in ex_boxes] or [Polygon()])
        less = lambda g: g.difference(cut) if not cut.is_empty else g
        self.levels = sorted({f['properties']['level'] for f in feats if f['properties']['kind'] == 'walkable'})
        self.walk = {k: less(union([f for f in feats if f['properties']['level'] == k], {'walkable'}))
                     for k in self.levels}
        self.rooms = {}                                   # sub-area id -> its floor (kind interior and its unreached floor)
        self.room_parts = []                              # (floor, lowest, highest) of each piece of room floor
        self.excluded = cut                               # what the notes take out: boxes and excluded rooms
        for f in feats:
            if f['properties']['kind'] == 'interior':
                sa = f['properties'].get('sub_area')
                if sa in ex_sa:
                    self.excluded = self.excluded.union(f['geometry'])
                    continue
                self.rooms[sa] = self.rooms.get(sa, Polygon()).union(less(f['geometry']))
                self.room_parts.append((less(f['geometry']), *f['properties'].get('h', (-math.inf, math.inf))))
        self.unwalked = unwalked(bundle, ex_sa, cut, N.floor_reasons(bundle))
        self.floor = dict(self.walk)
        self.context = Polygon()                          # the way past exits and water: allowed, never required
        for p in self.unwalked:
            if p['context'] or p['water']:
                self.context = self.context.union(p['geom'])
            elif p['sub_area'] is not None:
                self.rooms[p['sub_area']] = self.rooms.get(p['sub_area'], Polygon()).union(p['geom'])
                self.room_parts.append((p['geom'], *p['h']))
            elif p['level'] in self.floor:
                self.floor[p['level']] = self.floor[p['level']].union(p['geom'])
        self.core = {k: g.buffer(-t['core'] * Y) for k, g in self.floor.items()}
        self.required = [k for k in self.levels if self.core[k].area]   # a level with no core needs no drawing
        r = t['close'] * Y / 2
        self.ref = {k: fill_holes(g.buffer(r, join_style='mitre').buffer(-r, join_style='mitre').union(g),
                                  t['hole'] * Y * Y) for k, g in self.floor.items()}
        ff = bundle.read_features('geometry', 'features.geojson')
        self.exits = [f for f in ff if f['properties']['kind'] == 'zone_line' and f['properties'].get('dest_zone')]
        self.doors = [f for f in ff if f['properties']['kind'] == 'door' and f['id'] not in ex_feats]
        self.markers = [f for f in ff if f['properties']['kind'] == 'marker'
                        and any(k in f['properties'].get('marker', '') for k in MARKERS_REQUIRED)]
        self.axes = main_axes(shapely.union_all(list(self.ref.values())) if self.ref else Polygon())
        self.climb = self.frame['params']['climb']
        layers = layer_heights(bundle)
        self.ledge = ledge_distance(layers, t['raise'], Y, self.room_parts, self.climb)
        self.layers = layers
        self.heights = level_heights(bundle, self.levels, layers, self.unwalked, self.climb)
        self.drops = {}                                   # level -> (edge points needing a line, their drops): `ledges`
        from . import structure as ST
        self.feats = feats
        self.edges = (bundle.read_features('geometry', 'edges.geojson') if bundle.exists('geometry', 'edges.geojson')
                      else [])
        self.overlaps = ST.overlaps(feats, self.edges)
        self.town = self.frame['params'].get('theme_kind') in ('town', 'dungeon')


def unwalked(bundle, ex_sa=(), cut=Polygon(), reasons=()):
    """The surveyor's floor that nobody walks (extract/floor.geojson), less excluded rooms and boxes, as dicts with
    id, geom, level, sub_area, context, water, area (yalm²) and reason. A `floor` note covering a piece gives its reason."""
    from .extract import FLOOR
    path = os.path.join(bundle.extract, FLOOR)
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
                    'h': pr.get('h') or [-math.inf, math.inf], 'context': pr['context'],
                    'water': pr.get('water', False), 'area': round(g.area / (Y * Y), 1), 'reason': reason, 'note': note})
    return out


def layer_heights(bundle):
    """The extracted layer height maps (SPEC 16) as arrays of yalm, NaN where a layer shows nothing."""
    from . import imgio
    folder = bundle.extract
    names = sorted(n[:-len('.json')] for n in (os.listdir(folder) if os.path.isdir(folder) else [])
                   if n.startswith('heightmap.') and n.endswith('.json'))
    return [imgio.read_height(folder, n)[0] for n in names]


def grid_mask(geom, size):
    """(size, size) bool: the height-grid pixels whose centre lies in geom (map units)."""
    from .compose import poly_mask
    return poly_mask(geom, size) if not geom.is_empty else np.zeros((size, size), bool)


def ledge_distance(layers, least, Y, rooms=(), climb=1.0):
    """Distance in yalm, on the height grid, to the nearest height step over `least` in any layer height map (or to the
    edge of what it shows): a wall drawn on a ledge, or a line on a raise, is on an edge (SPEC 18). Steps inside a
    room at the room's height are its furniture and do not count. None without layers."""
    from scipy import ndimage
    if not layers:
        return None
    size = layers[0].shape[0]
    inside = [(grid_mask(g.buffer(-0.5 * Y), size), lo - climb, hi + climb) for g, lo, hi in rooms]
    step = np.zeros(layers[0].shape, bool)
    for h in layers:
        f = np.where(np.isfinite(h), h, -1e4)
        m = np.zeros(h.shape, bool)
        low = f.copy()                                    # the lower side of the step at each pixel
        for axis in (0, 1):
            a = [slice(None)] * 2
            b = [slice(None)] * 2
            a[axis], b[axis] = slice(1, None), slice(None, -1)
            a, b = tuple(a), tuple(b)
            m[a] |= np.abs(f[a] - f[b]) > least
            low[a] = np.minimum(low[a], f[b])
        for room, lo, hi in inside:
            m &= ~(room & (low >= lo) & (low <= hi))
        step |= m
    return ndimage.distance_transform_edt(~step) * (512.0 / size) / Y


def level_heights(bundle, levels, layers, unwalked, climb):
    """{level: (its floor's heights in yalm, the same where a layer shows that floor from above)} on the height grid,
    NaN elsewhere, for `ledges`. From the level height maps of the map's folder (or the cache's heights/), with the
    floor nobody walks read from the layers. A level without a height map is left out."""
    from . import imgio
    out = {}
    for k in levels:
        if imgio.sidecar(bundle.zone, f'heightmap.L{k}') is not None:
            h = imgio.read_height(bundle.zone, f'heightmap.L{k}')[0]
        elif bundle.exists('heights', f'L{k}.npy'):
            h = np.load(bundle.path('heights', f'L{k}.npy'))
        else:
            continue
        same = [a for a in layers if a.shape == h.shape]
        for p in unwalked:
            if p['level'] != k or p['sub_area'] is not None or p['context'] or p['water']:
                continue
            m = grid_mask(p['geom'], h.shape[0])
            for a in same:
                h = np.where(m & ~np.isfinite(h) & (a >= p['h'][0] - climb) & (a <= p['h'][1] + climb), a, h)
        seen = np.zeros(h.shape, bool) if same else np.isfinite(h)
        for a in same:
            seen |= np.abs(a - h) <= climb
        out[k] = (h, np.where(seen, h, np.nan))
    return out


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


def stretches(points, dist, far, step, Y, join=2.0):
    """Every stretch of uncovered edge: the far points chained wherever two lie within `join` yalm, each stretch with
    its box (map units), length and largest distance (yalm), longest first. A drawing that misses edge in many places
    learns every place, not just the worst point."""
    from scipy.sparse import csgraph, coo_matrix
    from scipy.spatial import cKDTree
    idx = np.nonzero(far)[0]
    if not len(idx):
        return []
    xy = np.array([(points[i].x, points[i].y) for i in idx])
    pairs = cKDTree(xy).query_pairs(join * Y, output_type='ndarray')
    graph = coo_matrix((np.ones(len(pairs)), (pairs[:, 0], pairs[:, 1])), shape=(len(idx), len(idx)))
    n, lab = csgraph.connected_components(graph, directed=False)
    out = []
    for k in range(n):
        sel = lab == k
        b = xy[sel]
        out.append({'box': [round(float(v), 1) for v in (*b.min(0), *b.max(0))],
                    'at': [round(float(v), 1) for v in b.mean(0)],
                    'length_yalm': round(float(sel.sum() * step / Y), 1),
                    'max_yalm': round(float(dist[idx[sel]].max()), 1)})
    return sorted(out, key=lambda s: (-s['length_yalm'], s['box']))


def pieces(geom):
    if geom.is_empty:
        return []
    return list(geom.geoms) if hasattr(geom, 'geoms') else [geom]


# ---- rooms and ledges (SPEC 18) ----------------------------------------------------------------------------------

def drops(data, k, pts):
    """For points on the edge of level k's floor: how far (yalm) the floor drops there to another level beside or under
    it, 0 where it does not need a line. It needs none where the drop is within the climb, where floor of another level
    or a room joins at the edge's own height (a stair, a ramp, an upper walkway), where no layer shows the floor, where
    the layer that shows it has a wall there instead of the drop, where the floor is a strip under `ledge_width` (the
    rim of a roof), and round a small object (`small_pieces`)."""
    from scipy import ndimage
    out = np.zeros(len(pts))
    if not len(pts) or k not in data.heights or not np.isfinite(data.heights[k][1]).any():
        return out
    t, Y = data.tol, data.Y
    h = data.heights[k][1]
    size = h.shape[0]
    px = size / 512 * Y                                   # pixels per yalm
    xy = np.array([(p.x, p.y) for p in pts]) * size / 512
    c, r = (np.clip(xy[:, i].astype(int), 0, size - 1) for i in (0, 1))
    dist, (iy, ix) = ndimage.distance_transform_edt(~np.isfinite(h), return_indices=True)
    own = np.where(dist[r, c] <= (t['seam'] + t['close'] / 2) * px, h[iy[r, c], ix[r, c]], np.nan)
    n = int(math.ceil(t['seam'] * px))
    oy, ox = np.mgrid[-n:n + 1, -n:n + 1]
    near = np.hypot(oy, ox) <= t['seam'] * px + 0.5
    rows, cols = np.clip(r[:, None] + oy[near], 0, size - 1), np.clip(c[:, None] + ox[near], 0, size - 1)
    # seen from above: in a layer that shows this floor, the surface falls away here (or the layer ends)
    layers = [a for a in data.layers if a.shape == h.shape]
    open_ = np.full(rows.shape, not layers)
    for a in layers:
        shows = np.abs(a[iy[r, c], ix[r, c]] - own) <= data.climb
        open_ |= shows[:, None] & ~(a[rows, cols] >= own[:, None] - data.climb)
    joined = np.zeros(len(pts), bool)
    for j, (other, _) in data.heights.items():
        if j == k or other.shape != h.shape:
            continue
        d = own[:, None] - other[rows, cols]
        joined |= (np.abs(d) <= data.climb).any(axis=1)
        out = np.maximum(out, np.where(np.isfinite(d) & open_, d, 0.0).max(axis=1))
    arr = np.array(pts, dtype=object)
    for g, lo, hi in data.room_parts:
        joined |= (own >= lo - data.climb) & (own <= hi + data.climb) & (shapely.distance(arr, g) <= t['seam'] * Y)
    # how wide the floor is, on the height map: the outline has notches where a canopy or a rail stands on it
    w, shut = t['ledge_width'] * px / 2, 0.5 * px
    far = ndimage.distance_transform_edt
    floor = far(far(~np.isfinite(data.heights[k][0])) <= shut) > shut           # cracks closed
    core = far(floor) >= w
    thin = far(~core)[r, c] > w + t['seam'] * px if core.any() else np.ones(len(pts), bool)
    out = np.where(joined | thin | (out <= data.climb), 0.0, out)
    for g in small_pieces(data, k, arr, joined):
        out[shapely.distance(arr, g) <= (t['seam'] + t['close'] / 2) * Y] = 0.0
    return out


def small_pieces(data, k, pts, joined):
    """The pieces of level k's floor that are objects, not a walkway or a cliff: under `ledge_post` yalm² (a post, a
    sign), or under `ledge_porch` and either over a door (a porch roof) or joined to no other floor at its height."""
    t, Y = data.tol, data.Y
    out = []
    for g in polygons(data.floor[k].buffer(0.25 * Y)):
        area = g.area / (Y * Y)
        if area >= t['ledge_porch']:
            continue
        on = shapely.distance(pts, g) <= t['seam'] * Y
        if (area < t['ledge_post'] or not joined[on].any()
                or any(f['geometry'].intersection(g).area >= 0.5 * f['geometry'].area for f in data.doors)):
            out.append(g)
    return out


def ledges(drawing, data, gaps, E):
    """Every edge where a floor drops by more than the climb to another level has a line within `ledge_near` yalm of
    it, solid (`walls`) or dashed (`walls-hidden`): one error per stretch without one."""
    t, Y = data.tol, data.Y
    lines = [*drawing.walls, *drawing.hidden]
    lines = shapely.union_all(lines) if lines else MultiLineString()
    found, total = [], 0
    for k in data.levels:
        if k not in data.drops:                           # the data's own, so kept for the next drawing
            pts = [p for p in sample(boundary_lines(data.ref[k]), t['sample_mu']) if not gaps.contains(p)]
            drop = drops(data, k, pts)
            data.drops[k] = [pts[i] for i in np.nonzero(drop)[0]], drop[drop > 0]
        pts, drop = data.drops[k]
        if not pts:
            continue
        total += len(pts)
        far = np.full(len(pts), np.inf)
        if not lines.is_empty:
            far = dist_to(pts, lines) / Y
        for s in stretches(pts, far, far > t['ledge_near'], t['sample_mu'], Y):
            if s['length_yalm'] < t['ledge_min']:
                continue
            on = shapely.box(*s['box']).buffer(0.1)
            sel = [i for i, p in enumerate(pts) if far[i] > t['ledge_near'] and on.contains(p)]
            s['at'] = min(((round(pts[i].x, 1), round(pts[i].y, 1)) for i in sel),
                          key=lambda q: math.dist(q, s['at']))
            s.update(level=k, drop_yalm=round(float(np.median(drop[sel])), 1))
            if not math.isfinite(s['max_yalm']):
                s['max_yalm'] = None
            found.append(s)
            E('ledges', f'L{k}: {s["length_yalm"]} yalm of its edge drops {s["drop_yalm"]} yalm to the floor of another '
              f'level with no line (box {" ".join(f"{v:g}" for v in put(s["box"], drawing.px))}): draw the edge in `walls`',
              s['at'])
    return {'points': total, 'without_line': found}


def close_at_doors(drawing, data):
    """A room's outline in `interiors` is open at each of its doors and nowhere else (SPEC 29): join the open lines'
    ends that lie in one door's box (grown by door_near) across it, and take each outline this closes as a closed
    shape, its area into `interiors`. Lines left open stay open lines (`empty rooms`). Changes `drawing`."""
    t, Y = data.tol, data.Y
    opens = [(i, g) for i, (gid, _, g, closed) in enumerate(drawing.shapes)
             if gid == 'interiors' and not closed and g.length]
    if not opens or not data.doors:
        return
    ends = [Point(c) for _, g in opens for c in (g.coords[0], g.coords[-1])]
    bridges = []
    for f in data.doors:
        box = f['geometry'].buffer(t['door_near'] * Y)
        inside = [p for p in ends if box.contains(p)]
        if len(inside) < 2:
            continue
        a = np.array([(p.x, p.y) for p in inside])          # along the door: the gap's two sides, in order
        axis = a[np.argmax(((a - a[0]) ** 2).sum(1))] - a[0]
        order = np.argsort(a @ axis)
        bridges += [LineString([inside[order[k]], inside[order[k + 1]]]) for k in range(0, len(order) - 1, 2)]
    if not bridges:
        return
    net = shapely.union_all([g for _, g in opens] + bridges)
    faces = [p for p in shapely.get_parts(shapely.polygonize(list(shapely.get_parts(net)))) if p.area > 0]
    if not faces:
        return
    for i, g in opens:
        mine = [p for p in faces if p.exterior.buffer(1e-6).intersection(g).length >= 0.99 * g.length]
        if not mine:
            continue
        area = shapely.union_all(mine)
        gid, name, _, _ = drawing.shapes[i]
        drawing.shapes[i] = (gid, name, area, True)
        drawing.open_at_doors[i] = g
        drawing.interiors = drawing.interiors.union(area)


def shut_doors(drawing, data, W):
    """A warning for each door a room outline in `interiors` runs straight across: leave an opening there (SPEC 29)."""
    t, Y = data.tol, data.Y
    lines = [drawing.open_at_doors.get(i) or (shapely.boundary(g) if closed else g)
             for i, (gid, _, g, closed) in enumerate(drawing.shapes) if gid == 'interiors']
    if not lines:
        return
    outline = shapely.union_all(lines)
    for f in data.doors:
        across = outline.intersection(f['geometry']).length / Y
        if across > t['door_gap']:
            W('doors', f'{f["id"]}: a room outline runs across it ({across:.1f} yalm): leave an opening in it as wide '
              'as the door', _at(f['geometry']))


def empty_rooms(drawing, data, edge_ref, E):
    """A room is its walls and floor: no line or shape inside it. One error per thing drawn there."""
    t, Y = data.tol, data.Y
    why = 'a room holds nothing but its walls and floor (decor is the decorator\'s): take it out'
    # `interiors`: closed outlines only, none inside another unless it is a room or a passage of its own
    insides = [(name, g) for gid, name, g, closed in drawing.shapes if gid == 'interiors' and closed]
    for gid, name, g, closed in drawing.shapes:
        if gid == 'interiors' and not closed:
            E('empty rooms', f'{name} in `interiors` is an open line: {why}, or close it if it is a room\'s outline',
              _at(g))
    cores = [c for c in (g.buffer(-t['core'] * Y) for g in data.rooms.values()) if c.area]
    floor0 = data.floor.get(0, Polygon())
    floor0 = floor0.difference(drawing.floors.get(0, Polygon()))         # the passages drawn in `interiors`
    held = shapely.union_all([*data.rooms.values(), floor0])
    for i, (name, g) in enumerate(insides):
        if not any(j != i and (o.area, j) > (g.area, i) and g.intersection(o).area >= 0.9 * g.area
                   for j, (_, o) in enumerate(insides)):
            continue
        own = (any(c.intersection(g).area >= t['room_min'] * c.area for c in cores)
               or floor0.intersection(g).area >= 0.5 * g.area or data.excluded.intersection(g).area >= 0.5 * g.area)
        hole = g.area >= t['hole'] * Y * Y and held.intersection(g).area < 0.5 * g.area      # a block it runs round
        if not own and not hole:
            E('empty rooms', f'{name} in `interiors` is a shape inside a room ({g.area / (Y * Y):.1f} yalm²): {why}',
              _at(g))
    # everything else over a room's floor, unless it belongs to a street or walkway above or below the room
    r = t['close'] * Y
    streets = shapely.union_all(list(data.floor.values()) or [Polygon()])
    edges = shapely.union_all([edge_ref, *(b for g in drawing.floors.values() for b in boundary_lines(g))])
    things = [s for s in drawing.shapes if s[0] == 'context']
    things += [(f'floor-L{k}', 'a piece of floor', p, True) for k, g in drawing.floors.items() for p in polygons(g)]
    for sa, floor in sorted(data.rooms.items()):
        room = fill_holes(floor.buffer(r, join_style='mitre').buffer(-r, join_style='mitre'), math.inf)
        inner = room.buffer(-t['room_inset'] * Y)
        if inner.is_empty:
            continue
        for gid, name, g, closed in things:
            if not g.intersects(inner):
                continue
            size = g.area if closed else g.length
            if not size or (g.intersection(room).area if closed else g.intersection(room).length) < 0.5 * size:
                continue
            if gid == 'context':
                own = data.context.union(data.excluded)
            else:
                own = shapely.union_all([streets, *data.ref.values(), data.context, data.excluded])
            if closed and g.intersection(own).area >= 0.5 * g.area:
                continue
            E('empty rooms', f'{name} in `{gid}` is inside the room of sub-area {sa}: {why}', _at(g))
        for gid, lines in (('walls', drawing.walls), ('walls-hidden', drawing.hidden)):
            if not lines:
                continue
            over = shapely.union_all(lines).intersection(inner)
            if over.is_empty:
                continue
            near = shapely.clip_by_rect(edges, *over.buffer(2 * Y).bounds)
            over = over.difference(near.buffer(t['wall_p95'] * Y))       # a floor's edge over or under the room
            for g in pieces(shapely.line_merge(over) if over.geom_type == 'MultiLineString' else over):
                if g.length / Y > t['room_line'] and not on_ledge(g, data):
                    E('empty rooms', f'a {g.length / Y:.1f} yalm line in `{gid}` is inside the room of sub-area {sa}: '
                      f'{why}', _at(g))


def floorplan_only(drawing, finished, E, W):
    """The cartographer draws walls and floors: nothing in `doors`, `buildings` or `decorations`, and no stencil. One
    error per thing, with its place. On a finished map, drawn before this rule (SPEC 18), one warning per group."""
    things = [(gid, name, _at(g)) for gid, name, g, _ in drawing.shapes if gid in NOT_OURS]
    things += [(gid, f'a {name} stencil', _at(p)) for gid, name, p in drawing.uses]
    if finished:
        for gid in sorted({gid for gid, _, _ in things}):
            here = [at for g, _, at in things if g == gid]
            W('walls and floors', f'{len(here)} drawn in `{gid}`, from before the cartographer drew walls and floors only: '
              'they stay until the map is drawn again', here[0])
        return
    for gid, name, at in things:
        E('walls and floors', f'{name} in `{gid}`: draw walls and floors only ({NOT_OURS.get(gid, "stencils")} are the '
          'decorator\'s)' + (': leave an opening in the wall' if gid == 'doors' or name == 'a door stencil' else ''), at)


def on_ledge(line, data):
    """Most of a line runs on a height step that is no room's furniture."""
    if data.ledge is None:
        return False
    return bool(np.mean(ledge_at(sample([line], data.tol['sample_mu']), data) <= 0.5) > 0.5)


def ledge_at(pts, data):
    """data.ledge at points in map units."""
    g = data.ledge.shape[0]
    xy = np.array([(p.x, p.y) for p in pts]) * g / 512.0
    c, r = (np.clip(xy[:, i].astype(int), 0, g - 1) for i in (0, 1))
    return data.ledge[r, c]


# ---- the checks --------------------------------------------------------------------------------------------------

def check(drawing, data, repo='.', finished=False):
    """{'errors': [...], 'warnings': [...], 'measures': {...}}; each finding is (check, message, (u, v) or None).
    `finished` is for a map already in zones/: door symbols and blocks from before SPEC 18's rule only warn."""
    t, Y = data.tol, data.Y
    errors, warnings = list(drawing.errors), []
    m = {}
    E = lambda c, msg, at=None: errors.append((c, msg, at))
    W = lambda c, msg, at=None: warnings.append((c, msg, at))
    close_at_doors(drawing, data)                 # a room outline open at its doors is closed (SPEC 29)
    walls_all = drawing.walls + drawing.hidden
    wall_geom = shapely.union_all(walls_all) if walls_all else MultiLineString()
    floors = drawing.floors
    all_floor = shapely.union_all(list(floors.values())) if floors else Polygon()
    # coverage, spill, roofs; level 0 floor left out because it is drawn in `interiors` (shops, back passages) counts
    for k in data.levels:
        core, f = data.core[k], floors.get(k, Polygon())
        held = f.union(drawing.interiors) if k == 0 else f
        cov = core.intersection(held).area / core.area if k in data.required else 1.0
        spill = f.difference(shapely.union_all([data.ref[k], data.floor[k], data.context, data.excluded])
                             .buffer(t['spill_grow'] * Y))
        share = spill.area / f.area if f.area else 0.0
        big = max(pieces(spill), key=lambda g: g.area, default=None)
        roof = big.area / (Y * Y) if big is not None else 0.0
        roofs = [{'box': [round(v, 1) for v in g.bounds], 'at': list(_at(g)), 'area_yalm2': round(g.area / (Y * Y), 1)}
                 for g in sorted(pieces(spill), key=lambda g: -g.area) if g.area / (Y * Y) > t['roof_max']]
        m[f'L{k}'] = {'coverage': round(cov, 4), 'spill_share': round(share, 4), 'largest_spill_yalm2': round(roof, 2),
                      'roofs': roofs}
        if cov < t['coverage_min']:
            miss = core.difference(held)
            big_miss = max(pieces(miss), key=lambda g: g.area, default=None)
            E('coverage', f'L{k}: {cov:.3f} of the core is drawn (want {t["coverage_min"]})',
              _at(big_miss))
        if share > t['spill_max']:
            E('spill', f'L{k}: {share:.3f} of the drawn floor is off the floor (max {t["spill_max"]})', _at(big))
        if roof > t['roof_max']:
            E('no roofs', f'L{k}: {len(roofs)} pieces of floor over {t["roof_max"]} yalm² where the layers show no '
              f'floor, the largest {roof:.1f} yalm²', _at(big))
    for k in floors:
        if k not in data.levels:
            E('levels', f'floor-L{k} is drawn but the data has no level {k}', _at(floors[k]))
    # walls on the edge
    edge_ref = shapely.union_all([*(b for g in data.walk.values() for b in boundary_lines(g)),
                                  *(b for g in data.floor.values() for b in boundary_lines(g)),
                                  *(b for g in data.ref.values() for b in boundary_lines(g))] or [LineString()])
    pts = sample(walls_all, t['sample_mu'])
    dw = dist_to(pts, edge_ref) / Y
    if data.ledge is not None and len(dw):                # a height step (not a room's furniture) is an edge too
        dw = np.minimum(dw, ledge_at(pts, data))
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
        far = de > t['edge_p95']
        m['edge_covered'] = {'p95': round(float(np.percentile(de, 95)), 3), 'points': len(de), 'skipped': seam_skip,
                             'far': int(far.sum()), 'far_max': int(len(de) * 0.05),
                             'within': {str(a): round(float((de <= a).mean()), 3) for a in EDGE_AT}}
        if np.percentile(de, 95) > t['edge_p95']:
            st = stretches(ref_pts, de, far, t['sample_mu'], Y)
            m['edge_covered']['stretches'] = st
            worst = int(np.argmax(de))
            E('edge covered', f'p95 {np.percentile(de, 95):.2f} yalm (max {t["edge_p95"]}): {int(far.sum())} of '
              f'{len(de)} edge points lie over {t["edge_p95"]} yalm from a wall, at most {int(len(de) * 0.05)} may, '
              f'in {len(st)} stretches', (ref_pts[worst].x, ref_pts[worst].y))
    # ledges: the edges skipped above because another level lies there, where the floor drops to it
    if len(data.levels) > 1:
        m['ledges'] = ledges(drawing, data, gaps, E)
        bare = [k for k in data.levels if k not in data.heights]
        if bare:
            W('ledges', f'no height map of level {", ".join(map(str, bare))}: the drops at its edges are not checked (run '
              'the heights stage)', None)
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
    empty_rooms(drawing, data, edge_ref, E)
    floorplan_only(drawing, finished, E, W)
    # exits
    for f in data.exits:
        box = f['geometry']
        touch = box.intersects(all_floor)
        across = touch and blocked(box, f['properties'].get('dir'), wall_geom, all_floor, Y)
        if not touch or across:
            E('exits', f'{f["id"]} (to zone {f["properties"]["dest_zone"]}): '
              + ('no drawn floor touches it' if not touch else 'a wall runs across it'), _at(box))
    # doors: each has an opening in the wall (its symbol is the decorator's); an old drawing's symbol stands for one
    for f in data.doors:
        box = f['geometry']
        if finished and any(box.distance(p) <= t['door_near'] * Y for p in drawing.doors):
            continue
        through = wall_geom.intersection(box).length / Y if not wall_geom.is_empty else 0.0
        if through > t['door_gap']:
            E('doors', f'{f["id"]}: a wall runs through it ({through:.1f} yalm): leave an opening in the wall as wide as '
              'the door', _at(box))
    shut_doors(drawing, data, W)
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
    # over-detail and simplicity
    simp = simplicity(drawing.plain or walls_all, Y, data.axes, drawing.wall_vertices or None, t['short_seg'], t['axis_deg'],
                      t['long_seg'])
    m['simplicity'] = simp
    if drawing.px:
        m['whole_px'] = {'coordinates': drawing.whole[1],
                         'share': round(drawing.whole[0] / drawing.whole[1], 3) if drawing.whole[1] else 1.0}
    if data.town and walls_all and simp['long_share'] < t['long_min']:
        W('long walls', f'{simp["long_share"]:.0%} of wall length is in straight runs of {t["long_seg"]} yalm or '
          f'more (want {t["long_min"]:.0%} in towns): rule long walls as single lines', None)
    # crossings: the street edge under an upper floor drawn in walls-hidden (SPEC 13 L7)
    from . import criteria as CR
    rows = CR.crossings(data.feats, data.edges, data.overlaps, drawing.floors, drawing.hidden, drawing.walls, Y)
    m['crossings'] = [{k: r[k] for k in ('id', 'cover', 'hidden', 'in_walls')} for r in rows]
    for r in rows:
        if r['hidden'] is not None and r['hidden'] < t['crossing_hidden']:
            at = put(r['at'], drawing.px)
            W('crossings', f'the street edge under the upper floor at ({at[0]}, {at[1]}) is not in '
              f'`walls-hidden` ({r["hidden"]:.0%} of it is): draw it dashed under the bridge', tuple(r['at']))
    if simp['vertices_per_100_yalm'] > t['detail_vpm'] or simp['short_share'] > t['detail_short']:
        W('over-detail', f'{simp["vertices_per_100_yalm"]} wall vertices per 100 yalm (max {t["detail_vpm"]}), '
          f'{simp["short_share"]:.0%} of segments under {t["short_seg"]} yalm (max {t["detail_short"]:.0%})', None)
    # the floor nobody walks, listed for the decorator with its reason, and how much of it is drawn
    held = shapely.union_all([all_floor, drawing.interiors, *drawing.context])
    m['not_walkable'] = [{'id': p['id'], 'level': p['level'], 'sub_area': p['sub_area'], 'area_yalm2': p['area'],
                          'at': _at(p['geom']), 'reason': p['reason'], 'note': p['note'], 'context': p['context'],
                          'drawn': round(p['geom'].intersection(held).area / p['geom'].area, 2)}
                         for p in data.unwalked]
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


def _at(geom):
    if geom is None or geom.is_empty:
        return None
    p = geom.representative_point() if geom.geom_type in ('Polygon', 'MultiPolygon') else geom.centroid
    return (round(p.x, 2), round(p.y, 2))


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
        with open(src, 'w', encoding='utf-8') as fh:
            fh.write(svg)
        subprocess.run(['rsvg-convert', '-w', str(px), '-h', str(px), src, '-o', path], check=True)


def _line(f):
    """One finding as one line: its check, message, place and crop."""
    at = f' at ({f["at"][0]:.1f}, {f["at"][1]:.1f})' if f.get('at') else ''
    crop = f' {f["crop"]}' if f.get('crop') else ''
    return f'- {f["check"]}: {f["message"]}{at}{crop}'


def _place(p):
    box = ' '.join(f'{v:g}' for v in p['box'])
    return f'box {box}' + (f' {p["crop"]}' if p.get('crop') else '')


def report_md(res, details=DETAILS):
    """The short report: a summary, then one line per problem with its place and crop: each error, each stretch of
    uncovered edge, each roof piece and each warning. The measures and the floor nobody walks are in `details`."""
    m = res['measures']
    lines = [f'# drawcheck: {"pass" if not res["errors"] else "FAIL"}', '',
             f'{len(res["errors"])} errors, {len(res["warnings"])} warnings. One line per problem, with its place in '
             f'{res.get("units", "map units")} and its crop. {details} has the measures and the floor nobody walks; read it only when a '
             'line here is not enough.', '']
    if res['errors']:
        lines += ['## Errors', '']
        for f in res['errors']:
            lines.append(_line(f))
            if f['check'] == 'no roofs':
                k = f['message'].split(':')[0]
                lines += [f'  - {p["area_yalm2"]} yalm², {_place(p)}' for p in m.get(k, {}).get('roofs', [])]
            if f['check'] == 'edge covered':
                lines += [f'  - {p["length_yalm"]} yalm of edge up to {p["max_yalm"]} yalm from a wall, {_place(p)}'
                          for p in m.get('edge_covered', {}).get('stretches', [])]
        lines.append('')
    if res['warnings']:
        lines += ['## Warnings', ''] + [_line(f) for f in res['warnings']] + ['']
    if 'whole_px' in m:
        lines += [f'{m["whole_px"]["share"]:.0%} of the drawing\'s coordinates are whole px (for information).', '']
    return '\n'.join(lines)


def details_md(res):
    """What the short report leaves out: the floor nobody walks and every measure."""
    lines = ['# drawcheck details', '']
    nw = res['measures'].get('not_walkable') or []
    if nw:
        lines += ['## Floor nobody walks', '', 'Floor the layers show that is not walkable. It is floor: draw it '
                  '(the way past an exit in `context`, nothing past a residential exit). The decorator explains each one '
                  'later.', '',
                  '| piece | level | room | yalm² | at | drawn | reason |', '|---|---|---|---|---|---|---|']
        lines += [f'| {p["id"]} | {p["level"]} | {p["sub_area"] or ""} | {p["area_yalm2"]} | '
                  f'{tuple(round(v) for v in p["at"]) if p["at"] else ""} | {p["drawn"]:.0%} | {p["reason"]} |'
                  for p in nw]
        lines.append('')
    lines += ['## Measures', '', '```json', json.dumps(res['measures'], indent=1, sort_keys=True), '```', '']
    return '\n'.join(lines)


GEOMETRY = ('structure', 'coverage', 'spill', 'no roofs', 'levels', 'walls on the edge', 'edge covered', 'exits', 'doors',
            'markers', 'rooms', 'walls and floors', 'empty rooms', 'ledges')


def preview_check(bundle, folder, repo='.'):
    """The free geometry check of `compose --preview` (SPEC 18): drawcheck's geometry errors on folder/out/drawing.svg,
    as text lines. Not a round: nothing is logged or written, and there are no crops or warnings."""
    drawing = read_drawing(os.path.join(folder, 'out', 'drawing.svg'), repo)
    res = check(drawing, Data(bundle), None, repo)
    res['errors'] += sandbox_errors(folder, drawing)
    errs = [(c, msg, at) for c, msg, at in res['errors'] if c in GEOMETRY]
    lines = [f'geometry check (free, not a drawcheck round): {len(errs)} errors']
    lines += [f'- {c}: {msg}' + (f' at ({at[0]:.1f}, {at[1]:.1f})' if at else '')
              for c, msg, at in ((c, msg, put(at, drawing.px) if at else None) for c, msg, at in errs)]
    return lines


def sandbox_errors(folder, drawing):
    """A sandbox in px (SPEC 25) takes only a drawing in px."""
    if LY.px_folder(folder) and drawing.root is not None and not drawing.px:
        return [('structure', 'drawing.svg must keep the canvas of the file agent-in prepared: viewBox "0 0 2048 2048", '
                 'in px, one group per area', None)]
    return []


def run(bundle, folder=None, repo='.', tol=None, crops=True, count=True):
    """Check folder/out/drawing.svg; write folder/drawcheck.json, the short drawcheck.md, the details
    (DETAILS) and a crop in views/drawcheck/ for every finding, roof piece and stretch of uncovered edge with a place.

    With `count` (the agent's runs) the run is a round: it is appended to folder/drawcheck.log, and a run past the
    limit is refused before anything is checked. agent-out and check run it with count=False."""
    from . import sandbox
    t0 = time.time()
    folder = folder or os.path.join(bundle.root, 'agent-in')
    if count:
        sandbox.count_round(folder, 'cartographer')
    data = Data(bundle, tol)
    drawing = read_drawing(os.path.join(folder, 'out', 'drawing.svg'), repo)
    raw = check(drawing, data, repo)
    raw['errors'] += sandbox_errors(folder, drawing)
    left = [g for g in drawing.root.iter() if g.get('data-area') == LY.UNSORTED[0]] if drawing.px else []
    if left:
        raw['warnings'].append(('areas', f'{len(left)} pieces are still in `{LY.UNSORTED[0]}`: move each to the group of '
                                'its area', None))
    res = {'errors': [], 'warnings': [], 'measures': raw['measures'], 'tolerances': data.tol}
    views = os.path.join(folder, 'views', 'drawcheck')
    if crops:                                     # this round's crops only: last round's would point at old places
        shutil.rmtree(views, ignore_errors=True)
        os.makedirs(views)

    def crop_to(at, name, size=24.0):
        rel = os.path.join('views', 'drawcheck', f'{name}.png')
        crop(drawing, data, at, os.path.join(folder, rel), size)
        return rel
    for key in ('errors', 'warnings'):
        for i, (c, msg, at) in enumerate(raw[key]):
            f = {'check': c, 'message': msg, 'at': list(put(at, drawing.px)) if at else None}
            if crops and at:
                f['crop'] = crop_to(at, f'{key[0]}{i:02d}-{c.replace(" ", "-")}')
            res[key].append(f)
    if crops:                                     # every roof piece and stretch of uncovered edge gets its own crop
        places = [(f'roof-{k}-{i:02d}', p) for k, v in sorted(res['measures'].items()) if isinstance(v, dict)
                  for i, p in enumerate(v.get('roofs', []))]
        places += [(f'edge-{i:02d}', p) for i, p in enumerate(res['measures'].get('edge_covered', {}).get('stretches', []))]
        for name, p in places:
            u0, v0, u1, v1 = p['box']
            p['crop'] = crop_to(((u0 + u1) / 2, (v0 + v1) / 2), name, max(24.0, u1 - u0 + 8, v1 - v0 + 8))
    if drawing.px:                                # the agent's reports are in its own space
        res['measures'], res['units'] = LY.px_measures(res['measures']), 'px'
    res['passed'] = not res['errors']
    with open(os.path.join(folder, 'drawcheck.json'), 'w', encoding='utf-8') as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
    with open(os.path.join(folder, 'drawcheck.md'), 'w', encoding='utf-8') as fh:
        fh.write(report_md(res))
    with open(os.path.join(folder, DETAILS), 'w', encoding='utf-8') as fh:
        fh.write(details_md(res))
    if count:
        sandbox.close_round(folder, 'cartographer', res)
    bundle.log('drawcheck', t0, errors=len(res['errors']), warnings=len(res['warnings']))
    return res
