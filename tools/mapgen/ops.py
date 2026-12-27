"""Looking after a machine and a map: `mapgen doctor` and `mapgen fresh <map>` (tooling plan B.7). Our own code.

`doctor` says whether this checkout and this computer can run mapgen: one line per thing a run needs, and how to mend
what is wrong on this system. It suggests maxAgents, maxHeavyJobs and maxLightJobs for the computer's memory and
processors. It writes nothing, and only what it checked before 2026-12-22 can be `missing`; the rest warns.

`fresh` makes a map ready to be drawn from nothing: its run is archived, the roles' outputs, reports/<role>.md and status
files go, and what the editors made stays: every <role>.feedback.json, findings.json, whose open findings are withdrawn
(`fresh run`), so a note that cites F012 still finds it and no id is used again, and a map.svg with hand work in it, which
the next compose carries over. The next run gets nothing of the old agents' work: no handoffs or reports of
theirs, and not what they answered to a finding (findings.for_agents). One thing it does get (Akaden, 2026-12-25): where
the labels were, labels.before.json (oldlabels.py). The map's history (history.py) stays in git, with a
mark at its end: roles get only what comes after it. Stopped part way, it goes on when it is run again.
"""
import fnmatch
import glob
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile

from . import advance as A
from . import alternate as AL
from . import artifacts as AF
from . import byhand as BH
from . import config as C
from . import downloads as D
from . import history as H
from . import notes as N
from . import oldlabels as OL
from . import osys
from . import picture
from . import sandbox as S
from .bundle import SETTINGS, WORK_KEY, local_settings, work_root
from .imgio import atomic_write

NEED_GB = 8                                 # free memory for a heavy step: 7.0 GB at the most (2026-12-23), and some room
SMALL_GB = 4                                # the same for a city or a dungeon: 3.3 GB at the most
NEED_DISK_GB = 20                           # free on the work root's disk: the caches and runs of a few zones
OLD_KEYS = {'owner': 'editor', 'ownerName': 'editorName', 'ownerEmail': 'editorEmail'}     # of before 2026-12-22
LONG_ROOT = 60                              # characters: the longest path in a run is some 140 more
# programs that sync a folder with a server: the folder's name, and a file they keep in it
SYNCED = {'OneDrive': ('onedrive', None), 'Dropbox': ('dropbox', '.dropbox.cache'), 'Google Drive': ('google drive', None),
          'iCloud': ('iclouddrive', None), 'Nextcloud': ('nextcloud', None), 'Syncthing': ('syncthing', '.stfolder')}
OK, WARN, MISSING = 'ok', 'warning', 'missing'
UV_OLDEST = (0, 13, 17)                     # 0.13.0 cannot fetch the pinned Python 3.13.18; 0.13.17 can (Bev, 2026-12-22)
SMOKE = ['claude', '-p', '--model', 'haiku', '--output-format', 'json', 'Reply with the word ok.']


# ---- doctor ---------------------------------------------------------------------------------------------------------

def _settings(repo):
    """(state, text) of local.settings.json: there, readable, and naming what a run reads."""
    path = os.path.join(repo, SETTINGS)
    if not os.path.exists(path):
        main = A._git(repo, 'rev-parse', '--path-format=absolute', '--git-common-dir', check=False).stdout.strip()
        src = os.path.join(os.path.dirname(main), SETTINGS) if main else ''
        there = os.path.exists(src) and os.path.abspath(src) != os.path.abspath(path)
        return MISSING, f'no {SETTINGS} here: ' + (f'cp {src.replace(os.sep, "/")} .' if there else 'docs/mapgen/INSTALL.md says what is in it')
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


def _root_troubles(root, nt=osys.WINDOWS):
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


def _system():
    return 'windows' if osys.WINDOWS else 'macos' if osys.MACOS else 'linux'


def _mg():
    return '.\\mg.cmd' if osys.WINDOWS else './mg'


# How to mend what a check finds, on each system (docs/mapgen/INSTALL.md has the rest).
MEND = {
    'git': {'linux': 'install git with the package manager (Debian, Ubuntu: `sudo apt-get install git`)',
            'windows': '`winget install --id Git.Git -e`, which brings Git Bash and asks for an administrator',
            'macos': '`xcode-select --install`'},
    'git bash': {'windows': 'install Git for Windows (`winget install --id Git.Git -e`), or name its bash.exe in '
                            '$CLAUDE_CODE_GIT_BASH_PATH'},
    'gh': {'linux': 'install gh (docs/mapgen/INSTALL.md, step 0), then `gh auth login`',
           'windows': '`winget install --id GitHub.cli -e`, then `gh auth login`', 'macos': '`brew install gh`, then `gh auth login`'},
    'claude': {'linux': '`curl -fsSL https://claude.ai/install.sh | bash`',
               'windows': 'in PowerShell, `irm https://claude.ai/install.ps1 | iex`, then %USERPROFILE%\\.local\\bin on PATH '
                          '(docs/mapgen/INSTALL.md, step 9)',
               'macos': '`curl -fsSL https://claude.ai/install.sh | bash`'},
    'uv': {'linux': '`curl -LsSf https://astral.sh/uv/install.sh | sh`', 'windows': '`winget install --id astral-sh.uv -e`',
           'macos': '`brew install uv`'},
    'opengl': {'linux': 'an EGL driver: `sudo apt-get install libegl1 libgl1` (Debian, Ubuntu), or the graphics card\'s',
               'windows': 'the current driver of the graphics card, from its maker', 'macos': 'the system\'s OpenGL'},
}


def mend(what):
    return MEND[what].get(_system()) or next(iter(MEND[what].values()))


def git_bash(git=None, isfile=os.path.isfile):
    """Git for Windows' bash.exe, which Claude Code needs on Windows: $CLAUDE_CODE_GIT_BASH_PATH, else the bin/bash.exe
    of the Git that `git` (its git.exe) belongs to, else the default install's. None when there is none."""
    tries = [os.environ.get('CLAUDE_CODE_GIT_BASH_PATH')]
    if git:
        up = os.path.dirname(git)
        for _ in range(3):                    # Git\cmd\git.exe, Git\bin\git.exe, Git\mingw64\bin\git.exe
            up = os.path.dirname(up)
            tries.append(os.path.join(up, 'bin', 'bash.exe'))
    tries.append(os.path.join(os.environ.get('ProgramFiles', r'C:\Program Files'), 'Git', 'bin', 'bash.exe'))
    return next((t for t in tries if t and isfile(t)), None)


def _git_program(windows=None):
    windows = osys.WINDOWS if windows is None else windows
    if not shutil.which('git'):
        return WARN, f'no git on PATH: {mend("git")}'
    ok, text = _said(['git', '--version'], 30)
    if not ok or not windows:
        return (OK if ok else WARN), text.splitlines()[0] if text else 'no answer'
    named = os.environ.get('CLAUDE_CODE_GIT_BASH_PATH')
    if named and not os.path.isfile(named):          # claude goes by it, not by the Git Bash mg would find
        return WARN, f'{text}, but $CLAUDE_CODE_GIT_BASH_PATH names {named}, which is not there: name the bash.exe of ' \
                     'Git for Windows in it, or remove it'
    bash = git_bash(shutil.which('git'))
    return (OK, f'{text}, Git Bash {bash}') if bash else (WARN, f'{text}, but no Git Bash for claude: {mend("git bash")}')


def _gh():
    if not shutil.which('gh'):
        return WARN, f'no gh on PATH: no pull request can be opened: {mend("gh")}'
    ok, text = _said(['gh', '--version'], 30)
    version = (text.splitlines() or ['gh'])[0]
    ok, text = _said(['gh', 'auth', 'status', '--hostname', 'github.com'], 30)
    who = re.search(r'account (\S+)', text)
    if not ok:
        return WARN, f'{version}, not signed in to github.com: `gh auth login`'
    return OK, f'{version}, signed in' + (f' as {who.group(1)}' if who else '')


def claude_off_path(home=None):
    """Windows: the claude.exe its installer puts in %USERPROFILE%\\.local\\bin, a folder it does not add to PATH."""
    path = os.path.join(home or os.path.expanduser('~'), '.local', 'bin', 'claude.exe')
    return path if os.path.isfile(path) else None


def _claude(smoke=False, windows=None):
    windows = osys.WINDOWS if windows is None else windows
    exe = shutil.which('claude')
    there = not exe and windows and claude_off_path()
    if there:
        return WARN, f'{there} is there, but its folder is not on PATH (claude\'s installer does not put it there): ' \
                     'add %USERPROFILE%\\.local\\bin to the user\'s PATH (docs/mapgen/INSTALL.md, step 9)'
    if not exe:
        return WARN, f'no claude on PATH: `mapgen run` cannot start the roles, `mapgen advance` has them started by hand: ' \
                     f'{mend("claude")}'
    if windows and not exe.lower().endswith('.exe'):
        return WARN, f'{exe} is no .exe (an npm install?), and mg starts sessions only with a real claude.exe: {mend("claude")}'
    ok, text = _said(['claude', '--version'], 60)
    if not ok or not smoke:
        return (OK if ok else MISSING), 'claude ' + (text.splitlines() or ['gives no version'])[0]
    ok, text = _said(SMOKE, 180)
    try:
        doc = json.loads(text)
        ok, text = ok and not doc.get('is_error'), str(doc.get('result'))
    except (ValueError, AttributeError):
        ok = False
    return (OK, 'a session answers') if ok else (MISSING, f'a session does not answer: {text[:300]}')


def _uv():
    exe = os.environ.get('UV') or shutil.which('uv')
    if not exe:
        return WARN, f'no uv on PATH: the wrappers and `mg install` run through it: {mend("uv")}'
    ok, text = _said([exe, '--version'], 30)
    said = (text.splitlines() or ['uv gives no version'])[0]
    got = re.match(r'uv (\d+)\.(\d+)\.(\d+)', said)
    if not ok or not got:
        return WARN, said
    if tuple(map(int, got.groups())) < UV_OLDEST:
        return WARN, f'{said}: older than {".".join(map(str, UV_OLDEST))}, the oldest that can fetch the pinned Python: ' \
                     '`uv self update` (or the package manager\'s update, where it installed uv)'
    return OK, said


def _python(version=sys.version_info):
    text = f'Python {".".join(map(str, version[:3]))}'
    return (OK, text) if version >= (3, 12) else (WARN, f'{text}: mapgen needs 3.12 or newer: `uv python install 3.13`')


def _fonts():
    missing = D.fonts_missing()
    if missing:
        return WARN, f'no {" and no ".join(missing)}: the labels fall back to another font and change size: ' \
                     f'`{_mg()} install fonts`'
    return OK, ', '.join(D.FAMILIES)


def _rsvg():
    mine, theirs = D.rsvg_convert(), shutil.which('rsvg-convert')
    if mine:
        return (OK, mine) if D.rsvg_current() else \
            (WARN, f'{mine} is not the librsvg that librsvg.lock.json names: `{_mg()} install rsvg`')
    if theirs:
        return OK, f'{theirs}, the system\'s'
    how = '`brew install librsvg`' if _system() == 'macos' else f'`{_mg()} install rsvg`'
    return MISSING, f'no rsvg-convert: compose and check draw with it: {how}'


def _recast(repo):
    from . import bake
    path = os.path.join(repo, bake.BAKE_BIN)
    if not os.path.exists(path):
        return MISSING, f'no {bake.BAKE_BIN}: `{_mg()} install recast`'
    if os.path.getmtime(path) < os.path.getmtime(bake.BAKE_SRC):
        return WARN, f'{bake.BAKE_BIN} is older than its source: the next bake builds it again'
    return OK, bake.BAKE_BIN


GL_PROBE = ("import sys, moderngl\n"
            "kw = {'backend': 'egl'} if sys.platform.startswith('linux') else {}\n"
            "print(moderngl.create_standalone_context(**kw).info['GL_RENDERER'])")


def _opengl():
    """The context texture.py asks for, in a process of its own: a driver that fails may take its process down."""
    ok, text = _said([sys.executable, '-c', GL_PROBE], 60)
    if ok:
        return OK, (text.splitlines() or ['a context'])[-1]
    return WARN, f'no OpenGL context ({(text.splitlines() or ["no answer"])[-1][:200]}): texture and extract cannot ' \
                 f'draw: {mend("opengl")}'


def _memory(total, free):
    if free is None:
        return WARN, (f'{total:.0f} GB, ' if total else '') + 'free memory not known on this system'
    return (OK if free >= NEED_GB else WARN), (f'{total:.0f} GB, ' if total else '') + f'{free:.1f} GB free' + (
        '' if free >= NEED_GB else f', under the {NEED_GB} GB a large outdoor map may need (a city or a dungeon: {SMALL_GB})')


def _existing(path):
    while not os.path.exists(path) and os.path.dirname(path) != path:
        path = os.path.dirname(path)
    return path


def _disk(root):
    try:
        gb = shutil.disk_usage(_existing(root)).free / 1000 ** 3
    except OSError as e:                       # a drive that is not there (Z:\work)
        return WARN, f'the disk of the work root cannot be read ({e}): a "{WORK_KEY}" on a disk this computer has'
    if gb >= NEED_DISK_GB:
        return OK, f'{gb:.0f} GB free for the work root'
    return WARN, f'{gb:.1f} GB free for the work root, under the {NEED_DISK_GB} GB the caches and runs of a few zones ' \
                 f'take: free some (`{_mg()} archive --sweep`), or move "{WORK_KEY}" to a larger disk'


def within(top, path, pathmod=os.path):
    """Whether `path` is `top` or in it. A path on another drive or share is not (commonpath raises for it)."""
    try:
        return pathmod.commonpath([top, path]) == top
    except ValueError:
        return False


def _work_place(repo, root, windows=None):
    """Whether the work root's folder is a good place for it. A sync program and a long path on Windows are the
    settings line's (`_root_troubles`)."""
    windows = osys.WINDOWS if windows is None else windows
    bad, low = [], root.lower().replace('\\', '/')
    if low.startswith(tempfile.gettempdir().lower().replace('\\', '/').rstrip('/') + '/'):
        bad.append('in a temporary folder, which the system empties: a lasting one')
    if windows and low.startswith('//'):
        bad.append('on a network share, slow for the caches: a local disk')
    if within(os.path.abspath(repo), os.path.abspath(root)) and \
            A._git(repo, 'check-ignore', '-q', os.path.join(os.path.abspath(root), ''), check=False).returncode == 1:
        bad.append('in the repository, and git does not ignore it: under build/, or outside the repository')
    return (WARN, f'{root}: ' + '; '.join(bad)) if bad else (OK, root)


SYSTEM_GB = {True: 4, False: 2}             # memory the system itself takes, on Windows and elsewhere


def suggest(total_gb, cpus, windows=False):
    """maxAgents, maxHeavyJobs and maxLightJobs for a computer with this memory (GB) and these processors.

    From the benchmark of 2026-12-23, on one Linux computer with 6 processors and 20 GB: a session takes 0.3 to 1.7 GB with
    what it runs for a city or a dungeon and up to about 4 for an outdoor map, a light step up to 3 and a heavy one up to
    7. They seldom peak at once: 4 sessions, 1 heavy step and 2 light ones ran well there, and so did 8, 2 and 3. Other
    computers, and all of Windows, are worked out from that.

    Sessions: what the system (SYSTEM_GB), a heavy step (NEED_GB) and one session at its peak (4) leave, 1 GB each; at most
    2 more than there are processors, and at most 8, the most that was tried. A second heavy step from 28 GB beside the
    system and 8 processors on. A light step for every 4 GB over 8, at most 2, or more from 18 processors on."""
    room = total_gb - SYSTEM_GB[windows]
    agents = max(1, min(cpus + 2, 8, int(room - NEED_GB - 4)))
    heavy = 2 if room >= 28 and cpus >= 8 else 1
    light = max(1, min(max(2, cpus // 6), int((total_gb - 8) // 4)))
    return {'maxAgents': agents, 'maxHeavyJobs': heavy, 'maxLightJobs': light}


def _suggested(repo, total, windows=None):
    windows = osys.WINDOWS if windows is None else windows
    cpus = os.cpu_count() or 1
    if not total:
        return WARN, 'memory not known on this system: no values to suggest'
    want = suggest(total, cpus, windows)
    text = f'for {total:.0f} GB and {cpus} processors: ' + ', '.join(f'{k} {v}' for k, v in want.items())
    try:
        now = {k: C.value(repo, k) for k in want}
    except C.Bad:
        now = None
    if now and now != want:
        text += f' (set: {", ".join(f"{k} {v}" for k, v in now.items())}; change them in {SETTINGS} if you like)'
    elif now:
        text += ', as set'
    if total - SYSTEM_GB[windows] < NEED_GB + 2:
        small = total - SYSTEM_GB[windows] < NEED_GB
        return WARN, text + f'. A heavy step (setup, cut, texture) may take {NEED_GB} GB on a large outdoor map, which ' + \
            ('does not fit' if small else 'hardly fits') + ' beside ' + ('Windows' if windows else 'the system') + \
            (f': draw cities and dungeons only ({SMALL_GB} GB), with' if small else ': draw those with') + ' other programs closed'
    return OK, text


# The checks of before 2026-12-22: one of them that cannot run is missing, as its traceback was, and stops the doctor's
# exit code; one of the checks added since then only warns.
OLD = {'settings', 'config', 'FFXI', 'commits', 'history', 'git', 'claude', 'rsvg-convert', 'Recast'}


def _check(name, f, *args):
    """(name, state, text) of one check. One that fails says so, so that the other lines still show."""
    try:
        return (name, *f(*args))
    except Exception as e:                      # noqa: BLE001 - the doctor reports, whatever a check meets
        return name, MISSING if name in OLD else WARN, f'the check itself failed: {type(e).__name__}: {e}'


def doctor(repo='.', smoke=False):
    """[(name, state, text)] of what a run needs on this machine; state is ok, warning or missing. `smoke` also asks
    claude for one answer. It writes nothing."""
    rows = [_check('settings', _settings, repo)]
    readable = rows[0][1] != MISSING or not os.path.exists(os.path.join(repo, SETTINGS))   # broken: the rest reads it too
    if readable:
        rows += [_check('config', _config, repo), _check('FFXI', _ffxi, repo), _check('commits', _owner, repo),
                 _check('history', _history, repo), _check('git', _git_user, repo)]
    rows += [_check('git program', _git_program), _check('gh', _gh), _check('claude', _claude, smoke), _check('uv', _uv),
             _check('Python', _python), _check('fonts', _fonts), _check('rsvg-convert', _rsvg),
             _check('Recast', _recast, repo), _check('OpenGL', _opengl)]
    try:
        total, free = osys.memory_gb()
        total = total and math.ceil(total)      # as it is sold: the system reports a little less
    except Exception:                           # noqa: BLE001
        total = free = None
    rows.append(('memory', *_memory(total, free)))
    if readable:
        try:
            root = os.path.abspath(work_root(repo))
        except Exception as e:                  # noqa: BLE001
            rows.append(('work root', WARN, f'the check itself failed: {type(e).__name__}: {e}'))
        else:
            rows += [_check('disk', _disk, root), _check('work root', _work_place, repo, root)]
    return rows + [_check('suggested', _suggested, repo, total)]


# ---- fresh ----------------------------------------------------------------------------------------------------------

def made(bundle, hand=()):
    """Patterns in the map's folder of the files its runs make, not people: the roles' outputs, the composed map and its picture (unless
    the editors drew in it: `hand`), reports/<role>.md and the status files."""
    files = [S.checked_in(bundle, r) for r in N.NOTE_ROLES] + [N.status_path(bundle, r) for r in N.NOTE_ROLES]
    return [AL.PATCH, AL.BUILT, AL.IGNORE] + [n for r in N.ROLES for n in S.ROLES[r].made] + ([] if hand else ['map.svg', picture.FILE]) + \
        [os.path.relpath(p, bundle.zone).replace(os.sep, '/') for p in files]


def _by_hand(bundle):
    """{file: its bytes} what an editor did in labels.json and decor.svg, which stays (SPEC 50). An alternate's decor.svg goes: it is built
    from the patch, and nothing of it can stay without one."""
    names = ['labels.json'] + ([] if AL.is_one(bundle) else ['decor.svg'])
    found = {n: BH.left(n, AL._read(os.path.join(bundle.zone, n)) or b'') for n in names}
    return {n: data for n, data in found.items() if data}


def _head(repo, path):
    """The file as committed, or None."""
    p = subprocess.run(['git', '-C', repo, 'show', f'HEAD:./{path}'], capture_output=True, stdin=subprocess.DEVNULL)
    return None if p.returncode else p.stdout


def _unexplained(bundle, repo, paths):
    """The map's uncommitted changes, as git status gives them, that a `fresh` stopped part way did not make: it deletes
    what `made` names, writes the labels' old places, withdraws the open findings and marks the history."""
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
        elif how == 'D' and name.startswith(f'{AF.FOLDER}/'):
            continue
        elif how == 'D' and any(fnmatch.fnmatch(name, n) for n in made(bundle)):
            continue
        elif how == 'M' and name in ('labels.json', 'decor.svg') and AL._read(os.path.join(bundle.zone, name)) == BH.left(name, _head(repo, path) or b''):
            continue
        elif how in ('??', 'A', 'M') and name == OL.FILE:
            with open(os.path.join(bundle.zone, name), encoding='utf-8') as fh:
                try:
                    if fh.read() == OL.text(bundle, lambda n: _head(repo, f'{zone}/{n}')):
                        continue
                except OL.BROKEN:
                    pass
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
    AL.ready(bundle)                              # an edit that git cannot see goes into the patch, which it can
    dirty = _unexplained(bundle, repo, A.stage_paths(bundle, repo))
    if dirty:
        raise SystemExit('\n'.join([f'{bundle.map}: commit or restore these first, a fresh run drops what the map has:',
                                    *dirty]))
    try:
        A.owner(repo)                             # who the commit is by: asked before anything goes
    except A.Stop as e:
        raise SystemExit(str(e)) from None
    places, said = OL.now(bundle)
    mine = _by_hand(bundle)
    old = os.path.join(bundle.zone, OL.FILE)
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
                   if os.path.isfile(p)}, key=lambda p: ((AL.PATCH, AL.IGNORE).index(os.path.basename(p)) + 1 if os.path.basename(p) in (AL.PATCH, AL.IGNORE) else 0, p))     # an alternate is one until its files are gone
    if places:
        atomic_write(old, places)
    for p in drop:
        name = os.path.relpath(p, bundle.zone)
        atomic_write(p, mine[name]) if name in mine else os.remove(p)
    drop = [p for p in drop if os.path.relpath(p, bundle.zone) not in mine]
    out.append('removed: ' + (', '.join(os.path.relpath(p, bundle.zone).replace(os.sep, '/') for p in drop) or 'nothing'))
    if mine:
        out.append(f'kept: what an editor did by hand in {", ".join(mine)}')
    n = H.mark_fresh(bundle, by)
    if n:
        out.append(f'history: kept, {n} roles start without it')
    zone_marked, empty = H.mark_zone_fresh(bundle, by)
    more = [os.path.relpath(zone_marked, repo)] if zone_marked else []
    if empty:
        AF.fresh(os.path.dirname(bundle.zone))
        theirs = os.path.relpath(os.path.join(os.path.dirname(bundle.zone), AF.FOLDER), repo).replace(os.sep, '/')
        more += [theirs] if A._git(repo, 'ls-files', '--', theirs).stdout else []
        out.append('history: every map of the zone was made fresh, so the zone reviewer starts without its own too')
    if AF.fresh(bundle.zone):
        out.append(f'removed: {AF.FOLDER}/, the roles\' files of earlier runs (git has them)')
    shutil.rmtree(bundle.extract, ignore_errors=True)             # the replay of the trim that went
    kept = sum(len(N.notes(bundle, r)) for r in N.NOTE_ROLES)
    out.append(f'kept: {kept} remarks of the editors and {len(doc["findings"])} findings'
               + (f', and map.svg for the hand work in it ({", ".join(hand)})' if hand else ''))
    out += said + ([f'kept: {OL.FILE}, where the labels were'] if os.path.exists(old) else [])
    try:
        c = A.commit(bundle, 'fresh run: the outputs and status files removed', repo, more)
    except A.Stop as e:
        raise SystemExit('\n'.join([*out, str(e)])) from None
    return out + ([f'committed: {c}'] if c else []) + [f'next: `mapgen run {bundle.map}`']
