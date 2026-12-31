"""The vector versions of what compose puts into map.svg as a picture or a filter (SPEC 41), for the addon.

The addon draws the maps from their SVG on the player's machine, where embedded pictures, masks and blur filters are many
times slower than plain shapes. So beside each of them compose writes the same thing as shapes, hidden: a group
`<id>.vec` with data-for="addon" and display="none", and data-for="png" on what it stands for. No renderer draws it;
`mg compose-addon` (addon.py) takes one version out and shows the other.

- **Bands.** A shade is cut into bands of one opacity each, side by side, so every pixel is shaded once. Layers on top of
  each other would each round to 8 bits and give a tint. Neighbours are simplified together and written alike.
- **Paper.** The paper is one flat colour, so water that fades and the paper round symbols are bands of paper on top.
- **Cut shapes.** What fades over other things (walls and coasts at their ends, the floor past an exit) is cut itself.

The shades are compose's own, before they become 8-bit pictures with a grain: `Shade`s by the id of their mask."""
import math
import re
from concurrent.futures import ThreadPoolExecutor
from typing import NamedTuple

import contourpy
import numpy as np
import shapely
from lxml import etree
from scipy import ndimage
from scipy.special import erf
from shapely.geometry import MultiPolygon, Polygon, box
from shapely.ops import substring

from . import svgread as SR
from .bundle import polygons

SVG = '{http://www.w3.org/2000/svg}'
VERSION = '1'             # in map.svg's <rm:mapgen vectors="...">: the map has them. Raise it when addon.py must tell maps apart
FOR, ADDON, PICTURE = 'data-for', 'addon', 'png'
STEP = 2.0                # levels of 255 from one band to the next: less does not show, and the file grows
HALO_STEP = 16.0          # those round a symbol, whose edge is short
TOLERANCE = 0.4           # map units: how far the edge between two bands may move (shapely.coverage_simplify)
LEAST = 0.5               # square map units: smaller specks and pinholes of a band are left out
FADE = 16                 # steps of a wall or the floor that fades out
SEAM = 0.1                # map units: how far the part of a line that fades runs in under the part that does not
SHADES = 6.0              # levels between the colours of the floor past an exit
ROAD = 8                  # bands of a road's soft edge
WET = 1024                # px: the grid of the water's fades
WET_RIM = 1.0             # map units: how far past the water they reach
TENTHS, HUNDREDTHS = 10, 100     # whole numbers a map unit is written in: the bands, and what is cut
WORKERS = 6
GRID_CLIP = 'rm-clip-grid'       # cuts a line at the outer line of the grid (compose.end_at_grid); the addon's lines go on
DRAWN = {SVG + t for t in ('path', 'polygon', 'polyline', 'line', 'rect', 'circle', 'ellipse')}


class Shade(NamedTuple):
    """A share, 0 to 1, on a window of a (size, size) raster of the whole map; without a window, on all of it."""
    share: np.ndarray
    size: int
    window: tuple = (slice(0, None), slice(0, None))

    def box(self):
        k = 512 / self.size
        return (self.window[1].start or 0) * k, (self.window[0].start or 0) * k, k

    def tight(self):
        """The same without the empty rows and columns round it."""
        rows, cols = (np.flatnonzero((self.share > 0).any(a)) for a in (1, 0))
        if not len(rows):
            return self
        r, c = ((v[0], v[-1] + 1) for v in (rows, cols))
        y, x = (w.start or 0 for w in self.window)
        return Shade(self.share[slice(*r), slice(*c)], self.size, (slice(y + r[0], y + r[1]), slice(x + c[0], x + c[1])))


# ---- shapes ---------------------------------------------------------------------------------------------------------

def over(shade, level, least=LEAST):
    """Where a shade is over a level. A higher level always lies inside a lower one."""
    x, y, k = shade.box()
    a = np.pad(shade.share, 1)
    h, w = a.shape
    pts, offsets = contourpy.contour_generator(x + (np.arange(w) - 0.5) * k, y + (np.arange(h) - 0.5) * k, a,
                                               fill_type='OuterOffset').filled(level, 1e9)
    out = []
    for p, o in zip(pts, offsets):
        rings = [Polygon(p[a:b]) for a, b in zip(o, o[1:]) if b - a > 3]
        if rings and rings[0].area > least:
            out.append(Polygon(rings[0].exterior, [r.exterior for r in rings[1:] if r.area > least]))
    return shapely.make_valid(MultiPolygon(out)) if out else Polygon()


def path_d(geom, unit):
    """Path data in whole numbers, relative. Every ring begins at its first corner and runs the same way round, so the edge
    two bands share is the same text twice, which packs well."""
    out = []
    for p in polygons(geom):
        for r in (p.exterior, *p.interiors):
            c = np.rint(np.asarray(r.coords if r.is_ccw else r.coords[::-1])[:-1] * unit).astype(int)
            c = np.roll(c, -np.lexsort(c.T)[0], 0)
            step = np.diff(c, axis=0)
            step = step[(step != 0).any(1)]
            if len(step) > 1:
                out.append(f'M{c[0][0]} {c[0][1]}l' + ' '.join(f'{a} {b}' for a, b in step).replace(' -', '-') + 'z')
    return ''.join(out)


def piece(geom, opacity=1.0, unit=TENTHS, colour=None):
    d = path_d(geom, unit)
    return '<path' + (f' fill="{colour}"' if colour else '') + (f' fill-opacity="{opacity:.3f}"' if opacity < 1 else '') \
        + f' fill-rule="evenodd" d="{d}"/>' if d else ''


def side_by_side(areas, clip, tolerance):
    """[(number, geometry)] of what each area has over the next one, the edges between them simplified as one."""
    rings = [(n, MultiPolygon(polygons(shapely.make_valid(a.difference(b))))) for n, (a, b) in enumerate(zip(areas, [*areas[1:], Polygon()]))]
    rings = [(n, g) for n, g in rings if not g.is_empty]
    if not rings:
        return []
    thin = shapely.coverage_simplify(np.array([g for _, g in rings], object), tolerance)
    return [(n, g if clip is None else shapely.make_valid(g).intersection(clip)) for (n, _), g in zip(rings, thin)]


def bands(shade, contrast, clip=None, strength=1.0, step=STEP, tolerance=TOLERANCE, least=LEAST):
    """The bands of a shade as paths. `contrast`: how many levels its colour changes the map at full strength."""
    shade = shade.tight()
    top = float(shade.share.max())
    n = max(2, math.ceil(top * contrast / step))
    areas = [over(shade, top * (k + 0.5) / n, least) for k in range(n)]
    return ''.join(piece(g, strength * top * (k + 1) / n) for k, g in side_by_side(areas, clip, tolerance))


def gone(shades, least=0.05, tolerance=0.04):
    """FADE areas one inside the other: where at least (k + 0.5) / FADE of what a mask fades is gone, over all its pictures.
    None when it takes nothing."""
    out, shades = [], [s.tight() for s in shades]
    for k in range(FADE):
        g = shapely.union_all([shapely.make_valid(over(s, (k + 0.5) / FADE, least).simplify(tolerance)) for s in shades])
        out.append(g.intersection(out[-1]) if out else g)
    return None if not out or out[0].is_empty else out


# ---- map.svg --------------------------------------------------------------------------------------------------------

def rgb(colour):
    return np.array([int(colour[i:i + 2], 16) for i in (1, 3, 5)], float)


def levels(a, b):
    """How far two colours lie apart; blue counts half, the eye hardly sees its steps."""
    return float((np.abs(np.asarray(a) - b) * (1, 1, 0.5)).max())


class Map:
    def __init__(self, root):
        self.root = root
        self.ids = {e.get('id'): e for e in root.iter() if isinstance(e.tag, str) and e.get('id')}
        css = ''.join(e.text or '' for e in root.iter(f'{SVG}style'))
        self.css = {name: dict(p.split(':', 1) for p in body.split(';') if ':' in p) for name, body in re.findall(r'\.([\w-]+)\{([^}]*)\}', css)}

    def style(self, el, key):
        """A property of the shape's own style or class, or None."""
        own = re.search(rf'(?:^|;)\s*{key}:([^;]+)', el.get('style') or '')
        return own[1] if own else el.get(key) or next((self.css[c][key] for c in (el.get('class') or '').split()
                                                       if key in self.css.get(c, {})), None)

    def clip(self, el):
        ref = (el.get('clip-path') or '')[5:-1]
        return shapely.union_all([SR.area_of(SR.element_rings(s)) for s in self.ids[ref]]) if ref else None

    def put(self, beside, name, body, unit=TENTHS, crisp=True, more=''):
        """The vector version of an element, right after it. Bands have hard edges: soft ones would leave seams."""
        if body:
            edges = ' shape-rendering="crispEdges"' if crisp else ''
            beside.addnext(etree.fromstring(f'<g xmlns="{SVG[1:-1]}" id="{name}.vec" {FOR}="{ADDON}" display="none"{more}>'
                                            f'<g transform="scale({1 / unit:g})"{edges}>{body}</g></g>', etree.XMLParser(huge_tree=True)))

    def shape(self, el):
        """What a filled or stroked shape covers, and its colour."""
        rings = SR.element_rings(el)
        if self.style(el, 'fill') != 'none':
            return SR.area_of(rings, self.style(el, 'fill-rule') == 'evenodd'), self.style(el, 'fill')
        wide = float(self.style(el, 'stroke-width')) / 2
        cap = {'round': 'round', 'square': 'square'}.get(self.style(el, 'stroke-linecap'), 'flat')
        join = 'round' if self.style(el, 'stroke-linejoin') == 'round' else 'mitre'
        dash = [float(v) for v in re.findall(r'[\d.]+', self.style(el, 'stroke-dasharray') or '')]
        parts = []
        for ln in SR.lines_of(rings):
            starts = np.arange(0, ln.length, sum(dash)) if dash else [0]
            parts += [substring(ln, a, min(a + dash[0], ln.length)) for a in starts] if dash else \
                [shapely.LinearRing(ln.coords) if ln.is_closed and len(ln.coords) > 3 else ln]
        return shapely.make_valid(shapely.union_all([p.buffer(wide, cap_style=cap, join_style=join, mitre_limit=4) for p in parts])), \
            self.style(el, 'stroke')

    def opacity(self, el):
        """How strong its colour is: its own opacity, and what it or a group round it says of its stroke or fill."""
        key = 'stroke-opacity' if self.style(el, 'fill') == 'none' else 'fill-opacity'
        said = next((v for v in (self.style(el, key), *(a.get(key) for a in el.iterancestors())) if v), 1)
        return float(el.get('opacity') or 1) * float(said)

    def cut(self, els, areas, lines):
        """The shapes `els` cut by a fade (`gone`). `lines`: they are lines, with smooth edges, so the steps lie one inside the
        other (side by side they would show seams), and those of one colour become one, or they would darken where they meet.
        Other shapes get steps side by side."""
        sets = {}
        for el in els:
            if any(e.get(FOR) or e.get('display') == 'none' for e in (el, *el.iterancestors())):
                continue                          # has one already, or an editor hid it
            geom, colour = self.shape(el)
            if geom.intersects(areas[0]):
                pale = next((a for a in el.iterancestors() if a.get('opacity')), None)      # a group that fades what is in it (passage.one_tone)
                crossed = next((a for a in el.iterancestors() if (a.get('mask') or '').startswith('url(#rm-line-fade')), None)      # by a red arrow (arrowfade.py)
                key = (colour, self.opacity(el), pale, crossed, *(() if lines else (el,)))
                sets.setdefault(key, []).append((el, geom))
        for (colour, opacity, *_), found in sets.items():
            geom, body = shapely.union_all([g for _, g in found]), ''
            if lines:
                have, near = 0.0, areas[0].buffer(SEAM)
                for k in range(1, FADE):
                    share = k / FADE
                    body += piece(geom.difference(areas[FADE - k]).intersection(near).simplify(0.01), 1 - (1 - share) / (1 - have), HUNDREDTHS)
                    have = share
                body += piece(geom.difference(areas[0]).simplify(0.01), 1, HUNDREDTHS)
            else:
                for k in range(FADE):
                    body += piece((areas[k - 1].intersection(geom) if k else geom).difference(areas[k]), 1 - k / FADE, HUNDREDTHS)
            last = found[-1][0]
            self.put(last, last.get('id') or f'{last.getparent().get("id")}.{len(last.getparent())}', body or '<g/>', HUNDREDTHS, not lines,
                     f' fill="{colour}"' + (f' opacity="{opacity:g}"' if opacity < 1 else ''))
            for el, _ in found:
                el.set(FOR, PICTURE)


def add(root, shades, tokens):
    """Puts the vector versions into a composed map, which has its hidden elements marked. `shades`: {mask id: [Shade]}, for
    'rm-halo' of the symbols alone, as the labels leave the addon's picture, 'rm-glow.<n>' of a colour round symbols, and {id of a
    context.shade: its colours (h, w, 3)}."""
    doc, colour = Map(root), lambda name: tokens['palette'][name]['value']
    paper, water = colour('paper'), tokens['fills']['water']
    floor = rgb(doc.css['rm-f-floor_field']['fill'])
    drop = doc.ids.get('drops')
    coast, halo = shades.get('rm-water-fade'), shades.get('rm-halo')
    fades = {'ways': shades.get('rm-way-fade', ()), 'floors': shades.get('rm-way-fade.floor', ()), 'coast': coast or (), 'halo': halo or ()}
    jobs = []
    for name, against in (('ground.edge', None), ('tone.light', None), ('drops', 'multiply')):
        el = doc.ids.get(name)
        got = shades.get((el.get('mask') or '')[5:-1]) if el is not None and el.get('display') != 'none' else None
        if got:
            fill, strength = doc.style(el, 'fill'), doc.opacity(el)
            seen = levels(floor * rgb(fill) / 255 if against else rgb(fill), floor)
            jobs.append((el, name, fill, (got[0], seen * strength, doc.clip(el), strength), {}))
            el.set(FOR, PICTURE)
    if halo:                                      # past the layer `shading`, which is multiplied
        jobs.append((doc.ids['shading'], 'halo', paper, (halo[0]._replace(share=1 - halo[0].share), 64),
                     {'step': HALO_STEP, 'tolerance': 0.12, 'least': 0.05}))
    for name, shade in shades.items():
        for el in [e for e in root.iter(f'{SVG}rect') if name.startswith('rm-glow.') and e.get('mask') == f'url(#{name})' and e.get('display') != 'none']:
            jobs.append((el, el.get('id'), el.get('fill'), (shade[0], 64), {'step': HALO_STEP, 'tolerance': 0.12, 'least': 0.05}))
            el.set(FOR, PICTURE)
    wet = water_lost(doc, shades)
    if wet:
        jobs.append((doc.ids['water.gen'], 'water.fade', paper, (wet, levels(rgb(doc.css['rm-f-water']['fill']), rgb(paper)) * float(water.get('opacity', 0.5)),
                                                                 box(0, 0, 512, 512)), {}))
    with ThreadPoolExecutor(WORKERS) as pool:     # each takes up to a second, most of it in shapely, which runs beside other threads
        bodies = [pool.submit(bands, *args, **more) for *_, args, more in jobs]
        steps = {k: pool.submit(gone, [s._replace(share=1 - s.share) for s in v]) for k, v in fades.items()}
    for (el, name, fill, *_), body in zip(jobs, bodies):
        doc.put(el, name, body.result(), more=f' fill="{fill}"')
    ways, floors, open_, soft = (steps[k].result() for k in ('ways', 'floors', 'coast', 'halo'))
    drawn = lambda top: [e for e in top.iter() if e.tag in DRAWN]
    faded = [e for e in root.iter() if e.tag in DRAWN and e.get('mask')]
    if coast:
        for el in [e for e in faded if e.get('mask') == 'url(#rm-water-fade)']:
            both = ways and any(a is doc.ids['walls.gen'] for a in el.iterancestors())
            if open_:
                doc.cut([el], [shapely.union(a, b) for a, b in zip(open_, ways)] if both else open_, True)
    if soft:
        doc.cut([e for e in faded if e.get('mask') == 'url(#rm-halo)'], soft, False)
    if ways:
        doc.cut(drawn(doc.ids['walls.gen']), ways, True)
        if (stairs := doc.ids.get('steps.gen.stairs')) is not None:
            doc.cut([e for e in drawn(stairs) if e.get('mask') == 'url(#rm-way-fade)'], ways, True)      # the treads on them
        doc.cut(drawn(doc.ids['terrain.gen.context']), floors or ways, False)
        doc.cut([e for e in drawn(doc.ids['decorations.gen.decor']) if e.get('mask') == 'url(#rm-way-fade)'], ways, False)      # the tints on them
    for name, colours in shades.get('ways', {}).items():
        carry_on(doc, doc.ids[name], colours, floors or ways)
    roads(doc)
    return len(root.findall(f'.//{SVG}g[@{FOR}="{ADDON}"]'))


def water_lost(doc, shades):
    """How much of the water its fades take, by its open edges and by the open sea, multiplied, to the very edge of the map.
    None without."""
    masks = [s for i in ('rm-water-fade', 'rm-sea-fade') for s in shades.get(i, ())]
    wet = [doc.shape(e)[0] for e in doc.ids['water.gen'].iter() if e.tag in DRAWN] if masks else []
    if not wet:
        return None
    from . import compose as CO
    keep, at = np.ones((WET, WET), np.float32), (np.arange(WET) + 0.5) * 512 / WET
    for s in masks:
        x, y, k = s.box()
        rows, cols = (at - y) / k - 0.5, (at - x) / k - 0.5
        r, c = (np.flatnonzero((v > -1) & (v < n)) for v, n in zip((rows, cols), s.share.shape))
        if len(r) and len(c):
            keep[np.ix_(r, c)] *= ndimage.map_coordinates(s.share.astype(np.float32), np.meshgrid(rows[r], cols[c], indexing='ij'), order=1, mode='nearest')
    near = CO.poly_mask(shapely.union_all(wet).buffer(WET_RIM), WET)
    lost = Shade(np.pad(np.where(near, 1 - keep, 0), 1, mode='edge'), WET, (slice(-1, None), slice(-1, None)))
    return lost if lost.share.max() > 0 else None


def carry_on(doc, el, colours, ways):
    """The floor's shade on a way past an exit (passage.carry_on): flat colours from light to dark, side by side, faded out."""
    x, y, k = float(el.get('x')), float(el.get('y')), float(el.get('width')) / colours.shape[1]
    grey = colours.mean(2)
    low, high = float(grey.min()), float(grey.max())
    n = int(np.clip(round((high - low) / SHADES) + 1, 2, 10))
    dark = Shade((high - grey) / 255, 512 / k, (slice(y / k, None), slice(x / k, None)))
    whole = [box(x, y, x + colours.shape[1] * k, y + colours.shape[0] * k)]
    for i in range(1, n):
        whole.append(shapely.make_valid(over(dark, (high - low) * i / n / 255, 0.05)).intersection(whole[-1]) if high > low else Polygon())
    body = ''
    for i, g in side_by_side(whole, doc.clip(el), 0.1):
        here = (grey <= high - (high - low) * i / n) & (grey >= high - (high - low) * (i + 1) / n)
        if not here.any():
            here = grey <= high - (high - low) * i / n
        fill = '#%02x%02x%02x' % tuple(np.rint(colours[here].mean(0)).astype(int))
        for j in range(FADE if ways else 1):
            part = g if not ways else (ways[j - 1].intersection(g) if j else g).difference(ways[j])
            body += piece(part, 1 - j / FADE, HUNDREDTHS, fill)
    doc.put(el, el.get('id'), body, HUNDREDTHS)
    el.set(FOR, PICTURE)


def roads(doc):
    """A road has a blur filter of its own: its soft edge as bands."""
    for el in [e for e in doc.ids['terrain.gen.roads'].iter() if e.tag in DRAWN and e.get('filter') and e.get('display') != 'none']:
        blur = float(doc.ids[el.get('filter')[5:-1]][0].get('stdDeviation'))
        area, colour = doc.shape(el)
        inward = np.linspace(-2, 2, ROAD + 1) * blur              # from outside the edge to inside it
        areas = [shapely.make_valid(area.buffer(-(a + b) / 2)) for a, b in zip(inward, inward[1:])]
        opacity, body = doc.opacity(el), ''
        for n, g in side_by_side(areas, None, 0.08):
            share = 0.5 * (1 + erf(inward[n + 1] / blur / math.sqrt(2))) if n < ROAD - 1 else 1
            body += piece(g, opacity * share)
        doc.put(el, el.get('id') or 'road', body, more=f' fill="{colour}"')
        el.set(FOR, PICTURE)


def without(root):
    """Takes the vector versions out of a map, in place, for a tool that looks at its shapes."""
    for g in root.findall(f'.//{SVG}g[@{FOR}="{ADDON}"]'):
        g.getparent().remove(g)
    return root
