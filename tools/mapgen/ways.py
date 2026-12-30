"""The exits, drops and climbing places of a map as tables, for its brief (SPEC 52). Our own code.

`exits` puts the exits of the zone line boxes, exits.generated.json and exits.json together, one row each.

`drops` looks from every edge of the floor people walk on outward: where the next floor lies more than a step lower, with nothing in
between that stops a fall, people can drop. Most cliffs of a field are such places, and one walks round them. So only those come into
the table where the bake has no way on foot from the lower floor to the upper one: a step from cell to cell over STEEP counts as none, also
on a map that keeps the former limits (params.FORMER), or every rough rock would be a stair there. measure.py's `drops` reads the height
maps, which know neither walls nor what is joined on foot, so it lists every cliff; it stays as it is, for the drawing. Whether the game lets a player climb back the data
cannot say: the table asks somebody to check.
"""
import math
import os
import re
import time

import numpy as np
from scipy import ndimage

from tools import zonedata

from . import bake as B
from . import notfloor as NF
from . import reach as R
from . import walkable as W
from .params import over

FAR = 8.0                                         # yalm: how far out the lower floor may begin (a slope of 45 degrees, 8 yalm high)
DEEP = 25.0                                       # yalm: a deeper fall is the edge of the world, not a way
GROUND = 60.0                                     # yalm²: a smaller piece of floor is a crate, a ledge, a roof ornament
LARGE = 3600.0                                    # yalm²: a piece this large is ground, whatever it holds
SHORT = 2.5                                       # yalm: a drop narrower than a doorway is a gap between two rocks
STEEP = 0.5                                       # yalm: a higher step from one cell to the next, 0.25 yalm on, is a rock face, not a way up
HOLDS = .6                                        # the largest ground keeps this share without the steep steps, or they are ways up here
MANY = 15                                         # rows of the table of drops in the brief
FILE = 'drops.json'                               # in the map's cache, geometry/: made again by every setup, never in git
JOIN = 1.5                                        # yalm: drops this near, between the same floors, are one


def grounds(s, floor, doors):
    """(the piece of ground each span of `floor` belongs to, -1 for the others; each piece's area in cells): what is joined on foot,
    through doors too."""
    piece, size = R.components(s, floor)
    to = np.arange(len(size))

    def root(k):
        while to[k] != k:
            k = to[k]
        return k
    for d in doors:
        at = {root(k) for k in np.unique(piece[R.portal_spans(s, d, mask=floor)]).tolist()}
        for k in at:
            to[k] = min(at)
    to = np.array([root(k) for k in range(len(to))], np.int64)
    area = np.bincount(to, weights=size, minlength=len(to)) if len(to) else np.zeros(0)
    return np.where(piece >= 0, to[np.maximum(piece, 0)] if len(to) else -1, -1), area


def edges(s, piece, big, walked, params):
    """(the upper span, the lower span) of every place where walked floor ends and other ground begins lower down. `big`: which pieces
    count as ground, `walked`: the spans people reach."""
    climb, cols, ob = over(params), R.Columns(s), W.Obstacles(s)
    fh, got = cols.fh, []
    for d, (di, dj) in enumerate(R.DIRS):
        a = np.flatnonzero(walked & (piece >= 0) & big[np.maximum(piece, 0)] & (s['nbr'][:, d] < 0))
        for n in range(1, int(FAR / s['cs']) + 1):
            if not len(a):
                break
            i, j, f = s['i'][a] + di * n, s['j'][a] + dj * n, fh[a]
            stop = ob.blocking(i, j, f, climb, params['agent_height'])
            lo, hi = cols.range(i, j)
            low, same = np.full(len(a), -1, np.int64), np.zeros(len(a), bool)
            for off in range(int((hi - lo).max(initial=0))):
                q = np.minimum(lo + off, len(fh) - 1)
                on = (lo + off < hi) & (piece[q] >= 0)
                same |= on & (np.abs(fh[q] - f) <= climb) & big[np.maximum(piece[q], 0)]      # a small ledge on the way down stops nothing
                stop |= (lo + off < hi) & (fh[q] > f + climb) & (fh[q] < f + params['agent_height'])
                m = on & (fh[q] < f - climb) & (fh[q] >= f - DEEP) & big[np.maximum(piece[q], 0)] & (fh[q] + s['h'][q] * s['ch'] >= f)
                low[m] = q[m]                     # spans lie bottom to top: the highest under it, open up to the edge
            m = (low >= 0) & ~stop & ~same
            got.append(np.stack([a[m], low[m]], axis=1))
            a = a[~(m | stop | same)]
    return np.concatenate(got) if got else np.zeros((0, 2), np.int64)


def not_steep(s):
    """The spans without the links that go up or down more than STEEP, half a cell of height for the rounding."""
    fh, nbr = R.floor_h(s), s['nbr'].copy()
    for d in range(nbr.shape[1]):
        k = np.flatnonzero(nbr[:, d] >= 0)
        nbr[k[np.abs(fh[k] - fh[nbr[k, d]]) > STEEP + s['ch'] / 2], d] = -1
    return {**s, 'nbr': nbr}


def visited(s, piece, area, floor, boxes, cs, least=GROUND):
    """Which pieces people come to: those that hold most of an exit, a door, a lift or a room's entrance, and the large ones."""
    out = area * cs * cs >= LARGE
    geo = (*R.centres(s), R.floor_h(s))
    for b in boxes:
        at = piece[R.box_spans(s, b, mask=floor, geo=geo)]
        if len(at):
            out[np.bincount(at).argmax()] = True
    return out & (area * cs * cs >= least)


def drops(s, walked, floor, boxes, params):
    """[{at: (x, north), h: (upper, lower), long, area: (yalm² above, below), reached: whether people walk to the lower floor too}],
    the largest ground below first."""
    cs, doors = float(s['cs']), [b for b in boxes if b.kind == '_']
    joined, whole = grounds(s, floor, doors)
    s = not_steep(s)
    piece, area = grounds(s, floor, doors)
    if len(area) and area.max() < HOLDS * whole.max():          # terraces with rough ramps all over (51/0): the bake's own steps then
        piece, area = joined, whole
    if not len(area):
        return []
    big = visited(s, piece, area, floor, boxes, cs)
    past = visited(s, piece, np.zeros(len(area)), floor, [b for b in boxes if b.kind == 'z'], cs, 0) & big       # people come out of these
    pair = edges(s, piece, big, walked | past[np.maximum(piece, 0)] & (piece >= 0), params)
    pair = pair[piece[pair[:, 0]] != piece[pair[:, 1]]]
    fh, out = R.floor_h(s), []
    x, n = R.centres({k: s[k] for k in ('bmin', 'i', 'j', 'cs')})
    keys = piece[pair].astype(np.int64)
    for up, low in np.unique(keys, axis=0).tolist():
        e = pair[(keys[:, 0] == up) & (keys[:, 1] == low)]
        i, j = s['i'][e[:, 0]], s['j'][e[:, 0]]
        i0, j0, pad = i.min(), j.min(), int(JOIN / cs) + 1
        m = np.zeros((j.max() - j0 + 2 * pad + 1, i.max() - i0 + 2 * pad + 1), bool)
        m[j - j0 + pad, i - i0 + pad] = True
        lab = ndimage.label(ndimage.binary_dilation(m, iterations=pad // 2), np.ones((3, 3)))[0][j - j0 + pad, i - i0 + pad]
        places = []
        for k in np.unique(lab):
            t = e[lab == k]
            xy = np.stack([x[t[:, 0]], n[t[:, 0]]], axis=1)
            long = float(np.hypot(*np.ptp(xy, axis=0))) + cs
            if long >= SHORT:
                mid = t[np.argmin(np.hypot(*(xy - np.median(xy, axis=0)).T))]
                places.append({'at': (float(x[mid[0]]), float(n[mid[0]])), 'foot': (float(x[mid[1]]), float(n[mid[1]])),
                               'h': (float(np.median(fh[t[:, 0]])), float(np.median(fh[t[:, 1]]))), 'long': long})
        if places:                                # the shallowest is where one would go down
            places.sort(key=lambda d: d['h'][0] - d['h'][1])
            out.append({**places[0], 'more': [d['at'] for d in places[1:]], 'area': (float(area[up] * cs * cs), float(area[low] * cs * cs)),
                        'pieces': (up, low), 'reached': bool(walked[e[:, 1]].mean() > .5)})
    return sorted(out, key=lambda d: -d['area'][1])


def build(bundle, client):
    """drops.json: the drops, in px."""
    from .frame import project
    from .imgio import json_text, atomic_write
    from .layout import PX
    t0, frame = time.time(), bundle.frame()
    s, rc = B.load_spans(bundle.path('nav', 'main.spans.npz')), R.load(bundle, ('reached',))
    dry, off = s['area'] == B.AREA_FLOOR, NF.by_bake(bundle)[0].get('main')
    if off is not None:
        dry = dry & ~off
    boxes = [b for some in R.zone_boxes(bundle, client) for b in some or () if b.kind in '_zm@']
    rows = []
    for d in drops(s, rc['main_reached'] & dry, dry, boxes, frame['params']):
        px = lambda p: [float(v) * PX for v in project(frame, *p)]
        at, foot = px(d['at']), px(d['foot'])
        if all(0 <= v < 512 * PX for v in at):
            rows.append({'at': [round(v) for v in at], 'high': side(foot, at), 'down': round(d['h'][0] - d['h'][1], 1), 'long': round(d['long'], 1),
                         'more': [[round(v) for v in px(p)] for p in d['more']], 'reached': d['reached']})
    atomic_write(bundle.path('geometry', FILE), json_text({'drops': rows}))
    bundle.log('drops', t0, drops=len(rows))
    return rows


def side(a, b):
    """The side of the compass on which b lies, seen from a (px, y south)."""
    k = round(math.degrees(math.atan2(a[1] - b[1], b[0] - a[0])) / 45) % 8
    return ('east', 'north-east', 'north', 'north-west', 'west', 'south-west', 'south', 'south-east')[k]


# ---- the exits -----------------------------------------------------------------------------------------------------------

NEAR = 250                                        # px between an entry of exits.json, set by hand, and the zone line it means
ONE_WAY = {'to': 'marked: people only arrive here', 'from': 'marked: people only leave here',
           'drop': 'marked: a drop, people only leave here', 'land': 'marked: the foot of a drop, people only arrive here'}


def marked(entry):
    """What the data marks of an exit's direction: "" when nothing."""
    m = re.match(r'(?:zone|map|teleporter)_(to|from)(?:_|$)|(drop|land)_', entry['marker'])
    way = entry.get('way') or ''
    return '; '.join(x for x in (ONE_WAY[m[1] or m[2]] if m else '', f'"{way}"' if way else '') if x)


def exits(bundle, feats, repo='.'):
    """[{rid, to: {zone, map} or None, at: px or None, way, note}]: the zone lines of `feats` (features.geojson), then what else
    exits.generated.json and exits.json have on this map. An entry of exits.json stands for the zone line to the same zone that lies
    nearest, within NEAR px."""
    from .frame import project
    from .layout import PX
    frame = bundle.frame()
    zone, me = frame['zone'], frame['map_id']
    px = lambda e: [round(float(v) * PX) for v in project(frame, e['x'], e['y'])] if 'x' in e else None
    out = []
    for f in sorted((f for f in feats if f['properties']['kind'] == 'zone_line'), key=lambda f: f['id']):
        p, c = f['properties'], f['geometry'].centroid
        out.append({'rid': p['rid'], 'to': {'zone': p['dest_zone']} if p.get('dest_zone') else None, 'at': [round(c.x * PX), round(c.y * PX)],
                    'way': '', 'note': '', 'role': p.get('role'), 'angle': p.get('angle')})
    for e in zonedata.generated(zone, repo):
        rid, at = str(e.get('ref', '')).split('->')[0], px(e)
        if not zonedata.is_exit(e) or e['map'] not in (me, None) or not at or not all(0 <= v < 512 * PX for v in at):
            continue
        row = next((x for x in out if x['rid'] == rid), None)
        if row:
            row['to'] = {**(row['to'] or {}), **e['to']}
        else:
            out.append({'rid': rid, 'to': e['to'], 'at': at, 'way': '', 'note': 'the data puts it on no map' if e['map'] is None else ''})
    hand = [(e, px(e)) for e in zonedata.placed(zone, repo) if zonedata.is_exit(e) and e['map'] == me]
    pairs = sorted((math.dist(at, x['at']), i, j) for i, (e, at) in enumerate(hand) if at for j, x in enumerate(out)
                   if x['to'] and x['to'].get('zone') == e['to'].get('zone'))
    took, held = set(), set()
    for d, i, j in pairs:
        if d <= NEAR and i not in took and j not in held:
            took.add(i)
            held.add(j)
            out[j]['way'] = marked(hand[i][0])
    for i, (e, at) in enumerate(hand):
        if i not in took:
            out.append({'rid': '-', 'to': e['to'], 'at': at, 'way': marked(e), 'note': 'set by hand, not exact' if at else 'the data has no place for it'})
    return out


def climbs(bundle, repo='.'):
    """The px of the climbing places the data has on this map."""
    from .frame import project
    from .layout import PX
    frame = bundle.frame()
    return [[round(float(v) * PX) for v in project(frame, e['x'], e['y'])] for e in zonedata.placed(frame['zone'], repo)
            if e['marker'].startswith('climbing') and e['map'] == frame['map_id'] and 'x' in e]


# ---- in the brief --------------------------------------------------------------------------------------------------------

def cell(at):
    from .criteria import grid_ref
    from .layout import PX
    return grid_ref(at[0] / PX, at[1] / PX)


def others(more):
    return '; '.join(f'({x}, {y})' for x, y in more[:4]) + (f' and {len(more) - 4} more' if len(more) > 4 else '')


def drop_lines(bundle, repo='.'):
    """The drops and the climbing places, as sections of the brief."""
    rows = bundle.read_json('geometry', FILE)['drops'] if bundle.exists('geometry', FILE) else []
    out = []
    if rows:
        out += ['', '## Drops', '', 'Where people can fall from walked floor to other floor, and the data shows no way on foot back up there. Each looks one-way and must be '
                'checked: the data cannot say whether the game lets a player climb back. A cliff people walk round is not listed.', '',
                '| cell | at (px) | down (yalm) | high side | edge (yalm) | also at | the floor below |', '|---|---|---|---|---|---|---|']
        out += [f'| {cell(d["at"])} | ({d["at"][0]}, {d["at"][1]}) | {d["down"]} | {d["high"]} | {d["long"]} | {others(d["more"])} | '
                f'{"people walk there too" if d["reached"] else "no other way in found"} |' for d in rows[:MANY]]
        out += [f'And {len(rows) - MANY} smaller ones.'] * (len(rows) > MANY)
    up = climbs(bundle, repo)
    if up:
        out += ['', '## Climbing places', '', 'Where the data has a place that players climb: '
                + '; '.join(f'{cell(a)} ({a[0]}, {a[1]})' for a in up) + '.']
    return out
