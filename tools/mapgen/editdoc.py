"""The state of the map editor (`mg edit`): a map's files as one document, and back (docs/mapgen/EDITOR.md). No HTTP in it.

    read(bundle)                   -> (state, files): what the page edits, and the hash of each file it came from
    save(bundle, state, base)      writes the files of a state; Behind when one of them is no longer as the base has it
    rebase(state, base, now)       a person's changes brought onto files that changed meanwhile

The files are written so that git shows what a person changed and nothing else. labels.json has several layouts (the indent, sorted
keys or not, a line end at the end): `rewrite` finds the one that gives the old file and keeps it. The page's JavaScript turns 15.0
into 15, so a value that is equal keeps the form that the file has (`as_was`).

PARTS says which file holds which keys of the state; editremarks.py, editdecor.py and editmarkers.py are the parts with a file of their own. A key
that no part has goes through drafts and rebase as it is, and is not saved.

Drafts are what a person changed and has not saved, one file per map in build/edit/drafts/. None is ever deleted when it is put away:
the last OLD of each map are in drafts/old/.
"""
import copy
import glob
import hashlib
import json
import os
import re
import subprocess
import tempfile
import threading
import time
from types import SimpleNamespace

from . import alternate, compass, editdecor, editmarkers, editremarks, osys, zonefile
from . import glow as G
from . import signs as S
from . import title as T
from .bundle import Bundle
from .imgio import atomic_write, json_text

FOLDER = 'build/edit'                       # of the checkout, whatever workDir says: two checkouts never share a draft
OLD = 20                                    # drafts of a map that are kept after they were saved or dropped
FROM = '_from'                              # on an entry that compose would draw by itself: where it is from
MARK = 'by_hand'
FORMATS = [{'indent': i, 'sort_keys': s, 'ensure_ascii': a} for a in (False, True) for s in (True, False) for i in (2, 1, 4, None)]


class Wrong(Exception):
    """What a person has to be told, as a sentence."""


class Behind(Wrong):
    """Files that are no longer as the changes began from them."""
    def __init__(self, files):
        super().__init__(f'{" and ".join(files)} changed since you began. Nothing was saved, and your changes are still there.')
        self.files = files


def folder(repo, *parts):
    return os.path.join(repo, *FOLDER.split('/'), *parts)


def flat(key):
    """'230-0' of '230/0': a map's name in a file name."""
    return key.replace('/', '-')


def stamp():
    return time.strftime('%Y-%m-%dT%H:%M:%S')


# ---- files as they were ---------------------------------------------------------------------------------------------------

def data_of(path):
    """A file's bytes, None when it is not there. Windows refuses to open a file in the moment in which it is replaced: then again."""
    for left in reversed(range(20)):
        try:
            with open(path, 'rb') as fh:
                return fh.read()
        except FileNotFoundError:
            return None
        except PermissionError:
            if not left:
                raise
            time.sleep(.05)


def sha(data):
    return None if data is None else hashlib.sha256(data).hexdigest()[:16]


def parsed(name, data):
    try:
        return json.loads(data)
    except ValueError as e:
        raise Wrong(f'{name} cannot be read: {e}') from None


def as_was(old, new):
    """`new` with every value that equals the old one in the old one's form (15.0 for 15), and the keys in the old order."""
    if isinstance(old, dict) and isinstance(new, dict):
        return {**{k: as_was(old[k], new[k]) for k in old if k in new}, **{k: v for k, v in new.items() if k not in old}}
    if isinstance(old, list) and isinstance(new, list):
        return [as_was(a, b) for a, b in zip(old, new)] + new[len(old):]
    return old if type(old) is not bool and type(new) is not bool and old == new else new


def rewrite(data, doc):
    """The bytes of a changed document in the layout of the old file's bytes `data` (None: a new file). One that is laid out by hand
    gets the layout of the tools when something in it changed."""
    if data is None:
        return json_text(doc).encode('utf-8')
    old = json.loads(data)
    if json.dumps(old) == json.dumps(doc):
        return data
    ends = data[len(data.rstrip()):]
    for how in FORMATS:
        if json.dumps(old, **how).encode('utf-8') + ends == data:
            return json.dumps(doc, **how).encode('utf-8') + ends
    return (json.dumps(doc, indent=2, ensure_ascii=False) + '\n').encode('utf-8')


# ---- the parts of a state -------------------------------------------------------------------------------------------------

def exits_of(bundle, labels):
    """The exit labels that compose draws on a map by itself, beyond those of labels.json (a dict), each marked with FROM."""
    from . import compose, sandbox
    doc = sandbox.exits_doc(bundle, bundle.repo)
    if not doc['exits'] and not doc.get('names'):
        return []
    got, added = compose.exit_labels(labels, sandbox._px_exits(doc, bundle.frame(), bundle.repo))
    return [{**e, FROM: 'exits'} for e in got['labels'] if e.get('id') in added]


class Labels:
    """labels.json: `labels`, `removed`, and `glow`, that of all of a kind on the map (glow.py)."""
    files, keys = ('labels.json',), ('labels', 'removed', G.KEY)

    @staticmethod
    def load(bundle, data):
        doc = parsed('labels.json', data['labels.json']) if data['labels.json'] else {}
        labels, removed = doc.get('labels', []), doc.get('removed', [])
        gone = {e.get('id') for e in removed}
        return {'labels': labels + [e for e in exits_of(bundle, {'labels': labels}) if e['id'] not in gone], 'removed': removed,
                G.KEY: doc.get(G.KEY) or {}}

    @staticmethod
    def save(bundle, data, state):
        if 'labels' not in state:
            return {}
        old = parsed('labels.json', data['labels.json']) if data['labels.json'] else {'labels': [], 'units': 'px'}
        was, was_gone = ({e['id']: e for e in old.get(k, []) if 'id' in e} for k in ('labels', 'removed'))
        mine, git = [e for e in state.get('labels', []) if FROM not in e], None
        gone = [{k: v for k, v in e.items() if k != FROM} for e in state.get('removed', [])]
        _check(mine + gone)
        kinds = {k: v for k, v in (state.get(G.KEY, old.get(G.KEY)) or {}).items() if v}
        for k, v in kinds.items():
            if wrong := G.problems(v, f'the glow of {k}', share=False):
                raise Wrong(wrong[0])
        if data['labels.json'] is None and not mine + gone and not kinds:
            return {}
        labels = []
        for e in mine:
            before = was.get(e['id'])
            if before is None or e != before:
                git = _in_git(bundle) if git is None else git
                e = git[e['id']] if e == git.get(e['id']) else as_was(before or was_gone.get(e['id'], {}), {**e, MARK: True})
            labels.append(before if e == before else e)
        doc = {**old, 'labels': labels, 'removed': [as_was(was_gone.get(e['id']) or was.get(e['id'], {}), e) for e in gone],
               G.KEY: as_was(old.get(G.KEY) or {}, kinds)}
        for k in ('removed', G.KEY):
            if not doc[k]:
                del doc[k]
        return {'labels.json': rewrite(data['labels.json'], doc)}


def _in_git(bundle):
    """{id: label} of labels.json as it was committed: a label that is again as there was not changed by anybody."""
    p = subprocess.run(['git', '-C', bundle.repo, 'show', f'HEAD:zones/{bundle.map}/labels.json'], capture_output=True, stdin=subprocess.DEVNULL)
    try:
        return {e['id']: e for e in json.loads(p.stdout)['labels']} if p.returncode == 0 else {}
    except (ValueError, KeyError, TypeError):
        return {}


def _check(entries):
    """Wrong when the entries cannot be a labels.json: every one needs an id of its own, a type and a place."""
    seen = set()
    for e in entries:
        if not isinstance(e, dict) or not isinstance(e.get('id'), str) or not e['id'] or not isinstance(e.get('type'), str) or \
                not isinstance(e.get('anchor'), dict) or not isinstance(e.get('label'), dict):
            raise Wrong(f'A label is not complete: {json.dumps(e)[:120]}')
        if e['id'] in seen:
            raise Wrong(f'Two labels have the id {e["id"]}.')
        seen.add(e['id'])


class Ornament:
    """title.json or compass.json: `by_hand` is the key of the state."""
    def __init__(self, key, module):
        self.key, self.module, self.read, self.keys, self.files = key, module, module.read, (key,), (module.FILE,)

    def load(self, bundle, data):
        data = data[self.files[0]]
        return {} if data is None else {self.key: parsed(self.files[0], data).get('by_hand', {})}

    def save(self, bundle, data, state):
        name, hand = self.files[0], state.get(self.key)
        if data[name] is None:
            if hand:
                raise Wrong(f'This map has no {name}, so its {self.key} cannot be changed.')
            return {}
        if hand is None:
            return {}
        doc = parsed(name, data[name])
        new = rewrite(data[name], {**doc, 'generated': self.automatic(bundle, doc, hand), 'by_hand': as_was(doc.get('by_hand', {}), hand)})
        with tempfile.TemporaryDirectory() as tmp:     # compose's own reader says what is wrong with it, before it is there
            with open(os.path.join(tmp, name), 'wb') as fh:
                fh.write(new)
            try:
                self.read(SimpleNamespace(zone=tmp))
            except SystemExit as e:
                raise Wrong(str(e).replace(tmp + os.sep, '')) from None
        return {name: new}


    def automatic(self, bundle, doc, hand):
        """`generated` of the file `doc` when `hand` is its by_hand. `mg title` writes the place and size by hand there too, so without
        them they are worked out anew."""
        was, got = doc.get('by_hand', {}), doc.get('generated', {})
        if any(k in was and k not in hand and got.get(k) == was[k] for k in ('at', 'place', 'size')):
            return self.module.work_out(bundle, bundle.repo, hand=hand)[0]['generated']
        return got


class Signs(Ornament):
    """signs.json: `by_hand` is the key of the state, {"signs": {id: {...}}, "box": {...}}, each only when something is in it."""
    def __init__(self):
        super().__init__('signs', S)

    def load(self, bundle, data):
        got = super().load(bundle, data)
        return {k: _said(v) for k, v in got.items()}

    def save(self, bundle, data, state):
        name, hand = self.files[0], state.get(self.key)
        if data[name] is not None and hand is not None and _said(parsed(name, data[name]).get('by_hand', {})) == _said(hand):
            return {}
        return super().save(bundle, data, {**state, **({self.key: _said(hand)} if hand is not None else {})})

    def automatic(self, bundle, doc, hand):
        """The step writes the size and lines of a box by hand into `generated` too, and until 2026-12-31 its place. The signs there are always its own."""
        was, now, got = doc.get('by_hand', {}).get('box') or {}, hand.get('box') or {}, doc.get('generated', {})
        if any(k in was and k not in now and (got.get('box') or {}).get(k) == was[k] for k in ('at', 'size', 'lines')):
            return {**got, 'box': S.work_out(bundle, bundle.repo, hand=hand)[0]['generated'].get('box', got['box'])}
        return got


def _said(hand):
    """The by_hand of signs.json without what is empty; as it is when it has another form, for signs.read to name."""
    if not isinstance(hand, dict) or not isinstance(hand.get('signs', {}), dict):
        return hand
    out = {**hand, 'signs': {i: v for i, v in hand.get('signs', {}).items() if v != {}}}
    return {k: v for k, v in out.items() if v != {}}


# Each has `files`, `keys`, load(bundle, {file: its bytes or None}) -> its keys, and save(bundle, the same, state) -> {file: new bytes}
SIGNS = Signs()
PARTS = [Labels, Ornament('title', T), Ornament('compass', compass), SIGNS, editremarks, editdecor, editmarkers]


def path_of(bundle, name):
    """Where a file of PARTS is: in the map's folder, but for the markers, which all maps of a zone share."""
    return editmarkers.path(bundle) if name == editmarkers.FILE else os.path.normpath(os.path.join(bundle.zone, name))


def _data(bundle):
    return {n: data_of(path_of(bundle, n)) for part in PARTS for n in part.files}


def _hash(bundle, name, data):
    return sha(editmarkers.own(bundle, data) if name == editmarkers.FILE else data)


def hashes(bundle):
    return {n: _hash(bundle, n, d) for n, d in _data(bundle).items()}


def read(bundle):
    """{"files": {name: hash or None}, "state": the state}: a Base (EDITOR.md) of the map's files as they are."""
    data, state = _data(bundle), {}
    for part in PARTS:
        state.update(part.load(bundle, data))
    return {'files': {n: _hash(bundle, n, d) for n, d in data.items()}, 'state': state}


def generated(bundle):
    """{title, compass}: what the tools work out for them without anything by hand, where there is a file."""
    out = {}
    for part in PARTS:
        if type(part) is Ornament:
            data = data_of(os.path.join(bundle.zone, part.files[0]))
            if data:
                out[part.key] = part.automatic(bundle, parsed(part.files[0], data), {})
    return out


def behind(bundle, base):
    """The files that are not as the base has them. One that the base does not name counts as it was not there, but for the
    markers: a draft from before the editor had them says nothing of them."""
    was = (base or {}).get('files') or {}
    return [n for n, h in hashes(bundle).items() if h != was.get(n) and (n in was or n != editmarkers.FILE)]


def lock(bundle):
    """One save at a time of a map, of this server or another process."""
    return osys.lock(folder(bundle.repo, 'locks', flat(bundle.map)))


def save(bundle, state, base):
    """Write the files that the state changes. Returns their names. Behind, with nothing written, when the files are not the base's."""
    with lock(bundle), osys.lock(folder(bundle.repo, 'locks', 'markers')):       # a file of the markers is that of several maps
        try:
            alternate.ready(bundle)               # first: a pull may have brought another patch, and what it stops at is said before a write
            late = behind(bundle, base)
            if late:
                raise Behind(late)
            data, new = _data(bundle), {}
            for part in PARTS:
                new.update(part.save(bundle, data, state))
            new = {n: d for n, d in new.items() if d != data.get(n)}
            for n, d in new.items():
                atomic_write(path_of(bundle, n), d)
            alternate.ready(bundle)               # an alternate's drawing.svg and decor.svg are in git as its patch
        except SystemExit as e:
            raise Wrong(str(e)) from None
        return list(new)


# ---- a draft on changed files ----------------------------------------------------------------------------------------------

def _plain(e):
    """An entry without the marks that say who has it."""
    return None if e is None else {k: v for k, v in e.items() if k not in (FROM, MARK)}


def _placed(state):
    """{id: (where, entry)} of the labels and the removed ones."""
    return {e.get('id'): (k, e) for k in ('removed', 'labels') for e in state.get(k, [])}


def _three(base, mine, now, same):
    """(what counts of one thing that a person and the files may have changed, whether both did). None: it is not there."""
    if same(mine, now) or same(mine, base):
        return now, False
    return mine, not same(now, base)


def _key(x):
    """What tells a thing from the others of its list. Two roles may each have a remark of the same id."""
    return x.get('role'), x['id']


def _ids(*lists):
    """Whether these are lists of things with an id of their own, so that each can count for itself."""
    return all(isinstance(xs, list) and all(isinstance(x, dict) and isinstance(x.get('id'), str) for x in xs) and
               len({_key(x) for x in xs}) == len(xs) for xs in lists)


def _merged(was, mine, new, same, where=lambda x: None):
    """([what counts], [ids that both changed]) of three {id: thing}: in the files' order and then what the person added, or in the
    person's order when the person changed that. `where`: which list a thing is in, of several in one."""
    out, both = [], []
    stay = {i for i in mine if i in was and where(mine[i]) == where(was[i])}
    moved = [i for i in mine if i in stay] != [i for i in was if i in stay]
    for i in dict.fromkeys([*mine, *new, *was] if moved else [*new, *mine, *was]):
        got, clash = _three(was.get(i), mine.get(i), new.get(i), same)
        both += [i] if clash else []
        out += [got] if got is not None else []
    return out, both


def _merge(name, was, mine, new):
    """As `_three`, of one key of the state, with the names of what both changed: things with ids one by one, also when a key has
    several lists of them (`decor`), and anything else as a whole."""
    three = was, mine, new
    if name == 'markers':
        return editmarkers.merge(*three)
    if any(three) and _ids(*(x or [] for x in three)):
        got, both = _merged(*({_key(x): x for x in xs or []} for xs in three), lambda a, b: a == b)
        return got, [f'{role}:{i}' if role else i for role, i in both]
    if any(three) and all(isinstance(x or {}, dict) and _ids(*(x or {}).values()) for x in three):
        got = {k: _merge(k, *((x or {}).get(k) for x in three)) for k in dict.fromkeys(k for x in (new, mine) for k in x or {})}
        out = {k: v for k, (v, _) in got.items() if v is not None}
        if 'removed' in out:                      # what one side removed and the other changed is there
            out['removed'] = [x for x in out['removed'] if not any(x['id'] == y['id'] for k, v in out.items() if k != 'removed' for y in v)]
        return out, list(dict.fromkeys(i for _, both in got.values() for i in both))
    if name == S.FILE.partition('.')[0]:          # each sign for itself, and the box
        flat_ = [{**{('signs', i): v for i, v in ((x or {}).get('signs') or {}).items()}, **({('box', 'box'): x['box']} if (x or {}).get('box') else {})} for x in three]
        got = {k: _three(*(x.get(k) for x in flat_), lambda a, b: a == b) for k in dict.fromkeys(k for x in (flat_[2], flat_[1]) for k in x)}
        signs, box = {i: v for (of, i), (v, _) in got.items() if of == 'signs' and v}, got.get(('box', 'box'), (None,))[0]
        out = {**({'signs': signs} if signs else {}), **({'box': box} if box else {})}
        return out if any(x is not None for x in three) else None, [f'{name}.{i}' for (_, i), (_, clash) in got.items() if clash]
    if name == G.KEY:                             # each kind for itself
        got = {k: _three(*((x or {}).get(k) for x in three), lambda a, b: a == b) for k in dict.fromkeys(k for x in (new, mine) for k in x or {})}
        return {k: v for k, (v, _) in got.items() if v}, [f'{name}.{k}' for k, (_, clash) in got.items() if clash]
    got, clash = _three(*three, lambda a, b: a == b)
    return got, [name] if clash else []


def rebase(state, base, now):
    """(the person's `state` on the state `now` of the files, [what both changed]). `base` is the state that the person began from.
    What the person changed stays; what only the files changed is taken. A label counts as one thing, by its id, and so does each
    entry of another list whose entries have one. A key that `state` does not have was not changed."""
    out, mine = {}, {**base, **state}
    same = lambda a, b: (a and a[0]) == (b and b[0]) and _plain(a and a[1]) == _plain(b and b[1])
    placed, both = _merged(_placed(base), _placed(mine), _placed(now), same, lambda x: x[0])
    for k in dict.fromkeys([*now, *mine]):
        if k in ('labels', 'removed'):            # those of compose last, as `read` has them
            out[k] = sorted((e for where, e in placed if where == k), key=lambda e: FROM in e)
            continue
        got, clash = _merge(k, *(x.get(k) for x in (base, mine, now)))
        both += clash
        if got is not None:
            out[k] = editremarks.in_order(got) if k == 'remarks' else got
    return copy.deepcopy(out), both


# ---- drafts -----------------------------------------------------------------------------------------------------------------

def _draft(bundle):
    return folder(bundle.repo, 'drafts', flat(bundle.map) + '.json')


UNREADABLE = '.unreadable'                  # after the name of a draft that is damaged
LOCK = threading.RLock()                    # one draft at a time is written, moved or read
SEEN = {}                                   # {(draft's path, window): the number of the last it sent}


class Elsewhere(Exception):
    """Another window wrote the map's draft since this one loaded it. `rev`: of that draft."""

    def __init__(self, rev):
        super().__init__('This map is also open in another window, and that one has newer changes.')
        self.rev = rev


def draft(bundle):
    """The map's draft, None without one."""
    with LOCK:
        data = data_of(_draft(bundle))
        try:
            return None if data is None else json.loads(data)
        except ValueError:                        # not ours: it stays where it is, under another name
            osys.replace(_draft(bundle), _draft(bundle) + UNREADABLE)
            return None


def unreadable(bundle):
    """A sentence when a draft of the map was damaged, else None."""
    p = _draft(bundle) + UNREADABLE
    return f'An earlier draft of this map cannot be read. It is kept as {p}' if os.path.exists(p) else None


def problems(bundle):
    """What a person has to know of the map's files, as sentences."""
    return [*filter(None, [unreadable(bundle)]), *editremarks.problems(_data(bundle))]


def rev(got):
    """Which writing of a draft this is, by window and number; None without a draft, and of one that no window signed."""
    return f'{got["by"]}:{got["n"]}' if got and got.get('by') else None


def _late(bundle, by, n):
    """Whether the window `by` sent something newer of this map than its `n`: requests can overtake each other when a page closes."""
    if not by or not isinstance(n, (int, float)):
        return False
    key = _draft(bundle), by
    late = n < SEEN.get(key, n)
    SEEN[key] = max(n, SEEN.get(key, n))
    return late


def _others(there, by, over):
    """Whether the draft `there` is another window's than `by`, and not the one (`over`, its `rev`) that `by` began from."""
    return bool(by and there and there.get('by') not in (None, by) and rev(there) != over)


def keep_draft(bundle, state, base, by=None, n=None, over=None):
    """Keep what a person changed. Returns the time. `by`: the window it comes from, `n`: its number there; an older one than the last
    changes nothing. `over`: the `rev` of the draft that the window began from. Elsewhere when another window's draft is there."""
    with LOCK:
        if _late(bundle, by, n):
            return stamp()
        there = draft(bundle)
        if _others(there, by, over):
            raise Elsewhere(rev(there))
        if by and there and there.get('by') not in (None, by):
            _aside(bundle)                        # what another window had is not lost when this one goes on in its place
        at = stamp()
        atomic_write(_draft(bundle), json.dumps({'map': bundle.map, 'at': at, **({'by': by, 'n': n} if by else {}), 'state': state, 'base': base},
                                                ensure_ascii=False))
        return at


def put_away(bundle, by=None, n=None, over=None):
    """Move the map's draft away, unless it is another window's. `by`, `n`, `over`: as for `keep_draft`, so that a draft which the window
    sent before, and which comes in after this, does not bring it back; one that it sent after this stays."""
    with LOCK:
        _late(bundle, by, n)
        there = draft(bundle) if by else None
        if _others(there, by, over) or there and there.get('by') == by and there.get('n', n) > n:
            return
        _aside(bundle)


def _aside(bundle):
    """Move the map's draft, if there is one, to drafts/old/, where the last OLD of each map are."""
    if not os.path.exists(_draft(bundle)):
        return
    old = folder(bundle.repo, 'drafts', 'old')
    os.makedirs(old, exist_ok=True)
    osys.replace(_draft(bundle), os.path.join(old, f'{flat(bundle.map)}.{time.time_ns()}.json'))
    for p in sorted(glob.glob(os.path.join(glob.escape(old), f'{flat(bundle.map)}.*.json')))[:-OLD]:
        osys.remove(p)


def drafts(repo='.'):
    """[{map, at, behind}] of the maps with a draft, the newest first."""
    out = []
    for p in glob.glob(os.path.join(glob.escape(folder(repo, 'drafts')), '*.json')):
        m = re.fullmatch(r'(\d+)-(\d+)\.json', os.path.basename(p))
        b = Bundle(f'{m[1]}/{m[2]}', repo) if m else None
        got = draft(b) if b else None
        if got:
            out.append({'map': b.map, 'at': got['at'], 'behind': behind(b, got['base'])})
    return sorted(out, key=lambda d: d['at'], reverse=True)


# ---- the maps -------------------------------------------------------------------------------------------------------------

def maps(repo='.'):
    """[Map] (EDITOR.md) of every map that can be edited: it has a drawing (its own, or the patch of an alternate) and a map.svg."""
    from tools.zonedata import world_zones
    from . import paper
    world, out = world_zones(repo), []
    zones = os.path.join(repo, zonefile.ZONES_DIR)
    for zone in sorted((int(z) for z in os.listdir(zones) if z.isdigit())):
        doc = zonefile.load(zone, repo)
        for m in (doc or {}).get('maps', []):
            try:
                has = {e.name for e in os.scandir(os.path.join(zones, str(zone), str(m['id'])))}
            except FileNotFoundError:
                continue
            if 'map.svg' not in has or not has & {'drawing.svg', alternate.PATCH}:
                continue
            out.append({'map': f'{zone}/{m["id"]}', 'zone': zone, 'id': m['id'], 'name': doc.get('name') or m.get('name') or f'Zone {zone}',
                        'line': _line(doc, m), 'number': f'{zone}_{m["remapster"]}' if m.get('remapster') else None,
                        'theme': world.get(zone, {}).get('theme', paper.DEFAULT),
                        'alternate_of': zonefile.key_of(m[alternate.MARK], repo) if alternate.PATCH in has and m.get(alternate.MARK) else None})
    return out


def _line(doc, m):
    """The line below the zone's name on the map's title, of a zone with several maps."""
    if len(zonefile.to_draw(doc)) < 2:
        return None
    from .title import map_line
    own = f' - {m["name"]}' if m.get('name') not in (None, doc.get('name')) else ''
    return map_line(doc, m) or f'Map {m["id"]} of the game{own}'
