"""What `mg install` puts on a computer, none of it committed (THIRD_PARTY.md). Every file is pinned by its SHA-256 and
checked: in librsvg.lock.json, in pins/<package>.txt, or here. Our own code.

- zig, from the PyPI package ziglang: the C++ compiler `build-recast` uses where $CXX is not set, so no compiler has to
  be installed. uv installs it, with every file checked against pins/ziglang.txt, into build/third_party/pypi/; so
  zstandard, which unpacks the conda packages where Python has no compression.zstd (before 3.14), and py-rattler,
  which `lock` solves librsvg's packages with.
- rsvg-convert: librsvg from conda-forge with the libraries it needs, unpacked into build/third_party/librsvg/.
  librsvg.lock.json names the packages for each system; `./mgpy -m tools.mapgen.downloads lock` solves them and pins the
  PyPI packages again. mg puts it first on PATH when it is there (`use`), for itself and the sessions it starts;
  without it the system's rsvg-convert draws, as before. On Windows rsvg-convert must lay out text with fontconfig
  (PANGOCAIRO_BACKEND=fc), as on Linux; with Windows' own backend every label moves.
- The fonts of the maps, Crimson Pro and Uncial Antiqua from Google Fonts, installed for the current user, needing no
  administrator rights (a user without them is not tried on Windows).

On Bev's Windows 11 VM (PowerShell 5.1, 2026-12-22) `mg install` works: 240 s the first time, 1.9 s the second, and
--force too, but for a font another program held for a moment. Its bake.exe bakes the same bytes as Linux on four
made-up terrains, and its rsvg-convert draws three maps into the same PNG files as Linux (docs/mapgen/INSTALL.md).
"""
import contextlib
import fnmatch
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import zipfile

from . import osys
from .config import CODE

THIRD_PARTY = os.path.join('build', 'third_party')     # build tools, in the repository's gitignored build/
TIMEOUT = 60                                            # seconds a server may stay silent before a download fails
TOOLS = {'ziglang': '0.17.1', 'zstandard': '0.26.0', 'py-rattler': '0.30.2'}       # PyPI packages, in pins/<name>.txt
PINS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pins')

RSVG = '2.62.4'
LOCK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'librsvg.lock.json')
RSVG_DIR = os.path.join(CODE, THIRD_PARTY, 'librsvg')
CACHE = os.path.join(CODE, THIRD_PARTY, 'downloads')
MARK = 'remapster-lock.sha256'                          # in an unpacked folder: what it was unpacked from
PLATFORMS = {'linux-64': [('__glibc', '2.17'), ('__unix', '0'), ('__linux', '4.18')], 'win-64': [('__win', '0')]}
# Packages rsvg-convert does not load: headers, conda's own fonts (the system's fonts stay the fallback, as with the
# system's rsvg-convert), and the Python that glib's build scripts bring on Windows.
SKIP = ('*-devel', 'font-ttf-*', 'fonts-conda-*', 'glib', 'glib-tools', 'python', 'python_abi', 'tk', 'openssl',
        'tzdata', 'packaging', 'libsqlite', 'libmpdec', 'ca-certificates')

FONTS_COMMIT = 'ba5b6e57f9ba58c967fbe54dafb5eaa12fcc77c9'      # github.com/google/fonts, 2026-12-22
FONTS = {     # file: (family, its name in Windows' font list, path in google/fonts, SHA-256)
    'CrimsonPro[wght].ttf': ('Crimson Pro', 'Crimson Pro (TrueType)', 'ofl/crimsonpro/CrimsonPro[wght].ttf',
                             '16aa9fb7300a93637da51fac03a071b2ff08b6bbf65f99c794c25f040b58af6a'),
    'CrimsonPro-Italic[wght].ttf': ('Crimson Pro', 'Crimson Pro Italic (TrueType)',
                                    'ofl/crimsonpro/CrimsonPro-Italic[wght].ttf',
                                    'a74dc11dcf2fbb1452064e42395a40a907ca630b49cff86012223785e52b2559'),
    'UncialAntiqua-Regular.ttf': ('Uncial Antiqua', 'Uncial Antiqua (TrueType)', 'ofl/uncialantiqua/UncialAntiqua-Regular.ttf',
                                  '33a5128b59d1c95d4f3788164f4ab3a1196f0a982263cb2cd278c47418366766'),
}
FONTS_HERE = os.path.join(CODE, 'addons', 'remapster2', 'themes', 'paper', 'paper', 'fonts')     # the addon has the same files
FAMILIES = sorted({f[0] for f in FONTS.values()})
WIN_FONTS_KEY = r'Software\Microsoft\Windows NT\CurrentVersion\Fonts'


class Failed(RuntimeError):
    """A download or an install that did not work; the message says what to do."""


# ---- downloads ----------------------------------------------------------------------------------------------------

def sha256(path):
    with open(path, 'rb') as fh:
        return hashlib.file_digest(fh, 'sha256').hexdigest()


def _download(url, path):
    """`url` into `path`, through `path`.part: a download that fails leaves nothing."""
    import http.client
    import urllib.error
    import urllib.request                       # here: `extract view`, which loads bake, starts without it
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    part = path + '.part'
    short = f'the download of {url} was cut short{{}}. Check the connection, then run it again'
    try:
        with urllib.request.urlopen(url, timeout=TIMEOUT) as r, open(part, 'wb') as fh:
            shutil.copyfileobj(r, fh, 1 << 20)
            want, got = r.headers.get('Content-Length'), fh.tell()
        if want and want.isdigit() and got < int(want):        # http.client reads a body that breaks off as one that ends
            raise Failed(short.format(f', at {got} of {want} bytes'))
    except BaseException as e:
        with contextlib.suppress(OSError):
            os.remove(part)
        if isinstance(e, http.client.IncompleteRead):   # a chunked body that breaks off
            raise Failed(short.format('')) from None
        if isinstance(e, (OSError, urllib.error.URLError, http.client.HTTPException)):
            raise Failed(f'cannot download {url}: {getattr(e, "reason", None) or str(e) or type(e).__name__}. Check '
                         'the connection, then run it again') from None
        raise
    _swap(part, path)


def _swap(new, path):
    """`new` in place of `path`; when that fails (on Windows, while another program has `path` open), `new` goes."""
    try:
        osys.replace(new, path)
    except OSError:
        with contextlib.suppress(OSError):
            os.remove(new)
        raise


def _put_back(path):
    """An install that was stopped in the middle of `_swap_folder`: the old folder, whole, back in the place that is empty."""
    if os.path.isdir(path + '.old') and not os.path.exists(path):
        with contextlib.suppress(OSError):
            osys.rename(path + '.old', path)


def _swap_folder(new, path):
    """The folder `new` in place of `path`. The old one is set aside whole first: when that fails (on Windows, while a program
    in it runs), it stays as it was and `new` goes."""
    old = path + '.old'
    _put_back(path)
    osys.rmtree(old, ignore_errors=True)
    try:
        if os.path.exists(path):
            osys.rename(path, old)
        try:
            osys.rename(new, path)
        except OSError:
            if os.path.exists(old):
                osys.rename(old, path)
            raise
    except OSError as e:
        osys.rmtree(new, ignore_errors=True)
        raise Failed(f'cannot replace {path}: {e.strerror}. Is a program in it running? What was there stays: run '
                     'it again when no map is being drawn') from None
    osys.rmtree(old, ignore_errors=True)


def _put(src, path):
    """A copy of `src` in place of `path`, whole or not at all."""
    shutil.copyfile(src, path + '.new')
    _swap(path + '.new', path)


def get(url, digest, path, force=False):
    """The file `path`, downloaded from `url` unless it is there with this SHA-256 (`force`: downloaded again). The file
    there stays until a download with this SHA-256 replaces it; one with another is removed."""
    if os.path.exists(path) and not force and sha256(path) == digest:
        return path
    new = path + '.new'
    _download(url, new)
    got = sha256(new)
    if got != digest:
        os.remove(new)
        raise Failed(f'{url} sent a file with SHA-256 {got}, not the pinned {digest}. It is removed: run it again, and '
                     'if it says the same, the file there has changed and the pin no longer holds')
    _swap(new, path)
    return path


# ---- PyPI packages, pinned by hash --------------------------------------------------------------------------------

def uv():
    """uv's path: uv names itself in $UV for what it runs."""
    exe = os.environ.get('UV') or shutil.which('uv')
    if not exe:
        raise Failed('no uv on PATH: docs/mapgen/INSTALL.md, step 1')
    return exe


def tool(name, force=False):
    """The folder that the pinned PyPI package `name` is installed in, for this Python. uv installs it there once,
    every file checked against the hashes in pins/<name>.txt (`uv run --with` would not check them)."""
    py = f'py{sys.version_info[0]}{sys.version_info[1]}'
    target = os.path.join(CODE, THIRD_PARTY, 'pypi', f'{name}-{TOOLS[name]}-{py}')
    _put_back(target)
    if os.path.exists(os.path.join(target, MARK)) and not force:
        return target
    new = target + '.new'
    osys.rmtree(new, ignore_errors=True)
    try:
        subprocess.run([uv(), 'pip', 'install', '--quiet', '--require-hashes', '--no-deps', '--python', sys.executable,
                        '--target', new, '-r', os.path.join(PINS, f'{name}.txt')], check=True)
    except subprocess.CalledProcessError:
        raise Failed(f'uv could not install {name} {TOOLS[name]} as pins/{name}.txt pins it (it says why above): check '
                     'the connection, then run it again') from None
    with open(os.path.join(new, MARK), 'w', encoding='ascii') as fh:
        fh.write(sha256(os.path.join(PINS, f'{name}.txt')) + '\n')
    _swap_folder(new, target)
    return target


def zig_cxx(force=False):
    """The command of zig's C++ compiler."""
    return [os.path.join(tool('ziglang', force), 'ziglang', 'zig.exe' if osys.WINDOWS else 'zig'), 'c++']


def pin(name, version):
    """pins/<name>.txt: every file of the package's release on PyPI, by its SHA-256 as PyPI gives it."""
    import urllib.request
    with urllib.request.urlopen(f'https://pypi.org/pypi/{name}/{version}/json', timeout=TIMEOUT) as r:
        files = json.load(r)['urls']
    lines = [f'# {name} {version}: every file of it on PyPI, by its SHA-256. Made by `./mgpy -m tools.mapgen.downloads lock`.',
             f'{name}=={version} \\'] + [f'    --hash=sha256:{d} \\' for d in sorted(f['digests']['sha256'] for f in files)]
    lines[-1] = lines[-1].removesuffix(' \\')
    path = os.path.join(PINS, f'{name}.txt')
    with open(path, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('\n'.join(lines) + '\n')
    return path


# ---- librsvg ------------------------------------------------------------------------------------------------------

def conda_platform():
    """The conda platform of this computer, or None where librsvg.lock.json has none."""
    machine = platform.machine().lower()
    if machine not in ('x86_64', 'amd64'):
        return None
    return 'linux-64' if osys.LINUX else 'win-64' if osys.WINDOWS else None


def _lock():
    with open(LOCK, encoding='utf-8') as fh:
        return json.load(fh)


def _stamp(packages):
    return hashlib.sha256('\n'.join(p['sha256'] for p in packages).encode()).hexdigest()


def rsvg_convert():
    """The downloaded rsvg-convert, or None. conda puts a Windows package's programs and DLLs in Library/bin."""
    exe = os.path.join(RSVG_DIR, 'Library', 'bin', 'rsvg-convert.exe') if osys.WINDOWS else \
        os.path.join(RSVG_DIR, 'bin', 'rsvg-convert')
    return exe if os.path.exists(os.path.join(RSVG_DIR, MARK)) and os.path.isfile(exe) else None


def rsvg_current():
    """Whether the downloaded librsvg is the one librsvg.lock.json names."""
    plat = conda_platform()
    try:
        with open(os.path.join(RSVG_DIR, MARK), encoding='ascii') as fh:
            return bool(plat) and fh.read().strip() == _stamp(_lock()['platforms'][plat])
    except OSError:
        return False


def use():
    """Put the downloaded rsvg-convert first on PATH, for mg and for the sessions and tools it starts. On Windows every
    rsvg-convert lays out text with fontconfig, as on Linux: with Windows' own backend each label shifts."""
    if osys.WINDOWS:
        os.environ.setdefault('PANGOCAIRO_BACKEND', 'fc')
    exe = rsvg_convert()
    if exe:
        here, path = os.path.dirname(exe), os.environ.get('PATH', '')
        if here not in path.split(os.pathsep):
            os.environ['PATH'] = here + os.pathsep + path
    return exe


def _unzstd(pairs):
    """Decompress each (zst file, out file): with Python's compression.zstd (3.14), else with the pinned zstandard."""
    try:
        from compression import zstd
        decompress = zstd.decompress
    except ImportError:
        if tool('zstandard') not in sys.path:
            sys.path.insert(0, tool('zstandard'))
        import zstandard

        def decompress(data):                      # a frame may not say its size: decompressobj takes it anyway
            return zstandard.ZstdDecompressor().decompressobj().decompress(data)
    for a, b in pairs:
        with open(a, 'rb') as i, open(b, 'wb') as o:
            o.write(decompress(i.read()))


def _wanted(name):
    """Whether a file of a package goes into the prefix: no headers, and of the programs only rsvg-convert."""
    top, base = os.path.dirname(name), os.path.basename(name)
    if name.startswith(('include/', 'Library/include/')):
        return False
    if top in ('bin', 'Scripts') or top == 'Library/bin' and base.lower().endswith('.exe'):
        return base in ('rsvg-convert', 'rsvg-convert.exe')
    return True


def relocate(path, placeholder, prefix, mode):
    """Put the real prefix where conda's build left its placeholder, as conda does on install: in a text file the path
    itself (forward slashes on Windows), in a binary each C string padded with NULs to its old length."""
    with open(path, 'rb') as fh:
        data = fh.read()
    old = placeholder.encode()
    if mode == 'binary':
        new = prefix.encode()
        if len(new) > len(old):
            raise Failed(f'{prefix} is longer than conda\'s placeholder ({len(old)} characters): choose a shorter path')

        def pad(m):
            s = m.group(0).replace(old, new)
            return s + b'\0' * (len(m.group(0)) - len(s))
        data = re.sub(re.escape(old) + rb'[^\0]*\0', pad, data)
    else:
        data = data.replace(old, (prefix.replace('\\', '/') if osys.WINDOWS else prefix).encode())
    with open(path, 'wb') as fh:
        fh.write(data)


def unpack(conda, into, prefix, work):
    """Unpack one .conda package into the folder `into`, which becomes `prefix`. `work`: a folder for its tar files."""
    stem = os.path.basename(conda).removesuffix('.conda')
    with zipfile.ZipFile(conda) as z:
        parts = {k: os.path.join(work, f'{k}-{stem}.tar') for k in ('info', 'pkg')}
        for k, out in parts.items():
            with open(out + '.zst', 'wb') as fh:
                fh.write(z.read(f'{k}-{stem}.tar.zst'))
    _unzstd([(p + '.zst', p) for p in parts.values()])
    with tarfile.open(parts['info']) as t:
        paths = json.load(t.extractfile('info/paths.json'))['paths']
    with tarfile.open(parts['pkg']) as t:
        t.extractall(into, members=[m for m in t.getmembers() if _wanted(m.name)], filter='data')
    for p in paths:
        there = os.path.join(into, p['_path'])
        if p.get('prefix_placeholder') and os.path.isfile(there) and not os.path.islink(there):
            relocate(there, p['prefix_placeholder'], prefix, p.get('file_mode', 'text'))
    for p in parts.values():
        os.remove(p)
        os.remove(p + '.zst')


def install_rsvg(force=False):
    """Download librsvg's packages for this computer (each checked) and unpack them into build/third_party/librsvg.
    Returns the path of its rsvg-convert. Nothing is done when the same packages are there already, unless `force`:
    then they are downloaded and unpacked again."""
    plat = conda_platform()
    if not plat:
        raise Failed(f'librsvg.lock.json has no librsvg for {sys.platform} on {platform.machine()}: install rsvg-convert '
                     'as docs/mapgen/INSTALL.md says')
    packages = _lock()['platforms'][plat]
    _put_back(RSVG_DIR)
    if rsvg_current() and rsvg_convert() and not force:
        return rsvg_convert()
    files = [get(p['url'], p['sha256'], os.path.join(CACHE, p['url'].rsplit('/', 1)[1]), force) for p in packages]
    new = RSVG_DIR + '.new'
    osys.rmtree(new, ignore_errors=True)
    with tempfile.TemporaryDirectory(dir=CACHE) as work:
        for f in files:
            unpack(f, new, RSVG_DIR, work)
    with open(os.path.join(new, MARK), 'w', encoding='ascii') as fh:
        fh.write(_stamp(packages) + '\n')
    _swap_folder(new, RSVG_DIR)
    return rsvg_convert()


async def _solve(spec):
    """{platform: [package]} of conda-forge's packages for `spec`, by py-rattler."""
    from rattler import BuildString, GenericVirtualPackage, PackageName, Version, solve
    out = {}
    for plat, virtual in PLATFORMS.items():
        vps = [GenericVirtualPackage(PackageName(n), Version(v), BuildString('0')) for n, v in virtual]
        recs = await solve(sources=['conda-forge'], specs=[spec], platforms=[plat, 'noarch'], virtual_packages=vps)
        out[plat] = sorted(({'name': r.name.normalized, 'version': str(r.version), 'build': str(r.build), 'url': r.url,
                             'sha256': r.sha256.hex(), 'size': r.size} for r in recs), key=lambda x: x['name'])
    return out


def lock():
    """Pin the PyPI packages of TOOLS again (pins/), then solve librsvg's packages for each platform again, from
    conda-forge, and write librsvg.lock.json. Returns the files written."""
    import asyncio
    written = [pin(name, version) for name, version in TOOLS.items()]
    sys.path.insert(0, tool('py-rattler', force=True))
    solved = asyncio.run(_solve(f'librsvg =={RSVG}'))
    doc = {'librsvg': RSVG, 'channel': 'conda-forge', 'solver': f'py-rattler=={TOOLS["py-rattler"]}', 'skip': list(SKIP),
           'platforms': {p: [x for x in got if not any(fnmatch.fnmatch(x['name'], s) for s in SKIP)]
                         for p, got in solved.items()}}
    with open(LOCK, 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(doc, fh, indent=1)
        fh.write('\n')
    return [*written, LOCK]


# ---- fonts --------------------------------------------------------------------------------------------------------

def fonts_dir():
    """Where a user's own fonts go: no administrator needed."""
    if osys.WINDOWS:
        return os.path.join(os.environ['LOCALAPPDATA'], 'Microsoft', 'Windows', 'Fonts')
    if osys.MACOS:
        return os.path.expanduser('~/Library/Fonts')
    return os.path.join(os.environ.get('XDG_DATA_HOME') or os.path.expanduser('~/.local/share'), 'fonts', 'remapster')


def _win_fonts():
    """The names in Windows' font lists, the user's and the machine's."""
    import winreg
    names = []
    for hive in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
        try:
            with winreg.OpenKey(hive, WIN_FONTS_KEY) as key:
                names += [winreg.EnumValue(key, i)[0] for i in range(winreg.QueryInfoKey(key)[1])]
        except OSError:
            pass
    return names


def _register(files):
    """Windows: name the fonts in the user's font list, which needs no administrator, and tell the running programs."""
    import ctypes
    import winreg
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, WIN_FONTS_KEY) as key:
        for name, path in files:
            winreg.SetValueEx(key, FONTS[name][1], 0, winreg.REG_SZ, path)
    for _, path in files:
        ctypes.windll.gdi32.AddFontResourceW(path)
    ctypes.windll.user32.SendMessageTimeoutW(0xFFFF, 0x001D, 0, 0, 0x0002, 1000, None)     # WM_FONTCHANGE to all


def fonts_missing():
    """The families of the maps this computer has no font of."""
    if osys.WINDOWS:
        names = ' '.join(_win_fonts())
        return [f for f in FAMILIES if f not in names]
    if shutil.which('fc-list'):
        said = subprocess.run(['fc-list', ':', 'family'], capture_output=True, text=True).stdout
        have = {n.strip() for line in said.splitlines() for n in line.split(',')}
        return [f for f in FAMILIES if f not in have]
    return sorted({fam for name, (fam, *_) in FONTS.items() if not os.path.exists(os.path.join(fonts_dir(), name))})


def install_fonts(force=False):
    """Put the fonts of the maps (each checked) into the user's own fonts, in place of a file of the same name and another
    content. They are the addon's in this checkout; one that is not there, or is another, is downloaded into the download
    cache (`force`: again). Returns their folder."""
    import urllib.parse
    folder = fonts_dir()
    os.makedirs(folder, exist_ok=True)
    files = []
    for name, (_, _, path, digest) in FONTS.items():
        url = f'https://raw.githubusercontent.com/google/fonts/{FONTS_COMMIT}/{urllib.parse.quote(path)}'
        got = os.path.join(FONTS_HERE, name)
        if not os.path.isfile(got) or sha256(got) != digest:
            got = get(url, digest, os.path.join(CACHE, 'fonts', f'{digest[:12]}-{name}'), force)
        there = os.path.join(folder, name)
        if not os.path.isfile(there) or sha256(there) != digest:   # the same file stays, even with force: a program
            try:                                                      # that has it open keeps it on Windows
                _put(got, there)
            except PermissionError as e:
                raise Failed(f'{there} cannot be replaced ({e.strerror}), most likely because another program has it '
                             'open. The one there stays: run it again') from None
        files.append((name, there))
    if osys.WINDOWS:
        _register(files)
    elif not osys.MACOS and shutil.which('fc-cache'):
        subprocess.run(['fc-cache', '-f', folder], check=False, capture_output=True)
    return folder


# ---- mg install ---------------------------------------------------------------------------------------------------

PARTS = ('fonts', 'rsvg', 'recast')


def main(argv=None):
    import argparse
    p = argparse.ArgumentParser(prog='mg install', description='Download, check and install what mapgen needs and '
                                'needs no administrator for: the fonts of the maps for this user, rsvg-convert and the '
                                'compiler for Recast into build/third_party/. Without a name, all three.')
    p.add_argument('parts', nargs='*', metavar='part', help=f'one or more of {", ".join(PARTS)}')
    p.add_argument('--force', action='store_true', help='download, unpack, install and build again what is there already')
    a = p.parse_args(argv)
    if set(a.parts) - set(PARTS):
        p.error(f'a part is one of {", ".join(PARTS)}')
    bad = 0
    for part in a.parts or PARTS:
        try:
            if part == 'fonts':
                print(f'fonts: {", ".join(FAMILIES)} in {install_fonts(force=a.force)}')
            elif part == 'rsvg':
                print(f'rsvg-convert: {install_rsvg(force=a.force)}')
            else:
                from . import bake
                print(f'Recast: {bake.build_recast(force=a.force, fetch=a.force)}')
        except (Failed, OSError, subprocess.CalledProcessError) as e:
            print(f'{part}: {e}', file=sys.stderr)
            bad = 1
    return bad


if __name__ == '__main__':
    if sys.argv[1:] == ['lock']:
        print('\n'.join(lock()))
    else:
        sys.exit(main())
