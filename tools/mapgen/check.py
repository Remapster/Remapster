"""The `check` stage (SPEC.md section 10), build step 1.

Art masks, IoU, shift searches, edge distance, overlay and diff are ported from the POC's compare.py with the same
constants. Added: interiors and water left out of the main metric, a POC-comparable metric over all floor, the
client map as a second reference, containment of zone lines and hand-placed markers, the SVG layer check, and
report.md. Needs rsvg-convert on PATH.
"""
import json
import math
import os
import subprocess
import tempfile
import time
import xml.etree.ElementTree as ET

import numpy as np
import shapely
from PIL import Image
from scipy import ndimage
from shapely.geometry import Point, Polygon

from tools.gatherers.maps import load_lenient

from . import collision
from .assemble import GEN_GROUPS, layer_ids
from .bundle import polygons, union
from .frame import project
from .walkable import floor_mask, poc_polygon

WALL_LUM = 90         # wall strokes are about (67, 34, 5); parchment, grid and lettering are lighter
FILL_BLUE = 155       # smoothed blue channel above this is the cream floor fill
FILL_SMOOTH = 9       # px box filter before the threshold
NEAR_WALL = 40        # px: floor fill must lie this close to a wall stroke
GROW_TO_WALL = 10     # px the fill grows towards the strokes (stopping at them)
MIN_COMPONENT = 400   # px at 2048: drops light parchment specks
ROI_MARGIN = 64       # px around the geometry's bounding box that the comparison covers
SHIFT_RANGE = 16      # px at 2048 searched each way for the best-fit offset
FIELD_DARKER = 14     # smoothed blue this far under the parchment's counts as a filled field region
FIELD_SMOOTH = 15
MIN_FIELD = 4000      # px at 2048: smallest filled field region kept
CLIENT_LIGHTER = 18  # client maps: smoothed blue this far above the local parchment is a drawn floor (corridor fill)
CLIENT_BG = 31        # px at 512: window of the median that estimates the local parchment
EDGE_CAP = 24         # px: outline farther than this from any drawn wall has no wall nearby (open ends)

MARKER_KINDS = ('homepoint', 'waypoint', 'survival_guide', 'protowaypoint')
MARKER_SLACK = 2.0    # map units (8 px) for G4
ZONE_SLACK = 1.0      # map units for G3
SHIFT_GATE = 4        # px, G2


# ---- rendering ---------------------------------------------------------------------------------------------------

def render_svg(body, size=2048):
    """RGBA array of an SVG body in the 512 viewBox, rendered by rsvg-convert."""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 512 512">'
           f'{body}</svg>')
    with tempfile.TemporaryDirectory() as d:
        src, dst = os.path.join(d, 'm.svg'), os.path.join(d, 'm.png')
        with open(src, 'w') as fh:
            fh.write(svg)
        subprocess.run(['rsvg-convert', '-w', str(size), '-h', str(size), src, '-o', dst], check=True)
        return np.asarray(Image.open(dst).convert('RGBA'))


def _d(geom):
    out = []
    for p in polygons(geom):
        for r in [p.exterior, *p.interiors]:
            pts = list(r.coords)[:-1]
            out.append('M' + ' L'.join(f'{x:.3f},{y:.3f}' for x, y in pts) + ' Z')
    return ' '.join(out)


def fill_mask(geom, size=2048):
    """Boolean mask of a polygon geometry, as the POC made it (rsvg, alpha > 127)."""
    if geom.is_empty:
        return np.zeros((size, size), bool)
    return render_svg(f'<path fill="#000" fill-rule="evenodd" d="{_d(geom)}"/>', size)[..., 3] > 127


def outline_rgba(geom, colour, width=0.75, size=2048):
    if geom.is_empty:
        return np.zeros((size, size, 4), np.uint8)
    return render_svg(f'<path fill="none" stroke="{colour}" stroke-width="{width}" stroke-linejoin="round" '
                      f'fill-rule="evenodd" d="{_d(geom)}"/>', size)


# ---- art masks (POC compare.py) ----------------------------------------------------------------------------------

def background_blue(rgb):
    return float(np.median(rgb[128:-128, 128:-128, 2]))


def art_masks(art, style='line'):
    """(floor, walls) masks of an art image. See the POC compare.py for the reasoning behind each step."""
    if style == 'client':
        return client_masks(art)
    rgb = art[..., :3].astype(float)
    if style == 'dark':
        lum = ndimage.uniform_filter(rgb.mean(axis=2), 5)
        floor = lum > 40
        floor[:, :64] = floor[:, -64:] = floor[:64] = floor[-64:] = False
        labels, n = ndimage.label(floor)
        sizes = ndimage.sum(floor, labels, range(1, n + 1))
        floor = ndimage.binary_fill_holes(np.isin(labels, 1 + np.flatnonzero(sizes >= MIN_FIELD)))
        walls = floor & ~ndimage.binary_erosion(floor, iterations=3)
        return floor, walls
    walls = rgb.mean(axis=2) < WALL_LUM
    labels, _ = ndimage.label(walls)
    edge = np.unique(np.concatenate([labels[0], labels[-1], labels[:, 0], labels[:, -1]]))
    walls &= ~np.isin(labels, edge[edge > 0])   # the burnt parchment edge
    blue = ndimage.uniform_filter(rgb[..., 2], FILL_SMOOTH)
    near = ndimage.distance_transform_edt(~walls) <= NEAR_WALL
    floor = (blue >= FILL_BLUE) & near & ~walls
    floor = ndimage.binary_opening(floor)
    labels, n = ndimage.label(floor)
    sizes = ndimage.sum(floor, labels, range(1, n + 1))
    floor = np.isin(labels, 1 + np.flatnonzero(sizes >= MIN_COMPONENT))
    floor = ndimage.binary_dilation(floor, iterations=GROW_TO_WALL, mask=~walls)
    line = ndimage.binary_fill_holes(floor)
    if style != 'field':
        return line, walls
    bblue = ndimage.uniform_filter(rgb[..., 2], FIELD_SMOOTH)
    field = bblue < background_blue(rgb) - FIELD_DARKER
    field[:, :96] = field[:, -96:] = field[:96] = field[-96:] = False
    field = ndimage.binary_opening(field, iterations=3)
    labels, n = ndimage.label(field)
    sizes = ndimage.sum(field, labels, range(1, n + 1))
    return ndimage.binary_fill_holes(np.isin(labels, 1 + np.flatnonzero(sizes >= MIN_FIELD))), walls


def client_masks(img):
    """(floor, walls) of a client map. Its floors are a cream fill lighter and bluer than the parchment, with no dark
    strokes, so the floor is the fill (blue above the local parchment's median) and the walls are its boundary."""
    blue = ndimage.uniform_filter(img[..., 2].astype(float), FILL_SMOOTH)
    small = blue[::4, ::4]
    bg = ndimage.zoom(ndimage.median_filter(small, size=CLIENT_BG), 4, order=1)[:blue.shape[0], :blue.shape[1]]
    floor = blue >= bg + CLIENT_LIGHTER
    floor[:, :96] = floor[:, -96:] = floor[:96] = floor[-96:] = False
    floor = ndimage.binary_opening(floor, iterations=2)
    labels, n = ndimage.label(floor)
    sizes = ndimage.sum(floor, labels, range(1, n + 1))
    floor = np.isin(labels, 1 + np.flatnonzero(sizes >= MIN_COMPONENT))
    return floor, floor & ~ndimage.binary_erosion(floor, iterations=2)


def client_style(img, setting='auto'):
    """Mask style for the client map: 'dark' when its border is dark (old retail images), else 'client'."""
    if setting != 'auto':
        return setting
    rgb = img[..., :3].astype(float)
    border = np.concatenate([rgb[:32].reshape(-1, 3), rgb[-32:].reshape(-1, 3)])
    return 'dark' if border.mean() < 60 else 'client'


# ---- metrics (POC compare.py) ------------------------------------------------------------------------------------

def iou(a, b):
    return float((a & b).sum() / max((a | b).sum(), 1))


def best_shift(geo, art):
    """Integer (iou, dx, dy) that maximises IoU, searched on the geometry's bounding box."""
    ys, xs = np.nonzero(geo | art)
    y0, y1 = max(ys.min() - SHIFT_RANGE, 0), ys.max() + SHIFT_RANGE + 1
    x0, x1 = max(xs.min() - SHIFT_RANGE, 0), xs.max() + SHIFT_RANGE + 1
    g, a = geo[y0:y1, x0:x1], art[y0:y1, x0:x1]
    best = (-1, 0, 0)
    for dy in range(-SHIFT_RANGE, SHIFT_RANGE + 1):
        for dx in range(-SHIFT_RANGE, SHIFT_RANGE + 1):
            best = max(best, (iou(np.roll(g, (dy, dx), axis=(0, 1)), a), dx, dy))
    return best


def best_chamfer_shift(geo_edge, wall_dist):
    """Integer (mean, dx, dy) that minimises the mean capped distance from the outline to art strokes."""
    ys, xs = np.nonzero(geo_edge)
    h, w = wall_dist.shape
    best = (1e9, 0, 0)
    for dy in range(-SHIFT_RANGE, SHIFT_RANGE + 1):
        for dx in range(-SHIFT_RANGE, SHIFT_RANGE + 1):
            d = wall_dist[np.clip(ys + dy, 0, h - 1), np.clip(xs + dx, 0, w - 1)]
            best = min(best, (float(np.minimum(d, EDGE_CAP).mean()), dx, dy))
    return best


def compare(geo, image, style):
    """POC compare metrics of a geometry mask against an image: returns (metrics, image floor mask, wall mask)."""
    floor, walls = art_masks(image, style)
    ys, xs = np.nonzero(geo)
    roi = np.zeros_like(geo)
    roi[max(ys.min() - ROI_MARGIN, 0):ys.max() + ROI_MARGIN, max(xs.min() - ROI_MARGIN, 0):xs.max() + ROI_MARGIN] = True
    floor &= roi
    walls &= roi
    if style == 'field':
        labels, _ = ndimage.label(floor)
        touch = np.unique(labels[ndimage.binary_dilation(geo, iterations=32) & floor])
        floor = np.isin(labels, touch[touch > 0])
    geo_edge = geo & ~ndimage.binary_erosion(geo)
    wall_dist = ndimage.distance_transform_edt(~walls)
    dist = wall_dist[geo_edge]
    chamfer, cdx, cdy = best_chamfer_shift(geo_edge, wall_dist)
    near = dist[dist <= EDGE_CAP]
    if near.size == 0:
        near = np.array([np.nan])
    best_iou, dx, dy = best_shift(geo, floor) if floor.any() else (0.0, 0, 0)
    m = {
        'style': style,
        'iou': round(iou(geo, floor), 4),
        'geometry_px': int(geo.sum()), 'image_floor_px': int(floor.sum()),
        'geometry_only_px': int((geo & ~floor).sum()), 'image_only_px': int((floor & ~geo).sum()),
        'best_iou_shift': [dx, dy], 'iou_at_best_shift': round(best_iou, 4),
        'best_edge_shift': [cdx, cdy], 'edge_mean_at_best_shift': round(chamfer, 2),
        'edge_mean_at_zero_shift': round(float(np.minimum(dist, EDGE_CAP).mean()), 2),
        'edge_median': round(float(np.median(near)), 2), 'edge_mean': round(float(near.mean()), 2),
        'edge_p90': round(float(np.percentile(near, 90)), 2),
        'share_within_4px': round(float((dist <= 4).mean()), 4),
        'share_beyond_24px': round(float((dist > EDGE_CAP).mean()), 4),
    }
    return m, floor, walls


# ---- containment -------------------------------------------------------------------------------------------------

def box_polygon(frame, box):
    """A RID box's footprint in map units: size[0] along x, size[2] along north, rotated by rot_y about the centre."""
    hw, hd = box.size[0] / 2, box.size[2] / 2
    c, s = math.cos(box.rot_y), math.sin(box.rot_y)
    pts = []
    for dx, dn in ((-hw, -hd), (hw, -hd), (hw, hd), (-hw, hd)):
        x, n = box.x + dx * c - dn * s, box.north + dx * s + dn * c
        pts.append(project(frame, x, n))
    return Polygon(pts)


def box_map_id(tris, floor, box, reach=2.0):
    """The map id of the floor under a RID box (the client's own floor rule): the most common map id among floor
    triangles whose centroid lies within the box grown by `reach` yalms. None if there is no floor there."""
    cen = (tris['a'] + tris['b'] + tris['c']) / 3
    h = -box.height                                     # RID heights are client values, negative-up
    near = (floor & (np.abs(cen[:, 0] - box.x) <= box.size[0] / 2 + reach)
            & (np.abs(cen[:, 1] - box.north) <= box.size[2] / 2 + reach)
            & (np.abs(cen[:, 2] - h) <= box.size[1] / 2 + reach))
    ids = tris['map_id'][near]
    return int(np.bincount(ids).argmax()) if ids.size else None


def containment(frame, client, area, tris, floor, repo='.'):
    """G3: every zone-line box on this map's floor within ZONE_SLACK of the walkable area. G4: hand-placed travel
    markers within MARKER_SLACK. Boxes over another map id's floor belong to another map and are listed, not tested."""
    zone_lines = []
    for b in client.rid_boxes(frame['zone']):
        if b.id[:1] != 'z':
            continue
        poly = box_polygon(frame, b)
        c = poly.centroid
        if not (0 <= c.x <= 512 and 0 <= c.y <= 512):
            continue
        mid = box_map_id(tris, floor, b)
        d = float(area.distance(poly))
        zone_lines.append({'id': b.id, 'link': b.link, 'at': [round(c.x, 1), round(c.y, 1)], 'distance': round(d, 2),
                           'floor_map_id': mid, 'tested': mid == frame['map_id'],
                           'ok': d <= ZONE_SLACK or mid != frame['map_id']})
    doc = load_lenient(os.path.join(repo, 'metadata', 'zones', f'{frame["zone"]}.json'))
    entry = doc['maps'][frame['remapster_map'] - 1]
    markers = []
    for m in entry.get('markers') or ():
        if not m.get('marker', '').startswith(MARKER_KINDS):
            continue
        p = Point(m['x'] * 512 / entry.get('width', 2048), m['y'] * 512 / entry.get('height', 2048))
        d = float(area.distance(p))
        markers.append({'marker': m['marker'], 'at': [round(p.x, 1), round(p.y, 1)], 'distance': round(d, 2),
                        'ok': d <= MARKER_SLACK})
    return zone_lines, markers


# ---- images ------------------------------------------------------------------------------------------------------

def crop_box(mask, margin=48):
    ys, xs = np.nonzero(mask)
    h, w = mask.shape
    return (max(int(xs.min()) - margin, 0), max(int(ys.min()) - margin, 0),
            min(int(xs.max()) + margin + 1, w), min(int(ys.max()) + margin + 1, h))


def save_cropped(img, path, box, max_w=1200):
    img = img.crop(box)
    if img.width > max_w:
        img = img.resize((max_w, round(img.height * max_w / img.width)), Image.LANCZOS)
    img.convert('RGB').save(path, optimize=True)


def svg_layers_ok(svg_path, levels, repo='.'):
    """SPEC 10.8, step-1 part: every layer and fixed .gen group exists."""
    ids = {el.get('id') for el in ET.parse(svg_path).iter() if el.get('id')}
    missing = []
    for lid, owner in layer_ids(repo):
        want = [lid, f'{lid}.gen'] + ([f'{lid}.art'] if owner == 'both' else [])
        for g in GEN_GROUPS[lid]:
            want += [f'{lid}.gen.{g.format(level=l)}' for l in levels] if '{level}' in g else [f'{lid}.gen.{g}']
        missing += [w for w in want if w not in ids]
    return missing


# ---- stage -------------------------------------------------------------------------------------------------------

def build(bundle, client, repo='.', baselines=None):
    t0 = time.time()
    frame = bundle.frame()
    params = frame['params']
    feats = bundle.read_features('geometry', 'walkable.geojson')
    walk = union(feats, {'walkable'})
    interiors = union(feats, {'interior'})
    allfloor = union(feats, {'walkable', 'interior', 'water'})
    tris = collision.load(bundle.path('collision.npz'))
    size = frame['grid']
    result = {'map': bundle.map, 'zone': frame['zone'], 'map_id': frame['map_id'], 'record': frame['record']}

    geo = fill_mask(walk, size)
    art = None
    if bundle.exists('ref', 'art.png'):
        art = np.asarray(Image.open(bundle.path('ref', 'art.png')).convert('RGBA'))
        result['art'], art_floor, walls = compare(geo, art, params['art_style'])
        result['art_all_floor'], _, _ = compare(fill_mask(poc_polygon(tris, frame), size), art, params['art_style'])
    game = np.asarray(Image.open(bundle.path('ref', 'game.png')).convert('RGBA'))
    result['client'], _, _ = compare(geo, game, client_style(game, params['client_style']))

    zl, mk = containment(frame, client, shapely.union_all([walk, interiors]), tris, floor_mask(tris, params), repo)
    result['zone_lines'], result['markers'] = zl, mk
    result['interiors'] = sorted({f['properties']['sub_area'] for f in feats if f['properties']['kind'] == 'interior'})
    result['pieces'] = sum(f['properties']['kind'] == 'walkable' for f in feats)
    result['water_u2'] = round(sum(f['geometry'].area for f in feats if f['properties']['kind'] == 'water'), 1)
    levels = sorted({f['properties']['level'] for f in feats if f['properties']['kind'] == 'walkable'}) or [0]
    svg_path = bundle.path('out', f'{bundle.map}.svg')
    result['svg_missing_ids'] = svg_layers_ok(svg_path, levels, repo) if os.path.exists(svg_path) else ['<no svg>']

    shift = result['client']['best_edge_shift']
    gate = {
        'client_shift': all(abs(v) <= SHIFT_GATE for v in shift),
        'zone_lines': all(z['ok'] for z in zl),
        'markers': all(m['ok'] for m in mk),
        'svg': not result['svg_missing_ids'],
    }
    # The client-map shift gate is off until build step 1 shows it is stable (SPEC 10.2); it is reported only.
    result['gate'] = gate
    result['gate_enforced'] = ['zone_lines', 'markers', 'svg']
    result['passed'] = all(gate[k] for k in result['gate_enforced'])
    if baselines and bundle.map in baselines:
        result['baseline'] = baselines[bundle.map]
    bundle.write_json(result, 'check', 'check.json')

    # Images: overlay (walkable red, interiors blue, water green over the art) and diff, cropped to the content.
    base = art if art is not None else game
    over = Image.fromarray(base)
    for geom, colour in ((walk, '#e0102a'), (interiors, '#1060f0'), (union(feats, {'water'}), '#10a040')):
        over = Image.alpha_composite(over, Image.fromarray(outline_rgba(geom, colour, size=size)))
    box = crop_box(geo | fill_mask(allfloor, size))
    save_cropped(over, bundle.path('check', 'overlay.png'), box)
    if art is not None:
        diff = np.full(geo.shape + (3,), 255, np.uint8)
        diff[geo & art_floor] = (190, 190, 190)
        diff[geo & ~art_floor] = (220, 30, 40)
        diff[art_floor & ~geo] = (30, 90, 220)
        diff[walls & ~geo] = (20, 20, 20)
        save_cropped(Image.fromarray(diff), bundle.path('check', 'diff.png'), box)
    with open(bundle.path('check', 'report.md'), 'w') as fh:
        fh.write(report(bundle, frame, result))
    bundle.log('check', t0, passed=result['passed'],
               within4=result.get('art', {}).get('share_within_4px'), client_shift=shift)
    return result


def _fmt(m, keys=('share_within_4px', 'edge_p90', 'share_beyond_24px', 'iou', 'best_edge_shift')):
    return ' | '.join(str(m.get(k, '')) for k in keys)


def report(bundle, frame, r):
    lines = [f'# {bundle.map} (zone {frame["zone"]}, map_id {frame["map_id"]}), build step 1, '
             f'{time.strftime("%Y-%m-%d")}', '',
             f'Record: scale {frame["record"]["scale"]}, off {frame["record"]["off_x"]}/{frame["record"]["off_y"]}. '
             f'Theme kind: {frame["params"]["theme_kind"]}. Reach: {frame["params"]["reach"]}. '
             f'Check passed: **{r["passed"]}**.', '',
             '| geometry vs | within 4 px | p90 px | beyond 24 px | IoU | best edge shift |', '|---|---|---|---|---|---|']
    if 'art' in r:
        lines.append(f'| art, walkable only ({r["art"]["style"]}) | {_fmt(r["art"])} |')
        lines.append(f'| art, all floor in one union (POC-comparable) | {_fmt(r["art_all_floor"])} |')
    lines.append(f'| client map, walkable ({r["client"]["style"]}) | {_fmt(r["client"])} |')
    b = r.get('baseline')
    if b:
        lines.append(f'| baseline: {b["source"]} | {_fmt(b)} |')
    lines += ['', f'Pieces: {r["pieces"]}. Interiors: {len(r["interiors"])} {r["interiors"]}. '
                  f'Water: {r["water_u2"]} m.u.².', '',
              '## Containment', '', '| what | at (map units) | distance | ok |', '|---|---|---|---|']
    lines += [f'| zone line {z["id"]} → {z["link"] or "-"} (floor map_id {z["floor_map_id"]}) | {z["at"]} | '
              f'{z["distance"]} | {z["ok"] if z["tested"] else "other floor"} |' for z in r['zone_lines']]
    lines += [f'| marker {m["marker"]} | {m["at"]} | {m["distance"]} | {m["ok"]} |' for m in r['markers']]
    lines += ['', '## Gate', '', '| check | result | enforced |', '|---|---|---|']
    lines += [f'| {k} | {v} | {k in r["gate_enforced"]} |' for k, v in r['gate'].items()]
    if r['svg_missing_ids']:
        lines += ['', f'Missing SVG ids: {", ".join(r["svg_missing_ids"])}']
    lines += ['', 'Images: `overlay.png` (walkable red, interiors blue, water green), `diff.png` (grey both, red '
                  'geometry only, blue art only, black art walls), `../out/' + bundle.map + '.png`.', '']
    return '\n'.join(lines)
