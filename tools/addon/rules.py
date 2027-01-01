"""Which marker is on which map, and where its exits lead (README.md, "Rules").

The markers and exits are in zones/<zone>/ (docs/zone-data.md), each with its place in the world and the game's number of its
map. Places on a map are map units, 0 to 512 across it, and 4 px of the 2048 px sheet each.
"""
import glob
import json
import math
import os
from collections import defaultdict
from dataclasses import dataclass, field

import shapely
from lxml import etree
from shapely.geometry import Point

from tools import zonedata
from tools.gatherers import report
from tools.mapgen import svgread, zonefile
from tools.zonedata import is_exit

MATCHED, PAIRED = 40, 250     # px: what the gatherers' report calls `matched`, and how far apart it still pairs
PX = 4                        # pixels of a 2048 picture in a map unit
UNITS = 512
FLOOR = 'terrain.gen.walkable-L'     # the groups of map.svg with the drawn floor, one for each level (mapgen's SPEC 11)
WATER = 'water.gen.fill'
NEAR = 24 / PX                # a marker stands on a floor that is this near
BESIDE = 32                   # an exit is at most one grid cell from where players walk: an icon may stand at the end of the drawn way
DECKS = 100                   # as many boxes as the addon takes for a zone (crates/core/src/pack.rs)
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
    markers: list = field(default_factory=list)     # Placed, once it is drawn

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
        """The floor that is drawn, as one shape: that of map.svg. walkable.geojson will not do: its reached ground can go on
        far past what the map shows, and it has islands and plateaus that are drawn as `unreached`. A map that is only a pond has
        no floor: there it is the water."""
        if not hasattr(self, '_floor'):
            floor = self.drawn(FLOOR)
            self._floor = self.drawn(WATER) if floor.is_empty else floor
        return self._floor

    def drawn(self, group):
        """All that the groups of map.svg whose id begins with `group` cover, as one shape."""
        root = etree.parse(os.path.join(self.folder, 'map.svg'), etree.XMLParser(huge_tree=True)).getroot()
        return shapely.union_all([svgread.area_of(svgread.element_rings(e)) for g in root.iter('{*}g')
                                  if (g.get('id') or '').startswith(group) for e in g.iter(*(f'{{*}}{t}' for t in svgread.SHAPES))])


@dataclass
class Placed:
    """A marker on a drawn map."""
    doc: dict                   # as its file has it
    x: float
    y: float

    @property
    def generated(self):
        return 'gatherer' in self.doc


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
    """The maps of all zones, and the markers on those that are drawn."""

    def __init__(self, repo='.'):
        self.repo = repo
        self.zones, self.maps = {}, {}
        for p in glob.glob(os.path.join(repo, zonefile.ZONES_DIR, '*', zonefile.FILE)):
            with open(p, encoding='utf-8') as fh:
                doc = json.load(fh)
            self.zones[doc['zone']] = doc
            for entry in doc['maps']:
                m = Map(doc['zone'], entry['id'], entry, os.path.join(os.path.dirname(p), str(entry['id'])))
                self.maps[m.key] = m
        self.listed = zonedata.world_zones(repo)
        self.hand = {z: zonedata.placed(z, repo) for z in zonedata.zones(repo)}
        self.found = {z: zonedata.generated(z, repo) for z in self.hand}
        self.notes = defaultdict(list)          # {what happened: [where]}, for the summary
        self._check()
        for m in self.maps.values():
            m.frame = frame_of(m)
        for m in self.maps.values():
            self.frame_on(m)
        self._share()
        for zone in sorted(self.hand):
            self._place(zone)

    def name(self, zone):
        """The zone's name: zone.json's, else the one in zones/world.json. None: nobody has one."""
        return self.zones.get(zone, {}).get('name') or self.listed.get(zone, {}).get('name')

    def _check(self):
        """The links hold together: what the rules take for granted."""
        for zone, doc in self.zones.items():
            if doc.get('type') not in zonefile.TYPES:
                raise Stop(f'zone {zone}: zone.json has the type {doc.get("type")!r}')
        for m in self.maps.values():
            if m.home and (m.home not in self.maps or self.maps[m.home].home):
                raise Stop(f'{m.key}: shows the drawing of {m.home}, but that is no drawn map')
            # A same_as map may have a place in the old addon, as the ships have. What lies on it there would be lost: _place stops for that.
            if m.entry.get('part_of') and m.entry.get('remapster') is not None:
                raise Stop(f'{m.key}: is a part of {m.home}, but has an old floor of its own')

        for zone, doc in self.zones.items():
            if 'decks' in doc and not (isinstance(doc['decks'], list) and 0 < len(doc['decks']) <= DECKS and all(self._is_deck(zone, d) for d in doc['decks'])):
                raise Stop(f'zone {zone}: the decks in zone.json are not each a map of the zone with its x, n and h, from the lower end to the higher one')
        for zone in self.zones:
            ship = self.ship(zone)
            for i in {d['map'] for d in self.zones[ship]['decks']} if ship not in (None, zone) else ():
                if f'{zone}/{i}' not in self.maps or self.maps[f'{zone}/{i}'].entry.get('same_as') != f'{ship}/{i}':
                    raise Stop(f'zone {zone}: has the decks of zone {ship}, but no map {i} that is the same_as {ship}/{i}')

    def _share(self):
        """A zone that zones/world.json has as the `same_as` of another has the markers and exits of that one, and its exits within that zone stay
        in this one. Only where the drawings are of a third zone: else a map shows those of the zone that it is drawn in anyway."""
        for zone in set(self.zones) - {z for z in self.hand if self.hand[z] or self.found[z]}:
            of = self.listed.get(zone, {}).get('same_as')
            if of not in self.hand or not any(m.zone == zone and m.home and self.maps[m.home].zone not in (zone, of) for m in self.maps.values()):
                continue
            here = lambda a: {**a, 'to': {**a['to'], 'zone': zone}} if is_exit(a) and a['to']['zone'] == of else a
            self.hand[zone], self.found[zone] = [here(a) for a in self.hand[of]], [here(a) for a in self.found[of]]

    def has_own(self, m):
        """Whether a map shows the drawing of a map of another zone, but the exits and markers of its own zone: where that has any at all. A copy
        of a room has none: it is the same map as another one of its zone."""
        return bool(m.home and self.maps[m.home].zone != m.zone and not self.is_copy(m) and (self.hand.get(m.zone) or self.found.get(m.zone)))

    def is_copy(self, m):
        """Whether a map is a copy of a drawn room at another place of the world, such as an arena that a zone has three times."""
        return bool(m.entry.get('same_as') and m.entry.get('frame'))

    def frame_on(self, m):
        """The Frame that a map shows its drawing in: its own for a copy, else that of the map whose drawing it is. None: nobody has drawn that."""
        home = self.maps[m.home] if m.home else m
        if not self.is_copy(m) or not home.frame:
            return home.frame
        said = m.entry['frame']
        if not (isinstance(said, dict) and said.keys() == {'scale', 'off_x', 'off_y'} and all(type(v) in (int, float) and abs(v) < 1e6 for v in said.values())):
            raise Stop(f'{m.key}: its frame in zone.json is not a scale, an off_x and an off_y')
        f = Frame(said['scale'] / 5, said['off_x'], said['off_y'])
        if f.scale != home.frame.scale:
            raise Stop(f'{m.key}: has the scale {said["scale"]}, but {home.key}, whose drawing it shows, has {home.frame.scale * 5:g}')
        boxes = [d for d in self.zones[m.zone].get('decks', []) if d['map'] == m.id]
        if not boxes:
            raise Stop(f'{m.key}: is a copy of {home.key} at another place, but no box in decks says where')
        for d in boxes:
            (west, east), (south, north) = d['x'], d['n']
            ends = [f.units(v, 0)[0] for v in (west, east) if v is not None] + [f.units(0, v)[1] for v in (south, north) if v is not None]
            if not all(0 <= v <= UNITS for v in ends):
                raise Stop(f'{m.key}: its box x {d["x"]}, n {d["n"]} in decks is not on the sheet of {home.key}, but at {", ".join(f"{v:.0f}" for v in ends)} of {UNITS} units')
        return f

    def _is_deck(self, zone, deck):
        """Whether an entry of zone.json's decks is as docs/mapgen/SPEC.md, section 32, has it."""
        def side(ends):
            known = [v for v in ends if v is not None] if isinstance(ends, list) and len(ends) == 2 else [None]
            return all(type(v) in (int, float) and abs(v) < 1e5 for v in known) and (len(known) < 2 or known[0] < known[1])
        return (isinstance(deck, dict) and deck.keys() == {'map', 'x', 'n', 'h'} and type(deck['map']) is int and f'{zone}/{deck["map"]}' in self.maps
                and all(side(deck[k]) for k in 'xnh'))

    def ship(self, zone):
        """The zone whose decks this one has: itself, or the one that its maps are the same as. None: it has none."""
        homes = {int(m.entry['same_as'].split('/')[0]) for m in self.maps.values() if m.zone == zone and m.entry.get('same_as')}
        return next((z for z in (zone, *sorted(homes)) if 'decks' in self.zones[z]), None)

    def _place(self, zone):
        """Puts the zone's markers on its maps, the hand-placed ones first. Of the generated ones only those that no hand-placed
        one stands for, as the gatherers' report pairs them."""
        on, without, empty = defaultdict(list), 0, 0
        for a in self.hand[zone]:
            if a['map'] is None:
                without += 1
                continue
            m = self.maps.get(f'{zone}/{a["map"]}')
            if not m or m.home and not self.has_own(m):
                raise Stop(f'zone {zone}: {a["marker"]} is on map {a["map"]}, which the zone does not have, or not drawn there')
            if m.entry.get('empty'):
                empty += 1
            on[a['map']].append(a)
        if without:
            self.notes['markers without a map'].append(f'zone {zone}: {without}')
        if empty:
            self.notes['markers on a map that nobody draws, as it is empty'].append(f'zone {zone}: {empty}')
        made = defaultdict(list)
        for g in self.found[zone]:
            made[g['map']].append(g)
        for m in self.maps.values():
            frame = m.zone == zone and (self.frame_on(m) if self.has_own(m) else m.frame)
            if not frame:
                continue
            pixel = lambda i, x, y: [PX * v for v in frame.units(x, y)]
            pairs = report.compare_zone(zone, on[m.id], made[m.id], pixel, {g['marker'] for g in made[m.id]}, MATCHED, PAIRED)
            for a in on[m.id] + [p.gen for p in pairs if p.status == 'new']:
                x, y = frame.units(a['x'], a['y'])
                if not (0 <= x <= UNITS and 0 <= y <= UNITS):
                    raise Stop(f'{m.key}: {a["marker"]} at {a["x"]}, {a["y"]} is off the map, at {x:.1f}, {y:.1f} units')
                m.markers.append(Placed(a, x, y))

    # ---- exits ----------------------------------------------------------------------------------------------------

    def target(self, zone, i, to):
        """The map an exit of map `i` of `zone` leads to, the game's number, or None when nothing says it. `to` is the exit's, or
        {'zone': ...} for a label without a marker."""
        if 'map' in to:
            return to['map']
        there = to['zone']
        if 'old_floor' in to or there not in self.zones:
            return None
        # the ways back from there to here; a map that shows the drawing of another has the exits of that one, unless its zone has its own
        back = set()
        for entry in self.zones[there]['maps']:
            m = self.maps[f'{there}/{entry["id"]}']
            home = self.maps[m.home] if m.home and not self.has_own(m) else m
            if any(is_exit(b) and b['to'] is not to and b['map'] == home.id and b['to']['zone'] == zone and b['to'].get('map') in (None, i)
                   for b in self.hand.get(home.zone, ())):
                back.add(m.id)
        only = [m['id'] for m in zonefile.to_draw(self.zones[there])]
        found = back if len(back) == 1 else only
        return next(iter(found)) if len(found) == 1 else None

    def exits(self, m, labels, shown):
        """The exits of a map: its labels that lead somewhere, and the placed exits no label stands for. `labels` as labels.json has
        them, `shown` the ids of those that are drawn, by their id in labels.json."""
        ways = [p for p in m.markers if is_exit(p.doc)]
        ways = [(p, self.target(m.zone, m.id, p.doc['to'])) for p in ways]
        # An agent once wrote only the number of the zone (71/1).
        zone = lambda link: link['zone'] if isinstance(link, dict) else link
        if odd := [a['id'] for a in labels if a.get('link') and not isinstance(zone(a['link']), int)]:
            raise Stop(f'{m.key}: the link of {", ".join(odd)} in labels.json has no number of a zone')
        named = [(a['id'], zone(a['link']), *(v / PX for v in a['anchor']['map'])) for a in labels if a.get('link')]
        near = sorted((p.generated, p.doc['marker'] == 'ferry', math.dist((x, y), (p.x, p.y)), i, k)
                      for i, (_, zone, x, y) in enumerate(named) for k, (p, _) in enumerate(ways)
                      if p.doc['to']['zone'] == zone and report.family(p.doc['marker']) in ('zone', 'ferry'))
        pairs = {}                              # {label: its marker}: hand-placed before generated, ways to walk before ferries, the nearest first
        for *_, i, k in near:
            if i not in pairs and k not in pairs.values():
                pairs[i] = k
        leads = {i: ways[pairs[i]][1] if i in pairs else self.target(m.zone, m.id, {'zone': named[i][1]}) for i in range(len(named))}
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
            what = f'{m.key}: {p.doc["marker"]} to zone {p.doc["to"]["zone"]} at {p.x:.0f}, {p.y:.0f}'
            if m.frame and (off := self.off_ground(m, Point(p.x, p.y))) > BESIDE:
                self.notes['exits left out, as they are not beside where players walk'].append(f'{what}, {off:.0f} units off')
                continue
            if any(zone == p.doc['to']['zone'] for _, zone, *_ in named):
                self.notes['icons of another way to a zone that a label leads to'].append(what)
            out.append({'label': None, 'kind': p.doc['marker'], 'x': p.x, 'y': p.y, 'zone': p.doc['to']['zone'], 'map': to})
        return out

    def off_ground(self, m, place):
        """How far a place is from where players walk on a map: its drawn floor, and its water where zone.json says that people wade."""
        off = m.floor().distance(place)
        if off > BESIDE and m.entry.get('wade', self.zones[m.zone].get('wade')):
            water = m.drawn(WATER)
            off = off if water.is_empty else min(off, water.distance(place))
        return off

    # ---- the common frame -----------------------------------------------------------------------------------------

    def off_floor(self):
        """[(pixels, map, marker)] of the travel markers, how far each is from the floor of its drawn map. They are placed by
        hand, most of them on the pictures of the old addon, so they show whether the drawn maps have the frame of those."""
        return sorted((PX * m.floor().distance(Point(p.x, p.y)), m.key, p.doc['marker']) for m in self.maps.values() if m.frame
                      for p in m.markers if p.doc['marker'].startswith(TRAVEL))
