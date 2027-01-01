"""The jumps between the places of a zone: zones/<zone>/jumps.json, and the red dashed lines, keys and sacks that compose draws for them
(SPEC 58, style guide E-13 and E-14). Our own code.

    {"format": "remapster-jumps/1", "zone": 29, "units": "px", "jumps": [
      {"id": "1a-2h", "ends": [{"map": 1, "at": [947, 976], "needs": "item"}, {"map": 2, "at": [938, 906]}]}, ...]}

A jump has two ends. `at` is a place in px on the map `map` of the zone. `needs`: what one has to have to
start there, "item" (a sack stands there) or "key item" (a key). `bend`, if a line has to lie another way: how far its middle is off the straight line, as a share of its length, up
(right, of an upright line), down with a minus; 0 is straight. Without it, `jumps.bend` of the tokens.

A map shows each jump that has an end on it. The other end may be on another map: the line then runs on to the same px here, where the
pale island of that map is drawn, and has its sack or key there too. So this is for zones whose maps lie over one another px for px, as the two of each Riverne site do.

Nothing here stops compose. An entry that cannot be read is left out, and compose.json says so (`jump_problems`)."""
import json
import math
import os
import re

import numpy as np
import shapely
from shapely.geometry import LineString
from shapely.ops import substring

from . import vectors as V
from .rendered import JUMPS

GROUP = 'decorations.gen.jumps'
STROKE = 'jump'
NEEDS = {'item': 'sack', 'key item': 'key'}        # what an end needs: the stencil that stands there
RINGS = 8                   # steps of the glow, one inside the other
REACH = 2.0                 # how many blurs past its middle the glow goes on


def _number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _problem(jump):
    if not isinstance(jump, dict):
        return 'it is no object'
    ends = jump.get('ends')
    if not isinstance(ends, list) or len(ends) != 2 or not all(isinstance(e, dict) for e in ends):
        return '`ends` are not two places'
    for e in ends:
        at = e.get('at')
        if type(e.get('map')) is not int:
            return '`map` of an end is no number of a map'
        if not isinstance(at, list) or len(at) != 2 or not all(_number(v) and 0 <= v <= 2048 for v in at):
            return '`at` of an end is no place in px, 0 to 2048'
        if 'needs' in e and e['needs'] not in tuple(NEEDS):
            return '`needs` of an end is none of ' + ', '.join(f'"{n}"' for n in NEEDS)
    if ends[0]['at'] == ends[1]['at']:
        return 'both ends are at one place'
    return None if jump.get('bend') is None or _number(jump['bend']) else '`bend` is no number'


def read(folder):
    """([the jumps of the zone in `folder`], [what of the file is not drawn]). ([], []) without a file."""
    try:
        with open(os.path.join(folder, JUMPS), encoding='utf-8') as fh:
            doc = json.load(fh)
    except FileNotFoundError:
        return [], []
    except (OSError, ValueError) as e:
        return [], [f'{JUMPS} cannot be read: {e}']
    jumps = doc.get('jumps') if isinstance(doc, dict) else None
    if not isinstance(jumps, list):
        return [], [f'{JUMPS} has no list `jumps`']
    good, bad, names = [], [], set()
    for n, jump in enumerate(jumps, 1):
        why = _problem(jump)
        if why:
            bad.append(f'jump {jump.get("id", n) if isinstance(jump, dict) else n}: {why}')
        else:
            name = re.sub(r'[^\w-]+', '-', str(jump.get('id') or n))
            good.append({**jump, 'id': f'jump.{name if name not in names else f"{name}-{n}"}'})
            names.add(name)
    return good, bad


def curve(a, b, bend):
    """The three points of the line from a to b as a quadratic curve. The same line comes out from b to a."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    nx, ny = dy, -dx                              # square to it, and as long
    if ny > 0 or (ny == 0 and nx < 0):
        nx, ny = -nx, -ny
    return a, ((a[0] + b[0]) / 2 + 2 * bend * nx, (a[1] + b[1]) / 2 + 2 * bend * ny), b


def dashes(length, dash, gap):
    """(dash, gap) fitted so that the line begins and ends on a dash and shows two at least."""
    n = max(2, round((length + gap) / (dash + gap)))
    k = length / (n * dash + (n - 1) * gap)
    return dash * k, gap * k


def glow(pieces, red, width, look, unit):
    """The light round the dashes `pieces` as [(opacity, area)], the widest first. Each lies over the ones before it, and none on the
    dashes (`red`): the red is multiplied and would sink into it. Shapes and no blur, so the addon draws the same ones (SPEC 41)."""
    past, blur = look['width_px'] / unit, look['blur_px'] / unit
    wide = shapely.union_all([p.buffer(width / 2 + past, cap_style='flat') for p in pieces])
    out, before = [], 0.0
    for off in np.linspace(REACH * blur, -past, RINGS):
        total = look['strength'] * 0.5 * math.erfc(off / blur / math.sqrt(2))
        out.append((1 - (1 - total) / (1 - before), wide.buffer(off, quad_segs=2).difference(red).simplify(0.02)))
        before = total
    return out


def drawn(jumps, map_id, tokens):
    """(how many jumps have an end on the map, their SVG): the glows, over them the red, over all the sacks and keys."""
    look, stroke, unit = tokens['jumps'], tokens['strokes'][STROKE], tokens['units']['px_per_map_unit']
    here = [j for j in jumps if any(e['map'] == map_id for e in j['ends'])]
    if not here:
        return 0, ''
    width = stroke['width_px'] / unit
    lines, reds = [], []
    for j in here:
        a, m, b = ([v / unit for v in p] for p in curve(*(e['at'] for e in j['ends']), look['bend'] if j.get('bend') is None else j['bend']))
        d = 'M{:.2f},{:.2f} Q{:.2f},{:.2f} {:.2f},{:.2f}'.format(*a, *m, *b)
        t = np.linspace(0, 1, 101)[:, None]
        line = LineString((1 - t) ** 2 * a + 2 * t * (1 - t) * m + t * t * b)
        dash, gap = dashes(line.length, *(v / unit for v in stroke['dash_px']))
        pieces = [substring(line, s, min(s + dash, line.length)) for s in np.arange(0, line.length - dash / 2, dash + gap)]
        lines.append((j['id'], pieces))
        reds.append((d, dash, gap, shapely.union_all([p.buffer(width / 2, cap_style='flat') for p in pieces])))
    red = shapely.union_all([r[-1] for r in reds])
    out = [f'<g id="{GROUP}"><g id="jumps.light" class="rm-f-{look["glow"]["colour"]}">']
    for i, pieces in lines:
        out.append(f'<g id="{i}.light" transform="scale({1 / V.HUNDREDTHS:g})">'
                   + ''.join(V.piece(g, o, V.HUNDREDTHS) for o, g in glow(pieces, red, width, look['glow'], unit)) + '</g>')
    out.append('</g><g id="jumps.red" style="mix-blend-mode:multiply">')
    out += [f'<path id="{i}" class="rm-m-{STROKE}" style="stroke-dasharray:{dash:.3f} {gap:.3f}" d="{d}"/>'
            for (i, _), (d, dash, gap, _) in zip(lines, reds)]
    out.append('</g>')
    for j, (i, _) in zip(here, lines):
        for n, e in enumerate(j['ends']):
            if 'needs' in e:
                name = NEEDS[e['needs']]
                (w, h), (ax, ay) = (tokens['stencils'][name][k] for k in ('size_px', 'anchor_px'))
                out.append(f'<use id="{i}.{name}{n or ""}" href="#rm-{name}" x="{(e["at"][0] - ax) / unit:g}" y="{(e["at"][1] - ay) / unit:g}" '
                           f'width="{w / unit:g}" height="{h / unit:g}"/>')
    return len(here), ''.join(out) + '</g>'
