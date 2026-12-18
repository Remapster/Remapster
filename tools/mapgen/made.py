"""What a stage made, and from what (SPEC 26, 27): the git blobs of a stage's inputs in the map's zones/ folder, and of
the files it made, recorded in <work root>/cache/<zone>/map<N>/made/<stage>.json when the stage runs.

`mapgen next`, `review.checked` and `ximap`'s out-of-date flag compare these blobs with the files as they are, not
file or commit times: committing a file changes no blob, so a commit alone never makes something out of date. When
there is no record (a stage run before records were kept, another checkout), or the record is of other files than
those there now, `holds` says so (None) and the caller falls back to times."""
import json
import os

from .bundle import atomic_write, json_text

DIR = 'made'
# Each stage's inputs, as patterns in the map's zones/ folder.
INPUTS = {'compose': ['drawing.svg', 'decor.svg', 'labels.json', 'heightmap.L*.webp', 'heightmap.L*.json'],
          'check': ['map.svg'],
          'refs': ['frame.json'],
          'extract': ['trim.json']}


def path(bundle, stage):
    return os.path.join(bundle.cache, DIR, f'{stage}.json')


def _blobs(paths):
    from .sandbox import git_blob
    return {os.path.basename(p): git_blob(p) for p in paths if os.path.isfile(p)}


def forget(bundle, stage):
    """Drop a stage's record when it starts, so a run that fails half way leaves none that claims its files."""
    p = path(bundle, stage)
    if os.path.exists(p):
        os.remove(p)


def record(bundle, stage, made=()):
    """Record the blobs of the stage's inputs (INPUTS) and of `made` (paths) as the stage left them."""
    from . import notes as N
    os.makedirs(os.path.dirname(path(bundle, stage)), exist_ok=True)
    atomic_write(path(bundle, stage), json_text({'inputs': N.blobs(bundle, INPUTS[stage]), 'made': _blobs(made)}))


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
    return N._diff(doc.get('inputs', {}), N.blobs(bundle, INPUTS[stage]))
