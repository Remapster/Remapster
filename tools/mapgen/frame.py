"""The `frame` stage: map key -> client map record, bounds and parameters (SPEC.md sections 5 and 6.1)."""
import dataclasses
import json
import os
import re
import time

from tools.gatherers.dat import MapRecord, zone_model_file

from . import geopatch
from . import params as P
from . import zonefile
from .bundle import Bundle

ZONES_DIR = 'addons/remapster/metadata/zones'      # the old addon's: the floor numbers and pictures of the hand-drawn maps


def load_lenient(path):
    """Remapster JSON allows // comments and trailing commas."""
    with open(path, encoding='utf-8', errors='replace') as fh:
        text = fh.read()
    text = re.sub(r'//[^\n]*', '', text)
    text = re.sub(r',(\s*[}\]])', r'\1', text)
    return json.loads(text)


def zone_doc(zone, repo='.'):
    p = os.path.join(repo, ZONES_DIR, f'{zone}.json')
    if not os.path.exists(p):
        raise FileNotFoundError(f'no {p}')
    return load_lenient(p)


def records(client, zone, repo='.'):
    """The client's map records of a zone. A map with a `frame` of ours in zone.json has that one, and no game map (`file_id`). In a zone the
    game has no record of, the maps with a frame are all there are, but for the copies of a room that is drawn once (`same_as`): their boxes
    are in the patch."""
    ours = {m['id']: m['frame'] for m in (zonefile.load(zone, repo) or {'maps': []})['maps'] if m.get('frame')}
    if not (found := client.map_records().get(zone, [])):
        return [MapRecord(zone, i, None, f['scale'], f['off_x'], f['off_y'], None) for i, f in sorted(ours.items())
                if i < geopatch.FIRST]
    return [dataclasses.replace(r, **{k: ours[r.map_id][k] for k in ('scale', 'off_x', 'off_y')}, file_id=None) if r.map_id in ours else r
            for r in found]


def n_maps(client, zone, repo='.'):
    """How many maps the game has of a zone; of one it has none of, how many of our own there are to draw."""
    if n := len(client.map_records().get(zone, [])):
        return n
    marked = {m['id'] for m in (zonefile.load(zone, repo) or {'maps': []})['maps'] if any(m.get(k) for k in zonefile.MARKS)}
    return len({r.map_id for r in records(client, zone, repo)} | {m['id'] for m in geopatch.load(zone, repo)['maps']} - marked)


def find_record(client, zone, map_id, repo='.'):
    """The map record of the game's map `map_id`, or what the zone's patch says of a map of our own (geopatch.py)."""
    found = records(client, zone, repo) + list(geopatch.records(geopatch.load(zone, repo)).values())
    for r in found:
        if r.map_id == map_id:
            return r
    raise ValueError(f'the game has no map {zone}/{map_id}: ' + (f'zone {zone} has ' + ', '.join(
        f'{zone}/{r.map_id}' for r in found) if found else f'it has none of zone {zone}'))


def world_bounds(scale, off_x, off_y, margin):
    """The 512 frame in world x/n, plus a margin in yalms."""
    s = scale / 5
    x0, x1 = (0 + off_x) / s, (512 + off_x) / s
    n0, n1 = -(512 + off_y) / s, -(0 + off_y) / s
    return [x0 - margin, x1 + margin], [n0 - margin, n1 + margin]


def grids(s):
    """SPEC 3: the height grid G_d (smallest power of two from 2048 with a pixel of at most 0.45 yalm) and the texture
    grid G_t = G_d * m (m the smallest power of two giving at least 12 px per yalm, G_t at most 32768)."""
    g = 2048
    while 512 / (g * s) > 0.45:
        g *= 2
    m = 1
    while g * m * s / 512 < 12 and g * m < 32768:
        m *= 2
    return {'height': g, 'texture': g * m}


def drawn(bundle):
    """The frame.json of a map that has a drawing, else None: a map takes its type and wading from zone.json when it is drawn
    from the start, and keeps them until `mapgen fresh` drops the drawing."""
    if bundle.exists('frame.json') and os.path.exists(os.path.join(bundle.zone, 'drawing.svg')):
        return bundle.frame()
    return None


def limits(bundle, repo='.'):
    """The LIMITS (params.py) that the map keeps, or None: it takes today's. A map that has a drawing keeps those it was drawn with, so that
    no setup changes the floor under a drawing that is approved: in a review loop no role would draw it again. Work of all roles
    (ticket.whole) and `mapgen fresh` give it today's. An alternate has those of its original, also in a run of its own for all roles: it is
    drawn as changes to the original's drawing. While it lacks the original's new drawing (late.py), it keeps its own."""
    from . import alternate, late, ticket
    read = lambda b: {k: b.frame()['params'][k] for k in P.LIMITS} if b.exists('frame.json') else None
    of = None if alternate.of_its_own(bundle) else alternate.original(bundle)
    if of:
        mine, its = read(bundle) if alternate.is_one(bundle) else None, read(Bundle(of, repo))
        return mine if mine and mine != its and late.is_late(bundle) else its
    return None if not drawn(bundle) or ticket.whole(bundle) else read(bundle)


def build(bundle, client, repo='.'):
    t0 = time.time()
    zone, map_id = zonefile.resolve(bundle.map, repo)
    rec, entry = find_record(client, zone, map_id, repo), zonefile.entry(bundle.map, repo)
    n_records = n_maps(client, zone, repo)
    old = drawn(bundle)
    params = P.effective(bundle.map, zone, n_records, repo, old, limits(bundle, repo))
    kind, look, _ = zonefile.style_of(bundle.map, repo)
    style = {k: old[k] for k in ('type', 'look') if k in old} if old else \
        {'type': kind, **({'look': look} if kind == zonefile.BATTLEFIELD else {})}
    bx, bn = world_bounds(rec.scale, rec.off_x, rec.off_y, params['bounds_margin_yalm'])
    frame = {
        'format': 'remapster-mapframe/1',
        'map': bundle.map, 'zone': zone, 'map_id': rec.map_id,
        'remapster_map': entry.get('remapster'),  # its place in the addon's metadata/zones, or None (zone.json)
        **style,                                  # none on a map drawn before there were types
        'record': {'scale': rec.scale, 'off_x': rec.off_x, 'off_y': rec.off_y, 'file_id': rec.file_id},
        'record_found_by': entry.get('linked_by') or 'map id',
        's': rec.scale / 5,
        'grid': params['grid'],
        'grids': grids(rec.scale / 5),
        'bounds': {'x': bx, 'n': bn, 'margin_yalm': params['bounds_margin_yalm']},
        'client': {'tables_date': client.tables_date,
                   'zone_dat': client.file_table().get(zone_model_file(zone)), 'sub_area_dats': {}},
        'params': params,
        'levels': [],
        'tiers': ['own', 'tool:gordianxi-mit'],
    }
    bundle.write_json(frame, 'frame.json')
    bundle.log('frame', t0, zone=zone, map_id=rec.map_id, scale=rec.scale, remapster=entry.get('remapster') or 'none')
    return frame


def remapster_entry(frame, repo='.'):
    """What the addon's metadata/zones/<zone>.json has on the map: its entry in `maps`, {} when Remapster has no such map."""
    n = frame['remapster_map']
    try:
        maps = zone_doc(frame['zone'], repo).get('maps') or []
    except FileNotFoundError:
        return {}
    return maps[n - 1] if n and n <= len(maps) else {}


def project(frame, x, n):
    """World x/n (arrays or floats) -> map units u, v."""
    r, s = frame['record'], frame['s']
    return s * x - r['off_x'], -s * n - r['off_y']
