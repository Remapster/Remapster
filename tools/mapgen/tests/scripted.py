"""A scripted simplified drawing (SPEC.md 14, build step 2): a test fixture for calibrating drawcheck's tolerances,
never the agent's drawing. From the data only: the reference outline per level (closing, small holes filled),
Douglas-Peucker, and runs within 10° of the main axes snapped onto them. Walls are the floor's edges less the exit
and door gaps, hidden where they pass under a drawn upper floor; doors get the door stencil; stair regions get treads
2 map units apart. `variant` breaks it on purpose for the negative cases of the calibration.
"""
import math

import numpy as np
import shapely
from shapely import affinity
from shapely.geometry import LineString, Polygon

from tools.mapgen.bundle import polygons
from tools.mapgen.drawcheck import boundary_lines, extent_along

SNAP_DEG = 10.0


def snap_ring(coords, deg=SNAP_DEG):
    """Edges within `deg` of the x or y axis put onto it (in a frame already rotated to the main axes)."""
    pts = np.asarray(coords[:-1], float)
    n = len(pts)
    if n < 3:
        return coords
    kind, val = [], []
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) % 180
        if min(ang, 180 - ang) <= deg:
            kind.append('h')
            val.append((a[1] + b[1]) / 2)
        elif abs(ang - 90) <= deg:
            kind.append('v')
            val.append((a[0] + b[0]) / 2)
        else:
            kind.append('o')
            val.append(None)
    out = pts.copy()
    for i in range(n):
        prev, nxt = (i - 1) % n, i                       # the edges ending and starting at vertex i
        for e in (prev, nxt):
            if kind[e] == 'h':
                out[i, 1] = val[e]
            elif kind[e] == 'v':
                out[i, 0] = val[e]
    out = [tuple(p) for p in out]
    return out + [out[0]]


def snap(geom, axis):
    rot = affinity.rotate(geom, -axis, origin=(256, 256))
    parts = []
    for p in polygons(rot):
        ring = snap_ring(list(p.exterior.coords))
        holes = [snap_ring(list(r.coords)) for r in p.interiors]
        q = shapely.make_valid(Polygon(ring, holes))
        parts.append(q)
    out = shapely.union_all(parts) if parts else Polygon()
    return affinity.rotate(out, axis, origin=(256, 256))


def d_poly(geom):
    out = []
    for p in polygons(geom):
        for r in [p.exterior, *p.interiors]:
            out.append('M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in list(r.coords)[:-1]) + ' Z')
    return ' '.join(out)


def d_lines(lines):
    return ' '.join('M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in ln.coords) for ln in lines if len(ln.coords) >= 2)


def flat_lines(geom):
    if geom.is_empty:
        return []
    if geom.geom_type == 'LineString':
        return [geom]
    if hasattr(geom, 'geoms'):
        return [g for x in geom.geoms for g in flat_lines(x)]
    return []


def treads(region, up, n):
    """n lines across `region`, perpendicular to `up` (map degrees), evenly spaced along it."""
    a = math.radians(up)
    d = np.array([math.cos(a), math.sin(a)])
    c = region.centroid
    length = extent_along(region, up)
    out = []
    for i in range(n):
        off = (i + 0.5) / n * length - length / 2
        p = np.array([c.x, c.y]) + d * off
        q = np.array([-d[1], d[0]]) * 50
        ln = LineString([tuple(p - q), tuple(p + q)]).intersection(region)
        out += [g for g in flat_lines(ln) if g.length > 0.2]
    return out


def build(data, tol=0.5, axis_snap=True, variant=None):
    """drawing.svg text for the Data of drawcheck. tol in yalm (Douglas-Peucker)."""
    Y = data.Y
    variant = variant or ''
    floors = {}
    for k in data.levels:
        if variant == 'drop_L1' and k == 1:
            continue
        if variant == 'trace':
            g = data.walk[k]
        else:
            g = data.ref[k].simplify(tol * Y, preserve_topology=True)
            if axis_snap:
                g = snap(g, data.axes)
            g = shapely.make_valid(g)
        floors[k] = g
    if variant == 'roof':
        p = data.walk[0].representative_point()
        out = data.walk[0].buffer(6 * Y).difference(data.walk[0].buffer(2 * Y))
        q = out.representative_point() if not out.is_empty else p
        floors[0] = floors[0].union(Polygon([(q.x, q.y), (q.x + 4 * Y, q.y), (q.x + 4 * Y, q.y + 4 * Y),
                                             (q.x, q.y + 4 * Y)]))
    gaps = shapely.union_all([f['geometry'] for f in data.exits] +
                             [f['geometry'].buffer(0.3 * Y) for f in data.doors] or [Polygon()])
    upper = shapely.union_all([g for k, g in floors.items() if k > 0] or [Polygon()])
    walls, hidden = [], []
    for k, g in floors.items():
        lines = shapely.union_all(boundary_lines(g) or [LineString()]).difference(gaps)
        if k == 0 and not upper.is_empty and variant != 'unhidden':
            hidden += flat_lines(lines.intersection(upper))
            lines = lines.difference(upper)
        walls += flat_lines(shapely.line_merge(lines) if lines.geom_type == 'MultiLineString' else lines)
    if variant == 'wall_exit' and data.exits:
        b = data.exits[0]['geometry']
        c, (x0, y0, x1, y1) = b.centroid, b.bounds
        walls.append(LineString([(x0 - Y, c.y), (x1 + Y, c.y)]))
        walls.append(LineString([(c.x, y0 - Y), (c.x, y1 + Y)]))
    stairs = []
    for r in data.stairs:
        if r['up'] is None:
            continue
        n = min(r['treads'], int(extent_along(r['geom'], r['up']) / 2.0))
        stairs += treads(r['geom'], r['up'], max(n, 1))
    shift = {'shift1': 1.0, 'shift2': 2.0, 'shift3': 3.0}.get(variant)
    body = []
    for k in sorted(floors):
        body.append(f'<g id="floor-L{k}"><path class="rm-f-floor_built" d="{d_poly(floors[k])}"/></g>')
    if variant != 'no_rooms':                 # each room's floor, closed and simplified like the street
        rooms = ''.join(f'<path class="rm-m-detail" d="{d_poly(g.buffer(Y).buffer(-Y).simplify(tol * Y))}"/>'
                        for _, g in sorted(data.rooms.items()))
        body.append(f'<g id="interiors">{rooms}</g>')
    body.append(f'<g id="walls"><path class="rm-m-wall_built" d="{d_lines(walls)}"/></g>')
    body.append(f'<g id="walls-hidden"><path class="rm-m-wall_built" d="{d_lines(hidden)}"/></g>')
    doors = ''.join(f'<use href="#rm-door" x="{f["geometry"].centroid.x - 3:.2f}" '      # x, y = point - anchor
                    f'y="{f["geometry"].centroid.y - 1.25:.2f}" width="6" height="2.5"/>' for f in data.doors)
    body.append(f'<g id="doors">{doors}</g>')
    body.append(f'<g id="stairs"><path class="rm-m-step" d="{d_lines(stairs)}"/></g>')
    inner = ''.join(body)
    if shift:
        inner = shift_paths(inner, shift * Y / math.sqrt(2))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">' + inner + '</svg>\n')


def shift_paths(svg, d):
    """Every coordinate pair in path data and use x/y moved by (d, d)."""
    import re

    def mv(m):
        return f'{float(m.group(1)) + d:.2f},{float(m.group(2)) + d:.2f}'
    svg = re.sub(r'(-?\d+\.\d+),(-?\d+\.\d+)', mv, svg)
    svg = re.sub(r'x="(-?[\d.]+)" y="(-?[\d.]+)"', lambda m: f'x="{float(m.group(1)) + d:.2f}" '
                 f'y="{float(m.group(2)) + d:.2f}"', svg)
    return svg
