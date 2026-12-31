"""Looks into a finished package for what must not leave: the game's data, pictures, and anything that tells whose computer built it.

    python -m tools.addon.leaks ZIP...

`package.py` runs this on what it built. Every file has to be one that is known here, so something new is refused until somebody has
thought about it."""
import getpass
import html
import io
import json
import os
import re
import socket
import struct
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ElementTree
import zipfile
import zlib

import zstandard

from . import paper
from .rules import Stop

REPO = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
SOURCE = 'addons/remapster2'
# {what a package has: the kind of it}. FOLDER is where all but the DLL is.
WINDOWER, ASHITA = 'addons/remapster2', 'resources/remapster2'
KINDS = [
    (r'remapster2-install\.txt', 'text'),
    (rf'{WINDOWER}/remapster2\.lua', 'text'),
    (rf'({WINDOWER}|plugins)/remapster2\.dll', 'dll'),
    (r'FOLDER/licences/LICENCES\.txt', 'text'),
    (r'FOLDER/licences/rust-standard-library\.html', 'text'),
    # Our own three, each of them: a package without one of them may not go out.
    (r'FOLDER/licences/LICENSE\.txt', 'text'),
    (r'FOLDER/licences/NOTICE\.txt', 'text'),
    (r'FOLDER/licences/ART-LICENCE\.txt', 'text'),
    (r'FOLDER/maps/SHA256SUMS', 'text'),
    (r'FOLDER/maps/(index|\d+-\d+)\.json\.zst', 'json'),
    (r'FOLDER/maps/\d+-\d+\.svg\.zst', 'svg'),
    (r'FOLDER/maps/paper-[a-z]+\.jpg\.zst', 'paper'),
    (r'FOLDER/maps/route-\d+-\d+\.(png|svg)\.zst', 'route'),
    (r'FOLDER/data/([a-z]+\.toml|GUIDE\.md|themes/GUIDE\.md|themes/(paper|midnight|blueprint|dark-clean|game)/package\.toml|themes/paper/PICTURES\.md|PACK/((minimap|fullmap|compass)/)?theme\.toml|PACK/map(-[a-z]+)?\.toml|PACK/fonts/[\w-]+\.txt)', 'committed'),
    (r'FOLDER/data/PACK/icons(-[a-z]+)?/[\w-]+\.svg', 'committed svg'),
    (r'FOLDER/data/PACK/icons/[\w-]+\.png', 'committed png'),
    (r'FOLDER/data/PACK/fonts/[\w\[\]-]+\.ttf', 'committed font'),
    (r'FOLDER/data/themes/midnight/midnight/pictures/(stars|mist)\.jpg', 'committed jpg'),
]
# The folder themes beside the DLL or the settings is that of the player, so no package ever has it. Our own are only there to be read.
THEMES = ['paper', 'midnight', 'blueprint', 'dark-clean', 'game']
PACK = f"(?:{'|'.join(f'themes/{t}/{t}' for t in THEMES)}|themes/game/game-[2-8])/"
KINDS = [(re.compile(p.replace('FOLDER', f'(?:{WINDOWER}|{ASHITA})').replace('PACK/', PACK)), kind) for p, kind in KINDS]
# What our own drawings are made of: none of these can hold a picture or lead to one.
SHAPES = {'svg', 'g', 'defs', 'style', 'symbol', 'use', 'path', 'rect', 'circle', 'ellipse', 'line', 'polyline', 'polygon', 'clipPath',
          'mask', 'title', 'text', 'tspan', 'linearGradient', 'radialGradient', 'stop'}
SVG = '{http://www.w3.org/2000/svg}'
PICTURES = [b'\x89PNG\r\n\x1a\n', b'\xff\xd8\xff', b'GIF87a', b'GIF89a', b'DDS ', b'BM', b'RIFF', b'II*\0', b'MM\0*', b'8BPS', b'\0\0\x01\0']
# Folders of people and of this kind of computer, whoever builds.
PLACES = [r'/home/', r'/Users/', r'[a-z]:[\\/]+users[\\/]', r'/root/', r'/wksp/', r'/steam/', r'/tmp/', r'[\w-]\.pdb\b', r'/registry/src/']
# The same for every file: Python writes none if it is not told.
ATTRIBUTES = 0o644 << 16
LARGEST = 64 << 20
# The side of a marker, in pixels: as in raster/src/marker.rs.
MARKER, MARKER_FILE = 96, 64 << 10
# In a drawing or a list: what leads out of it, and what can hold a picture, also when it is broken into lines.
LEADS_OUT = re.compile(r'data:|base64|@import|://|url\(\s*(?!["\']?#)|[A-Za-z0-9+/]{100,}|([A-Za-z0-9+/]{40,}[\s"\',]+){3}', re.I)


def about_this_computer():
    """What tells whose computer this is: names of the user and the computer, mail addresses, folders."""
    def said(*command):
        r = subprocess.run(command, cwd=REPO, capture_output=True, text=True)
        return r.stdout.strip() if not r.returncode else ''
    mail = said('git', 'config', 'user.email')
    names = {getpass.getuser(), socket.gethostname(), socket.gethostname().split('.')[0], mail, mail.split('@')[0],
             said('git', 'config', 'user.name'), *said('git', 'config', 'user.name').split()}
    folders = {REPO, os.path.expanduser('~'), tempfile.gettempdir(),
               *(os.environ[v] for v in ('CARGO_HOME', 'RUSTUP_HOME', 'XWIN_DIR', 'CARGO_TARGET_DIR') if os.environ.get(v))}
    return {n for n in names if len(n) > 2} - {'root', 'runner', 'localhost', 'the'}, {f for f in folders if len(f) > 4}


def private(names, commit):
    """Those that players do not read in the addon anyway. \"Akaden\" is its author, and that is no secret."""
    read = [f'{SOURCE}/{p}' for p in ('data', 'themes', 'install', 'windower', 'crates/game/src/ashita.rs')]
    def known(name):
        return not subprocess.run(['git', 'grep', '-iqwF', '-e', name, commit, '--', *read], cwd=REPO, capture_output=True).returncode
    return {n for n in names if not known(n)}


def finder(names, folders):
    """A function: bytes -> the first thing in them that gives the computer away, or None. Also finds it in UTF-16, as Windows
    writes text. `with_names`: False for the licences, where somebody else can have the same name."""
    words = [rf'(?<![a-z0-9]){re.escape(n)}(?![a-z0-9])' for n in sorted(names)]
    places = [re.escape(f) for f in sorted(folders)] + PLACES
    patterns = [re.compile('|'.join(w), re.I) for w in (places, words + places)]

    def find(data, with_names=True):
        pattern = patterns[with_names]
        for text in (data.decode('latin-1'), data.decode('utf-8', 'ignore'), data[::2].decode('latin-1'), data[1::2].decode('latin-1')):
            if found := pattern.search(text):
                return text[max(found.start() - 30, 0):found.end() + 30]
        return None
    return find


def strings(value):
    """Every text in a parsed JSON file, the names of its fields too."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, (list, dict)):
        for v in value if isinstance(value, list) else [*value, *value.values()]:
            yield from strings(v)


def check_text(text):
    if found := LEADS_OUT.search(re.sub(r' xmlns(:\w+)?="http://www\.w3\.org/[\w/]+"', '', text)):
        raise Stop(f'leads somewhere else, or holds something: {text[found.start():found.end() + 30][:60]!r}')


def unpack(data):
    """What a zstd file has in it, and nothing may come after that."""
    reader = zstandard.ZstdDecompressor().decompressobj()
    found = reader.decompress(data)
    if not reader.eof or reader.unused_data or len(found) > LARGEST:
        raise Stop('is not one zstd file and nothing else')
    return found


def check_svg(data):
    if b'<!' in data or b'<?' in data.lstrip()[5:]:
        raise Stop('has a comment or a declaration')
    root = ElementTree.fromstring(data)
    for node in root.iter():
        if node.tag.removeprefix(SVG) not in SHAPES:
            raise Stop(f'has a <{node.tag.removeprefix(SVG)}>')
        for name, value in node.attrib.items():
            if name.split('}')[-1] == 'href' and not value.startswith('#'):
                raise Stop(f'leads somewhere else: {value[:60]}')


def check_png(data):
    """A picture of a marker: small, and with nothing in the file but its pixels."""
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        raise Stop('is no PNG')
    at, parts = 8, []
    while at < len(data):
        length, part = struct.unpack_from('>I4s', data, at)
        parts.append((part, data[at + 8:at + 8 + length]))
        at += 12 + length
    if at != len(data) or parts[0][0] != b'IHDR' or parts[-1] != (b'IEND', b'') or {part for part, _ in parts} - {b'IHDR', b'PLTE', b'tRNS', b'IDAT', b'IEND'}:
        raise Stop('has more in it than a picture')
    width, height, depth, colours, *rest = struct.unpack_from('>IIBBBBB', data, 16)
    if len(data) > MARKER_FILE or max(width, height) > MARKER:
        raise Stop(f'is larger than {MARKER} pixels or {MARKER_FILE >> 10} KB, so it is no marker')
    reader = zlib.decompressobj()
    row = (width * depth * {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[colours] + 7) // 8 + 1
    pixels = reader.decompress(b''.join(d for part, d in parts if part == b'IDAT'), height * row + 1)
    if len(parts[0][1]) != 13 or any(rest) or len(pixels) != height * row or not reader.eof or reader.unused_data:
        raise Stop('has more in it than its pixels, or less')


def check_jpg(data):
    """A background of a theme, which tools/addon/sky.py makes: with nothing in the file but the picture."""
    if data[:2] != b'\xff\xd8' or data[-2:] != b'\xff\xd9':
        raise Stop('is no JPEG')
    at = 2
    while data[at:at + 2] != b'\xff\xda':
        marker, length = struct.unpack_from('>HH', data, at)
        # The head of JFIF without a small picture in it, tables, and one frame.
        if marker not in (0xFFDB, 0xFFC4, 0xFFC0) and (marker, length) != (0xFFE0, 16):
            raise Stop('has more in it than a picture')
        at += 2 + length
    if re.search(rb'\xff[^\0]', data[at + 2:-2]):
        raise Stop('has more in it than a picture')


def of_code(version):
    """0.7.0+commit of 0.7.0.1+commit. The fourth number is that of the maps, which only the pack knows."""
    return re.sub(r'\.\d+\+', '+', version)


def check_dll(data, version):
    """The headers, too: what the linker writes about the build."""
    if data[:2] != b'MZ':
        raise Stop('is no DLL')
    head = struct.unpack_from('<I', data, 0x3C)[0]
    if data[head:head + 4] != b'PE\0\0' or struct.unpack_from('<H', data, head + 4)[0] != 0x14C:
        raise Stop('is not for 32-bit Windows')
    sections, size = struct.unpack_from('<H', data, head + 6)[0], struct.unpack_from('<H', data, head + 20)[0]
    rva, length = struct.unpack_from('<II', data, head + 24 + 96 + 6 * 8)   # the debug directory
    table = head + 24 + size
    for n in range(sections):
        virtual, start, raw, at = (struct.unpack_from('<I', data, table + 40 * n + o)[0] for o in (8, 12, 16, 20))
        if start <= rva < start + max(virtual, raw):
            for entry in range(at + rva - start, at + rva - start + length, 28):
                if struct.unpack_from('<I', data, entry + 12)[0] == 2:   # CodeView: the path of the PDB
                    raise Stop('names a file with debug information')
    for name in (b'luaopen_remapster2\0', b'expCreatePlugin\0'):
        if name not in data:
            raise Stop(f'has no {name[:-1].decode()}')
    if b'standin_' in data:
        raise Stop('was built with the hooks for tests')
    if version.encode() not in data:
        raise Stop(f'is not version {version}')


def committed(commit):
    """{path below SOURCE: git's hash of the file} at a commit."""
    listing = subprocess.run(['git', 'ls-tree', '-r', '-z', commit, SOURCE + '/'], cwd=REPO, capture_output=True, text=True, check=True).stdout
    entries = [e.split('\t') for e in listing.split('\0') if e]
    return {path[len(SOURCE) + 1:]: about.split()[2] for about, path in entries}


def ships(path):
    """Whether players get this file of the repository in the folder `data`."""
    return path.startswith(('data/', 'themes/')) and not path.endswith('.zip')


def papers(commit):
    """{name in the pack: the picture}: the papers, made again from a commit, and its hand-drawn ways. No other pictures of maps may leave."""
    def of(path):
        return subprocess.run(['git', 'cat-file', 'blob', f'{commit}:{path}'], cwd=REPO, capture_output=True, check=True).stdout
    ways = [p for p in committed(commit) if p.startswith('routes/')]
    return paper.make(of(paper.SHEET), json.loads(of(paper.TOKENS))) | {f'route-{os.path.basename(p)}': of(f'{SOURCE}/{p}') for p in ways}


def git_hash(data):
    r = subprocess.run(['git', 'hash-object', '--stdin', '--no-filters'], cwd=REPO, input=data, capture_output=True, check=True)
    return r.stdout.decode().strip()


def check(path, version, known, find, sheets):
    """Raises Stop at the first thing that must not be in the package. `known`: of `committed`, and `sheets` of `papers`."""
    def look(what, data, with_names=True):
        if found := find(data, with_names):
            raise Stop(f'{what} says something about the computer: {found!r}')

    with open(path, 'rb') as fh:
        whole = fh.read()
    seen = set()
    with zipfile.ZipFile(io.BytesIO(whole)) as z:
        if z.comment:
            raise Stop('the package has a comment')
        for info in z.infolist():
            name = info.filename
            try:
                look('its name', name.encode())
                if info.extra or info.comment or info.external_attr != ATTRIBUTES or info.create_system:
                    raise Stop('has more about itself than a name and a time')
                kind = next((k for p, k in KINDS if p.fullmatch(name)), None)
                if not kind or name in seen:
                    raise Stop('is not known here')
                seen.add(name)
                data = z.read(info)
                if name.endswith('.zst'):
                    data = unpack(data)
                if kind in ('paper', 'route'):
                    if data != sheets.get(name.split('/')[-1].removesuffix('.zst')):
                        raise Stop(f'is not the {kind} that the commit has')
                    if not name.endswith('.svg.zst'):
                        continue
                if kind == 'committed png':
                    check_png(data)
                elif kind == 'committed jpg':
                    check_jpg(data)
                elif any(data.startswith(p) for p in PICTURES):
                    raise Stop('is a picture')
                if kind not in ('dll', 'committed png', 'committed jpg') and 'font' not in kind:
                    data.decode('utf-8')
                look('it', data, name.split('/')[-2:-1] != ['licences'])
                is_svg = kind.endswith('svg') or name.endswith('.svg.zst')
                if kind == 'json' or is_svg:
                    text = data.decode('utf-8')
                    check_text(text)
                    # Also as it reads without the escapes, which can hide a broken line.
                    check_text('\n'.join(strings(json.loads(text))) if kind == 'json' else html.unescape(text))
                if kind.startswith('committed'):
                    source = 'data/' + name.split('/data/')[1]
                    source = source.removeprefix('data/') if source.startswith('data/themes/') else source
                    if known.get(source) != git_hash(data):
                        raise Stop(f'is not {source} of the commit')
                if is_svg:
                    check_svg(data)
                if kind == 'dll':
                    check_dll(data, of_code(version))
            except (Stop, ValueError, KeyError, struct.error, zlib.error, zstandard.ZstdError, ElementTree.ParseError) as e:
                raise Stop(f'{name}: {e}') from None
    for path in known:
        if ships(path) and not any(name.endswith('/data/' + path.removeprefix('data/')) for name in seen):
            raise Stop(f'{path} is missing')
    for pattern, _ in KINDS:
        if pattern.pattern.startswith(WINDOWER) and any(n.startswith('plugins/') for n in seen):
            continue   # Ashita needs no Lua file
        if not any(pattern.fullmatch(name) for name in seen):
            raise Stop(f'nothing is like {pattern.pattern}')
    return len(seen)


def main(paths):
    commit = None
    for path in paths:
        found = re.fullmatch(r'remapster2-([\d.]+)-([0-9a-f]{9})-(windower|ashita)\.zip', os.path.basename(path))
        if not found:
            raise Stop(f'{path}: not the name of a package')
        commit = found[2]
        names, folders = about_this_computer()
        count = check(path, f'{found[1]}+{commit}', committed(commit), finder(private(names, commit), folders), papers(commit))
        print(f'{os.path.basename(path)}: {count} files, nothing in them that must not leave')


if __name__ == '__main__':
    try:
        main(sys.argv[1:])
    except Stop as e:
        sys.exit(str(e))
