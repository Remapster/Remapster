"""svgq's label commands (tooling plan F.1 #6-11, 13): leaders, labelspot --rank and --all, labels --full, label
set/add/rm, room, inside and decor-vs-drawing. svgq.py loads this file from beside itself and sets Q to itself; every
command here reports and refuses nothing but wrong arguments.

The rules the reports measure against (Akaden, 2026-12-19): a shop's leader ends on its room's data floor (the
room's floor); it may cross one line (its own room's outline, or the street edge when the room lies under it); it
never runs along a line (closer than ALONG_PX for longer than ALONG_LEN px) nor beside another leader (closer than
BESIDE_PX). Landmarks always stay: a label wraps, drops one class, or moves out with a leader. No grid line runs
through a label's text.

The data, found beside the drawing, in its folder's parent or beside svgq.py: features.geojson (the rooms' boxes, doors,
markers) and each room's floor as baked, with its level and height, from walkable.geojson (the repository) or, when that
is absent, rooms.geojson (its interior features only, in px, for a sandbox). A room's box there is not the room's floor: it
is the trigger at the door and covers 0-9% of the room. Where only the box is known the floor is unknown: the reports
say so, judge no leader's end by it, match outlines by name only, and suggest no anchor.
"""
import json
import math
import os
import re
import tempfile

import numpy as np
import shapely
import shapely.ops
from shapely.geometry import LineString, Point, Polygon, box, shape

Q = None                                     # svgq, set by svgq.helper when it loads this module

ALONG_PX, ALONG_LEN = 4.0, 16.0              # a leader within 4 px of a line for over 16 px runs along it
BESIDE_PX = 12.0                             # a leader within 12 px of another for over 16 px runs beside it
WALL_HALF = 1.5                              # half a drawn wall's stroke (assets/style/tokens.css, rm-s-wall_built)
ON_WALL_LEN = 8.0                            # px of a wall a fill may touch before decor-check names it
STICKS_OUT = 0.3                             # a decor line with no more of its length than this outside a room is the room's
FAR_PX, FAR_ELSE = {'building': 40.0, 'door': 40.0, 'callout': 40.0, 'exit': 80.0}, 100.0   # px a label with no leader
                                             # may stand from its point (or arrow); a place or an area takes more
PRINTED_PX = 60.0                            # a label this near the point the game map prints it at stands there
ARROW_BESIDE, ARROW_GAP = 8.0, 60.0          # an exit arrow starts this far beside its road, or past its end
ARROW_HEAD, ARROW_TIP, ARROW_HOME = (28.0, 20.0, 8.0), 8.0, 48.0   # px: its head's length, width and notch, how far the tip
                                             # lies past its `length`, and its most to the Residential Area (draw.py)
EDGE_PX = 6.0                                # a line crossed this near drawn water is its shore; near a building, its wall
DOT_PX, DOT_TOUCHES = 7.0, 4.0               # a leader's dot this near a line is worth a look when a better place is near; touching a wall, always
DOT_GAIN, DOT_ROUND = 3.5, 28.0              # px: how much more room the better place has, and how far off it may lie
SHAPE_PX = 12.0                              # a dot that misses the building of its label's name by less than this
STROKE_PX = 2.0                              # a point this near a line sits on its stroke
FRAME = (64, 1984)                           # the grid frame in px: a label box must lie inside it
SHIP = re.compile(r'#rm-ship-')                # the stencils the addon shows live: `live` in assets/style/tokens.json
LINE_LAYERS = ('walls', 'walls-hidden', 'slopes', 'interiors', 'buildings', 'decorations', 'landmarks', 'doors', 'stairs')
# One label class smaller: the type that gives it (labels.md types), the class, its size.
PENALTY = {'box': 3, 'grid': 2, 'leader': 1, 'soft': 0.5}   # labelspot --rank: what each crossing costs
SMALLER = {'area': ('region', 'region'), 'building': ('region', 'region'), 'region': ('door', 'door'),
           'water': ('door', 'door'), 'sea': (None, None), 'exit_city': (None, 'exit'),
           'exit': (None, None), 'door': (None, None)}


# ---- data beside the files -----------------------------------------------------------------------------------------------

def beside(name, paths):
    """The first `name` beside one of `paths`, in its folder's parent, or beside svgq.py; None when there is none."""
    seen = []
    for p in list(paths) + [os.path.join(Q.HERE, '-')]:
        if not p:
            continue
        d = os.path.dirname(os.path.abspath(p))
        for x in (d, os.path.dirname(d)):
            if x not in seen:
                seen.append(x)
    for d in seen:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return p
    return None


def _scale(fc, path):
    """4 when a GeoJSON is in map units (the repository's), 1 in px (a sandbox's)."""
    units = str(fc.get('units') or '')
    if units.startswith('px'):
        return 1.0
    if units.startswith('map'):
        return 4.0
    return 1.0 if os.path.exists(os.path.join(os.path.dirname(path), 'MANIFEST.txt')) else 4.0


def geojson(name, paths):
    """[(properties, geometry in px)] of a GeoJSON beside the files, and its path."""
    p = beside(name, paths)
    if p is None:
        return [], None
    with open(p, encoding='utf-8') as fh:
        fc = json.load(fh)
    k = _scale(fc, p)
    out = []
    for f in fc.get('features', []):
        if not f.get('geometry'):
            continue
        g = shape(f['geometry'])
        if k != 1:
            g = shapely.affinity.scale(g, k, k, origin=(0, 0))
        props = dict(f.get('properties') or {})
        props.setdefault('id', f.get('id') or props.get('rid'))
        out.append((props, shapely.make_valid(g) if g.geom_type in ('Polygon', 'MultiPolygon') else g))
    return out, p


FLOORS = ('rooms.geojson', 'walkable.geojson')       # where the rooms' baked floors are, the first found (a sandbox's
                                                     # rooms.geojson before its walkable.geojson, an input only)


class Data:
    """The map's data in px: rooms {sub-area: {...}}, doors, markers, zone lines. A room's `box` is its trigger at the
    door; its `floor` (and `height`, `levels`) is None where no file gives the baked floor."""

    def __init__(self, paths):
        feats, _ = geojson('features.geojson', paths)
        for name in FLOORS:
            walk, self.floors_path = geojson(name, paths)
            if self.floors_path:
                break
        self.doors = [(p['id'], g) for p, g in feats if p.get('kind') == 'door']
        self.markers = [(p.get('marker') or p['id'], g) for p, g in feats if p.get('kind') == 'marker']
        self.zone_lines = [(p['id'], g) for p, g in feats if p.get('kind') == 'zone_line']
        rooms = {}
        for p, g in feats:
            if p.get('kind') != 'sub_area':
                continue
            r = rooms.setdefault(p.get('param'), {'sub_area': p.get('param'), 'rids': [], 'boxes': []})
            r['rids'].append(p.get('rid'))
            r['boxes'].append(g)
        floors = {}
        for p, g in walk:
            if p.get('kind') == 'interior' and p.get('sub_area') is not None:
                f = floors.setdefault(p['sub_area'], {'geoms': [], 'h': [], 'levels': set()})
                f['geoms'].append(g)
                f['h'] += list(p.get('h') or [])
                if p.get('level') is not None:
                    f['levels'].add(p['level'])
        for sa, r in rooms.items():
            r['box'] = shapely.union_all(r['boxes'])
            f = floors.get(sa)
            if f:
                r['floor'], r['source'] = shapely.union_all(f['geoms']), f'{name} (the baked floor)'
                r['height'] = [round(min(f['h']), 2), round(max(f['h']), 2)] if f['h'] else None
                r['levels'] = sorted(f['levels'])
                shapely.prepare(r['floor'])
            else:
                r['floor'] = r['height'] = r['levels'] = None
                r['source'] = (f'unknown: {name} has no floor for it' if self.floors_path else
                               f'unknown: no {" or ".join(FLOORS)} here')
        self.rooms = rooms

    def rooms_at(self, p, tol=0.5):
        """The sub-areas whose data floor holds point p, upper first."""
        hits = [r for r in self.rooms.values() if r['floor'] is not None and r['floor'].distance(p) <= tol]
        return sorted(hits, key=lambda r: -(r['height'] or [0, 0])[0])

    def sub_areas_at(self, p):
        """The ids of rooms_at(p); None (unknown) when no file gives the rooms' floors."""
        return [r['sub_area'] for r in self.rooms_at(p)] if self.floors_path else None

    def room(self, sa):
        r = self.rooms.get(sa)
        if r is None and isinstance(sa, str) and re.fullmatch(r'-?\d+', sa):
            r = self.rooms.get(int(sa))
        return r

    def stacked(self, r):
        """[(other room, 'above' | 'below')] whose floors overlap this one's by over a tenth of the smaller (known
        floors only)."""
        out = []
        for o in self.rooms.values():
            if o is r or o['floor'] is None or r['floor'] is None:
                continue
            common = o['floor'].intersection(r['floor']).area
            if common > 0.1 * min(o['floor'].area, r['floor'].area) > 0:
                mine, theirs = (r['height'] or [0])[0], (o['height'] or [0])[0]
                out.append((o, 'above' if theirs > mine else 'below'))
        return out


def room_key(lab):
    r = lab.get('room')
    if r is None:
        return None
    try:
        return int(r)
    except (TypeError, ValueError):
        return r


def ring_polygon(it):
    """The inside of an element: of a room's outline, drawn open at its doors, with its pieces joined end to end
    (svgq.outline_polygon); of any other its area, else each of its lines closed on itself."""
    if it.layer == 'interiors':
        return Q.outline_polygon(it)
    if not it.area.is_empty:
        return it.area
    polys = [shapely.make_valid(Polygon(pts)) for pts, _ in it.rings if len(pts) >= 3]
    return shapely.make_valid(shapely.union_all(polys)) if polys else Polygon()


def outlines(ds, room):
    """The drawn outlines (interiors) of a room: by data-sub-area or a room-<n> group, else those whose inside covers
    over a third of its data floor, as [(id, share of the data floor inside)]. Where the floor is unknown only the
    names count, and the share is None."""
    sa, floor = str(room['sub_area']), room['floor']
    out = []
    for d in ds:
        if d.kind != 'drawing':
            continue
        for it in d.items:
            if it.layer != 'interiors':
                continue
            named = it.el.get('data-sub-area') == sa or it.area_id == f'room-{sa}' or it.parent == f'room-{sa}'
            share = None
            if floor is not None:
                share = round(ring_polygon(it).intersection(floor).area / floor.area, 2) if floor.area else 0
            if named or (share or 0) > 1 / 3:
                out.append((it.name, share))
    return sorted(out, key=lambda t: -(t[1] or 0))


def suggest_anchor(room, data, drawn=None):
    """A point for the room's label: the pole of inaccessibility of its data floor, not under a room stacked above it,
    on drawn floor where there is some; None where its floor is unknown."""
    g = room['floor']
    if g is None:
        return None
    for o, rel in data.stacked(room):
        if rel == 'above':
            rest = g.difference(o['floor'])
            if rest.area > 0.2 * g.area:
                g = rest
    if drawn is not None and not drawn.is_empty:
        on = g.intersection(drawn)
        if on.area > 0.2 * g.area:
            g = on
    parts = getattr(g, 'geoms', [g])
    parts = [x for x in parts if x.geom_type == 'Polygon']
    if not parts:
        c = room['floor'].representative_point()
        return [round(c.x, 1), round(c.y, 1)]
    big = max(parts, key=lambda x: x.area)
    p = shapely.ops.polylabel(big, tolerance=0.5)
    return [round(p.x, 1), round(p.y, 1)]


def floor_all(d):
    """A drawing's floor: its floor pieces, context, and rooms (an outline drawn open at its doors taken closed)."""
    parts = [ring_polygon(it) if it.layer == 'interiors' else it.area for it in d.items
             if Q.FLOOR_LAYER.match(it.layer) or it.layer in ('interiors', 'context')]
    return shapely.union_all([g for g in parts if not g.is_empty])


def drawn_floor(ds):
    return shapely.union_all([floor_all(d) for d in ds if d.kind == 'drawing'])


# ---- shapes of labels ---------------------------------------------------------------------------------------------------

def all_floor(ds):
    """Everything drawn that an exit's road can be: the floors and the context, one shape."""
    got = [it.area for d in ds for it in d.items
           if (Q.FLOOR_LAYER.match(it.layer) or it.layer == 'context') and not it.area.is_empty]
    return shapely.union_all(got) if got else None


def printed_at(lab):
    """Where the label's note says the game map prints it, as a box: a place "gamemap: printed at (x, y)", or the
    text's own box "(x0-x1, y0-y1)". None when it gives neither: a note is plain text, and any of it is allowed."""
    m = GAMEMAP_AT.search(str((lab or {}).get('note') or ''))
    if not m:
        return None
    x0, x1, y0, y1 = (float(v) for v in (m[1], m[2] or m[1], m[3], m[4] or m[3]))
    return min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)


def as_printed(lab, bx):
    """Does the label stand where its note says the game map prints it (printed_at)?"""
    at = printed_at(lab)
    return at is not None and bx.distance(box(*at) if at[0] < at[2] and at[1] < at[3] else
                                          LineString([at[:2], at[2:]])) <= PRINTED_PX


def placing(lab, lay, bx, leader, floor):
    """What about a label's place is worth a look, in plain words: far from what it names with no leader, or an exit
    arrow that does not start at its road. Advice: a label where the game map prints it is never far."""
    out, at, ar = [], Point(lay['x'], lay['y']), arrow_line(lab)
    if leader is None:
        far = min(bx.distance(g) for g in (at, ar) if g is not None)
        if far > FAR_PX.get(lab.get('type'), FAR_ELSE) and not as_printed(lab, bx):
            out.append(f'is {far:.0f} px from {"its arrow" if ar is not None else "what it names"}, with no leader')
    if ar is not None and floor is not None:
        (x, y), (x1, y1) = ar.coords[0], ar.coords[-1]
        near = shapely.ops.nearest_points(Point(x, y), floor)[1]
        ux, uy = (x1 - x) / ar.length, (y1 - y) / ar.length
        beside = abs((near.x - x) * uy - (near.y - y) * ux)
        gap = math.hypot(near.x - x, near.y - y)
        where = f'({x:.0f}, {y:.0f}), the nearest drawn floor is at ({near.x:.0f}, {near.y:.0f})'
        if beside > ARROW_BESIDE:
            out.append(f'has an arrow that starts {beside:.0f} px beside its road: it starts at {where}')
        elif gap > ARROW_GAP:
            out.append(f'has an arrow that starts {gap:.0f} px past the end of its road: it starts at {where}')
    return out


def arrow_line(lab):
    """An exit's arrow in px, as compose draws it, or None."""
    ar = lab.get('arrow')
    m = (lab.get('anchor') or {}).get('map')
    if not ar or 'angle' not in ar or not m:
        return None
    t = math.radians(ar['angle'])
    ux, uy = math.cos(t), math.sin(t)
    g, ln, b = ar.get('gap', 0.0), ar.get('length', 40.0), arrow_scale(lab)
    ln = (min(ln, ARROW_HOME) if b < 1 else ln) + ARROW_TIP * b
    x, y = m
    return LineString([(x + ux * g, y + uy * g), (x + ux * (g + ln), y + uy * (g + ln))])


def arrow_scale(lab):
    return 0.8 if lab.get('style') == 'label.exit.residential' else 1.0


def arrow_shape(lab):
    """(an exit's whole arrow, its head alone) in px, as compose draws it (draw.arrow_head), or (None, None)."""
    ln = arrow_line(lab)
    if ln is None:
        return None, None
    (x0, y0), (x, y) = ln.coords
    ux, uy = (x - x0) / ln.length, (y - y0) / ln.length
    long, wide, notch = (v * min(arrow_scale(lab), ln.length / (ARROW_HEAD[0] + 4)) for v in ARROW_HEAD)
    at = lambda back, side: (x - ux * back - uy * side, y - uy * back + ux * side)
    head = Polygon([(x, y), at(long, wide / 2), at(long - notch, 0), at(long, -wide / 2)])
    return head.union(ln.buffer(1.0, cap_style='flat')), head


def head_hits(lab, obs, shapes):
    """What an exit's arrowhead lies on, in plain words: drawn lines (`obs`, as Q.obstacles) and the labels in `shapes`
    ({id: (box, leader)}), its own too. Advice."""
    head = arrow_shape(lab)[1]
    if head is None:
        return []
    on = sorted({f'{what} {n}' for what, n, g in obs if head.intersects(g)}
                | {f'label {o}' if o != lab.get('id') else 'its own label' for o, (g, _) in shapes.items() if head.intersects(g)})
    return [f'has an arrowhead on {", ".join(on)}'] if on else []


def shapes_of(labels):
    """{id: (box polygon, leader line or None, arrow or None, layout)} of the labels whose box is known here."""
    out = {}
    for lab in labels:
        lay = Q.label_layout(lab)
        if lay is None:
            continue
        out[lab.get('id')] = (Q.label_shape(lay), Q.leader_line(lab, lay), arrow_shape(lab)[0], lay)
    return out


def pts(g):
    """The points of an intersection, rounded (a run along a line by its middle)."""
    if g.is_empty:
        return []
    if g.geom_type == 'Point':
        return [[round(g.x, 1), round(g.y, 1)]]
    if g.geom_type in ('LineString', 'LinearRing'):
        c = g.interpolate(0.5, normalized=True)
        return [[round(c.x, 1), round(c.y, 1)]]
    out = []
    for x in getattr(g, 'geoms', []):
        out += pts(x)
    return out


def along(line, g, near=ALONG_PX):
    """How long `line` runs within `near` px of `g`."""
    return line.intersection(g.buffer(near, cap_style='flat' if g.geom_type.endswith('LineString') else 'round')).length


# ---- leaders ------------------------------------------------------------------------------------------------------------

class Scene:
    """What a label meets: the obstacles of the SVGs, the other labels and exits, the data."""

    def __init__(self, ds, labels, exits=(), paths=()):
        self.ds = ds
        self.obs = [(lay, name, g) for lay, name, g in Q.obstacles(ds) if not g.is_empty]
        self.tree = shapely.STRtree([g for _, _, g in self.obs])
        self.labels = list(labels)
        self.exits = list(exits)
        self.shapes = shapes_of(self.labels + self.exits)
        self.data = Data(list(paths) + [d.path for d in ds])
        self._drawn = self._water = None
        self.lines = {}
        for d in ds:
            for it in d.items:
                if it.layer in LINE_LAYERS and it.lines and 'rm-s-wood' not in it.cls:
                    self.lines.setdefault(it.parent or it.name, (it.layer, shapely.union_all(it.lines)))

    @property
    def drawn(self):
        if self._drawn is None:
            self._drawn = drawn_floor(self.ds)
        return self._drawn

    def floor_pieces(self, p):
        out = []
        for d in self.ds:
            if d.kind != 'drawing':
                continue
            for it in d.items:
                if Q.FLOOR_LAYER.match(it.layer) or it.layer in ('interiors', 'context'):
                    inside = it.area if it.layer != 'interiors' else ring_polygon(it)   # a room drawn open
                    if not inside.is_empty and inside.covers(p):
                        out.append(it.name)
        return out

    def free_lines(self, p, line, own):
        """(names of the lines of the building the leader starts in, names of the lines along drawn water) among those
        it crosses: neither counts against it. The game map prints leaders over both."""
        home, areas = set(), []
        for d in self.ds:
            for it in d.items:
                if it.layer in ('landmarks', 'buildings'):
                    ring = ring_polygon(it)
                    if not ring.is_empty and ring.distance(p) <= STROKE_PX:
                        home.add(it.parent or it.name)
                        areas.append(ring)
        shell = shapely.union_all(areas) if areas else None
        shore = set()
        if self._water is None:
            self._water = Q.water_areas(self.ds) or Point()
        for n, (_, g) in self.lines.items():
            if n in home or not g.intersects(line):
                continue
            hit = line.intersection(g)
            if shell is not None and hit.distance(shell) <= EDGE_PX:
                if n not in own:
                    home.add(n)
            elif not self._water.is_empty and hit.distance(self._water) <= EDGE_PX:
                shore.add(n)
        return home, shore

    def crossings(self, line, me=None, skip_at=None):
        """[{what, id, at}] of everything `line` crosses: lines and shapes of the SVGs, other labels' boxes, leaders
        and exit arrows. A touch within STROKE_PX of `skip_at` (where the leader starts) is not a crossing."""
        out = []
        start = Point(skip_at).buffer(STROKE_PX) if skip_at is not None else None
        for j in self.tree.query(line, predicate='intersects'):
            lay, name, g = self.obs[j]
            hit = line.intersection(g)
            if start is not None and start.covers(hit):
                continue
            out.append({'what': lay, 'id': name, 'at': pts(hit)[:4]})
        for oid, (bx, ld, ar, _) in self.shapes.items():
            if oid == me:
                continue
            for what, g in (('label', bx), ('leader', ld), ('arrow', ar)):
                if g is not None and line.intersects(g):
                    hit = line.intersection(g)
                    if start is not None and start.covers(hit):
                        continue
                    out.append({'what': what, 'id': oid, 'at': pts(hit)[:4]})
        return out


def dot_room(lab, p, scene):
    """What is wrong with where a leader's dot sits, None or {id, px, better: (x, y, px) or None}: it touches a wall, or lies close to a
    line while the same open ground has more room near by. A small house has none, and the dot of an exit or a lift sits where that is."""
    if lab['leader'].get('start') != 'dot' or lab.get('type') == 'exit' or re.match(r'exit\.|(\w+\.)?(lift|elevator)', str(lab.get('id'))):
        return None
    near = [(g.distance(p), n, layer) for n, (layer, g) in scene.lines.items() if g.distance(p) < DOT_PX + 2 * DOT_ROUND]
    d, n, layer = min(near, default=(math.inf, None, None))
    if not STROKE_PX < d < DOT_PX:                   # on the stroke itself is a note of its own
        return None
    ink = shapely.union_all([scene.lines[k][1] for _, k, _ in near])
    a = np.arange(-DOT_ROUND, DOT_ROUND + 1, 2)
    x, y = (v.ravel() for v in np.meshgrid(a, a))
    off = np.hypot(x, y)
    x, y, off = (v[off <= DOT_ROUND] for v in (x + p.x, y + p.y, off))
    spots = shapely.points(x, y)
    ok = ~shapely.intersects(shapely.linestrings([[(p.x, p.y), q] for q in zip(x, y)]), ink)
    if scene.drawn.covers(p):
        ok &= shapely.covers(scene.drawn, spots)
    free = np.where(ok, shapely.distance(spots, ink), -1)
    k = int(np.argmax(np.minimum(free, 2 * DOT_PX) - .15 * off))      # rather near than freer still
    better = (round(float(x[k])), round(float(y[k])), round(float(free[k]))) if free[k] >= d + DOT_GAIN else None
    return {'id': n, 'px': round(d, 1), 'better': better} if better or d <= DOT_TOUCHES and layer.startswith('walls') else None


def misses(lab, p, scene):
    """(name, px) of the drawn building that shares a word with the label's id, when the leader ends just outside it."""
    if lab.get('type') != 'building':
        return None
    words = lambda s: set(re.findall(r'[a-z]{4,}', str(s).lower())) - {'building', 'house', 'shop', 'tower', 'place', 'landmark', 'lines', 'door', 'room',
                                                                      'north', 'south', 'east', 'west', 'name', 'guild'}
    mine, near = words(lab.get('id')), []
    for d in scene.ds:
        for it in d.items:
            if it.layer in ('landmarks', 'buildings') and mine & words(it.parent or it.name):
                g = ring_polygon(it)
                if not g.is_empty:
                    near.append((g.distance(p), it.parent or it.name))
    d, n = min(near, default=(0, None))
    return (n, round(d, 1)) if STROKE_PX < d <= SHAPE_PX else None


def leader_report(lab, scene):
    """A label's leader: where it ends (the anchor), what it crosses, what it runs along or beside."""
    lid = lab.get('id')
    shp = scene.shapes.get(lid)
    if shp is None:
        return {'id': lid, 'leader': None, 'problem': 'no anchor, or a text only compose knows'}
    bx, line, _, lay = shp
    if line is None:
        return {'id': lid, 'leader': None}
    x, y = lay['x'], lay['y']
    p = Point(x, y)
    coords = [[round(a, 1), round(b, 1)] for a, b in line.coords]
    data = scene.data
    rooms = data.rooms_at(p)
    want = room_key(lab)
    room = data.room(want) if want is not None else None
    end = {'at': [round(x, 1), round(y, 1)], 'floor': scene.floor_pieces(p), 'sub_areas': data.sub_areas_at(p),
           'room': want}
    if want is None and data.rooms:       # no `room`: the one whose floor or door box it is in, or whose floor is near
        near = rooms or [r for r in data.rooms.values() if r['box'].covers(p)]
        known = [r for r in data.rooms.values() if r['floor'] is not None]
        if not near and known:
            r = min(known, key=lambda r: r['floor'].distance(p))
            near = [r] if r['floor'].distance(p) <= 16 else []
        if near:
            room = near[0]
            end['room'], end['room_inferred'] = room['sub_area'], True
    if room is not None:
        floor = room['floor']                             # None: unknown, so no verdict on the end
        end['room_floor_px'] = round(floor.distance(p), 1) if floor is not None else None
        end['on_room_floor'] = bool(floor.distance(p) <= 0.5) if floor is not None else None
        end['room_floor_source'] = room['source']
        end['room_outline'] = [i for i, _ in outlines(scene.ds, room)]
        end['room_markers'] = ([m for m, g in data.markers if floor.buffer(4).covers(g)] if floor is not None
                               else None)
    if scene.data.doors:
        did, dg = min(scene.data.doors, key=lambda t: t[1].distance(p))
        end['door'] = {'id': did, 'px': round(dg.distance(p), 1)}
    end['on_stroke'] = sorted({n for n, (lay_, g) in scene.lines.items() if g.distance(p) <= STROKE_PX})
    end['tight'] = dot_room(lab, p, scene)
    end['misses'] = misses(lab, p, scene) if room is None else None
    cross = scene.crossings(line, me=lid, skip_at=(x, y))
    own = set(end.get('room_outline', []))
    home, shore = scene.free_lines(p, line, own)       # its own building's lines, and the edges of water
    lines_crossed = sorted({c['id'] for c in cross if c['what'] in LINE_LAYERS} - home - shore)
    free = {'own_building': home & {c['id'] for c in cross}, 'water_edges': shore & {c['id'] for c in cross}}
    runs = []
    for n, (layer, g) in scene.lines.items():
        if not g.intersects(line.buffer(ALONG_PX)):
            continue
        ln = along(line, g)
        if ln > ALONG_LEN and n not in home:
            runs.append({'id': n, 'layer': layer, 'px': round(ln, 1)})
    beside = []
    for oid, (_, ld, _, _) in scene.shapes.items():
        if oid == lid or ld is None or not ld.intersects(line.buffer(BESIDE_PX)):
            continue
        ln = along(line, ld, BESIDE_PX)
        if ln > ALONG_LEN:
            beside.append({'id': oid, 'px': round(ln, 1)})
    r = {'id': lid, 'text': ' / '.join(lay['lines']), 'leader': {'points': coords, 'shape': lab['leader'].get(
        'shape', 'straight'), 'length': round(line.length, 1), 'bends': max(len(coords) - 2, 0)},
         'end': end, 'crossings': cross, 'lines_crossed': lines_crossed,
         'own_outline_crossed': sorted(own & set(lines_crossed)), **{k: sorted(v) for k, v in free.items()}, 'along': runs, 'beside': beside, 'kinks': Q.kinks(line),
         'own_label': line.distance(bx) < lay['size'] * 0.1}
    r['notes'] = leader_notes(r)
    return r


def leader_notes(r):
    """What a leader report shows against the rules, in plain words (advice, nothing refused)."""
    e, out = r['end'], []
    where = 'its anchor is in or near' if e.get('on_room_floor') is not None else 'whose door box its anchor is in'
    guess = f' (the room {where}: no `room` given)' if e.get('room_inferred') else ''
    if e.get('room') is not None:
        if e.get('on_room_floor') is None:
            out.append(f'room {e["room"]}{guess}: whether it ends on the data floor is not known ('
                       + e.get('room_floor_source', 'unknown: features.geojson has no such room')
                       .removeprefix('unknown: ') + ')')
        elif e['on_room_floor']:
            out.append(f'ends on room {e["room"]}\'s data floor{guess}')
        else:
            out.append(f'ends {e["room_floor_px"]:g} px off room {e["room"]}\'s data floor{guess}'
                       + (f' (on room {", ".join(map(str, e["sub_areas"]))})' if e['sub_areas'] else '')
                       + (f', at the door {e["door"]["id"]}' if (e.get('door') or {}).get('px', 99) <= DOT_PX else '')
                       + ': `svgq room` gives a point on it')
    if not e['floor']:
        out.append('ends on no drawn floor')
    if e['on_stroke']:
        out.append(f'ends on the stroke of {", ".join(e["on_stroke"])}')
    if e.get('tight'):
        x = e['tight']
        out.append(f'has its dot {x["px"]:g} px from {x["id"]}' + (': {0},{1} has {2} px free'.format(*x['better']) if x['better'] else ''))
    if e.get('misses'):
        out.append('ends {1:g} px outside {0}'.format(*e['misses']))
    if r.get('own_label'):
        out.append('touches its own label, or hooks round into it')
    n = len(r['lines_crossed'])
    if n:
        out.append(f'crosses {n} line{"s" if n > 1 else ""}: {", ".join(r["lines_crossed"])}'
                   + (f' ({", ".join(r["own_outline_crossed"])}: its own room\'s outline)'
                      if r['own_outline_crossed'] else '')
                   + (' (one line may be crossed: its own room\'s outline, or the street edge)' if n > 1 else ''))
    for k, what in (('own_building', "its own building's lines"), ('water_edges', "the water's edge")):
        if r.get(k):
            out.append(f'also crosses {what}, which is fine: {", ".join(r[k])}')
    for c in r['crossings']:
        if c['what'] in ('label', 'leader', 'arrow'):
            out.append(f'crosses the {c["what"]} of {c["id"]}')
    for x in r['along']:
        out.append(f'runs along {x["id"]} ({x["layer"]}) for {x["px"]:g} px')
    for x in r['beside']:
        out.append(f'runs beside the leader of {x["id"]} for {x["px"]:g} px (within {BESIDE_PX:g})')
    out += r['kinks']
    return out


def leader_problems(r):
    """The notes of a leader report that go against the rules (not those that say it ends well or that its floor is
    unknown): what the verdict line names."""
    if r.get('leader') is None:
        return [r.get('problem', 'no leader')]
    ok = ('ends on room ', 'room ', 'also crosses ')
    return [x for x in r['notes'] if not x.startswith(ok) and not x.startswith('crosses 1 line:')]


def told_before(r):
    """The problems of a leader that the same label's leader has on the approved original of an alternate too."""
    was = next((o for o in Q.of_original('leaders') or [] if o['id'] == r['id']), None)
    if was is None:
        return []
    lines = re.compile(r'crosses \d+ lines?: ([^(]*)')
    plain = lambda x: re.sub(r'\d+(\.\d+)? px', 'px', x)
    names = lambda x: {n.strip() for n in lines.match(x)[1].split(',')} if lines.match(x) else None
    old = leader_problems(was)
    return [x for x in leader_problems(r) if any(plain(x) == plain(o) or names(x) and names(o) and names(x) <= names(o) for o in old)]


def cmd_leaders(a):
    labels = Q.read_labels(Q.labels_file(a))
    ds = Q.docs(a)
    if a.label:
        missing = set(a.label) - {lab.get('id') for lab in labels}
        if missing:
            raise Q.Wrong(f'no label {", ".join(sorted(missing))}')
    known = {lab.get('id') for lab in labels}
    exits = [e for e in Q.exit_labels(a.labels) if e.get('id') not in known]
    scene = Scene(ds, labels, exits, [Q.labels_file(a)])
    rows = [leader_report(lab, scene) for lab in labels + exits
            if lab.get('leader') and (not a.label or lab.get('id') in a.label)]
    text = []
    for r in rows:
        if r.get('leader') is None:
            text.append(f'{r["id"]}: {r.get("problem", "no leader")}')
            continue
        ld = r['leader']
        text.append(f'{r["id"]}  "{r["text"]}"  {ld["shape"]}, {ld["length"]:g} px, {ld["bends"]} bends, from '
                    f'{Q.fmt(r["end"]["at"][0])},{Q.fmt(r["end"]["at"][1])}')
        e = r['end']
        where = [f'floor {", ".join(e["floor"])}' if e['floor'] else 'no drawn floor']
        if e.get('door'):
            where.append(f'door {e["door"]["id"]} {e["door"]["px"]:g} px away')
        if e.get('room_outline') is not None:
            where.append(f'room outline {", ".join(e["room_outline"]) or "(none found)"}')
        if e.get('room_markers'):
            where.append(f'markers {", ".join(e["room_markers"])}')
        text.append('    end: ' + '; '.join(where))
        text += [f'    {x}' for x in r['notes']]
        for c in r['crossings']:
            text.append(f'    crossing {c["what"]} {c["id"]} at ' + ' '.join(f'{Q.fmt(p[0])},{Q.fmt(p[1])}'
                                                                            for p in c['at']))
    text.append(f'{len(rows)} leaders. Rules: ends on its room\'s data floor; crosses at most one line (its own '
                f'outline, or the street edge); never along a line (<{ALONG_PX:g} px for >{ALONG_LEN:g} px) nor beside '
                f'another leader (<{BESIDE_PX:g} px)')
    old = {r['id']: told_before(r) for r in rows}
    text += [f'  {Q.TOO}: {i} {", ".join(p)}' for i, p in old.items() if p]
    bad = [(r['id'], [x for x in leader_problems(r) if x not in old[r['id']]]) for r in rows]
    bad = [(i, p) for i, p in bad if p]               # verdict first (2026-12-21): every problem on the first line
    n = sum(bool(p) for i, p in old.items() if i not in dict(bad))
    text.insert(0, (f'leaders: NOT OK, {len(bad)} of {len(rows)}: ' + '; '.join(f'{i} {", ".join(p)}' for i, p in bad)
                    + (f'; {n} more {Q.TOO}' if n else ''))
                if bad else f'leaders: OK: nothing but {n} {Q.TOO}' if n else f'leaders: OK: all {len(rows)} leaders keep the rules')
    Q.emit(a, rows, text)


# ---- labels --full ------------------------------------------------------------------------------------------------------

def frame_sides(b):
    lo, hi = FRAME
    return [s for s, out in (('left', b[0] < lo), ('top', b[1] < lo), ('right', b[2] > hi), ('bottom', b[3] > hi))
            if out]


def full_rows(rows, labels, labels_all, exits, ds, a):
    """svgq labels rows with --full's fields, and a row for each exit label compose places that labels.json lacks."""
    scene = Scene(ds, labels_all, exits, [Q.labels_file(a)])
    by_id = {lab.get('id'): lab for lab in list(labels_all) + list(exits)}
    exit_ids = {e.get('id') for e in exits} | {lab.get('id') for lab in labels_all if lab.get('type') == 'exit'}
    extra = Q.label_rows(exits, ds, [x for x in labels_all]) if exits and not a.label else []
    for r in extra:
        r['placed_by'] = 'compose, from exits.json'
    out = []
    for r in rows + extra:
        lab = by_id.get(r['id']) or {}
        shp = scene.shapes.get(r['id'])
        r['type'] = lab.get('type')
        r['class'] = Q.label_class(lab) if lab else None
        r['anchor'] = (lab.get('anchor') or {}).get('map')
        if shp is None:
            out.append(r)
            continue
        bx, ld, ar, lay = shp
        r['size_px'] = lay['size']
        r['leader'] = [[round(x, 1), round(y, 1)] for x, y in ld.coords] if ld is not None else None
        p = Point(lay['x'], lay['y'])
        r['room'] = room_key(lab)
        r['sub_areas'] = scene.data.sub_areas_at(p)
        near = [(g.distance(bx), f'{lay_} {name}') for lay_, name, g in scene.obs]
        near += [(g.distance(bx), f'label {oid}') for oid, (g, _, _, _) in scene.shapes.items() if oid != r['id']]
        d, what = min(near, default=(None, None), key=lambda t: t[0])
        r['clearance'] = {'px': round(d, 1), 'to': what} if d is not None else None
        r['frame'] = frame_sides(bx.bounds)
        r['exits'] = sorted(oid for oid in exit_ids if oid != r['id'] and oid in scene.shapes and any(
            g is not None and bx.intersects(g) for g in scene.shapes[oid][:3]))
        out.append(r)
    return out


BEFORE = 'labels.before.json'                # the labels' places before `mg fresh` (oldlabels.py)
MOVED_PX = 24.0                              # a name whose text stands this far from its old place moved


def moved(labels, path):
    """[{id, px, from, to}] the labels that stand MOVED_PX or more from their place in labels.before.json beside `path`, by the middle of
    the text; [] without that file. An old label is the same one by its id and text, else by its text, the nearest first, else by its id."""
    old = beside(BEFORE, [path])
    if not old:
        return []
    name = lambda lab: re.sub(r'\W', '', json.dumps((lab.get('label') or {}).get('text'), ensure_ascii=False).replace('\\n', '')).lower()

    def middle(a, b):
        lays = [Q.label_layout(x) for x in (a, b)]
        if all(lays):
            return [Q.text_shape(x).centroid.coords[0] for x in lays]
        return [[p + q for p, q in zip(x['anchor']['map'], x['label'].get('offset') or (0, 0))] for x in (a, b)]     # a text only mapgen knows
    pairs = []
    for i, a in enumerate(Q.read_labels(old)):
        for j, b in enumerate(labels):
            ids, names = a.get('id') == b.get('id'), name(a) == name(b)
            if (ids or names) and all((x.get('anchor') or {}).get('map') and x.get('label') for x in (a, b)):
                p, q = middle(a, b)
                pairs.append((0 if ids and names else 1 if names else 2, math.dist(p, q), i, j, p, q))
    out, done = {}, set()
    for _, d, i, j, p, q in sorted(pairs, key=lambda x: x[:4]):
        if i in done or j in out:
            continue
        done.add(i)
        out[j] = {'id': labels[j].get('id'), 'px': round(d), 'from': [round(v) for v in p], 'to': [round(v) for v in q]}
    return [out[j] for j in sorted(out) if out[j]['px'] >= MOVED_PX]


def full_text(r):
    if r.get('box') is None:
        return []
    out = [f'{r.get("type") or "-"}, class {r.get("class")} ({r.get("size_px")} px), anchor '
           f'{" ".join(Q.fmt(v) for v in r["anchor"]) if r.get("anchor") else "-"}'
           + (f', room {r["room"]}' if r.get('room') is not None else '')
           + (f', on room {", ".join(map(str, r["sub_areas"]))}' if r.get('sub_areas') else '')]
    if r.get('leader'):
        out.append('leader ' + ' '.join(f'{Q.fmt(x)},{Q.fmt(y)}' for x, y in r['leader']))
    if r.get('clearance'):
        out.append(f'clearance {r["clearance"]["px"]:g} px (to {r["clearance"]["to"]})')
    if r.get('frame'):
        out.append(f'past the grid frame ({FRAME[0]}-{FRAME[1]} px) on the {", ".join(r["frame"])}')
    if r.get('exits'):
        out.append(f'overlaps exit {", ".join(r["exits"])}')
    if r.get('placed_by'):
        out.append(f'placed by {r["placed_by"]}')
    return out


# ---- labelspot --rank / --all -------------------------------------------------------------------------------------------

def variants(lab, allow):
    """[(name, label dict)] to try: the label as it is, then (when `allow`) wrapped on two lines, one class smaller,
    and both."""
    out = [('as is', lab)]
    if not allow:
        return out
    lb = lab.get('label') or {}
    text = Q.text_of(lb.get('text')) or ''
    size = Q.LABEL_SIZE[Q.label_class(lab)][0]
    words = text.split()
    if Q.label_class(lab) == 'sea':                          # one word to a line, and never in smaller letters (N-14)
        return out + ([('one word to a line', _with(lab, {'label.text': '\n'.join(words), 'label.wrap': None}))] if '\n' not in text and len(words) > 1 else [])
    if len(words) > 1 and '\n' not in text and not lb.get('wrap'):
        width = max(max(len(w) for w in words), math.ceil(len(text) / 2)) * Q.GLYPH_EM * size
        while len(Q.wrap(text, width, size)) > 2:
            width += Q.GLYPH_EM * size
        out.append((f'wrap {width:g}', _with(lab, {'label.wrap': width})))
    typ, cls = SMALLER.get(Q.label_class(lab), (None, None))
    if typ and not lab.get('style'):
        out.append((f'type {typ} ({Q.LABEL_SIZE[cls][0]} px)', _with(lab, {'type': typ})))
        if len(out) > 2:
            out.append((f'type {typ}, {out[1][0]}', _with(out[1][1], {'type': typ})))
    return out


def _with(lab, changes):
    new = json.loads(json.dumps(lab))
    for k, v in changes.items():
        set_path(new, k, v)
    return new


def _grown(geoms, clear):
    """The shapes grown by `clear`, prepared for many tests, as an array."""
    out = np.array(geoms, dtype=object)
    if clear > 0 and len(out):
        out = shapely.buffer(out, clear, quad_segs=16)            # as Geometry.buffer does
    shapely.prepare(out)
    return out


def _obstacles(scene, soft, clear):
    """(the hard obstacles, their grown shapes, the soft ones, their shapes and tree, the drawn lines
    that are not soft and their tree), made once for a scene: a search
    ranks every label and its variants against the same ones."""
    kept = scene.__dict__.setdefault('_grown', {})
    key = (tuple(soft), clear)
    if key not in kept:
        hard = [o for o in scene.obs if o[0] not in soft]
        softs = [o for o in scene.obs if o[0] in soft]
        sg = _grown([g for _, _, g in softs], 0)
        lines = [(n, g) for n, (lay_, g) in scene.lines.items() if lay_ not in soft]
        kept[key] = (hard, _grown([g for _, _, g in hard], clear), softs, sg, shapely.STRtree(sg) if len(sg) else None,
                     lines, shapely.STRtree([g for _, g in lines]))
    return kept[key]


def _hits(tree, shapes, boxes):
    """How many of the tree's shapes each box meets. The shapes are prepared, which a query with a predicate, that
    prepares the boxes, does not use."""
    b, g = tree.query(boxes)
    return np.bincount(b[shapely.intersects(shapes[g], boxes[b])], minlength=len(boxes))


def rank(lab, anchor, target, scene, area, radius, step, clear, soft, avoid, keep, with_leader=True):
    """Every box of the label near `target`, best first: [(score, spot)]. The score is (penalty, leader length in 8 px
    steps, distance), the penalty PENALTY's weights times the box's crossings, the grid lines through it, the leader's
    crossings and runs along lines, and the soft crossings of both."""
    lay0 = Q.label_layout(_with(lab, {'anchor.map': list(anchor), 'label.offset': [0, 0]}))
    if lay0 is None:
        return []
    b0, up = Q.text_shape(lay0).bounds, Q.turned(lay0)       # as `labels` measures it
    w, h = b0[2] - b0[0], b0[3] - b0[1]
    hard, hgrown, softs, sgeoms, stree, lines, ltree = _obstacles(scene, soft, clear)
    hard = hard + [('label', n, g) for n, g in avoid]
    hgrown = np.concatenate([hgrown, _grown([g for _, g in avoid], clear)])
    htree = shapely.STRtree(hgrown) if hard else None
    tx, ty = target
    r = int(radius / step)
    offs = np.arange(-r, r + 1) * step
    dx, dy = np.meshgrid(offs, offs)
    cx, cy = (tx + dx).ravel(), (ty + dy).ravel()
    dist = np.hypot(cx - tx, cy - ty)
    x0, y0 = cx - w / 2, cy - h / 2
    lo, hi = FRAME[0] + Q.FRAME_MARGIN, FRAME[1] - Q.FRAME_MARGIN
    ok = (dist <= radius) & (x0 >= lo) & (y0 >= lo) & (x0 + w <= hi) & (y0 + h <= hi)
    idx = np.nonzero(ok)[0]
    boxes = shapely.box(x0[idx], y0[idx], x0[idx] + w, y0[idx] + h)
    if area is not None:
        keep_in = shapely.contains(area.buffer(1e-6), boxes)
        idx, boxes = idx[keep_in], boxes[keep_in]
    if not len(idx):
        return []
    nh = np.zeros(len(idx), int)
    if htree is not None:
        nh = _hits(htree, hgrown, boxes)
    ns = np.zeros(len(idx), int)
    if stree is not None:
        ns = _hits(stree, sgeoms, boxes)
    top, bot = (x0[idx], x0[idx] + w) if up else (y0[idx], y0[idx] + h)
    grid = np.zeros(len(idx), int)
    for k in range(Q.CELLS + 1):
        gy = Q.ORIGIN + k * Q.CELL
        grid += ((top + 0.01 < gy) & (gy < bot - 0.01)).astype(int)
    pre = PENALTY['box'] * nh + PENALTY['grid'] * grid + PENALTY['soft'] * ns
    order = np.lexsort((dist[idx], pre))
    spread = max(min(w, h) / 2, step)
    chosen = []
    for j in order:
        x, y = float(cx[idx[j]]), float(cy[idx[j]])
        if any(abs(x - c[1]) < spread and abs(y - c[2]) < spread for c in chosen):
            continue
        chosen.append((j, x, y))
        if len(chosen) >= max(keep * 6, 30):
            break
    out = []
    ax, ay = anchor
    for j, x, y in chosen:
        bx = boxes[j]
        bxs = [hard[i][1] for i in (htree.query(bx, predicate='intersects') if htree is not None else [])]
        sxs = [softs[i][1] for i in (stree.query(bx, predicate='intersects') if stree is not None else [])]
        off = [round(x - w / 2 - b0[0], 1), round(y - h / 2 - b0[1], 1)]
        leader, lcross, lsoft, llen = None, [], [], 0.0
        if with_leader and bx.buffer(lay0['size'] * 0.6).disjoint(Point(ax, ay)):
            best = None
            for shape_ in ('straight', 'elbow'):
                fake = _with(lab, {'anchor.map': [ax, ay], 'label.offset': off,
                                   'leader': {'points': [], 'shape': shape_, 'start': ((lab.get('leader') or {})
                                                                                      .get('start', 'dot'))}})
                fl = Q.label_layout(fake)
                line = Q.leader_line(fake, fl)
                if line is None:
                    continue
                hits = [hard[i] for i in (htree.query(line, predicate='intersects') if htree is not None else [])]
                start = Point(ax, ay).buffer(STROKE_PX)
                hc = sorted({n for lay_, n, g in hits if not start.covers(line.intersection(g))})
                sc = sorted({softs[i][1] for i in (stree.query(line, predicate='intersects') if stree is not None
                                                   else [])})
                near = ltree.query(line.buffer(ALONG_PX), predicate='intersects')
                runs = [lines[i][0] for i in sorted(near) if along(line, lines[i][1]) > ALONG_LEN]
                cand = ((len(hc) + len(runs), len(sc), round(line.length / 8)), shape_, line, hc + [
                    f'{n} (along)' for n in runs], sc)
                if best is None or cand[0] < best[0]:
                    best = cand
            if best is not None:
                _, shape_, line, lcross, lsoft = best
                llen = line.length
                leader = {'points': [], 'shape': shape_, 'length': round(llen, 1),
                          'line': [[round(p, 1), round(q, 1)] for p, q in line.coords]}
        pen = (PENALTY['box'] * len(bxs) + PENALTY['grid'] * int(grid[j]) + PENALTY['leader'] * len(lcross)
               + PENALTY['soft'] * (len(sxs) + len(lsoft)))
        score = (pen, round(llen / 8), round(float(dist[idx[j]]), 1))
        out.append((score, {'box': [round(v, 1) for v in bx.bounds], 'centre': [round(x, 1), round(y, 1)],
                            'distance': round(float(dist[idx[j]]), 1), 'offset': off, 'gridlines': int(grid[j]),
                            'crosses': sorted(set(bxs)), 'soft': sorted(set(sxs) | set(lsoft)),
                            'leader': leader, 'leader_crosses': lcross}))
    out.sort(key=lambda t: t[0])
    return out


_NUM = r'\s*(-?\d+(?:\.\d+)?)(?:\s*[-\u2013]\s*(\d+(?:\.\d+)?))?\s*'                     # 941 or 941-1319
GAMEMAP_AT = re.compile(rf'gamemap:[^()]*\({_NUM},{_NUM}\)')                         # printed_at's two forms


def _target_and_area(a, lab, ds):
    area = None
    if a.area:
        area = box(*a.area)
    elif a.within:
        for d in ds:
            el = d.by_id.get(a.within)
            if el is None:
                continue
            its = [it for it in d.items if it.el is el or el in it.el.iterancestors()]
            area = shapely.union_all([ring_polygon(it) for it in its])
            break
        if area is None or area.is_empty:
            raise Q.Wrong(f'--within {a.within}: no element or area group with an inside of that id')
    printed = printed_at(lab)
    if a.at:
        target = tuple(a.at)
    elif printed:                                 # the game map's place wins over the anchor's pull (244's F003)
        target = ((printed[0] + printed[2]) / 2, (printed[1] + printed[3]) / 2)
    elif lab is not None and (lab.get('anchor') or {}).get('map'):
        target = tuple(lab['anchor']['map'])
    elif area is not None:
        c = area.representative_point()
        target = (c.x, c.y)
    else:
        raise Q.Wrong('where? give --at X Y, --area or --within (or --label, whose anchor is the target)')
    return target, area


def place(lab, scene, a, ds, avoid, try_variants=True):
    """The ranked spots of one label (every variant together), best first, as [(score, variant, spot)]."""
    target, area = _target_and_area(a, lab, ds)
    anchor = tuple(lab['anchor']['map']) if (lab.get('anchor') or {}).get('map') else target
    got = []
    for name, v in variants(lab, False):
        got += [(s, name, v, sp) for s, sp in rank(v, anchor, target, scene, area, a.radius, a.step, a.clear,
                                                    a.soft, avoid, a.n)]
    if try_variants and (not got or got[0][0][0] > 0):
        for name, v in variants(lab, True)[1:]:
            got += [(s, name, v, sp) for s, sp in rank(v, anchor, target, scene, area, a.radius, a.step, a.clear,
                                                        a.soft, avoid, a.n)]
    # The game map's size wins (2026-12-21): the label as it is comes first while its best box crosses no more than a
    # soft line; a wrap or a smaller type only when it does not fit there.
    keep = any(t[1] == 'as is' and t[0][0] < PENALTY['leader'] for t in got)
    got.sort(key=lambda t: ((t[1] != 'as is') if keep else 0, t[0], t[1] != 'as is'))
    return got


def spot_fields(lab, name, v, sp):
    """The labels.json fields that put the label there."""
    f = {'label.offset': sp['offset']}
    if v.get('type') != lab.get('type'):
        f['type'] = v['type']
    if (v.get('label') or {}).get('wrap') != (lab.get('label') or {}).get('wrap'):
        f['label.wrap'] = v['label']['wrap']
    if sp['leader']:
        old = lab.get('leader') or {}
        f['leader'] = {'points': [], 'shape': sp['leader']['shape'], 'start': old.get('start', 'dot')}
    elif lab.get('leader'):
        f['leader'] = None
    return f


def spot_text(score, name, sp, fields=None):
    bits = [f'{sp["distance"]:6.1f} px  box {Q.fmt_box(sp["box"])}  offset {Q.fmt(sp["offset"][0])} '
            f'{Q.fmt(sp["offset"][1])}']
    if name != 'as is':
        bits.append(f'[{name}]')
    if sp['leader']:
        bits.append(f'{sp["leader"]["shape"]} leader {sp["leader"]["length"]:g} px')
    what = []
    if sp['crosses']:
        what.append(f'box crosses {", ".join(sp["crosses"])}')
    if sp['gridlines']:
        what.append(f'{sp["gridlines"]} grid line{"s" if sp["gridlines"] > 1 else ""} through it')
    if sp['leader_crosses']:
        what.append(f'leader crosses {", ".join(sp["leader_crosses"])}')
    if sp['soft']:
        what.append(f'soft: {", ".join(sp["soft"])}')
    line = '  ' + '  '.join(bits) + ('  — ' + '; '.join(what) if what else '  — clear')
    out = [line]
    if fields:
        out.append('      set: ' + ' '.join(f'{k}={json.dumps(v, separators=(",", ":"))}' for k, v in fields.items()))
    return out


def cmd_labelspot_rank(a):
    ds = Q.docs(a)
    labels = []
    try:
        labels = Q.read_labels(Q.labels_file(a))
    except Q.Wrong:
        if a.label or a.all:
            raise
    known = {lab.get('id') for lab in labels}
    exits = [e for e in Q.exit_labels(a.labels) if e.get('id') not in known]
    paths = [Q.labels_file(a)] if labels else []
    if a.all:
        ids = a.label or [lab.get('id') for lab in labels if lab.get('type') != 'exit']
    else:
        if a.label and len(a.label) > 1:
            raise Q.Wrong('one --label at a time; --all places several together')
        ids = a.label or []
    by_id = {lab.get('id'): lab for lab in labels}
    missing = [i for i in ids if i not in by_id]
    if missing:
        raise Q.Wrong(f'no label {", ".join(missing)} in the labels file')
    if not ids:                                   # --text or --size: a label made up here
        if a.text:
            lab = {'id': '(text)', 'type': a.type, 'label': {'text': a.text.replace('\\n', '\n')}}
            if a.wrap:
                lab['label']['wrap'] = a.wrap
            if a.style:
                lab['style'] = a.style
        elif a.size:
            lab = None
        else:
            raise Q.Wrong('give the label: --label ID, --text TEXT (with --type), or --size W H')
    moving = set(ids)
    scene = Scene(ds, [x for x in labels if x.get('id') not in moving], exits, paths)
    avoid = []
    for oid, (bx, ld, ar, _) in scene.shapes.items():
        avoid += [(oid, g) for g in (bx, ld, ar) if g is not None]
    if not ids:
        if lab is None:                           # --size: a box with no text
            w, h = a.size
            lab = {'id': '(size)', 'type': 'place', 'label': {'text': ''}}
            target, area = _target_and_area(a, None, ds)
            got = _size_rank(w, h, target, scene, area, a, avoid)
        else:
            target, area = _target_and_area(a, None, ds)
            lab['anchor'] = {'map': list(target)}
            got = place(lab, scene, a, ds, avoid)
        data = {'target': list(target), 'spots': [dict(sp, variant=n, score=list(s)) for s, n, _, sp in got[:a.n]]}
        text = [f'near {Q.fmt(target[0])},{Q.fmt(target[1])}: {len(got)} boxes tried, best first']
        for s, n, v, sp in got[:a.n]:
            text += spot_text(s, n, sp)
        if not got:
            text.append(f'  no box within {a.radius:g} px inside the frame (and the area): widen --radius')
        return Q.emit(a, data, text)
    order = ids
    if a.all and len(ids) > 1:                    # the hardest first: fewest clear boxes on its own
        free = {}
        for i in ids:
            got = place(by_id[i], scene, a, ds, avoid, try_variants=False)
            free[i] = sum(1 for s, *_ in got if s[0] == 0)
        order = sorted(ids, key=lambda i: free[i])
    data, text = [], []
    for i in order:
        lab = by_id[i]
        got = place(lab, scene, a, ds, avoid)
        shown = got[:1] if a.all else got[:a.n]
        rows = []
        for s, n, v, sp in shown:
            rows.append(dict(sp, variant=n, score=list(s), set=spot_fields(lab, n, v, sp)))
        data.append({'id': i, 'anchor': lab['anchor']['map'], 'spots': rows})
        text.append(f'{i}: {len(got)} boxes tried near {Q.fmt(lab["anchor"]["map"][0])},'
                    f'{Q.fmt(lab["anchor"]["map"][1])}, best first' if not a.all else f'{i}:')
        for s, n, v, sp in shown:
            text += spot_text(s, n, sp, spot_fields(lab, n, v, sp))
        if not got:
            text.append(f'  no box within {a.radius:g} px inside the frame (and the area): widen --radius')
        if a.all and got:                         # the next labels keep clear of this one
            s, n, v, sp = got[0]
            avoid.append((i, box(*sp['box'])))
            if sp['leader']:
                avoid.append((i, LineString(sp['leader']['line'])))
    if a.all:
        text.append(f'{len(order)} labels placed together, the hardest first; set each with `svgq label set ID ...`')
    Q.emit(a, data, text)


def _size_rank(w, h, target, scene, area, a, avoid):
    """--size W H: a box with no leader (no anchor known)."""
    fake = {'id': '(size)', 'type': 'place', 'anchor': {'map': list(target)}, 'label': {'text': 'x'}}
    lay = Q.label_layout(fake)
    sz = lay['size']
    chars = max(int(round(w / (Q.GLYPH_EM * sz))), 1)
    fake['label']['text'] = 'x' * chars
    got = rank(fake, target, target, scene, area, a.radius, a.step, a.clear, a.soft, avoid, a.n, with_leader=False)
    out = []
    for s, sp in got:                             # stretch the box to the given height, about its centre
        cx, cy = sp['centre']
        sp = dict(sp, box=[round(cx - w / 2, 1), round(cy - h / 2, 1), round(cx + w / 2, 1), round(cy + h / 2, 1)])
        out.append((s, 'as is', fake, sp))
    return out


# ---- label set / add / rm -----------------------------------------------------------------------------------------------

def set_path(obj, path, value):
    """obj[a][b]... = value for 'a.b...' (a number indexes a list); value None removes the key."""
    keys = path.split('.')
    cur = obj
    for k in keys[:-1]:
        if isinstance(cur, list):
            cur = cur[int(k)]
            continue
        if k not in cur or not isinstance(cur[k], (dict, list)):
            if value is None:
                return
            cur[k] = {}
        cur = cur[k]
    last = keys[-1]
    if isinstance(cur, list):
        if value is None:
            del cur[int(last)]
        else:
            cur[int(last)] = value
    elif value is None:
        cur.pop(last, None)
    else:
        cur[last] = value


def labels_target(a):
    if a.labels:
        return Q.writable(Q.find(a.labels))
    p = os.path.join(Q.HERE, 'out', 'labels.json')
    if not os.path.exists(p):
        raise Q.Wrong('out/labels.json is not there yet: copy labels.json into out/ and edit that (or give -l '
                      'out/<file>)')
    return p


def write_labels(path, doc):
    folder = os.path.dirname(path)
    fd, tmp = tempfile.mkstemp(dir=folder, prefix='.svgq-', suffix='.tmp')
    try:
        with os.fdopen(fd, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(json.dumps(doc, indent=2, ensure_ascii=False) + '\n')
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.remove(tmp)
        raise


def cmd_label(a):
    path = labels_target(a)
    with open(path, encoding='utf-8') as fh:
        doc = json.load(fh)
    if isinstance(doc, dict) and doc.get('units') == 'map':
        raise Q.Wrong(f'{Q.show_path(path)} is in map units: edit only a px labels file')
    labels = doc.get('labels') if isinstance(doc, dict) else doc
    if not isinstance(labels, list):
        raise Q.Wrong(f'{Q.show_path(path)}: no list of labels in it')
    ids = [lab.get('id') for lab in labels]
    label = Q.show_path(path)
    mine = [lab['id'] for lab in labels if lab.get('by_hand') and lab.get('id') in (a.args if a.action == 'rm' else a.args[:1])]
    if mine and a.action != 'add':
        raise Q.Wrong(f'an editor placed {", ".join(mine)} by hand: nothing changed. Leave it, and write in handoff.json when it is wrong')
    if a.action == 'rm':
        missing = [i for i in a.args if i not in ids]
        if missing:
            raise Q.Wrong(f'no label {", ".join(missing)} in {label}: nothing removed')
        labels[:] = [lab for lab in labels if lab.get('id') not in a.args]
        write_labels(path, doc)
        return Q.emit(a, {'file': label, 'removed': a.args}, [f'{label}: removed {", ".join(a.args)}'])
    if a.action == 'add':
        try:
            new = json.loads(' '.join(a.args))
        except json.JSONDecodeError as e:
            raise Q.Wrong(f'the label does not parse as JSON: {e}')
        new = new if isinstance(new, list) else [new]
        for lab in new:
            if not isinstance(lab, dict) or not lab.get('id'):
                raise Q.Wrong('each label needs an "id": nothing added')
            if lab['id'] in ids or sum(1 for x in new if x.get('id') == lab['id']) > 1:
                raise Q.Wrong(f'id {lab["id"]} is taken in {label}: nothing added')
            if not (lab.get('anchor') or {}).get('map'):
                raise Q.Wrong(f'{lab["id"]}: give "anchor": {{"map": [x, y]}} in px: nothing added')
        labels.extend(new)
        write_labels(path, doc)
        warn = [f'  {lab["id"]}: no "note" (labels.md asks where the name comes from)' for lab in new
                if not lab.get('note')]
        return Q.emit(a, {'file': label, 'added': [lab['id'] for lab in new]},
                      [f'{label}: added {", ".join(lab["id"] for lab in new)}'] + warn)
    # set
    if len(a.args) < 2:
        raise Q.Wrong('label set ID KEY.PATH=VALUE ...: e.g. label.offset=[40,-12] leader.shape=elbow note=')
    lid, pairs = a.args[0], a.args[1:]
    if lid not in ids:
        raise Q.Wrong(f'no label {lid} in {label}: nothing set')
    lab = labels[ids.index(lid)]
    changes = []
    for kv in pairs:
        if '=' not in kv:
            raise Q.Wrong(f'{kv!r}: give KEY.PATH=VALUE (JSON or text; KEY= removes it)')
        k, v = kv.split('=', 1)
        if not k:
            raise Q.Wrong(f'{kv!r}: no key')
        if v == '':
            val = None
        else:
            try:
                val = json.loads(v)
            except json.JSONDecodeError:
                val = v
        if k == 'id' and val in ids and val != lid:
            raise Q.Wrong(f'id {val} is taken in {label}: nothing set')
        changes.append((k, val))
    trial = json.loads(json.dumps(lab))
    try:
        for k, val in changes:
            set_path(trial, k, val)
    except (IndexError, ValueError, TypeError, KeyError) as e:
        raise Q.Wrong(f'{lid}: cannot set {k}: {e}: nothing set')
    lab.clear()
    lab.update(trial)
    write_labels(path, doc)
    Q.emit(a, {'file': label, 'id': lid, 'set': dict(changes)},
           [f'{label}: {lid}: ' + ', '.join(f'{k}={json.dumps(v)}' if v is not None else f'{k} removed'
                                            for k, v in changes)])


# ---- room ---------------------------------------------------------------------------------------------------------------

def room_report(r, scene):
    data = scene.data
    floor = r['floor']                                    # None: unknown; the box is only the trigger at the door
    stacked = [{'sub_area': o['sub_area'], 'is': rel, 'height': o['height']} for o, rel in data.stacked(r)]
    upper = None
    if stacked:
        tops = [(r['height'] or [0])[0]] + [(s['height'] or [0])[0] for s in stacked]
        upper = max([r] + [data.room(s['sub_area']) for s in stacked], key=lambda x: (x['height'] or [0])[0])[
            'sub_area'] if len(set(tops)) > 1 else None
    yalm = Q.px_per_yalm(scene.ds[0].path) if scene.ds else 3.2
    doors = sorted({i for i, g in data.doors if min(g.distance(x) for x in (floor, r['box']) if x is not None)
                    <= yalm + 1e-6})
    holds = lambda lab: floor is not None and (lab.get('anchor') or {}).get('map') and floor.covers(
        Point(lab['anchor']['map']))
    labels = [lab.get('id') for lab in scene.labels if room_key(lab) == r['sub_area'] or holds(lab)]
    out = {'sub_area': r['sub_area'], 'rids': r['rids'], 'source': r['source'],
           'boxes': [[round(v, 1) for v in g.bounds] for g in r['boxes']], 'floor': None, 'height': r['height'],
           'levels': r['levels'], 'drawn_layers': None,
           'outlines': [{'id': i, 'share': s} for i, s in outlines(scene.ds, r)],
           'stacked': None, 'upper': None, 'markers': None, 'doors': doors, 'labels': labels, 'anchor': None}
    if floor is None:
        return out
    markers = [{'marker': m, 'at': [round(g.x, 1), round(g.y, 1)], 'inside': bool(floor.covers(g))}
               for m, g in data.markers if floor.buffer(16).covers(g)]
    layers = sorted({it.layer for d in scene.ds if d.kind == 'drawing' for it in d.items
                     if Q.FLOOR_LAYER.match(it.layer) and not it.area.is_empty and it.area.intersects(floor)})
    poly = floor if floor.geom_type == 'Polygon' else max(getattr(floor, 'geoms', [floor]), key=lambda x: x.area)
    out.update(floor={'bounds': [round(v, 1) for v in floor.bounds], 'area_px2': round(floor.area, 1),
                      'outline': [[round(x, 1), round(y, 1)] for x, y in poly.exterior.coords]
                      if poly.geom_type == 'Polygon' else []},
               drawn_layers=layers, stacked=stacked, upper=upper, markers=markers,
               anchor=suggest_anchor(r, data, scene.drawn))
    return out


def room_text(x):
    head = f'room {x["sub_area"]} ({", ".join(r for r in x["rids"] if r)})  data floor '
    if x['floor'] is None:
        t = [head + x['source'], '  trigger at its door ' + ', '.join(Q.fmt_box(b) for b in x['boxes'])
             + ' (not the room\'s floor)',
             '  outline ' + (', '.join(o['id'] for o in x['outlines']) + ' (by name)' if x['outlines'] else
                             'none drawn of that name (data-sub-area, or a room-<n> group)')]
        t += [f'  {k} {", ".join(x[k])}' for k in ('doors', 'labels') if x[k]]
        return t + ['  no anchor suggested, and stacked rooms and markers not looked for: they need the floor']
    t = [head + f'from {x["source"]}',
         f'  floor bounds {Q.fmt_box(x["floor"]["bounds"])}, {x["floor"]["area_px2"]:g} px²'
         + (f', height {x["height"][0]:g} to {x["height"][1]:g} yalm' if x['height'] else '')
         + (f', level {", ".join(map(str, x["levels"]))}' if x['levels'] else '')
         + (f', drawn on {", ".join(x["drawn_layers"])}' if x['drawn_layers'] else '')]
    t.append('  outline ' + (', '.join(f'{o["id"]} ({o["share"]:.0%} of the floor inside)' for o in x['outlines'])
                             or 'none drawn found (name it with data-sub-area or a room-<n> group)'))
    for s in x['stacked']:
        t.append(f'  stacked: room {s["sub_area"]} is {s["is"]} it'
                 + (f' (height {s["height"][0]:g} to {s["height"][1]:g})' if s['height'] else ''))
    if x['upper'] is not None:
        t.append(f'  upper of the stack: room {x["upper"]}')
    if x['markers']:
        t.append('  markers ' + ', '.join(f'{m["marker"]} at {Q.fmt(m["at"][0])},{Q.fmt(m["at"][1])}'
                                          + ('' if m['inside'] else ' (just outside)') for m in x['markers']))
    if x['doors']:
        t.append(f'  doors {", ".join(x["doors"])}')
    if x['labels']:
        t.append(f'  labels {", ".join(x["labels"])}')
    t.append(f'  a label anchor on its data floor: {Q.fmt(x["anchor"][0])} {Q.fmt(x["anchor"][1])}')
    return t


def _no_floor(data):
    """'' or the sub-areas no file gives a floor for: a point may lie in one of them."""
    none = [str(k) for k, r in sorted(data.rooms.items()) if r['floor'] is None]
    return f'; not known: the floor of room {", ".join(none)} (it may be there)' if none else ''


def cmd_room(a):
    ds = Q.docs(a)
    labels, lpath = [], None
    try:
        lpath = Q.labels_file(a)
        labels = Q.read_labels(lpath)
    except Q.Wrong:
        pass
    scene = Scene(ds, labels, (), [lpath] if lpath else [])
    if not scene.data.rooms:
        raise Q.Wrong('no rooms: no features.geojson beside the files (or it has no sub_area)')
    if a.at:
        p = Point(*a.at)
        rs = scene.data.rooms_at(p, tol=2.0)
        known = [r for r in scene.data.rooms.values() if r['floor'] is not None]
        if known:                                 # and a room with no known floor whose trigger holds the point
            rs += [r for r in scene.data.rooms.values() if r['floor'] is None and r['box'].distance(p) <= 2.0]
        if not rs and not known:                  # only the triggers at the doors: one that holds the point names a room
            rs = [r for r in scene.data.rooms.values() if r['box'].distance(p) <= 2.0]
            if not rs:
                raise Q.Wrong(f'which room is at {Q.fmt(a.at[0])},{Q.fmt(a.at[1])} is not known: no '
                              f'{" or ".join(FLOORS)} here gives the rooms\' floors. Give the room: '
                              + ', '.join(str(k) for k in sorted(scene.data.rooms)))
        if not rs:
            near = min(known, key=lambda r: r['floor'].distance(p))
            raise Q.Wrong(f'no room\'s data floor at {Q.fmt(a.at[0])},{Q.fmt(a.at[1])}; the nearest is room '
                          f'{near["sub_area"]}, {near["floor"].distance(p):.0f} px away' + _no_floor(scene.data))
    else:
        if a.id is None:
            raise Q.Wrong('give a room (455, or room-455) or --at X Y')
        key = re.sub(r'^room-', '', str(a.id))
        r = scene.data.room(key)
        if r is None:
            raise Q.Wrong(f'no room {a.id}; there are {", ".join(str(k) for k in sorted(scene.data.rooms))}')
        rs = [r]
    rows = [room_report(r, scene) for r in rs]
    text = []
    for x in rows:
        text += room_text(x)
    Q.emit(a, rows, text)


# ---- inside -------------------------------------------------------------------------------------------------------------

def cmd_inside(a):
    if len(a.coords) < 2 or len(a.coords) % 2:
        raise Q.Wrong('inside ID X Y [X Y ...]: points as pairs')
    ds = Q.docs(a)
    for d in ds:
        el = d.by_id.get(a.id)
        if el is None:
            continue
        its = [it for it in d.items if it.el is el or el in it.el.iterancestors()]
        g = shapely.union_all([ring_polygon(it) for it in its])
        opened = any(not c for it in its for _, c in it.rings)
        rows = []
        for x, y in zip(a.coords[0::2], a.coords[1::2]):
            p = Point(x, y)
            inside = bool(not g.is_empty and g.covers(p))
            edge = g.boundary.distance(p) if not g.is_empty else None
            rows.append({'at': [x, y], 'inside': inside, 'edge_px': round(edge, 1) if edge is not None else None})
        head = f'{d.label}: {a.id}' + (' (its open lines closed end to end)' if opened else '')
        text = [head] + [f'  {Q.fmt(r["at"][0])},{Q.fmt(r["at"][1])}: {"inside" if r["inside"] else "outside"}'
                         + (f', {r["edge_px"]:g} px from its edge' if r['edge_px'] is not None else '') for r in rows]
        return Q.emit(a, {'id': a.id, 'file': d.label, 'closed_from_open_lines': opened, 'points': rows}, text)
    raise Q.Wrong(f'no element {a.id} in {", ".join(d.label for d in ds)}')


# ---- decor-vs-drawing ---------------------------------------------------------------------------------------------------

def previous_drawing():
    """previous/r<k>/drawing.svg with the highest k, else previous/drawing.svg, beside svgq.py."""
    base = os.path.join(Q.HERE, 'previous')
    rounds = []
    if os.path.isdir(base):
        for n in os.listdir(base):
            m = re.fullmatch(r'r(\d+)', n)
            if m and os.path.exists(os.path.join(base, n, 'drawing.svg')):
                rounds.append((int(m.group(1)), os.path.join(base, n, 'drawing.svg')))
    if rounds:
        return max(rounds)[1]
    p = os.path.join(base, 'drawing.svg')
    return p if os.path.exists(p) else None


def on_floor(g, floor):
    """The share of a shape (area, else length, else point) on the floor."""
    if g.is_empty:
        return None
    if g.area > 0:
        return g.intersection(floor).area / g.area
    if g.length > 0:
        return g.intersection(floor).length / g.length
    return 1.0 if floor.covers(g) else 0.0


def cmd_decor_vs_drawing(a):
    old_path = Q.find(a.old) if a.old else previous_drawing()
    if old_path is None:
        raise Q.Wrong('no previous/drawing.svg here: give the drawing you last worked on with --old FILE')
    new_path = Q.find(a.file[0]) if a.file else Q.placed('drawing.svg')
    if new_path is None:
        raise Q.Wrong('no drawing.svg here: give it with -f')
    dec_path = Q.find(a.decor) if a.decor else Q.placed('decor.svg')
    old, new = Q.Doc(old_path, Q.show_path(old_path)), Q.Doc(new_path, Q.show_path(new_path))
    dec = Q.Doc(dec_path, Q.show_path(dec_path)) if dec_path else None
    labels = []
    try:
        labels = Q.read_labels(Q.labels_file(a))
    except Q.Wrong:
        pass
    d = Q.diff(old, new)
    ids_new = {x['id'] for x in d['added']} | {x['id'] for x in d['changed']}
    ids_old = {x['id'] for x in d['removed']} | {x['id'] for x in d['changed']}
    lineish = lambda it: it.layer in ('walls', 'walls-hidden', 'interiors', 'buildings') or Q.FLOOR_LAYER.match(
        it.layer) or it.layer == 'context'
    lines_of = lambda it: shapely.union_all(it.lines) if it.lines else it.geom
    olds, news = {it.id: lines_of(it) for it in old.items if it.id}, {it.id: lines_of(it) for it in new.items if it.id}
    # what moved: the parts of a changed element's lines away from where they were (or are)
    now = [(it.name, it.layer, news[it.id].difference(olds[it.id].buffer(0.5)) if it.id in olds else news[it.id])
           for it in new.items if it.id in ids_new and lineish(it)]
    was = [(it.name, it.layer, olds[it.id].difference(news[it.id].buffer(0.5)) if it.id in news else olds[it.id])
           for it in old.items if it.id in ids_old and lineish(it)]
    f_old, f_new = floor_all(old), floor_all(new)

    def touches(g, group):
        return sorted({n for n, _, h in group if not h.is_empty and h.distance(g) <= STROKE_PX})

    rows = []
    if dec is not None:
        for it in dec.items:
            g = Q.enclosure(it) if not Q.enclosure(it).is_empty else it.geom
            t_now, t_was = touches(g, now), touches(g, was)
            fo, fn = on_floor(g, f_old), on_floor(g, f_new)
            why = []
            if t_now:
                why.append(f'touches the changed {", ".join(t_now)}')
            if t_was and t_was != t_now:
                why.append(f'touched {", ".join(t_was)} before the change')
            if fo is not None and fn is not None and fo - fn > 0.05:
                why.append(f'on floor {fo:.0%} -> {fn:.0%}')
            if why:
                key = it.parent or it.name
                old_row = next((r for r in rows if r['id'] == key and r['kind'] == it.layer), None)
                if old_row is None:
                    rows.append({'kind': it.layer, 'id': key, 'why': why})
                else:
                    old_row['why'] += [w for w in why if w not in old_row['why']]
    scene_old = shapes_of(labels)
    for lab in labels:
        shp = scene_old.get(lab.get('id'))
        if shp is None:
            continue
        bx, ld, _, lay = shp
        p = Point(lay['x'], lay['y'])
        why = []
        if f_old.covers(p) and not f_new.covers(p):
            why.append('its anchor was on drawn floor and is not now')
        t = touches(bx, now)
        if t:
            why.append(f'its box touches the changed {", ".join(t)}')
        if ld is not None:
            t = sorted({n for n, _, h in now if not h.is_empty and h.intersects(ld)})
            if t:
                why.append(f'its leader crosses the changed {", ".join(t)}')
            t0 = sorted({n for n, _, h in was if not h.is_empty and h.intersects(ld)} - set(t))
            if t0:
                why.append(f'its leader crossed {", ".join(t0)}, which changed')
        if why:
            rows.append({'kind': 'label', 'id': lab.get('id'), 'why': why})
    data = {'old': old.label, 'new': new.label, 'drawing_changes': {k: len(d[k]) for k in ('added', 'removed',
                                                                                           'changed')},
            'touched': rows}
    text = [f'{old.label} -> {new.label}: {len(d["added"])} added, {len(d["removed"])} removed, '
            f'{len(d["changed"])} changed']
    for r in rows:
        text.append(f'  {r["kind"]} {r["id"]}: ' + '; '.join(r['why']))
    text.append(f'{len(rows)} of yours to look at' if rows else 'nothing of yours touches a change')
    Q.emit(a, data, text)


# ---- decor-check ---------------------------------------------------------------------------------------------------------

def decor_check(drawing, dec):
    """[{kind, id, on, px, at}] of the decor that reads badly at a line of the drawing: a `fill` that lies on a wall's
    stroke for over ON_WALL_LEN px, so the wall shows thinner than the others or not at all; a `line` that is in a
    room but for an end that sticks out of its outline; and a `mark`: a ship without data-live="ship", which the addon
    would show twice (style guide L-10). Advice: a tower may stand on its wall. A gold building with its outline is none:
    it lies where the game map has it, over the walls there too (style guide R-06)."""
    walls = [(it.name, shapely.union_all(it.lines)) for it in drawing.items if it.layer == 'walls' and it.lines]
    rooms = [(it.name, ring_polygon(it)) for it in drawing.items if it.layer == 'interiors']
    rooms = [(n, g) for n, g in rooms if not g.is_empty]
    out = []
    for it in dec.items:
        if it.tag == 'use' and SHIP.match(it.el.get('href') or it.el.get(Q.XLINK) or '') and it.el.get('data-live') != 'ship':
            out.append({'kind': 'mark', 'id': it.name, 'on': 'data-live', 'px': 0, 'at': pts(it.geom.centroid)})
            continue
        if it.layer == 'water':                   # compose puts it under the walls
            continue
        if it.filled and {'rm-f-building', 'rm-s-building'} <= set(it.cls):
            continue
        if it.filled and it.tag != 'use' and not it.area.is_empty:
            reach = it.area.buffer(WALL_HALF - 0.5)
            for n, g in walls:
                on = g.intersection(reach)
                if on.length > ON_WALL_LEN:
                    out.append({'kind': 'fill', 'id': it.name, 'on': n, 'px': round(on.length, 1), 'at': pts(on)[:2]})
        elif it.lines:
            g = shapely.union_all(it.lines)
            for n, room in rooms:
                past = g.difference(room.buffer(0.5))
                if past.is_empty or past.length > STICKS_OUT * g.length:
                    continue
                far = max(Point(c).distance(room) for x in getattr(past, 'geoms', [past]) for c in x.coords)
                out.append({'kind': 'line', 'id': it.name, 'on': n, 'px': round(far, 1), 'at': pts(past)[:4]})
    return out


def cmd_decor_check(a):
    files = [Q.Doc(Q.find(f), Q.show_path(Q.find(f))) for f in a.file or []] or Q.docs(a)
    drawing = next((d for d in files if d.kind == 'drawing'), None)
    dec = next((d for d in files if d.kind == 'decor'), None)
    if drawing is None or dec is None:
        raise Q.Wrong('decor-check needs a drawing.svg and a decor.svg: give both with -f')
    rows = decor_check(drawing, dec)
    new, old = Q.too(rows, 'decor-check', lambda r, o: all(r[k] == o[k] for k in ('kind', 'id', 'on')) and r['px'] <= o['px'] + 3)
    long = {'fill': '{id}: its fill lies on the wall {on} for {px:g} px', 'line': '{id}: sticks {px:g} px out of the room outline {on}',
            'mark': '{id}: a ship without data-live="ship", so the addon would show it twice'}
    short = {'fill': '{id} on the wall {on}', 'line': '{id} out of the room {on}', 'mark': '{id} without {on}'}
    text = [(f'{Q.TOO}: ' if r in old else '') + long[r['kind']].format(**r)
            + '  at ' + ' '.join(f'{Q.fmt(x)},{Q.fmt(y)}' for x, y in r['at']) for r in new + old]
    text.append(f'{len(new)} to look at' if new else 'nothing lies on a wall or sticks out of its room' + (f' but {len(old)} {Q.TOO}' if old else ''))
    text.insert(0, (f'decor-check: NOT OK, {len(new)} to look at: ' + '; '.join(
        short[r['kind']].format(**r) for r in new)
        + (f'; {len(old)} more {Q.TOO}' if old else '')) if new else f'decor-check: OK: nothing but {len(old)} {Q.TOO}' if old else 'decor-check: OK')                       # verdict first (2026-12-21)
    Q.emit(a, rows, text)


# ---- the command line ---------------------------------------------------------------------------------------------------

def add_parsers(sub, common):
    s = sub.add_parser('leaders', parents=[common], help='each leader: its end, what it crosses, runs along or beside')
    s.add_argument('-l', '--labels', help='the labels.json (default out/labels.json, else labels.json)')
    s.add_argument('--label', action='append', help='only this label (repeatable)')
    s = sub.add_parser('room', parents=[common], help='a room: data floor, outline, markers, height, stacked rooms')
    s.add_argument('id', nargs='?', help='the room (455 or room-455)')
    s.add_argument('--at', type=float, nargs=2, metavar=('X', 'Y'), help='or the rooms whose data floor holds this point')
    s.add_argument('-l', '--labels', help='the labels.json, for the labels in the room')
    s = sub.add_parser('inside', parents=[common], help='whether points lie inside an element (open lines closed)')
    s.add_argument('id')
    s.add_argument('coords', nargs='+', type=float, metavar='X Y')
    s = sub.add_parser('decor-vs-drawing', parents=[common], help='your decor and labels the drawing\'s changes touch')
    s.add_argument('--old', help='the drawing you last worked on (default previous/r<k>/drawing.svg or '
                   'previous/drawing.svg); -f gives the new one (default the placed drawing.svg)')
    s.add_argument('--decor', help='the decor.svg (default out/decor.svg, else decor.svg)')
    s.add_argument('-l', '--labels', help='the labels.json (default out/labels.json, else labels.json)')
    sub.add_parser('decor-check', parents=[common], help='decor fills on a drawn wall, lines that stick out of their room, ships without their mark')
    s = sub.add_parser('label', parents=[common], help='edit labels.json (out/ only): set, add, rm')
    s.add_argument('action', choices=('set', 'add', 'rm'))
    s.add_argument('args', nargs='+', help='set ID KEY.PATH=VALUE ... (VALUE is JSON or text; KEY= removes it) | '
                   'add \'{"id": ..., ...}\' | rm ID ...')
    s.add_argument('-l', '--labels', help='the labels file to edit (in an out/ folder; default out/labels.json)')


COMMANDS = {'leaders': cmd_leaders, 'room': cmd_room, 'inside': cmd_inside, 'decor-vs-drawing': cmd_decor_vs_drawing,
            'decor-check': cmd_decor_check, 'label': cmd_label}
