"""Who else draws a map: the open pull requests, draft or not, of other branches with the same map or zone (SPEC 29).

`mapgen run` prints them before it starts, a line each, and goes on: it never stops a run and asks nothing. With no gh,
no sign-in or no network it says so in one line. The coordinator opens the run's own draft (skill
remapster-coordinator); the branch checked out here is left out, so that draft never counts.
"""
import json
import re
import shutil
import subprocess

# What a pull request is for: the key in its title as the coordinator writes it, `Map generation: Rabao (247)`, else
# its branch, `mapgen/9-3-1` for a map and `mapgen/9-1` for a zone (`pipeline/` before 2026-12-22).
TITLE = re.compile(r'Map generation: .*?\((\d+)(?:/(\d+))?\)')
BRANCH = re.compile(r'(?:mapgen|pipeline)/(\d+)(?:-(\d+))?-\d+')
FIELDS = 'number,title,headRefName,isDraft,url,createdAt,author,isCrossRepository'
TIMEOUT = 15                                     # seconds; a network that does not answer costs no more


def key_of(title, branch):
    """(zone, map id, or None for the whole zone) a pull request is for; None when it is for no map."""
    m = TITLE.match(title or '') or BRANCH.fullmatch(branch or '')
    return (m[1], m[2]) if m else None


def same(a, b):
    """Whether two (zone, map id) keys share a map: a zone shares every map of it."""
    return a[0] == b[0] and (a[1] is None or b[1] is None or a[1] == b[1])


def line(key, pr):
    since = (pr.get('createdAt') or '')[:16].replace('T', ' ')
    who = (pr.get('author') or {}).get('login') or 'somebody'
    return f'{key}: also in #{pr["number"]}, "{pr["title"]}", {"a draft" if pr.get("isDraft") else "open"} by {who} ' \
           f'since {since} UTC, branch {pr["headRefName"]}: {pr["url"]}'


def lines(key, run=subprocess.run, which=shutil.which):
    """The lines for `key` ('9/3', or '9' for a zone): one per open pull request of another branch with that map or
    zone, or one that says why there is no answer. Never raises. One from a fork is left out: no run of ours is there, and its title and
    branch are a stranger's words, which an agent would read here."""
    zone, _, mid = key.partition('/')
    mine = (zone, mid or None)
    if not which('gh'):
        return [f'{key}: no gh, so no word on open pull requests of the same map; the run goes on']
    said = dict(capture_output=True, text=True, encoding='utf-8', errors='replace', stdin=subprocess.DEVNULL,
                timeout=TIMEOUT)
    try:
        here = run(['git', 'rev-parse', '--abbrev-ref', 'HEAD'], **said).stdout.strip()
        got = run(['gh', 'pr', 'list', '--state', 'open', '--limit', '200', '--json', FIELDS], **said)
        if got.returncode:
            why = (got.stderr.strip() or got.stdout.strip() or f'exit {got.returncode}').splitlines()[0]
            return [f'{key}: gh listed no pull requests ({why}); the run goes on']
        prs = json.loads(got.stdout)
    except (OSError, subprocess.SubprocessError, ValueError) as e:
        return [f'{key}: gh listed no pull requests ({type(e).__name__}); the run goes on']
    return [line(key, pr) for pr in prs if pr.get('headRefName') != here and not pr.get('isCrossRepository')
            and (k := key_of(pr.get('title'), pr.get('headRefName'))) and same(k, mine)]
