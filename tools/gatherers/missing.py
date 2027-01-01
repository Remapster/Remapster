"""The list of what remapster_capture shows as missing: `python3 -m tools.gatherers.missing <addon folder>/missing.lua`.

The game's name tables also list things that are not there, such as all five home points in 67 zones. So a thing is on the list
only as often as our own markers show it in the zone: a name and a number, no id and no position. That is what a player can finish.
"""
import json
import math
import os
import re
import sys

from tools import zonedata

from .dat import Client

# What everybody always sees and what stands in one place, as (its name in the game, our markers for it, things per marker).
# Left out: chests, gathering points, ??? and lost articles (they move), what reives and battles bring, and conquest guards (only
# those of one nation are there).
KINDS = [(re.compile(name), re.compile(marker), times) for name, marker, times in (
    *((f'Home Point #{n}', f'homepoint_{n}', 1) for n in range(1, 6)),
    ('Survival Guide', 'survival_guide', 1),
    ('Waypoint', 'waypoint_fs', 1),                           # at a frontier station
    ('Waypoint', r'waypoint_\d+', 1),                         # in the cities. In the field these are at bivouacs, see FIELD
    ('Proto-Waypoint', 'protowaypoint', 1),
    ('Telepoint', 'telepoint', 1),
    ('Undulating Confluence', 'undulating_confluence', 1),
    ('Swirling Vortex', 'swirling_vortex', 1),
    ('Scalable Area', 'climbing', 2),                         # one at each end
    ('Ethereal Junction', 'unity_junction', 1),
    ('Planar Rift', 'voidwatch_rift', 1),
    ('Geomagnetic Fount', 'geomagnetic_fount', 1),
    ('Geomantic Reservoir', 'geom(antic|agnetic)_reservoir', 1),
    ('Pincerstone', 'pincerstone', 1),
    *((f'(Eschan Portal|Ethereal Ingress) #{n}', f'eschan_portal_{n}', 1) for n in range(1, 16)),
    ('Ethereal Ingress', 'eschan_portal', 1),
    *((f'Veridical Conflux #0?{n}', f'verdical_conflux_0?{n}', 1) for n in range(16)),
    (r'[A-Z]{2}-\d\d Martello', 'martello', 1),
    ('The Afflictor', 'afflictor', 1),
    ('The Mute', 'mute', 1),
    ('Lever', 'lever', 1),
    ('Field Manual', 'field_manual', 1),
    ('Grounds Tome', 'grounds_tome', 1),
    ('Auction Counter', 'auctionhouse', 1),
    ('Synergy Furnace', 'synergyfurnace', 1),
    ('Nomad Moogle', 'moogle_nomad', 1),
    ('Ambuscade Tome', 'ambuscade', 1),
)]
FIELD = 'waypoint_fs'      # where this marker is, the other waypoints belong to bivouacs, and those are not always there
BATTLES = {182}            # Walk of Echoes: half of its confluxes are inside battles
SAME = 10  # yalms: two markers of a kind nearer than this are one thing, drawn on two maps or in two files


def places(markers):
    out = []
    for m in markers:
        if m.get('x') is None or all(math.dist((m['x'], m['y']), (o['x'], o['y'])) > SAME for o in out if o.get('x') is not None):
            out.append(m)
    return out


def trusted(marker):
    return marker['position'] == 'exact' and marker.get('source') != 'community'


def missing(names, markers, known=()):
    """[(name, how many)] of one zone. `names` are those of the game's table, `markers` ours, and `known` the names of the things
    that a gatherer has placed by their id, one for each."""
    out = []
    if any(m['marker'] == FIELD for m in markers):
        markers = [m for m in markers if m['marker'] == FIELD or not m['marker'].startswith('waypoint_')]
    for name, marker, times in KINDS:
        ours = places([m for m in markers if marker.fullmatch(m['marker'])])
        here = [n for n in names if name.fullmatch(n.strip())]
        many = min(len(here), times * len(ours))
        # Names are all we have, so one of several that we know cannot be told from the others: they go together.
        if many <= max(times * sum(map(trusted, ours)), sum(name.fullmatch(n.strip()) is not None for n in known)):
            continue
        each = {n: here.count(n) for n in here}
        if len(each) == 1:
            out.append((here[0], many))
        elif many == len(here):
            out.extend(each.items())
    return out


def _load(zone, file, key):
    path = os.path.join(zonedata.ZONES, str(zone), file)
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8') as fh:
        return json.load(fh)[key]


def lua(zones, date):
    """The file. `zones` is [(id, name, [(thing, how many)])]."""
    def text(s):
        return "'" + s.replace('\\', '\\\\').replace("'", "\\'") + "'"
    lines = [
        '-- What Remapster has no good position of yet, for each zone: the name in the game, and how many there are.',
        f"-- Made by tools/gatherers/missing.py of Remapster from the name tables of the game's files of {date} and our own markers.",
        '-- Do not change it by hand.', '', 'return {']
    for i, name, things in zones:
        lines += [f'    [{i}] = {{ zone = {text(name)},']
        row = '       '
        for thing, many in things:
            item = f' {{ {text(thing)}, {many} }},'
            if len(row + item) > 130:
                lines.append(row)
                row = '       '
            row += item
        lines += [row, '    },']
    return '\n'.join([*lines, '}', ''])


def main(out):
    client, zones = Client(), []
    for zone in sorted(int(z) for z in os.listdir(zonedata.ZONES) if z.isdigit() and int(z) not in BATTLES):
        markers = _load(zone, 'markers.json', 'markers') + _load(zone, 'exits.json', 'exits')
        known = [m['entity']['name'] for m in _load(zone, 'markers.generated.json', 'markers') if 'entity' in m]
        things = missing([e.name for e in client.entities(zone)], markers, known)
        if things:
            with open(os.path.join(zonedata.ZONES, str(zone), 'zone.json'), encoding='utf-8') as fh:
                zones.append((zone, json.load(fh)['name'], things))
    with open(out, 'w', encoding='ascii', newline='\n') as fh:
        fh.write(lua(zones, client.tables_date))
    print(f'{sum(many for *_, things in zones for _, many in things)} things in {len(zones)} zones')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__.split('\n', 1)[0])
    main(sys.argv[1])
