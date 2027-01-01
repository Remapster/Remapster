"""Puts what players download into a draft on the releases page, and looks over it first. It never publishes: for that it prints a command.

    python3 -m tools.addon.release check FOLDER...     is everything in these folders right, and may it get this number?
    python3 -m tools.addon.release draft FOLDER...     the same, and then the draft: a new one, or what is in the folders goes into the one that is there
    … --test                                           a draft with the name TEST, which may have packs of a few maps

The folders are those of package.sh and `mg pack`. It needs git, and gh with the right to write. How a release goes: docs/release.md."""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import zipfile

from . import packsjson

REPO = 'Remapster/Remapster'
ROOT = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
NOTES = os.path.join(ROOT, 'docs/release-notes.md')
TO_WRITE = '(write it here)'
SUMS = 'SHA256SUMS'
LARGEST = 2 << 30                       # of a file on GitHub, which has to be smaller
TEXTS = ('README.txt', 'remapster-install.txt')
SUMS_OF_MAPS = 'addons/remapster/maps/SHA256SUMS'


class Stop(Exception):
    """Nothing may go out like this."""


def run(*command):
    r = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, encoding='utf-8')
    if r.returncode:
        raise Stop(f'{" ".join(command[:3])}: {r.stderr.strip() or r.stdout.strip()}')
    return r.stdout


# ---- what is in the folders ---------------------------------------------------------------------------------------------

def gather(folders):
    """{name: its entry, with its `path`} of all zips in the folders. Each is the one that was built."""
    found = {}
    for folder in folders:
        packs = packsjson.read(folder)
        if not packs:
            raise Stop(f'{folder} has no {packsjson.NAME}')
        if extra := {n for n in os.listdir(folder) if n.endswith('.zip')} - {p['name'] for p in packs}:
            raise Stop(f'{folder}: {", ".join(sorted(extra))} is not in {packsjson.NAME}')
        for p in packs:
            path = os.path.join(folder, p['name'])
            if not os.path.exists(path):
                raise Stop(f'{path} is missing')
            if os.path.getsize(path) != p['size'] or packsjson.sha256(path) != p['sha256']:
                raise Stop(f'{path} is not the file that {packsjson.NAME} has the checksum of')
            if p['size'] >= LARGEST:
                raise Stop(f'{path} is too large: GitHub takes files below 2 GiB')
            if p['name'] in found:
                raise Stop(f'{p["name"]} is there twice')
            found[p['name']] = {**p, 'path': path}
    return found


def version_of(commit):
    """What a release of this commit is called: 0.7.0.1."""
    cargo = run('git', 'show', f'{commit}:addons/remapster/Cargo.toml')
    return re.search(r'(?m)^version = "([\d.]+)"', cargo)[1] + '.' + run('git', 'show', f'{commit}:zones/version.txt').strip()


def check_commit(packs):
    """(the commit, the version). Stops unless all are of one commit, by their lists, their names and the texts in them."""
    if len(commits := {p['commit'] for p in packs.values()}) != 1:
        raise Stop('not all are of the same commit:\n' + '\n'.join(f'{p["commit"]} {n}' for n, p in sorted(packs.items())))
    commit = commits.pop()
    version = version_of(commit)
    for name, p in packs.items():
        addon = p['kind'] in ('windower', 'ashita')
        begins = f'remapster-{version}-{commit[:9]}-{p["kind"]}' if addon else f'remapster-maps-{p["kind"]}-{version.split(".")[-1]}'
        if not re.match(re.escape(begins) + r'(-|\.zip$)', name):
            raise Stop(f'{name} should begin with {begins}, by its commit')
        with zipfile.ZipFile(p['path']) as z:
            texts = [z.read(n).decode() for n in z.namelist() if n.split('/')[-1] in TEXTS]
        if not any(commit[:9] in t for t in texts):
            raise Stop(f'{name} does not say in its {" or ".join(TEXTS)} that it is of commit {commit[:9]}')
    return commit, version


# ---- what is out already ------------------------------------------------------------------------------------------------

def releases():
    pages = json.loads(run('gh', 'api', '--paginate', '--slurp', f'repos/{REPO}/releases?per_page=100'))
    return [r for page in pages for r in page]


def maps_of(path):
    with zipfile.ZipFile(path) as z:
        return z.read(SUMS_OF_MAPS)


def check_numbers(version, packs, there):
    """Stops when a number that players have would mean something else from now on."""
    tags = [t['name'] for page in json.loads(run('gh', 'api', '--paginate', '--slurp', f'repos/{REPO}/tags?per_page=100')) for t in page]
    if f'v{version}' in tags or any(r['tag_name'] == f'v{version}' and not r['draft'] for r in there):
        raise Stop(f'{version} is released already. Raise a number, see "The version" in addons/remapster/README.md')
    # One that was taken off the page again is a draft, but has its tag still: players may have it.
    out = [r for r in there if (not r['draft'] or r['tag_name'] in tags) and re.fullmatch(r'v[\d.]+', r['tag_name'])]
    for r in out:
        for a in r['assets']:
            if a['name'] in packs and a['digest'] != f'sha256:{packs[a["name"]]["sha256"]}':
                raise Stop(f'{r["tag_name"]} has another {a["name"]}. Raise zones/version.txt')
    number, ours = version.split('.')[-1], next((p for p in packs.values() if p['kind'] == 'windower'), None)
    same = next(((r, a) for r in out if r['tag_name'].split('.')[-1] == number for a in r['assets'] if a['name'].endswith('-windower.zip')), None)
    if ours and same:
        release, asset = same
        with tempfile.TemporaryDirectory() as folder:
            run('gh', 'release', 'download', release['tag_name'], '-R', REPO, '-p', asset['name'], '-D', folder)
            if maps_of(os.path.join(folder, asset['name'])) != maps_of(ours['path']):
                raise Stop(f'the maps are others than in {release["tag_name"]}, and both are number {number}. Raise zones/version.txt')


def check(folders, test):
    """(the packs, the commit, the version, all releases and drafts)"""
    packs = gather(folders)
    commit, version = check_commit(packs)
    if (trial := [n for n, p in packs.items() if p.get('trial')]) and not test:
        raise Stop(f'only a part of the maps, so only for --test: {", ".join(trial)}')
    there, free = releases(), 'no number that is released already'
    try:
        check_numbers(version, packs, there)
    except Stop as e:
        if not test:
            raise
        free = f'but without --test it would stop: {e}'
    for name, p in sorted(packs.items()):
        print(f'{p["sha256"]}  {name}  {p["size"] / 1e6:.1f} MB, {p["maps"]} maps')
    print(f'Good: version {version}, commit {commit}, {free}.')
    if missing := [k for k in packsjson.KINDS if k not in {p['kind'] for p in packs.values()}]:
        print(f'Not in these folders: {", ".join(missing)}')
    return packs, commit, version, there


# ---- the draft ----------------------------------------------------------------------------------------------------------

def notes(packs):
    """The text of the release. A line that ends with <!-- png --> is for when that pack is there."""
    with open(NOTES, encoding='utf-8') as fh:
        text = re.sub(r'(?s)^<!--.*?-->\n+', '', fh.read())
    kinds = {p['kind']: p for p in packs}
    lines = [line for line in text.splitlines() if not (m := re.search(r'<!-- (\w+) -->$', line)) or m[1] in kinds]
    text = re.sub(r'(?m) *<!-- \w+ -->$', '', '\n'.join(lines)) + '\n'
    if addon := kinds.get('windower'):
        text = text.replace('MAPS', f'{addon["maps"]} maps in {addon["zones"]} zones')
    return re.sub(r'\n{3,}', '\n\n', text)


def draft(folders, test):
    packs, commit, version, there = check(folders, test)
    if not test and TO_WRITE in notes(packs.values()):
        raise Stop(f'docs/release-notes.md does not say yet what is new: it has {TO_WRITE!r}')
    tag, title = f'v{version}', f'Remapster {version} beta'
    if test:
        tag, title = f'test-{tag}', f'TEST {title}'
    drafts = [r for r in there if r['draft'] and r['tag_name'] == tag]
    if len(drafts) > 1:
        raise Stop(f'there are {len(drafts)} drafts {tag}. Delete all but one at https://github.com/{REPO}/releases')
    with tempfile.TemporaryDirectory() as folder:
        before = []
        has = {a['name'] for r in drafts for a in r['assets']}
        if packsjson.NAME in has:
            run('gh', 'release', 'download', tag, '-R', REPO, '-p', packsjson.NAME, '-D', folder)
            before = packsjson.read(folder)
            if other := {p['commit'] for p in before} - {commit}:
                raise Stop(f'the draft {tag} is of commit {other.pop()}, and this is {commit}. To begin anew: gh release delete {tag} -R {REPO}')
        elif strange := {n for n in has if n.endswith('.zip')} - set(packs):      # ours alone are of an upload that broke off
            raise Stop(f'the draft {tag} has no {packsjson.NAME}, so this script did not make it, but it has {", ".join(sorted(strange))}')
        kinds = {p['kind'] for p in packs.values()}
        new = [{k: v for k, v in p.items() if k != 'path'} for p in packs.values()]
        kept = [p for p in before if p['kind'] not in kinds]
        gone = {p['name'] for p in before} - {p['name'] for p in new + kept}
        every = new + kept
        packsjson.write(folder, every)
        with open(os.path.join(folder, SUMS), 'w', encoding='utf-8', newline='\n') as fh:
            fh.writelines(f'{p["sha256"]}  {p["name"]}\n' for p in sorted(every, key=lambda p: p['name']))
        said = os.path.join(folder, 'notes.md')
        with open(said, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(notes(every))
        about = ['-R', REPO, '--title', title, '--notes-file', said, '--draft', '--prerelease']
        run('gh', 'release', 'edit' if drafts else 'create', tag, *about)
        try:
            run('gh', 'release', 'edit', tag, '-R', REPO, '--target', commit)
        except Stop as e:       # the token of a workflow may not name a commit that has other workflows than the branches have now
            if 'HTTP 403' not in str(e):
                raise
            print('The draft does not know its commit. The command for publishing says it.')
        for name in gone:
            run('gh', 'release', 'delete-asset', tag, name, '-R', REPO, '--yes')
        # The lists come last, so that a draft whose upload broke off does not say that it is whole.
        run('gh', 'release', 'upload', tag, *(p['path'] for p in packs.values()), '-R', REPO, '--clobber')
        run('gh', 'release', 'upload', tag, *(os.path.join(folder, n) for n in (packsjson.NAME, SUMS)), '-R', REPO, '--clobber')
    now = next(r for r in releases() if r['draft'] and r['tag_name'] == tag)
    got = {a['name']: a['digest'] for a in now['assets'] if a['name'] not in (packsjson.NAME, SUMS)}
    if got != {p['name']: f'sha256:{p["sha256"]}' for p in every}:
        raise Stop(f'what is in the draft is not what should be there. Look at it: {now["html_url"]}')
    print(f'\nThe draft has {len(got)} zips, and GitHub has the right checksums: {now["html_url"]}')
    if missing := [k for k in packsjson.KINDS if k not in {p['kind'] for p in every}]:
        print(f'Still without: {", ".join(missing)}')
    print(f'To delete it:   gh release delete {tag} -R {REPO} --yes')
    if not test:
        print(f'To publish it:  gh release edit {tag} -R {REPO} --target {commit} --draft=false')


def main(argv=None):
    p = argparse.ArgumentParser(prog='python3 -m tools.addon.release', description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('what', choices=['check', 'draft'])
    p.add_argument('folders', nargs='+', metavar='FOLDER')
    p.add_argument('--test', action='store_true')
    a = p.parse_args(argv)
    {'check': check, 'draft': draft}[a.what](a.folders, a.test)


if __name__ == '__main__':
    try:
        main()
    except Stop as e:
        sys.exit(f'Stopped: {e}')
