"""The levels of a zone with several maps, for the title's floor indicator (SPEC 43): how many storeys its maps lie on, and
which one each is. Worked out from the height maps in zones/, never from the names or numbers of the maps.

    python -m tools.mapgen title --levels [<zone> ...]      the proposal for each zone, with the heights, as a table

A level is a storey, not a map: maps side by side at one height share one. A map's height is the median height of its floor.
- No map lies over another (`over`): they lie side by side, one level, whatever their heights. A cave that slopes is no tower.
- Else the heights, in order, part into levels where two neighbours are APART or more, and belong together up to SAME.
- Where that does not settle it nothing is proposed, and `why` says what is in the way: a height in between, two maps one over the
  other that would share a level, or a map of the zone that has no height maps yet.

An editor's word goes first: `"levels": [[15], [1, 5, 6], [2], [3], [4]]` in the zone's zone.json, the game's numbers of the maps,
the lowest level first. `mg zones` keeps it.
"""
import glob
import itertools
import os
from collections import namedtuple

import numpy as np

from . import imgio, zonefile
from .bundle import Bundle

SAME, APART = 4.0, 8.0     # yalm: maps up to SAME apart are on one level, from APART on two. A storey of the game is 8 to 40
CELL = 4.0                 # yalm: the squares in which two maps are compared
OVER = 0.05                # share of the smaller map: with less of it over or under another they only meet at a stair
STEP = 4                   # every fourth pixel of a height map is plenty

# maps: {map id: its level, 0 the lowest}, None when nothing is settled; count: how many; heights: {map id: (10th, 50th, 90th percentile)}
Levels = namedtuple('Levels', 'zone name maps count why heights')
Floor = namedtuple('Floor', 'heights cells')       # every height; {square of the world: the median height in it}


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
    """How far floor b lies over floor a, in yalm (less than 0: under it), where they share the squares of the world; None
    when they share next to none, or lie at one height there."""
    both = a.cells.keys() & b.cells.keys()
    if len(both) < OVER * min(len(a.cells), len(b.cells)):
        return None
    d = float(np.median([b.cells[c] - a.cells[c] for c in both]))
    return d if abs(d) > SAME else None


def propose(floors):
    """({map: level}, None), or (None, why not), of {map: Floor}."""
    at = {k: float(np.median(f.heights)) for k, f in floors.items()}
    ids = sorted(at, key=lambda k: (at[k], k))
    stacked = [(a, b) for a, b in itertools.combinations(ids, 2) if over(floors[a], floors[b]) is not None]
    if not stacked:
        return dict.fromkeys(ids, 0), None
    out, level, lowest = {ids[0]: 0}, 0, ids[0]
    for a, b in zip(ids, ids[1:]):
        gap = at[b] - at[a]
        if SAME < gap < APART:
            return None, f'maps {a} and {b} are {gap:.1f} yalm apart ({at[a]:.1f} and {at[b]:.1f}): one level or two'
        if gap >= APART:
            level, lowest = level + 1, b
        elif (rise := at[b] - at[lowest]) > SAME:                     # in steps, each too small to part two maps
            return None, f'maps {lowest} and {b} are {rise:.1f} yalm apart with others between them: one level or two'
        out[b] = level
    upside = [(a, b) for a, b in stacked if out[a] < out[b] and over(floors[a], floors[b]) < 0]
    if upside:
        a, b = upside[0]
        return None, f'map {b} is the higher one on the whole ({at[b]:.1f} to {at[a]:.1f}) but lies under map {a} where they meet'
    same = [(a, b) for a, b in stacked if out[a] == out[b]]
    if same:
        a, b = same[0]
        return None, f'maps {a} and {b} have one height ({at[a]:.1f} and {at[b]:.1f}) but lie one over the other'
    return out, None


def by_hand(doc, maps):
    """({map: level}, None) of the editors' `levels` in zone.json, or (None, what is wrong with it)."""
    said = [i for level in doc['levels'] for i in level]
    for wrong, ids in (('names twice', sorted({i for i in said if said.count(i) > 1})), ('has no', sorted(maps - set(said))),
                       ('names a map there is not:', sorted(set(said) - maps))):
        if ids:
            return None, f'"levels" in zone.json {wrong} {", ".join(map(str, ids))}'
    return {i: k for k, level in enumerate(doc['levels']) for i in level}, None


def of_zone(zone, repo='.'):
    """The Levels of a zone."""
    doc = zonefile.load(zone, repo) or {'maps': []}
    ids = [m['id'] for m in zonefile.to_draw(doc)]
    if len(ids) < 2:
        return Levels(zone, doc.get('name'), dict.fromkeys(ids, 0), 1, None, {})
    floors = {i: floor_of(Bundle(f'{zone}/{i}', repo)) for i in ids}
    missing = [i for i, f in floors.items() if f is None]
    heights = {i: tuple(round(float(v), 1) for v in np.percentile(f.heights, (10, 50, 90))) for i, f in floors.items() if f}
    if doc.get('levels'):
        maps, why = by_hand(doc, set(ids))
    elif missing:
        maps, why = None, f'no height maps yet of {", ".join(map(str, missing))}'
    else:
        maps, why = propose(floors)
    return Levels(zone, doc.get('name'), maps, maps and max(maps.values()) + 1, why, heights)


def table(found):
    """The proposals as a Markdown table, a line per map, the highest map of a zone first."""
    out = ['| zone | levels | map | its level (0 the lowest) | lowest tenth | median | highest tenth (yalm) |', '|---|---|---|---|---|---|---|']
    for z in found:
        head = f'{z.zone} {z.name or "(no name)"}', str(z.count) if z.maps else f'not settled: {z.why}'
        for i, h in sorted(z.heights.items(), key=lambda t: (-t[1][1], t[0])):
            out.append(f'| {head[0]} | {head[1]} | {i} | {z.maps[i] if z.maps else "-"} | {h[0]} | {h[1]} | {h[2]} |')
            head = '', ''
    return '\n'.join(out)
