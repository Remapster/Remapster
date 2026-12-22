"""zones/<zone>/geometry_patch.json: what the editors change in the cut of a zone (zonecut.py, SPEC.md section 32). Our own code.

    {"format": "remapster-geometry-patch/1", "zone": 9,
     "maps": [{"id": 101, "name": "Lift", "scale": 5, "off_x": -256, "off_y": -256, "boxes": [{"x": [0, 9], "n": [0, 9], "h": [-9, 9]}]}],
     "moves": [{"hash": "3aa485558babb8be", "to": 7, "by": "akaden", "why": "...", "mesh": "el_kabe00j_t", "at": [-340.0, -197.9, -8.0]}]}

It comes after the rules and wins. `maps` are maps the game does not have, 101 to 127 (its own numbers end at 31; the
collision keeps a map's number in a byte): every object whose middle lies in a box goes to it. `scale`, `off_x` and
`off_y` are as in the client's map records. `moves` come after the boxes: the object with that hash goes to map `to`. The
hash covers the object's place, turn, size, points and triangles as the game file has them, so a changed object is another
one: its move is then reported (`left`), and the rest applies. `mesh` and `at` only tell an editor what it was.

`mapgen cut <zone> move|unmove|map|unmap` change the file. It is sorted, one map and one move per line, so that two editors'
changes merge.
"""
import argparse
import json
import os
import re
from types import SimpleNamespace

from . import zonefile
from .imgio import atomic_write

FILE = 'geometry_patch.json'
FORMAT = 'remapster-geometry-patch/1'
FIRST, LAST = 101, 127
COMMANDS = ('move', 'unmove', 'map', 'unmap')
HASH = re.compile(r'[0-9a-f]{16}')


def path(zone, repo='.'):
    return os.path.join(repo, zonefile.ZONES_DIR, str(zone), FILE)


def load(zone, repo='.'):
    """The zone's patch; one without maps or moves when it has none. SystemExit when it is not one."""
    p = path(zone, repo)
    try:
        with open(p, encoding='utf-8') as fh:
            doc = json.load(fh)
    except FileNotFoundError:
        return {'format': FORMAT, 'zone': int(zone), 'maps': [], 'moves': []}
    except ValueError as e:
        raise SystemExit(f'{p}: {e}') from None
    bad = problems(doc)
    if bad:
        raise SystemExit(f'{p}: ' + '; '.join(bad))
    return doc


def problems(doc):
    if not isinstance(doc, dict) or doc.get('format') != FORMAT:
        return [f'its format is not {FORMAT}']
    out, own = [], set()
    for m in doc.get('maps', []):
        i = m.get('id')
        if not isinstance(i, int) or not FIRST <= i <= LAST:
            out.append(f'map {i}: a map of our own has a number from {FIRST} to {LAST}')
        if i in own:
            out.append(f'map {i} is there twice')
        own.add(i)
        if not all(isinstance(m.get(k), (int, float)) for k in ('scale', 'off_x', 'off_y')) or m['scale'] <= 0:
            out.append(f'map {i}: scale, off_x and off_y are numbers, and scale is over 0')
        for b in m.get('boxes', []):
            if set(b) != {'x', 'n', 'h'} or not all(len(v) == 2 and v[0] < v[1] for v in b.values()):
                out.append(f'map {i}: a box is x, n and h, each [low, high]')
    seen = {}
    for m in doc.get('moves', []):
        h = m.get('hash')
        if not isinstance(h, str) or not HASH.fullmatch(h) or not isinstance(m.get('to'), int):
            out.append(f'move {h}: a move is a hash of 16 letters and digits, and the number of a map')
        elif seen.setdefault(h, m['to']) != m['to']:
            out.append(f'move {h}: it goes to {seen[h]} and to {m["to"]}')
    return out


def text(doc):
    row = lambda x: '  ' + json.dumps(x, ensure_ascii=False, sort_keys=True)
    rows = lambda xs: '[\n' + ',\n'.join(map(row, xs)) + '\n ]' if xs else '[]'
    return (f'{{\n "format": "{FORMAT}",\n "zone": {doc["zone"]},\n "maps": {rows(sorted(doc["maps"], key=lambda m: m["id"]))},\n'
            f' "moves": {rows(sorted(doc["moves"], key=lambda m: m["hash"]))}\n}}\n')


def save(doc, repo='.'):
    bad = problems(doc)
    if bad:
        raise SystemExit('; '.join(bad))
    p = path(doc['zone'], repo)
    if doc['maps'] or doc['moves']:
        atomic_write(p, text(doc))
    elif os.path.exists(p):
        os.remove(p)
    return p


def records(doc):
    """The patch's own maps like the client's map records: {id: record}."""
    return {m['id']: SimpleNamespace(map_id=m['id'], scale=m['scale'], off_x=m['off_x'], off_y=m['off_y'], file_id=None, zone=doc['zone'])
            for m in doc['maps']}


# ---- the commands: `mapgen cut <zone> move ...` ---------------------------------------------------------------------------

def _named(what, objects):
    """The object an editor named by its hash or, for a visible one, by its id (`0:459`)."""
    found = [o for o in objects if what in (o['hash'], o.get('id'))]
    if not found:
        raise SystemExit(f'{what}: the zone has no object of that hash or id (geometry.json lists them)')
    return found[0]


def _zone_json(zone, m, repo):
    """Put a map of our own into zone.json, or take it out (m: its id alone)."""
    doc = zonefile.load(zone, repo)
    if doc is None:
        return
    mid = m if isinstance(m, int) else m['id']
    was = next((x for x in doc['maps'] if x['id'] == mid), {'id': mid, 'name': None, 'remapster': None, 'image': None, 'linked_by': None})
    doc['maps'] = [x for x in doc['maps'] if x['id'] != mid] + ([] if isinstance(m, int) else [{**was, 'name': m.get('name')}])
    atomic_write(zonefile.path(zone, repo), zonefile.text(doc))


def main(zone, argv, client=None, repo='.'):
    from . import zonecut
    p = argparse.ArgumentParser(prog=f'python -m tools.mapgen cut {zone}', description=f'Change zones/{zone}/{FILE}, and cut the zone '
                                'again.')
    s = p.add_subparsers(dest='do', required=True)
    c = s.add_parser('move', help='give objects to another map')
    c.add_argument('objects', nargs='+', metavar='HASH|ID', help='as `cut` and geometry.json name them')
    c.add_argument('--to', type=int, required=True, metavar='MAP')
    c.add_argument('--by', required=True)
    c.add_argument('--why', required=True)
    c = s.add_parser('unmove', help='drop moves: the rules decide again')
    c.add_argument('objects', nargs='+', metavar='HASH')
    c = s.add_parser('map', help=f'add or change a map the game does not have ({FIRST} to {LAST}), with its boxes')
    c.add_argument('id', type=int)
    c.add_argument('--name')
    c.add_argument('--scale', type=float, help='as in the client\'s map records: 5 is one map unit per yalm')
    c.add_argument('--off', type=float, nargs=2, metavar=('X', 'Y'), help='the origin, as in the client\'s map records')
    c.add_argument('--box', type=float, nargs=6, action='append', metavar=('X0', 'X1', 'N0', 'N1', 'H0', 'H1'), help='world yalms, h '
                   'up; again for more. They replace the ones it had')
    c = s.add_parser('unmap', help='drop such a map and the moves to it')
    c.add_argument('id', type=int)
    a = p.parse_args(argv)
    doc = load(zone, repo)
    if a.do == 'move':
        geometry = zonecut.ensure(zone, client, repo)
        if str(a.to) not in geometry['maps']:
            raise SystemExit(f'zone {zone} has no map {a.to}: it has {", ".join(geometry["maps"])}')
        for what in a.objects:
            o = _named(what, geometry['objects'])
            doc['moves'] = [m for m in doc['moves'] if m['hash'] != o['hash']] + [
                {'hash': o['hash'], 'to': a.to, 'by': a.by, 'why': a.why, 'at': o['at'], **({'mesh': o['mesh']} if 'mesh' in o else {})}]
    elif a.do == 'unmove':
        gone = set(a.objects) - {m['hash'] for m in doc['moves']}
        if gone:
            raise SystemExit(f'no move of {", ".join(sorted(gone))} in {path(zone, repo)}')
        doc['moves'] = [m for m in doc['moves'] if m['hash'] not in a.objects]
    elif a.do == 'map':
        was = next((m for m in doc['maps'] if m['id'] == a.id), {'id': a.id, 'name': None, 'boxes': []})
        if 'scale' not in was and (a.scale is None or a.off is None):
            raise SystemExit(f'map {a.id} is new: it needs --scale and --off')
        new = {**was, **({'name': a.name} if a.name else {}), **({'scale': a.scale} if a.scale else {}),
               **({'off_x': a.off[0], 'off_y': a.off[1]} if a.off else {}),
               **({'boxes': [{'x': b[:2], 'n': b[2:4], 'h': b[4:]} for b in a.box]} if a.box else {})}
        doc['maps'] = [m for m in doc['maps'] if m['id'] != a.id] + [new]
    else:
        if a.id not in {m['id'] for m in doc['maps']}:
            raise SystemExit(f'no map {a.id} in {path(zone, repo)}')
        doc['maps'] = [m for m in doc['maps'] if m['id'] != a.id]
        doc['moves'] = [m for m in doc['moves'] if m['to'] != a.id]
    print(save(doc, repo))
    if a.do in ('map', 'unmap'):
        _zone_json(zone, a.id if a.do == 'unmap' else new, repo)
    print(zonecut.report(zonecut.ensure(zone, client, repo)))
    return 0
