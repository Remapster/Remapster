"""The `candidates` stage (SPEC.md 6.10): the shapes the styling agent can give a class, with stable ids.

Sources: holes in the walkable pieces (pillars, planters, fountains, buildings standing in a square), unreached
components (roofs, crossbars, out-of-reach platforms, neighbouring districts), level-1+ pieces (walkways and
crossbars), interiors (one per sub-area), water features, stair regions (`stairs`, kind `flight` here), and the edge segments (ids and default
classes only; they are not drawn as labelled shapes).

Writes agent/candidates.geojson, agent/candidates.png (the level-0 render and the art side by side, candidates
outlined and labelled) and agent/brief.md (counts, levels, pieces, the label -> id table, unexplained RID records
and what the last check found on the bare geometry).
"""
import json
import os
import time

import shapely
from PIL import Image, ImageDraw, ImageFont
from shapely.geometry import Polygon

from . import structure as ST
from .bundle import feature, polygons, stable_id

MIN_HOLE = 1.0            # m.u.^2: smaller holes in a piece are specks, not candidates
CLASSES = os.path.join(os.path.dirname(__file__), 'agent', 'classes.json')
KINDS = ('hole', 'unreached', 'piece', 'interior', 'water', 'flight')
PREFIX = {'hole': 'H', 'unreached': 'U', 'piece': 'P', 'interior': 'I', 'water': 'W', 'flight': 'F'}
DEFAULT_CLASS = {'piece': 'walkway', 'interior': 'interior', 'water': 'water'}
COLOURS = {'hole': (200, 0, 160), 'unreached': (90, 90, 90), 'piece': (0, 90, 220), 'interior': (0, 150, 60),
           'water': (0, 170, 200), 'flight': (230, 110, 0)}


def load_classes():
    with open(CLASSES) as fh:
        return json.load(fh)


def holes(feats, min_area=MIN_HOLE):
    """(level, piece, hole polygon) for every hole of a walkable piece at least min_area big."""
    out = []
    for f in feats:
        p = f['properties']
        if p['kind'] != 'walkable':
            continue
        for poly in polygons(f['geometry']):
            for ring in poly.interiors:
                h = Polygon(ring)
                if h.area >= min_area:
                    out.append((p['level'], p.get('piece'), h))
    return out


def collect(feats, edges, stairs):
    """The candidate features, unlabelled, in a fixed order: kind, then area (largest first), then id."""
    crossing = {o['id']: o['kind'] for o in ST.overlaps(feats, edges)}
    out = []
    seen = set()
    for lev, piece, h in holes(feats):
        fid = stable_id('hole', lev, h)
        if fid in seen:
            continue
        seen.add(fid)
        out.append(feature(fid, 'hole', h, level=lev, piece=piece))
    for f in feats:
        p = f['properties']
        if p['kind'] == 'unreached':
            out.append(feature(f['id'], 'unreached', f['geometry'], level=0, h=p.get('h'), component=p.get('component'),
                               over_street=crossing.get(f['id'])))
        elif p['kind'] == 'walkable' and p['level'] > 0:
            out.append(feature(f['id'], 'piece', f['geometry'], level=p['level'], h=p.get('h'), piece=p.get('piece'),
                               over_street=crossing.get(f['id'])))
        elif p['kind'] == 'water':
            out.append(feature(f['id'], 'water', f['geometry'], level=p.get('level', 0), h=p.get('h'),
                               component=p.get('component')))
    by_sa = {}
    for f in feats:
        if f['properties']['kind'] == 'interior':
            by_sa.setdefault(f['properties']['sub_area'], []).append(f)
    for sa, fs in sorted(by_sa.items()):
        out.append(feature(f'interior.{sa}', 'interior', shapely.union_all([f['geometry'] for f in fs]), level=0,
                           sub_area=sa, h=fs[0]['properties'].get('h')))
    for f in stairs:
        p = f['properties']
        out.append(feature(f['id'], 'flight', f['geometry'], level=p['level'], treads=p['treads'], up=p['up'],
                           direction=p['direction'], tread_yalm=p['tread_yalm'], signal=p['signal'], score=p['score']))
    rank = {k: i for i, k in enumerate(KINDS)}
    out.sort(key=lambda f: (rank[f['properties']['kind']], -round(f['geometry'].area, 3), f['id']))
    counters = {}
    for f in out:
        p = f['properties']
        counters[p['kind']] = counters.get(p['kind'], 0) + 1
        p['label'] = f'{PREFIX[p["kind"]]}{counters[p["kind"]]}'
        p['area_u2'] = round(f['geometry'].area, 1)
        p['bbox'] = [round(v, 1) for v in f['geometry'].bounds]
        p['default_class'] = DEFAULT_CLASS.get(p['kind'])
        p['allowed'] = allowed_classes(p['kind'])
    for e in edges:
        p = e['properties']
        out.append(feature(e['id'], 'edge', e['geometry'], level=p['level'], side=p.get('side'),
                           edge_kind=p['kind'], default_class=p['line_class']))
    return out


def flight_note(p):
    """A stair region in the brief: its treads, climb, signal and score, for the agent to confirm (SPEC 8)."""
    up = f'up {p["up"]}°' if p['up'] is not None else f'flat, across {p["direction"]}°'
    return f'{p["treads"]} treads of {p["tread_yalm"]} yalm, {up}, {p["signal"]} {p["score"]}'


def allowed_classes(kind, classes=None):
    if kind == 'flight':
        return []                                        # flights take a stencil, not a class
    classes = classes or load_classes()['classes']
    return sorted(c for c, d in classes.items() if kind in d['for'])


# ---- image ----------------------------------------------------------------------------------------------------------

def font(size):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:                                    # Pillow < 10.1
        return ImageFont.load_default()


def panel(img, cands, box, k, size):
    x0, y0, x1, y1 = box
    im = img.crop((int(x0 * k), int(y0 * k), int(x1 * k), int(y1 * k))).convert('RGB')
    d = ImageDraw.Draw(im, 'RGBA')
    f = font(size)
    T = lambda pt: ((pt[0] - x0) * k, (pt[1] - y0) * k)                   # noqa: E731
    for c in cands:
        p = c['properties']
        col = COLOURS[p['kind']]
        for poly in polygons(c['geometry']):
            d.line([T(q) for q in poly.exterior.coords], fill=col + (255,), width=2)
    for c in cands:
        p = c['properties']
        pt = c['geometry'].representative_point()
        x, y = T((pt.x, pt.y))
        tb = d.textbbox((x, y), p['label'], font=f, anchor='mm')
        d.rectangle((tb[0] - 2, tb[1] - 1, tb[2] + 2, tb[3] + 1), fill=(255, 255, 255, 200))
        d.text((x, y), p['label'], fill=COLOURS[p['kind']] + (255,), font=f, anchor='mm')
    return im


def write_image(bundle, frame, cands, feats, path):
    """Two panels: the level-0 render (or the art when there is no render) and the art, cropped to the geometry."""
    shapes = [c['geometry'] for c in cands] + [f['geometry'] for f in feats if f['properties']['kind'] == 'walkable']
    if not shapes:
        return None
    x0, y0, x1, y1 = shapely.union_all([s.envelope for s in shapes]).bounds
    m = 8
    box = (max(0, x0 - m), max(0, y0 - m), min(512, x1 + m), min(512, y1 + m))
    grid = frame['grid']
    k = grid / 512.0
    imgs = []
    for parts in (('render', 'R0_L0.png'), ('ref', 'art.png')):
        if bundle.exists(*parts):
            imgs.append(Image.open(bundle.path(*parts)).convert('RGB').resize((grid, grid)))
    if not imgs:
        return None
    size = max(10, int(3.0 * k))
    panels = [panel(im, cands, box, k, size) for im in imgs]
    w = sum(p.width for p in panels) + 8 * (len(panels) - 1)
    out = Image.new('RGB', (w, panels[0].height), (255, 255, 255))
    x = 0
    for p in panels:
        out.paste(p, (x, 0))
        x += p.width + 8
    out.save(path)
    return path


# ---- brief ----------------------------------------------------------------------------------------------------------

def unexplained(bundle):
    """RID records the brief should name: zone lines that are neither a departure, an arrival nor a Mog House
    entrance, unresolved links, events and lifts."""
    if not bundle.exists('geometry', 'features.geojson'):
        return []
    out = []
    for f in bundle.read_features('geometry', 'features.geojson'):
        p = f['properties']
        c = f['geometry'].centroid
        at = [round(c.x, 1), round(c.y, 1)]
        if p['kind'] == 'zone_line' and (p['role'] == 'internal' or (p['role'] == 'departure'
                                                                     and p.get('dest_zone') is None)):
            out.append(f'{p["rid"]} (zone line, {p["role"]}, link {p.get("dest_box")}) at {at}')
        elif p['kind'] in ('event', 'lift'):
            out.append(f'{p["rid"]} ({p["kind"]}, {p["size"][0]} x {p["size"][2]} yalm, h {p["world"][2]}) at {at}')
    return out


def check_lines(bundle):
    """The G rows of the last check, if one ran: what the check found on the bare geometry."""
    p = bundle.path('check', 'report.md')
    if not os.path.exists(p):
        return ['No check has run yet.']
    with open(p) as fh:
        return [ln.rstrip() for ln in fh if ln.startswith('| G')]


def brief(bundle, frame, cands, summary):
    by = {}
    for c in cands:
        by.setdefault(c['properties']['kind'], []).append(c)
    n = sum(len(v) for k, v in by.items() if k != 'edge')
    lines = [f'# {bundle.map} brief: candidates for the styling agent', '',
             f'Zone {frame["zone"]}, map_id {frame["map_id"]}, theme kind {frame["params"]["theme_kind"]}. '
             f'Read `tools/mapgen/agent/PROMPT.md` first.', '',
             f'**{n} candidates**: ' + ', '.join(f'{len(by.get(k, []))} {k}' for k in KINDS) +
             f'; plus {len(by.get("edge", []))} edge segments (ids and default line classes in `candidates.geojson`, '
             f'not labelled in the image).', '',
             '## Levels', '', '| level | h | area m.u.² | pieces |', '|---|---|---|---|']
    lines += [f'| {lv["level"]} | {lv["h"]} | {lv["area_u2"]} | {lv["pieces"]} |' for lv in frame.get('levels', [])]
    lines += ['', '## Candidates', '',
              'Labels are in `candidates.png`; write decisions against the id. Over street: `crossing` means level-0 '
              'edges lie under both ends (a bridge or crossbar), `overhang` one end.', '',
              '| label | id | kind | area m.u.² | h | over street | default | allowed classes | bbox |',
              '|---|---|---|---|---|---|---|---|---|']
    for k in KINDS:
        for c in by.get(k, []):
            p = c['properties']
            extra = p.get('sub_area') or (flight_note(p) if k == 'flight' else '')
            lines.append(f'| {p["label"]} | `{c["id"]}` | {k}{" " + str(extra) if extra else ""} | {p["area_u2"]} | '
                         f'{p.get("h") or ""} | {p.get("over_street") or ""} | {p.get("default_class") or "-"} | '
                         f'{", ".join(p["allowed"]) or "stencil"} | {p["bbox"]} |')
    water = summary.get('water', [])
    if water:
        lines += ['', '## Water not in the geometry', '',
                  'Water components that touch no reached floor are left out of the geometry (SPEC 6.4); they are '
                  'listed so the agent knows what the art may show:', '']
        lines += [f'- component {w["component"]}: {w["area_u2"]} m.u.², h {w["h"]}, bbox {w["bbox"]}'
                  for w in water if not w.get('touches')]
    lines += ['', '## Unexplained records', '']
    lines += [f'- {u}' for u in unexplained(bundle)] or ['None.']
    lines += ['', '## Last check on the bare geometry', ''] + check_lines(bundle)
    return '\n'.join(lines) + '\n'


def build(bundle):
    t0 = time.time()
    frame = bundle.frame()
    feats = bundle.read_features('geometry', 'walkable.geojson')
    edges = bundle.read_features('geometry', 'edges.geojson')
    stairs = bundle.read_features('geometry', 'stairs.geojson') if bundle.exists('geometry', 'stairs.geojson') else []
    cands = collect(feats, edges, stairs)
    bundle.write_features(cands, 'agent', 'candidates.geojson')
    labelled = [c for c in cands if c['properties']['kind'] != 'edge']
    write_image(bundle, frame, labelled, feats, bundle.path('agent', 'candidates.png'))
    summary = bundle.read_json('geometry', 'summary.json')
    with open(bundle.path('agent', 'brief.md'), 'w') as fh:
        fh.write(brief(bundle, frame, cands, summary))
    counts = {k: sum(1 for c in cands if c['properties']['kind'] == k) for k in KINDS + ('edge',)}
    bundle.log('candidates', t0, candidates=len(labelled), **counts)
    return cands


def candidate_ids(bundle):
    """Every id a style file may refer to: candidates (with edges) and flights."""
    if not bundle.exists('agent', 'candidates.geojson'):
        return set()
    return {c['id'] for c in bundle.read_features('agent', 'candidates.geojson')}


def area_share(geom, other):
    """Share of geom's area that lies in other."""
    a = geom.area
    return float(geom.intersection(other).area / a) if a > 0 else 0.0

