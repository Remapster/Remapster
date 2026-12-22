"""zones/<zone>/zone.json, the list of a zone's maps, and the names of a map (SPEC.md section 32). Our own code.

A map is `<zone>/<game map id>`: `9/3` in commands, `9-3` in branch and file names, zones/9/3/ in git and 9/3/ in the work
root's runs/ and cache/. The id is the number the game itself gives the map and carries on every collision piece.

- `9/3` (or `9-3`) is the game's map 3 of zone 9.
- `9` is the zone's map, where the zone has one to draw.
- `9_3` is Remapster's map 3, the way the addon's img/maps names its pictures: the commands look its game map up here
  and say which it is.

    {"format": "remapster-zone/1", "zone": 9, "name": "Pso'Xja",
     "maps": [{"id": 1, "name": null, "remapster": 1, "image": "9_1.png", "linked_by": "zone file id"}, ...],
     "remapster_only": [{"remapster": 2, "image": "9_2.png"}, ...]}

Where each field comes from (`mapgen zones` writes them again; it keeps what the editors wrote):
- `id`: the client's map records (FFXiMain.dll, tools/gatherers/dat.py);
- `remapster`, `image`: the map's place, from 1, in `maps` of the addon's (addons/remapster/) metadata/zones/<zone>.json, and its `bg`, a file
  of its img/maps. null: Remapster has no map for it. One Remapster map may show two of the game's (9/8 and 9/9 are its map 16);
- `linked_by`: what ties the two: `zone file id` (the `id` there), `zone file dat path` (its picture's DAT is the record's)
  or `only record` (both have one map);
- `name` of the zone: the comment on the first line of metadata/zones/<zone>.json; null without one;
- `remapster_only`: Remapster's maps that no map of the game answers to (its lift rooms in Pso'Xja, say);
- `name` of a map: the zone's when it has one map, else null until an editor gives one;
- `same_as`, `part_of`, `empty`: an editor's marks. `"same_as": "275/3"`: identical, drawn once, there. `"part_of": "50/0"`:
  drawn as part of that map. `"empty": true`: the game has the map, but no geometry of it. A marked map is not one to draw,
  so `50` is 50/0; naming it whole (`50/1`) still works.

Old data keeps Remapster's numbers: the addon's metadata/ and img/, and names from before 2026-12 (`map1` in old archives, old_id).
"""
import json
import os
import re
import sys

from .imgio import atomic_write

ZONES_DIR = 'zones'
FILE = 'zone.json'
FORMAT = 'remapster-zone/1'
KEY = re.compile(r'(\d+)(?:([/_-])(\d+))?')
MARKS = ('same_as', 'part_of', 'empty')


class NoMap(ValueError):
    """A key that names no map, or more than one; the message says which there are."""


def path(zone, repo='.'):
    return os.path.join(repo, ZONES_DIR, str(zone), FILE)


def load(zone, repo='.'):
    """The zone's zone.json, or None when it has none."""
    try:
        with open(path(zone, repo), encoding='utf-8') as fh:
            return json.load(fh)
    except FileNotFoundError:
        return None


def to_draw(doc):
    """The zone's maps without a mark that says they are drawn elsewhere or empty."""
    return [m for m in doc['maps'] if not any(m.get(k) for k in MARKS)]


def several(zone, repo='.'):
    """Whether the zone has more than one map to draw: `mapgen run <zone>` is then a zone run (zonerun.py)."""
    doc = load(zone, repo)
    return doc is not None and len(to_draw(doc)) > 1


def _list(zone, maps):
    return ', '.join(f'{zone}/{m["id"]}' + (f' ({m["name"]})' if m.get('name') else '') +
                     (f' (Remapster\'s map {m["remapster"]})' if m.get('remapster') else '') for m in maps)


def resolve(key, repo='.'):
    """(zone, game map id) of a key: `9/3`, `9-3`, `9` or Remapster's `9_3`. NoMap when it is none, or not of one map. A
    zone with no zone.json has no map of the game's to look up: `900` is then 900/0."""
    m = KEY.fullmatch(str(key).strip())
    if not m:
        raise NoMap(f'map key {key!r} is not <zone>, <zone>/<game map id> or Remapster\'s <zone>_<n>')
    zone, how, n = int(m[1]), m[2], int(m[3] or 0)
    if how in ('/', '-'):
        return zone, n
    doc = load(zone, repo)
    if doc is None:
        if how and n != 1:
            raise NoMap(f'{key}: no {path(zone, repo)} says which map of the game Remapster\'s map {n} is')
        return zone, 0
    if how:
        found = [x for x in doc['maps'] if x.get('remapster') == n]
        if len(found) == 1:
            return zone, found[0]['id']
        if found:
            raise NoMap(f'{key}: Remapster\'s map {n} shows {len(found)} maps of the game: name one, {_list(zone, found)}')
        why = 'the game has no map for it' if any(x['remapster'] == n for x in doc.get('remapster_only', [])) else \
            'there is none'
        raise NoMap(f'{key} is Remapster\'s map {n} of zone {zone}, and {why}. The zone has {_list(zone, doc["maps"])}')
    found = to_draw(doc)
    if len(found) == 1:
        return zone, found[0]['id']
    if found:
        raise NoMap(f'zone {zone} has {len(found)} maps: name one, {_list(zone, found)}')
    raise NoMap(f'zone {zone} has no map to draw: ' + ', '.join(f'{zone}/{x["id"]} ({_mark(x)})' for x in doc['maps']))


def _mark(x):
    return (f'the same as {x["same_as"]}' if x.get('same_as') else f'part of {x["part_of"]}' if x.get('part_of') else
            'no geometry of its own' if x.get('empty') else '')


def key_of(key, repo='.'):
    """The map's one name, '9/3', of any key `resolve` takes."""
    return '{}/{}'.format(*resolve(key, repo))


def file_name(key, repo='.'):
    """'9-3': the map in branch and file names."""
    return key_of(key, repo).replace('/', '-')


def told(key, repo='.', say=None):
    """`key_of` for a key an editor typed: what it stands for is said (stderr) when it is Remapster's, or of a map with a
    mark; SystemExit when it names no map."""
    say = say or (lambda text: print(text, file=sys.stderr))
    try:
        got = key_of(key, repo)
    except NoMap as e:
        raise SystemExit(str(e)) from None
    if '_' in str(key):
        say(f'{key} is Remapster\'s map {key.split("_")[1]}: the game\'s map {got}')
    mark = _mark(entry(got, repo))
    if mark:
        say(f'{got} is {mark} (zone.json)' if mark[0] != 'n' else f'{got} has {mark} (zone.json)')
    return got


def lone_zero(argv):
    """The words of a command without the 0 after a map key: `151/1 0` is 151/1. Roles add the 0 of `246 0`, a zone with
    one map. No zone has the number 0."""
    return [w for i, w in enumerate(argv) if not (w == '0' and i and re.fullmatch(r'\d+/\d+', argv[i - 1]))]


def is_key(text):
    return bool(KEY.fullmatch(text))


def entry(key, repo='.'):
    """The map's entry in zone.json, {} when it has none."""
    zone, mid = resolve(key, repo)
    return next((m for m in (load(zone, repo) or {'maps': []})['maps'] if m['id'] == mid), {})


def data_name(key, repo='.'):
    """The stem of the map's picture in the addon's img/maps (`245`, `151_1`). `9-3` for a map Remapster has no picture of, or one it shares with another map."""
    zone, mid = resolve(key, repo)
    doc = load(zone, repo)
    if doc is None:
        return f'{zone}-{mid}' if mid else str(zone)
    image = next((m.get('image') for m in doc['maps'] if m['id'] == mid), None)
    if image and sum(m.get('image') == image for m in doc['maps']) == 1:
        return os.path.splitext(image)[0]
    return f'{zone}-{mid}'


def old_id(zone, n, repo='.'):
    """The game map id of what was called `map<n>` until 2026-12 (old archives, a work root not moved yet: movenames.py), or
    None. Of several it is the first, which is the one the tools drew then. In a zone with no zone.json `map1` is map 0."""
    doc = load(zone, repo) or {'maps': [{'id': 0, 'remapster': 1}]}
    return next((m['id'] for m in doc['maps'] if m.get('remapster') == n), None)


# ---- writing it ---------------------------------------------------------------------------------------------------------

def links(records, entries, file_ids):
    """{game map id: (Remapster's number, how)} from a zone's client records and its `maps` in metadata/zones: by the map's
    `id`, else its picture's DAT, else when both have one map. The first to claim a map has it."""
    by_id, out = {r.map_id: r for r in records}, {}
    for n, e in enumerate(entries, 1):
        mid = e.get('id')
        ids, how = [m for m in (mid if isinstance(mid, list) else [mid]) if m in by_id], 'zone file id'
        if not ids:
            fids = {file_ids.get(d.get('dat', '').replace('\\', '/')) for d in e.get('dats') or ()} - {None}
            ids, how = [r.map_id for r in records if r.file_id in fids][:1], 'zone file dat path'
        if not ids and len(records) == len(entries) == 1:
            ids, how = [records[0].map_id], 'only record'
        for m in ids:
            out.setdefault(m, (n, how))
    return out


def build(zone, client, repo='.', file_ids=None):
    """The zone's zone.json as the client and metadata/ give it, with what the editors wrote in the one that is there; None for
    a zone the client has no map of."""
    from tools.gatherers.cli import zone_name
    from tools.gatherers.maps import ZONES_DIR as OLD
    from tools.gatherers.maps import load_lenient
    records = sorted(client.map_records().get(zone, []), key=lambda r: r.map_id)
    if not records:
        return None
    if file_ids is None:
        file_ids = {rel.replace('\\', '/'): fid for fid, rel in client.file_table().items()}
    p = os.path.join(repo, OLD, f'{zone}.json')
    entries = (load_lenient(p).get('maps') or []) if os.path.exists(p) else []
    by = links(records, entries, file_ids)
    had = {m['id']: m for m in (load(zone, repo) or {'maps': []})['maps']}
    title, maps = zone_name(repo, zone) or None, []
    for r in records:
        n, how = by.get(r.map_id, (None, None))
        was = had.get(r.map_id, {})
        maps.append({'id': r.map_id, 'name': was.get('name') or (title if len(records) == 1 else None), 'remapster': n,
                     'image': entries[n - 1].get('bg') if n else None, 'linked_by': how,
                     **{k: was[k] for k in MARKS if was.get(k)}})
    maps += [m for i, m in sorted(had.items()) if i not in {r.map_id for r in records}]       # an editor's own (101, ...)
    used = {n for n, _ in by.values()}
    rest = [{'remapster': n, 'image': e.get('bg')} for n, e in enumerate(entries, 1) if n not in used]
    return {'format': FORMAT, 'zone': zone, 'name': title, 'maps': maps, **({'remapster_only': rest} if rest else {})}


def text(doc):
    """zone.json with a line per map, so two editors' changes to different maps merge."""
    rows = lambda xs: '[\n' + ',\n'.join('  ' + json.dumps(x, ensure_ascii=False) for x in xs) + '\n ]'
    parts = [f' {json.dumps(k)}: ' + (rows(v) if isinstance(v, list) else json.dumps(v, ensure_ascii=False))
             for k, v in doc.items()]
    return '{\n' + ',\n'.join(parts) + '\n}\n'


def write(client, zones=(), repo='.'):
    """Write the zone.json of the zones (default: every zone the client has a map of). Returns the paths that changed."""
    file_ids = {rel.replace('\\', '/'): fid for fid, rel in client.file_table().items()}
    out = []
    for zone in zones or sorted(z for z in client.map_records() if z >= 0):
        doc, p = build(zone, client, repo, file_ids), path(zone, repo)
        if doc is None:
            raise SystemExit(f'zone {zone}: the client has no map record of it')
        now = text(doc)
        if load(zone, repo) is not None:
            with open(p, encoding='utf-8') as fh:
                if fh.read() == now:
                    continue
        os.makedirs(os.path.dirname(p), exist_ok=True)
        atomic_write(p, now)
        out.append(p)
    return out
