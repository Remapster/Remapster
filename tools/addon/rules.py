"""Which old marker goes to which new map, and where its exits lead (README.md, "Rules").

Old: a *floor* is an entry in `maps` of addons/remapster/metadata/zones/<zone>.json, numbered from 1, and it shows a
*picture*. New: a *map* is one of the game's, zones/<zone>/<id>. zone.json's `remapster` links a map to a floor.
Places are map units, 0 to 512 across a map. Old markers are pixels of a 2048 picture, so a quarter of one is a unit.
"""
import glob
import json
import math
import os
from collections import defaultdict
from dataclasses import dataclass, field

import shapely
from shapely.geometry import Point, shape

from tools.gatherers import report
from tools.gatherers.cli import zone_name
from tools.gatherers.maps import ZONES_DIR as OLD_ZONES
from tools.gatherers.maps import box_transform, load_lenient
from tools.mapgen import zonefile

GENERATED = 'addons/remapster/metadata/generated/markers'
MATCHED, PAIRED = 40, 250     # px: what the gatherers' report calls `matched`, and how far apart it still pairs
PX = 4                        # pixels of a 2048 picture in a map unit
UNITS = 512
NEAR = 24 / PX                # a marker stands on a floor that is this near
BESIDE = 32                   # an exit is at most one grid cell from the floor: old icons stand at the end of the drawn way
TRAVEL = ('homepoint', 'survival_guide', 'waypoint', 'protowaypoint')     # they stand where a player stands


class Stop(SystemExit):
    """Something the rules do not cover. The build ends here."""


@dataclass
class Frame:
    """How the world falls on a map: u = scale * east - off_x, v = -scale * north - off_y."""
    scale: float
    off_x: float
    off_y: float

    def units(self, east, north):
        return self.scale * east - self.off_x, -self.scale * north - self.off_y

    def world(self, u, v):
        return (u + self.off_x) / self.scale, -(v + self.off_y) / self.scale


@dataclass
class Map:
    zone: int
    id: int
    entry: dict                 # its entry in zone.json
    folder: str
    frame: Frame = None         # None: nobody has drawn it yet
    markers: list = field(default_factory=list)     # Placed

    @property
    def key(self):
        return f'{self.zone}/{self.id}'

    @property
    def home(self):
        """The map whose drawing it shows, when that is another."""
        return self.entry.get('same_as') or self.entry.get('part_of')

    def read(self, name):
        with open(os.path.join(self.folder, name), encoding='utf-8') as fh:
            return json.load(fh)

    def floor(self):
        """The floor that is drawn, as one shape."""
        if not hasattr(self, '_floor'):
            self._floor = shapely.union_all([shape(f['geometry']) for f in self.read('walkable.geojson')['features']
                                             if f['properties']['kind'] in ('walkable', 'interior')])
        return self._floor


@dataclass
class Placed:
    """An old or generated marker on a new map."""
    doc: dict                   # as its file has it
    floor: int                  # the old floor it comes from
    x: float
    y: float


def is_exit(marker):
    return marker.get('click') == 'transition'


def frame_of(m):
    """The map's Frame from its frame.json, checked; None for a map nobody has drawn."""
    if not os.path.exists(os.path.join(m.folder, 'frame.json')):
        return None
    doc = m.read('frame.json')
    r, b = doc['record'], doc['bounds']
    f = Frame(r['scale'] / 5, r['off_x'], r['off_y'])
    margin = b['margin_yalm']
    corners = (*f.units(b['x'][0] + margin, b['n'][1] - margin), *f.units(b['x'][1] - margin, b['n'][0] + margin))
    if doc['map'] != m.key or doc['s'] != f.scale or math.dist(corners, (0, 0, UNITS, UNITS)) > 0.01:
        raise Stop(f'{m.key}: its frame.json does not agree with itself: bounds on the map at {corners}, s {doc["s"]}')
    if doc['remapster_map'] != m.entry['remapster']:
        raise Stop(f'{m.key}: frame.json has it as old floor {doc["remapster_map"]}, zone.json as {m.entry["remapster"]}')
    return f


class Atlas:
    """The old and the new maps of all zones, and each old marker on its new map."""

    def __init__(self, repo='.'):
        self.repo = repo
        self.old = {int(n): load_lenient(p) for p in glob.glob(os.path.join(repo, OLD_ZONES, '*.json'))
                    if (n := os.path.basename(p)[:-5]).isdigit()}
        self.zones, self.maps = {}, {}
        for p in glob.glob(os.path.join(repo, zonefile.ZONES_DIR, '*', zonefile.FILE)):
            with open(p, encoding='utf-8') as fh:
                doc = json.load(fh)
            self.zones[doc['zone']] = doc
            for entry in doc['maps']:
                m = Map(doc['zone'], entry['id'], entry, os.path.join(os.path.dirname(p), str(entry['id'])))
                self.maps[m.key] = m
        self.notes = defaultdict(list)          # {what happened: [where]}, for the summary
        self._check()
        for m in self.maps.values():
            m.frame = frame_of(m)
        for zone in sorted(self.old):
            self._place(zone, self._new_markers(zone, repo))
            if left := self.unlinked(zone):
                self.notes['zones with old floors that no new map answers to'].append(
                    f'zone {zone}: {len(left)} floors with {sum(left.values())} markers: ' + ', '.join(f'{n} ({k})' for n, k in left.items()))

    def name(self, zone):
        """The zone's name: zone.json's, else what the comments of the old addon's files call it. None: nobody has one."""
        return self.zones.get(zone, {}).get('name') or zone_name(self.repo, zone) or None

    def _check(self):
        """The links hold together: what the rules take for granted."""
        for zone, doc in self.zones.items():
            if doc.get('type') not in zonefile.TYPES:
                raise Stop(f'zone {zone}: zone.json has the type {doc.get("type")!r}')
        for m in self.maps.values():
            n = m.entry.get('remapster')
            if n is not None and not 1 <= n <= len(self.old.get(m.zone, {}).get('maps', [])):
                raise Stop(f'{m.key}: zone.json links it to old floor {n}, which the zone does not have')
            if m.home and (n is not None or m.home not in self.maps or self.maps[m.home].home):
                raise Stop(f'{m.key}: shows the drawing of {m.home}, but has an old floor of its own, or that is no drawn map')
        for zone, doc in self.old.items():
            if doc.get('clone') and (doc.get('maps') or doc['clone'] not in self.old):
                raise Stop(f'zone {zone}: a clone of {doc["clone"]} with maps of its own, or of no zone')
            for n, floor in enumerate(doc.get('maps', []), 1):
                if (floor['width'], floor['height']) != (UNITS * PX, UNITS * PX):
                    raise Stop(f'zone {zone}, old floor {n}: its picture is {floor["width"]} x {floor["height"]}, not 2048')

    def _new_markers(self, zone, repo):
        """{old floor: the generated markers that no hand-placed one stands for}, as the gatherers' report pairs them."""
        path, out = os.path.join(repo, GENERATED, f'{zone}.json'), defaultdict(list)
        if os.path.exists(path):
            with open(path, encoding='utf-8') as fh:
                doc = json.load(fh)
            keys = {g['marker'] for floor in doc['maps'] for g in floor['markers']}
            for pair in report.compare_zone(zone, self.old[zone], doc, keys, MATCHED, PAIRED):
                if pair.status == 'new':
                    out[pair.map_index].append(pair.gen)
        return out

    # ---- from old floors to new maps ------------------------------------------------------------------------------

    def linked(self, zone, floor):
        """The game's maps of `zone` that show the old floor, those that look the same as another by way of that one."""
        source = self.old.get(zone, {}).get('clone') or zone
        out = []
        for entry in self.zones.get(zone, {'maps': []})['maps']:
            m = self.maps[f'{zone}/{entry["id"]}']
            shown = self.maps[m.entry['same_as']] if m.entry.get('same_as') else m
            if (shown.zone, shown.entry['remapster']) == (source, floor):
                out.append(m)
        return out

    def unlinked(self, zone):
        """{old floor: how many markers it has} of the floors that no map with a drawing of its own answers to."""
        return {n: len(floor.get('markers') or ()) for n, floor in enumerate(self.old[zone].get('maps', []), 1)
                if all(m.entry.get('empty') for m in self.linked(zone, n))}

    def _place(self, zone, new):
        pictures = defaultdict(list)
        for n, floor in enumerate(self.old[zone].get('maps', []), 1):
            pictures[floor['bg']].append(n)
        for floors in pictures.values():
            markers = [(n, a) for n in floors for a in (self.old[zone]['maps'][n - 1].get('markers') or []) + new[n]]
            self._place_picture(zone, floors, markers)

    def _place_picture(self, zone, floors, markers):
        """Puts the markers of one picture on its maps. Several floors, and several maps, can show the same picture."""
        where = f'zone {zone}, old floor {" and ".join(map(str, floors))}'
        maps = [m for n in floors for m in self.linked(zone, n) if not m.entry.get('empty')]
        boxes = {(b['scale'], b['x_offset'], b['y_offset']) for n in floors for b in self.old[zone]['maps'][n - 1].get('bounds') or ()
                 if box_transform(b, 0, 0)}
        if not maps:
            return                              # `unlinked` counts them
        if len(boxes) > 1:
            raise Stop(f'{where}: {len(boxes)} transforms of its own, on one map')
        # A box with numbers of its own says how the world falls on the picture. Without one the picture has the frame of
        # its map, and one with two maps shows each in that map's own frame.
        own = [Frame(2 * s, -2 * x, -2 * y) for s, x, y in boxes]
        sorts = len(maps) > 1
        if (own or sorts) and any(m.frame is None for m in maps):
            if markers:
                self.notes['markers that wait until all maps of their picture are drawn'].append(
                    f'{where}, maps {", ".join(m.key for m in maps)}: {len(markers)}')
            return
        seen = set()
        for n, a in markers:
            what = f'{where}: {a["marker"]}' + (f' at {a["x"]}, {a["y"]}' if 'x' in a else '')
            if 'x' not in a:
                self.notes['markers without a place'].append(what)
                continue
            spots = [(m, *self._spot(a, m, own)) for m in maps]
            if sorts:
                spots = [s for s in spots if s[0].floor().distance(Point(s[1:])) <= NEAR]
                if len(spots) != 1:
                    self.notes['markers on none or several of their picture\'s maps'].append(f'{what} ({len(spots)})')
                    continue
            m, x, y = spots[0]
            if not (0 <= x <= UNITS and 0 <= y <= UNITS):
                raise Stop(f'{what}: off map {m.key}, at {x:.1f}, {y:.1f} units')
            spot = m.key, a['marker'], round(x), round(y), a.get('zone'), a.get('map')
            if spot in seen:                    # the same marker on both floors with this picture
                continue
            seen.add(spot)
            m.markers.append(Placed(a, n, x, y))

    @staticmethod
    def _spot(a, m, own):
        """Where a marker is on map `m`, in units."""
        if m.frame and 'world' in a:            # a generated one knows its place in the world
            return m.frame.units(a['world']['x'], a['world']['y'])
        u, v = a['x'] / PX, a['y'] / PX
        return m.frame.units(*own[0].world(u, v)) if own else (u, v)

    # ---- exits ----------------------------------------------------------------------------------------------------

    def target(self, zone, floor, a):
        """The map an exit leads to, the game's number, or None when nothing says it. `a` is the marker, or {'zone': ...}
        for a label without one; it stands on `floor` (None: a map without an old floor) of `zone`."""
        there = a['zone']
        n = a.get('map')
        floors = self.old.get(there, {})
        floors = self.old[floors['clone']]['maps'] if floors.get('clone') else floors.get('maps', [])
        # the ways back from there to here
        back = [(k, b) for k, f in enumerate(floors, 1) for b in f.get('markers') or () if floor and b is not a
                and is_exit(b) and b['zone'] == zone and b.get('map') in (None, floor)]
        if n is None:
            ns = {1} if len(floors) == 1 else {k for k, _ in back}
            n = ns.pop() if len(ns) == 1 else None
        if n is None:
            only = zonefile.to_draw(self.zones[there]) if there in self.zones else []
            return only[0]['id'] if len(only) == 1 else None
        ids = {m.id for m in self.linked(there, n)}
        if len(ids) > 1:                        # two maps share that floor: the one its way back was put on
            ids = {m.id for m in self.linked(there, n) for p in m.markers
                   if any(p.doc is b for _, b in back) and p.doc['marker'] == a.get('marker')}
        return ids.pop() if len(ids) == 1 else None

    def exits(self, m, labels, shown):
        """The exits of a map: its labels that lead somewhere, and the old exits no label stands for. `labels` as labels.json has
        them, `shown` the ids of those that are drawn, by their id in labels.json."""
        ways = [p for p in m.markers if is_exit(p.doc)]
        ways = [(p, self.target(m.zone, p.floor, p.doc)) for p in ways]
        floor = m.entry.get('remapster')
        # An agent once wrote only the number of the zone (71/1).
        zone = lambda link: link['zone'] if isinstance(link, dict) else link
        named = [(a['id'], zone(a['link']), *(v / PX for v in a['anchor']['map'])) for a in labels if a.get('link')]
        near = sorted(('world' in p.doc, p.doc['marker'] == 'ferry', math.dist((x, y), (p.x, p.y)), i, k)
                      for i, (_, zone, x, y) in enumerate(named) for k, (p, _) in enumerate(ways)
                      if p.doc['zone'] == zone and report.family(p.doc['marker']) in ('zone', 'ferry'))
        pairs = {}                              # {label: its marker}: hand-placed before generated, ways to walk before ferries, the nearest first
        for *_, i, k in near:
            if i not in pairs and k not in pairs.values():
                pairs[i] = k
        leads = {i: ways[pairs[i]][1] if i in pairs else self.target(m.zone, floor, {'zone': named[i][1]}) for i in range(len(named))}
        # mapgen gives exits that are near each other and lead to the same place one label
        covered = set(pairs.values()) | {k for *_, d, i, k in near if d <= PAIRED / PX and leads[i] == ways[k][1]}
        # a label can stand far from its zone line, at the end of the road: its id still names the line, as `ref` does
        ids = {label for label, *_ in named}
        covered |= {k for k, (p, _) in enumerate(ways) if f'exit.zone_line:{p.doc.get("ref", "").split("->")[0]}' in ids}
        out = []
        for i, (label, zone, x, y) in enumerate(named):
            kind = ways[pairs[i]][0].doc['marker'] if i in pairs else 'zone'
            out.append({'label': shown.get(label), 'kind': None if label in shown else kind, 'x': x, 'y': y, 'zone': zone, 'map': leads[i]})
        for k, (p, to) in enumerate(ways):
            if k in covered:
                continue
            what = f'{m.key}: {p.doc["marker"]} to zone {p.doc["zone"]} at {p.x:.0f}, {p.y:.0f}'
            if m.frame and (off := m.floor().distance(Point(p.x, p.y))) > BESIDE:
                self.notes['exits left out, as they are not beside the drawn floor'].append(f'{what}, {off:.0f} units off')
                continue
            if any(zone == p.doc['zone'] for _, zone, *_ in named):
                self.notes['icons of another way to a zone that a label leads to'].append(what)
            out.append({'label': None, 'kind': p.doc['marker'], 'x': p.x, 'y': p.y, 'zone': p.doc['zone'], 'map': to})
        return out

    # ---- the common frame -----------------------------------------------------------------------------------------

    def off_floor(self):
        """[(pixels, map, marker)] of the travel markers, how far each is from the floor of its drawn map. They are placed by
        hand on the old pictures, so they show whether old and new maps have one frame."""
        return sorted((PX * m.floor().distance(Point(p.x, p.y)), m.key, p.doc['marker']) for m in self.maps.values() if m.frame
                      for p in m.markers if p.doc['marker'].startswith(TRAVEL))
