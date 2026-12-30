"""The ground players really reach, beside walkable.geojson (SPEC 54). Our own code.

walkable.geojson has all floor that could be walked on, also behind a row of bamboo that nobody gets through. This sorts it with the
simulated walker (walker.py), which goes over the zone as a player does: from where people arrive, through every door, down every drop.

People arrive at the zone lines, at the lifts and at the seeds of settings.json. A zone line that leads out stops them; a passage past it
is part of the way out. Where nothing leads to a teleporter, a home point or an exit set by hand, it is a place where people arrive too. A
climb, a warp inside the zone and a pair of doors far apart join what lies at their ends.

A wall stops people only from the side it looks to, as in the game: from behind they pass it. That, and a drop, counts only over an edge of
some length: else the walker gets into closed wood through a crack, and runs all through it.

What the data cannot tell is `doubtful`, with the reason: a large ground past an exit, ground behind a door that nobody comes to, or past a
block that the server carries people over. A map nobody is known to arrive on is doubtful as a whole. It only informs."""
import copy
import dataclasses
import json
import math
import struct
import time

import numpy as np
from scipy import ndimage

from . import alternate
from . import bake as B
from . import notfloor as NF
from . import reach as R
from . import walkable as W

FILE = 'reachable.geojson'
FOOT, DROP, DOUBT, OUT = 1, 2, 3, 4
PAST, DOOR, NOWHERE, BLOCK = 1, 2, 3, 4   # why ground is doubtful
WHY = {PAST: 'past an exit', DOOR: 'door', NOWHERE: 'no start known', BLOCK: 'past a block'}
FALL = 1.0                                        # yalm: a lower place half a yalm on is a drop
LEDGE = 2.0                                       # yalms: along less of an edge people neither drop nor pass a wall from behind: it is a crack
NEAR = 5.0                                        # yalm round a marker within which its floor is looked for
CLIMB = 12.0                                      # yalm round the marker of a climb within which its two ends are
SOME = 40                                         # places, 10 yalm²: a smaller ground is the top of a crate
EDGE = 1.5                                        # yalm: floor this near a place where people stand belongs to it: they come no nearer to a wall
THIN = 2.0                                        # yalm: a strip out of reach in which no point lies this far from its edge is the foot of a wall
DOORSTEP = 6.0                                    # yalms round a door within which the ground before it is looked for, when none lies at it
APART = 40.0                                      # yalms between the two doors of a pair, at the least
PASSAGE = 12000.0                                 # yalm²: past an exit, a passage or a hollow of up to this size is part of the way out, and an arena is no larger
KERB = .5                                         # yalms: people step up as much (SPEC 55), the walker's own feet .45
PIECE = 60.0                                      # yalm²: a smaller piece out of reach is a rock or a crate, and not told apart
WARPS = ('homepoint', 'survival_guide', 'unity_arrival', 'voidwatch_arrival', 'verdical_conflux', 'waypoint', 'protowaypoint', 'eschan_portal',
         'undulating_confluence', 'telepoint', 'teleporter', 'translocator', 'maw', 'geomagnetic_fount', 'outpost', 'swirling_vortex')   # people arrive at these
STOPS = ('kei_stop', 'col_la_en_re')              # objects of 261 and 267 at the mouth of an arena: nobody walks past them, but people get in
PLACES = {263: [(-420, -81.2, (0, 1)), (-438.8, -100, (1, 0))],     # the same where no object's name or turn tells it: x, north, the way through:
          265: [(-420, 420, (0, 1)), (-420, 460, (0, 1))]}          # two boxes of 263 without a name, and the rockfalls of 265
BESIDE = 8.0                                      # yalms from the middle of such an object to the ground on its two sides
ENTRIES = ('zone', 'map', 'land')                 # and at these, when nothing else leads there: exits, ways from other maps, the foot of a drop


class Flood:
    """What people reach over a walker.Ground, place by place: `kind` and, of the doubtful, `why`. The ground stays as it is: `g` has
    links of its own."""

    def __init__(self, ground):
        from scipy.spatial import cKDTree
        from .walker import DIRS, SPACING
        ground = copy.copy(ground)
        ground.to = ground.to.copy()
        self.tree = cKDTree(np.stack([ground.x, ground.n], 1))
        falls = ground.h[:, None] - ground.h[np.maximum(ground.to, 0)] > FALL
        p, k = np.nonzero(ground.backs() & ~falls)
        self.behind = p, ground.to[p, k]              # the ways past a wall from behind: from where, to where
        ground.to[p, k] = -1
        # A kerb stops the walker's ball, but no player: up it where the wall ends KERB over the feet and the ground on is no higher.
        p, k = np.nonzero(ground.hit >= 0)
        f, top = ground.hit[p, k], ground.faces.tri[:, :, 2].max(1)
        least = np.full(len(top), np.inf)
        np.minimum.at(least, f, ground.h[p])
        low = top - least <= KERB
        p, k = p[low[f]], k[low[f]]
        if len(p):
            far = SPACING * np.where(k % 2, 2 ** .5, 1)
            end, _ = ground.walk(ground.x[p], ground.n[p], ground.h[p], DIRS[k, 0], DIRS[k, 1], far, without=low)
            q = self.tree.query(end[:, :2], k=8, distance_upper_bound=.75)[1]
            h = np.append(ground.h, np.inf)
            fit = np.abs(h[q] - end[:, 2:]) <= .3
            q = q[np.arange(len(p)), fit.argmax(1)]
            up = h[q] - ground.h[p]
            ok = fit.any(1) & (up > 0) & (up <= KERB)
            ground.to[p[ok], k[ok]] = q[ok]
        self.g, self.part = ground, ground.parts()
        self.size = np.bincount(self.part)
        self.kind, self.why = np.zeros(len(ground.x), np.int8), np.zeros(len(ground.x), np.int8)
        self.shut = np.zeros(len(ground.x), bool)     # in a zone line that leads out
        self.wood = np.zeros(len(ground.x), bool)     # got to only by a guess that may lie inside something: no way out through its walls
        self.ways = []                                # places that a door, a lift or a climb joins

    def near(self, x, n, r):
        return np.array(self.tree.query_ball_point((x, n), r), np.int64)

    def inside(self, box, grow, up=2.0):
        """The places in a box grown by `grow`, at most `up` over or under its floor (None: at any height), on ground of some size."""
        at = self.near(box.x, box.n, math.hypot(box.size[0], box.size[2]) / 2 + grow * 1.5)
        at = at[box.contains(self.g.x[at], self.g.n[at], grow)] if len(at) else at
        at = at if up is None else at[np.abs(self.g.h[at] - box.floor) <= up]
        return at[self.size[self.part[at]] >= SOME]

    def doorway(self, b):
        """The places at a door and, along the way through it, up to DOORSTEP from it: it may have thick jambs, or steps before it."""
        w, up, d = b.size
        if min(w, d) > max(w, d) / 2:                 # no door, but a thing that stands about, or a lid
            return self.inside(b, 1.5)
        way = (w / 2, up, d + 2 * DOORSTEP) if d < w else (w + 2 * DOORSTEP, up, d / 2)      # not at the jambs: a river gate reaches into the bank
        return np.union1d(self.inside(b, 1.5), self.inside(dataclasses.replace(b, size=way), 0, 3))

    def largest(self, at):
        """Those of the places on the ground that most of them are on."""
        return at[self.part[at] == np.bincount(self.part[at]).argmax()] if len(at) else at

    def visited(self, at, seen):
        """Those of the places on the ground where the most of the map's markers and doors are (`seen`, by ground), else as `largest`."""
        return self.largest(at[seen[self.part[at]] == seen[self.part[at]].max()]) if len(at) else at

    def join(self, at):
        """One place of each ground among `at`, joined from now on."""
        first = np.unique(self.part[at], return_index=True)[1]
        if len(first) > 1:
            self.ways.append(at[first])

    def worse(self, at, kind):
        """Those of the places that are not yet as sure as `kind`."""
        return at[(self.kind[at] == 0) | (self.kind[at] > kind)]

    def ledge(self, frm, to):
        """Those of the places `to` one gets to over an edge of LEDGE or longer; `frm`: from where, one for one."""
        from scipy.sparse import coo_matrix
        from scipy.sparse.csgraph import connected_components
        from scipy.spatial import cKDTree
        if not len(frm):
            return frm
        top, back = np.unique(frm, return_inverse=True)
        xnh = np.stack([self.g.x[top], self.g.n[top], self.g.h[top]], 1)
        a, b = cKDTree(xnh).query_pairs(1.0, output_type='ndarray').T
        n, edge = connected_components(coo_matrix((np.ones(len(a)), (a, b)), (len(top),) * 2), directed=False)
        lo, hi = np.full((n, 2), np.inf), np.full((n, 2), -np.inf)
        np.minimum.at(lo, edge, xnh[:, :2])
        np.maximum.at(hi, edge, xnh[:, :2])
        return np.unique(to[(np.hypot(*(hi - lo).T) >= LEDGE)[edge][back]])

    def go(self, at, kind, why=0, guess=False):
        """From the places `at`, as `kind`: on foot, past the walls from behind, then down the drops; doubtful ground gives only doubtful
        ground. `guess`: the places may lie inside something, so that nobody passes a wall from behind there."""
        at = self.worse(at, kind)
        self.kind[at], self.why[at], self.wood[at] = kind, why, guess
        g, edge = self.g, []
        while True:
            while len(at):
                to = g.to[at]
                on = to >= 0
                fall = on & (g.h[at][:, None] - g.h[np.maximum(to, 0)] > FALL)
                if kind == FOOT:
                    edge.append(np.stack([np.repeat(at, to.shape[1]).reshape(to.shape)[fall], to[fall]]))
                at = np.unique(to[on & ~fall] if kind == FOOT else to[on])
                at = self.worse(at, kind)
                self.kind[at], self.why[at], self.wood[at] = kind, why, guess
                at = at[~self.shut[at]]
            for way in self.ways:                     # through the doors, as sure as the best side of them
                got = self.kind[way]
                if ((got == kind) & (self.why[way] == why)).any():
                    at = np.append(at, self.worse(way, kind))
            if not len(at):
                frm, to = self.behind
                on = (self.kind[frm] == kind) & (self.why[frm] == why) & ~self.shut[frm] & ~self.wood[frm]
                on &= (self.kind[to] == 0) | (self.kind[to] > kind)
                at = self.ledge(frm[on], to[on])
            if not len(at) and kind == FOOT:
                frm, to = np.concatenate(edge or [np.zeros((2, 0), int)], 1)
                new = self.kind[to] == 0
                at, kind = self.ledge(frm[new], to[new]), DROP
                at = self.worse(at, kind)
                if not len(at):
                    return
            elif not len(at):
                return
            self.kind[at], self.why[at], self.wood[at] = kind, why, guess


def twins(doors):
    """The pairs of doors far apart with an equal box and ids that follow each other: a gate to a cave elsewhere in the zone, and the
    Engraved Tablets, which carry people over the water."""
    doors = sorted(doors, key=lambda b: b.id)
    return [(a, b) for a, b in zip(doors, doors[1:]) if a.id[:-1] == b.id[:-1] and int(b.id[-1], 36) - int(a.id[-1], 36) == 1
            and np.allclose(a.size, b.size, atol=.01) and math.hypot(a.x - b.x, a.n - b.n) > APART]


def flood(fl, boxes, markers, off, blocks=()):
    """Fills `fl` from where people arrive; the names of those places. boxes: (Box, role) of the zone, the role of a zone line (features.
    zone_line_props) or, for one inside the zone, the Box it leads to; markers: (name, x, north) of the map; off: how far, in yalms, the place of a
    marker may be wrong; blocks: (x, north, the way through it) of each of STOPS."""
    names, starts = [], []

    def take(name, at):
        if len(at):
            names.append(name)
            starts.append(at)
        return at
    for b, role in boxes:
        if isinstance(role, R.Box):
            fl.join(np.concatenate([fl.largest(fl.inside(x, 1.5)) for x in (b, role)]))
        elif b.kind in ('_', 'm'):
            fl.join(fl.inside(b, 1.5) if b.kind == 'm' else fl.doorway(b))
        elif b.kind == '@':                           # it stops at every floor beside its shaft
            at = fl.inside(b, 1.5, None)
            fl.join(at)
            take(b.id, at)
        elif b.kind == 's':
            take(b.id, fl.inside(b, 2))
        elif role == 'arrival':
            at = fl.inside(b, .5)
            take(b.id, fl.largest(at if len(at) else fl.inside(b, .5, b.size[1])))
        elif role in ('departure', 'residential'):
            fl.shut[fl.inside(b, .25, 3)] = True
    for name, x, n in markers:
        if name == 'climbing':
            at = fl.near(x, n, CLIMB)
            fl.join(at[fl.size[fl.part[at]] >= SOME])
    for at in starts:                                 # one that arrives in a zone line gets out of it
        fl.shut[at] = False
    if starts:
        fl.go(np.unique(np.concatenate(starts)), FOOT)
    for b, role in boxes:                             # an exit nothing leads to: people come in there as well
        if role in ('departure', 'residential'):
            at = fl.inside(b, 4)
            if len(at) and not (fl.kind[at] > 0).any():
                at = fl.largest(at)
                fl.shut[at] = False
                fl.go(take(b.id, at), FOOT)
    beside, seen = [], np.zeros(len(fl.size), int)    # a marker may stand at a wall, with closed wood behind it as near as the path
    for name, x, n in markers:
        at = fl.near(x, n, NEAR)
        beside.append(at[fl.size[fl.part[at]] >= SOME])
    for at in beside + [fl.inside(b, 1.5) for b, _ in boxes if b.kind in ('_', 'm', 'z')]:
        seen[np.unique(fl.part[at])] += 1
    past = {int(p) for x, n, (dx, dn) in blocks for k in (-BESIDE, BESIDE) for p in fl.part[fl.largest(fl.near(x + k * dx, n + k * dn, 2))][:1]}
    for (name, x, n), at in zip(markers, beside):
        about = fl.near(x, n, max(off, NEAR))
        there = fl.kind[about]
        if name.startswith(WARPS + ENTRIES) and len(at) and not ((there == FOOT) if name.startswith(WARPS) else (there > 0)).any():
            at = fl.visited(about, seen)              # nearly all these places are estimates: none alone puts people into an arena
            if fl.size[fl.part[at[0]]] / 4 > PASSAGE or fl.part[at[0]] not in past:
                fl.go(take(name, at), FOOT)
    for a, b in twins([b for b, _ in boxes if b.kind == '_']):       # through one, and out at the other
        for x, y in ((a, b), (b, a)):
            got, at = fl.kind[fl.inside(x, 1.5)], fl.inside(y, 1.5)
            if (got == FOOT).any() and len(at) and not (fl.kind[at] > 0).any():
                fl.go(at, FOOT)
    for b, _ in boxes:                                # a door round a corner from its steps
        if b.kind == '_':
            at, got = fl.inside(b, 1.5), fl.kind[fl.inside(b, DOORSTEP, 3)]
            if len(at) and not (fl.kind[at] > 0).any() and (got > 0).any():
                alone = seen[np.unique(fl.part[at])].max() < 2         # nothing else is on that ground: it may be the inside of the thing
                fl.go(at, FOOT if (got == FOOT).any() else DROP, guess=alone)
    seen = np.zeros(len(fl.kind), bool)
    out = [fl.inside(b, .25, 3) for b, role in boxes if role in ('departure', 'residential')]
    fl.shut[:] = False
    for at in out:                                    # the passage goes on past the line that takes people away
        to = np.unique(fl.g.to[at[fl.kind[at] > 0]])
        to = to[to >= 0]
        to = to[fl.kind[to] == 0]
        fl.go(to, DOUBT, PAST)
        new = (fl.kind == DOUBT) & (fl.why == PAST) & ~seen
        if new.sum() / 4 <= PASSAGE:
            fl.kind[new], fl.why[new] = FOOT, 0
        seen |= new
    for x, n, (dx, dn) in blocks:
        for k in (-BESIDE, BESIDE):
            at = fl.largest(fl.near(x + k * dx, n + k * dn, 2))
            fl.go(at[fl.kind[at] == 0], DOUBT, BLOCK, guess=True)
    for b, _ in boxes:
        if b.kind in ('_', 'm'):
            fl.go(fl.inside(b, 1.5), DOUBT, DOOR, guess=True)
    fl.kind[fl.kind == 0] = OUT
    return names


def arrivals(bundle, client):
    """(the boxes with their roles, the markers) for `flood`."""
    from . import features
    from .params import load_settings
    frame, links = bundle.frame(), features.rid_links(client)
    own, lent = R.zone_boxes(bundle, client)
    raw = {b.id: b for b in client.rid_boxes(frame['zone'])}
    boxes, leads = [], set()                          # leads: the zones that zone lines lead to
    for b in own:
        role = features.zone_line_props(raw[b.id], None, links) if b.kind == 'z' else {}
        to = raw.get(role.get('dest_box')) if role.get('role') == 'internal' else None
        leads.add(role.get('dest_zone'))
        boxes.append((b, R.Box.from_rid(to) if to else role.get('role')))
    boxes += [(b, 'arrival') for b in lent or () if b.kind == 'z'] + [(b, None) for b in R.extra_seeds(load_settings(bundle.map))]
    k, rec = frame['s'], frame['record']
    marks = [(f['properties']['marker'], (f['geometry'].x + rec['off_x']) / k, -(f['geometry'].y + rec['off_y']) / k)
             for f in bundle.read_features('geometry', 'features.geojson') if f['properties']['kind'] == 'marker'
             and not (f['properties']['marker'].startswith('zone') and ('replaces' in f['properties'] or f['properties'].get('zone') in leads))]
    return boxes, marks                               # the marker of a zone line is where its name stands: past it, in the wood


def stops_of(client, zone):
    """[(x, north, the way through it)] of the zone's PLACES and its objects named in STOPS. mmb.parse_placements leaves out what is never
    drawn."""
    from . import collision as C, mmb as M, zonecut
    out, path = list(PLACES.get(zone, ())), client.path(zonecut.zone_model_file(zone))
    if not path:
        return out
    with open(path, 'rb') as fh:
        d = C.zonedef_payload(fh.read())
    count = struct.unpack_from('<I', d, 4)[0] & 0xFFFFFF
    C.decrypt(d, C.key_table1(client.root))
    M.unmask_names(d, count)
    for b in range(0x20, 0x20 + count * M.object_stride(d, count), M.object_stride(d, count)):
        if b + 0x34 <= len(d) and M._cstr(d[b:b + 16]).strip() in STOPS:
            x, _, n, _, turn = struct.unpack_from('<5f', d, b + 0x10)
            out.append((x, n, (math.sin(turn), math.cos(turn))))
    return out


_kept = {}                                        # the last map's flood: `stops` needs it, and the stage after it as well


def flooded(bundle, client, ground=None):
    """(the Flood of the map from where people arrive, the zone's boxes with their roles, the names of the places they arrive at). With the
    `ground` of the stage before, it is kept for the next call, which then makes none."""
    from . import stops
    got = _kept.pop(bundle.map, None) if ground is None else None
    _kept.clear()
    if got is None:
        fl = Flood(stops.take_ground(bundle, client) if ground is None else ground)
        frame, (boxes, markers) = bundle.frame(), arrivals(bundle, client)
        got = fl, boxes, flood(fl, boxes, markers, 4 / frame['s'], stops_of(client, frame['zone']))       # 16 px
        if ground is not None:
            _kept[bundle.map] = got
    return got


# ---- the file --------------------------------------------------------------------------------------------------------------

def of_spans(s, on, fl):
    """The class + 8 * why of the bake's spans in the mask `on`, by the place where people stand in or beside their cell, 0 without one."""
    from .walker import SPACING
    g, code, fh = fl.g, (fl.kind + 8 * fl.why).astype(np.int8), R.floor_h(s)
    k = np.flatnonzero(on)
    wide = int(g.i.max()) + 2
    key = g.j.astype(np.int64) * wide + g.i                       # in order: the places of one spot follow each other
    x, n = R.centres(s)
    i = np.floor((x[k] - g.corner[0]) / SPACING + .5).astype(np.int64)
    j = np.floor((n[k] - g.corner[1]) / SPACING + .5).astype(np.int64)
    out, best = np.zeros(len(fh), np.int8), np.full(len(k), 1.0)
    want = np.where((i >= 0) & (i < wide), j * wide + i, -1)
    lo, hi = np.searchsorted(key, want, 'left'), np.searchsorted(key, want, 'right')
    for off in range(int((hi - lo).max(initial=0))):
        q = np.minimum(lo + off, len(key) - 1)
        d = np.abs(g.h[q] - fh[k])
        m = (lo + off < hi) & (d < best)
        out[k[m]], best[m] = code[q[m]], d[m]
    return out


def without_small(grid, cs):
    """The grid of classes with what is out of reach along a wall, and each patch of DOUBT or OUT of under PIECE, given to the ground round it."""
    kind = grid % 8
    out = np.pad(kind == OUT, 1)
    deep = ndimage.distance_transform_edt(out) * cs > THIN
    drop = (out & (ndimage.distance_transform_edt(~deep) * cs > THIN))[1:-1, 1:-1] if deep.any() else kind == OUT
    for c in (DOUBT, OUT):
        lab, n = ndimage.label((kind == c) & ~drop)
        if n:
            size = np.bincount(lab.ravel()) * cs ** 2
            size[0] = PIECE
            drop |= size[lab] < PIECE
    keep = (grid > 0) & ~drop
    if not drop.any() or not keep.any():
        return grid
    r, c = ndimage.distance_transform_edt(~keep, return_distances=False, return_indices=True)
    return np.where(drop, grid[r, c], grid)


def shapes(bundle, s, code, on, level):
    """[(kind, properties, polygon)] of walkable.geojson's floor, cut up by class. `code`: class + 8 * why of each span; `on`: the spans
    that are floor of it, `level` theirs."""
    import shapely
    from .barriers import covered
    from .bundle import polygons
    frame = bundle.frame()
    cf, params = W.CellFrame(s, frame), frame['params']
    walk = {}
    for f in bundle.read_features('geometry', 'walkable.geojson'):
        if f['properties']['kind'] == 'walkable':
            walk.setdefault(f['properties']['level'], []).append(f['geometry'])
    if not walk or not on.any():
        return []
    i0, j0 = int(s['i'][on].min()), int(s['j'][on].min())
    shape = int(s['j'][on].max()) - j0 + 1, int(s['i'][on].max()) - i0 + 1
    out = []
    for lev, polys in sorted(walk.items()):
        grid = np.zeros(shape, np.int8)
        for some in (level != lev, level == lev):                   # its own spans last, over those of the other levels
            k = np.flatnonzero(on & some & (code > 0))
            grid[s['j'][k] - j0, s['i'][k] - i0] = code[k]
        far, (r, c) = ndimage.distance_transform_edt(grid == 0, return_indices=True)
        grid = np.where(far * cf.cs <= EDGE, grid[r, c], OUT).astype(np.int8)
        grid = without_small(np.where(covered(polys, cf, (i0, j0), shape), grid, 0), cf.cs)
        codes, many = np.unique(grid[grid > 0], return_counts=True)
        if not len(codes):
            continue
        main = int(codes[np.argmax(many)])
        cells = {int(c): cf.mask_polygon(*(np.nonzero(grid == c)[::-1] + np.array([[i0], [j0]]))).simplify(cf.mu)
                 for c in codes if c != main}
        rest = shapely.union_all(list(cells.values())) if cells else None
        for poly in polys:
            for c, g in ((main, poly if rest is None else poly.difference(rest)), *((c, poly.intersection(g)) for c, g in cells.items())):
                for part in polygons(g):
                    if part.area >= params['min_area']:
                        out.append((c, lev, part))
    return out


def build(bundle, client):
    """reachable.geojson: the parts of walkable.geojson's floor that people reach (`reachable`, `by` foot or drop) and those nobody can be
    sure of (`doubtful`, `why`). What is in walkable.geojson and not here is out of reach. `start` in its head: known or unknown."""
    from .bundle import feature, stable_id
    t0, frame = time.time(), bundle.frame()
    s, rc = B.load_spans(bundle.path('nav', 'main.spans.npz')), R.load(bundle, ('reached', 'level'))
    on, off = rc['main_reached'] & R.passable(s, frame['params']), NF.by_bake(bundle)[0].get('main')
    if off is not None:
        on &= ~off
    fl, boxes, names = flooded(bundle, client)
    code = of_spans(s, on, fl)
    known = bool(np.isin(code % 8, (FOOT, DROP)).any())
    if not known:                                    # nobody is known to come to this map
        code = np.where(on, DOUBT + 8 * NOWHERE, 0).astype(np.int8)
    feats, seen = [], set()
    for c, lev, g in shapes(bundle, s, code, on, rc['main_level']):
        if c % 8 == OUT:
            continue
        name = 'doubtful' if c % 8 == DOUBT else 'reachable'
        more = {'why': WHY[c // 8]} if name == 'doubtful' else {'by': 'drop' if c % 8 == DROP else 'foot'}
        feats.append(feature(W.unique_id(seen, stable_id(name, lev, g)), name, g, level=lev, **more))
    feats += rooms(bundle, fl, boxes, seen)
    bundle.write_features(feats, 'geometry', FILE)
    path = bundle.path('geometry', FILE)
    with open(path, encoding='utf-8') as fh:
        text = fh.read()
    from .imgio import atomic_write
    atomic_write(path, text.replace('{', '{"start": "' + ('known' if known else 'unknown') + '", ', 1))
    share = np.bincount(code[on] % 8, minlength=5) / max(on.sum(), 1)
    bundle.log('reachable', t0, starts=len(names), **{k: f'{share[c]:.3f}' for k, c in (('foot', FOOT), ('drop', DROP), ('doubtful', DOUBT), ('out', OUT))})
    return feats


def rooms(bundle, fl, boxes, seen):
    """The rooms' floors, which the walker does not know, each as sure as the ground at its doors."""
    from .bundle import feature
    out = []
    for f in bundle.read_features('geometry', 'walkable.geojson'):
        p = f['properties']
        if p['kind'] != 'interior':
            continue
        at = [fl.kind[fl.inside(b, 1.5)] for b, _ in boxes if b.kind == 'm' and b.param == p.get('sub_area')]
        at = np.concatenate(at) if at else np.zeros(0, np.int8)
        sure = not len(at) or (at <= DROP).any()
        name, more = ('reachable', {'by': 'foot'}) if sure else ('doubtful', {'why': WHY[DOOR]})
        out.append(feature(W.unique_id(seen, f'{name}.{f["id"]}'), name, f['geometry'], level=p.get('level', 0), sub_area=p.get('sub_area'), **more))
    return out


# ---- the brief -------------------------------------------------------------------------------------------------------------

LARGE, MOST = 150.0, 20                           # yalm²: a part the brief names; rows of its table


def left_out(bundle):
    """[(what, level, polygon)] of walkable.geojson's floor that is not in reachable.geojson as reached, the largest first."""
    import shapely
    from .bundle import polygons
    got = {}
    for f in bundle.read_features('geometry', FILE):
        got.setdefault((f['properties']['kind'], f['properties']['level']), []).append(shapely.make_valid(f['geometry']))      # rounded: it may touch itself
    out = [('doubtful: ' + f['properties']['why'], f['properties']['level'], g) for f in bundle.read_features('geometry', FILE)
           if f['properties']['kind'] == 'doubtful' for g in polygons(f['geometry'])]
    for f in bundle.read_features('geometry', 'walkable.geojson'):
        p = f['properties']
        if p['kind'] == 'walkable':
            rest = shapely.make_valid(f['geometry']).difference(shapely.union_all(got.get(('reachable', p['level']), []) + got.get(('doubtful', p['level']), [])))
            out += [('out of reach', p['level'], g) for g in polygons(rest)]
    return sorted(out, key=lambda r: -r[2].area)


def lines(bundle):
    """The section of the brief: the large parts of the floor that nobody gets to, or perhaps."""
    head = ['', '## Floor out of reach', '', 'Four files are about where people walk:',
            '- `walkable.geojson`: all floor, also where nobody gets to.',
            '- `reachable.geojson`: the part of that floor people get to.',
            '- `barriers.geojson`: the rock and walls that the floor data runs across.',
            '- `stops.geojson`: the walls nobody sees and the drops, as lines.', '']
    if not bundle.exists('geometry', FILE):
        return head + ['Not known: setup made no `reachable.geojson` for this map.']
    if bundle.read_json('geometry', FILE)['start'] != 'known':
        return head + ['Not known: the data has no exit or other place where people arrive on this map, so `reachable.geojson` calls all its floor doubtful.']
    from .layout import PX
    from .ways import cell
    k = bundle.frame()['s'] ** 2                                 # map units² of a yalm²
    parts = [(w, lev, g) for w, lev, g in left_out(bundle) if g.area / k >= LARGE]
    text = '`reachable.geojson` has the part of `walkable.geojson` that people get to from the exits, by a simulated walker, with every door open. '
    if not parts:
        return head + [text + 'It leaves out no large part of the floor here.']
    rows = []
    for what, lev, g in parts[:MOST]:
        at, (x0, y0, x1, y1) = g.representative_point(), (v * PX for v in g.bounds)
        rows.append(f'| {cell((at.x * PX, at.y * PX))} | ({at.x * PX:.0f}, {at.y * PX:.0f}) | {x0:.0f},{y0:.0f} to {x1:.0f},{y1:.0f} | {what} | {lev} | {g.area / k:.0f} |')
    return head + [text + 'It leaves out these large parts, or doubts them: ground behind a wall or on top of a rock. This is a hint to look at. The data can miss a way '
                   '(a teleporter, a cutscene), so where the game map or a picture shows one, draw it.' + (' `past a block`: people are carried in there past something '
                   'unseen that nobody walks through. Draw that ground, and close the way at the block.' if any(WHY[BLOCK] in w for w, _, _ in parts) else '') + (f' The {MOST} largest of {len(parts)}:' if len(parts) > MOST else ''), '',
                   '| cell | a point in it (px) | box (px) | floor | level | yalm² |', '|---|---|---|---|---|---|', *rows]
