"""The floor's shade on the ways past the exits, and what lies under the dark lines (SPEC 39, style guide E-02,
W-04).

`carry_on`: the tones, the darker edge and the soft shadows end with the floor, so the seam to the way past an exit showed as
a straight edge. The way gets the colours the floor has at the seam, as a small picture: each goes on along the way, at
the same share of its width, so the shade follows its bends, and fades out with it.
`thin_under`: thinner, lighter lines go under the walls."""
import base64
import copy
import io
import itertools
import subprocess

import numpy as np
import shapely
from lxml import etree
from PIL import Image
from scipy import ndimage
from scipy.spatial import cKDTree
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import substring

from . import draw as D
from . import svgread as SR

SVG = '{http://www.w3.org/2000/svg}'
GRID = 2048               # px: the pictures of the ways, a px of the finished map each: narrow ones show beads on less
STRIP = 4                 # px of GRID: how wide the strip of floor along the seam is whose colours are carried on
OVERLAP = 0.4             # map units: how far the picture goes on over the floor, so that no hairline shows
LIGHT = {'rm-m-detail', 'rm-m-decoration', 'rm-m-trail', 'rm-m-water_edge', 'rm-m-room_below', 'rm-m-stair', 'rm-m-slope'}
DARK = {'rm-m-wall', 'rm-m-wall_built', 'rm-m-building', 'rm-m-room', 'rm-m-step'}     # what they go under, at full strength
INKS = {'rm-f-ink', 'rm-f-ink_deco', 'rm-f-label'}                  # fills that are lines or arrow heads
NEAR = 0.6                # map units: a line this close to a dark one meets it
HIDDEN = 0.1              # the share of a dark line, where it meets the edge of a fill, from which on it runs under it
UNDER = 0.05              # map units: how far a cut line goes on under the dark one, so that no hairline shows
SMOOTH = 1.5              # sixty-fourths of the width, along the seam


def cls_of(el):
    return (el.get('class') or '').split()


def open_ways(ways, sides):
    """(the ways past the exits, one shape, but for covered ways on paper; the sides of those on natural ground)."""
    has = lambda n, c: any(c in cls_of(el) for el in ways[n][1])
    return (shapely.union_all([w for n, (w, _) in enumerate(ways) if not has(n, 'rm-f-paper')]),
            [ln for ln, n in sides if has(n, 'rm-f-floor_field')])


def floor_picture(root, edge):
    """The map with nothing but paper, water, floor and shades, (GRID, GRID, 3). `edge`: with the darker edge of natural
    ground everywhere at its full strength, or without it."""
    alone = etree.Element(f'{SVG}svg', viewBox='0 0 512 512', nsmap=root.nsmap)
    parts = [e for e in root.iterfind(f'{SVG}defs')]
    parts += [g for i in ('paper', 'water', 'terrain', 'shading') for g in root.iterfind(f'{SVG}g') if g.get('id') == i]
    for e in parts:
        alone.append(copy.deepcopy(e))
    for g in [g for g in alone.iter(f'{SVG}g') if g.get('id') == 'terrain.gen.context']:
        g.getparent().remove(g)
    for e in [e for e in alone.iter(f'{SVG}rect') if e.get('id') == 'ground.edge']:
        e.attrib.pop('mask', None)
        if not edge:
            e.getparent().remove(e)
    for e in alone.iter(f'{SVG}path', f'{SVG}rect'):
        e.set('shape-rendering', 'crispEdges')     # so that the last pixel of the floor has its whole colour
    png = subprocess.run(['rsvg-convert', '-w', str(GRID), '-h', str(GRID)], input=etree.tostring(alone), stdout=subprocess.PIPE, check=True)
    return np.asarray(Image.open(io.BytesIO(png.stdout)).convert('RGB')).astype(float)


def two_sides(way, ground):
    """The outline of a way beside the seam as its two sides, without its far edge, taken to lie halfway round and to be as wide as the seam:
    as part of them it bent the shade away from the wall (242/102). None for a way that has not one seam."""
    rest = way.boundary.difference(ground)
    rest = shapely.line_merge(rest) if rest.geom_type == 'MultiLineString' else rest
    if rest.geom_type != 'LineString' or rest.is_closed or rest.length < 1:
        return None
    side = (rest.length - Point(rest.coords[0]).distance(Point(rest.coords[-1]))) / 2
    if side < rest.length / 8:                     # hardly any sides: a wide, short one
        side = rest.length / 2
    return substring(rest, 0, side), substring(rest, rest.length - side, rest.length)


def colours(way, floor, near, pictures, strength, walls=None):
    """(window, colours (h, w, 3), the pixels that have one) of a way: the floor's at the seam, carried on, but not that of
    the floor past one of the drawn `walls`: a hall 26 yalm below the stairs lent the way at their cut its tone (242/0).
    `pictures`: without and with the darker edge; `strength` of that edge, (GRID, GRID), which runs on over the way itself."""
    k = GRID / 512
    x0, y0, x1, y1 = way.buffer(2).bounds
    c0, r0, c1, r1 = (int(np.clip(v * k, 0, GRID)) for v in (x0, y0, x1 + 1, y1 + 1))
    xx, yy = np.meshgrid((np.arange(c0, c1) + 0.5) / k, (np.arange(r0, r1) + 0.5) / k)
    pts = shapely.points(xx, yy)
    band = floor.difference(way).intersection(way.buffer(near + STRIP / k))
    if band.is_empty:
        return None
    from_ = shapely.contains(band, pts)
    if not from_.any():
        return None
    if walls is not None and not walls.is_empty:
        r, c = np.nonzero(from_)
        core = way.buffer(-2 * NEAR)                   # its edge may lie a little past the wall
        free = ~shapely.intersects(walls, shapely.shortest_line(way if core.is_empty else core, pts[r, c]))
        if free.any():
            from_[r[~free], c[~free]] = False
            seen = shapely.multipoints(pts[from_])
            band = shapely.union_all([p for p in shapely.get_parts(band.difference(walls)) if p.intersects(seen)])
    to = shapely.dwithin(way, pts, 1.5 / k)
    sides = two_sides(way, band.buffer(near))
    share = None
    if sides:
        a, b = (shapely.distance(s, pts) for s in sides)
        share = a / np.maximum(a + b, 1e-6)
    values = [spread(p[r0:r1, c0:c1][from_], from_, to, xx, yy, share) for p in pictures]
    part = strength[r0:r1, c0:c1][to][:, None]
    out = np.zeros((*xx.shape, 3))
    out[to] = values[0] * (1 - part) + values[-1] * part
    return (r0, c0), out, to


def spread(source, from_, to, xx, yy, share):
    """The colours `source` of the pixels from_ for the pixels `to`: at the same share of the way's width, or, without one,
    of the nearest."""
    if share is None:
        near = np.stack([xx[from_], yy[from_]], 1)
        want = np.stack([xx[to], yy[to]], 1)
        d, i = cKDTree(near).query(want, k=min(6, len(near)))
        d, i = np.atleast_2d(d.T).T, np.atleast_2d(i.T).T
        w = 1 / (d + 0.5)
        return (source[i] * w[..., None]).sum(1) / w.sum(1)[:, None]
    order = np.argsort(share[from_])
    s, source = share[from_][order], source[order]
    bins = np.linspace(0, 1, 65)
    which = np.clip(np.digitize(s, bins) - 1, 0, 63)
    n = np.bincount(which, minlength=64)
    mean = np.stack([np.bincount(which, source[:, j], 64) for j in range(3)], 1) / np.maximum(n, 1)[:, None]
    mid, full = (bins[:-1] + bins[1:]) / 2, n > 0
    return np.stack([np.interp(share[to], mid[full], ndimage.gaussian_filter1d(mean[full, j], SMOOTH, mode='nearest'))
                     for j in range(3)], 1)


def strength_of(edge):
    """The darker edge's strength, 0 to 1, on GRID, from relief.py's window and PNG, which are on the same."""
    whole = np.zeros((GRID, GRID))
    whole[edge[0]] = np.asarray(Image.open(io.BytesIO(base64.b64decode(edge[1].split(',', 1)[1]))).convert('L')) / 255
    return whole


def carry_on(root, ways, floor, near, edge=None, walls=()):
    """Lays the floor's shade at each seam over the way past it, in `steps.gen.ways`: over the floor's own shades, which are
    in it already. Under them they darkened the strip of floor it overlaps once more, a band across the way. `edge`: the strength of the darker
    edge as relief.py worked it out, (window, PNG, ...), or None; `walls`: the lines of the drawn walls. {id of each picture: its colours, (h, w, 3)}."""
    ways = [w for w, els in ways if not any('rm-f-paper' in cls_of(el) for el in els)]
    context, steps = (next((g for g in root.iter(f'{SVG}g') if g.get('id') == i), None) for i in ('terrain.gen.context', 'steps.gen'))
    if not ways or context is None or steps is None:
        return {}
    dest = etree.Element(f'{SVG}g', id='steps.gen.ways')
    if context.get('mask'):                        # it fades out with the way
        dest.set('mask', context.get('mask'))
    steps.insert(0, dest)
    k, n, laid = GRID / 512, 0, {}
    strength = strength_of(edge) if edge else np.zeros((GRID, GRID))
    pictures = [floor_picture(root, e) for e in ([False, True] if edge else [False])]
    defs = root.find(f'{SVG}defs')
    walls = shapely.union_all(list(walls)).buffer(NEAR)            # a way is drawn up to its wall, or a little short of it
    shapely.prepare(walls)
    for way in ways:
        got = colours(way, floor, near, pictures, strength, walls)
        if got is None:
            continue
        (r0, c0), rgb, on = got
        inside = ~on
        idx = ndimage.distance_transform_edt(inside, return_distances=False, return_indices=True)
        rgb = rgb[tuple(idx)]                      # past its rim too, for the smoothing of the picture
        buf = io.BytesIO()
        Image.fromarray(np.rint(rgb).astype(np.uint8), 'RGB').save(buf, 'PNG', optimize=True)
        clip = way.difference(floor).union(way.buffer(OVERLAP).intersection(floor)).buffer(0)
        c = etree.SubElement(defs, f'{SVG}clipPath', id=f'rm-clip-way-{n}')
        etree.SubElement(c, f'{SVG}path', d=D.poly_d(clip)).set('clip-rule', 'evenodd')
        etree.SubElement(dest, f'{SVG}image', {'id': f'context.shade.{n}', 'x': f'{c0 / k:g}', 'y': f'{r0 / k:g}', 'width': f'{rgb.shape[1] / k:g}',
                                              'height': f'{rgb.shape[0] / k:g}', 'preserveAspectRatio': 'none', 'clip-path': f'url(#rm-clip-way-{n})',
                                              'href': 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()})
        laid[f'context.shade.{n}'] = rgb
        n += 1
    return laid


def shape_of(el):
    """The area of a filled shape, the lines of another."""
    return SR.area_of(SR.element_rings(el), True)


def lines_in(el):
    return shapely.union_all([ln for ln in SR.lines_of(SR.element_rings(el)) if ln.length > 0] or [LineString()])


def faded(el, top):
    """Whether the element or a group round it, up to `top`, is drawn at less than its full strength."""
    for e in (el, *el.iterancestors()):
        if e is top:
            return False
        if float(e.get('opacity', 1)) < 1 or 'stroke-opacity' in (e.get('style') or ''):
            return True
    return False


def whole(moved):
    """`moved`, [(element, its layer)], with the groups all of whose parts go: they go as they are, once each."""
    going, out = {id(el) for el, _ in moved}, []
    for el, top in moved:
        up = [a for a in el.iterancestors()]
        up = up[:max(up.index(top) - 1, 0)]        # not the layer's own groups
        for a in up:
            if any(id(e) not in going for e in a.iter() if isinstance(e.tag, str) and etree.QName(e).localname in (*SR.SHAPES, 'use', 'text', 'image')):
                break
            el = a
        if all(el is not e for e, _ in out):
            out.append((el, top))
    return out


def lift(el, top):
    """Takes `el` out of its place, with copies of the groups round it, below the layer's own, so that it looks as before."""
    out, up = el, []
    for a in el.iterancestors():
        if a.getparent() is top or a is top:
            break
        up.append(a)
    tail, parent = el.tail, el.getparent()
    parent.remove(el)
    el.tail = tail
    for a in up:
        marks = {k: v for k, v in a.attrib.items() if k != 'id'}
        if marks:
            box = etree.Element(a.tag, marks)
            box.append(out)
            out = box
    return out


def ink_of(el, tokens):
    """The area a dark line covers: its stroke, or the shape itself where it is drawn as one."""
    if 'rm-f-ink' in cls_of(el):
        return shape_of(el)
    t = tokens['strokes'][next(c[5:] for c in cls_of(el) if c in DARK)]
    cap = {'butt': 'flat'}.get(t['cap'], t['cap'])
    return lines_in(el).buffer(t['width_px'] / 2 / tokens['units']['px_per_map_unit'], cap_style=cap, join_style='mitre' if t['join'] == 'miter' else 'round')


def thin_under(root, tokens, hidden=()):
    """Puts every line thinner or lighter than a wall under the dark lines (style guide W-04): the fine and dashed ones and
    what is faded, from the walls, the buildings and the decorations into `walls.gen.thin`, the first group of the walls.
    Where a line lies on a fill drawn before it, it stays there and is cut where it meets a dark line that shows. The solid
    edge of a fill stays whole where the fill hides a wall. Lines in a colour of their own (rm-c-), leaders and arrows stay. How many it moved or cut."""
    layer = {g.get('id'): g for i in ('walls', 'buildings', 'decorations') for g in root.iterfind(f'{SVG}g[@id="{i}"]/{SVG}g')}
    groups = [layer[i] for i in ('walls.gen', 'buildings.gen', 'decorations.gen') if i in layer]
    if not groups or groups[0].get('id') != 'walls.gen':
        return 0
    walls, defs = groups[0], root.find(f'{SVG}defs')
    shapes = [(el, top) for top in groups for el in top.iter() if isinstance(el.tag, str)
              and etree.QName(el).localname in SR.SHAPES and not any(a.get('id') in hidden for a in (el, *el.iterancestors()))]
    below, dark, moved, n = [], [], [], 0          # the fills and the dark lines so far; what goes under

    def cut(el, room, name):
        """`el` shows only inside `room`."""
        c = etree.SubElement(defs, f'{SVG}clipPath', id=f'rm-clip-{name}-{n}')
        etree.SubElement(c, f'{SVG}path', d=D.poly_d(room)).set('clip-rule', 'evenodd')
        el.set('clip-path', f'url(#{c.get("id")})')

    def showing(line, edge=False):
        """The ink of the dark lines the line meets, where no fill hides it. `edge`: the line is the solid edge of a fill,
        which goes on over a wall that runs in under the fill."""
        out, reach = [], line.buffer(NEAR)
        for at, ink in dark:
            for near in shapely.get_parts(ink.intersection(reach)) if ink.intersects(reach) else ():
                seen = near.difference(shapely.union_all([g for g in below[at:] if g.intersects(reach)]))
                if not edge or seen.area > (1 - HIDDEN) * near.area:
                    out.append(seen)
        return shapely.union_all(out).buffer(-UNDER)

    for el, top in shapes:
        cls = cls_of(el)
        fills = {c for c in cls if c.startswith('rm-f-')} - INKS
        lines = {c for c in cls if c.startswith('rm-m-')}
        if any(a.get('transform') for a in (el, *el.iterancestors())):
            continue
        weak = faded(el, top)
        if fills:
            below.append(shape_of(el))
        if (lines & DARK or cls == ['rm-f-ink']) and not weak:
            dark.append((len(below), ink_of(el, tokens)))
            continue
        if not (lines & LIGHT or lines & DARK or cls == ['rm-f-ink']) or any(c.startswith('rm-c-') for c in cls):
            continue
        line = lines_in(el)
        on = [g for g in below if g.intersects(line)]
        if not on:
            moved.append((el, top))
            n += 1
            continue
        over, room = shapely.union_all(on), shapely.box(*line.buffer(4).bounds)
        edge = bool(fills) or line.intersection(over.boundary.buffer(NEAR)).length > line.length / 2
        if edge or line.difference(over).length < NEAR:          # the edge of a fill, or wholly on fills: it stays
            ink = showing(line, edge and 'rm-m-trail' not in lines)
            if not ink.is_empty and not el.get('clip-path'):
                cut(el, room.difference(ink), 'on')
                n += 1
            continue
        stays = copy.deepcopy(el)                  # partly: that part stays, the other goes under
        stays.attrib.pop('id', None)
        el.addnext(stays)
        stays.tail = None
        cut(stays, over.intersection(room).difference(showing(line)), 'on')
        cut(el, room.difference(over.buffer(-UNDER)), 'under')
        moved.append((el, top))
        n += 1
    moved = whole(moved)
    for g in walls.iterchildren(f'{SVG}g'):
        if g.get('id') == 'walls.gen.hidden':
            walls.insert(0, g)                     # covered walls, lighter and dashed
            break
    if moved:
        thin = etree.Element(f'{SVG}g', id='walls.gen.thin')
        walls.insert(0, thin)
        for el, top in moved:
            own = next((a.get('id') for a in el.iterancestors() if a.getparent() is top), top.get('id'))
            box = next((g for g in thin if g.get('id') == f'thin.{own}'), None)      # by who drew it (ximap_repo.maker_of)
            (etree.SubElement(thin, f'{SVG}g', id=f'thin.{own}') if box is None else box).append(lift(el, top))
        for box in thin:
            one_tone(box, f"{tokens['unreached']['opacity']:g}")
    return n


def one_tone(box, share):
    """The lines of what nobody can reach (compose.fade_unreached), each at the opacity `share`, as one group at that opacity:
    where two of them met, their ends added up to a dark knot (257, 30/2)."""
    parts = lambda el: [e for e in el.iter() if isinstance(e.tag, str) and etree.QName(e).localname in (*SR.SHAPES, 'use')]
    # each shape has it itself, or a group round it, a dashed line's (compose.fit_dashes)
    faded = lambda el: [[a for a in (e, *itertools.takewhile(lambda a: a is not box, e.iterancestors())) if a.get('opacity')] for e in parts(el)]
    pale = [el for el in box if parts(el) and all([a.get('opacity') for a in up] == [share] for up in faded(el))]
    if len(pale) < 2:
        return
    group = etree.Element(f'{SVG}g', opacity=share)
    pale[0].addprevious(group)
    for el in pale:
        for a in {up[0] for up in faded(el)}:
            a.attrib.pop('opacity')
        group.append(el)
