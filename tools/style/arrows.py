"""The red arrows, `rm-one-way` and `rm-two-way`: drawn from one value, `red_arrow.tail` in assets/style/tokens.json.

    python3 -I tools/style/build.py --tail 0.33     writes the value and builds the two stencils anew

`tail` is the length of the tail as a share of the first arrow's (Spalose, 2026-12-23): 69 px behind the head, 41 px
between the two heads. The heads never change. The anchors stay where they were, (44, 21) and (56, 20), so no map's
decor.svg changes with the tail: a map has the new arrow as soon as it is composed again.
"""
import re

HEAD = ((104, 24), (80, 9.5), (84.5, 16), (83, 19.5), (80.5, 24), (76.5, 30.5))      # tip, wing, and the hollow back
BACK = 76.5                       # where the head begins, and the tail that one sees ends
SHAFT = 86.0                      # the shaft runs on into the head up to here
ONE, TWO = 69.0, 41.0             # px of tail one sees at tail = 1
EDGE = 70.0                       # one-way: the edge crosses here, a little behind the head
LIGHT = ((14, 0.05), (12, 0.06), (10, 0.075), (8, 0.09), (6, 0.11), (4, 0.15))       # the soft border: width, opacity


def num(v):
    return f'{round(v, 1):g}'


def outline(pts):
    return 'M' + ' L'.join(f'{num(x)} {num(y)}' for x, y in pts) + ' Z'


def head(dx, dy, mirror=None):
    p = [(x + dx, y + dy) for x, y in HEAD]
    if mirror is not None:
        p = [(2 * mirror - x, y) for x, y in p]
    a, b, c, d, e, f = (f'{num(x)} {num(y)}' for x, y in p)
    return f'M{a} L{b} Q{c} {d} Q{e} {f} Z'


def shaft(x0, x1, y, half):
    n = max(4, round((x1 - x0) / 6))
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    return outline([(x, y(x) - half(x)) for x in xs] + [(x, y(x) + half(x)) for x in reversed(xs)])


def one_way(tail):
    """[path] of the one-way arrow, its edge at (44, 21): it is bowed very slightly and thinner at its end."""
    x0 = BACK - ONE * tail
    bow = lambda x: 18.85 + 0.00255 * (x - 61) ** 2                                              # noqa: E731
    dx, dy = 44 - EDGE, 21 - bow(EDGE)
    half = lambda x: 1.3 + (x - dx - x0) / (SHAFT - x0)                                           # noqa: E731
    return [shaft(x0 + dx, SHAFT + dx, lambda x: bow(x - dx) + dy, half), head(dx, dy)]


def two_way(tail):
    """[path] of the two-way arrow, its edge at (56, 20), in the middle between the heads."""
    s = TWO * (1 - tail) / 2                                       # how far each head moves in
    bow = lambda x: 17.2 + 0.004 * (x - 56) ** 2                                                  # noqa: E731
    dy = 20 - bow(56)
    fall = bow(SHAFT - s) - bow(SHAFT) + dy                        # the head stays on the end of the shaft
    return [shaft(56 - (SHAFT - s - 56), SHAFT - s, lambda x: bow(x) + dy, lambda x: 2.3), head(-s, fall),
            head(-s, fall, mirror=56)]


def drawn(paths):
    d = ' '.join(paths)
    light = '\n'.join(f'      <path stroke-width="{w}" stroke-opacity="{o}" d="{d}"/>' for w, o in LIGHT)
    red = '\n'.join(f'    <path class="rm-f-one_way" d="{p}"/>' for p in paths)
    return (f'    <g class="rm-c-one_way_light" fill="none" stroke-linecap="round" stroke-linejoin="round" '
            f'style="mix-blend-mode:screen">\n{light}\n    </g>\n{red}\n  ')


SHAPES = {'one-way': one_way, 'two-way': two_way}


def redraw(name, text, tail):
    """The text of assets/stencils/<name>.svg with its symbol drawn anew. The title stays."""
    new, n = re.subn(rf'(<symbol id="rm-{name}".*?</title>\n)(.*?)(</symbol>)',
                     lambda m: m[1] + drawn(SHAPES[name](tail)) + m[3], text, flags=re.S)
    if n != 1:
        raise ValueError(f'{name}.svg has no symbol rm-{name} with a title')
    return new
