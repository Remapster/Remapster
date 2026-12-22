"""Remapster zone metadata, floor (map) assignment and world -> map pixel conversion.

Mirrors the runtime (addons/remapster/mapping/map.lua): a zone's maps[] come from metadata/zones/<zone>.json there; a map's
`id` is the client map id (int or list); its optional `bounds` boxes pick the floor and may carry their
own transform. Without one the runtime asks the game (get_map_data), which uses the client map record:

    px512 = scale/5 * x - off_x          py512 = -scale/5 * north - off_y
    bounds transform: px512 = 2 * (scale * x + x_offset),  py512 = 2 * (-scale * north + y_offset)

Marker pixels are in the map image's own space (width x height, 2048 for every map today).
"""
import json
import os
import re
from dataclasses import dataclass

ZONES_DIR = 'addons/remapster/metadata/zones'
BOUNDS_JSON = 'addons/remapster/metadata/bounds.json'


def load_lenient(path):
    """Remapster JSON allows // comments and trailing commas."""
    with open(path, encoding='utf-8', errors='replace') as fh:
        text = fh.read()
    text = re.sub(r'//[^\n]*', '', text)
    text = re.sub(r',(\s*[}\]])', r'\1', text)
    return json.loads(text)


def in_box(b, x, y, z):
    return all(b.get(lo) is None or b.get(hi) is None or b[lo] <= v < b[hi]
               for lo, hi, v in (('x1', 'x2', x), ('y1', 'y2', y), ('z1', 'z2', z)))


def box_transform(b, x, y):
    """512-space pixels from a bounds box that carries scale/x_offset/y_offset, else None."""
    if b.get('scale') is None or b.get('x_offset') is None or b.get('y_offset') is None:
        return None
    return 2 * (b['scale'] * x + b['x_offset']), 2 * (-b['scale'] * y + b['y_offset'])


def record_transform(r, x, y):
    s = r.scale / 5
    return s * x - r.off_x, -s * y - r.off_y


@dataclass
class Placement:
    map_index: int  # 1-based index into the zone's maps[]
    x: int
    y: int
    floor_by: str  # how the map was chosen
    projected_by: str  # what turned world into pixels


class Zone:
    """One zone's Remapster maps plus the client map records and community bounds for it."""

    def __init__(self, zone_id, doc, records, community_bounds):
        self.id = zone_id
        self.doc = doc
        self.maps = doc.get('maps') or []
        self.clone = doc.get('clone')
        self.records = {r.map_id: r for r in records}
        # metadata/bounds.json: {"<map key>": [[box, ...]]}, map key = 0-based list order (a guess, see coverage.md)
        self.community = {int(k): [b for group in v for b in group] for k, v in (community_bounds or {}).items()}

    def map_ids(self, i):
        mid = self.maps[i - 1].get('id')
        return mid if isinstance(mid, list) else [] if mid is None else [mid]

    def choose_map(self, x, y, z, map_id=None):
        """(1-based map index, how) or (None, reason)."""
        if not self.maps:
            return None, 'zone has no maps'
        if map_id is not None:
            for i in range(1, len(self.maps) + 1):
                if map_id in self.map_ids(i):
                    return i, 'capture map_id'
            if len(self.maps) == 1:
                return 1, 'single map'
        for i, m in enumerate(self.maps, 1):
            if any(in_box(b, x, y, z) and b.get('x1') is not None for b in m.get('bounds') or ()):
                return i, 'zone bounds'
        if len(self.maps) == 1:
            return 1, 'single map'
        hits = [k + 1 for k, boxes in sorted(self.community.items())
                if k + 1 <= len(self.maps) and any(in_box(b, x, y, z) for b in boxes)]
        if len(hits) == 1:
            return hits[0], 'bounds.json (list order)'
        return None, 'floor unknown' if not hits else f'floor ambiguous: maps {hits}'

    def record_for(self, i):
        ids = self.map_ids(i)
        for mid in ids:
            if mid in self.records:
                return self.records[mid]
        if not ids and len(self.records) == 1:
            return next(iter(self.records.values()))
        if not ids and len(self.maps) == 1 and 0 in self.records:
            return self.records[0]
        return None

    def project(self, i, x, y, z):
        """(px, py, how) in the map image's pixel space, or (None, None, reason)."""
        m = self.maps[i - 1]
        scale_w, scale_h = m.get('width', 2048) / 512, m.get('height', 2048) / 512
        p, how = None, None
        for b in m.get('bounds') or ():
            if in_box(b, x, y, z):
                p, how = box_transform(b, x, y), 'zone bounds transform'
                break
        if p is None:
            r = self.record_for(i)
            if r:
                p, how = record_transform(r, x, y), f'client map record {r.zone}/{r.map_id}'
        if p is None:
            for b in self.community.get(i - 1, ()):
                if in_box(b, x, y, z) and box_transform(b, x, y):
                    p, how = box_transform(b, x, y), 'bounds.json transform'
                    break
        if p is None:
            return None, None, 'no transform for this map'
        return round(p[0] * scale_w), round(p[1] * scale_h), how

    def place(self, x, y, z, map_id=None):
        """Placement or (None, reason)."""
        i, how = self.choose_map(x, y, z, map_id)
        if i is None:
            return None, how
        px, py, proj = self.project(i, x, y, z)
        if px is None:
            return None, proj
        w, h = self.maps[i - 1].get('width', 2048), self.maps[i - 1].get('height', 2048)
        if not (0 <= px < w and 0 <= py < h):
            return None, f'projects off map {i} ({px}, {py})'
        return Placement(i, px, py, how, proj), None


class Atlas:
    """Remapster's zones, loaded on demand."""

    def __init__(self, client, repo='.'):
        self.client = client
        self.repo = repo
        with open(os.path.join(repo, BOUNDS_JSON), encoding='utf-8') as fh:
            self.bounds = json.load(fh)
        self._zones = {}

    def zone_ids(self):
        d = os.path.join(self.repo, ZONES_DIR)
        return sorted(int(f[:-5]) for f in os.listdir(d) if f.endswith('.json') and f[:-5].isdigit())

    def zone(self, zone_id):
        if zone_id not in self._zones:
            p = os.path.join(self.repo, ZONES_DIR, f'{zone_id}.json')
            doc = load_lenient(p) if os.path.exists(p) else {}
            self._zones[zone_id] = Zone(zone_id, doc, self.client.map_records().get(zone_id, []),
                                        self.bounds.get(str(zone_id)))
        return self._zones[zone_id]
