"""Builds the map pack of addons/remapster2 (README.md) from what git has. The format is crates/core/src/pack.rs."""
import argparse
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
from shapely import affinity
from shapely.geometry import Point

from tools import zonedata
from tools.mapgen import paper as mapgen_paper

from . import paper
from .kinds import Kinds
from .rules import NEAR, PX, UNITS, Atlas, Stop, is_exit

REPO = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = 'build/maps-pack'
FORMAT = 4                    # crates/core/src/pack.rs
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
# How many numbers each command of a path takes.
PATH = {'M': 2, 'L': 2, 'H': 1, 'V': 1, 'C': 6, 'Q': 4, 'A': 7, 'Z': 0}
# The label that stays when two overlap: ways out first, since a click on them leads somewhere, then what covers more ground.
PRIORITY = {'exit': 6, 'exit_city': 6, 'region': 5, 'area': 4, 'building': 3, 'water': 2, 'sea': 2, 'door': 1}
CELL = 32                     # map units in a grid cell
PLACE = {'maps', 'x', 'y'}
# What moving.json must say of each, and what it can.
FIELDS = {'bridge': ({'door', 'move', 'size', 'under', 'seconds'}, PLACE), 'lever': ({'door', 'move'}, PLACE),
          'lift': ({'door'}, PLACE | {'size', 'floors', 'round'}), 'gate': ({'door'}, PLACE | {'size', 'turn', 'seconds'})}
GATE_SECONDS = 0.5
THICK, ROOM = 1.7, 1.75        # map units: how thick a gate is at least, and the free square around a lever (crates/core/src/moving.rs)
SHIPS = {'airship', 'ferry', 'manaclipper'}      # crates/core/src/pack.rs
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


def map_data(atlas, m, svg, composed, kinds):
    """MapData of a map."""
    committed = m.read('labels.json')
    if committed['units'] != 'px':
        raise Stop(f'{m.key}: labels.json is in {committed["units"]}, not px')
    ids = {a['id'] for a in committed['labels']}
    shown, labels, strange = {}, [], 0
    for a in composed['labels']:
        own = a['id'].removeprefix('agent:')     # compose puts it before an id without a colon
        cls = a['class'].removeprefix('rm-mt-')
        if cls not in PRIORITY:
            raise Stop(f'{m.key}: the label {a["id"]} has the class {a["class"]}, which has no priority')
        if own not in ids:
            if cls.startswith('exit'):
                raise Stop(f'{m.key}: the exit {a["id"]} is not in labels.json, so nothing says where it leads')
            strange += 1
        shown[own] = a['id']
        labels.append({**a, 'priority': PRIORITY[cls]})
    if strange:
        atlas.notes['maps composed from another version than git has'].append(f'{m.key}: {strange} labels are not in labels.json')
    exits = atlas.exits(m, committed['labels'], shown)
    for e in exits:
        if e['kind']:
            e['kind'] = kinds.of_exit(m.zone, e['kind'])
    add_arrows(svg, labels, composed['leaders'], exits)
    marks = [(kinds.of_marker(m.zone, p.doc), p) for p in m.markers if not is_exit(p.doc)]
    return {'format': FORMAT, 'labels': labels, 'leaders': composed['leaders'], 'exits': [placed(e) for e in exits],
            'markers': [placed({'kind': kind, 'x': p.x, 'y': p.y}) for kind, p in marks if kind],
            'walls': walls_near(svg, composed['leaders'], exits), 'moving': moving(atlas, m), 'ships': ships(atlas, m)}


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
        if kind != 'bridge' and not all(0 <= v <= UNITS for v in at):
            raise Stop(f'{m.key}: {door} is off the map')
        if kind == 'lever':
            out.append({'door': door, 'at': there['at'], 'move': 'lever'})
            continue
        if not all(0 < v <= UNITS for v in there['size']):
            raise Stop(f'{m.key}: {door} has no size')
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
    make_room(m, out)
    return sorted(out, key=lambda one: list(FIELDS).index(one['move']))        # the last one lies on top


def make_room(m, all_of_them):
    """Moves each lever away from the gate or lift that it touches on the map: from a gate along the way, from a lift straight."""
    def square(at):
        return shapely.box(*(v - ROOM / 2 for v in at), *(v + ROOM / 2 for v in at))

    levers = [one for one in all_of_them if one['move'] == 'lever']
    taken = []
    for one in all_of_them:
        if one['move'] not in ('gate', 'lift'):
            continue
        (x, y), (w, h) = one['at'], one['size']
        h = max(h, THICK) if one['move'] == 'gate' else h
        body = affinity.rotate(shapely.box(x - w / 2, y - h / 2, x + w / 2, y + h / 2), one['turn'], use_radians=True)
        taken.append(body)
        for lever in levers:
            start, step = lever['at'], 0
            right, down = start[0] - x, start[1] - y
            if one['move'] == 'gate':
                sin, cos = math.sin(one['turn']), math.cos(one['turn'])
                right, down = (-sin, cos) if down * cos >= right * sin else (sin, -cos)
            far = math.hypot(right, down) or 1
            while square(lever['at']).intersects(body) and step < 100:
                step += 1
                lever['at'] = [round(v + step / 20 * by / far, 2) for v, by in zip(start, (right, down))]
    for lever in levers:
        if any(square(lever['at']).intersects(other) for other in taken) or not all(0 <= v <= UNITS for v in lever['at']):
            raise Stop(f'{m.key}: the lever {lever["door"]} has no room of its own on the map')
        taken.append(square(lever['at']))


def ships(atlas, m):
    """What the ships look like that a map shows, None when it shows none."""
    said = [s for s in zonedata.read(m.zone, zonedata.MOVING, atlas.repo) if 'ship' in s]
    if len(said) > 1 or any(s['ship'] not in SHIPS or not s.keys() <= {'ship', 'maps'} for s in said):
        raise Stop(f'zone {m.zone}: moving.json says something of ships that the pack tool does not know')
    return next((s['ship'] for s in said if m.id in s.get('maps', [m.id])), None)


def drawn_part(m, data):
    """[left, top, right, bottom] of what a map shows: its floor, the names and the exits, in map units."""
    if m.floor().is_empty:
        raise Stop(f'{m.key}: its map.svg has no floor')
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
    files, zones, drawn, kinds, wrong = {}, {}, {}, Kinds(atlas.repo), []
    for m in in_order(atlas):
        try:
            got = read_composed(folder, m) if m.frame else None
            if got:
                name = f'{m.zone}-{m.id}'
                files[f'{name}.svg'] = got[0].encode()
                drawn[m.key] = name, map_data(atlas, m, got[0], got[1], kinds)
                files[f'{name}.json'] = text(drawn[m.key][1])
        except (Exception, Stop) as e:           # all of them at once, each with its map
            wrong.append(str(e) if isinstance(e, Stop) else f'{m.key}: {type(e).__name__}: {e}')
    if wrong:
        raise Stop('\n'.join(wrong))
    for m in in_order(atlas):
        home = atlas.maps[m.home] if m.home else m
        if home.key not in drawn:
            continue
        name, data = drawn[home.key]
        if home.zone != m.zone and any(e['zone'] == home.zone for e in data['exits']):
            raise Stop(f'{m.key} shows the drawing of {home.key}, whose exits within zone {home.zone} would leave zone {m.zone}')
        check_theme(atlas, m, home)
        ship = atlas.ship(m.zone)
        decks = {'decks': atlas.zones[ship]['decks']} if ship is not None else {}
        zone = zones.setdefault(m.zone, {'type': atlas.zones[m.zone]['type'], 'maps': {}, **decks})
        # The decks have the names of the ship that this one looks like
        named = home if ship not in (None, m.zone) and home.zone == ship else m
        # zone.json gives the only map of a zone the zone's name, and that one the launcher knows
        own = named.entry['name'] if named.entry['name'] != atlas.zones[named.zone]['name'] else None
        zone['maps'][m.id] = {'file': name, 'name': own, 'scale': home.frame.scale, 'off_x': home.frame.off_x, 'off_y': home.frame.off_y,
                              'box': drawn_part(home, data)}
    if not drawn:
        raise Stop('no composed map, so no pack')
    sheet, tokens = paper.read(atlas.repo)
    files |= paper.make(sheet, tokens)
    files['index.json'] = text({'format': FORMAT, 'tones': {z: said['theme'] for z, said in sorted(atlas.listed.items()) if 'theme' in said},
                                'zones': zones, 'names': names(atlas, [data for _, data in drawn.values()]),
                                'kinds': dict(sorted(kinds.shown.items()))})
    if kinds.left:
        atlas.notes['kinds of markers that are left out'] = [f'{kind}: {n} ({why})' for (kind, why), n in sorted(kinds.left.items())]
    return files


def names(atlas, drawn):
    """{zone: its name} of all zones we know and those that the drawn maps lead to."""
    zones = sorted({*atlas.zones, *atlas.listed, *(e['zone'] for data in drawn for e in data['exits'])})
    found = {z: atlas.name(z) for z in zones}
    if without := [str(z) for z in zones if not found[z]]:
        atlas.notes['zones without a name'] = without
    return {z: n for z, n in found.items() if n}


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
    for what, where in atlas.notes.items():
        yield f'{what}: {len(where)}'
        yield from (f'  {w}' for w in where)
    count, worst = check_frame(atlas)
    if worst:
        yield f'{count} travel markers are on the floor of their map, the farthest {worst[0]:.1f} px off it ({worst[2]} on {worst[1]})'
    maps = json.loads(files['index.json'])['zones']
    entries = [x['file'] for z in maps.values() for x in z['maps'].values()]
    without = sum(1 for m in atlas.maps.values() if m.frame) - len(set(entries))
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
