"""What `mg install` puts on a computer, each piece pinned and checked by SHA-256, none of it committed (THIRD_PARTY.md).
Our own code.

- `zig c++`, from the PyPI package ziglang, run through uv: the compiler `build-recast` uses where $CXX is not set, so
  no compiler has to be installed.
- rsvg-convert: librsvg from conda-forge with the libraries it needs, unpacked into build/third_party/librsvg/.
  librsvg.lock.json names the packages for each system; `./mgpy -m tools.mapgen.downloads lock` solves them again. mg
  puts it first on PATH when it is there (`use`), for itself and the sessions it starts; without it the system's
  rsvg-convert draws, as before. On Windows rsvg-convert must lay out text with fontconfig (PANGOCAIRO_BACKEND=fc), as
  on Linux; with Windows' own fonts backend every label moves.
- The fonts of the maps, Crimson Pro and Uncial Antiqua from Google Fonts, installed for the current user, with no
  administrator rights.

Bev tried the Windows parts on a Windows 11 VM on 2026-12-22: bake.exe from zig gives the same bytes as on Linux, the
downloaded rsvg-convert the same pictures, and the fonts install without an administrator (docs/mapgen/INSTALL.md).
"""
import fnmatch
import hashlib
import io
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
ZIG = 'ziglang==0.17.1'
ZSTD = 'zstandard==0.26.0'                              # unpacks conda packages where Python has no compression.zstd
RATTLER = 'py-rattler==0.30.2'                          # solves librsvg's packages for `lock`

RSVG = '2.62.4'
LOCK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'librsvg.lock.json')
RSVG_DIR = os.path.join(CODE, THIRD_PARTY, 'librsvg')
CACHE = os.path.join(CODE, THIRD_PARTY, 'downloads')
MARK = 'remapster-lock.sha256'                          # in RSVG_DIR: the packages it was unpacked from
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
FAMILIES = sorted({f[0] for f in FONTS.values()})
WIN_FONTS_KEY = r'Software\Microsoft\Windows NT\CurrentVersion\Fonts'


class Failed(RuntimeError):
    """A download or an install that did not work; the message says what to do."""


# ---- uv, and what it runs -----------------------------------------------------------------------------------------

def uv():
    """uv's path: uv names itself in $UV for what it runs."""
    exe = os.environ.get('UV') or shutil.which('uv')
    if not exe:
        raise Failed('no uv on PATH: docs/mapgen/INSTALL.md, step 1')
    return exe


def pinned(spec, *args):
    """A command that runs Python with one pinned PyPI package, through uv, outside any project."""
    return [uv(), 'run', '--quiet', '--no-project', '--with', spec, 'python', '-I', *args]


def zig_cxx():
    return pinned(ZIG, '-m', 'ziglang', 'c++')


# ---- downloads ----------------------------------------------------------------------------------------------------

def sha256(path):
    with open(path, 'rb') as fh:
        return hashlib.file_digest(fh, 'sha256').hexdigest()


def get(url, digest, path):
    """The file `path`, downloaded once from `url`. One with another SHA-256 is removed, so the next try downloads it
    again."""
    if not os.path.exists(path):
        import urllib.request                   # here: `extract view`, which loads bake, starts without it
        os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
        part = path + '.part'
        urllib.request.urlretrieve(url, part)
        os.replace(part, path)
    got = sha256(path)
    if got != digest:
        os.remove(path)
        raise Failed(f'{os.path.basename(path)} from {url} has SHA-256 {got}, not {digest}: removed, try again')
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
    """Decompress each (zst file, out file): with Python's compression.zstd (3.14), else with a pinned zstandard."""
    try:
        from compression import zstd
    except ImportError:
        code = ('import json, sys, zstandard\n'
                'for a, b in json.load(sys.stdin):\n'
                '    with open(a, "rb") as i, open(b, "wb") as o:\n'
                '        zstandard.ZstdDecompressor().copy_stream(i, o)\n')
        subprocess.run(pinned(ZSTD, '-c', code), input=json.dumps(pairs), text=True, check=True)
        return
    for a, b in pairs:
        with open(a, 'rb') as i, open(b, 'wb') as o:
            o.write(zstd.decompress(i.read()))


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
    Returns the path of its rsvg-convert. Nothing is done when the same packages are there already."""
    plat = conda_platform()
    if not plat:
        raise Failed(f'librsvg.lock.json has no librsvg for {sys.platform} on {platform.machine()}: install rsvg-convert '
                     'as docs/mapgen/INSTALL.md says')
    packages = _lock()['platforms'][plat]
    if rsvg_current() and rsvg_convert() and not force:
        return rsvg_convert()
    files = [get(p['url'], p['sha256'], os.path.join(CACHE, p['url'].rsplit('/', 1)[1])) for p in packages]
    new = RSVG_DIR + '.new'
    shutil.rmtree(new, ignore_errors=True)
    with tempfile.TemporaryDirectory(dir=CACHE) as work:
        for f in files:
            unpack(f, new, RSVG_DIR, work)
    with open(os.path.join(new, MARK), 'w', encoding='ascii') as fh:
        fh.write(_stamp(packages) + '\n')
    shutil.rmtree(RSVG_DIR, ignore_errors=True)
    os.replace(new, RSVG_DIR)
    return rsvg_convert()


SOLVE = '''
import asyncio, json, sys
from rattler import BuildString, GenericVirtualPackage, PackageName, Version, solve

async def main(spec, plats):
    out = {}
    for plat, virtual in plats.items():
        vps = [GenericVirtualPackage(PackageName(n), Version(v), BuildString('0')) for n, v in virtual]
        recs = await solve(sources=['conda-forge'], specs=[spec], platforms=[plat, 'noarch'], virtual_packages=vps)
        out[plat] = sorted(({'name': r.name.normalized, 'version': str(r.version), 'build': str(r.build), 'url': r.url,
                             'sha256': r.sha256.hex(), 'size': r.size} for r in recs), key=lambda x: x['name'])
    print(json.dumps(out))

asyncio.run(main(sys.argv[1], json.loads(sys.argv[2])))
'''


def lock():
    """Solve librsvg's packages for each platform again, from conda-forge, and write librsvg.lock.json."""
    said = subprocess.run(pinned(RATTLER, '-c', SOLVE, f'librsvg =={RSVG}', json.dumps(PLATFORMS)),
                          capture_output=True, text=True, check=True).stdout
    solved = json.loads(said)
    doc = {'librsvg': RSVG, 'channel': 'conda-forge', 'solver': RATTLER, 'skip': list(SKIP),
           'platforms': {p: [x for x in got if not any(fnmatch.fnmatch(x['name'], s) for s in SKIP)]
                         for p, got in solved.items()}}
    with open(LOCK, 'w', encoding='utf-8', newline='\n') as fh:
        json.dump(doc, fh, indent=1)
        fh.write('\n')
    return LOCK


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


def install_fonts():
    """Download the fonts of the maps (each checked) into the user's own fonts. Returns their folder."""
    import urllib.parse
    folder = fonts_dir()
    files = []
    for name, (_, _, path, digest) in FONTS.items():
        url = f'https://raw.githubusercontent.com/google/fonts/{FONTS_COMMIT}/{urllib.parse.quote(path)}'
        files.append((name, get(url, digest, os.path.join(folder, name))))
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
    p.add_argument('--force', action='store_true', help='download and build again what is there already')
    a = p.parse_args(argv)
    if set(a.parts) - set(PARTS):
        p.error(f'a part is one of {", ".join(PARTS)}')
    bad = 0
    for part in a.parts or PARTS:
        try:
            if part == 'fonts':
                print(f'fonts: {", ".join(FAMILIES)} in {install_fonts()}')
            elif part == 'rsvg':
                print(f'rsvg-convert: {install_rsvg(force=a.force)}')
            else:
                from . import bake
                print(f'Recast: {bake.build_recast(force=a.force)}')
        except (Failed, OSError, subprocess.CalledProcessError) as e:
            print(f'{part}: {e}', file=sys.stderr)
            bad = 1
    return bad


if __name__ == '__main__':
    if sys.argv[1:] == ['lock']:
        print(lock())
    else:
        sys.exit(main())
