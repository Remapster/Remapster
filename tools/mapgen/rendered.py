"""What a finished map is composed from, and which maps a change on master touches (SPEC 48). Our own code.

COMPOSED and BESIDE are the one list of the files in a map's folder that compose reads; `made.py` takes its part from here, and
`test_rendered.py` holds the list against what compose opens. Files that feed more than one map are looked into, and count only for
the maps they change:

- zones/<zone>/zone.json: the finished maps whose title or floor indicator it changes (`in_title`). Its other fields, such as the type,
  are for setup, and a map that is drawn keeps what it was drawn as. A map line by hand in title.json stays, whatever the number is.
  It also counts for the maps of other zones whose exits show a number it changes (`at_exits`), and so do a zone's
  exits.generated.json for its own maps.
- zones/<zone>/jumps.json: the finished maps of the zone with an end of a jump that is new, gone or another (jumps.py).
- zones/world.json: the finished maps of a zone whose `theme` changed. Its names are for the tools; the labels have theirs as text.
- an original's drawing, decor, labels and feedback: its alternates too (SPEC 46), by the marks `alternate_of` in the zone.json files.

**The editors' feedback** (<role>.feedback.json) is not drawn, but it asks for another map, so it counts too: a remark that is new, gone
or says something else. What a run writes down about feedback is in other files.

What all maps share (assets/, the code) is no map's file, and counts for none. Only the standard library is used here and in
mapqueue.py: the workflow runs them with nothing installed.
"""
import fnmatch
import json
import re
import subprocess
from typing import NamedTuple

from . import mapnumbers as MN

COMPOSED = ('drawing.svg', 'decor.svg', 'labels.json', 'title.json', 'compass.json', 'signs.json', 'heightmap.L*.webp', 'heightmap.L*.json',
            'heightmap.unreached*.webp', 'heightmap.unreached.json')
# also read: the map itself (what an editor drew in it stays), an alternate's drawing, the frame, the exits and names, what is hidden
BESIDE = ('map.svg', 'alternate.patch', 'frame.json', 'ornaments.json', 'settings.json')
FILES = COMPOSED + BESIDE
# compose opens it too, but only to say what is missing on the map: nothing on the map comes from it
CHECKED = ('walkable.geojson',)
FEEDBACK = '*.feedback.json'
FROM_ORIGINAL = ('drawing.svg', 'decor.svg', 'labels.json', FEEDBACK)
PICTURE = 'renders/map.webp'
RUN = 'mapgen-artifacts/run.json'           # each run of a map writes it anew, and nothing else does (artifacts.py)
WORLD = 'zones/world.json'
JUMPS = 'jumps.json'                        # of a zone (jumps.py)
MAP_FILE = re.compile(r'zones/(\d+)/(\d+)/(.+)')
ZONE_FILE = re.compile(r'zones/(\d+)/zone\.json')
EXITS_FILE = re.compile(rf'zones/(\d+)/{re.escape(MN.EXITS)}')
JUMPS_FILE = re.compile(rf'zones/(\d+)/{re.escape(JUMPS)}')
ORIGINAL = re.compile(r'(\d+)(?:/(\d+))?')
NOT_DRAWN = ('same_as', 'part_of', 'empty')      # zonefile.MARKS, which needs numpy


class Reason(NamedTuple):
    """Why a map is touched: a file that changed, and for an alternate the original whose file it is."""
    path: str
    original: str | None = None


def _is(name, patterns):
    return any(fnmatch.fnmatchcase(name, p) for p in patterns)


def is_input(path):
    """Whether a path is one that `touched` can name."""
    m = MAP_FILE.fullmatch(path)
    return bool(m and _is(m[3], (*FILES, FEEDBACK)) or ZONE_FILE.fullmatch(path) or EXITS_FILE.fullmatch(path) or JUMPS_FILE.fullmatch(path) or path == WORLD)


def key_order(key):
    return tuple(map(int, key.split('/')))


class Repo:
    """A git repository, read at any commit without a checkout."""
    def __init__(self, folder='.'):
        self.folder, self._trees = folder, {}

    def git(self, *args, check=True):
        p = subprocess.run(['git', '-C', self.folder, *args], capture_output=True, text=True, encoding='utf-8', errors='replace',
                           stdin=subprocess.DEVNULL)
        if p.returncode and check:
            raise RuntimeError(f'git {args[0]} failed: {p.stderr.strip()}')
        return None if p.returncode else p.stdout

    def commit(self, name):
        """The hash of a commit that is here, else None: also for the zeros of a push without a `before`."""
        if not name or not name.strip('0'):
            return None
        return (self.git('rev-parse', '-q', '--verify', f'{name}^{{commit}}', check=False) or '').strip() or None

    def changed(self, a, b):
        """{path under zones/: A, M or D} from commit a (None: from nothing) to b."""
        if a is None:
            return dict.fromkeys(self.tree(b), 'A')
        got = self.git('diff', '--name-status', '--no-renames', '-z', a, b, '--', 'zones').split('\0')
        return {path: how[0] for how, path in zip(got[::2], got[1::2])}

    def tree(self, at):
        """The paths under zones/ at a commit."""
        if at is None:
            return frozenset()
        if at not in self._trees:
            self._trees[at] = frozenset(x for x in self.git('ls-tree', '-r', '-z', '--name-only', at, '--', 'zones/').split('\0') if x)
        return self._trees[at]

    def text(self, at, path):
        return self.git('cat-file', 'blob', f'{at}:{path}') if path in self.tree(at) else None

    def doc(self, at, path):
        """A JSON file at a commit; None when it is not there or cannot be read."""
        try:
            got = json.loads(self.text(at, path) or 'null')
        except ValueError:
            return None
        return got if isinstance(got, dict) else None

    def zone(self, at, zone):
        return self.doc(at, f'zones/{zone}/zone.json')

    def has(self, at, key):
        return any(p.startswith(f'zones/{key}/') for p in self.tree(at))

    def finished(self, at):
        """The maps with a map.svg."""
        return {f'{m[1]}/{m[2]}' for p in self.tree(at) if (m := MAP_FILE.fullmatch(p)) and m[3] == 'map.svg'}

    def drawn_here(self, at, key):
        """Whether there is such a map to draw: it has a folder, and zone.json, where there is one, does not say it is drawn elsewhere."""
        zone, mid = key.split('/')
        doc = self.zone(at, zone)
        entry = next((m for m in doc.get('maps', []) if str(m.get('id')) == mid), None) if doc else {}
        return self.has(at, key) and entry is not None and not any(entry.get(k) for k in NOT_DRAWN)

    def originals(self, at):
        """{alternate: its original}, by the marks `alternate_of` in the zone.json files at a commit: the one list of them there is."""
        out = {}
        for line in (self.git('grep', '-l', '-F', '"alternate_of"', at, '--', 'zones/*/zone.json', check=False) or '').split('\n'):
            m = ZONE_FILE.fullmatch(line.partition(':')[2])
            for x in (self.zone(at, m[1]) or {}).get('maps', []) if m else ():
                of = ORIGINAL.fullmatch(str(x.get('alternate_of') or ''))
                if of:                            # only a zone: its one map
                    ids = [of[2]] if of[2] else [y.get('id') for y in (self.zone(at, of[1]) or {}).get('maps', [])
                                                 if not any(y.get(k) for k in NOT_DRAWN)][:1]
                    out |= {f'{m[1]}/{x.get("id")}': f'{of[1]}/{i}' for i in ids}
        return out


def in_title(doc, mid, by_hand=False):
    """What the title of a map takes from its zone.json: the names, the map's number and the levels (title.texts, levels.of).
    A zone.json from before the numbers players see (2026-12-28) had Remapster's in the title. `by_hand`: the map line is an
    editor's, so the number and the map's own name are not in it."""
    maps = [m for m in (doc or {}).get('maps', []) if not any(m.get(k) for k in NOT_DRAWN)]
    own = next((m for m in maps if str(m.get('id')) == mid), None)
    if own is None:
        return None
    levels = [m.get('level') for m in maps]
    several = len(maps) > 1
    return (doc.get('name'), several and not by_hand and (own.get(MN.FIELD, own.get('remapster')), own.get('name')),
            (own.get('level'), max(levels)) if all(type(x) is int for x in levels) and max(levels) else None)


def at_exits(repo, at, key):
    """{zone line: the number at the exit} of a map at a commit (mapnumbers.targets)."""
    zone, mid = key.split('/')
    exits = (repo.doc(at, f'zones/{zone}/{MN.EXITS}') or {}).get('exits', [])
    return {line: n for lines, _, n, _ in MN.targets(int(mid), exits, lambda z: repo.zone(at, z)) for line in lines}


def numbers(doc):
    """{map: its number} of a zone.json."""
    return {m['id']: MN.of(doc, m['id']) for m in (doc or {}).get('maps', [])}


def jumps(doc, mid):
    """What a map shows of a jumps.json: each jump with an end on it. Their order and other fields, such as a note, draw nothing."""
    out = []
    for j in (doc or {}).get('jumps') or ():
        ends = j.get('ends') if isinstance(j, dict) else None
        if isinstance(ends, list) and any(isinstance(e, dict) and str(e.get('map')) == mid for e in ends):
            out.append(json.dumps([[isinstance(e, dict) and (e.get('map'), e.get('at'), str(e.get('map')) == mid and e.get('key') is True) for e in ends],
                                   j.get('bend')]))
    return sorted(out)


def remarks(doc):
    """{id: what it says} of a feedback file: who wrote a remark, and when, changes no map."""
    return {str(x.get('id')): {k: v for k, v in x.items() if k not in ('by', 'at')} for x in (doc or {}).get('remarks', []) if isinstance(x, dict)}


def themes(doc):
    """{zone: its theme} of zones/world.json, for the zones that have one."""
    out = {}

    def walk(nodes):
        for n in nodes:
            if n.get('theme'):
                out[str(n.get('zone'))] = n['theme']
            walk(n.get('children', ()))
    for part in ('regions', 'other'):
        walk((doc or {}).get(part, ()))
    return out


def touched(repo, a, b):
    """{map: {Reason}} for what a finished map is composed from, or what the editors want of it, and that differs between two commits."""
    changed, out = repo.changed(a, b), {}

    def add(key, *reason):
        out.setdefault(key, set()).add(Reason(*reason))
    parents = {}                                # {map: its changed files that count for its alternates too}
    finished = repo.finished(b)
    for path in changed:
        m, z = MAP_FILE.fullmatch(path), ZONE_FILE.fullmatch(path)
        if m:
            key, said = f'{m[1]}/{m[2]}', _is(m[3], (FEEDBACK,))
            if said and (key not in finished or remarks(repo.doc(a, path)) == remarks(repo.doc(b, path))):
                continue                          # the first run of a map reads its feedback anyway
            if said or _is(m[3], FILES):
                add(key, path)
            if _is(m[3], FROM_ORIGINAL):
                parents.setdefault(key, []).append(path)
        elif z:
            was, now = repo.zone(a, z[1]), repo.zone(b, z[1])
            for key in finished:
                zone, mid = key.split('/')
                if zone != z[1] or in_title(was, mid) == in_title(now, mid):
                    continue
                title = repo.doc(b, f'zones/{key}/title.json') or {}
                if not (title.get('by_hand') or {}).get('line') or in_title(was, mid, True) != in_title(now, mid, True):
                    add(key, path)
        elif j := JUMPS_FILE.fullmatch(path):
            was, now = repo.doc(a, path), repo.doc(b, path)
            for key in finished:
                zone, mid = key.split('/')
                if zone == j[1] and jumps(was, mid) != jumps(now, mid):
                    add(key, path)
        elif path == WORLD:
            was, now = themes(repo.doc(a, WORLD)), themes(repo.doc(b, WORLD))
            for key in finished:
                if was.get(key.split('/')[0]) != now.get(key.split('/')[0]):
                    add(key, path)
    # the second lines at the exits: of the zones whose exits changed, and of those with an exit to a zone whose numbers did
    exits = {m[1]: p for p in changed if (m := EXITS_FILE.fullmatch(p))}
    news = {m[1]: p for p in changed if (m := ZONE_FILE.fullmatch(p)) and numbers(repo.zone(a, m[1])) != numbers(repo.zone(b, m[1]))}
    for zone in sorted({key.split('/')[0] for key in finished}) if exits or news else ():
        doc = repo.doc(b, f'zones/{zone}/{MN.EXITS}') or {}
        why = [exits[zone]] if zone in exits else []
        why += [news[z] for z in sorted({str((e.get('to') or {}).get('zone')) for e in doc.get('exits', [])} & set(news))]
        for key in (k for k in finished if why and k.split('/')[0] == zone):
            if at_exits(repo, a, key) != at_exits(repo, b, key):
                for path in why:
                    add(key, path)
    for key, of in repo.originals(b).items() if parents else ():
        for path in parents.get(of, ()) if key in finished else ():
            add(key, path, of)
    return out


def remade(repo, a, b, file=PICTURE):
    """The maps whose picture, or other `file`, is another one, or new, at b."""
    return {f'{m[1]}/{m[2]}' for p, how in repo.changed(a, b).items()
            if how != 'D' and (m := MAP_FILE.fullmatch(p)) and m[3] == file}
