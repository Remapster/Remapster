"""Archiving finished runs and pruning old archives in the work root (bundle.work_root). Our own code.

A run, <work root>/runs/<zone>/map<N>/, becomes one file, <work root>/archive/<YYYY-MM-DD>-<zone>-map<N>.tar.xz (the
archive date; `-2`, `-3`, ... when that name is taken), and is deleted once the archive reads back whole. `archive`
does one run (`mapgen archive <map>`); `sweep`, at the start of `mapgen all` and `regress`, archives every run whose
map pull request has merged: the decorator's outputs in the run's decor-in/out/ are the files on origin/master in the
map's zones/ folder (git blobs; no network, so a stale origin/master only delays it). A run that never reached the
decorator, or whose outputs were edited by hand after agent-out, stays until archived by hand.

`prune` then deletes the oldest archives while the work root is too full: with `workDirCapacity` (GB) in
local.settings.json, the work root's own size against it; without, the disk holding the work root. At or above
PRUNE_AT it deletes archives until the use is at or below PRUNE_TO or no archive is left. Every .tar.xz in
archive/ counts, whatever follows its date (`-2`, `-<worktree>`, a misc archive), oldest first by its leading date,
then by name; one with no leading date goes first. It never touches runs/ or cache/, and only warns if still above
PRUNE_AT. Each archive and deletion is logged and appended to archive/archive.log.
"""
import contextlib
import datetime
import logging
import lzma
import os
import re
import shutil
import subprocess
import tarfile

from .bundle import Bundle, local_settings, map_parts, work_root
from .imgio import atomic_write

log = logging.getLogger('mapgen')

MAIN = 'origin/master'
CAPACITY_KEY = 'workDirCapacity'          # local.settings.json: the work root's size budget in GB
GB = 1000 ** 3
PRUNE_AT = 0.9
PRUNE_TO = 0.5
DATED = re.compile(r'\d{4}-\d{2}-\d{2}')     # an archive name's leading date; names without one count as oldest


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


def _drain(tf):
    """Read what is left of an open .tar.xz: tarfile stops at the tar's end, before the checksum xz ends with."""
    while tf.fileobj.read(1 << 20):
        pass


def archive(bundle, today=None):
    """Archive the map's run folder and delete it. Returns the archive's path. SystemExit when there is no run or the
    archive does not read back whole (the run is then left as it was)."""
    from .sandbox import _unlock
    src = bundle.root
    if not os.path.isdir(src):
        raise SystemExit(f'{src}: no run to archive')
    zone, n = map_parts(bundle.map)
    folder = archive_dir(bundle.repo)
    os.makedirs(folder, exist_ok=True)
    base = f'{today or datetime.date.today().isoformat()}-{zone}-{n}'
    path, k = os.path.join(folder, f'{base}.tar.xz'), 2
    while os.path.exists(path):
        path, k = os.path.join(folder, f'{base}-{k}.tar.xz'), k + 1
    top = f'{zone}/{n}'
    tmp = f'{path}.tmp'
    with tarfile.open(tmp, 'w:xz') as tf:
        tf.add(src, arcname=top)
    want = {top} | {f'{top}/{e}' for e in _entries(src)}
    try:
        with tarfile.open(tmp, 'r:xz') as tf:             # read every byte back: xz checks its own CRC
            got = set()
            for m in tf:
                got.add(m.name)
                if m.isfile():
                    with tf.extractfile(m) as fh:
                        while fh.read(1 << 20):
                            pass
            _drain(tf)
        if got != want:
            raise tarfile.TarError(f'{len(want - got)} entries missing')
    except (tarfile.TarError, lzma.LZMAError, OSError, EOFError) as e:
        os.remove(tmp)
        raise SystemExit(f'{path}: the archive does not read back ({e}); {src} kept')
    os.replace(tmp, path)
    _unlock(src)                                    # sandboxes are read-only
    shutil.rmtree(src)
    _note(bundle.repo, f'archived {src} to {os.path.basename(path)} ({os.path.getsize(path) // 1024} KiB)')
    return path


UNREAD = 'unread.txt'                       # in <run>/seed/: the archive that could not be read whole
SEED_MAX = 5_000_000                        # bytes: a bigger scratch file is a picture or a dump, not a script


def last_archive(bundle):
    """The map's newest archived run, or None."""
    zone, n = map_parts(bundle.map)
    folder, best = archive_dir(bundle.repo), []
    for name in os.listdir(folder) if os.path.isdir(folder) else []:
        m = re.fullmatch(rf'(\d{{4}}-\d{{2}}-\d{{2}})-{zone}-{n}(?:-(\d+))?\.tar\.xz', name)
        if m:
            best.append((m.group(1), int(m.group(2) or 1), name))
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
        top, p = '/'.join(map_parts(bundle.map)), None
        try:
            with tarfile.open(src, 'r:xz') if src else contextlib.nullcontext(()) as tf:
                for m in tf:
                    got = re.fullmatch(rf'{top}/([\w-]+)/scratch/(.+)', m.name)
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
                if src:
                    _drain(tf)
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


def runs(repo='.'):
    """Bundles of every run folder in the work root."""
    root = os.path.join(work_root(repo), 'runs')
    out = []
    for zone in sorted(os.listdir(root)) if os.path.isdir(root) else []:
        for n in sorted(os.listdir(os.path.join(root, zone))):
            m = re.fullmatch(r'map(\d+)', n)
            if zone.isdigit() and m and os.path.isdir(os.path.join(root, zone, n)):
                out.append(Bundle(f'{zone}_{m.group(1)}', repo))
    return out


def merged(bundle, ref=MAIN):
    """True when the decorator's outputs in the run's decor-in/out/ are all, byte for byte, the files at `ref` in the
    map's zones/ folder: the run's map pull request has merged."""
    from .sandbox import ROLES, folder_of, git_blob
    out = os.path.join(folder_of(bundle, 'decorator'), 'out')
    names = ROLES['decorator'].outputs
    if not all(os.path.exists(os.path.join(out, n)) for n in names):
        return False
    rel = os.path.relpath(bundle.zone, bundle.repo).replace(os.sep, '/')
    for n in names:
        r = subprocess.run(['git', '-C', bundle.repo, 'rev-parse', '--verify', '-q', f'{ref}:{rel}/{n}'],
                           capture_output=True, text=True)
        if r.returncode or r.stdout.strip() != git_blob(os.path.join(out, n)):
            return False
    return True


def sweep(repo='.', ref=MAIN):
    """Archive every run whose map pull request has merged, then prune. Returns the archives written."""
    done = [archive(b) for b in runs(repo) if merged(b, ref)]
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
