"""The `frame` stage: map key -> client map record, bounds and parameters (SPEC.md sections 5 and 6.1)."""
import os
import re
import time

from tools.gatherers.dat import zone_model_file
from tools.gatherers.maps import load_lenient

from . import params as P

ZONES_DIR = 'metadata/zones'


def parse_key(map_key):
    """'245' -> (245, 1); '151_1' -> (151, 1). The number is the Remapster map: 1-based index into maps[]."""
    m = re.fullmatch(r'(\d+)(?:_(\d+))?', map_key)
    if not m:
        raise ValueError(f'map key {map_key!r} is not <zone> or <zone>_<n>')
    return int(m.group(1)), int(m.group(2) or 1)


def zone_doc(zone, repo='.'):
    p = os.path.join(repo, ZONES_DIR, f'{zone}.json')
    if not os.path.exists(p):
        raise FileNotFoundError(f'no {p}')
    return load_lenient(p)


def find_record(client, zone, number, doc, settings):
    """The client map record of Remapster map `number`: from the settings' map_id, the zone file's `id`, its DAT path
    (matched against the record's file id), or the zone's only record."""
    records = client.map_records().get(zone, [])
    by_id = {r.map_id: r for r in records}
    maps = doc.get('maps') or []
    if not 1 <= number <= len(maps):
        raise ValueError(f'zone {zone} has {len(maps)} maps, not {number}')
    entry = maps[number - 1]
    if 'map_id' in settings:
        return by_id[settings['map_id']], 'settings map_id'
    mid = entry.get('id')
    for m in (mid if isinstance(mid, list) else [mid]):
        if m in by_id:
            return by_id[m], 'zone file id'
    rev = {rel.replace('\\', '/'): fid for fid, rel in client.file_table().items()}
    for d in entry.get('dats') or ():
        fid = rev.get(d.get('dat', '').replace('\\', '/'))
        for r in records:
            if r.file_id == fid:
                return r, 'zone file dat path'
    if len(records) == 1:
        return records[0], 'only record'
    raise ValueError(f'no client map record for {zone} map {number}; set "map_id" in metadata/mapgen/<map>.json')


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


def build(bundle, client, repo='.'):
    t0 = time.time()
    zone, number = parse_key(bundle.map)
    doc = zone_doc(zone, repo)
    settings = P.load_settings(bundle.map, repo)
    rec, how = find_record(client, zone, number, doc, settings)
    n_records = len(client.map_records().get(zone, []))
    params = P.effective(bundle.map, zone, n_records, repo)
    bx, bn = world_bounds(rec.scale, rec.off_x, rec.off_y, params['bounds_margin_yalm'])
    frame = {
        'format': 'remapster-mapframe/1',
        'map': bundle.map, 'zone': zone, 'map_id': rec.map_id, 'remapster_map': number,
        'record': {'scale': rec.scale, 'off_x': rec.off_x, 'off_y': rec.off_y, 'file_id': rec.file_id},
        'record_found_by': how,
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
    bundle.log('frame', t0, zone=zone, map_id=rec.map_id, scale=rec.scale, record_by=how.replace(' ', '_'))
    return frame


def project(frame, x, n):
    """World x/n (arrays or floats) -> map units u, v."""
    r, s = frame['record'], frame['s']
    return s * x - r['off_x'], -s * n - r['off_y']
