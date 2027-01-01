"""packs.json: what the zips in a folder are. Whoever builds some writes it (`package.py`, `mg pack`), and `release.py` reads it.

    {"format": 1, "packs": [{"name": "remapster-maps-svg-2.zip", "kind": "svg", "size": 1, "sha256": "…", "maps": 791, "commit": "<40 digits>"}]}

A pack of a few maps, to try it, has `"trial": true`. Needs nothing but Python, as the publish script runs without uv."""
import hashlib
import json
import os

NAME = 'packs.json'
KINDS = ['windower', 'ashita', 'dat', 'png', 'svg']


def sha256(path):
    with open(path, 'rb') as fh:
        return hashlib.file_digest(fh, 'sha256').hexdigest()


def read(folder):
    """The entries of a folder, [] without the file."""
    try:
        with open(os.path.join(folder, NAME), encoding='utf-8') as fh:
            return json.load(fh)['packs']
    except FileNotFoundError:
        return []


def write(folder, packs):
    packs = sorted(packs, key=lambda p: (KINDS.index(p['kind']), p['name']))
    with open(os.path.join(folder, NAME), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(json.dumps({'format': 1, 'packs': packs}, indent=1) + '\n')


def add(folder, commit, kind, maps, names, **more):
    """Enters the zips `names` in `folder` as all there is of `kind`. The entries of other kinds stay."""
    new = [{'name': n, 'kind': kind, 'size': os.path.getsize(os.path.join(folder, n)), 'sha256': sha256(os.path.join(folder, n)),
            'maps': maps, 'commit': commit, **more} for n in names]
    write(folder, [p for p in read(folder) if p['kind'] != kind] + new)
