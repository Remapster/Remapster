"""Make the red arrows of maps small enough for their ways: free room between the arrow and the walls on both sides
(style guide E-09; Spalose, 2026-12-28).

    ./mgpy tools/style/fit_arrows.py 12/0 65/2        says what it would do
    ./mgpy tools/style/fit_arrows.py 12/0 --go        does it, in decor.svg; compose the maps after that
    ./mgpy tools/style/fit_arrows.py --all            every finished map with a red arrow

An arrow that has room is left alone, and none grows. One without gets the largest size that has ROOM px on both
sides, moved sideways by at most SIDE px and never along its way; below LEAST it stops and says so. It measures the
arrow as `red_arrow.tail` makes it now, against the walls and ledges of drawing.svg but the edge that it crosses. An
arrow that is mirrored as well as turned is only named.
"""
import argparse
import glob
import json
import math
import os
import re
import sys

from lxml import etree
from shapely import affinity, unary_union
from shapely.geometry import LineString, Point, Polygon

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0] = [REPO, os.path.dirname(os.path.abspath(__file__))]
import arrows  # noqa: E402
from tools.mapgen import svgread as SR  # noqa: E402

ROOM, LINE = 2.0, 1.5             # px free on each side, beside half a wall line
SIDE, LEAST, FULL = 6, 0.3, 112
ANCHOR = {'rm-one-way': (44, 21), 'rm-two-way': (56, 20)}
USE = re.compile(r'<use\b[^>]*?href="#(rm-one-way|rm-two-way)"[^>]*>')


def shapes():
    """{stencil: [polygon]} of the arrows with their anchor at (0, 0)."""
    with open(os.path.join(REPO, 'assets/style/tokens.json'), encoding='utf-8') as f:
        tail = json.load(f)['red_arrow']['tail']
    out = {}
    for name, draw in arrows.SHAPES.items():
        ax, ay = ANCHOR[f'rm-{name}']
        parts = [Polygon([(float(x) - ax, float(y) - ay) for x, y in re.findall(r'(-?[\d.]+) (-?[\d.]+)', d)]) for d in draw(tail)]
        out[f'rm-{name}'] = unary_union([p.buffer(0) for p in parts])
    return out


def attr(use, name):
    m = re.search(rf'\s{name}="([^"]+)"', use)
    return m and m[1]


def walls_of(path):
    out = []
    for e in etree.parse(path).getroot().iter():
        if isinstance(e.tag, str) and e.get('data-layer') == 'walls':
            out += [LineString(r) for r, _ in SR.element_rings(e) if len(r) > 1]
    return out


def fit(use, walls, arrow):
    """(new text or None, size before, size after, room before, room after)."""
    name = USE.match(use)[1]
    ax, ay = ANCHOR[name]
    k = float(attr(use, 'width')) / FULL
    turn = re.fullmatch(r'rotate\((-?[\d.]+)(?:[ ,]+(-?[\d.]+)[ ,]+(-?[\d.]+))?\)', attr(use, 'transform') or 'rotate(0)')
    if not turn:                                                      # turned over as well: by hand
        return None, k, k, None, None
    a = float(turn[1])
    at = Point(float(attr(use, 'x')) + ax * k, float(attr(use, 'y')) + ay * k)
    if turn[2]:
        at = affinity.rotate(at, a, origin=(float(turn[2]), float(turn[3])))
    edge = at.buffer(30)                                              # the edge it crosses is no wall beside it
    beside = unary_union([w.difference(edge) if w.distance(at) < 3 else w for w in walls])

    def room(size, side):
        p = Point(at.x - side * math.sin(math.radians(a)), at.y + side * math.cos(math.radians(a)))
        shape = affinity.translate(affinity.rotate(affinity.scale(arrow[name], size, size, origin=(0, 0)), a, origin=(0, 0)), p.x, p.y)
        return shape.distance(beside) - LINE, p

    now = room(k, 0)[0]
    if now >= ROOM - 0.05:
        return None, k, k, now, now
    sides = sorted((s / 2 for s in range(-2 * SIDE, 2 * SIDE + 1)), key=abs)
    size, best = k, None
    while size >= LEAST - 1e-9:
        got = max(((*room(size, s), -abs(s)) for s in sides), key=lambda g: (min(g[0], ROOM + 1), g[2]))
        if best is None or got[0] > best[0] + 0.05:
            best = (got[0], got[1], size)
        if got[0] >= ROOM - 0.05:
            break
        size -= 0.05
    after, p, size = best
    new = {'x': p.x - ax * size, 'y': p.y - ay * size, 'width': FULL * size, 'height': 40 * size}
    for key, v in new.items():
        use = re.sub(rf'(\s{key}=")[^"]+', lambda m: f'{m[1]}{round(v, 2):g}', use, count=1)
    if a:
        use = re.sub(r'rotate\([^)]*\)', f'rotate({a:g} {round(p.x, 2):g} {round(p.y, 2):g})', use)
    return use, k, size, now, after


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('maps', nargs='*')
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--go', action='store_true')
    args = ap.parse_args()
    os.chdir(REPO)
    maps = args.maps or ([p[6:-10] for p in sorted(glob.glob('zones/*/*/decor.svg'))] if args.all else ap.error('name maps, or --all'))
    arrow, done = shapes(), 0
    for m in maps:
        path = f'zones/{m}/decor.svg'
        with open(path, encoding='utf-8') as f:
            text = f.read()
        if not USE.search(text):
            continue
        walls = walls_of(f'zones/{m}/drawing.svg')

        def swap(found):
            new, k, size, now, after = fit(found[0], walls, arrow)
            if new is None:
                if now is None:
                    print(f'{m} {attr(found[0], "id")}: mirrored, look at it by hand')
                return found[0]
            print(f'{m} {attr(found[0], "id")}: {k:.2f} to {size:.2f}, room {now:.1f} to {after:.1f} px'
                  + ('' if after >= ROOM - 0.05 else '  STILL TIGHT'))
            return new
        out = USE.sub(swap, text)
        if out != text:
            done += 1
            if args.go:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(out)
    print(f'{done} maps', 'changed' if args.go else 'would change')


if __name__ == '__main__':
    main()
