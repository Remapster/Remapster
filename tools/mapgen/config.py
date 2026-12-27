"""mapgen's settings an editor tunes for a PC (Akaden, 2026-12-21; SPEC 29), and `mapgen config`, which shows them.
Our own code.

The defaults are in mapgen.settings.json at the repository root, committed. A PC's own value goes under the same key in
local.settings.json (git ignores it): this checkout's, else, in a git worktree, the main checkout's, so one edit there
holds for every worktree that does not say otherwise. A benchmark would write its limits there too. A new setting needs a
line in SETTINGS and one in the file; one that nothing reads has no place in either.
"""
import functools
import json
import os
import subprocess
import time

from .bundle import SETTINGS as LOCAL
from .bundle import local_settings

DEFAULTS = 'mapgen.settings.json'
CODE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _whole(v):
    return isinstance(v, int) and not isinstance(v, bool) and v >= 1


def _count(v):
    return _whole(v) or v == 0 and not isinstance(v, (bool, float))


def _seconds(v):
    return not isinstance(v, bool) and isinstance(v, (int, float)) and 0 <= v < float('inf') or v in (None, False)


def _model(v):
    return v is None or v is False or isinstance(v, str) and bool(v.strip())


def _name(v):
    return v is None or isinstance(v, str) and '@' not in v


def _yes(v):
    return isinstance(v, bool)


# {key: (whether a value is one, what it must be, what it sets)}
SETTINGS = {
    'maxAgents': (_whole, 'a whole number, 1 or more', 'sessions of the roles at once on this PC'),
    'agentRetries': (_count, 'a whole number, 0 for none', 'retries of a session that crashed'),
    'maxHeavyJobs': (_whole, 'a whole number, 1 or more', 'heavy steps of mg at once on this PC'),
    'maxLightJobs': (_whole, 'a whole number, 1 or more', 'light steps of mg (compose, cells, pictures) at once on this PC'),
    'progressEvery': (_seconds, 'a number of seconds, 0 for no notes', 'seconds between two progress notes'),
    'progressModel': (_model, 'the name of a model, or false for none', 'the model that writes them'),
    'editor': (_name, 'a name, no email address, or null', 'the editor whose runs these are, for the history in git'),
    'bot': (_name, 'a name, no email address, or null', 'the agent that runs it for them, for the same'),
    'muteTickets': (_yes, 'true or false', 'no GitHub notifications from regeneration tickets that `mg q` writes on'),
}


class Bad(ValueError):
    """A setting that is none; the message names the file, the key and what it must be."""


@functools.lru_cache(maxsize=None)
def _main(repo):
    """The main checkout of the git worktree `repo` (an absolute path), or None: it is no worktree."""
    try:
        r = subprocess.run(['git', '-C', repo, 'rev-parse', '--path-format=absolute', '--git-common-dir', '--show-toplevel'],
                           capture_output=True, text=True, encoding='utf-8', stdin=subprocess.DEVNULL)
    except OSError:
        return None
    said = r.stdout.splitlines()
    if r.returncode or len(said) != 2 or os.path.basename(said[0]) != '.git' or \
            os.path.realpath(said[1]) != os.path.realpath(repo):          # a folder inside some other repository
        return None
    top = os.path.dirname(said[0])
    return None if os.path.realpath(top) == os.path.realpath(repo) else top


def _local(repo='.'):
    """[(file, its settings)] of this PC, the first to name a key wins."""
    here, out = os.path.abspath(repo), []
    for d in (here, _main(here)):
        if not d:
            continue
        path = os.path.join(d, LOCAL)
        try:
            doc = local_settings(d)
        except (OSError, ValueError) as e:
            raise Bad(f'{path} cannot be read as JSON: {e}') from None
        if not isinstance(doc, dict):
            raise Bad(f'{path} is not an object')
        out.append((path, doc))
    return out


def child_env(**more):
    """The environment of a session mg starts: its commands read and print UTF-8 on every system."""
    return {**os.environ, 'PYTHONUTF8': '1', **more}


def local(repo, key, default=None):
    """A key of local.settings.json that has no line in SETTINGS (where a lock is, say)."""
    return next((doc[key] for _, doc in _local(repo) if doc.get(key)), default)


def values(repo='.'):
    """{key: (value, the file it comes from)} of SETTINGS; Bad when one is none."""
    path = os.path.join(CODE, DEFAULTS)
    try:
        with open(path, encoding='utf-8-sig') as fh:
            files = [*_local(repo), (path, json.load(fh))]
    except Bad:
        raise
    except (OSError, ValueError) as e:
        raise Bad(f'{path} cannot be read as JSON: {e}') from None
    out = {}
    for key, (good, must, _) in SETTINGS.items():
        got = next(((doc[key], p) for p, doc in files if key in doc), None)
        if got is None:
            raise Bad(f'{path} has no "{key}"')
        if not good(got[0]):
            raise Bad(f'"{key}" in {got[1]} is {json.dumps(got[0])}: it must be {must}')
        out[key] = got
    return out


def value(repo, key):
    return values(repo)[key][0]


def name(repo, key):
    """The `editor` or `bot`; an empty one is not set: None."""
    return (value(repo, key) or '').strip() or None


def _ago(s):
    return f'{s / 60:.0f} min' if s >= 60 else f'{s:.0f} s'


def _who(x):
    return (f'  {x.get("map", "?")}, the {x.get("role", "agent")}, r{x.get("round", "?")}: '
            f'{_ago(max(0, time.time() - x.get("since", time.time())))}, process {x.get("pid", "?")}, '
            f'from {x.get("repo", "?")}' + ''.join(f', {x[k]}' for k in ('retry', 'usage') if x.get(k)))


def show(repo='.'):
    """`mapgen config`: the values in use, the file each comes from, and who has the slots now."""
    from . import places
    from .run import heavy_paths, light_paths, lock_holder
    got = values(repo)
    wide = max(len(json.dumps(v)) for v, _ in got.values())
    out = [f'{k:<14} {json.dumps(v):<{wide}}  {SETTINGS[k][2]}  ({os.path.relpath(p, CODE) if p.startswith(CODE + os.sep) else p})'
           for k, (v, p) in got.items()]
    at = places.look(repo)
    out += ['', f'sessions at work: {len(at["working"])} of {got["maxAgents"][0]}', *map(_who, at['working'])]
    if at['waiting']:
        out += [f'waiting, the next first: {len(at["waiting"])}', *map(_who, at['waiting'])]
    from . import limits as L
    me = L.account()
    for x in L.load(places.folder(repo)):
        if L.active([x], x['account']):
            out.append(L.text(x) + ('' if x['account'] == me else ' (another account than this shell\'s)'))
    for what, paths in (('heavy jobs', heavy_paths(repo)), ('light steps', light_paths(repo))):
        held = [x for x in map(lock_holder, paths) if x]
        out += [f'{what} at work: {len(held)} of {len(paths)} ({paths[0]})', *(f'  {x}' for x in held)]
    return out


def main(argv=None):
    import argparse
    argparse.ArgumentParser(prog='mg config', description='Show mapgen\'s settings on this PC, the file each value '
                            f'comes from, and who has the slots now. Change one under its key in {LOCAL}.').parse_args(argv)
    try:
        print('\n'.join(show()))
    except Bad as e:
        raise SystemExit(str(e)) from None
    return 0
