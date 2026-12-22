"""The `features` stage (SPEC.md 6.6): RID boxes and markers as map features, plus the exit ornaments.

Writes geometry/features.geojson: one feature per RID box on this map, with its projected oriented rectangle, world
centre and kind (door `_`, zone_line `z`, sub_area `m`, lift `@`, event `e`). A zone line carries its destination
(the zone that holds its linked box), `role` departure, arrival or residential, and for departures the exit
direction. Hand-placed and generated markers become `marker` points; where both exist the hand-placed one wins
(owner's rule) and notes the generated one it replaced.

Exit ornaments go into the `generated` section of zones/<zone>/<id>/ornaments.json (docs/ornaments/format.md): one
`exit.zone_line` per destination cluster, one `exit.residential` per Mog House cluster, and one `exit.passage_stub`
per departure box. `manual` and `overrides` are never touched; override ids the run no longer makes are listed in
`generator.orphans`.
"""
import json
import math
import os
import re
import time
import weakref
from dataclasses import dataclass

import numpy as np
from shapely.geometry import Point, Polygon

from tools.gatherers.gatherers import RidLinks

from . import collision
from .bundle import feature, zone_dir
from .frame import project, remapster_entry, zone_doc
from .params import TOWNS, settings_path

KINDS = {'_': 'door', 'z': 'zone_line', 'm': 'sub_area', '@': 'lift', 'e': 'event'}
RESIDENTIAL = re.compile(r'^zm[rs]')
CLUSTER_U = 40.0          # map units: zone lines to one destination closer than this share a label (rules file)
LABEL_DIST = 48.0         # map units from the anchor to the label centre
ARROW_GAP, ARROW_LEN = 23.0, 21.0
LABEL_WRAP = 80.0
GRID_FRAME = (16.0, 496.0)  # map units: the grid's frame (64 to 1984 px), draw.grid_lines; a label's text stays inside
FRAME_MARGIN = 1.0          # map units (4 px) a label's text keeps inside the frame (2026-12-21; svgq's FRAME_MARGIN)
TEXT_EM, TEXT_PAD = 0.6, 0.5    # font sizes a glyph, on the safe side (svgq has each letter), and a margin (map units)
MARKER_PAIR_PX = 250      # 2048 px: a generated marker this close to a hand-placed one of its family is the same one
ORNAMENTS = 'ornaments.json'          # in the map's folder of zones/
GENERATED = 'addons/remapster/metadata/generated/markers'


def ornaments_path(bundle, repo='.'):
    """The map's committed ornament file, for the maps that have one."""
    return os.path.join(zone_dir(bundle.map, repo), ORNAMENTS)

_links = weakref.WeakKeyDictionary()


def rid_links(client):
    """RidLinks over every zone, cached per client (about 0.3 s)."""
    if client not in _links:
        _links[client] = RidLinks(client)
    return _links[client]


# ---- geometry -----------------------------------------------------------------------------------------------------

def box_axes(b):
    """World unit vectors of a RID box's local x and n axes. RID boxes turn about the client's down axis, so about
    up the angle is -rot_y (as reach.Box)."""
    a = -b.rot_y
    return (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))


def box_world_polygon(b, grow_x=0.0, grow_n=0.0):
    """Footprint corners in world (x, n), each local half-size grown by the given yalms."""
    (ux, un), (vx, vn) = box_axes(b)
    hw, hd = b.size[0] / 2 + grow_x, b.size[2] / 2 + grow_n
    return [(b.x + dx * ux + dn * vx, b.north + dx * un + dn * vn)
            for dx, dn in ((-hw, -hd), (hw, -hd), (hw, hd), (-hw, hd))]


def box_map_polygon(frame, b, grow_x=0.0, grow_n=0.0):
    return Polygon([project(frame, x, n) for x, n in box_world_polygon(b, grow_x, grow_n)])


def map_angle(dx, dn):
    """World direction (east, north) as a map angle in degrees: 0 east, 90 down the map (south), clockwise."""
    return math.degrees(math.atan2(-dn, dx)) % 360


def exit_direction(b, inside):
    """Unit world vector out through a departure box: its thin local axis, pointing away from `inside` (x, n), the
    arrival box or the walkable floor."""
    (ux, un), (vx, vn) = box_axes(b)
    ax = (ux, un) if b.size[0] <= b.size[2] else (vx, vn)
    sign = 1.0 if (b.x - inside[0]) * ax[0] + (b.north - inside[1]) * ax[1] >= 0 else -1.0
    return ax[0] * sign, ax[1] * sign


def cluster(items, radius):
    """Single-link clusters of (map point, payload)."""
    groups = []
    for it in items:
        near = [g for g in groups if any(Point(it[0]).distance(Point(q[0])) < radius for q in g)]
        groups = [g for g in groups if g not in near] + [[it] + [q for g in near for q in g]]
    return groups



# ---- edge cuts (SPEC 6.4 step 6) -----------------------------------------------------------------------------------

DOOR_REACH = 1.0          # yalms the door cut reaches either side of the 0.2-yalm door plane
EXIT_REACH = 1.5          # yalms the exit cut reaches beyond a zone-line box's thin sides
EXIT_WIDEN = 0.5          # yalms added to the exit's width
ALONG_DEG = 45.0          # a cut keeps only line parts within this angle of the opening's width axis


@dataclass(frozen=True)
class Cut:
    kind: str             # door | exit
    rid: str
    poly: Polygon         # map units
    axis: tuple           # unit map vector along the opening's width
    h_range: tuple        # floor heights (yalms) a cut line must lie at


def cuts_from_features(frame, feats, climb):
    """Door cuts from every `_` box, exit cuts from every departure or residential zone line."""
    out = []
    for f in feats:
        p = f['properties']
        if p['kind'] == 'door':
            kind, gx, gn = 'door', 0.0, DOOR_REACH
        elif p['kind'] == 'zone_line' and p.get('role') in ('departure', 'residential'):
            kind = 'exit'
            thin_x = p['size'][0] <= p['size'][2]
            gx, gn = (EXIT_REACH, EXIT_WIDEN) if thin_x else (EXIT_WIDEN, EXIT_REACH)
        else:
            continue
        x, n, h = p['world']
        sx, sh, sn = p['size']
        a = p['rot']
        ux, un = math.cos(a), math.sin(a)
        vx, vn = -un, ux
        hw, hd = sx / 2 + gx, sn / 2 + gn
        corners = [(x + dx * ux + dn * vx, n + dx * un + dn * vn) for dx, dn in ((-hw, -hd), (hw, -hd), (hw, hd), (-hw, hd))]
        poly = Polygon([project(frame, cx, cn) for cx, cn in corners])
        wide = (ux, un) if sx >= sn else (vx, vn)          # width axis in world, to map (u right, v down)
        axis = (wide[0], -wide[1])
        floor = h - sh / 2
        out.append(Cut(kind, p['rid'], poly, axis, (floor - climb - 0.5, floor + max(climb + 0.5, sh - 2.0))))
    return out


def along(part, axis, max_deg=ALONG_DEG):
    """True when a line part runs within max_deg of the axis (either way)."""
    (x0, y0), (x1, y1) = part.coords[0], part.coords[-1]
    d = math.hypot(x1 - x0, y1 - y0)
    if d < 1e-9:
        return False
    return abs((x1 - x0) * axis[0] + (y1 - y0) * axis[1]) / d >= math.cos(math.radians(max_deg))

# ---- markers ------------------------------------------------------------------------------------------------------

def family(key):
    """Marker family for the hand-placed-wins merge: every zone-line key is one family, `homepoint_2` is `homepoint`."""
    if key.startswith('zone'):
        return 'zone'
    return re.sub(r'_\d+$', '', key)


def merge_markers(hand, gen):
    """Hand-placed markers win: a generated marker of the same family within MARKER_PAIR_PX of a hand-placed one is
    dropped and its ref noted on the hand-placed one. Inputs are lists of dicts with marker, x, y (2048 px)."""
    out = [dict(m, origin='hand') for m in hand]
    used = set()
    for g in gen:
        best, bd = None, MARKER_PAIR_PX
        for k, h in enumerate(out):
            if k in used or family(h['marker']) != family(g['marker']):
                continue
            if h.get('zone') is not None and g.get('zone') is not None and h['zone'] != g['zone']:
                continue
            d = math.hypot(h['x'] - g['x'], h['y'] - g['y'])
            if d <= bd:
                best, bd = k, d
        if best is None:
            out.append(dict(g, origin='generated'))
        else:
            used.add(best)
            out[best]['replaces'] = g.get('ref') or g['marker']
    return out


def load_markers(frame, repo='.'):
    entry = remapster_entry(frame, repo)
    if not entry:
        return [], 2048
    hand = [m for m in entry.get('markers') or () if 'x' in m and 'y' in m]
    gp = os.path.join(repo, GENERATED, f'{frame["zone"]}.json')
    gen = []
    if os.path.exists(gp):
        with open(gp, encoding='utf-8') as fh:
            maps = json.load(fh).get('maps', [])
        if len(maps) >= frame['remapster_map']:
            gen = maps[frame['remapster_map'] - 1].get('markers', [])
    size = entry.get('width', 2048)
    return merge_markers(hand, gen), size


# ---- features -----------------------------------------------------------------------------------------------------

def on_map(frame, b, tris, floor):
    """A box belongs to this map when its centre projects onto the image and, on multi-map zones, the floor under
    it has this map's map_id (check.box_map_id's rule)."""
    u, v = project(frame, b.x, b.north)
    if not (0 <= u <= 512 and 0 <= v <= 512):
        return False
    if tris is None:
        return True
    from .check import box_map_id
    mid = box_map_id(tris, floor, b)
    return mid is None or mid == frame['map_id']


def zone_line_props(b, boxes, links):
    """Role and destination of a zone-line box."""
    if not b.link:
        return {'role': 'arrival'}
    t = links.resolve(b.link)
    if t is None:
        return {'role': 'departure', 'dest_zone': None, 'dest_box': b.link}
    if t.zone == b.zone:
        role = 'residential' if RESIDENTIAL.match(b.id) else 'internal'
        return {'role': role, 'dest_zone': t.zone, 'dest_box': t.id}
    return {'role': 'departure', 'dest_zone': t.zone, 'dest_box': t.id}


def build(bundle, client, repo='.', write_repo=True):
    t0 = time.time()
    frame = bundle.frame()
    tris = floor = None
    multi = len(client.map_records().get(frame['zone'], [])) > 1
    if multi and bundle.exists('collision.npz'):
        from .walkable import floor_mask
        tris = collision.load(bundle.path('collision.npz'))
        floor = floor_mask(tris, frame['params'])
    links = rid_links(client)
    boxes = [b for b in client.rid_boxes(frame['zone']) if b.id[:1] in KINDS and on_map(frame, b, tris, floor)]
    arrivals = [b for b in boxes if b.id[:1] == 'z' and not b.link]
    floor_xy = reached_floor(bundle)
    feats = []
    for b in boxes:
        kind = KINDS[b.id[:1]]
        props = {'rid': b.id, 'world': [round(b.x, 3), round(b.north, 3), round(-b.height, 3)],
                 'size': [round(v, 3) for v in b.size], 'rot': round(-b.rot_y, 4)}
        if kind == 'zone_line':
            props.update(zone_line_props(b, boxes, links))
            if props['role'] != 'arrival':
                d = exit_direction(b, inside_point(b, arrivals, floor_xy, frame))
                props['dir'] = [round(d[0], 4), round(d[1], 4)]
                props['angle'] = round(map_angle(*d), 1)
        elif kind == 'sub_area':
            props['param'] = b.param
        feats.append(feature(f'{kind}.{b.id}', kind, box_map_polygon(frame, b), **props))
    markers, size = load_markers(frame, repo)
    for k, m in enumerate(markers):
        p = Point(m['x'] * 512 / size, m['y'] * 512 / size)
        props = {'marker': m['marker'], 'origin': m['origin']}
        if m.get('replaces'):
            props['replaces'] = m['replaces']
        if m.get('zone') is not None:
            props['zone'] = m['zone']
        feats.append(feature(f'marker.{m["origin"]}.{m["marker"]}.{k}', 'marker', p, **props))
    bundle.write_features(feats, 'geometry', 'features.geojson')
    orn = write_ornaments(bundle, frame, feats, client, repo, write_repo)
    counts = {}
    for f in feats:
        counts[f['properties']['kind']] = counts.get(f['properties']['kind'], 0) + 1
    bundle.log('features', t0, ornaments=len(orn), **counts)
    return feats


def frame_centre_world(frame):
    """World (x, n) of the map image centre: the last fallback inside point of an exit."""
    s = frame['s']
    return ((256 + frame['record']['off_x']) / s, -(256 + frame['record']['off_y']) / s)


def reached_floor(bundle):
    """World (x, n) of the main bake's reached spans, or None before `reach` has run."""
    if not (bundle.exists('nav', 'reach.npz') and bundle.exists('nav', 'main.spans.npz')):
        return None
    from . import bake, reach
    s = bake.load_spans(bundle.path('nav', 'main.spans.npz'))
    r = reach.load(bundle)['main_reached']
    x, n = reach.centres(s)
    return np.stack([x[r], n[r]], axis=1)


def inside_point(b, arrivals, floor_xy, frame, near_arrival=8.0, reach_r=3.0):
    """A point on the walkable side of a departure box: its arrival box when one lies within near_arrival yalms
    (the client puts the player there), else the mean of the reached floor within the box's radius + reach_r,
    else the map centre."""
    near = min(arrivals, key=lambda a: math.hypot(a.x - b.x, a.north - b.north), default=None)
    if near is not None and math.hypot(near.x - b.x, near.north - b.north) < near_arrival:
        return near.x, near.north
    if floor_xy is not None and len(floor_xy):
        r = math.hypot(b.size[0], b.size[2]) / 2 + reach_r
        d = np.hypot(floor_xy[:, 0] - b.x, floor_xy[:, 1] - b.north)
        if (d <= r).any():
            m = floor_xy[d <= r].mean(axis=0)
            return float(m[0]), float(m[1])
    return frame_centre_world(frame)


# ---- ornaments ----------------------------------------------------------------------------------------------------

def zone_kind(zone, client):
    if zone in TOWNS:
        return 'town'
    return 'dungeon' if len(client.map_records().get(zone, [])) >= 3 else 'field'


def exit_style(src_kind, dst_kind):
    if src_kind == 'town':
        return 'label.exit.city' if dst_kind == 'town' else 'label.exit.field'
    return 'label.exit'


def label_block(angle, text, sub=None):
    a = math.radians(angle)
    dx, dy = math.cos(a), math.sin(a)
    label = {'text': text, 'offset': [round(LABEL_DIST * dx, 1), round(LABEL_DIST * dy, 1)],
             'align': 'left' if dx > 0.38 else ('right' if dx < -0.38 else 'center'),
             'valign': 'top' if dy > 0.38 else ('bottom' if dy < -0.38 else 'middle'), 'wrap': LABEL_WRAP}
    if sub is not None:
        label['sub'] = sub
    return label


def label_in_frame(o, frame, tokens, zone_name):
    """The ornament with its label's offset moved, the least it can be, so its text block (draw.label_layout) lies
    inside the grid frame (GRID_FRAME): the fixed offset along the exit's angle puts some past it (230's Residential
    Area ran to x = 2046 px). The arrow stays at the anchor. Labels the decorator places (labels.json) replace these."""
    from . import draw as D
    lay = D.label_layout(o, frame, tokens, zone_name)
    if lay is None:
        return o
    lo, hi = GRID_FRAME[0] + FRAME_MARGIN, GRID_FRAME[1] - FRAME_MARGIN
    x0, y0, x1, y1 = lay['box']
    grow = (x1 - x0) * (TEXT_EM / D.GLYPH_EM - 1)     # the real text runs wider than compose's average, away from its
    x0, x1 = {'start': (x0, x1 + grow), 'end': (x0 - grow, x1)}.get(lay.get('anchor'), (x0 - grow / 2, x1 + grow / 2))
    x0, x1 = x0 - TEXT_PAD, x1 + TEXT_PAD             # anchor, as svgq's text_shape
    shift = [lo - a if a < lo else (hi - b if b > hi else 0.0) for a, b in ((x0, x1), (y0, y1))]
    if any(shift):
        lb = o['label']
        dx, dy = lb.get('offset', [0.0, 0.0])
        lb['offset'] = [round(dx + shift[0], 1), round(dy + shift[1], 1)]
    return o


def world_anchor(props):
    x, n, h = props['world']
    return {'world': {'x': round(x, 2), 'y': round(n, 2), 'z': round(-h, 2)}}   # Windower axes: z is client height


def mean_angle(angles):
    x = sum(math.cos(math.radians(a)) for a in angles)
    y = sum(math.sin(math.radians(a)) for a in angles)
    return round(math.degrees(math.atan2(y, x)) % 360, 1)


def exit_ornaments(frame, feats, client, repo='.'):
    """The generated exit ornaments (rules exit.zone_line, exit.residential, exit.passage_stub)."""
    zl = [f for f in feats if f['properties']['kind'] == 'zone_line' and 'angle' in f['properties']]
    src_kind = frame['params']['theme_kind']
    out = []
    by_dest = {}
    for f in zl:
        p = f['properties']
        if p['role'] == 'departure' and p.get('dest_zone') is not None:
            by_dest.setdefault(p['dest_zone'], []).append(f)
    for dest, fs in sorted(by_dest.items()):
        for g in cluster([(f['geometry'].centroid, f) for f in fs], CLUSTER_U):
            first = min((f for _, f in g), key=lambda f: f['properties']['rid'])
            p = first['properties']
            angle = mean_angle([f['properties']['angle'] for _, f in g])
            n_maps = len(zone_doc(dest, repo).get('maps', []))
            sub = {'key': 'map.link.sub', 'args': {'n': 1}} if n_maps > 1 else None
            ref = ', '.join(sorted(f'{f["properties"]["rid"]}>{f["properties"]["dest_box"]}' for _, f in g))
            out.append({
                'id': f'exit.zone_line:{p["rid"]}', 'type': 'exit',
                'source': {'kind': 'generated', 'rule': 'exit.zone_line', 'key': f'rid:{ref}', 'confidence': 'high'},
                'anchor': world_anchor(p), 'link': {'zone': dest},
                'label': label_block(angle, {'key': 'zone.name', 'args': {'zone': dest}}, sub),
                'arrow': {'angle': angle, 'length': ARROW_LEN, 'gap': ARROW_GAP},
                'style': exit_style(src_kind, zone_kind(dest, client)),
            })
            if sub is not None:
                out[-1]['comment'] = 'Arrival map number not resolved yet: check sub.args.n.'
    res = [f for f in zl if f['properties']['role'] == 'residential']
    for g in cluster([(f['geometry'].centroid, f) for f in res], CLUSTER_U):
        first = min((f for _, f in g), key=lambda f: f['properties']['rid'])
        p = first['properties']
        angle = mean_angle([f['properties']['angle'] for _, f in g])
        out.append({
            'id': f'exit.residential:{p["rid"]}', 'type': 'exit',
            'source': {'kind': 'generated', 'rule': 'exit.residential', 'key': f'rid:{p["rid"]}', 'confidence': 'high'},
            'anchor': world_anchor(p),
            'label': label_block(angle, {'key': 'exit.residential'}),
            'arrow': {'angle': angle, 'length': ARROW_LEN, 'gap': ARROW_GAP},
            'style': 'label.exit.residential',
        })
    for f in sorted(zl, key=lambda f: f['properties']['rid']):
        p = f['properties']
        if p['role'] not in ('departure', 'residential'):
            continue
        out.append({'id': f'exit.passage_stub:{p["rid"]}', 'type': 'passage_stub',
                    'source': {'kind': 'generated', 'rule': 'exit.passage_stub', 'key': f'rid:{p["rid"]}'},
                    'anchor': world_anchor(p), 'angle': p['angle']})
    from .compose import load_tokens, zone_namer
    tokens, name = load_tokens(repo), zone_namer(repo)
    return [label_in_frame(o, frame, tokens, name) if o.get('label') else o for o in out]


def write_ornaments(bundle, frame, feats, client, repo='.', write_repo=True):
    """The exit ornaments into the map's ornament file (see save_ornaments)."""
    gen = exit_ornaments(frame, feats, client, repo)
    save_ornaments(bundle, frame, gen, client.tables_date, repo, write_repo)
    return gen


def save_ornaments(bundle, frame, gen, client_date, repo='.', write_repo=True):
    """Rewrite the `generated` section of the map's ornament file; keep `manual` and `overrides`, and list override
    ids the run no longer makes in `generator.orphans`. The committed file, zones/<zone>/<id>/ornaments.json, is written
    only for maps with a settings file (maps being generated, 245 today) or an ornament file already; every map gets
    the bundle copy ornaments.json, so regress never writes into the repo for the other maps."""
    path = ornaments_path(bundle, repo)
    committed = write_repo and (os.path.exists(path) or os.path.exists(settings_path(bundle.map, repo)))
    if os.path.exists(path):
        with open(path, encoding='utf-8') as fh:
            doc = json.load(fh)
    else:
        r = frame['record']
        doc = {'format': 'remapster-ornaments/1', 'zone': frame['zone'], 'map': frame['remapster_map'],
               'map_id': frame['map_id'], 'projection': {'scale': r['scale'], 'off_x': r['off_x'], 'off_y': r['off_y']},
               'theme': zone_doc(frame['zone'], repo).get('style') or 'default',
               'generator': {}, 'generated': [], 'manual': [], 'overrides': {}}
    ids = {o['id'] for o in gen}
    doc['generator'] = {'tool': 'tools/mapgen (build step 4)', 'version': '4',
                        'rules': 'docs/ornaments/ornament-rules.yaml', 'client': client_date,
                        'date': time.strftime('%Y-%m-%d'),
                        'orphans': sorted(k for k in doc.get('overrides', {}) if k not in ids)}
    doc['generated'] = gen
    bundle.write_json(doc, 'ornaments.json')
    if committed:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8') as fh:
            json.dump(doc, fh, indent=2, ensure_ascii=False)
            fh.write('\n')
    return doc
