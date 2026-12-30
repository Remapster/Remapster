"""SVG drawing helpers for `compose` (SPEC.md 11): paths, the token wobble, stencil symbols, ornament labels with
leaders, and the grid. Everything is in map units (512 viewBox); token sizes are px at 2048, divided by
`px_per_map_unit`.

Wobble is deterministic (SPEC-v1 8.3: not an agent decision): a line is resampled every half map unit, offset by smooth
noise and drawn as a filled outline whose half-width follows a second noise, the reference method of
tools/style/build.py. The noise is seeded from zone * 100 + map number and the element id, so a regenerated map
wobbles the same way and one moved line does not change the others.
"""
import math
import os
import random
import re
from xml.sax.saxutils import escape, quoteattr

import numpy as np
from scipy import ndimage

from . import glow as G

STENCIL_DIR = 'assets/stencils'
CAP = 7                      # points of the round end of an uneven line
SYMBOL_RE = re.compile(r'<symbol\b.*?</symbol>', re.S)


def ring_d(coords):
    pts = list(coords)[:-1]
    return 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in pts) + ' Z'


def poly_d(poly):
    """Path data of the polygons in `poly`. An intersection can return a collection with lines or points in it (230's
    tone regions did): those have no area to fill and are left out."""
    parts = list(poly.geoms) if hasattr(poly, 'geoms') else [poly]
    return ' '.join(ring_d(r.coords) for p in parts if p.geom_type == 'Polygon' and not p.is_empty
                    for r in [p.exterior, *p.interiors])


def lines_d(lines):
    """Path data of open lines."""
    return ' '.join('M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in ln.coords) for ln in lines)


def path(fid, cls, d, extra=''):
    ident = f'id={quoteattr(fid)} ' if fid else ''
    return f'<path {ident}class="{cls}" fill-rule="evenodd" d="{d}"{extra}/>'


def band(fid, d, extra=''):
    """The outline of an uneven line (`wobble_d`) in ink. Not even-odd: where it lies over itself there is no hole."""
    return f'<path id={quoteattr(fid)} class="rm-f-ink" d="{d}"{extra}/>'


# ---- wobble ---------------------------------------------------------------------------------------------------------

def wobble_seed(frame, fid):
    """The seed of a line's wobble. It keeps Remapster's number, as before the maps had the game's: another seed shifts
    every line of a finished map. A map without one has its own id in a form no such number has."""
    if frame['remapster_map'] is None:
        return f'{frame["zone"]}/{frame["map_id"]}:{fid}'
    return f'{frame["zone"] * 100 + frame["remapster_map"]}:{fid}'


def noise(rnd, wavelength, period=None):
    """Smooth noise along a line; with `period` (a closed line's length) it ends as it began."""
    waves = [(rnd.uniform(0.6, 1.6), rnd.uniform(0, 2 * math.pi)) for _ in range(4)]
    if period:
        waves = [(max(round(f * period / wavelength), 1) * wavelength / period, p) for f, p in waves]
    return lambda s: sum(math.sin(2 * math.pi * s / wavelength * f + p) for f, p in waves) / 4 * 2


def wobble_line(coords, tokens, seed, width_scale=1.0, step=0.5, closed=False, taper=(False, False)):
    """(points of its middle, half its width at each) of an open line, its corners rounded, offset and widened by seeded
    noise; (None, None) for one with no length. Token values are px at 2048. Its width stays within the tokens' least and
    most but where an end tapers, and it covers the line as drawn, the straight edge of the floor (style guide W-01), to
    a fraction of a px. `closed`: its last point is its first. `taper`: whether its start and its end narrow to a point."""
    wb, k = tokens['wobble'], tokens['units']['px_per_map_unit']
    rnd = random.Random(seed)
    pts = np.array(coords, float)
    at = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]
    acc = float(at[-1])
    if not acc:
        return None, None
    off, wid = (noise(rnd, wb[f'{n}_wavelength_px'] / k, acc if closed else None) for n in ('offset', 'width'))
    fine = step / 4                               # the curve is worked out this fine
    n = 4 * max(4 if closed else 1, round(acc / step))
    s = np.linspace(0, acc, n + 1)[:n if closed else n + 1]
    drawn = np.stack([np.interp(s, at, pts[:, i]) for i in (0, 1)], 1)

    def soft(v, wide):
        """`v` along the line, evened out over `wide`; the ends of an open line stay."""
        if closed:
            return ndimage.gaussian_filter1d(v, wide / fine, axis=0, mode='wrap')
        m = min(int(4 * wide / fine) + 1, len(v) - 1)
        v = np.concatenate([2 * v[:1] - v[m:0:-1], v, 2 * v[-1:] - v[-2:-m - 2:-1]])
        return ndimage.gaussian_filter1d(v, wide / fine, axis=0)[m:-m]

    def across(v):
        """The unit vectors square to a line."""
        d = np.roll(v, -1, 0) - np.roll(v, 1, 0)
        if not closed:
            d[0], d[-1] = v[1] - v[0], v[-1] - v[-2]
        return np.stack([-d[:, 1], d[:, 0]], 1) / np.maximum(np.hypot(*d.T), 1e-9)[:, None]

    share = (np.clip([wid(x) for x in s], -0.95, 0.95) + 1) / 2       # the noise goes past -1 and 1
    half = (wb['width_min_px'] + (wb['width_max_px'] - wb['width_min_px']) * share) / 2 / k * width_scale
    if any(taper):
        half = np.minimum(half, half * [taper_share(tokens, acc, x, taper) for x in s] + tokens['taper']['tip_px'] / 2 / k)
    wide = wb['corner_px'] / k
    curve = soft(drawn, wide)
    side = across(curve)
    back = ((drawn - curve) * side).sum(1)                             # the way from the curve to the line as drawn
    far = np.maximum(half - np.minimum(np.abs(back), 0.5 / k), 0)      # at a corner a little less, for what follows
    o = np.clip(wb['offset_amplitude_px'] / k * np.array([off(x) for x in s]), back - far, back + far)
    middle = curve + side * soft(o, wide / 2)[:, None]
    side = across(middle)
    turn = np.abs(np.roll(side, -1, 0) - side).sum(1)                  # every fourth point is drawn, at a bend more
    keep = np.arange(len(s)) % np.where(turn > 0.1, 1, np.where(turn > 0.04, 2, 4)) == 0
    keep[0] = True
    keep[-1] |= not closed
    return middle[keep], half[keep]


def outline_d(middle, half, closed=False, taper=(False, False)):
    """The filled outline (path d) of a line with this middle and half width (`wobble_line`), its ends round but where
    they taper. A closed line becomes a band with no seam: an outer and an inner ring, one the other way round."""
    d = np.roll(middle, -1, 0) - np.roll(middle, 1, 0)
    if not closed:
        d[0], d[-1] = middle[1] - middle[0], middle[-1] - middle[-2]
    side = np.stack([-d[:, 1], d[:, 0]], 1) / np.maximum(np.hypot(*d.T), 1e-9)[:, None]
    left, right = middle + side * half[:, None], middle - side * half[:, None]
    if closed:
        rings = [left, right[::-1]]
    else:
        a = np.linspace(0, math.pi, CAP + 2)[1:-1, None]
        cap = lambda p, u, r: p + r * (np.cos(a) * u + np.sin(a) * np.array([u[1], -u[0]]))         # from u's side round the end
        none = np.zeros((0, 2))
        rings = [np.concatenate([left, none if taper[1] else cap(middle[-1], side[-1], half[-1]),
                                 right[::-1], none if taper[0] else cap(middle[0], -side[0], half[0])])]
    return ' '.join('M' + ' L'.join(f'{x:.3f},{y:.3f}' for x, y in ring) + ' Z' for ring in rings)


def wobble_d(coords, tokens, seed, width_scale=1.0, step=0.5, closed=False, taper=(False, False)):
    """`wobble_line` as the path d of its outline."""
    middle, half = wobble_line(coords, tokens, seed, width_scale, step, closed, taper)
    return '' if middle is None else outline_d(middle, half, closed, taper)


def taper_length(tokens, length, end=True):
    """Over how much of a line's end it narrows, in map units: a third of a short line; of one that goes on as another, a third
    of both (`end`, relief.open_ends), but no more than itself."""
    return min(tokens['taper']['length_px'] / tokens['units']['px_per_map_unit'], whole(length, end) / 3, length)


def whole(length, end):
    """The length that counts for the taper of a line's `end` (relief.open_ends)."""
    return length if end is True or not end else max(end, length)


def short_wall(tokens, stroke, length):
    """The taper of a short built wall (`taper.short`), a ruin's mostly, or None for any other line: with a point at both
    ends it looked like a spindle."""
    short = tokens['taper']['short']
    return short if stroke == 'wall_built' and length * tokens['units']['px_per_map_unit'] < short['under_px'] else None


def taper_share(tokens, length, s, ends):
    """The share of its width a line has at `s` along it, with its open `ends` (start, end) tapered."""
    far = [max(taper_length(tokens, length, e), 1e-9) for e in ends]
    share = min(s / far[0] if ends[0] else 1.0, (length - s) / far[1] if ends[1] else 1.0)
    return min(max(share, 0.0), 1.0) ** 0.8


def brush_d(line, tokens, stroke):
    """The outline of a line of the class `stroke`, to be filled: like a brush stroke, thin at both ends, over the
    stroke's `taper_share` of its length."""
    from shapely.geometry import Point
    t = tokens['strokes'][stroke]
    k = tokens['units']['px_per_map_unit']
    half, tip, far = t['width_px'] / 2 / k, tokens['taper']['tip_px'] / 2 / k, max(line.length * t['taper_share'], 1e-9)
    n = max(int(line.length * 2), 8)
    bends = [line.project(Point(p)) for p in line.coords[1:-1]]
    even = [line.length * i / n for i in range(n + 1)]
    at = sorted(bends + [s for s in even if s in (0, line.length) or all(abs(s - b) > 0.2 for b in bends)])   # no two in one spot
    left, right = [], []
    for s in at:
        p, a, b = (line.interpolate(min(max(v, 0), line.length)) for v in (s, s - 0.1, s + 0.1))
        ln = math.hypot(b.x - a.x, b.y - a.y) or 1.0
        nx, ny = (a.y - b.y) / ln, (b.x - a.x) / ln
        w = max(half * min(max(min(s, line.length - s), 0) / far, 1.0) ** 0.8, tip)
        left.append((p.x + nx * w, p.y + ny * w))
        right.append((p.x - nx * w, p.y - ny * w))
    return 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in left + right[::-1]) + ' Z'


def tapered(line, tokens, stroke, ends):
    """(path d of the stroked middle, [path d of each tip]) of a line of the class `stroke` whose open ends taper: the
    tips are filled outlines that take over where the stroke stops. A short wall's stop at a share of its width."""
    from shapely.ops import substring
    k = tokens['units']['px_per_map_unit']
    half, tip = tokens['strokes'][stroke]['width_px'] / 2 / k, tokens['taper']['tip_px'] / 2 / k
    tips, cut = [], [0.0, 0.0]
    for start in (True, False):
        end = ends[0 if start else 1]
        if not end:
            continue
        short = short_wall(tokens, stroke, whole(line.length, end))
        far = min(whole(line.length, end) * short['share'], line.length) if short else taper_length(tokens, line.length, end)
        cut[0 if start else 1] = far - 0.05                      # no seam
        part = substring(line, 0, far) if start else substring(line, line.length, line.length - far)     # tip first
        n = max(int(part.length * 4), 4)
        pts = [part.interpolate(part.length * i / n) for i in range(n + 1)]
        left, right = [], []
        for i, p in enumerate(pts):
            a, b = pts[max(i - 1, 0)], pts[min(i + 1, n)]
            dx, dy = b.x - a.x, b.y - a.y
            ln = math.hypot(dx, dy) or 1.0
            w = half * (short['tip_share'] + (1 - short['tip_share']) * i / n) if short else max(half * (i / n) ** 0.8, tip)
            left.append((p.x - dy / ln * w, p.y + dx / ln * w))
            right.append((p.x + dy / ln * w, p.y - dx / ln * w))
        tips.append('M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in left + right[::-1]) + ' Z')
    middle = substring(line, cut[0], line.length - cut[1])
    return lines_d([middle]), tips


# ---- stencils -------------------------------------------------------------------------------------------------------

def symbol(name, repo='.'):
    """The <symbol id="rm-<name>"> element of assets/stencils/<name>.svg, as text."""
    with open(os.path.join(repo, STENCIL_DIR, f'{name}.svg'), encoding='utf-8') as fh:
        m = SYMBOL_RE.search(fh.read())
    return m.group(0) if m else ''


# ---- labels ---------------------------------------------------------------------------------------------------------

STYLE_CLASS = {
    'label.exit': ('exit', ''), 'label.exit.city': ('exit_city', ''),
    'label.exit.field': ('exit', 'rm-f-label_exit_field'),
    'label.exit.residential': ('exit', 'rm-f-label_residential'),
}
TYPE_CLASS = {'exit': 'exit', 'place': 'area', 'region': 'region', 'door': 'door', 'building': 'building',
              'water_name': 'water', 'sea': 'sea', 'relief_name': 'region', 'callout': 'building', 'note': 'region',
              'floor_link': 'exit'}
GLYPH_EM = 0.5            # average glyph width, in font sizes
SEA_EM = 0.75             # the same of the capitals of a sea's name, before they are drawn wider (`wide`)
LEVEL_EM = 0.35           # how far round the text's middle a leader may meet it, in font sizes
HEAD = (7.0, 5.0, 2.0)      # map units: an arrowhead's length (28 px), width (20) and notch (8), as on the hand-drawn maps
HEAD_LEAST = 0.75           # the smallest head of a short arrow, as a share of HEAD (21 x 15 px)
HEAD_LENGTHS = (13.0, 20.0) # map units, tail to tip: up to 52 px an arrow has the smallest head, from 80 px on the whole one
HOME_ARROW = 12.0           # map units: the longest arrow of an exit to the Residential Area (style guide E-07)
LOOK = {'size': (0.3, 4.0), 'opacity': (0.0, 1.0)}     # a label's own `look`, the least and the most (SPEC 50); its `glow` is glow.py's
STRINGS = {'exit.residential': 'Residential Area', 'map.link.sub': '(Map #{n})', 'map.link': 'Map #{n}',
           'map.subtitle': 'Map #{n}'}


def look_of(o):
    """The `look` of a label or ornament: the size as a share of its style's, the opacity in place of it, the glow as glow.read has it. The
    nearest that is allowed of a number out of range; what is no number is as the style has it."""
    look = o.get('look')
    if not isinstance(look, dict):
        return {}
    glow = G.read(look.get('glow'))
    return {**{k: min(max(look[k], least), most) for k, (least, most) in LOOK.items() if is_number(look.get(k))}, **({} if glow is None else {'glow': glow})}


def is_number(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def resolve_text(text, zone_name):
    if text is None:
        return ''
    if isinstance(text, str):
        return text
    if 'en' in text:
        return text['en']
    key, args = text.get('key'), text.get('args', {})
    if key == 'zone.name':
        return zone_name(args.get('zone')) or f'Zone {args.get("zone")}'
    if key in STRINGS:
        return STRINGS[key].format(**{k: v for k, v in args.items() if not isinstance(v, dict)})
    return key or ''


def wrap(text, width, size, em=GLYPH_EM):
    """Lines of a label: literal line breaks (\\n) always break, then each paragraph wraps at `width` map units."""
    out = []
    for para in text.split('\n'):
        if not width:
            out.append(para)
            continue
        lines, cur = [], ''
        for word in para.split():
            trial = f'{cur} {word}'.strip()
            if cur and len(trial) * em * size > width:
                lines.append(cur)
                cur = word
            else:
                cur = trial
        out += lines + [cur]
    return out


def line_wide(text, size, look):
    """About how wide a line of a label is, in the unit of `size`: with the spaces between its letters where its class has some."""
    if 'wide' not in look:
        return len(text) * GLYPH_EM * size
    space = look['letter_spacing_em']
    return max(len(text) * (SEA_EM + space) - space, 0) * look['wide'] * size


def sub_share(dy, size):
    """How far a name in the middle of its place moves up for the line below it, in lines. The two grow away from what they name, since
    an arrow or a leader comes from there: a name above it moves up a line, one below it stays, one beside it moves half a line."""
    return 1 if dy < -size / 2 else 0 if dy > size / 2 else 0.5


def label_layout(o, frame, tokens, zone_name):
    """Where a text ornament goes: anchor, font class, size, lines, sub line, text anchor, first baseline and the
    text block's box (x0, y0, x1, y1), all in map units. None without an anchor."""
    from .frame import project
    a = o.get('anchor', {})
    if 'world' in a:
        x, y = project(frame, a['world']['x'], a['world']['y'])
    elif 'map' in a:
        x, y = a['map']
    else:
        return None
    k = tokens['units']['px_per_map_unit']
    lb = o.get('label') or {}
    name, fill = STYLE_CLASS.get(o.get('style'), (TYPE_CLASS.get(o['type'], 'area'), ''))
    own = look_of(o)
    k /= own.get('size', 1)                        # all that follows is in shares of the letters' size
    size = tokens['labels'][name]['size_px'] / k
    dx, dy = lb.get('offset', [0, 0])
    cx, cy = x + dx, y + dy
    look = tokens['labels'][name]
    step, line = (look['line_px'] / k,) * 2 if 'line_px' in look else (size, size * 1.05)
    lines = wrap(resolve_text(lb.get('text'), zone_name), lb.get('wrap'), size, line_wide('x' * 99, size, look) / 99 / size)
    sub = resolve_text(lb.get('sub'), zone_name)
    sub_size = tokens['labels'][name].get('sub_size_px', tokens['labels'][name]['size_px'] * 0.67) / k
    anchor = {'left': 'start', 'right': 'end'}.get(lb.get('align'), 'middle')
    below = sub_size * 1.05 if sub else 0          # the height of the line below the name
    more = step * (len(lines) - 1)
    top = {'top': cy + size * 0.8, 'bottom': cy - more - below - size * 0.2}.get(
        lb.get('valign'), cy - more / 2 - below * sub_share(dy, size) + size * 0.35)
    w = max([line_wide(t, size, look) for t in lines] + [len(sub) * GLYPH_EM * sub_size if sub else 0])
    x0 = {'start': cx, 'end': cx - w}.get(anchor, cx - w / 2)
    y0 = top - size * 0.8
    return {'x': x, 'y': y, 'cx': cx, 'cy': cy, 'name': name, 'fill': fill, 'size': size, 'lines': lines, 'sub': sub,
            'sub_size': sub_size, 'anchor': anchor, 'top': top, 'line': line, 'look': look, 'own': own, 'rotate': lb.get('rotate'),
            'sub_y': y0 + (len(lines) - 1) * line + size * 1.05 + sub_size * 0.8,      # its baseline
            'box': (x0, y0, x0 + w, y0 + (len(lines) - 1) * line + size * 1.05 + below)}


def label_box(o, frame, tokens, zone_name):
    """The text block of a label as a shapely polygon (rotated with the label), or None."""
    import shapely.affinity
    from shapely.geometry import box
    lay = label_layout(o, frame, tokens, zone_name)
    if lay is None:
        return None
    r = box(*lay['box'])
    if lay['rotate']:
        r = shapely.affinity.rotate(r, lay['rotate'], origin=(lay['cx'], lay['cy']))
    return r


def leader_svg(o, lay):
    """The leader of SPEC 9.2: from the anchor through `points` (offsets from the anchor) to the side of the text
    block (`attach`, auto by default), straight, elbow or curve, with a mark at the anchor (`start`)."""
    ld = o.get('leader')
    if ld is None:
        return ''
    x, y = lay['x'], lay['y']
    pts = [(x, y)] + [(x + p[0], y + p[1]) for p in ld.get('points', [])]
    x0, y0, x1, y1 = lay['box']
    gap = lay['size'] * 0.2
    lx, ly = pts[-1]
    side = ld.get('attach', 'auto')
    if side == 'auto':
        side = ('left' if lx < x0 else 'right' if lx > x1 else 'top' if ly < y0 else 'bottom')
    # level from the last bend where that is near the middle of the text: a step of 1 or 2 px reads as a kink
    slack = max(y1 - y0 - lay['size'], lay['size'] * LEVEL_EM) / 2
    mid_y = min(max(ly, (y0 + y1) / 2 - slack), (y0 + y1) / 2 + slack)
    end = {'left': (x0 - gap, mid_y), 'right': (x1 + gap, mid_y),
           'top': (min(max(lx, x0), x1), y0 - gap), 'bottom': (min(max(lx, x0), x1), y1 + gap)}[side]
    shape = ld.get('shape', 'straight')
    if shape in ('elbow', 'curve'):
        corner = (lx, end[1]) if side in ('left', 'right') else (end[0], ly)
        if math.dist(corner, pts[-1]) < 1e-6 or math.dist(corner, end) < 1e-6:
            d = 'M' + ' L'.join(f'{p:.2f},{q:.2f}' for p, q in pts + [end])
        elif shape == 'elbow':
            d = 'M' + ' L'.join(f'{p:.2f},{q:.2f}' for p, q in pts + [corner, end])
        else:
            d = ('M' + ' L'.join(f'{p:.2f},{q:.2f}' for p, q in pts)
                 + f' Q{corner[0]:.2f},{corner[1]:.2f} {end[0]:.2f},{end[1]:.2f}')
    else:
        d = 'M' + ' L'.join(f'{p:.2f},{q:.2f}' for p, q in pts + [end])
    out = [f'<path class="rm-m-leader" d="{d}"/>']
    start, r = ld.get('start', 'none'), 0.6
    if start == 'dot':
        out.append(f'<circle class="rm-f-label" cx="{x:.2f}" cy="{y:.2f}" r="{r}"/>')
    elif start == 'ring':
        out.append(f'<circle class="rm-m-leader" cx="{x:.2f}" cy="{y:.2f}" r="{r * 1.5}"/>')
    elif start == 'square':
        out.append(f'<rect class="rm-f-label" x="{x - r:.2f}" y="{y - r:.2f}" width="{2 * r}" height="{2 * r}"/>')
    elif start == 'arrow':
        nx, ny = pts[1] if len(pts) > 1 else end
        ln = math.hypot(nx - x, ny - y) or 1.0
        ux, uy = (nx - x) / ln, (ny - y) / ln
        out.append(f'<path class="rm-f-label" d="{arrow_head(x, y, -ux, -uy, head_scale(ln))[0]}"/>')
    return f'<g id={quoteattr(o["id"] + ".leader")}>' + ''.join(out) + '</g>'


def head_scale(length):
    """How large the head of an arrow this long is, tail to tip, as a share of HEAD (style guide E-05): smaller for a
    short arrow, down to HEAD_LEAST; one shorter than its head keeps a stub of its shaft."""
    short, long = HEAD_LENGTHS
    share = HEAD_LEAST + (1 - HEAD_LEAST) * min(max((length - short) / (long - short), 0.0), 1.0)
    return min(share, length / (HEAD[0] + 1))


def arrow_head(x, y, ux, uy, scale=1.0):
    """(path d of an arrowhead whose tip is at (x, y) and points along the unit vector (ux, uy), where its shaft ends):
    a chevron, its wing tips swept back past the notch the shaft runs into (`HEAD`, style guide E-05). Map units."""
    long, wide, notch = (v * scale for v in HEAD)
    at = lambda back, side: (x - ux * back - uy * side, y - uy * back + ux * side)
    pts = [(x, y), at(long, wide / 2), at(long - notch, 0), at(long, -wide / 2)]
    return 'M' + ' L'.join(f'{p:.2f},{q:.2f}' for p, q in pts) + ' Z', at(long - notch - 0.25, 0)


def past_grid(x, y, ux, uy):
    """How far the tip of an arrow at (x, y), which points along (ux, uy), has to go back along it to the outer line of the grid;
    0 for one inside it. An arrow is shortened there, since a head that is cut off looks broken."""
    lo, hi = GRID
    return max(0.0, *((v - hi) / u if u > 0 else (v - lo) / u for v, u in ((x, ux), (y, uy)) if abs(u) > 0.05 and not lo <= v <= hi), 0.0)


def letters(text, space):
    """A line whose letters each stand `space` from the one before. With letter-spacing, a browser counts a space after the last letter
    too and rsvg-convert half of one on both sides, so a centred line stood in two places."""
    parts = re.findall(r'.[\u0300-\u036f]*', text)          # an accent of its own stays with its letter
    return escape(parts[0]) + ''.join(f'<tspan dx="{space:g}">{escape(c)}</tspan>' for c in parts[1:]) if parts else ''


def sub_style(lay, tokens):
    """How the second line of a label is written, by the `sub_*` of its class in the tokens: the one place for its look."""
    look, out = lay['look'], [f'font-size:{lay["sub_size"]:.2f}px']
    if 'sub_font' in look:
        font = tokens['fonts'][look['sub_font']]
        out += [f'font-style:{font.get("style", "normal")}', f'font-weight:{font["weight"]}']
    if 'sub_opacity' in look:
        out.append(f'fill-opacity:{look["sub_opacity"] * lay["own"].get("opacity", 1):g}')
    return ';'.join(out)


def label_svg(o, frame, tokens, zone_name):
    """One text ornament (exit, place...) as SVG: its lines at anchor + offset, its leader and its arrow."""
    lay = label_layout(o, frame, tokens, zone_name)
    if lay is None:
        return ''
    x, y, cx, cy, size, top = lay['x'], lay['y'], lay['cx'], lay['cy'], lay['size'], lay['top']
    fill = lay['fill']
    turn = [f'rotate({lay["rotate"]} {cx:.2f} {cy:.2f})'] if lay['rotate'] else []
    wide, spaced, plain = lay['look'].get('wide'), escape, ''
    if wide:                                      # wider, about its own anchor
        turn.append(f'matrix({wide:g} 0 0 1 {cx * (1 - wide):.3f} 0)')
        spaced, plain = lambda text: letters(text, lay['look']['letter_spacing_em'] * size), ' style="letter-spacing:0"'
        lay['lines'] = [t.upper() for t in lay['lines']]          # rsvg-convert knows no text-transform
    rot = f' transform="{" ".join(turn)}"' if turn else ''
    cls = f'rm-mt-{lay["name"]}' + (f' {fill}' if fill else '')
    # .rm-mt-* sets fill after .rm-f-* in tokens.css, so the colour of a styled exit goes inline to win, and so does a label's own look
    style = [f'fill:{tokens["palette"][fill[5:]]["value"]}'] if fill else []
    style += [f'font-size:{size:.4g}px'] if 'size' in lay['own'] else []
    style += [f'fill-opacity:{lay["own"]["opacity"]:g}'] if 'opacity' in lay['own'] else []
    style = f' style="{";".join(style)}"' if style else ''
    spans = ''.join(f'<tspan x="{cx:.2f}" y="{top + i * lay["line"]:.2f}"{plain}>{spaced(t)}</tspan>'
                    for i, t in enumerate(lay['lines']))
    if lay['sub']:
        spans += (f'<tspan x="{cx:.2f}" y="{lay["sub_y"]:.2f}" '
                  f'style="{sub_style(lay, tokens)}">{escape(lay["sub"])}</tspan>')
    out = [leader_svg(o, lay),
           f'<text id={quoteattr(o["id"])} class="{cls}" text-anchor="{lay["anchor"]}"{style}{rot}>{spans}</text>']
    arrow = o.get('arrow')
    if arrow and 'angle' in arrow:
        t = math.radians(arrow['angle'])
        ux, uy = math.cos(t), math.sin(t)
        home = fill == 'rm-f-label_residential'                  # a small one in the label's blue (style guide E-07)
        g, ln = arrow.get('gap', 0.0), arrow.get('length', 10.0)
        ln = min(ln, HOME_ARROW) if home else ln
        b = 0.8 if home else 1.0
        tip = g + ln + 2.0 * b                                    # the head reaches back from it, over the shaft
        out_by = past_grid(x + ux * tip, y + uy * tip, ux, uy)
        back = min(out_by, max(0.0, ln - HEAD[0]))                # shorter, and once it is as short as its head, farther back
        g, ln, tip = g - (out_by - back), ln - back, tip - out_by
        head, (x1, y1) = arrow_head(x + ux * tip, y + uy * tip, ux, uy, min(b, head_scale(ln + 2.0 * b)))
        x0, y0 = x + ux * g, y + uy * g
        out.append(f'<g id={quoteattr(o["id"] + ".arrow")}>'
                   f'<path class="rm-m-leader{" rm-c-label_residential" if home else ""}" d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}"/>'
                   f'<path class="{fill if home else "rm-f-label"}" d="{head}"/></g>')
    return ''.join(out)


# ---- grid -----------------------------------------------------------------------------------------------------------

GRID = 16.0, 496.0   # map units: the outer lines of the grid, on every side


def grid_lines(cell=32.0, origin=16.0, cols=15, rows=15):
    """Grid lines in map units, the ornament format's defaults (cell, origin, cols, rows)."""
    ends = origin + cols * cell, origin + rows * cell
    out = [f'M{origin + i * cell:.1f},{origin:.1f} L{origin + i * cell:.1f},{ends[1]:.1f}' for i in range(cols + 1)]
    out += [f'M{origin:.1f},{origin + j * cell:.1f} L{ends[0]:.1f},{origin + j * cell:.1f}' for j in range(rows + 1)]
    return ' '.join(out)


CAPITAL = 0.578      # of Crimson Pro's size: how high its capitals and figures are at weight 400 and 500
BAR = 4.0            # map units: how wide the ruler is, the bar of dark and light half cells right outside the grid


def grid_letters(tokens, cell=32.0, origin=16.0, cols=15, rows=15):
    """What stands outside the grid on all four sides, as on the hand-drawn maps: the ruler, dark along the first half of each cell,
    the lines between the cells, on to the edge of the map, and the letters of the columns and the numbers of the rows, each in the
    middle of its cell along the edge. (H-8) is column H, row 8."""
    look, px = tokens['labels']['grid'], tokens['units']['px_per_map_unit']
    down = look['size_px'] / px * CAPITAL / 2
    wide, high, lo = origin + cols * cell, origin + rows * cell, origin - BAR
    numbers, letters = (lo / 2 + d / px for d in look['in_px'])              # how far from the edge of the map
    text = lambda i, x, y, said, more='': f'<text id="grid.{i}.{said}" class="rm-mt-grid" x="{x:g}" y="{y + down:.2f}" text-anchor="middle"{more}>{said}</text>'
    # wider, about its own middle
    stretched = lambda x: f' transform="matrix({look["wide"]:g} 0 0 1 {x * (1 - look["wide"]):g} 0)"'
    out = [text(side, x := origin + (i + 0.5) * cell, y, chr(65 + i), stretched(x)) for side, y in (('top', letters), ('bottom', high + origin - letters)) for i in range(cols)]
    out += [text(side, x, origin + (j + 0.5) * cell, j + 1) for side, x in (('left', numbers), ('right', wide + origin - numbers)) for j in range(rows)]
    dark = [f'M{origin + i * cell:g},{y:g}h{cell / 2:g}v{BAR:g}h{-cell / 2:g}Z' for y in (lo, high) for i in range(cols)]
    dark += [f'M{x:g},{origin + j * cell:g}h{BAR:g}v{cell / 2:g}h{-BAR:g}Z' for x in (lo, wide) for j in range(rows)]
    lines = [f'M{a:g},{a:g}H{b:g}V{c:g}H{a:g}Z' for a, b, c in ((lo, wide + BAR, high + BAR), (origin, wide, high))]
    lines += [f'M{origin + i * cell:g},{y:g}v{origin:g}' for y in (0, high) for i in range(cols + 1)]
    lines += [f'M{x:g},{origin + j * cell:g}h{origin:g}' for x in (0, wide) for j in range(rows + 1)]
    return ('<g id="grid.letters">' + path('grid.ruler', 'rm-f-ruler', ' '.join(dark)) + path('grid.ruler.lines', 'rm-m-ruler', ''.join(lines)) + ''.join(out) + '</g>')
