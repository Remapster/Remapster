"""The signs at many ways into one zone, their legend, and the names at vortices and Maws (SPEC 57). Our own code.

    python -m tools.mapgen signs <map or zone> ...      finds their places on each finished map and writes signs.json
    python -m tools.mapgen signs --finished [--dry]     on every finished map; --dry only says what it would write

From FROM ways of one map into the same zone on, each way has a sign at its end, a bracket in the zone's colour, in place of the name and
the arrow, and the legend, one box, says once which zone it is. As the title (title.py) this is a step of its own: a run takes it before
it composes the finished map, and compose only draws what the file says. zones/<zone>/<id>/signs.json, in px of the 2048 px map:

    {"format": "remapster-signs/1", "units": "px",
     "generated": {"signs": {"exit.zone_line:z1f8": {"zone": 68, "n": 2, "at": [1104, 806], "turn": 90, "width": 15, "number_at": [1104, 830]}},
                   "zones": {"68": {"colour": "#78aae6"}},
                   "box": {"at": [1700, 200], "size": 1, "lines": 1},
                   "names": {"teleport.swirling_vortex:24": {<an entry of labels.json>}}},
     "by_hand": {"signs": {}, "box": {}}}

- `at` is the middle of the end of the way for a sign, the middle of the box for the legend.
- `turn`: which way a player walks out there, in degrees: 0 east, 90 south.
- `by_hand` is the editors', key by key; the step never changes it. A sign that is moved takes its number along.
- `names` are what labels.json gets for them (`names`): from then on that entry counts, or that an editor removed it.
- A map with neither signs nor names has no file.
"""
import json
import math
import os
import re
from xml.sax.saxutils import escape, quoteattr

import numpy as np
import shapely
from lxml import etree
from scipy import ndimage
from shapely.geometry import LineString, Point, box

from tools import zonedata
from tools.style import arrows as red_arrows

from . import alternate
from . import mapnumbers as MN
from . import svgread as SR
from . import title as T
from .bundle import Bundle

FROM = 4                             # so many ways of one map into the same zone get signs: the one place that says it (Spalose and Akaden, 2026-12-30)
# Maps whose own landmarks at the ways are the signs, so that only a number stands over each: {zone: (what the names of these stencils begin with,
# px from their foot up to the number)}. The mounds of Batallia Downs (Akaden and Spalose, 2026-12-30); the towers of Beaucedine Glacier (Spalose, 2026-12-30)
DOORS = {105: ('burrow-door-', 32), 84: ('burrow-door-', 32), 111: ('tower-beaucedine', 52)}

FILE = 'signs.json'
FORMAT = 'remapster-signs/1'
SHAPE = 'assets/ornaments/sign.svg'
HAND = {'signs': ('at', 'turn', 'width', 'number_at', 'hidden'), 'box': ('at', 'size', 'lines', 'hidden')}
COLOURS = '#78aae6', '#c89628', '#329664', '#969632', '#7878dc'       # for a zone that exits.json has no `color` for, the first that the map has not
GROUP, BOX, CLIP = 'ornaments.gen.signs', 'ornaments.gen.legend', 'rm-legend-grid'
# px of the 2048 px map
REACH = 160                          # a zone line belongs to the way past an exit that ends no farther from it
SIDES = 28                           # so far round the end of a way its sides say how it runs
DOOR = 60                            # a door that far from a zone line is still its own
WIDE = 15, 72                        # between the arms: the least, as the file has it, and the most
NUMBER_ASIDE = 21                    # beside the arrow of a label, how far its middle stands from it
NUMBER, OUT = 30, 24                 # the size of a number, and how far its middle stands from the end of the way
LETTERS, LINE, ROW, PAD, SAMPLE, GAP = 34, 36, 42, 14, 70, 26           # the legend: its letters, from line to line, a row, the edge, the way in it, to the name
NOTCH, INNER = 14, 6                 # its cut-in corners, and how far inside the second line runs
SIZES = 1, 0.85, 0.7
CORNERS = 'top right', 'bottom right', 'bottom left', 'top left'      # where the legend looks: the first, else the one with the most room
ASIDE, BELOW = 64, 256               # px: so far from a corner it is still in it. Beside the title there is not always room, below it there is
CLEAR = 4                            # round a name at a mark
BACK = 24                            # so far from the end of its way a sign goes back towards the exit, off a line, a wall or a shore
LIGHT = 1.5                          # map units: so far round a bracket no line runs, for its light
PAST = 9                             # where a way is not faded, its sign stands so far past the zone line
FARTHEST, ALONG = 36, 12             # behind a bracket: so far from the end of the way at most, and so far along the bar from its middle
TOUCH = 2                            # squares of CELL: with so little of its margin on something a number at a bracket stays in the middle
OWN = 34                             # so near to a number no other number stands
FAR = 40                             # a name that lies farther from its mark has a leader (style guide N-10)
CELL = 4

# The teleports whose names the step places, by the marker in exits.json, and what the picture of the mark covers round its place: left, up,
# right, down, at the size that BG-Wiki's pictures have it, which is the larger one (targets.ICON_SCALE)
_MAW = 36, 84, 36, 28
MARKS = {'swirling_vortex': (24, 48, 28, 16), 'undulating_confluence': (28, 48, 28, 16), 'teleporter': (24, 24, 24, 24),
         **{f'maw_{when}_{side}': _MAW for when in ('abyssea', 'past', 'present') for side in ('left', 'right')}}


# ---- signs.json -----------------------------------------------------------------------------------------------------------

def read(bundle):
    """signs.json, or None. SystemExit names what is wrong in what an editor wrote."""
    path = os.path.join(bundle.zone, FILE)
    doc = T.read_json(path, tuple(HAND), ())
    if doc is None:
        return None
    hand, number = doc['by_hand'], lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    signs = hand.get('signs') or {}
    if not isinstance(signs, dict) or not isinstance(hand.get('box') or {}, dict):
        raise SystemExit(f'{path}: signs and box by hand are objects')
    for name, what, keys in [*((i, s, HAND['signs']) for i, s in signs.items()), ('box', hand.get('box') or {}, HAND['box'])]:
        if not isinstance(what, dict) or set(what) - set(keys):
            raise SystemExit(f'{path}: {name} by hand takes {", ".join(keys)}')
        for k in ('at', 'number_at'):
            if k in what and not (isinstance(what[k], list) and len(what[k]) == 2 and all(map(number, what[k]))):
                raise SystemExit(f'{path}: "{k}" of {name} by hand is two numbers in px, such as [1024, 80]')
        for k in ('turn', 'width', 'size'):
            if k in what and not number(what[k]):
                raise SystemExit(f'{path}: "{k}" of {name} by hand is a number')
        if not 0 < what.get('size', 1) <= 2 or not 0 < what.get('width', 1) <= 400:
            raise SystemExit(f'{path}: a size by hand is a share of the full size, such as 0.8, and a width is in px')
        if what.get('lines', 1) not in (1, 2):
            raise SystemExit(f'{path}: "lines" of the box by hand is 1 or 2')
        if not isinstance(what.get('hidden', False), bool):
            raise SystemExit(f'{path}: hidden by hand is true or false')
    return doc


def names(bundle):
    """The names at vortices and Maws as entries of labels.json, in px, for those that it does not have (compose.exit_labels)."""
    try:
        with open(os.path.join(bundle.zone, FILE), encoding='utf-8') as fh:
            return list((json.load(fh).get('generated') or {}).get('names', {}).values())
    except (FileNotFoundError, ValueError, AttributeError):       # a file with a mistake is named where it is read
        return []


# ---- which ways ------------------------------------------------------------------------------------------------------------

def _zone(bundle):
    zone, _, mid = bundle.map.partition('/')
    return int(zone), int(mid or 0)


def exits_of(bundle, repo='.'):
    """{zone: ({id of the exit: its place in the game}, colour or None)} of the zones that this map has at least FROM ways into, and
    [what is left out, a line each]. The entries of exits.json count, the zones' own list; the places are the zone lines'."""
    from .compose import zone_namer
    zone, mid = _zone(bundle)
    listed, lines, said = {}, {}, []
    for e in zonedata.placed(zone, repo):
        to = (e.get('to') or {}).get('zone')
        if e.get('map') == mid and to not in (None, zone) and re.match(r'zone(_|$)', e['marker']):
            listed.setdefault(to, []).append(e.get('color'))
    for e in zonedata.generated(zone, repo):
        to = (e.get('to') or {}).get('zone')
        if e.get('map') == mid and to not in (None, zone) and 'x' in e and e.get('ref'):
            lines.setdefault(to, {})[MN.EXIT + str(e['ref']).partition('->')[0]] = e['x'], e['y']
    out = {}
    for to in sorted({*listed, *lines}):
        n, m = len(listed.get(to, ())), len(lines.get(to, {}))
        if n >= FROM and m:
            out[to] = lines[to], next((c for c in listed[to] if c), None)
        elif m >= FROM:
            said.append(f'{m} ways into {zone_namer(repo)(to)} by the zone lines, but exits.json has {n}: no signs')
    return out, said


def coloured(zones):
    """{zone: its colour}: the one of exits.json, else the first of COLOURS that no other zone of the map has."""
    out = {z: c for z, (_, c) in zones.items() if c}
    for z in zones:
        if z not in out:
            out[z] = next((c for c in COLOURS if c not in out.values()), COLOURS[0])
    return out


# ---- the way that a sign ends ----------------------------------------------------------------------------------------------

def lengths(way, floor, near):
    """(how far each cell of a way lies from the floor, along the way, infinite off it; the window), in cells of compose.WAY_GRID."""
    from . import compose as C
    win = C.geom_window(way, C.WAY_GRID, int(C.WAY_RIM * C.WAY_GRID / 512) + 1)
    far = C.way_lengths(C.poly_part(way, C.WAY_GRID, win)[1], C.poly_part(floor.buffer(near), C.WAY_GRID, win)[1])
    return far, win


def end_of(way, floor, near, fade, back=0):
    """(x, y, turn, width between the arms), in px, of a sign at the end of a way: where compose has it fade out, `fade`, or that far `back`
    along it."""
    from . import compose as C
    far, win = lengths(way, floor, near)
    if far is None:
        return None
    ok, k = np.isfinite(far), 2048 / C.WAY_GRID
    gone = ok & (fade[1] == 0)
    if not gone.any():
        return None
    end = far[gone].min() - back / k
    if back and end < 20 / k:
        return None
    at = lambda m: (np.argwhere(m).mean(0) + 0.5 + (win[0].start, win[1].start))[::-1] * k
    last, before = ok & (far > end - 4 / k) & (far <= end + 2 / k), ok & (far > end - 24 / k) & (far <= end - 14 / k)
    if not last.any() or not before.any():
        return None
    (x, y), (u, v) = at(last), at(before)
    turn = along_sides(way, x, y, math.degrees(math.atan2(y - v, x - u)))
    across = np.argwhere(last)[:, ::-1] @ (-math.sin(math.radians(turn)), math.cos(math.radians(turn))) * k
    wide = min(max(across.max() - across.min() - 2, WIDE[0]), WIDE[1])
    # the middle of the way there: its cross-section, else that of the cells
    dx, dy = side_step(turn, wide * 1.5)
    cut = way.intersection(LineString([((x - dx) / 4, (y - dy) / 4), ((x + dx) / 4, (y + dy) / 4)]))
    pieces = [g for g in getattr(cut, 'geoms', [cut]) if g.geom_type == 'LineString' and g.length]
    if pieces:
        one = min(pieces, key=lambda g: g.distance(Point(x / 4, y / 4)))
        x, y = (v * 4 for v in one.interpolate(0.5, normalized=True).coords[0])
        wide = min(max(one.length * 4 - 2, WIDE[0]), WIDE[1])
    return x, y, turn, wide


def beyond(context, floor, at, near):
    """(x, y, turn, width between the arms), in px, of a sign just past a zone line at `at`, for a way that compose leaves as it is: too short
    to fade, or with floor of the map under it farther on. It counts from the floor at the zone line alone. None without such a way."""
    from . import compose as C
    for way in sorted((w for w in context if w.distance(at) <= 4 * near), key=lambda w: w.distance(at)):
        own = min(C.polygons(floor.intersection(way.buffer(near))), key=at.distance, default=None)
        if own is None or own.distance(at) > 4 * near:
            continue
        far, win = lengths(way, own, near)
        if far is None:
            continue
        ok, k = np.isfinite(far), 2048 / C.WAY_GRID
        here = ok & (abs(far - PAST / k) <= 2 / k)
        if not here.any():
            continue
        x, y = (np.argwhere(here).mean(0) + 0.5 + (win[0].start, win[1].start))[::-1] * k
        turn = along_sides(way, x, y, math.degrees(math.atan2(y - at.y * 4, x - at.x * 4)))
        across = np.argwhere(here)[:, ::-1] @ (-math.sin(math.radians(turn)), math.cos(math.radians(turn))) * k
        return x, y, turn, min(max(across.max() - across.min() - 2, WIDE[0]), WIDE[1])
    return None


def along_sides(way, x, y, turn):
    """The direction, near `turn`, in which the sides of a way run near its end at x, y (px): the end itself often lies askew."""
    here = Point(x / 4, y / 4).buffer(SIDES / 4)
    c = s = 0
    for ring in (r for g in getattr(way, 'geoms', [way]) for r in (g.exterior, *g.interiors)):
        for p, q in zip(ring.coords, ring.coords[1:]):
            piece = LineString([p, q]).intersection(here)
            a = math.atan2(q[1] - p[1], q[0] - p[0])
            off = (math.degrees(a) - turn + 90) % 180 - 90
            if piece.length and abs(off) <= 40:
                c, s = c + piece.length * math.cos(2 * a), s + piece.length * math.sin(2 * a)
    if not c and not s:
        return turn
    return turn + (math.degrees(math.atan2(s, c)) / 2 - turn + 90) % 180 - 90


def end_ways(signs, found, fades, floor, near, walls=()):
    """The fades of the ways (compose.ways) with those that have a sign ending there, whole up to it and with nothing behind it but
    those of the `walls` that run on there. A sign
    that an editor put beside its way leaves that as it was."""
    from . import compose as C
    out = list(fades)
    for i, (way, _) in enumerate(found):
        here = [s for s in signs if not s.get('kind') and way.distance(Point(s['at'][0] / 4, s['at'][1] / 4)) <= 2]
        if not here:
            continue
        far, win = lengths(way, floor, near)
        if far is None:
            continue
        ok, was, k = np.isfinite(far), out[i][1], C.WAY_GRID / 2048
        r, c = np.nonzero(ok)
        stop = max(far[r[n], c[n]] for s in here for n in [np.argmin(np.hypot(c + win[1].start - s['at'][0] * k, r + win[0].start - s['at'][1] * k))])
        rim = ndimage.distance_transform_edt(~ok) <= C.WAY_RIM * C.WAY_GRID / 512
        away = C.nearest(np.where(ok, far, 0), ok, rim)
        past = (rim | ok) & (away > stop + 4 * k)                       # under the bar of the bracket
        faded = rim | ok
        whole = (was == 255) & (away > far[ok].max() - 1)               # the wall of a hall behind the way
        grey = np.where(past & ~whole, 0, np.where(faded, 255, was)).astype(np.uint8)
        for ln in C.walls_past(way, walls, away, win, stop):
            grey[C.poly_part(ln.buffer(0.4), C.WAY_GRID, win)[1]] = 255
        out[i] = win, grey
    return out


# ---- the places ------------------------------------------------------------------------------------------------------------

def ink(bundle, repo='.', without=(), mirrored=False):
    """(the lines, the symbols and what is written) that a number or a name keeps clear of, in map units; floor is free. `without`: the ids
    of labels that make way. `mirrored`: a mirrored symbol has its own box too, not a circle round it."""
    from . import compose as C
    from . import draw as D
    from . import woods
    from .gone import _stencil_sizes
    at = lambda n: os.path.join(bundle.zone, n)
    sizes, anchors = _stencil_sizes(repo), SR.stencil_anchors(repo)
    out, solid = [], []
    for els in [*C.Drawing(at('drawing.svg'), repo).groups.values(), *C.read_decor(at('decor.svg'), repo).values()]:
        for e in (e for top in els for e in top.iter() if isinstance(e.tag, str)):
            tag = etree.QName(e).localname
            if tag == 'use':
                if e.get('width') and (mirrored or not e.get('transform')):
                    w, h = (float(e.get(k) or 0) for k in ('width', 'height'))
                    solid.append(shapely.Polygon([SR.use_point(e, c) for c in ((0, 0), (w, 0), (w, h), (0, h))]))
                else:
                    name = (e.get('href') or e.get(SR.XLINK) or '').removeprefix('#rm-')
                    solid.append(SR.use_point(e, anchors.get(name, (0, 0))).buffer(sizes.get(name, 40) / 8))
            elif tag in SR.SHAPES and not woods.is_wood(e):                # its trees keep clear of the signs by themselves
                out += [ln.buffer(0.4) for ln in SR.lines_of(SR.element_rings(e))]
    frame, tokens, name = bundle.frame(), C.load_tokens(repo), C.zone_namer(repo)
    path = at('labels.json')
    for o in C.label_items(C.ornaments(bundle, C.read_labels(path), repo, removed=C.removed_labels(path)) or {'generated': [], 'manual': []}):
        if o['id'] not in without and (text := D.label_box(o, frame, tokens, name)) is not None:
            solid.append(text)
            out += [*(g.buffer(0.4) for g in T._shapes(C.fragment(D.label_svg(o, frame, tokens, name)), sizes, anchors))]
    return [[shapely.make_valid(g) for g in some if not g.is_empty] for some in (out, solid)]


def lines_of_map(drawing, decor):
    """The lines that no sign may lie on, in map units: the walls, but for the sides of covered ways, and the shores."""
    from . import compose as C
    walls = [e for top in drawing.groups.get('walls', []) for e in top.iter() if isinstance(e.tag, str) and C.WAY_SIDE not in (e.get('class') or '').split()]
    water = [e for top in decor.get('water', []) for e in top.iter() if isinstance(e.tag, str)]
    return [ln.buffer(.6) for e in walls + water if etree.QName(e).localname in SR.SHAPES for ln in SR.lines_of(SR.element_rings(e))]


def covers(raster, b):
    """How many squares of a box in px are taken; one that leaves the map counts as wholly taken."""
    n = (b[2] - b[0]) * (b[3] - b[1]) / CELL ** 2
    if min(b[:2]) < T.FIELD[0] or max(b[2:]) > T.FIELD[1]:
        return n
    return int(raster[T.cells([round(v) for v in b])].sum())


def raster_of(shapes):
    from .compose import poly_mask
    return poly_mask(shapely.union_all(shapes) if shapes else box(0, 0, 0, 0), 2048 // CELL)


def fine(shapes):
    """As raster_of, but px by px: a number is small."""
    from .compose import poly_mask
    return poly_mask(shapely.union_all(shapes) if shapes else box(0, 0, 0, 0), 2048)


def under(mask, x, y, n=0):
    """How much of `fine` a number `n` with its middle at x, y (px) lies on, in squares of CELL; one that leaves the map wholly."""
    wide = 13 if n < 10 else 19
    x0, y0, x1, y1 = (round(v) for v in (x - wide, y - 14, x + wide, y + 14))
    if min(x0, y0) < T.FIELD[0] or max(x1, y1) > T.FIELD[1]:
        return (x1 - x0) * (y1 - y0) / CELL ** 2
    return mask[y0:y1, x0:x1].sum() / CELL ** 2


def side_step(turn, by, along=0):
    """The px from the end of a way: `along` it and `by` to the side."""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return along * c - by * s, along * s + by * c


def number_steps(sign):
    """Where the number of a sign may stand, [(cost, px along its way, px to the side)]. At a bracket behind its bar, the side away from the way,
    never beside an arm: in its middle, else farther out, else a little along the bar (Spalose, 2026-12-31). At the arrow of a label behind it or beside it."""
    if sign.get('kind') != 'arrow':
        return [(.6 * (a - OUT) + (b != 0) * 20 + abs(b), a, b) for a in range(OUT, FARTHEST + 1, 4) for b in range(-ALONG, ALONG + 1, 4)]
    half, out = sign['width'] / 2 + NUMBER_ASIDE, []
    for a in range(-24, 53, 4):
        for b in range(-round(half) - 16, round(half) + 17):
            behind, beside = a - OUT, abs(b) - half
            if (behind >= 0 or beside >= 0) and not (b % 4 and beside):
                out.append((min(behind * .6 + abs(b) * .5 if behind >= 0 else 99, 6 + abs(a - 4) * .5 + beside * .6 if beside >= 0 else 99), a, b))
    return out


def number_place(sign, taken, others=()):
    """The middle of a sign's number: the first of `number_steps` where it covers nothing; where there is none, where it covers least, at a
    bracket in the middle of its bar. `others`: the other signs, whose numbers it keeps away from."""
    own, best = sign['at'], None
    for cost, a, b in number_steps(sign):
        if best is not None and cost >= best[0]:
            continue
        dx, dy = side_step(sign['turn'], b, a)
        x, y = own[0] + dx, own[1] + dy
        on = under(taken, x, y, sign.get('n') or 0)
        if sign.get('kind') == 'arrow':
            cost += 8 * on
        elif on > TOUCH:
            if b:                                                       # out of the middle only for a free place
                continue
            cost += 40 + 8 * on
        for o in others:
            cost += 40 * (math.dist((x, y), o['at']) < math.hypot(dx, dy) + 4) + 40 * ('number_at' in o and math.dist((x, y), o['number_at']) < OWN)
        if best is None or cost < best[0]:
            best = cost, x, y
    return [round(best[1]), round(best[2])]


def put_numbers(doc, here, shape, bundle, repo='.'):
    """`number_at` of the signs of `doc` that have an `n` and none yet. A sign moved by hand takes its number along, so the place is looked for
    where it stands now and written as it is from the step's own place."""
    signs, hand = doc['generated']['signs'], doc['by_hand'].get('signs') or {}
    stand = Standing(doc, bundle, repo).signs
    full = fine([*here, *(shapely.affinity.scale(bracket_box(s, shape), .25, .25, origin=(0, 0)) for s in stand.values())])
    for i, s in stand.items():                                          # what has no number yet holds no place
        if 'number_at' not in signs[i] and 'number_at' not in hand.get(i, {}):
            s.pop('number_at', None)
    for i, s in signs.items():
        if 'n' not in s or 'number_at' in s:
            continue
        now = {**s, **{k: v for k, v in hand.get(i, {}).items() if k in ('at', 'turn', 'width')}}
        x, y = number_place(now, full, [o for j, o in stand.items() if j != i])
        if i in stand and 'number_at' not in hand.get(i, {}):
            stand[i]['number_at'] = [x, y]
        a, dx, dy = math.radians(s['turn'] - now['turn']), x - now['at'][0], y - now['at'][1]
        s['number_at'] = [round(s['at'][0] + dx * math.cos(a) - dy * math.sin(a)), round(s['at'][1] + dx * math.sin(a) + dy * math.cos(a))]


def numbers_on_something(signs, taken, shape):
    """The ids of the brackets whose number lies on a line, a symbol, a name, a bracket or another number, as `signs` stand on the map (Standing)."""
    mask = fine([*taken, *(shapely.affinity.scale(bracket_box(s, shape), .25, .25, origin=(0, 0)) for s in signs.values())])
    placed = {i: s for i, s in signs.items() if s.get('n') is not None and 'number_at' in s}
    ink = {i: box(x - w, y - 10, x + w, y + 10) for i, s in placed.items() for (x, y), w in [(s['number_at'], 8 if s['n'] < 10 else 14)]}
    return [i for i, b in ink.items() if not placed[i].get('kind')
            and (mask[tuple(slice(max(round(v), 0), round(w)) for v, w in ((b.bounds[1], b.bounds[3]), (b.bounds[0], b.bounds[2])))].sum() > CELL ** 2
                 or any(b.intersects(o) for j, o in ink.items() if j != i))]


def number_over(foot, over, aside, taken, n=0):
    """The middle of the number `over` px above the foot of a door, a little higher or to a side where a line runs there."""
    def cost(t):
        x, y = foot[0] + aside + t[0], foot[1] - over - t[1]
        return 4 * under(taken, x, y, n) + abs(t[0]) * .5 + t[1] * .5
    dx, up = min(((dx, up) for dx in range(-28, 29, 4) for up in range(0, 13, 4)), key=cost)
    return [foot[0] + aside + dx, foot[1] - over - up]


def bracket_box(sign, shape):
    """What a bracket, or the door in its place, covers, as a shape in px."""
    if sign.get('kind'):
        x, y = sign['at']
        return box(x - 12, y - 19, x + 12, y + 1)
    return shapely.Polygon(shape.points(sign))


def place_names(bundle, taken, solid, repo='.'):
    """{id: entry of labels.json}, the names of the zones that the vortices, the Maws and other teleports of the map lead to: beside the
    mark, small and pale, on no line, symbol or other name, and between two lines of the grid where that leaves a choice."""
    from . import compose as C
    from . import draw as D
    from . import frame as F
    zone, mid = _zone(bundle)
    frame, tokens, name = bundle.frame(), C.load_tokens(repo), C.zone_namer(repo)
    marks = [(e, [float(v) * 4 for v in F.project(frame, e['x'], e['y'])]) for e in zonedata.placed(zone, repo)
             if e['marker'] in MARKS and e.get('map') == mid and 'x' in e and (e.get('to') or {}).get('zone') not in (None, zone)]
    marks = [(e, at) for e, at in marks if all(T.GRID[0] <= v <= T.GRID[1] for v in at)]
    around = lambda e, at: (at[0] - MARKS[e['marker']][0], at[1] - MARKS[e['marker']][1], at[0] + MARKS[e['marker']][2], at[1] + MARKS[e['marker']][3])
    path = os.path.join(bundle.zone, 'labels.json')
    mine = lambda lab: str(lab.get('id')).startswith('teleport.')
    # one that the decorator wrote there under another id already says it
    said = [(D.resolve_text((lab.get('label') or {}).get('text'), name).replace('\n', ' '), place_px(lab)) for lab in C.read_labels(path) if not mine(lab)] if os.path.exists(path) else []
    solid = [*solid, *(box(*(v / 4 for v in around(e, at))) for e, at in marks)]
    shapes = [*taken, *solid]
    out = {}
    for e, at in marks:
        text = name(e['to']['zone'])
        if not text or any(t == text and p and math.dist(p, at) < 200 for t, p in said):
            continue
        i, n = f'teleport.{e["marker"]}:{e["to"]["zone"]}', 2
        while i in out:
            i, n = f'teleport.{e["marker"]}:{e["to"]["zone"]}-{n}', n + 1
        lines, align, dx, dy, gap, b = name_place(at, around(e, at), text, raster_of(solid), raster_of(shapes))
        entry = {'id': i, 'type': 'door', 'anchor': {'map': [round(v, 2) for v in at]},
                 'label': {'text': '\n'.join(lines), 'align': align, 'valign': 'middle', 'offset': [round(dx), round(dy)]},
                 'link': {'zone': e['to']['zone']}, 'note': f'exits.json: the zone that the {e["marker"].replace("_", " ")} here leads to'}
        if gap > FAR:
            entry['leader'] = {'attach': 'auto', 'points': [], 'shape': 'straight', 'start': 'dot'}
        out[i] = entry
        shapes.append(box(*(v / 4 for v in b)))
        solid.append(shapes[-1])
    return out


def place_px(lab):
    """Where a label of compose.read_labels stands, in px, or None."""
    p = MN._place(lab)
    return p and [v * 4 for v in p]


def halves(text):
    """A name in two lines, as even as it can be; None for one that has a single word."""
    words = text.split()
    ways = [(' '.join(words[:n]), ' '.join(words[n:])) for n in range(1, len(words)) if words[n] != '-']      # Abyssea - / Misareaux
    return list(min(ways, key=lambda w: max(map(len, w)))) if ways else None


def name_place(at, m, text, solid, lines):
    """(lines, align, dx, dy, px from the mark, box) of the best place for a name near the box `m` of a mark at `at`. On a symbol or another
    name only when there is no other; on no line where that is near; close to the mark, best beside it; its leader over nothing."""
    from .draw import GLYPH_EM
    best = None
    for words in ([text], halves(text)):
        if not words:
            continue
        wide, high = max(map(len, words)) * 26 * GLYPH_EM, len(words) * 26 * 1.05
        for x0 in np.arange(m[0] - wide - 150, m[2] + 151, 8):
            for y0 in np.arange(m[1] - high - 150, m[3] + 151, 8):
                aside, over = max(m[0] - x0 - wide, x0 - m[2]), max(m[1] - y0 - high, y0 - m[3])
                gap = math.hypot(max(aside, 0), max(over, 0))
                if not 6 <= gap <= 150:
                    continue
                b = x0 - CLEAR, y0 - CLEAR, x0 + wide + CLEAR, y0 + high + CLEAR
                off = abs((y0 + high / 2) - (m[1] + m[3]) / 2) if aside > 0 else abs((x0 + wide / 2) - (m[0] + m[2]) / 2) + 10
                cost = gap + off / 4 + 12 * (len(words) - 1) + 8 * (x0 + wide <= m[0]) + (60 if gap > FAR else 0)
                if best is not None and cost >= best[0]:
                    continue
                cost += 1000 * covers(solid, b) + 100 * covers(lines, b) + 30 * T.crossed(b[1], b[3])
                if gap > FAR and (best is None or cost < best[0]):
                    # the leader, from the near edge of the name to the mark
                    end = min(max(at[0], b[0]), b[2]), min(max(at[1], b[1]), b[3])
                    cost += 40 * sum(int(solid[min(int(v) // CELL, len(solid) - 1), min(int(u) // CELL, len(solid) - 1)])
                                     for t in np.linspace(0, 1, 24) for u, v in [(end[0] + (at[0] - end[0]) * t, end[1] + (at[1] - end[1]) * t)]
                                     if not (m[0] <= u <= m[2] and m[1] <= v <= m[3]))
                if best is None or cost < best[0]:
                    align = 'left' if x0 >= m[2] else 'right' if x0 + wide <= m[0] else 'center'
                    x = {'left': x0, 'right': x0 + wide}.get(align, x0 + wide / 2)
                    best = cost, words, align, x - at[0], y0 + high / 2 - at[1], gap, b
    return best[1:]


# ---- the legend ------------------------------------------------------------------------------------------------------------

class Sign:
    """assets/ornaments/sign.svg, read once."""

    def __init__(self, repo='.'):
        _, part = T.parts(repo, SHAPE, ('bracket', 'floor', 'sides'))
        self.ring = [tuple(p) for p in SR.element_rings(part['bracket'])[0][0]]
        self.ring = self.ring[:-1] if self.ring[0] == self.ring[-1] else self.ring
        self.floor, self.sides = part['floor'].get('d'), part['sides'].get('d')

    def outline(self, width):
        """The bracket round a way this wide, in its own px."""
        by = (width - WIDE[0]) / 2
        return [(x, y + math.copysign(by, y)) for x, y in self.ring]

    def points(self, sign):
        """The same on the map, in px."""
        c, s = math.cos(math.radians(sign['turn'])), math.sin(math.radians(sign['turn']))
        return [(sign['at'][0] + x * c - y * s, sign['at'][1] + x * s + y * c) for x, y in self.outline(sign['width'])]

    def svg(self, colour, tokens, width=WIDE[0], turn=0, at=(0, 0), glow=True):
        """The bracket with its light as a group in map units, with `at` in px."""
        k, pal = 1 / tokens['units']['px_per_map_unit'], tokens['palette']
        d = 'M' + ' L'.join(f'{x:g},{y:g}' for x, y in self.outline(width)) + ' Z'
        light = ''
        if glow:
            look = tokens['red_arrow']['glow']
            light = (f'<g class="rm-glow rm-c-{look["colour"]}" fill="none" stroke-linecap="round" stroke-linejoin="round" style="mix-blend-mode:screen">'
                     + ''.join(f'<path stroke-width="{w:.4g}" stroke-opacity="{o:.3g}" d="{d}"/>' for w, o in red_arrows.rings({**look, 'width_px': look['width_px'] + 1})) + '</g>')
        return (f'<g transform="translate({at[0] * k:.6g} {at[1] * k:.6g}) rotate({turn:g}) scale({k:g})">{light}'
                f'<path fill="{colour}" stroke="{pal["ink"]["value"]}" stroke-width="2" stroke-linejoin="round" d="{d}"/></g>')


def text_wide(text, size):
    """How wide upright letters are, in px."""
    from .agent import svgq as Q
    return sum(Q.UPRIGHT.get(c, 1000) for c in text) / 1000 * size


class Legend:
    """The box: a row for each zone, [(name, colour)], each name on one line or on two."""

    def __init__(self, rows, shape, size=1, lines=1, door=None):
        self.shape, self.size, self.lines, self.door = shape, size, lines, door
        self.rows = [((halves(n) if lines == 2 else None) or [n], c) for n, c in rows]
        self.letters = max(text_wide(t, LETTERS) for ts, _ in self.rows for t in ts)
        self.highs = [ROW + LINE * (len(ts) - 1) for ts, _ in self.rows]
        self.wide, self.high = 2 * PAD + SAMPLE + GAP + self.letters + 10, 2 * PAD + sum(self.highs)

    def box_at(self, at):
        w, h = self.wide * self.size / 2, self.high * self.size / 2
        return [round(at[0] - w), round(at[1] - h), round(at[0] + w), round(at[1] + h)]

    def drawn(self, at, tokens):
        """The box as one group in map units. Its names are texts with nothing turned or moved round them: the addon takes them out as
        labels (addon.labels)."""
        pal, k = {n: c['value'] for n, c in tokens['palette'].items()}, self.size / tokens['units']['px_per_map_unit']
        x, y = (v / tokens['units']['px_per_map_unit'] - half * k for v, half in zip(at, (self.wide / 2, self.high / 2)))
        c, w, h = NOTCH, self.wide, self.high

        def edge(o):
            return (f'M{c + o:g},{o:g} H{w - c - o:g} A{c},{c} 0 0 0 {w - o:g},{c + o:g} V{h - c - o:g} A{c},{c} 0 0 0 {w - c - o:g},{h - o:g} '
                    f'H{c + o:g} A{c},{c} 0 0 0 {o:g},{h - c - o:g} V{c + o:g} A{c},{c} 0 0 0 {c + o:g},{o:g} Z')
        frame = (f'<path fill="{pal["road"]}" stroke="{pal["label"]}" stroke-width="2.5" d="{edge(0)}"/>'
                 f'<path fill="none" stroke="{pal["label"]}" stroke-width="1" stroke-opacity="0.55" d="{edge(INNER)}"/>')
        texts, top = '', PAD
        for n, ((lines, colour), high) in enumerate(zip(self.rows, self.highs), 1):
            mid = top + high / 2
            frame += (f'<use href="#rm-{self.door}" x="{PAD + SAMPLE - 38:g}" y="{mid - 18:g}" width="43.2" height="36"/>' if self.door else
                      f'<g transform="translate({PAD + SAMPLE:g} {mid:g})"><path fill="{pal["floor_field"]}" d="{self.shape.floor}"/>'
                      f'<path fill="none" stroke="{pal["ink"]}" stroke-width="3" stroke-linecap="round" d="{self.shape.sides}"/>'
                      + re.sub(r'^<g transform="[^"]*">|</g>$', '', self.shape.svg(colour, tokens, glow=False)) + '</g>')
            left, first = x + (PAD + SAMPLE + GAP) * k, mid - LINE * (len(lines) - 1) / 2 + LETTERS * 0.31
            spans = ''.join(f'<tspan x="{left:.2f}" y="{y + (first + i * LINE) * k:.2f}">{escape(t)}</tspan>' for i, t in enumerate(lines))
            texts += f'<text id="legend.{n}" class="rm-mt-exit" text-anchor="start" style="font-size:{LETTERS * k:.4g}px">{spans}</text>'
            top += high
        return f'<g id="{BOX}"><g transform="matrix({k:g} 0 0 {k:g} {x:.6g} {y:.6g})">{frame}</g>{texts}</g>'


def place_legend(boxes, mask, end=(T.FIELD[1], T.FIELD[1])):
    """{at, size, lines} of the first size of `boxes` ({(size, lines): Legend}) that is free somewhere; {'why'} when none is. It stands top right
    where there is room (Spalose, 2026-12-30), else in the corner with the most room, else as near a corner as it can be. `end`: the px
    where the field ends at the right and at the bottom."""
    total = np.pad(mask.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    lo, (east, south) = T.FIELD[0] // T.CELL, (min(v, T.FIELD[1]) // T.CELL for v in end)
    for size in dict.fromkeys(s for s, _ in boxes):
        found = {}                              # {corner: (how far from it, lines, left, top, wide, high)}, in squares, the nearest
        for lines, b in ((n, b) for (s, n), b in boxes.items() if s == size):
            x0, y0, x1, y1 = b.box_at((0, 0))
            w, h = -(-(x1 - x0) // T.CELL) + 1, -(-(y1 - y0) // T.CELL) + 1
            held = total[h:, w:] - total[:-h, w:] - total[h:, :-w] + total[:-h, :-w]
            r, c = np.nonzero(held[lo:south - h + 1, lo:east - w + 1] == 0)
            for corner in CORNERS if len(r) else ():
                side, down = c if 'left' in corner else east - w - lo - c, r if 'top' in corner else south - h - lo - r
                n = np.argmin(side + down)
                near = side[n] * T.CELL <= ASIDE and down[n] * T.CELL <= BELOW
                found[corner] = min(found.get(corner, (True, np.inf)), (not near, side[n] + down[n], lines, c[n] + lo, r[n] + lo, w, h))
        if not found:
            continue
        near = [k for k in CORNERS if not found[k][0]]
        if near:
            best = near[0] if near[0] == CORNERS[0] else max(near, key=lambda k: room(mask, *found[k][3:]))
        else:
            best = min(CORNERS, key=lambda k: found[k][1])
        *_, lines, x, y, w, h = found[best]
        return {'at': [round((x + w / 2) * T.CELL), round((y + h / 2) * T.CELL)], 'size': size, 'lines': lines}
    return {'why': f'no place is free for it, at {SIZES[-1]:.0%} neither'}


def room(mask, x, y, w, h):
    """How many squares a box can grow on all sides, the edges of the field aside, before it meets something."""
    lo, hi = T.FIELD[0] // T.CELL, T.FIELD[1] // T.CELL
    return next(n for n in range(hi) if n == hi - 1 or mask[max(y - n - 1, lo):min(y + h + n + 1, hi), max(x - n - 1, lo):min(x + w + n + 1, hi)].any())


def move_box(root, bundle, end, also=(), repo='.'):
    """Moves the box in a map.svg (`root`) when it reaches past the right one of the px `end` (right, bottom), to where place_legend finds room
    for it as it is before both: for a target whose window covers what is past them. `also`: more boxes to keep off, in map units. Returns what is wrong, None when nothing is."""
    stand = standing(bundle, repo)
    el = next((e for e in root.iter() if e.get('id') == BOX), None)
    if el is None or not stand or not stand.box:
        return None
    legend, at = stand.box
    if legend.box_at(at)[2] <= end[0]:
        return None
    alternate.ready(bundle)
    clip = next(e for e in root.iter() if e.get('id') == CLIP)[0]
    if clip.get('d') != hole(legend.box_at(at)):
        return f'the box of the exits stays where it is: map.svg is older than {FILE}'
    mask = T.taken(shapely.union_all([T.obstacles(bundle, repo), *ornaments_of(bundle, repo), *(box(*b) for b in also)]))
    to = place_legend({(legend.size, legend.lines): legend}, mask, end).get('at')
    if not to:
        return f'the box of the exits stays at {at}: there is no room for it that ends before {end}'
    dx, dy = ((b - a) / 4 for a, b in zip(at, to))
    inner = etree.Element(f'{T.SVG}g', transform=f'translate({dx:g} {dy:g})')        # inside: a clip on the box itself stays where it is
    inner.extend(list(el))
    el.append(inner)
    clip.set('d', hole(legend.box_at(to)))
    return None


def hole(b):
    """The clip of the lines of the grid: all of the map but a box in px."""
    x0, y0, x1, y1 = (v / 4 for v in b)
    return f'M0,0H512V512H0Z M{x0:g},{y0:g}H{x1:g}V{y1:g}H{x0:g}Z'


# ---- the step --------------------------------------------------------------------------------------------------------------

def work_out(bundle, repo='.', hand=None, legend=True):
    """(what signs.json gets, a line that says it), by the drawing, the exits and what stands on the map. `hand`: in place of the by_hand
    of the file. Without `legend` its box stays as it was: the title and the compass come first."""
    from . import compose as C
    was = read(bundle) or {}
    hand = was.get('by_hand', {}) if hand is None else hand
    zones, told = exits_of(bundle, repo)
    doc = {'format': FORMAT, 'units': 'px', 'generated': {}, 'by_hand': hand}
    got, covered = doc['generated'], []
    doors = doors_of(bundle, repo)
    if zones and doors is not None and not doors:
        told.append(f'{sum(len(lines) for lines, _ in zones.values())} ways into {", ".join(map(C.zone_namer(repo), zones))}, but the doors that are their signs are not in the drawing yet')
        zones = {}
    ids = {i for lines, _ in zones.values() for i in lines}
    here, solid = ink(bundle, repo, without={*ids, *(n['id'] for n in names(bundle))}, mirrored=bool(zones) and doors is None)      # doors: as Spalose approved them
    here += solid
    shape = Sign(repo)
    if zones:
        numbers = {i: n for lines, _, n, _ in MN.of_map(bundle.map, repo) for i in (MN.EXIT + ln for ln in lines)}
        got['signs'], doubts = place_signs(bundle, zones, solid, shape, repo, hand.get('signs') or {}) if doors is None else number_doors(bundle, zones, doors, repo, here, numbers)
        told += doubts
        got['zones'] = {str(z): {'colour': c} for z, c in coloured(zones).items()} if doors is None else {str(z): {} for z in zones}
        brackets = [shapely.affinity.scale(bracket_box(s, shape), .25, .25, origin=(0, 0)) for s in got['signs'].values()]
        for i, s in got['signs'].items():
            if i in numbers:
                s['n'] = numbers[i]
        put_numbers(doc, here, shape, bundle, repo)
        stand = Standing(doc, bundle, repo).signs
        told += [f'{i.removeprefix(MN.EXIT)}: its number still covers something, at {[round(v) for v in stand[i]["number_at"]]}' for i in numbers_on_something(stand, here, shape)]
        solid += [*brackets, *(Point(s['number_at'][0] / 4, s['number_at'][1] / 4).buffer(4) for s in got['signs'].values() if 'number_at' in s)]
    others = ornaments_of(bundle, repo)
    if called := place_names(bundle, here, [*solid, *others], repo):
        got['names'] = called
    if zones and legend:
        box_hand = hand.get('box') or {}
        sizes, lines = (box_hand['size'],) if box_hand.get('size') else SIZES, (box_hand['lines'],) if box_hand.get('lines') else (1, 2)
        rows = rows_of(got, repo, {i for i, s in (hand.get('signs') or {}).items() if s.get('hidden')})
        if rows:
            boxes = {(s, n): Legend(rows, shape, s, n, seen_door(doors)) for s in sizes for n in lines}
            mask = T.taken(shapely.union_all([T.obstacles(bundle, repo, signs=doc), *others]))
            got['box'] = place_legend(boxes, mask)                      # the step's own place, also when one by hand counts before it
            stands = {**got['box'], **box_hand}
            if box_hand.get('at') and not T.free(mask, Legend(rows, shape, stands.get('size') or 1, stands.get('lines') or 1, seen_door(doors)).box_at(stands['at'])):
                covered.append('the legend covers something there')
    elif zones and 'box' in was.get('generated', {}):
        got['box'] = was['generated']['box']
    stands = {**got.get('box', {}), **(hand.get('box') or {})}
    line = '; '.join([*([f'{len(got["signs"])} at the ways into {", ".join(map(C.zone_namer(repo), zones))}'] if zones else []),
                      *([f'legend at {stands["at"]}' if 'at' in stands else f'no legend: {got["box"]["why"]}'] if 'box' in got else []),
                      *([f'names at {", ".join(got["names"])}'] if 'names' in got else []), *covered, *told])
    return doc, 'signs: ' + (line or 'none')


def ornaments_of(bundle, repo='.'):
    """The title and the compass of a map, as boxes in map units."""
    from . import compass
    title = T.standing(bundle, repo)
    return [box(*(v / 4 for v in b)) for b in (title and title[0].box_at(*title[1:]), compass_box(compass, bundle, repo)) if b]


def compass_box(compass, bundle, repo):
    doc = compass.read(bundle)
    if not doc or doc['by_hand'].get('hidden'):
        return None
    said = {**doc.get('generated', {}), **doc['by_hand']}
    rose = compass.Compass(repo)
    at = doc['by_hand'].get('at') or rose.spots(said.get('size') or 1).get(doc['by_hand'].get('place')) or said.get('at')
    return rose.box_at(at, said.get('size') or 1) if at else None


def rows_of(got, repo='.', hidden=()):
    """[(name, colour)] of the legend: the zones with a sign on the map."""
    from .compose import zone_namer
    name = zone_namer(repo)
    return [(name(int(z)), said.get('colour')) for z, said in got.get('zones', {}).items() if any(s['zone'] == int(z) and i not in hidden for i, s in got['signs'].items())]


def doors_of(bundle, repo='.'):
    """[(stencil, x, y)] of the doors in decor.svg, px of their feet, on a map whose doors are the signs (DOORS); None on all others."""
    from . import compose as C
    if _zone(bundle)[0] not in DOORS:
        return None
    stencil, _ = DOORS[_zone(bundle)[0]]
    anchors, out = SR.stencil_anchors(repo), []
    for els in C.read_decor(os.path.join(bundle.zone, 'decor.svg'), repo).values():
        for e in (e for top in els for e in top.iter(f'{T.SVG}use')):
            name = (e.get('href') or e.get(SR.XLINK) or '').removeprefix('#rm-')
            if name.startswith(stencil):
                p = SR.use_point(e, anchors.get(name, (0, 0)))
                out.append((name, p.x * 4, p.y * 4))
    return out


def seen_door(doors):
    """The stencil that stands for the doors in the legend: one that opens to the front where the map has one."""
    return min((name for name, _, _ in doors or ()), key=lambda n: 'north' in n, default=None)


def number_doors(bundle, zones, doors, repo='.', taken=(), numbers={}):
    """As place_signs, on a map whose doors are the signs: {id: {kind, at, turn, number_at}}. The door nearest to a zone line is its own, `kind`
    door, with the number over it, off what is `taken`. A zone line with no door near keeps the arrow of its label, `kind` arrow."""
    from . import frame as F
    frame, out, over = bundle.frame(), {}, DOORS[_zone(bundle)[0]][1]
    lines = {i: [float(v) * 4 for v in F.project(frame, *at)] for some, _ in zones.values() for i, at in some.items()}
    held = set()
    for d, i, n in sorted((math.dist(at, door[1:]), i, n) for i, at in lines.items() for n, door in enumerate(doors)):
        if d <= DOOR and i not in out and n not in held:
            held.add(n)
            name, x, y = doors[n]
            beside = fine([g for g in taken if g.distance(Point(x / 4, y / 4)) > 1])          # but the door itself and its mound
            out[i] = {'kind': 'door', 'at': [round(x), round(y)],
                      'number_at': number_over((round(x), round(y)), over, 2 * name.endswith('east') - 2 * name.endswith('west'), beside, numbers.get(i, 0))}
    for i, at in lines.items():
        out.setdefault(i, {'kind': 'arrow', 'at': [round(v) for v in at], 'turn': -90, 'width': WIDE[0]})
    return {i: {'zone': z, **out[i]} for z, (some, _) in zones.items() for i in some}, []


def place_signs(bundle, zones, taken, shape, repo='.', hand={}):
    """({id: {at, turn, width}}, [what somebody should look at]): each zone line's sign at the end of the way past that exit, or a little
    before it where a line, a wall or a shore runs there. One without a way of its own stands where the exit's label has its place and arrow, else at the zone line itself. `hand`: the
    signs by hand; none lies on a number put there."""
    from . import compose as C
    from . import frame as F
    frame, tokens = bundle.frame(), C.load_tokens(repo)
    drawing = C.Drawing(os.path.join(bundle.zone, 'drawing.svg'), repo)
    floor = shapely.union_all(list(drawing.floors.values())) if drawing.floors else box(0, 0, 0, 0)
    walls = C.walls_index(drawing, frame['s'])
    flat = [ln for k in drawing.levels for ln in walls.get(k, [])]
    near = C.way_near(frame)
    found, _, fades = C.ways(drawing, floor, flat, frame, tokens)
    ends = [end_of(way, floor, near, fade) for (way, _), fade in zip(found, fades)]
    path = os.path.join(bundle.zone, 'labels.json')
    labels = {lab['id']: lab for lab in C.read_labels(path)} if os.path.exists(path) else {}
    lines = {i: [float(v) for v in F.project(frame, *at)] for some, _ in zones.values() for i, at in some.items()}
    spots = {i: [Point(at), *([Point(labels[i]['anchor']['map'])] if 'map' in (labels.get(i, {}).get('anchor') or {}) else [])] for i, at in lines.items()}
    pairs = sorted((sum(way.distance(p) for p in ps) / len(ps), i, n) for i, ps in spots.items() for n, (way, _) in enumerate(found) if ends[n])
    out, held, doubts = {}, set(), []
    lying = lines_of_map(drawing, C.read_decor(os.path.join(bundle.zone, 'decor.svg'), repo))
    numbers = [box((x - 8) / 4, (y - 10) / 4, (x + 8) / 4, (y + 10) / 4) for x, y in (s['number_at'] for s in hand.values() if 'number_at' in s)]

    def put(i, *end):
        x, y, turn, width = end
        out[i] = {'at': [round(x), round(y)], 'turn': (round(turn) + 179) % 360 - 179, 'width': round(width)}
        return out[i]

    def off_lines(i, n):
        """The sign at the end of way `n`, or the best place a little before it where a line runs there: near the end, and turned as there."""
        way, best = found[n][0], None
        clear = [g.difference(way.buffer(1)) for g in lying if g.distance(way) < 16]            # not the sides of the way itself
        ground = shapely.union_all([way, *(g for g in C.polygons(floor) if g.distance(way) <= near)])
        for back in range(0, BACK + 1, 2):
            if (end := end_of(way, floor, near, fades[n], back)) is None:            # the way is that short: straight on, over the floor it goes on from
                x, y, *rest = end = last
                dx, dy = side_step(rest[0], 0, -2)
                end = x + dx, y + dy, *rest
                if not ground.covers(Point(end[0] / 4, end[1] / 4)):
                    break
            last = end
            bare = shapely.affinity.scale(bracket_box(put(i, *end), shape), .25, .25, origin=(0, 0))
            shown = bare.buffer(LIGHT)
            cost = sum(g.intersection(shown).area for g in clear) + sum(g.intersection(bare).area for g in numbers) + back / 40 + abs((end[2] - ends[n][2] + 180) % 360 - 180) / 20
            if best is None or cost < best[0]:
                best = cost, end
        put(i, *best[1])

    for d, i, n in pairs:
        if d * 4 <= REACH and i not in out and n not in held:
            held.add(n)
            off_lines(i, n)
    context = C.polygons(shapely.union_all([SR.area_of([r for r in SR.element_rings(e) if r[1]], True) for top in drawing.groups.get('context', [])
                                            for e in top.iter() if isinstance(e.tag, str) and etree.QName(e).localname in SR.SHAPES]))
    context = [w for w in context if not any(w.equals(found[n][0]) for n in held)]          # what no sign ends yet
    for i, at in lines.items():
        if i not in out and (end := beyond(context, floor, Point(at), near)):
            put(i, *end)
        if i in out:
            continue
        lab = labels.get(i, {})
        if 'angle' in (lab.get('arrow') or {}) and 'map' in (lab.get('anchor') or {}):
            turn = lab['arrow']['angle']
            if math.dist(at, lab['anchor']['map']) * 4 <= FAR:             # else the label was moved away from it
                at = lab['anchor']['map']
        else:
            p = floor.boundary.interpolate(floor.boundary.project(Point(at))) if not floor.is_empty else Point(at)
            turn = math.degrees(math.atan2(at[1] - p.y, at[0] - p.x)) if p.distance(Point(at)) > .1 else 0
        out[i] = {'at': [round(v * 4) for v in at], 'turn': round(turn), 'width': WIDE[0]}
        doubts.append(f'{i.removeprefix(MN.EXIT)} has no way of its own in the drawing: look at its sign at {out[i]["at"]}')
    tree = shapely.STRtree(taken)
    for i, s in out.items():
        g = shapely.affinity.scale(bracket_box(s, shape), .25, .25, origin=(0, 0))
        if any(taken[n].intersection(g).area > .5 for n in tree.query(g)):
            doubts.append(f'{i.removeprefix(MN.EXIT)}: a symbol or a name stands where its sign is, at {s["at"]}')
    return {i: {'zone': z, **out[i]} for z, (some, _) in zones.items() for i in some}, doubts


def build(bundle, repo='.', dry=False, legend=True):
    """signs.json of a map with a drawing. Returns the line that says what it did, None for a map without a drawing or without either."""
    alternate.ready(bundle)
    if not os.path.exists(os.path.join(bundle.zone, 'drawing.svg')):
        return None
    if not os.path.exists(os.path.join(bundle.zone, FILE)) and not wanted(bundle, repo):
        return None
    doc, line = work_out(bundle, repo, legend=legend)
    if not dry and (doc['generated'] or doc['by_hand'] or os.path.exists(os.path.join(bundle.zone, FILE))):
        bundle.write_json(doc, FILE)
    return line


def wanted(bundle, repo='.'):
    """Whether a map has anything for this step."""
    zone, mid = _zone(bundle)
    zones, told = exits_of(bundle, repo)
    return bool(zones or told or any(e['marker'] in MARKS and e.get('map') == mid and (e.get('to') or {}).get('zone') not in (None, zone) for e in zonedata.placed(zone, repo)))


# ---- what compose draws ----------------------------------------------------------------------------------------------------

class Standing:
    """The signs of a map by signs.json, by_hand over generated. `signs`: {id: {at, turn, width, n, number_at, zone, colour}}; `instead`: the ids
    of the exits whose names and arrows they replace; `problems`: what the file has that the map has not."""

    def __init__(self, doc, bundle, repo='.'):
        self.repo, got, hand = repo, doc.get('generated') or {}, doc.get('by_hand') or {}
        mine, self.signs, self.problems = hand.get('signs') or {}, {}, []
        numbers = {MN.EXIT + ln: n for lines, _, n, _ in (MN.of_map(bundle.map, repo) if got.get('signs') else ()) for ln in lines}
        self.instead = set(got.get('signs') or {})
        self.arrows = {i for i, s in (got.get('signs') or {}).items() if s.get('kind') == 'arrow'}
        for i, base in (got.get('signs') or {}).items():
            own = mine.get(i, {})
            s = {**base, **own, 'colour': got['zones'][str(base['zone'])].get('colour'), 'n': numbers.get(i)}        # the number of today, as in the title
            s['width'], s['turn'] = max(s.get('width', 0), WIDE[0]), s.get('turn', 0)
            if s['n'] is not None and 'number_at' not in own:
                was = base.get('turn', 0)
                dx, dy = (a - b for a, b in zip(base['number_at'], base['at'])) if base.get('number_at') else side_step(was, 0, OUT)
                a = math.radians(s['turn'] - was)            # it goes with its sign
                s['number_at'] = [s['at'][0] + dx * math.cos(a) - dy * math.sin(a), s['at'][1] + dx * math.sin(a) + dy * math.cos(a)]
            if not s.get('hidden'):
                self.signs[i] = s
        self.problems += [f'{i} has a place by hand, but the map has no sign for it' for i in mine if i not in self.instead]
        self.shape = Sign(repo)
        said = {**(got.get('box') or {}), **(hand.get('box') or {})}
        rows = rows_of(got, repo, self.instead - set(self.signs)) if self.signs else []
        door = seen_door(doors_of(bundle, repo)) if rows else None
        self.box = (Legend(rows, self.shape, said.get('size') or 1, said.get('lines') or 1, door), said['at']) if rows and 'at' in said and not said.get('hidden') else None

    def frames(self):
        """{id: [x0, y0, x1, y1]} in px of each sign, its number (`<id>.number`) and the legend (`box`)."""
        out = {}
        for i, s in self.signs.items():
            out[i] = [round(v, 1) for v in bracket_box(s, self.shape).bounds]
            if s.get('n') is not None and 'number_at' in s:
                x, y = s['number_at']
                out[f'{i}.number'] = [round(x - 10), round(y - 13), round(x + 10), round(y + 13)]
        if self.box:
            out['box'] = self.box[0].box_at(self.box[1])
        return out

    def sign_svg(self, i, tokens):
        s = self.signs[i]
        if s.get('kind'):
            return ''                                                   # the door in the decor, or the arrow of its label
        return re.sub('^<g ', f'<g id={quoteattr("sign." + i)} ', self.shape.svg(s['colour'], tokens, s['width'], s['turn'], s['at']))

    def number_svg(self, i):
        """The number at a sign, a text as the labels are; '' without one."""
        s = self.signs[i]
        if s.get('n') is None or 'number_at' not in s:
            return ''
        x, y = s['number_at']
        return (f'<text id={quoteattr(f"sign.{i}.number")} class="rm-mt-exit" text-anchor="middle" style="font-size:{NUMBER / 4:g}px;font-style:italic;fill-opacity:0.95">'
                f'<tspan x="{x / 4:.2f}" y="{(y + 9) / 4:.2f}">{s["n"]}</tspan></text>')

    def glows(self, tokens):
        """{id: glow} of the numbers (glow.py): that of the red arrows, as round the bracket."""
        look = {k: tokens['red_arrow']['glow'][k] for k in ('width_px', 'softness', 'strength')}
        return {f'sign.{i}.number': look for i in self.signs}

    def arrow_svg(self, items, frame, tokens, name):
        """The arrows of the labels whose names go and whose arrows stay."""
        from . import draw as D
        drawn = (D.label_svg(o, frame, tokens, name) for o in items if o['id'] in self.arrows & set(self.signs))
        return ''.join(m[0] for svg in drawn if (m := re.search(r'<g id="[^"]*\.arrow">.*?</g>', svg)))

    def take_marks(self, decor):
        """Takes the leaders and arrows that the decorator drew by hand for the names that go out of the decor: `leader.<zone line>`,
        `arrow.<zone line>`, `exit-arrow.<zone line>`."""
        lines = '|'.join(re.escape(i.removeprefix(MN.EXIT)) for i in self.instead - self.arrows)
        for name, els in decor.items():
            for top in list(els):
                for e in [e for e in top.iter() if isinstance(e.tag, str) and lines and re.fullmatch(rf'(leader|arrow|exit-arrow)[.-]({lines})(\..*)?', e.get('id') or '')]:
                    els.remove(e) if e is top else e.getparent().remove(e)

    def lay(self, root, tokens, fragment):
        """Puts the signs into the layer of ornaments, and the legend over the lines of the grid, which end at it by a clip: whoever takes the
        legend out takes that off too (targets.leave_out)."""
        gen = next(e for e in root.iter() if e.get('id') == 'ornaments.gen')
        if self.signs:
            gen.extend(fragment(f'<g id="{GROUP}">' + ''.join(self.sign_svg(i, tokens) for i in self.signs) + '</g>'))
        if self.box:
            legend, at = self.box
            gen.extend(fragment(legend.drawn(at, tokens)))
            root.find(f'{T.SVG}defs').extend(fragment(f'<clipPath id="{CLIP}"><path clip-rule="evenodd" d="{hole(legend.box_at(at))}"/></clipPath>'))
            next(e for e in root.iter() if e.get('id') == 'grid.lines').set('clip-path', f'url(#{CLIP})')


def standing(bundle, repo='.', doc=None):
    """The Standing of a map; None without a file or without signs. compose reads the file and looks for no place itself."""
    doc = doc or read(bundle)
    if not doc or not (doc.get('generated') or {}).get('signs') and not (doc.get('by_hand') or {}).get('signs'):
        return None
    return Standing(doc, bundle, repo)


def for_compose(bundle, repo, decor):
    """(the Standing of a map or None, what is wrong with it): a map is finished without its signs too. The marks that the decorator drew for the
    names in their place leave the `decor`."""
    try:
        got = standing(bundle, repo)
    except (SystemExit, Exception) as e:
        return None, [f'{e if isinstance(e, SystemExit) else f"{type(e).__name__}: {e}"}']
    if got:
        got.take_marks(decor)
    return got, got.problems if got else []


def replaced(bundle, repo='.'):
    """The ids of the labels in labels.json that compose does not draw, since a sign stands there."""
    got = standing(bundle, repo)
    return got.instead if got else set()


def drawn(bundle, tokens, repo='.', doc=None):
    """What an editor needs without composing: {id: {'svg', 'number', 'box', 'number_box', 'at', 'turn'}} of the signs, `box` for the legend with
    {'svg', 'box', 'at', 'size', 'lines'}. SVG in map units, all else in px. `doc`: in place of the file, such as a change not saved yet."""
    got = standing(bundle, repo, doc)
    if not got:
        return {}
    frames = got.frames()
    out = {i: {'svg': got.sign_svg(i, tokens), 'number': got.number_svg(i), 'box': frames[i], 'number_box': frames.get(f'{i}.number'),
               **{k: s[k] for k in ('at', 'turn', 'width', 'n', 'number_at') if k in s}} for i, s in got.signs.items()}
    if got.box:
        legend, at = got.box
        out['box'] = {'svg': legend.drawn(at, tokens), 'box': frames['box'], 'at': at, 'size': legend.size, 'lines': legend.lines}
    return out


def main(argv):
    keys, dry = T.asked(argv, 'signs')
    failed = 0
    for key in keys:
        line, ok = T.tried('signs', lambda: build(Bundle(key), dry=dry))
        print(f'{key}: {line or "signs: none"}', flush=True)
        failed += not ok
    return int(failed > 0)
