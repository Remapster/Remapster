"""svgq's reports on the drawing as a whole (SPEC 28): reach, doors, and diff --cells.

    svgq reach [--from exits | --from X Y] [--gap PX] [--walkable FILE] [--map FILE | --no-ink]
        floods the drawn floor from each exit's zone line: which exits the drawn floor joins, the walled-off islands
        of drawn floor (over --island yalm², 9 by default) by area with their box and cells, and, with a
        rooms.geojson or walkable.geojson beside the drawing, the walls that cut one data floor piece in two, and
        the ways the finished ink closes. Its first line is the verdict, OK or NOT OK, naming every problem
        (of the walls that cut data floor the first 8; the lines below name all).
    svgq doors [--box X0 Y0 X1 Y1] [--was FILE]
        each door of features.geojson: the lines that cross its box, the drawn opening against the door's width, and
        open / narrow / shut / wall through / no line; and the doors open in the drawing the round started from
        (--was, by default the placed drawing.svg for out/drawing.svg, else previous/drawing.svg) that are shut now.
    svgq diff --cells [OLD NEW]
        svgq diff, grouped by the map's grid cells: each changed id in each cell it changed in, with its bounds
        before and after and how far it moved.

They report and never refuse: no pass or fail, nothing is written.

reach. The drawn floor is every floor piece (floor-L<k>, context, a closed interiors piece) and, for a room outline in
interiors that is open (at its doors), the hull of the outline. All levels lie in one plane: a floor drawn over another
joins it, and so do pieces less than --gap px apart (a doorway drawn between two pieces). Walls block (walls, a room outline's lines, buildings); hidden walls (walls-hidden) do not.
Two kinds of line split nothing, as they lie on another level than the floor they cross (2026-12-21): a wall along the
edge of an upper floor (floor-L1 and up) drawn over lower drawn floor, such as a bar over the street, and the outline
of a room that floor drawn outside rooms covers for at least half, and whose floor lies 2 yalm or more under the
highest floor the height maps show over it (a room under the street). The report names them. An island on a piece of floor behind a door that brief.md names, or bounded by a line
changed since the round started, says so. An opening
narrower than --gap px (default 1 yalm) counts as shut. An exit is a zone line that is not an arrival; the flood starts
on the drawn floor within --near px of it (default 1 yalm). The exits that share the region most exits reach (or
--from X Y's region) are reachable; the others are cut off, and say which other exits they share a region with. An
exit whose mouth (its zone line's long side) blocking lines run along within --near px, leaving less than half of it
free, is not reachable either, whatever the flood says: a wall shuts it. In a zone with several maps the ways to the
other maps that brief.md lists are ways in too: floor that joins one is no island, an exit on it is not cut off, and a
way with no drawn floor at it is named.

A ledge blocks like a wall, both ways. Where a drawn ledge shuts off an exit's floor or an island, the report names it and says by the
height maps which way people could drop there. It stays a problem, since a way is closed; a drop that is meant is marked in a handoff.

reach, the finished ink (2026-12-23). A wall is drawn as a thin line and inked 2 to 5 px wide, and the decorator adds more,
so a way can be open in the drawing and closed on the map. reach looks at the finished map (--map, else preview/map.svg
when it is newer than the drawing, else the map.svg beside it) for every place on the reached floor where the ink runs
from side to side; without a finished map each line counts as wide as its class is inked. Closed by walls or a building,
however wide it is, a way is a problem, named once for the floor it shuts off. A building that closes over 20 px and shuts
off less than 5000 px² is no problem: that is often its own rooms, its court or a strip behind it. Closed only by something drawn on the floor (a tree, a bar, a fence), and up to
20 px wide, it is named to look at. A building or a drawn thing people can walk round closes nothing, and neither does
the edge of an upper floor over lower floor. A gap of 4 px or less, and floor cut off that is smaller than 400 px², is no
problem: it is named below, or only counted when it is two line ends that nearly meet. When such a gap is the only way to
400 px² or more, it is named to look at. --no-ink leaves all this out.

reach, what is meant. A handoff with `"meant": true` and an `applies_to` with a `box` (px) or a `feature` (an exit's id) says that a problem
there is no mistake: reach names it as meant, with the handoff's id, and no longer counts it. It reads the role's own
out/handoff.json, the brief and round.json.

reach, on an alternate. The sandbox has original.json, what these checks say of the approved original by its own data (SPEC 46).
A problem the original has at the same place is named as such and not counted, here and in doors. Where no exit and no way to
another map is left, the flood starts at the largest drawn floor, so the map itself is no island.

doors. A door's box is the door's plane: its long side is the doorway. svgq looks along that side (--side px beyond
each end, default 1 yalm) within --band px of it (default 1 yalm): the walls, hidden walls, room outlines and buildings
there, each `along` the doorway or `across` it, and the widest stretch of the doorway no line along it covers (the
opening). open: the opening is at least 3/4 of the door's width; narrow: less; shut: no opening; wall through: a line
crosses the middle of the doorway; no line: nothing drawn at the door.

Cells are the map's grid: A-1 to O-15, 128 px from 64 px; a point's sub-cell (a-d west to east, 1-4 north to south,
32 px) follows a slash, as in F-6/a2.
"""
import json
import math
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import shapely
import shapely.affinity
from shapely.geometry import Point, Polygon, box, shape

Q = None                    # svgq, set by svgq when it loads this module


# ---- the grid ---------------------------------------------------------------------------------------------------------------

def cell_index(x, y):
    """(column, row) 0-14 of the cell a px point lies in, or None outside the grid."""
    c, r = math.floor((x - Q.ORIGIN) / Q.CELL), math.floor((y - Q.ORIGIN) / Q.CELL)
    return (c, r) if 0 <= c < Q.CELLS and 0 <= r < Q.CELLS else None


def cell_name(c, r):
    return f'{chr(65 + c)}-{r + 1}'


def cell_box(c, r):
    x, y = Q.ORIGIN + c * Q.CELL, Q.ORIGIN + r * Q.CELL
    return (x, y, x + Q.CELL, y + Q.CELL)


def cell_at(x, y):
    """'F-6/a2', the cell and sub-cell of a px point, or '-' outside the grid."""
    ci = cell_index(x, y)
    if ci is None:
        return '-'
    x0, y0, _, _ = cell_box(*ci)
    sub = Q.CELL // 4
    return f'{cell_name(*ci)}/{"abcd"[min(3, int((x - x0) // sub))]}{min(3, int((y - y0) // sub)) + 1}'


def cells_of(geom):
    """The names of the cells a shapely geometry touches, in reading order."""
    if geom is None or geom.is_empty:
        return []
    x0, y0, x1, y1 = geom.bounds
    a, b = cell_index(max(x0, Q.ORIGIN), max(y0, Q.ORIGIN)), cell_index(min(x1, Q.ORIGIN + Q.CELLS * Q.CELL - 1e-6),
                                                                      min(y1, Q.ORIGIN + Q.CELLS * Q.CELL - 1e-6))
    if a is None or b is None:
        return []
    out = []
    for r in range(a[1], b[1] + 1):
        for c in range(a[0], b[0] + 1):
            if geom.intersects(box(*cell_box(c, r))):
                out.append(cell_name(c, r))
    return out


# ---- data beside the drawing --------------------------------------------------------------------------------------------------

def beside(path, name):
    """<name> beside the drawing, in its parent folder, or beside svgq; None when none is there."""
    for d in (os.path.dirname(os.path.abspath(path)), os.path.dirname(os.path.dirname(os.path.abspath(path))), Q.HERE):
        p = os.path.join(d, name)
        if os.path.exists(p):
            return p
    return None


def read_geojson(path):
    """[(feature, geometry in px)]: a file in map units (the repository's) is scaled to px; a sandbox's is in px."""
    with open(path, encoding='utf-8') as fh:
        fc = json.load(fh)
    u = str(fc.get('units') or '')          # the surveyor's sandbox holds a walkable.geojson in map units
    px = u.startswith('px') or (not u.startswith('map') and os.path.exists(os.path.join(os.path.dirname(path),
                                                                                         'MANIFEST.txt')))
    out = []
    for f in fc.get('features', []):
        if not f.get('geometry'):
            continue
        g = shape(f['geometry'])
        if not px:
            g = shapely.affinity.scale(g, Q.SIZE / 512, Q.SIZE / 512, origin=(0, 0))
        out.append((f, g))
    return out


def features(path, file=None):
    p = file or beside(path, 'features.geojson')
    if p is None:
        raise Q.Wrong('no features.geojson beside the drawing or svgq: give it with --features')
    return read_geojson(p)


def fid(f):
    props = f.get('properties') or {}
    return props.get('rid') or (f.get('id') or '').split('.', 1)[-1] or '?'


def exits(feats):
    """[(id, zone line geometry, properties)]: the zone lines a player leaves by (not the arrivals)."""
    return [(fid(f), g, f.get('properties') or {}) for f, g in feats
            if (f.get('properties') or {}).get('kind') == 'zone_line'
            and (f.get('properties') or {}).get('role') != 'arrival']


# ---- the drawing as floor and walls ----------------------------------------------------------------------------------------------

BLOCKING = ('walls', 'interiors', 'buildings')


def floor_and_walls(d, seam=0.0):
    """(drawn floor, [(item, line)] of the lines that block): the floor pieces, plus each open room outline's hull."""
    pieces = []
    for it in d.items:
        if Q.FLOOR_LAYER.match(it.layer) or it.layer in ('context', 'interiors'):
            if not it.area.is_empty:
                pieces.append(it.area)
            elif it.layer == 'interiors' and it.lines:
                hull = shapely.convex_hull(shapely.union_all(it.lines))
                if hull.geom_type == 'Polygon':
                    pieces.append(hull)
    floor = shapely.union_all(pieces) if pieces else Polygon()
    if seam and not floor.is_empty:           # pieces drawn edge to edge with a hair between them (a doorway) meet
        floor = floor.buffer(seam, join_style='mitre').buffer(-seam, join_style='mitre')
    walls = [(it, ln) for it in d.items if it.layer in BLOCKING for ln in it.lines]
    walls += [(it, it.area.boundary) for it in d.items if it.layer == 'buildings' and not it.area.is_empty]
    return floor, walls


UPPER_EDGE = 0.7           # of a line's length along an upper floor's edge, for it to be that floor's edge
OVER_LOWER = 0.5           # of its length with lower drawn floor on both sides, for that floor to run on under it
UNDER_DH = 2.0             # yalm: a room whose floor tops lie this far under the floor seen over it is under it
OVER_ROOM = 0.5            # of a room's outline hull that floor drawn outside rooms must cover, for it to lie over it


def top_heights(folder):
    """(heights, px per raster pixel) of the highest floor seen at each place over every height map beside the
    drawing (heightmap.<layer>.json and its picture), or None."""
    import glob
    try:
        import ximap
    except ImportError:
        return None
    best = None
    for side_path in sorted(glob.glob(os.path.join(folder, 'heightmap.*.json'))):
        name = os.path.basename(side_path)[:-len('.json')]
        try:
            with open(side_path, encoding='utf-8') as fh:
                side = json.load(fh)
            w, h = side['size']
            arr = ximap.read_window(folder, name, 0, 0, w, h, side)
            lo, hi = side['height']['min'], side['height']['max']
        except (OSError, KeyError, ValueError):
            continue
        f = lo + arr[..., 0].astype(float) / 255 * (hi - lo)
        f[arr[..., 3] == 0] = np.nan
        if best is None:
            best = f
        elif best.shape == f.shape:
            best = np.fmax(best, f)
    return (best, Q.SIZE / best.shape[1]) if best is not None else None


def set_aside(d, walls, gap, rooms=None, heights=None):
    """(blocking lines, [{line, why}]) for a reach by level (2026-12-21): a line along the edge of an upper floor
    (floor-L1 and up) drawn over lower drawn floor is that upper floor's edge, and the lower floor runs on under it;
    a room outline whose room (`rooms`: {sub_area: [low, high]}) floor drawn outside rooms covers (OVER_ROOM), and
    which lies UNDER_DH or more under the highest floor the height maps show over it (`heights`), is under that floor. Neither splits the floor it lies under."""
    upper = [it.area for it in d.items if Q.FLOOR_LAYER.match(it.layer) and it.layer != 'floor-L0'
             and not it.area.is_empty]
    lower = [it.area for it in d.items if it.layer in ('floor-L0', 'context') and not it.area.is_empty]
    edge = shapely.union_all([g.boundary for g in upper]).buffer(gap) if upper and lower else None
    low = shapely.union_all(lower) if edge is not None else None

    def over_low(ln):
        """Lower floor on both sides of it, 2 gaps out, along OVER_LOWER of it: a bar over the street, not a ledge
        between the street and a terrace beside it (that one still splits them)."""
        for side in (2 * gap, -2 * gap):
            try:
                o = ln.offset_curve(side)
            except (ValueError, shapely.errors.GEOSException):
                return False
            if o.is_empty or o.length == 0 or o.intersection(low).length < OVER_LOWER * o.length:
                return False
        return True
    under = set()
    over = [it.area for it in d.items if (Q.FLOOR_LAYER.match(it.layer) or it.layer == 'context')
            and not it.area.is_empty and not (it.area_id or '').startswith('room-')]
    street = shapely.union_all(over) if over else None
    if rooms and heights is not None:
        f, s = heights
        for it in d.items:
            sa = (it.area_id or '').removeprefix('room-')
            if it.layer != 'interiors' or not sa.isdigit() or int(sa) not in rooms or it.area_id in under:
                continue
            hull = shapely.convex_hull(shapely.union_all([it.area, *it.lines]))
            if hull.area <= 0 or street is None or hull.intersection(street).area < OVER_ROOM * hull.area:
                continue                              # no floor drawn over the room
            x0, y0, x1, y1 = (max(int(v / s), 0) for v in hull.bounds)
            ys, xs = np.mgrid[y0:min(y1 + 1, f.shape[0]), x0:min(x1 + 1, f.shape[1])]
            inside = shapely.contains_xy(hull, (xs + 0.5) * s, (ys + 0.5) * s)
            win = f[ys[inside], xs[inside]]
            seen = win[np.isfinite(win)]
            if seen.size and rooms[int(sa)][1] + UNDER_DH <= float(np.median(seen)):
                under.add(it.area_id)
    keep, aside = [], []
    for it, ln in walls:
        why = None
        if it.layer == 'interiors' and it.area_id in under:
            why = f'the outline of {it.area_id}, under the floor drawn over it'
        elif edge is not None and it.layer == 'walls' and ln.length > 0 and \
                ln.intersection(edge).length >= UPPER_EDGE * ln.length and over_low(ln):
            why = 'the edge of an upper floor drawn over lower floor'
        if why:
            if {'line': it.name, 'why': why} not in aside:
                aside.append({'line': it.name, 'why': why})
        else:
            keep.append((it, ln))
    return keep, aside


def room_heights(walkable):
    """{sub_area: [low, high]} of the rooms' floors in walkable.geojson or rooms.geojson ([(feature, geometry)])."""
    out = {}
    for f, _ in walkable or []:
        p = f.get('properties') or {}
        if p.get('kind') == 'interior' and p.get('sub_area') is not None and p.get('h'):
            lo, hi = out.get(p['sub_area'], [math.inf, -math.inf])
            out[p['sub_area']] = [min(lo, p['h'][0]), max(hi, p['h'][1])]
    return out


class Raster:
    """A px area drawn at `k` raster cells a px: fill polygons, burn lines, label regions."""

    def __init__(self, bounds, k):
        from PIL import Image, ImageDraw
        self.Image, self.ImageDraw = Image, ImageDraw
        x0, y0, x1, y1 = bounds
        self.x0, self.y0, self.k = math.floor(x0) - 2, math.floor(y0) - 2, k
        self.w = max(1, int(math.ceil((x1 - self.x0 + 2) * k)))
        self.h = max(1, int(math.ceil((y1 - self.y0 + 2) * k)))

    def xy(self, coords):
        return [((x - self.x0) * self.k, (y - self.y0) * self.k) for x, y in coords]

    def polygons(self, geom):
        img = self.Image.new('1', (self.w, self.h), 0)
        dr = self.ImageDraw.Draw(img)
        for p in getattr(geom, 'geoms', [geom]):
            if p.geom_type != 'Polygon' or p.is_empty:
                continue
            dr.polygon(self.xy(p.exterior.coords), fill=1)
            for hole in p.interiors:
                dr.polygon(self.xy(hole.coords), fill=0)
        return np.array(img, dtype=bool)

    def lines(self, lines, width):
        img = self.Image.new('1', (self.w, self.h), 0)
        dr = self.ImageDraw.Draw(img)
        wpx = max(1, int(round(width * self.k)))
        for ln in lines:
            for part in getattr(ln, 'geoms', [ln]):
                pts = self.xy(part.coords)
                if len(pts) >= 2:
                    dr.line(pts, fill=1, width=wpx, joint='curve')
                r = wpx / 2
                for x, y in (pts[0], pts[-1]):      # round ends, so an end does not leave a sliver open
                    dr.ellipse((x - r, y - r, x + r, y + r), fill=1)
        return np.array(img, dtype=bool)

    def px_box(self, sl):
        """The px box of a pair of slices of the raster."""
        ys, xs = sl
        return (round(self.x0 + xs.start / self.k, 1), round(self.y0 + ys.start / self.k, 1),
                round(self.x0 + xs.stop / self.k, 1), round(self.y0 + ys.stop / self.k, 1))

    def mask_of(self, geom):
        return self.polygons(geom.buffer(0)) if geom.geom_type in ('Polygon', 'MultiPolygon') else self.lines([geom], 1)


def label(mask):
    """(labels, how many) of the regions, joined up, down and sideways only: a step from corner to corner goes through a
    thin slanted line (110's ledge-tf6445 shut a basin with an exit in it, and the flood slipped through, 2026-12-23)."""
    from scipy import ndimage
    return ndimage.label(mask)


def touching(mask):
    """The same with steps from corner to corner, for the clear floor beside ink, which is widened already."""
    from scipy import ndimage
    return ndimage.label(mask, structure=np.ones((3, 3), bool))


def ledges_between(d, lab, ras, own, others, heights, off):
    """[{line, down, yalm}] of the drawn ledges with region `own` on one side and one of `others` on the other: `down` is
    'in' when `own` lies lower, so that people could jump into it but not back, 'out' when it lies higher, None where the
    height maps do not tell."""
    out = []
    for it in d.items:
        if it.layer != 'walls' or not (it.id or '').startswith('ledge'):
            continue
        n, diff = 0, []
        for ln in it.lines:
            for at in np.arange(1.0, ln.length, 3.0):
                a, b = ln.interpolate(at - 1), ln.interpolate(min(at + 1, ln.length))
                far = math.hypot(b.x - a.x, b.y - a.y)
                if not far:
                    continue
                nx, ny, seen = (a.y - b.y) / far, (b.x - a.x) / far, []
                for v in (off, -off):
                    x, y = (a.x + b.x) / 2 + v * nx, (a.y + b.y) / 2 + v * ny
                    ix, iy = int((x - ras.x0) * ras.k), int((y - ras.y0) * ras.k)
                    h = None
                    if heights is not None:
                        jy, jx = int((y + v * ny) / heights[1]), int((x + v * nx) / heights[1])
                        if 0 <= jy < heights[0].shape[0] and 0 <= jx < heights[0].shape[1]:
                            h = float(heights[0][jy, jx])
                    seen.append((int(lab[iy, ix]) if 0 <= iy < ras.h and 0 <= ix < ras.w else 0, h))
                mine = [h for g, h in seen if g in own]
                other = [h for g, h in seen if g in others]
                if mine and other:
                    n += 1
                    if None not in (mine[0], other[0]) and math.isfinite(mine[0] - other[0]):
                        diff.append(mine[0] - other[0])
        if n >= 2:
            dh = float(np.median(diff)) if diff else 0.0
            out.append({'line': it.name, 'down': None if abs(dh) < 0.5 else 'in' if dh < 0 else 'out', 'yalm': round(abs(dh), 1)})
    return out


def ledge_text(rows):
    say = {'in': 'people can only drop into it there, {:g} yalm, not get back', None: 'about level by the height maps',
           'out': 'people can only drop out of it there, {:g} yalm, not get in'}
    return '; '.join(f'{x["line"]} shuts it ({say[x["down"]].format(x["yalm"])})' for x in rows)


def regions_geom(lab, n, ras):
    """{region: (area px², box, representative point)} of a labelled raster."""
    from scipy import ndimage
    out = {}
    if n == 0:
        return out
    areas = ndimage.sum(np.ones_like(lab, dtype=float), lab, index=np.arange(1, n + 1)) / ras.k ** 2
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        if sl is None:
            continue
        ys, xs = np.nonzero(lab[sl] == i)
        j = len(ys) // 2
        pt = (ras.x0 + (xs[j] + sl[1].start + 0.5) / ras.k, ras.y0 + (ys[j] + sl[0].start + 0.5) / ras.k)
        out[i] = (float(areas[i - 1]), ras.px_box(sl), pt)
    return out


WAY = re.compile(r'^\| ([^|]+) \| [^|]+ \| \((-?\d+), (-?\d+)\) \| ([\d.]+) \| -?[\d.]+ \|$', re.M)


def ways(path):
    """[(leads to, x, y, width in yalm)] of brief.md's table of the ways to the zone's other maps; [] without one."""
    p = beside(path, 'brief.md')
    if not p:
        return []
    with open(p, encoding='utf-8') as fh:
        part = re.search(r'^## Passages to the other maps$(.*?)(?=^## |\Z)', fh.read(), re.M | re.S)
    return [(m[1], float(m[2]), float(m[3]), float(m[4])) for m in WAY.finditer(part[1])] if part else []


def reach(d, feats, start=None, gap=None, near=None, island=9.0, k=2.0, walkable=None, others=(), ink='auto', shut_in=False):
    """The reach report of a drawing (a dict): exits, islands, with `walkable` ([(feature, px geometry)]) splits, and with
    `others` (`ways`) the ways to the zone's other maps. `ink`: the finished map to look at for ways its ink closes,
    'auto' for the one beside the drawing (`finished_map`), None for no such look. `shut_in`: the map may have no way out,
    then it starts at the largest floor."""
    Y = Q.px_per_yalm(d.path)
    gap = Y if gap is None else gap
    near = Y if near is None else near
    floor, walls = floor_and_walls(d, seam=gap / 2)
    every = walls
    here = os.path.dirname(os.path.abspath(d.path))
    heights = top_heights(here) or top_heights(os.path.dirname(here))
    walls, aside = set_aside(d, walls, gap, room_heights(walkable), heights)
    ex = exits(feats)
    min_area = island * Y * Y
    out = {'file': d.label, 'gap_px': round(gap, 2), 'near_px': round(near, 2), 'island_px2': round(min_area, 1),
           'exits': [], 'islands': [], 'splits': None, 'set_aside': aside, 'from': 'exits'}
    if floor.is_empty:
        out['exits'] = [{'id': i, 'reachable': False, 'why': 'nothing drawn as floor'} for i, _, _ in ex]
        if others:
            out['ways'] = [{'to': to, 'at': [x, y], 'cell': cell_at(x, y), 'floor': False} for to, x, y, _ in others]
        return out
    ras = Raster(box(0, 0, Q.SIZE, Q.SIZE).bounds, k)
    wall_mask = ras.lines([ln for _, ln in walls], gap)
    free = ras.polygons(floor) & ~wall_mask
    lab, n = label(free)
    regs = regions_geom(lab, n, ras)
    seeds = {}
    for i, g, props in ex:
        m = ras.mask_of(g.buffer(near))
        hit = sorted({int(v) for v in np.unique(lab[m]) if v})
        seeds[i] = hit
    joined = set()                                # the regions with a way to another map
    for to, x, y, width in others:                # within a quarter of its width: the floor's end, not what lies beside it
        hit = {int(v) for v in np.unique(lab[ras.mask_of(Point(x, y).buffer(max(near, width * Y / 4)))]) if v}
        joined |= hit
        out.setdefault('ways', []).append({'to': to, 'at': [x, y], 'cell': cell_at(x, y), 'floor': bool(hit)})
    if start is not None:
        x, y = start
        ix, iy = int((x - ras.x0) * ras.k), int((y - ras.y0) * ras.k)
        if not (0 <= ix < ras.w and 0 <= iy < ras.h) or not lab[iy, ix]:
            raise Q.Wrong(f'reach --from {Q.fmt(x)} {Q.fmt(y)}: no drawn floor there, or a wall on it')
        main = int(lab[iy, ix])
        out['from'] = {'at': [x, y], 'cell': cell_at(x, y)}
    else:
        count = {}
        for hit in seeds.values():
            for r in hit:
                count[r] = count.get(r, 0) + 1
        main = max(count, key=lambda r: (count[r], regs[r][0])) if count else None
        out['from'] = 'exits'
        if shut_in and main is None and not joined and regs:
            main = max(regs, key=lambda r: regs[r][0])
            out['from'] = 'largest'
    for i, g, props in ex:
        c = g.centroid
        row = {'id': i, 'dest_zone': props.get('dest_zone'), 'role': props.get('role'),
               'at': [round(c.x, 1), round(c.y, 1)], 'cell': cell_at(c.x, c.y), 'regions': seeds[i]}
        width, opening, across = mouth(g, walls, near)
        if across and opening < MOUTH_OPEN * width:
            row.update(reachable=False, why=f'{", ".join(across)} run{"s" * (len(across) == 1)} across its mouth (opening '
                       f'{opening:.0f} of {width:.0f} px)', mouth=across)
        elif not seeds[i]:
            row.update(reachable=False, why=f'no drawn floor within {near:.0f} px of the zone line')
        elif main in seeds[i] or (start is None and joined & set(seeds[i])):
            row.update(reachable=True)
        else:
            shared = sorted(j for j, h in seeds.items() if j != i and set(h) & set(seeds[i]))
            area = max(regs[r][0] for r in seeds[i])
            row.update(reachable=False, why=f'its floor ({area:.0f} px²) is walled off from the '
                       + ('point' if start is not None else 'other exits')
                       + (f'; it shares it with {", ".join(shared)}' if shared else ''), shares=shared)
            row['ledges'] = ledges_between(d, lab, ras, set(seeds[i]), {main} | joined, heights, 1.5 * gap + 1)
            if row['ledges']:
                row['why'] += '; ' + ledge_text(row['ledges'])
        out['exits'].append(row)
    reached = {r for h in seeds.values() for r in h} | joined | ({main} if main else set())
    for r, (area, bx, pt) in sorted(regs.items(), key=lambda t: -t[1][0]):
        if r in reached or area < min_area:
            continue
        out['islands'].append({'area_px2': round(area, 1), 'area_yalm2': round(area / (Y * Y), 1), 'box': list(bx),
                               'at': [round(pt[0], 1), round(pt[1], 1)], 'cell': cell_at(*pt),
                               'cells': cells_of(box(*bx)),
                               'walls': sorted({it.name for it, ln in walls if ln.intersects(box(*bx).buffer(gap))}),
                               'ledges': ledges_between(d, lab, ras, {r}, reached, heights, 1.5 * gap + 1)})
    if walkable is not None:
        out['splits'] = splits(walkable, walls, gap, min_area, k)
    if ink is not None:
        path, why = finished_map(d) if ink == 'auto' else (ink, None)
        masks = None
        if path:
            try:
                with ThreadPoolExecutor(3) as pool:
                    masks = list(pool.map(lambda what: ink_mask(path, ras, what), ('walls', 'all', 'houses')))
            except (OSError, ValueError, subprocess.SubprocessError) as e:
                path, why = None, f'{os.path.basename(path)} could not be drawn: {e}'
        if masks is None:
            masks = [line_mask(walls, ras)]
        out['ink'] = {'from': os.path.relpath(path, os.path.dirname(os.path.abspath(d.path))) if path else None, 'why': why}
        kept = {id(ln) for _, ln in walls}
        over = [ln for _, ln in every if id(ln) not in kept]          # the edge of a floor above: the way runs on under it
        out['shut'] = one_each(o for o in shut_ways(d, np.isin(lab, sorted(reached)) if reached else free, masks, ras)
                              if o.get('joint') or not any(ln.distance(Point(o['at'])) < BESIDE for ln in over))
    return out


# ---- the finished ink -------------------------------------------------------------------------------------------------------

INKED = ('walls', 'buildings', 'decorations')                   # the layers of a finished map that can close a way
NOT_INKED = re.compile(r'(^|\.)(hidden|doors|arrows?|live)$')    # groups in them that do not; live: a ship at its dock
THIN = re.compile(r'rm-[ms]-(detail|highlight|ripple|trail|leader|step|stair|slope|room_below|water_edge|grid)$')
OUTLINED = re.compile(r'rm-(f-(building|snow|floor_\w+|paper|rock)|[ms]-building)$')
FLAT_USE = re.compile(r'#rm-(door|one-way|two-way|geyser|ladder|bridge|compass|ripple|stairs?)')      # symbols one walks over or through
INK_ALPHA = 90              # of 255: ink that covers the floor. Less is a way's fade
LEAST = 12.0                # px²: clear floor smaller than this is no side of a way
CLEAR = 1.5                 # px: a gap in the ink narrower than this reads as closed
DEEP = 16.0                 # px: ink wider than twice this is not looked through
HOUSE = 40.0                # px: the same for a building, which is as deep as it is
WIDE = 20.0                 # px: something drawn across a wider place is a bridge or a landmark, no narrow way closed
AROUND = 20.0               # px round a closed spot where another way past it counts
STROKE = {'wall_built': 3.0, 'building': 3.0}                   # px, the drawing's own lines without a finished map
NATURAL = 3.0               # px, the middle width of a natural wall's ink
BESIDE_HOUSE = 7.0          # px: how far out from the floor in a house to look for walls of the drawing
ROOM = 0.35                 # of the band round it: with less than this open, it is a room and no block on the floor
OF_HOUSE = 0.8              # of the ink at a spot, or of the floor cut off: with more in a house's outline, a building closes it
LARGE = 5000.0              # px²: what a building closes over more than WIDE is named when it cuts off this much floor
THROUGH = 9.0               # px: a narrow gap with ink this deep is named, the others are only counted
HAIR = 4.0                  # px: a gap this narrow is a strip beside a line, or two line ends that nearly meet, no way
BESIDE = 3.5                # px: a wall drawn this near along an edge closes it on purpose
FIRST = 8                   # walls that cut a data floor piece, in the verdict's line
STRIP = 400.0               # px²: floor cut off that is smaller than this is a strip between two lines, no way on
DRAWN_ON = re.compile(r'rm-[fms]-decoration$')                  # what the decorator set on the floor, in any layer


def finished_map(d):
    """(path of the finished map this drawing went into, None) or (None, why there is none to go by): preview/map.svg
    when it is newer than the drawing and the decorations, or the map.svg placed beside drawing.svg."""
    here = os.path.dirname(os.path.abspath(d.path))
    own = os.path.basename(here) in ('out', 'scratch')
    root = os.path.dirname(here) if own else here
    files = [f for f in (d.path, os.path.join(root, 'out', 'decor.svg')) if os.path.exists(f)]
    p, why = os.path.join(root, 'preview', 'map.svg'), 'no finished map here yet'
    if os.path.exists(p):
        if os.path.getmtime(p) >= max(os.path.getmtime(f) for f in files):
            return p, None
        why = 'preview/map.svg is older than the drawing'
    p = os.path.join(root, 'map.svg')
    return (p, None) if not own and os.path.exists(p) else (None, why)


def ink_only(path, what='all'):
    """The finished map with nothing left but what can close a way: 'walls' and the outlines of buildings, 'all' with the
    decorations too, or the 'houses' alone, filled; without hidden walls, doors, steps, arrows and thin detail."""
    from lxml import etree
    root = etree.parse(path).getroot()
    inked, decorated = {'all': INKED, 'walls': INKED[:2], 'houses': INKED[1:2]}[what], what == 'all'
    name = lambda e: etree.QName(e).localname if isinstance(e.tag, str) else ''
    for top in list(root):
        if name(top) == 'g' and (top.get('id') or '').split('.')[0] not in inked or name(top) == 'metadata':
            root.remove(top)
    for g in [e for e in root if name(e) == 'g']:
        for e in list(g.iter()):
            n, up = name(e), e.getparent()
            if not n or up is None:
                continue
            cls = [c for c in (e.get('class') or '').split() if c.startswith('rm-')]
            href = next((v for k, v in e.attrib.items() if k.endswith('href')), '')
            if n in ('text', 'image') or (n == 'g' and NOT_INKED.search(e.get('id') or '')) or \
                    (cls and all(THIN.match(c) for c in cls)) or \
                    (not decorated and (n == 'use' or any(DRAWN_ON.match(c) for c in cls))) or (n == 'use' and FLAT_USE.match(href)):
                up.remove(e)
            elif any(OUTLINED.match(c) for c in cls):         # its outline closes a way; what it is filled with does not
                e.set('style', (e.get('style') or '') + ';fill:none')
            if what == 'houses' and (n in ('rect', 'circle', 'ellipse', 'polygon') or 'z' in (e.get('d') or '').lower()):
                e.set('style', (e.get('style') or '') + ';fill:#000;fill-opacity:1')
    return etree.tostring(root)


def ink_mask(path, ras, what='all'):
    """Where the finished map has ink that covers the floor, on the raster (`what`: `ink_only`)."""
    import shutil
    import tempfile
    from PIL import Image
    tool = shutil.which('rsvg-convert')
    if not tool:
        raise OSError('no rsvg-convert on this machine')
    size = int(round(Q.SIZE * ras.k))
    with tempfile.TemporaryDirectory() as tmp:
        a, b = os.path.join(tmp, 'ink.svg'), os.path.join(tmp, 'ink.png')
        with open(a, 'wb') as fh:
            fh.write(ink_only(path, what))
        subprocess.run([tool, '--unlimited', '-w', str(size), '-h', str(size), a, '-o', b], check=True,
                       capture_output=True)
        with Image.open(b) as im:
            alpha = np.array(im.convert('RGBA').getchannel('A'))
    out = np.zeros((ras.h, ras.w), bool)
    x, y = int(round(-ras.x0 * ras.k)), int(round(-ras.y0 * ras.k))
    part = alpha[:ras.h - y, :ras.w - x] >= INK_ALPHA
    out[y:y + part.shape[0], x:x + part.shape[1]] = part
    return out


def line_mask(walls, ras):
    """The same from the drawing's own lines, each as wide as its class is inked."""
    by = {}
    for it, ln in walls:
        cls = ' '.join((it.el.get('class') or '').split())
        w = next((v for k, v in STROKE.items() if k in cls), NATURAL)
        by.setdefault(w, []).append(ln)
    out = np.zeros((ras.h, ras.w), bool)
    for w, lines in by.items():
        out |= ras.lines(lines, w)
    return out


def walked(clear, open_, steps):
    """(source, steps) over the raster, flat: for every open cell without clear floor, the clear cell nearest to it on
    foot, through open cells only, and how far that is; -1 where none is within `steps`."""
    h, w = clear.shape
    src = np.full(h * w, -1, np.int64)
    far = np.zeros(h * w, np.int32)
    todo = (open_ & ~clear)
    todo[[0, -1], :] = todo[:, [0, -1]] = False            # so that no neighbour runs off the raster
    todo = todo.ravel()
    front = np.flatnonzero(clear.ravel())
    src[front] = front
    straight, slant = (1, -1, w, -w), (w + 1, w - 1, 1 - w, -w - 1)
    # only cells beside covered ones start
    beside_ = np.zeros(len(front), bool)
    for o in straight + slant:
        beside_ |= todo[np.clip(front + o, 0, h * w - 1)]
    front = front[beside_]
    for n in range(1, steps + 1):
        fresh = []
        for o in straight + (slant if n % 2 == 0 else ()):  # every second step slantwise too: nearly a circle
            to = front + o
            ok = todo[to] & (src[to] < 0)
            to, of = to[ok], front[ok]
            src[to] = src[of]
            far[to] = n
            fresh.append(to)
        front = np.unique(np.concatenate(fresh)) if fresh else front[:0]
        if not len(front):
            break
    return src.reshape(h, w), far.reshape(h, w)


def walled_in(open_, lab, i, sl, n):
    """Whether the drawing itself has walls round a floor that a house's outline shuts in, with openings in no more than
    ROOM of them: a tower one walks into. A fountain or a hut that only stands on the floor has floor all round, and a hut open at
    both ends (249) is walked through or round."""
    from scipy import ndimage
    win = tuple(slice(max(v.start - n - 1, 0), v.stop + n + 1) for v in sl)
    own = lab[win] == i
    band = ndimage.binary_dilation(own, iterations=n) & ~own
    out = ndimage.binary_dilation(own, iterations=n, mask=open_[win] | own) & ~own
    return out.sum() < ROOM * band.sum()


def pinches(open_, ink, ras, least, things=None, houses=None, widest=math.inf, deep=DEEP):
    """[{at, cell, width_px, cuts_px2}] of the places where a way the flood goes through is covered by ink from side to side: open
    in the drawing, closed to the eye. `least`: px² of clear floor each side must have near it.

    Each covered cell belongs to the clear floor nearest to it on foot. Where two neighbours belong to clear floor on
    two sides, and those sides do not join within a short walk, a way is closed. `things`: the ink that is a building or
    something the decorator drew. There the short walk is one round the whole thing: a fountain, or a tree that touches a
    wall in a wide field, closes nothing. The floor shut in by the outline of one of `houses` is part of the house. A way
    wider than `widest` is left out. `cuts_px2`: the clear floor on its smaller side when
    the two sides join nowhere else on the map (None: there is another way round), `side` a number for that floor, the same
    at each place that closes it, and `house` whether a building closes the way there."""
    from scipy import ndimage
    k = ras.k
    if not open_.any():
        return []
    ys, xs = np.flatnonzero(open_.any(1)), np.flatnonzero(open_.any(0))       # only the part of the map with floor
    top, left = max(ys[0] - 4, 0), max(xs[0] - 4, 0)
    part = (slice(top, ys[-1] + 5), slice(left, xs[-1] + 5))
    open_, ink = open_[part], ink[part]
    thing, _ = touching(things[part]) if things is not None else (None, 0)
    around = ndimage.find_objects(thing) if things is not None else []
    r = CLEAR * k / 2
    n = int(math.ceil(r))
    yy, xx = np.mgrid[-n:n + 1, -n:n + 1]
    clear = open_ & ~ndimage.binary_dilation(ink, structure=xx ** 2 + yy ** 2 <= r * r)
    if not clear.any():
        return []
    lab, _ = touching(clear)
    sizes = np.bincount(lab.ravel())
    keep = sizes >= least * k * k                                    # specks between two lines are no side
    if houses is not None:                                           # nor is what a house's outline shuts in
        inside = np.bincount(lab.ravel(), weights=houses[part].ravel(), minlength=len(sizes)) >= OF_HOUSE * sizes
        boxes = ndimage.find_objects(lab)
        for i in np.flatnonzero(inside & keep):
            if i and not walled_in(open_, lab, i, boxes[i - 1], int(BESIDE_HOUSE * k)):
                keep[i] = False
    clear &= keep[lab]
    h, w = clear.shape
    src, far = walked(clear, open_, int(deep * k))
    hits = np.zeros_like(clear)
    for dy, dx in ((0, 1), (1, 0)):
        a = (slice(0, h - dy), slice(0, w - dx))
        b = (slice(dy, None), slice(dx, None))
        both = (src[a] >= 0) & (src[b] >= 0) & (far[a] + far[b] > 0) & (src[a] != src[b])
        apart = np.hypot(src[a] // w - src[b] // w, src[a] % w - src[b] % w)
        hits[a] |= both & (apart > 0.7 * (far[a] + far[b])) & (apart > CLEAR * k)
    spots, _ = ndimage.label(ndimage.binary_dilation(hits, iterations=int(3 * k)))
    width = ndimage.distance_transform_edt(open_)

    def two_sides(y, x, wide):
        """Whether the clear floor on the two sides of a cell does not join within AROUND of it, or of the thing there."""
        m = int((AROUND + wide) * k)
        y0, y1, x0, x1 = y - m, y + m, x - m, x + m
        if things is not None:
            n = max(int(far[yx]) for yx in ((y, x), (y, x + 1), (y + 1, x))) + int(2 * k)
            for i in np.unique(thing[max(y - n, 0):y + n + 1, max(x - n, 0):x + n + 1]):
                if i:
                    (a, b), m = around[i - 1], int(AROUND * k)
                    y0, y1, x0, x1 = min(y0, a.start - m), max(y1, a.stop + m), min(x0, b.start - m), max(x1, b.stop + m)
        win = (slice(max(y0, 0), y1 + 1), slice(max(x0, 0), x1 + 1))
        near, _ = touching(open_[win])
        parts, _ = touching(clear[win] & (near == near[y - win[0].start, x - win[1].start]))
        big = np.bincount(parts.ravel()) >= least * k * k
        ends = {int(parts[int(v) // w - win[0].start, int(v) % w - win[1].start])
                for yx in ((y, x), (y, x + 1), (y + 1, x)) for v in (src[yx],)
                if v >= 0 and win[0].start <= v // w < win[0].stop and win[1].start <= v % w < win[1].stop}
        return len([e for e in ends if e and big[e]]) > 1
    out = []
    for i, sl in enumerate(ndimage.find_objects(spots), 1):
        ys, xs = np.nonzero(hits[sl] & (spots[sl] == i))
        if not len(ys):
            continue
        ys, xs = ys + sl[0].start, xs + sl[1].start
        order = np.argsort(-width[ys, xs], kind='stable')
        for j in order[::max(1, len(order) // 40)]:                  # the widest place of the spot with two sides
            y, x = int(ys[j]), int(xs[j])
            wide = 2 * float(width[y, x]) / k
            if two_sides(y, x, wide):
                break
        else:
            continue
        if wide > widest:
            continue
        sides = {int(lab.flat[src[yx]]) for yx in ((y, x), (y, x + 1), (y + 1, x)) if src[yx] >= 0}
        reach_ = max(int(far[a]) + int(far[b]) for a, b in (((y, x), (y, x + 1)), ((y, x), (y + 1, x)))
                     if src[a] >= 0 and src[b] >= 0 and src[a] != src[b])
        side = min(sides, key=lambda v: sizes[v]) if len(sides) > 1 else 0
        cut = sizes[side] / k ** 2 if side else 0
        near = (slice(max(y - int(6 * k), 0), y + int(6 * k)), slice(max(x - int(6 * k), 0), x + int(6 * k)))
        house = houses is not None and bool(houses[part][near].mean() >= OF_HOUSE or side and inside[side])
        px, py = ras.x0 + (left + x + .5) / k, ras.y0 + (top + y + .5) / k
        out.append({'at': [round(px, 1), round(py, 1)], 'cell': cell_at(px, py), 'width_px': round(wide, 1),
                    'covered_px': round(reach_ / k, 1), 'cuts_px2': round(float(cut), 1) if cut else None,
                    'side': int(side) or None, 'house': house})
    return sorted(out, key=lambda o: (o['at'][1], o['at'][0]))


def shut_ways(d, open_, masks, ras):
    """Every way that is open in the drawing and closed by the ink, `by` what: 'walls' (walls and the outlines of
    buildings, the first mask), or 'decoration' (only with what the decorator drew on the floor, the second). `why_not`
    names the ones that are no way lost: a 'strip' between two lines, a 'hair', a gap between two line ends no wider
    than the ink, or a 'house', a building over more than WIDE that shuts off little: its own rooms, its court, the strip
    behind it. A hair that is the only way to STRIP or more of floor has `only`."""
    out = []
    for by, mask in zip(('walls', 'decoration'), masks):
        houses = masks[2] if len(masks) > 2 else None
        things = houses if by == 'walls' or houses is None else houses | mask & ~masks[0]
        limits = (WIDE, DEEP) if by == 'decoration' else (math.inf, DEEP if houses is None else HOUSE)
        for o in pinches(open_, mask, ras, LEAST, things, houses, *limits) + closed_joints(d, mask, ras):
            if all(math.dist(o['at'], x['at']) > (8 if x['by'] == by else 14) for x in out):
                cut = o['cuts_px2']
                why = 'strip' if cut and cut < STRIP else 'hair' if o['width_px'] <= HAIR else \
                    'house' if by == 'walls' and o.get('house') and o['width_px'] > WIDE and (cut or 0) < LARGE else None
                out.append({**{a: v for a, v in o.items() if a != 'house'}, 'by': by, 'why_not': why,
                            **({'only': True} if why == 'hair' and cut else {})})
    return out


def one_each(rows):
    """Walls that close the way to one floor in several places are one problem: the first place, the others in its `also`."""
    out, first = [], {}
    for o in rows:
        side = o.pop('side', None)
        if side and o['by'] == 'walls' and not o['why_not']:
            if side in first:
                first[side].setdefault('also', []).append({a: o[a] for a in ('at', 'cell', 'width_px')})
                continue
            first[side] = o
        out.append(o)
    return out


def closed_joints(d, ink, ras):
    """[{at, cell, width_px, joint}]: the open stretches of an upper floor's edge (floor-L1 and up), where people step on
    to the floor beside it, such as a stair's foot or the end of a footbridge, that ink runs along from end to end. The
    flood sees such a place as one wide floor when more floor lies under it."""
    upper = [it for it in d.items if Q.FLOOR_LAYER.match(it.layer) and it.layer != 'floor-L0' and not it.area.is_empty]
    if not upper:
        return []
    others = [it for it in d.items if (Q.FLOOR_LAYER.match(it.layer) or it.layer == 'context') and not it.area.is_empty]
    lines = [ln for it in d.items if it.layer in (*BLOCKING, 'walls-hidden') for ln in it.lines]
    walled = shapely.union_all(lines).buffer(1.5) if lines else Polygon()
    solid = [ln for it in d.items if it.layer in BLOCKING for ln in it.lines]
    solid = shapely.union_all(solid).buffer(BESIDE, cap_style='flat') if solid else Polygon()
    k, out = ras.k, []
    for it in upper:
        beside_ = shapely.union_all([o.area for o in others if o is not it])
        for part in getattr(it.area.boundary, 'geoms', [it.area.boundary]):
            free = part.difference(walled)
            if free.geom_type == 'MultiLineString':
                free = shapely.line_merge(free)
            for ln in getattr(free, 'geoms', [free]):
                if ln.geom_type != 'LineString' or not HAIR < ln.length <= WIDE or \
                        ln.intersection(solid).length > 0.95 * ln.length:
                    continue
                n = max(int(ln.length * k), 2)
                pts = [ln.interpolate((i + .5) / n, normalized=True) for i in range(n)]
                mid, end = ln.interpolate(.5, normalized=True), ln.interpolate(min(.5 + .5 / ln.length, 1), normalized=True)
                ux, uy = end.x - mid.x, end.y - mid.y
                far = math.hypot(ux, uy) or 1.0
                nx, ny = -uy / far, ux / far
                if not all(beside_.intersects(Point(mid.x + v * nx, mid.y + v * ny)) or
                           it.area.intersects(Point(mid.x + v * nx, mid.y + v * ny)) for v in (4, -4)):
                    continue                                           # nothing to step on to there
                seen = []
                for q in pts:                                          # ink on the edge, or up to 2 px beside it
                    seen.append(any(ink[min(max(int((q.y + v * ny - ras.y0) * k), 0), ras.h - 1),
                                        min(max(int((q.x + v * nx - ras.x0) * k), 0), ras.w - 1)]
                                    for v in (0, .5, -.5, 1, -1, 1.5, -1.5, 2, -2)))
                gap = run = 0
                for v in seen:
                    run = 0 if v else run + 1
                    gap = max(gap, run)
                if gap / k < CLEAR and not any(math.dist(o['at'], (mid.x, mid.y)) < 4 for o in out):
                    out.append({'at': [round(mid.x, 1), round(mid.y, 1)], 'cell': cell_at(mid.x, mid.y),
                                'width_px': round(ln.length, 1), 'cuts_px2': None, 'joint': it.name})
    return out


MOUTH_OPEN = 0.5            # of an exit's width that must stay free of walls along its zone line


def mouth(g, walls, band):
    """(width, opening, [ids]) of an exit's mouth, its zone line's long side: the widest stretch of it no blocking line
    along it covers within `band` px, and the lines that do (230's residential exit, walled along its zone line by a
    script, 2026-12-20: the flood still reached it from inside)."""
    (cx, cy), (ux, uy), w, _ = door_axis(g)
    nx, ny, half = -uy, ux, w / 2
    strip = Polygon([(cx - ux * half - nx * band, cy - uy * half - ny * band),
                     (cx + ux * half - nx * band, cy + uy * half - ny * band),
                     (cx + ux * half + nx * band, cy + uy * half + ny * band),
                     (cx - ux * half + nx * band, cy - uy * half + ny * band)])
    covered, who = [], set()
    for it, ln in walls:
        part = ln.intersection(strip)
        for seg in getattr(part, 'geoms', [part]):
            if seg.is_empty or seg.geom_type != 'LineString' or seg.length == 0:
                continue
            cs = list(seg.coords)
            s = [(x - cx) * ux + (y - cy) * uy for x, y in cs]
            t = [(x - cx) * nx + (y - cy) * ny for x, y in cs]
            if max(s) - min(s) >= max(t) - min(t):
                covered.append((min(s), max(s)))
                who.add(it.name)
    covered.sort()
    free, at = [], -half
    for s0, s1 in covered:
        if s0 > at:
            free.append(s0 - at)
        at = max(at, s1)
    free.append(max(half - at, 0.0))
    return w, max(free), sorted(who)


def splits(walkable, walls, gap, min_area, k):
    """The walls that cut one walkable data floor piece into parts over min_area each: [{wall, piece, cells, ...}]."""
    out = []
    from shapely import STRtree
    tree = STRtree([ln for _, ln in walls])
    for f, g in walkable:
        for poly in getattr(g, 'geoms', [g]):
            if poly.geom_type != 'Polygon' or poly.area < 2 * min_area:
                continue
            idx = [j for j in tree.query(poly) if walls[j][1].intersects(poly)]
            if not idx:
                continue
            ras = Raster(poly.bounds, k)
            inside = ras.polygons(poly)
            masks = {j: ras.lines([walls[j][1]], gap) & inside for j in idx}
            every = np.zeros_like(inside)
            for m in masks.values():
                every |= m

            def big(mask):
                lab, n = label(mask)
                if n == 0:
                    return 0, lab
                sizes = np.bincount(lab.ravel())[1:] / ras.k ** 2
                return int((sizes >= min_area).sum()), lab
            parts, _ = big(inside & ~every)
            if parts < 2:
                continue
            by_item = {}
            for j in idx:
                by_item.setdefault(walls[j][0].name, []).append(j)
            for name, js in sorted(by_item.items()):
                rest = np.zeros_like(inside)
                for j, m in masks.items():
                    if j not in js:
                        rest |= m
                fewer, _ = big(inside & ~rest)
                if fewer < parts:
                    cut = shapely.union_all([walls[j][1] for j in js]).intersection(poly)
                    c = cut.representative_point() if not cut.is_empty else poly.representative_point()
                    out.append({'wall': name, 'piece': fid(f) if f.get('id') or f.get('properties') else '?',
                                'parts': parts, 'joined_without': fewer, 'at': [round(c.x, 1), round(c.y, 1)],
                                'cell': cell_at(c.x, c.y), 'cells': cells_of(cut)})
    return out


# ---- what a handoff says is meant -----------------------------------------------------------------------------------------------

HANDED = re.compile(r'^- \*\*(?P<id>[^*]+)\*\* \([^)]*?\bbox \[(?P<box>[^\]]+)\][^)]*?\bmeant\b[^)]*\)', re.M)
HANDED_FEATURE = re.compile(r'^- \*\*(?P<id>[^*]+)\*\* \([^)]*?\bfeature (?P<feature>[^;)\s]+)[^)]*?\bmeant\b[^)]*\)', re.M)


def meant_marks(path):
    """[{id, box or feature}] of the handoffs that say `"meant": true` of a place, for the sandbox a drawing lies in: the
    role's own out/handoff.json, those in the brief and, for the reviewer, those in round.json. In px."""
    here = os.path.dirname(os.path.abspath(path))
    root = os.path.dirname(here) if os.path.basename(here) in ('out', 'scratch') else here
    out = []
    for name in ('out/handoff.json', 'round.json'):
        try:
            with open(os.path.join(root, name), encoding='utf-8') as fh:
                doc = json.load(fh)
        except (OSError, ValueError):                    # none yet, or half written: agent-out says so, not reach
            continue
        for e in (doc.get('handoffs') or []) if isinstance(doc, dict) else doc if isinstance(doc, list) else []:
            to = e.get('applies_to') if isinstance(e, dict) and e.get('meant') is True else None
            if isinstance(to, dict):
                out.append({'id': str(e.get('id')), **{k: to[k] for k in ('box', 'feature') if k in to}})
    try:
        with open(os.path.join(root, 'brief.md'), encoding='utf-8') as fh:
            text = fh.read()
    except OSError:
        text = ''
    out += [{'id': m['id'], 'box': m['box'].split(',')} for m in HANDED.finditer(text)]
    out += [{'id': m['id'], 'feature': m['feature']} for m in HANDED_FEATURE.finditer(text)]
    good = []
    for m in out:
        if 'box' in m:
            try:
                x0, y0, x1, y1 = (float(v) for v in m['box'])
            except (TypeError, ValueError):
                continue
            m = {**m, 'box': [min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1)]}
        if ('box' in m or 'feature' in m) and m not in good:
            good.append(m)
    return good


def mark_meant(r, marks):
    """Give each problem of the report that a mark covers its `meant`, the handoff's id: an exit by its name or place, an
    island when the box covers half of its own box, any other spot by its place."""
    def by(row):
        for m in marks:
            if m.get('feature') and m['feature'] == row.get('id'):
                return m['id']
            if 'box' not in m:
                continue
            b = box(*m['box'])
            if 'box' in row:
                own = box(*row['box'])
                if own.intersection(b).area >= own.area / 2:
                    return m['id']
            elif 'at' in row and all(b.covers(Point(x['at'])) for x in (row, *row.get('also', []))):
                return m['id']
        return None
    rows = [e for e in r['exits'] if not e['reachable']] + r['islands'] + (r['splits'] or []) + r.get('shut', []) + \
        [w for w in r.get('ways') or [] if not w['floor']]
    for row in rows:
        who = by(row)
        if who:
            row['meant'] = who


def mark_original(r):
    """Give each problem that the approved original has at the same place its `original` (Q.of_original)."""
    was = Q.of_original('reach')
    if was is None:
        return
    spots = lambda x: [x['at'], *(y['at'] for y in x.get('also', []))]
    def island(x, o):
        a, b = box(*x['box']), box(*o['box'])
        return a.intersection(b).area >= a.area / 2 and x['area_px2'] <= 1.5 * o['area_px2']
    same = {'exits': lambda x, o: 'at' in x and 'at' in o and not o['reachable'] and Q.near(x['at'], o['at'], 24),
            'islands': island,
            'splits': lambda x, o: x['wall'] == o['wall'] and Q.near(x['at'], o['at'], 12),
            'shut': lambda x, o: x['by'] == o['by'] and all(any(Q.near(p, q, 8) for q in spots(o)) for p in spots(x)),
            'ways': lambda x, o: not o['floor'] and Q.near(x['at'], o['at'], 12)}
    for part, like in same.items():
        for x in r.get(part) or []:
            if not (x.get('reachable') or part == 'ways' and x['floor']) and any(like(x, o) for o in was[part]):
                x['original'] = True


def settled(x):
    return x.get('meant') or x.get('original')


def shut_text(s):
    return (f'the ink closes a way {s["width_px"]:.0f} px wide at {s["cell"]} ({s["at"][0]:.0f},{s["at"][1]:.0f})'
            + (f', the edge of {s["joint"]}' if s.get('joint') else '')
            + (', and the same floor at ' + ', '.join(f'{x["cell"]} ({x["at"][0]:.0f},{x["at"][1]:.0f})' for x in s['also'])
               if s.get('also') else ''))


def reach_text(r):
    """The report, verdict first (2026-12-21): its first line says OK or NOT OK and names every problem, so no `head`,
    `tail` or `grep` hides one; the details follow, islands by area."""
    cut = [e for e in r['exits'] if not e['reachable']]
    ways_ = r.get('ways') or []
    shut = [x for x in r.get('shut', []) if not x['why_not']]
    only = [x for x in r.get('shut', []) if x.get('only') and not settled(x)]
    found = [(e, f'exit {e["id"]} not reachable') for e in cut]
    found += [(w, f'no drawn floor at the way to {w["to"]} at {w["cell"]}') for w in ways_ if not w['floor']]
    found += [(x, shut_text(x)) for x in shut if x['by'] == 'walls']
    found += [(i, f'island {i["area_yalm2"]} yalm² at {i["cell"]}' + (f' ({"; ".join(i["flags"])})' if i.get('flags') else ''))
              for i in r['islands']]
    cuts = [(s, f'{s["wall"]} cuts data floor {s["piece"]} at {s["cell"]}') for s in r['splits'] or []]
    found += cuts
    n = sum(not settled(row) for row, _ in found)
    more = [row for row, _ in cuts if not settled(row)][FIRST:]          # the lines below name them all
    probs = [x for row, x in found if not settled(row) and not any(row is m for m in more)]
    probs += [f'and {len(more)} more walls that cut a data floor piece (below)'] if more else []
    meant = [f'{x} (meant: {row["meant"]})' for row, x in found if row.get('meant')]
    also = f'; {len(meant)} more a handoff says is meant' if meant else ''
    old = [x for row, x in found if row.get('original') and not row.get('meant')]
    also += f'; {len(old)} more {Q.TOO}' if old else ''
    t = [(f'reach: NOT OK, {n} problem{"s" * (n != 1)}: ' + '; '.join(probs) + also) if probs else
         (f'reach: OK: nothing but {len(meant)} place{"s" * (len(meant) != 1)} a handoff says {"are" if len(meant) > 1 else "is"} meant'
          + (f' and {len(old)} {Q.TOO}' if old else '') if meant else
          f'reach: OK: nothing but {len(old)} place{"s" * (len(old) != 1)} {Q.TOO}' if old else
          f'reach: OK: all {len(r["exits"])} exits reachable, {f"floor at all {len(ways_)} ways to other maps, " if ways_ else ""}no island'
          + ('' if r['splits'] is None else ', no wall cuts a data floor piece')
          + ('' if 'shut' not in r else ', no way closed by the ink of a wall' if not only else
             f', no way over {HAIR:.0f} px wide closed by the ink of a wall'))]
    t += [f'  meant: {x}' for x in meant] + [f'  {Q.TOO}: {x}' for x in old]
    across = [x for x in shut if x['by'] == 'decoration' and not settled(x)]
    if across:
        t.append(f'  to look at, no problem by itself: something drawn on the floor covers {len(across)} narrow '
                 f'way{"s" * (len(across) != 1)} from side to side: '
                 + '; '.join(f'{x["cell"]} ({x["at"][0]:.0f},{x["at"][1]:.0f}), {x["width_px"]:.0f} px' for x in across))
    if only:
        t.append(f'  to look at, no problem by itself: the ink closes {"a gap" if len(only) == 1 else f"{len(only)} gaps"} of {HAIR:.0f} px or '
                 'less, the only way to the floor behind: '
                 + '; '.join(f'{x["cell"]} ({x["at"][0]:.0f},{x["at"][1]:.0f}), {x["cuts_px2"]:.0f} px² of floor' for x in only))
    t.append(f'{r["file"]}: reach from {"the exits" if r["from"] == "exits" else "the largest floor, as no way leads out" if r["from"] == "largest" else "%s,%s (%s)" % (Q.fmt(r["from"]["at"][0]), Q.fmt(r["from"]["at"][1]), r["from"]["cell"])}'
             f' (openings under {r["gap_px"]:.1f} px count as shut)')
    for e in cut:
        dest = f' to zone {e["dest_zone"]}' if e.get('dest_zone') is not None else ''
        where = f'  at {Q.fmt(e["at"][0])},{Q.fmt(e["at"][1])} {e["cell"]}' if 'at' in e else ''
        t.append(f'  exit {e["id"]}{dest}: ' + f'NOT reachable: {e["why"]}' + where)
    t += [f'  way to {w["to"]}: ' + ('drawn' if w['floor'] else 'NO drawn floor there') +
          f'  at {Q.fmt(w["at"][0])},{Q.fmt(w["at"][1])} {w["cell"]}' for w in ways_]
    for i in r['islands']:
        t.append(f'  island {i["area_yalm2"]} yalm² at {i["cell"]}, box {Q.fmt_box(i["box"])}, cells '
                 f'{" ".join(i["cells"])}; walls round it: {", ".join(i["walls"][:12]) or "-"}'
                 + (f' and {len(i["walls"]) - 12} more' if len(i["walls"]) > 12 else '')
                 + (f'; {ledge_text(i["ledges"])}' if i.get('ledges') else '') + ''.join(f'; {x}' for x in i.get('flags', [])))
    if r['splits'] is not None:
        for s in r['splits']:
            t.append(f'  {s["wall"]} cuts data floor {s["piece"]} at {s["cell"]} ({Q.fmt(s["at"][0])},{Q.fmt(s["at"][1])}):'
                     f' {s["parts"]} parts, {s["joined_without"]} without it')
    for e in (e for e in r['exits'] if e['reachable']):
        dest = f' to zone {e["dest_zone"]}' if e.get('dest_zone') is not None else ''
        where = f'  at {Q.fmt(e["at"][0])},{Q.fmt(e["at"][1])} {e["cell"]}' if 'at' in e else ''
        t.append(f'  exit {e["id"]}{dest}: ' + 'reachable' + where)
    if 'ink' in r:
        deep = lambda x: x['why_not'] == 'hair' and x.get('covered_px', 0) >= THROUGH      # two walls that close in on it
        small = [x for x in r['shut'] if x['why_not'] == 'hair' and not deep(x) and not x.get('only')]
        strips = [x for x in r['shut'] if (x['why_not'] == 'strip' or deep(x)) and not settled(x) and not x.get('only')]
        rooms = [x for x in r['shut'] if x['why_not'] == 'house' and not settled(x)]
        src = r['ink']['from']
        t.append(f'  ink: judged by {src}' if src else
                 f'  ink: judged by the width each line gets ({r["ink"]["why"]}; ./mg compose <map> --preview makes one)')
        if small:
            t[-1] += (f'; {len(small)} gap{"s" * (len(small) != 1)} no wider than a line '
                      'closed too (--json lists them)')
        if strips:
            t.append(f'  the ink also closes gaps under {HAIR:.0f} px wide and floor of under {STRIP:.0f} px², often a strip between two lines, now and then '
                     'part of a way: ' + '; '.join(f'{x["cell"]} ({x["at"][0]:.0f},{x["at"][1]:.0f})' for x in strips))
        if rooms:
            t.append(f'  a building closes more than {WIDE:.0f} px and shuts off under {LARGE:.0f} px² of floor, often its own rooms, '
                     'its court or a strip behind it: ' + '; '.join(f'{x["cell"]} ({x["at"][0]:.0f},{x["at"][1]:.0f})' for x in rooms))
    for a in r.get('set_aside', []):
        t.append(f'  not a split: {a["line"]}, {a["why"]}')
    t.append(f'  {len(r["exits"])} exits, {len(cut)} not reachable; {len(r["islands"])} islands'
             + (f'; {len(r["splits"])} walls cut a data floor piece' if r['splits'] is not None
                else '; no walkable.geojson: data floor cuts not looked for')
             + (' (the rooms\' floors only: the street\'s is not in this folder)' if r.get('rooms_only') else '')
             + (f'; {len(r["set_aside"])} lines of another level split nothing' if r.get('set_aside') else ''))
    return t


BEHIND = re.compile(r'Floor behind a door: ([\d.]+) yalm² at \((\d+), (\d+)\) to \((\d+), (\d+)\)')


def flag_islands(r, path, d):
    """Mark each island that lies on a piece of floor behind a door the brief beside the drawing names, or that a line
    changed since the round started (svgq doors' --was drawing) bounds: the places a round 2 came from."""
    behind = []
    p = beside(path, 'brief.md')
    if p:
        with open(p, encoding='utf-8') as fh:
            for m in BEHIND.finditer(fh.read()):
                behind.append((m.group(1), box(*(float(v) for v in m.groups()[1:]))))
    was = before_of(path)
    changed = set()
    if was and r['islands']:
        old = Q.Doc(was)
        ids = {it.id for it in d.items if it.layer in BLOCKING and it.id}
        if len(set(old.by_id) & ids) >= len(ids) / 2:     # a later round: not the first one's start (floor-1, wall-1)
            for it in d.items:
                o = old.by_id.get(it.id) if it.id else None
                if it.id and (o is None or o.get('d') != it.el.get('d') or o.get('points') != it.el.get('points')):
                    changed.add(it.id)
    for i in r['islands']:
        flags = [f'on the brief\'s floor behind a door ({a} yalm² at {Q.fmt_box(list(b.bounds))})'
                 for a, b in behind if b.intersects(box(*i['box']))]
        edited = sorted(set(i['walls']) & changed)
        if edited:
            flags.append(f'bounded by lines changed this round: {", ".join(edited)}')
        if flags:
            i['flags'] = flags


def cmd_reach(a):
    d = Q.drawing(a)
    start = None
    if a.start:
        if a.start == ['exits']:
            start = None
        elif len(a.start) == 2:
            try:
                start = (float(a.start[0]), float(a.start[1]))
            except ValueError:
                raise Q.Wrong('reach --from: exits, or X Y')
        else:
            raise Q.Wrong('reach --from: exits, or X Y')
    walk = None
    # rooms.geojson first: a sandbox holds walkable.geojson too, as an input to look at, and its reach stays the rooms'
    p = a.walkable or (beside(d.path, 'rooms.geojson') or beside(d.path, 'walkable.geojson') if not a.no_walkable else None)
    if p:
        walk = read_geojson(Q.find(p) if a.walkable else p)
    r = reach(d, features(d.path, a.features and Q.find(a.features)), start=start, gap=a.gap, near=a.near,
              island=a.island, k=a.scale, walkable=walk, others=ways(d.path),
              ink=None if a.no_ink else Q.find(a.map) if a.map else 'auto', shut_in=Q.of_original('reach') is not None)
    if p and os.path.basename(p) == 'rooms.geojson':     # a sandbox's: what it may see of the data floor
        r['rooms_only'] = True
    flag_islands(r, d.path, d)
    mark_meant(r, meant_marks(d.path))
    mark_original(r)
    Q.emit(a, r, reach_text(r))


# ---- doors ---------------------------------------------------------------------------------------------------------------------

def door_axis(g):
    """(centre, unit vector along the doorway, door width, depth) of a door box."""
    rect = g.minimum_rotated_rectangle
    pts = list(rect.exterior.coords)[:4] if rect.geom_type == 'Polygon' else list(g.coords)
    (x0, y0), (x1, y1), (x2, y2) = pts[0], pts[1], pts[2]
    a, b = math.hypot(x1 - x0, y1 - y0), math.hypot(x2 - x1, y2 - y1)
    if a >= b:
        u, w, depth = ((x1 - x0) / (a or 1), (y1 - y0) / (a or 1)), a, b
    else:
        u, w, depth = ((x2 - x1) / (b or 1), (y2 - y1) / (b or 1)), b, a
    c = g.centroid
    return (c.x, c.y), u, w, depth


def door_report(d, feats, band=None, side=None, box_=None):
    Y = Q.px_per_yalm(d.path)
    band = Y if band is None else band
    side = Y if side is None else side
    lines = [(it, ln) for it in d.items if it.layer in BLOCKING + ('walls-hidden',) for ln in it.lines]
    lines += [(it, it.area.boundary) for it in d.items if it.layer == 'buildings' and not it.area.is_empty]
    from shapely import STRtree
    tree = STRtree([ln for _, ln in lines]) if lines else None
    seen, out = {}, []
    q = box(*box_) if box_ else None
    for f, g in feats:
        if (f.get('properties') or {}).get('kind') != 'door':
            continue
        name = fid(f)
        seen[name] = seen.get(name, 0) + 1
        if seen[name] > 1:
            name = f'{name}#{seen[name]}'
        (cx, cy), (ux, uy), w, depth = door_axis(g)
        if q is not None and not q.contains(Point(cx, cy)):
            continue
        nx, ny = -uy, ux
        half = w / 2 + side
        strip = Polygon([(cx - ux * half - nx * band, cy - uy * half - ny * band),
                         (cx + ux * half - nx * band, cy + uy * half - ny * band),
                         (cx + ux * half + nx * band, cy + uy * half + ny * band),
                         (cx - ux * half + nx * band, cy - uy * half + ny * band)])
        elements, covered, through = [], [], []
        for j in (tree.query(strip) if tree is not None else []):
            it, ln = lines[j]
            part = ln.intersection(strip)
            if part.is_empty:
                continue
            for seg in getattr(part, 'geoms', [part]):
                if seg.geom_type != 'LineString' or seg.length == 0:
                    continue
                cs = list(seg.coords)
                s = [(x - cx) * ux + (y - cy) * uy for x, y in cs]
                t = [(x - cx) * nx + (y - cy) * ny for x, y in cs]
                along, across = max(s) - min(s), max(t) - min(t)
                how = 'along' if along >= across else 'across'
                if how == 'along':
                    covered.append((min(s), max(s)))
                elif min(t) < -band * 0.9 + 1e-6 and max(t) > band * 0.9 - 1e-6 and abs(sum(s) / len(s)) < w / 2 - 0.25 * w / 2:
                    through.append(it.name)
                elements.append({'id': it.name, 'layer': it.layer, 'how': how,
                                 'span': [round(min(s), 1), round(max(s), 1)]})
        # the widest stretch of the doorway (with --side beyond each end) no line along it covers
        covered.sort()
        free, at = [], -half
        for s0, s1 in covered:
            if s0 > at:
                free.append((at, s0))
            at = max(at, s1)
        if at < half:
            free.append((at, half))
        inner = [(max(a0, -w / 2 - side), min(a1, w / 2 + side)) for a0, a1 in free if a1 > -w / 2 and a0 < w / 2]
        opening = max((a1 - a0 for a0, a1 in inner), default=0.0)
        if not elements:
            status = 'no line'
        elif through:
            status = 'wall through'
        elif opening <= 0.05 * w:
            status = 'shut'
        elif opening >= 0.75 * w:
            status = 'open'
        else:
            status = 'narrow'
        merged = {}
        for e in elements:
            m = merged.setdefault((e['id'], e['how']), dict(e))
            m['span'] = [min(m['span'][0], e['span'][0]), max(m['span'][1], e['span'][1])]
        out.append({'id': name, 'at': [round(cx, 1), round(cy, 1)], 'cell': cell_at(cx, cy),
                    'box': [round(v, 1) for v in g.bounds], 'width_px': round(w, 1), 'opening_px': round(opening, 1),
                    'status': status, 'through': sorted(set(through)), 'elements': list(merged.values())})
    out.sort(key=lambda r: (r['at'][1], r['at'][0]))
    return out


def before_of(path):
    """The drawing a round started from, beside the one checked: the placed drawing.svg for out/drawing.svg, else
    previous/drawing.svg; None when there is none."""
    folder, name = os.path.split(os.path.abspath(path))
    for p in ((os.path.join(os.path.dirname(folder), name),) if os.path.basename(folder) == 'out' else ()) + (
            os.path.join(folder, 'previous', name),):
        if os.path.exists(p) and os.path.abspath(p) != os.path.abspath(path):
            return p
    return None


OPEN = ('open', 'narrow')
SHUT = ('shut', 'wall through')


def newly_shut(rows, was_rows):
    """{door id: its status before} of the doors open before (open or narrow) and shut now (shut or wall through)."""
    was = {r['id']: r['status'] for r in was_rows}
    return {r['id']: was[r['id']] for r in rows if r['status'] in SHUT and was.get(r['id']) in OPEN}


def cmd_doors(a):
    d = Q.drawing(a)
    feats = features(d.path, a.features and Q.find(a.features))
    rows = door_report(d, feats, band=a.band, side=a.side, box_=a.box)
    before = Q.find(a.was) if getattr(a, 'was', None) else before_of(d.path)
    shut = newly_shut(rows, door_report(Q.Doc(before, Q.show_path(before)), feats, band=a.band, side=a.side,
                                        box_=a.box)) if before else {}
    text = []
    for r in sorted(rows, key=lambda r: r['status'] == 'open' and r['id'] not in shut):       # what is wrong first
        els = ', '.join(f'{e["id"]} ({e["layer"]}, {e["how"]})' for e in r['elements']) or '-'
        extra = f' by {", ".join(r["through"])}' if r['through'] else ''
        if r['id'] in shut:
            r['was'] = shut[r['id']]
            extra += f'; it was {shut[r["id"]]} in {Q.show_path(before)}: SHUT SINCE'
        text.append(f'door {r["id"]} at {Q.fmt(r["at"][0])},{Q.fmt(r["at"][1])} {r["cell"]}: {r["status"]}{extra}, '
                    f'opening {r["opening_px"]} of {r["width_px"]} px; {els}')
    counts = {}
    for r in rows:
        counts[r['status']] = counts.get(r['status'], 0) + 1
    text.append(f'{d.label}: {len(rows)} doors' + (': ' + ', '.join(f'{v} {k}' for k, v in sorted(counts.items()))
                                                     if counts else ''))
    if shut:
        text.append(f'{len(shut)} door{"s" * (len(shut) > 1)} open in {Q.show_path(before)} and shut now: '
                    f'{", ".join(sorted(shut))}')
    odd = [r for r in rows if r['status'] != 'open' or r['id'] in shut]       # verdict first (2026-12-21)
    odd, old = Q.too(odd, 'doors', lambda r, o: r['id'] not in shut and r['status'] == o['status'] and Q.near(r['at'], o['at'], 8))
    also = f'; {len(old)} more {Q.TOO}' if old else ''
    text += [f'  {Q.TOO}: {r["id"]} {r["status"]} at {r["cell"]}' for r in old]
    text.insert(0, (f'doors: NOT OK, {len(odd)} door{"s" * (len(odd) != 1)} to look at: ' + '; '.join(
        f'{r["id"]} {r["status"]}{" (shut since the round started)" if r["id"] in shut else ""} at {r["cell"]}'
        for r in odd) + also) if odd else f'doors: OK: nothing but {len(old)} {Q.TOO}' if old else f'doors: OK: all {len(rows)} doors open')
    Q.emit(a, rows, text)


# ---- diff --cells -----------------------------------------------------------------------------------------------------------------

def changed_geom(a, b):
    """Where an element changed: what lies in only one of its before and after shapes (lines widened by 1 px)."""
    ga = a.geom.buffer(1) if a is not None and not a.geom.is_empty else Polygon()
    gb = b.geom.buffer(1) if b is not None and not b.geom.is_empty else Polygon()
    diff = ga.symmetric_difference(gb)
    return diff if not diff.is_empty else (gb if not gb.is_empty else ga)


def by_cells(old, new, r):
    """{cell: [{id, what, layer, before, after, moved_px}]} of a diff `r` of two Docs, each change in each cell it
    touches."""
    out = {}

    def put(geom, row):
        for c in cells_of(geom) or ['-']:
            out.setdefault(c, []).append(row)
    for x in r['added']:
        it = new.item(x['id'])
        put(changed_geom(None, it), {'id': x['id'], 'what': 'added', 'layer': x['layer'], 'before': None,
                                     'after': x['bounds'], 'moved_px': None})
    for x in r['removed']:
        it = old.item(x['id'])
        put(changed_geom(it, None), {'id': x['id'], 'what': 'removed', 'layer': x['layer'], 'before': x['bounds'],
                                     'after': None, 'moved_px': None})
    for x in r['changed']:
        a, b = old.item(x['id']), new.item(x['id'])
        geo = next((c for c in x['changes'] if c['what'] == 'geometry'), None)
        what = ', '.join(c['what'] for c in x['changes'])
        put(changed_geom(a, b) if geo else b.geom, {'id': x['id'], 'what': what, 'layer': x['layer'],
                                                    'before': a.bounds(), 'after': b.bounds(),
                                                    'moved_px': geo['moved_px'] if geo else None})
    return dict(sorted(out.items(), key=lambda t: (t[0] == '-', int(t[0][2:]) if t[0] != '-' else 0, t[0])))


def label_cells(old, new, r):
    """{cell: [{id, what, ...}]} of a labels diff: each label by its anchor and its text box, before and after."""
    out = {}

    def where(lab):
        if lab is None:
            return []
        geoms = []
        anchor = (lab.get('anchor') or {}).get('map')
        if anchor:
            geoms.append(Point(anchor))
        try:
            lay = Q.label_layout(lab)
            if lay is not None:
                geoms.append(Q.label_shape(lay))
        except Exception:                  # a label svgq cannot lay out still counts by its anchor
            pass
        return geoms
    oi = {lab.get('id'): lab for lab in old}
    ni = {lab.get('id'): lab for lab in new}
    rows = [(i, 'added') for i in r['added']] + [(i, 'removed') for i in r['removed']] + \
        [(c['id'], 'changed ' + ', '.join(c['keys'])) for c in r['changed']]
    for i, what in rows:
        g = shapely.union_all(where(oi.get(i)) + where(ni.get(i)))
        for c in cells_of(g) or ['-']:
            out.setdefault(c, []).append({'id': i, 'what': what, 'layer': 'labels'})
    return out


def cells_text(cells):
    t = []
    for c, rows in cells.items():
        t.append(f'  {c}:')
        for x in rows:
            moved = f' moved {x["moved_px"]} px' if x.get('moved_px') is not None else ''
            b = lambda v: Q.fmt_box(v) if v else '-'
            bounds = f', bounds {b(x.get("before"))} -> {b(x.get("after"))}' if 'before' in x else ''
            t.append(f'    {x["what"]:<9} {x["id"]}  {x["layer"]}{moved}{bounds}')
    return t


def merge_cells(*maps):
    out = {}
    for m in maps:
        for c, rows in m.items():
            out.setdefault(c, []).extend(rows)
    return dict(sorted(out.items(), key=lambda t: (t[0] == '-', int(t[0][2:]) if t[0] != '-' else 0, t[0])))
