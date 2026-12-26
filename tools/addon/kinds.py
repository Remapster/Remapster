"""Which markers the map shows, and as what: the table addons/remapster2/data/markers.toml, which explains itself, and the kinds
that stay out."""
import os
import re
import struct
import tomllib
from collections import Counter

from .rules import Stop

TABLE = 'addons/remapster2/data/markers.toml'
ICONS = 'addons/remapster2/data/themes/remapster/paper/icons'
LAYERS = ('travel', 'shops')
# The ordinary ways to another map. As an exit one needs no entry: the map draws exit.svg. Any other marker of these kinds is the
# far end of a way that goes only here, or one whose target nobody wrote down.
WAY = re.compile(r'(zone|map|drop|land)(_.*)?$')

LEFT_OUT = {kind: why for why, kinds in {
    'gathering': 'excavating harvesting logging mining',
    'treasure': 'chest coffer',
    'monsters and events': 'campaign_fort geas_fete_pop pop rieve_colonization rieve_lair unity_junction voidwatch_rift',
    # martello: a post in Abyssea that players keep in repair
    'quests and mechanisms': 'afflictor geyser lever lost_article martello mute questionmarks seed_afterglow seed_fragment',
    'services that are neither travel nor a shop': 'colosseum field_manual gobbiebox grounds_tome inn moogle_nomad pit synergyfurnace',
    # It gives a geomancer spells; the files spell it in two ways.
    'gives spells, takes nobody anywhere': 'geomagnetic_reservoir geomantic_reservoir',
    # From somewhere else: a player who stands here has nothing to look for.
    'only the spot where a warp ends': 'unity_arrival voidwatch_arrival',
}.items() for kind in kinds.split()}


class Kinds:
    """The table, and what a build has made of the markers so far."""

    def __init__(self, repo):
        self.shown = {}                 # {kind in the pack: its icon, layer and name}
        self.repo = repo
        self.left = Counter()           # {(kind, why it is left out): how many}
        with open(os.path.join(repo, TABLE), 'rb') as fh:
            try:
                self.table = tomllib.load(fh)
            except tomllib.TOMLDecodeError as e:
                raise Stop(f'{TABLE}: {e}')
        for key, e in self.table.items():
            if not isinstance(e, dict) or set(e) - {'marker', 'zones', 'anchor'} != {'icon', 'layer', 'name'} or ('marker' in e) != ('zones' in e):
                raise Stop(f'{TABLE}: [{key}] needs icon, layer and name, and marker and zones both or not at all')
            if e['layer'] not in LAYERS:
                raise Stop(f'{TABLE}: [{key}] has the layer {e["layer"]}, not {" or ".join(LAYERS)}')
            if '{N}' not in e['icon']:          # else it is looked for when one with a number comes
                self.look(key, e, e['icon'])
            if key in LEFT_OUT:
                raise Stop(f'{TABLE}: [{key}] is also in the list of kinds that stay out')

    def look(self, key, entry, icon):
        """How the pack has a picture: its name, and the point of it that is on the place as a share of its size."""
        path = os.path.join(self.repo, ICONS, icon)
        if not os.path.exists(f'{path}.png'):
            if not os.path.exists(f'{path}.svg'):
                raise Stop(f'{TABLE}: [{key}] has the icon {icon}, and there is no {ICONS}/{icon}.svg or .png')
            if 'anchor' in entry:
                raise Stop(f'{TABLE}: [{key}] has an anchor, which is in the pixels of a PNG, and {icon} is an SVG')
        if 'anchor' not in entry:
            return {'icon': icon}
        with open(f'{path}.png', 'rb') as fh:
            size = struct.unpack('>II', fh.read(24)[16:])
        anchor = entry['anchor']
        if not isinstance(anchor, list) or [type(v) for v in anchor] != [int, int] or not all(0 <= v <= s for v, s in zip(anchor, size)):
            raise Stop(f'{TABLE}: [{key}] has the anchor {anchor}, which is no pixel of {icon}.png, {size[0]} by {size[1]}')
        return {'icon': icon, 'anchor': [round(v / s, 4) for v, s in zip(anchor, size)]}

    def of_marker(self, zone, marker):
        """The kind that a marker of the zone has in the pack, None when the map leaves it out."""
        entry, what = self.find(zone, marker)
        if not entry:
            self.left[marker['marker'], what] += 1
            return None
        self.shown[what] = entry
        return what

    def of_exit(self, zone, kind):
        """The same for an exit, which is never left out: without an entry it keeps its kind."""
        entry, what = self.find(zone, {'marker': kind})
        if not entry:
            return kind
        self.shown[what] = entry
        return what

    def find(self, zone, marker):
        """(entry for the pack, kind), or (None, why the marker is left out)."""
        kind = marker['marker']
        family = re.sub(r'_(\d+|[a-z])$', '_N', kind)
        n = kind[len(family) - 1:] if family != kind else ''
        # A marker with a layer of its own is something else than its kind says.
        if marker.get('layer', LAYERS[0]) not in LAYERS:
            return None, f'"{marker.get("tooltip")}", its own layer is {marker["layer"]}'
        here = [k for k, e in self.table.items() if e.get('marker') in (kind, family) and zone in e['zones']]
        for key in here or [k for k in (kind, family) if k in self.table and 'marker' not in self.table[k]]:
            e = self.table[key]
            name = e['name'].replace('{NN}', n.zfill(2)).replace('{N}', n.upper())
            return {**self.look(key, e, e['icon'].replace('{N}', n)), 'layer': e['layer'], 'name': name}, re.sub('_N$', f'_{n}', key)
        if WAY.match(kind):
            return None, 'the end of a one-way passage, or a way without a target'
        if kind in LEFT_OUT:
            return None, LEFT_OUT[kind]
        raise Stop(f'zone {zone}: nobody has said what to do with the marker {kind}. Give it an entry in {TABLE}, or name it in '
                   f'LEFT_OUT of tools/addon/kinds.py')
