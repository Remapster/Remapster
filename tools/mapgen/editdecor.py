"""The shapes and stencils of the map editor: decor.svg as areas and items, and back (docs/mapgen/EDITOR.md, part 3).

A part of the editor's state, as editdoc.PARTS wants it: `files`, `keys`, `load` and `save`. `Split` finds where each element of the
file begins and ends, so `save` puts the file together from its own bytes: an item that nobody changed keeps them, and a changed one gets
a new line at the same place. What a person made, changed or put elsewhere in the order has data-by-hand="1"; what is again as it was
committed has git's own line. What a person removed stays in the file, hidden (layout.BY_HAND), and one that the state does not name at
all counts as removed. Only what a person made and never committed leaves the file.

`check` lets through what the decorator may draw and compose knows, and nothing else. `stencils` and `kinds` are what the page offers: those
that finished maps use. The positions in the state are the file's own, px of the 2048 px map.
"""
import json
import math
import os
import re
import subprocess
from types import SimpleNamespace
from xml.parsers import expat

from lxml import etree

from . import alternate, editdoc
from . import glow as G
from . import layout as LY
from . import svgpatch
from .layout import BY_HAND, NS, REMOVED, SIZE

files, keys = ('decor.svg',), ('decor',)
XLINK = '{%s}' % LY.XLINK
HIDDEN = {BY_HAND: REMOVED, 'display': 'none'}
# What the groups of map.svg hold that is from decor.svg alone; nothing of it is elsewhere, but for the paper round
# symbols (`rm-halo`). editpic takes them out for `pics.bare`
BARE = ('water.gen.fill', 'water.gen.edge', 'terrain.gen.roads', 'steps.gen.stairs', 'thin.decorations.gen.decor', 'thin.buildings.gen.landmarks',
        'buildings.gen.landmarks', 'decorations.gen.decor', 'decorations.gen.stencils.standing', 'decorations.gen.live', 'ornaments.gen.banner')

STENCILS = {'tree': 'Broadleaf tree', 'conifer': 'Conifer', 'palm': 'Palm', 'canopy': 'Jungle tree', 'tuft': 'Tuft of grass', 'hill': 'Hill',
            'mountain': 'Mountain', 'rock': 'Rock', 'crystal': 'Crystal', 'waterfall': 'Waterfall', 'geyser': 'Geyser', 'hut': 'Hut or tent',
            'tower': 'Tower', 'tree-bare-1': 'Bare tree, tall', 'tree-bare-2': 'Bare tree, low', 'tree-bare-3': 'Bare tree, straight',
            'tree-jungle': 'Jungle tree of Elshimo', 'tree-adoulin': 'Tree of Ulbuka', 'tree-giant': 'Giant fir', 'bush-1': 'Bushes, large clump',
            'bush-2': 'Bushes, two heads', 'bush-3': 'Bush, small', 'high-hill-1': 'High hill, one back', 'high-hill-2': 'High hills, two backs',
            'high-hill-3': 'High hill with a dip', 'crystal-cluster': 'Crystals, dark blades', 'tower-aht-urhgan': 'Signal tower',
            'tower-horutoto': 'Tower of the Horutoto Ruins', 'burrow-hill': 'Hill of a burrow', 'burrow-door-south-west': 'Burrow entrance, south-west', 'burrow-door-south-east': 'Burrow entrance, south-east', 'burrow-door-north-west': 'Burrow entrance, north-west', 'burrow-door-north-east': 'Burrow entrance, north-east',
            'watchtower-aht-urhgan': 'Watchtower of Aht Urhgan', 'watchtower-whitegate': 'Watchtower with the way to Whitegate', 'crag': 'Crag', 'bamboo-1': 'Bamboo, large', 'bamboo-2': 'Bamboo, small', 'bamboo-3': 'Bamboo leaves', 'spire': 'Spire of Promyvion', 'grid-edge-1': 'Grid edge, two bars', 'grid-edge-2': 'Grid edge, large', 'grid-edge-3': 'Grid edge, three bars across', 'mesh-edge-1': 'Mesh edge, long', 'mesh-edge-2': 'Mesh edge, clump', 'mesh-edge-3': 'Mesh edge, for a notch', 'mesh-edge-4': 'Mesh edge, for a narrow cut',
            'giant-clam': 'Giant clam', 'tower-beaucedine': 'Tower of Beaucedine', 'gate-reisenjima': 'Gate of Reisenjima', 'pine-1': 'Pine', 'pine-2': 'Pine, low', 'great-root': "Great root of Ra'Kaznar", 'teleporter-aht-urhgan': 'Teleporter platform',
            'wave-red': 'Red portal', 'wave-green': 'Green portal', 'wave-blue': 'Blue portal', 'wave-purple': 'Purple portal', 'wave-white': 'White portal',
            'crystal-chain-1': 'Crystal chain, large link', 'crystal-chain-2': 'Crystal chain, small link', 'one-way': 'One-way arrow', 'two-way': 'Two-way arrow', 'key': 'Key', 'sack': 'Item sack', 'flame-spout': 'Flame Spout', 'ship-airship': 'Airship', 'ship-ferry': 'Ferry',
            'ship-manaclipper': 'Manaclipper', 'banner-sandoria': "Banner of San d'Oria", 'banner-bastok': 'Banner of Bastok',
            'banner-windurst': 'Banner of Windurst', 'banner-jeuno': 'Banner of Jeuno', 'banner-ahturhgan': 'Banner of Aht Urhgan',
            'banner-adoulin': 'Banner of Adoulin', 'banner-tavnazia': 'Banner of Tavnazia'}
# what a person calls all of a kind (glow.kind_of_stencil) that has several stencils
FAMILIES = {G.ARROW: 'Red arrow', 'tree-bare': 'Bare tree', 'bush': 'Bushes', 'high-hill': 'High hill', 'bamboo': 'Bamboo', 'grid-edge': 'Grid edge', 'mesh-edge': 'Mesh edge', 'pine': 'Pine', 'crystal-chain': 'Crystal chain'}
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
    'wood-tree-bare': ('Wood of bare trees', 'decorations', 'rm-s-wood', True, {'data-tree': 'tree-bare'}),
    'wood-tree-jungle': ('Jungle of Elshimo', 'decorations', 'rm-s-wood', True, {'data-tree': 'tree-jungle'}),
    'wood-tree-adoulin': ('Wood of Ulbuka', 'decorations', 'rm-s-wood', True, {'data-tree': 'tree-adoulin'}),
    'wood-bush': ('Bushes', 'decorations', 'rm-s-wood', True, {'data-tree': 'bush'}),
    'wood-bamboo': ('Bamboo thicket', 'decorations', 'rm-s-wood', True, {'data-tree': 'bamboo'}),
    'wood-pine': ('Wood of pines', 'decorations', 'rm-s-wood', True, {'data-tree': 'pine'}),
    'crystal-chain': ('Crystal chain', 'decorations', 'rm-s-detail', False, {'data-chain': 'crystal-chain'}),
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
    'gate': ('Line of a shut gate', 'decorations', 'rm-f-ink', True),
    'gate_locked': ('Yellow of a locked gate', 'decorations', 'rm-f-gate_locked', True),
    'covered': ('Covered edge, dashed', 'landmarks', 'rm-s-trail', False),
    'barrier': ('Barrier across a way', 'decorations', 'rm-f-barrier rm-s-barrier', True),
    'stair': ('Stair tread', 'stairs', 'rm-s-stair', False),
}
COMMON = {'id', 'class', 'fill', 'fill-rule', 'data-layer', 'data-name', 'data-tree', 'data-chain', 'data-unreached', 'data-sub-area', BY_HAND}
LIVE = 'data-live'              # on a stencil that the addon shows live: compose.LIVE
GEOMETRY = {**{t: set(names) for t, names in LY.LENGTHS.items()}, 'path': {'d'}, 'polygon': {'points'}, 'polyline': {'points'}, 'g': set()}
MORE = {'use': {'href', 'transform', LIVE, G.ATTR}, 'g': {'transform'}}
MOVES = re.compile(rf'(?:(?:translate|rotate|scale)\s*\(\s*{LY._NUM}(?:[\s,]+{LY._NUM}){{0,2}}\s*\)\s*)+')
SHIFT = re.compile(rf'\s*translate\s*\(\s*({LY._NUM})(?:[\s,]+({LY._NUM}))?\s*\)\s*')
ID = re.compile(r'[A-Za-z0-9_][\w.:-]*', re.A)
LIGHT = re.compile(r'\s*<g class="rm-glow.*? d="([^"]*)".*?</g>', re.S)       # in the symbol of a red arrow (tools/style/arrows.py)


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


def _item(e, area, name):
    attrs = {k.removeprefix(XLINK): v for k, v in e.attrib.items() if k not in ('id', 'data-layer', BY_HAND) and not k.removeprefix(XLINK).startswith('{')}
    if e.get(BY_HAND) == REMOVED:
        attrs.pop('display', None)
    inside = ''.join([(e.text or ''), *map(_bare_xml, e)]).strip() if len(e) else None
    return {'id': name, 'area': area, 'layer': e.get('data-layer') or 'decorations', 'tag': LY.local(e), 'attrs': attrs, 'inside': inside}


def _blank(bundle):
    """The decor.svg that a map without one starts from, as the decorator's sandbox makes it; None without a drawing."""
    from .sandbox import TOKENS_CSS
    drawing = os.path.join(bundle.zone, 'drawing.svg')
    if not os.path.exists(drawing):
        return None
    with open(os.path.join(bundle.repo, TOKENS_CSS), encoding='utf-8') as fh:
        return LY.prepared(LY.role_css(fh.read()), LY.areas_of(LY.parse(drawing))).encode('utf-8')


def _read(data):
    """(whether it is in px, its areas for the state, [row] in the order of the file). A row: `item`; `mark`, its data-by-hand; `text`, its
    bytes; `lead`, what stands before it. One without an id gets one here, and so does the second of an id, so that a file with such can be
    saved. Never an id that another in the file has: a save writes these for what was changed, and every other keeps its own."""
    try:
        root = etree.fromstring(data, etree.XMLParser(resolve_entities=False, no_network=True, huge_tree=True))
    except etree.XMLSyntaxError as e:
        raise editdoc.Wrong(f'decor.svg cannot be read: {e}') from None
    groups = _elements(root)
    rows, areas, used = [], [], {'area': set(), 'shape': set()}
    there = {e.get('id') for e in root.iter()}

    def own(what, name):
        base, n = name or what, 1 if name else 0
        if not name or name in used[what]:
            while not n or (name := f'{base}-{n}') in there | used['area'] | used['shape']:
                n += 1
        used[what].add(name)
        return name
    for (g, els), (inside, _, spans) in zip(groups, Split(data).areas):
        areas.append({'id': own('area', g.get('id')), 'name': g.get('data-name') or g.get('id')})
        for e, (a, b), before in zip(els, spans, [inside, *(b for _, b in spans)]):
            rows.append(SimpleNamespace(item=_item(e, areas[-1]['id'], own('shape', e.get('id'))), mark=e.get(BY_HAND), text=data[a:b], lead=data[before:a]))
    return LY.is_px(root), areas, rows


def _in_git(bundle):
    """(areas, {id: row}) of the decor.svg that was committed, an alternate's from its patch: a shape that is again as there was not changed
    by anybody. None where there is no telling."""
    git = lambda *a: subprocess.run(['git', '-C', bundle.repo, *a], capture_output=True, stdin=subprocess.DEVNULL)
    show = lambda name: git('show', f'HEAD:zones/{bundle.map}/{name}')
    if git('rev-parse', '--verify', 'HEAD').returncode:
        return None
    try:
        patch, own = show(alternate.PATCH), show('decor.svg')
        if patch.returncode and own.returncode:
            return [], {}
        data = own.stdout if patch.returncode else alternate._build(bundle, alternate.parse(patch.stdout), 'decor.svg').encode('utf-8')
        _, areas, rows = _read(data)
        return areas, {r.item['id']: r for r in rows}
    except (SystemExit, ValueError, editdoc.Wrong):
        return None


def load(bundle, data):
    """{'decor': {'areas', 'items', 'removed'}}; {} for a decor.svg in the layout of before SPEC 25, which the editor does not change.
    A removed one also has `after`: the id of what it stands after in its area, removed or not, None for the first."""
    data = data['decor.svg'] or _blank(bundle)
    if data is None:
        return {}
    px, areas, rows = _read(data)
    if not px:
        return {}
    before = [None, *(r.item for r in rows)]
    after = lambda r, p: p['id'] if p and p['area'] == r.item['area'] else None
    return {'decor': {'areas': areas, 'items': [r.item for r in rows if r.mark != REMOVED],
                      'removed': [{**r.item, 'after': after(r, p)} for r, p in zip(rows, before) if r.mark == REMOVED]}}


def _moved(ids, ref, stirred):
    """Which of `ids` stand elsewhere among each other than in `ref`: the fewest that explain the order, and of two that could have
    passed each other the one in `stirred`."""
    at = {i: n for n, i in enumerate(ref)}
    ids = [i for i in ids if i in at]
    if all(at[a] < at[b] for a, b in zip(ids, ids[1:])):
        return set()
    best = []                                     # the heaviest rising chain that ends at each: (weight, the one before)
    for n, i in enumerate(ids):
        w, prev = max(((best[k][0], k) for k in range(n) if at[ids[k]] < at[i]), default=(0, None))
        best.append((w + len(ids) + (i not in stirred), prev))
    n, stay = max(range(len(ids)), key=lambda k: best[k][0]), set()
    while n is not None:
        stay.add(ids[n])
        n = best[n][1]
    return set(ids) - stay


def save(bundle, data, state):
    """{'decor.svg': its new bytes} for the decor of the state. An item with no area, or one that the map has not, goes to the nearest."""
    decor, old = state.get('decor'), data['decor.svg'] or _blank(bundle)
    if not decor or old is None:
        return {}
    _, areas, rows = _read(old)
    was, split = {r.item['id']: r for r in rows}, Split(old)
    names = {a['id']: a['name'] for a in [*areas, *decor.get('areas', [])]}
    order = {a['id']: [] for a in areas}
    drawn, items, changed = None, {}, set()
    for i in decor.get('items', []):
        i = _plain(i)
        name = i.get('id')
        if name in items:
            raise editdoc.Wrong(f'Two shapes have the id {name}.')
        r = was.get(name)
        if r is None or r.mark == REMOVED or i != r.item:
            wrong = check(i)
            if not wrong:
                drawn = _ids(bundle) if drawn is None else drawn
                wrong = [f'the drawing has the id {s} already.' for s in _own_ids(i) - (_own_ids(r.item) if r else set()) if s in drawn]
            if wrong:
                raise editdoc.Wrong(f'The shape {name}: {wrong[0]}')
            if i.get('area') not in names:
                i['area'], names[i['area']] = nearest(bundle, i) or (areas[0]['id'], areas[0]['name']) if areas else ('by-hand', 'By hand')
                order.setdefault(i['area'], [])
                i['area'] = max([i['area'], *_under(i, items.values())], key=list(order).index)
            changed.add(name)
        order.setdefault(i['area'], []).append(name)
        items[name] = i
    text, went, moved = {r.item['id']: r.text for r in rows}, set(), set()          # put elsewhere now; those, and by hand ones to look at again
    stirred = changed | {i for i, r in was.items() if r.mark}
    for a, ids in order.items():
        here = _moved(ids, [r.item['id'] for r in rows if r.item['area'] == a], stirred)
        went |= here
        moved |= here | ({i for i in ids if was.get(i) and was[i].mark} if here else set())       # one by hand may be where git has it now
    removed = [r for r in rows if r.item['id'] not in items]
    git = _in_git(bundle) if changed or moved or any(r.mark != REMOVED for r in removed) else None
    git_areas, there = git or ([], {})
    for a, ids in order.items():
        elsewhere = _moved(ids, [i for i, r in there.items() if r.item['area'] == a], stirred | moved)
        if not moved & set(ids):                  # nobody moved anything here now: an order that git has not is no reason for a mark
            elsewhere &= changed
        for i in ids:
            if i not in changed | moved | elsewhere:
                continue
            g = there.get(i)
            if g and g.mark != REMOVED and i not in elsewhere and _same(items[i], g.item):
                text[i] = g.text
            elif i in changed or was[i].mark != '1':
                text[i] = _line(items[i], {BY_HAND: '1'})
    gone = {i.get('id'): _plain(i) for i in decor.get('removed', [])}
    last = {}                                     # what is removed stays after what it stood after
    for r in rows:
        name, a = r.item['id'], r.item['area']
        if name not in items:
            g, now = there.get(name), {**gone.get(name, r.item), 'area': a}
            if r.mark == '1' and git and not g:   # a person made it and nobody else has it
                continue
            if r.mark != REMOVED or now != r.item:
                now = r.item if check(now) else now
                text[name] = g.text if g and g.mark == REMOVED and _same(now, g.item) else _line(now, HIDDEN)
            ids = order[a]
            ids.insert(ids.index(last[a]) + 1 if a in last else 0, name)
        if name in order[a] and name not in went:
            last[a] = name
    out, pos, lead = [], 0, {r.item['id']: r.lead for r in rows}
    kept = {a['id'] for a in git_areas}
    for a, (inside, close, els) in zip(areas, split.areas):
        ids, head = order.pop(a['id']), old[pos:inside]
        new = b''.join(lead.get(i, b'\n') + text[i] for i in ids) + old[els[-1][1] if els else inside:close]
        if ids and head.endswith(b'/>'):          # as Inkscape writes an empty group
            head, new = head[:-2] + b'>', new + b'\n</g>'
        pos = close
        if els and not ids and git and a['id'] not in kept:       # an area that was made for what is no longer there
            head, new = head[:head.rindex(b'<g')], b''
            pos = old.index(b'>', close) + 1 + (old[old.index(b'>', close) + 1:][:1] == b'\n')
        out += [head, new]
    out.append(old[pos:split.close])
    for a, ids in order.items():
        if ids:
            out.append(f'<g id="{a}" data-name="{LY._attr(names[a])}">\n'.encode() + b''.join(text[i] + b'\n' for i in ids) + b'</g>\n')
    new = b''.join([*out, old[split.close:]])
    if new == old:
        return {}
    double = [i for i in svgpatch.twice(new) if i not in svgpatch.twice(old)]
    if double:
        who = [i for i in items if double[0] in _own_ids(items[i])]
        raise editdoc.Wrong(f'The id {double[0]} would be there twice, in {" and ".join(who)}. A copy needs ids of its own, its parts too.')
    return {'decor.svg': new}


def _plain(i):
    """An item as `_read` has it, whatever else the page keeps with it."""
    return {**{k: v for k, v in i.items() if k != 'after'}, 'inside': i.get('inside') or None}


def _own_ids(i):
    """The ids of an item and of its parts."""
    return {i['id'], *re.findall(r'\sid="([^"]*)"', i['inside'] or '')}


def _same(a, b):
    """Whether two items are drawn the same in the same area, however their numbers are written."""
    return a['area'] == b['area'] and _line(a, {}) == _line(b, {})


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
    out, known = [], _classes()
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
        out += [f'a decor has no class {c}.' for c in cls if c not in known]
        if ('rm-s-stair' in cls) != (item['layer'] == 'stairs') and tag != 'g':
            out.append('the treads of stairs, and only they, are on the layer stairs.')
        if 'rm-s-wood' in cls and (item['layer'] != 'decorations' or s.get('data-tree') not in LY.TREES):
            out.append('a wood is on the layer decorations and names its tree.')
        if s.get('data-chain') and (tag not in ('path', 'polyline') or item['layer'] != 'decorations' or s.get('data-chain') not in LY.CHAINS):
            out.append('a crystal chain is a line on the layer decorations.')
        if s.get('fill-rule') not in (None, 'evenodd', 'nonzero'):
            out.append('its fill-rule is none.')
        if s.get('fill') not in (None, 'none'):
            out.append('its colour comes from a class: fill may only be none.')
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
        if not re.fullmatch(r'#rm-[a-z0-9-]+', name) or name[4:] in (*NO_STENCILS, 'compass') or name[4:] not in _sizes():
            return [f'there is no stencil {name}.']
        if s.get(G.ATTR) is not None and (_glows(name[4:]) is None or G.text(G.parse(s.get(G.ATTR))) != s.get(G.ATTR)):
            return [f'a stencil {name} has no glow of that kind.']
        live = _sizes()[name[4:]].get('live')
        if s.get(LIVE) != live:                   # without the mark the addon would show it twice, and what has it for nothing not at all
            return [f'a stencil {name} has {LIVE}="{live}".' if live else f'a stencil {name} has no {LIVE}.']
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


def _classes(repo='.'):
    """The fills and lines of tokens.css, in px as decor.svg is. A class that is not there has no look: its shape would be black."""
    from .sandbox import TOKENS_CSS
    with open(os.path.join(repo, TOKENS_CSS), encoding='utf-8') as fh:
        return set(re.findall(r'^\.(rm-[sf]-\w+)\{', fh.read(), re.M))


def _glows(name, repo='.'):
    """Which of the usual glows (glow.usual) a stencil has: `arrow`, `paper`, or None."""
    from .sandbox import TOKENS
    with open(os.path.join(repo, TOKENS), encoding='utf-8') as fh:
        return 'arrow' if name in G.ARROWS else 'paper' if name in json.load(fh)['halo']['stencils'] else None


def gives_way(repo='.'):
    """The classes of the fills that give way to the paper round a stencil."""
    from .sandbox import TOKENS
    with open(os.path.join(repo, TOKENS), encoding='utf-8') as fh:
        return [f'rm-f-{n}' for n in json.load(fh)['halo']['fills']]


def stencils(repo='.'):
    """[{id, name, size, anchor, attrs, symbol}] of the stencils that finished maps use. `size` and `anchor` in px; `attrs`: what a new one
    has besides its place; `zones`, when there: the page offers it on their maps only. One with a glow also has `glow`, which of the usual
    ones; `kind` and `kind_name`, those that one value can be for. The symbol of a red arrow has no glow in it: `outline` is what it
    goes round."""
    from . import draw
    sizes = _sizes(repo)
    symbol = lambda k: re.sub(r'\s*<title>[^<]*</title>| rm:anchor="[^"]*"', '', draw.symbol(k, repo))

    def glow(k, name):
        kind, which = G.kind_of_stencil(k), _glows(k, repo)
        if not which:
            return {}
        light = LIGHT.search(draw.symbol(k, repo)) if which == 'arrow' else None
        return {'glow': which, 'kind': kind, 'kind_name': FAMILIES.get(kind, name), **({'outline': light[1]} if light else {})}
    return [{'id': k, 'name': name, 'size': sizes[k]['size_px'], 'anchor': sizes[k]['anchor_px'],
             'attrs': {LIVE: sizes[k]['live']} if 'live' in sizes[k] else {}, 'symbol': LIGHT.sub('', symbol(k)), **glow(k, name), **{n: sizes[k][n] for n in ('zones',) if n in sizes[k]}}
            for k, name in STENCILS.items()]


def kinds():
    """[{id, name, layer, class, closed, attrs}] of the shapes that a person can add, each a path."""
    return [dict(zip(('id', 'name', 'layer', 'class', 'closed', 'attrs'), (k, *v, {})[:6])) for k, v in KINDS.items()]
