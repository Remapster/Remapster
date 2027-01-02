"""The data files of the zones: what stands where in the game's world, and where its exits lead. docs/zone-data.md has every
field. Read by the gatherers, mapgen and the map pack (tools/addon); standard library only."""
import json
import os

ZONES = 'zones'
WORLD = 'world.json'
MARKERS, EXITS, SEEN, FLOORS = 'markers.json', 'exits.json', 'seen.json', 'floors.json'
FIRST_ADDON = 'first-addon.json'           # what the first addon knew of the zone's maps: only mapgen reads it (frame.zone_doc)
GENERATED_EXITS, GENERATED_MARKERS = 'exits.generated.json', 'markers.generated.json'
MOVING, GENERATED_MOVING = 'moving.json', 'moving.generated.json'
GENERATED_AREAS = 'areas.generated.json'
LISTS = {MARKERS: 'markers', EXITS: 'exits', SEEN: 'markers', FLOORS: 'floors', GENERATED_EXITS: 'exits', GENERATED_MARKERS: 'markers',
         MOVING: 'parts', GENERATED_MOVING: 'parts', GENERATED_AREAS: 'areas'}


def path(zone, name, repo='.'):
    return os.path.join(repo, ZONES, str(zone), name)


def read(zone, name, repo='.'):
    """The entries of a zone's file, [] when it has none."""
    try:
        with open(path(zone, name, repo), encoding='utf-8') as fh:
            return json.load(fh)[LISTS[name]]
    except FileNotFoundError:
        return []


def placed(zone, repo='.'):
    """Everything placed by hand in a zone, exits last."""
    return read(zone, MARKERS, repo) + read(zone, EXITS, repo)


def generated(zone, repo='.'):
    """What the gatherers made."""
    return read(zone, GENERATED_MARKERS, repo) + read(zone, GENERATED_EXITS, repo)


def zones(repo='.', names=tuple(LISTS)):
    """The zones that have one of the files, in order."""
    top = os.path.join(repo, ZONES)
    return sorted(int(z) for z in (os.listdir(top) if os.path.isdir(top) else ()) if z.isdigit()
                  and any(os.path.exists(os.path.join(top, z, n)) for n in names))


def is_exit(entry):
    return 'to' in entry


def text(name, zone, entries, **head):
    """A file as text, one entry a line, so that a change shows as the lines it touches."""
    rows = ',\n'.join('  ' + json.dumps(e, ensure_ascii=False) for e in entries)
    head = {'format': f'remapster-{name.split(".")[0]}/1', 'zone': zone, **head}
    return '{\n' + ''.join(f' {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)},\n' for k, v in head.items()) \
        + f' "{LISTS[name]}": [' + (f'\n{rows}\n ' if rows else '') + ']\n}\n'


def world(repo='.'):
    """zones/world.json, with nothing in it when there is none."""
    try:
        with open(os.path.join(repo, ZONES, WORLD), encoding='utf-8') as fh:
            return json.load(fh)
    except FileNotFoundError:
        return {'regions': [], 'other': []}


def world_zones(repo='.'):
    """{zone: its entry in zones/world.json}."""
    out = {}

    def walk(nodes):
        for n in nodes:
            if 'zone' in n:
                out[n['zone']] = n
            walk(n.get('children', ()))
    doc = world(repo)
    walk(doc['regions'])
    walk(doc['other'])
    return out
