"""`mg pack png|svg|dat`: all finished maps as zips to download (SPEC 61). It publishes nothing.

png and svg are made here, each map as `mg compose --target bg-wiki` makes it, with the same markers: as a PNG in all its colours, or as an
SVG without any picture (plainsvg.py). They need neither the game nor its data. dat is `mg datpack`."""
import argparse
import os
import struct
import sys
import tempfile
import time
import zipfile
from concurrent.futures import ProcessPoolExecutor

from tools import zonedata
from tools.addon import packsjson

from . import plainsvg, targets, title, zonefile
from .datpack import clean_commit, git, map_data, read, windows
from .downloads import FONTS, FONTS_HERE

TEXTS = os.path.join('assets', 'packs')         # <kind>.txt: the README.txt of the pack
TARGET = 'bg-wiki'
KINDS = {'png': {'output': 'png-full'}, 'svg': {'output': 'svg', 'leave_out': ['paper']}}       # what differs from TARGET
LIMIT = 2 * 10 ** 9         # bytes: GitHub takes no file of 2 GiB or more in a release
FONT_LICENCES = 'CrimsonPro-OFL.txt', 'UncialAntiqua-OFL.txt'
# The zips of a pack that is too large for one: the end of the name, and the regions of zones/world.json in it
PARTS = {'png': {'quon-mindartia': ('Quon', 'Mindartia'),
                 'islands-travel': ("Sea of Shu'Meyo", 'The Middle Islands', 'Travel'),
                 'near-east-westerlands': ('The Near East', 'The Westerlands'),
                 'past-abyssea-void': ('The Shadowreign Era', 'The Consumed World', 'The Void')}}


# ---- which maps, and what they are called ------------------------------------------------------------------------------

def regions(repo='.'):
    """{zone: the label of the region of zones/world.json that it lies in}."""
    doc, out, groups = zonedata.world(repo), {}, {}

    def walk(node, top):
        groups[node.get('group')] = top
        if 'zone' in node:
            out[node['zone']] = top
        for child in node.get('children', ()):
            walk(child, top)
    for region in doc['regions']:
        walk(region, region['label'])
    return out | {e['zone']: groups[e['region']] for e in doc['other']}


def entry(key):
    zone, number = map(int, key.split('/'))
    doc = zonefile.load(zone)
    return doc, next(m for m in doc['maps'] if m['id'] == number)


def file_of(doc, own, several):
    """What the file of a map is called, without its ending: as its title says, in letters that every system takes."""
    name = [doc['name']]
    if several and own.get('visual_id') is not None:
        name.append(f'Map {own["visual_id"]}')
    if several and own.get('name') not in (None, doc['name']):
        name.append(own['name'])
    return ''.join(c for c in ' - '.join(name) if c not in '#<>:"/\\|?*' and c >= ' ').strip(' .')


def files_of(keys):
    """{map: what its file is called}. Stops when two would be one, also on Windows, which has one name for a and A."""
    out, seen = {}, {}
    for key in keys:
        doc, own = entry(key)
        out[key] = name = file_of(doc, own, zonefile.several(doc['zone']))
        if (other := seen.setdefault(name.casefold(), key)) != key:
            raise SystemExit(f'{other} and {key} would both be called {name!r}. Give one a number or a name in zone.json')
    return out


def parts_of(kind, keys):
    """{the end of a zip's name: its maps}, without the empty ones."""
    if kind not in PARTS:
        return {'': keys}
    where, out = regions(), {part: [] for part in PARTS[kind]}
    for key in keys:
        region = where.get(int(key.split('/')[0]))
        part = next((p for p, some in PARTS[kind].items() if region in some), None)
        if part is None:
            raise SystemExit(f'{key}: the region {region} has no zip yet, see PARTS in tools/mapgen/pack.py')
        out[part].append(key)
    return {p: some for p, some in out.items() if some}


def shared(files):
    """[(map, the map whose file shows it)] of the maps without a drawing of their own, as the addon shows them."""
    out = []
    for zone in zonedata.zones(names=(zonefile.FILE,)):
        for m in (zonefile.load(zone) or {'maps': []})['maps']:
            if (home := m.get('same_as') or m.get('part_of')) in files:
                out.append((f'{zone}/{m["id"]}', home))
    return out


def listed(kind, files, zips):
    """MAPS.txt, the same in all zips of a pack."""
    def row(key, file):
        doc, own = entry(key)
        number = own.get('visual_id')
        return file, doc['name'], str(doc['zone']), '-' if number is None else str(number), str(own['id'])

    def table(rows):
        rows = [('file', 'zone', 'zone id', 'map number', "game's map id"), *rows]
        wide = [max(len(r[i]) for r in rows) for i in range(5)]
        return ['  '.join(v.ljust(w) for v, w in zip(r, wide)).rstrip() for r in rows]
    out = [f'The maps of this pack: {len(files)}.',
           "The map number is the one on the map's title, where the zone has several maps. The zone id and the map id are the numbers that the game itself uses."]
    for name, keys in zips.items():
        out += ['', '', *([f'In {name}:', ''] if len(zips) > 1 else []), *table(row(k, f'{files[k]}.{kind}') for k in keys)]
    if same := shared(files):
        out += ['', '', f'These {len(same)} maps have no file of their own. They look like another map, which the file shows:', '',
                *table(row(k, f'{files[home]}.{kind}') for k, home in same)]
    return '\n'.join(out) + '\n'


# ---- one map, in a process of its own ------------------------------------------------------------------------------------

class Worker:
    """What a process keeps from one map to the next."""
    me = None

    def __init__(self, kind, folder):
        from tools.addon.rules import Atlas
        self.folder, self.target = folder, {**targets.load(TARGET), **KINDS[kind]}
        self.icons, self.atlas = targets.Icons(self.target, '.'), Atlas('.')


def start(kind, folder):
    os.nice(max(0, 19 - os.nice(0)))
    Worker.me = Worker(kind, folder)


def one(key):
    """Makes the file of a map. (its path, None), or (None, what is wrong)."""
    w = Worker.me
    try:
        at, _, data = targets.compose(os.path.join(zonefile.ZONES_DIR, *key.split('/'), 'map.svg'), w.target, w.icons, w.atlas, '.')
        if at['map'] != key:
            raise SystemExit(f'its map.svg says that it is {at["map"]}')
        path = os.path.join(w.folder, key.replace('/', '-'))
        with open(path, 'wb') as fh:
            fh.write(data)
        return path, None
    except (Exception, SystemExit) as e:            # every map is tried, and all that is wrong is said at once
        return None, f'{key}: {e if isinstance(e, SystemExit) else f"{type(e).__name__}: {e}"}'


# ---- the zips ------------------------------------------------------------------------------------------------------------

def check(kind, data):
    """Stops unless the file is what the pack promises."""
    if kind == 'svg':
        plainsvg.check(data)
    elif data[:8] != b'\x89PNG\r\n\x1a\n' or struct.unpack('>2IB', data[16:25]) != (2048, 2048, 8) or data[25] not in (2, 6):
        raise ValueError('is no PNG of 2048 px in all its colours')


def check_zip(path, kind, root, maps, texts):
    """Reads the finished zip again: its files are those it should have, whole, and each map is what the pack promises."""
    with zipfile.ZipFile(path) as z:
        if sorted(z.namelist()) != sorted([*maps, *(f'{root}/{n}' for n in texts)]):
            raise SystemExit(f'{path} does not have the files that it should have')
        for name in z.namelist():
            data = z.read(name)
            try:
                check(kind, data) if name in maps else None
            except ValueError as e:
                raise SystemExit(f'{name} in the zip {e}') from None
            if name not in maps and data != texts[name.removeprefix(f'{root}/')]:
                raise SystemExit(f'{name} in the zip is not what it was')


def texts_of(kind, files, zips, number, commit):
    """{name: bytes} of all that is in each zip beside the maps."""
    page = read(os.path.join(TEXTS, f'{kind}.txt')).replace('NUMBER', f'{number} (commit {commit[:9]})')
    if kind in PARTS:
        page = page.replace('PARTS', '\n'.join(f'- remapster-maps-{kind}-{number}-{p}.zip\n  {", ".join(some)}' for p, some in PARTS[kind].items()))
    out = {'README.txt': windows(page), 'MAPS.txt': windows(listed(kind, files, zips)), 'ART-LICENCE.txt': windows(read('ART-LICENCE.md'))}
    for name in (*FONTS, *FONT_LICENCES) if kind == 'svg' else ():
        with open(os.path.join(FONTS_HERE, name), 'rb') as fh:
            out[f'fonts/{name.replace("[wght]", "")}'] = fh.read()        # plainsvg.FACES
    return out


def build(kind, out, maps, jobs):
    began, commit, number = time.time(), clean_commit(), map_data()
    files = files_of(title.finished())              # of all, so that a map is called the same in a trial
    if maps:
        asked = {zonefile.told(k, build=False) for k in maps}
        if unknown := asked - set(files):
            raise SystemExit(f'no finished map: {", ".join(sorted(unknown))}')
        files = {k: f for k, f in files.items() if k in asked}
    root, when = f'remapster-maps-{kind}', time.gmtime(int(git('show', '-s', '--format=%ct', commit)))[:6]
    zips = {'-'.join(filter(None, (root, number, part, maps and 'trial'))) + '.zip': some for part, some in parts_of(kind, list(files)).items()}
    texts, wrong, done = texts_of(kind, files, zips, number, commit), [], 0
    os.makedirs(out, exist_ok=True)

    def put(z, name, data):
        info = zipfile.ZipInfo(name, when)           # the time of the commit, so that the same commit gives the same bytes
        info.create_system, info.external_attr = 0, 0o644 << 16
        z.writestr(info, data, zipfile.ZIP_STORED if name.endswith('.png') else zipfile.ZIP_DEFLATED, 9)

    with tempfile.TemporaryDirectory(dir=out) as folder:
        with ProcessPoolExecutor(jobs, initializer=start, initargs=(kind, folder)) as pool:
            made = pool.map(one, files_in(zips))
            for name, some in zips.items():
                with zipfile.ZipFile(os.path.join(folder, name), 'w') as z:
                    for text, data in texts.items():
                        put(z, f'{root}/{text}', data)
                    for key in some:
                        path, problem = next(made)
                        done += 1
                        if problem:
                            wrong.append(problem)
                            print(problem, flush=True)
                            continue
                        with open(path, 'rb') as fh:
                            put(z, f'{root}/maps/{files[key]}.{kind}', fh.read())
                        os.remove(path)              # all PNG files twice would be 10 GB
                        if done % 50 == 0:
                            print(f'{done} of {len(files)} maps, {time.time() - began:.0f} s', flush=True)
        if wrong:
            raise SystemExit(f'No pack: {len(wrong)} of {len(files)} maps are wrong, see above')
        for name, some in zips.items():
            path = os.path.join(folder, name)
            if (size := os.path.getsize(path)) > LIMIT:
                raise SystemExit(f'No pack: {name} has {size / 1e9:.2f} GB, and GitHub takes 2 at most. Split it in PARTS of tools/mapgen/pack.py')
            check_zip(path, kind, root, {f'{root}/maps/{files[k]}.{kind}' for k in some}, texts)
        if clean_commit() != commit:
            raise SystemExit('No pack: the checkout changed while it was made')
        packs = [p for p in packsjson.read(out) if p['kind'] != kind]
        for name, some in zips.items():
            os.replace(os.path.join(folder, name), path := os.path.join(out, name))
            packs.append({'name': name, 'kind': kind, 'size': os.path.getsize(path), 'sha256': packsjson.sha256(path), 'maps': len(some), 'commit': commit,
                          **({'trial': True} if maps else {})})
            print(f'{path}: {packs[-1]["size"] / 1e6:.0f} MB, {len(some)} maps')
        packsjson.write(out, packs)
    print(f'{len(files)} maps, map data {number}, commit {commit[:9]}, in {time.time() - began:.0f} s')
    return 0


def files_in(zips):
    return [key for some in zips.values() for key in some]


def main(argv):
    p = argparse.ArgumentParser(prog='mapgen pack', description='Make a pack of all finished maps, as one zip or several, and packs.json, which says '
                                'what they are. It needs a clean checkout and publishes nothing (SPEC 61).')
    p.add_argument('kind', choices=[*KINDS, 'dat'], help='png: pictures of 2048 px; svg: drawings without pictures, with their fonts; dat: the same as `mg datpack`')
    p.add_argument('maps', nargs='*', help='only these maps, to try it. The zip then has "trial" in its name')
    p.add_argument('--out', required=True, help='the folder for the zips. The PNG pack needs 6 GB of room')
    p.add_argument('--jobs', type=int, default=min(6, os.cpu_count() or 1), help='how many maps at once (default: 6, or as many as there are cores)')
    a = p.parse_args(argv)
    if a.kind == 'dat':
        from . import datpack
        return datpack.main([*a.maps, '--out', a.out, '--jobs', str(a.jobs)])
    return build(a.kind, a.out, a.maps, a.jobs)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
