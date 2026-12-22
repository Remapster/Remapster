"""Archiving finished runs and pruning old archives in the work root (bundle.work_root). Our own code.

A run, <work root>/runs/<zone>/<id>/, becomes one file, <work root>/archive/<YYYY-MM-DD>-<zone>-<id>.tar.xz (the
archive date; `-2`, `-3`, ... when that name is taken), and is deleted once the archive reads back to its end and holds
the same files, byte for byte. `archive` does one run (`mapgen archive <map>`); `sweep` (`mapgen archive --sweep`)
archives every run that has ended and whose map pull request has merged: the decorator's outputs in the run's decor-in/out/ are the files on origin/master in the
map's zones/ folder (git blobs; no network, so a stale origin/master only delays it). A run that never reached the
decorator, or whose outputs were edited by hand after agent-out, stays until archived by hand.

One archiving at a time (archive/.lock), and never a run that is at work: the run's own lock is held meanwhile, and a
run with a role session at work, or with an agent that got its sandbox and has not finished, is refused; one that
`mapgen stop` ended has finished. `--force` is for
an agent that is dead; a session mg started that still runs is refused all the same. The sweep also leaves every run
whose run.json does not say `ended` (a new review loop on a finished map sets it back, SPEC 27).

The folder is first renamed to .<id>.archiving beside it, so nothing is written into it by its path any more; once the
archive is on the disk it becomes .<id>.deleting and goes. Whatever stops in between, `recover` settles it, at the next
archiving or the next command on the map: the first is put back (unless .<id>.archive names its finished archive), the
second goes.

`prune` then deletes the oldest archives while the work root is too full: with `workDirCapacity` (GB) in
local.settings.json, the work root's own size against it; without, the disk holding the work root. At or above
PRUNE_AT it deletes archives until the use is at or below PRUNE_TO or no archive is left. Every .tar.xz in
archive/ counts, whatever follows its date (`-2`, `-<worktree>`, a misc archive), oldest first by its leading date,
then by name; one with no leading date goes first. It never touches runs/ or cache/, and only warns if still above
PRUNE_AT. Each archive and deletion is logged and appended to archive/archive.log.
"""
import contextlib
import copy
import datetime
import errno
import glob
import logging
import lzma
import os
import re
import shutil
import subprocess
import tarfile

from . import filteruse, zonefile
from .bundle import Bundle, local_settings, map_parts, work_root
from .imgio import atomic_write

log = logging.getLogger('mapgen')

MAIN = 'origin/master'
CAPACITY_KEY = 'workDirCapacity'          # local.settings.json: the work root's size budget in GB
GB = 1000 ** 3
PRUNE_AT = 0.9
PRUNE_TO = 0.5
DATED = re.compile(r'\d{4}-\d{2}-\d{2}')     # an archive name's leading date; names without one count as oldest
# (date, zone, `map` before 2026-12-22, number, suffix) of an archived run's name. The number is the game's; after `map` it is
# Remapster's, and so is the one in TOP, the folder at the top of the tar: a renamed archive (movenames.py) keeps its inside.
ARCHIVED = re.compile(r'(\d{4}-\d{2}-\d{2})-(\d+)-(map)?(\d+)(?:-([\w.-]+))?\.tar\.xz')
TOP = r'\d+/(?:map)?\d+/'


def map_of(name, repo='.'):
    """The map ('239/0') of an archived run by the archive's name, or None."""
    m = ARCHIVED.fullmatch(name)
    if not m:
        return None
    mid = zonefile.old_id(int(m[2]), int(m[4]), repo) if m[3] else int(m[4])
    return None if mid is None else f'{int(m[2])}/{mid}'


def archive_dir(repo='.'):
    return os.path.join(work_root(repo), 'archive')


def _note(repo, line):
    log.warning(line)
    folder = archive_dir(repo)
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, 'archive.log'), 'a', encoding='utf-8') as fh:
        fh.write(f'{datetime.datetime.now().isoformat(timespec="seconds")} {line}\n')


def _entries(folder):
    """Every path under `folder`, relative and with / separators, as tarfile names them under its arcname."""
    out = set()
    for d, dirs, files in os.walk(folder):
        for n in dirs + files:
            out.add(os.path.relpath(os.path.join(d, n), folder).replace(os.sep, '/'))
    return out


class _Xz:
    """The tar inside an .xz, read once from front to back. tarfile alone stops at the tar's end, before the checksum xz
    ends with, and neither it nor lzma minds what follows the stream, or a tar without its end."""
    def __init__(self, fh):
        self.fh, self.xz, self.tail = fh, lzma.LZMADecompressor(), b''

    def read(self, n):
        while not self.xz.eof:
            data = self.fh.read(1 << 20) if self.xz.needs_input else b''
            if not data and self.xz.needs_input:
                raise EOFError('it is cut short')
            out = self.xz.decompress(data, n)
            if out:
                self.tail = (self.tail + out)[-2 * tarfile.BLOCKSIZE:]
                return out
        return b''

    def finish(self):
        while self.read(1 << 20):
            pass
        if self.xz.unused_data or self.fh.read(1):
            raise tarfile.ReadError('there is data after the end of the xz stream')
        if self.tail != bytes(2 * tarfile.BLOCKSIZE):
            raise tarfile.ReadError('the tar has no end')


@contextlib.contextmanager
def _reading(path):
    """The .tar.xz at `path`, to go through once in order; on leaving, the rest of it is read and checked too."""
    with open(path, 'rb') as fh:
        xz = _Xz(fh)
        with tarfile.open(fileobj=xz, mode='r|') as tf:
            yield tf
        xz.finish()


@contextlib.contextmanager
def _locked(repo):
    """One archiving at a time in the work root; the others wait."""
    from .run import _flock
    with _flock(os.path.join(archive_dir(repo), '.lock')):
        _clear_torn(repo)
        yield


def archive(bundle, today=None, force=False, command='archive'):
    """Archive the map's run folder and delete it. Returns the archive's path. SystemExit when there is no run, when an
    agent may be at work in it (`force`: it is dead), or when the archive does not read back whole (the run is then left
    as it was). `command`: what the refusal says to run with --force."""
    with _locked(bundle.repo):
        recover(bundle)
        return _archive(bundle, today, force=force, command=command)


def live(bundle, ended=True, force=False, command='archive'):
    """Why the run may not be archived, or None: an agent may be at work in it, or (`ended`) its run.json does not say it
    ended (a run from before run.json has none). `force`: only a session mg started that is still at work."""
    from . import advance, run, sandbox
    from . import session as SN
    hint = f'; if none is at work: `mapgen {command} {bundle.map} --force`'
    try:
        role = run.working(bundle)
        if role:
            return f'the {role} is at work'
        flight = advance.in_flight(bundle)             # of the last agent only: two may have been started by hand
        # an attempt agent-out refused or crashed on has no `end`, but its agent has finished
        out = [r for r in sandbox.ORDER if flight and r == flight[0]
               or not {'end', 'refused'} & set(SN.last_run(bundle, r) or {'end': 0})]
        out = [r for r in out if not run.ended_by_stop(bundle, r)]
        if out and not force:
            return f'the {" and the ".join(out)} {"have their sandboxes and have" if out[1:] else "has its sandbox and has"} ' \
                   f'not finished{hint}'
        state = SN.load(bundle).get('state') if ended and os.path.exists(SN.path(bundle)) else 'ended'
    except (ValueError, TypeError, AttributeError, LookupError, OSError) as e:
        return None if force else f'its run.json or log.txt cannot be read ({e}){hint}'
    return None if state == 'ended' else f'its state is {state!r}, not ended'


def _archive(bundle, today=None, ended=False, force=False, command='archive'):
    """`archive`, with the archive lock held. `ended`: only a run that has ended."""
    from . import advance, run
    if not os.path.isdir(bundle.root):
        raise SystemExit(f'{bundle.root}: no run to archive')

    def check(b):
        why = live(b, ended, force, command)
        if why:
            raise SystemExit(f'{bundle.root}: not archived: {why}')
    try:
        with run._flock(os.path.join(bundle.root, 'run.lock'), wait=False):
            check(bundle)
            return _pack(bundle, today, check)
    except advance.Stop as e:
        raise SystemExit(f'{bundle.root}: not archived: {e}') from None


def _asides(bundle):
    """(where the run folder is while it is packed, where it is while it is deleted)."""
    d, n = os.path.split(bundle.root)
    return os.path.join(d, f'.{n}.archiving'), os.path.join(d, f'.{n}.deleting')


def _mark(bundle):
    """The file that names the archive a run folder set aside is about to be in."""
    d, n = os.path.split(bundle.root)
    return os.path.join(d, f'.{n}.archive')


def recover(bundle):
    """Settle what an archiving that was stopped left of the run, with the archive lock held: a folder set aside goes
    back, or, when something was written at its place meanwhile, into its archive; one that was being deleted goes."""
    (packing, going), mark = _asides(bundle), _mark(bundle)
    for p in glob.glob(glob.escape(mark) + '.tmp*'):     # stopped while it was written
        os.remove(p)
    if os.path.exists(mark):
        with open(mark, encoding='utf-8') as fh:
            name = fh.read()
        if name and os.path.isdir(packing) and os.path.exists(os.path.join(archive_dir(bundle.repo), name)):
            _sync(archive_dir(bundle.repo))
            os.rename(packing, going)
        os.remove(mark)
    if os.path.isdir(going):
        log.warning(f'{bundle.root}: deleting the rest of it: it is archived, only its deletion was stopped')
        _delete(going)
    if not os.path.isdir(packing):
        return
    if not os.path.isdir(bundle.root):
        os.rename(packing, bundle.root)
        log.warning(f'{bundle.root}: put back: its archiving was stopped')
    else:
        log.warning(f'{bundle.root}: the run that was being archived is now in {_finish(bundle, packing)}')


def put_back(bundle):
    """`recover`, before a command works on the map; SystemExit while its run is being archived."""
    from . import advance, run
    if not any(os.path.isdir(p) for p in _asides(bundle)):
        return
    try:
        with run._flock(os.path.join(archive_dir(bundle.repo), '.lock'), wait=False):
            recover(bundle)
    except advance.Stop:
        raise SystemExit(f'{bundle.map}: its run is being archived (or the sweep is at work): try again when that is '
                         'done') from None


def _clear_torn(repo):
    """Remove what an archiving that was stopped left in archive/ (<name>.tar.xz.tmp<pid>), with the lock held."""
    from .run import _process
    folder = archive_dir(repo)
    for n in os.listdir(folder) if os.path.isdir(folder) else []:
        m = re.search(r'\.tar\.xz\.tmp(\d+)$', n)
        if m and (int(m[1]) == os.getpid() or _process(int(m[1])) is None):
            os.remove(os.path.join(folder, n))


def _sync(path):
    """The file, or the folder's list of names, is on the disk when this returns."""
    folder = os.path.isdir(path)
    if folder and os.name == 'nt':                # Windows opens no folder
        return
    fd = os.open(path, os.O_RDONLY if folder else os.O_RDWR)
    try:
        os.fsync(fd)
    except OSError as e:
        if not (folder and e.errno == errno.EINVAL):        # a file system that has no such thing
            raise
    finally:
        os.close(fd)


def _state(folder):
    """{path: (size, time of its last change)} of everything in the folder: whether it is written to meanwhile."""
    out = {}
    for e in _entries(folder):
        s = os.lstat(os.path.join(folder, e))
        out[e] = (s.st_size, s.st_mtime_ns)
    return out


def _same(path, src, top):
    """Read the archive at `path` to its end and compare it with the folder `src` it was made of: the same entries, every
    file byte for byte. tarfile.TarError when they differ."""
    def same_bytes(fh, p):
        with open(p, 'rb') as was:
            while True:
                a, b = fh.read(1 << 20), was.read(1 << 20)
                if a != b:
                    return False
                if not a:
                    return True
    got = set()
    with _reading(path) as tf:
        for m in tf:
            p = os.path.join(src, os.path.relpath(m.name, top))
            got.add(m.name)
            if m.isfile():
                with tf.extractfile(m) as fh:
                    ok = os.path.isfile(p) and same_bytes(fh, p)
            elif m.issym():
                ok = os.path.islink(p) and os.readlink(p) == m.linkname
            elif m.islnk():                       # a second name of a file that was compared under its first
                ok = m.linkname in got and os.path.samefile(p, os.path.join(src, os.path.relpath(m.linkname, top)))
            else:
                ok = not m.isdir() or os.path.isdir(p)
            if not ok:
                raise tarfile.TarError(f'{m.name} differs from the folder')
    missing = ({top} | {f'{top}/{e}' for e in _entries(src)}) - got
    if missing:
        raise tarfile.TarError(f'{len(missing)} entries missing, {min(missing)} first')


def _pack(bundle, today, check=lambda b: None):
    """Set the run folder aside, archive it and delete it. `check` refuses a run at work, asked again once nothing can
    start in it by its path."""
    packing, _ = _asides(bundle)
    try:
        os.rename(bundle.root, packing)
    except FileNotFoundError:
        raise
    except OSError as e:                             # Windows: a file of it is open
        raise SystemExit(f'{bundle.root}: not archived: it cannot be set aside ({e})') from None
    try:
        aside = copy.copy(bundle)
        aside.root = packing
        check(aside)
        return _finish(bundle, packing, today)
    finally:
        if os.path.isdir(packing) and not os.path.isdir(bundle.root):
            os.rename(packing, bundle.root)


def _finish(bundle, src, today=None):
    """The folder `src`, the run set aside, into its archive, and gone. Returns the archive's path."""
    going, mark = _asides(bundle)[1], _mark(bundle)
    if os.path.isdir(going):                         # else each try would write one more archive, and end here
        raise SystemExit(f'{bundle.root}: not archived: {going}, what is left of an earlier run that is archived, cannot be '
                         'deleted: remove it by hand')
    zone, n = map_parts(bundle.map)
    folder = archive_dir(bundle.repo)
    os.makedirs(folder, exist_ok=True)
    base = f'{today or datetime.date.today().isoformat()}-{zone}-{n}'
    path, k = os.path.join(folder, f'{base}.tar.xz'), 2
    while os.path.exists(path):
        path, k = os.path.join(folder, f'{base}-{k}.tar.xz'), k + 1
    top = f'{zone}/{n}'
    tmp = f'{path}.tmp{os.getpid()}'                 # nobody else's: two sweeps once wrote one file, and broke it
    done = False
    try:
        was = _state(src)
        with tarfile.open(tmp, 'w:xz') as tf:
            tf.add(src, arcname=top)
        _sync(tmp)
        _same(tmp, src, top)
        if _state(src) != was:                       # by a process that was in the folder
            raise tarfile.TarError('something was written there meanwhile')
        filteruse.keep(src, folder)
        atomic_write(mark, os.path.basename(path))    # if it has that name, it is whole: `recover` makes no second one
        os.replace(tmp, path)
        _sync(folder)
        done = True
    except (tarfile.TarError, lzma.LZMAError, OSError, EOFError) as e:
        raise SystemExit(f'{path}: the archive does not read back as the run folder ({e}); {bundle.root} kept') from None
    finally:
        for p in (tmp, *(() if done else (path, mark))):
            if os.path.exists(p):
                os.remove(p)
    os.rename(src, going)
    os.remove(mark)
    _note(bundle.repo, f'archived {bundle.root} to {os.path.basename(path)} ({os.path.getsize(path) // 1024} KiB)')
    _delete(going)
    return path


def _delete(folder):
    from .sandbox import _unlock
    try:
        _unlock(folder)                              # sandboxes are read-only
        shutil.rmtree(folder)
    except OSError as e:                             # it is archived: the next archiving tries again
        log.warning(f'{folder}: archived, but not deleted: {e}')


UNREAD = 'unread.txt'                       # in <run>/seed/: the archive that could not be read whole
SEED_MAX = 5_000_000                        # bytes: a bigger scratch file is a picture or a dump, not a script


def last_archive(bundle):
    """The map's newest archived run, or None."""
    folder, best = archive_dir(bundle.repo), []
    for name in os.listdir(folder) if os.path.isdir(folder) else []:
        m = ARCHIVED.fullmatch(name)
        if m and map_of(name, bundle.repo) == bundle.map and (m[5] or '2').isdigit():       # else a copy set aside by hand
            best.append((m[1], int(m[5] or 1), name))
    return os.path.join(folder, max(best)[2]) if best else None


def seed_scratch(bundle, sandbox, dst):
    """Copy the scratch files a role's sandbox had in the map's last archived run into `dst` (tooling plan C.5). The
    archive is read once per run, for every role: <run>/seed/<sandbox>/. Left out: what a sandbox may not hold
    (sandbox.verify), links, and files over SEED_MAX. An archive that does not read back whole gives what can be read
    (seed_unread names it). Returns how many files were copied."""
    from .sandbox import WITHHELD
    seeds = os.path.join(bundle.root, 'seed')
    if not os.path.isdir(seeds):
        src, tmp = last_archive(bundle), seeds + '.tmp'
        shutil.rmtree(tmp, ignore_errors=True)
        os.makedirs(tmp)
        p = None
        try:
            with _reading(src) if src else contextlib.nullcontext(()) as tf:
                for m in tf:
                    got = re.fullmatch(TOP + r'([\w-]+)/scratch/(.+)', m.name)
                    name = os.path.basename(m.name)
                    if not got or not m.isfile() or m.size > SEED_MAX or '..' in m.name.split('/') \
                            or name.startswith('art.') or name in WITHHELD or 'img/maps' in m.name \
                            or '__pycache__' in m.name:
                        continue
                    p = os.path.join(tmp, got.group(1), *got.group(2).split('/'))
                    os.makedirs(os.path.dirname(p), exist_ok=True)
                    with tf.extractfile(m) as fh, open(p, 'wb') as to:
                        shutil.copyfileobj(fh, to)
                    p = None
        except (tarfile.TarError, lzma.LZMAError, OSError, EOFError) as e:      # a convenience: the run goes on
            log.warning(f'{src}: not all scratch files of the last run could be read: {e}')
            if p and os.path.exists(p):           # half a file
                os.remove(p)
            atomic_write(os.path.join(tmp, UNREAD), os.path.basename(src) + '\n')
        os.replace(tmp, seeds)
    mine = os.path.join(seeds, sandbox)
    if not os.path.isdir(mine):
        return 0
    shutil.copytree(mine, dst, dirs_exist_ok=True)
    return len(_entries(mine))


def seed_unread(bundle):
    """The name of the map's last archive when seed_scratch could not read it whole, or None."""
    p = os.path.join(bundle.root, 'seed', UNREAD)
    if not os.path.exists(p):
        return None
    with open(p, encoding='utf-8') as fh:
        return fh.read().strip()


def runs(repo='.', asides=False):
    """Bundles of every run folder in the work root (`asides`: also of those an archiving set aside)."""
    root = os.path.join(work_root(repo), 'runs')
    out = []
    for zone in sorted(os.listdir(root)) if os.path.isdir(root) else []:
        if not zone.isdigit() or not os.path.isdir(os.path.join(root, zone)):
            continue
        names = [n for n in os.listdir(os.path.join(root, zone)) if os.path.isdir(os.path.join(root, zone, n))]
        found = [re.fullmatch(r'\.(\d+)\.(?:archiving|deleting)' if n[0] == '.' and asides else r'(\d+)', n)
                 for n in names]
        out += [Bundle(f'{zone}/{n}', repo) for n in sorted({int(m[1]) for m in found if m})]
    return out


def merged(bundle, ref=MAIN):
    """True when every role's outputs in the run's sandboxes (`out/`) are, byte for byte, the files at `ref` in the map's
    zones/ folder: the run's map pull request has merged. The decorator's must all be there; a role that did not run in
    this run has none."""
    from .notes import ROLES as AGENTS
    from .sandbox import ROLES, folder_of, git_blob
    files = [(r, n, os.path.join(folder_of(bundle, r), 'out', n)) for r in AGENTS for n in ROLES[r].outputs]
    if not all(os.path.exists(p) for r, _, p in files if r == 'decorator'):
        return False
    rel = os.path.relpath(bundle.zone, bundle.repo).replace(os.sep, '/')
    for _, n, p in files:
        if not os.path.exists(p):
            continue
        r = subprocess.run(['git', '-C', bundle.repo, 'rev-parse', '--verify', '-q', f'{ref}:{rel}/{n}'],
                           capture_output=True, text=True)
        if r.returncode or r.stdout.strip() != git_blob(p):
            return False
    return True


def sweep(repo='.', ref=MAIN):
    """Archive every run that has ended and whose map pull request has merged, then prune. Returns the archives written.
    A run that cannot be archived is named and left; the others go on."""
    done = []
    with _locked(repo):
        for b in runs(repo, asides=True):
            try:
                recover(b)
                if os.path.isdir(b.root) and merged(b, ref):
                    done.append(_archive(b, ended=True))
            except SystemExit as e:
                log.warning(str(e))
            except Exception as e:                # somebody else removed the run, say: no reason to leave the others
                log.warning(f'{b.root}: not archived: {type(e).__name__}: {e}')
        prune(repo)
    return done


def tree_size(folder):
    total = 0
    for d, _, files in os.walk(folder):
        for n in files:
            p = os.path.join(d, n)
            if not os.path.islink(p):
                total += os.path.getsize(p)
    return total


def prune(repo='.', disk_usage=shutil.disk_usage, size_of=tree_size):
    """Delete the oldest archives while the work root is at or above PRUNE_AT of its budget, down to PRUNE_TO.
    Returns the deleted paths."""
    root = work_root(repo)
    cap = local_settings(repo).get(CAPACITY_KEY)
    if cap:
        total, used, what = float(cap) * GB, size_of(root), f'{cap} GB {CAPACITY_KEY}'
    else:
        du = disk_usage(root)
        total, used, what = du.total, du.used, f'the disk holding {root}'
    if used < PRUNE_AT * total:
        return []
    folder = archive_dir(repo)
    names = sorted(((DATED.match(n).group() if DATED.match(n) else ''), n)
                   for n in (os.listdir(folder) if os.path.isdir(folder) else []) if n.endswith('.tar.xz'))
    deleted = []
    for _, n in names:
        if used <= PRUNE_TO * total:
            break
        p = os.path.join(folder, n)
        size = os.path.getsize(p)
        os.remove(p)
        used -= size
        deleted.append(p)
        _note(repo, f'pruned {n} ({size // 1024} KiB): {used / total:.0%} of {what} now used')
    if used >= PRUNE_AT * total:
        log.warning(f'{root}: still {used / total:.0%} of {what} used with no archive left to delete')
    return deleted
