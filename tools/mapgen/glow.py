"""The glow round labels, red arrows and stencils: the usual one of the style tokens, and what an editor set in its place (SPEC 50).
Our own code.

A glow has four values, named as in `red_arrow.glow` of assets/style/tokens.json: `width_px`, how far it reaches; `softness`, the share of
that width over which it fades out, 0 a hard edge; `strength`, its opacity at the letters or the arrow; `colour`, #rrggbb. What an editor
did not set is as the tokens have it. An own one stands

- on one label, in `look.glow` of its entry of labels.json; on one stencil, in `data-glow` of its <use> in decor.svg (`text`, `parse`);
- once for all of a kind on the map, in `glow` of labels.json, beside `labels`: {kind: glow}. The kind of a label is its style, else its
  type; that of a stencil its name without the number of a variant; both red arrows are one, and the key, the sack and the flame with them.

A value of the one thing counts before that of its kind, each value for itself. The three usual glows are drawn in three ways: round a
label the paper's colour lightens what is under it (`label`), round a stencil and a label on darker ground fills give way to the paper
(`paper`), round a red arrow lie strokes that lighten the ground (`arrow`).
"""
import math
import re

KEY = 'glow'                        # of labels.json
ATTR = 'data-glow'                  # on a <use> of decor.svg, and of map.svg, where it has the kind's values too
LIMITS = {'width_px': (0, 20), 'softness': (0, 1.5), 'strength': (0, 1)}
SHARE = (0, 3)                      # a number in place of the four values: a share of the usual strength, as the first editor wrote it
OWN = '.own'                       # ends the id, in map.svg, of a glow in a colour that an editor chose: no theme changes it
CHOSEN = re.compile(r'(^glow|\.light)\.\d+\.own(\.vec)?$')
COLOUR = re.compile('#[0-9a-f]{6}')
ARROWS, ARROW = {'one-way', 'two-way', 'key', 'sack', 'flame-spout'}, 'red-arrow'      # the key, the sack and the flame have their glow


def _number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def read(v):
    """What counts of a glow as it is written, the nearest that is allowed: some of the four values, or the number of a share. None for
    nothing."""
    if _number(v):
        return min(max(v, SHARE[0]), SHARE[1])
    if not isinstance(v, dict):
        return None
    out = {k: min(max(v[k], least), most) for k, (least, most) in LIMITS.items() if _number(v.get(k))}
    if isinstance(v.get('colour'), str) and COLOUR.fullmatch(v['colour'].lower()):
        out['colour'] = v['colour'].lower()
    return out or None


def problems(v, name='glow', share=True):
    """What of a glow is not drawn as it is written. `share`: whether it may be a plain number, as a label's may."""
    if share and _number(v):
        return [] if read(v) == v else [f'`{name}` is {v:g}, not from {SHARE[0]:g} to {SHARE[1]:g}']
    if not isinstance(v, dict):
        return [f'`{name}` is no glow']
    got = read(v) or {}
    return [f'`{name}.{k}` is {v[k]!r}' + (f', not from {LIMITS[k][0]:g} to {LIMITS[k][1]:g}' if k in LIMITS else ', not #rrggbb' if k == 'colour' else ': unknown')
            for k in v if k not in got or k != 'colour' and got[k] != v[k]]


def of_kinds(doc):
    """{kind: glow} of a labels.json (parsed)."""
    kinds = doc.get(KEY) if isinstance(doc, dict) else None
    return {k: got for k, v in kinds.items() if isinstance(got := read(v), dict)} if isinstance(kinds, dict) else {}


def kind_of_label(o):
    return o.get('style') or o.get('type')


def kind_of_stencil(name):
    return ARROW if name in ARROWS else re.sub(r'-\d+$', '', name)


def merged(kind, own):
    """The glow of one thing: `own` over that of its kind, each None or {} where there is none. {} is the usual one."""
    own = {'share': own} if _number(own) else own or {}
    kind = {k: v for k, v in (kind or {}).items() if k != 'strength' or 'share' not in own}
    return {**kind, **own}


def text(glow):
    """A glow as the one line that `data-glow` has; '' for the usual one."""
    return ';'.join(f'{k}:{glow[k] if k == "colour" else format(glow[k], "g")}' for k in (*LIMITS, 'colour') if k in glow)


def parse(line):
    """The glow of a `data-glow`, {} for the usual one."""
    out = {}
    for part in (line or '').split(';'):
        k, _, v = part.partition(':')
        try:
            out[k.strip()] = v.strip() if k.strip() == 'colour' else float(v)
        except ValueError:
            continue
    return read(out) or {}


def usual(tokens):
    """{'label', 'paper', 'arrow'}: the three usual glows by the four values. The first two are a spread and a blur in the tokens."""
    colour = lambda name: tokens['palette'][name]['value']
    label, paper, arrow = tokens['shading']['label_glow'], tokens['halo'], tokens['red_arrow']['glow']
    soft = lambda t: {'width_px': t['spread_px'] + t['blur_px'], 'softness': 2 * t['blur_px'] / (t['spread_px'] + t['blur_px'])}
    return {'label': {**soft(label), 'strength': label['opacity'], 'colour': colour(label['colour'])},
            'paper': {**soft(paper), 'strength': paper['strength'], 'colour': colour('paper')},
            'arrow': {**{k: arrow[k] for k in LIMITS}, 'colour': colour(arrow['colour'])}}


def full(base, glow):
    """All four values of a glow, of a usual one and what is set in place of it."""
    out = {**base, **{k: v for k, v in glow.items() if k != 'share'}}
    if 'share' in glow:
        out['strength'] = min(base['strength'] * glow['share'], 1)
    return out


def spread_blur(glow):
    """(px that it is spread at full strength, px of its blur: twice the deviation) of a full glow that is drawn so."""
    fade = glow['width_px'] * glow['softness'] / 2
    return max(glow['width_px'] - fade, 0), fade
