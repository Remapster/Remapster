"""`decorcheck` (SPEC.md 19): the decorator's decor.svg and labels.json against the approved floorplan and the data.
Our own code.

python -m tools.mapgen decorcheck <map> [--dir D] checks D/out/decor.svg and D/out/labels.json against D/drawing.svg
(D defaults to <work root>/runs/<zone>/map<N>/decor-in) and writes D/decorcheck.json, a short D/decorcheck.md (one line per problem)
and D/decorcheck-details.md (the tables). Each run is one of the decorator's rounds (sandbox.ROUNDS). `check` and agent-out run it without counting; `check` reads zones/ instead.

Errors:
- structure: decor.svg follows the element rules of drawing.svg (drawcheck.validate_elements) and holds exactly the
  groups `water` (optional), `landmarks`, `decorations`, `stairs` and `doors` (optional), with no floor or wall
  class and no id of the drawing's; `stairs` holds one <g> per flight with an id, of `rm-m-step` treads only, and
  no other group draws a step;
- water (SPEC 23): the filled shapes of `water` lie inside the water seen from above (extract/water.webp, grown by
  WATER_NEAR yalm) and never over the drawn floor (floors and rooms, shrunk by WATER_NEAR yalm);
- doors (SPEC 18): `doors` holds only the `door` stencil, each within DC.TOL's door_near of a door, and none where an old
  drawing has its own;
- plain lines (SPEC 18): line styles come only from the style guide's classes, so a dashed line is the trail class
  (rm-m-trail), never a stroke-dasharray or opacity written by hand; no pattern fill or shading class (SOFT);
- floorplan: the drawing beside it is the one the owner approved (the git blob in cartographer.status.json);
- explained: every piece of floor nobody walks outside rooms (extract/floor.geojson, as drawcheck reads it) is named in
  the `data-explains` of a decor element within EXPLAIN_NEAR yalm of it; a piece past an exit is explained by the exit's
  own label, and one in a room (`in_room`) needs nothing (SPEC 18). Every `draw` note in decorator.notes.json is named the same way, within its box;
- labels: as drawcheck (validate.py, a `note`, no box across a `walls` line), and the note starts with its source
  (SOURCES); a label with a leader is anchored on a floor region (drawn floor or a closed `interiors` shape); a label
  anchored in a room names it in `room`, and a label with `room` is anchored in that room's outline;
- stairs (SPEC 20): every tread lies on drawn floor (floors, rooms, context; ON_FLOOR of its length within half a
  yalm), and the height under it rises across it: its normal within TREAD_ANGLE of the gradient of a plane fitted to
  the strip round it (its middle 60%, out to the next tread either side, at most TREAD_NEAR), and a flight with most of its
  treads on floor flatter than FLAT_SLOPE is on flat floor. The heights are the flight's level height map, or where
  that has none (a stairway past an exit, drawn in `context`) the extracted layer height map with most of the strip;
- leak: no trace of the art in the decorator's outputs, its notes or (in the sandbox) its inputs (sandbox.verify).

`flights` gives compose each flight as a shape with its climbing axis and level, for the tone ramp (SPEC 10).
"""
import json
import math
import os
import re
import time

import numpy as np
import shapely
from lxml import etree
from shapely.geometry import Point, box
from shapely.ops import substring

from . import drawcheck as DC
from . import imgio
from . import layout as LY
from . import notes as N
from .sandbox import TRACES, git_blob

GROUPS = ['water', 'landmarks', 'decorations', 'stairs', 'doors']
OPTIONAL = {'water', 'doors'}
SOFT = {'rm-f-mountain_wash', 'rm-f-edge_glow'}                   # shading washes
FLOORPLAN = {'rm-f-floor_built', 'rm-f-floor_field', 'rm-m-wall', 'rm-m-wall_built'}
STEP = 'rm-m-step'                     # treads: only in `stairs`
TREAD_ANGLE = 15.0                     # degrees: a tread's normal this close to the height gradient under it
TREAD_NEAR = 1.5                       # yalm: at most this far either side of a tread is its strip
FLAT_SLOPE = 0.1                       # yalm per yalm: under this a tread is on flat floor
ON_FLOOR = 0.9                         # share of each tread's length on drawn floor (half a yalm slack)
SOURCES = ('gamemap:', 'brief:', 'notes:', 'zone:', 'exits:')
EXPLAIN_NEAR = 2.0                     # yalm: a decoration this close to a piece of floor may explain it
EXIT_NEAR = 3.0                        # yalm: a piece past an exit this close to the exit box is the exit label's
ROOM_SLACK = 1.0                       # yalm round a room's floor where its label may sit
FLOOR_SLACK = 0.25                     # yalm round a floor region where a leader may end
WATER_NEAR = 1.0                       # yalm: water may stray this far past the water layer, or onto the drawn floor


class Decor:
    """decor.svg: its elements per group as (group, element, geometry, explains), its flights as (id, [treads]), and
    the structure errors."""

    def __init__(self):
        self.items, self.flights, self.ids, self.errors = [], [], {}, []
        self.doors = []                # (element id or 'door', Point) of each door stencil
        self.px = False                # drawn in the area layout: the report is in px


def element_geom(el, sizes):
    """A decor element's shape in map units: closed rings as area, open ones as lines, a <use> as its box."""
    tag = etree.QName(el).localname
    if tag == 'use':
        name = (el.get('href') or el.get(DC.XLINK) or '')[4:]
        w, h = sizes.get(name, (0.0, 0.0))
        x, y = float(el.get('x', 0)), float(el.get('y', 0))
        w, h = float(el.get('width', w)), float(el.get('height', h))
        return box(x, y, x + w, y + h)
    rings = DC.element_rings(el)
    area = DC.area_of([r for r in rings if r[1]], True)
    lines = DC.lines_of([r for r in rings if not r[1]])
    return shapely.union_all([area, *lines])


def read_decor(path, repo='.'):
    d = Decor()
    err = d.errors.append
    if not os.path.exists(path):
        err(('structure', 'no decor.svg', None))
        return d
    try:
        doc = LY.read(path, 'decor')
    except (etree.XMLSyntaxError, OSError) as e:
        err(('structure', f'decor.svg does not parse: {e}', None))
        return d
    root, d.px = doc.root, doc.px
    say = (lambda name: name.replace('rm-m-', 'rm-s-')) if d.px else (lambda name: name)      # classes as the file has them
    vb = [float(t) for t in re.findall(DC._NUM, root.get('viewBox', ''))]
    if etree.QName(root).localname != 'svg' or vb != [0, 0, 512, 512]:
        err(('structure', 'decor.svg must be an <svg> with viewBox "0 0 2048 2048"', None))
    d.ids = DC.validate_elements(doc.source, err, repo)
    if d.px:                                              # the elements' own ids: both files may have the same areas
        d.ids = {el.get('id'): el for g in root for el in g.iter() if el is not g and el.get('id')}
    d.errors += doc.errors
    with open(os.path.join(repo, DC.TOKENS), encoding='utf-8') as fh:
        sizes = {k: (v['size_px'][0] / 4, v['size_px'][1] / 4) for k, v in json.load(fh)['stencils'].items()
                 if k != 'note'}
    names = [g.get('id') for g in root if isinstance(g.tag, str) and etree.QName(g).localname == 'g']
    if names != [g for g in GROUPS if g in names or g not in OPTIONAL]:
        err(('structure', f'top-level groups {names}; want exactly {GROUPS} (`water` and `doors` may be left out)', None))
    plain_lines(doc.source, err, say('rm-m-trail'))
    door = DC.stencil_anchors(repo).get('door', (0.0, 0.0))
    for g in root:
        if not isinstance(g.tag, str) or etree.QName(g).localname != 'g' or g.get('id') not in GROUPS:
            continue
        if g.get('id') == 'stairs':
            read_flights(g, d, say(STEP))
            continue
        for el in g.iter():
            if not isinstance(el.tag, str):
                continue
            tag = etree.QName(el).localname
            bad = (FLOORPLAN | {STEP}) & set(DC._cls(el))
            if bad:
                err(('structure', f'{el.get("id") or tag}: class {say(sorted(bad)[0])} draws the floorplan, which is the '
                     "cartographer's", None))
            if tag not in DC.SHAPES and tag != 'use':
                continue
            is_door = tag == 'use' and (el.get('href') or el.get(DC.XLINK)) == '#rm-door'
            if is_door != (g.get('id') == 'doors'):
                err(('structure', f'{el.get("id") or tag} in `{g.get("id")}`: ' + ('door symbols go in `doors`' if is_door
                     else '`doors` holds only the `door` stencil'), None))
                continue
            if is_door:
                d.doors.append((el.get('id') or 'a door', DC.use_point(el, door)))
                continue
            try:
                geom = element_geom(el, sizes)
            except ValueError as e:
                err(('structure', f'{g.get("id")}: {e}', None))
                continue
            d.items.append((g.get('id'), el, geom, (el.get('data-explains') or '').split()))
    return d


def plain_lines(root, err, trail='rm-m-trail'):
    """Line styles, dashes included, come only from the token classes: no dash or opacity written by hand, and no
    pattern fill or shading class."""
    for el in root.iter():
        if not isinstance(el.tag, str):
            continue
        soft = sorted(SOFT & set(DC._cls(el)))
        soft += [k for k, v in el.attrib.items() if k == 'stroke-dasharray' or k.endswith('opacity')
                 or (k in ('fill', 'stroke') and 'url(' in v)]
        if soft:
            err(('plain lines', f'{el.get("id") or etree.QName(el).localname}: {soft[0]}; take line styles from the '
                 f'style guide\'s classes (a dashed line is `{trail}`), with no hatching or shading', None))


def read_flights(group, d, step=STEP):
    """The `stairs` group: one <g id> per flight holding `rm-m-step` treads (straight lines), and <desc> notes."""
    err = d.errors.append
    for fl in group:
        if not isinstance(fl.tag, str) or etree.QName(fl).localname in ('desc', 'title'):
            continue
        fid = fl.get('id')
        if etree.QName(fl).localname != 'g' or not fid:
            err(('structure', f'stairs: <{etree.QName(fl).localname}> {fid or ""} is not a flight; put each flight\'s '
                 'treads in its own <g id="...">', None))
            continue
        treads = []
        for el in fl.iter():
            if el is fl or not isinstance(el.tag, str) or etree.QName(el).localname in ('desc', 'title'):
                continue
            if etree.QName(el).localname not in DC.SHAPES or DC._cls(el) != [STEP]:
                err(('structure', f'{fid}: a flight holds only `{step}` treads', None))
                continue
            try:
                treads += DC.lines_of(DC.element_rings(el))
            except ValueError as e:
                err(('structure', f'{fid}: {e}', None))
        if treads:
            d.flights.append((fid, treads))
        else:
            err(('structure', f'{fid}: a flight with no treads (a ramp gets no flight)', None))


def tread_angle(t):
    (x0, y0), (x1, y1) = t.coords[0], t.coords[-1]
    return math.degrees(math.atan2(y1 - y0, x1 - x0)) % 180


def tread_gap(treads, Y):
    """The median distance from each tread's middle to the nearest other's (2 yalm for a lone tread)."""
    mids = [t.interpolate(0.5, normalized=True) for t in treads]
    gaps = [min(m.distance(o) for o in mids if o is not m) for m in mids] if len(mids) > 1 else [2 * Y]
    return float(np.median(gaps))


def flight_shape(treads, floors, Y):
    """(polygon, up axis in map degrees mod 180, level) of a flight: its treads widened to meet, the normal of their
    mean direction, and the highest level whose drawn floor holds half of it (else the one holding most)."""
    a = np.radians([2 * tread_angle(t) for t in treads])
    along = math.degrees(math.atan2(np.sin(a).mean(), np.cos(a).mean())) / 2 % 180
    half = 0.55 * tread_gap(treads, Y)
    geom = shapely.union_all([t.buffer(half, cap_style='flat') for t in treads])
    share = {k: g.intersection(geom).area / geom.area for k, g in floors.items() if geom.area}
    held = [k for k, s in share.items() if s >= 0.5]
    level = max(held) if held else (max(share, key=share.get) if share else 0)
    return geom, (along + 90) % 180, level


def flights(path, floors, Y, repo='.'):
    """decor.svg's flights for compose: [{id, geom, up, level}], [] with no decor.svg. decorcheck has checked it."""
    if not os.path.exists(path):
        return []
    out = []
    for fid, treads in read_decor(path, repo).flights:
        geom, up, level = flight_shape(treads, floors, Y)
        out.append({'id': fid, 'geom': geom, 'up': up, 'level': level})
    return out


def samples(sources, geom):
    """(heights, map-unit centres) under geom from the first source (Heights, level) with at least 6 there."""
    for heights, level in sources:
        v, xy = heights.samples(level, geom)
        if v.size >= 6:
            return v, xy
    return np.zeros(0), np.zeros((0, 2))


def slope_under(sources, strip, Y):
    """(slope in yalm per yalm, gradient direction in map degrees mod 180) of the plane fitted to the heights under a
    tread's strip, refitted once without outliers, or None with too few heights."""
    v, xy = samples(sources, strip)
    if not v.size:
        return None
    A = np.column_stack([xy, np.ones(len(v))])
    p, *_ = np.linalg.lstsq(A, v, rcond=None)
    res = np.abs(A @ p - v)
    keep = res <= max(0.2, 2.5 * float(np.median(res)))     # once more without seams, kerbs and rails
    if keep.sum() >= 6:
        p, *_ = np.linalg.lstsq(A[keep], v[keep], rcond=None)
    a, b = p[0], p[1]
    return float(math.hypot(a, b) * Y), math.degrees(math.atan2(b, a)) % 180


def stair_rows(decor, drawing, bundle, Y, E):
    """SPEC 20: each flight on drawn floor, across the height gradient, not on flat floor. Returns the rows."""
    from . import compose as C
    floors = {k: shapely.make_valid(g) for k, g in drawing.floors.items()}
    held = shapely.union_all([*floors.values(), drawing.interiors, *drawing.context]).buffer(0.5 * Y)
    heights = C.Heights(bundle.zone, sorted(floors) or [0], 5)
    ex = bundle.extract
    names = sorted(n[len('heightmap.'):-len('.json')] for n in (os.listdir(ex) if os.path.isdir(ex) else [])
                   if n.startswith('heightmap.') and n.endswith('.json'))
    layers = []
    for n in names:                               # the extracted layers, as Heights keyed by the layer name
        lay = C.Heights(ex, [], 5)
        lay.h[n], _ = imgio.read_height(ex, f'heightmap.{n}')
        lay.size = lay.h[n].shape[0]
        layers.append((lay, n))
    rows = []
    for fid, treads in decor.flights:
        geom, up, level = flight_shape(treads, floors, Y)
        half = min(tread_gap(treads, Y), TREAD_NEAR * Y)
        by_cover = lambda g: [(heights, level), *sorted(layers, key=lambda s: -s[0].samples(s[1], g)[0].size)]
        off_floor, flat, offs = [], 0, []
        for t in treads:
            if t.intersection(held).length < ON_FLOOR * t.length:
                off_floor.append(DC._at(t))
            strip = substring(t, 0.2, 0.8, normalized=True).buffer(half, cap_style='flat')   # middle 60%
            s = slope_under(by_cover(strip), strip, Y)
            if s is None or s[0] < FLAT_SLOPE:
                flat += 1
                continue
            offs.append((float(DC.angle_off(tread_angle(t) + 90, s[1], 180.0)), DC._at(t)))
        if off_floor:
            E('stairs', f'{fid}: {len(off_floor)} of {len(treads)} treads lie off the drawn floor', off_floor[0])
        if flat > len(treads) / 2:
            E('stairs', f'{fid}: {flat} of {len(treads)} treads are on flat floor (the height map rises less than '
              f'{FLAT_SLOPE} yalm per yalm under them, or has no height there): no stairs there', DC._at(geom))
        worst = max(offs, default=(0.0, None))
        if worst[0] > TREAD_ANGLE:
            E('stairs', f'{fid}: treads run {worst[0]:.0f}° off square to the height gradient (max {TREAD_ANGLE:.0f})',
              worst[1])
        v, xy = samples(by_cover(geom), geom)
        rise = None
        if v.size:
            t = xy @ np.array([math.cos(math.radians(up)), math.sin(math.radians(up))])
            lo, hi = np.percentile(t, 20), np.percentile(t, 80)
            rise = round(abs(float(np.median(v[t >= hi]) - np.median(v[t <= lo]))), 2)
        rows.append({'id': fid, 'level': level, 'treads': len(treads), 'at': DC._at(geom), 'rise_yalm': rise,
                     'flat_treads': flat, 'worst_off_deg': round(worst[0], 1)})
    return rows


def approved_blob(bundle):
    """The git blob of the drawing.svg the owner approved (cartographer.status.json), or None."""
    apps = N.status(bundle, 'cartographer').get('approvals', [])
    return apps[-1].get('outputs', {}).get('drawing.svg') if apps else None


def original_blob(bundle, path):
    """The git blob of the drawing at `path`, or, for the px copy agent-in made of a drawing in map units (SPEC 25),
    that of the drawing in zones/ it was made from."""
    zone = os.path.join(bundle.zone, 'drawing.svg')
    if os.path.exists(zone) and os.path.realpath(zone) != os.path.realpath(path):
        with open(path, encoding='utf-8') as fh, open(zone, encoding='utf-8') as fz:
            if LY.without_styles(fh.read()) == LY.without_styles(LY.to_px(fz.read(), 'drawing', '')):
                return git_blob(zone)
    return git_blob(path)


def pending_change(bundle):
    """(blob, what) of a change to the approved drawing.svg recorded as pending the owner's re-check, or None."""
    p = N.status(bundle, 'cartographer').get('pending', [])
    blob = N.pending(bundle, 'cartographer').get('drawing.svg')
    return (blob, p[-1].get('what', '')) if blob else None


def water_rows(decor, drawing, bundle, Y, E):
    """SPEC 23: each filled shape of `water` inside the water layer and off the drawn floor, measured on the water
    layer's grid. Returns the rows."""
    from scipy import ndimage
    from .compose import poly_mask
    from .extract import WATER
    shapes = [(el.get('id') or 'water', geom) for group, el, geom, _ in decor.items
              if group == 'water' and geom.area > 0]
    if not shapes:
        return []
    try:
        w, _ = imgio.read_height(bundle.extract, WATER)
    except FileNotFoundError:
        E('water', 'decor.svg draws water, but no water shows from above on this map (no extract/water.webp)')
        return []
    size = w.shape[0]
    px = size / 512 * Y                                  # pixels per yalm
    near = int(round(WATER_NEAR * px))
    wet = ndimage.binary_dilation(np.isfinite(w), iterations=near)
    floor = shapely.union_all([*drawing.floors.values(), drawing.interiors])
    dry = (ndimage.binary_erosion(poly_mask(floor, size), iterations=near) if not floor.is_empty
           else np.zeros(w.shape, bool))
    rows = []
    for wid, geom in shapes:
        m = poly_mask(geom, size)
        out, over = m & ~wet, m & dry
        row = {'id': wid, 'outside_yalm2': round(float(out.sum()) / px ** 2, 1),
               'over_floor_yalm2': round(float(over.sum()) / px ** 2, 1)}
        rows.append(row)
        for bad, what in ((out, 'outside the water seen from above (water.webp)'), (over, 'over the drawn floor')):
            if bad.sum() / px ** 2 > WATER_NEAR ** 2:
                r, c = np.nonzero(bad)
                at = (round(float(c.mean()) * 512 / size, 1), round(float(r.mean()) * 512 / size, 1))
                E('water', f'{wid}: {bad.sum() / px ** 2:.1f} yalm² of it {what}', at)
    return rows


def unwalked(bundle, data=None):
    """The floor nobody walks as drawcheck reads it, each piece with its box and, past an exit, the exit whose label
    explains it."""
    data = data or DC.Data(bundle)
    Y = data.Y
    out = []
    for p in data.unwalked:
        exit_id = None
        if p['context']:
            near = [(f['geometry'].distance(p['geom']), f['id']) for f in data.exits]
            near = [x for x in near if x[0] <= EXIT_NEAR * Y]
            exit_id = min(near)[1] if near else None
        out.append({**p, 'box': [round(v, 1) for v in p['geom'].bounds], 'exit': exit_id})
    return out


def in_room(piece, drawing):
    """A piece of floor nobody walks lies in a room: a sub-area's, or a passage the cartographer drew in `interiors`
    instead of its level's floor. Decor there is free, never required (SPEC 18)."""
    if piece['sub_area'] is not None:
        return True
    g = piece['geom']
    floor = drawing.floors.get(piece['level'], shapely.Polygon())
    return (not piece['context'] and piece['level'] == 0 and g.intersection(drawing.interiors).area >= 0.5 * g.area
            and g.intersection(floor).area < 0.5 * g.area)


def unwalked_doc(bundle, repo='.'):
    """unwalked.json for the decorator's sandbox: each piece of floor nobody walks with its reason, box, the room that
    holds it and how much of it the approved drawing holds. No outlines: the floor is the checks' reference."""
    data = DC.Data(bundle)
    drawing = DC.read_drawing(os.path.join(bundle.zone, 'drawing.svg'), repo)
    held = shapely.union_all([*drawing.floors.values(), drawing.interiors, *drawing.context])
    pieces = []
    for p in unwalked(bundle, data):
        pieces.append({'id': p['id'], 'level': p['level'], 'room': p['sub_area'], 'area_yalm2': p['area'],
                       'box': LY.px_box(p['box']), 'at': LY.px_box(DC._at(p['geom'])), 'reason': LY.px_text(p['reason']), 'note': p['note'],
                       'water': p['water'], 'past_exit': p['context'],
                       'drawn': round(p['geom'].intersection(held).area / p['geom'].area, 2),
                       'explained_by': (f'the exit label of {p["exit"]}' if p['exit'] else
                                        'in a room: none needed' if in_room(p, drawing) else None)})
    return {'about': 'Floor the layers show that nobody walks, from the surveyor, with the reason for each piece. '
                     'Give every piece without `explained_by` a decoration that says why nobody walks there, and name '
                     'the piece in its data-explains. Pieces in rooms need none. Boxes are [u0, v0, u1, v1] in px.',
            'pieces': pieces}


def anchor_point(lab, frame):
    from .frame import project
    a = lab.get('anchor') or {}
    if 'map' in a:
        return Point(*a['map'])
    if 'world' in a:
        return Point(*project(frame, a['world']['x'], a['world']['y']))
    return None


def leaks(paths):
    out = []
    for p in paths:
        if not os.path.exists(p):
            continue
        with open(p, encoding='utf-8', errors='replace') as fh:
            for n, line in enumerate(fh, 1):
                m = TRACES.search(line)
                if m:
                    out.append(('leak', f'{os.path.basename(p)}:{n}: "{m.group(0)}" traces the art', None))
    return out


def check(bundle, drawing_path, decor_path, labels_path, repo='.'):
    """{'errors', 'warnings', 'measures'} for decor.svg and labels.json beside the drawing at drawing_path."""
    from . import compose as C
    from .draw import label_box
    errors, warnings, m = [], [], {}
    E = lambda c, msg, at=None: errors.append((c, msg, at))
    data = DC.Data(bundle)
    Y = data.Y
    # the floorplan is the approved one (or a recorded change to it pending the owner's re-check), and the decorator
    # adds to it
    want, change = approved_blob(bundle), pending_change(bundle)
    have = original_blob(bundle, drawing_path) if os.path.exists(drawing_path) else None
    if have is not None and have == want:
        pass
    elif change and have == change[0]:            # pending: approved or not, the decorator may build on it (SPEC 21)
        warnings.append(('floorplan', f'drawing.svg is pending the owner\'s check: {change[1]}', None))
    elif want is None:
        E('floorplan', "the cartographer's drawing has no owner approval and no pending entry in "
                       'cartographer.status.json')
    else:
        E('floorplan', f'drawing.svg ({(have or "missing")[:10]}) is not the approved drawing ({want[:10]})')
    drawing = DC.read_drawing(drawing_path, repo)
    decor = read_decor(decor_path, repo)
    errors += decor.errors
    say = lambda at: tuple(DC.put(at, decor.px))         # a place in the words, in the file's own space
    original = os.path.join(bundle.zone, 'drawing.svg')   # the px copy of a drawing in map units renames its pieces
    clash = sorted(set(decor.ids) & {*_ids(drawing_path), *_ids(original)})
    if clash:
        E('structure', f'ids of the drawing reused in decor.svg: {clash[:5]}')
    m['stairs'] = stair_rows(decor, drawing, bundle, Y, E)
    m['water'] = water_rows(decor, drawing, bundle, Y, E)
    # door symbols stand in the openings of doors
    near = DC.TOL['door_near'] * Y
    for name, p in decor.doors:
        at = (round(p.x, 2), round(p.y, 2))
        if not any(f['geometry'].distance(p) <= near for f in data.doors):
            E('doors', f'{name}: no door within {DC.TOL["door_near"]} yalm of it', at)
        elif any(q.distance(p) <= 2 * near for q in drawing.doors):
            E('doors', f'{name}: the drawing already has a door symbol there', at)
    # every piece of floor nobody walks outside rooms, and every draw note, is explained
    pieces = unwalked(bundle, data)
    draw_notes = [n for n in N.notes(bundle, 'decorator') if n.get('kind') == 'draw']
    known = {p['id'] for p in pieces} | {n['id'] for n in draw_notes}
    named = {}
    for group, el, geom, ex in decor.items:
        for t in ex:
            if t not in known:
                E('explained', f'{el.get("id") or group}: data-explains names {t!r}, which is no piece of floor nobody '
                  'walks and no draw note')
            named.setdefault(t, []).append((el.get('id') or group, geom))
    rows = []
    for p in pieces:
        near = [i for i, g in named.get(p['id'], []) if g.distance(p['geom']) <= EXPLAIN_NEAR * Y]
        by = near or ([f'exit label {p["exit"]}'] if p['exit'] else [])
        free = in_room(p, drawing)
        rows.append({'id': p['id'], 'reason': p['reason'], 'at': DC._at(p['geom']), 'by': by, 'in_room': free})
        if not by and not free:
            far = ' (named, but too far from it)' if p['id'] in named else ''
            E('explained', f'{p["id"]} ({p["reason"]}, {p["area"]} yalm²) has no decoration that explains it{far}',
              DC._at(p['geom']))
    m['explained'] = rows
    note_rows = []
    for n in draw_notes:
        b = n.get('applies_to', {}).get('box')
        zone = shapely.box(*b).buffer(EXPLAIN_NEAR * Y) if b else None
        hits = [i for i, g in named.get(n['id'], []) if zone is None or g.intersects(zone)]
        note_rows.append({'id': n['id'], 'by': hits})
        if not hits:
            E('explained', f'note {n["id"]}: no decor element names it in data-explains' + (' within its box' if b else ''),
              DC._at(zone) if zone is not None else None)
    m['notes'] = note_rows
    # labels
    labels = C.read_labels(labels_path)
    errors += DC.label_errors(labels, data, drawing, repo)
    regions = shapely.union_all([*drawing.floors.values(), drawing.interiors])
    rooms = {sa: g for sa, g in data.rooms.items() if not g.is_empty}
    lab_rows = []
    for lab in labels:
        lid = lab.get('id', '?')
        note = str(lab.get('note', '')).strip()
        if note and not note.startswith(SOURCES):
            E('labels', f'{lid}: its note {note[:40]!r} does not start with a source ({", ".join(SOURCES)})')
        a = anchor_point(lab, data.frame)
        if a is None:
            continue
        at = (round(a.x, 2), round(a.y, 2))
        if lab.get('leader') and regions.distance(a) > FLOOR_SLACK * Y:
            E('labels', f'{lid}: its leader ends at {say(at)}, {regions.distance(a) / Y:.1f} yalm off any floor region', at)
        inside = sorted(sa for sa, g in rooms.items() if g.buffer(ROOM_SLACK * Y).contains(a))
        room = lab.get('room')
        if room is not None:
            g = rooms.get(room)
            if g is None or not g.buffer(ROOM_SLACK * Y).contains(a) or drawing.interiors.distance(a) > FLOOR_SLACK * Y:
                E('labels', f'{lid}: room {room}, but its anchor {say(at)} is not in that room as drawn', at)
        elif inside:
            E('labels', f'{lid}: anchored in room {inside[0]}; say so with "room": {inside[0]}', at)
        lab_rows.append({'id': lid, 'at': at, 'room': room, 'leader': bool(lab.get('leader')), 'note': note})
    m['labels'] = lab_rows
    boxes = []
    tokens, names = C.load_tokens(repo), C.zone_namer(repo)
    for lab in labels:
        r = label_box(lab, data.frame, tokens, names)
        if r is None:
            continue
        for other, rb in boxes:
            if r.intersects(rb) and r.intersection(rb).area > 0.1 * min(r.area, rb.area):
                warnings.append(('label overlap', f'{lab.get("id")} overlaps {other}', DC._at(r)))
        boxes.append((lab.get('id'), r))
    # leaks in the decorator's own words and its notes
    errors += leaks([decor_path, labels_path])
    errors += [('leak', p, None) for p in N.problems(bundle) if 'draw on the art' in p]
    m['decor_elements'] = len(decor.items)
    m['doors'] = {'drawn': len(decor.doors), 'in_drawing': len(drawing.doors), 'of': len(data.doors)}
    return {'errors': errors, 'warnings': warnings, 'measures': m}


def _ids(path):
    """The ids of the drawing's elements, not its groups (both files have the same areas, or a `decorations` group)."""
    if not os.path.exists(path):
        return []
    root = LY.read(path).root
    groups = {g.get('id') for g in root if isinstance(g.tag, str)}
    return [el.get('id') for el in root.iter() if isinstance(el.tag, str) and el.get('id') not in groups | {None}]


DETAILS = 'decorcheck-details.md'               # the tables of what explains what, read on demand


def report_md(res):
    """The short report: a summary, then one line per error and warning with its place. The tables are in DETAILS."""
    lines = [f'# decorcheck: {"pass" if not res["errors"] else "FAIL"}', '',
             f'{len(res["errors"])} errors, {len(res["warnings"])} warnings. One line per problem, with its place in '
             f'{res.get("units", "map units")}. {DETAILS} has the tables (floor nobody walks, notes, stairs, labels); read it only when a '
             'line here is not enough.', '']
    for title, key in (('Errors', 'errors'), ('Warnings', 'warnings')):
        if res[key]:
            lines += [f'## {title}', '']
            for f in res[key]:
                at = f' at ({f["at"][0]:.1f}, {f["at"][1]:.1f})' if f.get('at') else ''
                lines.append(f'- {f["check"]}: {f["message"]}{at}')
            lines.append('')
    return '\n'.join(lines)


def details_md(res):
    """What the short report leaves out: what explains each piece of floor nobody walks, the notes, the stairs and
    the labels."""
    m = res['measures']
    lines = ['# decorcheck details', '', '## Floor nobody walks, explained', '', '| piece | reason | at | explained by |', '|---|---|---|---|']
    lines += [f'| {r["id"]} | {r["reason"]} | {tuple(round(v) for v in r["at"]) if r["at"] else ""} | '
              f'{", ".join(r["by"]) or "**nothing**"} |' for r in m.get('explained', [])]
    lines += ['', '## Notes', '', '| note | answered by |', '|---|---|']
    lines += [f'| {r["id"]} | {", ".join(r["by"]) or "**nothing**"} |' for r in m.get('notes', [])]
    lines += ['', '## Stairs', '', '| flight | level | treads | at | rise (yalm) | treads on flat floor | worst angle off '
              'the gradient (°) |', '|---|---|---|---|---|---|---|']
    lines += [f'| {r["id"]} | {r["level"]} | {r["treads"]} | {tuple(round(v) for v in r["at"]) if r["at"] else ""} | '
              f'{r["rise_yalm"]} | {r["flat_treads"]} | {r["worst_off_deg"]} |' for r in m.get('stairs', [])]
    lines += ['', '## Labels', '', '| label | anchor | room | leader | source |', '|---|---|---|---|---|']
    lines += [f'| {r["id"]} | {r["at"]} | {r["room"] or ""} | {"yes" if r["leader"] else ""} | {r["note"]} |'
              for r in m.get('labels', [])]
    return '\n'.join(lines) + '\n'


def _paths(folder):
    return (os.path.join(folder, 'drawing.svg'), os.path.join(folder, 'out', 'decor.svg'),
            os.path.join(folder, 'out', 'labels.json'))


def sandbox_errors(folder):
    """A sandbox in px (SPEC 25) takes only a decor.svg and labels.json in px."""
    if not LY.px_folder(folder):
        return []
    out = []
    _, decor, labels = _paths(folder)
    try:
        if os.path.exists(decor) and not LY.is_px(LY.parse(decor)):
            out.append(('structure', 'decor.svg must keep the canvas of the file agent-in prepared: viewBox "0 0 2048 '
                        '2048", in px, one group per area', None))
    except etree.XMLSyntaxError:
        pass                                              # read_decor says so
    if LY.read_labels(labels)[1] is False:
        out.append(('labels', 'labels.json must say "units": "px" and give every position in px', None))
    return out


def run(bundle, folder=None, repo='.', count=True):
    """Check the decorator's sandbox outputs; write folder/decorcheck.json and .md. With `count` the run is a round
    (sandbox.count_round). The sandbox's L11 problems (leaks in its inputs, process) are errors too."""
    from . import sandbox
    t0 = time.time()
    folder = folder or sandbox.folder_of(bundle, 'decorator')
    if count:
        sandbox.count_round(folder, 'decorator')
    raw = check(bundle, *_paths(folder), repo)
    raw['errors'] += [('leak', p, None) for p in sandbox.verify(folder, repo, pin=False)] + sandbox_errors(folder)
    px = LY.px_folder(folder)
    if px:
        raw['measures'] = LY.px_measures(raw['measures'])
    res = {'errors': [], 'warnings': [], 'measures': raw['measures']}
    for key in ('errors', 'warnings'):
        res[key] = [{'check': c, 'message': msg, 'at': list(DC.put(at, px)) if at else None} for c, msg, at in raw[key]]
    if px:
        res['units'] = 'px'
    res['passed'] = not res['errors']
    with open(os.path.join(folder, 'decorcheck.json'), 'w', encoding='utf-8') as fh:
        json.dump(res, fh, indent=1, sort_keys=True)
    with open(os.path.join(folder, 'decorcheck.md'), 'w', encoding='utf-8') as fh:
        fh.write(report_md(res))
    with open(os.path.join(folder, DETAILS), 'w', encoding='utf-8') as fh:
        fh.write(details_md(res))
    if count:
        sandbox.close_round(folder, 'decorator', res)
    bundle.log('decorcheck', t0, errors=len(res['errors']), warnings=len(res['warnings']))
    return res


def zone_check(bundle, repo='.'):
    """decorcheck on zones/ (the `check` stage): None when the map has no decor.svg."""
    if not os.path.exists(os.path.join(bundle.zone, 'decor.svg')):
        return None
    return check(bundle, os.path.join(bundle.zone, 'drawing.svg'), os.path.join(bundle.zone, 'decor.svg'),
                 os.path.join(bundle.zone, 'labels.json'), repo)


def preview_check(bundle, folder, repo='.'):
    """The free check of `compose --preview` for the decorator: decorcheck's errors as text lines, nothing written."""
    res = check(bundle, *_paths(folder), repo)
    res['errors'] += sandbox_errors(folder)
    px = LY.px_folder(folder)
    lines = [f'decor check (free, not a decorcheck round): {len(res["errors"])} errors']
    lines += [f'- {c}: {msg}' + (f' at ({at[0]:.1f}, {at[1]:.1f})' if at else '')
              for c, msg, at in ((c, msg, DC.put(at, px) if at else None) for c, msg, at in res['errors'])]
    return lines
