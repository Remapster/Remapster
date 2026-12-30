"""Measure and trace the height maps of the trims, and the water (SPEC 22: tracing is allowed; tooling plan F.2).

    python measure.py outline <u0> <v0> <u1> <v1> [--trim L] [--tol 0.5] [--climb C] [--at U V] [--min-area 4] [--json]
                      [--into out/drawing.svg --area A [--data-layer floor-L0] [--id auto] [--class rm-f-floor_built]]
    python measure.py room    ROOM     [--trim L] [--open-doors] [--box U0 V0 U1 V1] [--h LO HI] [--pad 0.5] [--json]
                      [--into out/drawing.svg --area A [--id auto]]
    python measure.py contour <u0> <v0> <u1> <v1> --level H [--below] [--trim L] [--smooth 2] [--tol 0.5]
                      [--min-area 20] [--at U V] [--json] [--into out/drawing.svg --area A [--as line|floor] [--id auto]]
    python measure.py line    <u0> <v0> <u1> <v1> [--trim L] [--climb C]
    python measure.py profile <u0> <v0> <u1> <v1> [--trim L[,L...]|all] [--n N] [--json]
    python measure.py at      U V [U V ...] [--trim L[,L...]|all] [--json]
    python measure.py grid    <u0> <v0> <u1> <v1> [--step 8] [--trim L[,L...]|all] [--json]
    python measure.py drops   <u0> <v0> <u1> <v1> [--trim L[,L...]|all] [--tall 0] [--min 1] [--drawing [FILE]]
                      [--near 2] [--top 0] [--json]
    python measure.py water   <u0> <v0> <u1> <v1> [--minus-floor] [--simplify 1] [--json]
                      [--into out/decor.svg --area A [--id ID]]
    python measure.py fit     arc|circle (--ids ID [ID ...] | --points "X,Y X,Y ...") [-f FILE] [--json]

outline  the floors in the box as straight runs. A floor is a stretch of the height map whose neighbouring pixels differ
         by at most --climb yalm (default: what people step up, and the rounding of the height map), so its outline runs along walls, ledges and the edge of
         what the trim shows. Each floor over --min-area yalm² (or only the one under --at U V) is printed with its
         heights, area and box, then its outline and holes (over --min-area) as straight runs simplified at --tol yalm: from and to in
         px, length in yalm, bearing in degrees (0 east, 90 south) and residual, the farthest the height map's
         edge strays from the run, in yalm. Runs along the box's border are marked: the floor goes on past the box.
         Last comes an SVG path of the outline, on whole px. The runs are a measurement: choose which to keep, join
         and straighten, the way the game map draws the area. --json prints the same as {floors: [{n, h_min, h_max,
         h_median, area_yalm2, box, rings: [{kind, runs: [{from, to, len_yalm, bearing, residual, box_edge}]}], d}]}.
         --into writes each floor shown as a floor piece (a <path> with that d, on --data-layer, default floor-L0)
         into the area group --area of an out/ SVG; --id auto (the default) takes the next free floor-<n>.
room     one room's floor, from its trim's height map inside the room's box: the pixels at the room's height (its
         range in brief.md's Rooms table, ± --htol yalm) in the box (brief.md's, grown by --pad yalm) that touch the
         room's boxes in features.geojson. The room's rows in "Floor nobody walks" widen the box, and an
         outline that still lies on the box is said. Prints the trims that show it, its area, its outline as runs, its
         doors (those brief.md lists, else the door boxes within 1 yalm) and whether the outline meets each, the share
         of it under an upper floor (another trim higher by over the agent's height), and the rooms stacked over or
         under it. The floor is cut at the room's doors before it is traced, so floor that runs on through a doorway
         stays out: an entrance is a door with one of the room's boxes before it, and what lies on that side
         goes (said when the floor runs on round it and cannot be parted); at any other door both sides stay. A door
         whose foot is outside the room's heights belongs to a room over or under it: named, never opened.
         --open-doors cuts the outline across each door it meets (the gap as wide as the door box), so the
         outline is open at its doors and nowhere else. --into writes it as one interiors piece (floor-<n>,
         rm-s-room, data-sub-area="ROOM"). Rooms stacked one above the other each get their own outline, even
         where the outlines cross: measure each on its own. --box and --h stand in for a room brief.md does not list.
contour  where the ground passes the height --level (yalm): the foot of a shore at the water's height, the edge of a
         terrace, a hill's foot. Prints each piece of ground over that height in the box (--below: under it) of at
         least --min-area yalm² (or the one under --at), with its area and box, its closed shape as d, and the
         contour alone as line: the shape's edge without the parts that lie on the box, open there. --smooth rounds
         off spits and notches narrower than this many yalm (0 keeps every one), --tol simplifies in yalm. Where the
         trim shows nothing counts as low. --into writes the lines as walls (rm-s-wall), or with --as floor the
         shapes as floor pieces.
line     the heights along a line, as stretches of floor (neighbouring samples within --climb) with where each starts
         and ends, its height range, and the steps between them.
profile  the height of each trim at N + 1 points evenly along a line (default 20 steps; `--trim all` or several
         trims, comma-separated): the position along the line, how far along it is in yalm, and each trim's height
         (- where the trim shows nothing).
at       the height of each trim (default all) at each point, or none.
grid     a table of heights every --step px over the box (columns u, rows v), one per trim (default the first);
         - where the trim shows nothing. Over 48 columns or rows, the step grows to fit, and says so.
drops    stretches where the floor drops by more than the climb (between two floors at least 1.5 yalm wide, so the
         tops of walls do not count), each at least --min yalm long and --tall yalm down. Those beside walked floor
         (walkable.geojson, within 1 yalm) come first, then the rest, the tallest first in both: how far down, how
         long, where. With --drawing (default out/drawing.svg, else drawing.svg) only the parts with no drawn line
         (wall, ledge, room outline; not a floor's fill) within --near yalm are listed. A row names the traced line of
         walls.svg that runs along it. A drop with a drawn line just past --near (a quarter of its height more) comes
         after the others beside walked floor and says how far off the line is: often it is the same bank, drawn at
         its other edge. Of several trims, what an earlier one shows is not listed again. --top N prints N of each
         group and counts the rest.
water    the water seen from above (water.webp) in the box as polygons on whole px, simplified at --simplify px, each
         over 1 yalm²; --minus-floor takes away the drawing's floor (floors, context, and rooms, an
         outline open at its doors taken as closed). --into writes them as
         one <path> on the water trim (rm-f-water, in a city too) with --id (default water-<n>).
fit      a circle through points (--points, or the points of the elements --ids in the drawing and decor, or -f
         FILEs), in order: its centre, radius, the residual (how far the points stray from it, the largest and the
         root mean square, px and yalm), and an SVG arc from the first point to the last through the others (arc) or
         a <circle> (circle).

What the surveyor marked as not floor (a cart, a crate, a canopy top: `notfloor` in a trim's sidecar) is still in the
picture, but outline, room and drops leave it out as if the trim showed nothing there, and say so; at names it.

Every command reports and refuses nothing but wrong arguments. Coordinates are px of the 2048 px map, as in
drawing.svg (u east, v south). Reads only files in this folder: the height maps (heightmap.<L>.webp and their
sidecars), water.webp, frame.json, brief.md and features.geojson, and the SVGs; writes (--into) only a file in an out/
folder, through svgq.py beside it. Needs numpy, scipy and shapely (and lxml for the SVGs).
"""
import argparse
import contextlib
import io
import json
import math
import os
import re
import sys

sys.dont_write_bytecode = True                    # no __pycache__ in the sandbox
import numpy as np                                # noqa: E402

import ximap                                      # noqa: E402  (beside this file)

HERE = os.path.dirname(os.path.abspath(__file__))
GRID_MAX = 48                                     # grid: the most columns or rows before the step grows
TRIGGER_FAR, TRIGGER_SIDE, TRIGGER_RISE = 8.0, 3.5, 3.0     # room: a sub-area box this near before a door (yalm out,
                                                  # along, up) marks the door as an entrance and its side as outside
CUT_WIDEN = 16                                    # room: yalm a cut may run along the wall past an entrance's box
WIDE = 1.5                                        # drops: a floor narrower than this many yalm is a wall top
BESIDE, BESIDE_SHARE = 1.0, 1 / 3                 # drops: beside walked floor when this share of it is within 1 yalm of it
SLOPE = 0.25                                      # drops: a bank's foot lies up to this far out for each yalm of its height,
                                                  # so a line drawn there may be the same bank's
ON_TRACE, ON_SHARE = 0.75, 0.5                    # drops: a traced line within this many yalm of this share of a drop is on it


STAIR = 0.5                                       # yalm: the highest step people walk up
NEAR = 1.0                                        # room: a door's foot this near a storey's floor is on it


class Wrong(Exception):
    """The command cannot be run as given; nothing was written."""


def frame():
    with open(os.path.join(HERE, 'frame.json'), encoding='utf-8') as fh:
        return json.load(fh)


def sidecar(name):
    with open(os.path.join(HERE, f'{name}.json'), encoding='utf-8') as fh:
        return json.load(fh)


def px_per_yalm():
    return frame()['px_per_yalm']


def param(name, default):
    return (frame().get('params') or {}).get(name, default)


def climb_of(a, *layers):
    """The rise from one pixel to the next that is still one floor, in yalm: --climb, else what people step up. A height map has 255
    steps of height, on a large field over half a yalm each, so a stair or a slope of that rise may come out one step higher."""
    if getattr(a, 'climb', None) is not None:
        return a.climb
    ranges = [sidecar(f'heightmap.{n}')['height'] for n in layers]
    return round(max(param('climb', 1.0), STAIR + max((h['max'] - h['min'] for h in ranges), default=0) / 255), 2)


def all_layers():
    return ximap.Sandbox(HERE).layers('heightmap')


def layer_list(text, default_all=True):
    if text in ('all', None):
        return all_layers() if default_all or text == 'all' else all_layers()[:1]
    names = [x for x in text.split(',') if x]
    for n in names:
        if not os.path.exists(os.path.join(HERE, f'heightmap.{n}.json')):
            raise Wrong(f'no trim {n} here (the trims: {", ".join(all_layers())})')
    return names


def heights(layer, u0, v0, u1, v1):
    """(height in yalm with NaN where the layer shows nothing, image pixels per px, (u, v) of pixel (0, 0)'s corner)."""
    name = f'heightmap.{layer}'
    side = sidecar(name)
    k = side['size'][0] / ximap.SIZE
    x, y = math.floor(u0 * k), math.floor(v0 * k)
    arr = ximap.read_window(HERE, name, x, y, max(1, round((u1 - u0) * k)), max(1, round((v1 - v0) * k)), side)
    h = side['height']
    f = h['min'] + arr[..., 0].astype(float) / 255 * (h['max'] - h['min'])
    f[arr[..., 3] == 0] = np.nan
    return f, k, (math.floor(u0 * k) / k, math.floor(v0 * k) / k)


def not_floor(layer, f, k, origin):
    """What the layer's sidecar marks as not floor in this window: [(why, the pixels)]. A pixel counts when it lies in
    the outline, from half a yalm under the marked floor to an agent's height over it (a cart's load)."""
    import shapely
    out = []
    for p in sidecar(f'heightmap.{layer}').get('notfloor', []):
        g = shapely.Polygon(p['px'][0], p['px'][1:])
        x0, y0, x1, y1 = g.bounds
        c0, c1 = (int(np.clip((x - origin[0]) * k + d, 0, f.shape[1])) for x, d in ((x0, 0), (x1, 1)))
        r0, r1 = (int(np.clip((y - origin[1]) * k + d, 0, f.shape[0])) for y, d in ((y0, 0), (y1, 1)))
        if c0 >= c1 or r0 >= r1:
            continue
        u, v = np.meshgrid(origin[0] + (np.arange(c0, c1) + 0.5) / k, origin[1] + (np.arange(r0, r1) + 0.5) / k)
        h = f[r0:r1, c0:c1]
        m = np.zeros(f.shape, bool)
        m[r0:r1, c0:c1] = shapely.contains_xy(g, u, v) & (h >= p['h'][0] - 0.5) & \
            (h <= p['h'][1] + param('agent_height', 2.0))
        if m.any():
            out.append((p['why'], m))
    return out


def floor_heights(layer, u0, v0, u1, v1):
    """heights() without what is not floor, and the reasons of what was left out."""
    f, k, origin = heights(layer, u0, v0, u1, v1)
    off = not_floor(layer, f, k, origin)
    for _, m in off:
        f[m] = np.nan
    return f, k, origin, list(dict.fromkeys(why for why, _ in off))


def floors(f, climb):
    """Labels of the floors: 4-connected pixels whose heights differ by at most `climb`; -1 where there is nothing."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    ids = np.arange(f.size).reshape(f.shape)
    a, b = [], []
    for p, q, ip, iq in ((f[:, :-1], f[:, 1:], ids[:, :-1], ids[:, 1:]), (f[:-1], f[1:], ids[:-1], ids[1:])):
        ok = np.abs(p - q) <= climb                   # False where either is NaN
        a.append(ip[ok])
        b.append(iq[ok])
    a, b = np.concatenate(a), np.concatenate(b)
    _, lab = connected_components(coo_matrix((np.ones(len(a)), (a, b)), shape=(f.size, f.size)), directed=False)
    lab = lab.reshape(f.shape)
    lab[~np.isfinite(f)] = -1
    return lab


def mask_polygon(mask, k, origin):
    """The pixels of a mask as a polygon in px: one box per run of pixels in a row, joined."""
    import shapely
    boxes = []
    for r in range(mask.shape[0]):
        row = np.concatenate(([0], mask[r].astype(np.int8), [0]))
        d = np.diff(row)
        for s, e in zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0]):
            boxes.append(shapely.box(origin[0] + s / k, origin[1] + r / k, origin[0] + e / k, origin[1] + (r + 1) / k))
    return shapely.union_all(boxes)


def simplify(pts, eps):
    """Indices of the points Douglas-Peucker keeps from an open polyline."""
    keep = {0, len(pts) - 1}
    stack = [(0, len(pts) - 1)]
    while stack:
        i, j = stack.pop()
        if j <= i + 1:
            continue
        d = seg_dist(pts[i + 1:j], pts[i], pts[j])
        m = int(np.argmax(d))
        if d[m] > eps:
            keep.add(i + 1 + m)
            stack += [(i, i + 1 + m), (i + 1 + m, j)]
    return sorted(keep)


def seg_dist(p, a, b):
    ab = b - a
    n = ab @ ab
    t = np.clip(((p - a) @ ab) / n, 0, 1) if n else np.zeros(len(p))
    return np.hypot(*(p - (a + t[:, None] * ab)).T)


def runs(ring, eps):
    """A closed ring as straight runs: [(start, end, residual)], the residual the farthest a ring point between
    them lies from the run."""
    pts = np.asarray(ring.coords)[:-1]
    if len(pts) < 3:
        return []
    far = int(np.argmax(np.hypot(*(pts - pts[0]).T)))   # split the ring at its two far ends
    out = []
    for part in (np.vstack([pts[:far + 1]]), np.vstack([pts[far:], pts[:1]])):
        idx = simplify(part, eps)
        for i, j in zip(idx[:-1], idx[1:]):
            res = seg_dist(part[i:j + 1], part[i], part[j]).max() if j > i + 1 else 0.0
            out.append((part[i], part[j], res))
    return out


def run_rows(rs, s, box=None, edge=0.0):
    """Runs as dicts: from, to (px), len_yalm, bearing, residual (yalm) and, given the box, box_edge."""
    out = []
    for p0, p1, res in rs:
        d = p1 - p0
        row = {'from': [round(float(p0[0]), 1), round(float(p0[1]), 1)],
               'to': [round(float(p1[0]), 1), round(float(p1[1]), 1)],
               'len_yalm': round(math.hypot(*d) / s, 2),
               'bearing': round(math.degrees(math.atan2(d[1], d[0])) % 360, 1), 'residual': round(res / s, 2)}
        if box is not None:
            u0, v0, u1, v1 = box
            row['box_edge'] = bool(any(all(abs(x - b) < edge for x in (p0[i], p1[i]))
                                       for i, b in ((0, u0), (0, u1), (1, v0), (1, v1))))
        out.append(row)
    return out


def run_text(r):
    return (f'    ({r["from"][0]:.1f}, {r["from"][1]:.1f}) -> ({r["to"][0]:.1f}, {r["to"][1]:.1f})  '
            f'{r["len_yalm"]:5.1f}  {r["bearing"]:5.1f}  {r["residual"]:4.2f}' + ('  box edge' if r.get('box_edge') else ''))


def ring_d(rs):
    return 'M' + ' L'.join(f'{q[0]:.0f},{q[1]:.0f}' for q, _, _ in rs) + ' Z'


def emit(a, data, lines):
    if getattr(a, 'json', False):
        print(json.dumps(data, indent=1, ensure_ascii=False))
    else:
        for line in lines:
            print(line)


# ---- writing into an SVG (svgq beside this file) -------------------------------------------------------------------------

def svgq():
    import svgq as Q                              # noqa: E402  (beside this file)
    return Q


def next_id(doc, kind):
    """The next free <kind>-<n>: one past the highest number the file uses."""
    nums = [int(m.group(1)) for i in doc.by_id for m in [re.fullmatch(rf'{re.escape(kind)}-(\d+)', i)] if m]
    return f'{kind}-{max(nums, default=0) + 1}'


def write_into(a, elements):
    """Add [(tag, {attr: value}, kind)] to the area group a.area of a.into (an out/ file), ids 'auto' made free.
    Returns the ids added."""
    from xml.sax.saxutils import quoteattr
    Q = svgq()
    if not a.area:
        raise Wrong('--into needs --area: the area group the piece goes in')
    try:
        path = Q.writable(Q.find(a.into))
        doc = Q.Doc(path, Q.show_path(path))
    except Q.Wrong as e:
        raise Wrong(str(e))
    if len(elements) > 1 and a.id not in (None, 'auto'):
        raise Wrong(f'--id {a.id}: {len(elements)} pieces to write; give --id auto (or narrow with --at)')
    taken, xml, ids = set(doc.by_id), [], []
    for tag, attrs, kind in elements:
        ident = a.id if a.id not in (None, 'auto') else None
        if ident is None:
            n = int(next_id(doc, kind).rsplit('-', 1)[1])
            while f'{kind}-{n}' in taken:
                n += 1
            ident = f'{kind}-{n}'
        taken.add(ident)
        ids.append(ident)
        xml.append(f'<{tag} id={quoteattr(ident)} ' + ' '.join(f'{k}={quoteattr(str(v))}' for k, v in attrs.items())
                   + '/>')
    ns = argparse.Namespace(file=[path], area=a.area, xml=''.join(xml), after=None, json=False)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            Q.cmd_add(ns)
    except Q.Wrong as e:
        raise Wrong(str(e))
    return {'file': Q.show_path(path), 'area': a.area, 'added': ids}


def into_text(w):
    return f'wrote {", ".join(w["added"])} into {w["area"]} in {w["file"]}'


# ---- outline -------------------------------------------------------------------------------------------------------------

def floor_report(m, f, k, origin, s, eps, min_area, box=None):
    """One floor (a mask) as a dict: heights, area, box, rings as runs, d; and its polygon."""
    from shapely.geometry import Polygon
    poly = mask_polygon(m, k, origin)
    hv = f[m]
    b = poly.bounds
    edge = 0.5 / k
    rings, paths, posts = [], [], 0
    for p in getattr(poly, 'geoms', [poly]):
        holes = [r for r in p.interiors if Polygon(r).area >= min_area * s * s]
        posts += len(p.interiors) - len(holes)
        for kind, ring in [('outline', p.exterior)] + [('hole', r) for r in holes]:
            rs = runs(ring, eps)
            if rs:
                rings.append({'kind': kind, 'runs': run_rows(rs, s, box, edge)})
                paths.append(ring_d(rs))
    return {'h_min': round(float(np.nanmin(hv)), 2), 'h_max': round(float(np.nanmax(hv)), 2),
            'h_median': round(float(np.nanmedian(hv)), 2), 'area_yalm2': round(float(m.sum() / (k * k) / (s * s)), 1),
            'box': [round(v) for v in b], 'rings': rings, 'small_holes': posts, 'd': ' '.join(paths)}, poly


def outline(a):
    s = px_per_yalm()
    climb = climb_of(a, a.trim)
    u0, v0, u1, v1 = a.box
    f, k, origin, off = floor_heights(a.trim, u0, v0, u1, v1)
    lab = floors(f, climb)
    want = None
    if a.at:
        c, r = int((a.at[0] - origin[0]) * k), int((a.at[1] - origin[1]) * k)
        if not (0 <= r < f.shape[0] and 0 <= c < f.shape[1]) or lab[r, c] < 0:
            raise Wrong(f'--at {a.at[0]:g} {a.at[1]:g}: no floor there in trim {a.trim}')
        want = lab[r, c]
    ids, counts = np.unique(lab[lab >= 0], return_counts=True)
    order = [i for _, i in sorted(zip(-counts, ids)) if want is None or i == want]
    eps = a.tol * s
    out, small = [], 0
    from scipy import ndimage
    at = ndimage.find_objects(lab + 1)            # each floor's own window: a scan of the whole box per floor took 50 s
    for n, i in enumerate(order):
        w = at[i]
        m = lab[w] == i
        here = origin[0] + w[1].start / k, origin[1] + w[0].start / k
        if want is None and m.sum() / (k * k) / (s * s) < a.min_area:
            small += 1
            continue
        rep, _ = floor_report(m, f[w], k, here, s, eps, a.min_area, a.box)
        out.append({'n': n + 1, **rep})
    data = {'layer': a.trim, 'box': list(a.box), 'climb': climb, 'tol': a.tol, 'px_per_yalm': s, 'floors': out,
            'left_out': small, 'not_floor': off}
    if a.into:
        cls = a.cls or 'rm-f-floor_built'
        data['into'] = write_into(a, [('path', {'data-layer': a.data_layer, 'class': cls, 'fill-rule': 'evenodd',
                                                'd': fl['d']}, 'floor') for fl in out if fl['d']])
    lines = [f'layer {a.trim}, box {u0:g} {v0:g} {u1:g} {v1:g}, climb {climb} yalm, runs simplified at {a.tol} yalm '
             f'({s:g} px per yalm)']
    for fl in out:
        b = fl['box']
        lines += ['', f'floor {fl["n"]}: {fl["h_min"]:.1f} to {fl["h_max"]:.1f} yalm (median {fl["h_median"]:.1f}), '
                  f'{fl["area_yalm2"]:.1f} yalm², box {b[0]} {b[1]} {b[2]} {b[3]}']
        for ring in fl['rings']:
            lines.append(f'  {ring["kind"]}: from -> to (px), length (yalm), bearing (°), residual (yalm)')
            lines += [run_text(r) for r in ring['runs']]
        if fl['small_holes']:
            lines.append(f'  {fl["small_holes"]} holes under {a.min_area} yalm² left out (posts, planters)')
        lines.append(f'  d="{fl["d"]}"')
    lines.append(f'\n{len(out)} floors shown' + (f', {small} under {a.min_area} yalm² left out' if small else ''))
    lines += [f'left out, not floor: {why}' for why in off]
    if a.into:
        lines.append(into_text(data['into']))
    emit(a, data, lines)


# ---- contour -------------------------------------------------------------------------------------------------------------

def contour(a):
    import shapely
    from shapely.geometry import Point, Polygon, box as sbox
    s = px_per_yalm()
    r = a.smooth * s / 2
    pad = 3 * r + 2                               # smoothed with what lies round the box, then cut to it
    f, k, origin = heights(a.trim, a.box[0] - pad, a.box[1] - pad, a.box[2] + pad, a.box[3] + pad)
    with np.errstate(invalid='ignore'):
        m = f > a.level
    if a.below:
        m = ~m
    g = mask_polygon(m, k, origin)
    if r:
        g = g.buffer(-r).buffer(2 * r).buffer(-r)
    frame_, rows = sbox(*a.box), []
    g = g.simplify(a.tol * s).intersection(frame_)
    rim = frame_.exterior.buffer(0.25)
    for p in sorted((p for p in getattr(g, 'geoms', [g]) if isinstance(p, Polygon)), key=lambda p: -p.area):
        if a.at and not p.covers(Point(*a.at)):
            continue
        rings = [p.exterior] + [h for h in p.interiors if Polygon(h).area >= a.min_area * s * s]
        if p.area < a.min_area * s * s and not a.at:
            continue
        line = shapely.union_all([shapely.LineString(q.coords) for q in rings]).difference(rim)
        line = shapely.line_merge(line) if line.geom_type == 'MultiLineString' else line
        parts = [q for q in getattr(line, 'geoms', [line]) if q.length > 1]
        pts = lambda q: ' L'.join(f'{x:.0f},{y:.0f}' for x, y in _dedupe(list(q.coords)))
        rows.append({'area_yalm2': round(p.area / (s * s), 1), 'box': [round(v) for v in p.bounds],
                     'holes': len(rings) - 1, 'length_yalm': round(sum(q.length for q in parts) / s, 1),
                     'd': ' '.join('M' + pts(shapely.LineString(q.coords[:-1])) + ' Z' for q in rings),
                     'line': ' '.join('M' + pts(q) for q in parts)})
    data = {'layer': a.trim, 'level': a.level, 'side': 'below' if a.below else 'above', 'box': list(a.box), 'pieces': rows}
    side = 'under' if a.below else 'over'
    lines = [f'layer {a.trim}: {len(rows)} pieces {side} {a.level:g} yalm, smoothed at {a.smooth:g} yalm, simplified at '
             f'{a.tol:g} yalm']
    for i, x in enumerate(rows, 1):
        lines += [f'piece {i}: {x["area_yalm2"]:g} yalm², box {" ".join(map(str, x["box"]))}, contour {x["length_yalm"]:g} '
                  f'yalm' + (f', {x["holes"]} holes' if x['holes'] else ''), f'  d="{x["d"]}"', f'  line="{x["line"]}"']
    if a.into and rows:
        floor = a.as_ == 'floor'
        data['into'] = write_into(a, [('path', {
            'data-layer': 'floor-L0' if floor else 'walls', 'class': a.cls or ('rm-f-floor_field' if floor else 'rm-s-wall'),
            **({'fill-rule': 'evenodd'} if floor else {}), 'd': x['d'] if floor else x['line']}, 'floor' if floor else 'wall')
            for x in rows if x['d' if floor else 'line']])
        lines.append(into_text(data['into']))
    emit(a, data, lines)


# ---- rooms ---------------------------------------------------------------------------------------------------------------

_BOX = re.compile(r'\(\s*(-?[\d.]+),\s*(-?[\d.]+)\)\s*to\s*\(\s*(-?[\d.]+),\s*(-?[\d.]+)\)')


def unwalked_boxes(text):
    """{sub-area: [box]} of the rows of brief.md's "Floor nobody walks" that lie in a room: its floor too."""
    m = re.search(r'^## Floor nobody walks\s*$(.*?)(?=^## |\Z)', text, re.M | re.S)
    rows = [[c.strip() for c in line.strip().strip('|').split('|')] for line in m.group(1).splitlines()
            if line.strip().startswith('|')] if m else []
    out = {}
    for row in rows[1:]:
        cells = dict(zip(rows[0], row))
        b = _BOX.search(cells.get('box (px)', ''))
        if b and cells.get('room', '').isdigit():
            out.setdefault(int(cells['room']), []).append([float(x) for x in b.groups()])
    return out


def brief_rooms():
    """brief.md's Rooms table: {sub-area: {box, h, layers, doors, stacked}}, the box with the room's floor that no
    path reaches in it (`reached`: without); {} without a table."""
    p = os.path.join(HERE, 'brief.md')
    if not os.path.exists(p):
        return {}
    with open(p, encoding='utf-8') as fh:
        text = fh.read()
    m = re.search(r'^## Rooms\s*$(.*?)(?=^## |\Z)', text, re.M | re.S)
    if not m:
        return {}
    rows = [[c.strip() for c in line.strip().strip('|').split('|')] for line in m.group(1).splitlines()
            if line.strip().startswith('|')]
    if not rows:
        return {}
    head = rows[0]
    col = {name: i for i, name in enumerate(head)}

    def cell(row, *names):
        for n in names:
            if n in col and col[n] < len(row):
                return row[col[n]]
        return ''
    out, free = {}, unwalked_boxes(text)
    for row in rows[1:]:
        if set(''.join(row)) <= set('-: '):
            continue
        try:
            sa = int(cell(row, 'room', 'sub-area'))
        except ValueError:
            continue
        r = {}
        hs = re.findall(r'-?\d+(?:\.\d+)?', cell(row, 'height (yalm)'))
        if len(hs) >= 2:
            r['h'] = [float(hs[0]), float(hs[1])]
        b = _BOX.search(cell(row, 'box (px)'))
        if b:
            r['reached'] = [float(x) for x in b.groups()]
            all_ = [r['reached']] + free.get(sa, [])
            r['box'] = [f(b_[i] for b_ in all_) for i, f in enumerate((min, min, max, max))]
        lay = cell(row, 'trims', 'layers', 'layer')
        r['layers'] = re.findall(r'`([^`]+)`', lay) or ([lay] if lay not in ('', '-') else [])
        r['doors'] = [d.strip() for d in cell(row, 'doors').split(',') if d.strip() not in ('', '-')]
        r['stacked'] = cell(row, 'stacked')
        out[sa] = r
    return out


def features():
    """features.geojson's features (px in a sandbox), [] without it."""
    p = os.path.join(HERE, 'features.geojson')
    if not os.path.exists(p):
        return []
    from shapely.geometry import shape
    with open(p, encoding='utf-8') as fh:
        fc = json.load(fh)
    return [(f.get('properties') or {}, shape(f['geometry'])) for f in fc.get('features', []) if f.get('geometry')]


def door_frame(g):
    """(centre, unit vector along the door, unit vector across the wall, half width, half depth) of a door box."""
    r = g.minimum_rotated_rectangle
    if r.geom_type != 'Polygon':
        c = np.asarray(g.centroid.coords[0])
        return c, np.array([1.0, 0.0]), np.array([0.0, 1.0]), 0.0, 0.0
    pts = np.asarray(r.exterior.coords)[:4]
    e1, e2 = pts[1] - pts[0], pts[2] - pts[1]
    along, across = (e1, e2) if np.hypot(*e1) >= np.hypot(*e2) else (e2, e1)
    la, lc = np.hypot(*along), np.hypot(*across)
    ua = along / la
    return pts.mean(axis=0), ua, np.array([-ua[1], ua[0]]), la / 2, lc / 2


def door_strip(fr, half_along, lo, hi):
    """The rectangle `half_along` px each way along a door and from lo to hi px across its wall."""
    from shapely.geometry import Polygon
    c, ua, uc = fr[:3]
    return Polygon([c + x * ua + y * uc for x, y in ((-half_along, lo), (half_along, lo), (half_along, hi),
                                                    (-half_along, hi))])


def door_cutter(g, reach):
    """A door box grown across the wall by `reach` px each side, never along it: the outline's gap is as wide as the
    door."""
    fr = door_frame(g)
    return door_strip(fr, fr[3], -fr[4] - reach, fr[4] + reach)


def room_doors(feats, rec, sa, hr, s):
    """The room's door candidates: [{door, geom, foot, storey, out}]. `storey`: its foot (yalm, None when unknown) is
    within the room's heights, so it is not a door of a room stacked over or under. `out`: +1 or -1, the side across
    its wall that lies outside: where the room's own sub-area box stands before the door (an entrance); 0 for a door
    with none (inside the room, or unknown)."""
    boxes = [(p, g) for p, g in feats if p.get('kind') == 'sub_area' and str(p.get('param')) == str(sa)]
    out = []
    for p, g in feats:
        if p.get('kind') != 'door':
            continue
        fr, w, size = door_frame(g), p.get('world'), p.get('size')
        foot = round(w[2] - size[1] / 2, 1) if w and size else None
        side, best = 0, TRIGGER_FAR * s
        for q, b in boxes:
            if w and q.get('world') and abs(q['world'][2] - w[2]) > TRIGGER_RISE:
                continue                          # the box of a door on another storey
            d = np.asarray(b.centroid.coords[0]) - fr[0]
            across, along = float(d @ fr[2]), float(d @ fr[1])
            if abs(along) <= TRIGGER_SIDE * s and s / 2 < abs(across) < best:
                side, best = (1 if across > 0 else -1), abs(across)
        out.append({'door': p.get('rid') or p.get('id'), 'geom': g, 'frame': fr, 'foot': foot, 'out': side,
                    'storey': foot is None or hr[0] - NEAR <= foot <= hr[1] + NEAR})
    return out


def outermost(doors, reach):
    """The entrances to cut at: where one stands behind another (a balcony's door over the street door, set back), only
    the outer one, so the floor between the two stays."""
    ins = [d for d in doors if d['storey'] and d['out']]
    keep = []
    for d in ins:
        c, _, uc = d['frame'][:3]
        ahead = [e for e in ins if e is not d and door_cutter(e['geom'], reach).intersects(door_cutter(d['geom'], reach))
                 and float((e['frame'][0] - c) @ uc) * d['out'] > 0.5]
        if not ahead:
            keep.append(d)
    return keep


def cut_at_doors(m, k, origin, doors, s, reach, min_area):
    """Cut a room's mask at its doors, so that floor running on through a doorway is not taken for the room's. At an
    entrance the line is widened along the wall until the two sides part (CUT_WIDEN yalm at most), and what lies on
    the outer side is dropped; at an inner door both sides stay. Returns (the mask, the pixels cut at inner doors,
    the doors whose two sides could not be parted)."""
    import shapely
    from scipy import ndimage
    rows, cols = m.shape
    uu = origin[0] + (np.arange(cols) + 0.5) / k
    vv = origin[1] + (np.arange(rows) + 0.5) / k
    uu, vv = np.meshgrid(uu, vv)

    def inside(g):
        return shapely.contains_xy(g, uu, vv)
    m = m.copy()
    thin = 0.8 / k                                # px each side: no 4-connected path steps over it
    sides, leaks = [], []
    for d in outermost(doors, reach):
        fr, o = d['frame'], d['out']
        half = max(fr[4], thin)
        a, b = sorted((o * half, o * (half + s)))
        outer = inside(door_strip(fr, fr[3], a, b))
        inner = inside(door_strip(fr, fr[3], -b, -a))
        for grow in range(1, CUT_WIDEN + 1):
            cut = m & ~inside(door_strip(fr, fr[3] + grow * s, -half, half))
            lab, _ = ndimage.label(cut)
            both = np.intersect1d(lab[outer & cut], lab[inner & cut])
            if not len(both):
                break
        else:
            leaks.append(d['door'])
            continue
        m = cut
        sides.append((outer, inner, d))
    slit = np.zeros_like(m)
    for d in doors:
        if d['storey'] and not d['out']:
            fr = d['frame']
            half = max(fr[4], thin)
            slit |= m & inside(door_strip(fr, fr[3] + s / 2, -half, half))
    if not sides:
        return m, slit, leaks
    lab, n = ndimage.label(m)                     # inner doors do not part the room from itself
    inn = set().union(*(np.unique(lab[i & m]) for _, i, _ in sides))
    for i in range(1, n + 1):
        part = lab == i
        if part.sum() / (k * k) / (s * s) < min_area:
            m[part] = False                       # a sliver the cut left in a doorway, on either side
            continue
        if i in inn:
            continue
        away = any((part & o).any() for o, _, _ in sides)
        if not away:                              # touches no door: outside when it lies before an entrance near it
            c = np.array([uu[part].mean(), vv[part].mean()])
            away = any(np.hypot(*(c - d['frame'][0])) <= TRIGGER_FAR * s
                       and float((c - d['frame'][0]) @ d['frame'][2]) * d['out'] > 0
                       for d in doors if d['storey'] and d['out'])
        if away:
            m[part] = False
    return m, slit & m, leaks


def room(a):
    import shapely
    from scipy import ndimage
    from shapely.geometry import LineString, box as sbox
    s = px_per_yalm()
    sa = a.sub_area
    rec = brief_rooms().get(sa, {})
    feats = features()
    triggers = [g for p, g in feats if p.get('kind') == 'sub_area' and str(p.get('param')) == str(sa)]
    bx = list(a.box) if a.box else rec.get('box') or (list(shapely.union_all(triggers).bounds) if triggers else None)
    if bx is None:
        raise Wrong(f'room {sa}: not in brief.md\'s Rooms table nor features.geojson: give --box U0 V0 U1 V1 and --h LO HI')
    hr = list(a.h) if a.h else rec.get('h')
    pad = a.pad * s
    u0, v0, u1, v1 = bx[0] - pad, bx[1] - pad, bx[2] + pad, bx[3] + pad
    layers = all_layers()
    cand = [a.trim] if a.trim else [x for x in rec.get('layers', []) if x in layers] + \
        [x for x in layers if x not in rec.get('layers', [])]
    if a.trim and a.trim not in layers:
        raise Wrong(f'--trim {a.trim}: no such trim here (the trims: {", ".join(layers)})')
    near = shapely.union_all(triggers).buffer(s) if triggers else None
    reach = a.door_reach * s
    listed = rec.get('doors')
    notes = []
    if hr is None:
        f, _, _ = heights(cand[0], u0, v0, u1, v1)
        v = f[np.isfinite(f)]
        if not len(v):
            raise Wrong(f'room {sa}: no height known and trim {cand[0]} shows nothing in the box: give --h LO HI')
        mid = float(np.median(v))
        hr = [mid, mid]
        notes.append(f'no height for room {sa} in brief.md: took {mid:.1f} yalm, the median of trim {cand[0]} in the box')
    lo, hi = hr[0] - a.htol, hr[1] + a.htol
    doors = room_doors(feats, rec, sa, hr, s)
    if listed:
        doors = [d for d in doors if d['door'] in listed]

    def room_mask(L):
        f, k, origin, _ = floor_heights(L, u0, v0, u1, v1)
        m = np.isfinite(f) & (f >= lo) & (f <= hi)
        lab, n = ndimage.label(m)
        keep = np.zeros_like(m)
        for i in range(1, n + 1):
            part = lab == i
            if part.sum() / (k * k) / (s * s) < a.min_area:
                continue
            if near is not None and not mask_polygon(part, k, origin).intersects(near):
                continue
            keep |= part
        return keep, f, k, origin

    def cut_mask(keep, k, origin):
        mine = doors
        if not listed and keep.any():
            poly = mask_polygon(keep, k, origin)
            mine = [d for d in doors if d['geom'].distance(poly) <= s]
        keep, slit, leaks = cut_at_doors(keep, k, origin, mine, s, reach, a.min_area)
        if a.open_doors and slit.any():
            keep &= ~slit
            lab, n = ndimage.label(keep)          # and the slivers the inner doors' cuts leave
            for i in range(1, n + 1):
                if (lab == i).sum() / (k * k) / (s * s) < a.min_area:
                    keep[lab == i] = False
        return keep, mine, leaks
    shown = {}
    for L in cand:
        shown[L] = room_mask(L)
    area = {L: float(v[0].sum() / (v[2] ** 2) / (s * s)) for L, v in shown.items()}
    # by the area before the doors are cut: after it, layers that show the room alike differ by what the cut left
    layer = a.trim or max(cand, key=lambda L: (area[L], -cand.index(L)))
    m, f, k, origin = shown[layer]
    m, mine, leaks = cut_mask(m, k, origin)
    data = {'sub_area': sa, 'layer': layer, 'h': hr, 'box': [round(x, 1) for x in (u0, v0, u1, v1)],
            'layers_shown': {L: round(v, 1) for L, v in area.items()}, 'notes': notes}
    lines = [f'room {sa}: height {hr[0]:g} to {hr[1]:g} yalm (± {a.htol:g}), box {u0:.0f} {v0:.0f} {u1:.0f} {v1:.0f} '
             f'({a.pad:g} yalm round ' + ("--box" if a.box else "brief.md\'s"
             + (" with the room\'s floor that nobody walks" if rec.get("reached") != rec.get("box") else ""))
             + f'), the room\'s boxes in the data: {len(triggers) or "none in features.geojson"}']
    lines += [f'  {x}' for x in notes]
    lines.append('  floor at that height per trim, before the doors are cut: ' + ', '.join(f'{L} {v:.1f} yalm²' for L, v in area.items())
                 + f'; measured in {layer}')
    if not m.any():
        data.update(area_yalm2=0, d='', doors=[], under_upper=None, stacked=[])
        lines.append(f'  trim {layer} shows no floor of room {sa} at its height: look in the other trims '
                     '(--trim), or give --h and --box')
        emit(a, data, lines)
        return
    rep, poly = floor_report(m, f, k, origin, s, a.tol * s, a.min_area)
    data.update(area_yalm2=rep['area_yalm2'], h_min=rep['h_min'], h_max=rep['h_max'], outline_box=rep['box'])
    lines.append(f'  floor {rep["h_min"]:.1f} to {rep["h_max"]:.1f} yalm, {rep["area_yalm2"]:.1f} yalm², '
                 f'box {" ".join(map(str, rep["box"]))}')
    # the simplified outlines (no holes: a room's outline is its edge)
    eps = a.tol * s
    rings = []
    for p in getattr(poly, 'geoms', [poly]):
        rs = runs(p.exterior, eps)
        if rs:
            rings.append(rs)
    # doors
    lines_geo = [LineString([q for q, _, _ in rs] + [rs[0][0]]) for rs in rings]
    door_rows, cutters = [], []
    for door in mine:
        g = door['geom']
        cut = door_cutter(g, reach)
        hit = door['storey'] and any(ln.intersects(cut) for ln in lines_geo)
        row = {'door': door['door'], 'width_px': round(2 * float(door['frame'][3]), 1), 'meets_outline': bool(hit),
               'distance_px': round(float(min(ln.distance(g) for ln in lines_geo)), 1), 'foot': door['foot'],
               'other_storey': not door['storey'], 'entrance': bool(door['out'])}
        door_rows.append(row)
        if hit:
            cutters.append(cut)
    data['doors'] = door_rows

    def door_text(r):
        if r['other_storey']:
            return f'{r["door"]} is on another storey (its foot at {r["foot"]:g} yalm): not this room\'s'
        return f'{r["door"]} {r["width_px"]:g} px wide, ' + ('on the outline' if r['meets_outline']
                                                             else f'{r["distance_px"]:g} px off the outline')
    lines.append('  doors' + (' (brief.md)' if listed else ' (within 1 yalm)') + ': '
                 + (', '.join(door_text(r) for r in door_rows) or 'none'))
    cut_off = {}                                  # yalm of the outline on each side of the box it was measured in
    for side, e in (('left', m[:, 0]), ('top', m[0]), ('right', m[:, -1]), ('bottom', m[-1])):
        if e.sum() / k / s > 1.0:
            cut_off[side] = round(float(e.sum() / k / s), 1)
    if cut_off:
        data['on_search_box'] = cut_off
        lines.append('  the outline lies on the search box, so the floor runs on there: ' + ', '.join(
            f'{v:g} yalm on the {side}' for side, v in cut_off.items()) + '. A wider --pad or --box takes in the rest')
    if leaks:
        data['runs_on_at'] = leaks
        lines.append(f'  the floor runs on round {", ".join(leaks)}: the outline takes in floor outside; cut it by hand')
    # under an upper floor
    lift = param('agent_height', 2.0)
    under = {}
    for L in layers:
        if L == layer:
            continue
        g2, k2, o2, _ = floor_heights(L, u0, v0, u1, v1)
        if g2.shape != f.shape:
            continue
        over = m & np.isfinite(g2) & (g2 > hr[1] + lift)
        if over.any():
            under[L] = round(float(over.sum() / m.sum()), 3)
    data['under_upper'] = under
    lines.append('  under an upper floor: ' + (', '.join(f'{100 * v:.0f}% (trim {L} shows floor over it)'
                                                         for L, v in under.items()) or 'none'))
    # stacked rooms
    stacked = []
    if rec.get('box'):
        me = sbox(*rec['box'])
        for o, r in brief_rooms().items():
            if o == sa or not r.get('box') or not r.get('h'):
                continue
            common = me.intersection(sbox(*r['box'])).area
            if common > 0.1 * min(me.area, sbox(*r['box']).area) and (r['h'][0] > hr[1] or r['h'][1] < hr[0]):
                stacked.append({'sub_area': o, 'h': r['h'], 'is': 'above' if r['h'][0] > hr[1] else 'below'})
    data['stacked'] = stacked
    if stacked:
        lines.append('  stacked: ' + ', '.join(f'room {x["sub_area"]} {x["is"]} ({x["h"][0]:g} to {x["h"][1]:g} yalm)'
                                               for x in stacked) + '; it gets its own outline (measure room '
                     f'{stacked[0]["sub_area"]}), even where the two cross')
    # the outline, cut at the doors
    if a.open_doors and cutters:
        cutter = shapely.union_all(cutters)
        parts = []
        for ln in lines_geo:
            rest = ln.difference(cutter)
            rest = shapely.line_merge(rest) if rest.geom_type == 'MultiLineString' else rest
            for piece in getattr(rest, 'geoms', [rest]):
                if piece.geom_type == 'LineString' and piece.length > s:   # not a crumb at a jamb
                    parts.append(list(piece.coords))
        parts = _join_wrapped(parts)
        d = ' '.join('M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in _dedupe(pts)) for pts in parts)
        data['open_at'] = [r['door'] for r in door_rows if r['meets_outline']]
    else:
        d = ' '.join(ring_d(rs) for rs in rings)
    data['rings'] = [{'kind': 'outline', 'runs': run_rows(rs, s)} for rs in rings]
    data['d'] = d
    for n, ring in enumerate(data['rings']):
        lines.append(f'  outline{f" {n + 1}" if len(rings) > 1 else ""}: from -> to (px), length (yalm), bearing (°), '
                     'residual (yalm)')
        lines += [run_text(r) for r in ring['runs']]
    if a.open_doors:
        lines.append('  open at ' + (', '.join(data.get('open_at', [])) or 'no door: no door meets the outline'))
    lines.append(f'  d="{d}"')
    if a.into:
        data['into'] = write_into(a, [('path', {'data-layer': 'interiors', 'class': a.cls or 'rm-s-room',
                                                'data-sub-area': str(sa), 'd': d}, 'floor')])
        lines.append('  ' + into_text(data['into']))
    emit(a, data, lines)


def _dedupe(pts):
    out = []
    for x, y in pts:
        q = (round(x), round(y))
        if not out or out[-1] != q:
            out.append(q)
    return out


def _join_wrapped(parts):
    """A cut ring's pieces: the piece that ends where the ring started and the piece that starts there are one."""
    out = list(parts)
    joined = True
    while joined and len(out) > 1:
        joined = False
        for i, p in enumerate(out):
            for j, q in enumerate(out):
                if i != j and math.dist(p[-1], q[0]) < 1e-6:
                    out[i] = p + q[1:]
                    del out[j]
                    joined = True
                    break
            if joined:
                break
    return out


# ---- heights at points and over a grid -----------------------------------------------------------------------------------

def lookup(layer, us, vs):
    """Heights of a layer at points (NaN where it shows nothing)."""
    f, k, origin = heights(layer, min(us) - 2, min(vs) - 2, max(us) + 2, max(vs) + 2)
    c = np.floor((np.asarray(us) - origin[0]) * k).astype(int)
    r = np.floor((np.asarray(vs) - origin[1]) * k).astype(int)
    ok = (r >= 0) & (r < f.shape[0]) & (c >= 0) & (c < f.shape[1])
    out = np.full(len(c), np.nan)
    out[ok] = f[r[ok], c[ok]]
    return out


def _h(v):
    return None if not np.isfinite(v) else round(float(v), 2)


def at(a):
    if len(a.points) % 2:
        raise Wrong('at: give the points as U V pairs')
    us, vs = a.points[0::2], a.points[1::2]
    layers = layer_list(a.trim)
    cols = {L: lookup(L, us, vs) for L in layers}
    rows = [{'u': u, 'v': v, **{L: _h(cols[L][i]) for L in layers}} for i, (u, v) in enumerate(zip(us, vs))]
    lines = ['       u       v  ' + '  '.join(f'{L:>7}' for L in layers)]
    lines += [f'  {r["u"]:6.1f}  {r["v"]:6.1f}  ' + '  '.join(f'{"none" if r[L] is None else format(r[L], ".2f"):>7}'
                                                           for L in layers) for r in rows]
    for r in rows:
        for L in layers:
            f, k, origin = heights(L, r['u'] - 2, r['v'] - 2, r['u'] + 2, r['v'] + 2)
            i, j = int((r['v'] - origin[1]) * k), int((r['u'] - origin[0]) * k)
            why = [w for w, m in not_floor(L, f, k, origin) if i < m.shape[0] and j < m.shape[1] and m[i, j]]
            if why:
                r.setdefault('not_floor', {})[L] = why[0]
                lines.append(f'  ({r["u"]:g}, {r["v"]:g}) in {L} is not floor: {why[0]}')
    emit(a, {'layers': layers, 'points': rows}, lines)


def grid(a):
    u0, v0, u1, v1 = a.box
    step = a.step
    grown = None
    n = max((u1 - u0) / step, (v1 - v0) / step) + 1
    if n > GRID_MAX:
        step = math.ceil(max(u1 - u0, v1 - v0) / (GRID_MAX - 1))
        grown = step
    us = np.arange(u0, u1 + 1e-9, step)
    vs = np.arange(v0, v1 + 1e-9, step)
    layers = layer_list(a.trim, default_all=False)
    uu, vv = np.meshgrid(us, vs)
    data = {'box': list(a.box), 'step': step, 'u': [round(float(x), 1) for x in us],
            'v': [round(float(x), 1) for x in vs], 'layers': {}}
    lines = []
    if grown:
        lines.append(f'step {a.step:g} px gives over {GRID_MAX} columns or rows: took {step:g} px')
    for L in layers:
        h = lookup(L, uu.ravel(), vv.ravel()).reshape(uu.shape)
        data['layers'][L] = [[_h(x) for x in row] for row in h]
        lines += [f'trim {L}, heights in yalm every {step:g} px (- where the trim shows nothing)',
                  '   v \\ u ' + ''.join(f'{x:>6.0f}' for x in us)]
        lines += [f'  {v:6.0f} ' + ''.join(f'{"-" if not np.isfinite(x) else format(x, ".1f"):>6}' for x in row)
                  for v, row in zip(vs, h)]
    emit(a, data, lines)


# ---- drops ---------------------------------------------------------------------------------------------------------------

def drawn_lines(path=None):
    """The drawing's stroked lines (walls, ledges, room outlines; not a floor's fill) as one geometry, and its name."""
    import shapely
    Q = svgq()
    try:
        p = Q.find(path) if path else Q.placed('drawing.svg')
        if p is None:
            raise Q.Wrong(f'no out/drawing.svg or drawing.svg beside {HERE}: give --drawing FILE')
        doc = Q.Doc(p, Q.show_path(p))
    except Q.Wrong as e:
        raise Wrong(str(e))
    lines = [ln for it in doc.items if not it.filled for ln in it.lines]
    return shapely.union_all(lines) if lines else None, doc.label


def wide_parts(lab, r):
    """The pixels of the labelled parts (lab >= 0) that something of survives r erosions by the 4-neighbour cross,
    each part on its own: those with a pixel r or more steps (taxicab) from every pixel of another part, of no part or
    off the grid. One distance transform for all parts."""
    from scipy import ndimage
    pad = np.pad(lab, 1, constant_values=-1)
    inner = pad[1:-1, 1:-1]
    edge = (inner < 0) | (pad[:-2, 1:-1] != inner) | (pad[2:, 1:-1] != inner) | (pad[1:-1, :-2] != inner) | \
        (pad[1:-1, 2:] != inner)
    if not (lab >= 0).any():
        return np.zeros(lab.shape, bool)
    t = ndimage.distance_transform_cdt(~edge, metric='taxicab')
    of = lab >= 0                                 # a flag a part, no sorting: 24 of 47 s of a large map's drops
    deep = np.zeros(int(lab.max()) + 1, bool)
    deep[lab[of & (t >= r)]] = True
    return of & deep[lab]                         # -1 reads the last flag, and `of` drops it


def walked_floor(grow):
    """The floor people walk on (walkable.geojson, px), grown by `grow` px; None without the file."""
    import shapely
    from shapely.geometry import shape
    p = os.path.join(HERE, 'walkable.geojson')
    if not os.path.exists(p):
        return None
    with open(p, encoding='utf-8') as fh:
        fc = json.load(fh)
    parts = [shape(f['geometry']) for f in fc.get('features', [])
             if f.get('geometry') and (f.get('properties') or {}).get('kind') == 'walkable']
    g = shapely.union_all(parts).buffer(grow)
    shapely.prepare(g)
    return g


def trace_lines(drawing):
    """[(id, layer, geometry, the ids of the pieces that carry its id)] of walls.svg; [] without it."""
    Q = svgq()
    p = Q.placed('walls.svg')
    T = Q.helper('svgtraced')
    if p is None or T is None:
        return []
    try:
        _, lines = T.read_walls(p)
        d = Q.find(drawing) if drawing else Q.placed('drawing.svg')
        held = {}
        for it in Q.Doc(d, Q.show_path(d)).items if d else []:
            if T.key_of(it.id):
                held.setdefault(T.key_of(it.id), []).append(it.id)
    except Q.Wrong:
        return []
    return [(ln.id, ln.layer, ln.geom, held.get(ln.key, [])) for ln in lines]


def drop_pixels(layer, box, climb, s):
    """The pixels at the top of a drop in a layer: (x, y, height over it, height under it, row, column), the grid's
    shape and its pixels per px. A drop is a step of more than `climb` between two floors at least WIDE yalm wide."""
    f, k, origin, _ = floor_heights(layer, *box)
    wide = wide_parts(floors(f, climb), max(1, round(WIDE / 2 * s * k)))
    edge = np.zeros(f.shape, bool)
    lo = np.full(f.shape, np.nan)
    for axis in (0, 1):
        p = f[:-1, :] if axis == 0 else f[:, :-1]
        q = f[1:, :] if axis == 0 else f[:, 1:]
        wp = wide[:-1, :] if axis == 0 else wide[:, :-1]
        wq = wide[1:, :] if axis == 0 else wide[:, 1:]
        with np.errstate(invalid='ignore'):
            dh = p - q
        both = wp & wq & np.isfinite(dh)
        up = both & (dh > climb)                    # p is the higher: the edge is on p
        dn = both & (-dh > climb)
        sl_p = (slice(None, -1), slice(None)) if axis == 0 else (slice(None), slice(None, -1))
        sl_q = (slice(1, None), slice(None)) if axis == 0 else (slice(None), slice(1, None))
        edge[sl_p] |= up
        lo[sl_p] = np.where(up, np.fmin(lo[sl_p], q), lo[sl_p])
        edge[sl_q] |= dn
        lo[sl_q] = np.where(dn, np.fmin(lo[sl_q], p), lo[sl_q])
    rr, cc = np.nonzero(edge)
    return (np.column_stack([origin[0] + (cc + 0.5) / k, origin[1] + (rr + 0.5) / k]), f[rr, cc], lo[rr, cc], rr, cc,
            f.shape, k)


def layer_drops(px, off, a, s, floor, tree, traces, layer, places=False):
    """The drops of one layer, from its drop pixels `px` that no drawn line covers: [row]. `off`: each pixel's distance
    to the nearest drawn line (px). `places`: each with the places it runs over, 4 px apart."""
    import shapely
    from scipy import ndimage
    pts, hi, lo, rr, cc, shape, k = px
    keep = np.zeros(shape, bool)
    keep[rr, cc] = True
    lab, n = ndimage.label(keep, structure=np.ones((3, 3)))
    of = lab[rr, cc]                              # each drop's edge pixels, in one pass (235's map-wide run: 120 s)
    order = np.argsort(of, kind='stable')
    cuts = np.searchsorted(of[order], np.arange(1, n + 2))
    beside = shapely.contains_xy(floor, pts[:, 0], pts[:, 1]) if floor is not None and len(pts) else None
    on = {}                                       # {drop: {traced line: how many of the drop's pixels lie on it}}
    if tree is not None and len(pts):
        at, line = tree.query(shapely.points(pts), predicate='dwithin', distance=ON_TRACE * s)
        for i, j in zip(of[at], line):
            on.setdefault(int(i), {}).setdefault(int(j), 0)
            on[int(i)][int(j)] += 1
    out = []
    for i in range(1, n + 1):
        ii = order[cuts[i - 1]:cuts[i]]
        p = pts[ii]
        c = p.mean(axis=0)
        if len(p) > 1:
            _, _, vt = np.linalg.svd(p - c, full_matrices=False)
            t = (p - c) @ vt[0]
            ends = p[int(np.argmin(t))], p[int(np.argmax(t))]
            length = (t.max() - t.min() + 1 / k) / s
        else:
            ends, length = (p[0], p[0]), 1 / k / s
        if length < a.min:
            continue
        row = {'layer': layer, **({'places': np.unique(np.round(p / 4).astype(int) * 4, axis=0).tolist()} if places else {}), 'from': [round(float(v)) for v in ends[0]], 'to': [round(float(v)) for v in ends[1]],
               'len_yalm': round(float(length), 1), 'top': round(float(np.median(hi[ii])), 1),
               'bottom': round(float(np.nanmedian(lo[ii])), 1), 'drop': round(float(np.median(hi[ii] - lo[ii])), 1),
               'box': [round(float(v)) for v in (*p.min(axis=0), *p.max(axis=0))]}
        if row['drop'] < a.tall:
            continue
        if beside is not None:
            row['beside_floor'] = bool(beside[ii].mean() >= BESIDE_SHARE)
        if off is not None and np.median(off[ii]) <= (a.near + SLOPE * row['drop']) * s:
            row['line_yalm'] = round(float(np.median(off[ii])) / s, 1)
        # the traced lines on it, the one along most of it first and those of its own layer before another's
        got = [(j, m) for j, m in on.get(i, {}).items() if m >= ON_SHARE * len(ii)]
        got.sort(key=lambda t: (traces[t[0]][1] != layer, -t[1]))
        if got:
            ident, _, _, held = traces[got[0][0]]
            row['traced'] = ident
            if held:
                row['id_on'] = held
        out.append(row)
    return out


MOSTLY = 0.75                                      # drops: this share of one within 2 yalm of the original's is the original's too


def of_the_original(rows, was, s):
    """Marks the drops that the approved original has too: over most of its length one about as deep is there."""
    from scipy.spatial import cKDTree
    at = np.array([(x, y, o['drop']) for o in was for x, y in o['places']], float)
    tree = cKDTree(at[:, :2]) if len(at) else None
    for r in rows:
        mine = np.array(r.pop('places'), float)
        if tree is not None:
            close = tree.query_ball_point(mine, 2 * s)
            r['original'] = bool(np.mean([any(abs(at[i, 2] - r['drop']) <= max(1, r['drop'] / 4) for i in c) for c in close]) >= MOSTLY)


def drops(a):
    import shapely
    s = px_per_yalm()
    layers = layer_list(a.trim, default_all=False)
    climb = climb_of(a, *layers)
    geo, drawn_name = drawn_lines(a.drawing or None) if a.drawing is not None else (None, None)
    from concurrent.futures import ThreadPoolExecutor
    pool = ThreadPoolExecutor(1)                   # beside the first layer: 6 s on a large map
    walked = pool.submit(walked_floor, BESIDE * s)
    pool.shutdown(wait=False)
    traces = trace_lines(a.drawing or None)
    tree = shapely.STRtree([t[2] for t in traces]) if traces else None
    rows, seen, again = [], [], 0
    approved = svgq().of_original('drops') if drawn_name and not a.places else None
    for layer in layers:
        pts, hi, lo, rr, cc, shape, k = drop_pixels(layer, a.box, climb, s)
        off = shapely.distance(shapely.points(pts), geo) if geo is not None and len(pts) else None
        keep = off > a.near * s if off is not None else np.ones(len(pts), bool)
        if seen and keep.any():                   # a drop an earlier layer shows too is listed once
            from scipy.spatial import cKDTree
            was = np.vstack(seen)
            d, j = cKDTree(was[:, :2]).query(pts, distance_upper_bound=BESIDE * s)
            hit = np.isfinite(d)
            same = np.zeros(len(pts), bool)
            same[hit] = (np.abs(was[j[hit], 2] - hi[hit]) <= climb) & (np.abs(was[j[hit], 3] - lo[hit]) <= climb)
            again += int((same & keep).sum() / k / s)
            keep &= ~same
        px = (pts[keep], hi[keep], lo[keep], rr[keep], cc[keep], shape, k)
        if len(layers) > 1:
            seen.append(np.column_stack([pts, hi, lo]))
        if keep.any():
            rows += layer_drops(px, off[keep] if off is not None else None, a, s, walked.result(), tree, traces, layer, a.places or approved is not None)
    floor = walked.result()
    rank = lambda x: 2 if not x.get('beside_floor', True) else 1 if 'line_yalm' in x else 0
    rows.sort(key=lambda x: (rank(x), -x['drop'], -x['len_yalm']))
    every, old = rows, []
    if approved is not None:
        of_the_original(rows, approved, s)
        rows, old = ([x for x in every if bool(x.get('original')) == y] for y in (False, True))
    near = [x for x in rows if x.get('beside_floor')]
    bare = [x for x in near if rank(x) == 0]
    data = {'layer': ','.join(layers), 'box': list(a.box), 'climb': climb, 'drawing': drawn_name, 'near_yalm': a.near,
            'beside_floor': len(near) if floor is not None else None, 'drops': rows + old}
    what = (f'with no drawn line within {a.near:g} yalm in {drawn_name}' if drawn_name
            else 'not compared with a drawing (--drawing)')
    u0, v0, u1, v1 = a.box
    lines = [f'layer{"s" if len(layers) > 1 else ""} {", ".join(layers)}, box {u0:g} {v0:g} {u1:g} {v1:g}: {len(rows)} '
             f'drops over {max(climb, a.tall):g} yalm, {a.min:g} yalm or longer, {what}'
             + (f'; {len(old)} more {svgq().TOO}' if old else '')
             + (f'; beside walked floor {len(near)}, {len(near) - len(bare)} of them with a line just off, the tallest '
                f'other {bare[0]["drop"] if bare else 0:g} yalm' if floor is not None else '')]

    def text(x):
        said = [x['layer']] if len(layers) > 1 else []
        if 'traced' in x:
            said.append(f'traced here, not drawn: {x["traced"]}'
                        + (' (its id is on a line elsewhere)' if x.get('id_on') else ''))
        if 'line_yalm' in x:
            said.append(f'a drawn line {x["line_yalm"]:g} yalm off')
        return (f'  {x["drop"]:5.1f} yalm down ({x["top"]:.1f} to {x["bottom"]:.1f}), {x["len_yalm"]:.1f} long  '
                f'({x["from"][0]}, {x["from"][1]}) -> ({x["to"][0]}, {x["to"][1]})' + ''.join(f'  {t}' for t in said))
    rest = [x for x in rows if not x.get('beside_floor')]
    parts = (('beside walked floor', bare), ('beside walked floor, but a drawn line runs just off it (often the same '
             'bank, drawn at its other edge)', [x for x in near if rank(x) == 1]), ('elsewhere', rest))
    for title, group in (((None, rows),) if floor is None else parts) + (((svgq().TOO, old),) if old else ()):
        if group and title:
            lines.append(f'{title}, tallest first:')
        lines += [text(x) for x in group[:a.top or None]]
        if a.top and len(group) > a.top:
            lines.append(f'  and {len(group) - a.top} more, {group[a.top]["drop"]:g} yalm down or less (--top 0: all)')
    if again:
        lines.append(f'  left out: {again} yalm of drops that an earlier trim shows too')
    if rows:
        lines.append(f'  {sum(x["len_yalm"] for x in rows):.1f} yalm in all')
    emit(a, data, lines)


# ---- water ---------------------------------------------------------------------------------------------------------------

def poly_d(g):
    """A polygon (or several) as path data on whole px, holes as subpaths (fill-rule evenodd)."""
    parts = []
    for p in getattr(g, 'geoms', [g]):
        if p.geom_type != 'Polygon' or p.is_empty:
            continue
        for ring in [p.exterior, *p.interiors]:
            pts = _dedupe(list(ring.coords)[:-1])
            if len(pts) >= 3:
                parts.append('M' + ' L'.join(f'{x},{y}' for x, y in pts) + ' Z')
    return ' '.join(parts)


def drawn_floor(doc):
    """The drawing's floor: floors, context and rooms, an outline drawn open at its doors taken as closed (as
    svglabels.floor_all does; that file is not in every sandbox)."""
    import shapely
    Q = svgq()
    parts = [Q.outline_polygon(it) if it.layer == 'interiors' else it.area for it in doc.items
             if Q.FLOOR_LAYER.match(it.layer) or it.layer in ('interiors', 'context')]
    return shapely.union_all([g for g in parts if not g.is_empty])


def water(a):
    import shapely
    s = px_per_yalm()
    if not os.path.exists(os.path.join(HERE, 'water.json')):
        raise Wrong('no water.webp here: no water shows on this map (or this role does not get it)')
    side = sidecar('water')
    k = side['size'][0] / ximap.SIZE
    u0, v0, u1, v1 = a.box
    x, y = math.floor(u0 * k), math.floor(v0 * k)
    arr = ximap.read_window(HERE, 'water', x, y, max(1, round((u1 - u0) * k)), max(1, round((v1 - v0) * k)), side)
    m = arr[..., 3] > 0
    g = mask_polygon(m, k, (x / k, y / k)) if m.any() else shapely.Polygon()
    minus = None
    if a.minus_floor and not g.is_empty:
        Q = svgq()
        p = Q.placed('drawing.svg')
        if p is None:
            raise Wrong(f'--minus-floor: no out/drawing.svg or drawing.svg beside {HERE}')
        floor = drawn_floor(Q.Doc(p, Q.show_path(p)))
        g = g.difference(floor)
        minus = Q.show_path(p)
    if not g.is_empty:
        g = shapely.set_precision(g.simplify(a.simplify), 1.0)
    polys = sorted([p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' and p.area >= s * s],
                   key=lambda p: -p.area)
    out = [{'area_yalm2': round(p.area / (s * s), 1), 'box': [round(v) for v in p.bounds], 'holes': len(p.interiors),
            'd': poly_d(p)} for p in polys]
    d = ' '.join(x['d'] for x in out)
    data = {'box': list(a.box), 'minus_floor': minus, 'polygons': out, 'd': d}
    lines = [f'water in box {u0:g} {v0:g} {u1:g} {v1:g}' + (f', minus the floor of {minus}' if minus else '')
             + f': {len(out)} polygons over 1 yalm², simplified at {a.simplify:g} px, on whole px']
    for x in out:
        b = x['box']
        lines += [f'  {x["area_yalm2"]:.1f} yalm², box {b[0]} {b[1]} {b[2]} {b[3]}'
                  + (f', {x["holes"]} holes' if x['holes'] else ''), f'    d="{x["d"]}"']
    if a.into:
        if not out:
            raise Wrong('--into: no water in the box to write')
        cls = a.cls or 'rm-f-water'
        data['into'] = write_into(a, [('path', {'data-layer': 'water', 'class': cls, 'fill-rule': 'evenodd', 'd': d},
                                       'water')])
        lines.append(into_text(data['into']))
    emit(a, data, lines)


# ---- fitting a circle ----------------------------------------------------------------------------------------------------

def circle_fit(pts):
    """(cx, cy, r) of the circle nearest the points: an algebraic fit, then a few geometric (Gauss-Newton) steps."""
    x, y = pts[:, 0], pts[:, 1]
    A = np.column_stack([x, y, np.ones(len(x))])
    D, E, F = np.linalg.lstsq(A, -(x * x + y * y), rcond=None)[0]
    cx, cy = -D / 2, -E / 2
    r = math.sqrt(max(cx * cx + cy * cy - F, 0))
    for _ in range(20):
        dx, dy = x - cx, y - cy
        di = np.hypot(dx, dy)
        di[di == 0] = 1e-9
        J = np.column_stack([-dx / di, -dy / di, -np.ones(len(x))])
        res = di - r
        step = np.linalg.lstsq(J, -res, rcond=None)[0]
        cx, cy, r = cx + step[0], cy + step[1], r + step[2]
        if np.abs(step).max() < 1e-6:
            break
    return float(cx), float(cy), abs(float(r))


def fit_points(a):
    if a.points:
        nums = [float(v) for v in re.findall(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?', ' '.join(a.points))]
        if len(nums) % 2:
            raise Wrong('--points: give X,Y pairs')
        return np.array(nums, float).reshape(-1, 2), 'the points given'
    Q = svgq()
    try:
        ds = Q.docs(argparse.Namespace(file=a.file))
    except Q.Wrong as e:
        raise Wrong(str(e))
    pts = []
    for ident in a.ids:
        it = next((x for d in ds for x in d.items if x.id == ident), None)
        if it is None:
            raise Wrong(f'no element {ident} in {", ".join(d.label for d in ds)}')
        for ring, closed in it.rings:
            ring = list(ring)
            if closed and len(ring) > 1 and math.dist(ring[0], ring[-1]) < 1e-6:
                ring = ring[:-1]
            pts += [tuple(p) for p in ring]
    return np.array(pts, float), ', '.join(a.ids)


def fit(a):
    s = px_per_yalm()
    pts, what = fit_points(a)
    if len(pts) < 3:
        raise Wrong(f'fit: {len(pts)} points; a circle needs at least 3')
    cx, cy, r = circle_fit(pts)
    cx, cy = round(cx, 1) + 0.0, round(cy, 1) + 0.0              # no -0.0
    dist = np.hypot(pts[:, 0] - cx, pts[:, 1] - cy) - r
    data = {'kind': a.kind, 'points': len(pts), 'centre': [round(cx, 1), round(cy, 1)], 'r': round(r, 1),
            'r_yalm': round(r / s, 2), 'residual_max_px': round(float(np.abs(dist).max()), 2),
            'residual_rms_px': round(float(np.sqrt((dist ** 2).mean())), 2)}
    lines = [f'{len(pts)} points ({what}): centre ({cx:.1f}, {cy:.1f}), radius {r:.1f} px ({r / s:.2f} yalm); '
             f'the points stray from it by up to {data["residual_max_px"]:.2f} px ({data["residual_max_px"] / s:.2f} '
             f'yalm), {data["residual_rms_px"]:.2f} px rms']
    if a.kind == 'circle':
        data['svg'] = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}"/>'
        data['d'] = (f'M{cx - r:.1f},{cy:.1f} A{r:.1f},{r:.1f} 0 1 1 {cx + r:.1f},{cy:.1f} '
                     f'A{r:.1f},{r:.1f} 0 1 1 {cx - r:.1f},{cy:.1f} Z')
        lines += [f'  {data["svg"]}', f'  d="{data["d"]}"']
    else:
        ang = np.unwrap(np.arctan2(pts[:, 1] - cy, pts[:, 0] - cx))
        span = float(ang[-1] - ang[0])
        p0 = tuple(round(v, 1) + 0.0 for v in (cx + r * math.cos(ang[0]), cy + r * math.sin(ang[0])))
        p1 = tuple(round(v, 1) + 0.0 for v in (cx + r * math.cos(ang[-1]), cy + r * math.sin(ang[-1])))
        large, sweep = int(abs(span) > math.pi), int(span > 0)
        data.update(start=[round(p0[0], 1), round(p0[1], 1)], end=[round(p1[0], 1), round(p1[1], 1)],
                    span_deg=round(math.degrees(span), 1),
                    d=f'M{p0[0]:.1f},{p0[1]:.1f} A{r:.1f},{r:.1f} 0 {large} {sweep} {p1[0]:.1f},{p1[1]:.1f}')
        lines += [f'  arc from ({p0[0]:.1f}, {p0[1]:.1f}) to ({p1[0]:.1f}, {p1[1]:.1f}), '
                  f'{abs(math.degrees(span)):.1f}° {"clockwise" if span > 0 else "anticlockwise"} on the map',
                  f'  d="{data["d"]}"']
    emit(a, data, lines)


# ---- line and profile ----------------------------------------------------------------------------------------------------

def line(a):
    s = px_per_yalm()
    climb = climb_of(a, a.trim)
    u0, v0, u1, v1 = a.box
    name = f'heightmap.{a.trim}'
    side = sidecar(name)
    k = side['size'][0] / ximap.SIZE
    n = max(2, int(math.hypot(u1 - u0, v1 - v0) * k) + 1)
    t = np.linspace(0, 1, n)
    us, vs = u0 + t * (u1 - u0), v0 + t * (v1 - v0)
    lo_u, lo_v = min(u0, u1) - 4, min(v0, v1) - 4
    f, kk, origin = heights(a.trim, lo_u, lo_v, max(u0, u1) + 4, max(v0, v1) + 4)
    c = np.clip(((us - origin[0]) * kk).astype(int), 0, f.shape[1] - 1)
    r = np.clip(((vs - origin[1]) * kk).astype(int), 0, f.shape[0] - 1)
    h = f[r, c]
    print(f'layer {a.trim}, line ({u0:g}, {v0:g}) -> ({u1:g}, {v1:g}), {n} samples, climb {climb} yalm')
    i = 0
    while i < n:
        j = i
        if np.isfinite(h[i]):
            while j + 1 < n and np.isfinite(h[j + 1]) and abs(h[j + 1] - h[j]) <= climb:
                j += 1
            seg = h[i:j + 1]
            print(f'  floor ({us[i]:.1f}, {vs[i]:.1f}) -> ({us[j]:.1f}, {vs[j]:.1f})  '
                  f'{math.hypot(us[j] - us[i], vs[j] - vs[i]) / s:5.1f} yalm  {seg.min():.1f} to {seg.max():.1f} yalm')
            if j + 1 < n and np.isfinite(h[j + 1]):
                print(f'  step at ({us[j + 1]:.1f}, {vs[j + 1]:.1f}): {h[j]:.1f} -> {h[j + 1]:.1f} yalm')
        else:
            while j + 1 < n and not np.isfinite(h[j + 1]):
                j += 1
            print(f'  nothing ({us[i]:.1f}, {vs[i]:.1f}) -> ({us[j]:.1f}, {vs[j]:.1f})')
        i = j + 1


def profile(a):
    s = px_per_yalm()
    layers = layer_list(a.trim)
    u0, v0, u1, v1 = a.box
    t = np.linspace(0, 1, a.n + 1)
    us, vs = u0 + t * (u1 - u0), v0 + t * (v1 - v0)
    along = t * math.hypot(u1 - u0, v1 - v0) / s
    cols = {L: lookup(L, us, vs) for L in layers}
    rows = [{'u': round(float(u), 1), 'v': round(float(v), 1), 'yalm': round(float(d), 2),
             **{L: _h(cols[L][i]) for L in layers}}
            for i, (u, v, d) in enumerate(zip(us, vs, along))]
    if a.json:
        print(json.dumps({'line': [u0, v0, u1, v1], 'layers': layers, 'samples': rows}, indent=1))
        return
    print(f'line ({u0:g}, {v0:g}) -> ({u1:g}, {v1:g}), {a.n + 1} samples, heights in yalm')
    print('       u       v   yalm  ' + '  '.join(f'{L:>7}' for L in layers))
    for r in rows:
        print(f'  {r["u"]:6.1f}  {r["v"]:6.1f}  {r["yalm"]:5.1f}  '
              + '  '.join(f'{"-" if r[L] is None else format(r[L], ".2f"):>7}' for L in layers))


# ---- the command line ----------------------------------------------------------------------------------------------------

HELP = """Coordinates are px of the 2048 px map, as in drawing.svg (u east, v south); heights and lengths are in yalm. --trim
names the trim (default the one that shows the most floor), --into writes the result into an SVG in out/."""


def parser():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument('--json', action='store_true', help='print JSON')
    boxed = argparse.ArgumentParser(add_help=False)
    boxed.add_argument('box', type=float, nargs=4, metavar='N', help='u0 v0 u1 v1 in px of the 2048 px map')
    layer = argparse.ArgumentParser(add_help=False)
    layer.add_argument('--trim', help='the trim (default the one that shows the most floor, as in ximap)')
    climb = argparse.ArgumentParser(add_help=False)
    climb.add_argument('--climb', type=float, help='the largest step within one floor in yalm (default the frame\'s, and the rounding of the height map)')
    into = argparse.ArgumentParser(add_help=False)
    into.add_argument('--into', metavar='FILE', help='write the result into this SVG (in out/ only)')
    into.add_argument('--area', help='--into: the area group it goes in')
    into.add_argument('--id', help='--into: its id (default auto: the next free one)')
    into.add_argument('--class', dest='cls', help='--into: its class (default by kind)')
    p = argparse.ArgumentParser(prog='measure', formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='what', required=True)
    s = sub.add_parser('outline', parents=[boxed, layer, climb, common, into], help='the floors in a box as straight runs')
    s.add_argument('--tol', type=float, default=0.5, help='simplify the runs at this many yalm (0.5)')
    s.add_argument('--at', type=float, nargs=2, metavar=('U', 'V'), help='only the floor under this point')
    s.add_argument('--min-area', type=float, default=4.0, help='leave out floors and holes under this many yalm² (4)')
    s.add_argument('--data-layer', default='floor-L0', help='--into: the drawing layer of the floor piece (floor-L0)')
    s = sub.add_parser('room', parents=[layer, common, into], help='one room\'s floor outline, open at its doors')
    s.add_argument('sub_area', type=int, metavar='ROOM')
    s.add_argument('--open-doors', action='store_true', help='cut the outline across each door it meets')
    s.add_argument('--box', type=float, nargs=4, metavar=('U0', 'V0', 'U1', 'V1'), help='the room\'s box (default '
                   'brief.md\'s, else its boxes in features.geojson\')')
    s.add_argument('--h', type=float, nargs=2, metavar=('LO', 'HI'), help='its floor height (default brief.md\'s)')
    s.add_argument('--htol', type=float, default=0.5, help='yalm round the height that still counts (0.5)')
    s.add_argument('--pad', type=float, default=0.5, help='yalm round the box to look in (0.5)')
    s.add_argument('--tol', type=float, default=0.5, help='simplify the outline at this many yalm (0.5)')
    s.add_argument('--min-area', type=float, default=1.0, help='leave out bits under this many yalm² (1)')
    s.add_argument('--door-reach', type=float, default=1.5, help='yalm across the wall each side a door cuts (1.5)')
    s = sub.add_parser('contour', parents=[boxed, layer, common, into], help='where the ground passes a height: a shore, '
                       'a terrace')
    s.add_argument('--level', type=float, required=True, help='the height in yalm')
    s.add_argument('--below', action='store_true', help='the ground under it (default over it)')
    s.add_argument('--smooth', type=float, default=2.0, help='round off what is narrower than this many yalm (2)')
    s.add_argument('--tol', type=float, default=0.5, help='simplify at this many yalm (0.5)')
    s.add_argument('--min-area', type=float, default=20.0, help='leave out pieces under this many yalm² (20)')
    s.add_argument('--at', type=float, nargs=2, metavar=('U', 'V'), help='only the piece under this point')
    s.add_argument('--as', dest='as_', choices=['line', 'floor'], default='line', help='--into: what to write (line)')
    s = sub.add_parser('line', parents=[boxed, layer, climb], help='heights along a line as stretches and steps')
    s = sub.add_parser('profile', parents=[boxed, common], help='each trim\'s height at points along a line')
    s.add_argument('--trim', help='several, comma-separated, or all (default all)')
    s.add_argument('--n', type=int, default=20, help='steps along the line (20)')
    s = sub.add_parser('at', parents=[common], help='each trim\'s height at points')
    s.add_argument('points', type=float, nargs='+', metavar='U V')
    s.add_argument('--trim', help='several, comma-separated, or all (default all)')
    s = sub.add_parser('grid', parents=[boxed, common], help='a table of heights over a box')
    s.add_argument('--step', type=float, default=8.0, help='px between samples (8)')
    s.add_argument('--trim', help='several, comma-separated, or all (default the first)')
    s = sub.add_parser('drops', parents=[boxed, climb, common], help='where the floor drops, with no drawn line: beside '
                       'walked floor first, the tallest first')
    s.add_argument('--trim', help='several, comma-separated, or all (default the first)')
    s.add_argument('--places', action='store_true', help='with --json: where each drop runs, for mg')
    s.add_argument('--tall', type=float, default=0.0, help='list drops of this many yalm down or more (default all)')
    s.add_argument('--top', type=int, default=0, help='print only this many of each group (default all)')
    s.add_argument('--min', type=float, default=1.0, help='list drops this many yalm long or longer (1)')
    s.add_argument('--drawing', nargs='?', const='', help='only where no drawn line is near (default the drawing)')
    s.add_argument('--near', type=float, default=2.0, help='yalm: a drawn line this near covers a drop (2)')
    s = sub.add_parser('water', parents=[boxed, common, into], help='the water as polygons on whole px')
    s.add_argument('--minus-floor', action='store_true', help='take away the drawing\'s floor')
    s.add_argument('--simplify', type=float, default=1.0, help='px (1)')
    s = sub.add_parser('fit', parents=[common], help='a circle or an arc through points')
    s.add_argument('kind', choices=['arc', 'circle'])
    g = s.add_mutually_exclusive_group(required=True)
    g.add_argument('--ids', nargs='+', help='the elements whose points to fit, in order')
    g.add_argument('--points', nargs='+', help='"X,Y X,Y ..."')
    s.add_argument('-f', '--file', action='append', help='--ids: the SVGs (default the drawing and the decor)')
    ximap.short_help(p, sub, __doc__, HELP, 'measure')
    return p


COMMANDS = {'outline': outline, 'contour': contour, 'room': room, 'line': line, 'profile': profile, 'at': at,
            'grid': grid, 'drops': drops, 'water': water, 'fit': fit}


def main(argv=None):
    ximap.safe_output()                           # ° and ² on a Windows console that lacks them
    a = parser().parse_args(argv)
    if a.what == 'help':
        print(a.whole_text)
        return 0
    try:
        if a.what in ('outline', 'contour', 'line', 'drops'):
            a.trim = a.trim or (None if a.what == 'drops' else all_layers()[0])
            if a.box[2] <= a.box[0] or a.box[3] <= a.box[1]:
                if a.what != 'line':
                    raise Wrong(f'{a.what}: the box is u0 v0 u1 v1 with u1 > u0 and v1 > v0')
        if a.what in ('grid', 'water') and (a.box[2] <= a.box[0] or a.box[3] <= a.box[1]):
            raise Wrong(f'{a.what}: the box is u0 v0 u1 v1 with u1 > u0 and v1 > v0')
        if getattr(a, 'into', None) is None and getattr(a, 'area', None):
            raise Wrong('--area goes with --into')
        if getattr(a, 'json', False) or a.what in ('grid', 'profile'):      # a table, or JSON: no use in part
            COMMANDS[a.what](a)
        else:
            ximap.short_output(lambda: COMMANDS[a.what](a), f'measure-{a.what}',
                                ' '.join(['measure', *(sys.argv[1:] if argv is None else map(str, argv))]))
    except (Wrong, ximap.Wrong, ximap.Missing) as e:
        print(f'measure {a.what}: {e}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
