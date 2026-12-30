"""A wall line fades a little in the glow of a red arrow that crosses it, so that the arrow stands free (style guide E-09;
Spalose, 2026-12-29). Our own code.

compose lays the glow under every line (compose.light_under), so that it lightens the ground once and no more. The line itself fades by a
mask: white, with the arrow's glow on it in black, `red_arrow.glow.line_fade` strong at the arrow and falling off as the glow does. Only a
line that the middle of the arrow crosses has it. One that only passes by stays whole, and so does the rest of a line that comes near the arrow a
second time: a clip in the mask leaves that out. The masks are plain shapes, so that every renderer that shows the map draws them.

It reads all it needs from `steps.gen.light` and the symbols there, so a glow with a width of its own takes the line with it. An arrow whose
glow has no strength or no width has no glow, and the lines under it stay whole; any other strength fades them by the same `line_fade`.

The map editor moves the arrows over a picture of the lines, and `Lines` tells it where that picture fades (docs/mapgen/EDITOR.md).
"""
import copy
import math
import re

import numpy as np
import shapely
from lxml import etree
from shapely import affinity

from . import draw as D
from . import glow as G
from . import svgread as SR

SVG = '{http://www.w3.org/2000/svg}'
MASK = 'rm-line-fade'               # and its number: one for each way that lines are crossed
ROOM = 0.12                         # map units round a line that belong to it, for its soft edge
AHEAD = 4                           # map units more that `Lines` gives: the arrow may have moved on when the answer comes
REST = 0.02                         # square map units: less of a line that stays whole beside a crossing is no reason for a clip


def symbol_rings(symbol):
    """[(stroke width, opacity)] of the glow in a symbol, the widest first, and the arrow's outline."""
    strokes = [e for e in symbol.iter(f'{SVG}path') if e.get('stroke-width')]
    return [(float(e.get('stroke-width')), float(e.get('stroke-opacity', 1))) for e in strokes], strokes[0].get('d') if strokes else ''


def fade_strokes(rings, strength):
    """[(stroke width, opacity)] of the same glow with `strength` at the arrow, whatever its own is."""
    totals, left = [], 1
    for _, o in rings:
        left *= 1 - o
        totals.append(1 - left)
    out, before = [], 0
    for (width, _), total in zip(rings, totals):
        total *= strength / totals[-1]
        out.append((width, 1 - (1 - total) / (1 - before) if before < 1 else 0))
        before = total
    return out


def fade_symbol(symbol, name, strength):
    """The glow of a symbol in black, to be laid on the white of a mask."""
    rings, d = symbol_rings(symbol)
    dark = etree.Element(f'{SVG}symbol', {**{k: v for k, v in symbol.attrib.items() if k[0] != '{'}, 'id': name}, nsmap={None: SVG[1:-1]})
    group = etree.SubElement(dark, f'{SVG}g', {'fill': 'none', 'stroke': '#000', 'stroke-linecap': 'round', 'stroke-linejoin': 'round'})
    for w, o in fade_strokes(rings, strength):
        etree.SubElement(group, f'{SVG}path', {'stroke-width': f'{w:.4g}', 'stroke-opacity': f'{o:.3g}', 'd': d})
    return dark


def matrix(transform):
    """A transform of translate, rotate and scale as a 3 by 3 matrix."""
    m = np.eye(3)
    for name, args in re.findall(r'(\w+)\s*\(([^)]*)\)', transform or ''):
        v = [float(t) for t in re.split(r'[\s,]+', args.strip())]
        if name == 'translate':
            m = m @ [[1, 0, v[0]], [0, 1, v[1] if len(v) > 1 else 0], [0, 0, 1]]
        elif name == 'scale':
            m = m @ np.diag([v[0], v[-1], 1])
        elif name == 'rotate':
            c, s = math.cos(math.radians(v[0])), math.sin(math.radians(v[0]))
            x, y = v[1:] or (0, 0)
            m = m @ [[c, -s, x - c * x + s * y], [s, c, y - s * x - c * y], [0, 0, 1]]
        else:
            raise ValueError(f'{name} in the transform of a red arrow')
    return m


def axis(red):
    """The line along the middle of an arrow that points right, from its tail to its tip or from tip to tip."""
    x0, y0, x1, y1 = red.bounds
    cuts = [red.intersection(shapely.LineString([(x, y0 - 1), (x, y1 + 1)])) for x in np.linspace(x0 + 0.05, x1 - 0.05, 24)]
    return shapely.LineString([c.centroid for c in cuts if not c.is_empty])


def laid(shapes, m):
    """Shapes moved by a 3 by 3 matrix."""
    return [affinity.affine_transform(g, [m[0][0], m[0][1], m[1][0], m[1][1], m[0][2], m[1][2]]) for g in shapes]


def arrows(root, light, strength):
    """[(its <use> for a mask, the red on the map, the line along its middle, how far its glow reaches)]. Adds the symbols that the first point at."""
    found, made = [], {}
    symbols = {f'#{s.get("id")}': s for s in root.iter(f'{SVG}symbol')}
    for top in light:
        use = top if top.tag == f'{SVG}use' else next(top.iter(f'{SVG}use'))
        symbol = symbols[use.get('href')]
        rings, d = symbol_rings(symbol)
        if not rings or not max(w for w, _ in rings) or math.prod(1 - o for _, o in rings) >= 1:
            continue
        name = symbol.get('id').replace('.light', '.fade', 1).removesuffix(G.OWN)      # black, whatever colour the glow has
        if name not in made:
            symbol.addnext(fade_symbol(symbol, name, strength))
            outline = SR.area_of(SR.path_rings(d), False)
            made[name] = outline, axis(outline)
        m = matrix('')
        for e in (*reversed([a for a in use.iterancestors() if a is not light and light in a.iterancestors()]), use):
            m = m @ matrix(e.get('transform'))
        k = float(use.get('width')) / float(symbol.get('viewBox').split()[2])
        m = m @ [[k, 0, float(use.get('x', 0))], [0, k, float(use.get('y', 0))], [0, 0, 1]]
        red, middle = laid(made[name], m)
        mark = copy.deepcopy(top)
        for e in mark.iter():
            e.attrib.pop('opacity', None)
            if e.tag == f'{SVG}use':
                e.set('href', f'#{name}')
        mark.tail = None
        found.append((mark, red, middle, max(w for w, _ in rings) / 2 * math.sqrt(abs(np.linalg.det(m[:2, :2])))))
    return found


def crossed(ink, red, middle, reach):
    """(what of a line fades at an arrow, what of it lies in the glow and stays), or None where the middle of the arrow does not cross
    it: a wall beside an arrow stays whole, also where a wing of the head lies on it."""
    if not ink.intersects(middle):
        return None
    near = ink.intersection(red.buffer(reach))
    fades = shapely.union_all([p for p in shapely.get_parts(near) if p.intersects(middle)])      # each ends where the glow does: no hard cut
    return fades, near.difference(fades.buffer(1e-3))


def shapes_of(top):
    return [e for e in top.iter() if isinstance(e.tag, str) and etree.QName(e).localname in SR.SHAPES]


def ink_of(doc, el, hidden=()):
    """What a line of the walls covers, None for one that never fades: it is `hidden`, moved, or a decoration."""
    if any(a.get('id') in hidden or a.get('transform') or (a.get('id') or '').startswith(('thin.buildings', 'thin.decorations')) for a in (el, *el.iterancestors())):
        return None
    rings = SR.element_rings(el)
    if doc.style(el, 'fill') not in (None, 'none'):
        return SR.area_of(rings)              # a natural wall, drawn as a shape
    return shapely.union_all([ln.buffer(float(doc.style(el, 'stroke-width') or 0) / 2) for ln in SR.lines_of(rings)])      # a dashed one without its gaps: the arrow may lie in one


def fade(root, tokens, hidden=()):
    """Puts every line of the walls that a red arrow crosses into a group with its mask. How many."""
    strength = tokens['red_arrow']['glow']['line_fade']
    ids = {e.get('id'): e for e in root.iter() if isinstance(e.tag, str) and e.get('id')}
    light, walls = ids.get('steps.gen.light'), ids.get('walls.gen')
    if not strength or light is None or walls is None:
        return 0
    from . import vectors as V
    doc, defs, found, masks, n = V.Map(root), root.find(f'{SVG}defs'), arrows(root, light, strength), {}, 0
    for el in shapes_of(walls):
        ink = ink_of(doc, el, hidden)
        if ink is None:
            continue
        parts = []
        for i, (mark, red, middle, reach) in enumerate(found):
            if got := crossed(ink, red, middle, reach):
                parts.append((i, D.poly_d(got[0].buffer(ROOM).simplify(0.02)) if got[1].area > REST else ''))
        if not parts:
            continue
        key = tuple(parts)
        if key not in masks:
            masks[key] = f'{MASK}.{len(masks) + 1}'
            mask = etree.SubElement(defs, f'{SVG}mask', id=masks[key], maskUnits='userSpaceOnUse', x='0', y='0', width='512', height='512')
            etree.SubElement(mask, f'{SVG}rect', width='512', height='512', fill='#fff')
            for i, clip in parts:
                mark = copy.deepcopy(found[i][0])
                if clip:
                    shape = etree.SubElement(defs, f'{SVG}clipPath', id=f'{masks[key]}.clip.{i + 1}')
                    etree.SubElement(shape, f'{SVG}path', {'d': clip, 'clip-rule': 'evenodd'})
                    etree.SubElement(mask, f'{SVG}g', {'clip-path': f'url(#{shape.get("id")})'}).append(mark)
                else:
                    mask.append(mark)
        box = etree.Element(f'{SVG}g', mask=f'url(#{masks[key]})')
        box.tail, el.tail = el.tail, None
        el.getparent().replace(el, box)
        box.append(el)
        n += 1
    return n


class Lines:
    """The lines of a composed map without its fades, in one picture, for an editor that moves the arrows over it."""

    def __init__(self, root, layers):
        """`layers`: the ids of what is in the picture. What of it is no wall never fades."""
        from . import vectors as V
        doc, self.inks, self.fades = V.Map(root), [], []
        walls = doc.ids.get('walls.gen')
        for el in [e for i in layers if i in doc.ids for e in shapes_of(doc.ids[i])]:
            up = [el, *el.iterancestors()]
            if any(a.get('display') == 'none' or a.get('transform') for a in up):
                continue
            ink = ink_of(doc, el) if walls in up else None
            self.fades.append(ink is not None)
            self.inks.append(doc.shape(el)[0] if ink is None else ink)
        self.tree, self.reds = shapely.STRtree(self.inks), {}

    def red(self, d):
        """An arrow's outline as a shape, and its axis."""
        if d not in self.reds:
            outline = SR.area_of(SR.path_rings(d), False)
            self.reds[d] = outline, axis(outline)
        return self.reds[d]

    def crossed(self, d, m, reach):
        """Where in the picture the glow of an arrow fades what it covers: the lines that `fade` would put into its mask. `d`: the
        arrow's outline; `m`: the matrix that lays it on the map; `reach`: how far the glow goes, in map units. Where another line lies
        over one that fades, or meets it, it stays whole."""
        red, middle = laid(self.red(d), m)
        near = red.buffer(reach + AHEAD)
        fades, whole = [], []
        for i in self.tree.query(near):
            got = crossed(self.inks[i], red, middle, reach) if self.fades[i] else None
            if not got:
                whole.append(self.inks[i].intersection(near))
            elif got[1].area > REST:
                fades.append(got[0])
                whole.append(got[1])
            else:
                fades.append(self.inks[i].intersection(near))
        return shapely.union_all(fades).buffer(ROOM).difference(shapely.union_all(whole)) if fades else shapely.Polygon()
