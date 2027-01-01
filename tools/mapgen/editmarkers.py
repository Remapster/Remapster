"""The shop and travel markers in the map editor (docs/mapgen/EDITOR.md, "Markers"): where they stand is in zones/<zone>/markers.json, one file for all
maps of a zone, and how they look is the target dat's (targets.py). Our own code.

They are the part `markers` of a state: {id: [x, y]}, every marker of the map, in the game's coordinates as the file has them. So one that nobody
moved is never worked out anew, and stays in the file as it is. A marker has no id there: here it is its kind, and `#2`, `#3` for more of
a kind on the map, in the order of the file.

A save changes the numbers of `x` and `y` in the text of the file, and nothing else. A marker that an alternate has at the same place moves there too.
"""
import json
import os
import re

from tools import zonedata

from . import frame as F
from .bundle import Bundle

FILE = zonedata.MARKERS
files, keys = (FILE,), ('markers',)
TARGET = 'dat'                              # assets/targets: which markers show, and how large
SIDE = 512                                  # map units
LIST = re.compile(r'"markers"\s*:\s*\[')
MORE = '#'


def path(bundle, zone=None):
    return zonedata.path(zone or bundle.map.split('/')[0], FILE, bundle.repo)


def _entries(text):
    """[(entry, where its text begins, where it ends)] of a markers.json."""
    read, out = json.JSONDecoder(), []
    at = LIST.search(text)
    i = at.end() if at else len(text)
    while m := re.compile(r'[\s,]*(?=\{)').match(text, i):
        entry, i = read.raw_decode(text, m.end())
        out.append((entry, m.end(), i))
    return out


def _of(entries, number):
    """{id: which entry} of the markers of a map, by the game's number of it."""
    out, seen = {}, {}
    for i, e in enumerate(entries):
        if e.get('map') == number and 'x' in e and 'y' in e:
            n = seen[e['marker']] = seen.get(e['marker'], 0) + 1
            out[e['marker'] + (f'{MORE}{n}' if n > 1 else '')] = i
    return out


def _read(bundle, data):
    from .editdoc import parsed
    entries = parsed(FILE, data).get('markers', []) if data else []
    return entries, _of(entries, int(bundle.map.split('/')[1]))


def own(bundle, data):
    """What of the zone's file is this map's, as bytes: a change on another floor is no change here. None without a marker."""
    entries, ids = _read(bundle, data)
    return json.dumps([entries[i] for i in ids.values()], sort_keys=True).encode() if ids else None


def load(bundle, data):
    entries, ids = _read(bundle, data[FILE])
    return {'markers': {k: [entries[i]['x'], entries[i]['y']] for k, i in ids.items()}} if ids else {}


def _moved(text, to):
    """The text of a file with other places: `to` is {which entry: (x, y)}."""
    out, done, entries = [], 0, _entries(text)
    for i, (entry, start, end) in enumerate(entries):
        if i not in to:
            continue
        one = text[start:end]
        for k, v in zip('xy', to[i]):
            if v != entry[k]:
                one = re.sub(rf'("{k}"\s*:\s*)-?[\d.eE+-]+', lambda m: m[1] + json.dumps(float(v)), one, count=1)
        if json.loads(one) != {**entry, 'x': to[i][0], 'y': to[i][1]}:
            raise ValueError(f'{FILE}: the place of {entry["marker"]} cannot be written')
        out += [text[done:start], one]
        done = end
    return ''.join([*out, text[done:]])


def save(bundle, data, state):
    from .editdoc import Wrong
    want = state.get('markers')
    if not want:
        return {}
    entries, ids = _read(bundle, data[FILE])
    if not isinstance(want, dict) or want.keys() - ids.keys():
        raise Wrong('A marker was moved that the file does not have any more. Open the map again.')
    zone, moved = bundle.map.split('/')[0], {}
    for k, at in want.items():
        e = entries[ids[k]]
        if at == [e['x'], e['y']]:
            continue
        if not isinstance(at, list) or [type(v) in (int, float) for v in at] != [True, True]:
            raise Wrong(f'The place of the marker {k} is not two numbers.')
        at = [round(v, 3) + 0.0 for v in at]
        if not all(0 <= v <= SIDE for v in F.project(bundle.frame(), *at)):
            raise Wrong(f'The marker {k} is off the map. Put it on the map, then save again.')
        moved[k] = at
    if not moved:
        return {}
    texts, to = {zone: data[FILE].decode('utf-8')}, {zone: {ids[k]: at for k, at in moved.items()}}
    for k, key in ((k, key) for k, others in twins(bundle, entries, ids).items() if k in moved for key in others):
        z, number = key.split('/')
        if z not in texts:
            with open(path(bundle, z), 'rb') as fh:
                texts[z] = fh.read().decode('utf-8')
        there = [e for e, _, _ in _entries(texts[z])]
        to.setdefault(z, {}).update({i: moved[k] for i in _of(there, int(number)).values() if _same(there[i], entries[ids[k]])})
    return {FILE if z == zone else os.path.relpath(path(bundle, z), bundle.zone): _moved(texts[z], to[z]).encode('utf-8') for z in to}


def carried(bundle, was, now):
    """{map: {id: (x, y)}} of the markers of this map that stand elsewhere in the text `now` of its zone's file than in `was`, with those of
    other maps that went along."""
    number = int(bundle.map.split('/')[1])
    (old, before), (new, after) = ((e, _of(e, number)) for e in ([e for e, _, _ in _entries(t)] for t in (was, now)))
    moved = {k: i for k, i in after.items() if k in before and not _same(old[before[k]], new[i])}
    out = {bundle.map: {k: (new[i]['x'], new[i]['y']) for k, i in moved.items()}} if moved else {}
    for k, others in twins(bundle, new, moved).items():
        for key in others:
            there = zonedata.read(int(key.split('/')[0]), FILE, bundle.repo)
            out.setdefault(key, {}).update({j: (new[moved[k]]['x'], new[moved[k]]['y']) for j, i in _of(there, int(key.split('/')[1])).items() if _same(there[i], new[moved[k]])})
    return out


def put(was, text, number, places, sent):
    """The `text` of a zone's file with the markers of a map at these places, {id: (x, y)}; the others stay as they are there. None when one of them
    is elsewhere than in `was` by somebody else (`sent`: {id: [where it went from here before]}), or markers came or went, which moves the ids."""
    (old, before), (new, there) = ((e, _of(e, number)) for e in ([e for e, _, _ in _entries(t)] for t in (was, text)))
    if before.keys() != there.keys():
        return None
    for k, at in places.items():
        e = new[there[k]]
        if not _same(old[before[k]], e) and [e['x'], e['y']] not in ([*at], *sent.get(k, ())):
            return None
    return _moved(text, {there[k]: at for k, at in places.items()})


def _same(a, b):
    return all(a.get(k) == b.get(k) for k in ('marker', 'x', 'y'))


def twins(bundle, entries, ids):
    """{id: [the other maps that have this marker at the same place]}: the map's alternates, or its original and that one's."""
    from . import alternate, zonefile
    repo, key, near = bundle.repo, bundle.map, {}
    for zone in zonedata.zones(repo, (zonefile.FILE,)):
        near.update({f'{zone}/{m["id"]}': zonefile.key_of(m[alternate.MARK], repo) for m in zonefile.load(zone, repo)['maps'] if m.get(alternate.MARK)})
    first = near.get(key, key)
    out = {}
    for other in sorted({first, *(k for k, of in near.items() if of == first)} - {key}, key=lambda k: [int(n) for n in k.split('/')]):
        zone, number = map(int, other.split('/'))
        there = zonedata.read(zone, FILE, repo)
        for k, i in ids.items():
            if any(_same(there[j], entries[i]) for j in _of(there, number).values()):
                out.setdefault(k, []).append(other)
    return out


def shown(bundle, data):
    """What the page needs besides the places, None for a map without a marker to show: {"frame": {"s", "x", "y"}, "markers": {id: Marker},
    "fixed": [Marker]}. px = 4 * (s * x - frame.x), 4 * (-s * y - frame.y). A Marker is {"href", "box", "name", "layer", "also"}: `box` is the
    picture's in px from the place. The fixed ones are ways to other maps, from exits.json, and have their place, `at`, in px."""
    from tools.addon.rules import Atlas
    from . import targets
    repo, (entries, ids) = bundle.repo, _read(bundle, data)
    zone, number = map(int, bundle.map.split('/'))
    if not ids and not any(e.get('map') == number for n in (zonedata.EXITS, zonedata.GENERATED_EXITS) for e in zonedata.read(zone, n, repo)):
        return None
    icons, atlas = targets.Icons(targets.load(TARGET), repo), Atlas(repo)
    also, names = twins(bundle, entries, ids), {json.dumps(entries[i], sort_keys=True): k for k, i in reversed(ids.items())}
    parts = [m.key for m in atlas.maps.values() if m.home == bundle.map]                 # they show this map's drawing, with its markers
    out = {'markers': {}, 'fixed': []}
    for m in atlas.maps[bundle.map].markers:
        if not (one := _look(zone, m.doc, icons)):
            continue
        k = names.get(json.dumps(m.doc, sort_keys=True))
        if k:
            out['markers'][k] = {**one, 'also': also.get(k, []) + parts}
        else:
            out['fixed'].append({**one, 'at': [round(4 * v, 2) for v in (m.x, m.y)]})
    if not out['markers'] and not out['fixed']:
        return None
    f = bundle.frame()
    return {'frame': {'s': f['s'], 'x': f['record']['off_x'], 'y': f['record']['off_y']}, **out}


def _look(zone, doc, icons):
    """A marker's picture and size as the target draws it, by its own code; None for one that it leaves out."""
    from lxml import etree
    from tools.addon.rules import Placed
    from . import targets
    root = etree.fromstring('<svg xmlns="http://www.w3.org/2000/svg"><g id="labels"/></svg>')
    if not targets.add_markers(root, zone, [Placed(doc, 0, 0)], icons):
        return None
    img = root[0][0]
    x, y, w, h = (4 * float(img.get(k)) for k in ('x', 'y', 'width', 'height'))
    entry = icons.kinds.find(zone, doc)[0] or {}
    return {'href': img.get('href'), 'box': [round(v, 2) for v in (x, y, x + w, y + h)], 'name': doc.get('tooltip') or entry.get('name') or doc['marker'],
            'layer': entry.get('layer')}


def merge(was, mine, new):
    """A person's places on those of a changed file, each marker for itself: (what counts, [ids of what both changed]). Where markers of a kind
    came or went, nobody can say which one was moved: those are as the file has them, and are told as `markers.lost.<id>`."""
    was, mine, new, out, both = was or {}, mine or {}, new or {}, {}, []
    kinds = lambda of, i: {k for k in of if k.partition(MORE)[0] == i.partition(MORE)[0]}
    for i in dict.fromkeys([*new, *was]):
        moved = i in was and mine.get(i, was[i]) != was[i]
        if kinds(was, i) != kinds(new, i):
            both += [f'markers.lost.{i}'] if moved else []
            out.update({i: new[i]} if i in new else {})
        else:
            out[i] = mine[i] if moved else new[i]
            both += [f'markers.{i}'] if moved and new[i] not in (was[i], mine[i]) else []
    return out or None, both
