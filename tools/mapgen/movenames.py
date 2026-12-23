"""`mapgen move-names`: give this computer's runs, caches and archives the names of 2026-12-22 (zonefile.py). Our own code.

    python -m tools.mapgen move-names          what it would do; changes nothing
    python -m tools.mapgen move-names --go     does it

Until then a map's folders in the work root were `runs/<zone>/map<n>/` and `cache/<zone>/map<n>/`, <n> Remapster's number, and
an archived run `<date>-<zone>-map<n>.tar.xz`. Now <n> is the game's number of the map, with no `map` before it. zone.json says
which is which. The work root is not in git, so each computer moves its own, once.

**It loses nothing.** Folders and archives are renamed, never copied or deleted. Where the new name is taken already, the old
one stays as it is and is listed. What is in an archive stays as it was: the readers know both (archive.TOP).

**What it changes inside.** A run remembers where it is. So before a run's folder gets its new name, the old path becomes the
new one in run.json, in the sandboxes' wrappers and START.md (and their lines in MANIFEST.txt), and the transcripts of its
sessions go to the folder Claude Code looks for them in from the new place: the sessions can go on. A cache's records of what
its files were made from (made.py) get the hashes of frame.json and map.svg as they are with the new names in them.

**It can be stopped and run again.** The rename is the last step of each folder, and each step before it does nothing the
second time.

**It refuses** (--go) while something is at work in the work root: a run or its agent, an archiving, or a holder of the heavy
lock, which may read a cache. It holds those locks itself meanwhile. `--force`: an agent that has its sandbox and never
finished is dead.
"""
import argparse
import contextlib
import json
import os
import re

from . import archive as AR
from . import osys, zonefile
from .bundle import README, Bundle, work_root
from .imgio import atomic_write, json_text

KINDS = ('runs', 'cache')
OLD = re.compile(r'map(\d+)')
ASIDE = re.compile(r'\.map(\d+)\.(archiving|deleting|archive)')      # what an archiving that was stopped left
HINT = 'mapgen: this computer still has files of map {} under their old name, which are not used now: `mapgen move-names`'


def _old_dirs(repo):
    """[(kind, zone, n, folder)] of the folders with an old name, those an archiving set aside too."""
    out = []
    for kind in KINDS:
        top = os.path.join(work_root(repo), kind)
        for zone in sorted((z for z in _ls(top) if z.isdigit()), key=int):
            names = {int(m[1]) for x in _ls(os.path.join(top, zone)) for m in [OLD.fullmatch(x) or
                     (ASIDE.fullmatch(x) if kind == 'runs' else None)] if m}
            out += [(kind, int(zone), n, os.path.join(top, zone, f'map{n}')) for n in sorted(names)]
    return out


def _ls(folder):
    return os.listdir(folder) if os.path.isdir(folder) else []


def waits(bundle):
    """Whether the work root has a folder of the map under its old name."""
    zone, mid = zonefile.resolve(bundle.map, bundle.repo)
    return any(OLD.fullmatch(x) and zonefile.old_id(zone, int(x[3:]), bundle.repo) == mid
               for kind in KINDS for x in _ls(os.path.join(work_root(bundle.repo), kind, str(zone))))


def _at(key, root, repo):
    """The map's Bundle with its run folder at `root`."""
    b = Bundle(key, repo)
    b.root = root
    return b


def plan(repo='.'):
    """([(kind, map, old path, new path)] to rename, [(path, why it stays)])."""
    moves, stay, taken = [], [], set()
    for kind, zone, n, old in _old_dirs(repo):
        mid = zonefile.old_id(zone, n, repo)
        if mid is None:
            stay.append((old, f'zone.json has no map of the game for Remapster\'s map {n} of zone {zone}'))
            continue
        new = os.path.join(os.path.dirname(old), str(mid))
        if os.path.exists(new):
            stay.append((old, f'{new} is there already: put one of the two away by hand'))
        else:
            moves.append((kind, f'{zone}/{mid}', old, new))
    folder = AR.archive_dir(repo)
    for name in sorted(_ls(folder)):
        m, of = AR.ARCHIVED.fullmatch(name), AR.map_of(name, repo)
        if not m or not m[3]:
            continue
        if of is None:
            stay.append((os.path.join(folder, name), f'zone.json has no map of the game for Remapster\'s map {m[4]}'))
            continue
        base, k = f'{m[1]}-{of.replace("/", "-")}' + (f'-{m[5]}' if m[5] else ''), 2
        new = f'{base}.tar.xz'
        while new in taken or os.path.exists(os.path.join(folder, new)):
            new, k = f'{base}-{k}.tar.xz', k + 1
        taken.add(new)
        moves.append(('archive', of, os.path.join(folder, name), os.path.join(folder, new)))
    return moves, stay


@contextlib.contextmanager
def _quiet(repo, force=False, hold=False):
    """Yields why the work root may not be moved now ([]: nothing is at work). The locks that were free are held
    meanwhile, so nothing starts. `hold`: also those whose file is not there yet."""
    from . import advance, run
    why = []
    with contextlib.ExitStack() as held:
        def take(path, what):
            if not hold and not os.path.exists(path):
                return
            try:
                held.enter_context(run._flock(path, wait=False))
            except advance.Stop:
                why.append(what)
        take(os.path.join(AR.archive_dir(repo), '.lock'), 'a run is being archived')
        for path in run.heavy_paths(repo) + run.light_paths(repo):
            take(path, f'{path} is held: {run.lock_holder(path) or "a step of mg is at work"}')
        old = [_at(f'{zone}/{zonefile.old_id(zone, n, repo) or 0}', root, repo) for kind, zone, n, root in _old_dirs(repo)
               if kind == 'runs' and os.path.isdir(root)]
        for b in [*old, *AR.runs(repo)]:
            lock = osys.run_lock(b.root)
            if os.path.exists(lock):
                take(lock, f'{b.root}: a `mapgen run` is at work')
            said = AR.live(b, ended=False, force=force) if b in old else \
                (lambda r: r and f'the {r} is at work')(run.working(b))
            if said:
                said, _, forced = said.partition('; if none')
                why.append(f'{b.root}: {said}' + (' (`--force` if that session is dead)' if forced else ''))
        yield why


# ---- what a run and a cache remember -----------------------------------------------------------------------------------

def _slug(folder):
    """The name of Claude Code's folder for the sessions that ran in `folder`."""
    return re.sub(r'[^A-Za-z0-9]', '-', os.path.realpath(folder))


def move_session(session, old, new):
    """Take the session's transcript from the folder of the working directory `old` to that of `new`: `claude --resume` looks
    only there. One kept under another name stays; the role then starts a new session. Returns its path, or None."""
    from .run import transcript
    at = transcript(session)
    if not at or os.path.basename(os.path.dirname(at)) != _slug(old):
        return at
    to = os.path.join(os.path.dirname(os.path.dirname(at)), _slug(new))
    os.makedirs(to, exist_ok=True)
    for name in (session, f'{session}.jsonl'):    # the transcript last: it is what says where the session is
        if os.path.exists(os.path.join(os.path.dirname(at), name)) and not os.path.exists(os.path.join(to, name)):
            osys.rename(os.path.join(os.path.dirname(at), name), os.path.join(to, name))
    return transcript(session)


def fix_run(b, old, new):
    """The run in b.root says `new` where it said `old`, the paths of its folder."""
    from . import sandbox as S
    from . import session as SN
    old, new = os.path.abspath(old), os.path.abspath(new)
    try:
        doc = SN.load(b) if os.path.exists(SN.path(b)) else None
    except ValueError:                            # it does not read: moved as it is
        doc = None
    if doc is not None:
        had = json_text(doc)
        for r in doc.get('roles', {}).values():
            cwd = r.get('cwd') or ''
            if r.get('session') and cwd.startswith(old + os.sep):
                r['transcript'] = move_session(r['session'], cwd, new + cwd[len(old):]) or r.get('transcript')
            if cwd.startswith(old + os.sep):
                r['cwd'] = new + cwd[len(old):]
        doc['map'] = b.map
        if json_text(doc) != had:
            SN.save(b, doc)
    for role in S.ORDER:
        _fix_sandbox(b, role, old, new)


def _fix_sandbox(b, role, old, new):
    from . import sandbox as S
    from . import session as SN
    folder = S.folder_of(b, role)
    manifest = os.path.join(folder, 'MANIFEST.txt')
    if not os.path.exists(manifest):
        return
    lines, ours = S._read(manifest).splitlines(), {}
    for i, line in enumerate(lines):
        rel = (line.split() + ['', '', ''])[2]
        p = os.path.join(folder, rel)
        if line.startswith('#') or rel.removesuffix('.cmd') not in (*S.WRAPPERS, S.START) or not os.path.exists(p):
            continue
        with open(p, 'rb') as fh:
            data = fh.read()
        now = re.sub(re.escape(old.encode()) + rb'(?=[/\\])', lambda m: new.encode(), data)
        if now != data:
            mode = os.stat(p).st_mode
            os.chmod(p, 0o644)
            atomic_write(p, now)
            os.chmod(p, mode)
        if new.encode() in now and line.split()[0] != S.sha(p):
            lines[i], ours[rel] = f'{S.sha(p)}  {os.path.getsize(p)}  {rel}', S.sha(p)
    if ours:                                      # first: else the next refresh takes them for the agent's changes
        st = SN.refresh_state(b, role)
        for rel, sha in ours.items():
            st.setdefault('placed', {}).setdefault(rel, []).append(sha)
        SN.save_refresh_state(b, role, st)
        S._write_manifest(folder, '\n'.join(lines) + '\n')


def renamed_blobs(b):
    """{git blob before: git blob now} of the map's files that name the map, frame.json and map.svg: only that name changed."""
    from .sandbox import blob_of
    zone, _, _ = b.map.partition('/')
    n, out = zonefile.entry(b.map, b.repo).get('remapster'), {}
    for name, says in (('frame.json', '"map": "{}"'), ('map.svg', '<rm:mapgen map="{}"')):
        p = os.path.join(b.zone, name)
        if not os.path.exists(p):
            continue
        with open(p, 'rb') as fh:
            data = fh.read()
        for key in {f'{zone}_{n}', *([zone] if n == 1 else [])}:
            was = data.replace(says.format(b.map).encode(), says.format(key).encode(), 1)
            out[blob_of(was)] = blob_of(data)
    return out


def fix_cache(b, folder):
    """The records of what the cache's files were made from name the renamed files' blobs."""
    from .made import DIR
    new = renamed_blobs(b)
    for name in _ls(os.path.join(folder, DIR)):
        p = os.path.join(folder, DIR, name)
        with contextlib.suppress(ValueError, AttributeError):         # one that does not read counts as none
            with open(p, encoding='utf-8') as fh:
                doc = json.load(fh)
            now = {k: {x: new.get(v, v) if isinstance(v, str) else v for x, v in d.items()} for k, d in doc.items()}
            if now != doc:
                atomic_write(p, json_text(now))


# ---- the command --------------------------------------------------------------------------------------------------------

def move(repo='.', say=print):
    """Do it, with the locks held. Returns what stayed ([(path, why)])."""
    for _, zone, n, old in _old_dirs(repo):       # an archiving that was stopped: its own way to an end
        mid = zonefile.old_id(zone, n, repo)
        if mid is not None and any(m and int(m[1]) == n for m in map(ASIDE.fullmatch, _ls(os.path.dirname(old)))):
            AR.recover(_at(f'{zone}/{mid}', old, repo))
    moves, stay = plan(repo)
    for kind, key, old, new in moves:
        try:
            if kind == 'runs':
                fix_run(_at(key, old, repo), old, new)
            elif kind == 'cache':
                fix_cache(Bundle(key, repo), old)
            osys.rename(old, new)
        except OSError as e:                      # Windows: a file of it is open
            stay.append((old, f'it cannot be renamed now ({e}): run this again'))
            continue
        if kind == 'archive':
            AR._note(repo, f'renamed {os.path.basename(old)} to {os.path.basename(new)}')
        say(f'{kind}: {_short(old, repo)} is now {_short(new, repo)}')
    readme = os.path.join(work_root(repo), 'README.md')
    with contextlib.suppress(FileNotFoundError):
        with open(readme, encoding='utf-8') as fh:
            text = fh.read()
        if text.startswith(README.splitlines()[0]) and 'map<N>' in text:      # mg's own, which it writes when missing
            atomic_write(readme, README)
    return stay


def _short(path, repo):
    return os.path.relpath(path, work_root(repo)).replace(os.sep, '/')


def main(argv=None, repo='.'):
    p = argparse.ArgumentParser(prog='mapgen move-names', description='Give the runs, caches and archives in this computer\'s '
                                'work root the names with the game\'s map numbers: runs/239/map1 becomes runs/239/0. Without '
                                '--go it only shows what it would do. Nothing is deleted; run it again after a stop.')
    p.add_argument('--go', action='store_true', help='do it')
    p.add_argument('--force', action='store_true', help='a session that has its sandbox and has not finished is dead')
    a = p.parse_args(argv)
    print(f'work root: {os.path.abspath(work_root(repo))}')
    if not _old_dirs(repo) and not plan(repo)[0]:
        print('nothing to rename')
        return 0
    with _quiet(repo, a.force, hold=a.go) as why:
        if a.go and why:
            print('nothing changed, something is at work there:\n' + '\n'.join(f'  {x}' for x in why))
            return 1
        if a.go:
            stay = move(repo)
        else:
            moves, stay = plan(repo)
            print('\n'.join(f'{kind}: {_short(old, repo)} becomes {_short(new, repo)}' for kind, _, old, new in moves))
    if stay:
        print('stays as it is:\n' + '\n'.join(f'  {_short(path, repo)}: {x}' for path, x in stay))
    if a.go:
        from . import ui
        if ui.url(ui.paths(repo)[0]):
            print('the page that shows the runs still runs the old code: stop it (`pkill -f "tools.mapgen ui --serve"`); the '
                  'next `mapgen run` or `mapgen ui` starts it again')
        return 1 if stay else 0
    if why:
        print('--go would refuse now:\n' + '\n'.join(f'  {x}' for x in why))
    print('nothing changed: `mapgen move-names --go` does it')
    return 0
