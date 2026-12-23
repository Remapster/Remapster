"""A git repository in each role's sandbox (the owner, 2026-12-20): the agent can make mistakes and go back.

agent-in makes it on a first run, with everything it placed as the first commit; a refresh commits the new inputs
("inputs for round N"); `agent-in --force` keeps the history and commits the fresh start; agent-out first commits what
the role left, whether it then takes the outputs or refuses them. The agent may commit, look back and undo as it likes.
The pictures mg makes and can make again stay out, through the repository's own exclude file (`exclude`); everything
the role writes goes in.

The repository is the sandbox's alone: its identity is mg's (IDENTITY, in its own config, so an agent's commit never
carries an editor's name), it has no remote and nothing pushes it. It lives in <sandbox>/.git: the sandbox's checks
(L11) and refreshes leave that folder alone, agent-out copies only the named outputs, and `archive` packs it with the
run. A sandbox is in the work root, outside the Remapster checkout (or in its ignored build/). Git is a help, not a
gate: when git is missing or a command fails, mg says so in the log and goes on.
"""
import logging
import os
import shutil
import subprocess
import time

from . import osys

log = logging.getLogger(__name__)

GIT = '.git'
PROGRESS = 'refs/mapgen/progress'       # the timer's own refs (progress.py), never the role's branch
IDENTITY = {'user.name': 'mg', 'user.email': 'mg@remapster.invalid'}
CONFIG = {**IDENTITY, 'commit.gpgsign': 'false', 'tag.gpgsign': 'false', 'core.hooksPath': os.devnull,
          'core.autocrlf': 'false', 'core.eol': 'lf',    # an agent's checkout on Windows leaves placed files as they were
          'gc.auto': '0'}      # a commit never stops to pack the pictures; `git gc` by hand still can
# mg's own calls override what the agent may have put in the repository's config: no hook or monitor runs in mg
FORCED = ('-c', f'core.hooksPath={os.devnull}', '-c', 'core.fsmonitor=false', '-c', 'core.autocrlf=false',
          '-c', 'commit.gpgsign=false', *(x for k, v in IDENTITY.items() for x in ('-c', f'{k}={v}')))


def has_repo(folder):
    """Whether the sandbox has its own repository: a real .git folder, never a link or a `gitdir:` file (they could
    point mg's commits at another repository, the Remapster checkout's say)."""
    p = os.path.join(folder, GIT)
    return os.path.isdir(p) and not os.path.islink(p)


def foreign(folder):
    """Why the sandbox's .git is not its own repository, or None."""
    p = os.path.join(folder, GIT)
    if os.path.islink(p):
        return f'{GIT} is a link'
    if os.path.exists(p) and not os.path.isdir(p):
        return f'{GIT} is a file'
    return None


def _git(folder, *args, env=None, timeout=None):
    """Run git in the sandbox, with its own config only: none of the person's (signing, hooks, a template). `env`: more
    of its environment."""
    more = env or {}
    env = {**os.environ, 'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_CONFIG_NOSYSTEM': '1', 'GIT_ATTR_NOSYSTEM': '1',
           'GIT_TERMINAL_PROMPT': '0'}
    for k in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE'):          # mg may run inside another repo's hook
        env.pop(k, None)
    return subprocess.run(['git', *FORCED, '-C', folder, *args], capture_output=True, text=True, encoding='utf-8',
                          errors='replace', env={**env, **more}, stdin=subprocess.DEVNULL, timeout=timeout)


def _ok(r, what, folder):
    if r.returncode:
        log.warning(f'{folder}: git {what} failed: {(r.stderr or r.stdout).strip()[:300]}')
    return not r.returncode


def init(folder, message, leave_out=None):
    """Make the sandbox's repository, if there is none, and commit everything in it but `leave_out` (`exclude`).
    Returns the commit's seconds and hash, or None when git is missing or failed."""
    if shutil.which('git') is None:
        log.warning(f'{folder}: no git: the sandbox gets no repository')
        return None
    if foreign(folder):
        log.warning(f'{folder}: {foreign(folder)}: mg commits nothing there')
        return None
    if not has_repo(folder):
        if not _ok(_git(folder, 'init', '-q'), 'init', folder):
            return None
        for k, v in CONFIG.items():
            _git(folder, 'config', k, v)
    if leave_out is not None:
        exclude(folder, leave_out)
    return commit(folder, message, allow_empty=True)


def commit(folder, message, allow_empty=False):
    """Commit all the sandbox holds (new, changed and gone files) as mg. (seconds, hash), (seconds, None) when there
    was nothing to commit, None when there is no repository or git failed."""
    if not has_repo(folder) or shutil.which('git') is None:
        return None
    t0 = time.time()
    if not _ok(_git(folder, 'add', '-A'), 'add', folder):
        return None
    if not allow_empty and not _git(folder, 'status', '--porcelain').stdout.strip():
        return round(time.time() - t0, 2), None
    args = ['commit', '-q', '--no-verify', '-m', message] + (['--allow-empty'] if allow_empty else [])
    if not _ok(_git(folder, *args), 'commit', folder):
        return None
    head = _git(folder, 'rev-parse', '--short', 'HEAD').stdout.strip()
    return round(time.time() - t0, 2), head


def exclude(folder, patterns):
    """Leave mg's pictures out of the repository (the owner, 2026-12-20): the ones mg makes again and the role cannot
    edit; everything the role writes stays in. `patterns` (gitignore lines, from the sandbox's top) go in the
    repository's own exclude file, rewritten each time; a file tracked before that one now matches is untracked (its
    old commits keep it)."""
    if not has_repo(folder):
        return
    os.makedirs(os.path.join(folder, GIT, 'info'), exist_ok=True)
    with open(os.path.join(folder, GIT, 'info', 'exclude'), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write("# mg's pictures: made again by mg, not the role's to edit (sandgit.exclude)\n" +
                 ''.join(f'{x}\n' for x in sorted(set(patterns))))
    r = _git(folder, 'ls-files', '-z', '--cached', '--ignored', '--exclude-standard')
    tracked = [x for x in r.stdout.split('\0') if x]
    for i in range(0, len(tracked), 200):
        _ok(_git(folder, 'rm', '-q', '--cached', '--', *tracked[i:i + 200]), 'rm --cached', folder)


def head(folder):
    """The full hash of the sandbox repository's HEAD, or None."""
    if not has_repo(folder) or shutil.which('git') is None:
        return None
    return _git(folder, 'rev-parse', '-q', '--verify', 'HEAD').stdout.strip() or None


def log_lines(folder, n=20):
    """The sandbox repository's last commits, newest first, as `hash subject` lines ([] when there is none)."""
    if not has_repo(folder):
        return []
    return _git(folder, 'log', f'-{n}', '--format=%h %s').stdout.splitlines()


def hold(folder, aside):
    """Set the sandbox's repository aside (`aside`, beside the sandbox) while `agent-in --force` replaces the folder."""
    if has_repo(folder) and not os.path.exists(aside):
        osys.rename(os.path.join(folder, GIT), aside)


def put_back(aside, folder):
    """The repository set aside, into the sandbox that has none: after the fresh start, or after one that was
    stopped half way (the history is never lost to it)."""
    if os.path.isdir(aside) and os.path.isdir(folder) and not os.path.lexists(os.path.join(folder, GIT)):
        osys.rename(aside, os.path.join(folder, GIT))


def history_names(folder):
    """Every path any commit or stash of the sandbox's repository ever held (for L11's name checks). Not the timer's
    commits (progress.py): a file the role made and removed between its own commits never failed it."""
    if not has_repo(folder) or shutil.which('git') is None:
        return []
    r = _git(folder, 'rev-list', '--objects', f'--exclude={PROGRESS}/*', '--all', '--reflog')
    return sorted({ln.split(' ', 1)[1] for ln in r.stdout.splitlines() if ' ' in ln})
