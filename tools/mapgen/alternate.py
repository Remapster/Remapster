"""Alternate maps: a map that is nearly the map of another zone, stored as its differences from it (SPEC 46). Our own code.

    mapgen build <map> [--force]     drawing.svg and decor.svg from the original and alternate.patch
    mapgen patch <map> [--update]    the way back: the patch from the two files as they are now; --update: also with what the
                                     original changed since (late.py)

An editor marks the map in zone.json: `"alternate_of": "104/0"`. Its folder then has these files in git:

    alternate.patch     how its drawing.svg and decor.svg differ from the original's, with the git blobs of the version of the
                        original it was made from (`from`) and of the files it gives (`gives`)
    .gitignore          names the two built files and `.built.patch`

and all that every map has but the two built files. git has the version of the original that a patch names, so the patch
always applies. `.built.patch` is the patch that the files there were last built from. It tells an edit from an older build,
in this folder alone: two checkouts share the work root, and one has other files than the other.

`ready` brings the files and the patch together, and everything that reads or commits the map calls it first:
- a file that is missing, or that an older patch gave, is built;
- an edited file goes into the patch, unless the patch changed too, by a pull say: then it stops, and changes nothing.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time

from . import byhand, osys, zonefile
from . import glow as G
from . import svgpatch as P
from .bundle import work_root
from .imgio import atomic_write, json_text

MARK = 'alternate_of'
PATCH, BUILT, IGNORE = 'alternate.patch', '.built.patch', '.gitignore'
FILES = ('drawing.svg', 'decor.svg')        # built, never in git
LAYOUT = 1                                  # of svgpatch.layout: raise it when that gives another text
HEAD = re.compile(r'(\S+)\s+from (\w+)(?:\s+gives (\w+))?$')


def _path(bundle, name):
    return os.path.join(bundle.zone, name)


def _read(path):
    """A file's bytes, None when it is not there."""
    try:
        with open(path, 'rb') as fh:
            return fh.read()
    except FileNotFoundError:
        return None


def is_one(bundle):
    """Whether the map is stored as a patch. The mark alone does not say so: a map drawn before it got the mark has its own files."""
    return os.path.exists(_path(bundle, PATCH))


def of_its_own(bundle):
    """Whether the map has a drawing or decor in git's sight and no patch: drawn like any other, whatever its mark says."""
    return not is_one(bundle) and not os.path.exists(_path(bundle, IGNORE)) and any(os.path.exists(_path(bundle, n)) for n in FILES)


def original(bundle):
    """The map this one is marked an alternate of, or None. SystemExit when that is no map to take."""
    of = zonefile.entry(bundle.map, bundle.repo).get(MARK)
    if not of:
        return None
    key = zonefile.key_of(of, bundle.repo)
    if key == bundle.map or any(zonefile.entry(key, bundle.repo).get(k) for k in (MARK, *zonefile.MARKS)):
        raise SystemExit(f'{bundle.map} is marked an alternate of {of} (zone.json), which has no files of its own')
    return key


# ---- the patch file ------------------------------------------------------------------------------------------------------

def _blob(data):
    from .sandbox import blob_of
    return blob_of(data.encode('utf-8') if isinstance(data, str) else data)


def read(path):
    """What `parse` finds in a patch file; None when there is none."""
    data = _read(path)
    return None if data is None else parse(data, path)


def parse(data, path=PATCH):
    """(the original's key, {file: (from, gives)}, {file: hunks}, the text) of a patch file's bytes."""
    text = data.decode('utf-8').replace('\r\n', '\n')
    lines = text.split('\n')
    m = re.match(r'alternate \S+ of (\d+/\d+), layout (\d+)$', lines[0])
    if not m or int(m[2]) != LAYOUT:
        raise SystemExit(f'{path}: not a patch this mapgen can read: {lines[0][:80]!r}')
    head = {}
    for line in lines[1:]:
        h = HEAD.match(line)
        if not h:
            break
        head[h[1]] = (h[2], h[3])
    if any(n not in head or not head[n][1] for n in FILES):
        raise SystemExit(f'{path}: its head does not name {" and ".join(FILES)}')
    try:
        found = P.hunks(text)
    except P.Refused as e:
        raise SystemExit(f'{path}: {e}') from None
    return m[1], head, {n.rsplit('/', 1)[-1]: h for n, h in found.items()}, text


def blob(bundle, sha, name, of):
    """The bytes of a file of the original, by the blob that the patch names."""
    p = subprocess.run(['git', '-C', bundle.repo, 'cat-file', 'blob', sha], capture_output=True, stdin=subprocess.DEVNULL)
    if p.returncode:
        raise SystemExit(f'{bundle.map}: this repository does not have the version of {of}\'s {name} that {PATCH} was made from '
                         f'({sha[:10]}). `git fetch origin` gets it, `git fetch --unshallow` in a shallow clone')
    return p.stdout


def from_git(bundle, sha, name, of):
    """A drawing or decor of the original as the patch knows it, wrapped."""
    return P.layout(blob(bundle, sha, name, of), wrap=True)


def _build(bundle, patch, name):
    """The text of a built file."""
    of, head, changes, _ = patch
    sha, gives = head[name]
    try:
        text = P.layout(P.apply(from_git(bundle, sha, name, of), changes.get(name, [])))
    except P.Refused as e:
        raise SystemExit(f'{_path(bundle, PATCH)}: {name}: {e}') from None
    if _blob(text) != gives:
        raise SystemExit(f'{_path(bundle, PATCH)} gives another {name} than its head says: a line of it was changed by hand')
    return text


def _text(bundle, of, sources, files):
    """The patch file for the built files' texts; `sources`: {file: the original's blob}."""
    head, body = [f'alternate {bundle.map} of {of}, layout {LAYOUT}'], ''
    for name in FILES:
        head.append(f'{name:<13} from {sources[name]} gives {_blob(files[name])}')
        body += P.make(from_git(bundle, sources[name], name, of), P.layout(files[name], wrap=True), f'{of}/{name}', f'{bundle.map}/{name}')
    if 'labels.json' in sources:                  # what labels.json, the map's own, was once copied from
        head.append(f'{"labels.json":<13} from {sources["labels.json"]}')
    return '\n'.join(head) + '\n' + body


# ---- the files and the patch, brought together ----------------------------------------------------------------------------

def stored(bundle, name, data):
    """The bytes a role's output gets in the map's folder: the fixed layout for a built file of an alternate. What cannot be read
    stays as it is, for the check that says so."""
    try:
        return P.layout(data).encode('utf-8') if name in FILES and is_one(bundle) else data
    except (ValueError, SyntaxError):
        return data


def blob_as_stored(data):
    return _blob(P.layout(data))


def dated(bundle, path):
    """The file whose time says when `path` took its content: a built file is as old as the patch, however late it was built."""
    return _path(bundle, PATCH) if os.path.basename(path) in FILES and is_one(bundle) else path


def gives(bundle, ref=None):
    """{file: the blob it is built to, alternate.patch: its own} by the patch at `ref`, or in the map's folder; {} where there is none."""
    if not ref:
        data = _read(_path(bundle, PATCH))
        return _gives(data) if data else {}
    rel = os.path.relpath(_path(bundle, PATCH), bundle.repo).replace(os.sep, '/')
    p = subprocess.run(['git', '-C', bundle.repo, 'show', f'{ref}:{rel}'], capture_output=True, stdin=subprocess.DEVNULL)
    return {} if p.returncode else _gives(p.stdout)


def _gives(data):
    _, head, _, text = parse(data)
    return {PATCH: _blob(text), **{n: head[n][1] for n in FILES}}


def _put(path, text, was):
    """Write a file, unless it is another than `was` by now: somebody saved it meanwhile."""
    if _read(path) != was:
        raise SystemExit(f'{path} was saved while mapgen read it: run the command again')
    atomic_write(path, text)


def _lock(bundle):
    """One mg at a time brings a folder's files and patch together. In the work root: a shell may have a TMPDIR of its own."""
    where = hashlib.sha1(os.path.realpath(bundle.zone).encode()).hexdigest()[:12]
    return osys.lock(os.path.join(work_root(bundle.repo), f'alternate-{where}.lock'))


def ready(bundle, keep=False, force=False):
    """Bring the built files and the patch together (the module's docstring). `keep`: an edited file goes into the patch, also
    one that changed (`mapgen patch`). `force`: the patch counts, and what was edited is kept in the run folder (`mapgen
    build --force`). Returns [lines] on what it did; SystemExit, with nothing changed, when an editor has to say which counts."""
    if not any(os.path.exists(_path(bundle, n)) for n in (PATCH, BUILT)):
        return []
    with _lock(bundle):
        return _ready(bundle, keep, force)


def _ready(bundle, keep, force):
    stored_now, patch = _read(_path(bundle, PATCH)), read(_path(bundle, PATCH))
    try:
        last = read(_path(bundle, BUILT))
    except (SystemExit, UnicodeDecodeError):      # half written, or by another mapgen: no record
        last = None
    if patch is None:
        return _left_over(bundle, last) if last else []
    of, head, _, text = patch
    now = {n: _read(_path(bundle, n)) for n in FILES}
    write, edited = {}, {}
    if last and last[3] != text:                  # new: what it gives is right, or nothing is done
        for n in FILES:
            _build(bundle, patch, n)
    for n in FILES:
        gives, is_now = head[n][1], None if now[n] is None else _blob(now[n])
        if is_now == gives:
            continue
        if is_now and (not last or is_now != last[1][n][1]):
            try:
                fixed = P.layout(now[n])
            except (ValueError, SyntaxError) as e:         # lxml's XMLSyntaxError is a SyntaxError
                if not force:
                    raise SystemExit(f'{_path(bundle, n)} cannot be read: {e}. Correct it, or drop it: `mapgen build {bundle.map} --force`') from None
                fixed = None
            if fixed is None or _blob(fixed) != gives:
                edited[n] = fixed
                continue
            write[n] = fixed                      # the same drawing, only saved in another layout
        else:
            write[n] = _build(bundle, patch, n)
    out = [f'{bundle.map}: built {", ".join(write)} from {PATCH} and {of}'] if write else []
    if edited and force:
        folder = os.path.join(bundle.root, 'edited-' + time.strftime('%Y%m%d-%H%M%S'))
        for n in edited:
            write[n] = _build(bundle, patch, n)
            atomic_write(os.path.join(folder, n), now[n])
        out = [f'{bundle.map}: built {", ".join(write)} from {PATCH} and {of}; the edited {" and ".join(edited)} went to {folder}']
    elif edited:
        names = ' and '.join(edited)
        if not keep and (not last or last[3] != text):
            why = f'{PATCH} changed since the files were built' if last else f'nothing says which {PATCH} it was made from'
            raise SystemExit(f'{bundle.map}: {names} {"were" if len(edited) > 1 else "was"} edited, and {why}. Nothing was changed. '
                             f'`mapgen patch {bundle.map}` takes your file and drops what {PATCH} has for it (git still has that); '
                             f'`mapgen build {bundle.map} --force` takes {PATCH} and moves your file to the run folder')
        files = {n: edited.get(n) or write.get(n) or now[n].decode('utf-8') for n in FILES}
        text = _text(bundle, of, {n: h[0] for n, h in head.items()}, files)
        for n in FILES:
            _build(bundle, parse(text.encode('utf-8')), n)      # it gives the files again, or nothing is written
            if _read(_path(bundle, n)) != now[n]:
                raise SystemExit(f'{_path(bundle, n)} was saved while mapgen read it: run the command again')
        _put(_path(bundle, PATCH), text, stored_now)      # first: stopped after it, the next `ready` finds the same drawing
        write.update(edited)
        out.append(f'{bundle.map}: {PATCH} now has the edited {names}')
    for n, new in write.items():
        _put(_path(bundle, n), new, now[n])
    if not last or last[3] != text:
        atomic_write(_path(bundle, BUILT), text)
    return out


def _left_over(bundle, last):
    """The built files of a patch that is gone: the checkout moved to a commit without the alternate, or its start was stopped.
    They go too, but not one that was edited. SystemExit when git never had that patch: they are then all there is of it."""
    from .sandbox import committed_blob
    if any(last[2].values()) and subprocess.run(['git', '-C', bundle.repo, 'cat-file', '-e', _blob(last[3])], capture_output=True,
                                                stdin=subprocess.DEVNULL).returncode:
        raise SystemExit(f'{bundle.map}: {PATCH} is gone, and git does not have it. {BUILT} beside it is a copy: name it {PATCH} again. '
                         f'Or, to have a map of its own, delete {BUILT} and {IGNORE}')
    for n in FILES:
        data = _read(_path(bundle, n))
        if data is not None and _blob(data) == last[1][n][1] and not committed_blob(_path(bundle, n)):
            os.remove(_path(bundle, n))
    os.remove(_path(bundle, BUILT))
    left = [n for n in FILES if os.path.exists(_path(bundle, n))]
    return [f'{bundle.map}: {PATCH} is gone, and the files built from it with it' +
            (f'; {" and ".join(left)} stayed, edited since' if left else '')]


# ---- a new alternate -----------------------------------------------------------------------------------------------------

def not_its_sheet(bundle, of):
    return SystemExit(f'{bundle.map}: its sheet does not lie as that of {of.map}, so it cannot take its drawing: take `{MARK}` '
                      'out of zone.json')


def same_sheet(bundle, of):
    """SystemExit unless the two maps have the same scale: the drawing is taken as it is. Whether they show the same place on the same
    px is for `differs.compare` to say: the place may lie elsewhere in the alternate's world (`shift`)."""
    a, b = bundle.frame(), of.frame()
    if a['record']['scale'] != b['record']['scale'] or a['s'] != b['s']:
        raise not_its_sheet(bundle, of)


def shift(bundle, of):
    """(x, north) in yalms from a place in the original's world to the one that lies on the same px of the alternate. (0, 0) for most;
    zone 44 has the isle of 4/2 twice, and 44/1 is the copy that lies elsewhere."""
    a, b = bundle.frame(), of.frame()
    return tuple(way * (a['record'][k] - b['record'][k]) / a['s'] for k, way in (('off_x', 1), ('off_y', -1)))


def setup(bundle, client):
    """The part of setup that is an alternate's: the places where it differs from its original (differs.py), and on its first
    run the start. Returns [lines]; [] for any other map."""
    key = original(bundle)
    if not key:
        return []
    from . import differs
    from .bundle import Bundle
    of = Bundle(key, bundle.repo)
    out = ready(bundle)                           # also what a start that was stopped left
    if of_its_own(bundle):
        return [f'{bundle.map}: marked an alternate of {key}, but it has a drawing of its own and keeps it']
    same_sheet(bundle, of)
    lacks = [n for n in ('labels.json', 'trim.json') if not os.path.exists(_path(bundle, n))]
    if is_one(bundle) and lacks:
        raise SystemExit(f'{bundle.map}: {PATCH} is there, but no {" and no ".join(lacks)}: a `mapgen fresh` that was stopped, say. '
                         f'Restore what git had, `git checkout -- {bundle.zone}`, or run `mapgen fresh` again')
    if not is_one(bundle) and any(os.path.exists(_path(bundle, n)) for n in FILES):
        raise SystemExit(f'{bundle.map}: there is a drawing.svg or decor.svg that {IGNORE} hides from git, and no {PATCH}. Move it '
                         'out of the folder and run the command again; what is yours in it goes in after that')
    found = differs.build(bundle, of, client)
    out.append(f'{bundle.map}: {len(found["places"])} places differ from {key}')
    if not is_one(bundle):
        out += start(bundle, of, found, client)
    return out


def start(bundle, of, found, client=None):
    """An alternate's first files: an empty patch, the original's trim and its names without the exits, all as they are on
    origin/master. The roles that have nothing to change are recorded as done. The patch comes last: without it the next setup
    starts again. Returns [lines]."""
    from . import notes as N
    from .sandbox import exits_doc
    have = N.on_main(of)
    lacks = [n for n in (*FILES, 'labels.json', 'trim.json', 'map.svg') if n not in have]
    if lacks or PATCH in have:
        raise SystemExit(f'{bundle.map}: its original {of.map} is not finished on {N.MAIN}: no {", ".join(lacks) or "files of its own"}')
    copy = lambda n: blob(bundle, have[n], n, of.map)
    atomic_write(_path(bundle, IGNORE), ''.join(f'/{n}\n' for n in (*FILES, BUILT)))      # first: git never sees the files
    labels = json.loads(copy('labels.json'))
    # a name that an editor placed or removed on the original: an ordinary one here, or none (SPEC 50)
    labels['labels'] = byhand.unmarked(x for x in labels['labels'] if x.get('type') != 'exit')
    labels.pop(byhand.REMOVED, None)
    mine = _read(_path(bundle, 'labels.json'))
    if mine and byhand.left('labels.json', mine) == mine:          # what a `fresh` left of this map's own
        mine = json.loads(mine)
        kept = {**labels.get(G.KEY, {}), **(mine.get(G.KEY) or {})} if isinstance(mine, dict) else {}
        atomic_write(_path(bundle, 'labels.json'), json_text(byhand.keep({**mine, G.KEY: kept} if kept else mine, labels)[0]))
    for n, data in (('labels.json', json_text(labels)), ('trim.json', copy('trim.json'))):
        if not os.path.exists(_path(bundle, n)):  # else somebody made one for this map
            atomic_write(_path(bundle, n), data)
    trim = _read(_path(bundle, 'trim.json'))
    sources = {n: have[n] for n in (*FILES, 'labels.json')}
    files = {n: P.layout(from_git(bundle, sources[n], n, of.map)) for n in FILES}
    out, done = [], []
    if _shows_all(bundle, json.loads(trim), client, out):
        done.append('surveyor')
        if not any(p['ground'] or p['exits'] or p.get('cut') for p in found['places']):
            done.append('cartographer')
            if not found['places'] and not exits_doc(bundle, bundle.repo)['exits']:
                done.append('decorator')
    text = _text(bundle, of.map, sources, files)
    with _lock(bundle):
        if any(os.path.exists(_path(bundle, n)) for n in (PATCH, BUILT, *FILES)):      # an editor may have worked on them since
            raise SystemExit(f'{bundle.map}: another setup made its files meanwhile. They stay: run the command again')
        atomic_write(_path(bundle, BUILT), text)
        for n in FILES:
            atomic_write(_path(bundle, n), files[n])
        for role in done:
            N.record_run(bundle, role, f'nothing to change: as in {of.map}')
        atomic_write(_path(bundle, PATCH), text)
    out.append(f'{bundle.map}: starts from {of.map}; nothing to change for: {", ".join(done) or "no role"}')
    return out


def _shows_all(bundle, trim, client, out):
    """Whether the original's trim passes the surveyor's check here too; it is then replayed, as agent-out does."""
    from . import extract
    kept = {}
    try:
        _, report, _ = extract.cover_all(bundle, client, trim=trim, keep=kept)
        if report['passed']:
            extract.build(bundle, client, measured=kept)
            return True
        out.append(f'{bundle.map}: the original\'s trim shows {report["overall"]["visible_share"]:.3f} of the floor here: the surveyor corrects it')
    except (Exception, SystemExit) as e:          # an operation names an object this zone does not have, say
        out.append(f'{bundle.map}: the original\'s trim does not work here ({e or type(e).__name__}): the surveyor corrects it')
    return False


def main(argv):
    """`mapgen build` and `mapgen patch`."""
    p = argparse.ArgumentParser(prog=f'mapgen {argv[0]}', description={
        'build': 'Build drawing.svg and decor.svg of an alternate from its original and alternate.patch.',
        'patch': 'Put the edited drawing.svg and decor.svg of an alternate into alternate.patch.'}[argv[0]])
    p.add_argument('maps', nargs='+', help='alternates: 82, 9/3')
    if argv[0] == 'build':
        p.add_argument('--force', action='store_true', help='also over an edited file, which goes to the run folder')
    else:
        p.add_argument('--update', action='store_true', help='bring in what the original changed on origin/master since')
    a = p.parse_args(argv[1:])
    from .bundle import Bundle
    for m in a.maps:
        try:
            b = Bundle(m)
        except zonefile.NoMap as e:
            raise SystemExit(str(e)) from None
        if not is_one(b):
            raise SystemExit(f'{b.map} has no {PATCH}: it is no alternate, or no run of it has begun')
        if argv[0] == 'patch' and a.update:
            from . import late
            print('\n'.join(late.update(b)))
            continue
        print('\n'.join(ready(b, keep=argv[0] == 'patch', force=argv[0] == 'build' and a.force) or
                        [f'{b.map}: the files are as {PATCH} has them']))
    return 0
