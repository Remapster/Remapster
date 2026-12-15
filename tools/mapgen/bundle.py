"""The per-map bundle: caches in build/mapgen/<map>/, named outputs in zones/<zone>/map<N>/ (SPEC.md section 4), file
IO, stable ids and the stage log.

Stages name files by their bundle path (`frame.json`, `geometry/walkable.geojson`, ...). The names in PUBLISHED live in
the map's zones/ folder instead, written with sorted keys and through a temporary file; everything else is a cache.
"""
import hashlib
import json
import logging
import os
import re
import time

import shapely
from shapely.geometry import mapping, shape

from .imgio import atomic_write, json_text

log = logging.getLogger('mapgen')

BUILD_DIR = 'build/mapgen'
ZONES_DIR = 'zones'
PUBLISHED = {('frame.json',): 'frame.json',
             ('geometry', 'walkable.geojson'): 'walkable.geojson',
             ('geometry', 'edges.geojson'): 'edges.geojson',
             ('geometry', 'features.geojson'): 'features.geojson',
             ('geometry', 'stairs.geojson'): 'stairs.geojson'}


def zone_dir(map_key, repo='.'):
    """The map's folder in zones/: '245' -> zones/245/map1, '151_2' -> zones/151/map2. Every path into zones/ goes
    through here, so the one-map layout (SPEC Q7) can change in one place."""
    m = re.fullmatch(r'(\d+)(?:_(\d+))?', map_key)
    if not m:
        raise ValueError(f'map key {map_key!r} is not <zone> or <zone>_<n>')
    return os.path.join(repo, ZONES_DIR, m.group(1), f'map{int(m.group(2) or 1)}')


class Bundle:
    def __init__(self, map_key, repo='.'):
        self.map = map_key
        self.repo = repo
        self.root = os.path.join(repo, BUILD_DIR, map_key)
        self.zone = zone_dir(map_key, repo)

    def _file(self, parts):
        name = PUBLISHED.get(tuple(parts))
        return os.path.join(self.zone, name) if name else os.path.join(self.root, *parts)

    def path(self, *parts):
        p = self._file(parts)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        return p

    def exists(self, *parts):
        return os.path.exists(self._file(parts))

    def read_json(self, *parts):
        with open(self._file(parts)) as fh:
            return json.load(fh)

    def write_json(self, data, *parts):
        atomic_write(self.path(*parts), json_text(data))

    def frame(self):
        return self.read_json('frame.json')

    def read_features(self, *parts):
        return read_geojson(self._file(parts))

    def write_features(self, features, *parts):
        write_geojson(self.path(*parts), features)

    def log(self, stage, t0, **counts):
        """One line per stage in log.txt: counts, timing."""
        line = f'{time.strftime("%Y-%m-%dT%H:%M:%S")} {stage} {time.time() - t0:.1f}s ' + \
               ' '.join(f'{k}={v}' for k, v in counts.items())
        log.info(line)
        with open(self.path('log.txt'), 'a') as fh:
            fh.write(line + '\n')


def _round(obj, nd=3):
    if isinstance(obj, float):
        return round(obj, nd)
    if isinstance(obj, (list, tuple)):
        return [_round(o, nd) for o in obj]
    if isinstance(obj, dict):
        return {k: _round(v, nd) for k, v in obj.items()}
    return obj


def feature(fid, kind, geom, **props):
    return {'type': 'Feature', 'id': fid, 'properties': {'kind': kind, **props}, 'geometry': geom}


def write_geojson(path, features):
    """One feature per line, sorted keys, floats rounded to 3 places, written through a temporary file."""
    out = []
    for f in features:
        g = f['geometry']
        g = mapping(g) if g is not None and not isinstance(g, dict) else g
        out.append(json.dumps(_round({**f, 'geometry': g}), sort_keys=True, ensure_ascii=False))
    head = '{"features": [\n' + ',\n'.join(out) + '\n], "type": "FeatureCollection", "units": "map units (512 space, y south)"}\n'
    atomic_write(path, head)


def read_geojson(path):
    """Features with shapely geometries."""
    with open(path) as fh:
        data = json.load(fh)
    return [{**f, 'geometry': shape(f['geometry']) if f['geometry'] else None} for f in data['features']]


def _canonical_ring(coords):
    """Ring vertices rounded to 0.25 units, closing point dropped, counter-clockwise, starting at the smallest vertex."""
    pts = [(round(x * 4) / 4, round(y * 4) / 4) for x, y in coords]
    if len(pts) > 1 and pts[0] == pts[-1]:
        pts = pts[:-1]
    area = sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))
    if area < 0:
        pts = pts[::-1]
    i = pts.index(min(pts)) if pts else 0
    return pts[i:] + pts[:i]


def stable_id(kind, level, geom):
    """<kind>.<level>.<hash8> from the geometry's vertices rounded to 0.25 map units (SPEC 9.3)."""
    if geom.geom_type == 'Polygon':
        rings = [_canonical_ring(geom.exterior.coords)] + sorted(_canonical_ring(r.coords) for r in geom.interiors)
    elif geom.geom_type == 'LinearRing':
        rings = [_canonical_ring(geom.coords)]
    else:
        pts = [(round(x * 4) / 4, round(y * 4) / 4) for x, y in geom.coords]
        rings = [min(pts, pts[::-1])]
    h = hashlib.sha256(json.dumps(rings).encode()).hexdigest()[:8]
    return f'{kind}.{level}.{h}'


def polygons(geom):
    """The polygons of a geometry, largest first."""
    if geom is None or geom.is_empty:
        return []
    parts = list(geom.geoms) if hasattr(geom, 'geoms') else [geom]
    return sorted([p for p in parts if p.geom_type == 'Polygon'], key=lambda p: -p.area)


def union(features, kinds):
    geoms = [f['geometry'] for f in features if f['properties']['kind'] in kinds]
    return shapely.union_all(geoms) if geoms else shapely.Polygon()


def file_hash(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        h.update(fh.read())
    return h.hexdigest()[:16]

