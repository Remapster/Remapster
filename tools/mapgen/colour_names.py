"""The names of the colours in the addon's maps, by which a theme of the addon changes them (addons/remapster2/themes/GUIDE.md).

`name` gives each element that sets a colour one more class for it, and changes nothing else, so the map looks as before:
- `fill-water`, `stroke-ground_edge`: the colour is this one.
- `fill-floor-ground_edge-40-light-10`: it starts as `floor`, goes 40% of the way to `ground_edge` and then 10% of the way to `light`.
  `shadow` is multiplied, as the map's shades are: 20 of it leaves 80% of the colour and 20% of its product with `shadow`. `white` can
  only be the start.
- `shading` on what makes the ground darker or lighter.
- `is-tree`, `is-rock`, `is-mountain` on what a theme can hide. With two kinds, `is-rock-tree`, it goes when both are hidden.

The colour goes by the layer and the class of a shape, and its value is only looked at where it has no class: many caves have a ground that
looks like sand. What is in a mask is a share and no colour. What an editor drew with a colour of their own keeps it."""
import re

import numpy as np
import shapely
from shapely import affinity
from shapely.geometry import Polygon, box

from . import glow as G
from . import paper as P
from . import vectors as V

SVG = V.SVG
# The colour in the style (assets/style/tokens.json) and its name for themes. A floor with a name of `P.GROUND` moves with the ground.
PALETTE = {'paper': 'paper', 'floor_built': 'floor', 'floor_field': 'ground', 'floor_edge': 'ground_edge', 'road': 'road', 'building': 'building',
           'edge_glow': 'pit', 'pit': 'pit', 'snow': 'snow', 'sand': 'sand', 'lava': 'lava', 'ink': 'wall', 'ink_deco': 'drawing',
           'water': 'water', 'water_city': 'water', 'water_line': 'water_line', 'pond': 'pond', 'vegetation': 'grass', 'tree': 'tree', 'palm': 'palm',
           'canopy': 'canopy', 'rock': 'rock', 'mountain_wash': 'mountain', 'crystal': 'crystal', 'one_way': 'one_way', 'barrier': 'one_way',
           'one_way_light': 'one_way_edge', 'gate_locked': 'building', 'label': 'way_out', 'label_residential': 'way_home', 'grid_shade': 'grid'}
# These have no name of their own. Their values in the style are just these mixes, so a theme needs nothing new for them.
MIXES = {'mesh': 'road-rock-50', 'mesh_ground': 'mountain-rock-45'}
# The waves of the portals (L-06) have no name: their colour says which portal it is, so a theme leaves it as it is.
KEPT = {'wave_red', 'wave_green', 'wave_blue', 'wave_purple'}
# Of the classes for lines, whose names are not those of their colours.
LINES = {'wall': 'wall', 'wall_built': 'wall', 'building': 'wall', 'room': 'wall', 'room_below': 'wall', 'step': 'wall', 'stair': 'stairs',
         'slope': 'stairs', 'water_edge': 'water_edge', 'decoration': 'drawing', 'detail': 'drawing', 'trail': 'trail', 'ripple': 'water_line',
         'highlight': 'paper', 'leader': 'way_out', 'grid': 'grid', 'jump': 'one_way', 'barrier': 'wall'}
SYMBOLS = {'tree': 'tree', 'conifer': 'tree', 'palm': 'tree', 'canopy': 'tree', 'wood': 'tree', 'rock': 'rock', 'mountain': 'mountain', 'hill': 'mountain',
           'bush': 'tree', 'high': 'mountain', 'pine': 'tree'}          # by the first word of the stencil's name
SHAPES = {'tree': 'tree', 'palm': 'tree', 'canopy': 'tree', 'rock': 'rock'}
SHADES = 'shading', 'terrain.gen.tone'
HALO, HALO_REACH = 'halo.vec', 3          # map units: how far the paper round a symbol can be from it
FAR = 3.0                 # levels of 255: a mix that is farther from the colour that is drawn is none
BESIDE = 2                # map units: how near a floor is to the way that goes on from it
FAR_SHADE = 16.0          # the shades are warmer and colder ones of about one colour


class Colours:
    """The colours of a theme of the maps by their names, and what a colour without a class is made of."""
    def __init__(self, tokens, theme):
        self.theme, self.found, value = P.Theme(tokens, theme), {}, lambda name: P.rgb(tokens['palette'][name]['value'])
        change = {**dict.fromkeys(P.GROUND, self.theme.ground), **dict.fromkeys(P.OVER, self.theme.over)}
        self.of = {}
        for name, key in PALETTE.items():
            self.of.setdefault(key, np.round(change.get(name, self.theme.plain)(value(name)) * 255))
        height = tokens['shading']['height']
        self.of |= {'light': np.round(self.theme.ground(P.rgb(height['light'])) * 255), 'shadow': np.round(self.theme.over(P.rgb(height['low'])) * 255),
                    'white': np.full(3, 255.0)}
        self.tints = tokens['woods']['tints']

    def named(self, text, among=None):
        """The name of a colour of the style."""
        c = np.round(P.rgb(text) * 255)
        return next((k for k in among or self.of if np.abs(self.of[k] - c).max() <= 1 and k != 'white'), None)

    def mixed(self, text, starts, steps, far=FAR):
        """The nearest mix, as few parts as do: from one of `starts` on by each of `steps`, [(name, ...)], one of each or none."""
        key = text, tuple(starts), tuple(steps), far
        if key not in self.found:
            c = np.round(P.rgb(text) * 255)
            self.found[key] = min((m for s in starts for m in self.ways(c, self.of[s], (s,), steps)), key=lambda m: m[0])
        off, parts = self.found[key]
        return '-'.join(parts) if off - 0.5 * len(parts) <= far else None

    def ways(self, c, now, parts, steps):
        """[(how far it is from `c`, and half a level for each part, its parts)]."""
        yield np.abs(now - c).max() + 0.5 * len(parts), parts
        if not steps:
            return
        yield from self.ways(c, now, parts, steps[1:])
        for name in steps[0]:
            to = now * self.of[name] / 255 if name == 'shadow' else self.of[name]
            way = to - now
            if not way.any():
                continue
            if len(steps) == 1:                    # straight to the nearest place on the way
                shares = [int(np.clip(round(float((c - now) @ way / (way @ way)) * 100), 0, 100))]
            else:
                shares = range(4, 101, 4)
            for n in shares:
                if n:
                    yield from self.ways(c, now + way * n / 100, (*parts, name, str(n)), steps[1:])


def name_labels(labels, tokens, theme):
    """The same for the labels as data: `colour` is the name of theirs. That of an exit is the one of its arrow."""
    colours = Colours(tokens, theme)
    for label in labels:
        leads = label['class'].startswith('rm-mt-exit')
        label['colour'] = colours.named(label['style']['fill'], ('way_home',)) or 'way_out' if leads else of_a_name(label['class'])


def of_a_name(css):
    return 'name_water' if css in ('rm-mt-water', 'rm-mt-sea') else 'name'


def name(root, tokens, theme):
    """Names the colours of the addon's version of a map, whose layers still have their ids. Returns what has none: {(layer, colour)}."""
    doc, colours, without = V.Map(root), Colours(tokens, theme), set()
    order = {c: n for n, c in enumerate(doc.css)}
    ways, floors = {}, []

    def walk(el, layers, own):
        if not isinstance(el.tag, str) or el.tag in (f'{SVG}mask', f'{SVG}clipPath', f'{SVG}style'):
            return
        i = el.get('id') or ''
        layers = (*layers, i) if i else layers
        own = own or i.endswith('.art') or bool(G.CHOSEN.search(i))
        classes = (el.get('class') or '').split()
        more = [f'{key}-{of}' for key in ('fill', 'stroke') if (of := colour(el, key, classes, layers, own))]
        if i in SHADES:
            more.append('shading')
        if kind := hideable(el, classes, layers):
            more.append(f'is-{kind}')
        if more:
            el.set('class', ' '.join([*classes, *more]))
        for child in el:
            walk(child, layers, own)

    def colour(el, key, classes, layers, own):
        """The name of the colour that the element itself sets: its own style counts more than its classes, and those more than an attribute."""
        said = re.search(rf'(?:^|;)\s*{key}:\s*([^;]+)', el.get('style') or '')
        of = [c for c in classes if key in doc.css.get(c, {})]
        if of and not said:
            of = max(of, key=order.get)
            if doc.css[of][key] == 'none':
                return None
            kind = re.sub(r'^rm-\w-', '', of)
            if of.startswith('rm-mt-'):            # a name that an editor wrote; the others are no part of the drawing
                return of_a_name(of)
            found = LINES.get(kind) if key == 'stroke' and not of.startswith('rm-c-') else PALETTE.get(kind) or MIXES.get(kind)
            if 'steps.gen' in layers and found == 'wall':
                found = 'stairs'
            if found is None and kind not in KEPT:
                without.add((layers[-1], of))
            return found
        value = (said[1] if said else el.get(key) or '').strip()
        if not value.startswith('#') or own:
            return None
        if SHADES[0] in layers:
            found = colours.mixed(value, ('white',), (('shadow',),), FAR_SHADE)
            return None if found == 'white' else found
        found = 'light' if SHADES[1] in layers else None
        if way := next((n for n in layers if n.startswith('context.shade.')), None):
            found = colours.mixed(value, *beside(way))
        elif (wood := next((n for n in layers if n.startswith('rm-wood-')), None)) and (tint := re.match(r'rm-wood-.+-(\d)m?$', wood)):
            to = 'drawing' if key == 'stroke' else next((PALETTE[n] for n in ('canopy', 'sand', 'ink_deco') if f'rm-f-{n}' in classes), 'tree')
            found = f'paper-{to}-{round(colours.tints[int(tint[1])][to == "drawing"] * 100)}'
        found = found or colours.named(value)
        if found is None and any(n in layers for n in ('ornaments.gen.signs', 'ornaments.gen.legend')):
            return None                            # the colour of a sign says which zone it is, so a theme leaves it
        if found is None:
            without.add((layers[-1] if layers else '', value))
        return found

    def beside(way):
        """What the shades of a way past an exit are made of: they go on from those of the floor there (passage.py), and the colours of
        the floors are too near to each other to tell by them which one it is."""
        if way not in ways:
            if not floors:
                for layer, top in doc.ids.items():
                    if layer.startswith('terrain.gen.walkable') or layer == 'terrain.gen.roads':
                        for el in top.iter(*(f'{SVG}{tag}' for tag in ('path', 'rect', 'polygon', 'circle', 'ellipse'))):
                            of = 'road' if layer.endswith('roads') else colour(el, 'fill', (el.get('class') or '').split(), (layer,), False)
                            if of and of != 'paper':                       # that is a hole
                                floors.append((area(el), of))
            place = shapely.union_all([area(el) for el in doc.ids[way].iter(f'{SVG}path')]).buffer(BESIDE)
            near = {of for shape, of in floors if shape.intersects(place)}
            starts = sorted(near - {'road'}) or ['road' if near else 'ground']
            soft = (('road',),) if 'road' in near and starts != ['road'] else ()       # its edges on the ground are soft
            ways[way] = starts, (*soft, ('ground_edge',), ('light', 'shadow'))
        return ways[way]

    walk(root, (), False)
    halo(root)
    return without


def area(el):
    """What a filled shape covers, in map units."""
    scale = next((float(m[1]) for e in el.iterancestors() if (m := re.fullmatch(r'scale\(([\d.]+)\)', e.get('transform') or ''))), 1)
    return affinity.scale(shapely.make_valid(V.SR.area_of(V.SR.element_rings(el))), scale, scale, origin=(0, 0))


def symbol(el):
    """The kind of drawing that a <use> shows, such as tree, or None."""
    link = re.match(r'#rm-(\w+)', el.get('href') or el.get('{http://www.w3.org/1999/xlink}href') or '') if el.tag == f'{SVG}use' else None
    return link and link[1]


def hideable(el, classes, layers):
    if any(i.startswith('rm-') for i in layers):
        return None                               # a part of a symbol goes with it
    kinds = [c[5:] for c in classes if c.startswith('rm-f-')]
    # with a wall round it, it is a place on the map and no drawing
    walled = any(LINES.get(c[5:]) == 'wall' for c in classes if c.startswith('rm-m-'))
    return SYMBOLS.get(symbol(el)) or (None if walled else next((SHAPES[k] for k in kinds if k in SHAPES), None))


def halo(root):
    """The paper round a symbol, or a colour in its place, goes with it. Pieces that touch stay together, with the kinds of all symbols in
    them."""
    tops = [g for g in root.iter(f'{SVG}g') if (i := g.get('id') or '') == HALO or G.CHOSEN.search(i)]
    if not tops:
        return
    around = []
    for el in root.iter(f'{SVG}use'):
        try:
            x, y, w, h = (float(el.get(k)) for k in ('x', 'y', 'width', 'height'))
        except TypeError:
            continue
        around.append((box(x, y, x + w, y + h).buffer(HALO_REACH), SYMBOLS.get(symbol(el))))
    # what is drawn without a symbol and can be hidden has its paper too, but no box: its pieces stay
    for path in [path for top in tops for path in top.iter(f'{SVG}path')]:
        by_kinds = {}
        for rings, area in pieces(path.get('d')):
            kinds = {kind for place, kind in around if place.intersects(area)}
            goes_with = 'is-' + '-'.join(sorted(kinds)) if kinds and None not in kinds else None
            by_kinds[goes_with] = by_kinds.get(goes_with, '') + rings
        for goes_with, rings in by_kinds.items():
            part = path.makeelement(path.tag, {**path.attrib, 'd': rings, **({'class': goes_with} if goes_with else {})})
            path.addprevious(part)
        path.getparent().remove(path)


def pieces(d):
    """[(its path data as it was, its area in map units)] of each piece of a path of `vectors.path_d`: an edge with the holes in it."""
    rings = []
    for text in re.findall(r'M[^M]+', d):
        n = np.array([float(v) for v in re.findall(r'-?[\d.]+', text)]).reshape(-1, 2)
        rings.append((text, Polygon(np.cumsum(n, 0) / V.TENTHS)))
    rings.sort(key=lambda r: -r[1].area)
    out = []
    for text, area in rings:
        inside = [p for p in out if p[1].contains(area.representative_point())]
        hole = inside and not any(h.contains(area.representative_point()) for h in inside[-1][2])
        if hole:
            inside[-1][0] += text
            inside[-1][2].append(area)
        else:
            out.append([text, area, []])
    return [(text, area) for text, area, _ in out]
