"""Looking after a machine and a map: `mapgen doctor` and `mapgen fresh <map>` (tooling plan B.7). Our own code.

`doctor` says whether this checkout can run mapgen: one line per thing a run needs, and how to put right what is
missing. It changes nothing.

`fresh` makes a map ready to be drawn from nothing: its run is archived, the roles' outputs, reports/<role>.md and status
files go, and what the editors made stays: every <role>.feedback.json, findings.json, whose open findings are withdrawn
(`fresh run`), so a note that cites F012 still finds it and no id is used again, and a map.svg with hand work in it, which
the next compose carries over. The next run gets nothing of the old agents' work: no handoffs or reports of
theirs, and not what they answered to a finding (findings.for_agents). The map's history (history.py) stays in git, with a
mark at its end: roles get only what comes after it. Stopped part way, it goes on when it is run again.
"""
import fnmatch
import glob
import json
import os
import shutil
import subprocess
import tempfile

from . import advance as A
from . import config as C
from . import history as H
from . import notes as N
from . import picture
from . import sandbox as S
from .bundle import SETTINGS, WORK_KEY, local_settings, work_root

NEED_GB = 10                                # free memory a heavy step may take (its cap on the shared machine)
OLD_KEYS = {'owner': 'editor', 'ownerName': 'editorName', 'ownerEmail': 'editorEmail'}     # of before 2026-12-22
LONG_ROOT = 60                              # characters: the longest path in a run is some 140 more
# programs that sync a folder with a server: the folder's name, and a file they keep in it
SYNCED = {'OneDrive': ('onedrive', None), 'Dropbox': ('dropbox', '.dropbox.cache'), 'Google Drive': ('google drive', None),
          'iCloud': ('iclouddrive', None), 'Nextcloud': ('nextcloud', None), 'Syncthing': ('syncthing', '.stfolder')}
OK, WARN, MISSING = 'ok', 'warning', 'missing'
SMOKE = ['claude', '-p', '--model', 'haiku', '--output-format', 'json', 'Reply with the word ok.']


# ---- doctor ---------------------------------------------------------------------------------------------------------

def _settings(repo):
    """(state, text) of local.settings.json: there, readable, and naming what a run reads."""
    path = os.path.join(repo, SETTINGS)
    if not os.path.exists(path):
        main = A._git(repo, 'rev-parse', '--path-format=absolute', '--git-common-dir', check=False).stdout.strip()
        src = os.path.join(os.path.dirname(main), SETTINGS) if main else ''
        there = os.path.exists(src) and os.path.abspath(src) != os.path.abspath(path)
        return MISSING, f'no {SETTINGS} here: ' + (f'cp {src} .' if there else 'docs/mapgen/INSTALL.md says what is in it')
    try:
        st = local_settings(repo)
    except (ValueError, OSError) as e:
        return MISSING, f'{SETTINGS} cannot be read as JSON: {e}'
    if not isinstance(st, dict):
        return MISSING, f'{SETTINGS} is not an object'
    bad = [k for k in (WORK_KEY, 'ffxi_dir', 'editorName', 'editorEmail') if not isinstance(st.get(k) or '', str)]
    if bad:
        return MISSING, f'{SETTINGS}: {", ".join(bad)} must be text'
    root = os.path.abspath(work_root(repo))
    old = [f'"{k}" is "{v}" now' for k, v in OLD_KEYS.items() if k in st]
    warn = ([f'{SETTINGS} has keys mg no longer reads: {", ".join(old)}'] if old else []) + _root_troubles(root)
    if warn:
        return WARN, f'work root {root}; ' + '; '.join(warn)
    return (OK, f'work root {root}') if st.get(WORK_KEY) else (WARN, f'no "{WORK_KEY}": runs go to {root}')


def _root_troubles(root, nt=os.name == 'nt'):
    """What may go wrong with a work root there: another program that syncs the folder, and on Windows a long path."""
    path, out = root.replace('\\', '/'), []
    parts = path.lower().split('/')
    above = ['/'.join(path.split('/')[:i]) for i in range(2, len(parts) + 1)]
    by = next((who for who, (name, mark) in SYNCED.items() if any(x == name or x.startswith((f'{name} -', f'{name} (')) for x in parts)
               or mark and any(os.path.exists(f'{d}/{mark}') for d in above)), None)
    if by:
        out.append(f'{by} syncs that folder, which gets in the way of a run: put "{WORK_KEY}" outside it')
    if nt and len(root) > LONG_ROOT:
        out.append(f'its path has {len(root)} characters, and Windows stops at 260 for a file: a short one, C:\\rw say, leaves '
                   f'room (at most {LONG_ROOT})')
    return out


def _config(repo):
    try:
        got = C.values(repo)
    except C.Bad as e:
        return MISSING, str(e)
    n, jobs = got['maxAgents'][0], got['maxHeavyJobs'][0]
    return OK, f'at most {n} session{"s" * (n > 1)} and {jobs} heavy job{"s" * (jobs > 1)} at once (`mapgen config`)'


def _history(repo):
    """Whose name the history and the debriefs in git get."""
    try:
        who, bot = C.name(repo, 'editor'), C.name(repo, 'bot')
    except C.Bad as e:
        return MISSING, str(e)
    if not who:
        return WARN, f'no "editor" in {SETTINGS}: the history of the maps in git says null for who ran them'
    return OK, f'runs go into the history as {who}\'s' + (f', by {bot}' if bot else ' (no "bot" named)')


def _ffxi(repo):
    root = os.environ.get('FFXI_DIR') or local_settings(repo).get('ffxi_dir')
    if not root:
        return MISSING, f'no FFXI install named: "ffxi_dir" in {SETTINGS}, or $FFXI_DIR'
    return (OK, root) if os.path.isdir(os.path.expanduser(root)) else (MISSING, f'{root} is not there')


def _owner(repo):
    try:
        return OK, f'commits as {A.owner(repo)[0]}'
    except A.Stop as e:
        return MISSING, str(e)


def _git_user(repo):
    """Who a commit made by hand in this checkout is by; mg's own go by `_owner`."""
    who = [os.environ.get(f'GIT_AUTHOR_{k.upper()}') or A._git(repo, 'config', f'user.{k}', check=False).stdout.strip()
           for k in ('name', 'email')]
    fix = 'before a commit by hand, `git config user.name` and `user.email` in this repository'
    if not all(who):
        return WARN, f'git has no name and email to commit as: {fix}'
    try:
        same = A.owner(repo)[1] == who[1]
    except A.Stop:
        same = True
    return (OK, f'commits by hand are by {who[0]}') if same else \
        (WARN, f'commits by hand are by {who[0]} with another email than the editor\'s: {fix}')


def _said(cmd, timeout):
    """(it worked, its output or error) of a command."""
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace',
                           stdin=subprocess.DEVNULL, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as e:
        return False, str(e)
    return p.returncode == 0, (p.stdout.strip() if not p.returncode else p.stderr.strip() or p.stdout.strip())


def _claude(smoke=False):
    if not shutil.which('claude'):
        return WARN, 'no claude on PATH: `mapgen run` cannot start the roles, `mapgen advance` has them started by hand'
    ok, text = _said(['claude', '--version'], 60)
    if not ok or not smoke:
        return (OK if ok else MISSING), (text.splitlines() or ['no answer'])[0]
    ok, text = _said(SMOKE, 180)
    try:
        doc = json.loads(text)
        ok, text = ok and not doc.get('is_error'), str(doc.get('result'))
    except (ValueError, AttributeError):
        ok = False
    return (OK, 'a session answers') if ok else (MISSING, f'a session does not answer: {text[:300]}')


def _rsvg():
    return (OK, shutil.which('rsvg-convert')) if shutil.which('rsvg-convert') else \
        (MISSING, 'no rsvg-convert on PATH (package librsvg2-bin): compose and check draw with it')


def _recast(repo):
    from . import bake
    path = os.path.join(repo, bake.BAKE_BIN)
    if not os.path.exists(path):
        return MISSING, f'no {bake.BAKE_BIN}: `mapgen build-recast`'
    if os.path.getmtime(path) < os.path.getmtime(bake.BAKE_SRC):
        return WARN, f'{bake.BAKE_BIN} is older than its source: the next bake builds it again'
    return OK, bake.BAKE_BIN


def free_gb(path='/proc/meminfo'):
    """Memory a new process can have, in GB, or None where the system does not say."""
    try:
        with open(path, encoding='ascii') as fh:
            for line in fh:
                if line.startswith('MemAvailable:'):
                    return int(line.split()[1]) * 1024 / 1000 ** 3
    except OSError:
        pass
    return None


def _memory():
    gb = free_gb()
    if gb is None:
        return WARN, 'free memory not known on this system'
    return (OK if gb >= NEED_GB else WARN), f'{gb:.1f} GB free' + (
        '' if gb >= NEED_GB else f', under the {NEED_GB} GB a heavy step may take')


def doctor(repo='.', smoke=False):
    """[(name, state, text)] of what a run needs on this machine; state is ok, warning or missing. `smoke` also asks
    claude for one answer."""
    rows = [('settings', *_settings(repo))]
    if rows[0][1] != MISSING or not os.path.exists(os.path.join(repo, SETTINGS)):      # broken: the rest reads it too
        rows += [('config', *_config(repo)), ('FFXI', *_ffxi(repo)), ('commits', *_owner(repo)), ('history', *_history(repo)),
                 ('git', *_git_user(repo))]
    return rows + [('claude', *_claude(smoke)), ('rsvg-convert', *_rsvg()), ('Recast', *_recast(repo)),
                   ('memory', *_memory())]


# ---- fresh ----------------------------------------------------------------------------------------------------------

def made(bundle, hand=()):
    """Patterns in the map's folder of the files its runs make, not people: the roles' outputs, the composed map and its picture (unless
    the editors drew in it: `hand`), reports/<role>.md and the status files."""
    files = [S.checked_in(bundle, r) for r in N.NOTE_ROLES] + [N.status_path(bundle, r) for r in N.NOTE_ROLES]
    return [n for r in N.ROLES for n in S.ROLES[r].made] + ([] if hand else ['map.svg', picture.FILE]) + \
        [os.path.relpath(p, bundle.zone).replace(os.sep, '/') for p in files]


def _head(repo, path):
    """The file as committed, or None."""
    p = subprocess.run(['git', '-C', repo, 'show', f'HEAD:./{path}'], capture_output=True, stdin=subprocess.DEVNULL)
    return None if p.returncode else p.stdout


def _unexplained(bundle, repo, paths):
    """The map's uncommitted changes, as git status gives them, that a `fresh` stopped part way did not make: it deletes
    what `made` names, withdraws the open findings and marks the history."""
    from . import findings as F
    from .compose import hand_work
    said = A._git(repo, 'status', '--porcelain', '--no-renames', '--untracked-files=all', '-z', '--', *paths).stdout
    zone = os.path.relpath(bundle.zone, repo).replace(os.sep, '/')
    top = A._git(repo, 'rev-parse', '--show-prefix').stdout.strip()
    out = []
    for line in filter(None, said.split('\0')):
        how, path = line[:2].strip(), line[3:].removeprefix(top)
        name = path.removeprefix(f'{zone}/')
        if how == 'D' and name == 'map.svg':         # hand work in it would have kept it
            with tempfile.TemporaryDirectory() as d:
                was = os.path.join(d, name)
                with open(was, 'wb') as fh:
                    fh.write(_head(repo, path) or b'<svg/>')
                if not hand_work(was, repo):
                    continue
        elif how == 'D' and any(fnmatch.fnmatch(name, n) for n in made(bundle)):
            continue
        elif how == 'M' and name == F.FILE:
            was, now_ = json.loads(_head(repo, path) or b'{"findings": []}'), F.load(bundle)
            F.withdraw_open(was, '', '')
            for f in was['findings'] + now_['findings']:
                if f['history'][-1].get('fresh'):
                    f['history'][-1].update(by='', at='', text='')
            if was == now_:
                continue
        elif how == 'M' and name in {f'{r}.history.json' for r in N.NOTE_ROLES}:
            with open(os.path.join(bundle.zone, name), encoding='utf-8') as fh:
                if H.only_marked(_head(repo, path) or b'', fh.read()):
                    continue
        out.append(line)
    return out


def fresh(bundle, by, repo='.', force=False):
    """Drop the map's run and everything its runs made, and commit that. Returns [lines]. SystemExit, with nothing
    changed, while an agent may be at work (`force`: it is dead) or the map has uncommitted changes."""
    from . import archive
    from . import findings as F
    from .compose import hand_work
    if not os.path.isdir(bundle.zone):
        raise SystemExit(f'{bundle.zone}: no such map')
    archive.put_back(bundle)
    A._clear_torn(bundle)
    dirty = _unexplained(bundle, repo, A.stage_paths(bundle, repo))
    if dirty:
        raise SystemExit('\n'.join([f'{bundle.map}: commit or restore these first, a fresh run drops what the map has:',
                                    *dirty]))
    try:
        A.owner(repo)                             # who the commit is by: asked before anything goes
    except A.Stop as e:
        raise SystemExit(str(e)) from None
    doc, composed = F.load(bundle), os.path.join(bundle.zone, 'map.svg')
    hand = hand_work(composed, repo) if os.path.exists(composed) else []
    worked = os.path.isdir(bundle.root) and set(os.listdir(bundle.root)) - {'run.lock'}
    out = [f'archived: {archive.archive(bundle, force=force, command='fresh')}'] if worked else []
    before = F.text(doc)
    gone = F.withdraw_open(doc, by, 'fresh run')
    if F.text(doc) != before:
        F.save(bundle, doc)
    if gone:
        out.append(f'withdrawn: {", ".join(gone)}')
    drop = sorted({p for n in made(bundle, hand) for p in glob.glob(os.path.join(glob.escape(bundle.zone), n))
                   if os.path.isfile(p)})
    for p in drop:
        os.remove(p)
    out.append('removed: ' + (', '.join(os.path.relpath(p, bundle.zone).replace(os.sep, '/') for p in drop) or 'nothing'))
    n = H.mark_fresh(bundle, by)
    if n:
        out.append(f'history: kept, {n} roles start without it')
    mine, empty = H.mark_zone_fresh(bundle, by)
    if empty:
        out.append('history: every map of the zone was made fresh, so the zone reviewer starts without its own too')
    shutil.rmtree(bundle.extract, ignore_errors=True)             # the replay of the trim that went
    kept = sum(len(N.notes(bundle, r)) for r in N.NOTE_ROLES)
    out.append(f'kept: {kept} remarks of the editors and {len(doc["findings"])} findings'
               + (f', and map.svg for the hand work in it ({", ".join(hand)})' if hand else ''))
    try:
        c = A.commit(bundle, 'fresh run: the outputs and status files removed', repo, [os.path.relpath(mine, repo)] if mine else [])
    except A.Stop as e:
        raise SystemExit('\n'.join([*out, str(e)])) from None
    return out + ([f'committed: {c}'] if c else []) + [f'next: `mapgen run {bundle.map}`']
