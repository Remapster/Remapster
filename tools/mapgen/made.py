"""What a stage made, and from what (SPEC 26, 27): the git blobs of a stage's inputs in the map's zones/ folder, and of
the files it made, recorded in <work root>/cache/<zone>/<id>/made/<stage>.json when the stage runs.

`mapgen next` and `ximap`'s out-of-date flag compare these blobs with the files as they are, not
file or commit times: committing a file changes no blob, so a commit alone never makes something out of date. When
there is no record (a stage run before records were kept, another checkout), or the record is of other files than
those there now, `holds` says so (None) and the caller falls back to times."""
import json
import os
import subprocess

from .bundle import atomic_write, json_text

DIR = 'made'
# Each stage's inputs, as patterns in the map's zones/ folder.
INPUTS = {'compose': ['drawing.svg', 'decor.svg', 'labels.json', 'heightmap.L*.webp', 'heightmap.L*.json'],
          'check': ['map.svg'],
          'refs': ['frame.json'],
          'extract': ['trim.json']}             # and the exclude remarks (`_inputs`)
EXCLUDES = 'exclude notes'
DATA = ['frame.json', 'walkable.geojson', 'edges.geojson', 'features.geojson']     # what the data stages make in zones/
# The code of the data stages (`data`) that decides what is in those files.
CODE = ['frame.py', 'params.py', 'zonefile.py', 'geopatch.py', 'zonecut.py', 'collision.py', 'bake.py', 'recast/bake.cpp',
        'raster.py', 'reach.py', 'features.py', 'notfloor.py', 'walkable.py']
# A commit whose message has this line changes no output of the code it touches (files that moved, say, SPEC 35): what was
# made before it is not out of date for it. Only for a change whose output was compared with the one before.
SAME = 'Mapgen-Output: unchanged'
CHANGES = ('--invert-grep', f'--grep=^{SAME}$')         # git log's options for the other commits
# A commit to the data stages' code whose message has this and zone numbers (`Mapgen-Output: changed 105 116`) changes the
# output of those zones and of no other: the data of the others is not out of date for it.
ONLY = 'Mapgen-Output: changed'
# A commit whose message has this line gives maps another look from now on, and the editors want no finished map changed
# for it (SPEC 39): a map composed before it stays as it is until it is drawn again, and is not out of date. For compose
# alone; it says nothing about the data stages.
NEW_LOOK = 'Mapgen-Output: new look, for maps drawn from now on'
COMPOSE_CHANGES = (*CHANGES, f'--grep=^{NEW_LOOK}$')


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
        p = subprocess.run(['git', '-C', cwd, *args], capture_output=True, text=True, encoding='utf-8',
                           stdin=subprocess.DEVNULL)
        return p.stdout.split() if not p.returncode else []

    def marked(name, zones):
        return set(git(here, 'log', '-E', f'--grep=^{ONLY}{zones}$', '--format=%H', '--', name))

    def same(name, was):
        """Whether only commits marked SAME, or ONLY for other zones, changed the code file since its blob was `was`."""
        zone = bundle.map.split('/')[0]
        others = marked(name, '( [0-9]+)+') - marked(name, f'( [0-9]+)* {zone}( [0-9]+)*')
        last = [c for c in git(here, 'log', *CHANGES, '--format=%H', '--', name) if c not in others][:1]
        if not was or not last or git(here, 'diff', '--name-only', 'HEAD', '--', name):
            return False
        since = git(here, 'log', '--format=%H', f'{last[0]}..HEAD', '--', name)
        return [was] in [git(here, 'rev-parse', f'{c}:./{name}') for c in last + since]
    held = holds(bundle, 'data', data_files(bundle))
    if held is not None:
        with open(path(bundle, 'data'), encoding='utf-8') as fh:
            was = json.load(fh).get('inputs', {})
        return [d for d in held if not same(d.split(' ', 1)[1], was.get(d.split(' ', 1)[1]))]
    at = git(bundle.zone, 'log', '-1', '--follow', '--diff-filter=AM', '--format=%H', '--', 'walkable.geojson')
    return [f'changed {n}' for n in git(here, 'diff', '--name-only', '--relative', at[0], '--', *CODE)
            if not same(n, next(iter(git(here, 'rev-parse', '-q', '--verify', f'{at[0]}:./{n}')), None))] if at else []
