"""`mapgen q compose`: the compose-only regeneration tickets, many maps in one pull request (SPEC 48). Our own code.

It claims the free compose-only tickets and makes one checkout beside this one, `../mapgen-compose-<n>`, on the branch
`mapgen/compose-<n>` from origin/master. There each map is composed and its picture made, one at a time under the heavy lock. No role
works and no session starts. It commits, pushes, and opens one pull request with the label `mapgen-pr` whose merge closes the tickets.

- A map whose picture comes out the same is put back, and its ticket is closed with the rest, since there is nothing to change.
- A map that cannot be composed is put back, and its ticket given back.
- A ticket that was raised to a larger kind is never taken, also when that happens while its map is composed: the map is put back.

Given again after it broke off, it takes up the tickets that this computer claimed for it and has no pull request for.
"""
import os
import subprocess
import sys

from . import mapqueue as Q
from . import rendered as RD
from . import startnext as S

NAME = 'compose'                             # of the branch and the checkout, in place of a map's key
FAILED = 'it could not be composed'          # on the ticket; the reason, which may name a path, is said here alone


def compose_map(key, folder, repo, say):
    """Compose one map in the checkout and make its picture. Cannot, with the last line it said, when that does not work out."""
    from . import run as U
    env = {**os.environ, 'PYTHONUTF8': '1'}
    with U.heavy_lock(repo)():
        for stage in ('compose', 'picture'):
            p = subprocess.run([sys.executable, '-m', 'tools.mapgen', stage, key], cwd=folder, capture_output=True, text=True,
                               encoding='utf-8', errors='replace', env=env, stdin=subprocess.DEVNULL)
            said = f'{p.stdout}\n{p.stderr}'.strip()
            if p.returncode or 'nothing composed' in said:
                raise S.Cannot(f'`mapgen {stage}`: {said.splitlines()[-1] if said else f"exit {p.returncode}"}')
            for line in said.splitlines():
                if 'warning:' in line:
                    say(line.strip())


def put_back(key, folder):
    S._git(folder, 'checkout', '-q', 'HEAD', '--', f'zones/{key}')
    S._git(folder, 'clean', '-q', '-f', '--', f'zones/{key}')


def ours(gh, key, ticket, repo):
    """Whether this computer claimed the ticket for this command, and it has no pull request yet."""
    from . import ticket as T
    doc = T.load(key, repo) or {}
    if not doc.get('composing'):
        return False
    held = Q.holder(gh.comments(ticket['number']))
    return bool(held) and held['id'] == doc.get('claim')


def still(gh, ticket):
    """Whether a ticket is compose-only now."""
    return Q.kind_of([ticket, *gh.comments(ticket['number'])]) == 'compose-only'


def take(gh, count, by, repo, say):
    """{map: its ticket} of the compose-only tickets this command has claimed, at most `count` of them (None: all)."""
    out = {}
    for key, ticket in gh.tickets().items():
        if count and len(out) == count:
            break
        if Q.kind_of([ticket, *(gh.comments(ticket['number']) if ticket.get('comments') else [])]) != 'compose-only':
            continue
        if ours(gh, key, ticket, repo):
            out[key] = ticket
            continue
        held, lines = Q.claim(gh, key, by, repo, ticket, composing=True)
        if held:
            out[key] = ticket
        for line in lines:
            say(line if held else f'{line}: skipped')
    return out


def text(at, changed, same):
    """The text of the pull request. `changed`, `same`: {map: its ticket's number}."""
    out = [f'Maps composed again from master ({at}) for their compose-only regeneration tickets. No role worked on them.', '']
    out += [f'**{len(changed)} maps look different**; see their pictures under "Files changed":', '',
            ', '.join(sorted(changed, key=RD.key_order)), '']
    if same:
        out += [f'{len(same)} look the same and are not changed; their tickets close too: {", ".join(sorted(same, key=RD.key_order))}.', '']
    numbers = sorted([*changed.values(), *same.values()])
    return '\n'.join([*out, ', '.join(f'{"c" if i else "C"}loses #{n}' for i, n in enumerate(numbers)) + '.'])


def go(gh, count=None, by=None, repo='.', compose=compose_map, say=print):
    """`mapgen q compose`. Returns the exit code: 0 when every map that was claimed for it is dealt with."""
    from . import config
    from . import ticket as T
    try:
        config.values(repo)
    except config.Bad as e:
        raise SystemExit(str(e)) from None
    Q._me(by, repo)                               # before anything is written
    try:
        S._git(repo, 'fetch', '-q', 'origin')
    except S.Cannot as e:
        raise SystemExit(f'q compose: {e}; no ticket was claimed') from None
    taken = take(gh, count, by, repo, say)
    if not taken:
        say('no compose-only ticket is free')
        return 0
    try:
        folder = S.checkout(NAME, repo)
        branch = S._git(folder, 'rev-parse', '--abbrev-ref', 'HEAD').strip()
        at = S._git(folder, 'rev-parse', '--short', 'HEAD').strip()
    except S.Cannot as e:
        raise SystemExit(f'q compose: {e}; the claimed tickets stay yours, and the same command again goes on') from None
    say(f'{len(taken)} maps are composed in {folder}, on the branch {branch}')
    changed, same, failed = {}, {}, 0

    def give_back(key, why):
        put_back(key, folder)
        for line in Q.release(gh, key, by, repo, why):
            say(line)

    for i, (key, ticket) in enumerate(sorted(taken.items(), key=lambda x: RD.key_order(x[0])), 1):
        try:
            compose(key, folder, repo, lambda line: say(f'{key}: {line}'))
        except Exception as e:                    # of this map: the others go on
            failed += 1
            say(f'{key}: {e if isinstance(e, S.Cannot) else f"{type(e).__name__}: {e}"}')
            give_back(key, FAILED)
            continue
        new = S._git(folder, 'status', '--porcelain', '--', f'zones/{key}/{RD.PICTURE}').strip()
        if not new:
            put_back(key, folder)
        (changed if new else same)[key] = ticket['number']
        say(f'{key}: {i} of {len(taken)}, {"changed" if new else "looks the same"}')
    for key in [*changed, *same]:                 # somebody may have asked for more meanwhile
        if not still(gh, taken[key]):
            say(f'{key}: ticket #{taken[key]["number"]} asks for a larger kind of work now: not in this pull request')
            give_back(key, 'it asks for a larger kind of work now')
            changed.pop(key, None)
            same.pop(key, None)
    try:
        if changed:
            S._git(folder, 'add', '-A', '--', *(f'zones/{key}' for key in changed))
            S._git(folder, 'commit', '-q', '-m', f'Map generation: {len(changed)} maps composed again')
            S._git(folder, 'push', '-q', '-u', 'origin', branch)
            gh.label(Q.PR)
            pr = gh.api('POST', 'pulls', {'title': f'Map generation: {len(changed)} maps composed again', 'head': branch, 'base': Q.MASTER,
                                          'body': text(at, changed, same)})
            gh.api('POST', f'issues/{pr["number"]}/labels', {'labels': [Q.PR]})
            say(f'pull request #{pr["number"]} with the label {Q.PR}: {pr.get("html_url", "")}. Its merge closes {len(changed) + len(same)} tickets')
        else:
            for key, number in same.items():
                gh.comment(number, f'Composed from master ({at}): the map looks the same, so there is nothing to change.')
                gh.api('PATCH', f'issues/{number}', {'state': 'closed'})
                say(f'{key}: ticket #{number} is closed, the map looks the same')
    except (S.Cannot, Q.GhError) as e:
        raise SystemExit(f'q compose: {e}\nthe tickets stay claimed and the maps are in {folder}; the same command again composes them anew') from None
    for key in [*changed, *same]:
        T.drop(key, repo)
    return int(bool(failed))
