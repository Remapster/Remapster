"""The level of each map of a zone (SPEC 43): which storey it lies on, 0 the lowest. The title's floor indicator shows it.

    python -m tools.mapgen levels [<zone> ...]           works the levels out, writes them and prints them with the heights, as a table;
                                                         without a zone: of every zone with a finished map
    python -m tools.mapgen levels 9/2 9/6 --set 2        an editor's word for these maps: no tool changes it
    python -m tools.mapgen levels 9/2 --auto             takes it back
    ... --dry                                            writes nothing

They are kept in one place, on the map's entry in zones/<zone>/zone.json, so that a person sees all maps of a zone side by side:

    {"id": 6, "level": 2, "level_by_hand": true, "name": null, ...}

A number without `level_by_hand` is worked out from the height maps, and is worked out again (`fill`) by each step that finds a title's
place. It is never worked out from the names or numbers of the maps. A map's height is the median height of its floor.
- No map lies over another (`over`): they lie side by side, all on level 0. A cave that slopes is no tower.
- Else a map less than NEAR yalm above the lowest one of a level is on that level too, and a higher one begins the next.
- That is a guess where the heights are not clear. Such close calls are said, and hold nothing back.
- Round the levels set by hand: a map within SAME yalm of such a one in height gets its level, the others are numbered to fit
  between them. Where the maps lie side by side, the others stay at 0.
- A map without height maps has no level, unless an editor gave it one. The indicator is there once every map to draw has a level.
"""
import argparse
import glob
import itertools
import os
import re
from collections import namedtuple

import numpy as np

from . import imgio, zonefile
from .bundle import Bundle
from .imgio import atomic_write

LEVEL, HAND = 'level', 'level_by_hand'
NEAR = 6.0                 # yalm: a map this far above the lowest one of a level is on the next. A storey of the game is 8 to 40
SAME, APART = 4.0, 8.0     # yalm: between the two it is a close call
CELL = 4.0                 # yalm: the squares in which two maps are compared
OVER = 0.05                # share of the smaller map: with less of it over or under another they only meet at a stair
STEP = 4                   # every fourth pixel of a height map is plenty
DRAWN = re.compile(r'<rm:mapgen\s[^>]*\blevel="([^"]*)"')      # in map.svg: what its title shows (`shown`)

Floor = namedtuple('Floor', 'heights cells')       # every height; {square of the world: the median height in it}
# doc: zone.json with its levels; heights: {map id: (10th, 50th, 90th percentile)}; close: the close calls; changed: {map id: (was, is)}
Levels = namedtuple('Levels', 'zone doc heights close changed')


# ---- the heights --------------------------------------------------------------------------------------------------------

def floor_of(bundle):
    """The walkable floor of a map by its height maps, in the world's own places; None without any."""
    if not bundle.exists('frame.json'):
        return None
    frame, parts = bundle.frame(), []
    for p in sorted(glob.glob(os.path.join(glob.escape(bundle.zone), 'heightmap.L*.json'))):
        h = imgio.read_height(bundle.zone, os.path.basename(p)[:-len('.json')])[0]
        px = 512 / h.shape[0]
        rows, cols = np.nonzero(np.isfinite(h[::STEP, ::STEP]))
        x = ((cols * STEP + 0.5) * px + frame['record']['off_x']) / frame['s']
        n = -((rows * STEP + 0.5) * px + frame['record']['off_y']) / frame['s']
        parts.append((np.floor(x / CELL), np.floor(n / CELL), h[rows * STEP, cols * STEP]))
    if not sum(len(p[2]) for p in parts):
        return None
    x, n, h = (np.concatenate(v) for v in zip(*parts))
    order = np.lexsort((h, n, x))
    x, n, h = x[order], n[order], h[order]
    first = np.flatnonzero(np.r_[True, (np.diff(x) != 0) | (np.diff(n) != 0)])
    middle = (first + np.r_[first[1:], len(h)]) // 2                      # sorted by height within a square: its median
    return Floor(h, {(int(a), int(b)): float(c) for a, b, c in zip(x[first], n[first], h[middle])})


def over(a, b):
    """(the share of the smaller map's ground that the two have in common, how far floor b lies over floor a there in yalm: less
    than 0 is under it)."""
    both = a.cells.keys() & b.cells.keys()
    if not both:
        return 0.0, 0.0
    return len(both) / min(len(a.cells), len(b.cells)), float(np.median([b.cells[c] - a.cells[c] for c in both]))


def propose(floors, hand=None):
    """({map: level} of {map: Floor}, [the close calls]), with the levels of `hand` ({map: level}) as they are."""
    hand = {k: v for k, v in (hand or {}).items() if k in floors}
    at = {k: float(np.median(f.heights)) for k, f in floors.items()}
    ids, close = sorted(at, key=lambda k: (at[k], k)), []
    unsure = lambda *maps: not all(m in hand for m in maps)              # what an editor settled is no question
    pairs = {(a, b): over(floors[a], floors[b]) for a, b in itertools.combinations(ids, 2)}
    apart = {p: s for p, (s, d) in pairs.items() if abs(d) > SAME}
    stacked = [p for p, s in apart.items() if s >= OVER]
    most = max(apart, key=apart.get, default=None)
    if most and OVER / 2 <= apart[most] < 2 * OVER and unsure(*most):
        close.append(f'maps {most[0]} and {most[1]} have {apart[most]:.1%} of their ground in common, and no two have more: '
                     + ('one over the other, so the zone has levels' if stacked else 'side by side, so the zone has one level'))
    if not stacked:
        return {k: hand.get(k, 0) for k in ids}, close

    groups = []                                   # the maps of one height each, the lowest first
    for k in ids:
        rise = at[k] - at[groups[-1][0]] if groups else NEAR
        if groups and SAME < rise < APART and not {k, groups[-1][0]} & hand.keys():
            close.append(f'maps {groups[-1][0]} and {k} are {rise:.1f} yalm apart ({at[groups[-1][0]]:.1f} and {at[k]:.1f}): '
                         + ('one level' if rise < NEAR else 'two levels'))
        if rise < NEAR:
            groups[-1].append(k)
        else:
            groups.append([k])
    out = dict(hand)
    for k in ids:                                 # at the height of a map set by hand: on its level
        near = min(hand, key=lambda j: abs(at[j] - at[k]), default=None)
        if k not in out and near is not None and abs(at[near] - at[k]) <= SAME:
            out[k] = hand[near]
    firsts = {g[0] for g in groups}
    for i, k in enumerate(ids):                   # upwards, so that all below k are settled
        if k not in out:
            below = max((out[j] for j in ids[:i]), default=-1)
            above = min((out[j] for j in ids[i:] if j in out), default=below + 1)
            out[k] = max(below, min(below + 1, above)) if k in firsts else out[ids[i - 1]]
    for a, b in stacked:                          # a is the lower one by its median
        if out[a] == out[b] and unsure(a, b):
            close.append(f'maps {a} and {b} lie one over the other but are on one level ({at[a]:.1f} and {at[b]:.1f})')
        elif out[a] < out[b] and pairs[a, b][1] < 0 and unsure(a, b):
            close.append(f'map {b} is the higher one on the whole ({at[b]:.1f} to {at[a]:.1f}) but lies under map {a} where they meet')
    return out, close


# ---- zone.json ----------------------------------------------------------------------------------------------------------

def _bad(m):
    level = m.get(LEVEL)
    return LEVEL in m and (type(level) is not int or level < 0) or HAND in m and (m[HAND] is not True or LEVEL not in m)


def wrong(doc):
    """What is wrong in the levels of a zone.json, or None."""
    m = next(filter(_bad, doc['maps']), None)
    return m and (f'zone.json of zone {doc.get("zone")}, map {m["id"]}: "{LEVEL}" is a whole number from 0, the lowest, and '
                  f'"{HAND}": true stands beside one that an editor gave')


def of(doc, mid):
    """(the level of a map, how many the zone has) for the floor indicator; (None, None) when a map to draw has no level yet or a
    mistake in it (`wrong`), or for a map that is not one to draw."""
    have = {m['id']: None if _bad(m) else m.get(LEVEL) for m in zonefile.to_draw(doc)}
    if mid not in have or None in have.values():
        return None, None
    return have[mid], max(have.values()) + 1


def shown(key, repo='.'):
    """What the floor indicator of a map shows, in a word: '1/5' for level 1 (0 is the lowest) of 5, else 'none'."""
    zone, mid = zonefile.resolve(key, repo)
    level, count = of(zonefile.load(zone, repo) or {'maps': []}, mid)
    return f'{level}/{count}' if count and count > 1 else 'none'


def late(bundle):
    """(what the title in map.svg shows, what it should show) when the levels changed since, else None. A map.svg without a title
    shows none, and is never late for them."""
    path = os.path.join(bundle.zone, 'map.svg')
    if not os.path.exists(path):
        return None
    with open(path, encoding='utf-8') as fh:
        was = DRAWN.search(fh.read(4096))
    now = was and shown(bundle.map, bundle.repo)
    return (was[1], now) if was and was[1] != now else None


def late_line(key, late):
    words = ['no levels' if w == 'none' else 'level {} of {}'.format(*w.split('/')) for w in late]
    return f'its title shows {words[0]}, zone.json has {words[1]}; run `mapgen title {key}` and `mapgen compose {key}`'


def late_maps(zone, repo='.'):
    """The zone's maps whose finished map shows other levels than zone.json has now."""
    doc = zonefile.load(zone, repo) or {'maps': []}
    return [k for m in doc['maps'] if late(Bundle(k := f'{zone}/{m["id"]}', repo))]


def fill(zone, repo='.', dry=False, change=None):
    """Work out the levels of a zone's maps and write them to zone.json, all but those set by hand. `change(entry)` first, on every
    entry: an editor's. Returns the Levels, None for a zone without a zone.json;
    SystemExit when it has a mistake in its levels."""
    doc = zonefile.load(zone, repo)
    if doc is None:
        return None
    ids = [m['id'] for m in zonefile.to_draw(doc)]
    floors = {i: f for i in ids if (f := floor_of(Bundle(f'{zone}/{i}', repo)))}
    doc = zonefile.load(zone, repo)               # again: the heights take a while, and another map's run may have written it
    was = {m['id']: m.get(LEVEL) for m in doc['maps']}
    for m in doc['maps'] if change else ():
        change(m)
    if wrong(doc):
        raise SystemExit(wrong(doc))
    hand = {m['id']: m[LEVEL] for m in doc['maps'] if m.get(HAND)}
    found, close = propose(floors, hand)
    found |= hand
    top = max(found.values(), default=-1)
    empty = sorted(set(range(top)) - set(found.values()))
    if empty and len(floors.keys() | hand.keys()) == len(ids):
        close.append(f'no map is on level {" or ".join(map(str, empty))}, and the highest is {top}')
    maps = [zonefile.with_level(m, found.get(m['id'])) for m in doc['maps']]
    if maps != doc['maps'] or change:
        doc['maps'] = maps
        if not dry:
            atomic_write(zonefile.path(zone, repo), zonefile.text(doc))
    heights = {i: tuple(round(float(v), 1) + 0.0 for v in np.percentile(f.heights, (10, 50, 90))) for i, f in floors.items()}
    now = {m['id']: m.get(LEVEL) for m in maps}
    return Levels(zone, doc, heights, close, {i: (was.get(i), v) for i, v in now.items() if v != was.get(i)})


def told(got, keys=()):
    """What `fill` has to say: the numbers it replaced, the close calls, and the finished maps that need a new title for it, but for
    `keys`, which get one now."""
    out = [f'{got.zone}/{i}: level {now if now is not None else "gone"}, it was {was}; only `mg levels {got.zone}/{i} --set {was}` keeps '
           'a number' for i, (was, now) in got.changed.items() if was is not None and not _by_hand(got.doc, i)]
    out += [f'zone {got.zone}, a close call: {c}' for c in got.close]
    return out


def needs(zone, repo='.', but=()):
    """The line that says which finished maps show old levels, or []."""
    maps = [k for k in late_maps(zone, repo) if k not in but]
    return [f'zone {zone}: the levels changed for {", ".join(maps)}: run `mg title` and `mg compose` for '
            + ('it' if len(maps) == 1 else 'each')] if maps else []


def _by_hand(doc, i):
    return any(m['id'] == i and m.get(HAND) for m in doc['maps'])


def table(found):
    """The levels as a Markdown table, a line per map to draw, the highest map of a zone first."""
    out = ['| zone | levels | map | its level (0 the lowest) | lowest tenth | median | highest tenth (yalm) |', '|---|---|---|---|---|---|---|']
    for z in found:
        maps = zonefile.to_draw(z.doc)
        count = of(z.doc, maps[0]['id'])[1] if maps else None
        head = f'{z.zone} {z.doc.get("name") or "(no name)"}', count or 'not all maps have one yet'
        for m in sorted(maps, key=lambda m: (-m.get(LEVEL, -1), -z.heights.get(m['id'], (0, 0))[1], m['id'])):
            level = '-' if LEVEL not in m else f'{m[LEVEL]}{", by hand" if m.get(HAND) else ""}'
            out.append(f'| {head[0]} | {head[1]} | {m["id"]} | {level} | ' + ' | '.join(map(str, z.heights.get(m['id'], '---'))) + ' |')
            head = '', ''
    return '\n'.join(out)


def main(argv):
    from .title import finished
    p = argparse.ArgumentParser(prog='mapgen levels', description='The level of each map of a zone, in zone.json: work it out from the '
                                'height maps, or set it by hand. 0 is the lowest.')
    p.add_argument('keys', nargs='*', help='zones (9); with --set or --auto maps (9/2). Default: every zone with a finished map')
    how = p.add_mutually_exclusive_group()
    how.add_argument('--set', type=int, metavar='N', help='these maps are on level N, whatever their heights say')
    how.add_argument('--auto', action='store_true', help='these maps get the level that their heights say again')
    p.add_argument('--dry', action='store_true', help='write nothing')
    a = p.parse_args(argv)
    by_zone, change = {}, a.set is not None or a.auto
    if a.set is not None and a.set < 0:
        p.error('--set: 0 is the lowest level')
    if change:
        if not a.keys:
            p.error('--set and --auto: name the maps')
        for k in a.keys:
            zone, mid = map(int, zonefile.told(k).split('/'))
            if not any(m['id'] == mid for m in zonefile.to_draw(zonefile.load(zone) or {'maps': []})):
                p.error(f'{k}: zone.json of zone {zone} has no such map to draw')
            by_zone.setdefault(zone, set()).add(mid)
    elif wrong := [k for k in a.keys if not k.isdigit()]:
        p.error(f'{wrong[0]}: name whole zones, or say --set N or --auto')
    zones = by_zone or [int(k) for k in a.keys] or sorted({int(k.split('/')[0]) for k in finished()})
    found = []
    for zone in zones:
        def edit(m, ids=by_zone.get(zone, ())):
            if m['id'] in ids:
                m.pop(HAND, None)
                if a.set is not None:
                    m.update({LEVEL: a.set, HAND: True})
        got = fill(zone, dry=a.dry, change=edit if change else None)
        if got is None:
            p.error(f'zone {zone} has no zone.json')
        found.append(got)
    many = [z for z in found if len(zonefile.to_draw(z.doc)) > 1]
    if many:
        print(table(many))
    lone = [z for z in found if len(zonefile.to_draw(z.doc)) == 1]
    if lone:
        print(f'zones with one map, on level 0 when it has height maps: {", ".join(str(z.zone) for z in lone)}')
    for line in [s for z in found for s in told(z) + ([] if a.dry else needs(z.zone))]:
        print(line)
    return 0
