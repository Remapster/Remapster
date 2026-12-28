"""Collects the licences of everything that is built into remapster2.dll: the Rust crates, from their own files, and Rust's standard
library. Stops at a crate without a licence that fits an open source release, or without the text of it."""
import json
import os
import re
import subprocess

from .rules import Stop

TARGET = 'i686-pc-windows-msvc'
# Of several that a crate offers, the first here counts. None of them asks for more than its text.
FITS = ['MIT', 'Zlib', 'BSD-2-Clause', 'BSD-3-Clause', 'ISC', '0BSD', 'Unicode-3.0', 'Apache-2.0', 'Unlicense']
# How the file with a text is named where there are several.
NAMED = {'MIT': 'mit', 'Zlib': 'zlib', '0BSD': '0bsd', 'Unicode-3.0': 'unicode', 'Apache-2.0': 'apache', 'Unlicense': 'unlicense'}
FILE = re.compile(r'(un)?licen[cs]e|copying|copyright|notice', re.I)


def choose(expression):
    """The licences to go by, for an SPDX expression: of an OR the best one, of an AND all. None where nothing fits."""
    def any_of(words):
        found = [all_of(words)]
        while words and words[0] == 'OR':
            words.pop(0)
            found.append(all_of(words))
        found = [f for f in found if f]
        return min(found, key=lambda f: max(FITS.index(x) for x in f)) if found else None

    def all_of(words):
        found = [one(words)]
        while words and words[0] == 'AND':
            words.pop(0)
            found.append(one(words))
        return sorted({x for f in found for x in f}) if all(found) else None

    def one(words):
        if not words:
            raise Stop(f'no licence that can be read: {expression!r}')
        word = words.pop(0)
        if word == '(':
            found = any_of(words)
            if not words or words.pop(0) != ')':
                raise Stop(f'no licence that can be read: {expression!r}')
            return found
        if words and words[0] == 'WITH':
            del words[:2]
        return [word] if word in FITS else None

    # Old crates write "MIT/Apache-2.0".
    words = re.findall(r'[()]|[^\s()]+', (expression or '').replace('/', ' OR '))
    found = any_of(words)
    if words:
        raise Stop(f'no licence that can be read: {expression!r}')
    return found


def texts(folder, name, expression, licences):
    """The licence texts to pass on with a crate, from its folder: all but those of licences that it offers and we do not take."""
    files = sorted(f for f in os.listdir(folder) if FILE.match(f) and os.path.isfile(os.path.join(folder, f)))
    def is_of(f, licence):
        return licence in NAMED and re.search(rf'(?<![a-z]){NAMED[licence]}(?![a-z])', f.lower())
    offered = set(re.split(r'[\s()/]+', expression))
    ours = [f for f in files if not any(is_of(f, x) for x in offered - set(licences))]
    # A file with a plain name can be the text of one of them. One that says only where the others are does not count.
    plain = [f for f in ours if re.fullmatch(r'licen[cs]e(\.\w+)?', f, re.I)]
    if len([x for x in licences if not any(is_of(f, x) for f in ours)]) > min(len(plain), 1):
        raise Stop(f'{name}: no text for each of {" and ".join(licences)} in {folder}')
    found = []
    for f in ours:
        with open(os.path.join(folder, f), encoding='utf-8') as fh:
            found.append('\n'.join(line.rstrip() for line in fh.read().strip().splitlines()))
    return found


def crates(workspace):
    """[(name, version, licence, folder)] of what `cargo` builds into the DLL."""
    def cargo(*words):
        r = subprocess.run(['cargo', *words, '--locked'], cwd=workspace, capture_output=True, text=True, encoding='utf-8')
        if r.returncode:
            raise Stop(f'cargo {words[0]}: {r.stderr.strip()}')
        return r.stdout
    tree = cargo('tree', '-p', 'rm-game', '--target', TARGET, '-e', 'normal', '--prefix', 'none', '-f', '{p}')
    built = {tuple(line.split()[:2]) for line in tree.splitlines() if line.strip()}
    about = json.loads(cargo('metadata', '--format-version', '1', '--filter-platform', TARGET))
    packages = {(p['name'], f'v{p["version"]}'): p for p in about['packages']}
    if missing := built - packages.keys():
        raise Stop(f'cargo tree has crates that cargo metadata has not: {sorted(missing)}')
    ours = set(about['workspace_members'])
    return [(p['name'], p['version'], p['license'], os.path.dirname(p['manifest_path']))
            for key, p in sorted(packages.items()) if key in built and p['id'] not in ours]


def collect(workspace, fonts):
    """The text of LICENCES.txt. `fonts`: [(name of the file, its licence)]."""
    same = {}   # each text once, with those that it is for
    for name, version, expression, folder in crates(workspace):
        licences = choose(expression)
        if not licences:
            raise Stop(f'{name} {version}: {expression!r} has nothing that fits')
        for text in texts(folder, name, expression, licences):
            same.setdefault(text, []).append(f'{name} {version} ({" and ".join(licences)})')
    for name, text in fonts:
        same.setdefault(text.strip(), []).append(f'the font {name}')
    line = '=' * 100
    parts = [
        'Remapster is made by Akaden and Spalose. Its code is under the Apache License 2.0 (LICENSE.txt, NOTICE.txt). Its maps, markers, '
        'paper, themes and map data are not: ART-LICENCE.txt says what you may do with them. The pictures of ships in the theme paper '
        'are under the licence of the code. Some positions of markers come from a community mapping effort, and we do not claim them (NOTICE.txt).\n\n'
        'The map is drawn with the work of many others. These are their licences. Those of Rust\'s own library are in '
        'rust-standard-library.html.\nThe DLL also has parts of Microsoft\'s C library in it, as every program made with Visual C++. Those '
        'parts belong to Microsoft and come under its terms for Visual C++, not under a licence in this file.',
        *(f'{line}\n{chr(10).join(sorted(set(who)))}\n{line}\n\n{text}' for text, who in sorted(same.items(), key=lambda t: sorted(t[1]))),
    ]
    return '\n\n'.join(parts) + '\n'


def of_rust(workspace):
    """The licences of the standard library, as the toolchain has them."""
    root = subprocess.run(['rustc', '--print', 'sysroot'], cwd=workspace, capture_output=True, text=True, check=True).stdout.strip()
    with open(os.path.join(root, 'share/doc/rust/COPYRIGHT-library.html'), 'rb') as fh:
        return fh.read()
