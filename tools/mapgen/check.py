"""The `check` stage (SPEC.md section 10), build step 1.

Art masks, IoU, shift searches, edge distance, overlay and diff are ported from the POC's compare.py with the same
constants. Added: interiors and water left out of the main metric, a POC-comparable metric over all floor, the
client map as a second reference, containment of zone lines and hand-placed markers, the SVG layer check, and
report.md. Needs rsvg-convert on PATH.
"""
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

from . import collision, imgio, refs
from . import made as MADE
from . import criteria as CR
from . import svgread as SR
from .compose import gen_ids
from .bundle import polygons, union
from .frame import project
from . import structure as ST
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
        with open(src, 'w', encoding='utf-8') as fh:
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
    """A RID box's footprint in map units: size[0] along x, size[2] along north, rotated about the centre. rot_y
    turns about the client's down axis, so about up the angle is -rot_y (as reach.Box)."""
    hw, hd = box.size[0] / 2, box.size[2] / 2
    c, s = math.cos(-box.rot_y), math.sin(-box.rot_y)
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
    """Every layer and fixed .gen group of the contract (compose.GEN_GROUPS) exists in the SVG."""
    ids = {el.get('id') for el in ET.parse(svg_path).iter() if el.get('id')}
    return [w for w in gen_ids(levels, repo) if w not in ids]


def svg_missing(bundle, svg_path, repo='.'):
    """The contract ids map.svg lacks, for the levels that need floor drawn (svgread.Data.required): compose writes layers only for drawn
    levels, and a level whose floor is too small to have a core may be left undrawn."""
    return svg_layers_ok(svg_path, SR.Data(bundle).required or [0], repo)


# ---- stage -------------------------------------------------------------------------------------------------------

def cut_rows(bundle, edges):
    """Which door and exit boxes cut an edge (SPEC 6.4 step 6)."""
    if not bundle.exists('geometry', 'features.geojson'):
        return None
    fs = bundle.read_features('geometry', 'features.geojson')
    doors = sorted(f['properties']['rid'] for f in fs if f['properties']['kind'] == 'door')
    exits = sorted(f['properties']['rid'] for f in fs if f['properties']['kind'] == 'zone_line'
                   and f['properties'].get('role') in ('departure', 'residential'))
    cut = {}
    for e in edges:
        p = e['properties']
        if p.get('cut'):
            cut[p['rid']] = round(cut.get(p['rid'], 0.0) + e['geometry'].length, 2)
    return {'doors': len(doors), 'doors_cut': [d for d in doors if d in cut],
            'doors_uncut': [d for d in doors if d not in cut],
            'door_u': round(sum(v for k, v in cut.items() if k in doors), 1),
            'exits_cut': {k: cut[k] for k in exits if k in cut}, 'exits_uncut': [k for k in exits if k not in cut]}


def ornament_rows(bundle):
    if not bundle.exists('ornaments.json'):
        return None
    frame = bundle.frame()
    rows = []
    for o in bundle.read_json('ornaments.json')['generated']:
        a = o['anchor']
        u, v = project(frame, a['world']['x'], a['world']['y']) if 'world' in a else tuple(a['map'])   # vec2 in the schema
        rows.append({'id': o['id'], 'link': (o.get('link') or {}).get('zone', '-'), 'style': o.get('style', '-'),
                     'angle': o.get('arrow', {}).get('angle', o.get('angle')), 'at': [round(u, 1), round(v, 1)]})
    return rows


def compose_rows(bundle, overlaps):
    """G7 per crossing (a level piece over the street), and what compose carried over from the previous map.svg and
    the hide hook's dangling ids (G10); None before compose has run."""
    g7 = [{'id': o['id'], 'cover': o['cover'], 'ok': o['cover'] == 'piece'} for o in overlaps if o['kind'] == 'crossing']
    if not bundle.exists('compose', 'compose.json'):
        return {'g7': g7, 'composed': False}
    info = bundle.read_json('compose', 'compose.json')
    return {'g7': g7, 'composed': True, 'hidden_missing': info.get('hidden_missing', []), 'copied': info.get('copied'),
            'tone': info.get('tone')}


def unseeded_doors(reach_summary):
    """Door boxes that seed no span in any bake (main or sub-area)."""
    seeded, doors = set(), set()
    for v in reach_summary.values():
        for sd in v.get('seeds', ()):
            if sd['kind'] == '_':
                doors.add(sd['id'])
                if sd['spans']:
                    seeded.add(sd['id'])
    return sorted(doors - seeded)


def build(bundle, client, repo='.', baselines=None):
    t0 = time.time()
    frame = bundle.frame()
    params = frame['params']
    feats = bundle.read_features('geometry', 'walkable.geojson')
    edges = bundle.read_features('geometry', 'edges.geojson')
    summary = bundle.read_json('geometry', 'summary.json')
    walk = union(feats, {'walkable'})
    interiors = union(feats, {'interior'})
    allfloor = union(feats, {'walkable', 'interior', 'water'})
    tris = collision.load(bundle.path('collision.npz'))
    size = frame['grid']
    result = {'map': bundle.map, 'zone': frame['zone'], 'map_id': frame['map_id'], 'record': frame['record'],
              'reach': params['reach'], 'wade': params['wade']}

    geo = fill_mask(walk, size)
    art = walls = None
    if bundle.exists('ref', 'art.png'):
        art = np.asarray(Image.open(bundle.path('ref', 'art.png')).convert('RGBA'))
        result['art'], art_floor, walls = compare(geo, art, params['art_style'])
        result['art_all_floor'], _, _ = compare(fill_mask(poc_polygon(tris, frame), size), art, params['art_style'])
        result['art_edges'] = ST.edge_metrics(edges, walls, render_svg, size, EDGE_CAP,
                                              result['art']['best_edge_shift'])
        result['g5_outside_u2'] = ST.enclosed_outside(geo, walls, size)
    game = np.asarray(Image.open(bundle.path('ref', 'game.png')).convert('RGBA'))
    result['client'], _, _ = compare(geo, game, client_style(game, params['client_style']))
    # The client map's shift is the one `refs` measures from its lines, not the fit of its colour fill's edge.
    del result['client']['edge_mean_at_best_shift']
    result['client']['best_edge_shift'] = shift = refs.client_shift(bundle)
    result['client']['recorded_shift'] = ((imgio.sidecar(bundle.cache, 'gamemap') or {}).get('shift') or {}).get('px_2048')

    zl, mk = containment(frame, client, shapely.union_all([walk, interiors]), tris, floor_mask(tris, params), repo)
    result['zone_lines'], result['markers'] = zl, mk
    result['levels'] = summary['levels']
    result['pieces'] = summary['pieces']
    result['interiors'] = ST.interiors_check(summary, feats)
    result['unreached'] = summary['unreached']
    result['water'] = ST.water_rows(summary, feats)
    result['overlaps'] = ST.overlaps(feats, edges)
    result['triangles'] = summary['triangles']
    result['edge_lengths'] = ST.edge_lengths(edges)
    result['inner_edges_u'] = summary['inner_edges_u']
    result['cuts'] = cut_rows(bundle, edges)
    result['ornaments'] = ornament_rows(bundle)
    result['agent'] = compose_rows(bundle, result['overlaps'])
    result['criteria'] = CR.measure(bundle, art, params['art_style'], result, render_svg, best_chamfer_shift,
                                    art_masks, repo)
    if bundle.exists('nav', 'reach.json'):
        rj = bundle.read_json('nav', 'reach.json')
        seeds = rj['main']['seeds']
        result['seeds'] = seeds
        result['seed_fallback'] = rj['main'].get('fallback')
        result['unseeded'] = unseeded_doors(rj)
    from .notes import findings
    from .review import accepted
    result['findings'] = findings(bundle)
    if accepted(bundle):
        result['accepted'] = accepted(bundle)
    svg_path = os.path.join(bundle.zone, 'map.svg')
    result['svg'] = os.path.exists(svg_path)
    result['svg_missing_ids'] = svg_missing(bundle, svg_path, repo) if result['svg'] else []

    gate = {
        'client_shift': shift is not None and all(abs(v) <= SHIFT_GATE for v in shift),
        'zone_lines': all(z['ok'] for z in zl),
        'markers': all(m['ok'] for m in mk),
        'svg': not result['svg_missing_ids'],
    }
    # The client-map shift gate is off (SPEC 10, metric 2: noisy on cities); it is reported only.
    result['gate'] = gate
    result['gate_enforced'] = ['zone_lines', 'markers', 'svg']
    result['passed'] = all(gate[k] for k in result['gate_enforced'])
    if baselines and bundle.map in baselines:
        result['baseline'] = baselines[bundle.map]
    bundle.write_json(result, 'check', 'check.json')

    # Images: overlay (walkable red, interiors blue, water green over the art), diff, and the structure images
    # (levels, unreached, water, inner edges, RID boxes) over the art and over the R0 render.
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
    boxes = client.rid_boxes(frame['zone'])
    sbox = crop_box(geo | fill_mask(union(feats, {'walkable', 'interior', 'water', 'unreached'}), size))
    for name, under in (('structure.png', base), ('structure_r0.png', bundle.path('render', 'R0_full.png'))):
        if isinstance(under, str):
            if not os.path.exists(under):
                continue
            under = np.asarray(Image.open(under).convert('RGBA'))
        img = render_svg(ST.structure_svg(feats, edges, boxes, frame, summary, under[::4, ::4]), size)
        white = Image.new('RGBA', (size, size), (255, 255, 255, 255))
        save_cropped(Image.alpha_composite(white, Image.fromarray(img)), bundle.path('check', name), sbox, 1600)
    with open(bundle.path('check', 'report.md'), 'w', encoding='utf-8') as fh:
        fh.write(report(bundle, frame, result))
    MADE.record(bundle, 'check', [bundle.path('check', 'report.md')])
    bundle.log('check', t0, passed=result['passed'], within4=result.get('art', {}).get('share_within_4px'),
               edges_within4=(result.get('art_edges', {}).get('all') or {}).get('share_within_4px'),
               client_shift=shift)
    return result


def _pf(ok):
    return {True: 'pass', False: 'miss', None: 'n/a'}[ok]


def _s(s):
    return f'within 4 px {s["within_4px"]}, p90 {s["p90"]}, beyond 24 px {s["beyond_24px"]}' if s else 'none'


def criteria_md(c):
    """SPEC 13's table for the drawing in zones/.../ (L10 and L13 are the unit test and the owner's review)."""
    out = ['', '## Criteria for the drawing (SPEC 13)', '', '| # | value | pass |', '|---|---|---|']
    a = c.get('L1')
    if a:
        out.append(f'| L1 walls on the art walls | judged at {a["judged_at"]} (best shift {a["shift"]}, quadrants '
                   f'{a["quadrant_shifts"]}, {a.get("quadrants_used")} used, consistent {a["consistent"]}): {_s(a["judged"])}; at zero shift '
                   f'{_s(a["zero"])}; floor IoU {a["iou_zero"]} at zero, {a["iou_shift"]} at the shift | '
                   f'{_pf(a["ok"])} |')
    out.append(f'| L2 drawcheck geometry | failed: {", ".join(c["L2"]["failed"]) or "none"} | {_pf(c["L2"]["ok"])} |')
    out.append(f'| L3 exits | {", ".join(c["L3"]["exits"])}; {"; ".join(c["L3"]["errors"]) or "all touch floor"} | '
               f'{_pf(c["L3"]["ok"])} |')
    out.append(f'| L4 known points | {", ".join(c["L4"]["markers"])}; {"; ".join(c["L4"]["errors"]) or "all inside"} '
               f'| {_pf(c["L4"]["ok"])} |')
    out.append(f'| L5 no roofs | largest spill piece yalm² {c["L5"]["largest_spill_yalm2"]} (max {CR.ROOF_MAX}) | '
               f'{_pf(c["L5"]["ok"])} |')
    out.append(f'| L6 interiors | {c["L6"]["reached"]}/{c["L6"]["sub_areas"]} bakes reach floor, '
               f'{c["L6"]["drawn_shapes"]} interior lines drawn, rooms with 85% of their floor drawn '
               f'{sum(v >= 0.85 for v in c["L6"].get("room_floor_drawn", {}).values())}/'
               f'{len(c["L6"].get("room_floor_drawn", {}))} | {_pf(c["L6"]["ok"])} |')
    out.append('| L7 crossings | ' + '; '.join(f'{r["id"]} ({r["grid"]}) cover {r["cover"]}, hidden {r["hidden"]}, '
                                                f'in walls {r["in_walls"]}' for r in c['L7']['rows'])
               + f' | {_pf(c["L7"]["ok"])} |')
    s = c['L8']
    out.append('| L8 stairs | ' + (s['note'] if 'note' in s else
                                   f'{len(s["flights"])} flights, {sum(f["treads"] for f in s["flights"])} treads '
                                   f'(decorcheck); {"; ".join(s["errors"]) or "on drawn floor, across the rise"}')
               + f' | {_pf(s["ok"])} |')
    h = c['L9']
    out.append('| L9 height reads | ' + (f'{h["ok_walls"]}/{h["walls"]} walls with a rise over climb in order; points '
                                          f'in order at 2 yalm {h["strict"][0]}/{h["strict"][1]}, on terraces '
                                          f'narrower than that {h["near"][0]}/{h["near"][1]}' if 'walls' in h
                                          else h['note']) + f' | {_pf(h["ok"])} |')
    out.append('| L10 hand work survives | unit test G10, and a run with a test path in buildings.art | see report |')
    if 'L11' in c:
        out.append(f'| L11 the agent never saw the art | {"; ".join(c["L11"]["problems"][:5]) or "sandbox verify clean"} '
                   f'| {_pf(c["L11"]["ok"])} |')
    d, a1 = c['L12']['drawing'], c['L12']['attempt_1']
    out.append(f'| L12 simpler than attempt 1 | drawing {d.get("vertices_per_100_yalm")} vertices per 100 yalm, '
               f'{d.get("short_share")} short, {d.get("axis_share")} on the axes; attempt 1 '
               f'{a1.get("vertices_per_100_yalm")}, {a1.get("short_share")}, {a1.get("axis_share")} | '
               f'{_pf(c["L12"]["ok"])} |')
    if 'decor' in c:
        k = c['decor']
        out.append(f'| decorator (SPEC 19) | {k["elements"]} decor elements, {k["labels"]} labels; '
                   f'{"; ".join((k["errors"] + k["sandbox"])[:5]) or "decorcheck and its sandbox clean"} | '
                   f'{_pf(k["ok"])} |')
    out.append('| L13 human review | owner checklist | owner |')
    if a and a.get('miss_regions'):
        out += ['', 'Where L1 misses (grid squares by off-art wall length at the judged shift):', '',
                '| grid | walls | wall px | within 4 px | share of the miss |', '|---|---|---|---|---|']
        out += [f'| {g["grid"]} | {g["walls"]} | {g["px"]} | {g["within_4px"]} | {g["share_of_miss"]} |'
                for g in a['miss_regions']]
    if h.get('misses'):
        out += ['', 'Walls whose sides read out of height order (L9):', '',
                '| wall | level | largest rise yalm | at | in order at 2 yalm | in order, narrow terrace |',
                '|---|---|---|---|---|---|']
        out += [f'| {r["wall"]} | {r["level"]} | {r["dh_max"]} | {r["grid"]} {r["at"]} | {r["strict"][0]}/{r["strict"][1]} '
                f'| {r["near"][0]}/{r["near"][1]} |' for r in h['misses']]
    return out


def _fmt(m, keys=('share_within_4px', 'edge_p90', 'share_beyond_24px', 'iou', 'best_edge_shift')):
    return ' | '.join(str(m.get(k, '')) for k in keys) if m else ' | ' * (len(keys) - 1)


def _g(name, value, target, ok):
    return f'| {name} | {value} | {target} | {ok} |'


def shift_text(client):
    """The G2 value: the client map's shift, or that none stands out, and whether gamemap.json holds another one."""
    shift, recorded = client['best_edge_shift'], client.get('recorded_shift')
    return (f'{shift or "no shift stands out"}'
            + ('' if shift == recorded else f' (gamemap.json records {recorded or "none"}: run refs and brief again)'))


def report(bundle, frame, r):
    p = frame['params']
    lines = [f'# {bundle.map} (zone {frame["zone"]}, map_id {frame["map_id"]}), build step 7, '
             f'{time.strftime("%Y-%m-%d")}', '',
             f'Record: scale {frame["record"]["scale"]}, off {frame["record"]["off_x"]}/{frame["record"]["off_y"]}. '
             f'Theme kind: {p["theme_kind"]}. Reach: {p["reach"]}. Wade: {p["wade"]}. '
             f'Check passed: **{r["passed"]}**.', '']
    e = r.get('art_edges', {})
    ea, eb = e.get('all') or {}, e.get('all at best shift') or {}
    ag = r.get('agent') or {}
    g7 = ag.get('g7', [])
    copied = ag.get('copied') or {}
    lines += ['## Results', '', '| # | value | target | pass |', '|---|---|---|---|',
              _g('G1 edges on the art walls', f'within 4 px {ea.get("share_within_4px")}, p90 {ea.get("edge_p90")}, '
                 f'beyond 24 px {ea.get("share_beyond_24px")} (at the art\'s best shift {r.get("art", {}).get("best_edge_shift")}: '
                 f'{eb.get("share_within_4px")})', '≥ 0.60, ≤ 8, ≤ 0.05',
                 'pass' if ea and ea['share_within_4px'] >= 0.6 and (ea['edge_p90'] or 99) <= 8
                 and ea['share_beyond_24px'] <= 0.05 else 'miss'),
              _g('G2 client-map shift (reported)', shift_text(r['client']), '±4 px', 'not gated'),
              _g('G3 zone lines touch walkable', ', '.join(f'{z["id"]} {z["distance"]}' for z in r['zone_lines']
                                                          if z['tested']), f'≤ {ZONE_SLACK}',
                 'pass' if r['gate']['zone_lines'] else 'FAIL'),
              _g('G4 markers inside', ', '.join(f'{m["marker"]} {m["distance"]}' for m in r['markers']) or 'none',
                 f'≤ {MARKER_SLACK}', 'pass' if r['gate']['markers'] else 'FAIL'),
              _g('G5 walkable outside the art\'s walls', f'{r.get("g5_outside_u2")} m.u.²', 'reviewer', 'review'),
              _g('G6 interiors separate', f'{sum(i["ok"] for i in r["interiors"])}/{len(r["interiors"])} ok',
                 'all', 'pass' if all(i['ok'] for i in r['interiors']) else 'miss'),
              _g('G7 crossings', f'{len(g7)}: ' + ', '.join(f'{o["cover"]} {o["id"]}' for o in g7),
                 'each a level piece', 'pass' if all(o['ok'] for o in g7) else 'agent'),
              _g('G8 R0 render', 'render/R0_L0.png', 'street visible under crossbars', 'review'),
              _g('G10 hand work', 'no map.svg yet' if not ag.get('composed') else f'previous map.svg: .art copied from {", ".join(copied.get("art", [])) or "none"}, '
                 f'layers kept {", ".join(copied.get("layers", [])) or "none"}', 'C14N-equal', 'unit test'),
              _g('G11 findings', f'{len(r["findings"])} answered', '5 items', 'see Findings'), '']
    lines += ['| geometry vs | within 4 px | p90 px | beyond 24 px | IoU | best edge shift |',
              '|---|---|---|---|---|---|']
    if 'art' in r:
        lines.append(f'| art, walkable fill edge ({r["art"]["style"]}) | {_fmt(r["art"])} |')
        lines.append(f'| art, all floor in one union (POC-comparable) | {_fmt(r["art_all_floor"])} |')
        for k, v in e.items():
            if v:
                lines.append(f'| art, edge lines: {k} ({v["px"]} px) | {_fmt(v)} |')
    lines.append(f'| client map, walkable ({r["client"]["style"]}) | {_fmt(r["client"])} |')
    b = r.get('baseline')
    if b:
        lines.append(f'| baseline: {b["source"]} | {_fmt(b)} |')
    t = r['triangles']
    lines += ['', f'Floor triangles in the frame: {t["floor"]}, kept {t["kept"]}, dropped {t["dropped"]} '
                  f'(unreached or under half their samples on reached floor), off frame {t["off_frame"]}.', '',
              '## Levels and pieces', '', '| level | h | area m.u.² | pieces |', '|---|---|---|---|']
    lines += [f'| {lv["level"]} | {lv["h"]} | {lv["area_u2"]} | {lv["pieces"]} |' for lv in r['levels']]
    lines += ['', 'Pieces over 2 m.u.²:', '', '| piece | level | area m.u.² | h | bbox (map units) |',
              '|---|---|---|---|---|']
    lines += [f'| P{pc["piece"]} | {pc["level"]} | {pc["area_u2"]} | {pc["h"]} | {pc["bbox"]} |'
              for pc in r['pieces'] if pc['area_u2'] >= 2]
    lines += ['', '## Overlaps over level 0', '', '| cover | kind | overlap m.u.² | cover m.u.² | h | at |',
              '|---|---|---|---|---|---|']
    lines += [f'| {"P" + str(o["piece"]) if o["cover"] == "piece" else "U" + str(o["component"])} ({o["id"]}) | '
              f'{o["kind"]} | {o["overlap_u2"]} | {o["cover_u2"]} | {o["h"]} | {o["at"]} |' for o in r['overlaps']]
    lines += ['', '## Unreached components', '', '| component | area m.u.² | h | bbox |', '|---|---|---|---|']
    lines += [f'| U{u["component"]} | {u["area_u2"]} | {u["h"]} | {u["bbox"]} |' for u in r['unreached']]
    lines += ['', '## Water', '', '| component | area m.u.² | h | touches in 3D | drawn | guard |',
              '|---|---|---|---|---|---|']
    lines += [f'| W{w["component"]} | {w["area_u2"]} | {w["h"]} | {w["touches"]} | {w["drawn"]} | '
              f'{"WARN" if w["guard"] else ""} |' for w in r['water']]
    lines += ['', '## Interiors (G6)', '', '| sub-area | reached spans | triangles kept | area m.u.² | h | '
                                            '2D overlap with street m.u.² | same floor as street m.u.² | ok |',
                                            '|---|---|---|---|---|---|---|---|']
    lines += [f'| {i["sub_area"]} | {i["reached_spans"]} | {i["kept"]}/{i["triangles"]} | {i["area_u2"]} | {i["h"]} | '
              f'{i["overlap_2d_u2"]} | {i["same_floor_u2"]} | {i["ok"]} |' for i in r['interiors']]
    if r.get('seeds'):
        lines += ['', '## Seeds', '', 'RID boxes that seed the main bake, with the floor they seed (box centre h in '
                  'brackets). Doors that seed no bake, main or sub-area: ' + (', '.join(r['unseeded']) or 'none') + '.'
                  + (f' Fallback: {r["seed_fallback"]}.' if r.get('seed_fallback') else ''), '',
                  ', '.join(f'{sd["id"]} {sd["h"]} ({sd["box_h"]})' for sd in r['seeds'])]
    lines += ['', '## Containment', '', '| what | at (map units) | distance | ok |', '|---|---|---|---|']
    lines += [f'| zone line {z["id"]} → {z["link"] or "-"} (floor map_id {z["floor_map_id"]}) | {z["at"]} | '
              f'{z["distance"]} | {z["ok"] if z["tested"] else "other floor"} |' for z in r['zone_lines']]
    lines += [f'| marker {m["marker"]} | {m["at"]} | {m["distance"]} | {m["ok"]} |' for m in r['markers']]
    lines += ['', '## Edges', '', f'Inner edge length (map units): {r["inner_edges_u"]}.', '',
              '| kind/side/class | length (map units) |', '|---|---|']
    lines += [f'| {k} | {v} |' for k, v in r['edge_lengths'].items()]
    if r.get('cuts') is not None:
        c = r['cuts']
        lines += ['', '## Doors and exits', '',
                  f'Door cuts: {len(c["doors_cut"])} of {c["doors"]} doors, {c["door_u"]} map units. '
                  f'Doors with no cut: {", ".join(c["doors_uncut"]) or "none"}. '
                  f'Exit cuts: {", ".join(f"{k} {v}" for k, v in c["exits_cut"].items()) or "none"} (map units). '
                  f'Exits with no cut: {", ".join(c["exits_uncut"]) or "none"}.']
    if r.get('ornaments'):
        lines += ['', '## Exit ornaments', '', '| id | link | style | angle | anchor (map units) |', '|---|---|---|---|---|']
        lines += [f'| {o["id"]} | {o["link"]} | {o["style"]} | {o["angle"]} | {o["at"]} |' for o in r['ornaments']]
    if ag.get('composed'):
        t = ag.get('tone') or {}
        lines += ['', '## Compose', '', f'Tone regions {t.get("regions")}, ramps on flights {t.get("ramps")}, regions in '
                  f'isobands {t.get("isoband_regions")}, shapes {t.get("shapes")}. '
                  f'Hidden ids that point at nothing: {", ".join(ag["hidden_missing"]) or "none"}.']
    if r.get('criteria'):
        lines += criteria_md(r['criteria'])
    lines += ['', '## Findings', '']
    lines += [f'- **{k}**: {v}' for k, v in r['findings'].items()] or ['None recorded in the status files.']
    lines += ['', '## Gate', '', '| check | result | enforced |', '|---|---|---|']
    lines += [f'| {k} | {v} | {k in r["gate_enforced"]} |' for k, v in r['gate'].items()]
    if r['svg_missing_ids']:
        lines += ['', f'Missing SVG ids: {", ".join(r["svg_missing_ids"])}']
    if r.get('accepted'):                         # what the coordinator let through (SPEC 22.7)
        from .review import accepted_lines
        lines += ['', '## Failures the coordinator accepted', ''] + accepted_lines(r['accepted'])
    lines += ['', 'Images: `overlay.png` (walkable red, interiors blue, water green), `diff.png` (grey both, red '
                  'geometry only, blue art only, black art walls), `structure.png` and `structure_r0.png` (levels '
                  'red/blue/purple, unreached grey, water cyan, inner edges green, hidden edges orange dashed, RID '
                  'boxes: z orange, doors black, m green), `../render/R0_*.png`, and map.png beside map.svg once composed.', '']
    return '\n'.join(lines)
