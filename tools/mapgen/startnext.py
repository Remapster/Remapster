"""`mapgen q next N`: take the first N free jobs of the regeneration tickets (SPEC 48). Our own code.

The free compose-only tickets together are the first job, whatever their age: all are claimed at once and composed beside the runs, into
one pull request, as `mapgen q compose` does (composenext.py). Each other job is the run of a ticket, the oldest first.
When the composing fails, its tickets are given back and the runs go on; a run that fails does not stop it either.

Each map gets a checkout and a branch of its own beside this one, `../mapgen-9-3-1` on `mapgen/9-3-1`, from origin/master: a map's pull
request holds that map alone. It uses this checkout's work root and settings. There `mapgen wait` runs the map to its end, as it does for
any run, so the computer's limits on sessions and heavy steps hold: a run over them waits. Nobody else's ticket is touched, also when two
computers do this at one time (mapqueue.claim).

It stays until every run has ended or stopped, and can be stopped itself at any time: `mapgen wait <map>` in the map's checkout goes on.
A run that could not start at all, before any role's session, gives its ticket back.

A ticket opened by hand may ask for a drawing from nothing (regen.py): then `mapgen fresh` comes first, in the map's checkout.

An alternate gets the changes of its original first (`bring_over`, SPEC 46). When both maps changed a piece, somebody decides: the run waits for
that, with its ticket and its checkout.
"""
import collections
import contextlib
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time

from . import mapqueue as Q
from . import osys
from . import rendered as RD

BRANCH = 'mapgen'
MAIN = 'origin/master'
LOCKED = (.2, 1, 3)                         # seconds before another try when git's own lock is taken
NOT_STARTED = 'its run could not start'     # on the ticket; the reason, which may name a path, is said here alone
COMPOSING = 'the composing'                 # the name of that job, beside the runs' maps


class Cannot(Exception):
    """This run cannot start; the message says why."""


class Decide(Exception):
    """This run waits for a decision; the message says which."""


def _git(repo, *args):
    for wait in (*(LOCKED if args[0] == 'fetch' else ()), None):      # the others have `making`, and may be half done
        p = subprocess.run(['git', '-C', repo, *args], capture_output=True, text=True, encoding='utf-8', errors='replace',
                           stdin=subprocess.DEVNULL)
        if not p.returncode or wait is None or not re.search(r"cannot lock ref|\.lock': File exists|could not lock", p.stderr):
            break
        time.sleep(wait)                          # another git is at work here, of another `q next` say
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
    _git(repo, 'worktree', 'add', '-q', '--no-checkout', '--no-track', '-b', branch, folder, MAIN)
    try:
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


def bring_over(key, folder, say):
    """An alternate whose original changed on origin/master: `mapgen patch <map> --update` in its checkout, and the commit. Decide when both
    maps changed a piece: the alternate's own is in the files then. No run waits for a new piece that stays out (late.py, `held`)."""
    from . import advance as A
    from . import alternate as AL
    from . import late
    from .bundle import Bundle
    b = Bundle(key, folder)
    if not AL.is_one(b):
        return
    try:
        doc = late.late(b, False)
        if not doc:
            return
        if 'cannot' in doc:
            raise Cannot(f'the changes of its original cannot be brought in: {doc["cannot"]}')
        for line in late.update(b):
            say(line)
        A.commit(b, f'the changes of its original {doc["original"]}', folder)
    except (SystemExit, A.Stop) as e:
        raise Cannot(str(e)) from None
    held = {(p['file'], p['id']) for p in doc['pieces'] if p['goes'] == 'held'}      # the roles read of these in the brief
    if both := [d for d in doc['decide'] if (d['file'], d['id']) not in held]:
        raise Decide(f'{len(both)} pieces that both maps changed: ' + ', '.join(f'`{d["id"]}` ({d["file"]})' for d in both)
                     + f'. The alternate\'s own is in the files of {folder}. Change what should be otherwise there, then `./mg wait {key}` there')


def from_nothing(key, folder, by, say):
    """A ticket that asks for a drawing from nothing: `mapgen fresh` in the map's checkout. A map never drawn has nothing to drop."""
    from . import advance as A
    from . import ops
    from . import review as R
    from .bundle import Bundle
    b = Bundle(key, folder)
    if not R.record(b).get('loops'):
        return
    try:
        lines = ops.fresh(b, by, folder)
    except (SystemExit, A.Stop) as e:
        raise Cannot(f'`mapgen fresh`: {e}') from None
    for line in lines[:-1]:                       # the last one says to run it
        say(line)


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


def go(gh, count, by=None, repo='.', start=start, say=print, compose=None):
    """`mapgen q next N`. Returns the exit code: 0 when `count` jobs were free and all of them ended well."""
    from . import composenext as C
    from . import config
    from . import run as U
    from . import ticket as T
    from .bundle import work_root
    try:
        config.values(repo)
    except config.Bad as e:
        raise SystemExit(str(e)) from None
    me = Q._me(by, repo)
    if not U.can_start_claude():
        raise SystemExit('q next: the claude command cannot be started here, so no run can go by itself; no ticket was claimed. '
                         '`mapgen q compose` needs none. '
                         '`mapgen q claim <map>` claims one for a run with sessions started by hand')
    try:
        _git(repo, 'fetch', '-q', 'origin')
    except Cannot as e:
        raise SystemExit(f'q next: {e}; no ticket was claimed') from None
    lock, codes = threading.Lock(), {}

    def tell(text):
        with lock:
            say(text, **({'flush': True} if say is print else {}))
    mine, alone = [], contextlib.ExitStack()

    def take():
        """{map: its ticket} to compose: claim the compose-only tickets, under the lock that the composing then keeps."""
        try:
            alone.enter_context(C.alone(repo))
        except osys.Held:
            tell('the compose-only tickets are left to the composing that is at work on this computer')
            return {}
        got = {}
        try:
            got = C.take(gh, None, by, repo, tell)
        except Q.GhError as e:                    # the runs go on
            codes[COMPOSING] = 1
            tell(f'the compose-only tickets were not claimed: {e}')
            give_back()
        finally:
            if not got:
                alone.close()
        return got

    def give_back():
        try:
            C.give_all_back(gh, by, repo, tell)
        except Q.GhError as e:
            tell(f'the compose-only tickets could not be given back: {e}. `mapgen q compose` takes them up again')

    taken = take()
    first = bool(taken or codes)                  # the composing is a job, also when its claims failed
    for key, ticket in gh.tickets().items():
        if len(mine) + first == count:
            break
        try:
            said = gh.comments(ticket['number']) if ticket.get('comments') else []
            if Q.kind_of([ticket, *said]) == 'compose-only':
                continue
            held, lines = Q.claim(gh, key, by, repo, ticket)
        except Q.GhError as e:
            tell(f'{key}: not claimed: {e}')
            break
        for line in lines:
            tell(line if held else f'{line}: skipped')
        mine += [key] * held
    mine.sort(key=RD.key_order)
    jobs = len(mine) + first
    if taken:
        tell(f'{len(taken)} maps are composed again, in one pull request and with no session')
    if mine:
        tell(f'{len(mine)} runs start: {", ".join(mine)}')
    if jobs < count:
        tell(f'{jobs} of the {count} asked for: no more tickets are free' if jobs else 'no regeneration ticket is free')

    def compose_them():
        with alone:
            try:
                codes[COMPOSING] = C.compose_all(gh, taken, by, repo, compose or C.compose_map, tell)
            except (Exception, SystemExit) as e:      # the runs go on
                codes[COMPOSING] = 1
                tell(f'{COMPOSING} failed: {e if isinstance(e, (Cannot, Q.GhError, SystemExit)) else f"{type(e).__name__}: {e}"}')
                give_back()
        Q.mute(gh, repo, tell)

    def one(key):
        last, folder, branch = collections.deque(maxlen=5), None, None

        def told(text):
            last.append(text)
            tell(f'{key}: {text}')
        try:
            why = open_run(key, repo)
            if why:
                raise Cannot(why)
            with making, U._flock(os.path.join(work_root(repo), T.FOLDER, 'checkout.lock')):      # git takes one at a time; this computer's
                folder = checkout(key, repo)
            branch = _git(folder, 'rev-parse', '--abbrev-ref', 'HEAD').strip()
            told(f'its run begins in {folder}, on the branch {branch}; if this command ends before it: ./mg wait {key} there')
            if any(x['fresh'] for x in (T.load(key, repo) or {}).get('asked', [])):
                with making:                      # the archive takes one run at a time
                    from_nothing(key, folder, me['editor'] or me['by'], told)
            bring_over(key, folder, told)         # nothing, for one that starts from nothing
            codes[key] = start(key, folder, by, told)
            if codes[key] and not began(key, repo):
                raise Cannot(next((x for x in reversed(last) if x.startswith('stop:')), last[-1]))
            told('the run ended; its pull request comes next (skill remapster-coordinator, "The pull request")' if not codes[key] else
                 f'the run stopped and needs the coordinator: ./mg next {key} in {folder}')
        except Decide as e:
            codes[key] = 1
            told(f'the run waits for a decision: {e}')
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
            Q.mute(gh, repo, tell)
    making = threading.Lock()
    threads = [threading.Thread(target=one, args=(key,), daemon=True) for key in mine]
    if taken:
        threads.append(threading.Thread(target=compose_them, daemon=True))
    for t in threads:
        t.start()
    Q.mute(gh, repo, tell)                        # the runs do not wait for it
    for t in threads:
        t.join()
    bad = [job for job in (COMPOSING, *mine) if codes.get(job)]
    if jobs:
        tell(f'{jobs - len(bad)} of {jobs} jobs ended well' + (f'; not {", ".join(bad)}: see above' if bad else ''))
    return int(jobs < count or bool(bad))
