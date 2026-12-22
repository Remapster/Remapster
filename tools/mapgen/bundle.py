"""The per-map bundle: named outputs in zones/<zone>/map<N>/ (SPEC.md section 4), everything else under the work root
(`work_root`), plus file IO, stable ids and the stage log.

Stages name files by their bundle path (`frame.json`, `geometry/walkable.geojson`, ...). The names in PUBLISHED live in
the map's zones/ folder, written with sorted keys and through a temporary file. The names in CACHED (rebuilt from the
DATs, reusable across runs and worktrees) live in <work root>/cache/<zone>/map<N>/, and the rest (the agents'
sandboxes, check output, logs, review images) in the run's folder, <work root>/runs/<zone>/map<N>/.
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

ZONES_DIR = 'zones'
SETTINGS = 'local.settings.json'           # machine settings at the repository root, never committed
WORK_KEY = 'workDir'                       # its key for the work root
WORK_DEFAULT = 'build'                     # the work root when the key is absent, relative to the repository
CACHED = {'collision.npz', 'geometry', 'nav', 'heights', 'render', 'texture', 'ref', 'ornaments.json', 'scene.pkl'}
README = """# Remapster map pipeline work root

Written by tools/mapgen (`python -m tools.mapgen workdir` prints this folder). Nothing here is committed.

- runs/<zone>/map<N>/: one pipeline run per map: the agents' sandboxes (survey-in/, agent-in/, decor-in/), check/,
  compose/, log.txt, the run's notes and reports, and review/ (sheets and reports before the map's pull request picks
  them). Once the map's pull request has merged, `mapgen archive --sweep` archives the run into archive/ (`mapgen
  archive <map>` does one by hand).
- archive/<date>-<zone>-map<N>.tar.xz: archived runs. When the work root reaches 90% of `workDirCapacity` (GB, in
  local.settings.json), or without it when its disk is 90% full, the oldest go until it is at 50%.
- cache/<zone>/map<N>/: rebuilt from the game's DATs (texture and game map renders, the extraction, geometry,
  collision, nav, heights, and made/: the blobs each stage last ran from), and shading/, the shading of the drawings
  composed last (compose.py). Delete it whenever you like; `mapgen all <map>` and `mapgen extract build <map>` rebuild
  it, and compose works the shading out again.
- cache/gallery/: the gallery's texture-map crops (`mapgen gallery`).
"""
PUBLISHED = {('frame.json',): 'frame.json',
             ('geometry', 'walkable.geojson'): 'walkable.geojson',
             ('geometry', 'edges.geojson'): 'edges.geojson',
             ('geometry', 'features.geojson'): 'features.geojson'}


def map_parts(map_key):
    """('245', 'map1') for '245', ('151', 'map2') for '151_2'."""
    m = re.fullmatch(r'(\d+)(?:_(\d+))?', map_key)
    if not m:
        raise ValueError(f'map key {map_key!r} is not <zone> or <zone>_<n>')
    return m.group(1), f'map{int(m.group(2) or 1)}'


def zone_dir(map_key, repo='.'):
    """The map's folder in zones/: '245' -> zones/245/map1, '151_2' -> zones/151/map2. Every path into zones/ goes
    through here, so the one-map layout (SPEC Q7) can change in one place."""
    return os.path.join(repo, ZONES_DIR, *map_parts(map_key))


def local_settings(repo='.'):
    """local.settings.json at the repository root as a dict, {} when there is none."""
    path = os.path.join(repo, SETTINGS)
    if not os.path.exists(path):
        return {}
    with open(path, encoding='utf-8') as fh:
        return json.load(fh)


def work_root(repo='.'):
    """The folder for everything the pipeline writes outside git: `workDir` in local.settings.json (~ expanded, a
    relative path taken from the repository), else build/ in the repository."""
    return os.path.join(repo, os.path.expanduser(local_settings(repo).get(WORK_KEY) or WORK_DEFAULT))


def write_readme(repo='.'):
    """The work root's README.md, written when missing (every `mapgen` command does this first)."""
    path = os.path.join(work_root(repo), 'README.md')
    if not os.path.exists(path):
        atomic_write(path, README)
    return path


class Bundle:
    def __init__(self, map_key, repo='.'):
        self.map = map_key
        self.repo = repo
        self.zone = zone_dir(map_key, repo)
        work = work_root(repo)
        self.root = os.path.join(work, 'runs', *map_parts(map_key))      # this map's run
        self.cache = os.path.join(work, 'cache', *map_parts(map_key))    # rebuilt from the DATs: renders, caches
        self.extract = os.path.join(self.cache, 'extract')               # the trim.json replay (SPEC 16)
        self.review = os.path.join(self.root, 'review')                  # sheets and reports before the PR picks them

    def _file(self, parts):
        name = PUBLISHED.get(tuple(parts))
        if name:
            return os.path.join(self.zone, name)
        return os.path.join(self.cache if parts[0] in CACHED else self.root, *parts)

    def path(self, *parts):
        p = self._file(parts)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        return p

    def exists(self, *parts):
        return os.path.exists(self._file(parts))

    def read_json(self, *parts):
        with open(self._file(parts), encoding='utf-8') as fh:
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
        with open(self.path('log.txt'), 'a', encoding='utf-8') as fh:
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
    with open(path, encoding='utf-8') as fh:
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

