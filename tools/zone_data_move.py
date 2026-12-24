"""Copies the hand-made data of addons/remapster into zones/ (docs/zone-data.md), and proves that nothing is lost.

    ./mgpy -m tools.zone_data_move [--report FILE]        needs the game's files, for its map records and the ground of 5 zones

The same input gives the same bytes. It writes over the files, so it is of no use once somebody has edited them.
"""
import argparse
import collections
import contextlib
import glob
import json
import math
import os
import re

import numpy as np
import shapely

from tools import zonedata as D
from tools.gatherers.dat import DEFAULT_ROOT, Client
from tools.mapgen.frame import load_lenient

OLD = 'addons/remapster/metadata'
PX, UNITS = 4, 512
AGREE = 2                      # px: an exact position farther than this from its pixel is looked at
BY_TOOL = 1                    # px: a pixel this near to what the import tool calculates was calculated (rounding, averaging)
NEAR, BESIDE = 24, 128         # px: a marker stands on ground this near, an exit is at most this far from it (tools/addon/rules.py)
WORLD = re.compile(r'"world":\s*\{\s*"x":\s*(-?[\d.]+),\s*"y":\s*(-?[\d.]+),\s*"z":\s*(-?[\d.]+)')
BOX = ('x1', 'x2', 'y1', 'y2', 'z1', 'z2')
HAND = ('marker', 'x', 'y', 'click', 'zone', 'map', 'transition', 'tooltip', 'layer', 'color')
NUDGES = re.compile(r'w(512|1024|2048)_[xy]$')     # where the old addon draws an icon in a small window: of no use here


def spelled(text):
    return text.strip().replace('"', "'")


class Move:
    def __init__(self, repo='.'):
        self.repo = repo
        self.old = {int(os.path.basename(p)[:-5]): load_lenient(p) for p in glob.glob(os.path.join(repo, OLD, 'zones', '*.json'))
                    if os.path.basename(p)[:-5].isdigit()}
        client = Client(DEFAULT_ROOT)
        self.records = {z: {r.map_id: r for r in rs} for z, rs in client.map_records().items()}
        self.client = client
        self.new = {}
        for p in glob.glob(os.path.join(repo, 'zones', '*', 'zone.json')):
            with open(p, encoding='utf-8') as fh:
                doc = json.load(fh)
            self.new[doc['zone']] = doc
        with open(os.path.join(repo, OLD, 'bounds.json'), encoding='utf-8') as fh:
            self.community = json.load(fh)
        self.lists = collections.defaultdict(list)       # {what happened: [where]}
        self.count = collections.Counter()
        self.files = {}                                  # {path: text}
        self._ground = {}
        self.names = self._names()

    # ---- maps -----------------------------------------------------------------------------------------------------------

    def linked(self, zone, floor):
        """The game's numbers of the maps that show an old floor."""
        clone = self.old.get(zone, {}).get('clone')
        maps = self.new.get(zone, {'maps': []})['maps']
        if clone:
            same = {f'{clone}/{i}' for i in self.linked(clone, floor)}
            return [m['id'] for m in maps if m.get('same_as') in same]
        return [m['id'] for m in maps if m.get('remapster') == floor]

    def floors(self, zone):
        doc = self.old.get(zone, {})
        return self.old[doc['clone']].get('maps', []) if doc.get('clone') else doc.get('maps', [])

    def own(self, zone, floor):
        """(scale, off_x, off_y) of an old floor with numbers of its own, as a map record has them: px / 4 = scale * x - off_x."""
        got = {(b['scale'], b['x_offset'], b['y_offset']) for b in self.floors(zone)[floor - 1].get('bounds') or () if box_transform(b, 0, 0)}
        if len(got) != 1:
            return None
        (s, x, y), = got
        return 2 * s, -2 * x, -2 * y

    def record(self, zone, i):
        r = self.records[zone][i]
        return r.scale / 5, r.off_x, r.off_y

    def ground(self, zone, i, x, y):
        """How far, in px, a place is from the ground the game gives map `i`, from above."""
        from tools.mapgen import collision
        if zone not in self._ground:
            t, _ = collision.load_zone(self.client, zone)
            flat = (np.abs(t['normal'][:, 2]) > .7) & ~t['wall']
            self._ground[zone] = np.stack([t[k] for k in 'abc'], 1)[flat][:, :, :2], t['map_id'][flat]
        tri, ids = self._ground[zone]
        return float(shapely.distance(shapely.polygons(tri[ids == i]), shapely.points(x, y)).min()) * self.record(zone, i)[0] * PX

    def which(self, zone, floor, a):
        """(map, (scale, off_x, off_y)) of an old marker, or (None, why). A picture that shows two maps needs the game's ground."""
        bg = self.floors(zone)[floor - 1]['bg']
        same = [n for n, f in enumerate(self.floors(zone), 1) if f['bg'] == bg]
        maps = sorted({i for n in same for i in self.linked(zone, n)})
        if not maps:
            return None, 'no map of the game answers to its old floor'
        own = next((o for n in same if (o := self.own(zone, n))), None)
        if len(maps) == 1:
            return maps[0], own or self.record(zone, maps[0])
        off = {}
        for i in maps:
            frame = own or self.record(zone, i)
            off[i] = self.ground(zone, i, *at(frame, a['x'], a['y']))
        on = [i for i in maps if off[i] <= NEAR]
        if not on and a.get('click') == 'transition':
            on = [i for i in maps if off[i] <= BESIDE]
        if len(on) > 1 and len(self.linked(zone, floor)) == 1:
            on = self.linked(zone, floor)
        said = ', '.join(f'{zone}/{i} {d:.0f} px' for i, d in off.items())
        where = f'{zone}, old floor {floor}: {a["marker"]} at {a["x"]}, {a["y"]}'
        if len(on) != 1:
            self.lists['on a picture of two maps, and the ground does not say which'].append(f'{where}: {said}')
            return None, 'its picture shows two maps, and it is not clear which it stands on'
        self.lists['on a picture of two maps, put on the one with ground there'].append(f'{where}: map {on[0]} ({said})')
        return on[0], own or self.record(zone, on[0])

    # ---- entries --------------------------------------------------------------------------------------------------------

    def target(self, a):
        there, n = a['zone'], a.get('map')
        n = 1 if n == 0 else n                           # map.lua opens the first floor for 0
        floors = self.floors(there)
        if n is None and len(floors) == 1:
            n = 1                                        # the old addon opens the only floor there is
        elif n is None:
            return {'zone': there}
        ids = self.linked(there, n)
        if len(ids) > 1:
            self.shared.append((there, n))
        if len(ids) == 1:
            return {'zone': there, 'map': ids[0]}
        return {'zone': there, 'old_floor': n} if 'map' in a else {'zone': there}

    def entry(self, zone, floor, a, exact, note):
        """The new entry of an old marker."""
        strange = [k for k in a if k not in HAND and not NUDGES.match(k)]
        if strange:
            raise SystemExit(f'{zone}: a field that nobody has settled: {strange}')
        i, frame = self.which(zone, floor, a)
        e = {'marker': a['marker'], 'map': i}
        if i is None:
            if exact:
                raise SystemExit(f'{zone}: {a} has an exact position and no map')
            e.update(position='not converted', old_floor=floor, old_x=a['x'], old_y=a['y'])
            self.count[frame] += 1
        else:
            if exact and self.agrees(zone, floor, a, exact, frame):
                e.update(zip('xyz', exact), position='exact', source='community')
            else:
                e.update(zip('xy', (round(v, 3) + 0.0 for v in at(frame, a['x'], a['y']))), position='calculated')
            u, v = project(self.record(zone, i), e['x'], e['y'])
            if not (0 <= u <= UNITS and 0 <= v <= UNITS):
                raise SystemExit(f'{zone}/{i}: {a} is off its map')
        self.count[e['position']] += 1
        if a.get('click') == 'transition':
            e['to'] = self.target(a)
        for old, new in (('transition', 'way'), ('tooltip', 'tooltip'), ('layer', 'layer')):
            if a.get(old):
                e[new] = a[old]
        c = a.get('color')
        if c and 'red' in c:                             # else it is the colour every icon has
            e['color'] = '#{red:02x}{green:02x}{blue:02x}'.format(**c)
        if note:
            e['note'] = note
        return e

    def agrees(self, zone, floor, a, exact, frame):
        """Whether the exact position counts. A pixel that somebody moved by hand wins over one more than AGREE px away; most
        such pixels are not that, but calculated from this very position with the slightly other offsets of bounds.json."""
        off = lambda f: math.dist([v * PX for v in project(f, *exact[:2])], (a['x'], a['y']))
        if off(frame) <= AGREE:
            return True
        boxes = [b for group in self.community.get(str(zone), {}).values() for part in group for b in part if box_transform(b, 0, 0)]
        tool = min((off((2 * b['scale'], -2 * b['x_offset'], -2 * b['y_offset'])) for b in boxes), default=math.inf)
        where = f'{zone}, old floor {floor}: {a["marker"]} at {a["x"]}, {a["y"]}, {off(frame):.1f} px from {exact}'
        if tool <= BY_TOOL:
            self.lists['more than 2 px off, the pixel was calculated: the exact position is used'].append(where)
            return True
        self.lists['more than 2 px off, the pixel was moved by hand: the pixel is used'].append(where)
        return False

    # ---- comments -------------------------------------------------------------------------------------------------------

    def _names(self):
        """{zone: its name}: the right spelling of zone_names.json, else the comment in the zone's own file, else in world.json."""
        with open('tools/gatherers/zone_names.json', encoding='utf-8') as fh:
            out = {int(z): n for z, n in json.load(fh).items()}
        for zone in self.old:
            with open(os.path.join(self.repo, OLD, 'zones', f'{zone}.json'), encoding='utf-8') as fh:
                if m := re.search(r'//\s*(.+)', fh.readline()):
                    out.setdefault(zone, spelled(m[1].strip('" ')))
        with open(os.path.join(self.repo, OLD, 'world.json'), encoding='utf-8') as fh:
            for z, n in re.findall(r'^\s*\{ "zone":\s*(\d+)\s*,?\s*\}\s*,?\s*//\s*(.+)', fh.read(), re.M):
                out.setdefault(int(z), spelled(n))
        return out

    def comments(self, zone):
        """[(exact position or None, own comment, comment above)] of the zone's markers, in the order of the file."""
        out, above = [], ''
        with open(os.path.join(self.repo, OLD, 'zones', f'{zone}.json'), encoding='utf-8') as fh:
            for i, line in enumerate(fh, 1):
                code, _, said = (part.strip() for part in line.partition('//'))
                if re.search(r'"marker"\s*:', code):
                    w = WORLD.search(said)
                    out.append((tuple(float(v) + 0.0 for v in w.groups()) if w else None, '' if w else said, above))
                    continue
                above = said if not code and said else ''
                if re.search(r'"marker"\s*:', said):
                    self.lists['commented out'].append(f'{zone}.json:{i}: {said}')
                    above = ''
                elif re.match(r'(junction|halo|circle)\b', said):
                    self.lists['positions in comments of zone 279'].append(f'{zone}.json:{i}: {said}')
        return out

    def note(self, zone, a, own, above):
        """What a comment says and nothing else does: most name the zone an exit leads to, or are left from a copied line."""
        said = spelled(own or above)
        if not said or re.match(r'maps$|dats:|bf\?|maw$|junction|halo|circle|[",{\[]', said):
            return None
        plain = lambda s: re.sub(r'[^a-z0-9]', '', re.sub(r'^the ', '', s.lower()))
        known = [n for n in self.names.values() if n]
        with contextlib.suppress(FileNotFoundError):
            known.append(load_lenient(os.path.join(self.repo, OLD, 'markers', f'{a["marker"]}.json')).get('tooltip') or '')
        return None if any(plain(said) in plain(n) or lev(plain(said), plain(n)) <= 3 for n in known if n) else said

    # ---- files ----------------------------------------------------------------------------------------------------------

    def put(self, name, zone, entries, **head):
        if entries:
            self.files[D.path(zone, name)] = D.text(name, zone, entries, **head)
            self.count[name] += len(entries)
            self.count[f'{name}: files'] += 1

    def zone(self, zone):
        entries, seen, self.shared = {D.MARKERS: [], D.EXITS: []}, set(), []
        said = self.comments(zone) if self.old[zone].get('maps') else []
        old = [(n, a) for n, f in enumerate(self.old[zone].get('maps', []), 1) for a in f.get('markers') or ()]
        if len(said) != len(old):
            raise SystemExit(f'{zone}: {len(old)} markers, but {len(said)} lines with one')
        for (floor, a), (exact, own, above) in zip(old, said):
            self.count['old entries'] += 1
            where = f'{zone}, old floor {floor}: {a["marker"]}'
            self.count['old fields for small windows, left out'] += sum(bool(NUDGES.match(k)) for k in a)
            if 'x' not in a:
                self.lists['left out: it has no position in the old file'].append(where)
                continue
            e = self.entry(zone, floor, a, exact, self.note(zone, a, own, above))
            if e.get('note'):
                self.lists['notes from comments'].append(f'{where} at {a["x"]}, {a["y"]}: {e["note"]}')
            key = json.dumps(e, sort_keys=True)
            bg = self.floors(zone)[floor - 1]['bg']
            if key in seen and sum(f['bg'] == bg for f in self.floors(zone)) > 1:
                self.lists['left out: the same marker is on both old floors with this picture'].append(f'{where} at {a["x"]}, {a["y"]}')
                continue
            seen.add(key)
            entries[D.EXITS if 'to' in e else D.MARKERS].append(e)
        for name, rows in entries.items():
            self.put(name, zone, rows)
        return entries

    def shared_targets(self, all_entries):
        """An exit to an old floor that two maps share leads to the one its way back stands on."""
        for zone, entries in all_entries.items():
            for e in entries[D.EXITS]:
                to = e['to']
                if 'old_floor' not in to or not (ids := self.linked(to['zone'], to['old_floor'])):
                    continue
                back = {b['map'] for b in all_entries[to['zone']][D.EXITS] if b is not e and b['marker'] == e['marker']
                        and b['to']['zone'] == zone and b['map'] in ids}
                where = f'{zone}/{e["map"]}: {e["marker"]} to old floor {to["old_floor"]} of {to["zone"]}'
                if len(back) == 1:
                    e['to'] = {'zone': to['zone'], 'map': back.pop()}
                    self.lists['leads to an old floor of two maps, settled by the way back'].append(f'{where}: map {e["to"]["map"]}')
                else:
                    self.lists['leads to an old floor of two maps, not settled'].append(where)

    def floors_file(self, zone):
        rows = []
        with open(os.path.join(self.repo, OLD, 'zones', f'{zone}.json'), encoding='utf-8') as fh:
            whole = fh.read()
        notes = re.findall(r'"bg": "([^"]+)",[ \t]*(?://[ \t]*(.*))?', re.sub(r'^\s*//.*', '', whole, flags=re.M))
        said, boxes = '', []                             # zone 5 names the place of each box, one box a line
        for line in whole.splitlines():
            code, _, comment = (part.strip() for part in line.partition('//'))
            said = comment if not code and comment else said
            if re.match(r'\{\s*"x1".*"x2"', code):
                boxes.append(said)
        for n, f in enumerate(self.old[zone].get('maps', []), 1):
            note = spelled(notes[n - 1][1])
            assert notes[n - 1][0] == f['bg']
            if not f.get('bounds'):
                if note:
                    raise SystemExit(f'{zone}, old floor {n}: a note and no box')
                continue
            ids = self.linked(zone, n)
            keys = ('scale', 'x_offset', 'y_offset', 'x1', 'x2', 'y1', 'y2', 'z1', 'z2')
            if any(set(b) - set(keys) for b in f['bounds']):
                raise SystemExit(f'{zone}, old floor {n}: a box with a strange field')
            if boxes and len(boxes) != sum(len(g.get('bounds') or ()) for g in self.old[zone]['maps']):
                raise SystemExit(f'{zone}: not every box is on a line of its own')
            named = [{'note': boxes.pop(0)} if boxes else {} for _ in f['bounds']]
            rows.append({'old_floor': n, 'map': ids[0] if len(ids) == 1 else None, **({'note': note} if note else {}),
                         'boxes': [{**{k: b[k] for k in keys if k in b}, **c} for b, c in zip(f['bounds'], named)]})
            self.count['boxes'] += len(f['bounds'])
        self.put(D.FLOORS, zone, rows)

    def seen_files(self):
        with open(os.path.join(self.repo, OLD, 'debug', 'auto_data.json'), encoding='utf-8') as fh:
            doc = json.load(fh)
        where = collections.defaultdict(set)
        for zone in sorted(map(int, doc)):
            rows = []
            for n in sorted(map(int, doc[str(zone)])):
                ids = self.linked(zone, n)
                for a in doc[str(zone)][str(n)]:
                    e = {'marker': a['marker'], 'map': ids[0] if len(ids) == 1 else None, **{k: round(a[k], 3) + 0.0 for k in 'xyz'}}
                    if len(ids) != 1:
                        e['old_floor'] = n
                        self.lists['seen, on an old floor without a map or with two'].append(f'{zone}, old floor {n}: {a["marker"]}')
                    rows.append(e)
                    where[e['marker'], e['x'], e['y'], e['z']].add(zone)
            self.put(D.SEEN, zone, rows)
        self.lists['seen at the very same place in several zones'] = [f'{k[0]} at {k[1:]}: zones {", ".join(map(str, sorted(z)))}'
                                                                      for k, z in where.items() if len(z) > 1]

    def community_boxes(self):
        """The boxes of bounds.json by the game's number of the map, for the zones with several maps: what the gatherers choose
        a map by. Its numbers are places in the old list of floors, from 0."""
        rows = []
        for zone in sorted(map(int, self.community)):
            if len(self.records.get(zone, {})) < 2:
                continue
            for k in sorted(self.community[str(zone)], key=int):
                ids = self.linked(zone, int(k) + 1)
                boxes = {tuple(b.get(x) for x in BOX) for group in self.community[str(zone)][k] for b in group}
                if len(ids) == 1:
                    rows += [[zone, ids[0], *b] for b in sorted(boxes)]
        self.count['boxes for the gatherers'] = len(rows)
        self.files['tools/gatherers/bounds.json'] = '[\n' + ',\n'.join(json.dumps(r) for r in rows) + '\n]\n'

    def world(self):
        listed = set()

        def leaf(z):
            listed.add(z)
            clone = self.old.get(z, {}).get('clone')
            return {'zone': z, 'name': self.names.get(z), **({'same_as': clone} if clone else {})}

        def lines(nodes, deep):
            rows, pad = [], ' ' * deep
            for n in nodes:
                if 'zone' in n:
                    if n['zone'] in listed:
                        self.lists['twice in the region tree, now once'].append(str(n['zone']))
                        continue
                    rows.append(pad + json.dumps(leaf(n['zone']), ensure_ascii=False))
                    self.count['zones in the region tree'] += 1
                    continue
                if n['icon'] != f'{n["group"]}.png' or set(n) != {'group', 'icon', 'label', 'children'}:
                    raise SystemExit(f'world.json: a group with something of its own: {n["group"]}')
                self.count['groups in the region tree'] += 1
                head = json.dumps({'group': n['group'], 'label': n['label']}, ensure_ascii=False)[:-1]
                rows.append(f'{pad}{head}, "children": [\n{lines(n["children"], deep + 1)}\n{pad}]}}')
            return ',\n'.join(rows)
        tree = lines(load_lenient(os.path.join(self.repo, OLD, 'world.json')), 2)
        rest = ',\n'.join('  ' + json.dumps(leaf(z), ensure_ascii=False) for z in sorted({*self.old, *self.new, *self.names} - listed))
        self.files[os.path.join(D.ZONES, D.WORLD)] = (f'{{\n "format": "remapster-world/1",\n "regions": [\n{tree}\n ],\n'
                                                      f' "other": [\n{rest}\n ]\n}}\n')

    def run(self):
        entries = {}
        for zone in sorted(self.old):
            entries[zone] = self.zone(zone)
            if not self.old[zone].get('clone'):
                self.floors_file(zone)
        self.shared_targets(entries)
        for zone, both in entries.items():
            if both[D.EXITS]:
                self.files[D.path(zone, D.EXITS)] = D.text(D.EXITS, zone, both[D.EXITS])
        self.seen_files()
        self.community_boxes()
        self.world()
        self.check(entries)

    def check(self, entries):
        """Every old entry is in the new files once, or on one of the lists of what is left out: by marker, zone and place."""
        want, have = collections.Counter(), collections.Counter()
        for zone, doc in self.old.items():
            for n, f in enumerate(doc.get('maps', []), 1):
                for a in f.get('markers') or ():
                    want[zone, a['marker'], a.get('zone')] += 1
        for zone, both in entries.items():
            for e in both[D.MARKERS] + both[D.EXITS]:
                have[zone, e['marker'], e.get('to', {}).get('zone')] += 1
        left = [w for k, w in self.lists.items() if k.startswith('left out')]
        lost = sum((want - have).values())
        if have - want or lost != sum(map(len, left)):
            raise SystemExit(f'lost: {want - have}, new: {have - want}')
        self.count['entries on a list of what is left out'] = lost


def at(frame, x, y):
    """The world position of a pixel of a 2048 picture."""
    s, off_x, off_y = frame
    return (x / PX + off_x) / s, -(y / PX + off_y) / s


def project(frame, x, y):
    s, off_x, off_y = frame
    return s * x - off_x, -s * y - off_y


def box_transform(b, x, y):
    """512-space pixels from a bounds box that carries scale/x_offset/y_offset, else None."""
    if b.get('scale') is None or b.get('x_offset') is None or b.get('y_offset') is None:
        return None
    return 2 * (b['scale'] * x + b['x_offset']), 2 * (-b['scale'] * y + b['y_offset'])


def lev(a, b):
    """How many letters two words differ by."""
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        last, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            last, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, last + (x != y))
    return row[-1]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--report', help='a file for the counts and lists')
    a = p.parse_args()
    m = Move()
    m.run()
    for path, text in m.files.items():
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text)
    out = [f'{k}: {v}' for k, v in m.count.items()]
    for k, rows in m.lists.items():
        out += ['', f'## {k}: {len(rows)}', *(f'- {r}' for r in rows)]
    print('\n'.join(x for x in out if not x.startswith('- ')))
    if a.report:
        with open(a.report, 'w', encoding='utf-8') as fh:
            fh.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
