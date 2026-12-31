"""The title of a map (SPEC 43): the scroll with the zone's name, the map line under it and the floor indicator to its right.

    python -m tools.mapgen title <map or zone> ...      finds the title's place on each finished map and writes title.json
    python -m tools.mapgen title --finished [--dry]     on every finished map; --dry only says what it would write

It is a step of its own, after the decorator's work: a run takes it just before it composes the finished map. `place` works out
where the title covers nothing, `drawn` is what compose puts into ornaments.gen, and compose looks for no place itself.
zones/<zone>/<id>/title.json, in px of the 2048 px map:

    {"format": "remapster-title/1", "units": "px",
     "generated": {"title": "Castle Oztroja", "line": "Map #1", "place": "top", "at": [1024, 80], "align": "center", "size": 1},
     "by_hand": {}}

- `at` is the top of the scroll: its middle, its left edge (`align` left) or the right edge of the whole title (right).
- `size`: 1, or where nothing is free for that, 0.8 or 0.7: the whole title at that share of its size (SIZES).
- `by_hand` is the editors': any of HAND. It goes first, here and in compose, and the step never changes it. A `place` or an `at`
  by hand is taken as it is, also over something; the step says so.
- `line` is what the place was found for. compose takes the line from zone.json again, unless one is there by hand.
- The levels are not in here. They are in zone.json (levels.py), and the step and compose read them there. The step works them
  out first, for the whole zone, and says which other finished maps need a new title for it.
- With no title `generated` has a `why`: the zone has no name, nothing is free, or the name is too long for the map.

The texts: the name from zone.json; the line "Map #1" in a zone with more maps than one, by the number players see
(mapnumbers.py), with " - " and
the map's own name where an editor gave it one there; no number, no line.
The shape is assets/ornaments/title.svg, which says itself how it is used (docs/ornaments/format.md).
"""
import argparse
import copy
import glob
import json
import os
import re
from functools import cached_property

import numpy as np
import shapely
from lxml import etree
from shapely.geometry import box

from . import alternate
from . import levels as LV
from . import mapnumbers as MN
from . import svgread as SR
from . import zonefile
from .bundle import Bundle

SVG = '{http://www.w3.org/2000/svg}'
FILE = 'title.json'
FORMAT = 'remapster-title/1'
SHAPE = 'assets/ornaments/title.svg'
HAND = ('title', 'line', 'place', 'at', 'align', 'size', 'hidden')
GRID = 64, 1984                    # px: the outer lines of the map's grid
TOP, BOTTOM = 80, 1744             # px: the top of the scroll, so that its band lies between two grid lines
LEFT, RIGHT = 80, 1968             # px: the edge of a title at the side
MARGIN = 16                        # px round it that nothing drawn or written reaches into
FIELD = GRID[0] + MARGIN, GRID[1] - MARGIN       # px: what a title may cover. Outside the grid is the strip of the row and column letters
# Where it may stand, the best first
PLACES = {'top': (1024, TOP, 'center'), 'top left': (LEFT, TOP, 'left'), 'top right': (RIGHT, TOP, 'right'),
          'bottom': (1024, BOTTOM, 'center'), 'bottom left': (LEFT, BOTTOM, 'left'), 'bottom right': (RIGHT, BOTTOM, 'right')}
NAME_PAD, LINE_PAD = 14, 24        # px from the name, from the map line, to where the ends of the scroll begin
SIZES = 1, 0.8, 0.7                # the whole title at a share of its size: a smaller one only where none of the places is free for a larger
AIR = 6                            # px over and under the name that a line of the grid keeps off, where the place leaves a choice
WHOLE = 10                         # px: the middle's width is a multiple of it, so that the ends meet it on whole pixels at each of SIZES
LEAST = 180                        # px between the ends, so that a short name still has a scroll
EDGE = 128                         # px: a title in none of PLACES stands no farther than this from the top or bottom of FIELD
# How wide each letter of Crimson Pro 400 is, in thousandths of the font size, as svgq.UPRIGHT has it for 600: the name's weight
_REGULAR = ('188 260 409 515 468 738 696 229 352 352 430 527 229 364 229 357 565 332 477 475 511 472 508 461 538 508 229 '
            '229 527 527 527 350 884 568 547 590 666 543 494 633 656 303 303 574 499 830 658 670 502 670 554 468 544 648 '
            '571 919 568 528 521 317 357 316 527 395 586 463 514 415 526 439 296 483 537 262 247 478 263 804 537 496 524 '
            '512 355 393 331 530 461 735 470 461 424 360 268 360 527 238 238 418 418 488 977 439 439 439 439 463 463 463 '
            '496 530 496 262 262 415 537 543 568')
CELL = 4                           # px: the squares of the raster in which the place is looked for
RIM = 24                           # px outside and inside the grid's outer line where water has no shore, only its fade


class NoTitle(Exception):
    """Why a map gets none."""


# ---- the shape --------------------------------------------------------------------------------------------------------

def matrix(el, shape=SHAPE):
    """An element's own transform as a 3 x 3 matrix: what Inkscape writes for something moved, sized or turned."""
    out = np.eye(3)
    for kind, args in re.findall(r'(\w+)\s*\(([^)]*)\)', el.get('transform') or ''):
        v = [float(t) for t in re.findall(SR._NUM, args)]
        if kind == 'translate':
            m = [1, 0, 0, 1, v[0], v[1] if len(v) > 1 else 0]
        elif kind == 'scale':
            m = [v[0], 0, 0, v[-1], 0, 0]
        elif kind == 'matrix':
            m = v
        else:
            raise SystemExit(f'{shape}: {el.get("id")} has the transform {kind}, which compose does not take')
        out = out @ np.array([[m[0], m[2], m[4]], [m[1], m[3], m[5]], [0, 0, 1]], float)
    return out


def parts(repo, shape, ids):
    """(the root of an ornament's file, its elements by id). SystemExit when one of `ids` is not in it."""
    root = etree.parse(os.path.join(repo, shape), etree.XMLParser(remove_comments=True)).getroot()
    have = {e.get('id'): e for e in root.iter() if isinstance(e.tag, str)}
    lost = [i for i in ids if i not in have]
    if lost:
        raise SystemExit(f'{shape}: it has no {", ".join(lost)}')
    return root, have


def bounds(el, shape=SHAPE):
    """The box of a part of an ornament's file, of the middle of its lines."""
    up, pts = np.eye(3), []
    for a in reversed(list(el.iterancestors())):
        up = up @ matrix(a, shape)
    todo = [(el, up)]
    while todo:
        e, m = todo.pop()
        m = m @ matrix(e, shape)
        todo += [(c, m) for c in e if isinstance(c.tag, str)]
        for ring, _ in SR.element_rings(e, 16):
            pts.append((m @ np.c_[np.array(ring), np.ones(len(ring))].T).T[:, :2])
    pts = np.concatenate(pts)
    return (*pts.min(0).tolist(), *pts.max(0).tolist())


def body(el):
    """A part as an element of the map: without ids and what an editor program wrote."""
    out = copy.deepcopy(el)
    for e in out.iter():
        e.attrib.pop('id', None)
        for a in [a for a in e.attrib if a.startswith('{')]:
            del e.attrib[a]
    return out


class Shape:
    """assets/ornaments/title.svg, read once."""

    def __init__(self, repo='.'):
        self.root, self.part = parts(repo, SHAPE, ('left', 'middle', 'stretch', 'name', 'line', 'level', 'here'))
        self.x0, _, self.x1, _ = self.bounds('stretch')
        self.left, self.top, _, self.bottom = self.bounds('left')
        self.right = self.x0 + self.x1 - self.left                  # the right end is the left one, mirrored
        lo, hi = self.bounds('level'), self.bounds('here')
        self.gap, self.diamond = lo[0] - self.right, lo             # from the scroll to the indicator
        self.pitch, self.centre = abs(hi[1] - lo[1]), (lo[1] + lo[3] + hi[1] + hi[3]) / 4

    def bounds(self, i):
        return bounds(self.part[i])

    def look(self, i):
        """(font size, letter spacing) of a text, in px."""
        style = self.part[i].get('style') or ''
        got = [re.search(rf'{k}\s*:\s*(-?[\d.]+)px', style) for k in ('font-size', 'letter-spacing')]
        if not got[0]:
            raise SystemExit(f'{SHAPE}: the style of {i} has no font-size in px')
        return float(got[0][1]), float(got[1][1]) if got[1] else 0.0

    def wide(self, i, text):
        """How wide a text is drawn, in px: each letter as wide as the font has it."""
        from .agent import svgq as Q
        size, space = self.look(i)
        el = self.part[i]
        slanted = 'italic' in (el.get('style') or '') or el.get('class', '')[len('rm-t-'):] in Q.ITALIC_CLASSES
        weight = re.search(r'font-weight\s*:\s*(\d+)', el.get('style') or '')
        upright = {'400': dict(zip(Q.GLYPHS, map(int, _REGULAR.split()))), '600': Q.UPRIGHT}
        if not slanted and weight and weight[1] not in upright:
            raise SystemExit(f'{SHAPE}: the widths of the letters are known for the font weights {" and ".join(upright)}, not for {weight[1]}')
        table = Q.ITALIC if slanted else upright[weight[1] if weight else '600']
        return sum(table.get(c, 1000) for c in text) / 1000 * size + space * max(len(text) - 1, 0)

    @cached_property
    def bodies(self):
        """The left end and the middle, as elements of the map with no ids of their own."""
        return {i: body(self.part[i]) for i in ('left', 'middle', 'level', 'here')}


def capitals(name):
    """The name as the scroll has it."""
    return name.upper().replace("'", '’')


class Title:
    """How large a title is and how it is drawn, its place aside. `scroll` and `heights` are in the px of the shape's own file,
    `box` and all that has to do with the map in the map's, at the title's `size`. `floor`: (the map's level, how many the zone
    has), as levels.of has them."""

    def __init__(self, said, shape, size=1, floor=(None, None)):
        self.shape, self.size = shape, size
        self.name, self.line = capitals(said['title']), (said.get('line') or '').replace("'", '’')
        wide = max(shape.wide('name', self.name) + 2 * NAME_PAD, LEAST, shape.wide('line', self.line) + 2 * LINE_PAD if self.line else 0)
        self.middle = WHOLE * round(wide / WHOLE)
        self.longer = self.middle - (shape.x1 - shape.x0)
        self.scroll = shape.left, shape.right + self.longer
        self.level, self.levels = floor
        self.stack = (self.levels or 0) > 1

    def box(self):
        """All it covers, from the file's origin."""
        s = self.shape
        out = [self.scroll[0], s.top, self.scroll[1], s.bottom]
        if self.stack:
            ys = self.heights()
            half = (s.diamond[3] - s.diamond[1]) / 2
            out = [out[0], min(out[1], ys[-1] - half), out[2] + s.gap + s.diamond[2] - s.diamond[0], max(out[3], ys[0] + half)]
        return [v * self.size for v in out]

    def name_band(self):
        """From where to where the name's capitals go, with some air, in px below the top of `box`."""
        el = self.shape.part['name']
        y = (matrix(el) @ [float(el.get('x')), float(el.get('y')), 1])[1]
        top = self.box()[1]
        return (y - 0.58 * self.shape.look('name')[0]) * self.size - top - AIR, y * self.size - top + AIR

    def heights(self):
        """The y of the middle of each level's diamond, the lowest level first."""
        return [self.shape.centre + ((self.levels - 1) / 2 - i) * self.shape.pitch for i in range(self.levels)]

    def shift(self, at, align):
        l, r = (v * self.size for v in self.scroll)
        ref = {'left': l, 'center': (l + r) / 2, 'right': self.box()[2]}[align]
        return at[0] - ref, at[1] - self.shape.top * self.size

    def box_at(self, at, align):
        dx, dy = self.shift(at, align)
        x0, y0, x1, y1 = self.box()
        return [round(v) for v in (x0 + dx, y0 + dy, x1 + dx, y1 + dy)]

    def drawn(self, at, align, px_per_unit=4):
        """The title as one group in the map's units."""
        s, k = self.shape, 1 / px_per_unit
        dx, dy = self.shift(at, align)
        dx = round(dx + s.x0 * self.size) - s.x0 * self.size          # where the left end meets the middle: a whole pixel
        put = lambda tag, parent=None, **a: (etree.SubElement(parent, SVG + tag, a) if parent is not None
                                             else etree.Element(SVG + tag, a))
        out = put('g', id='title', transform=f'matrix({k * self.size:g} 0 0 {k * self.size:g} {dx * k:.8g} {dy * k:.8g})')
        scroll = put('g', out, id='title.scroll')
        by = self.middle / (s.x1 - s.x0)
        put('g', scroll, transform=f'matrix({by:.6g} 0 0 1 {s.x0 * (1 - by):.6g} 0)').append(copy.deepcopy(s.bodies['middle']))
        scroll.append(copy.deepcopy(s.bodies['left']))
        put('g', scroll, transform=f'matrix(-1 0 0 1 {s.x0 + s.x1 + self.longer:g} 0)').append(copy.deepcopy(s.bodies['left']))
        centre = (s.x0 + s.x1 + self.longer) / 2
        for i, text in (('name', self.name), ('line', self.line)):
            if text:
                m, el = matrix(s.part[i]), s.part[i]
                y = (m @ [float(el.get('x')), float(el.get('y')), 1])[1]
                put('text', out, id=f'title.{i}', x=f'{centre + s.look(i)[1] / 2:g}', y=f'{y:g}',
                    **{a: el.get(a) for a in ('class', 'style') if el.get(a)}, **{'text-anchor': 'middle'}).text = text
        if self.stack:
            column, ys = put('g', out, id='title.levels'), self.heights()
            for n in [*(n for n in range(self.levels) if n != self.level), self.level]:       # this map's whole, over the others
                kind = 'here' if n == self.level else 'level'
                b = s.bounds(kind)
                g = put('g', column, transform=f'translate({self.scroll[1] + s.gap - b[0]:g} {ys[n] - (b[1] + b[3]) / 2:g})')
                g.append(copy.deepcopy(s.bodies[kind]))
        return out


# ---- what is on the map -------------------------------------------------------------------------------------------------

def _shapes(els, sizes, anchors, water=False):
    """What elements of a drawing or decor cover, in map units: areas, lines, and round a symbol the box it is drawn in. Of
    `water` only its shore, away from the edge of the map: a title may lie on open water, not across a coast."""
    inside = box(*[(v + s * RIM) / 4 for v, s in zip((GRID[0], GRID[0], GRID[1], GRID[1]), (1, 1, -1, -1))])
    for el in (e for top in els for e in top.iter() if isinstance(e.tag, str)):
        tag, cls = etree.QName(el).localname, (el.get('class') or '').split()
        if tag == 'use':
            name = (el.get('href') or el.get(SR.XLINK) or '').removeprefix('#rm-')
            if name.startswith('banner-'):         # wide and low: its own box
                x, y, w, h = (float(el.get(k) or 0) for k in ('x', 'y', 'width', 'height'))
                yield box(x, y, x + w, y + h)
                continue
            size = max(float(el.get('width') or 0), float(el.get('height') or 0)) or sizes.get(name, 60) / 4
            yield SR.use_point(el, anchors.get(name, (0, 0))).buffer(size)
        elif tag in SR.SHAPES:
            rings = SR.element_rings(el)
            closed = [r for r in rings if r[1]]
            if water and 'rm-m-' not in ' '.join(cls):
                yield SR.area_of(closed).boundary.intersection(inside)
            elif closed and any(c.startswith('rm-f-') or c == 'rm-m-wood' for c in cls):
                yield SR.area_of(closed)
            yield from SR.lines_of(rings) if not water or 'rm-m-' in ' '.join(cls) else ()


def obstacles(bundle, repo='.', signs=None):
    """All that is drawn and written on a map as one shape in map units: floor, walls, ways past the exits, landmarks,
    symbols, shores, and every label with its leader and arrow, and the signs in place of some (`signs`: a signs.json that is not
    written yet). Read as compose reads it."""
    from . import signs as SG
    from . import compose as C
    from . import draw as D
    from .gone import _stencil_sizes
    at = lambda n: os.path.join(bundle.zone, n)
    frame, tokens, name = bundle.frame(), C.load_tokens(repo), C.zone_namer(repo)
    sizes, anchors = _stencil_sizes(repo), SR.stencil_anchors(repo)
    decor = C.read_decor(at('decor.svg'), repo)
    out = [g for els in C.Drawing(at('drawing.svg'), repo).groups.values() for g in _shapes(els, sizes, anchors)]
    labels = at('labels.json')
    stand = SG.standing(bundle, repo, signs)
    if stand:
        stand.take_marks(decor)
        out += [box(*(v / 4 for v in b)) for i, b in stand.frames().items() if i != 'box']
    out += [g for k, els in decor.items() for g in _shapes(els, sizes, anchors, k == 'water')]
    for o in C.label_items(C.ornaments(bundle, C.read_labels(labels), repo, removed=C.removed_labels(labels)) or {'generated': [], 'manual': []}):
        if stand and o['id'] in stand.instead:
            continue
        text = D.label_box(o, frame, tokens, name)
        if text is not None:
            out.append(text)
            out += _shapes(C.fragment(D.label_svg(o, frame, tokens, name)), sizes, anchors)
    return shapely.union_all([shapely.make_valid(g) for g in out if not g.is_empty])


def taken(shape):
    """The squares of the map (CELL px) that something is in, or MARGIN px from: a boolean raster."""
    from .compose import poly_mask
    return poly_mask(shape.buffer(MARGIN / 4), 2048 // CELL)


def cells(b):
    """The slices of a box's squares."""
    return slice(max(b[1] // CELL, 0), -(-b[3] // CELL)), slice(max(b[0] // CELL, 0), -(-b[2] // CELL))


def free(mask, b):
    return min(b[:2]) >= FIELD[0] and max(b[2:]) <= FIELD[1] and not mask[cells(b)].any()


def crossed(top, bottom):
    """Whether a horizontal line of the grid runs between two heights, in px."""
    return any(top <= y <= bottom for y in range(GRID[0], GRID[1] + 1, 128))


def along_edges(mask, wide, high, name=None):
    """Where a box of this size is free along the top edge, else along the bottom: its left and top, or None. First where no
    line of the grid runs through the name, which stands `name` (from, to) px below the box's top; then as near the middle, and
    then the edge, as it can be."""
    if wide > FIELD[1] - FIELD[0]:
        return None
    total = np.pad(mask.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    w, h = -(-wide // CELL), -(-high // CELL)
    held = total[h:, w:] - total[:-h, w:] - total[h:, :-w] + total[:-h, :-w]           # by the box's left and top square
    lo, hi, deep = FIELD[0] // CELL, FIELD[1] // CELL, EDGE // CELL
    for rows in (range(lo, lo + deep + 1), range(hi - h, hi - h - deep - 1, -1)):
        spots = [(bool(name) and crossed(r * CELL + name[0], r * CELL + name[1]), abs(2 * c + w - 2048 // CELL), n, c, r)
                 for n, r in enumerate(rows)
                 for c in np.flatnonzero(held[r, lo:hi - w + 1] == 0) + lo]
        if spots:
            *_, c, r = min(spots)
            return int(c) * CELL, int(r) * CELL
    return None


def place(titles, mask, hand=None):
    """{place, at, align, size} for the first of `titles` (one title at each size it may have, the largest first)
    that has a place: the editors', else the first free one of PLACES, else a free one along the top or bottom edge. NoTitle
    when there is none for any."""
    hand = hand or {}
    for title in titles:
        got = _place(title, mask, hand)
        if got:
            return {**got, 'size': title.size}
    x0, y0, x1, y1 = titles[-1].box()
    if x1 - x0 > FIELD[1] - FIELD[0]:
        raise NoTitle(f'it is {x1 - x0:.0f} px wide, the map {FIELD[1] - FIELD[0]}: the name is too long for a scroll')
    raise NoTitle(f'no place along the edges is free for it, at {titles[-1].size:.0%} neither ({x1 - x0:.0f} x {y1 - y0:.0f} px)')


def spots_of(title):
    """{place: (at, align)} of PLACES for a title."""
    lower = round((title.shape.bottom - title.shape.top) * (1 - title.size))      # a smaller title stands on the same line at the bottom
    return {n: ([x, y + lower * (y == BOTTOM)], align) for n, (x, y, align) in PLACES.items()}


def by_hand_at(title, hand):
    """(at, align) of a title that an editor gave a place, else None."""
    if not (hand.get('at') or hand.get('place')):
        return None
    at, align = spots_of(title).get(hand.get('place'), (None, 'center'))
    return hand.get('at') or at, hand.get('align') or align


def _place(title, mask, hand):
    x0, y0, x1, y1 = title.box()
    spots = spots_of(title)
    if by_hand_at(title, hand):
        at, align = by_hand_at(title, hand)
        return {'place': hand.get('place') or 'by hand', 'at': at, 'align': align}
    for name, (at, align) in spots.items():
        if free(mask, title.box_at(at, align)):
            return {'place': name, 'at': at, 'align': align}
    spot = along_edges(mask, round(x1 - x0), round(y1 - y0), title.name_band())
    if spot is None:
        return None
    at = [spot[0], round(spot[1] + title.shape.top * title.size - y0)]
    return {'place': 'along the top' if spot[1] < 1024 else 'along the bottom', 'at': at, 'align': 'left'}


# ---- title.json ---------------------------------------------------------------------------------------------------------

def read_json(path, takes, places):
    """An ornament's file in a map's folder, or None. `takes`: what `by_hand` may have. SystemExit names what is wrong in what an
    editor wrote."""
    if not os.path.exists(path):
        return None
    with open(path, encoding='utf-8') as fh:
        try:
            doc = json.load(fh)
        except ValueError as e:
            raise SystemExit(f'{path}: it is no JSON: {e}')
    if not isinstance(doc, dict) or not isinstance(doc.setdefault('by_hand', {}), dict):
        raise SystemExit(f'{path}: by_hand is an object, such as {{"by_hand": {{"hidden": true}}}}')
    hand = doc['by_hand']
    wrong = sorted(set(hand) - set(takes))
    if wrong:
        levels = '. A level is set in zone.json: mapgen levels <map> --set N' if {'level', 'levels'} & set(wrong) else ''
        raise SystemExit(f'{path}: by_hand has {", ".join(wrong)}; it takes {", ".join(takes)}{levels}')
    if hand.get('place') not in (None, *places):
        raise SystemExit(f'{path}: a place by hand is one of {", ".join(places)}')
    if not isinstance(hand.get('size', 1), (int, float)) or not 0 < hand.get('size', 1) <= 2:
        raise SystemExit(f'{path}: a size by hand is a share of the full size, such as 0.8')
    if not isinstance(hand.get('hidden', False), bool):
        raise SystemExit(f'{path}: hidden by hand is true or false')
    number = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
    at = hand.get('at')
    if at is not None and not (isinstance(at, list) and len(at) == 2 and all(map(number, at))):
        raise SystemExit(f'{path}: "at" by hand is two numbers in px, such as [1024, 80]')
    return doc


def read(bundle):
    """title.json, or None. SystemExit names what is wrong in it."""
    path = os.path.join(bundle.zone, FILE)
    doc = read_json(path, HAND, PLACES)
    hand = doc['by_hand'] if doc else {}
    if hand.get('align') not in (None, 'left', 'center', 'right'):
        raise SystemExit(f'{path}: an align by hand is left, center or right')
    if any(not isinstance(hand.get(k) or '', str) for k in ('title', 'line')):
        raise SystemExit(f'{path}: a title and a line by hand are texts')
    return doc


def map_line(doc, own):
    """'Map #1', 'Map #1 - First Floor': the line of a map of a zone with several, by its entry in zone.json; None without a number."""
    n = own.get(MN.FIELD)
    return None if n is None else MN.text(n) + (f' - {own["name"]}' if own.get('name') not in (None, doc.get('name')) else '')


def texts(key, repo='.', doc=None):
    """({title, line} of a map, (its level, how many the zone has), [what is missing]) by zone.json, or by `doc` in its place;
    NoTitle without a name."""
    zone, mid = zonefile.resolve(key, repo)
    doc = doc or zonefile.load(zone, repo) or {'maps': []}
    own = next((m for m in doc['maps'] if m['id'] == mid), {})
    if not doc.get('name'):
        raise NoTitle(f'zone {zone} has no name in zone.json')
    out, floor, missing = {'title': doc['name']}, LV.of(doc, mid), []
    if zonefile.several(zone, repo):
        out |= {'line': line} if (line := map_line(doc, own)) else {}
        if not line:
            missing.append(f'no map line, it has no {MN.FIELD} in zone.json')
        if floor[1] is None:
            none = [f'{zone}/{m["id"]}' for m in zonefile.to_draw(doc) if LV.LEVEL not in m]
            missing.append(f'no floor indicator until every map of the zone has a level: {", ".join(none)}')
    return out, floor, missing


def work_out(bundle, repo='.', zone=None, hand=None):
    """(what title.json gets, a line that says it). `zone`: the zone.json to go by, when it is not written yet. `hand`: in place of
    the by_hand of the file."""
    doc = read(bundle) or {'format': FORMAT, 'units': 'px', 'by_hand': {}}
    hand, said, floor = doc['by_hand'] if hand is None else hand, [], (None, None)
    try:
        try:
            got, floor, said = texts(bundle.map, repo, zone)
        except NoTitle:
            if not hand.get('title'):
                raise
            got = {'title': None}
        sizes = (hand['size'],) if hand.get('size') else SIZES
        shape, mask = Shape(repo), taken(obstacles(bundle, repo))
        titles = {k: Title({**got, **hand}, shape, k, floor) for k in sizes}
        got |= place(list(titles.values()), mask, hand)
        if not free(mask, titles[got['size']].box_at(got['at'], got['align'])):
            said.append('it covers something there')
        line = f'{capitals({**got, **hand}["title"])}: {got["place"]}' + (f', at {got["size"]:.0%} of its size' if got['size'] != 1 else '')
    except NoTitle as e:
        got, line = {'title': None, 'why': str(e)}, f'no title: {e}'
    if hand.get('hidden'):
        line = 'no title: hidden by hand'
    return {'format': FORMAT, 'units': 'px', 'generated': got, 'by_hand': hand}, '; '.join([line, *said])


def build(bundle, repo='.', zone=None, dry=False):
    """title.json of a map with a drawing. Returns the line that says what it did, None for a map without a drawing."""
    alternate.ready(bundle)
    if not os.path.exists(os.path.join(bundle.zone, 'drawing.svg')):
        return None
    doc, line = work_out(bundle, repo, zone)
    if not dry:
        bundle.write_json(doc, FILE)
    return line


def step(bundle, repo='.'):
    """What a run does: the zone's levels, then the map's title. Returns the lines that say it, the first the title's."""
    if not os.path.exists(os.path.join(bundle.zone, 'drawing.svg')):
        return []
    zone = zonefile.resolve(bundle.map, repo)[0]
    try:
        got = LV.fill(zone, repo)
        more = LV.told(got) + LV.needs(zone, repo, but=[bundle.map]) if got else []
    except SystemExit as e:                       # the title has a place without them
        more = [str(e)]
    return [s for s in (build(bundle, repo), *more) if s]


def _line_now(key, repo):
    """The map line by zone.json as it is now, so that a new number needs compose alone."""
    try:
        return texts(key, repo)[0].get('line')
    except NoTitle:                               # an editor's title in a zone without a name
        return None


def standing(bundle, repo='.'):
    """(the title of a map, at, align) by title.json, and by zone.json the map line and the levels; None for a map without one."""
    doc = read(bundle)
    if not doc:
        return None
    said = {**doc.get('generated', {}), **doc['by_hand']}
    if said.get('hidden') or not said.get('title'):
        return None
    zone, mid = zonefile.resolve(bundle.map, repo)
    said['line'] = doc['by_hand']['line'] if 'line' in doc['by_hand'] else _line_now(bundle.map, repo)      # '' by hand: none
    title = Title(said, Shape(repo), said.get('size') or 1, LV.of(zonefile.load(zone, repo) or {'maps': []}, mid))
    at, align = by_hand_at(title, doc['by_hand']) or (said.get('at'), said.get('align') or 'center')
    return (title, at, align) if at else None


def drawn(bundle, tokens, repo='.'):
    """(the title as compose draws it, what its floor indicator shows: levels.shown, what is wrong in the levels or None); None
    for a map without one."""
    got = standing(bundle, repo)
    if not got:
        return None
    title, at, align = got
    zone = zonefile.load(zonefile.resolve(bundle.map, repo)[0], repo) or {'maps': []}
    return title.drawn(at, align, tokens['units']['px_per_map_unit']), LV.shown(bundle.map, repo), LV.wrong(zone)


# ---- the command --------------------------------------------------------------------------------------------------------

def finished(repo='.', zone='*'):
    """The maps with a map.svg, in order."""
    found = glob.glob(os.path.join(glob.escape(repo), zonefile.ZONES_DIR, str(zone), '*', 'map.svg'))
    return ['/'.join(map(str, k)) for k in sorted(tuple(map(int, p.split(os.sep)[-3:-1])) for p in found)]


def asked(argv, what):
    """(the maps a command names, whether it writes nothing) of `mapgen title` or another command that places an ornament."""
    p = argparse.ArgumentParser(prog=f'mapgen {what}', description=f'Find the place of the {what} on finished maps, and write {what}.json. '
                                'Compose the map after it.')
    p.add_argument('maps', nargs='*', help='maps (246, 9/3), or zones for all their finished maps (9)')
    p.add_argument('--finished', action='store_true', help='every finished map')
    p.add_argument('--dry', action='store_true', help='write nothing')
    a = p.parse_args(argv)
    keys = finished() if a.finished else [k for m in a.maps for k in
                                          (finished(zone=m) if m.isdigit() and zonefile.several(int(m)) else [zonefile.told(m)])]
    if not keys:
        p.error('name a map or a zone, or --finished')
    return keys, a.dry


def tried(what, build):
    """(what `build` says, whether it worked): a mistake in one map's file is said and stops nothing after it."""
    try:
        return build(), True
    except (SystemExit, Exception) as e:
        return f'{what}.json stays as it was: {e if isinstance(e, SystemExit) else f"{type(e).__name__}: {e}"}', False


def tell(what, lines):
    """Prints a line for each map of `lines` as they come, (map, line or None, whether it worked), and how many have which
    place. Returns the command's exit code: 1 when one did not work."""
    count, n, failed = {}, 0, 0
    for n, (key, line, ok) in enumerate(lines, 1):
        print(f'{key}: {line or f"no drawing.svg, no {what}"}', flush=True)
        failed += not ok
        if line and not ok and line.startswith(f'{what}.json'):
            continue
        where = 'none' if not line or line.startswith(f'no {what}') else re.search(r': ([a-z ]+)', line)[1]
        count[where] = count.get(where, 0) + 1
    if n > 1:
        print(', '.join(f'{k} {n}' for k, n in sorted(count.items(), key=lambda t: -t[1])) + (f'; {failed} with a mistake' if failed else ''))
    return int(failed > 0)


def main(argv):
    from . import compass
    keys, dry = asked(argv, 'title')
    zones = {z: LV.fill(z, dry=dry) for z in dict.fromkeys(int(k.split('/')[0]) for k in keys)}

    def built():
        for key in keys:
            got, b = zones[int(key.split('/')[0])], Bundle(key)
            line, ok = tried('title', lambda: build(b, zone=got and got.doc, dry=dry))
            if line and ok and not dry and os.path.exists(os.path.join(b.zone, compass.FILE)):        # it keeps off the title
                more, ok = tried('compass', lambda: compass.build(b))
                line += f'; {more}'
            yield key, line, ok
    code = tell('title', built())
    for line in [s for z, got in zones.items() if got for s in LV.told(got) + ([] if dry else LV.needs(z, but=keys))]:
        print(line)
    return code
