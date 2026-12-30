"""`mapgen q compose`: the compose-only regeneration tickets, many maps in one pull request (SPEC 48). Our own code.

It claims the free compose-only tickets and makes one checkout beside this one, `../mapgen-compose-<n>`, on the branch
`mapgen/compose-<n>` from origin/master. There each map is composed and its picture made, as many side by side as the heavy lock has
slots (`side_by_side`). No role works and no session starts. It commits, pushes, and opens one pull request with the label `mapgen-pr` whose merge closes the tickets.

- A map is changed when its picture is another, or its map.svg is, but for the line with the versions (`<rm:mapgen`).
- A map that comes out the same is put back, and its ticket is closed at once with a comment. Not when a comment came after the claim:
  then the ticket is given back.
- A map that cannot be composed is put back, and its ticket given back. A map with a run open on this computer is left alone.
- A ticket that was raised to a larger kind is never taken, also when that happens while its map is composed: the map is put back.

One at a time on a computer. Given again after it broke off, it takes up the tickets that this computer claimed for it and has
no pull request for. `mapgen q next` does the same beside its runs (startnext.py), with `take`, `compose_all` and, when that fails,
`give_all_back`.
"""
import contextlib
import os
import subprocess
import sys
import threading
import time

from . import mapqueue as Q
from . import osys
from . import rendered as RD
from . import startnext as S

NAME = 'compose'                             # of the branch and the checkout, in place of a map's key
FAILED = 'it could not be composed'          # on the ticket; the reason, which may name a path, is said here alone


def compose_map(key, folder, repo, say):
    """Compose one map in the checkout and make its picture. Cannot, with the last line it said, when that does not work out."""
    env = {**os.environ, 'PYTHONUTF8': '1'}
    for stage in ('compose', 'picture'):
        p = subprocess.run([sys.executable, '-m', 'tools.mapgen', stage, key], cwd=folder, capture_output=True, text=True,
                           encoding='utf-8', errors='replace', env=env, stdin=subprocess.DEVNULL)
        said = f'{p.stdout}\n{p.stderr}'.strip()
        if p.returncode or 'nothing composed' in said:
            raise S.Cannot(f'`mapgen {stage}`: {said.splitlines()[-1] if said else f"exit {p.returncode}"}')
        for line in said.splitlines():
            if 'warning:' in line:
                say(line.strip())


def side_by_side(keys, repo, work, done):
    """`work(key)` for each map, each in a slot of the heavy lock, as many at once as there are slots; their number is read anew for each
    map. Then `done(key, the exception or None)`, one at a time: git takes one at a time in a checkout. What `done` raises, or an
    exception of `work` that is no Exception, ends it: no further map begins, those at work are finished, and it is raised here.
    One map at a time waits for a slot, and not in the moment after a map here has left one: a run that waits gets it."""
    from . import run as U
    left, one_at_a_time, ended, threads = [0.0], threading.Lock(), [], []
    heavy = U.heavy_lock(repo, ready=lambda: time.monotonic() - left[0] > 1.5 * U.LOCK_LOOK)

    def one(key, slot):
        error = None
        try:
            try:
                with slot:
                    work(key)
            except Exception as e:
                error = e
            finally:
                left[0] = time.monotonic()
            with one_at_a_time:
                done(key, error)
        except BaseException as e:
            ended.append(e)
    for key in keys:
        slot = contextlib.ExitStack()
        slot.enter_context(heavy(f'compose {key}'))
        if ended:
            slot.close()
            break
        threads.append(threading.Thread(target=one, args=(key, slot), daemon=True))
        threads[-1].start()
    for t in threads:
        t.join()
    if ended:
        raise ended[0]


def put_back(key, folder):
    S._git(folder, 'checkout', '-q', 'HEAD', '--', f'zones/{key}')
    S._git(folder, 'clean', '-q', '-f', '--', f'zones/{key}')


def differs(key, folder):
    """Whether compose made another map of it than HEAD has."""
    bare = lambda text: [x for x in text.splitlines() if '<rm:mapgen ' not in x]
    with open(os.path.join(folder, 'zones', key, 'map.svg'), encoding='utf-8') as fh:
        new = fh.read()
    return bare(S._git(folder, 'show', f'HEAD:zones/{key}/map.svg')) != bare(new) \
        or bool(S._git(folder, 'status', '--porcelain', '--', f'zones/{key}/{RD.PICTURE}').strip())


def claimed(key, ticket, gh, repo):
    """The claim of this computer's for this command that still holds and has no pull request yet, or None."""
    from . import ticket as T
    doc = T.load(key, repo) or {}
    if not doc.get('composing'):
        return None
    held = Q.holder(gh.comments(ticket['number']))
    return held['id'] if held and held['id'] == doc.get('claim') else None


def now(gh, number):
    """(whether the ticket is open and compose-only, its comments), read anew."""
    issue, said = gh.api('GET', f'issues/{number}'), gh.comments(number)
    return issue.get('state') != 'closed' and Q.kind_of([issue, *said]) == 'compose-only', said


def take(gh, count, by, repo, say):
    """{map: its ticket} of the compose-only tickets this command has claimed, at most `count` of them (None: all)."""
    out, others = {}, 0
    for key, ticket in gh.tickets().items():
        mine, said = claimed(key, ticket, gh, repo), gh.comments(ticket['number']) if ticket.get('comments') else []
        if Q.kind_of([ticket, *said]) != 'compose-only':
            if mine:                              # claimed before it was raised: else nobody would get it
                for line in Q.release(gh, key, by, repo, 'it asks for a larger kind of work now'):
                    say(line)
            continue
        if count and len(out) == count:
            continue
        if Q.holder(said) and not mine:           # many, while a pull request of this command waits for its merge
            others += 1
            continue
        running = S.open_run(key, repo)
        if running:
            say(f'{key}: skipped: {running}')
            continue
        if mine:
            out[key] = ticket
            continue
        held, lines = Q.claim(gh, key, by, repo, ticket, composing=True)
        if held:
            out[key] = ticket
        for line in lines:
            say(line if held else f'{line}: skipped')
    if others:
        say(f'{others} compose-only tickets are claimed already: skipped')
    return out


def give_all_back(gh, by, repo, say):
    """Give back every ticket that this computer has claimed for composing and that has no pull request."""
    for key, ticket in gh.tickets().items():
        try:
            if claimed(key, ticket, gh, repo):
                for line in Q.release(gh, key, by, repo, FAILED):
                    say(line)
        except (SystemExit, Q.GhError) as e:
            say(f'{key}: the ticket could not be given back: {e}. `mapgen q release {key}` does it')


def alone(repo):
    """The lock of the one composing at a time on this computer. osys.Held when another has it."""
    from . import ticket as T
    from .bundle import work_root
    return osys.lock(os.path.join(work_root(repo), T.FOLDER, 'compose.lock'), wait=False)


def text(at, changed):
    """The text of the pull request. `changed`: {map: its ticket's number}."""
    numbers = sorted(changed.values())
    return '\n'.join([f'Maps composed again from master ({at}) for their compose-only regeneration tickets. No role worked on them.', '',
                      f'**{len(changed)} maps changed**; see their pictures under "Files changed":', '', ', '.join(sorted(changed, key=RD.key_order)), '',
                      ', '.join(f'{"c" if i else "C"}loses #{n}' for i, n in enumerate(numbers)) + '.'])


def go(gh, count=None, by=None, repo='.', compose=compose_map, say=print):
    """`mapgen q compose`. Returns the exit code: 0 when every map that was claimed for it is dealt with."""
    from . import config
    try:
        config.values(repo)
    except config.Bad as e:
        raise SystemExit(str(e)) from None
    Q._me(by, repo)                               # before anything is written
    try:
        with alone(repo):
            taken = take(gh, count, by, repo, say)
            if not taken:
                say('no compose-only ticket is free')
                return 0
            try:
                return compose_all(gh, taken, by, repo, compose, say)
            except (S.Cannot, Q.GhError) as e:
                raise SystemExit(f'q compose: {e}\nthe tickets not dealt with stay claimed; the same command again composes their maps anew') from None
    except osys.Held:
        raise SystemExit('q compose: another one is at work on this computer') from None


def compose_all(gh, taken, by, repo, compose, say):
    """Compose the maps of the tickets that `take` gave, and open the pull request. Returns the exit code. Cannot or GhError when it
    breaks off: the tickets not dealt with are then still claimed. The caller holds `alone`."""
    from . import run as U
    from . import ticket as T
    from .bundle import work_root
    S._git(repo, 'fetch', '-q', 'origin')         # after the claims: what a ticket said before them is then in the checkout
    with U._flock(os.path.join(work_root(repo), T.FOLDER, 'checkout.lock')):
        folder = S.checkout(NAME, repo)
    branch = S._git(folder, 'rev-parse', '--abbrev-ref', 'HEAD').strip()
    at = S._git(folder, 'rev-parse', '--short', 'HEAD').strip()
    say(f'{len(taken)} maps are composed in {folder}, on the branch {branch}')
    changed, failed, dealt, saying = {}, [], [], threading.Lock()

    def tell(text):
        with saying:
            say(text)

    def give_back(key, why):
        put_back(key, folder)
        try:
            for line in Q.release(gh, key, by, repo, why):
                tell(line)
        except (SystemExit, Q.GhError) as e:      # somebody has closed it, say: the others go on
            tell(f'{key}: the ticket could not be given back: {e}')
            T.drop(key, repo)

    def close(key, number):
        """A map that came out the same: nothing for a pull request."""
        mine = (T.load(key, repo) or {}).get('claim', 0)
        compose_only, said = now(gh, number)
        if not compose_only or any(x['id'] > mine for x in said):
            give_back(key, 'something came in while it was composed')
            return
        gh.comment(number, f'Composed from master ({at}): the map comes out the same, so there is nothing to change.')
        gh.api('PATCH', f'issues/{number}', {'state': 'closed'})
        T.drop(key, repo)
        tell(f'{key}: ticket #{number} is closed, the map comes out the same')

    def done(key, error):
        dealt.append(key)
        try:
            if error:
                raise error
            new = differs(key, folder)
        except Exception as e:                    # of this map: the others go on
            failed.append(key)
            tell(f'{key}: {e if isinstance(e, S.Cannot) else f"{type(e).__name__}: {e}"}')
            give_back(key, FAILED)
            return
        tell(f'{key}: {len(dealt)} of {len(taken)}, {"changed" if new else "the same"}')
        if new:
            changed[key] = taken[key]['number']
        else:
            put_back(key, folder)
            close(key, taken[key]['number'])

    side_by_side(sorted(taken, key=RD.key_order), repo, lambda key: compose(key, folder, repo, lambda line: tell(f'{key}: {line}')), done)
    for key in list(changed):                     # somebody may have asked for more meanwhile
        if not now(gh, changed[key])[0]:
            say(f'{key}: ticket #{changed.pop(key)} is closed or asks for more now: not in this pull request')
            give_back(key, 'it asks for a larger kind of work now')
    if not changed:
        S.remove(folder, branch, repo)
        return int(bool(failed))
    S._git(folder, 'add', '-A', '--', *(f'zones/{key}' for key in changed))
    S._git(folder, 'commit', '-q', '-m', f'Map generation: {len(changed)} maps composed again')
    S._git(folder, 'push', '-q', '-u', 'origin', branch)
    gh.label(Q.PR)
    pr = gh.api('POST', 'pulls', {'title': f'Map generation: {len(changed)} maps composed again', 'head': branch, 'base': Q.MASTER,
                                  'body': text(at, changed)})
    say(f'pull request #{pr["number"]} is open: {pr.get("html_url", "")}. Its merge closes {len(changed)} tickets')
    for key in changed:                           # it is open: no other command takes them up
        T.drop(key, repo)
    try:
        gh.api('POST', f'issues/{pr["number"]}/labels', {'labels': [Q.PR]})
    except Q.GhError as e:
        raise SystemExit(f'q compose: pull request #{pr["number"]} has not got its label: ./mg q tag {pr["number"]}, before its merge. {e}') from None
    return int(bool(failed))
