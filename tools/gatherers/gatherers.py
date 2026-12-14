"""The gatherers: each turns rules + data into Marker candidates for one zone.

    zonelines  zone                           RID `z` boxes; destination from the box's link id (own)
    travel     home points, survival guides,  DAT entity names (own) + the position layer
               waypoints, Unity junctions, Eschan portals, veridical confluxes, geomagnetic founts
"""
import logging
import math
from collections import defaultdict
from dataclasses import dataclass, field

from . import rules as rules_mod

log = logging.getLogger(__name__)

TRAVEL_KEYS = ('homepoint', 'homepoint_*', 'survival_guide', 'waypoint', 'waypoint_*', 'protowaypoint',
               'unity_junction', 'eschan_portal', 'eschan_portal_*', 'verdical_conflux', 'verdical_conflux_*',
               'geomagnetic_fount')
ZONELINE_KEYS = ('zone',)  # zone_N, zone_to*, zone_from* are editorial (owner, 2026-12-14)
CLUSTER_YALMS = 30  # boxes of one exit to the same zone closer than this become one marker


@dataclass
class Marker:
    key: str
    gatherer: str
    world: tuple  # Windower axes (x east, y north, z height)
    tier: str
    source: str
    ref: str
    entity: dict = None
    dest_zone: int = None
    dest_map: int = None
    map_id: int = None  # client map id when the source knows it
    extra: dict = field(default_factory=dict)


@dataclass
class Unplaced:
    key: str
    gatherer: str
    reason: str
    entity: dict = None
    ref: str = None


def _entity_dict(e):
    return {'id': e.id, 'index': e.index, 'name': e.name}


# ----------------------------------------------------------------------------------------- zone lines

class RidLinks:
    """Every RID box of zones 0-299, indexed by box id, to resolve zone-line link ids across zones."""

    def __init__(self, client, zones=range(300)):
        self.by_id = defaultdict(list)
        self.departures = defaultdict(list)  # zone -> [(box, target box)] for links into another zone
        for z in zones:
            for b in client.rid_boxes(z):
                self.by_id[b.id].append(b)
        unresolved = 0
        for z in zones:
            for b in client.rid_boxes(z):
                if not (b.id.startswith('z') and b.link):
                    continue
                t = self.resolve(b.link)
                if t is None:
                    unresolved += 1
                elif t.zone != z:
                    self.departures[z].append((b, t))
        log.info('RID: %d box ids, %d zones with exits, %d unresolved links',
                 len(self.by_id), len(self.departures), unresolved)

    def resolve(self, link):
        hits = self.by_id.get(link, [])
        if len(hits) > 1:
            log.warning('RID link %s names %d boxes (zones %s); using the first', link, len(hits),
                        sorted({h.zone for h in hits}))
        return hits[0] if hits else None

    def has_exit(self, src, dst):
        return any(t.zone == dst for _, t in self.departures.get(src, ()))


def cluster(points, radius=CLUSTER_YALMS):
    """Group (x, north, height, payload) tuples: single-link clustering on 3D distance."""
    groups = []
    for p in points:
        near = [g for g in groups if any(math.dist(p[:3], q[:3]) < radius for q in g)]
        merged = [p] + [q for g in near for q in g]
        groups = [g for g in groups if g not in near] + [merged]
    return groups


def zonelines(zone, selected, links, atlas):
    """One `zone` marker per exit of `zone` into another zone.

    One-way direction (zone_to, zone_from) and the zone_N numbers are editorial (owner, 2026-12-14): the
    gatherer emits only `zone`, for every departure box, and never a marker for an arrival box.
    """
    out, unplaced = [], []
    rule = selected.get('zone')
    if rule is None:
        return out, unplaced
    exits = defaultdict(list)
    for box, target in links.departures.get(zone, ()):
        if rules_mod.match_rid(rule, zone, [box]):
            exits[target.zone].append((box.x, box.north, box.height, (box, target)))
    for dst, pts in sorted(exits.items()):
        for g in cluster(pts):
            out.append(_zoneline_marker(dst, g, atlas))
    return out, unplaced


def _zoneline_marker(dest, group, atlas):
    n = len(group)
    x, north, height = (sum(p[i] for p in group) / n for i in range(3))
    pairs = [p[3] for p in group]
    ref = ', '.join(sorted(f'{b.id}->{t.zone}/{t.id}' for b, t in pairs))
    dest_map = None
    dz = atlas.zone(dest)
    if len(dz.maps) > 1:  # the map the player lands on
        t = pairs[0][1]
        dest_map, _ = dz.choose_map(t.x, t.north, t.height)
    return Marker('zone', 'zonelines', (x, north, height), 'own', 'dat_rid', ref, dest_zone=dest, dest_map=dest_map)


# ---------------------------------------------------------------------------------------- travel network

def travel(zone, selected, client, layer):
    """Named travel entities from the DAT; positions from the position layer."""
    claims = defaultdict(list)  # entity id -> [(rule, matcher, entity)]
    for key in sorted(selected):
        rule = selected[key]
        if rule.gather != 'entity':
            continue
        for e, m in rules_mod.match_entities(rule, zone, client.entities(zone)):
            claims[e.id].append((rule, m, e))

    out, unplaced = [], []
    by_name = defaultdict(list)
    for e in client.entities(zone):
        by_name[e.name].append(e)
    for eid, cs in sorted(claims.items()):
        specific = [c for c in cs if c[1].zones is not None]
        if len(cs) > 1 and len(specific) == 1:
            cs = specific  # a zone-restricted rule beats a general one (homepoint vs homepoint_1 in 137)
        if len(cs) > 1:
            log.warning('zone %d entity %d %r claimed by %s', zone, eid, cs[0][2].name, [c[0].key for c in cs])
        for rule, m, e in cs:
            p = layer.lookup(e, m, by_name[e.name])
            if p is None:
                unplaced.append(Unplaced(rule.key, 'travel', layer.miss_reason, _entity_dict(e)))
                continue
            out.append(Marker(rule.key, 'travel', (p.x, p.y, p.z), p.tier, p.source, p.ref, _entity_dict(e),
                              map_id=p.map_id))
    return out, unplaced
