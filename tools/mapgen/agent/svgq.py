"""Look into and edit the map's SVGs by element: drawing.svg, decor.svg, map.svg, and labels.json.

    svgq list   [--box X0 Y0 X1 Y1] [--layer L] [--area A] [--points]    the elements in a box: id, element, layer, area,
                                                                          bounds, point count
    svgq show   ID [ID ...]                                               one element: its attributes, bounds and points
    svgq at     X Y [--r R]                                               what is drawn at a point, nearest first
    svgq floor  LAYER                                                     the drawn floor of a layer (L0, L1, rooms,
                                                                          context, all) as WKT, or GeoJSON with --json
    svgq lint   [--hidden]                                                loose wall ends, stubs, slivers, small gaps
    svgq diff   [OLD NEW]                                                 what changed between two SVGs (or labels files),
                                                                          by id
    svgq diff   --cells [OLD NEW]                                         the same, grouped by grid cell: each change in
                                                                          the cells it changed in (svgreach.py)
    svgq diff   --traced [WALLS DRAWING]                                  per line of walls.svg: as traced, moved, cut,
                                                                          joined or dropped; totals by length
                                                                          (svgtraced.py)
    svgq reach  [--from exits | --from X Y] [--walkable FILE]             the drawn floor flooded from each exit: exits
                                                                          cut off, walled-off islands, walls that cut a
                                                                          data floor piece (svgreach.py)
    svgq doors  [--box X0 Y0 X1 Y1]                                       each door: the lines at it, its drawn opening
                                                                          against its width (svgreach.py)
    svgq labels [--label ID] [--full]                                     each label's text box and what crosses it;
                                                                          --full adds anchor, leader, room, class,
                                                                          clearance, frame and exits
    svgq labelspot (--label ID | --text T [--type K] | --size W H) [--at X Y] [--area X0 Y0 X1 Y1 | --within ID]
                   [--rank] [--soft LAYERS] [--all]                       boxes for a label that sit between the grid's
                                                                          lines and cross no line, nearest first;
                                                                          --rank: every box near, with a leader to the
                                                                          anchor, best first
    svgq leaders [--label ID]                                             each leader: where it ends, what it crosses,
                                                                          runs along or runs beside
    svgq room   (ROOM | --at X Y)                                         a room: its data floor, drawn outline,
                                                                          markers, height, doors, stacked rooms, and
                                                                          a point for its label
    svgq inside ID X Y [X Y ...]                                          whether points lie inside an element
    svgq decor-vs-drawing [--old FILE]                                    the decor and labels the drawing's changes
                                                                          now touch, or that left the floor
    svgq decor-check                                                      fills that lie on a drawn wall, and lines
                                                                          that stick out of their room
    svgq banner [NATION] [--at X Y]                                       the nation's banner of this map, and where it
                                                                          may stand (svgbanner.py)
    svgq label  (set ID KEY.PATH=VALUE ... | add JSON | rm ID ...)        edit out/labels.json
    svgq rm     ID [ID ...]                                               edits, in out/ files only: remove elements,
    svgq set    ID KEY=VALUE [...]                                        set attributes (points=..., d=..., class=...;
                                                                          KEY= removes one),
    svgq add    AREA 'XML' [--after ID] [--dry-run]                       add an element to an area group; id="auto"
                                                                          gives it the next free id
    svgq path   ID [ID ...]                                               a line's points, numbered
    svgq cut    ID (--box X0 Y0 X1 Y1 | --door FEATURE | --exit ID | --points I:J)   open a line there, or cut it
    svgq move   ID (--point I X Y | --dx DX --dy DY)                      move its points, or all of it
    svgq straighten ID [--tol PX] [--axis]                                drop the points it does not need
    svgq join   ID1 ID2 [--gap PX]                                        one line of two
    svgq snap   [--box X0 Y0 X1 Y1] [--gap PX] [--apply]                  wall ends that nearly meet another wall
    svgq split-hidden [ID ... | --box X0 Y0 X1 Y1] [--under L1]           walls under an upper floor to walls-hidden
    svgq nextid KIND                                                      the next free id: wall, ledge, floor
                                                                          (path to nextid: svgedit.py beside this
                                                                          file; its notes tell the rest)
    svgq traced list [--box ...] [--layer L] [--unused|--used|--moved]    the lines traced from the geometry (walls.svg)
                                                                          and what the drawing made of each
    svgq traced copy (ID ... | --box X0 Y0 X1 Y1 | --all) --area AREA     add traced lines to the drawing, ids kept
                                                                          (svgtraced.py beside this file; its notes
                                                                          tell the rest)
    svgq traced remap [OLD NEW]                                           after a retrace: the drawing's traced ids as
                                                                          the new walls.svg names them
    svgq traced adopt [--walls FILE]                                      once for an older map: hand-numbered walls on
                                                                          a traced line get its id

Every position is px of the 2048 px map, x east, y south, whatever the file's own viewBox (a map.svg in map units is
read in px too). --json prints JSON instead of text.

Files. -f FILE (repeatable) names the SVGs; a name that is not found from the current folder is looked for beside this
file. Without -f the commands read the files beside this file the way ximap does: out/drawing.svg, else drawing.svg,
and out/decor.svg, else decor.svg (whichever exist); `floor` and `lint` read only the drawing; `labels` and
`labelspot` read out/labels.json, else labels.json (-l FILE for another). In the repository give the files:
`svgq list -f zones/230/0/drawing.svg --box 800 900 900 1000`.

`diff` without files compares each placed drawing.svg, decor.svg and labels.json with its copy in out/ (what this round
changed), or, where out/ has none, the copy in previous/ with the placed file (in the reviewer's sandbox: what changed
since the last review).

Edits (rm, set, add, and cut to split-hidden) write only a file in an out/ folder, never a placed input; without -f they
edit the role's own output (the cartographer's out/drawing.svg, the decorator's out/decor.svg, whichever the sandbox
has). Nothing is written when any id is wrong. The file is replaced whole (written beside it, then renamed), so a placed
copy it was made from stays as it was.

Layers: a piece's data-layer; in the drawing a piece with none is a wall (walls), or a floor (floor-L0) when it has a fill
class or a floor-<n> id. A piece inside a group takes the group's layer.

`lint` (the drawing): a free wall end (no other wall within --join px) is a gap when another wall is within --gap px
(they nearly meet), fine when it faces another free end within --opening px (an opening, a door) or lies near an exit
or zone line, a door feature or a seam between two floor pieces (a walkway joins), and loose otherwise; a stub is a wall
shorter than --stub px; a sliver is a floor piece under --area px² or a part of one narrower than --width px.

`labels`: the text box of each label as compose places it (the font sizes of the style guide's label classes; 0.6 em
a glyph and 2 px each side, as real glyphs run wider than compose's average), the grid lines that run through its text
(every 128 px from 64: the horizontal ones, for a turned label the vertical ones; none may), kinks in its leader, the
walls it crosses and the other lines, label boxes and leaders it touches. NOT OK: a grid line through it, a wall or
room outline it touches, a wall, room outline or decoration closer than 3 px, text within 4 px of the grid frame or
past it, or a label over water that is not a water name. Its first line is the verdict, naming every problem.

`labelspot` tries boxes every --step px within --radius of the target (default the game map's place its note gives as
`gamemap: printed at (X, Y)` or `(X0-X1, Y0-Y1)`, else the label's anchor; with --rank the label's own size first while it fits there) and keeps those
that lie between two grid lines, inside the area, and clear (by --clear px) of every line of the drawing and the decor
(walls, ledges, room outlines, decorations, landmarks), every building, and every other label's box and
leader. With --label it prints the `offset` that puts the label there.

The label commands (leaders, room, inside, decor-vs-drawing, decor-check, label, labels --full, labelspot --rank/--all) live in
svglabels.py beside this file; `svgq <command> --help` says more about each. `reach`, `doors` and `diff --cells` are in
svgreach.py beside this file; its docstring says how they work. They report and never refuse.

An exit label's zone name is read from tools/gatherers/zone_names.json, else the addon's metadata/zones (found from
$REMAPSTER_REPO, this file's folder or the current one); without the repository, exit labels with a zone name are skipped as before.

Needs numpy, shapely and lxml (reach also pillow and scipy). Exit codes: 0 done; 2 wrong arguments or a wrong id, nothing
written.
"""
import argparse
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

sys.dont_write_bytecode = True                    # no __pycache__ in the sandbox
import shapely                                    # noqa: E402
import shapely.affinity                           # noqa: E402
import shapely.ops                                # noqa: E402
from lxml import etree                            # noqa: E402
from shapely.geometry import LineString, Point, Polygon, box, mapping  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))


class _This:
    """This module's names, live (a test's HERE = ... shows): the Q its helper modules get. Not sys.modules[__name__]:
    a later load of another copy under the same name would take over this copy's helpers, and ximap loads svgq without
    a name in sys.modules at all."""

    def __getattr__(self, name):
        try:
            return globals()[name]
        except KeyError:
            raise AttributeError(name) from None

    def __setattr__(self, name, value):
        globals()[name] = value


ME = _This()
_HELPER_MODS = {}                 # {file name: the helper module loaded for this copy of svgq}
SIZE = 2048
NS = 'http://www.w3.org/2000/svg'
XLINK = '{http://www.w3.org/1999/xlink}href'
SHAPES = ('path', 'polygon', 'polyline', 'line', 'rect', 'circle', 'ellipse', 'use')
CELL, ORIGIN, CELLS = 128, 64, 15                 # the map's grid in px: cell side, first line, cells a side
FLOOR_LAYER = re.compile(r'floor-L\d+$')
DRAWING_LAYERS = ('context', 'interiors', 'buildings', 'walls', 'walls-hidden', 'slopes', 'doors', 'decorations')
DECOR_LAYERS = ('water', 'stairs', 'landmarks', 'decorations')
DECOR_DROPPED = ('doors',)                        # older decor files: the map draws no door symbols now
AREA_LAYERS = ('interiors', 'context', 'water')   # closed shapes there are areas, whatever their class
# The labels as compose draws them (tools/mapgen/draw.py and assets/style/tokens.json, which the tests compare with):
# the class of each type or style, its font size and sub-line size in px, and the average glyph width in font sizes.
LABEL_SIZE = {'zone_title': (38, None), 'nation': (82, None), 'nation_of': (52, None), 'exit': (42, 32), 'exit_city': (48, 32),
              'area': (36, None), 'building': (34, None), 'region': (32, None), 'door': (26, None),
              'water': (28, None), 'sea': (36, None), 'grid': (42, None)}
STYLE_CLASS = {'label.exit': 'exit', 'label.exit.city': 'exit_city', 'label.exit.field': 'exit',
               'label.exit.residential': 'exit'}
LOOK_SIZE = 0.3, 4.0      # the smallest and the largest share of its style's size that a label may have
TYPE_CLASS = {'exit': 'exit', 'place': 'area', 'region': 'region', 'door': 'door', 'building': 'building',
              'water_name': 'water', 'sea': 'sea', 'relief_name': 'region', 'callout': 'building', 'note': 'region',
              'floor_link': 'exit'}
GLYPH_EM = 0.5
TEXT_PAD = 2.0                  # px the checks add each side of the text
# How wide each letter really is, in thousandths of the font size: Crimson Pro 600 and its italic 500, the faces of
# assets/style/tokens.json, read from the font files (a word's sum is within 1% of the drawn width).
GLYPHS = ''.join(map(chr, range(32, 127))) + '’‘“”–—éèêëàâäöüôîïçñÉÀ'
_UPRIGHT = ('190 278 482 520 485 763 737 262 371 371 470 527 262 377 262 390 591 357 496 481 527 481 531 475 565 531 '
            '262 262 527 527 527 364 927 582 571 600 681 559 512 639 673 322 322 613 522 854 671 682 533 682 588 485 '
            '577 669 587 939 582 553 530 331 390 331 527 444 586 476 533 438 539 455 313 496 561 279 267 521 280 831 '
            '561 512 541 524 384 399 351 554 477 774 490 477 447 368 265 368 527 271 271 485 485 488 977 455 455 455 '
            '455 476 476 476 512 554 512 279 279 438 561 559 582')
_ITALIC = ('188 267 438 517 476 761 711 241 358 358 445 527 241 369 241 370 577 344 485 478 519 477 519 468 551 519 '
           '241 241 527 527 527 355 906 575 559 595 673 551 502 636 664 312 312 593 510 842 664 676 517 676 569 476 '
           '560 658 579 929 575 540 525 322 370 322 527 414 586 486 460 363 486 388 269 454 499 281 259 455 254 762 '
           '523 436 489 466 365 323 308 518 434 667 442 434 397 363 266 363 527 251 251 444 444 488 977 388 388 388 '
           '388 486 486 486 436 518 436 281 281 363 523 551 575')
UPRIGHT, ITALIC = (dict(zip(GLYPHS, map(int, t.split()))) for t in (_UPRIGHT, _ITALIC))
# The capitals of Uncial Antiqua, in which the names of seas are set, and what else such a name may have
UNCIAL = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ '’-ÉÀ", map(int, (
    '795 777 736 891 737 668 838 888 405 388 806 606 1278 817 860 838 837 768 704 716 895 796 1110 763 734 700 250 209 230 607 737 795').split())))
ITALIC_CLASSES, UPPER_CLASSES = ('area', 'region', 'door', 'water'), ('zone_title', 'nation', 'sea')
SEA_SPACING, SEA_WIDE, SEA_LINE = 0.4, 1.7, 64   # a sea's name (assets/style/tokens.json): em between its letters, how much
                                # wider they are drawn, px from line to line
SEA_EM = 0.75                   # the average width of its capitals before that, in font sizes (tools/mapgen/draw.py)
LABEL_CLEAR = 3.0               # px a label's text keeps from walls, room outlines and decoration, or it is NOT OK
FRAME, FRAME_MARGIN = (64, 1984), 4.0    # the grid frame in px, and what a label keeps inside it
CLEAR_LAYERS = ('walls', 'slopes', 'interiors', 'buildings', 'decorations', 'landmarks')
WATER_TYPES = ('water_name', 'sea')     # labels that belong on water
DROPS_TOP = 40                  # finish: the drops it prints beside walked floor, and elsewhere
LEVEL_EM = 0.35                 # how far round the text's middle a leader may meet it, in font sizes
KINK_PX = 5.0                   # a leader's step or slant under this reads as a mistake, not as a bend
STRINGS = {'exit.residential': 'Residential Area', 'map.link.sub': '(Map #{n})', 'map.link': 'Map #{n}',
           'map.subtitle': 'Map #{n}'}
_NUM = r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?'
_ARGS = {'M': 2, 'L': 2, 'H': 1, 'V': 1, 'Z': 0, 'C': 6, 'S': 4, 'Q': 4, 'T': 2, 'A': 7}


class Wrong(Exception):
    """The command cannot be run as given; nothing was written."""


# ---- geometry of SVG elements ------------------------------------------------------------------------------------------

def path_commands(d):
    """Path data as [(command, [numbers])], one entry per repeat; an arc's flags may run together."""
    out, i, cmd = [], 0, None
    gap, number, flag = re.compile(r'[\s,]*'), re.compile(_NUM), re.compile('[01]')
    d = d or ''
    while True:
        i = gap.match(d, i).end()
        if i >= len(d):
            return out
        if d[i].isalpha():
            cmd = d[i]
            i += 1
            if cmd.upper() not in _ARGS:
                raise ValueError(f'path: unknown command {cmd!r}')
        elif cmd is None or cmd in 'Zz':
            raise ValueError(f'path: a number before a command at {d[i:i + 12]!r}')
        args = []
        for k in range(_ARGS[cmd.upper()]):
            i = gap.match(d, i).end()
            m = (flag if cmd in 'Aa' and k in (3, 4) else number).match(d, i)
            if not m:
                raise ValueError(f'path: a number expected at {d[i:i + 12]!r}')
            i = m.end()
            args.append(float(m.group(0)))
        out.append((cmd, args))
        if cmd in 'Mm':
            cmd = 'L' if cmd == 'M' else 'l'


def arc_points(p0, args, steps=32):
    """The points of an SVG arc after p0 (SVG 1.1 F.6.5), `steps` to a full turn, ending on its end."""
    rx, ry, phi, large, sweep, x, y = args
    rx, ry = abs(rx), abs(ry)
    x0, y0 = p0
    if (x0, y0) == (x, y):
        return []
    if not rx or not ry:
        return [(x, y)]
    c, s = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    dx, dy = (x0 - x) / 2, (y0 - y) / 2
    a, b = c * dx + s * dy, -s * dx + c * dy
    grow = math.sqrt(max((a / rx) ** 2 + (b / ry) ** 2, 1.0))
    rx, ry = rx * grow, ry * grow
    q = (a / rx) ** 2 + (b / ry) ** 2
    k = math.sqrt(max(1 / q - 1, 0.0)) * (1 if bool(large) != bool(sweep) else -1)
    ca, cb = k * rx * b / ry, -k * ry * a / rx
    cx, cy = c * ca - s * cb + (x0 + x) / 2, s * ca + c * cb + (y0 + y) / 2
    t0 = math.atan2((b - cb) / ry, (a - ca) / rx)
    turn = math.atan2((-b - cb) / ry, (-a - ca) / rx) - t0
    if sweep and turn <= 0:
        turn += 2 * math.pi
    elif not sweep and turn >= 0:
        turn -= 2 * math.pi
    n = max(int(math.ceil(abs(turn) / (2 * math.pi) * steps - 1e-9)), 1)
    out = []
    for i in range(1, n):
        t = t0 + turn * i / n
        u, v = rx * math.cos(t), ry * math.sin(t)
        out.append((cx + c * u - s * v, cy + s * u + c * v))
    return out + [(x, y)]


def path_rings(d, steps=8):
    """Subpaths of path data as ([points], closed, vertices): curves flattened to `steps` pieces (an arc to 4 * steps a
    turn); `vertices` counts the points it is drawn with (a curve's end, not its flattening)."""
    out, pts, closed, nv = [], [], False, 0
    x = y = sx = sy = 0.0
    last = None

    def flush():
        nonlocal pts, closed, nv
        if len(pts) >= 2:
            out.append((pts, closed, nv))
        pts, closed, nv = [], False, 0
    for cmd, v in path_commands(d):
        if cmd in 'Zz':
            closed, (x, y), last = True, (sx, sy), None
            flush()
            continue
        rel, c = cmd.islower(), cmd.upper()
        if c == 'M':
            flush()
            x, y = (x + v[0], y + v[1]) if rel else v
            sx, sy, pts, nv, last = x, y, [(x, y)], 1, None
            continue
        if not pts:
            pts, nv = [(x, y)], 1
        nv += 1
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
            pts += arc_points((x, y), [*v[:5], *end], 4 * steps)
            x, y = end
        else:
            if rel:
                v = [t + (x if k % 2 == 0 else y) for k, t in enumerate(v)]
            prev = (2 * x - last[0], 2 * y - last[1]) if last else (x, y)
            if c == 'C':
                ctrl = [(x, y), (v[0], v[1]), (v[2], v[3]), (v[4], v[5])]
            elif c == 'S':
                ctrl = [(x, y), prev, (v[0], v[1]), (v[2], v[3])]
            elif c == 'Q':
                ctrl = [(x, y), (v[0], v[1]), (v[2], v[3])]
            else:
                ctrl = [(x, y), prev, (v[0], v[1])]
            n = len(ctrl) - 1
            for j in range(1, steps + 1):
                t = j / steps
                pts.append(tuple(sum(math.comb(n, i) * (1 - t) ** (n - i) * t ** i * p[ax] for i, p in enumerate(ctrl))
                                 for ax in (0, 1)))
            last = ctrl[-2]
            x, y = pts[-1]
            continue
        last = None
    flush()
    return out


def transform_matrix(text):
    """An SVG transform list as (a, b, c, d, e, f): x' = a x + c y + e, y' = b x + d y + f."""
    m = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
    for name, args in re.findall(r'(matrix|translate|scale|rotate|skewX|skewY)\s*\(([^)]*)\)', text or ''):
        v = [float(t) for t in re.findall(_NUM, args)]
        if name == 'matrix':
            t = tuple(v[:6])
        elif name == 'translate':
            t = (1, 0, 0, 1, v[0], v[1] if len(v) > 1 else 0)
        elif name == 'scale':
            t = (v[0], 0, 0, v[1] if len(v) > 1 else v[0], 0, 0)
        elif name == 'rotate':
            r = math.radians(v[0])
            cs, sn = math.cos(r), math.sin(r)
            cx, cy = (v[1], v[2]) if len(v) > 2 else (0, 0)
            t = (cs, sn, -sn, cs, cx - cs * cx + sn * cy, cy - sn * cx - cs * cy)
        elif name == 'skewX':
            t = (1, 0, math.tan(math.radians(v[0])), 1, 0, 0)
        else:
            t = (1, math.tan(math.radians(v[0])), 0, 1, 0, 0)
        m = compose(m, t)
    return m


def compose(m, t):
    """m then t applied inside it: the matrix of `m t` in SVG's order."""
    a, b, c, d, e, f = m
    A, B, C, D, E, F = t
    return (a * A + c * B, b * A + d * B, a * C + c * D, b * C + d * D, a * E + c * F + e, b * E + d * F + f)


def apply(m, pts):
    a, b, c, d, e, f = m
    return [(a * x + c * y + e, b * x + d * y + f) for x, y in pts]


def element_rings(el, steps=8):
    """([points], closed, vertices) rings of a shape element in its own coordinates."""
    tag = etree.QName(el).localname
    f = lambda k, d=0.0: float(el.get(k) or d)
    if tag == 'path':
        return path_rings(el.get('d', ''), steps)
    if tag in ('polygon', 'polyline'):
        v = [float(t) for t in re.findall(_NUM, el.get('points', ''))]
        pts = list(zip(v[0::2], v[1::2]))
        return [(pts, tag == 'polygon', len(pts))] if len(pts) >= 2 else []
    if tag == 'line':
        return [([(f('x1'), f('y1')), (f('x2'), f('y2'))], False, 2)]
    if tag in ('rect', 'use'):
        x, y, w, h = f('x'), f('y'), f('width'), f('height')
        if not w or not h:
            return [([(x, y), (x, y)], False, 1)]
        return [([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], True, 4)]
    if tag in ('circle', 'ellipse'):
        cx, cy = f('cx'), f('cy')
        rx, ry = (f('r'), f('r')) if tag == 'circle' else (f('rx'), f('ry'))
        n = 4 * steps
        return [([(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)],
                 True, 1)]
    return []


def even_odd(rings):
    geom = Polygon()
    for pts in rings:
        if len(pts) >= 3:
            geom = geom.symmetric_difference(shapely.make_valid(Polygon(pts)))
    return shapely.make_valid(geom)


def join_pieces(pieces):
    """Open pieces of outlines as rings: each end joined to the nearest end still free (its own piece's other end
    too), the nearest pairs first, so a gap at a door is bridged there and not by closing each piece on itself."""
    ends = [(i, e, p[e]) for i, p in enumerate(pieces) for e in (0, -1)]
    pairs = sorted((math.dist(a[2], b[2]), n, m) for n, a in enumerate(ends) for m, b in enumerate(ends[:n]))
    mate = {}
    for _, n, m in pairs:
        if n not in mate and m not in mate:
            mate[n], mate[m] = m, n
    rings, seen = [], set()
    for first in range(len(pieces)):
        ring, i, e = [], first, 0
        while i not in seen:
            seen.add(i)
            ring += list(pieces[i]) if e == 0 else list(pieces[i])[::-1]
            n = mate[2 * i + (1 if e == 0 else 0)]        # from this piece's far end to its mate
            i, e = n // 2, (0 if n % 2 == 0 else -1)
        if ring:
            rings.append(ring)
    return rings


def outline_polygon(it):
    """The inside of an outline drawn open at its doors: its closed rings, and its open pieces joined end to end."""
    rings = join_pieces([pts for pts, closed in it.rings if not closed and len(pts) >= 2])
    return shapely.make_valid(shapely.union_all(
        [it.area] + [shapely.make_valid(Polygon(r)) for r in rings if len(r) >= 3]))


def line_of(pts, closed):
    pts = list(pts)
    if closed and pts[0] != pts[-1]:
        pts.append(pts[0])
    return LineString(pts) if len(pts) >= 2 else None


def fmt(v):
    v = round(float(v), 2)
    return str(int(v)) if v == int(v) else f'{v:g}'


def fmt_box(b):
    return ' '.join(fmt(v) for v in b)


def local(el):
    return etree.QName(el).localname if isinstance(el.tag, str) else None


# ---- documents ---------------------------------------------------------------------------------------------------------

class Item:
    """A drawn element in px: id, tag, layer, area_id (top-level group), parent (a nested group with an id: a flight), rings
    [(points, closed)], vertices, `lines` (its rings as lines) and `area` (the polygon of a filled closed shape)."""

    def __init__(self, doc, el, layer, parent, m):
        self.doc, self.el, self.layer, self.parent = doc, el, layer, parent
        self.id, self.tag = el.get('id'), local(el)
        self.cls = (el.get('class') or '').split()
        try:
            raw = element_rings(el)
        except ValueError as e:
            raw, self.error = [], str(e)
        else:
            self.error = None
        self.rings = [(apply(m, pts), closed) for pts, closed, _ in raw]
        self.vertices = sum(n for _, _, n in raw)
        self.lines = [g for g in (line_of(p, c) for p, c in self.rings) if g is not None and g.length > 0]
        filled = (self.tag in ('use', 'rect', 'circle', 'ellipse', 'polygon')
                  or any(c.startswith('rm-f-') for c in self.cls) or layer in AREA_LAYERS or FLOOR_LAYER.match(layer))
        closed = [p for p, c in self.rings if c]
        self.filled = filled and bool(closed)
        self.area = even_odd(closed) if self.filled else Polygon()
        self.geom = shapely.union_all([self.area, *self.lines]) if (self.lines or not self.area.is_empty) else Point(
            self.rings[0][0][0]) if self.rings else Point()

    @property
    def name(self):
        if self.id:
            return self.id
        same = [it for it in self.doc.items if it.parent == self.parent and it.area_id == self.area_id]
        return f'{self.parent or self.area_id or ""}/<{self.tag}>#{same.index(self) + 1}'

    def bounds(self):
        return tuple(round(v, 1) for v in self.geom.bounds) if not self.geom.is_empty else None

    def row(self, points=False):
        out = {'id': self.id, 'element': self.tag, 'layer': self.layer, 'area': self.area_id, 'file': self.doc.label,
               'bounds': self.bounds(), 'points': self.vertices}
        if self.parent:
            out['group'] = self.parent
        if points:
            out['coords'] = [[[round(x, 2), round(y, 2)] for x, y in pts] for pts, _ in self.rings]
        return out

    area_id = None


def unseen(el):
    """Whether it is one of map.svg's hidden groups, the same shapes again for the addon (SPEC 41), or a shape that an editor removed
    (SPEC 50): nothing to look at."""
    return el.get('data-for') == 'addon' or el.get('data-by-hand') == 'removed'


class Doc:
    """An SVG read in px: its items in document order, and its area groups."""

    def __init__(self, path, label=None):
        self.path, self.label = path, label or path
        try:
            self.tree = etree.parse(path, etree.XMLParser(resolve_entities=False, no_network=True,
                                                          remove_blank_text=False))
        except (OSError, etree.XMLSyntaxError) as e:
            raise Wrong(f'{path}: {e}')
        self.root = self.tree.getroot()
        vb = [float(t) for t in re.findall(_NUM, self.root.get('viewBox', ''))]
        self.k = SIZE / vb[2] if len(vb) == 4 and vb[2] else 1.0
        self.px = abs(self.k - 1) < 1e-9
        self.kind = 'decor' if os.path.basename(path).startswith('decor') else 'drawing'
        tops = [g for g in self.root if local(g) == 'g']
        self.layered = any(FLOOR_LAYER.match(g.get('id') or '') or (g.get('id') or '') in DRAWING_LAYERS + DECOR_LAYERS
                           + DECOR_DROPPED for g in tops)
        self.areas = [] if self.layered else [g.get('id') for g in tops if g.get('id')]
        self.items, self.by_id = [], {}
        for el in self.root.iter():
            if isinstance(el.tag, str) and el.get('id') and not any(unseen(a) for a in (el, *el.iterancestors())):
                self.by_id.setdefault(el.get('id'), el)
        self._walk(self.root, (self.k, 0.0, 0.0, self.k, 0.0, 0.0), None, None, None)

    def _walk(self, node, m, area, layer, parent):
        for el in node:
            tag = local(el)
            if tag in (None, 'defs', 'desc', 'title', 'metadata', 'style', 'symbol') or unseen(el):
                continue
            mm = compose(m, transform_matrix(el.get('transform'))) if el.get('transform') else m
            lay = el.get('data-layer') or layer
            if tag == 'g':
                if node is self.root:
                    if self.layered:
                        self._walk(el, mm, el.get('data-area'), el.get('id'), None)
                    else:
                        self._walk(el, mm, el.get('id'), None, None)
                else:
                    self._walk(el, mm, area, lay, el.get('id') or parent)
                continue
            if tag not in SHAPES:
                continue
            if lay is None:
                lay = self.default_layer(el)
            it = Item(self, el, lay, parent, mm)
            it.area_id = el.get('data-area') or area
            self.items.append(it)

    def default_layer(self, el):
        if self.kind == 'decor':
            return 'decorations'
        filled = any(c.startswith('rm-f-') for c in (el.get('class') or '').split())
        piece = re.match(r'floor-(t[0-9a-f]+(x\d+)?|\d+)(\.\d+)*$', el.get('id') or '')      # as layout.PIECE
        return 'floor-L0' if filled or piece else 'walls'

    def item(self, ident):
        for it in self.items:
            if it.id == ident:
                return it
        return None

    def floor(self, which):
        """The union of the floors of a layer: L<k> or floor-L<k>, rooms (interiors), context, or all."""
        which = which.strip()
        if re.fullmatch(r'L\d+', which):
            which = 'floor-' + which
        if which == 'all':
            want = lambda lay: bool(FLOOR_LAYER.match(lay)) or lay in ('interiors', 'context')
        elif which in ('rooms', 'interiors'):
            want = lambda lay: lay == 'interiors'
        elif which == 'context' or FLOOR_LAYER.match(which):
            want = lambda lay: lay == which
        else:
            raise Wrong(f'floor {which}: give L0, L1, ... (or floor-L0), rooms, context or all')
        return shapely.union_all([it.area for it in self.items if want(it.layer) and not it.area.is_empty])

    def layers(self):
        return sorted({it.layer for it in self.items})


# ---- files ---------------------------------------------------------------------------------------------------------------

def find(name, base=None):
    """A file named on the command line: from the current folder, else beside this file."""
    for p in (name, os.path.join(base or HERE, name)):
        if os.path.exists(p):
            return os.path.abspath(p)
    raise Wrong(f'{name}: no such file here or in {base or HERE}')


def placed(name, base=None):
    """out/<name>, else <name>, beside this file; None when neither is there."""
    base = base or HERE
    for p in (os.path.join(base, 'out', name), os.path.join(base, name)):
        if os.path.exists(p):
            return p
    return None


def role(base=None):
    p = os.path.join(base or HERE, 'MANIFEST.txt')
    if os.path.exists(p):
        with open(p, encoding='utf-8') as fh:
            for line in fh:
                if line.startswith('# role: '):
                    return line.split()[2]
    return None


def show_path(p):
    rel = os.path.relpath(p, HERE).replace(os.sep, '/')       # with /: Git Bash on Windows takes \ for something else
    return rel if not rel.startswith('..') else p


def docs(a, names=('drawing.svg', 'decor.svg')):
    if a.file:
        return [Doc(find(f), f) for f in a.file]
    paths = [p for p in (placed(n) for n in names) if p]
    if not paths:
        raise Wrong(f'no {" or ".join(names)} beside {HERE}: give the files with -f')
    return [Doc(p, show_path(p)) for p in paths]


def drawing(a):
    if a.file:
        return Doc(find(a.file[0]), a.file[0])
    return docs(a, ('drawing.svg',))[0]


def px_per_yalm(path):
    """From frame.json beside the file or beside this file (px_per_yalm, or `s` map units a yalm times 4)."""
    for d in (os.path.dirname(os.path.abspath(path)), os.path.dirname(os.path.dirname(os.path.abspath(path))), HERE):
        p = os.path.join(d, 'frame.json')
        if os.path.exists(p):
            with open(p, encoding='utf-8') as fh:
                fr = json.load(fh)
            if fr.get('px_per_yalm'):
                return float(fr['px_per_yalm'])
            if fr.get('s'):
                return float(fr['s']) * 4
    return 3.2


def writable(path):
    """Edits go only to a file in an out/ folder."""
    p = os.path.abspath(path)
    if os.path.basename(os.path.dirname(p)) != 'out':
        raise Wrong(f'{show_path(p)} is not in an out/ folder: edits go only to your own outputs, never a placed '
                    'input. Copy it into out/ first')
    return p


def edit_target(a):
    if a.file:
        return writable(find(a.file[0]))
    r = role()
    name = {'cartographer': 'drawing.svg', 'decorator': 'decor.svg'}.get(r)
    if name is None:
        raise Wrong('which file? give it with -f out/<file> (this sandbox has no output SVG of its own)')
    p = os.path.join(HERE, 'out', name)
    if not os.path.exists(p):
        raise Wrong(f'out/{name} is not there yet: copy {name} into out/ and edit that')
    return p


def save(doc):
    """Replace the file whole: written beside it, then renamed over it (a hardlinked original is untouched)."""
    if not doc.px:
        raise Wrong(f'{doc.label} is not in px (its viewBox is not 0 0 2048 2048): edit only your px outputs')
    data = etree.tostring(doc.root, encoding='unicode')
    folder = os.path.dirname(doc.path)
    fd, tmp = tempfile.mkstemp(dir=folder, prefix='.svgq-', suffix='.tmp')
    try:
        with os.fdopen(fd, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(data if data.endswith('\n') else data + '\n')
        os.replace(tmp, doc.path)
    except BaseException:
        if os.path.exists(tmp):
            os.remove(tmp)
        raise


# ---- output --------------------------------------------------------------------------------------------------------------

def of_original(check):
    """What `check` says of the approved original of an alternate, by its own data (original.json, SPEC 46); None on any other map."""
    p = os.path.join(HERE, 'original.json')
    if not os.path.exists(p):
        return None
    with open(p, encoding='utf-8') as fh:
        return json.load(fh).get(check)


def too(rows, check, same):
    """Marks each row that the original has too, by `same`(row, one of the original's rows). Returns (the others, the marked)."""
    was = of_original(check) or []
    for r in rows:
        if any(same(r, o) for o in was):
            r['original'] = True
    return [r for r in rows if not r.get('original')], [r for r in rows if r.get('original')]


def near(a, b, px=3.0):
    return math.dist(a, b) <= px


TOO = 'the approved original has too'


def emit(a, data, text):
    if a.json:
        print(json.dumps(data, indent=1, ensure_ascii=False))
    else:
        for line in text:
            print(line)


def row_text(r):
    flight = f' (in {r["group"]})' if r.get('group') else ''
    b = fmt_box(r['bounds']) if r['bounds'] else '-'
    return (f'{r["id"] or "(no id)"}  <{r["element"]}>  {r["layer"]}  {r["area"] or "-"}{flight}  '
            f'bounds {b}  {r["points"]} pts')


def coords_text(r, most=None):
    out = []
    for ring in r['coords']:
        pts = ring if most is None else ring[:most]
        more = f' ... ({len(ring) - most} more)' if most is not None and len(ring) > most else ''
        out.append('    ' + ' '.join(f'{fmt(x)},{fmt(y)}' for x, y in pts) + more)
    return out


def layer_match(layer, wanted):
    if not wanted:
        return True
    for w in wanted:
        if layer == w or (w == 'floor' and FLOOR_LAYER.match(layer)) or (re.fullmatch(r'L\d+', w) and layer == 'floor-' + w):
            return True
    return False


# ---- list, show, at, floor -----------------------------------------------------------------------------------------------

def cmd_list(a):
    wanted = [w for x in (a.layer or []) for w in x.split(',') if w]
    q = box(*a.box) if a.box else None
    rows = []
    for d in docs(a):
        for it in d.items:
            if not layer_match(it.layer, wanted) or (a.area and it.area_id != a.area):
                continue
            if q is not None and not it.geom.intersects(q):
                continue
            rows.append(it.row(points=a.points))
    text = []
    for r in rows:
        text.append(f'{r["file"]}: {row_text(r)}')
        if a.points:
            text += coords_text(r)
    text.append(f'{len(rows)} elements' + (f' in {fmt_box(a.box)}' if a.box else ''))
    emit(a, rows, text)


def cmd_show(a):
    out, text, missing = [], [], []
    ds = docs(a)
    for ident in a.ids:
        hit = False
        for d in ds:
            el = d.by_id.get(ident)
            if el is None:
                continue
            hit = True
            attrs = {etree.QName(k).localname if k != XLINK else 'href': v for k, v in el.attrib.items()}
            items = [it for it in d.items if it.el is el or el in it.el.iterancestors()]
            geom = shapely.union_all([it.geom for it in items]) if items else Point()
            r = {'id': ident, 'file': d.label, 'element': local(el), 'attributes': attrs,
                 'bounds': [round(v, 1) for v in geom.bounds] if not geom.is_empty else None}
            if local(el) == 'g':
                r['children'] = [it.name for it in items]
            else:
                it = items[0]
                r.update(layer=it.layer, area=it.area_id, points=it.vertices,
                         coords=[[[round(x, 2), round(y, 2)] for x, y in pts] for pts, _ in it.rings],
                         length=round(sum(g.length for g in it.lines), 1), area_px2=round(it.area.area, 1))
                if it.parent:
                    r['group'] = it.parent
                if it.error:
                    r['error'] = it.error
            out.append(r)
            text.append(f'{d.label}: {ident}  <{r["element"]}>' + (f'  {r.get("layer")}  {r.get("area") or "-"}'
                                                                   if 'layer' in r else ''))
            text.append(f'  bounds {fmt_box(r["bounds"]) if r["bounds"] else "-"}' +
                        (f', length {r["length"]} px, area {r["area_px2"]} px², {r["points"]} pts' if 'layer' in r else ''))
            for k, v in attrs.items():
                text.append(f'  {k}="{v}"' if len(v) < 400 else f'  {k}="{v[:400]}..." ({len(v)} characters)')
            if 'children' in r:
                text.append(f'  {len(r["children"])} elements: {", ".join(r["children"])}')
            elif not d.px:
                text.append('  in px:')
                text += coords_text(r)
        if not hit:
            missing.append(ident)
    if missing:
        raise Wrong(f'no element {", ".join(missing)} in {", ".join(d.label for d in ds)}')
    emit(a, out, text)


def cmd_at(a):
    p = Point(a.x, a.y)
    rows = []
    for d in docs(a):
        for it in d.items:
            dist = it.geom.distance(p)
            if dist <= a.r or (d.kind == 'decor' and enclosure(it).covers(p)):
                r = it.row()
                r['distance'] = round(dist, 2)
                r['inside'] = bool(enclosure(it).covers(p)) if d.kind == 'decor' else bool(
                    not it.area.is_empty and it.area.covers(p))
                rows.append(r)
    rows.sort(key=lambda r: (r['distance'], not r['inside']))
    text = [f'{r["file"]}: {r["distance"]:g} px{" (inside)" if r["inside"] else ""}  {row_text(r)}' for r in rows]
    text.append(f'{len(rows)} elements within {a.r:g} px of {fmt(a.x)},{fmt(a.y)}')
    emit(a, rows, text)


def enclosure(it):
    """What an element encloses: its filled area, else (a decor shape: a landmark's outline, a ring of planters) the
    inside of its closed rings."""
    if not it.area.is_empty:
        return it.area
    if not hasattr(it, '_enclosed'):
        it._enclosed = even_odd([p for p, c in it.rings if c])
    return it._enclosed


def cmd_floor(a):
    d = drawing(a)
    g = d.floor(a.layer)
    if a.simplify:
        g = g.simplify(a.simplify)
    g = shapely.set_precision(g, 0.01) if not g.is_empty else g
    if a.json:
        print(json.dumps({'type': 'Feature', 'properties': {'layer': a.layer, 'file': d.label, 'area_px2':
                                                            round(g.area, 1), 'bounds': [round(v, 1) for v in g.bounds]
                                                            if not g.is_empty else None},
                          'geometry': mapping(g)}))
    else:
        print(shapely.to_wkt(g, rounding_precision=2, trim=True))


# ---- edits -----------------------------------------------------------------------------------------------------------------

def _remove(el):
    """Take an element out with its line: the whitespace before it goes, the tail after it stays."""
    parent, prev = el.getparent(), el.getprevious()
    tail = el.tail
    if prev is not None:
        prev.tail = (prev.tail or '') if tail is None else tail
    else:
        parent.text = tail if tail is not None else parent.text
    parent.remove(el)


BULK = 5                    # ids removed at once that no open finding names, past which `rm` warns


def named_in_findings(base=None):
    """The element ids the open findings beside this file name (findings.json); an empty set without one."""
    p = os.path.join(base or HERE, 'findings.json')
    try:
        with open(p, encoding='utf-8') as fh:
            doc = json.load(fh)
    except (OSError, ValueError):
        return set()
    return {i for f in doc.get('findings', []) if isinstance(f, dict) and f.get('status', 'open') == 'open'
            for i in (f.get('ids') or []) if isinstance(i, str)}


def cmd_rm(a):
    path = edit_target(a)
    d = Doc(path, show_path(path))
    missing = [i for i in a.ids if i not in d.by_id]
    if missing:
        raise Wrong(f'no element {", ".join(missing)} in {d.label}: nothing removed')
    for i in a.ids:
        _remove(d.by_id[i])
    save(d)
    named = named_in_findings()
    unnamed = [i for i in a.ids if i not in named]
    text = [f'{d.label}: removed {", ".join(a.ids)}']
    out = {'file': d.label, 'removed': a.ids}
    if len(unnamed) > BULK:     # 235's batches of 39 and 45 took real walls with them (2026-12-20)
        out['warning'] = (f'{len(unnamed)} of them named in no open finding: a removal in bulk takes real walls with it. '
                          'Look at each in the preview; `svgq diff` lists them, `svgq add` puts one back.')
        text.insert(0, f'WARNING: {out["warning"]}')          # first, so no head or tail hides it (2026-12-21)
    emit(a, out, text)


def cmd_set(a):
    path = edit_target(a)
    d = Doc(path, show_path(path))
    el = d.by_id.get(a.id)
    if el is None:
        raise Wrong(f'no element {a.id} in {d.label}: nothing set')
    changes = []
    for kv in a.pairs:
        if '=' not in kv:
            raise Wrong(f'{kv!r}: give KEY=VALUE (points="x,y x,y ...", d="M..", class=..., KEY= to remove one)')
        k, v = kv.split('=', 1)
        v = v.strip().strip('"\'')
        if k == 'd' and v:
            try:
                path_commands(v)
            except ValueError as e:
                raise Wrong(f'd: {e}')
        if k == 'points' and v:
            nums = re.findall(_NUM, v)
            if len(nums) < 4 or len(nums) % 2 or re.sub(_NUM, '', v).strip(' ,\t\n'):
                raise Wrong(f'points: give x,y pairs, at least two: {v[:60]!r}')
        if k == 'id' and v in d.by_id and d.by_id[v] is not el:
            raise Wrong(f'id {v} is taken in {d.label}')
        changes.append((k, v))
    for k, v in changes:
        name = XLINK if k in ('href', 'xlink:href') and el.get(XLINK) is not None else k
        if v == '':
            el.attrib.pop(name, None)
        else:
            el.set(name, v)
    save(d)
    emit(a, {'file': d.label, 'id': a.id, 'set': dict(changes)},
         [f'{d.label}: {a.id}: ' + ', '.join(f'{k}={v!r}' if v else f'{k} removed' for k, v in changes)])


PIECE_ID = re.compile(r'(floor|wall|ledge)-(t[0-9a-f]+(x\d+)?|\d+)(\.\d+)*$')     # as layout.PIECE
KEPT_LAYERS = ('doors', 'buildings', 'decorations', 'stairs', 'water')   # as layout: not the cartographer's, kept as is


def compose_refuses(d, el):
    """What compose's reading of an area layout (layout.from_px) would refuse in a piece added to an area group of a px
    drawing: its id, its data-layer, a group. [] for decor and the older layered files."""
    if d.kind != 'drawing' or d.layered or not d.px:
        return []
    name, layer = el.get('id') or f'a <{local(el)}> with no id', el.get('data-layer')
    out = []
    if local(el) == 'g':
        out.append(f'{name}: an area group holds its pieces themselves, no groups')
    if layer in KEPT_LAYERS:
        return out
    if not PIECE_ID.match(el.get('id') or ''):
        out.append(f'{name}: name a piece by its kind and a number (floor-149, wall-388, ledge-232) or keep a traced '
                   f'line\'s id (wall-t3f9a, cut: wall-t3f9a.1)')
    if layer is not None and not (FLOOR_LAYER.match(layer) or layer in DRAWING_LAYERS):
        out.append(f'{name}: data-layer is floor-L0, floor-L1, ..., context or interiors for a floor, walls or '
                   f'walls-hidden for a wall or ledge, slopes for the line north of a gradual slope, not {layer}')
    if (layer == 'slopes') != ('rm-s-slope' in (el.get('class') or '').split()):
        out.append(f'{name}: the line north of a gradual slope has data-layer="slopes" and the class rm-s-slope; a wall or ledge has neither')
    for x in el.iter():
        if x is not el and isinstance(x.tag, str) and x.get('data-layer'):
            out.append(f'{name}: data-layer goes on the element directly in the area group')
            break
    return out


def cmd_add(a):
    path = edit_target(a)
    d = Doc(path, show_path(path))
    group = d.by_id.get(a.area)
    if group is None or local(group) != 'g':
        raise Wrong(f'no group {a.area} in {d.label}: name the area (or flight) group it goes in')
    try:
        el = etree.fromstring(f'<g xmlns="{NS}" xmlns:xlink="http://www.w3.org/1999/xlink">{a.xml}</g>')
    except etree.XMLSyntaxError as e:
        raise Wrong(f'the element does not parse: {e}')
    new = [c for c in el if isinstance(c.tag, str)]
    if not new:
        raise Wrong('no element given')
    inner = [x for c in new for x in c.iter() if isinstance(x.tag, str)]
    if any(re.fullmatch(r'([a-z]+-)?auto', x.get('id') or '') for x in inner):
        extension('svgedit').auto_ids(d, path, inner)
    for c in new:
        for x in c.iter():
            if x.get('id') in d.by_id:
                raise Wrong(f'id {x.get("id")} is taken in {d.label}')
    bad = [why for c in new for why in compose_refuses(d, c)]
    if bad:
        raise Wrong(f'compose would refuse it: {"; ".join(bad)}')
    after = d.by_id.get(a.after) if a.after else None
    if a.after and (after is None or after.getparent() is not group):
        raise Wrong(f'--after {a.after}: no such element in {a.area}')
    kids = [c for c in group if isinstance(c.tag, str)]
    indent = (group.text if not kids or kids[0].getprevious() is None else kids[0].getprevious().tail) or '\n  '
    if after is not None:
        pos, closing = list(group).index(after) + 1, after.tail
        after.tail = indent
    else:
        pos, last = len(group), (group[-1] if len(group) else None)
        closing = (last.tail if last is not None else group.text) or '\n'
        if last is not None:
            last.tail = indent
        else:
            group.text = indent
    for n, c in enumerate(new):
        c.tail = closing if n == len(new) - 1 else indent
        group.insert(pos + n, c)
    dry = getattr(a, 'dry_run', False)             # measure.py --into calls this with its own arguments
    if not dry:
        save(d)
    emit(a, {'file': d.label, 'would_add' if dry else 'added': [c.get('id') for c in new], 'area': a.area},
         [f'{d.label}: {"would add" if dry else "added"} {", ".join(c.get("id") or "<" + local(c) + ">" for c in new)} to {a.area}'])


# ---- lint ------------------------------------------------------------------------------------------------------------------

def exit_points(path):
    """Exit anchors from exits.json and zone lines and doors from features.geojson beside the drawing or this file."""
    pts = []
    for d in (os.path.dirname(os.path.abspath(path)), os.path.dirname(os.path.dirname(os.path.abspath(path))), HERE):
        p = os.path.join(d, 'exits.json')
        if os.path.exists(p):
            with open(p, encoding='utf-8') as fh:
                for e in json.load(fh).get('exits', []):
                    m = (e.get('anchor') or {}).get('map')
                    if m:
                        pts.append(('exit', e.get('id'), Point(m)))
            break
    for d in (os.path.dirname(os.path.abspath(path)), os.path.dirname(os.path.dirname(os.path.abspath(path))), HERE):
        p = os.path.join(d, 'features.geojson')
        if os.path.exists(p):
            from shapely.geometry import shape
            with open(p, encoding='utf-8') as fh:
                fc = json.load(fh)
            px = fc.get('units') == 'px' or os.path.exists(os.path.join(d, 'MANIFEST.txt'))
            for f in fc.get('features', []):
                kind = (f.get('properties') or {}).get('kind')
                if kind in ('zone_line', 'door') and f.get('geometry'):
                    g = shape(f['geometry'])
                    if not px:
                        g = shapely.affinity.scale(g, 4, 4, origin=(0, 0))
                    pts.append((kind, f.get('id') or f['properties'].get('id'), g))
            break
    return pts


def lint(d, join=3.0, gap=None, opening=None, stub=None, width=None, min_area=None, near=None,
         hidden=False):
    """Findings [{kind, ids, at, size, text}] of a drawing in px; the thresholds default to yalm from frame.json."""
    Y = px_per_yalm(d.path)
    gap = 2 * Y if gap is None else gap
    opening = 8 * Y if opening is None else opening
    stub = 2 * Y if stub is None else stub
    width = Y if width is None else width
    min_area = 4 * Y * Y if min_area is None else min_area
    near = 6 * Y if near is None else near
    kinds = ('walls', 'walls-hidden') if hidden else ('walls',)
    walls = [(it, ln) for it in d.items if it.layer in kinds for ln in it.lines]
    out, stubs = [], set()
    for it in {id(i): i for i, _ in walls}.values():
        ln = sum(g.length for g in it.lines)
        if ln < stub:
            stubs.add(id(it))
            c = it.geom.centroid
            out.append({'kind': 'stub', 'ids': [it.name], 'at': [round(c.x, 1), round(c.y, 1)], 'size': round(ln, 1),
                        'text': f'{it.name}: a wall {ln:.1f} px long (under {stub:.1f})'})
    tree = shapely.STRtree([ln for _, ln in walls])
    ends = []                                   # (item, point, its line index)
    for k, (it, ln) in enumerate(walls):
        if ln.is_ring or id(it) in stubs:
            continue
        for p in (Point(ln.coords[0]), Point(ln.coords[-1])):
            ends.append((it, p, k))
    floors = [it for it in d.items if it.layer in AREA_LAYERS[:2] or FLOOR_LAYER.match(it.layer)]
    floor_edges = [(it, it.area.boundary) for it in floors if not it.area.is_empty]
    extras = exit_points(d.path)                # exits, zone lines and door features: the data, not the drawing
    free = []
    for it, p, k in ends:
        others = [j for j in tree.query(p.buffer(max(gap, join) + 1e-6)) if j != k]
        dist = min((walls[j][1].distance(p) for j in others), default=math.inf)
        own, excl = walls[k][1], 3 * max(gap, join)
        if own.length > 2 * excl:           # its own line, away from this end, may meet it (a loop drawn open)
            start = p.equals(Point(own.coords[0]))
            far = shapely.ops.substring(own, excl, own.length) if start else shapely.ops.substring(own, 0, own.length - excl)
            dist = min(dist, far.distance(p))
        if dist <= join:
            continue
        if dist <= gap:
            j = min(others, key=lambda j: walls[j][1].distance(p)) if others else k
            pair = sorted({it.name, walls[j][0].name})
            if any(f['kind'] == 'gap' and f['ids'] == pair and Point(f['at']).distance(p) <= gap for f in out):
                continue                            # the other end of the same near miss
            out.append({'kind': 'gap', 'ids': sorted({it.name, walls[j][0].name}), 'at': [round(p.x, 1), round(p.y, 1)],
                        'size': round(dist, 1), 'text': f'{it.name} ends {dist:.1f} px from {walls[j][0].name}: they '
                        f'nearly meet (join them, or open it to a door\'s width)'})
            continue
        free.append((it, p, k))
    for n, (it, p, k) in enumerate(free):
        partner = min(((q.distance(p), other) for m, (other, q, kk) in enumerate(free) if m != n and kk != k),
                      default=(math.inf, None), key=lambda t: t[0])
        if partner[0] <= opening:
            continue
        why = next((f'{kind} {name}' for kind, name, g in extras if g.distance(p) <= near), None)
        if why is None:
            seams = {f.name for f, edge in floor_edges if edge.distance(p) <= 2 * join}
            if len(seams) >= 2:
                why = 'floor seam ' + ' / '.join(sorted(seams))
        if why is None:
            out.append({'kind': 'loose end', 'ids': [it.name], 'at': [round(p.x, 1), round(p.y, 1)],
                        'size': round(partner[0], 1) if partner[1] is not None else None,
                        'text': f'{it.name}: a free end at {fmt(p.x)},{fmt(p.y)}, no other wall within '
                        f'{opening:.0f} px and no exit, door or walkway join near it'})
    for it in floors:
        if it.area.is_empty:
            continue
        for part in getattr(it.area, 'geoms', [it.area]):
            if part.area < min_area:
                c = part.representative_point()
                out.append({'kind': 'sliver', 'ids': [it.name], 'at': [round(c.x, 1), round(c.y, 1)],
                            'size': round(part.area, 1), 'text': f'{it.name}: a floor piece of {part.area:.1f} px² '
                            f'(under {min_area:.0f})'})
                continue
            thin = part.difference(part.buffer(-width / 2, join_style='mitre').buffer(width / 2 + 0.01,
                                                                                    join_style='mitre'))
            for t in getattr(thin, 'geoms', [thin]):
                if t.geom_type != 'Polygon' or t.area < width * width * 2:
                    continue
                c = t.representative_point()
                b = t.bounds
                out.append({'kind': 'sliver', 'ids': [it.name], 'at': [round(c.x, 1), round(c.y, 1)],
                            'size': round(t.area, 1), 'bounds': [round(v, 1) for v in b],
                            'text': f'{it.name}: a part narrower than {width:.1f} px, {t.area:.1f} px² in '
                            f'{fmt_box(b)}'})
    order = {'gap': 0, 'loose end': 1, 'stub': 2, 'sliver': 3}
    out.sort(key=lambda f: (order[f['kind']], f['at'][1], f['at'][0]))
    return out


def cmd_lint(a):
    d = drawing(a)
    found = lint(d, join=a.join, gap=a.gap, opening=a.opening, stub=a.stub, width=a.width, min_area=a.min_area,
                 hidden=a.hidden)
    new, old = too(found, 'lint', lambda f, o: f['kind'] == o['kind'] and near(f['at'], o['at']))
    text = [f'{f["kind"]}: {f["text"]}  at {fmt(f["at"][0])},{fmt(f["at"][1])}' for f in new]
    text += [f'{f["kind"]} {TOO}: {f["text"]}  at {fmt(f["at"][0])},{fmt(f["at"][1])}' for f in old]
    counts = {}
    for f in new:
        counts[f['kind']] = counts.get(f['kind'], 0) + 1
    text.append(f'{d.label}: ' + (', '.join(f'{v} {k}{"s" if v > 1 else ""}' for k, v in counts.items()) or 'nothing found')
                + (f' but {len(old)} {TOO}' if old and not new else f'; {len(old)} more {TOO}' if old else ''))
    emit(a, found, text)


# ---- diff ------------------------------------------------------------------------------------------------------------------

def signature(it):
    return (it.tag, it.layer, tuple((closed, *(round(c, 2) for p in pts for c in p)) for pts, closed in it.rings))


# An element's attributes that `diff` compares as its shape and its layer.
SHAPE = {'d', 'points', 'x', 'y', 'x1', 'y1', 'x2', 'y2', 'cx', 'cy', 'r', 'rx', 'ry', 'width', 'height', 'transform', 'data-layer'}


def diff(old, new):
    """{added, removed, changed, anonymous} between two Docs: elements by id, with their bounds; a changed one says what
    changed (geometry: bounds before and after and how far it moved; class, layer, area, other attributes)."""
    oi = {it.id: it for it in old.items if it.id}
    ni = {it.id: it for it in new.items if it.id}
    out = {'old': old.label, 'new': new.label, 'added': [], 'removed': [], 'changed': []}
    for i in ni:
        if i not in oi:
            out['added'].append({'id': i, 'layer': ni[i].layer, 'area': ni[i].area_id, 'bounds': ni[i].bounds()})
    for i in oi:
        if i not in ni:
            out['removed'].append({'id': i, 'layer': oi[i].layer, 'area': oi[i].area_id, 'bounds': oi[i].bounds()})
    for i in oi:
        if i not in ni:
            continue
        a, b = oi[i], ni[i]
        what = []
        if signature(a) != signature(b):
            ga, gb = a.geom, b.geom
            far = round(ga.hausdorff_distance(gb), 1) if not ga.is_empty and not gb.is_empty else None
            what.append({'what': 'geometry', 'before': a.bounds(), 'after': b.bounds(), 'moved_px': far,
                         'points': [a.vertices, b.vertices],
                         'closed': [sum(c for _, c in x.rings) for x in (a, b)]})
        for k in ('layer', 'area_id'):
            if getattr(a, k) != getattr(b, k):
                what.append({'what': k.replace('_id', ''), 'before': getattr(a, k), 'after': getattr(b, k)})
        for k in sorted(set(a.el.attrib) | set(b.el.attrib)):
            if k not in SHAPE and a.el.get(k) != b.el.get(k):
                what.append({'what': etree.QName(k).localname, 'before': a.el.get(k), 'after': b.el.get(k)})
        if a.parent != b.parent:
            what.append({'what': 'group', 'before': a.parent, 'after': b.parent})
        if what:
            out['changed'].append({'id': i, 'layer': b.layer, 'area': b.area_id, 'changes': what})
    sa = [signature(it) for it in old.items if not it.id]
    sb = [signature(it) for it in new.items if not it.id]
    gone = [s for s in sa if s not in sb]
    came = [s for s in sb if s not in sa]
    out['anonymous'] = {'removed': len(gone), 'added': len(came)}
    groups = lambda doc: {g.get('id') for g in doc.root.iter() if local(g) == 'g' and g.get('id')}
    out['groups'] = {'added': sorted(groups(new) - groups(old)), 'removed': sorted(groups(old) - groups(new))}
    return out


def label_diff(old, new):
    oi = {lab.get('id'): lab for lab in old}
    ni = {lab.get('id'): lab for lab in new}
    out = {'added': [i for i in ni if i not in oi], 'removed': [i for i in oi if i not in ni], 'changed': []}
    for i in oi:
        if i in ni and oi[i] != ni[i]:
            keys = sorted(k for k in set(oi[i]) | set(ni[i]) if oi[i].get(k) != ni[i].get(k))
            out['changed'].append({'id': i, 'keys': keys})
    return out


def diff_text(r):
    t = [f'{r["old"]} -> {r["new"]}']
    for x in r['added']:
        t.append(f'  added    {x["id"]}  {x["layer"]}  {x["area"] or "-"}  bounds {fmt_box(x["bounds"]) if x["bounds"] else "-"}')
    for x in r['removed']:
        t.append(f'  removed  {x["id"]}  {x["layer"]}  {x["area"] or "-"}  bounds {fmt_box(x["bounds"]) if x["bounds"] else "-"}')
    for x in r['changed']:
        parts = []
        for c in x['changes']:
            if c['what'] == 'geometry':
                parts.append(f'moved {c["moved_px"]} px, bounds {fmt_box(c["before"]) if c["before"] else "-"} -> '
                             f'{fmt_box(c["after"]) if c["after"] else "-"}, {c["points"][0]} -> {c["points"][1]} pts'
                             + (f', closed subpaths {c["closed"][0]} -> {c["closed"][1]}'
                                if c['closed'][0] != c['closed'][1] else ''))
            else:
                parts.append(f'{c["what"]} {c["before"]!r} -> {c["after"]!r}')
        t.append(f'  changed  {x["id"]}  {x["layer"]}  {x["area"] or "-"}: ' + '; '.join(parts))
    an = r['anonymous']
    if an['added'] or an['removed']:
        t.append(f'  elements with no id: {an["removed"]} removed, {an["added"]} added')
    if r['groups']['added'] or r['groups']['removed']:
        t.append(f'  groups added {r["groups"]["added"]}, removed {r["groups"]["removed"]}')
    t.append(f'  {len(r["added"])} added, {len(r["removed"])} removed, {len(r["changed"])} changed')
    return t


def cmd_diff(a):
    if a.traced:
        return extension('svgtraced').cmd_diff(a)
    pairs = []
    if a.files:
        if len(a.files) != 2:
            raise Wrong('diff OLD NEW: two files, or none for the placed files against out/')
        pairs.append((find(a.files[0]), find(a.files[1])))
    else:
        for name in ('drawing.svg', 'decor.svg', 'labels.json'):
            for o, n in ((os.path.join(HERE, name), os.path.join(HERE, 'out', name)),
                         (os.path.join(HERE, 'previous', name), os.path.join(HERE, name))):
                if os.path.exists(o) and os.path.exists(n):
                    pairs.append((o, n))
                    break
        if not pairs and os.path.isdir(os.path.join(HERE, 'previous')):
            return emit(a, [], ['nothing to compare: previous/ has no drawing.svg, decor.svg or labels.json. In the first review of a run, or '
                                'in a new folder, that is so and all drawn cells count as changed; later it means that none of the three '
                                'changed. START.md lists the cells.'])
        if not pairs:
            raise Wrong(f'no placed file with a copy in out/ (or in previous/) beside {HERE}: give OLD NEW')
    data, text = [], []
    R = extension('svgreach') if a.cells else None
    for o, n in pairs:
        if o.endswith('.json'):
            lo, ln = read_labels(o), read_labels(n)
            r = label_diff(lo, ln)
            r.update(old=show_path(o), new=show_path(n))
            text.append(f'{r["old"]} -> {r["new"]}')
            if R:
                r['cells'] = R.label_cells(lo, ln, r)
                text += R.cells_text(r['cells'])
            else:
                text += [f'  added    {i}' for i in r['added']] + [f'  removed  {i}' for i in r['removed']]
                text += [f'  changed  {c["id"]}: {", ".join(c["keys"])}' for c in r['changed']]
            text.append(f'  {len(r["added"])} added, {len(r["removed"])} removed, {len(r["changed"])} changed')
        else:
            do, dn = Doc(o, show_path(o)), Doc(n, show_path(n))
            r = diff(do, dn)
            if R:
                r['cells'] = R.by_cells(do, dn, r)
                t = diff_text(r)
                plain = [x for x in t[1:-1] if x.startswith(('  elements with no id', '  groups added'))]
                text += [t[0]] + R.cells_text(r['cells']) + plain + t[-1:]
            else:
                text += diff_text(r)
        data.append(r)
    if R and len(data) > 1:
        cells = R.merge_cells(*(r['cells'] for r in data))
        text.append(f'cells changed: {" ".join(c for c in cells if c != "-") or "none"}')
    emit(a, data, text)


# ---- labels ----------------------------------------------------------------------------------------------------------------

def read_labels(path):
    with open(path, encoding='utf-8') as fh:
        doc = json.load(fh)
    labels = doc.get('labels', doc) if isinstance(doc, dict) else doc
    if isinstance(doc, dict) and doc.get('units') == 'map':           # an old file in map units
        labels = json.loads(json.dumps(labels))
        times = lambda v: [times(t) for t in v] if isinstance(v, list) else v * 4
        for lab in labels:                    # every position and length, as layout.labels_scaled
            for part, keys in (('anchor', ('map',)), ('label', ('offset', 'wrap', 'path')), ('leader', ('points',)),
                               ('arrow', ('from', 'to', 'length', 'gap'))):
                for key in keys:
                    if isinstance(lab.get(part), dict) and lab[part].get(key) is not None:
                        lab[part][key] = times(lab[part][key])
    lines = {e['id']: e['label']['sub'] for e in exit_labels(path) if e['label'].get('sub')}
    return [{**lab, 'label': {**lab['label'], 'sub': lines[lab['id']]}}          # compose writes it under the name (E-04)
            if lab.get('id') in lines and (lab.get('label') or {}).get('text') else lab for lab in labels]


ZONES = 'addons/remapster/metadata/zones'
NAMES = 'tools/gatherers/zone_names.json'            # the names that are misspelled or missing there
_NAMES = {}


def repo_root():
    """The repository (the folder holding ZONES): $REMAPSTER_REPO, else an ancestor of this file's folder or
    of the current folder; None in a sandbox with neither."""
    tries = [os.environ.get('REMAPSTER_REPO')]
    for start in (os.path.dirname(os.path.abspath(__file__)), os.getcwd()):
        d = start
        while True:
            tries.append(d)
            up = os.path.dirname(d)
            if up == d:
                break
            d = up
    for d in tries:
        if d and os.path.isdir(os.path.join(d, ZONES)):
            return d
    return None


def zone_name(zone):
    """A zone's name from NAMES, else from the first line of ZONES/<zone>.json (`// Name`), as compose names it; None
    when the repository is not found."""
    if zone in _NAMES:
        return _NAMES[zone]
    root = repo_root()
    if root is None:
        return None
    name = ''
    if os.path.exists(os.path.join(root, NAMES)):
        with open(os.path.join(root, NAMES), encoding='utf-8') as fh:
            name = json.load(fh).get(str(zone), '')
    p = os.path.join(root, ZONES, f'{zone}.json')
    if not name and os.path.exists(p):
        with open(p, encoding='utf-8', errors='replace') as fh:
            m = re.search(r'//\s*(.+)', fh.readline())
        name = m.group(1).strip().strip('"\'').replace('"', "'") if m else ''
    _NAMES[zone] = name or f'Zone {zone}'
    return _NAMES[zone]


def text_of(text):
    if text is None:
        return ''
    if isinstance(text, str):
        return text
    if 'en' in text:
        return text['en']
    key, args = text.get('key'), text.get('args', {})
    if key == 'zone.name':
        return zone_name(args.get('zone'))           # None: the repository is not here
    if key in STRINGS:
        return STRINGS[key].format(**{k: v for k, v in args.items() if not isinstance(v, dict)})
    return None                                    # a text only mapgen knows


def wrap(text, width, size, em=GLYPH_EM):
    out = []
    for para in text.split('\n'):
        if not width:
            out.append(para)
            continue
        lines, cur = [], ''
        for word in para.split():
            trial = f'{cur} {word}'.strip()
            if cur and len(trial) * em * size > width:
                lines.append(cur)
                cur = word
            else:
                cur = trial
        out += lines + [cur]
    return out


def label_class(lab):
    return STYLE_CLASS.get(lab.get('style')) or TYPE_CLASS.get(lab.get('type'), 'area')


def line_wide(text, cls, size):
    """About how wide compose takes a line of a label to be, in px (draw.py's line_wide)."""
    if cls != 'sea':
        return len(text) * GLYPH_EM * size
    return max(len(text) * (SEA_EM + SEA_SPACING) - SEA_SPACING, 0) * SEA_WIDE * size


def label_layout(lab):
    """{x, y, cx, cy, size, lines, box (x0, y0, x1, y1), rotate} of a label in px, as compose lays it out (draw.py's
    label_layout at 4 px a map unit), or None without an anchor or with a text only mapgen knows."""
    a = lab.get('anchor') or {}
    if 'map' not in a:
        return None
    x, y = a['map']
    lb = lab.get('label') or {}
    cls = label_class(lab)
    size, sub_px = LABEL_SIZE[cls]
    look = lab.get('look') if isinstance(lab.get('look'), dict) else {}
    own = look.get('size', 1)                      # a person's (docs/mapgen/SPEC.md 50)
    own = min(max(own, LOOK_SIZE[0]), LOOK_SIZE[1]) if isinstance(own, (int, float)) and not isinstance(own, bool) else 1
    size, sub_px, sea_line = size * own, sub_px and sub_px * own, SEA_LINE * own
    step, line = (sea_line, sea_line) if cls == 'sea' else (size, size * 1.05)
    sub_size = sub_px if sub_px else size * 0.67
    text = text_of(lb.get('text'))
    sub = text_of(lb.get('sub'))
    if text is None or sub is None:
        return None
    dx, dy = lb.get('offset', [0, 0])
    cx, cy = x + dx, y + dy
    lines = wrap(text, lb.get('wrap'), size, line_wide('x' * 99, cls, size) / 99 / size)
    anchor = {'left': 'start', 'right': 'end'}.get(lb.get('align'), 'middle')
    below = sub_size * 1.05 if sub else 0
    grow = 1 if dy < -size / 2 else 0 if dy > size / 2 else 0.5        # draw.py's sub_share
    more = step * (len(lines) - 1)
    top = {'top': cy + size * 0.8, 'bottom': cy - more - below - size * 0.2}.get(
        lb.get('valign'), cy - more / 2 - below * grow + size * 0.35)
    w = max([line_wide(t, cls, size) for t in lines] + [len(sub) * GLYPH_EM * sub_size if sub else 0])
    x0 = {'start': cx, 'end': cx - w}.get(anchor, cx - w / 2)
    y0 = top - size * 0.8
    return {'x': x, 'y': y, 'cx': cx, 'cy': cy, 'size': size, 'lines': lines, 'rotate': lb.get('rotate'),
            'box': (x0, y0, x0 + w, y0 + (len(lines) - 1) * line + size * 1.05 + below), 'align': anchor, 'cls': cls, 'line': line,
            'sub': sub, 'sub_size': sub_size}


def text_width(text, cls, size):
    """The drawn width of one line of a label in px, letter by letter."""
    if cls in UPPER_CLASSES:
        text = text.upper()
    if cls == 'sea':
        letters = sum(UNCIAL.get(c, 1000 * SEA_EM) for c in text) / 1000
        return max(letters + SEA_SPACING * (len(text) - 1), 0) * SEA_WIDE * size
    t = ITALIC if cls in ITALIC_CLASSES else UPRIGHT
    w = sum(t.get(c, 1000 * GLYPH_EM) for c in text) / 1000
    return w * size


def text_shape(lay):
    """The label's text as the checks measure it: compose's box at the text's real width (text_width) with TEXT_PAD
    each side, from the same anchor."""
    x0, y0, x1, y1 = lay['box']
    w = max([text_width(t, lay['cls'], lay['size']) for t in lay['lines']]
            + [text_width(lay['sub'], lay['cls'], lay['sub_size']) if lay['sub'] else 0]) + 2 * TEXT_PAD
    a = {'start': x0 - TEXT_PAD, 'end': x1 + TEXT_PAD - w}.get(lay.get('align'), (x0 + x1 - w) / 2)
    return label_shape({**lay, 'box': (a, y0, a + w, y1)})


def label_shape(lay):
    r = box(*lay['box'])
    if lay['rotate']:
        r = shapely.affinity.rotate(r, lay['rotate'], origin=(lay['cx'], lay['cy']))
    return r


def leader_line(lab, lay):
    """The leader as a line in px (a curve as its elbow), or None."""
    ld = lab.get('leader')
    if ld is None:
        return None
    x, y = lay['x'], lay['y']
    pts = [(x, y)] + [(x + p[0], y + p[1]) for p in ld.get('points', [])]
    x0, y0, x1, y1 = lay['box']
    gap = lay['size'] * 0.2
    lx, ly = pts[-1]
    side = ld.get('attach', 'auto')
    if side == 'auto':
        side = 'left' if lx < x0 else 'right' if lx > x1 else 'top' if ly < y0 else 'bottom'
    # level from the last bend where that is near the middle of the text: a step of 1 or 2 px reads as a kink
    slack = max(y1 - y0 - lay['size'], lay['size'] * LEVEL_EM) / 2
    mid = min(max(ly, (y0 + y1) / 2 - slack), (y0 + y1) / 2 + slack)
    end = {'left': (x0 - gap, mid), 'right': (x1 + gap, mid), 'top': (min(max(lx, x0), x1), y0 - gap),
           'bottom': (min(max(lx, x0), x1), y1 + gap)}[side]
    if ld.get('shape', 'straight') in ('elbow', 'curve'):
        corner = (lx, end[1]) if side in ('left', 'right') else (end[0], ly)
        if math.dist(corner, pts[-1]) > 1e-6 and math.dist(corner, end) > 1e-6:
            pts.append(corner)
    pts.append(end)
    pts = [p for i, p in enumerate(pts) if i == 0 or p != pts[i - 1]]
    return LineString(pts) if len(pts) >= 2 else None


def turned(lay):
    """Does a label's text run up or down the map rather than across?"""
    return 45 < (lay['rotate'] or 0) % 180 < 135


def grid_lines(y0, y1, upright=False):
    """The horizontal grid lines strictly inside y0..y1, as (y, name); `upright`: the vertical ones inside these x."""
    out = []
    for k in range(CELLS + 1):
        y = ORIGIN + k * CELL
        if y0 + 0.01 < y < y1 - 0.01:
            if upright:
                where = ('the left line of column A' if k == 0 else f'the right line of column {chr(64 + CELLS)}'
                         if k == CELLS else f'the line between columns {chr(64 + k)} and {chr(65 + k)}')
            else:
                where = ('the top line of row 1' if k == 0 else f'the bottom line of row {CELLS}' if k == CELLS
                         else f'the line between rows {k} and {k + 1}')
            out.append((y, where))
    return out


def grid_through(lay, b):
    """The grid lines that run through a label's text, whose bounds are `b`, as grid_lines has them. A sea's name stands with its lines so far
    apart that a grid line may run between two of them: each line of it is looked at on its own."""
    if turned(lay):
        return grid_lines(b[0], b[2], True)
    if lay.get('cls') != 'sea' or lay['rotate']:
        return grid_lines(b[1], b[3])
    top, tall = lay['box'][1], lay['size'] * 1.05
    return [g for i in range(len(lay['lines'])) for g in grid_lines(top + i * lay['line'], top + i * lay['line'] + tall)]


def kinks(line):
    """What makes a leader look kinked: a part that is nearly level or upright but not quite, or a step of a few px
    between two parts. In plain words."""
    out, pts = [], list(line.coords)
    for i, (p, q) in enumerate(zip(pts, pts[1:])):
        long_, off = sorted((abs(q[0] - p[0]), abs(q[1] - p[1])), reverse=True)
        at = f'{fmt(round(p[0], 1))},{fmt(round(p[1], 1))} to {fmt(round(q[0], 1))},{fmt(round(q[1], 1))}'
        if 0 < i < len(pts) - 2 and math.hypot(long_, off) < KINK_PX:
            out.append(f'steps {math.hypot(long_, off):.1f} px at a bend ({at})')
        elif 0.3 < off < KINK_PX and long_ > 6 * off:
            out.append(f'is {off:.1f} px off {"level" if abs(q[0] - p[0]) == long_ else "upright"} ({at})')
    return out


def obstacles(ds, skip=(), soft=()):
    """[(what, name, geometry)] a label must keep clear of: every line of the drawing and decor (not the floor fills,
    the context, the water or the outline of a wood, whose trees make way for a label, nor the layers in `soft`), and
    buildings whole."""
    out = []
    for d in ds:
        for it in d.items:
            if it.name in skip or FLOOR_LAYER.match(it.layer) or it.layer in ('context', 'water') or it.layer in soft or 'rm-s-wood' in it.cls:
                continue
            if 'rm-f-building' in it.cls or it.layer == 'buildings' or (it.tag == 'use' and it.layer != 'doors'):
                g = it.area if not it.area.is_empty else it.geom
            else:
                g = shapely.union_all(it.lines) if it.lines else it.geom
            if not g.is_empty:
                out.append((it.layer, it.parent or it.name, g))
    return out


def labels_file(a):
    if a.labels:
        return find(a.labels)
    p = placed('labels.json')
    if not p:
        raise Wrong(f'no labels.json beside {HERE}: give it with -l')
    return p


def removed_labels(path):
    """The ids of the labels that an editor removed (`removed` in labels.json)."""
    if not path or not os.path.exists(path):
        return set()
    with open(path, encoding='utf-8') as fh:
        doc = json.load(fh)
    return {lab.get('id') for lab in doc.get('removed', [])} if isinstance(doc, dict) else set()


def exit_labels(near=None):
    """The exit labels compose draws: exits.json beside this file, else beside `near` (a labels file given with -l)
    or in its folder's parent, in px, without those that an editor removed. Their zone names are resolved where the repository is found
    (text_of)."""
    gone = removed_labels(near or placed('labels.json'))
    nd = os.path.dirname(os.path.abspath(near)) if near else None
    for d in (HERE, nd, os.path.dirname(nd) if nd else None):
        p = os.path.join(d, 'exits.json') if d else None
        if p and os.path.exists(p):
            with open(p, encoding='utf-8') as fh:
                doc = json.load(fh)
            exits = [e for e in doc.get('exits', []) if e.get('label') and e.get('id') not in gone]      # not the passage stubs: no text
            if doc.get('units') == 'map':
                exits = json.loads(json.dumps(exits))
                for e in exits:
                    a = e.get('anchor', {})
                    if 'map' in a:
                        a['map'] = [v * 4 for v in a['map']]
            return exits
    return []


def water_areas(ds):
    """The water drawn in the files (decor's `water` layer), one shape."""
    w = [it.area for d in ds for it in d.items if it.layer == 'water' and not it.area.is_empty]
    return shapely.union_all(w) if w else None


def label_rows(labels, ds, others=()):
    obs = obstacles(ds)
    water = water_areas(ds)
    L = _labels_mod()
    drawn = L.all_floor(ds)
    lo, hi = FRAME[0] + FRAME_MARGIN, FRAME[1] - FRAME_MARGIN
    shapes = {}
    for lab in list(labels) + list(others):
        lay = label_layout(lab)
        if lay is not None:
            shapes[lab.get('id')] = (label_shape(lay), leader_line(lab, lay))
    rows = []
    for lab in labels:
        lid = lab.get('id')
        lay = label_layout(lab)
        if lay is None:
            rows.append({'id': lid, 'text': None, 'box': None, 'problem': 'no anchor, or a text only compose knows'})
            continue
        _, lead = shapes[lid]
        r = text_shape(lay)
        b = r.bounds
        up = turned(lay)
        grid = grid_through(lay, b)
        walls = sorted({n for what, n, g in obs if what == 'walls' and r.intersects(g)})
        outlines = sorted({n for what, n, g in obs if what == 'interiors' and r.intersects(g)})
        lines = sorted({f'{what} {n}' for what, n, g in obs if what not in ('walls', 'interiors') and r.intersects(g)})
        over = sorted(o for o, (g, ld) in shapes.items() if o != lid and (r.intersects(g) or (ld is not None
                                                                                                 and r.intersects(ld))))
        lead_walls = sorted({n for what, n, g in obs if what == 'walls' and lead is not None
                             and lead.intersects(g)}) if lead is not None else []
        # a line through it too (walls and outlines that cross it are named above); a building by its edge
        close = sorted({(round(dd, 1), n) for what, n, g in obs if what in CLEAR_LAYERS
                        for dd in [(g.boundary if g.geom_type in ('Polygon', 'MultiPolygon') else g).distance(r)]
                        if dd < LABEL_CLEAR and not (dd == 0 and what in ('walls', 'interiors'))})
        frame = [side for side, out in (('left', b[0] < lo), ('top', b[1] < lo), ('right', b[2] > hi),
                                        ('bottom', b[3] > hi)) if out]
        wet = (water is not None and lab.get('type') not in WATER_TYPES and r.intersects(water)
               and r.intersection(water).area > 0.05 * r.area and not L.as_printed(lab, r))
        rows.append({'id': lid, 'text': ' / '.join(lay['lines']), 'box': [round(v, 1) for v in b],
                     'gridlines': [{'x' if up else 'y': y, 'where': w} for y, w in grid], 'walls': walls,
                     'outlines': outlines, 'lines': lines,
                     'labels': over, 'leader_walls': lead_walls, 'leader_kinks': kinks(lead) if lead is not None else [],
                     'close': [{'px': d_, 'to': n} for d_, n in close], 'off_frame': frame, 'over_water': wet,
                     'look': L.placing(lab, lay, r, lead, drawn) + L.head_hits(lab, obs, shapes),
                     'ok': not grid and not walls and not outlines and not close and not frame and not wet})
    return rows


def cmd_labels(a):
    labels = read_labels(labels_file(a))
    if a.label:
        labels_all = labels
        labels = [lab for lab in labels if lab.get('id') in a.label]
        missing = set(a.label) - {lab.get('id') for lab in labels}
        if missing:
            raise Wrong(f'no label {", ".join(sorted(missing))}')
        others = [lab for lab in labels_all if lab not in labels]
    else:
        labels_all, others = labels, []
    exits = [e for e in exit_labels(a.labels) if e.get('id') not in {lab.get('id') for lab in labels_all}]
    others += exits
    ds = docs(a)
    rows = label_rows(labels, ds, others)
    if a.full:
        rows = _labels_mod().full_rows(rows, labels, labels_all, exits, ds, a)
    text = []
    for r in rows:
        if r['box'] is None:
            text.append(f'{r["id"]}: {r["problem"]}')
            continue
        bad = []
        bad += [f'grid line {"x" if "x" in g else "y"}={g.get("x", g.get("y"))} ({g["where"]}) runs through it'
                for g in r['gridlines']]
        bad += [f'crosses the wall {w}' for w in r['walls']]
        bad += [f'touches the room outline {w}' for w in r.get('outlines', [])]
        bad += [f'{c["px"]:g} px from {c["to"]} (under {LABEL_CLEAR:g})' for c in r.get('close', [])]
        bad += [f'within {FRAME_MARGIN:g} px of the grid frame or past it, on the {", ".join(r["off_frame"])}']\
            if r.get('off_frame') else []
        bad += ['over water'] if r.get('over_water') else []
        r['problems'] = bad
        note = r['look'] + [f'touches {x}' for x in r['lines']] + [f'overlaps label {x}' for x in r['labels']]
        note += [f'its leader crosses the wall {w}' for w in r['leader_walls']]
        note += [f'its leader {k}' for k in r['leader_kinks']]
        text.append(f'{r["id"]}  "{r["text"]}"  box {fmt_box(r["box"])}  ' + ('OK' if r['ok'] else 'NOT OK'))
        text += [f'    {x}' for x in bad + note]
        if a.full:
            text += [f'    {x}' for x in _labels_mod().full_text(r)]
    text.append(f'{sum(1 for r in rows if r.get("ok"))} of {len(rows)} labels clear of grid lines, walls, room outlines, '
                f'decoration (by {LABEL_CLEAR:g} px), the frame\'s edge and water')
    bad = [r for r in rows if not r.get('ok')]       # verdict first (2026-12-21): every problem on the first line
    text.insert(0, (f'labels: NOT OK, {len(bad)} of {len(rows)}: ' + '; '.join(
        f'{r["id"]} ' + (', '.join(r.get('problems') or []) or r.get('problem') or 'NOT OK') for r in bad))
        if bad else f'labels: OK: all {len(rows)} labels clear')
    look = [f'{r["id"]} {x}' for r in rows for x in r.get('look') or []]
    if look:                                         # a note, not a verdict: the role decides
        text[0] += '. To look at: ' + '; '.join(look)
    L, by_id = _labels_mod(), {r['id']: r for r in rows}
    gone = [m for m in L.moved(labels_all, labels_file(a)) if m['id'] in by_id]
    for m in gone:
        by_id[m['id']]['moved'] = {k: m[k] for k in ('px', 'from', 'to')}
    if gone:                                         # a note too: a move may have its reason
        text.insert(1, f'moved {L.MOVED_PX:g} px or more from {L.BEFORE}, say why in `note`: ' + '; '.join(
            f'{m["id"]} {m["px"]} px, from {m["from"][0]},{m["from"][1]} to {m["to"][0]},{m["to"][1]}' for m in gone))
    emit(a, rows, text)


# ---- labelspot -------------------------------------------------------------------------------------------------------------

def spots(size, target, ds, area=None, radius=160.0, step=2.0, clear=2.0, keep=5, avoid=(), spread=None, soft=(), upright=False):
    """Boxes of `size` (w, h) near `target` that sit between two horizontal grid lines (`upright`: two vertical ones), inside `area` and clear of every
    line and box in `avoid` + the drawing's and decor's lines (but those of the `soft` layers), nearest (by the box's
    centre) first; one per neighbourhood of `spread` px. Touching counts as crossing, also with clear 0."""
    import numpy as np
    w, h = size
    tx, ty = target
    obs = [g for _, _, g in obstacles(ds, soft=soft)] + list(avoid)
    # buffer(0) of lines is empty: with --clear 0 every line vanished and only filled shapes blocked (235, wall-53)
    blocked = shapely.union_all(obs) if obs else Polygon()
    if clear > 0:
        blocked = blocked.buffer(clear)
    shapely.prepare(blocked)
    inside = area.buffer(1e-6) if area is not None else box(0, 0, SIZE, SIZE)
    shapely.prepare(inside)
    r = int(radius / step)
    offs = np.arange(-r, r + 1) * step
    dx, dy = np.meshgrid(offs, offs)
    cx, cy = (tx + dx).ravel(), (ty + dy).ravel()
    dist = np.hypot(cx - tx, cy - ty)
    ok = dist <= radius
    y0, y1 = cy - h / 2, cy + h / 2
    lo, hi = (cx - w / 2, cx + w / 2) if upright else (y0, y1)
    row0 = np.floor((lo - ORIGIN) / CELL)
    row1 = np.floor((hi - ORIGIN - 0.01) / CELL)
    ok &= row0 == row1
    idx = np.nonzero(ok)[0]
    idx = idx[np.argsort(dist[idx], kind='stable')]
    boxes = shapely.box(cx[idx] - w / 2, y0[idx], cx[idx] + w / 2, y1[idx])
    good = shapely.contains(inside, boxes) & ~shapely.intersects(blocked, boxes)
    spread = max(w, h) / 2 if spread is None else spread
    out = []
    for j in np.nonzero(good)[0]:
        x, y = float(cx[idx[j]]), float(cy[idx[j]])
        if any(math.hypot(x - o['centre'][0], y - o['centre'][1]) < spread for o in out):
            continue
        out.append({'box': [round(x - w / 2, 1), round(y - h / 2, 1), round(x + w / 2, 1), round(y + h / 2, 1)],
                    'centre': [round(x, 1), round(y, 1)], 'distance': round(float(dist[idx[j]]), 1)})
        if len(out) >= keep:
            break
    return out


def cmd_labelspot(a):
    a.soft = [w for x in (a.soft or []) for w in x.split(',') if w]
    if a.rank or a.all:
        return _labels_mod().cmd_labelspot_rank(a)
    if a.label and len(a.label) > 1:
        raise Wrong('one --label at a time; --all places several together')
    a.label = a.label[0] if a.label else None
    ds = docs(a)
    lab, lay, avoid = None, None, []
    labels = []
    if a.label or not a.size:
        try:
            labels = read_labels(labels_file(a))
        except Wrong:
            if a.label:
                raise
    known = {lab.get('id') for lab in labels}
    for other in list(labels) + [e for e in exit_labels(a.labels) if e.get('id') not in known]:
        if a.label and other.get('id') == a.label:
            lab = other
            continue
        ol = label_layout(other)
        if ol is not None:
            avoid.append(label_shape(ol))
            ld = leader_line(other, ol)
            if ld is not None:
                avoid.append(ld)
    if a.label:
        if lab is None:
            raise Wrong(f'no label {a.label} in the labels file')
        lay = label_layout(lab)
        if lay is None:
            raise Wrong(f'{a.label}: no anchor, or a text only compose knows')
        b = text_shape(lay).bounds                # as `labels` measures it
        size = (b[2] - b[0], b[3] - b[1])
    elif a.text:
        fake = {'type': a.type, 'anchor': {'map': [0, 0]}, 'label': {'text': a.text.replace('\\n', '\n'),
                                                                     'wrap': a.wrap}}
        if a.style:
            fake['style'] = a.style
        b = text_shape(label_layout(fake)).bounds
        size = (b[2] - b[0], b[3] - b[1])
    elif a.size:
        size = tuple(a.size)
    else:
        raise Wrong('give the label: --label ID, --text TEXT (with --type), or --size W H')
    target = tuple(a.at) if a.at else (tuple(lab['anchor']['map']) if lab else None)
    area = None
    if a.area:
        area = box(*a.area)
    elif a.within:
        for d in ds:
            el = d.by_id.get(a.within)
            if el is None:
                continue
            its = [it for it in d.items if it.el is el or el in it.el.iterancestors()]
            area = shapely.union_all([outline_polygon(it) if it.layer == 'interiors' else it.area for it in its])
            break
        if area is None or area.is_empty:
            raise Wrong(f'--within {a.within}: no element or area group with floor of that id')
    if target is None:
        if area is None:
            raise Wrong('where? give --at X Y, --area or --within (or --label, whose anchor is the target)')
        c = area.representative_point()
        target = (c.x, c.y)
    found = spots(size, target, ds, area, a.radius, a.step, a.clear, a.n, avoid, soft=a.soft,
                  upright=lay is not None and turned(lay))
    for f in found:
        if lay is not None:
            dx, dy = (lab.get('label') or {}).get('offset', [0, 0])
            f['offset'] = [round(dx + f['box'][0] - b[0], 1), round(dy + f['box'][1] - b[1], 1)]
    text = [f'a box of {size[0]:.0f} x {size[1]:.0f} px near {fmt(target[0])},{fmt(target[1])}'
            + (f' ({a.label})' if a.label else '')]
    for f in found:
        text.append(f'  {f["distance"]:6.1f} px  box {fmt_box(f["box"])}' + (f'  offset {fmt(f["offset"][0])} '
                                                                             f'{fmt(f["offset"][1])}' if 'offset' in f else ''))
    if not found:
        text.append(f'  none within {a.radius:g} px: widen --radius, wrap the text, or try --rank (the best boxes '
                    'with what they cross, a leader, a wrap and one class smaller)')
    emit(a, {'size': [round(v, 1) for v in size], 'target': list(target), 'spots': found}, text)


# ---- finish ----------------------------------------------------------------------------------------------------------------

def floor_layers(path):
    """The layers with a height map beside the drawing (or beside svgq): L0, L1, rooms, ..."""
    for d in (os.path.dirname(os.path.dirname(os.path.abspath(path))), os.path.dirname(os.path.abspath(path)), HERE):
        names = sorted(n[len('heightmap.'):-len('.json')] for n in os.listdir(d)
                       if n.startswith('heightmap.') and n.endswith('.json'))
        if names:
            return names
    return []


FINISH_PART = 1500         # characters of each check that found something, in finish as a role reads it


def first_lines(lines, most, command):
    """The first lines, up to `most` characters, and how to get the rest."""
    size = 0
    for n, line in enumerate(lines):
        size += len(line) + 1
        if size > most and n and len(lines) - n > 2:
            return lines[:n] + [f'... {len(lines) - n} more lines: {command}']
    return lines


def cmd_finish(a):
    """lint, reach, doors and the drops of every layer, as each runs alone; the verdicts first."""
    path = drawing(a).path                        # out/drawing.svg when there is one, as lint
    here = os.path.dirname(os.path.abspath(__file__))
    me, measure = os.path.join(here, 'svgq.py'), os.path.join(here, 'measure.py')
    runs = [('lint', [me, 'lint', '-f', path]), ('reach', [me, 'reach', '-f', path]),
            ('doors', [me, 'doors', '-f', path])]
    if os.path.exists(measure):
        if floor_layers(path):
            runs.append(('drops', [measure, 'drops', '0', '0', str(SIZE), str(SIZE), '--trim', 'all', '--top',
                                   str(DROPS_TOP), '--drawing', path]))
    verdicts, parts = [], []
    with ThreadPoolExecutor(len(runs)) as pool:   # side by side: 32 s one after another on 112
        done = list(pool.map(lambda x: subprocess.run([sys.executable, *x[1]], capture_output=True, text=True,
                                                      encoding='utf-8', errors='replace', stdin=subprocess.DEVNULL), runs))
    for (name, _), r in zip(runs, done):
        lines = r.stdout.rstrip().splitlines()
        if r.returncode:
            v = f'{name}: did not run: ' + ' '.join((r.stderr.strip().splitlines() or ['?'])[-1:])
        elif name == 'lint':
            last = lines[-1].split(': ', 1)[-1] if lines else ''
            v = f'lint: OK: {last or "nothing found"}' if not last or last.startswith('nothing found') else f'lint: NOT OK, {last}'
        elif name == 'drops':
            m = re.search(r': (\d+) drops', lines[0]) if lines else None
            near = re.search(r'; beside walked floor (\d+), (\d+) of them .* other ([\d.]+) yalm$', lines[0]) \
                if lines else None
            n = int(m.group(1)) if m else None
            old = re.search(rf'; (\d+) more {TOO}', lines[0]) if lines else None
            if n is None:
                v = f'drops: {lines[0] if lines else "?"}'
            elif near is None:
                v = f'drops: NOT OK, {n} with no drawn line near' if n else 'drops: OK: no drop without a line'
            else:
                by, off = int(near[1]), int(near[2])
                v = (f'drops: NOT OK, {by - off} beside walked floor with no drawn line, the tallest {near[3]} yalm' if by > off
                     else 'drops: OK: none beside walked floor without a line') + \
                    f' ({off} more with a line just off, {n - by} elsewhere)'
            v += old[0] if old and n is not None else ''
        else:
            v = lines[0] if lines else f'{name}: no output'
        verdicts.append(v)
        parts.append((name, lines + ([f'({x})' for x in r.stderr.strip().splitlines()[-3:]] if r.returncode else [])))
    bad = [v for v in verdicts if ' OK' not in v.split(',')[0] or 'NOT OK' in v]
    head = f'finish: NOT OK, {len(bad)} of {len(verdicts)} checks to look at' if bad else \
        f'finish: OK: all {len(verdicts)} checks clear'
    text = [head] + [f'  {v}' for v in verdicts]
    x = helper('ximap')
    root = x.read_by_a_role() if x and not a.json else None
    for (name, lines), v in zip(parts, verdicts):
        if root is not None and v not in bad:      # a clear check adds only what is meant and what to look at
            said = [ln for ln in lines[1:] if name == 'reach' and ln.startswith(('  meant: ', '  to look at'))]
            text += ['', f'== {name} ==', *said] if said else []
            continue
        text += ['', f'== {name} =='] + (lines if root is None else first_lines(
            lines[lines[:1] == [v]:], FINISH_PART, f'./mgpy {"measure" if name == "drops" else "svgq"}.py ' + (
                f'drops 0 0 {SIZE} {SIZE} --trim all --drawing' if name == 'drops' else name)))
    emit(a, {'ok': not bad, 'verdicts': verdicts, 'checks': {n: ls for n, ls in parts}}, text)


# ---- the command line ------------------------------------------------------------------------------------------------------

HELP = """Every position is px of the 2048 px map, x east, y south. Without -f the commands read out/drawing.svg and
out/decor.svg, else the placed ones; -f FILE names others, --json prints JSON. rm, set, add, label, traced copy and cut to
split-hidden edit files in out/ only."""


def parser():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument('-f', '--file', action='append', help='an SVG to read (repeatable); default the placed ones')
    common.add_argument('--json', action='store_true', help='print JSON')
    p = argparse.ArgumentParser(prog='svgq', formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('list', parents=[common], help='the elements in a box')
    s.add_argument('--box', type=float, nargs=4, metavar=('X0', 'Y0', 'X1', 'Y1'))
    s.add_argument('--layer', action='append', help='only these layers (walls, walls-hidden, floor, L1, interiors, '
                   'stairs, ...; comma-separated or repeated)')
    s.add_argument('--area', help='only this area group')
    s.add_argument('--points', action='store_true', help='print every point too')
    s = sub.add_parser('show', parents=[common], help='elements by id')
    s.add_argument('ids', nargs='+')
    s = sub.add_parser('at', parents=[common], help='what is drawn at a point')
    s.add_argument('x', type=float)
    s.add_argument('y', type=float)
    s.add_argument('--r', type=float, default=2.0, help='how far from the point, px (default 2)')
    s = sub.add_parser('floor', parents=[common], help='the drawn floor of a layer')
    s.add_argument('layer', help='L0, L1, ... (or floor-L0), rooms, context, or all (floors, rooms and context: what '
                   'counts as drawn floor)')
    s.add_argument('--simplify', type=float, help='simplify the outline at this many px')
    s = sub.add_parser('rm', parents=[common], help='remove elements (out/ files only)')
    s.add_argument('ids', nargs='+')
    s = sub.add_parser('set', parents=[common], help='set attributes of an element (out/ files only)')
    s.add_argument('id')
    s.add_argument('pairs', nargs='+', metavar='KEY=VALUE')
    s = sub.add_parser('add', parents=[common], help='add elements to an area group (out/ files only)')
    s.add_argument('area', help='the area group (or flight group) it goes in')
    s.add_argument('xml', help="the element(s), e.g. '<polyline id=\"wall-400\" class=\"rm-s-wall_built\" "
                   "points=\"10,10 20,10\"/>'; id=\"auto\" takes the next free id (\"ledge-auto\" for a ledge)")
    s.add_argument('--after', help='put it after this element (default: at the end of the group)')
    s.add_argument('--dry-run', action='store_true', help='print what would be added, write nothing')
    s = sub.add_parser('lint', parents=[common], help='loose wall ends, stubs, slivers and small gaps in the drawing')
    s.add_argument('--hidden', action='store_true', help='walls-hidden too')
    s.add_argument('--join', type=float, default=3.0, help='px: an end this near another wall is joined: the strokes meet (3)')
    s.add_argument('--gap', type=float, help='px: an end this near another wall nearly meets it (default 2 yalm)')
    s.add_argument('--opening', type=float, help='px: two free ends this near face each other (default 8 yalm)')
    s.add_argument('--stub', type=float, help='px: a shorter wall is a stub (default 2 yalm)')
    s.add_argument('--width', type=float, help='px: a narrower part of a floor is a sliver (default 1 yalm)')
    s.add_argument('--min-area', type=float, help='px²: a smaller floor piece is a sliver (default 4 yalm²)')
    sub.add_parser('finish', parents=[common], help='lint, drops on every layer, reach and doors in one go, the verdicts '
                   'first (a report: it blocks nothing)')
    s = sub.add_parser('diff', parents=[common], help='what changed between two SVGs (or labels files)')
    s.add_argument('files', nargs='*', metavar='OLD NEW', help='default: each placed file against its copy in out/')
    g = s.add_mutually_exclusive_group()
    g.add_argument('--cells', action='store_true', help='group the changes by grid cell, each in the cells it changed in')
    g.add_argument('--traced', action='store_true', help='what became of each line of walls.svg in the drawing '
                   '(files: WALLS DRAWING)')
    s = sub.add_parser('reach', parents=[common], help='the drawn floor flooded from each exit (svgreach.py)')
    s.add_argument('--from', dest='start', nargs='+', metavar='exits|X Y', help='flood from the exits (default) or a point')
    s.add_argument('--gap', type=float, help='px: a narrower opening counts as shut (default 1 yalm)')
    s.add_argument('--near', type=float, help='px from a zone line the flood starts (default 1 yalm)')
    s.add_argument('--island', type=float, default=9.0, help='yalm²: smaller walled-off floor is not listed (9)')
    s.add_argument('--scale', type=float, default=2.0, help='raster cells a px (2)')
    s.add_argument('--features', help='the features.geojson (default beside the drawing, else beside svgq)')
    s.add_argument('--walkable', help='a walkable.geojson: the walls that cut a data floor piece (default beside the '
                   'drawing; in a sandbox rooms.geojson, the rooms\' floors only)')
    s.add_argument('--no-walkable', action='store_true', help='do not look for data floor cuts')
    s.add_argument('--map', help='the finished map to look at for ways its ink closes (default preview/map.svg when it is '
                   'newer than the drawing, else the map.svg beside it)')
    s.add_argument('--no-ink', action='store_true', help='do not look for ways the ink closes')
    s = sub.add_parser('doors', parents=[common], help='each door: the lines at it and its opening (svgreach.py)')
    s.add_argument('--box', type=float, nargs=4, metavar=('X0', 'Y0', 'X1', 'Y1'), help='only doors in this box')
    s.add_argument('--band', type=float, help='px either side of the doorway to look (default 1 yalm)')
    s.add_argument('--side', type=float, help='px beyond each end of the doorway to look (default 1 yalm)')
    s.add_argument('--features', help='the features.geojson (default beside the drawing, else beside svgq)')
    s.add_argument('--was', help='the drawing before this round, to name the doors it had open that are shut now '
                   '(default: the placed drawing.svg for out/drawing.svg, previous/drawing.svg for drawing.svg)')
    for name in ('labels', 'labelspot'):
        s = sub.add_parser(name, parents=[common], help={'labels': 'each label\'s text box and what crosses it',
                                                         'labelspot': 'where a label fits'}[name])
        s.add_argument('-l', '--labels', help='the labels.json (default out/labels.json, else labels.json)')
    s = sub.choices['labels']
    s.add_argument('--label', action='append', help='only this label (repeatable)')
    s.add_argument('--full', action='store_true', help='also each label\'s anchor, leader, room, class, clearance, '
                   'frame and exits; and the exit labels compose places')
    s = sub.choices['labelspot']
    s.add_argument('--label', action='append', help='the label to place: its size from its text, the target its anchor '
                   '(repeatable with --all)')
    s.add_argument('--text', help='or a text (\\n breaks a line) ...')
    s.add_argument('--type', default='place', help='... of this type (place, building, region, door, water_name, ...)')
    s.add_argument('--style', help='... or style (label.exit, label.exit.city)')
    s.add_argument('--wrap', type=float, help='... wrapped at this many px')
    s.add_argument('--size', type=float, nargs=2, metavar=('W', 'H'), help='or the text box\'s size in px')
    s.add_argument('--at', type=float, nargs=2, metavar=('X', 'Y'), help='the target point')
    s.add_argument('--area', type=float, nargs=4, metavar=('X0', 'Y0', 'X1', 'Y1'), help='the box must lie in this box')
    s.add_argument('--within', help='or inside this element or area group (its floors and rooms)')
    s.add_argument('--radius', type=float, default=160.0, help='px from the target to look (160)')
    s.add_argument('--step', type=float, default=2.0, help='px between tries (2)')
    s.add_argument('--clear', type=float, default=LABEL_CLEAR, help=f'px to keep from every line ({LABEL_CLEAR:g}, as '
                   '`labels`)')
    s.add_argument('-n', type=int, default=5, help='how many to print (5)')
    s.add_argument('--rank', action='store_true', help='every box near, best first by what it and a leader to the '
                   'anchor cross, grid lines, leader length and distance; tries a wrap and one class smaller')
    s.add_argument('--soft', action='append', help='layers whose lines a box may cross, counted not blocking '
                   '(landmarks,decorations)')
    s.add_argument('--all', action='store_true', help='place the --label labels (default every label but the exits) '
                   'together, each avoiding the ones placed before it')
    mod = _labels_mod(required=False)
    if mod is not None:
        mod.add_parsers(sub, common)
    add_helpers(sub, common)
    x = helper('ximap')
    if x is None:                                # not in every sandbox
        p.description = __doc__
    else:
        x.short_help(p, sub, __doc__, HELP, 'svgq')
        for name in ('reach', 'doors'):
            s, mod = sub.choices[name], helper('svgreach')
            s.epilog = '\n\n'.join(t for t in (x.passages(__doc__, name, 'svgq'), mod and x.passages(mod.__doc__, name, 'svgq')) if t)
    return p


def _labels_mod(required=True):
    """svglabels.py beside this file, given this module as its Q (None when it is not there and not `required`)."""
    mod = helper('svglabels')
    if mod is None and required:
        raise Wrong('svglabels.py is not beside svgq.py here, so this label command is missing')
    return mod


# Commands kept in their own files beside this one: {command: module}. Each module has add_parser(sub, common) (for
# all its commands) and run(a), and uses this module as its Q.
HELPERS = {'traced': 'svgtraced', 'banner': 'svgbanner',
           **{cmd: 'svgedit' for cmd in ('path', 'cut', 'move', 'straighten', 'join', 'snap', 'split-hidden', 'nextid')}}


def helper(name):
    """The helper module `name` from beside this file, with this module as its Q; None when the file is not there.
    Loaded once for each copy of svgq (tests load more than one)."""
    if name in _HELPER_MODS:
        return _HELPER_MODS[name]
    import importlib.util
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), name + '.py')
    if not os.path.exists(path):
        return None
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.Q = ME
    sys.modules[name] = mod
    _HELPER_MODS[name] = mod
    return mod


def add_helpers(sub, common):
    for name in dict.fromkeys(HELPERS.values()):
        mod = helper(name)
        if mod is not None:
            mod.add_parser(sub, common)
            continue
        for cmd in (c for c, n in HELPERS.items() if n == name):
            # nothing looks like an option here, so whatever follows the command reaches run_helper's message
            s = sub.add_parser(cmd, help=f'(not here: {name}.py is not beside svgq.py)', add_help=False,
                               prefix_chars='\0')
            s.add_argument('args', nargs=argparse.REMAINDER)


def run_helper(a):
    mod = helper(HELPERS[a.cmd])
    if mod is None:
        raise Wrong(f'{HELPERS[a.cmd]}.py is not beside {HERE}: this sandbox has no `svgq {a.cmd}`')
    mod.run(a)


COMMANDS = {'list': cmd_list, 'show': cmd_show, 'at': cmd_at, 'floor': cmd_floor, 'rm': cmd_rm, 'set': cmd_set,
            'add': cmd_add, 'lint': cmd_lint, 'finish': cmd_finish, 'diff': cmd_diff, 'labels': cmd_labels, 'labelspot': cmd_labelspot,
            'reach': lambda a: extension('svgreach').cmd_reach(a), 'doors': lambda a: extension('svgreach').cmd_doors(a)}


def extension(name):
    """A module of svgq's commands beside this file (svgreach.py, ...), given this module as its `Q` (helper)."""
    mod = helper(name)
    if mod is None:
        raise Wrong(f'{name}.py is not beside {HERE}')
    return mod


WHOLE = ('show', 'path', 'floor', 'finish')     # asked for by id, or shapes, or short by itself: never cut


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors='backslashreplace')
        except (AttributeError, ValueError):
            pass
    a = parser().parse_args(argv)
    if a.cmd == 'help':
        print(a.whole_text)
        return 0
    try:
        run = COMMANDS.get(a.cmd) or (run_helper if a.cmd in HELPERS else _labels_mod().COMMANDS[a.cmd])
        x = None if getattr(a, 'json', False) or a.cmd in WHOLE else helper('ximap')
        if x is None:
            run(a)
        else:
            x.short_output(lambda: run(a), f'svgq-{a.cmd}',
                           ' '.join(['svgq', *(sys.argv[1:] if argv is None else map(str, argv))]))
    except Wrong as e:
        print(f'svgq {a.cmd}: {e}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())
