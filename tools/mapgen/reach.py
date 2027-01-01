"""The flood over a bake (SPEC-v1.md 6.3, flood steps 1-8): seeds, reach, levels, level cleanup, pieces, unreached and
water components. Pure functions over the span arrays from bake.py, plus the stage driver `build`.

Span arrays (bake.read_spans): i, j (cell), y (floor, ch units above bmin[1]), h (headroom), area (1 floor,
3 water), nbr (N, 4) linked neighbour per direction, bmin, cs, ch, width, height; obstacles oi, oj, obot, otop.
"""
import functools
import math
import time
from dataclasses import dataclass, replace

import numpy as np

from tools import zonedata

from . import alternate
from . import bake as B
from .imgio import write_npz
from .params import NEAR, cell_u2

DIRS = ((-1, 0), (0, 1), (1, 0), (0, -1))   # Recast directions: (di, dj) for 0 -x, 1 +n, 2 +x, 3 -n
SEEDS = frozenset('_m@es')      # the kinds of box that seed the flood; a set, for '' is in every string


@dataclass(frozen=True)
class Box:
    """A trigger box in world axes (h up): centre, size (along x, up, along n) and rotation about the vertical."""
    id: str
    kind: str          # '_' door, 'z' zone line, 'm' sub-area, '@' lift, 'e' event, 's' extra seed, '' no name
    x: float
    n: float
    h: float
    size: tuple
    rot: float = 0.0
    param: int = 0

    @classmethod
    def from_rid(cls, b):
        """RID boxes rotate about the client's vertical axis, which points down: about up, the angle is negated."""
        return cls(b.id, b.id[:1], b.x, b.north, -b.height, tuple(b.size), -b.rot_y, b.param)

    @property
    def floor(self):
        return self.h - self.size[1] / 2

    def contains(self, x, n, grow=0.0):
        c, s = math.cos(self.rot), math.sin(self.rot)
        dx, dn = x - self.x, n - self.n
        lx, ln = dx * c + dn * s, -dx * s + dn * c
        return (np.abs(lx) <= self.size[0] / 2 + grow) & (np.abs(ln) <= self.size[2] / 2 + grow)

    def touches(self, other, grow=1.0):
        r1 = math.hypot(self.size[0], self.size[2]) / 2 + grow
        r2 = math.hypot(other.size[0], other.size[2]) / 2
        return (math.hypot(self.x - other.x, self.n - other.n) <= r1 + r2
                and abs(self.h - other.h) <= (self.size[1] + other.size[1]) / 2 + 2.0)


# ---- span geometry ---------------------------------------------------------------------------------------------

def floor_h(s):
    """World floor height of each span. Recast rounds span tops up to whole cells, so the floor lies in the cell
    below y; its middle is within half a cell of the true height."""
    return s['bmin'][1] + (s['y'] - 0.5) * s['ch']


def centres(s):
    return s['bmin'][0] + (s['i'] + 0.5) * s['cs'], s['bmin'][2] + (s['j'] + 0.5) * s['cs']


def cell_key(s, i, j):
    return j.astype(np.int64) * s['width'] + i


class Columns:
    """Span lookup by cell: spans are stored in cell order (Recast builds them row by row)."""

    def __init__(self, s):
        self.s = s
        self.key = cell_key(s, s['i'], s['j'])
        assert np.all(np.diff(self.key) >= 0), 'spans not in cell order'

    @functools.cached_property
    def fh(self):
        """floor_h of the spans, once for every lookup through these columns."""
        return floor_h(self.s)

    def range(self, i, j):
        ok = (i >= 0) & (i < self.s['width']) & (j >= 0) & (j < self.s['height'])
        k = cell_key(self.s, np.where(ok, i, 0), np.where(ok, j, 0))
        lo, hi = np.searchsorted(self.key, k, 'left'), np.searchsorted(self.key, k, 'right')
        hi[~ok] = lo[~ok]
        return lo, hi


def box_spans(s, box, grow=1.0, vwin=2.0, mask=None, geo=None):
    """Spans inside a box grown by `grow` horizontally, within its height window grown by `vwin`. In each column only
    the span nearest the box centre's height is kept (SPEC-v1 6.3 flood step 1). `geo`: (centres x, n, floor_h) of the
    bake, when the caller asks for many boxes."""
    x, n, fh = geo or (*centres(s), floor_h(s))
    pad = math.hypot(box.size[0], box.size[2]) / 2 + grow + s['cs']
    cand = np.flatnonzero((np.abs(x - box.x) <= pad) & (np.abs(n - box.n) <= pad))
    if mask is not None:
        cand = cand[mask[cand]]
    cand = cand[box.contains(x[cand], n[cand], grow) & (np.abs(fh[cand] - box.h) <= box.size[1] / 2 + vwin)]
    if not len(cand):
        return cand
    key = cell_key(s, s['i'][cand], s['j'][cand])
    order = np.lexsort((np.abs(fh[cand] - box.h), key))
    first = np.r_[True, key[order][1:] != key[order][:-1]]
    return cand[order][first]


def portal_spans(s, box, grow=1.0, mask=None):
    """Spans inside a door box grown by `grow` whose floor is within NEAR of the box floor (flood step 3)."""
    x, n = centres(s)
    fh = floor_h(s)
    pad = math.hypot(box.size[0], box.size[2]) / 2 + grow + s['cs']
    cand = np.flatnonzero((np.abs(x - box.x) <= pad) & (np.abs(n - box.n) <= pad))
    if mask is not None:
        cand = cand[mask[cand]]
    return cand[box.contains(x[cand], n[cand], grow) & (np.abs(fh[cand] - box.floor) <= NEAR)]


# ---- the flood -------------------------------------------------------------------------------------------------

def passable(s, params, blocked=None):
    ok = (s['area'] == B.AREA_FLOOR) | ((s['area'] == B.AREA_WATER) & bool(params['wade']))
    if blocked is not None:
        ok &= ~blocked
    return ok


def blocked_spans(s, blocks):
    """Spans inside the per-map `block` boxes: {"x": [x0, x1], "n": [n0, n1], "h": [h0, h1]} in world yalms."""
    out = np.zeros(len(s['y']), bool)
    if not blocks:
        return out
    x, n = centres(s)
    fh = floor_h(s)
    for b in blocks:
        out |= ((x >= b['x'][0]) & (x <= b['x'][1]) & (n >= b['n'][0]) & (n <= b['n'][1])
                & (fh >= b.get('h', [-1e9, 1e9])[0]) & (fh <= b.get('h', [-1e9, 1e9])[1]))
    return out


BLOCK = 1 << 22      # spans whose links are read at once: a large outdoor map has 30 million, with four links each


def links(s, keep):
    """The heightfield links (src, dst) for which keep(src, dst) holds, span by span and direction by direction, as int32.
    Read in blocks, so that only the links kept take memory."""
    out = [(np.zeros(0, np.int32), np.zeros(0, np.int32))]
    for a in range(0, len(s['nbr']), BLOCK):
        nb = s['nbr'][a:a + BLOCK]
        dst = nb.ravel()
        src = np.repeat(np.arange(a, a + len(nb), dtype=np.int32), 4)
        e = np.flatnonzero(dst >= 0)
        src, dst = src[e], dst[e]
        e = keep(src, dst)
        out.append((src[e], dst[e].astype(np.int32, copy=False)))
    return tuple(np.concatenate(a) for a in zip(*out))


def graph_edges(s, params, ok, stop, doors=()):
    """Directed edges (src, dst) of the flood graph: heightfield links between passable spans, door portals, and
    one-way drops when max_drop > 0. Spans in `stop` (zone-line boxes) are reached across the box but send no edge
    out of it."""
    def keep(src, dst):
        return ok[src] & ok[dst] & ~(stop[src] & ~stop[dst])     # inside a zone-line box, but not out of it
    n = len(s['y'])
    srcs, dsts = [], []
    climb = params['climb']
    for box in doors:
        p = portal_spans(s, box, mask=ok)
        if len(p) > 1:
            srcs += [np.full(len(p) - 1, p[0]), p[1:]]
            dsts += [p[1:], np.full(len(p) - 1, p[0])]
    if params.get('max_drop', 0) > 0:
        cols = Columns(s)
        fh = floor_h(s)
        idx = np.flatnonzero(ok)
        for di, dj in DIRS:
            lo, hi = cols.range(s['i'][idx] + di, s['j'][idx] + dj)
            for off in range(int((hi - lo).max(initial=0))):
                p = lo + off
                has = p < hi
                q = np.minimum(p, n - 1)
                drop = fh[idx] - fh[q]
                m = has & (drop > climb) & (drop <= params['max_drop'])
                srcs.append(idx[m])
                dsts.append(q[m])
    src, dst = links(s, keep)
    if srcs:
        more, to = np.concatenate(srcs), np.concatenate(dsts)
        e = keep(more, to)
        src, dst = np.concatenate([src, more[e].astype(np.int32)]), np.concatenate([dst, to[e].astype(np.int32)])
    return src, dst


def flood(n, src, dst, seeds):
    """BFS from all seeds at once. Returns (reached mask, index of the seed span that reached each span or -1)."""
    reached = np.zeros(n, bool)
    seed_of = np.full(n, -1, np.int64)
    seeds = np.unique(np.asarray(seeds, np.int64))
    if not len(seeds):
        return reached, seed_of
    src = np.concatenate([src, np.full(len(seeds), n, src.dtype)])
    dst = np.concatenate([dst, seeds.astype(dst.dtype)])
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import breadth_first_order
    g = csr_matrix((np.ones(len(src), np.int8), (src, dst)), shape=(n + 1, n + 1))
    del src, dst
    order, pred = breadth_first_order(g, n, directed=True, return_predecessors=True)
    del g
    order = order[order != n]
    reached[order] = True
    anc = pred[:n].astype(np.int64)
    anc[seeds] = seeds
    anc[~reached] = -1
    for _ in range(64):                      # pointer doubling: every reached span points at its seed
        r = anc >= 0
        nxt = anc.copy()
        nxt[r] = anc[anc[r]]
        if np.array_equal(nxt, anc):
            break
        anc = nxt
    seed_of[reached] = anc[reached]
    return reached, seed_of


def column_levels(s, sel, agent_height):
    """Flood step 5: for each selected span, the number of selected spans below it in its column with at least
    agent_height of gap. -1 for spans not selected."""
    lev = np.full(len(s['y']), -1, np.int64)
    idx = np.flatnonzero(sel)
    if not len(idx):
        return lev
    fh = floor_h(s)[idx]
    key = cell_key(s, s['i'][idx], s['j'][idx])
    order = np.lexsort((fh, key))
    k, f = key[order], fh[order]
    count = np.zeros(len(idx), np.int64)
    for off in range(1, len(idx)):
        same = np.zeros(len(idx), bool)
        same[off:] = k[off:] == k[:-off]
        if not same.any():
            break
        below = np.zeros(len(idx), bool)
        below[off:] = same[off:] & (f[off:] - f[:-off] >= agent_height - 1e-6)
        count += below
    lev[idx[order]] = count
    return lev


def components(s, sel, same=None):
    """Connected components of the selected spans under the heightfield links (both ends selected, and with equal
    `same` labels when given). Returns labels (-1 off the selection) and sizes."""
    n = len(s['y'])

    def keep(src, dst):
        e = sel[src] & sel[dst]
        if same is not None:
            e &= same[src] == same[dst]
        # a link both ways joins its two spans once: half the graph
        there, back = np.flatnonzero(e & (dst < src)), np.zeros(len(e), bool)
        back[there] = (s['nbr'][dst[there]] == src[there][:, None]).any(axis=1)
        return e & ~back
    src, dst = links(s, keep)
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import connected_components
    g = csr_matrix((np.ones(len(src), np.int8), (src, dst)), shape=(n, n))
    del src, dst
    k, lab = connected_components(g, directed=False)
    del g
    lab = lab[sel]
    present = np.zeros(k, bool)
    present[lab] = True
    inv = (np.cumsum(present) - 1)[lab]          # np.unique's inverse, without its sort of every span
    out = np.full(n, -1, np.int64)
    out[sel] = inv
    return out, np.bincount(inv, minlength=int(present.sum()))


def relabel_small(s, sel, level, min_cells):
    """Flood step 6: level regions smaller than min_cells take the level of the neighbouring region they share the
    most links with. Returns (new levels, relabelled span count)."""
    reg, size = components(s, sel, level)
    # slivers too: regions with no span whose four links all stay inside the region (at most two cells wide)
    nb = s['nbr']
    inner = sel & np.all(nb >= 0, axis=1)
    inner[inner] = np.all(reg[nb[inner]] == reg[inner][:, None], axis=1)
    has_inner = np.zeros(len(size), bool)
    has_inner[reg[inner]] = True
    small = np.flatnonzero((size < min_cells) | ~has_inner)
    if not len(small):
        return level, 0
    src, dst = links(s, lambda src, dst: sel[src] & sel[dst] & (reg[src] != reg[dst]))
    is_small = np.zeros(len(size), bool)
    is_small[small] = True
    m = is_small[reg[src]] & (level[dst] != level[src])
    if not m.any():
        return level, 0
    pairs = np.stack([reg[src[m]], level[dst[m]]], axis=1)
    uniq, cnt = np.unique(pairs, axis=0, return_counts=True)
    order = np.lexsort((-cnt, uniq[:, 0]))
    uniq = uniq[order]
    first = np.r_[True, uniq[1:, 0] != uniq[:-1, 0]]
    target = dict(zip(uniq[first, 0].tolist(), uniq[first, 1].tolist()))
    new = level.copy()
    regs = np.array(sorted(target))
    tl = np.array([target[r] for r in regs])
    hit = sel & np.isin(reg, regs)
    lut = np.full(len(size), -1, np.int64)
    lut[regs] = tl
    new[hit] = lut[reg[hit]]
    return new, int(hit.sum())


def water_touch(s, reached_dry):
    """Water spans with reached dry floor within NEAR in a neighbouring cell (SPEC-v1 6.4 step 3)."""
    water = np.flatnonzero(s['area'] == B.AREA_WATER)
    touch = np.zeros(len(s['y']), bool)
    if not len(water):
        return touch
    cols = Columns(s)
    fh = floor_h(s)
    n = len(fh)
    for di, dj in DIRS:
        lo, hi = cols.range(s['i'][water] + di, s['j'][water] + dj)
        for off in range(int((hi - lo).max(initial=0))):
            p = lo + off
            q = np.minimum(p, n - 1)
            touch[water] |= (p < hi) & reached_dry[q] & (np.abs(fh[q] - fh[water]) <= NEAR)
    return touch


# ---- driver -----------------------------------------------------------------------------------------------------

def flood_bake(s, params, boxes, cell_area, blocks=(), reach_on=True, starts=(), exits=()):
    """Run flood steps 1-8 on one bake. boxes: Box list (seeds: _ m @ e s; stops: z; portals: _). starts: more seeds, (id, spans).
    exits: zone lines that start the flood too where it came to none of the floor beside them (`shut_out`). Returns a dict of per-span arrays and a summary."""
    n = len(s['y'])
    blocked = blocked_spans(s, blocks)
    ok = passable(s, params, blocked)
    dry = s['area'] == B.AREA_FLOOR
    seeds_info = []
    if reach_on:
        geo = (*centres(s), floor_h(s))         # once for all the boxes; let go before the flood
        stop = np.zeros(n, bool)
        for b in boxes:
            if b.kind == 'z':
                stop[box_spans(s, b, grow=0.0, mask=ok, geo=geo)] = True
        seeds = []
        for b in boxes:
            if b.kind in SEEDS:
                sp = box_spans(s, b, mask=ok, geo=geo)
                seeds.append(sp)
                seeds_info.append({'id': b.id, 'kind': b.kind, 'spans': int(len(sp)),
                                   'h': round(float(np.median(geo[2][sp])), 2) if len(sp) else None,
                                   'box_h': round(b.h, 2)})
        for name, sp in starts:
            seeds.append(sp)
            seeds_info.append({'id': name, 'kind': 'exit', 'spans': int(len(sp)), 'h': round(float(np.median(geo[2][sp])), 2)})
        fallback = None
        if not any(len(sp) for sp in seeds):
            # No door, sub-area, lift, event or capture seed (fields with zone lines only): the player arrives
            # through the zone lines, so their spans seed and spread.
            seeds = [box_spans(s, b, grow=0.0, mask=ok, geo=geo) for b in boxes if b.kind == 'z']
            seeds_info += [{'id': b.id, 'kind': 'z', 'spans': int(len(sp)), 'h': round(float(np.median(
                geo[2][sp])), 2) if len(sp) else None, 'box_h': round(b.h, 2)}
                for b, sp in zip([b for b in boxes if b.kind == 'z'], seeds)]
            stop[:] = False
            fallback = 'zone lines seed'
        graph = graph_edges(s, params, ok, stop, [b for b in boxes if b.kind == '_'])
        reached, seed_of = flood(n, *graph, np.concatenate(seeds) if seeds else [])
        if fallback is None and (more := shut_out(s, exits, ok & dry & ~stop, reached, geo)):
            seeds_info += [{'id': name, 'kind': 'z', 'spans': int(len(sp)), 'h': round(float(np.median(geo[2][sp])), 2)} for name, sp in more]
            reached, seed_of = flood(n, *graph, np.concatenate([*seeds, *(sp for _, sp in more)]))
        del geo, graph
    else:
        fallback = None
        reached, seed_of = ok.copy(), np.full(n, -1, np.int64)
    rdry = reached & dry
    level = column_levels(s, rdry, params['agent_height'])
    min_cells = max(1, int(round(params['min_piece'] / cell_area)))
    level, relabelled = relabel_small(s, rdry, level, min_cells)
    piece, psize = components(s, rdry, level)
    # number pieces by size, largest first
    order = np.argsort(-psize, kind='stable')
    rank = np.empty_like(order)
    rank[order] = np.arange(len(order))
    piece = remap(piece, rank)
    unr, usize = components(s, dry & ~reached & ~blocked)
    big = np.flatnonzero(usize * cell_area >= params['min_unreached'])
    lut = np.full(len(usize), -1, np.int64)
    lut[big[np.argsort(-usize[big], kind='stable')]] = np.arange(len(big))
    unreached = remap(unr, lut)
    wsel = s['area'] == B.AREA_WATER
    wcomp, _ = components(s, wsel)
    touch = water_touch(s, rdry)
    wt = np.zeros(int(wcomp.max(initial=-1)) + 2, bool)
    np.logical_or.at(wt, wcomp[touch], True)
    return {
        'reached': reached, 'seed': seed_of, 'level': level, 'piece': piece, 'unreached': unreached,
        'water': wcomp, 'water_touch': (remap(wcomp, wt.astype(np.int64)) > 0) | (reached & wsel),
        'blocked': blocked,
    }, {'seeds': seeds_info, 'relabelled': relabelled, 'reached': int(reached.sum()), 'spans': n,
        'pieces': int(len(psize)), 'unreached_components': int(len(big)), 'blocked': int(blocked.sum()),
        'fallback': fallback}


BESIDE = 4.0         # yalms round a zone line's box within which the floor beside it lies
SHUT_OUT = 1000.0    # yalm²: a smaller piece of floor at an exit is what lies past it, not ground of the map


def shut_out(s, exits, floor, reached, geo):
    """[(id, spans)] of the zone lines with floor beside them and none of it reached: where people come in on ground that no door, lift or
    event of the map leads to, as on the open desert round the ruin of 125/0. Only the largest piece of floor there counts, and only
    a large one. `floor`: the spans outside every zone line's box."""
    near = [(b.id, box_spans(s, b, grow=BESIDE, mask=floor, geo=geo)) for b in exits]
    near = [(name, at) for name, at in near if len(at) and not reached[at].any()]
    if not near:
        return []
    piece, size = components(s, floor)
    out = []
    for name, at in near:
        k = piece[at][np.argmax(size[piece[at]])]
        if size[k] * s['cs'] ** 2 >= SHUT_OUT:
            out.append((name, at[piece[at] == k]))
    return out


def remap(labels, lut):
    """labels (-1 for none) through a lookup table; -1 stays -1."""
    out = np.full(len(labels), -1, np.int64)
    on = labels >= 0
    if on.any():
        out[on] = np.asarray(lut)[labels[on]]
    return out


def rid_boxes(client, zone):
    return [Box.from_rid(b) for b in client.rid_boxes(zone)]


def extra_seeds(settings):
    """Seeds from zones/<zone>/<id>/settings.json: [{"x":, "n":, "h":, "why":}] in world yalms, h up."""
    return [Box(f's{k}', 's', d['x'], d['n'], d['h'], (1.0, 2.0, 1.0)) for k, d in enumerate(settings.get('seeds', []))]


ENTRANCE = 2.0       # yalms round an exit's marker within which its floor is looked for
TENTH = .1


def entrances(s, params, points, off):
    """[(id, spans)] for each (id, x, n) that has floor: the zone's own exits, which carry no height. A ledge or a second layer at the
    spot is floor too, so only the spans of the largest connected floor there count. `off`: how far, in yalms, a marker may be wrong. Where the
    floor at it is not a TENTH of one that near, the flood starts on that one too: the marker of 40/0 stands on a path behind a barricade."""
    x, n = centres(s)
    ok = passable(s, params)
    far = [(name, np.hypot(x - px, n - pn)) for name, px, pn in points]
    far = [(name, d) for name, d in far if (ok & (d <= ENTRANCE)).any()]
    if not far:
        return []
    piece, size = components(s, ok)
    largest = lambda at: at[piece[at] == piece[at][np.argmax(size[piece[at]])]]
    out = []
    for name, d in far:
        at, about = (largest(np.flatnonzero(ok & (d <= r))) for r in (ENTRANCE, max(off, ENTRANCE)))
        out.append((name, np.append(at, about) if size[piece[at[0]]] < TENTH * size[piece[about[0]]] else at))
    return out


def own_exits(bundle):
    """(marker, x, north) of the zone's exits on this map (zones/<zone>/exits.json)."""
    zone, _, number = bundle.map.partition('/')
    return [(e['marker'], e['x'], e['y']) for e in zonedata.read(zone, zonedata.EXITS, bundle.repo) if e['map'] == int(number)]


def zone_boxes(bundle, client):
    """(the boxes of the zone, those an alternate without a zone line borrows from its original, as Dynamis has none to start from: None on any other map)."""
    own = rid_boxes(client, bundle.frame()['zone'])
    of = None if alternate.of_its_own(bundle) else alternate.original(bundle)
    return own, lent_boxes(bundle, client, of) if of and not any(b.kind == 'z' for b in own) else None


def lent_boxes(bundle, client, of):
    """The boxes of the zone of `of`, the original, where the alternate has those places."""
    dx, dn = alternate.shift(bundle, type(bundle)(of, bundle.repo))
    boxes = rid_boxes(client, int(of.split('/')[0]))
    return [replace(b, x=b.x + dx, n=b.n + dn) for b in boxes] if dx or dn else boxes


def build(bundle, client, settings):
    t0 = time.time()
    frame = bundle.frame()
    params = frame['params']
    area = cell_u2(params, frame['s'])
    own, lent = zone_boxes(bundle, client)
    boxes = own
    main = B.load_spans(bundle.path('nav', 'main.spans.npz'))
    starts = []
    if lent is not None:
        # Its zone lines alone will not do: here they may lie behind rocks, and the flood would reach nothing but the ends behind
        # them (41/0). The zone's own exits are where a player stands.
        if params['reach'] == 'on' and not any(b.kind in SEEDS for b in boxes + lent):
            starts = entrances(main, params, own_exits(bundle), 4 / frame['s'])      # 16 px
        boxes = boxes if starts else boxes + lent
    arrays, summary = flood_bake(main, params, boxes + extra_seeds(settings), area, settings.get('block', []),
                                 params['reach'] == 'on', starts, exits=[b for b in own if b.kind == 'z'])
    out = {f'main_{k}': v for k, v in arrays.items()}
    summaries = {'main': summary}
    for sa in sorted(int(k) for k in frame['client'].get('sub_area_dats', {})):
        s = B.load_spans(bundle.path('nav', f'sa{sa}.spans.npz'))
        mine = [b for b in boxes if b.kind == 'm' and b.param == sa]
        # doors that touch its m boxes, and doors whose box holds its floor (inner doors between rooms, which
        # touch no m box: 245's _6td and _6te in shop 455)
        geo = (*centres(s), floor_h(s))
        doors = [d for d in boxes
                 if d.kind == '_' and (any(d.touches(m) for m in mine) or len(box_spans(s, d, geo=geo)))]
        a, sm = flood_bake(s, params, mine + doors, area)
        if not a['reached'].any():
            # the m boxes straddle the doorway; fall back to every floor span of the bake (interiors are closed rooms)
            a, sm = flood_bake(s, params, [], area, reach_on=False)
            sm['fallback'] = 'all floor'
        out.update({f'sa{sa}_{k}': v for k, v in a.items()})
        summaries[f'sa{sa}'] = sm
    write_npz(bundle.path('nav', 'reach.npz'), **out)
    bundle.write_json(summaries, 'nav', 'reach.json')
    bundle.log('reach', t0, reached=summary['reached'], spans=summary['spans'], pieces=summary['pieces'],
               relabelled=summary['relabelled'], unreached=summary['unreached_components'],
               interiors_reached=sum(1 for k, v in summaries.items() if k != 'main' and v['reached'] > 0))
    return summaries


def load(bundle, only=None):
    """reach.npz; `only`: the kinds of array to read ('reached', 'level', ...), for every bake."""
    with np.load(bundle.path('nav', 'reach.npz')) as z:
        return {k: z[k] for k in z.files if only is None or k.partition('_')[2] in only}
