"""Crystal chains (SPEC 39, style guide L-06): the long, pale, wavy ridges of crystal.

The decorator draws the middle of the ridge as one open line with `data-chain="crystal-chain"`, and compose lays the links
on it, a large and a small one in turn, end to end. Each lies along its own piece of the line and is a little longer or
shorter than its stencil, so that a chain of any length begins and ends with a large link and has no gap."""
import math

from lxml import etree
from shapely.geometry import LineString

from . import svgread as SR

SVG = '{http://www.w3.org/2000/svg}'
LAP = 2.0                 # px that two links lie over each other
STOUT = (0.75, 1.15)      # how much thinner or thicker than its stencil a link gets with its length


def links(long, large, small):
    """How many large links a line of `long` px takes, and how much longer than their stencils they and the small ones between are."""
    whole = lambda n: n * large + (n - 1) * small - 2 * (n - 1) * LAP
    n = min(range(1, max(2, int(long / large) + 2)), key=lambda n: abs(math.log(max(long, 1) / whole(n))))
    return n, long / whole(n)


def laid(points, kind, tokens):
    """The links on a line, points in map units: `use` elements, the large ones last, over the small."""
    line = LineString(points)
    size = [tokens['stencils'][f'{kind}-{i}']['size_px'] for i in (1, 2)]
    n, k = links(line.length * 4, size[0][0], size[1][0])
    out, at = [], 0.0
    for i in range(2 * n - 1):
        wide, high = size[i % 2]
        a, b = (line.interpolate(v / 4) for v in (at, at + wide * k))
        at += (wide - LAP) * k
        w, h = math.hypot(b.x - a.x, b.y - a.y), high / 4 * min(max(k, STOUT[0]), STOUT[1])
        if w:
            x, y, name = (a.x + b.x) / 2, (a.y + b.y) / 2, f'#rm-{kind}-{i % 2 + 1}'
            out.append((i % 2, etree.Element(f'{SVG}use', {
                'href': name, SR.XLINK: name, 'x': f'{x - w / 2:.2f}', 'y': f'{y - h / 2:.2f}', 'width': f'{w:.2f}', 'height': f'{h:.2f}',
                'transform': f'rotate({math.degrees(math.atan2(b.y - a.y, b.x - a.x)):.1f} {x:.2f} {y:.2f})'})))
    return [u for _, u in sorted(out, key=lambda t: -t[0])]


def lay(decor, tokens):
    """Puts the links in place of each line in the decor. How many chains."""
    count = 0
    for els in decor.values():
        for el in [e for top in els for e in top.iter() if e.get('data-chain')]:
            g = etree.Element(f'{SVG}g', {k: v for k, v in el.attrib.items() if k in ('id', 'data-name', 'data-unreached', 'transform', 'data-by-hand')})
            for points, _ in SR.element_rings(el):
                if len(points) > 1:
                    g.extend(laid(points, el.get('data-chain'), tokens))
            count += 1
            if (up := el.getparent()) is not None and el not in els:
                up.replace(el, g)
            else:
                els[els.index(el)] = g
    return count
