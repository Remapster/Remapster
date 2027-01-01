"""Who changed which map in the map editor, and whether the map was composed since (docs/mapgen/EDITOR.md, "Whose changes"). No HTTP in it.

    before(bundle)                      -> the git blobs of what a save may write, for `saved`
    saved(bundle, who, was)             after a save: what `who` changed
    claim(repo, who, changed)           the first name: what is not committed yet is theirs
    composed(bundle, since)             after a compose that began at `since` (time.time_ns())
    uncomposed(repo, changed)           -> {the maps whose picture does not have a saved change}
    states(repo, changed)               -> {who: {map: 'saved', 'composed', 'remarks' or 'markers'}}

Neither the files nor git say who: a label by hand has a mark without a name, and a commit has the name of whoever sent it. So the
editor writes it down, in build/edit/work.json: {who: {map: {"was", "saved", "svg", "composed", "at"}}}. `was` has the blobs of the files
that this person's saves wrote, from before the first of them; `saved` those of the last; `svg` that of the map.svg there was then.

What was saved before the editor kept this has no name. The first person who says who they are gets what is not committed yet, unless somebody
else worked here too; what was sent before that stays unknown.

What counts is still read from the files. A change is there while a file is not as it was before, and also when it is, if git has the saved
one: then it was sent, and this branch does not have it yet. Without that it was taken back or dropped. A tool, here or before a pull, composed
a map when map.svg is another one since the save, unless the change is not committed and map.svg is as git has it: that one came without it.
"""
import json
import os
import subprocess
import threading
import time

from . import alternate, editdoc, editmarkers
from .bundle import Bundle
from .imgio import atomic_write

FILE = 'work.json'
MAP_SVG = 'map.svg'
PICTURE = 'renders/map.webp'
REMARKS = '.feedback.json'
LOCK = threading.Lock()
_blobs = {}                                 # {path: (its time and size, its blob)}: the list is asked for after every save


def undrawn(name):
    """Whether what a file has is not in the picture of the map, so that a change of it needs no compose."""
    return name.endswith(REMARKS) or name == editmarkers.FILE


def blob(path):
    """The git blob of a file, None when it is not there."""
    from .sandbox import blob_of
    try:
        s = os.stat(path)
    except FileNotFoundError:
        return None
    sign = s.st_mtime_ns, s.st_size, s.st_ino
    if _blobs.get(path, (None,))[0] != sign:
        data = editdoc.data_of(path)
        if data is None:
            return None
        _blobs[path] = sign, blob_of(data)
    return _blobs[path][1]


def _at(bundle, name):
    return blob(editdoc.path_of(bundle, name))


def before(bundle):
    """{file: its blob} of all that a save may write. An alternate's shapes are in git as its patch."""
    names = {n for part in editdoc.PARTS for n in part.files}
    if os.path.exists(os.path.join(bundle.zone, alternate.PATCH)):
        names = names - {'decor.svg'} | {alternate.PATCH}
    return {n: _at(bundle, n) for n in sorted(names)}


def _path(repo):
    return editdoc.folder(repo, FILE)


def _read(repo):
    try:
        got = json.loads(editdoc.data_of(_path(repo)) or b'{}')
    except ValueError:                      # a list for finding maps: it is not worth an error
        return {}
    return got if isinstance(got, dict) else {}


def _write(repo, doc):
    atomic_write(_path(repo), json.dumps(doc, ensure_ascii=False))


def _sent(repo, blobs):
    """Those of the blobs that git has. In a clone without all blobs git would ask GitHub for the others: what was sent from here is here."""
    if not blobs:
        return set()
    p = subprocess.run(['git', '--no-optional-locks', '-C', repo, 'cat-file', '--batch-check=%(objectname)'], input='\n'.join(sorted(blobs)) + '\n',
                       capture_output=True, encoding='utf-8', env={**os.environ, 'GIT_NO_LAZY_FETCH': '1'})
    return {x for x in p.stdout.split('\n') if x in blobs}


def _count(e, at, sent):
    """(the files of an entry that still count, those of them whose change is in this checkout). `at`: {file: its blob now}; `sent`: a function
    that says which blobs git has."""
    own = {n for n, b in e['was'].items() if e['saved'][n] != b}
    here = {n for n in own if at.get(n) != e['was'][n]}
    git = sent({e['saved'][n] for n in own - here} - {None})
    return here | {n for n in own if e['saved'][n] in git}, here


def saved(bundle, who, was):
    """Write down what a save of `who` changed; `was`: what `before` gave ahead of it."""
    wrote = {n: b for n, b in before(bundle).items() if b != was.get(n)}
    if not who or not wrote:
        return
    at = time.time_ns()
    with LOCK:
        doc = _read(bundle.repo)
        maps = doc.setdefault(who, {})
        e = maps.get(bundle.map)
        if e:                               # what was dropped since does not come back with this one. Its files are as before this save
            count, _ = _count(e, was, lambda blobs: _sent(bundle.repo, blobs))
            e = {**e, 'was': {n: e['was'][n] for n in count}, 'saved': {n: e['saved'][n] for n in count}}
        e = e or {'was': {}, 'saved': {}, 'svg': None, 'composed': False}
        e = {**e, 'was': {**{n: was.get(n) for n in wrote}, **e['was']}, 'saved': {**e['saved'], **wrote}}
        if any(not undrawn(n) for n in wrote):
            e |= {'svg': _at(bundle, MAP_SVG), 'composed': False, 'at': at}
        maps[bundle.map] = e
        _write(bundle.repo, doc)


def _in_head(repo, maps):
    """{map: {file: its blob in the last commit}} of these maps."""
    if not maps:
        return {}
    p = subprocess.run(['git', '--no-optional-locks', '-C', repo, 'ls-tree', '-r', '-z', 'HEAD', '--', *(f'zones/{k}' for k in maps)], capture_output=True, encoding='utf-8')
    out = {k: {} for k in maps}
    for row in filter(None, p.stdout.split('\0')):
        about, path = row.split('\t', 1)
        zone, i, name = path.split('/', 3)[1:]
        out[f'{zone}/{i}'][name] = about.split()[2]
    return out


def _authors(data):
    """{id of a remark: who wrote it}"""
    try:
        return {r['id']: r.get('by') for r in json.loads(data or b'{}').get('remarks', [])}
    except (ValueError, TypeError, KeyError, AttributeError):       # a broken file says nothing
        return {}


def _by_others(repo, who, bundle, name, blob):
    """Whether a file of remarks has a new one of somebody else. `blob`: the file in the last commit."""
    now = _authors(editdoc.data_of(os.path.join(bundle.zone, name)))
    old = _authors(subprocess.run(['git', '-C', repo, 'cat-file', 'blob', blob], capture_output=True, env={**os.environ, 'GIT_NO_LAZY_FETCH': '1'}).stdout) if blob else {}
    return any(by not in (None, who) for i, by in now.items() if i not in old)


def _uncommitted(bundle, names, head):
    """The entry of a map for its files that are not as in the last commit; None when there are none. Which is newer, the change or the picture,
    only the times of the files say."""
    e = {'was': {n: head.get(n) for n in names}, 'saved': {n: _at(bundle, n) for n in names}, 'svg': _at(bundle, MAP_SVG), 'composed': False, 'at': 0}
    names = [n for n in names if e['was'][n] != e['saved'][n]]
    time_of = lambda n: os.stat(os.path.join(bundle.zone, n)).st_mtime_ns if _at(bundle, n) else 0
    e['at'] = max([time_of(n) for n in names if not undrawn(n)], default=0)
    e['composed'] = e['svg'] != head.get(MAP_SVG) and time_of(MAP_SVG) >= e['at']
    return {**e, 'was': {n: e['was'][n] for n in names}, 'saved': {n: e['saved'][n] for n in names}} if names else None


def claim(repo, who, changed):
    """`who` said who they are. The first to do so gets what is not committed, once. `changed`: as in `states`, a function."""
    with LOCK:
        doc = _read(repo)
        if doc:
            return
        rows = [(Bundle(c['map'], repo), c['files']) for c in changed() if '/' in c['map']]
        rows = [(b, [n for n in before(b) if n in files]) for b, files in rows]
        head = _in_head(repo, [b.map for b, names in rows if names])
        others = any(_by_others(repo, who, b, n, head[b.map].get(n)) for b, names in rows for n in names if n.endswith(REMARKS))
        doc[who] = {} if others else {b.map: e for b, names in rows if names for e in [_uncommitted(b, names, head[b.map])] if e}
        _write(repo, doc)


def composed(bundle, since):
    """The map was composed from the files as they were at `since`: that has all that was saved before it, by anybody."""
    with LOCK:
        doc = _read(bundle.repo)
        for maps in doc.values():
            e = maps.get(bundle.map)
            if e:
                late = e.get('at', 0) > since
                e.update({'svg': _at(bundle, MAP_SVG)} if late else {'composed': True, 'at': 0})
        _write(bundle.repo, doc)


def uncomposed(repo, changed):
    """{maps with a saved change that is not in their picture}, whoever made it. `changed`: as in `states`."""
    states_, rows = states(repo, changed), [(Bundle(c['map'], repo), c['files']) for c in changed if '/' in c['map']]
    said = {k: any(m.get(k) == 'saved' for m in states_.values()) for k in {k for m in states_.values() for k in m}}
    drawn = {b.map: [n for n in before(b) if n in files and not undrawn(n)] for b, files in rows}
    head = _in_head(repo, [k for k, names in drawn.items() if names and k not in said])
    out = {k for k, late in said.items() if late}
    for b, files in rows:
        svg, webp = (os.path.join(b.zone, *n.split('/')) for n in (MAP_SVG, PICTURE))
        if b.map in head:                   # nobody saved it here with a name on: the times of the files say it
            e = _uncommitted(b, drawn[b.map], head[b.map])
            out |= {b.map} if e and not e['composed'] else set()
        if MAP_SVG in files and not (os.path.exists(webp) and os.stat(svg).st_mtime_ns <= os.stat(webp).st_mtime_ns):       # `mg compose` without `mg picture`
            out.add(b.map)
    return out


def states(repo, changed):
    """{who: {map: how far the newest change of theirs is}}. `changed`: what is not committed, as edit.changed lists it."""
    with LOCK:
        doc = _read(repo)
    dirty = {c['map']: set(c['files']) for c in changed}
    rows = [(who, b, e, {n: _at(b, n) for n in e['was']}) for who, maps in doc.items() for key, e in maps.items() for b in [Bundle(key, repo)]]
    git = _sent(repo, {e['saved'][n] for _, _, e, at in rows for n in e['was'] if at[n] == e['was'][n]} - {None})       # one question for all
    out = {}
    for who, b, e, at in rows:
        count, here = _count(e, at, git.intersection)
        if count:
            drawn, open_ = {n for n in here if not undrawn(n)}, dirty.get(b.map, set())
            by_tool = drawn and _at(b, MAP_SVG) != e['svg'] and not (drawn & open_ and MAP_SVG not in open_)
            out.setdefault(who, {})[b.map] = 'remarks' if all(n.endswith(REMARKS) for n in count) else 'markers' if all(undrawn(n) for n in count) else 'composed' if e['composed'] or by_tool else 'saved'
    return out
