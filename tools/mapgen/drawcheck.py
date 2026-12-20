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
import shutil
import time

import numpy as np
import shapely
from shapely.geometry import LineString, MultiLineString, Point, Polygon

from . import layout as LY
from . import svgread as SR
from .bundle import polygons
from .svgread import (ALLOWED, FORBIDDEN, GROUPS_FIXED, MARKERS_REQUIRED, SHAPES, STAIRS, SVG_NS, TOKENS,  # noqa: F401
                      TOKENS_CSS, WATER, XLINK, _NUM, Drawing, _cls, angle_off, area_of, css_classes, element_rings,
                      fill_holes, lines_of, main_axes, path_rings, read_drawing, segments, simplicity,
                      stencil_anchors, unwalked, use_point, validate_elements)

NOT_OURS = {'doors': 'door symbols', 'buildings': 'blocks, posts, signs and porches', 'decorations': 'decor'}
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

def put(at, px):
    """A point or box (map units) in the drawing's own space: px for the area layout."""
    return LY.px_box(at) if px else at


class Data(SR.Data):
    """svgread.Data with drawcheck's own measures: the layer heights, the ledges, the level heights and the overlaps."""

    def __init__(self, bundle, tol=None):
        super().__init__(bundle, {**TOL, **(tol or {})})
        t, Y = self.tol, self.Y
        layers = layer_heights(bundle)
        self.ledge = ledge_distance(layers, t['raise'], Y, self.room_parts, self.climb)
        self.layers = layers
        self.heights = level_heights(bundle, self.levels, layers, self.unwalked, self.climb)
        self.drops = {}                                   # level -> (edge points needing a line, their drops): `ledges`
        from . import structure as ST
        self.edges = (bundle.read_features('geometry', 'edges.geojson') if bundle.exists('geometry', 'edges.geojson')
                      else [])
        self.overlaps = ST.overlaps(self.feats, self.edges)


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
