"""The red arrows, `rm-one-way` and `rm-two-way`: drawn from `red_arrow` in assets/style/tokens.json.

    python3 -I tools/style/build.py                        builds the two stencils anew from the values there
    python3 -I tools/style/build.py --glow-strength 0.9    writes a value first; --tail and --tail-two-way too

`tail`, for the two-way arrow `tail_two_way`, is the length of the tail as a share of the first arrow's (Spalose, 2026-12-23): 69 px behind the head, 41 px
between the two heads. The heads never change. The anchors stay where they were, (44, 21) and (56, 20), so no map's
decor.svg changes with the tail: a map has the new arrow as soon as it is composed again.

`glow` is the light round the arrow: colour, width_px, softness and strength, as the tokens say. The key, the sack and the flame, `rm-key`,
`rm-sack` and `rm-flame-spout`, have the same one (Spalose, 2026-12-30): their shapes are drawn by hand in their files, and `relit` puts the glow round them.
"""
import re

HEAD = ((104, 24), (80, 9.5), (84.5, 16), (83, 19.5), (80.5, 24), (76.5, 30.5))      # tip, wing, and the hollow back
BACK = 76.5                       # where the head begins, and the tail that one sees ends
SHAFT = 86.0                      # the shaft runs on into the head up to here
ONE, TWO = 69.0, 41.0             # px of tail one sees at tail = 1
EDGE = 70.0                       # one-way: the edge crosses here, a little behind the head
STEP = 0.5                        # px: the glow fades in rings so wide
TAILS = {'one-way': 'tail', 'two-way': 'tail_two_way'}            # the value of each in the tokens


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


def rings(glow):
    """[(stroke width, its opacity)] of the glow, the widest first. The strokes lie over each other: together they have
    `strength` at the arrow and out to where the glow begins to fade, and nothing at `width_px`."""
    width, fade, out, before = glow['width_px'], glow['width_px'] * glow['softness'], [], 0
    n = max(1, round(fade / STEP))
    for i in range(n):
        share = (i + 1) / n
        total = glow['strength'] * share * share * (3 - 2 * share)              # soft at both ends
        out.append((2 * (width - fade * i / n), 1 - (1 - total) / (1 - before)))
        before = total
    return out


def drawn(paths, glow):
    d = ' '.join(paths)
    light = '\n'.join(f'      <path stroke-width="{w:.4g}" stroke-opacity="{o:.3g}" d="{d}"/>' for w, o in rings(glow))
    red = '\n'.join(f'    <path class="rm-f-one_way" d="{p}"/>' for p in paths)
    return (f'    <g class="rm-glow rm-c-{glow["colour"]}" fill="none" stroke-linecap="round" stroke-linejoin="round" '
            f'style="mix-blend-mode:screen">\n{light}\n    </g>\n{red}\n  ')


SHAPES = {'one-way': one_way, 'two-way': two_way}
LIT = ('key', 'sack', 'flame-spout')                    # drawn by hand, with the glow of the arrows


def redraw(name, text, red_arrow):
    """The text of assets/stencils/<name>.svg with its symbol drawn anew from `red_arrow` of the tokens. The title stays."""
    paths = SHAPES[name](red_arrow[TAILS[name]])
    new, n = re.subn(rf'(<symbol id="rm-{name}".*?</title>\n)(.*?)(</symbol>)',
                     lambda m: m[1] + drawn(paths, red_arrow['glow']) + m[3], text, flags=re.S)
    if n != 1:
        raise ValueError(f'{name}.svg has no symbol rm-{name} with a title')
    return new


def relit(name, text, red_arrow):
    """The text of assets/stencils/<name>.svg with the glow of the red arrows round what its symbol has of red. Its shapes stay, also a light
    one, such as the cord of the sack."""
    m = re.search(rf'(<symbol id="rm-{name}".*?</title>\n)(.*?)(</symbol>)', text, re.S)
    shapes = re.findall(r'    <path class="rm-f-one_way(?:_light)?"[^>]*/>', m[2]) if m else []
    red = [p for p in shapes if 'class="rm-f-one_way"' in p]
    if not red:
        raise ValueError(f'{name}.svg has no symbol rm-{name} with a title and a red shape')
    light = drawn([re.search(r' d="([^"]*)"', p)[1] for p in red], red_arrow['glow']).partition('    </g>\n')
    return text[:m.end(1)] + light[0] + light[1] + '\n'.join(shapes) + '\n  ' + text[m.start(3):]
