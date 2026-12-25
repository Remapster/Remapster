"""`mapgen q next N`: claim the N oldest free regeneration tickets and start their runs (SPEC 48). Our own code.

Each map gets a checkout and a branch of its own beside this one, `../mapgen-9-3-1` on `mapgen/9-3-1`, from origin/master: a map's pull
request holds that map alone. The hand-drawn maps are left out of it, and it uses this checkout's work root and settings. There
`mapgen wait` runs the map to its end, as it does for any run, so the computer's limits on sessions and heavy steps hold: a run over
them waits. Nobody else's ticket is touched, also when two computers do this at one time (mapqueue.claim).

It stays until every run has ended or stopped, and can be stopped itself at any time: `mapgen wait <map>` in the map's checkout goes on.
A run that could not start at all, before any role's session, gives its ticket back.
"""
import collections
import json
import os
import re
import shutil
import subprocess
import sys
import threading

from . import mapqueue as Q
from . import rendered as RD

BRANCH = 'mapgen'
MAIN = 'origin/master'
WITHOUT = ('/*', '!/addons/remapster/img/maps/')      # the checkout's files: no role needs the hand-drawn maps
NOT_STARTED = 'its run could not start'     # on the ticket; the reason, which may name a path, is said here alone


class Cannot(Exception):
    """This run cannot start; the message says why."""


def _git(repo, *args):
    p = subprocess.run(['git', '-C', repo, *args], capture_output=True, text=True, encoding='utf-8', errors='replace',
                       stdin=subprocess.DEVNULL)
    if p.returncode:
        raise Cannot(f'git {args[0]}: {(p.stderr or p.stdout).strip()[-500:]}')
    return p.stdout


def next_name(key, repo='.'):
    """(branch, folder) of the map's next run: numbered after the branches there are, here and on GitHub."""
    stem = key.replace('/', '-')
    refs = _git(repo, 'for-each-ref', '--format=%(refname)', 'refs/heads', 'refs/remotes').split()
    n = max([int(m[1]) for r in refs if (m := re.search(rf'/{BRANCH}/{stem}-(\d+)$', r))], default=0) + 1
    beside = os.path.dirname(os.path.realpath(_git(repo, 'rev-parse', '--show-toplevel').strip()))
    while os.path.exists(folder := os.path.join(beside, f'{BRANCH}-{stem}-{n}')):
        n += 1
    return f'{BRANCH}/{stem}-{n}', folder


def checkout(key, repo='.'):
    """A checkout for the map's run, ready to run in. Returns its folder; Cannot, with nothing left of it, when it does not work out."""
    from .bundle import SETTINGS, WORK_KEY, local_settings, work_root
    from .downloads import THIRD_PARTY
    from .imgio import atomic_write
    branch, folder = next_name(key, repo)
    _git(repo, 'worktree', 'add', '-q', '--no-checkout', '-b', branch, folder, MAIN)
    try:
        _git(folder, 'sparse-checkout', 'set', '--no-cone', *WITHOUT)
        _git(folder, 'checkout', '-q')
        atomic_write(os.path.join(folder, SETTINGS), json.dumps({**local_settings(repo), WORK_KEY: os.path.abspath(work_root(repo))}, indent=1) + '\n')
        tools = os.path.join(repo, THIRD_PARTY)
        if os.path.isdir(tools):
            shutil.copytree(tools, os.path.join(folder, THIRD_PARTY), symlinks=True)
    except (Cannot, OSError) as e:
        remove(folder, branch, repo)
        raise e if isinstance(e, Cannot) else Cannot(str(e)) from None
    return folder


def remove(folder, branch, repo='.'):
    """Take a checkout away in which nothing began, with its branch."""
    for args in (('worktree', 'remove', '--force', folder), ('branch', '-D', branch)):
        try:
            _git(repo, *args)
        except Cannot:
            pass


def began(key, repo='.'):
    """Whether a role's session was started in the map's run."""
    from . import session as SN
    from .bundle import Bundle
    return any(e.get('launched') or e.get('failed_launches') for x in SN.load(Bundle(key, repo)).get('roles', {}).values()
               for e in x.get('runs', []))


def open_run(key, repo='.'):
    """Why the map's run folder on this computer stands in the way: a run in it that is not over, or None."""
    from . import debrief
    from . import session as SN
    from .bundle import Bundle
    b = Bundle(key, repo)
    if debrief.closed(b) or not began(key, repo):
        return None
    return f'a run of it is open on this computer already, in {SN.load(b).get("repo") or "another checkout"}: `mapgen next {key}` there says how it stands'


def start(key, folder, by, say):
    """Run the map to its end in its checkout. Returns the exit code: 0 when it ended well."""
    from . import ops
    env = {**os.environ, 'PYTHONUTF8': '1'}
    mg = [sys.executable, '-m', 'tools.mapgen']
    seen = subprocess.run([*mg, 'doctor'], cwd=folder, capture_output=True, text=True, encoding='utf-8', errors='replace', env=env,
                          stdin=subprocess.DEVNULL)
    if seen.returncode:
        raise Cannot('`mapgen doctor`: ' + '; '.join(s for s in seen.stdout.splitlines() if s.startswith(ops.MISSING)) or seen.stderr[-300:])
    with subprocess.Popen([*mg, 'wait', key, *(['--by', by] if by else [])], cwd=folder, env=env, stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace') as p:
        for line in p.stdout:
            say(line.rstrip())
    return p.returncode


def go(gh, count, by=None, repo='.', start=start, say=print):
    """`mapgen q next N`. Returns the exit code: 0 when `count` runs started and all of them ended well."""
    from . import config
    from . import run as U
    try:
        config.values(repo)
    except config.Bad as e:
        raise SystemExit(str(e)) from None
    Q._me(by, repo)
    if not U.can_start_claude():
        raise SystemExit('q next: the claude command cannot be started here, so no run can go by itself; no ticket was claimed. '
                         '`mapgen q claim <map>` claims one for a run with sessions started by hand')
    try:
        _git(repo, 'fetch', '-q', 'origin')
    except Cannot as e:
        raise SystemExit(f'q next: {e}; no ticket was claimed') from None
    lock, codes = threading.Lock(), {}

    def tell(text):
        with lock:
            say(text, **({'flush': True} if say is print else {}))
    mine, tickets = [], gh.tickets()
    behind = Q.waiting(tickets, repo)
    for key, ticket in tickets.items():
        if len(mine) == count:
            break
        if key in behind:
            tell(f'{key}: {Q.waits_for(behind[key])}: skipped')
            continue
        try:
            held, lines = Q.claim(gh, key, by, repo, ticket)
        except Q.GhError as e:
            tell(f'{key}: not claimed: {e}')
            break
        for line in lines:
            tell(line if held else f'{line}: skipped')
        mine += [key] * held
    if len(mine) < count:
        tell(f'{len(mine)} of the {count} asked for: no more tickets are free' if mine else 'no regeneration ticket is free')

    def one(key):
        last, folder, branch = collections.deque(maxlen=5), None, None

        def told(text):
            last.append(text)
            tell(f'{key}: {text}')
        try:
            why = open_run(key, repo)
            if why:
                raise Cannot(why)
            with making:                          # git takes one at a time
                folder = checkout(key, repo)
            branch = _git(folder, 'rev-parse', '--abbrev-ref', 'HEAD').strip()
            told(f'its run begins in {folder}, on the branch {branch}; if this command ends before it: ./mg wait {key} there')
            codes[key] = start(key, folder, by, told)
            if codes[key] and not began(key, repo):
                raise Cannot(next((x for x in reversed(last) if x.startswith('stop:')), last[-1]))
            told('the run ended; its pull request comes next (skill remapster-coordinator, "The pull request")' if not codes[key] else
                 f'the run stopped and needs the coordinator: ./mg next {key} in {folder}')
        except Exception as e:                    # of this map: the others go on
            codes[key] = 1
            if folder and began(key, repo):       # a session may be at work: the claim stays
                told(f'mg lost its run ({type(e).__name__}: {e}): ./mg wait {key} in {folder} goes on')
                return
            tell(f'{key}: the run could not start: {e if isinstance(e, Cannot) else f"{type(e).__name__}: {e}"}')
            if folder:
                remove(folder, branch or '', repo)
            try:
                for line in Q.release(gh, key, by, repo, NOT_STARTED):
                    tell(line)
            except (Q.GhError, SystemExit) as e:
                tell(f'{key}: the ticket could not be given back: {e}. `mapgen q release {key}` does it')
    making = threading.Lock()
    threads = [threading.Thread(target=one, args=(key,), daemon=True) for key in sorted(mine, key=RD.key_order)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return int(len(mine) < count or any(codes.values()))
