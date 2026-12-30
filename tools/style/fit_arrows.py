"""Make the red arrows of maps small enough for their ways: free room between the arrow and the walls on both sides
(style guide E-09; Spalose, 2026-12-28).

    ./mgpy tools/style/fit_arrows.py 12/0 65/2        says what it would do
    ./mgpy tools/style/fit_arrows.py 12/0 --go        does it, in decor.svg; compose the maps after that
    ./mgpy tools/style/fit_arrows.py --all            every finished map with a red arrow

An arrow must cross its edge: the line that its axis meets nearest to its anchor. One without such a line is only named.
One whose anchor lies off the line goes back onto it, along its own direction. An arrow that has room is then left
alone, and none grows. One without gets the largest size that has ROOM px on all sides, moved sideways by at most SIDE
px and forward by at most a part of its tail, so that it still crosses the edge; at LEAST it stops and says so. It
measures the arrow as `red_arrow` in the tokens makes it now, against the lines on the drawing layer walls: not against the floor
of a way out of the map, whose walls compose adds. A mirrored arrow that has to change becomes a turned one.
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
from shapely.geometry import LineString, Polygon

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0] = [REPO, os.path.dirname(os.path.abspath(__file__))]
import arrows  # noqa: E402
from tools.mapgen import svgread as SR  # noqa: E402

ROOM, LINE = 2.0, 1.5             # px free all round, beside half a wall line
SIDE, LEAST, FULL = 6, 0.3, 112
ANCHOR = {'rm-one-way': (44, 21), 'rm-two-way': (56, 20)}
USE = re.compile(r'<use\b[^>]*?href="#(rm-one-way|rm-two-way)"[^>]*>')


def shapes():
    """{stencil: [polygon]} of the arrows with their anchor at (0, 0)."""
    with open(os.path.join(REPO, 'assets/style/tokens.json'), encoding='utf-8') as f:
        values = json.load(f)['red_arrow']
    out = {}
    for name, draw in arrows.SHAPES.items():
        ax, ay = ANCHOR[f'rm-{name}']
        parts = [Polygon([(float(x) - ax, float(y) - ay) for x, y in re.findall(r'(-?[\d.]+) (-?[\d.]+)', d)]) for d in draw(values[arrows.TAILS[name]])]
        out[f'rm-{name}'] = unary_union([p.buffer(0) for p in parts])
    return out


def attr(use, name):
    m = re.search(rf'\s{name}="([^"]+)"', use)
    return m and m[1]


def walls_of(path):
    """[(is it a ledge by its id, line)] of the drawing layer walls."""
    out = []
    for e in etree.parse(path).getroot().iter():
        if isinstance(e.tag, str) and e.get('data-layer') == 'walls':
            ledge = 'ledge' in (e.get('id') or '')
            out += [(ledge, LineString(r)) for r, _ in SR.element_rings(e) if len(r) > 1]
    return out


def placed(use):
    """(anchor x, y, direction in degrees, size, mirrored) of an arrow as its transform leaves it."""
    ax, ay = ANCHOR[USE.match(use)[1]]
    k = float(attr(use, 'width')) / FULL
    x, y = float(attr(use, 'x')) + ax * k, float(attr(use, 'y')) + ay * k
    pts = [(x, y), (x + 1, y), (x, y + 1)]
    for name, args in reversed(re.findall(r'(\w+)\(([^)]*)\)', attr(use, 'transform') or '')):
        v = [float(t) for t in re.split(r'[ ,]+', args.strip())]
        if name == 'rotate':
            c, r = v[1:] or [0, 0], math.radians(v[0])
            pts = [(c[0] + (px - c[0]) * math.cos(r) - (py - c[1]) * math.sin(r),
                    c[1] + (px - c[0]) * math.sin(r) + (py - c[1]) * math.cos(r)) for px, py in pts]
        elif name == 'translate':
            pts = [(px + v[0], py + (v[1] if len(v) > 1 else 0)) for px, py in pts]
        elif name == 'scale':
            pts = [(px * v[0], py * v[-1]) for px, py in pts]
        else:
            raise ValueError(f'{name} in the transform of a red arrow')
    (x, y), (ux, uy), (vx, vy) = pts[0], *((px - pts[0][0], py - pts[0][1]) for px, py in pts[1:])
    return x, y, math.degrees(math.atan2(uy, ux)), k, ux * vy - uy * vx < 0


def across(p, q, a, least=20):
    """Whether the piece p-q of a line runs across the direction a, not along it: at least so many degrees off."""
    turn = abs((math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])) - a + 90) % 180 - 90)
    return turn > least


def edge_of(walls, x, y, a, k):
    """(how far along its direction the arrow meets its edge, index of that line, of the piece), or None. It looks as far
    as the first arrow of this size reached, before its tail was shorter."""
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    axis = LineString([(x - 44 * k * c, y - 44 * k * s), (x + 34 * k * c, y + 34 * k * s)])
    found = []
    for i, (ledge, w) in enumerate(walls):
        if not w.intersects(axis):
            continue
        pts = list(w.coords)
        for j, (p, q) in enumerate(zip(pts, pts[1:])):
            hit = LineString([p, q]).intersection(axis) if p != q and across(p, q, a) else None
            if hit is not None and hit.geom_type == 'Point':
                along = (hit.x - x) * c + (hit.y - y) * s
                found.append((abs(along) - (6 if ledge else 0), along, i, j))
    return min(found)[1:] if found else None


def without_edge(walls, i, j, a):
    """Every line but the edge i. Of a wall that is the edge only here, the run of pieces across the way goes."""
    ledge, w = walls[i]
    rest = [v for n, (_, v) in enumerate(walls) if n != i]
    if not ledge:
        pts = list(w.coords)
        lo, hi = j, j + 1
        while lo > 0 and across(pts[lo - 1], pts[lo], a, 45):
            lo -= 1
        while hi < len(pts) - 1 and across(pts[hi], pts[hi + 1], a, 45):
            hi += 1
        rest += [LineString(r) for r in (pts[:lo + 1], pts[hi:]) if len(r) > 1]
    return unary_union(rest)


def fit(use, walls, arrow):
    """(new text or None, size before, size after, room before, room after, px it moved back to its edge or None)."""
    name = USE.match(use)[1]
    ax, ay = ANCHOR[name]
    x, y, a, k, mirrored = placed(use)
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    edge = edge_of(walls, x, y, a, k)
    if edge is None:                                                  # by hand
        return None, k, k, None, None, None
    beside, off = without_edge(walls, *edge[1:], a), edge[0]

    def room(size, side, ahead, flip=False):
        px, py = x + ahead * c - side * s, y + ahead * s + side * c
        shape = affinity.scale(arrow[name], size, -size if flip else size, origin=(0, 0))
        return affinity.translate(affinity.rotate(shape, a, origin=(0, 0)), px, py).distance(beside) - LINE, px, py

    lead = (lambda size: (0,)) if name == 'rm-two-way' else (lambda size: (0, 4 * size, 8 * size, 12 * size))
    now = room(k, 0, 0, mirrored)[0]
    crosses = abs(off) <= 3 if name == 'rm-two-way' else -14 * k <= off <= 5 * k
    if now >= ROOM - 0.05 and crosses:
        return None, k, k, now, now, off
    start = off
    sides = sorted((t / 2 for t in range(-2 * SIDE, 2 * SIDE + 1)), key=abs)
    size, best = k, None
    while best is None or size >= LEAST - 1e-9:
        got = max(((*room(size, t, start + f), -f, -abs(t)) for t in sides for f in lead(size)),
                  key=lambda g: (round(min(g[0], ROOM + 1), 2), g[3], g[4]))
        if best is None or got[0] > best[0] + 0.05:
            best = (*got[:3], size)
        if got[0] >= ROOM - 0.05:
            break
        size -= 0.05
    after, px, py, size = best
    if crosses and size == k and after < now + 0.05:
        return None, k, k, now, now, off
    new = {'x': px - ax * size, 'y': py - ay * size, 'width': FULL * size, 'height': 40 * size}
    for key, v in new.items():
        use = re.sub(rf'(\s{key}=")[^"]+', lambda m: f'{m[1]}{round(v, 2):g}', use, count=1)
    use = re.sub(r'\s*transform="[^"]*"', '', use)
    if round(a, 1) % 360:
        use = re.sub(r'\s*(/?>)$', lambda m: f' transform="rotate({round(a, 1):g} {round(px, 2):g} {round(py, 2):g})"{m[1]}', use)
    return use, k, size, now, after, off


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
            new, k, size, now, after, off = fit(found[0], walls, arrow)
            who = f'{m} {attr(found[0], "id")}'
            if off is None:
                print(f'{who}: no edge to cross, look at it by hand')
            elif new or after < ROOM - 0.05:
                print(f'{who}: {k:.2f} to {size:.2f}, room {now:.1f} to {after:.1f} px'
                      + (f', back to its edge by {off:.0f} px' if new and abs(off) > 3 else '')
                      + ('' if after >= ROOM - 0.05 else '  STILL TIGHT'))
            return new or found[0]
        out = USE.sub(swap, text)
        if out != text:
            done += 1
            if args.go:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(out)
    print(f'{done} maps', 'changed' if args.go else 'would change')


if __name__ == '__main__':
    main()
