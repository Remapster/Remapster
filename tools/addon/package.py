"""Builds what players install: a zip for each launcher, from one commit. Run it by addons/remapster/tools/package.sh, which says what
it needs."""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import zipfile

from . import leaks, licences, pack, packsjson
from .rules import Atlas, Stop

REPO, SOURCE = leaks.REPO, leaks.SOURCE
WORKSPACE = os.path.join(REPO, SOURCE)


def git(*words):
    return subprocess.run(['git', *words], cwd=REPO, capture_output=True, check=True).stdout


def of_commit(commit, folder):
    """{path below `folder`: contents}, from git and not from the disk."""
    paths = [p for p in git('ls-tree', '-r', '-z', '--name-only', commit, f'{SOURCE}/{folder}/').decode().split('\0') if p]
    return {p[len(SOURCE) + 1:]: git('cat-file', 'blob', f'{commit}:{p}') for p in paths}


def build_dll(version):
    env = {**os.environ, 'REMAPSTER_VERSION': version}
    subprocess.run(['tools/build.sh'], cwd=WORKSPACE, env=env, check=True)
    with open(os.path.join(WORKSPACE, 'build/remapster.dll'), 'rb') as fh:
        return fh.read()


def build_maps():
    """(the map pack, how many maps and zones it has). All finished maps have to be in it."""
    atlas = Atlas(REPO)
    pack.check_frame(atlas)
    files, count = pack.compose_and_build(atlas)
    with tempfile.TemporaryDirectory() as out:
        pack.write(files, out)
        packed = {}
        for name in os.listdir(out):
            with open(os.path.join(out, name), 'rb') as fh:
                packed[name] = fh.read()
    return packed, count, len(json.loads(files['index.json'])['zones'])


# {name in the packages: ours in the repository}. The first is the Apache License, word for word.
OURS = {'LICENSE.txt': 'LICENSE', 'NOTICE.txt': 'NOTICE', 'ART-LICENCE.txt': 'ART-LICENCE.md'}


def lines_of_windows(text):
    return text.replace('\r\n', '\n').replace('\n', '\r\n').encode()


def contents(launcher, version, dll, maps, data, legal, install, lua):
    """{path in the zip: contents}. It is unpacked over the folder of the launcher."""
    folder = leaks.WINDOWER if launcher == 'windower' else leaks.ASHITA
    files = {f'{folder}/{path}': b for path, b in data.items()}
    files |= {f'{folder}/maps/{name}': b for name, b in maps.items()}
    files |= {f'{folder}/licences/{name}': b for name, b in legal.items()}
    text = install[f'install/{launcher}.txt'].decode()
    if text.count('VERSION') != 1:
        raise Stop(f'install/{launcher}.txt has to say VERSION once')
    files['remapster-install.txt'] = lines_of_windows(text.replace('VERSION', version.replace('+', ', ')))
    if launcher == 'windower':
        files[f'{folder}/remapster.dll'] = dll
        # Lua and the DLL have to be of the same package: after an update without a restart they are not, and then it says so.
        marked, n = re.subn(r"(?m)^_addon\.version = '[\d.]+'.*$", f"_addon.version = '{leaks.of_code(version)}'", lua.decode())
        if n != 1:
            raise Stop('remapster.lua has no line with its version')
        files[f'{folder}/remapster.lua'] = marked.encode()
    else:
        files['plugins/remapster.dll'] = dll
    return files


def write_zip(path, files, when):
    """Says nothing but names, the time of the commit and the contents, and is the same each time."""
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name in sorted(files):
            info = zipfile.ZipInfo(name, when)
            info.create_system, info.external_attr, info.compress_type = 0, leaks.ATTRIBUTES, zipfile.ZIP_DEFLATED
            z.writestr(info, files[name], compresslevel=9)


def clean_commit():
    if changed := git('status', '--porcelain').decode():
        raise Stop(f'only a clean checkout of a commit can be packed. Not committed:\n{changed}')
    return git('rev-parse', 'HEAD').decode().strip()


def main(argv=None):
    p = argparse.ArgumentParser(prog='tools/package.sh', description='Builds the zips for Windower and Ashita from the commit that is checked out.')
    p.add_argument('--out', default=os.path.join(REPO, 'build/packages'), help='the folder for them (default: build/packages)')
    p.add_argument('--dll', help='remapster.dll, already built from this commit. Without it, it is built here')
    a = p.parse_args(argv)
    out = os.path.realpath(a.out)
    commit = clean_commit()
    with open(os.path.join(WORKSPACE, 'Cargo.toml'), encoding='utf-8') as fh:
        number = re.search(r'(?m)^version = "([\d.]+)"', fh.read())[1]
    # The number of the maps is the fourth: major, feature, fix, maps.
    number += f'.{pack.maps_version(REPO)}'
    version = f'{number}+{commit[:9]}'
    when = time.gmtime(int(git('show', '-s', '--format=%ct', commit)))[:6]

    # Our themes with their guide, for people to read. The folder themes beside the DLL is the player's, so these are in data. The zip
    # is in the DLL.
    data = of_commit(commit, 'data') | {f'data/{path}': b for path, b in of_commit(commit, 'themes').items() if leaks.ships(path)}
    fonts = [(os.path.basename(p).removesuffix('-OFL.txt'), b.decode()) for p, b in data.items() if p.endswith('-OFL.txt')]
    legal = {name: lines_of_windows(git('cat-file', 'blob', f'{commit}:{path}').decode()) for name, path in OURS.items()}
    legal |= {'LICENCES.txt': lines_of_windows(licences.collect(WORKSPACE, fonts)), 'rust-standard-library.html': licences.of_rust(WORKSPACE)}
    if a.dll:
        with open(a.dll, 'rb') as fh:       # leaks.check looks for the version and the commit in it
            dll = fh.read()
    else:
        dll = build_dll(leaks.of_code(version))
    maps, count, zones = build_maps()
    lua = of_commit(commit, 'windower')['windower/remapster.lua']

    if clean_commit() != commit:
        raise Stop('the checkout changed while it was built')

    names, folders = leaks.about_this_computer()
    known, find, sheets = leaks.committed(commit), leaks.finder(leaks.private(names, commit), folders), leaks.papers(commit)
    os.makedirs(out, exist_ok=True)
    print(f'Remapster {number}, commit {commit[:9]}, {count} maps')
    # Both are good, or there is none: they get their names, and with that somebody who could pass them on, at the end.
    with tempfile.TemporaryDirectory(dir=out) as folder:
        said = []
        for launcher in ('windower', 'ashita'):
            files = contents(launcher, version, dll, maps, data, legal, of_commit(commit, 'install'), lua)
            name = f'remapster-{version.replace("+", "-")}-{launcher}.zip'
            new = os.path.join(folder, name)
            write_zip(new, files, when)
            leaks.check(new, version, known, find, sheets)
            size, whole = os.path.getsize(new), sum(map(len, files.values()))
            said.append(f'{os.path.join(out, name)}: {size / 1e6:.1f} MB, {whole / 1e6:.1f} MB unpacked, {len(files)} files, '
                        'nothing in them that must not leave')
        for name in os.listdir(folder):
            os.replace(os.path.join(folder, name), os.path.join(out, name))
            packsjson.add(out, commit, name.split('-')[-1].removesuffix('.zip'), count, [name], zones=zones)
    print('\n'.join(said))


if __name__ == '__main__':
    try:
        main()
    except Stop as e:
        sys.exit(f'No package: {e}')
