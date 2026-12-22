"""`mapgen tone <map>`: the three points of a map's tone by height (SPEC 23): the lowest, the main floor, the highest.

compose colours a floor by its height: plain at the main floor, darker down to the lowest point, lighter up to the
highest; heights beyond an end take its colour. Without an agent's word the points come from the map's heights (`fit`).
The cartographer may set any of them, in yalms:

    mg tone 246                                  the map's heights, the points in use, the minimum
    mg tone 246 --main -8 --highest 22           set these; one not named stays as it was
    mg tone 246 --clear                          back to the map's own points

They are kept as data-tone-lowest, data-tone-main and data-tone-highest on the root of drawing.svg, so they go where the
drawing goes: agent-out, the next round, compose, and away with `mg fresh`. The command edits the cartographer's
agent-in/out/drawing.svg; where there is none it only shows the points of the map's own drawing. The minimum
(`shading.height.min_range` and `min_side` in assets/style/tokens.json) is enforced when the points are used, and never
refuses anything: ends too close together are pushed apart, and a line says what is used instead.
"""
import argparse
import math
import os

from lxml import etree

from . import layout as LY
from .imgio import atomic_write

POINTS = ('lowest', 'main', 'highest')
SAY = {'lowest': 'lowest', 'main': 'main floor', 'highest': 'highest'}


def num(v):
    """A height as text: 12, -6.5."""
    return f'{round(float(v), 2):g}'


def given(root):
    """({point: yalm} the drawing's root sets, [a line per value that is no number: it is left out])."""
    out, bad = {}, []
    for k in POINTS:
        text = root.get(LY.TONE + k)
        if text is None:
            continue
        try:
            v = float(text)
        except ValueError:
            v = math.nan
        if math.isfinite(v):
            out[k] = v
        else:
            bad.append(f'tone: {LY.TONE}{k}="{text}" is not a height in yalms: left out')
    return out, bad


def fit(lo, hi, main, points=None, min_range=0.0, min_side=0.0):
    """The points compose uses: ({'lowest', 'main', 'highest'}, [what was changed of the points asked for]).

    `lo`, `hi`: the map's heights (5th and 95th percentile); `main`: its main floor; `points`: the agent's, any of the
    three. An end the agent does not set lies as far from the main floor as the map's farther end does, and at least half
    of `min_range`: one scale for both sides, no steeper than the minimum. An end the agent sets is kept where it is, but
    for the minimum: each side at least the share `min_side` of `min_range`, both together at least `min_range`. What is
    missing goes to the side the agent left open, else to both, in the proportion the agent gave them."""
    points = points or {}
    main = points.get('main', main)
    span = max(main - lo, hi - main, min_range / 2)
    least = min_range * min_side
    asked = {k: max(sign * (points[k] - main), 0.0) for k, sign in (('lowest', -1), ('highest', 1)) if k in points}
    side = {k: max(asked.get(k, span), least) for k in ('lowest', 'highest')}
    short = min_range - sum(side.values())
    if short > 0:
        if len(asked) == 1:
            side['highest' if 'lowest' in asked else 'lowest'] += short
        else:
            total = sum(asked.values())
            for k, other in (('lowest', 'highest'), ('highest', 'lowest')):
                share = asked[k] / total if total else 0.5
                side[k] = max(side[k], min(min_range * share, min_range - side[other]))
    used = {'lowest': main - side['lowest'], 'main': main, 'highest': main + side['highest']}
    moved = [k for k in asked if abs(used[k] - points[k]) > 0.1]
    if not moved:
        return used, []
    return used, [f'tone: {" and ".join(f"{SAY[k]} {num(points[k])}" for k in moved)} too close: the scale is at least '
                  f'{num(min_range)} yalm from lowest to highest and {num(least)} on each side of the main floor. '
                  f'Used: {line(used)}']


def line(p):
    return ', '.join(f'{SAY[k]} {num(p[k])}' for k in POINTS)


def edit(path, values, clear=False):
    """Set the points in a drawing.svg (all taken out first with `clear`)."""
    root = LY.parse(path)
    for k in POINTS:
        if clear:
            root.attrib.pop(LY.TONE + k, None)
        if values.get(k) is not None:
            root.set(LY.TONE + k, num(values[k]))
    text = etree.tostring(root, encoding='unicode')
    atomic_write(path, text if text.endswith('\n') else text + '\n')


def report(bundle, path, repo='.'):
    """The lines `mg tone` prints for a drawing.svg."""
    from . import compose
    drawing = compose.Drawing(path, repo)
    tokens, frame = compose.load_tokens(repo), bundle.frame()
    h, _ = compose.heights_of(bundle, drawing, compose.walls_index(drawing, frame['s']), frame, tokens)
    sh = tokens['shading']['height']
    mine = [k for k in POINTS if k in drawing.tone[0]]
    n = h.bands - 1
    return [f'the map\'s heights, yalm: {num(h.lo)} to {num(h.hi)} (5th to 95th percentile), all of them '
            f'{num(h.all[0])} to {num(h.all[1])}; the floor with most area {num(h.median)}',
            f'points in use: {line(h.points)}'
            + (f' (set: {", ".join(SAY[k] for k in mine)})' if mine else ' (from the map\'s heights; none is set)'),
            f'one step of tone: {num((h.points["main"] - h.points["lowest"]) / n)} yalm below the main floor, '
            f'{num((h.points["highest"] - h.points["main"]) / n)} above, {n} steps each way',
            f'minimum: {num(sh["min_range"])} yalm from lowest to highest, {num(sh["min_range"] * sh["min_side"])} on '
            'each side of the main floor', *h.notes]


def main(argv=None, repo='.'):
    from . import zonefile
    from .bundle import Bundle
    p = argparse.ArgumentParser(prog='mg tone', description=__doc__.split('\n\n')[0],
                                epilog='Heights in yalms, as the height maps give them. Without a value it only shows '
                                       'the points.')
    p.add_argument('map', help='the map key, <zone> or <zone>/<game map id>')
    p.add_argument('--lowest', type=float, metavar='YALM', help='floor here and below gets the darkest tone')
    p.add_argument('--main', type=float, metavar='YALM', help='floor here keeps the plain colour')
    p.add_argument('--highest', type=float, metavar='YALM', help='floor here and above gets the lightest tone')
    p.add_argument('--clear', action='store_true', help='take out the points set before (new ones may follow)')
    a = p.parse_args(argv)
    b = Bundle(zonefile.told(a.map, repo), repo)
    values = {k: getattr(a, k) for k in POINTS if getattr(a, k) is not None}
    if not all(math.isfinite(v) for v in values.values()):
        p.error('a point is a height in yalms')
    out = os.path.join(b.root, 'agent-in', 'out', 'drawing.svg')
    path = out if os.path.exists(out) else os.path.join(b.zone, 'drawing.svg')
    if not os.path.exists(path):
        raise SystemExit(f'{a.map}: no drawing.svg yet')
    if values or a.clear:
        if path != out:
            raise SystemExit(f'{a.map}: no {out}: the points are set in the cartographer\'s sandbox')
        have = {**({} if a.clear else given(LY.parse(path))[0]), **values}
        order = [have[k] for k in POINTS if k in have]
        if any(x >= y for x, y in zip(order, order[1:])):
            p.error(f'the points go up from lowest over main floor to highest: '
                    + ', '.join(f'{SAY[k]} {num(have[k])}' for k in POINTS if k in have))
        edit(path, values, a.clear)
    print(f'{a.map}: {path}')
    print('\n'.join('  ' + x for x in report(b, path, repo)))
    return 0
