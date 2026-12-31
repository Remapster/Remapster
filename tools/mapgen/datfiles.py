"""The map files of the game: which DAT is which map, and one of them made anew with our picture (SPEC 59). Our own code.

    ./mgpy -m tools.mapgen.datfiles         writes tools/mapdat/maps.tsv from the installed game; after an update of the game

The client's own table (FFXiMain.dll, tools/gatherers/dat.py) says which file a map is, so nothing is looked up by a name or a number.
`mg compose --target dat` reads that table each time. maps.tsv is for people: it holds ids and paths, and nothing of the game's content.
The new file is written by tools/mapdat, a program of its own.
"""
import os
import shutil
import subprocess
import sys

from tools.gatherers import dat

TABLE = 'tools/mapdat/maps.tsv'
PROGRAM = 'mapdat'
BUILT = os.path.join('tools', 'mapdat', 'target', 'release', PROGRAM)
KINDS = {0xA1: 'dxt3', 0xB1: 'palette'}
OVERVIEWS = {-1: 'Bastok', -2: 'Windurst', -3: 'Jeuno', -4: "Tu'Lia", -5: "San d'Oria"}      # maps of a whole city, which no zone has


def head(path):
    """(the name of its picture, its kind) of a map DAT: 'm_230_00', 'dxt3'."""
    with open(path, 'rb') as fh:
        b = fh.read(0x41)
    return b[0x39:0x41].decode('latin1').strip(), KINDS[b[0x30]]


def files(client):
    """{(zone, map): its file, relative to the game's folder}, by the client's table. Some maps share a file."""
    out = {}
    for zone, records in client.map_records().items():
        for r in records:
            if path := client.file_table().get(r.file_id):
                out[zone, r.map_id] = path
    return out


def owners(found, name):
    """{file: the map it is drawn for}: the one that its picture is named after, else the first that uses it. `name(file)` is that name."""
    out = {}
    for key in sorted(found):
        path = found[key]
        if path not in out or name(path) == 'm_%03d_%02d' % key:
            out[path] = key
    return out


class Maker:
    """Writes the DATs of maps into `folder`/DATs, laid out as XIPivot wants them."""

    def __init__(self, folder):
        self.folder, self.why = os.path.join(folder, 'DATs'), None
        self.program = shutil.which(PROGRAM) or shutil.which(os.path.abspath(BUILT))
        if not self.program:
            self.why = f'no DAT: there is no {PROGRAM}; build it with `cargo build --release` in tools/mapdat'
            return
        try:
            self.client = dat.Client()
        except FileNotFoundError as e:
            self.why = f'no DAT: {e}'
            return
        self.files = files(self.client)
        self.owners = owners(self.files, lambda p: head(os.path.join(self.client.root, p))[0])

    def make(self, key, png):
        """Makes the DAT of the map (zone, map id) from its picture. Returns a line that says so, or why there is none."""
        if self.why:
            return f'\n  {self.why}'
        if not (path := self.files.get(key)):
            return '\n  no DAT: the game has no map there'
        if (owner := self.owners[path]) != key:
            return f'\n  no DAT: the game shows the file of {owner[0]}/{owner[1]} here'
        # our px (0, 0) is the corner of the map by the zone's own scale and offset. The game's picture starts a px lower in most files
        done = subprocess.run([self.program, 'replace', os.path.join(self.client.root, path), png, os.path.join(self.folder, path), '--start', '0,0'],
                              capture_output=True, encoding='utf-8')
        if done.returncode:
            raise SystemExit(f'{key[0]}/{key[1]}: {done.stderr.strip()}')
        return f'\n  {done.stdout.strip()}'


def table(client, names):
    """maps.tsv, as text. `names`: {zone: its name}."""
    found = files(client)
    heads = {p: head(os.path.join(client.root, p)) for p in set(found.values())}
    owner = owners(found, lambda p: heads[p][0])
    rows = ['zone\tmap\tname\tfile\tkind\tfile_of']
    for (zone, map_id), path in sorted(found.items()):
        of = owner[path]
        rows.append('\t'.join((str(zone), str(map_id), names.get(zone) or OVERVIEWS.get(zone, ''), path, heads[path][1],
                               '' if of == (zone, map_id) else f'{of[0]}/{of[1]}')))
    return '\n'.join(rows) + '\n'


def main():
    from . import zonefile
    from .imgio import atomic_write
    client = dat.Client()
    text = table(client, {int(z): (zonefile.load(z) or {}).get('name') for z in os.listdir('zones') if z.isdigit()})
    atomic_write(TABLE, text.encode())
    print(f'{TABLE}: {text.count(chr(10)) - 1} maps, by the client of {client.tables_date}')


if __name__ == '__main__':
    sys.exit(main())
