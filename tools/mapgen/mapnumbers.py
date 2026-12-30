"""The number of a map that players see, and the second line it gives to the name of an exit (SPEC 32 and 51). Our own code.

The number is `visual_id` of the map in zones/<zone>/zone.json, set for each map by an editor. Nothing here works one out: a map
without the field shows none. The tools keep the game's number, `id`, for files, folders and commands.

An exit says where it leads in zones/<zone>/exits.generated.json (`to`, from the game's zone lines). It gets a second line only
where exits of one map lead to different maps of the same zone. How that line looks is in the tokens (`labels.exit`, `sub_*`).

Only the standard library is used here: rendered.py runs it in a workflow with nothing installed.
"""
import json
import math
import os

FIELD = 'visual_id'
UNCERTAIN = 'visual_id_uncertain'        # true: nobody has made sure that it is bg-wiki's number of this map
FIELDS = FIELD, UNCERTAIN
EXITS = 'exits.generated.json'
EXIT = 'exit.zone_line:'                 # the id of an exit's label: this and the name of its zone line


def text(*numbers):
    """'Map #3', and 'Map #1, #2' for several."""
    return 'Map ' + ', '.join(f'#{n}' for n in numbers)


def of(doc, mid):
    """The number of a map by its zone.json; of the map it is drawn in, where it is part of one. None without."""
    maps = {m['id']: m for m in (doc or {}).get('maps', [])}
    own = maps.get(mid, {})
    zone, _, whole = str(own.get('part_of') or '').partition('/')
    if whole.isdigit() and zone == str(doc.get('zone')):
        own = maps.get(int(whole), own)
    return own.get(FIELD)


def targets(mid, exits, zone_doc):
    """[(the zone lines of an exit, the zone it leads to, the number there, (x, y))] for the exits of map `mid` that get a number.
    `exits`: those of its zone's exits.generated.json. `zone_doc(zone)`: a zone.json, or None."""
    found = {}
    for e in exits:
        to = e.get('to') or {}
        if e.get('map') != mid or to.get('map') is None:
            continue
        lines = [part.partition('->')[0].strip() for part in str(e.get('ref') or '').split(',')]
        found.setdefault(to['zone'], []).append((lines, of(zone_doc(to['zone']), to['map']), (e['x'], e['y'])))
    return [(lines, zone, n, at) for zone, xs in found.items() if len({n for _, n, _ in xs} - {None}) > 1
            for lines, n, at in xs if n is not None]


def _place(lab):
    """Where a label's text stands, or None."""
    at, by = (lab.get('anchor') or {}).get('map'), (lab.get('label') or {}).get('offset') or (0, 0)
    return at and (at[0] + by[0], at[1] + by[1])


def second_lines(got, labels, removed=()):
    """{label id: its second line} for the exit labels of a map. `got`: its `targets`. `labels`: its labels, those of labels.json
    or the generated ones, all in one unit.

    Exits of one zone that lie close together share a name (style guide E-05). The name then has the numbers of all of them: an
    exit without a label belongs to the nearest one that has, and a label without a text, which is an arrow alone, to the nearest
    name. An exit whose label an editor removed counts for none."""
    by_id, out = {lab.get('id'): lab for lab in labels}, {}
    named = lambda i: bool((by_id[i].get('label') or {}).get('text'))
    for zone in dict.fromkeys(z for _, z, _, _ in got):
        here = [(EXIT + line, n, at) for lines, z, n, at in got if z == zone for line in lines]
        have = [(i, at) for i, _, at in here if i in by_id]
        names = [i for i, _ in have if named(i)]
        for i, n, at in here:
            if i in removed or not names:
                continue
            if i not in by_id:
                i = min(have, key=lambda h: math.dist(at, h[1]))[0]
            if not named(i):
                mine = _place(by_id[i])
                away = {j: math.dist(mine, there) for j in names if mine and (there := _place(by_id[j]))}
                if not away:
                    continue
                i = min(away, key=away.get)
            out.setdefault(i, set()).add(n)
    return {i: text(*sorted(ns, key=lambda n: (isinstance(n, str), n))) for i, ns in out.items()}


def _read(path):
    try:
        with open(path, encoding='utf-8') as fh:
            return json.load(fh)
    except FileNotFoundError:
        return None


def of_map(key, repo='.'):
    """The `targets` of a map by the files of the repository; none for a key without a map's number."""
    zone, _, mid = str(key).partition('/')
    if not mid.isdigit():
        return []
    folder = os.path.join(repo, 'zones')
    docs = {}

    def zone_doc(z):
        if z not in docs:
            docs[z] = _read(os.path.join(folder, str(z), 'zone.json'))
        return docs[z]
    return targets(int(mid), (_read(os.path.join(folder, zone, EXITS)) or {}).get('exits', []), zone_doc)


def with_lines(key, labels, repo='.', removed=()):
    """The labels, each exit with its second line by the files of today, and without one that they do not give it. The labels
    given are not changed."""
    lines = second_lines(of_map(key, repo), labels, removed)
    out = []
    for lab in labels:
        i = str(lab.get('id'))
        if i.startswith(EXIT) and (i in lines or 'sub' in (lab.get('label') or {})):
            block = {k: v for k, v in (lab.get('label') or {}).items() if k != 'sub'}
            lab = {**lab, 'label': {**block, **({'sub': lines[i]} if i in lines else {})}}
        out.append(lab)
    return out
