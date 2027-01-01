"""What we know ourselves of the game: the names in the client's own lists, and the floor in zones/<zone>/<map>/."""
import glob
import json
import math
import os
from collections import defaultdict
from types import SimpleNamespace

from tools import zonedata
from tools.gatherers.maps import record_transform

ROW = 4                        # map units: the edges of a floor are kept by rows, as a large zone has tens of thousands
BESIDE = 3                     # yalms: things stand on counters and at walls, a little off the floor or above it


class Game:
    def __init__(self, entities, repo='.'):
        """`entities(zone)` gives the client's list, as dat.Client.entities."""
        self.entities = entities
        self.repo = repo
        self._names, self._floors = {}, {}

    def resolve(self, zone, i, name):
        """(the id that the thing has now or None, a note or None). An update of the game shifts ids, so a name that the zone
        has at another id is no lie, but only a name that is there once says which thing it was."""
        if zone not in self._names:
            self._names[zone] = {e.id: e.name.strip() for e in self.entities(zone)}
        names, name = self._names[zone], name.strip()
        if names.get(i) == name:
            return i, None
        others = [k for k, v in names.items() if v == name]
        if not others:
            return None, 'the zone has nothing of this name'
        if len(others) > 1:
            return None, f'the id is another thing now, and {len(others)} in the zone have this name'
        return others[0], f'had the id {i} when it was recorded'

    def _zone_floors(self, zone):
        """([(record, heights, near, box, edges by row)], is every map of the zone in it). `near` is BESIDE in map units."""
        if zone not in self._floors:
            out, folder = [], os.path.join(self.repo, zonedata.ZONES, str(zone))
            paths = sorted(glob.glob(os.path.join(folder, '*', 'walkable.geojson')))
            for p in paths:
                record = SimpleNamespace(**_json(os.path.join(os.path.dirname(p), 'frame.json'))['record'])
                near = BESIDE * record.scale / 5
                for f in _json(p)['features']:
                    g, h = f['geometry'], f['properties'].get('h')
                    for rings in {'Polygon': [g['coordinates']], 'MultiPolygon': g['coordinates']}.get(g['type'], ()):
                        us, vs = zip(*rings[0])
                        out.append((record, h, near, (min(us) - near, min(vs) - near, max(us) + near, max(vs) + near), _rows(rings, near)))
            try:
                listed = len(_json(os.path.join(folder, 'zone.json'))['maps'])
            except FileNotFoundError:
                listed = None
            self._floors[zone] = out, len(paths) == listed
        return self._floors[zone]

    def on_floor(self, zone, x, y, z):
        """True or False, or None where we do not know all floors of the zone."""
        floors, whole = self._zone_floors(zone)
        for record, h, near, (u1, v1, u2, v2), rows in floors:
            u, v = record_transform(record, x, y)
            if u1 <= u <= u2 and v1 <= v <= v2 and (h is None or h[0] - BESIDE <= -z <= h[1] + BESIDE) and \
                    _distance(rows[v // ROW], u, v) <= near:
                return True
        return False if floors and whole else None


def _json(path):
    with open(path, encoding='utf-8') as fh:
        return json.load(fh)


def _rows(rings, near):
    """{row: the edges that a place in it can lie beside or cross}."""
    out = defaultdict(list)
    for ring in rings:
        for a, b in zip(ring, ring[1:]):
            lo, hi = sorted((a[1], b[1]))
            for row in range(int((lo - near) // ROW), int((hi + near) // ROW) + 1):
                out[row].append((*a, *b))
    return out


def _distance(edges, u, v):
    """From a point to a polygon with holes, 0 inside. `edges`: those of the point's row."""
    inside, best = False, math.inf
    for ax, ay, bx, by in edges:
        if (ay > v) != (by > v) and u < (bx - ax) * (v - ay) / (by - ay) + ax:
            inside = not inside
        dx, dy = bx - ax, by - ay
        q = dx * dx + dy * dy
        t = max(0, min(1, ((u - ax) * dx + (v - ay) * dy) / q)) if q else 0
        best = min(best, math.hypot(ax + t * dx - u, ay + t * dy - v))
    return 0 if inside else best
