"""`filters`: which picture filters were used, by whom and on what (SPEC 26). Our own code.

    python -m tools.mapgen filters [<map> ...] [--json]

`xi crop`, `mg view` and `mg extract view` add a line per command with a filter to <run>/filters.jsonl (ximap.log_use). It lies beside the
sandboxes, so no refresh and no `--force` touches it. When a run is archived its lines are also added to
<work root>/archive/filters.jsonl, so they are read without unpacking anything and stay when old archives are pruned."""
import argparse
import collections
import contextlib
import functools
import glob
import json
import os

from .agent.ximap import USES
from . import progress as P
from . import zonefile
from .bundle import work_root


def lines(path):
    """The lines of a log that read as records, as text; [] when there is none."""
    out = []
    with contextlib.suppress(OSError), open(path, encoding='utf-8', errors='replace') as fh:
        for line in fh:
            with contextlib.suppress(ValueError):
                if isinstance(json.loads(line), dict):
                    out.append(line.strip())
    return out


def keep(run, archive):
    """Add the lines of a run that is being archived to the archive folder's log. Nothing here stops the archiving; one
    that is tried again adds them twice, which `uses` sees through."""
    with contextlib.suppress(OSError):
        got = lines(os.path.join(run, USES))
        if got:
            with open(os.path.join(archive, USES), 'a', encoding='utf-8') as fh:
                fh.write('\n'.join(got) + '\n')


def uses(work, maps=()):
    """Every use in the work root's runs and archived runs, oldest first. A line that is there twice (an archived run
    that was unpacked again) counts once."""
    found = set(lines(os.path.join(work, 'archive', USES)))
    for path in glob.glob(os.path.join(glob.escape(work), 'runs', '*', '*', USES)):
        found |= set(lines(path))
    out = [json.loads(line) for line in found]
    for u in out:
        u['map'] = _named(u.get('map'))
    return sorted((u for u in out if not maps or u['map'] in maps), key=lambda u: str(u.get('at')))


@functools.lru_cache(maxsize=None)
def _named(key):
    """The map as it is named now: a log keeps the name of its day (`239`, `151_2`)."""
    try:
        return zonefile.key_of(key)
    except zonefile.NoMap:                        # `238`, when it stood for the first of two
        zone, _, n = str(key).partition('_')
        mid = zonefile.old_id(int(zone), int(n or 1)) if zone.isdigit() and (n or '1').isdigit() else None
        return str(key) if mid is None else f'{zone}/{mid}'


def values_of(u):
    return ' '.join(f'{k.replace("_", "-")}={v:g}' for k, v in (u.get('values') or {}).items())


def table(found):
    """The uses, one line each, and how often each role used each preset."""
    out, count = [], collections.Counter()
    for u in found:
        who = f'{u.get("role") or "by hand"}' + (f' r{P.round_of(u["round"])}' if u.get('round') else '')
        where = (f'({", ".join(map(str, u["box"]))}) x{u.get("zoom")}' if u.get('box') else
                 f'at {", ".join(f"{v:g}" for v in u.get("at_px") or [])} yaw {u.get("yaw")} pitch {u.get("pitch")}')
        out.append(f'{u.get("at")}  {u.get("map"):<6} {who:<16} {",".join(u.get("types") or []):<24} {where}  '
                   f'{u.get("preset") or "-"}: {values_of(u)}')
        count[u.get('role') or 'by hand', u.get('preset') or 'values only'] += 1
    out += [''] + [f'{n:>4}  {role}: {preset}' for (role, preset), n in count.most_common()]
    return '\n'.join(out)


def main(argv=None):
    p = argparse.ArgumentParser(prog='python -m tools.mapgen filters', description='The picture filters used in xi crop, '
                                'mg view and mg extract view, over the runs in the work root and the archived ones: when, map, role and '
                                'round, picture, place, preset and values; then a count per role and preset.')
    p.add_argument('maps', nargs='*', help='only these map keys, such as 239 or 151/2 (default all)')
    p.add_argument('--json', action='store_true', help='one JSON record a line instead')
    a = p.parse_args(argv)
    found = uses(work_root(), [zonefile.told(m) for m in a.maps])
    if a.json:
        print('\n'.join(json.dumps(u) for u in found))
    else:
        print(table(found) if found else 'no filter was used')
    return 0
