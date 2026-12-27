"""What the last generated map on origin/master has and the new map has nothing near (SPEC 27): the lines, shapes,
fills and names a redraw lost, for the reviewer. Information only: it blocks nothing and asks no answer, and the old
map may itself be wrong. The old map is zones/<zone>/<id>/map.svg and labels.json as git has them on origin/master,
without its hand work; never the hand-drawn maps. Only what is gone is listed: nothing that was added, and no line
that moved less than NEAR.

A gone piece is the part of an old shape farther than NEAR from every new one of its sort. Lines (strokes, and the
ink walls compose draws as fills) go against every new line, but a line in the lighter ink of details and
decorations against a wall only within SAME: a bridge's outer line beside its wall is gone when only the wall is left.
Fills go against the new fills, water against water and the rest against the rest, each as much of it as no later fill
of the other family hides. The paper counts as land but is never listed: it is no drawn shape. Stencils go against the
same stencil, names (labels.json) against the same words anywhere on the map. Where pictures of both maps can be
drawn, a piece is kept only where they differ (SEEN). Pieces within GROUP of each other make one place; the places
are listed largest first, their pieces' sizes added up."""
import io
import json
import math
import os
import subprocess
import time
from dataclasses import dataclass, field

import numpy as np
import shapely
from lxml import etree
from shapely import affinity
from shapely.geometry import MultiLineString, Point, Polygon
from shapely.ops import unary_union

from . import svgread as SR
from .review import CELL, CELLS, ORIGIN, SUB

REF = 'origin/master'
SIZE = 2048                 # px of the map
NEAR = 10.0                 # px: a new shape of the sort this close covers an old one
LONG = 24.0                 # px: the smallest piece listed (a line's length, a fill's or a stencil's longest side)
OPEN = 4.0                  # px: fill left thinner than twice this is an edge that moved, not a fill gone
NAME_PX = 8.0               # px a letter, a name's size
GROUP = 16.0                # px: pieces this close are one place
LISTED = 20                 # places in gone.md
CLOSE = 12                  # places in the close-up picture
TILE = 240                  # px of one crop there
MD, OVERVIEW, CLOSEUP = 'gone.md', 'gone.webp', 'gone-close.webp'
SKIP_LAYERS = ('shading', 'grid', 'labels', 'ornaments')      # generated, the title too; names come from labels.json
NOT_LINES = ('grid', 'leader')
NOT_FILLS = ('grid', 'label')
INK = ('ink', 'ink_deco')   # fills that draw lines: compose's hand-drawn walls
PAPER = 'paper'             # land under everything: it covers, but is never gone
WATER = ('water', 'pond', 'lava')
DARK = ('wall', 'wall_built', 'step', 'building', 'water_edge', 'ink')      # the lines in the walls' ink
SAME = 3.0                  # px: a wall this close covers a lighter line, drawn now in the walls' ink; one farther off
                            # does not (a bridge's outer line beside its wall)
SEEN = 24                   # 0-255: a piece is gone only where the two maps' pictures differ by this much on average
                            # (water under compose's fade, or behind a label, is not)
UNSEEN = ('defs', 'symbol', 'mask', 'clipPath', 'metadata', 'style')


@dataclass
class Shapes:
    """A composed map's shapes in px: lines [(class, id, geom)], fills [(class, id, family, visible geom)], stencils
    [(name, id, Point, size)] and names [(words, id, anchor Point)]."""
    lines: list = field(default_factory=list)
    fills: list = field(default_factory=list)
    stencils: list = field(default_factory=list)
    names: list = field(default_factory=list)
    taken_out: list = field(default_factory=list)       # the names that an editor removed (SPEC 50), the same way


@dataclass
class Piece:
    kind: str                   # line, fill, stencil, name
    what: str                   # its class (wall_built), stencil or words
    id: str
    geom: object                # px
    size: float                 # px


@dataclass
class Place:
    pieces: list
    box: tuple                  # px, whole
    cell: str
    size: float


def short(cls):
    return cls.split('-', 2)[2] if cls.count('-') >= 2 else cls


def cell_of(x, y):
    """The cell and sub-cell of a px (H-8/b3), clamped to the grid."""
    side = CELL // SUB
    i, j = (min(CELLS * SUB - 1, max(0, int((v - ORIGIN) // side))) for v in (x, y))
    return f'{chr(65 + i // SUB)}-{j // SUB + 1}/{chr(97 + i % SUB)}{j % SUB + 1}'


def read(svg_text, labels_text=None, repo='.'):
    """The shapes of a composed map.svg (its hand work already out) and the names of its labels.json."""
    root = etree.fromstring(svg_text.encode('utf-8'), etree.XMLParser(huge_tree=True))
    k = SIZE / float((root.get('viewBox') or f'0 0 {SIZE} {SIZE}').replace(',', ' ').split()[2])
    anchors = SR.stencil_anchors(repo)
    sizes = _stencil_sizes(repo)
    out = Shapes()

    def px(g):
        return affinity.scale(g, k, k, origin=(0, 0))

    def walk(el, layer, faint):
        for c in el:
            if not isinstance(c.tag, str):
                continue
            tag = etree.QName(c).localname
            if tag in UNSEEN:
                continue
            here = layer or (c.get('id') if tag == 'g' else None)
            if here in SKIP_LAYERS:
                continue
            seen = faint or float(c.get('opacity', 1)) < 1
            if tag == 'g':
                walk(c, here, seen)
            elif tag == 'use':
                name = (c.get('href') or c.get(SR.XLINK) or '').removeprefix('#').removeprefix('rm-')
                at = SR.use_point(c, anchors.get(name, (0.0, 0.0)))
                out.stencils.append((name, c.get('id', ''), Point(at.x * k, at.y * k), sizes.get(name, LONG)))
            elif tag in SR.SHAPES:
                shape(c, tag, seen)

    def shape(el, tag, faint):
        cls = SR._cls(el)
        stroke = next((c for c in cls if c.startswith(('rm-m-', 'rm-s-')) and short(c) not in NOT_LINES), None)
        fill = next((c for c in cls if c.startswith('rm-f-') and not short(c).startswith(NOT_FILLS)), None)
        if not (stroke or fill):
            return
        rings = SR.element_rings(el)
        if stroke:
            lines = SR.lines_of(rings)
            if lines:
                out.lines.append((short(stroke), el.get('id', tag), px(MultiLineString(lines))))
        if fill:
            area = px(SR.area_of(rings, evenodd=el.get('fill-rule') == 'evenodd'))
            if area.is_empty:
                return
            f = short(fill)
            if f in INK:
                out.lines.append((f, el.get('id', tag), area))
            else:
                fills.append((f, el.get('id', tag), 'water' if f.startswith(WATER) else 'land', area, faint))
    fills = []
    walk(root, None, False)
    out.fills = _visible(fills)
    doc = json.loads(labels_text) if labels_text else {}
    for key, names in (('labels', out.names), ('removed', out.taken_out)):
        for lab in doc.get(key, []):
            words = ' '.join(str((lab.get('label') or {}).get('text', '')).split())
            at = (lab.get('anchor') or {}).get('map')
            if words and at:
                names.append((words, lab.get('id', ''), Point(at[0], at[1])))
    return out


def _visible(fills):
    """Each fill's part that no later opaque fill of the other family hides: [(class, id, family, geom)]. The paper
    counts as land, so a pier drawn as a hole in the water is land."""
    out, above = [], {'water': Polygon(), 'land': Polygon()}
    for cls, i, fam, g, faint in reversed(fills):
        out.append((cls, i, fam, g.difference(above['land' if fam == 'water' else 'water'])))
        if not faint:
            above[fam] = above[fam].union(g)
    return out[::-1]


def _stencil_sizes(repo):
    with open(os.path.join(repo, SR.TOKENS), encoding='utf-8') as fh:
        st = json.load(fh)['stencils']
    return {n: float(max(v['size_px'])) for n, v in st.items() if n != 'note' and 'size_px' in v}


def _parts(g):
    return [p for p in getattr(g, 'geoms', [g]) if not p.is_empty]


def _longest(g):
    """A shape's longest side, of its smallest rotated rectangle around it; a line's length."""
    if g.geom_type in ('LineString', 'LinearRing'):
        return g.length
    r = shapely.oriented_envelope(g)
    if r.geom_type != 'Polygon':
        return r.length
    x, y = r.exterior.coords.xy
    return max(((x[i + 1] - x[i]) ** 2 + (y[i + 1] - y[i]) ** 2) ** 0.5 for i in range(2))


def pieces(old, new):
    """The pieces of `old` (Shapes) that `new` has nothing near."""
    out = []
    dark = [g for c, _, g in new.lines if c in DARK]
    light = [g for c, _, g in new.lines if c not in DARK]
    near = {True: unary_union([g.buffer(NEAR) for g in dark + light]),
            False: unary_union([g.buffer(NEAR) for g in light] + [g.buffer(SAME) for g in dark])}
    for cls, i, g in old.lines:
        for p in _parts(g.difference(near[cls in DARK])):
            if p.geom_type == 'Polygon':
                p = p.buffer(-0.5).buffer(0.5)          # an ink wall's edge left in a cover's corner
                if p.is_empty:
                    continue
            if _longest(p) >= LONG:
                out.append(Piece('line', cls, i, p, _longest(p)))
    near = {fam: unary_union([g.buffer(NEAR) for _, _, f, g in new.fills if f == fam]) for fam in ('water', 'land')}
    for cls, i, fam, g in old.fills:
        if cls == PAPER:
            continue
        for p in _parts(g.difference(near[fam]).buffer(-OPEN).buffer(OPEN)):
            if _longest(p) >= LONG:
                out.append(Piece('fill', cls, i, p, _longest(p)))
    for name, i, at, size in old.stencils:
        if not any(n == name and at.distance(a) <= NEAR * 2 for n, _, a, _ in new.stencils):
            out.append(Piece('stencil', name, i, at.buffer(size / 2), size))
    now = {w.lower() for w, _, _ in (*new.names, *new.taken_out)}
    for words, i, at in old.names:
        if words.lower() not in now:
            out.append(Piece('name', words, i, at.buffer(NAME_PX), len(words) * NAME_PX))
    return out


def places(found):
    """The pieces grouped by place, the largest first."""
    if not found:
        return []
    blobs = _parts(unary_union([p.geom.buffer(GROUP / 2) for p in found]))
    tree = shapely.STRtree(blobs)
    groups = {}
    for p in found:
        groups.setdefault(int(tree.query(p.geom.representative_point(), predicate='intersects')[0]), []).append(p)
    out = []
    for ps in groups.values():
        x0, y0, x1, y1 = unary_union([p.geom for p in ps]).bounds
        ps.sort(key=lambda p: -p.size)
        out.append(Place(ps, (math.floor(x0), math.floor(y0), math.ceil(x1), math.ceil(y1)),
                         cell_of((x0 + x1) / 2, (y0 + y1) / 2), sum(p.size for p in ps)))
    return sorted(out, key=lambda p: (-p.size, p.box))


def seen(found, pics):
    """The pieces whose place looks different on the pictures of the two maps, (old, new) at SIZE; names always."""
    from PIL import Image, ImageDraw
    a, b = (np.asarray(p.convert('RGB'), dtype=np.int16) for p in pics)
    diff = np.abs(a - b).max(axis=2)
    out = []
    for p in found:
        x0, y0, x1, y1 = (int(v) for v in p.geom.buffer(2).bounds)
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(SIZE, x1 + 1), min(SIZE, y1 + 1)
        if p.kind == 'name' or x1 <= x0 or y1 <= y0:
            out.append(p)
            continue
        mask = Image.new('L', (x1 - x0, y1 - y0))
        _mark(ImageDraw.Draw(mask), p.geom, 1.0, x0, y0, width=3, ink=255, wash=255)
        m = np.asarray(mask) > 0
        if m.any() and diff[y0:y1, x0:x1][m].mean() >= SEEN:
            out.append(p)
    return out


def compare(old_svg, old_labels, new_svg, new_labels, repo='.', pics=None):
    """The places where the old map had what the new one has nothing near; `pics`, pictures of both, keeps those
    that look different."""
    found = pieces(read(old_svg, old_labels, repo), read(new_svg, new_labels, repo))
    return places(seen(found, pics) if pics else found)


def describe(p):
    if p.kind == 'name':
        return f'name "{p.what}" ({p.id})'
    return f'{p.what} {p.kind} {p.id} ({round(p.size)} px)'


def text(found, commit, ref=REF):
    head = ['# What the last map had that this one has not', '',
            f'The last generated map of this map on {ref} (commit {commit}) against the one you review: the spots '
            f'where it had lines, shapes, fills or names and this map has nothing within {NEAR:g} px, the largest '
            'first. Only what is gone is listed: nothing that was added, and no line that only moved a little.', '',
            'It is for your information and asks no answer per spot. The old map may be wrong: check a spot '
            'against the game map and the data before you raise anything.', '']
    if not found:
        return '\n'.join(head + ['Nothing is gone.', ''])
    rows = ['| # | cell | px (x, y) | what was there | size |', '|---|---|---|---|---|']
    for n, p in enumerate(found[:LISTED], 1):
        x0, y0, x1, y1 = p.box
        rows.append(f'| {n} | {p.cell} | {x0}-{x1}, {y0}-{y1} | {"; ".join(describe(q) for q in p.pieces)} | '
                    f'{round(p.size)} px |')
    more = len(found) - LISTED
    tail = ['', *([f'And {more} smaller spots.', ''] if more > 0 else []),
            f'`{OVERVIEW}`: the old map with each spot numbered, what is gone in red. `{CLOSEUP}`: the first '
            f'{min(CLOSE, len(found))} spots close up, the old map (gone in red) left, this map right.', '']
    return '\n'.join(head + rows + tail)


# ---- pictures -------------------------------------------------------------------------------------------------------

RED, WASH = (220, 20, 20, 255), (220, 20, 20, 90)


def _render(svg_text):
    from .agent import ximap as X
    return X.rsvg(svg_text, (SIZE, SIZE)).convert('RGB')


def _mark(draw, geom, k=1.0, dx=0.0, dy=0.0, width=3, ink=RED, wash=WASH):
    """Draw a piece's shape on a picture whose px is map px * k, shifted by dx, dy: its lines in `ink`, its areas
    washed with `wash` and outlined."""
    def xy(cs):
        return [((x - dx) * k, (y - dy) * k) for x, y in cs]
    for g in _parts(geom):
        if g.geom_type == 'Polygon':
            draw.polygon(xy(g.exterior.coords), fill=wash, outline=ink, width=max(1, width - 1))
        elif g.geom_type in ('LineString', 'LinearRing'):
            draw.line(xy(g.coords), fill=ink, width=width)


def pictures(found, pics, folder):
    """gone.webp, the old map with every listed place numbered, and gone-close.webp, the first spots close up;
    `pics` are pictures of the old and new map at SIZE."""
    from PIL import Image, ImageDraw, ImageFont
    old, new = pics
    font = ImageFont.load_default(size=22)
    small = ImageFont.load_default(size=16)
    half = old.resize((SIZE // 2, SIZE // 2), Image.LANCZOS).convert('RGBA')
    over = Image.new('RGBA', half.size)
    draw = ImageDraw.Draw(over)
    for n, p in enumerate(found[:LISTED], 1):
        for q in p.pieces:
            _mark(draw, q.geom, 0.5, width=3)
        x0, y0, x1, y1 = (v / 2 for v in p.box)
        draw.rectangle((x0 - 6, y0 - 6, x1 + 6, y1 + 6), outline=RED, width=2)
        draw.text((x1 + 8, y0 - 10), str(n), fill=RED, font=font, stroke_width=3, stroke_fill=(255, 255, 255))
    Image.alpha_composite(half, over).convert('RGB').save(os.path.join(folder, OVERVIEW), 'WEBP', quality=85)
    shown = found[:CLOSE]
    cols = min(3, len(shown))
    gap, head = 16, 24
    w, h = cols * (2 * TILE + gap) - gap, ((len(shown) + cols - 1) // cols) * (TILE + head + gap) - gap
    sheet = Image.new('RGB', (w, h), (255, 255, 255))
    sd = ImageDraw.Draw(sheet)
    for n, p in enumerate(shown):
        x0, y0, x1, y1 = p.box
        side = min(SIZE, max(128.0, x1 - x0 + 64, y1 - y0 + 64))
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        bx, by = min(max(0.0, cx - side / 2), SIZE - side), min(max(0.0, cy - side / 2), SIZE - side)
        crop = (round(bx), round(by), round(bx + side), round(by + side))
        k = TILE / side
        left = old.crop(crop).resize((TILE, TILE), Image.LANCZOS).convert('RGBA')
        ov = Image.new('RGBA', left.size)
        d = ImageDraw.Draw(ov)
        for q in p.pieces:
            _mark(d, q.geom, k, crop[0], crop[1], width=2)
        tx, ty = (n % cols) * (2 * TILE + gap), (n // cols) * (TILE + head + gap)
        sheet.paste(Image.alpha_composite(left, ov).convert('RGB'), (tx, ty + head))
        sheet.paste(new.crop(crop).resize((TILE, TILE), Image.LANCZOS), (tx + TILE, ty + head))
        sd.text((tx, ty + 2), f'{n + 1}  {p.cell}  {crop[0]}-{crop[2]}, {crop[1]}-{crop[3]} px', fill=(0, 0, 0),
                font=small)
        sd.line((tx + TILE, ty + head, tx + TILE, ty + head + TILE), fill=(0, 0, 0), width=1)
    sheet.save(os.path.join(folder, CLOSEUP), 'WEBP', quality=85)
    return [OVERVIEW, CLOSEUP]


# ---- the sandbox ----------------------------------------------------------------------------------------------------

def _git(repo, *args):
    r = subprocess.run(['git', '-C', repo, *args], capture_output=True, text=True, encoding='utf-8',
                       stdin=subprocess.DEVNULL)
    return r.stdout if r.returncode == 0 else None


def old_map(bundle, repo='.', ref=REF):
    """(map.svg without hand work, labels.json or None, short commit) of the map on `ref`; None when it has none."""
    from .sandbox import without_hand_work
    rel = os.path.relpath(os.path.abspath(bundle.zone), os.path.abspath(repo)).replace(os.sep, '/')
    svg = _git(repo, 'show', f'{ref}:{rel}/map.svg')
    if svg is None:
        return None
    commit = (_git(repo, 'rev-parse', '--short', ref) or '').strip()
    labels = _git(repo, 'show', f'{ref}:{rel}/labels.json')
    return without_hand_work(io.BytesIO(svg.encode('utf-8')))[0], labels, commit


def place(bundle, folder, repo='.', ref=REF):
    """gone.md and its two pictures in the reviewer's sandbox `folder`, whose map.svg is in place: the names
    written, [] when `ref` has no map of it (a map never merged)."""
    t0 = time.time()
    old = old_map(bundle, repo, ref)
    if old is None:
        bundle.log('gone', t0, old='none')
        return []
    old_svg, old_labels, commit = old
    new_svg, new_labels = _text(os.path.join(folder, 'map.svg')), _text(os.path.join(bundle.zone, 'labels.json'))
    from .agent import ximap as X
    try:
        pics = _render(old_svg), _render(new_svg)
    except X.Missing as e:                          # the list goes without the check and the pictures
        bundle.log('gone-no-pictures', t0, why=str(e).replace(' ', '_'))
        pics = None
    found = compare(old_svg, old_labels, new_svg, new_labels, repo, pics)
    from .imgio import atomic_write
    atomic_write(os.path.join(folder, MD), text(found, commit, ref))
    made = [MD] + (pictures(found, pics, folder) if found and pics else [])
    bundle.log('gone', t0, old=commit, places=len(found), first=round(found[0].size) if found else 0)
    return made


def _text(path):
    if not os.path.exists(path):
        return None
    with open(path, encoding='utf-8') as fh:
        return fh.read()
