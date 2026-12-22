"""Check metrics over the bake's structure (SPEC.md 10, metrics 1, 4, 5 and 6; G5-G7) and the structure images.

Called by check.py. Reads geometry/summary.json, walkable.geojson, edges.geojson and nav/reach.json.
"""
import base64
import io

import numpy as np
import shapely
from PIL import Image
from scipy import ndimage
from shapely.geometry import Polygon

from .bundle import union

LEVEL_FILL = {0: '#e0102a', 1: '#1060f0', 2: '#9020c0'}
MIN_CROSSING = 4.0        # m.u.^2: smaller covers (eaves, slivers) are listed as overhangs
MIN_OVERLAP = 1.0         # m.u.^2: smaller overlaps over level 0 are not listed
WATER_GUARD = 500.0       # m.u.^2: drawn water over this is a warning (metric 7)
INTERIOR_SLACK = 1.0      # m.u.^2 of interior floor allowed inside the street fill (G6)


def lines_of(geom):
    if geom is None or geom.is_empty:
        return []
    parts = list(geom.geoms) if hasattr(geom, 'geoms') else [geom]
    out = []
    for p in parts:
        if p.geom_type == 'LineString':
            out.append(p)
        elif p.geom_type == 'MultiLineString':
            out += list(p.geoms)
    return out


def span_kind(cover, edges, end=0.3):
    """crossing when level-0 edges lie under both ends of the cover's long axis, overhang under one, else inside."""
    rect = cover.minimum_rotated_rectangle
    if rect.geom_type != 'Polygon':
        return 'inside'
    pts = np.asarray(rect.exterior.coords)[:4]
    sides = [np.linalg.norm(pts[(k + 1) % 4] - pts[k]) for k in range(4)]
    k = int(np.argmax(sides))
    a, b = pts[k], pts[(k + 1) % 4]                       # a long side
    w = pts[(k + 2) % 4] - b                              # across
    ends = []
    for t0, t1 in ((0.0, end), (1.0 - end, 1.0)):
        p0, p1 = a + (b - a) * t0, a + (b - a) * t1
        ends.append(Polygon([p0, p1, p1 + w, p0 + w]).intersection(cover))
    hits = sum(1 for e in ends if not e.is_empty and e.buffer(0.3).intersects(edges))
    return {2: 'crossing', 1: 'overhang'}.get(hits, 'inside')


def overlaps(feats, edges=()):
    """Metric 6: every level-1+ piece and unreached component that lies over level 0, with its kind:
    crossing (two separate stretches of level-0 edge under it: outline or inner edges, such as the walls of a sunken
    section), overhang (one) or inside (none)."""
    lower = union([f for f in feats if f['properties']['kind'] == 'walkable' and f['properties']['level'] == 0],
                  {'walkable'})
    if lower.is_empty:
        return []
    inner0 = [e['geometry'] for e in edges if e['properties']['kind'] == 'inner' and e['properties']['level'] == 0]
    boundary = shapely.union_all([lower.boundary, *inner0])
    out = []
    for f in feats:
        p = f['properties']
        if not ((p['kind'] == 'walkable' and p['level'] > 0) or p['kind'] == 'unreached'):
            continue
        cover = f['geometry']
        over = cover.intersection(lower)
        if over.area < MIN_OVERLAP:
            continue
        kind = span_kind(cover, boundary) if cover.area >= MIN_CROSSING else 'overhang'
        c = over.representative_point()
        out.append({'id': f['id'], 'cover': 'piece' if p['kind'] == 'walkable' else 'unreached',
                    'level': p.get('level'), 'piece': p.get('piece'), 'component': p.get('component'),
                    'h': p.get('h'), 'overlap_u2': round(over.area, 1), 'cover_u2': round(cover.area, 1),
                    'kind': kind, 'at': [round(c.x, 1), round(c.y, 1)],
                    'g7': ('drawn as a level piece' if p['kind'] == 'walkable' else 'candidate: the role classes it')
                    if kind == 'crossing' else None})
    return sorted(out, key=lambda o: -o['overlap_u2'])


def interiors_check(summary, feats):
    """G6: each sub-area bake reaches floor, and no interior floor duplicates the street: interior floor within climb
    of reached street floor at the same place (2D overlap alone is stacking, such as shops under a walkway)."""
    walk = union(feats, {'walkable'})
    rows = []
    for it in summary['interiors']:
        geom = union([f for f in feats if f['properties'].get('sub_area') == it['sub_area']], {'interior'})
        over = geom.intersection(walk).area if not geom.is_empty else 0.0
        rows.append({**it, 'overlap_2d_u2': round(over, 2),
                     'ok': it['reached_spans'] > 0 and it['area_u2'] > 0 and it['same_floor_u2'] <= INTERIOR_SLACK})
    return rows


def enclosed_outside(geo, walls, size):
    """Metric 4 (G5 number): walkable area outside the region the art's wall lines enclose, in m.u.^2."""
    closed = ndimage.binary_closing(walls, np.ones((3, 3), bool), iterations=4)   # 8 px
    enclosed = ndimage.binary_fill_holes(closed)
    px = (geo & ~enclosed).sum()
    return round(float(px) * (512.0 / size) ** 2, 1)


def line_mask(lines, render_svg, size=2048, width=0.25):
    if not lines:
        return np.zeros((size, size), bool)
    d = ' '.join('M' + ' L'.join(f'{x:.3f},{y:.3f}' for x, y in ln.coords) for ln in lines)
    return render_svg(f'<path fill="none" stroke="#000" stroke-width="{width}" d="{d}"/>', size)[..., 3] > 127


def edge_metrics(edges, walls, render_svg, size=2048, cap=24, shift=(0, 0)):
    """Metric 1 over the edge lines themselves (outline and inner edges), in total and per side, at zero shift and
    (for all lines) at the art's best shift. Door and exit cuts are left out of the wall rows and measured on their
    own."""
    wall_dist = ndimage.distance_transform_edt(~walls)

    def stats(lines, dxdy=(0, 0)):
        m = line_mask(lines, render_svg, size)
        if dxdy != (0, 0):
            m = np.roll(m, (dxdy[1], dxdy[0]), axis=(0, 1))
        dist = wall_dist[m]
        if not dist.size:
            return None
        near = dist[dist <= cap]
        return {'px': int(dist.size), 'share_within_4px': round(float((dist <= 4).mean()), 4),
                'edge_p90': round(float(np.percentile(near, 90)), 2) if near.size else None,
                'share_beyond_24px': round(float((dist > cap).mean()), 4)}

    cuts = [e for e in edges if e['properties'].get('cut')]
    edges = [e for e in edges if not e['properties'].get('cut')]     # door and exit cuts are not wall strokes
    out = {'all': stats([e['geometry'] for e in edges])}
    out['all at best shift'] = stats([e['geometry'] for e in edges], tuple(shift))
    for side in sorted({e['properties'].get('side', 'void') for e in edges}):
        out[side] = stats([e['geometry'] for e in edges if e['properties'].get('side') == side])
    for kind in ('outline', 'inner'):
        out[f'kind:{kind}'] = stats([e['geometry'] for e in edges if e['properties']['kind'] == kind])
    for kind in ('door', 'exit'):
        out[f'cut:{kind}'] = stats([e['geometry'] for e in cuts if e['properties']['cut'] == kind])
    return out


def edge_lengths(edges):
    out = {}
    for e in edges:
        p = e['properties']
        k = f'{p["kind"]}/{p.get("side")}/{p["line_class"]}'
        out[k] = round(out.get(k, 0.0) + e['geometry'].length, 1)
    return dict(sorted(out.items()))


def water_rows(summary, feats):
    drawn = {f['properties'].get('component') for f in feats if f['properties']['kind'] == 'water'}
    return [{**w, 'drawn': w['component'] in drawn,
             'guard': w['component'] in drawn and w['area_u2'] > WATER_GUARD} for w in summary['water']]


# ---- structure image --------------------------------------------------------------------------------------------

def _path(geom, **style):
    from .check import _d
    attrs = ' '.join(f'{k.replace("_", "-")}="{v}"' for k, v in style.items())
    return f'<path fill-rule="evenodd" d="{_d(geom)}" {attrs}/>'


def _line(ln, **style):
    attrs = ' '.join(f'{k.replace("_", "-")}="{v}"' for k, v in style.items())
    return f'<path fill="none" d="M{" L".join(f"{x:.2f},{y:.2f}" for x, y in ln.coords)}" {attrs}/>'


def _label(x, y, text, colour='#000', size=2.2):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="sans-serif" font-size="{size}" fill="{colour}" '
            f'stroke="#fff" stroke-width="0.35" paint-order="stroke" text-anchor="middle">{text}</text>')


def structure_svg(feats, edges, boxes, frame, summary, base_png=None):
    """SVG body: levels filled by colour, unreached grey, water cyan (drawn) or dashed (left out), interiors blue,
    inner edges green, RID boxes (z orange, doors black, m green), labels P<piece>, U<component>, W<component>."""
    from .check import box_polygon
    body = []
    if base_png is not None:
        buf = io.BytesIO()
        Image.fromarray(base_png).save(buf, format='PNG')
        body.append(f'<image width="512" height="512" opacity="0.45" '
                    f'href="data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}"/>')
    labels = []
    for f in feats:
        p, g = f['properties'], f['geometry']
        if p['kind'] == 'walkable':
            body.append(_path(g, fill=LEVEL_FILL.get(p['level'], '#000'), fill_opacity=0.35,
                              stroke=LEVEL_FILL.get(p['level'], '#000'), stroke_width=0.2))
            if g.area >= 3:
                c = g.representative_point()
                labels.append(_label(c.x, c.y, f'P{p["piece"]}', LEVEL_FILL.get(p['level'], '#000')))
        elif p['kind'] == 'unreached':
            body.append(_path(g, fill='#606060', fill_opacity=0.35, stroke='#303030', stroke_width=0.2))
            c = g.representative_point()
            labels.append(_label(c.x, c.y, f'U{p["component"]}', '#303030'))
        elif p['kind'] == 'water':
            body.append(_path(g, fill='#10b0c0', fill_opacity=0.35, stroke='#108090', stroke_width=0.2))
        elif p['kind'] == 'interior':
            body.append(_path(g, fill='none', stroke='#1060f0', stroke_width=0.3))
        elif p['kind'] == 'hidden_edge':
            body.append(_line(g, stroke='#ff9900', stroke_width=0.6, stroke_dasharray='1 0.6'))
    drawn = {f['properties'].get('component') for f in feats if f['properties']['kind'] == 'water'}
    for w in summary.get('water', []):
        if w['component'] not in drawn:
            x0, y0, x1, y1 = w['bbox']
            body.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="none" stroke="#108090" '
                        f'stroke-width="0.4" stroke-dasharray="2 1"/>')
            labels.append(_label((x0 + x1) / 2, (y0 + y1) / 2, f'W{w["component"]} (left out)', '#108090', 2.6))
    for e in edges:
        if e['properties']['kind'] == 'inner':
            body.append(_line(e['geometry'], stroke='#008040', stroke_width=0.35))
    for b in boxes:
        k = b.id[:1]
        colour = {'z': '#ff7000', '_': '#000000', 'm': '#00a040', '@': '#c000c0', 'e': '#806000'}.get(k)
        if not colour:
            continue
        poly = box_polygon(frame, b)
        body.append(_path(poly, fill='none', stroke=colour, stroke_width=0.3))
        if k == 'z':
            c = poly.centroid
            labels.append(_label(c.x, c.y - 2, b.id, colour, 1.8))
    return ''.join(body + labels)

