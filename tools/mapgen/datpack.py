"""`mg datpack`: our maps as one zip for XIPivot, which shows them in the game's own map window (SPEC 60). It publishes nothing.

Each finished map is composed for the target dat, made into a DAT by mapdat, and checked here with code of its own: against the picture,
against map.svg, and against the game's file that it stands for. The zip is written when all of them are good, else there is none.
"""
import argparse
import hashlib
import os
import re
import struct
import subprocess
import sys
import tempfile
import time
import zipfile
import zlib
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np

from tools.addon import packsjson

from . import datfiles, targets, title, zonefile

PACK = 'remapster-maps'                 # the folder that players put into XIPivot's DATs, and the name they tell it
TEXTS = os.path.join('assets', 'datpack')
MAP_DATA = os.path.join('zones', 'version.txt')
LEGAL = {'LICENSE.txt': 'LICENSE', 'NOTICE.txt': 'NOTICE', 'ART-LICENCE.txt': 'ART-LICENCE.md'}
SIZE = 2048
BLOCKS = 57 + 12                        # where the picture starts in the content of its chunk
LENGTH = 4194576                        # of every DAT of ours
PART, DRAWN, COLOURS = 36, slice(52, 60), slice(61, 77)         # in the element: the part's corners, what of the picture is drawn, brightness
FAR = 4                                 # of 255: how far a DAT may be from its picture on average. Usual are 1 to 2


class Wrong(Exception):
    """A map that may not go out."""


# ---- one DAT ------------------------------------------------------------------------------------------------------------

def chunks(b):
    """{type: content} of a map DAT, read anew here and not by mapdat, which wrote it."""
    out, at = {}, 0
    while at < len(b):
        word, = struct.unpack_from('<I', b, at + 4)
        kind, size = word & 0x7F, (word >> 7 & 0x7FFFF) * 16
        if size < 16 or at + size > len(b) or kind in out:
            raise Wrong('is no map file')
        out[kind] = b[at + 16:at + size]
        at += size
    if sorted(out) != [0x00, 0x01, 0x20, 0x31]:
        raise Wrong('is no map file')
    return out


def name_of(texture):
    return texture[1:17].decode('latin1')


def picture_in(texture):
    """The picture of one of our DATs, as an array of 2048 by 2048 px, RGBA."""
    import io
    from PIL import Image
    head = struct.pack('<4s7I44x2I4s20x5I', b'DDS ', 124, 0x81007, SIZE, SIZE, SIZE * SIZE, 0, 0, 32, 4, b'DXT3', 0x1000, 0, 0, 0, 0)
    return np.asarray(Image.open(io.BytesIO(head + texture[BLOCKS:BLOCKS + SIZE * SIZE])).convert('RGBA'))


def check_form(key, new, old):
    """Stops unless the DAT `new` is the game's `old` for the map `key`, but for the picture, its size and its brightness."""
    if len(new) != LENGTH:
        raise Wrong(f'has {len(new)} bytes, not {LENGTH}')
    ours, theirs = chunks(new), chunks(old)
    texture, element = ours[0x20], ours[0x31]
    if texture[0] != 0xA1 or struct.unpack_from('<2I', texture, 21) != (SIZE, SIZE) or texture[57:61] != b'3TXD':
        raise Wrong(f'has no DXT3 picture of {SIZE} px')
    if name_of(texture) != name_of(theirs[0x20]) or not re.search(r'm_%03d_\d\d$' % key[0], name_of(texture).strip()):
        raise Wrong(f'is called {name_of(texture)!r}, and the file of the game {name_of(theirs[0x20])!r}')
    if struct.unpack('<4H', element[DRAWN]) != (SIZE, SIZE, 0, 0):
        raise Wrong('does not show its whole picture')
    if element[COLOURS] != b'\xff' * 16:
        raise Wrong('does not have the full brightness')
    same = [bytearray(e) for e in (element, theirs[0x31])]
    for e in same:
        e[DRAWN], e[COLOURS] = bytes(8), bytes(16)
    if same[0] != same[1] or ours[0x01] != theirs[0x01]:
        raise Wrong("differs from the game's file in more than the picture")


def check_place(new, at):
    """Stops unless the DAT has the corner of the map as map.svg has it (`at`, addon.projection). Those of ships have none."""
    corner = struct.unpack_from('<2h', chunks(new)[0x31], PART)
    if corner not in ((0, 0), (at['off_x'], at['off_y'])):
        raise Wrong(f'has its corner at {corner}, and map.svg at {(at["off_x"], at["off_y"])}')


def check_picture(new, png):
    """Stops unless the DAT shows the picture `png` (RGBA). Returns how far they are apart on average."""
    got, want = picture_in(chunks(new)[0x20]).astype(np.int16), png.astype(np.int16)
    solid = want[..., 3] > 250
    if ((got[..., 3] > 100) != (want[..., 3] > 127)).mean() > 0.002:
        raise Wrong('is not see-through where its picture is')
    apart = np.abs(got[..., :3] - want[..., :3]).mean(2) * solid
    tiles = apart.reshape(16, SIZE // 16, 16, SIZE // 16).mean((1, 3))           # a sign or a name that is not there shows in its tile
    if apart.mean() > FAR or tiles.max() > 3 * FAR:
        raise Wrong(f'is {apart.mean():.1f} of 255 from its picture, and {tiles.max():.1f} in one place')
    return float(apart.mean())


# ---- one map, in a process of its own -----------------------------------------------------------------------------------

class Worker:
    """What a process keeps from one map to the next."""
    me = None

    def __init__(self, folder):
        from tools.addon.rules import Atlas
        self.folder, self.target = folder, targets.load('dat')
        self.icons, self.atlas, self.maker = targets.Icons(self.target, '.'), Atlas('.'), datfiles.Maker(folder)

    def make(self, key, shown_as):
        """Makes the DATs of the finished map `key`, one for each map in `shown_as`. Returns [what the list says of it]."""
        import io
        from PIL import Image
        at, _, data = targets.compose(os.path.join('zones', *map(str, key), 'map.svg'), self.target, self.icons, self.atlas, '.')
        if (at['zone'], at['map_id']) != key:
            raise Wrong(f'its map.svg says that it is {at["map"]}')
        png, out = os.path.join(self.folder, '%d-%d.png' % key), []
        with open(png, 'wb') as fh:
            fh.write(data)
        picture = np.asarray(Image.open(io.BytesIO(data)).convert('RGBA'))
        for other in shown_as:
            self.maker.make(other, png)
            path = self.maker.files[other]
            made = os.path.join(self.maker.folder, path)
            with open(made, 'rb') as fh, open(os.path.join(self.maker.client.root, path), 'rb') as theirs:
                new, old = fh.read(), theirs.read()
            os.remove(made)
            check_form(other, new, old)
            check_place(new, at)
            apart = check_picture(new, picture)
            pack = zlib.compressobj(9, zlib.DEFLATED, -15)
            with open(made + '.z', 'wb') as fh:
                fh.write(pack.compress(new) + pack.flush())
            out.append({'key': other, 'of': key, 'path': path, 'sha': hashlib.sha256(new).hexdigest(), 'crc': zlib.crc32(new), 'apart': apart})
        os.remove(png)
        return out


def start(folder):
    os.nice(max(0, 19 - os.nice(0)))
    Worker.me = Worker(folder)


def one(key, shown_as):
    try:
        return Worker.me.make(key, shown_as)
    except (Exception, SystemExit) as e:            # every map is tried, and all that is wrong is said at once
        return f'{key[0]}/{key[1]}: {e if isinstance(e, (Wrong, SystemExit)) else f"{type(e).__name__}: {e}"}'


# ---- which maps ---------------------------------------------------------------------------------------------------------

def entry(key):
    """What zone.json says of a map."""
    doc = zonefile.load(key[0]) if key[0] >= 0 else None
    return next((m for m in (doc or {}).get('maps', []) if m['id'] == key[1]), {})


def plan(finished, maker):
    """({finished map: [the maps it is made for]}, {map: why the game's own stays}, [finished maps that the game has no file for]).

    A ship has several zones, and each has a file of its own: those marked `same_as` get the picture of the finished one, if the game
    puts the player on both in the same way."""
    records = {(z, r.map_id): (r.scale, r.off_x, r.off_y) for z, rs in maker.client.map_records().items() for r in rs}
    jobs, left = {k: [k] for k in finished if maker.owners.get(maker.files.get(k)) == k}, {}
    for key in sorted(maker.files):
        if (owner := maker.owners[maker.files[key]]) != key or key in jobs:
            continue
        said = entry(key)
        same = tuple(map(int, said['same_as'].split('/'))) if said.get('same_as') else None
        if same in jobs and records[same] == records[key]:
            jobs[same].append(key)
        elif key[0] < 0:
            left[key] = 'an overview of several zones, which we have not drawn'
        elif said.get('part_of'):
            left[key] = f'a piece of map {said["part_of"]}, which we have drawn whole'
        elif said.get('empty'):
            left[key] = 'we know no place in the zone that is on it'
        else:
            left[key] = 'not finished yet'
    without = [k for k in finished if k not in maker.files]
    if lost := [k for k in finished if k not in jobs and k not in without]:
        raise SystemExit('finished maps that would not be in the pack, as their file belongs to another map: '
                         + ', '.join('%d/%d' % k for k in lost))
    return jobs, left, without


def check_table(client):
    """Stops when the game has other map files than maps.tsv, so that no map gets lost after an update of the game."""
    def rows(text):
        return [(r[0], r[1], *r[3:]) for r in (line.split('\t') for line in text.splitlines())]
    with open(datfiles.TABLE, encoding='utf-8') as fh:
        if rows(fh.read()) != rows(datfiles.table(client, {})):
            raise SystemExit(f'the installed game has other map files than {datfiles.TABLE}. See what changed: ./mgpy -m tools.mapgen.datfiles')


# ---- the zip ------------------------------------------------------------------------------------------------------------

def listed(files, made, left, maps):
    """MAPS.txt: which map is in which file, and which maps are not in the pack. `maps`: how many finished maps are in it."""
    names = {}

    def called(key):
        name = names.setdefault(key[0], (zonefile.load(key[0]) or {}).get('name') if key[0] >= 0 else datfiles.OVERVIEWS[key[0]])
        number = entry(key).get('visual_id')
        return f'{name}, map #{number}' if number and sum(k[0] == key[0] for k in files) > 1 else name

    by_path = {}
    for key, path in sorted(files.items()):
        by_path.setdefault(path, []).append(key)
    rows = [('zone', 'map', 'file', 'name')] + [(str(k[0]), str(k[1]), path, called(k)) for path, keys in
                                              sorted(by_path.items(), key=lambda x: x[1]) if path in made for k in keys]
    out = [f'The files of this pack: {len(made)}, for {len(rows) - 1} maps of the game, made from {maps} maps of ours.',
           'Zone and map are the numbers that the game itself uses.', '']
    out += [f'{a:>4} {b:>4}  {c:<16} {d}' for a, b, c, d in rows]
    out += ['', '', f"These {len(left)} maps stay the game's own:", '']
    out += [f'{k[0]:>4} {k[1]:>4}  {files[k]:<16} {called(k)}: {why}' for k, why in sorted(left.items())]
    return '\n'.join(out) + '\n'


def write_zip(path, texts, made, folder, when):
    """`texts`: {name: contents}; `made`: {path: its line}, with what the workers packed. The same input gives the same bytes."""
    with zipfile.ZipFile(path, 'w') as z:
        for name in sorted([*texts, *made]):
            info = zipfile.ZipInfo(f'{PACK}/{name}', when)
            info.create_system, info.external_attr, info.compress_type = 0, 0o644 << 16, zipfile.ZIP_DEFLATED
            if name in texts:
                z.writestr(info, texts[name], compresslevel=9)
                continue
            with open(os.path.join(folder, 'DATs', name + '.z'), 'rb') as fh:
                data = fh.read()
            # zipfile cannot take what is packed already, and packing 2.6 GB in one process takes minutes. check_zip reads all of it again
            info.CRC, info.file_size, info.compress_size, info.header_offset = made[name]['crc'], LENGTH, len(data), z.fp.tell()
            z.fp.write(info.FileHeader(False) + data)
            z.filelist.append(info)
            z.NameToInfo[info.filename] = info
            z.start_dir, z._didModify = z.fp.tell(), True


def check_zip(path, texts, made):
    """Reads the finished zip as a player's program does: every file is there, whole, and the one that was checked, and nothing else."""
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        if sorted(names) != sorted(f'{PACK}/{n}' for n in [*texts, *made]):
            raise SystemExit('the zip does not have the files that it should have')
        for name in names:
            short, data = name.removeprefix(f'{PACK}/'), z.read(name)
            if short in made:
                key = made[short]['key']
                if hashlib.sha256(data).hexdigest() != made[short]['sha'] or not re.search(r'm_%03d_\d\d$' % key[0], name_of(chunks(data)[0x20]).strip()):
                    raise SystemExit(f'{name} in the zip is not the file of {key[0]}/{key[1]}')
            elif data != texts[short]:
                raise SystemExit(f'{name} in the zip is not what it was')


# ---- the command --------------------------------------------------------------------------------------------------------

def git(*words):
    return subprocess.run(['git', *words], capture_output=True, check=True).stdout.decode()


def clean_commit():
    if changed := git('status', '--porcelain'):
        raise SystemExit(f'only a clean checkout of a commit can be packed. Not committed:\n{changed}')
    return git('rev-parse', 'HEAD').strip()


def windows(text):
    return text.replace('\r\n', '\n').replace('\n', '\r\n').encode()


def read(path):
    with open(path, encoding='utf-8') as fh:
        return fh.read()


def map_data():
    """The number of this set of maps, also the fourth of the addon's version. Whoever publishes a new set raises it first."""
    number = read(MAP_DATA).strip() if os.path.exists(MAP_DATA) else ''
    if not re.fullmatch(r'[1-9]\d*', number):
        raise SystemExit(f'{MAP_DATA} has to have the number of this set of maps, and nothing else')
    return number


def main(argv):
    p = argparse.ArgumentParser(prog='mapgen datpack', description='Make the zip with all finished maps as map files of the game, for XIPivot. '
                                'It needs the installed game, which it only reads, and mapdat (SPEC 59, 60).')
    p.add_argument('maps', nargs='*', help='only these maps, to try it. The zip then has "trial" in its name')
    p.add_argument('--out', default=os.path.join('build', 'datpack'), help='the folder for the zip (default: build/datpack). It needs 2.5 GB of room')
    p.add_argument('--jobs', type=int, default=6, help='how many maps at once (default: 6)')
    a = p.parse_args(argv)
    began, commit, number = time.time(), clean_commit(), map_data()
    maker = datfiles.Maker(a.out)
    if maker.why:
        raise SystemExit(maker.why)
    check_table(maker.client)
    jobs, left, without = plan([tuple(map(int, k.split('/'))) for k in title.finished()], maker)
    if a.maps:
        asked = {tuple(map(int, zonefile.told(k, build=False).split('/'))) for k in a.maps}
        if unknown := asked - set(jobs):
            raise SystemExit('no finished map with a file in the game: ' + ', '.join('%d/%d' % k for k in sorted(unknown)))
        jobs = {k: v for k, v in jobs.items() if k in asked}
    os.makedirs(a.out, exist_ok=True)
    made, wrong = {}, []
    with tempfile.TemporaryDirectory(dir=a.out) as folder:
        with ProcessPoolExecutor(a.jobs, initializer=start, initargs=(folder,)) as pool:
            for n, job in enumerate(as_completed([pool.submit(one, k, v) for k, v in jobs.items()]), 1):
                got = job.result()
                if isinstance(got, str):
                    wrong.append(got)
                    print(got, flush=True)
                else:
                    made |= {line['path']: line for line in got}
                if n % 50 == 0:
                    print(f'{n} of {len(jobs)} maps, {time.time() - began:.0f} s', flush=True)
        if wrong:
            raise SystemExit(f'No pack: {len(wrong)} of {len(jobs)} maps are wrong, see above')
        if (n := sum(map(len, jobs.values()))) != len(made) or len({m['sha'] for m in made.values()}) != n:
            raise SystemExit(f'No pack: {n} files to make, {len(made)} made, {len({m["sha"] for m in made.values()})} of them different')
        texts = {name: windows(read(path)) for name, path in LEGAL.items()}
        texts = {f'licences/{name}': b for name, b in texts.items()}
        texts['MAPS.txt'] = windows(listed(maker.files, made, left, len(jobs)))
        page = read(os.path.join(TEXTS, 'README.txt'))
        texts['README.txt'] = windows(page.replace('NUMBER', f'{number} (commit {commit[:9]})').replace('PACK', PACK))
        if clean_commit() != commit:
            raise SystemExit('No pack: the checkout changed while it was made')
        name = f'{PACK}-dat-{number}{"-trial" if a.maps else ""}.zip'
        new = os.path.join(folder, name)
        write_zip(new, texts, made, folder, time.gmtime(int(git('show', '-s', '--format=%ct', commit)))[:6])
        check_zip(new, texts, made)
        out = os.path.join(a.out, name)
        os.replace(new, out)
        packsjson.add(a.out, commit, 'dat', len(jobs), [name], **({'trial': True} if a.maps else {}))
    print(f'{out}: {os.path.getsize(out) / 1e6:.0f} MB, {len(made) * LENGTH / 1e6:.0f} MB unpacked, {len(made)} files from {len(jobs)} maps, '
          f'map data {number}, commit {commit[:9]}, in {time.time() - began:.0f} s')
    print(f'the farthest from its picture: {max(m["apart"] for m in made.values()):.1f} of 255')
    if not a.maps:
        print("finished, but the game has no map there: " + ', '.join('%d/%d' % k for k in without))
        print("these stay the game's own:\n" + '\n'.join(f'  {k[0]}/{k[1]}: {why}' for k, why in sorted(left.items())))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
