"""zones/<zone>/zone.json, the list of a zone's maps, and the names of a map (SPEC.md section 32). Our own code.

A map is `<zone>/<game map id>`: `9/3` in commands, `9-3` in branch and file names, zones/9/3/ in git and 9/3/ in the work
root's runs/ and cache/. The id is the number the game itself gives the map and carries on every collision piece.

- `9/3` (or `9-3`) is the game's map 3 of zone 9.
- `9` is the zone's map, where the zone has one to draw.
- `9_3` is Remapster's map 3, the way the addon's img/maps names its pictures: the commands look its game map up here
  and say which it is.

    {"format": "remapster-zone/1", "zone": 9, "name": "Pso'Xja", "type": "dungeon", "wade": false,
     "maps": [{"id": 1, "level": 3, "name": null, "remapster": 1, "image": "9_1.png", "linked_by": "zone file id"}, ...],
     "remapster_only": [{"remapster": 2, "image": "9_2.png"}, ...]}

Where each field comes from (`mapgen zones` writes them again; it keeps what the editors wrote):
- `id`: the client's map records (FFXiMain.dll, tools/gatherers/dat.py);
- `remapster`, `image`: the map's place, from 1, in `maps` of the first addon's zones/<zone>/first-addon.json, and its `bg`, the
  name of the hand-drawn picture. null: Remapster has no map for it. One Remapster map may show two of the game's (9/8 and 9/9 are its map 16);
- `visual_id`: the number players see, an editor's (mapnumbers.py); `visual_id_uncertain`: true where nobody has made sure of it;
- `linked_by`: what ties the two: `zone file id` (the `id` there), `zone file dat path` (its picture's DAT is the record's)
  or `only record` (both have one map);
- `name` of the zone: the one in zones/world.json; null without one;
- `remapster_only`: Remapster's maps that no map of the game answers to (its lift rooms in Pso'Xja, say);
- `name` of a map: the zone's when it has one map, else null until an editor gives one;
- `same_as`, `part_of`, `empty`: an editor's marks. `"same_as": "275/3"`: identical, drawn once, there. `"part_of": "50/0"`:
  drawn as part of that map. `"empty": true`: the game has the map, but no geometry of it. A marked map is not one to draw,
  so `50` is 50/0; naming it whole (`50/1`) still works;
- `alternate_of`: an editor's too. `"alternate_of": "104/0"`: nearly that map, so it is stored as its differences from it
  (alternate.py). It is a map to draw like any other;
- `frame`: an editor's. `"frame": {"scale": 32, "off_x": -254, "off_y": -291}`: where the map lies and how large it is, in place of the
  game's map record, whose numbers these are like (frame.project). The map then has no game map: for a ship, whose game map is
  a chart of the route. Setup reads it. Beside `same_as` it says where a copy of that map lies, such as an arena that a zone
  has three times. Only the addon goes by that;
- `decks` of the zone: an editor's. For a zone where the game says map 0 on every deck, as on the ships: which map the player is on,
  by boxes. The addon goes by it, mapgen does not (SPEC 32);
- `level`: which storey of the zone the map lies on, 0 the lowest, worked out from its height maps (levels.py).
  `"level_by_hand": true` beside it: an editor set it (`mapgen levels 9/2 --set 2`), and nothing changes it;
- `type`, `look`, `wade`: an editor's (`mapgen zones 85 --type dungeon`), for the zone, and on a map that differs from it.
  `type` is one of TYPES, what the style guide goes by. A `battlefield` has a `look` too: the type whose look it takes.
  `wade`: whether its water can be walked through; `mapgen zones` writes it once for a new zone (`wades`). Only setup reads
  them, into frame.json, and a map that is drawn keeps what it was drawn as (frame.py): so nothing here makes a map stale.

Old data keeps Remapster's numbers: the addon's metadata/ and img/, and names from before 2026-12 (`map1` in old archives, old_id).
"""
import json
import os
import re
import sys

from .imgio import atomic_write
from .mapnumbers import FIELDS as NUMBERS

ZONES_DIR = 'zones'
FILE = 'zone.json'
FORMAT = 'remapster-zone/1'
KEY = re.compile(r'(\d+)(?:([/_-])(\d+))?')
MARKS = ('same_as', 'part_of', 'empty')
# The types of a map (the style guide's), and the name of each look in frame.json (`params.theme_kind`), which the code asks
LOOKS = {'city': 'town', 'world': 'field', 'dungeon': 'dungeon'}
BATTLEFIELD = 'battlefield'
TYPES = (*LOOKS, BATTLEFIELD)
DEFAULT = 'dungeon'                         # a zone nobody gave a type: said, never a stop
STYLE = ('type', 'look', 'wade')            # an editor's, of a zone or a map
LEVELS = ('level', 'level_by_hand')         # of a map (levels.py)
UNMAPPED_CITIES = (242, 280)                # cities the game has no map of, so with no zone.json: Heavens Tower, Mog Garden
GUIDE = '.claude/skills/remapster-style-guide'
# the style guide's pages for all maps, and which of them a role works by; the reviewers have all
GUIDE_PAGES = ('index', 'walls', 'floor', 'exits', 'water', 'labels')
ROLE_PAGES = {'surveyor': ('index', 'floor', 'exits'), 'cartographer': ('index', 'walls', 'floor', 'exits'),
              'decorator': ('index', 'exits', 'water', 'labels')}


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


def resolve(key, repo='.', read=None):
    """(zone, game map id) of a key: `9/3`, `9-3`, `9` or Remapster's `9_3`. NoMap when it is none, or not of one map. A
    zone with no zone.json has no map of the game's to look up: `900` is then 900/0. `read`: gives a zone's zone.json from elsewhere."""
    m = KEY.fullmatch(str(key).strip())
    if not m:
        raise NoMap(f'map key {key!r} is not <zone>, <zone>/<game map id> or Remapster\'s <zone>_<n>')
    zone, how, n = int(m[1]), m[2], int(m[3] or 0)
    if how in ('/', '-'):
        return zone, n
    doc = read(zone) if read else load(zone, repo)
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


def told(key, repo='.', say=None, build=True):
    """`key_of` for a key an editor typed: what it stands for is said (stderr) when it is Remapster's, or of a map with a
    mark; SystemExit when it names no map. With `build` an alternate's files are
    built here, before any command reads them (alternate.py)."""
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
    from . import alternate
    from .bundle import Bundle
    for line in alternate.ready(Bundle(got, repo)) if build else ():
        say(line)
    return got


def no_such(key, repo='.'):
    """Why there is no such map, in a sentence with the ones there are, or None: a run of 85/0 went through setup for a map
    the game does not have (2026-12-23). A map with a folder of its own counts, whatever zone.json says."""
    zone, mid = resolve(key, repo)
    if os.path.isdir(os.path.join(repo, 'zones', str(zone), str(mid))):
        return None
    doc = load(zone, repo)
    if doc is None:
        folder = os.path.join(repo, 'zones', str(zone))      # with markers only (docs/zone-data.md), the zone has no map to draw
        if any(d.isdigit() for d in (os.listdir(folder) if os.path.isdir(folder) else ())):
            return None
        return f'There is no zone {zone}: {path(zone, repo)} does not exist.'
    if any(m['id'] == mid for m in doc['maps']):
        return None
    return f'There is no map {zone}/{mid}. Zone {zone} has {_list(zone, doc["maps"]) or "no map"}.'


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


# ---- the type of a map --------------------------------------------------------------------------------------------------

def style_of(key, repo='.'):
    """(type, look, what is missing) of a map by zone.json: its own `type`, else its zone's; `look` is the type itself, for a
    battlefield its `look`. A type or look that is missing or unknown is DEFAULT, and the third part says so in a line."""
    zone, mid = resolve(key, repo)
    doc = load(zone, repo) or {'maps': []}
    own = next((m for m in doc['maps'] if m['id'] == mid), {})
    kind, look = own.get('type') or doc.get('type'), own.get('look') or doc.get('look')
    if kind not in TYPES:
        why = f'has the unknown type {kind!r}' if kind else 'has no type'
        return DEFAULT, DEFAULT, f'zone {zone} {why} in zone.json: drawn as a {DEFAULT} (`mapgen zones {zone} --type ...`)'
    if kind != BATTLEFIELD:
        return kind, kind, None
    if look not in LOOKS:
        return kind, DEFAULT, f'battlefield {zone}/{mid} has no known look in zone.json: drawn as a {DEFAULT}'
    return kind, look, None


def zone_look(zone, repo='.'):
    """The look of a zone as a whole (where an exit leads); DEFAULT when nothing says it."""
    doc = load(zone, repo) or {'type': 'city' if zone in UNMAPPED_CITIES else None}
    look = doc.get('look') if doc.get('type') == BATTLEFIELD else doc.get('type')
    return look if look in LOOKS else DEFAULT


def wade_of(key, repo='.'):
    """Whether the map's water can be walked through by zone.json (its own `wade`, else its zone's), None without either."""
    zone, _ = resolve(key, repo)
    return entry(key, repo).get('wade', (load(zone, repo) or {}).get('wade'))


def wades(look, n_records):
    """`wade` where zone.json has none: on where the game has one or two maps of the zone, and in no city."""
    return look != 'city' and n_records < 3


def frame_style(frame):
    """(type, look) a map is drawn as, by its frame.json. One from before types has only its look."""
    look = next((t for t, kind in LOOKS.items() if kind == frame['params'].get('theme_kind')), DEFAULT)
    return frame.get('type') or look, look


def guides(styles, role=None):
    """[(name in a sandbox, repo path)] of the style guide's files for a role on maps of these (type, look)s: its pages for
    all maps and the page of each type, a battlefield's look's too, each with its picture sheet."""
    names = [*ROLE_PAGES.get(role, GUIDE_PAGES), *(n for n in reversed(TYPES) if any(n in s for s in styles))]
    return [(f'style-guide/{f}', f'{GUIDE}/{f}') for n in names for f in (f'{n}.html', f'sheets/{n}.png')]


def style_text(kind, look):
    """'dungeon', 'battlefield (look: dungeon)'."""
    return kind if kind == look else f'{kind} (look: {look})'


def style_lines(bundle):
    """What to say of a map's type, [] mostly: nobody gave it one, or zone.json now has another than the map is drawn as.
    Information only: nothing is stale for it."""
    kind, look, missing = style_of(bundle.map, bundle.repo)
    out = [missing] if missing else []
    if bundle.exists('frame.json') and os.path.exists(os.path.join(bundle.zone, 'drawing.svg')):
        frame = bundle.frame()
        was, wade = frame_style(frame), wade_of(bundle.map, bundle.repo)
        takes = f'`mapgen fresh {bundle.map}` takes it'
        if was != (kind, look) and not missing:
            out.append(f'{bundle.map} is drawn as {style_text(*was)}, zone.json now says {style_text(kind, look)}: {takes}')
        from .params import load_settings
        if wade is not None and 'wade' not in load_settings(bundle.map, bundle.repo).get('params', {}) \
                and wade != frame['params'].get('wade'):
            out.append(f'{bundle.map} is drawn with wading {"on" if frame["params"].get("wade") else "off"}, zone.json now '
                       f'says {"on" if wade else "off"}: {takes}')
    return out


def set_style(key, kind=None, look=None, wade=None, repo='.'):
    """An editor's type, look or wading for a zone (`85`) or one of its maps (`85/1`), written to zone.json. Returns lines."""
    m = KEY.fullmatch(str(key).strip())
    zone = int(m[1]) if m else None
    doc = load(zone, repo) if m else None
    if doc is None:
        raise SystemExit(f'{key}: no zone with a zone.json')
    if m[2]:
        mid = resolve(key, repo)[1]
        at, name = next((x for x in doc['maps'] if x['id'] == mid), None), f'{zone}/{mid}'
        if at is None:
            raise SystemExit(f'{key}: {_list(zone, doc["maps"])} are the maps there are')
    else:
        at, name = doc, f'zone {zone}'
    if kind:
        at['type'] = kind
        if kind != BATTLEFIELD:
            at.pop('look', None)
        elif not look and at.get('look') not in LOOKS:
            look = DEFAULT
    if look:
        if (at.get('type') or doc.get('type')) != BATTLEFIELD:
            raise SystemExit(f'{name}: only a battlefield has a look (--type battlefield --look {look})')
        at['look'] = look
    if wade is not None:
        at['wade'] = wade
    if at is doc:
        doc = _ordered(doc)
    atomic_write(path(zone, repo), text(doc))
    return [f'{name}: ' + ', '.join(f'{k} {json.dumps(at[k])}' for k in STYLE if k in at)
            + '. A map takes it when it is next drawn from the start.']


def _ordered(doc):
    """zone.json's fields in their order: what the editors say of the zone before its maps."""
    top = ('format', 'zone', 'name', *STYLE)
    return {**{k: doc[k] for k in top if k in doc}, **{k: v for k, v in doc.items() if k not in top}}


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
    """{game map id: (Remapster's number, how)} from a zone's client records and its `maps` in first-addon.json: by the map's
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
    """The zone's zone.json as the client and first-addon.json give it, with what the editors wrote in the one that is there; None for
    a zone the client has no map of."""
    from tools.gatherers.cli import zone_name
    from .frame import zone_doc
    records = sorted(client.map_records().get(zone, []), key=lambda r: r.map_id)
    if not records:
        return None
    if file_ids is None:
        file_ids = {rel.replace('\\', '/'): fid for fid, rel in client.file_table().items()}
    try:
        entries = zone_doc(zone, repo).get('maps') or []
    except FileNotFoundError:                            # the first addon never had the zone
        entries = []
    by = links(records, entries, file_ids)
    old = load(zone, repo) or {'maps': []}
    had = {m['id']: m for m in old['maps']}
    title, maps = zone_name(repo, zone) or None, []
    for r in records:
        n, how = by.get(r.map_id, (None, None))
        was = had.get(r.map_id, {})
        maps.append({'id': r.map_id, **{k: was[k] for k in (*LEVELS, *NUMBERS) if k in was},
                     'name': was.get('name') or (title if len(records) == 1 else None), 'remapster': n, 'image': entries[n - 1].get('bg') if n else None, 'linked_by': how,
                     **{k: was[k] for k in (*MARKS, 'alternate_of', 'frame') if was.get(k)}, **{k: was[k] for k in STYLE if k in was}})
    maps += [m for i, m in sorted(had.items()) if i not in {r.map_id for r in records}]       # an editor's own (101, ...)
    used = {n for n, _ in by.values()} | {m.get('remapster') for m in maps}
    rest = [{'remapster': n, 'image': e.get('bg')} for n, e in enumerate(entries, 1) if n not in used]
    style = {k: old[k] for k in STYLE if k in old}
    style.setdefault('wade', wades(old.get('look') or old.get('type'), len(records)))
    decks = {'decks': old['decks']} if old.get('decks') else {}
    return {'format': FORMAT, 'zone': zone, 'name': title, **style, 'maps': maps, **decks, **({'remapster_only': rest} if rest else {})}


def with_level(m, level):
    """A map's entry with this level (None: without one), right after its id, where the levels of a zone stand one below the other."""
    mark = {'level_by_hand': True} if m.get('level_by_hand') else {}
    rest = {k: v for k, v in m.items() if k not in ('id', *LEVELS)}
    return {'id': m['id'], **({'level': level, **mark} if level is not None else {}), **rest}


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
