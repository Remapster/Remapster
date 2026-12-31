"""What compose works out from the shapes and heights of the floor besides the tone (SPEC 39): the darker edge of natural
ground, the shadow on the lower ground along the foot of a drop, and which wall lines end in the open and taper.

`compose` imports this where it uses it (this module uses compose's raster helpers)."""
import math

import numpy as np
import shapely
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.special import erfc
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import substring

from . import compose as CO
from . import svgread as SR
from .bundle import polygons

WALLS = ('rm-m-wall', 'rm-m-wall_built')     # the classes of walls: a drop is drawn as one, and both taper
GRID = 2048                                  # px: the grid of both pictures. A px here is a px of the finished map
WIDTH_GRID = 512                             # px: the grid the width of a way is measured on
ON_WALL = 1.5                                # map units: a natural wall this near the rim of the floor stands on it
STEP = 1.5                                   # px between the places along a line where its drop is read
BESIDE = (2.5, 24.0)                         # px from a line: where the heights on its two sides are read, at most
BESIDE_YALM = (0.75, 8.0)                    # and in yalm, whichever is farther: beside a line the heights are noise
READS = 3                                    # of the heights there, how many of the nearest are taken
END = 32.0                                   # px: over which the shadow fades toward the open end of a line
LONG = 64.0                                  # px: a drop shorter than this along its line has a fainter shadow
TIERS = (0.0, 0.2, 0.4, 0.55, 0.7, 0.85)      # shares of strength: at each, the drops above it are followed on their own
RUN = 12.0                                   # px: a drop shorter than this along its line is noise
SMALL = 120.0                                # square yalm: raised floor closed in by lines and smaller than this is a thing
                                             # on the floor or a stall, no drop (235's stalls: 100)
LOW = 2.5                                    # yalm: in a dungeon only if it is lower than this too (142's stones). What is higher
                                             # there is a balcony, a platform or the head of a stair (161/15, 164/3, 174/1)
TOP_WIDE = 1.5                               # yalm: a strip of height narrower than this is the top of a wall or of a door's frame, no floor (9/3, 9/1)
GUESS = 1.5                                  # yalm: a drop to a side the data has no height for counts from here on: beside it the floor
                                             # may slope a little (157/5, 184/3)
LINE_WIDE = 0.75                             # map units: a wall's line is about this wide
AHEAD = 40.0                                 # degrees: how far off a line's own direction the other side of an opening may lie


# ---- natural ground --------------------------------------------------------------------------------------------------

def ground_edge(natural, floor, walls, tokens):
    """(window, greys) on GRID of how much of `floor_edge` lies on natural ground: all of it at a natural wall on the rim
    of the floor, softly down to none over ground_edge.width_px, or way_share of the way's width there. `natural`: the
    natural ground that shows; `floor`: all floor, with the ways past the exits, so that it has no edge toward them;
    `walls`: the natural walls. None when no such wall bounds any."""
    t = tokens['ground_edge']
    near = shapely.union_all(walls).buffer(ON_WALL) if walls else Polygon()
    rim = floor.boundary.intersection(near) if not (floor.is_empty or natural.is_empty) else LineString()
    rim = [ln for ln in getattr(rim, 'geoms', [rim]) if ln.geom_type == 'LineString' and ln.length > 0]
    if not rim or not t['width_px']:
        return None
    win = CO.geom_window(natural, GRID, CO.RIM)
    line = CO.line_mask(rim, GRID)[win]
    if not line.any():
        return None
    far = np.minimum(way_width(floor, win) * t['way_share'], t['width_px'])
    d = CO.distance_to(line, t['width_px']) * t['width_px']
    x = np.clip(d / np.maximum(far, 1.0), 0, 1)
    grey = 0.5 * (1 + np.cos(np.pi * x))
    grey[~CO.grow(CO.poly_part(natural, GRID, win)[1], CO.RIM)] = 0      # hidden by the clip
    return win, np.rint(grey * 255).astype(np.uint8)


def way_width(floor, win):
    """The width of the floor at each pixel of a GRID window, in px: that of the widest circle in the floor that covers
    it. Off the floor it is that of the nearest floor."""
    k = GRID // WIDTH_GRID
    inside = CO.poly_mask(floor, WIDTH_GRID)
    d = ndimage.distance_transform_edt(np.pad(inside, 1))[1:-1, 1:-1]
    wide = np.zeros(d.shape)
    for r in range(int(d.max()), 0, -1):
        wide[(wide == 0) & CO.grow(d >= r, r)] = r
        if (wide[inside] > 0).all():
            break
    wide = CO.nearest(wide, wide > 0) if (wide > 0).any() else wide
    wide = ndimage.gaussian_filter(wide * 2.0 * k, 3)
    r, c = (np.clip((np.arange(w.start, w.stop) + 0.5) / k - 0.5, 0, WIDTH_GRID - 1) for w in win)
    return ndimage.map_coordinates(wide, np.meshgrid(r, c, indexing='ij'), order=1)


# ---- drops ---------------------------------------------------------------------------------------------------------

def surface(drawing, heights):
    """The height of the floor that shows at each GRID pixel, NaN off it, in rooms and on covered ways."""
    out = np.full((GRID, GRID), np.nan, np.float32)
    for k in drawing.levels:
        floor, h = drawing.floors.get(k), heights.h.get(k)
        if floor is None or floor.is_empty:
            continue
        win, m = CO.poly_part(floor, GRID)
        if h is None:
            out[win][m] = np.nan
            continue
        r, c = (np.minimum((np.arange(w.start, w.stop) + 0.5) * h.shape[0] / GRID, h.shape[0] - 1).astype(int) for w in win)
        out[win][m] = h[np.ix_(r, c)][m]
    for g in (drawing.rooms, CO.covered_ways(drawing)):
        if not g.is_empty:
            win, m = CO.poly_part(g, GRID)
            out[win][m] = np.nan
    return out


def wall_tops(high, known, yalm):
    """The pixels of `known` that are strips narrower than TOP_WIDE with a drop on both sides."""
    part, count = CO.pieces(high, known, CO.MIN_DROP)
    deep = ndimage.distance_transform_edt(np.pad(known & ~CO.cliffs(np.where(known, high, 0), known, CO.MIN_DROP), 1))[1:-1, 1:-1]
    wide = np.zeros(len(count))
    np.maximum.at(wide, part.ravel(), deep.ravel())
    return known & (2 * wide <= TOP_WIDE * yalm)[part]


def drawn_lines(drawing):
    return [ln for g in ('walls', 'walls-hidden', 'interiors', 'buildings') for _, lns in drawing.lines(g) for ln in lns]


def beside(pts, normals, high, blocked, floor, clear, far):
    """(The height beside each point along its normal: the median of the READS nearest known ones from `clear` to `far`
    px away, as far as the floor goes and no other line (`blocked`) lies between, NaN where there is none; the row and
    column of the first px read)."""
    off = np.arange(clear, far + 0.5, 1.0)
    at = np.floor(pts[:, None] + normals[:, None] * off[None, :, None]).astype(int)
    ok = ((at >= 0) & (at < GRID)).all(axis=2)
    c, r = np.clip(at[..., 0], 0, GRID - 1), np.clip(at[..., 1], 0, GRID - 1)
    ok &= floor[r, c] & ~blocked[r, c]
    ok = np.logical_and.accumulate(ok, axis=1)
    v = np.where(ok, high[r, c], np.nan)
    v[np.cumsum(np.isfinite(v), axis=1) > READS] = np.nan
    out = np.full(len(pts), np.nan)
    some = np.isfinite(v).any(axis=1)
    out[some] = np.nanmedian(v[some], axis=1)
    return out, r[:, 0], c[:, 0]


def drops(drawing, heights, frame, tokens):
    """Where the drawn walls stand on a drop: (points on GRID, the unit normals to the low side, the drop in yalm, how
    much of its shadow it has there: less toward an open end and along a short drop, whether a small raised floor such as a
    balcony stands there, the height of the floor on its high side), one row per place."""
    Y = frame['s'] * GRID / 512
    high = surface(drawing, heights)
    known = np.isfinite(high)
    none = np.zeros((0, 2)), np.zeros((0, 2)), np.zeros(0), np.zeros(0), np.zeros(0, bool), np.zeros(0)
    if not known.any():
        return none
    high[wall_tops(high, known, Y)] = np.nan
    known = np.isfinite(high)
    floor = CO.poly_mask(shapely.union_all(list(drawing.floors.values())), GRID)
    lines = [ln for el, lns in drawing.lines('walls') if set(CO.cls_of(el)) & set(WALLS) for ln in lns if ln.length > 0]
    blocked = CO.line_mask(lines, GRID)
    filled = CO.nearest_side(high, known, floor, blocked)          # the floor between lines the data has no height for
    stands = LOW if frame['params'].get('theme_kind') == 'dungeon' else np.inf
    part = ndimage.label(floor & ~CO.line_mask(drawn_lines(drawing), GRID))[0]
    small = np.bincount(part.ravel()) < SMALL * Y * Y
    tree = shapely.STRtree(lines)
    clear, far = (max(px, y * Y) for px, y in zip(BESIDE, BESIDE_YALM))
    least = next(h for h, share in reversed(tokens['shading']['drops']['strength']) if not share)
    got = [none]
    for ln in lines:
        whole = LineString(np.asarray(ln.coords) * GRID / 512)
        n = max(int(whole.length / STEP), 2)
        s = (np.arange(n) + 0.5) * whole.length / n
        pts = shapely.get_coordinates(shapely.line_interpolate_point(whole, s))
        a, b = (shapely.get_coordinates(shapely.line_interpolate_point(whole, np.clip(s + e, 0, whole.length)))
                for e in (-3.0, 3.0))
        way = b - a
        way /= np.maximum(np.hypot(*way.T), 1e-9)[:, None]
        normal = np.stack([-way[:, 1], way[:, 0]], axis=1)
        sides = []
        for way in (-normal, normal):
            v, r, c = beside(pts, way, high, blocked, floor, clear, far)
            sides.append((v, beside(pts, way, filled, blocked, floor, clear, far)[0], small[part[r, c]]))
        (a, a2, _), (b, b2, _) = sides
        guess = np.isnan(a) | np.isnan(b)
        a, b = np.where(np.isfinite(a), a, a2), np.where(np.isfinite(b), b, b2)
        d, top = a - b, np.fmax(a, b)                              # > 0: the low side is along `normal`
        d[guess & ((np.abs(d) < GUESS) | np.isnan(sides[0][0]) & np.isnan(sides[1][0]))] = 0         # the data has neither, or it is a guess
        raised = np.where(d > 0, sides[0][2], sides[1][2])
        thing = np.isnan(d) | raised & (np.abs(d) < stands)
        d[thing], raised = 0, raised & ~thing                      # what stands on the floor casts none
        run = max(int(RUN / STEP) | 1, 3)
        d = ndimage.median_filter(d, run, mode='nearest')
        d = ndimage.gaussian_filter1d(d, run / 2, mode='nearest')
        much = np.ones(n)
        for at, end in ((s, ln.coords[0]), (whole.length - s, ln.coords[-1])):
            if not ln.is_closed and len(tree.query(Point(end), 'dwithin', ON_WALL)) < 2:
                much *= np.clip(at / END, 0, 1)
        runs, count = ndimage.label(np.abs(d) > least)
        much *= np.minimum(np.bincount(runs, minlength=count + 1) * whole.length / n / LONG, 1)[runs]
        keep = runs > 0
        got.append((pts[keep], (normal * np.sign(d)[:, None])[keep], np.abs(d)[keep], much[keep], raised[keep], top[keep]))
    return tuple(np.concatenate(x) for x in zip(*got))


def drop_shadow(drawing, heights, frame, tokens):
    """(window, greys) on GRID of the share of drops.colour that lies on the ground: along the foot of each drop, on its
    low side only, as strong as the drop is high, never on ground as high as its top and never past another drawn line, off the floor, in a room or on a
    covered way. None when the map has no drop, or its look none (drops.looks)."""
    t = tokens['shading']['drops']
    if frame['params']['theme_kind'] not in t['looks']:
        return None
    pts, low, fall, much, raised, top = drops(drawing, heights, frame, tokens)
    high, share = zip(*t['strength'])
    share = np.interp(fall, high, share) * much
    pts, low, raised, top, fall, share = (v[share > 0] for v in (pts, low, raised, top, fall, share))
    if not len(pts):
        return None
    far = t['reach_px'] + 2.4 * t['blur_px']
    pad = int(far) + CO.RIM
    lo, hi = pts.min(axis=0).astype(int) - pad, pts.max(axis=0).astype(int) + pad + 1
    win = tuple(slice(max(int(a), 0), min(int(b), GRID)) for a, b in ((lo[1], hi[1]), (lo[0], hi[0])))
    floor = shapely.union_all(list(drawing.floors.values())).difference(drawing.rooms).difference(CO.covered_ways(drawing))
    ground = CO.poly_part(floor, GRID, win)[1]
    lines = CO.line_mask(drawn_lines(drawing), GRID, 3)[win]
    free = ground & ~lines
    of, grey = np.array([win[1].start, win[0].start]), np.zeros(free.shape)
    level = surface(drawing, heights)[win]                               # where the ground is as high as the drop's top it is none of its foot
    begin = np.full((len(pts), 2), -1)                                   # each place's first px on the low side
    # beside a balcony it is gone before the middle of the room, else several fill a small one
    near = np.where(raised, np.minimum(t['reach_px'], across(pts, low, free, of, 4 * far) * t['room_share']), t['reach_px'])
    for off in (3.5, 2.5):
        c, r = np.floor(pts + low * off - of).astype(int).T
        ok = (r >= 0) & (r < free.shape[0]) & (c >= 0) & (c < free.shape[1])
        ok[ok] = free[r[ok], c[ok]]
        begin[ok] = np.stack([r[ok], c[ok]], axis=1)
    for least in TIERS:                                                  # the strongest shadow there, not that of the nearest
        use = np.flatnonzero((begin[:, 0] >= 0) & (share > least))
        if not len(use):
            break
        use = use[np.argsort(share[use], kind='stable')]                 # two from one px: the stronger one
        whose = np.full(free.shape, -1)
        whose[begin[use, 0], begin[use, 1]] = use
        whose = reach(free, whose, far * 1.1)
        r, c = np.nonzero(whose >= 0)
        i = whose[r, c]
        away = np.stack([c, r], axis=1) + 0.5 + of - pts[i]
        d = np.hypot(*away.T)
        side = np.clip((away * low[i]).sum(axis=1) / np.maximum(d, 1e-9) / 0.4, 0, 1)      # round a line's end it fades out
        part = share[i] * side * side * (3 - 2 * side) * 0.5 * erfc((d - near[i]) / (t['blur_px'] * near[i] / t['reach_px']) / math.sqrt(2))
        up = np.clip(2 * (top[i] - level[r, c]) / np.maximum(fall[i], 1e-9), 0, 1)       # up a stair beside it, say (169/1)
        grey[r, c] = np.maximum(grey[r, c], part * np.where(np.isfinite(up), up, 1))
    if not grey.any():
        return None
    weight = ndimage.gaussian_filter(free.astype(float), 2.5)            # softens the seam between two drops, not the foot
    grey = np.where(free, ndimage.gaussian_filter(grey, 2.5) / np.maximum(weight, 1e-6), 0)
    under = lines & ground                                               # under a line: as beside it, on either side
    if under.any():
        grey = np.where(under, CO.nearest(grey, free, under), grey)
    return win, np.rint(np.clip(grey, 0, 1) * 255).astype(np.uint8)


def across(pts, low, free, of, most):
    """How many px of free ground lie before each place of a drop, straight away from it to the next line or the floor's
    edge, at most `most`."""
    off = np.arange(3.5, most, 1.0)
    at = np.floor(pts[:, None] + low[:, None] * off[None, :, None] - of).astype(int)
    c, r = at[..., 0], at[..., 1]
    ok = (r >= 0) & (r < free.shape[0]) & (c >= 0) & (c < free.shape[1])
    ok[ok] = free[r[ok], c[ok]]
    return 3.5 + np.logical_and.accumulate(ok, axis=1).sum(axis=1)


def off_roads(grey, win, roads, tokens):
    """The shadow of the drops without what falls on a road, which stays the lightest shade where it is (style guide L-05),
    between two ledges too; it fades where the road's edge does."""
    blur = tokens['road']['edge_blur_px'] / 2 * GRID / 2048
    share = CO.poly_part(roads, GRID, win)[1].astype(float)
    share = ndimage.gaussian_filter(share, blur) if blur else share
    return np.rint(grey * (1 - share)).astype(np.uint8)


def held_light(light, roads, natural, edge, tokens):
    """The light of the height tone in the open (a V.Shade), held back on natural ground in two places, where high ground came
    out as pale as what it has to stand out from: along its darker edge (`edge`, ground_edge's window and greys), so that at a
    wall it stays darker than the paper outside (style guide F-01), and beside the `roads`, softly over road.ground_px, so
    that a road stays road.apart levels of luminance lighter than the ground (L-05). The road keeps its light."""
    size, sh, pal, k = light.size, tokens['shading']['height'], tokens['palette'], light.size / 2048
    white, most = CO.luminance(CO.hex_rgb(CO.colour_of(tokens, sh['light']))), sh['light_opacity']
    lum = {n: CO.luminance(CO.hex_rgb(pal[n]['value'])) for n in ('floor_field', 'floor_edge', 'road', 'paper')}
    win = tuple(slice(w.start or 0, (w.start or 0) + n) for w, n in zip(light.window, light.share.shape))
    share = light.share.astype(np.float32)
    ground, rim = share, np.zeros_like(share)
    if edge:
        full, by = np.zeros((GRID, GRID), np.float32), GRID // size
        full[edge[0]] = edge[1] / 255
        rim = full.reshape(size, by, size, by).mean(axis=(1, 3))[win]
        at_wall = (lum['paper'] - tokens['ground_edge']['under_paper'] - lum['floor_edge']) / (white - lum['floor_edge']) / most
        ground = np.minimum(ground, 1 - (1 - np.clip(at_wall, 0, 1)) * rim)
    on_road = np.zeros_like(share)
    if not roads.is_empty:
        t = tokens['road']
        road = CO.poly_part(roads, size, win)[1]
        if road.any():
            own = lum['floor_field'] + (lum['floor_edge'] - lum['floor_field']) * rim
            its = lum['road'] + share * most * (white - lum['road'])
            least = np.clip((its - t['apart'] - own) / (white - own) / most, 0, 1)
            near = 1 - CO.distance_to(road, t['ground_px'] * k)
            near = near * near * (3 - 2 * near)
            ground = ground - near * np.maximum(ground - least, 0)
            on_road = ndimage.gaussian_filter(road.astype(np.float32), t['edge_blur_px'] / 2 * k)
    here = CO.poly_part(natural, size, win)[1]
    return light._replace(share=np.where(here, on_road * share + (1 - on_road) * ground, share).astype(np.float32))


def reach(free, whose, far):
    """Each free pixel within `far` px takes the number of the nearest start (`whose` >= 0), by the way there that stays
    on free pixels; -1 elsewhere."""
    near = free & CO.grow(whose >= 0, far)
    n = np.full(free.shape, -1)
    n[near] = np.arange(near.sum())
    rows, cols, cost = [], [], []
    for (dr, dc), w in (((0, 1), 1.0), ((1, 0), 1.0), ((1, 1), math.sqrt(2)), ((1, -1), math.sqrt(2))):
        a = n[:n.shape[0] - dr, max(-dc, 0):n.shape[1] - max(dc, 0)]
        b = n[dr:, max(dc, 0):n.shape[1] + min(dc, 0)]
        ok = (a >= 0) & (b >= 0)
        if dr and dc:                                   # not through a line's corner
            ok &= (n[:n.shape[0] - 1, max(dc, 0):n.shape[1] + min(dc, 0)] >= 0) & (n[1:, max(-dc, 0):n.shape[1] - max(dc, 0)] >= 0)
        rows.append(a[ok]), cols.append(b[ok]), cost.append(np.full(ok.sum(), w))
    graph = coo_matrix((np.concatenate(cost), (np.concatenate(rows), np.concatenate(cols))), (near.sum(),) * 2)
    first = n[near & (whose >= 0)]
    _, _, source = dijkstra(graph.tocsr(), directed=False, indices=first, min_only=True, limit=far, return_predecessors=True)
    out, flat = np.full(free.shape, -1), whose[near]
    out[near] = np.where(source >= 0, flat[np.maximum(source, 0)], -1)
    return out


# ---- line ends -------------------------------------------------------------------------------------------------------

def open_ends(walls, others, floor, frame, tokens, beside=(), wild=Polygon()):
    """{(id of a wall's element, number of its line): (its start, its end)}: whether each end of a wall is in the open and
    tapers (`taper` in the tokens): False, True, or, for a short piece of a ledge that goes on as another at its far end, how long
    both are together (102's ledges end in pieces of 9 px, which a third of was no point). `walls`: [(element, [LineString])]; `others`: every other drawn line that a wall can
    meet or that can be the other side of an opening; `beside`: lines it can only meet, such as a kerb;
    `wild`: the natural ground that shows. A built wall on it is a ruin or a ledge, on laid floor part of a building; but a
    line named a ledge is none there either: a wall that runs on along its side or stands far ahead is no opening's other side."""
    t = tokens['taper']
    k = tokens['units']['px_per_map_unit']
    join, gap = t['join_px'] / k, max(t['opening_yalm'] * frame['s'], 4 * t['join_px'] / k)
    door, near = t['door_yalm'] * frame['s'], max(t['line_yalm'] * frame['s'], 2 * join)
    ledge = lambda el: (el.get('id') or '').startswith('ledge')
    bank = lambda j: j < len(mine) and 'rm-m-water_edge' in CO.cls_of(mine[j][0])        # a canal's, beside its wall (172)
    line = lambda end: near if wild.contains(end) else gap
    mine = [(el, i, ln) for el, lns in walls for i, ln in enumerate(lns) if ln.length > 0]
    every = np.array([ln for _, _, ln in mine] + [ln for ln in others if ln.length > 0], dtype=object)
    met = np.array([*every, *(ln for ln in beside if ln.length > 0)], dtype=object)
    tree, meets, rim = shapely.STRtree(every), shapely.STRtree(met), floor.boundary
    free, built = {}, {}                          # (number of the wall, 0 at its start or 1): where it ends
    for n, (el, i, ln) in enumerate(mine):
        if not set(CO.cls_of(el)) & set(WALLS) or ln.is_closed:
            continue
        for side in (0, 1):
            pts = np.asarray(ln.coords)[::-1] if side else np.asarray(ln.coords)
            own, end = LineString(pts), Point(pts[0])
            rest = substring(own, 2 * join, own.length) if own.length > 3 * join else None
            if any(j != n and not (bank(j) and alongside(own, 0, met[j], near, join)) for j in meets.query(end, 'dwithin', join)) or (rest is not None and rest.distance(end) <= join):
                continue
            free[n, side] = end
            if 'rm-m-wall' not in CO.cls_of(el):
                built[n, side] = end
    # a short piece of wall that stands free on natural ground is a ruin's: only what is as near as a door's other side counts
    piece = {n for n, side in built if (n, 1 - side) in built and mine[n][2].length < t['piece_yalm'] * frame['s']
             and mine[n][2].distance(rim) > join and wild.contains(mine[n][2])}
    kept = set()
    for (n, side), end in built.items():
        view = ahead(mine[n][2], side, gap)
        sees = tree.query(ahead(mine[n][2], side, near if ledge(mine[n][0]) else line(end)), 'intersects')
        if end.distance(rim) <= join or any(j != n and not (ledge(mine[n][0]) and alongside(mine[n][2], side, every[j], near)) for j in sees):
            kept.add((n, side))
        for key, other in built.items():          # the other side of the opening keeps its width too
            way = end.distance(other)
            if key != (n, side) and way <= (near if piece & {n, key[0]} else gap) and (key[0] != n or mine[n][2].length > 2 * way) and (way <= door or view.intersects(other)):
                kept |= {(n, side), key}
    out = {}
    for n, side in free.keys() - kept:
        el, i, ln = mine[n]
        far = Point(ln.coords[0 if side else -1])
        on = [j for j in meets.query(far, 'dwithin', join) if j != n]
        small = max(3 * t['length_px'], t['short']['under_px']) / k          # a longer one has its whole taper anyway
        goes_on = ledge(el) and ln.length < small and len(on) == 1 and on[0] < len(mine) and mine[on[0]][0].get('class') == el.get('class') and not mine[on[0]][2].is_closed \
            and min(far.distance(Point(mine[on[0]][2].coords[e])) for e in (0, -1)) <= join
        out.setdefault((id(el), i), [False, False])[side] = ln.length + mine[on[0]][2].length if goes_on else True
    return {key: tuple(ends) for key, ends in out.items()}


def alongside(ln, side, other, gap, behind=None):
    """Whether `other` only runs past an end of a line at its side, within `gap`: most of it there lies along the line's
    direction, and none of it straight ahead, where the line may go on after an opening. With `behind` it
    must also run beside the line for at least that far: one that only begins there is the line going on, a step aside."""
    end, back = (ln.interpolate(ln.length - d if side else d) for d in (0, min(1.5, ln.length / 2)))
    part = other.intersection(end.buffer(gap))
    u = np.array([end.x - back.x, end.y - back.y])
    u /= max(np.hypot(*u), 1e-9)
    if LineString([(end.x + d * u[0], end.y + d * u[1]) for d in (2 * LINE_WIDE, max(gap, 3 * LINE_WIDE))]).distance(other) < LINE_WIDE:
        return False
    if behind is not None and (part.is_empty or ((shapely.get_coordinates(part) - (end.x, end.y)) @ u).min() > -behind):
        return False
    long = along = 0.0
    for p in shapely.get_parts(part):
        d = np.diff(np.asarray(p.coords), axis=0) if p.geom_type == 'LineString' else np.zeros((0, 2))
        far = np.hypot(*d.T)
        long += far.sum()
        along += far[np.abs(d @ u) > math.cos(math.radians(20)) * far].sum()
    return along > 0.6 * long


def ahead(ln, side, gap):
    """What lies before an end of a line (`side` 0: its start, 1: its end), within `gap` and AHEAD degrees of its
    direction: where the other side of an opening is looked for."""
    at = lambda d: ln.interpolate(ln.length - d if side else d)
    end, back = at(0), at(min(1.5, ln.length / 2))
    u = np.array([end.x - back.x, end.y - back.y])
    u /= max(np.hypot(*u), 1e-9)
    return Polygon([(end.x, end.y)] + [
        (end.x + gap * (u[0] * math.cos(a) - u[1] * math.sin(a)), end.y + gap * (u[0] * math.sin(a) + u[1] * math.cos(a)))
        for a in np.radians(np.linspace(-AHEAD, AHEAD, 9))])
