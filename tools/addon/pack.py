"""Builds the map pack of addons/remapster (README.md) from what git has. The format is crates/core/src/pack.rs."""
import argparse
import dataclasses
import glob
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import tempfile

import shapely
import zstandard
from shapely.geometry import Point

from tools import zonedata
from tools.mapgen import paper as mapgen_paper

from . import areas, paper
from .kinds import Kinds
from .rules import NEAR, PX, UNITS, Atlas, Stop, is_exit

REPO = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = 'build/maps-pack'
# The hand-drawn ways and notes, each over all of the map that its name has, such as 7-0.png: by Spalose, from the first addon.
ROUTES = 'addons/remapster/routes'
FORMAT = 4                    # crates/core/src/pack.rs
VERSION = 'zones/version.txt'  # of the maps
COMPOSED_FORMAT = 2           # tools/mapgen/addon.py
LEVEL = 19
AT_ONCE = min(8, os.cpu_count() or 1)
SUMS = 'SHA256SUMS'
# The lines that are drawn as walls, and how far from a place its name can get, in map units: closer in it is nearer.
WALL = re.compile(r'<path class="rm-(?:f-ink|m-wall_built|m-building)(?: (?:fill|stroke)-\w+)?" d="([^"]*)"')
WALLS_NEAR = 90
# The arrow at an exit, as compose draws it: a line and a head, whose first point is the tip.
ARROW = re.compile(r'<path class="rm-m-leader stroke-\w+" d="M([\d.]+),([\d.]+) [^"]*"/><path class="rm-f-label fill-\w+" d="M([\d.]+),([\d.]+) ')
ARROW_NEAR = 40               # how far a tip can be from the name it belongs to, in map units
# All that the drawing has of an exit besides its name: the arrow, or the way there.
WAY_OUT = re.compile(r'<path class="[^"]*\b(?:stroke|fill)-way_out"[^>]*/>')
# How many numbers each command of a path takes.
PATH = {'M': 2, 'L': 2, 'H': 1, 'V': 1, 'C': 6, 'Q': 4, 'A': 7, 'Z': 0}
# The label that stays when two overlap: ways out first, since a click on them leads somewhere, then what covers more ground.
PRIORITY = {'exit': 6, 'exit_city': 6, 'region': 5, 'area': 4, 'building': 3, 'water': 2, 'sea': 2, 'door': 1}
CELL = 32                     # map units in a grid cell
PLACE = {'maps', 'x', 'y'}
# What moving.json must say of each, and what it can.
FIELDS = {'bridge': ({'door', 'move', 'size', 'under', 'seconds'}, PLACE), 'gate': ({'door'}, PLACE | {'size', 'turn', 'seconds'}),
          'gas': ({'door', 'move'}, PLACE | {'size'}), 'lift': ({'door'}, PLACE | {'size', 'floors', 'round'})}
GATE_SECONDS = 0.5
SHIPS = {'airship', 'ferry', 'manaclipper'}      # crates/core/src/pack.rs
BOX = re.compile(r'legend\.\d+')         # a name in the box of the signs, tools/mapgen/signs.py: it stands for all ways into its zone, so it leads nowhere
NUMBER = re.compile(r'Map #(\d+)')     # how the second line of a title begins that has a number, tools/mapgen/title.py
MANY, SECONDS = 200, 60        # as many on a map, and as long, as the addon takes (crates/core/src/pack.rs)


def compose(maps, folder):
    """Runs `mg compose-addon` on these maps. A map it refuses is left out; it says why itself."""
    # A few at the same time, as each takes seconds.
    parts = [p for n in range(AT_ONCE) if (p := [m.key for m in maps[n::AT_ONCE]])]
    runs = [subprocess.Popen([sys.executable, '-m', 'tools.mapgen', 'compose-addon', '--out', folder, *part], cwd=REPO) for part in parts]
    if any([r.wait() not in (0, 1) for r in runs]):
        raise Stop('mg compose-addon does not run; give the files it made with --composed')


def read_composed(folder, m):
    """(svg, data) of a map from compose-addon's folder, None when it has none."""
    name = os.path.join(folder, f'{m.zone}-{m.id}')
    if not (os.path.exists(f'{name}.svg') and os.path.exists(f'{name}.json')):
        return None
    with open(f'{name}.svg', encoding='utf-8') as svg, open(f'{name}.json', encoding='utf-8') as data:
        svg, data = svg.read(), json.load(data)
    head = re.search(r'<svg[^>]* data-format="(\d+)"', svg)
    if data['format'] != COMPOSED_FORMAT or not head or int(head[1]) != COMPOSED_FORMAT:
        raise Stop(f'{name}: not format {COMPOSED_FORMAT} of compose-addon')
    if (data['map'], data['scale'], data['off_x'], data['off_y']) != (m.key, m.frame.scale, m.frame.off_x, m.frame.off_y):
        raise Stop(f'{name}: made with another frame than zones/{m.key}/frame.json has')
    return svg, data


def path_lines(d):
    """The lines of an SVG path, each a list of points. A curve is a straight line to its end."""
    lines, at = [], (0.0, 0.0)
    for c, numbers in re.findall(r'([A-Za-z])([^A-Za-z]*)', d):
        n = [float(v) for v in re.findall(r'-?(?:\d+\.?\d*|\.\d+)', numbers)]
        size = PATH.get(c.upper())
        if size is None or (len(n) % size if size else n):
            raise Stop(f'a wall with a path that the pack tool does not know: {c}{numbers}')
        if c in 'Zz':
            lines[-1].append(lines[-1][0])
            at = lines[-1][0]
        for i in range(0, len(n), size or 1):
            by = at if c.islower() else (0.0, 0.0)
            x, y = (at[0], by[1] + n[i]) if c in 'Vv' else (by[0] + n[i], at[1]) if c in 'Hh' else (by[0] + n[i + size - 2], by[1] + n[i + size - 1])
            at = x, y
            if c in 'Mm' and i == 0:
                lines.append([at])
            else:
                lines[-1].append(at)
    return lines


def walls_near(svg, leaders, exits):
    """The drawn walls near each place whose name has a leader, as lines: such a name can be moved clear of them. An exit's name
    has a plate, so it can lie on a wall."""
    names = {e['label'] for e in exits}
    places = [a['points'][0] for a in leaders if a['label'] not in names]
    lines = [a for d in WALL.findall(svg) for a in path_lines(d) if len(a) > 1]
    if not places or not lines:
        return []
    near = shapely.union_all(shapely.buffer(shapely.points(places), WALLS_NEAR))
    cut = shapely.intersection(shapely.simplify([shapely.LineString(a) for a in lines], 0.4), near)
    return [[[round(v, 1) for v in p] for p in a.coords] for a in shapely.get_parts(cut) if len(a.coords) > 1]


def add_arrows(svg, labels, leaders, exits):
    """Gives each exit the arrow that is drawn beside its name, from its start to its tip: the name has to keep clear of it when
    it comes in. An arrow belongs to the name nearest to its tip; a name with a leader has none."""
    led = {a['label'] for a in leaders}
    arrows = [[float(v) for v in a] for a in ARROW.findall(svg)]
    names = {a['id']: a for a in labels}
    near = sorted((text_box(names[e['label']]).distance(Point(a[2:])), i, k) for i, a in enumerate(arrows)
                  for k, e in enumerate(exits) if e['label'] in names and e['label'] not in led)
    taken = set()
    for far, i, k in near:
        if far <= ARROW_NEAR and i not in taken and 'arrow' not in exits[k]:
            taken.add(i)
            exits[k]['arrow'] = [arrows[i][:2], arrows[i][2:]]


def text_box(label):
    """About where a label's text is; a letter is half as wide as it is high."""
    size = float(str(label['style'].get('font-size', 9)).removesuffix('px'))
    boxes = []
    for line in label['lines']:
        wide = len(line['text']) * size / 2
        left = line['x'] - {'start': 0, 'end': wide}.get(label['anchor'], wide / 2)
        boxes.append(shapely.box(left, line['y'] - 0.7 * size, left + wide, line['y']))
    return shapely.union_all(boxes)


def check_theme(atlas, m, home):
    """The drawing must have the colours of the zone's theme: its paper goes over it."""
    theme = atlas.listed.get(m.zone, {}).get('theme', mapgen_paper.DEFAULT)
    with open(os.path.join(home.folder, 'map.svg'), encoding='utf-8') as svg:
        drawn = mapgen_paper.drawn(svg.read(1 << 16))
    if drawn != theme:
        raise Stop(f'{m.key}: the theme of its zone is {theme}, but {home.key} is drawn in the colours of {drawn}: run `mg compose {home.key}`')


def leads_away(label):
    """Whether a name of labels.json is that of a way out, not of a place. That of a conflux or a teleporter often has no link, only its id says it."""
    return bool(label.get('link')) or label['id'].startswith('teleport.')


def without_exits(m, svg, composed):
    """(svg, composed) of a drawing for a zone that has its own exits (Atlas.has_own): without the exits of the zone it was drawn in, their names
    and their arrows. The names of places stay."""
    if signs_of(m):
        raise Stop(f'{m.key}: has signs with numbers at its ways out, so its drawing cannot show the exits of another zone')
    ways = {a['id'] for a in m.read('labels.json')['labels'] if leads_away(a)}
    gone = {a['id'] for a in composed['labels'] if a['id'].removeprefix('agent:') in ways or a['class'].startswith('rm-mt-exit')}
    keep = lambda key, field: [a for a in composed[key] if a[field] not in gone]
    return WAY_OUT.sub('', svg), {**composed, 'labels': keep('labels', 'id'), 'leaders': keep('leaders', 'label')}


def map_data(atlas, m, svg, composed, kinds):
    """MapData of a map."""
    committed = m.read('labels.json')
    if committed['units'] != 'px':
        raise Stop(f'{m.key}: labels.json is in {committed["units"]}, not px')
    if m.home:              # the exits of the zone it was drawn in, see without_exits
        committed['labels'] = [a for a in committed['labels'] if not leads_away(a)]
    ids, signs = {a['id'] for a in committed['labels']}, signs_of(m)
    numbers = {f'sign.{i}.number': i for i in signs}
    shown, labels, strange = {}, [], 0
    for a in composed['labels']:
        own = numbers.get(a['id']) or a['id'].removeprefix('agent:')     # compose puts it before an id without a colon
        cls = a['class'].removeprefix('rm-mt-')
        if cls not in PRIORITY:
            raise Stop(f'{m.key}: the label {a["id"]} has the class {a["class"]}, which has no priority')
        if own not in ids and own not in signs and not BOX.fullmatch(own):
            if cls.startswith('exit'):
                raise Stop(f'{m.key}: the exit {a["id"]} is not in labels.json, so nothing says where it leads')
            strange += 1
        shown[own] = a['id']
        labels.append({**a, 'priority': PRIORITY[cls]})
    if strange:
        atlas.notes['maps composed from another version than git has'].append(f'{m.key}: {strange} labels are not in labels.json')
    # A number is in place of a name, which can be missing in labels.json or stand for several ways there: its sign says where it is and leads.
    signed = {i: {'id': i, 'link': {'zone': signs[i]['zone']}, 'anchor': {'map': signs[i]['at']}} for i in shown if i in signs}
    exits = atlas.exits(m, [*(a for a in committed['labels'] if a['id'] not in signed), *signed.values()], shown)
    for e in exits:
        if e['kind']:
            e['kind'] = kinds.of_exit(m.zone, e['kind'])
    # A number stands at its way and not at the tip of an arrow, even where there is one: the addon would move it past the tip.
    add_arrows(svg, labels, composed['leaders'], [e for e in exits if e['label'] not in numbers])
    marks = [(kinds.of_marker(m.zone, p.doc), p) for p in m.markers if not is_exit(p.doc)]
    return {'format': FORMAT, 'labels': labels, 'leaders': composed['leaders'], 'exits': [placed(e) for e in exits],
            'markers': [placed({'kind': kind, 'x': p.x, 'y': p.y}) for kind, p in marks if kind],
            'walls': walls_near(svg, composed['leaders'], exits), 'moving': moving(atlas, m), 'ships': ships(atlas, m)}


def signs_of(m):
    """{exit: its sign} of a map with signs at many ways into one zone (mapgen's SPEC 57). Only `generated` says where a way is and leads: by
    hand a sign can be moved or hidden."""
    if not os.path.exists(os.path.join(m.folder, 'signs.json')):
        return {}
    return (m.read('signs.json').get('generated') or {}).get('signs') or {}


def moving(atlas, m):
    """The things on a map that move: what moving.json says of each, over what the tool found in the game's files."""
    found = {p['door']: p for p in zonedata.read(m.zone, zonedata.GENERATED_MOVING, atlas.repo)}
    out = []
    for said in zonedata.read(m.zone, zonedata.MOVING, atlas.repo):
        if 'ship' in said:
            continue
        door = said['door']
        if door not in found:
            raise Stop(f'zone {m.zone}: moving.generated.json has no {door}: run `python -m tools.gatherers.moving {m.zone}`')
        kind = 'lift' if door.startswith('@') else said.get('move', 'gate')
        needs, can = FIELDS.get(kind, ((), ()))
        if not needs or not needs <= said.keys() <= needs | can:
            raise Stop(f'zone {m.zone}: moving.json says something of {door} that the pack tool does not know, or not enough')
        p = {'seconds': GATE_SECONDS, **found[door], **said}
        if not 0 < p['seconds'] <= SECONDS:
            raise Stop(f'zone {m.zone}: {door} cannot take {p["seconds"]} seconds')
        if m.id not in p['maps']:
            continue
        at, size = m.frame.units(p['x'], p['y']), [m.frame.scale * v for v in p['size']]
        there = {'door': door, 'at': [round(v, 2) for v in at], 'size': [round(v, 2) for v in size]}
        if kind != 'bridge' and not (all(0 <= v <= UNITS for v in at) and all(0 < v <= UNITS for v in there['size'])):
            raise Stop(f'{m.key}: {door} is off the map or has no size')
        if kind == 'gas':
            out.append({**there, 'move': 'gas'})
            continue
        if kind == 'lift':
            floors = p['floors'].get(str(m.id))
            if not floors:
                raise Stop(f'{m.key}: nobody knows how high the floor beside the lift {door} is. Say so with `floors`')
            # The game's heights count down, those of the addon up.
            out.append({**there, 'move': 'lift', 'turn': p['turn'], 'floors': [0 - v for v in floors],
                        **({'round': True} if p.get('round') else {})})
            continue
        if kind == 'gate':
            # The addon gets the longer side first.
            (long, thick), across = there['size'], there['size'][0] < there['size'][1]
            out.append({**there, 'move': 'gate', 'size': [thick, long] if across else [long, thick],
                        'turn': round(p['turn'] + (math.pi / 2 if across else 0), 4), 'seconds': p['seconds']})
            continue
        if p['turn']:
            raise Stop(f'{m.key}: the bridge {door} is turned, which the addon cannot draw')
        for far in ([0, 0], p['under']):
            if not all(v / 2 <= a + CELL * cells <= UNITS - v / 2 for a, v, cells in zip(at, size, far)):
                raise Stop(f'{m.key}: the bridge {door}, or the ground that shows under it, is off the map')
        out.append({**there, 'move': 'bridge', 'seconds': p['seconds'], 'under': p['under'],
                    'arm': round(m.frame.scale * max(found[door]['size']) / 2, 2)})
    if len(out) > MANY:
        raise Stop(f'{m.key}: more than {MANY} things move')
    return out


def ships(atlas, m):
    """What the ships look like that a map shows, None when it shows none."""
    said = [s for s in zonedata.read(m.zone, zonedata.MOVING, atlas.repo) if 'ship' in s]
    if len(said) > 1 or any(s['ship'] not in SHIPS or not s.keys() <= {'ship', 'maps'} for s in said):
        raise Stop(f'zone {m.zone}: moving.json says something of ships that the pack tool does not know')
    return next((s['ship'] for s in said if m.id in s.get('maps', [m.id])), None)


def drawn_part(m, data):
    """[left, top, right, bottom] of what a map shows: its floor, the names and the exits, in map units."""
    if m.floor().is_empty:
        raise Stop(f'{m.key}: its map.svg has neither floor nor water')
    left, top, right, bottom = m.floor().bounds
    places = [(p['x'], p['y']) for p in [*data['exits'], *(line for a in data['labels'] for line in a['lines'])]]
    xs, ys = zip((left, top), (right, bottom), *places)
    return [round(min(max(v, 0), UNITS), 1) for v in (min(xs), min(ys), max(xs), max(ys))]


def placed(d):
    return {**d, 'x': round(d['x'], 2), 'y': round(d['y'], 2)}


def compose_and_build(atlas):
    """(the files of the pack, how many maps are in it) with every finished map. Stops when one of them does not compose."""
    maps = [m for m in in_order(atlas) if os.path.exists(os.path.join(m.folder, 'map.svg'))]
    with tempfile.TemporaryDirectory() as folder:
        compose(maps, folder)
        files = build(atlas, folder)
    if missing := [m.key for m in maps if f'{m.zone}-{m.id}.svg' not in files]:
        raise Stop(f'these finished maps do not compose: {", ".join(missing)}')
    return files, len(maps)


def build(atlas, folder):
    """{file name: its bytes, not packed yet} of the pack."""
    files, zones, numbers, drawn, kinds, wrong = {}, {}, {}, {}, Kinds(atlas.repo), []
    for m in in_order(atlas):
        try:
            got = read_composed(folder, m) if m.frame else None
            if got:
                name = f'{m.zone}-{m.id}'
                files[f'{name}.svg'] = got[0].encode()
                drawn[m.key] = name, map_data(atlas, m, got[0], got[1], kinds)
                files[f'{name}.json'] = text(drawn[m.key][1])
                files |= route(atlas.repo, name)
        except (Exception, Stop) as e:           # all of them at once, each with its map
            wrong.append(str(e) if isinstance(e, Stop) else f'{m.key}: {type(e).__name__}: {e}')
    apart = {}              # {(zone, the map whose drawing it shows): the first map of the zone that does, with its name in the pack and its data}
    for m in in_order(atlas):
        if not atlas.has_own(m) or m.home not in drawn or (m.zone, m.home) in apart:
            continue
        home = atlas.maps[m.home]
        try:
            svg, composed = without_exits(home, *read_composed(folder, home))
            data = map_data(atlas, dataclasses.replace(m, folder=home.folder, frame=atlas.frame_on(m)), svg, composed, kinds)
        except (Exception, Stop) as e:
            wrong.append(str(e) if isinstance(e, Stop) else f'{m.key}: {type(e).__name__}: {e}')
            continue
        # Most arenas have nothing of the kind, so the two are the same
        name = drawn[m.home][0] if (svg.encode(), data) == (files[f'{drawn[m.home][0]}.svg'], drawn[m.home][1]) else f'{m.zone}-{m.id}'
        files |= {f'{name}.svg': svg.encode(), f'{name}.json': text(data)}
        apart[m.zone, m.home] = m, name, data
    if wrong:
        raise Stop('\n'.join(wrong))
    for m in in_order(atlas):
        home = atlas.maps[m.home] if m.home else m
        if home.key not in drawn:
            continue
        first, name, data = apart.get((m.zone, m.home)) or (home, *drawn[home.key])
        if first is home and home.zone != m.zone and any(e['zone'] == home.zone for e in data['exits']):
            raise Stop(f'{m.key} shows the drawing of {home.key}, whose exits within zone {home.zone} would leave zone {m.zone}')
        check_theme(atlas, m, home)
        ship = atlas.ship(m.zone)
        decks = {'decks': atlas.zones[ship]['decks']} if ship is not None else {}
        zone = zones.setdefault(m.zone, {'type': atlas.zones[m.zone]['type'], 'maps': {}, **decks})
        # The decks have the names of the ship that this one looks like. A copy has that of its original: the addon lists the two as one
        named = first if atlas.is_copy(m) else home if ship not in (None, m.zone) and home.zone == ship else m
        # zone.json gives the only map of a zone the zone's name, and that one the launcher knows
        own = named.entry['name'] if named.entry['name'] != atlas.zones[named.zone]['name'] else None
        line = line_by_hand(home) or ''
        numbers[m.key] = number_of(m, home)
        frame = atlas.frame_on(m)
        zone['maps'][m.id] = {'file': name, 'name': own or (None if NUMBER.match(line) else line or None), 'scale': frame.scale, 'off_x': frame.off_x, 'off_y': frame.off_y,
                              'box': drawn_part(home, data), **({'route': True} if route(atlas.repo, name) else {}),
                              **({'areas': parts} if (parts := areas.for_map(atlas, m)) else {})}
    if not drawn:
        raise Stop('no composed map, so no pack')
    for zone, about in zones.items():
        add_numbers(atlas, zone, about['maps'], numbers)
    sheet, tokens = paper.read(atlas.repo)
    files |= paper.make(sheet, tokens)
    files['index.json'] = text({'format': FORMAT, 'version': maps_version(atlas.repo), 'tones': {z: said['theme'] for z, said in sorted(atlas.listed.items()) if 'theme' in said},
                                'zones': zones, 'names': names(atlas, [data for _, data in drawn.values()]),
                                'regions': regions(atlas, zones),
                                'kinds': dict(sorted(kinds.shown.items()))})
    if kinds.left:
        atlas.notes['kinds of markers that are left out'] = [f'{kind}: {n} ({why})' for (kind, why), n in sorted(kinds.left.items())]
    return files


def maps_version(repo):
    """The number of this set of maps, which goes up by one with each that is published: 1, 2, 3."""
    with open(os.path.join(repo, VERSION), encoding='utf-8') as fh:
        said = fh.read().strip()
    if not re.fullmatch(r'[1-9]\d{0,8}', said):
        raise Stop(f'{VERSION} has to be a number from 1 on, not {said!r}')
    return int(said)


def route(repo, name):
    """{its name in the pack: its bytes} for a map that has a hand-drawn way, else {}. The drawing goes before the picture."""
    for ending in ('svg', 'png'):
        path = os.path.join(repo, ROUTES, f'{name}.{ending}')
        if os.path.exists(path):
            with open(path, 'rb') as fh:
                return {f'route-{name}.{ending}': fh.read()}
    return {}


def names(atlas, drawn):
    """{zone: its name} of all zones we know and those that the drawn maps lead to."""
    zones = sorted({*atlas.zones, *atlas.listed, *(e['zone'] for data in drawn for e in data['exits'])})
    found = {z: atlas.name(z) for z in zones}
    if without := [str(z) for z in zones if not found[z]]:
        atlas.notes['zones without a name'] = without
    return {z: n for z, n in found.items() if n}


def line_by_hand(m):
    """The second line that an editor gave the title on the finished map, None when that is not by hand."""
    if not os.path.exists(os.path.join(m.folder, 'title.json')):
        return None
    return (m.read('title.json').get('by_hand') or {}).get('line')


def number_of(m, home):
    """The number that players know a map by, None without one: that of its own zone, which has other numbers than the zone of a shared drawing.
    zone.json has it, and compose takes it from there too: `generated` in title.json is only what the title's place was found for."""
    line = line_by_hand(home)
    if line is not None and (home.zone == m.zone or not NUMBER.match(line)):
        return int(said[1]) if (said := NUMBER.match(line)) else None
    if m.entry.get('part_of'):            # a piece of that map, on the same picture
        return home.entry.get('visual_id')
    return m.entry.get('visual_id') or (home.entry.get('visual_id') if home.zone == m.zone else None)


def add_numbers(atlas, zone, maps, numbers):
    """Gives each map without a name the number that players know it by, see number_of. One that has none gets the next number that is free in the zone,
    as the game's own number could be that of another map. The only map of a zone needs none."""
    if len({about['file'] for about in maps.values()}) == 1:
        return
    last = max((n for i in maps if (n := numbers[f'{zone}/{i}'])), default=0)
    for i, about in sorted(maps.items()):
        if about['name']:
            continue
        number = numbers[f'{zone}/{i}']
        if not number:
            # Two that show the same drawing are one map
            number = next((n for j, other in maps.items() if other['file'] == about['file'] and (n := other.get('number') or numbers[f'{zone}/{j}'])), None)
        if not number:
            number = last = last + 1
            atlas.notes['maps with a number that zone.json does not say'].append(f'{zone}/{i}: Map {number}')
        about['number'] = number
    said = [(a['file'], a['number']) for a in maps.values() if 'number' in a]
    if twice := sorted({n for file, n in said if any(n == other and file != its for its, other in said)}):
        atlas.notes['numbers that two maps of a zone have'].append(f'{zone}: {", ".join(map(str, twice))}')


def regions(atlas, zones):
    """The areas of zones/world.json with their regions, each with the numbers of its zones. The groups of an area that have no name
    are one region with the name of the area, and so are the zones that are in no group. `zones`: those with a map."""
    doc = zonedata.world(atlas.repo)
    areas, groups = [], {}
    for area in doc['regions']:
        found = {}
        for child in area['children']:
            name = child.get('label') or area['label']
            region = found.setdefault(name, {'name': name, 'zones': []})
            region['zones'] += [z['zone'] for z in child.get('children', [child])]
            if child.get('group'):
                groups[child['group']] = region
        areas.append({'name': area['label'], 'regions': list(found.values())})
    for zone in doc['other']:
        if zone.get('region') not in groups:
            raise Stop(f'zone {zone["zone"]}: `other` of zones/world.json has it in the region {zone.get("region")!r}, which is none of its groups')
        groups[zone['region']]['zones'].append(zone['zone'])
    there = {z for area in areas for region in area['regions'] for z in region['zones']}
    if nowhere := [str(z) for z in sorted(zones) if z not in there]:
        atlas.notes['zones with a map that are in no region'] = nowhere
    return areas


def in_order(atlas):
    return sorted(atlas.maps.values(), key=lambda m: (m.zone, m.id))


def text(data):
    return json.dumps(data, ensure_ascii=False, separators=(',', ':')).encode()


def write(files, out):
    """Packs the files into `out`, in place of the pack that is there. Returns {name in the pack: size}."""
    out = os.path.realpath(out)
    if out.startswith(REPO + os.sep) and not out.startswith(os.path.join(REPO, 'build') + os.sep):
        raise Stop(f'{out}: the pack is never committed, so inside the repository it goes under build/')
    os.makedirs(out, exist_ok=True)
    there = os.listdir(out)
    if strange := [n for n in there if n != SUMS and not n.endswith('.zst')]:
        raise Stop(f'{out} is not a map pack: it has {strange[0]}')
    for n in there:
        os.remove(os.path.join(out, n))
    packer = zstandard.ZstdCompressor(level=LEVEL, write_checksum=True)
    sizes, sums = {}, []
    for name in sorted(files):
        data = packer.compress(files[name])
        sizes[f'{name}.zst'] = len(data)
        sums.append(f'{hashlib.sha256(data).hexdigest()}  {name}.zst\n')
        with open(os.path.join(out, f'{name}.zst'), 'wb') as fh:
            fh.write(data)
    with open(os.path.join(out, SUMS), 'w', encoding='utf-8', newline='\n') as fh:
        fh.writelines(sums)
    return sizes


def check_frame(atlas):
    """Stops when a travel marker is not on the floor of its map. Returns how many were looked at, and the farthest."""
    off = atlas.off_floor()
    if off and off[-1][0] > NEAR * PX:
        raise Stop('{1}: {2} is {0:.0f} px off the drawn floor: the old and the new map have not the same frame'.format(*off[-1]))
    return len(off), off[-1] if off else None


def summary(atlas, files, sizes):
    """The lines to print."""
    for m in in_order(atlas):
        name = f'{m.zone}-{m.id}'
        if f'{name}.svg' in files:
            data = json.loads(files[f'{name}.json'])
            size = sizes[f'{name}.svg.zst'] + sizes[f'{name}.json.zst']
            yield (f'{m.key}: {size / 1024:.0f} KB ({len(files[f"{name}.svg"]) / 1024:.0f} KB unpacked), {len(data["labels"])} labels, '
                   f'{len(data["exits"])} exits, {len(data["markers"])} markers')
    papers = [f for f in files if f.startswith('paper-')]
    yield f'the paper of {len(papers)} themes: {sum(sizes[f"{f}.zst"] for f in papers) / 1024:.0f} KB'
    if routes := [f for f in files if f.startswith('route-')]:
        yield f'hand-drawn ways: {len(routes)}, {sum(sizes[f"{f}.zst"] for f in routes) / 1024:.0f} KB'
    for what, where in atlas.notes.items():
        yield f'{what}: {len(where)}'
        yield from (f'  {w}' for w in where)
    count, worst = check_frame(atlas)
    if worst:
        yield f'{count} travel markers are on the floor of their map, the farthest {worst[0]:.1f} px off it ({worst[2]} on {worst[1]})'
    maps = json.loads(files['index.json'])['zones']
    entries = [x['file'] for z in maps.values() for x in z['maps'].values()]
    without = sum(1 for m in atlas.maps.values() if m.frame and f'{m.zone}-{m.id}.svg' not in files)
    yield (f'{len(set(entries))} maps for {len(entries)} of the game\'s {len(atlas.maps)}, in {len(maps)} zones; '
           f'{without} finished maps without composed files are left out')
    yield f'{sum(sizes.values()) / 1e6:.1f} MB, {sum(map(len, files.values())) / 1e6:.1f} MB unpacked'


def main(argv=None):
    p = argparse.ArgumentParser(prog='python -m tools.addon.pack', description=__doc__)
    p.add_argument('--composed', help='a folder with the files of `mg compose-addon`; without it, that runs on every finished map')
    p.add_argument('--out', default=os.path.join(REPO, OUT), help=f'the folder of the pack (default: {OUT})')
    a = p.parse_args(argv)
    atlas = Atlas(REPO)
    check_frame(atlas)
    if a.composed:
        files = build(atlas, a.composed)
        known = {f'{m.zone}-{m.id}' for m in atlas.maps.values() if m.frame}
        strange = sorted({os.path.basename(f)[:-4] for f in glob.glob(os.path.join(a.composed, '*.svg'))} - known)
        if strange:
            print(f'composed, but not a finished map in zones/, so left out: {", ".join(strange)}')
    else:
        files, _ = compose_and_build(atlas)
    sizes = write(files, a.out)
    print('\n'.join(summary(atlas, files, sizes)))


if __name__ == '__main__':
    main()
