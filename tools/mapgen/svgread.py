"""Readers for the agents' SVG files (SPEC 9.2): drawing.svg and decor.svg parsed into shapes in map units, the
element rules both follow, and the data a drawing is measured against (the surveyor's floor per level, the exits, the
markers). Our own code. compose, brief, check and criteria read the files through this module; it reports what it
finds and decides nothing."""
import json
import math
import os
import re

import numpy as np
import shapely
from lxml import etree
from shapely.geometry import LineString, Point, Polygon, box

from . import layout as LY
from .bundle import polygons, read_geojson, union

SVG_NS = 'http://www.w3.org/2000/svg'
XLINK = '{http://www.w3.org/1999/xlink}href'
GROUPS_FIXED = ['context', 'interiors', 'buildings', 'walls', 'walls-hidden', 'doors', 'decorations']
STAIRS = 'stairs are the decorator\'s (decor.svg, SPEC 20): a height change with no wall is plain floor here'
WATER = 'water is the decorator\'s (decor.svg, SPEC 23): draw only the floor and walkways over it'
SHAPES = {'path', 'polygon', 'polyline', 'line', 'rect', 'circle', 'ellipse'}
ALLOWED = SHAPES | {'g', 'use', 'desc', 'title'}
FORBIDDEN = {'image', 'foreignObject', 'script', 'style', 'iframe', 'video', 'audio', 'a', 'text', 'filter', 'pattern',
             'mask', 'clipPath', 'linearGradient', 'radialGradient', 'font', 'font-face'}
TOKENS_CSS = 'docs/style/tokens.css'
TOKENS = 'docs/style/tokens.json'
MARKERS_REQUIRED = ('homepoint', 'waypoint', 'survival')
# yalm (lengths) and yalm² (areas): the floor's core (eroded by `core`) and reference outline (closed at `close`,
# holes under `hole` filled), the shapes a drawing is measured against (SPEC 9.3)
FLOOR_TOL = {'core': 0.5, 'close': 1.5, 'hole': 9.0}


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
    """The surveyor's floor per level (SPEC 18) and the features a drawing is measured against.

    floor[k] is the walkable area (kind `walkable`) of level k plus the floor nobody reaches that the layers show
    (extract/floor.geojson), less what the cartographer's `exclude` notes take out and the vehicles' decks (boxes the
    trim marks as scenery, SPEC 23). The walkable area stays in walk[k]. `required` lists the levels with floor left
    after eroding it by `core` yalm; `ref` is the reference outline; `axes` the main axis of its edges."""

    def __init__(self, bundle, tol=None):
        from . import notes as N
        self.tol = t = {**FLOOR_TOL, **(tol or {})}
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
        self.feats = feats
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


# ---- reading decor.svg -------------------------------------------------------------------------------------------

DECOR_GROUPS = ['water', 'landmarks', 'decorations']
DECOR_OPTIONAL = {'water'}
DECOR_DROPPED = ('stairs', 'doors')    # the map draws no stairs and no door symbols (2026-12-19): skipped, noted
SOFT = {'rm-f-mountain_wash', 'rm-f-edge_glow'}                   # shading washes
FLOORPLAN = {'rm-f-floor_built', 'rm-f-floor_field', 'rm-m-wall', 'rm-m-wall_built'}
STEP = 'rm-m-step'                     # treads: no longer drawn


class Decor:
    """decor.svg: its elements per group as (group, element, geometry), and what does not follow the rules
    (`errors`: (rule, message, place); a reader's notes, which decide nothing)."""

    def __init__(self):
        self.items, self.ids, self.errors = [], {}, []
        self.px = False                # drawn in the area layout: the report is in px


def element_geom(el, sizes):
    """A decor element's shape in map units: closed rings as area, open ones as lines, a <use> as its box."""
    tag = etree.QName(el).localname
    if tag == 'use':
        name = (el.get('href') or el.get(XLINK) or '')[4:]
        w, h = sizes.get(name, (0.0, 0.0))
        x, y = float(el.get('x', 0)), float(el.get('y', 0))
        w, h = float(el.get('width', w)), float(el.get('height', h))
        return box(x, y, x + w, y + h)
    rings = element_rings(el)
    area = area_of([r for r in rings if r[1]], True)
    lines = lines_of([r for r in rings if not r[1]])
    return shapely.union_all([area, *lines])


def read_decor(path, repo='.'):
    """decor.svg as a Decor. A `stairs` or `doors` group, a tread or a door symbol is skipped and noted."""
    d = Decor()
    err = d.errors.append
    if not os.path.exists(path):
        err(('structure', 'no decor.svg', None))
        return d
    try:
        doc = LY.read(path, 'decor')
    except (etree.XMLSyntaxError, OSError) as e:
        err(('structure', f'decor.svg does not parse: {e}', None))
        return d
    root, d.px = doc.root, doc.px
    say = (lambda name: name.replace('rm-m-', 'rm-s-')) if d.px else (lambda name: name)      # classes as the file has them
    vb = [float(t) for t in re.findall(_NUM, root.get('viewBox', ''))]
    if etree.QName(root).localname != 'svg' or vb != [0, 0, 512, 512]:
        err(('structure', 'decor.svg must be an <svg> with viewBox "0 0 2048 2048"', None))
    d.ids = validate_elements(doc.source, err, repo)
    if d.px:                                              # the elements' own ids: both files may have the same areas
        d.ids = {el.get('id'): el for g in root for el in g.iter() if el is not g and el.get('id')}
    d.errors += doc.errors
    with open(os.path.join(repo, TOKENS), encoding='utf-8') as fh:
        sizes = {k: (v['size_px'][0] / 4, v['size_px'][1] / 4) for k, v in json.load(fh)['stencils'].items()
                 if k != 'note'}
    names = [g.get('id') for g in root if isinstance(g.tag, str) and etree.QName(g).localname == 'g']
    for gid in DECOR_DROPPED:
        if any(isinstance(c.tag, str) for g in root if g.get('id') == gid for c in g):
            err(('structure', f'a `{gid}` group: the map draws no {"stairs" if gid == "stairs" else "door symbols"}; '
                 'compose skips it', None))
    names = [n for n in names if n not in DECOR_DROPPED]
    if names != [g for g in DECOR_GROUPS if g in names or g not in DECOR_OPTIONAL]:
        err(('structure', f'top-level groups {names}; want exactly {DECOR_GROUPS} (`water` may be left out)', None))
    plain_lines(doc.source, err, say('rm-m-trail'))
    for g in root:
        if not isinstance(g.tag, str) or etree.QName(g).localname != 'g' or g.get('id') not in DECOR_GROUPS:
            continue
        for el in g.iter():
            if not isinstance(el.tag, str):
                continue
            tag = etree.QName(el).localname
            bad = FLOORPLAN & set(_cls(el))
            if bad:
                err(('structure', f'{el.get("id") or tag}: class {say(sorted(bad)[0])} draws the floorplan, which is the '
                     "cartographer's", None))
            if STEP in _cls(el):
                err(('structure', f'{el.get("id") or tag}: class {say(STEP)} is a tread; the map draws no stairs', None))
            if tag not in SHAPES and tag != 'use':
                continue
            if tag == 'use' and (el.get('href') or el.get(XLINK)) == '#rm-door':
                err(('structure', f'{el.get("id") or tag} in `{g.get("id")}`: the map draws no door symbols', None))
                continue
            try:
                geom = element_geom(el, sizes)
            except ValueError as e:
                err(('structure', f'{g.get("id")}: {e}', None))
                continue
            d.items.append((g.get('id'), el, geom))
    return d


def plain_lines(root, err, trail='rm-m-trail'):
    """Line styles, dashes included, come only from the token classes: no dash or opacity written by hand, and no
    pattern fill or shading class."""
    for el in root.iter():
        if not isinstance(el.tag, str):
            continue
        soft = sorted(SOFT & set(_cls(el)))
        soft += [k for k, v in el.attrib.items() if k == 'stroke-dasharray' or k.endswith('opacity')
                 or (k in ('fill', 'stroke') and 'url(' in v)]
        if soft:
            err(('plain lines', f'{el.get("id") or etree.QName(el).localname}: {soft[0]}; take line styles from the '
                 f'style guide\'s classes (a dashed line is `{trail}`), with no hatching or shading', None))
