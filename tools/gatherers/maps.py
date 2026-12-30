"""Which of a zone's maps a place in the world is on, and where on it.

A map is one of the game's, by the game's number; the client's record of it says how the world falls on it, in the 512 units
of a map:

    u = scale/5 * x - off_x          v = -scale/5 * north - off_y

A map of our own, which the game does not have, says the same in zones/<zone>/geometry_patch.json (mapgen's geopatch.py). Only a
box of floors.json puts a place on one.
"""
import json
import os
from dataclasses import dataclass

from tools import zonedata

from .dat import MapRecord

BOUNDS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bounds.json')
PATCH = 'geometry_patch.json'
UNITS, PX = 512, 4             # a map is 512 units, and 2048 px


def in_box(b, x, y, z):
    return all(b.get(lo) is None or b.get(hi) is None or b[lo] <= v < b[hi]
               for lo, hi, v in (('x1', 'x2', x), ('y1', 'y2', y), ('z1', 'z2', z)))


def record_transform(r, x, y):
    s = r.scale / 5
    return s * x - r.off_x, -s * y - r.off_y


def community_boxes(path=BOUNDS):
    """{zone: [(map, box)]} of bounds.json, whose rows are [zone, map, x1, x2, y1, y2, z1, z2]: the boxes that a community
    mapping effort drew round the maps of a zone, from the old addon's metadata/bounds.json. A help to choose a map, no more."""
    out = {}
    with open(path, encoding='utf-8') as fh:
        for zone, i, *b in json.load(fh):
            out.setdefault(zone, []).append((i, dict(zip(('x1', 'x2', 'y1', 'y2', 'z1', 'z2'), b))))
    return out


def own_records(zone, repo='.'):
    """The records of the maps of our own in a zone. Read here and not with geopatch.py, which needs numpy."""
    try:
        with open(zonedata.path(zone, PATCH, repo), encoding='utf-8') as fh:
            maps = json.load(fh)['maps']
    except FileNotFoundError:
        return []
    return [MapRecord(zone, m['id'], None, m['scale'], m['off_x'], m['off_y'], None) for m in maps]


@dataclass
class Placement:
    map: int                   # the game's number
    by: str                    # how the map was chosen


class Zone:
    """One zone's maps: the client's records, those of our own maps, and the boxes that say which map a place is on."""

    def __init__(self, zone_id, records=(), floors=(), community=(), clone=None, own=()):
        self.id = zone_id
        self.clone = clone
        self.records = {r.map_id: r for r in records}
        self.own = {r.map_id: r for r in own}
        self.boxes = [(f, b) for f in floors for b in f['boxes'] if 'x1' in b]
        self.community = list(community)

    def choose_map(self, x, y, z, map_id=None):
        """(map, how) or (None, reason)."""
        if not self.records:
            return None, 'the game has no map of the zone'
        if map_id in self.records:
            return map_id, 'capture map_id'
        for floor, b in self.boxes:
            if in_box(b, x, y, z):
                return (None, f'on old floor {floor["old_floor"]}, which has no map') if floor['map'] is None else (floor['map'], 'floors.json')
        if len(self.records) == 1:
            return next(iter(self.records)), 'single map'
        hits = sorted({i for i, b in self.community if in_box(b, x, y, z)})
        if len(hits) == 1:
            return hits[0], 'community boxes'
        return None, 'map unknown' if not hits else f'map not clear: {hits}'

    def pixel(self, i, x, y):
        """Where a place is on map `i`, in px of 2048."""
        u, v = record_transform(self.records[i] if i in self.records else self.own[i], x, y)
        return u * PX, v * PX

    def place(self, x, y, z, map_id=None):
        """Placement or (None, reason)."""
        i, how = self.choose_map(x, y, z, map_id)
        if i is None:
            return None, how
        px, py = self.pixel(i, x, y)
        if not (0 <= round(px) < UNITS * PX and 0 <= round(py) < UNITS * PX):
            return None, f'off map {i} ({px:.0f}, {py:.0f})'
        return Placement(i, how), None


class Atlas:
    """The zones, loaded on demand."""

    def __init__(self, client, repo='.'):
        self.client = client
        self.repo = repo
        self.community = community_boxes()
        self.listed = zonedata.world_zones(repo)
        self._zones = {}

    def zone_ids(self):
        """The zones of zones/world.json, which are all there are."""
        return sorted(self.listed)

    def zone(self, zone_id):
        if zone_id not in self._zones:
            self._zones[zone_id] = Zone(zone_id, self.client.map_records().get(zone_id, []),
                                        zonedata.read(zone_id, zonedata.FLOORS, self.repo), self.community.get(zone_id, []),
                                        self.listed.get(zone_id, {}).get('same_as'), own_records(zone_id, self.repo))
        return self._zones[zone_id]
