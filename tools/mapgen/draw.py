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

STENCIL_DIR = 'assets/stencils'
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


def wobble_d(coords, tokens, seed, width_scale=1.0, step=0.5, closed=False, taper=(False, False)):
    """Filled outline (path d) of an open line, offset and widened by seeded noise. Token values are px at 2048. A
    `closed` line (its last point is its first) becomes a band with no seam: an outer and an inner ring (even-odd).
    `taper`: whether its start and its end narrow to a point."""
    wb, k = tokens['wobble'], tokens['units']['px_per_map_unit']
    rnd = random.Random(seed)
    pts = list(coords)
    total = sum(math.dist(a, b) for a, b in zip(pts, pts[1:])) if closed else None
    off, wid = (noise(rnd, wb[f'{n}_wavelength_px'] / k, total) for n in ('offset', 'width'))
    dense, acc = [], 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        seg = math.hypot(x1 - x0, y1 - y0)
        n = max(1, int(seg / step))
        for i in range(n):
            dense.append((x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, acc + seg * i / n))
        acc += seg
    if not closed:
        dense.append((pts[-1][0], pts[-1][1], acc))
    if len(dense) < 2:
        return ''
    left, right = [], []
    for i, (x, y, s) in enumerate(dense):
        xa, ya, _ = dense[i - 1 if closed else max(i - 1, 0)]
        xb, yb, _ = dense[(i + 1) % len(dense) if closed else min(i + 1, len(dense) - 1)]
        dx, dy = xb - xa, yb - ya
        ln = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / ln, dx / ln
        o = wb['offset_amplitude_px'] / k * off(s)
        half = (wb['width_min_px'] + (wb['width_max_px'] - wb['width_min_px']) * (wid(s) + 1) / 2) / 2 / k
        half *= width_scale
        if any(taper):
            half = min(half, half * taper_share(tokens, acc, s, taper) + tokens['taper']['tip_px'] / 2 / k)
        o = min(max(o, -half), half)       # it always covers the line itself, the straight edge of the floor (W-01)
        left.append((x + nx * (o + half), y + ny * (o + half)))
        right.append((x + nx * (o - half), y + ny * (o - half)))
    rings = [left, right[::-1]] if closed else [left + right[::-1]]
    return ' '.join('M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in ring) + ' Z' for ring in rings)


def taper_length(tokens, length):
    """Over how much of a line's end it narrows, in map units: a third of a short line."""
    return min(tokens['taper']['length_px'] / tokens['units']['px_per_map_unit'], length / 3)


def taper_share(tokens, length, s, ends):
    """The share of its width a line has at `s` along it, with its open `ends` (start, end) tapered."""
    far = max(taper_length(tokens, length), 1e-9)
    d = min(s if ends[0] else far, length - s if ends[1] else far)
    return min(max(d / far, 0.0), 1.0) ** 0.8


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
    tips are filled outlines that take over where the stroke stops."""
    from shapely.ops import substring
    k = tokens['units']['px_per_map_unit']
    half, tip = tokens['strokes'][stroke]['width_px'] / 2 / k, tokens['taper']['tip_px'] / 2 / k
    far, tips = taper_length(tokens, line.length), []
    for start in (True, False):
        if not ends[0 if start else 1]:
            continue
        part = substring(line, 0, far) if start else substring(line, line.length, line.length - far)     # tip first
        n = max(int(part.length * 4), 4)
        pts = [part.interpolate(part.length * i / n) for i in range(n + 1)]
        left, right = [], []
        for i, p in enumerate(pts):
            a, b = pts[max(i - 1, 0)], pts[min(i + 1, n)]
            dx, dy = b.x - a.x, b.y - a.y
            ln = math.hypot(dx, dy) or 1.0
            w = max(half * (i / n) ** 0.8, tip)
            left.append((p.x - dy / ln * w, p.y + dx / ln * w))
            right.append((p.x + dy / ln * w, p.y - dx / ln * w))
        tips.append('M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in left + right[::-1]) + ' Z')
    middle = substring(line, far if ends[0] else 0, line.length - (far if ends[1] else 0))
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
              'water_name': 'water', 'relief_name': 'region', 'callout': 'building', 'note': 'region',
              'floor_link': 'exit'}
GLYPH_EM = 0.5            # average glyph width, in font sizes
LEVEL_EM = 0.35           # how far round the text's middle a leader may meet it, in font sizes
HOME_ARROW = 12.0           # map units: the longest arrow of an exit to the Residential Area (style guide E-07)
STRINGS = {'exit.residential': 'Residential Area', 'map.link.sub': '(Map #{n})', 'map.link': 'Map #{n}',
           'map.subtitle': 'Map #{n}'}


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
    size = tokens['labels'][name]['size_px'] / k
    dx, dy = lb.get('offset', [0, 0])
    cx, cy = x + dx, y + dy
    lines = wrap(resolve_text(lb.get('text'), zone_name), lb.get('wrap'), size)
    sub = resolve_text(lb.get('sub'), zone_name)
    sub_size = tokens['labels'][name].get('sub_size_px', tokens['labels'][name]['size_px'] * 0.67) / k
    anchor = {'left': 'start', 'right': 'end'}.get(lb.get('align'), 'middle')
    total = len(lines) + (1 if sub else 0)
    top = {'top': cy + size * 0.8, 'bottom': cy - size * (total - 1) - size * 0.2}.get(
        lb.get('valign'), cy - size * (total - 1) / 2 + size * 0.35)
    w = max([len(t) * GLYPH_EM * size for t in lines] + [len(sub) * GLYPH_EM * sub_size if sub else 0])
    x0 = {'start': cx, 'end': cx - w}.get(anchor, cx - w / 2)
    y0 = top - size * 0.8
    return {'x': x, 'y': y, 'cx': cx, 'cy': cy, 'name': name, 'fill': fill, 'size': size, 'lines': lines, 'sub': sub,
            'sub_size': sub_size, 'anchor': anchor, 'top': top, 'rotate': lb.get('rotate'),
            'box': (x0, y0, x0 + w, y0 + total * size * 1.05)}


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
        head = [(x, y), (x + ux * 2.0 - uy * 1.2, y + uy * 2.0 + ux * 1.2), (x + ux * 2.0 + uy * 1.2, y + uy * 2.0 - ux * 1.2)]
        out.append('<path class="rm-f-label" d="M' + ' L'.join(f'{p:.2f},{q:.2f}' for p, q in head) + ' Z"/>')
    return f'<g id={quoteattr(o["id"] + ".leader")}>' + ''.join(out) + '</g>'


def label_svg(o, frame, tokens, zone_name):
    """One text ornament (exit, place...) as SVG: its lines at anchor + offset, its leader and its arrow."""
    lay = label_layout(o, frame, tokens, zone_name)
    if lay is None:
        return ''
    x, y, cx, cy, size, top = lay['x'], lay['y'], lay['cx'], lay['cy'], lay['size'], lay['top']
    fill = lay['fill']
    rot = f' transform="rotate({lay["rotate"]} {cx:.2f} {cy:.2f})"' if lay['rotate'] else ''
    cls = f'rm-mt-{lay["name"]}' + (f' {fill}' if fill else '')
    # .rm-mt-* sets fill after .rm-f-* in tokens.css, so the colour of a styled exit goes inline to win
    colour = f' style="fill:{tokens["palette"][fill[5:]]["value"]}"' if fill else ''
    spans = ''.join(f'<tspan x="{cx:.2f}" y="{top + i * size * 1.05:.2f}">{escape(t)}</tspan>'
                    for i, t in enumerate(lay['lines']))
    if lay['sub']:
        spans += (f'<tspan x="{cx:.2f}" y="{top + len(lay["lines"]) * size * 1.05:.2f}" '
                  f'style="font-size:{lay["sub_size"]:.2f}px">{escape(lay["sub"])}</tspan>')
    out = [leader_svg(o, lay),
           f'<text id={quoteattr(o["id"])} class="{cls}" text-anchor="{lay["anchor"]}"{colour}{rot}>{spans}</text>']
    arrow = o.get('arrow')
    if arrow and 'angle' in arrow:
        t = math.radians(arrow['angle'])
        ux, uy = math.cos(t), math.sin(t)
        home = fill == 'rm-f-label_residential'                  # a small one in the label's blue (style guide E-07)
        g, ln = arrow.get('gap', 0.0), arrow.get('length', 10.0)
        ln = min(ln, HOME_ARROW) if home else ln
        x0, y0, x1, y1 = x + ux * g, y + uy * g, x + ux * (g + ln), y + uy * (g + ln)
        hx, hy = -uy, ux
        b = 0.8 if home else 1.0
        head = [(x1 + ux * 2.0 * b, y1 + uy * 2.0 * b), (x1 + hx * 1.2 * b, y1 + hy * 1.2 * b), (x1 - hx * 1.2 * b, y1 - hy * 1.2 * b)]
        out.append(f'<g id={quoteattr(o["id"] + ".arrow")}>'
                   f'<path class="rm-m-leader{" rm-c-label_residential" if home else ""}" d="M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}"/>'
                   f'<path class="{fill if home else "rm-f-label"}" d="M' + ' L'.join(f'{p:.2f},{q:.2f}' for p, q in head) + ' Z"/></g>')
    return ''.join(out)


# ---- grid -----------------------------------------------------------------------------------------------------------

def grid_lines(cell=32.0, origin=16.0, cols=15, rows=15):
    """Grid lines in map units, the ornament format's defaults (cell, origin, cols, rows)."""
    ends = origin + cols * cell, origin + rows * cell
    out = [f'M{origin + i * cell:.1f},{origin:.1f} L{origin + i * cell:.1f},{ends[1]:.1f}' for i in range(cols + 1)]
    out += [f'M{origin:.1f},{origin + j * cell:.1f} L{ends[0]:.1f},{origin + j * cell:.1f}' for j in range(rows + 1)]
    return ' '.join(out)
