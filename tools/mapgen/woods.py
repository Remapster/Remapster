"""Woods and standing symbols (SPEC 39, style guide L-07).

The decorator draws the outline of a wood, a closed `rm-s-wood` shape with `data-tree="canopy"`, and compose fills it:
small trees of that kind, close together, overlapping, in no rows, clear of all that is drawn. Toward the open edge of
a wood they are lighter and stand looser. A tree, a palm or a mountain that stands lower on the map lies in front, the
decorator's single ones too (`stand`)."""
import copy
import io
import itertools
import math
import re
import subprocess

import numpy as np
from lxml import etree
from PIL import Image
from scipy import ndimage, signal

from . import draw as D
from . import svgread as SR

NS = {'svg': 'http://www.w3.org/2000/svg'}
SVG = '{%s}' % NS['svg']
GRID = 1024               # px: the picture of what trees keep clear of
UNDER = {'rm-f-vegetation', 'rm-f-canopy', 'rm-f-sand', 'rm-f-snow', 'rm-f-mountain_wash', 'rm-f-lava'}    # washes a wood may stand on
MIDDLE = 0.42             # how far down a stencil the middle of a tree's crown is, as a share of its height


def symbol_of(u):
    href = u.get('href') or u.get(SR.XLINK) or ''
    return href[4:] if href.startswith('#rm-') else None


def is_wood(el):
    return 'rm-m-wood' in (el.get('class') or '').split()


def take(decor):
    """Takes the outlines of the woods out of the decor, [(area, kind of tree, id)]."""
    out = []
    for els in decor.values():
        for el in [e for e in els if is_wood(e)]:
            els.remove(el)
            area = SR.area_of([r for r in SR.element_rings(el) if r[1]], True)
            if not area.is_empty:
                out.append((area, el.get('data-tree') or 'tree', el.get('id') or 'wood'))
    return out


def picture(root, parts, size, box='0 0 512 512'):
    """How much ink of `parts` lies on each pixel, 0 to 255, with no mask or clip."""
    alone = etree.Element(f'{SVG}svg', viewBox=box, nsmap=root.nsmap)
    for e in (*root.iter(f'{SVG}style'), *root.iter(f'{SVG}symbol'), *parts):
        e = copy.deepcopy(e)
        for sub in e.iter():
            if isinstance(sub.tag, str):
                for a in ('mask', 'clip-path', 'opacity'):
                    sub.attrib.pop(a, None)
        alone.append(e)
    png = subprocess.run(['rsvg-convert', '-w', str(size), '-h', str(size)], input=etree.tostring(alone), stdout=subprocess.PIPE, check=True)
    return np.asarray(Image.open(io.BytesIO(png.stdout)).convert('RGBA'))[..., 3]


def in_the_way(root, tokens):
    """What trees keep clear of, as a mask: floor, ways, water, lines, stairs, buildings, labels, their leaders and arrows,
    `clear_px` round each. Not tones over the whole map, not washes, and not other trees and mountains: they overlap."""
    stand = set(tokens['woods']['standing']) - set(tokens['woods']['clear_of'])
    parts = []
    for gid in ('terrain.gen', 'water.gen', 'walls.gen', 'steps.gen', 'buildings.gen', 'decorations.gen', 'labels.gen'):
        for g in root.xpath('//*[@id=$i]', i=gid):
            g = copy.deepcopy(g)
            for e in [e for e in g.iter() if isinstance(e.tag, str)]:
                fills = {c for c in (e.get('class') or '').split() if c.startswith('rm-f-')}
                lines = [c for c in (e.get('class') or '').split() if c.startswith('rm-m-')]
                if e.get('width') == '512' or symbol_of(e) in stand or gid == 'decorations.gen' and fills and fills <= UNDER and not lines:
                    e.getparent().remove(e)
            parts.append(g)
    px = GRID / 2048
    ink = picture(root, parts, GRID) > 40
    return ndimage.distance_transform_edt(~ink) <= tokens['woods']['clear_px'] * px


def symbol_root(kind, repo):
    """The stencil's <symbol>. The map has it only when a single one stands there too."""
    return etree.fromstring(re.sub(r'^<symbol', '<symbol xmlns="http://www.w3.org/2000/svg" xmlns:rm="urn:remapster"', D.symbol(kind, repo)))


def outline(root, kind, wide, high, repo):
    """The ink of one tree and its mirror image on the grid of `in_the_way`, its foot in the middle of the picture."""
    k = GRID / 512
    half = int(math.ceil(max(wide, high) * k)) + 1
    n, u = 2 * half + 1, (half + 0.5) / k
    use = etree.fromstring(f'<use xmlns="{NS["svg"]}" href="#rm-{kind}" x="{u - wide / 2:.3f}" y="{u - high:.3f}" width="{wide:.3f}" height="{high:.3f}"/>')
    ink = picture(root, [symbol_root(kind, repo), use], n, f'0 0 {n / k} {n / k}') > 60
    return ink | ink[:, ::-1]


def tints(kind, tokens, repo):
    """The tree's symbol in the strengths of `woods.tints`, its colours mixed with the paper, and mirrored: a list of
    (id, svg text), the darkest first."""
    pal, paper = tokens['palette'], tokens['palette']['paper']['value']
    rgb = lambda c: [int(c[i:i + 2], 16) for i in (1, 3, 5)]

    def mixed(name, share):
        p = pal[name]
        share *= p.get('opacity', 1)
        return '#' + ''.join(f'{round(a * share + b * (1 - share)):02x}' for a, b in zip(rgb(p['value']), rgb(paper)))
    root = symbol_root(kind, repo)
    w, h = (float(v) for v in root.get('viewBox').split()[2:])
    out = []
    for n, (fill, line) in enumerate(tokens['woods']['tints']):
        inner = ''
        for e in root:
            if etree.QName(e).localname == 'title':
                continue
            e = copy.deepcopy(e)
            for s in e.iter():
                style = []
                for c in (s.get('class') or '').split():
                    name = c[5:]
                    if c.startswith('rm-f-') and name in pal:
                        style.append(f'fill:{mixed(name, line if name.startswith("ink") else fill)}')
                        style.append('fill-opacity:1')
                    if c.startswith(('rm-s-', 'rm-m-')) and name in tokens['strokes']:
                        style.append(f'stroke:{mixed(tokens["strokes"][name]["colour"], line)}')
                if style:
                    s.set('style', ';'.join(style))
            e.tail = None
            inner += re.sub(r' xmlns(:\w+)?="[^"]*"', '', etree.tostring(e).decode())
        for m, turn in (('', ''), ('m', f' transform="translate({w:g} 0) scale(-1 1)"')):
            out.append((f'rm-wood-{kind}-{n}{m}', f'<symbol id="rm-wood-{kind}-{n}{m}" viewBox="0 0 {w:g} {h:g}" style="overflow:visible"><g{turn}>{inner}</g></symbol>'))
    return out


def fill(root, woods, tokens, seed, repo):
    """The trees of the woods, [(y of the foot, svg text)], and the symbols they need. The places are tried in a random
    order, always the same for a map; one is taken when no tree stands too close and the whole tree is clear."""
    t, k = tokens['woods'], GRID / 512
    blocked = in_the_way(root, tokens)
    rng = np.random.default_rng(seed)
    from .compose import poly_mask
    inside = {}
    for area, kind, _ in woods:
        inside[kind] = inside.get(kind, False) | poly_mask(area, GRID)
    land = np.logical_or.reduce([*inside.values(), blocked])
    depth = ndimage.distance_transform_edt(land) / k             # to the open side: a wall or the next wood is no edge
    wood, n_ = ndimage.label(np.logical_or.reduce([*inside.values()]))          # a small wood has a narrow edge, not only edge
    most = np.concatenate([[1], ndimage.maximum(depth, wood, np.arange(1, n_ + 1))])
    edge = np.clip(most / 2, 1, t['edge_px'] / 4)[wood]
    out, defs, taken = [], [], {}
    cell = 4.0
    # Each kind of tree in turn; one with `variants` in the order of its list, the largest first, so that the small ones fill the gaps
    for name, mask in ((n, mask) for kind, mask in sorted(inside.items()) for n in t['variants'].get(kind, [kind])):
        kind = next((k for k, names in t['variants'].items() if name in names), name)
        size = tokens['stencils'][name]
        big = t['size'].get(kind, 0.6)
        wide, high = (v / 4 * big for v in size['size_px'])
        foot, top = size['anchor_px'][1] / size['size_px'][1], (1 + t['vary'])
        shape = outline(root, name, wide * top, high * top, repo)
        free = signal.fftconvolve(blocked.astype(np.float32), shape[::-1, ::-1].astype(np.float32), 'same') < 0.5
        down = round(high * (foot - MIDDLE) * k)                       # from the middle of the crown, which lies in the wood, to the foot
        free = np.vstack([free[down:], np.zeros((down, GRID), bool)])
        r, c = np.nonzero(mask & free)
        if not len(r):
            continue
        defs += [s for _, s in tints(name, tokens, repo)]
        at = np.column_stack([c, r]) / k + rng.random((len(r), 2)) / k
        order = rng.permutation(len(at))
        dx, dy = (v * wide for v in t['spacing_of'].get(kind, t['spacing']))
        widest = max([dx, *(q[3] for near in taken.values() for q in near)]) if kind in t['variants'] else dx
        for i in order:
            x, y = at[i]
            d = depth[r[i], c[i]]
            open_ = max(0.0, 1 - d / edge[r[i], c[i]])              # 1 at the open edge, 0 inside
            loose = 1 + t['loose'] * open_
            gx, gy, reach = int(x // cell), int(y // cell), int(math.ceil(widest * (1 + t['loose']) / cell)) + 1
            if any(((x - a) / (w := (dx + e) / 2 if of == kind else dx)) ** 2 + ((y - b) / (w * dy / dx)) ** 2 < max(loose, l) ** 2 for u in range(gx - reach, gx + reach + 1)
                   for v in range(gy - reach, gy + reach + 1) for a, b, l, e, of in taken.get((u, v), ())):
                continue
            taken.setdefault((gx, gy), []).append((x, y, loose, dx, kind))
            n = len(t['tints'])
            if open_ > 0:
                tint = min(n - 1, 1 + int(open_ * (n - 2) + rng.random()))
            else:
                tint = 0 if rng.random() < t['dark'] else 1
            s = 1 + t['vary'] * rng.uniform(-1, 1)
            w, h = wide * s, high * s
            symbol = f'rm-wood-{name}-{tint}{"m" if rng.random() < 0.5 else ""}'
            u = etree.Element(f'{SVG}use', {'href': f'#{symbol}', SR.XLINK: f'#{symbol}', 'x': f'{x - w / 2:.2f}', 'y': f'{y + down / k - h * foot:.2f}', 'width': f'{w:.2f}', 'height': f'{h:.2f}'})
            out.append((y + down / k, u))
    return out, defs


def foot_of(u, tokens):
    """The y of the foot of a symbol, its anchor, as it is drawn."""
    s = tokens['stencils'][symbol_of(u)]
    (w, h), (ax, ay) = s['size_px'], s['anchor_px']
    return SR.use_point(u, (float(u.get('width') or w / 4) * ax / w, float(u.get('height') or h / 4) * ay / h)).y


def stand(root, trees, tokens, hidden=()):
    """All standing symbols (`woods.standing`) of the landmarks and decorations and the woods' trees into one group, over
    the other decorations, from the top of the map down: what stands lower lies in front. Symbols in a hidden group stay
    there. How many."""
    names, rows = set(tokens['woods']['standing']), []
    for g in root.xpath('//*[@id="buildings.gen" or @id="decorations.gen"]'):
        for u in list(g.iter(f'{SVG}use')):
            up = itertools.takewhile(lambda a: a is not g, u.iterancestors())
            if symbol_of(u) in names and not any(a.get('id') in hidden or a.get('transform') or a.get('opacity') for a in up):
                rows.append((foot_of(u, tokens), u))
    for _, u in rows:
        u.getparent().remove(u)
    rows = sorted(rows + trees, key=lambda r: r[0])
    if rows:
        group = etree.SubElement(root.xpath('//*[@id="decorations.gen"]')[0], f'{SVG}g', id='decorations.gen.stencils.standing')
        group.extend(u for _, u in rows)
    return len(rows)
