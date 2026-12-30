"""What a stage made, and from what (SPEC 26, 27): the git blobs of a stage's inputs in the map's zones/ folder, and of
the files it made, recorded in <work root>/cache/<zone>/<id>/made/<stage>.json when the stage runs.

`mapgen next` and `ximap`'s out-of-date flag compare these blobs with the files as they are, not
file or commit times: committing a file changes no blob, so a commit alone never makes something out of date. When
there is no record (a stage run before records were kept, another checkout), or the record is of other files than
those there now, `holds` says so (None) and the caller falls back to times."""
import functools
import json
import os
import re
import subprocess
import tempfile
from collections import namedtuple

from .bundle import atomic_write, json_text
from .rendered import COMPOSED

DIR = 'made'
# Each stage's inputs, as patterns in the map's zones/ folder.
INPUTS = {'compose': list(COMPOSED),           # rendered.py has the list
          'check': ['map.svg'],
          'refs': ['frame.json'],
          'extract': ['trim.json']}             # and the exclude remarks (`_inputs`)
EXCLUDES = 'exclude notes'
DATA = ['frame.json', 'walkable.geojson', 'edges.geojson', 'features.geojson']     # what the data stages make in zones/
# Not stops.geojson and reachable.geojson, nor the code that makes them: a map from before them is not out of date for having none.
# The code of the data stages (`data`) that decides what is in those files.
CODE = ['frame.py', 'params.py', 'zonefile.py', 'geopatch.py', 'zonecut.py', 'collision.py', 'bake.py', 'recast/bake.cpp',
        'raster.py', 'reach.py', 'features.py', 'notfloor.py', 'walkable.py']
# A commit whose message has this line changes no output of the code it touches (files that moved, say, SPEC 35): what was
# made before it is not out of date for it. Only for a change whose output was compared with the one before.
SAME = 'Mapgen-Output: unchanged'
# A commit whose message has this and zone numbers (`Mapgen-Output: changed 105 116`) changes the output of those zones and of
# no other: the data, or the finished maps, of the others are not out of date for it.
ONLY = 'Mapgen-Output: changed'
# A commit whose message has this line gives maps another look from now on, and the editors want no finished map changed
# for it (SPEC 39): a map composed before it stays as it is until it is drawn again, and is not out of date. For compose
# alone; it says nothing about the data stages.
NEW_LOOK = 'Mapgen-Output: new look, for maps drawn from now on'


Commit = namedtuple('Commit', 'hash time parents lines')


def _git(cwd, *args, stdin=None):
    """git's output as bytes, None when it fails."""
    p = subprocess.run(['git', '-C', cwd, *args], capture_output=True,
                       **({'stdin': subprocess.DEVNULL} if stdin is None else {'input': stdin}))
    return None if p.returncode else p.stdout


@functools.lru_cache(maxsize=None)
def _log(cwd, name, head):
    """The commits up to `head` that changed the file, parents before their children. Their `parents` are those of the file's
    own history. git lists a merge when the file is another than in each of its parents, also when it only joins them."""
    out = _git(cwd, 'log', '--topo-order', '--reverse', '--parents', '--format=%x00%H %ct %P%n%B', head, '--', name) or b''
    got = []
    for c in out.decode('utf-8', 'replace').split('\0')[1:]:
        first, *lines = c.splitlines()
        h, at, *parents = first.split()
        got.append(Commit(h, int(at), parents, lines))
    return got


@functools.lru_cache(maxsize=None)
def _joins(cwd, name, merge):
    """Whether a merge made of the file just what git makes of its two parents, with no conflict: git merges them once more
    (`merge-file`, which every git has; `--remerge-diff` came with 2.35)."""
    parents = (_git(cwd, 'rev-parse', f'{merge}^@') or b'').decode().split()
    base = (_git(cwd, 'merge-base', '--all', *parents) or b'').decode().split() if len(parents) == 2 else []
    if len(base) != 1:                            # more parents, or more bases: nobody can say
        return False
    ours, old, theirs, made = (_git(cwd, 'cat-file', 'blob', f'{c}:./{name}') for c in (parents[0], base[0], parents[1], merge))
    if None in (ours, old, theirs, made):
        return False
    with tempfile.TemporaryDirectory() as tmp:
        files = [os.path.join(tmp, n) for n in ('ours', 'old', 'theirs')]
        for p, data in zip(files, (ours, old, theirs)):
            with open(p, 'wb') as fh:
                fh.write(data)
        return _git(cwd, 'merge-file', '-p', '-q', *files) == made


def _counts(cwd, name, c, zone, but):
    """Whether a commit changed what the file makes: not with the line SAME or one of `but`, nor with ONLY for other zones
    than `zone`, nor a merge that only joins its parents, whose own commits count by their own lines."""
    if SAME in c.lines or any(b in c.lines for b in but):
        return False
    zones = [ln[len(ONLY):].split() for ln in c.lines if re.fullmatch(f'{ONLY}( [0-9]+)+', ln)] if zone else []
    if zones:
        return any(zone in z for z in zones)
    return len(c.parents) < 2 or not _joins(cwd, name, c.hash)


def changes(cwd, name, zone=None, but=()):
    """(the commits up to HEAD that changed the file, those of them that count (`_counts`)); `name`: from the folder `cwd`."""
    head = (_git(cwd, 'rev-parse', '-q', '--verify', 'HEAD') or b'').decode().strip()
    log = _log(cwd, name, head) if head else []
    return log, [c for c in log if _counts(cwd, name, c, zone, but)]


def path(bundle, stage):
    return os.path.join(bundle.cache, DIR, f'{stage}.json')


def _inputs(bundle, stage):
    """{input: blob} as they are now. `extract` also reads the editors' exclude remarks as notfloor ops: what they mark,
    as a digest, so another note, or other words, never makes the replay out of date."""
    from . import notes as N
    if stage == 'data':                           # its other input, the geometry, is in frame.json (`notes.stale_data`)
        from .sandbox import git_blob
        here = os.path.dirname(os.path.abspath(__file__))
        return {n: git_blob(os.path.join(here, n)) for n in CODE}
    out = N.blobs(bundle, INPUTS[stage])
    if stage == 'extract':
        from . import notfloor as NF
        marks = NF.digest(NF.ops(bundle, None))
        if marks:
            out[EXCLUDES] = marks
        cut = bundle.frame().get('cut') if bundle.exists('frame.json') else None
        if cut and not cut['whole']:              # another cut of the zone may have given the map other objects
            out['cut'] = cut['input']
    return out


def _blobs(paths):
    from .sandbox import git_blob
    return {os.path.basename(p): git_blob(p) for p in paths if os.path.isfile(p)}


def forget(bundle, stage):
    """Drop a stage's record when it starts, so a run that fails half way leaves none that claims its files."""
    p = path(bundle, stage)
    if os.path.exists(p):
        os.remove(p)


def record(bundle, stage, made=()):
    """Record the blobs of the stage's inputs (`_inputs`) and of `made` (paths) as the stage left them."""
    os.makedirs(os.path.dirname(path(bundle, stage)), exist_ok=True)
    atomic_write(path(bundle, stage), json_text({'inputs': _inputs(bundle, stage), 'made': _blobs(made)}))


def holds(bundle, stage, made=()):
    """None when there is no record, or it is of other files than `made` as they are now; else the inputs that
    changed since the stage ran (['changed x', 'new y', 'missing z']): empty when the stage's output is up to date."""
    from . import notes as N
    p = path(bundle, stage)
    if not os.path.exists(p):
        return None
    try:
        with open(p, encoding='utf-8') as fh:
            doc = json.load(fh)
    except (OSError, ValueError):
        return None
    if doc.get('made') != _blobs(made):
        return None
    return N._diff(doc.get('inputs', {}), _inputs(bundle, stage))


def data_files(bundle):
    return [os.path.join(bundle.zone, n) for n in DATA]


def data_late(bundle):
    """The code of the data stages that changed since they made the map's data (['changed walkable.py']). Without a record
    that holds: since the commit that last changed walkable.geojson, by the code in it; [] when git cannot say."""
    here = os.path.dirname(os.path.abspath(__file__))

    def git(cwd, *args):
        return (_git(cwd, *args) or b'').decode('utf-8').split()

    def same(name, was):
        """Whether the code file had the blob `was` at a commit that has every change that counts for the map's zone."""
        log, count = changes(here, name, bundle.map.split('/')[0])
        if not was or not count or git(here, 'diff', '--name-only', 'HEAD', '--', name):
            return False
        need, has = {c.hash for c in count}, {}
        for c in log:                             # parents first: what of `need` each commit has
            has[c.hash] = ({c.hash} & need).union(*(has.get(p, ()) for p in c.parents))
        whole = [c.hash for c in log if has[c.hash] == need]
        blobs = _git(here, 'cat-file', '--batch-check=%(objectname)', stdin=''.join(f'{h}:./{name}\n' for h in whole).encode())
        return was in (blobs or b'').decode().split()
    held = holds(bundle, 'data', data_files(bundle))
    if held is not None:
        with open(path(bundle, 'data'), encoding='utf-8') as fh:
            was = json.load(fh).get('inputs', {})
        return [d for d in held if not same(d.split(' ', 1)[1], was.get(d.split(' ', 1)[1]))]
    at = git(bundle.zone, 'log', '-1', '--follow', '--diff-filter=AM', '--format=%H', '--', 'walkable.geojson')
    return [f'changed {n}' for n in git(here, 'diff', '--name-only', '--relative', at[0], '--', *CODE)
            if not same(n, next(iter(git(here, 'rev-parse', '-q', '--verify', f'{at[0]}:./{n}')), None))] if at else []
