"""The shapes and stencils of the map editor: decor.svg as areas and items, and back (docs/mapgen/EDITOR.md, part 3).

A part of the editor's state, as editdoc.PARTS wants it: `files`, `keys`, `load` and `save`. `Split` finds where each element of the
file begins and ends, so `save` puts the file together from its own bytes: an item that nobody changed keeps them, and a changed one gets
a new line at the same place. What a person made or changed has data-by-hand="1". What a person removed stays in the file, hidden
(layout.BY_HAND), and no item is ever dropped: one that the state does not name at all counts as removed.

`check` lets through what the decorator may draw and compose knows, and nothing else. `stencils` and `kinds` are what the page offers: those
that finished maps use. The positions in the state are the file's own, px of the 2048 px map.
"""
import json
import math
import os
import re
from xml.parsers import expat

from lxml import etree

from . import editdoc
from . import layout as LY
from . import svgpatch
from .layout import BY_HAND, NS, REMOVED, SIZE

files, keys = ('decor.svg',), ('decor',)
XLINK = '{%s}' % LY.XLINK
HIDDEN = {BY_HAND: REMOVED, 'display': 'none'}
# What the groups of map.svg hold that is from decor.svg alone; nothing of it is elsewhere, but for the paper round
# symbols (`rm-halo`). editpic takes them out for `pics.bare`
BARE = ('water.gen.fill', 'water.gen.edge', 'terrain.gen.roads', 'steps.gen.stairs', 'thin.decorations.gen.decor', 'thin.buildings.gen.landmarks',
        'buildings.gen.landmarks', 'decorations.gen.decor', 'decorations.gen.stencils.standing')

STENCILS = {'tree': 'Broadleaf tree', 'conifer': 'Conifer', 'palm': 'Palm', 'canopy': 'Jungle tree', 'tuft': 'Tuft of grass', 'hill': 'Hill',
            'mountain': 'Mountain', 'rock': 'Rock', 'crystal': 'Crystal', 'waterfall': 'Waterfall', 'geyser': 'Geyser', 'hut': 'Hut or tent',
            'tower': 'Tower', 'one-way': 'One-way arrow', 'two-way': 'Two-way arrow'}
# name, layer, class, closed, more attributes
KINDS = {
    'water': ('Sea, lake or river', 'water', 'rm-f-water', True),
    'pond': ('Pond or spring', 'water', 'rm-f-pond', True),
    'pond-edged': ('Pond with an edge', 'water', 'rm-f-pond rm-s-water_edge', True),
    'water-edge': ('Edge of a pond or basin', 'water', 'rm-s-water_edge', False),
    'coast': ('Coast or cliff', 'decorations', 'rm-s-decoration', False),          # compose makes it a wall where it runs along open water
    'wood-tree': ('Wood of broadleaf trees', 'decorations', 'rm-s-wood', True, {'data-tree': 'tree'}),
    'wood-conifer': ('Wood of conifers', 'decorations', 'rm-s-wood', True, {'data-tree': 'conifer'}),
    'wood-palm': ('Wood of palms', 'decorations', 'rm-s-wood', True, {'data-tree': 'palm'}),
    'wood-canopy': ('Jungle', 'decorations', 'rm-s-wood', True, {'data-tree': 'canopy'}),
    'vegetation': ('Grass or farmland', 'decorations', 'rm-f-vegetation', True),
    'rock': ('Rock', 'decorations', 'rm-f-rock rm-s-decoration', True),
    'road': ('Road or trail', 'decorations', 'rm-f-road', True),
    'building-gold': ('Building with gold', 'landmarks', 'rm-f-building rm-s-building', True),
    'building': ('Building without gold', 'landmarks', 'rm-f-paper rm-s-building', True),
    'building-line': ('Line of a building', 'landmarks', 'rm-s-building', False),
    'object': ('Object, such as a planter', 'decorations', 'rm-f-paper rm-s-decoration', True),
    'decoration': ('Decoration line', 'decorations', 'rm-s-decoration', False),
    'detail': ('Fine line', 'decorations', 'rm-s-detail', False),
    'dark': ('Small dark shape', 'decorations', 'rm-f-ink_deco', True),
    'covered': ('Covered edge, dashed', 'landmarks', 'rm-s-trail', False),
    'stair': ('Stair tread', 'stairs', 'rm-s-stair', False),
}
FILLS = {f'rm-f-{n}' for n in ('paper', 'building', 'water', 'water_city', 'pond', 'vegetation', 'tree', 'palm', 'canopy', 'rock', 'crystal', 'road',
                               'ink', 'ink_deco', 'label', 'sand', 'snow', 'lava')}
LINES = {f'rm-s-{n}' for n in ('building', 'detail', 'decoration', 'water_edge', 'stair', 'wood', 'trail', 'slope', 'leader')}
COMMON = {'id', 'class', 'fill-rule', 'data-layer', 'data-name', 'data-tree', 'data-unreached', 'data-sub-area', BY_HAND}
GEOMETRY = {**{t: set(names) for t, names in LY.LENGTHS.items()}, 'path': {'d'}, 'polygon': {'points'}, 'polyline': {'points'}, 'g': set()}
MORE = {'use': {'href', 'transform'}, 'g': {'transform'}}
MOVES = re.compile(rf'(?:(?:translate|rotate|scale)\s*\(\s*{LY._NUM}(?:[\s,]+{LY._NUM}){{0,2}}\s*\)\s*)+')
SHIFT = re.compile(rf'\s*translate\s*\(\s*({LY._NUM})(?:[\s,]+({LY._NUM}))?\s*\)\s*')
ID = re.compile(r'[A-Za-z0-9_][\w.:-]*', re.A)


# ---- the file ---------------------------------------------------------------------------------------------------------------

class Split:
    """Where the areas and the elements in them stand in a decor.svg: `areas`, [[inside, close, [(begin, end) of an element]]],
    and `close`, where the root ends; byte positions."""

    def __init__(self, data):
        self.areas, self.close = [], None
        p, depth, todo = expat.ParserCreate(), 0, []

        def at():                                 # the first event after a tag says where that tag ended
            while todo:
                todo.pop()(p.CurrentByteIndex)

        def start(tag, attrs):
            nonlocal depth
            at()
            depth += 1
            here = p.CurrentByteIndex
            if depth == 2:
                self.area = [None, None, []] if tag.split(':')[-1] == 'g' else None
                if self.area:
                    self.areas.append(self.area)
                    todo.append(lambda i, a=self.area: a.__setitem__(0, i))
            elif depth == 3:
                self.begin = here if tag.split(':')[-1] not in ('desc', 'title') else None

        def end(tag):
            nonlocal depth
            at()
            if depth == 1:
                self.close = p.CurrentByteIndex
            elif depth == 2 and self.area:
                self.area[1] = p.CurrentByteIndex
            elif depth == 3 and self.area and self.begin is not None:
                todo.append(lambda i, rows=self.area[2], b=self.begin: rows.append((b, i)))
            depth -= 1
        p.StartElementHandler, p.EndElementHandler, p.DefaultHandler = start, end, lambda _: at()
        p.Parse(data, True)


def _elements(root):
    """[[area group, [its elements]]], as Split counts them."""
    return [[g, [e for e in g if LY.local(e) not in (None, 'desc', 'title')]] for g in root if LY.local(g) == 'g']


def _bare_xml(e):
    return re.sub(rf' xmlns(:\w+)?="({NS}|{LY.XLINK})"', '', etree.tostring(e, encoding='unicode')).replace('xlink:href=', 'href=')


def _item(e, area, n):
    attrs = {k.removeprefix(XLINK): v for k, v in e.attrib.items() if k not in ('id', 'data-layer', BY_HAND) and not k.removeprefix(XLINK).startswith('{')}
    if e.get(BY_HAND) == REMOVED:
        attrs.pop('display', None)
    inside = ''.join([(e.text or ''), *map(_bare_xml, e)]).strip() if len(e) else None
    return {'id': e.get('id') or f'shape-{n}', 'area': area, 'layer': e.get('data-layer') or 'decorations', 'tag': LY.local(e), 'attrs': attrs, 'inside': inside}


def _blank(bundle):
    """The decor.svg that a map without one starts from, as the decorator's sandbox makes it; None without a drawing."""
    from .sandbox import TOKENS_CSS
    drawing = os.path.join(bundle.zone, 'drawing.svg')
    if not os.path.exists(drawing):
        return None
    with open(os.path.join(bundle.repo, TOKENS_CSS), encoding='utf-8') as fh:
        return LY.prepared(LY.role_css(fh.read()), LY.areas_of(LY.parse(drawing))).encode('utf-8')


def _read(data):
    """(the root, its areas for the state, [(item, whether it is removed)] in the order of the file)."""
    try:
        root = etree.fromstring(data, etree.XMLParser(resolve_entities=False, no_network=True, huge_tree=True))
    except etree.XMLSyntaxError as e:
        raise editdoc.Wrong(f'decor.svg cannot be read: {e}') from None
    rows, areas = [], []
    for g, els in _elements(root):
        areas.append({'id': g.get('id'), 'name': g.get('data-name') or g.get('id')})
        rows += [(_item(e, g.get('id'), len(rows) + n), e.get(BY_HAND) == REMOVED) for n, e in enumerate(els)]
    return root, areas, rows


def load(bundle, data):
    """{'decor': {'areas', 'items', 'removed'}}; {} for a decor.svg in the layout of before SPEC 25, which the editor does not change."""
    data = data['decor.svg'] or _blank(bundle)
    if data is None:
        return {}
    root, areas, rows = _read(data)
    if not LY.is_px(root):
        return {}
    return {'decor': {'areas': areas, 'items': [i for i, gone in rows if not gone], 'removed': [i for i, gone in rows if gone]}}


def save(bundle, data, state):
    """{'decor.svg': its new bytes} for the decor of the state. An item with no area, or one that the map has not, goes to the nearest."""
    decor, old = state.get('decor'), data['decor.svg'] or _blank(bundle)
    if not decor or old is None:
        return {}
    root, areas, rows = _read(old)
    split, was = Split(old), {i['id']: (i, gone) for i, gone in rows}
    for what, ids in (('areas', [a['id'] for a in areas]), ('shapes', [i['id'] for i, _ in rows])):
        if len(set(ids)) < len(ids):
            raise editdoc.Wrong(f'decor.svg has two {what} with the id {next(i for i in ids if ids.count(i) > 1)}: correct that first.')
    text, at = {}, {}                             # {id: the bytes of the element}, {id: what stands before it}
    spans = [(a, b, before) for inside, _, els in split.areas for (a, b), before in zip(els, [inside, *(b for _, b in els)])]
    for (i, _), (a, b, before) in zip(rows, spans):
        text[i['id']], at[i['id']] = old[a:b], old[before:a]
    names = {a['id']: a['name'] for a in [*areas, *decor.get('areas', [])]}
    order = {a['id']: [] for a in areas}
    drawn, seen, there = None, set(), []
    for i in decor.get('items', []):
        i = {**i, 'inside': i.get('inside') or None}
        if i.get('id') in seen:
            raise editdoc.Wrong(f'Two shapes have the id {i["id"]}.')
        seen.add(i.get('id'))
        before = was.get(i.get('id'))
        if before is None or before[1] or i != before[0]:
            wrong = check(i)
            if before is None and not wrong:
                drawn = _ids(bundle) if drawn is None else drawn
                wrong = [f'the drawing has the id {i["id"]} already.'] if i['id'] in drawn else []
            if wrong:
                raise editdoc.Wrong(f'The shape {i.get("id")}: {wrong[0]}')
            if i.get('area') not in names:
                i['area'], names[i['area']] = nearest(bundle, i) or (areas[0]['id'], areas[0]['name']) if areas else ('by-hand', 'By hand')
                order.setdefault(i['area'], [])
                i['area'] = max([i['area'], *_under(i, there)], key=list(order).index)
            text[i['id']] = _line(i, {BY_HAND: '1'})
        order.setdefault(i['area'], []).append(i['id'])
        there.append(i)
    gone = {i.get('id'): i for i in decor.get('removed', [])}
    last = {}                                     # what is removed stays after what it stood after
    for i, was_gone in rows:
        if i['id'] not in seen:
            now = {**gone.get(i['id'], i), 'area': i['area']}
            if not was_gone or now != i:
                text[i['id']] = _line(now if not check(now) else i, HIDDEN)
            ids, prev = order[i['area']], last.get(i['area'])
            ids.insert(ids.index(prev) + 1 if prev in ids else 0, i['id'])
        last[i['area']] = i['id'] if i['id'] in order[i['area']] else last.get(i['area'])
    out, pos = [], 0
    for a, (inside, close, els) in zip(areas, split.areas):
        ids, head = order.pop(a['id'], []), old[pos:inside]
        new = b''.join(at.get(i, b'\n') + text[i] for i in ids) + old[els[-1][1] if els else inside:close]
        if ids and head.endswith(b'/>'):          # as Inkscape writes an empty group
            head, new = head[:-2] + b'>', new + b'\n</g>'
        out += [head, new]
        pos = close
    out.append(old[pos:split.close])
    for a, ids in order.items():
        if ids:
            out.append(f'<g id="{a}" data-name="{LY._attr(names[a])}">\n'.encode() + b''.join(text[i] + b'\n' for i in ids) + b'</g>\n')
    new = b''.join([*out, old[split.close:]])
    return {} if new == old else {'decor.svg': new}


def _ids(bundle):
    with open(os.path.join(bundle.zone, 'drawing.svg'), encoding='utf-8') as fh:
        return set(re.findall(r'\sid="([^"]*)"', fh.read()))


# ---- one item ------------------------------------------------------------------------------------------------------------------

def _element(i):
    """The item as an element. Raises what lxml raises when its inside is no SVG."""
    parser = etree.XMLParser(resolve_entities=False, no_network=True)
    e = etree.fromstring(f'<{i["tag"]} xmlns="{NS}">{i.get("inside") or ""}</{i["tag"]}>', parser)
    for k, v in (('id', i['id']), ('data-layer', i['layer']), *i['attrs'].items()):
        e.set(k, v)
    return e


def _line(i, marks):
    """The item's text in the file, in the fixed layout (svgpatch), with its marks. A group that was moved has the way in its shapes: what
    compose measures, it measures without a group's transform."""
    e = _element(i)
    m = SHIFT.fullmatch(e.get('transform', '')) if i['tag'] == 'g' else None
    if m:
        del e.attrib['transform']
        for s in e.iter():
            _shift(s, float(m[1]), float(m[2] or 0))
    for k, v in marks.items():
        e.set(k, v)
    rows = svgpatch.layout(f'<svg xmlns="{NS}">{etree.tostring(e, encoding="unicode")}</svg>').split('\n')
    return '\n'.join(rows[1:-2]).encode('utf-8')


def _shift(e, dx, dy):
    """Move a shape by px, in its own numbers."""
    tag = LY.local(e)
    if tag == 'path':
        out = []
        for n, (c, v) in enumerate(LY.path_commands(e.get('d'))):
            if c.isupper() or not n:
                v = [v[0] + (dx if c == 'H' else dy)] if c in 'HV' else [*v[:5], v[5] + dx, v[6] + dy] if c == 'A' else \
                    [a + (dy if k % 2 else dx) for k, a in enumerate(v)]
            out.append((c, v))
        e.set('d', LY.path_text(out))
    elif tag in ('polygon', 'polyline'):
        v = [float(t) for t in re.findall(LY._NUM, e.get('points', ''))]
        e.set('points', ' '.join(f'{LY.num(x + dx)},{LY.num(y + dy)}' for x, y in zip(v[::2], v[1::2])))
    elif tag == 'use' and e.get('transform'):
        e.set('transform', f'translate({LY.num(dx)} {LY.num(dy)}) {e.get("transform")}')
    else:
        for names, d in ((('x', 'cx', 'x1', 'x2'), dx), (('y', 'cy', 'y1', 'y2'), dy)):
            for k in names:
                if k in LY.LENGTHS.get(tag, ()):
                    e.set(k, LY.num(float(e.get(k, 0)) + d))


def check(item):
    """What is wrong with an item, as sentences that end a line such as `The shape docks.1: ...`; [] when compose may draw it."""
    try:
        if not ID.fullmatch(item['id']):
            return ['its id has other signs than letters, numbers and . _ - :']
        if item['tag'] not in GEOMETRY or item['layer'] not in LY.DECOR_LAYERS:
            return [f'a decor has no {item["tag"]} on a layer {item["layer"]}.']
        e = _element(item)
    except (KeyError, TypeError, ValueError, etree.LxmlError):
        return ['it is not complete.']
    out = []
    for s in e.iter():
        tag = LY.local(s)
        if tag in ('desc', 'title'):
            continue
        if tag not in GEOMETRY or (s.text or '').strip() or s is not e and (s.tail or '').strip():
            return [f'a decor may not have {tag or "a remark or a script"}.' if tag not in GEOMETRY else 'it has text in it.']
        more = [k for k in s.attrib if k not in COMMON | GEOMETRY[tag] | MORE.get(tag, set())]
        if more:
            out.append(f'a {tag} may not have {more[0]}.')
        out += _numbers(s, tag)
        cls = (s.get('class') or '').split()
        out += [f'a decor has no class {c}.' for c in cls if c not in FILLS | LINES]
        if ('rm-s-stair' in cls) != (item['layer'] == 'stairs') and tag != 'g':
            out.append('the treads of stairs, and only they, are on the layer stairs.')
        if 'rm-s-wood' in cls and (item['layer'] != 'decorations' or s.get('data-tree') not in LY.TREES):
            out.append('a wood is on the layer decorations and names its tree.')
        if s.get('fill-rule') not in (None, 'evenodd', 'nonzero'):
            out.append('its fill-rule is none.')
    return out


def _numbers(s, tag):
    """What is wrong with the place of one shape."""
    from .sandbox import NO_STENCILS
    try:
        if tag == 'path':
            cmds = LY.path_commands(s.get('d'))
            v = [n for _, a in cmds for n in a]
            if not cmds or cmds[0][0] not in 'Mm':
                return ['its path does not begin with a point.']
        elif tag in ('polygon', 'polyline'):
            v = [float(t) for t in s.get('points', '').replace(',', ' ').split()]
            if len(v) < 4 or len(v) % 2:
                return ['it has too few points.']
        else:
            v = [float(s.get(k)) for k in LY.LENGTHS.get(tag, ()) if s.get(k) is not None]
    except ValueError:
        return ['its place is no number.']
    if not all(math.isfinite(n) and abs(n) < 4 * SIZE for n in v):
        return ['it lies far outside the map.']
    if any(float(s.get(k, 1)) < 0 for k in ('width', 'height', 'r', 'rx', 'ry')):
        return ['its size is below nothing.']
    if tag == 'use':
        name = s.get('href', '')
        if not re.fullmatch(r'#rm-[a-z-]+', name) or name[4:] in (*NO_STENCILS, 'compass') or name[4:] not in _sizes():
            return [f'there is no stencil {name}.']
    how = s.get('transform')
    if how is not None and not (SHIFT if tag == 'g' else MOVES).fullmatch(how):
        return ['a group can only be moved: translate(x y).' if tag == 'g' else 'it is turned in a way that compose does not know.']
    return []


# ---- where a new one belongs ----------------------------------------------------------------------------------------------------

def _bounds(item):
    """(x0, y0, x1, y1) in px of an item."""
    import shapely

    from . import svgread as SR
    e = _element(item)
    pts = [p for s in e.iter() if LY.local(s) in LY.SHAPES for ring, _ in SR.element_rings(s) for p in ring]
    pts += [SR.use_point(s, (x * float(s.get('width', 0)), y * float(s.get('height', 0)))) for s in e.iter() if LY.local(s) == 'use' for x in (0, 1) for y in (0, 1)]
    return shapely.MultiPoint([(p.x, p.y) if hasattr(p, 'x') else p for p in pts]).bounds


def _under(item, there):
    """The areas of what an item lies on, of `there`, the items before it: in an area that is drawn before one of those it would be under it."""
    a = _bounds(item)
    meets = lambda b: len(b) == 4 and a[0] <= b[2] and b[0] <= a[2] and a[1] <= b[3] and b[1] <= a[3]
    return [i['area'] for i in there if i['layer'] == item['layer'] and meets(_bounds(i))]


def nearest(bundle, item):
    """(id, name) of the area of the drawing whose pieces are nearest to the middle of an item, None when the drawing has no areas."""
    import shapely

    from . import svgread as SR
    x0, y0, x1, y1 = _bounds(item)
    mid, best = shapely.Point((x0 + x1) / 2, (y0 + y1) / 2), None
    for g, els in _elements(LY.parse(os.path.join(bundle.zone, 'drawing.svg'))):
        for s in (s for el in els for s in el.iter() if LY.local(s) in LY.SHAPES):
            rings = SR.element_rings(s)
            far = min((ln.distance(mid) for ln in SR.lines_of(rings)), default=math.inf)
            if any(c.startswith('rm-f-') for c in s.get('class', '').split()) and SR.area_of([r for r in rings if r[1]]).covers(mid):
                far = 0
            if best is None or far < best[0]:
                best = far, g.get('id'), g.get('data-name') or g.get('id')
    return best and best[1:]


# ---- what the page offers -------------------------------------------------------------------------------------------------------

def _sizes(repo='.'):
    from .sandbox import TOKENS
    with open(os.path.join(repo, TOKENS), encoding='utf-8') as fh:
        return json.load(fh)['stencils']


def stencils(repo='.'):
    """[{id, name, size, anchor, symbol}] of the stencils that finished maps use. `size` and `anchor` in px."""
    from . import draw
    sizes = _sizes(repo)
    symbol = lambda k: re.sub(r'\s*<title>[^<]*</title>| rm:anchor="[^"]*"', '', draw.symbol(k, repo))
    return [{'id': k, 'name': name, 'size': sizes[k]['size_px'], 'anchor': sizes[k]['anchor_px'], 'symbol': symbol(k)} for k, name in STENCILS.items()]


def kinds():
    """[{id, name, layer, class, closed, attrs}] of the shapes that a person can add, each a path."""
    return [dict(zip(('id', 'name', 'layer', 'class', 'closed', 'attrs'), (k, *v, {})[:6])) for k, v in KINDS.items()]
