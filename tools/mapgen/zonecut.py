"""`cut <zone>`: which map of the game each object of a zone belongs to (SPEC.md section 32). Our own code.

The zone is decoded once. Its cache folder, <work root>/cache/<zone>/, gets
- geometry.json: every object with its map, the step that placed it and why, its hash, and the list for an editor;
- passages.json: where maps meet;
- collision.npz, scene.pkl: the whole zone's collision (`map_id` is the cut's) and its textured geometry;
- <id>/cut.json for each map, 0 included: the map's own objects.
Losing any of it only costs the time to make it again (`ensure`).

The rules. An object is one transform record of the collision, or one placement of the textured geometry.
0. Strays. The collision objects numbered 0, or with a number the zone has no map record for, form groups: boxes within
   MARGIN yalms of each other, one after another. A group of at most FEW is stray. A larger one is floor of no map; it
   counts as one of the maps in every step below.
1. Number. A collision object belongs to the map whose number it carries. A stray in a room where everything else belongs
   to one map goes to that map.
   Standing on a map. A collision object that still has no map, stray or not, goes to the map with more than half of the
   walkable floor round its foot (AROUND), if along its whole height too there is less floor of no map than of that map;
   the floor on the objects that pass the first look does not count in the second. It takes its visible twin along (2),
   but keeps its number: it blocks the way, and its top is floor of no map's and counts for nothing below.
   The other strays belong to no map, and they and their floor count for nothing below.
2. Same place. A visible object with the position, turn and size of a collision object goes to the map of that object.
3. Same room. Any other goes to the map of the collision objects in its room, if they all belong to one map.
4. Nearest floor. For the rest, the maps that can have it: those its room names, or, if it has no room or its room names
   none, every map with walkable floor within MARGIN yalms of it from above. Of these the one whose walkable floor is
   nearest, with height, averaged over points all over the object. An object with more than DOWN of its surface facing
   down is a ceiling: only floor below it counts, if one of these maps has any there.
   Far. What is left goes, seen from above, to the map with the nearest walkable floor, if the next floor, that of no map
   included, is at least FARTHER times as far. Not in a zone too high for the bake (walk), whose floor is not all known.
5. What no step placed belongs to no map. It is listed for an editor, with the objects far from the rest of their map and
   those that stand on another map's floor only.
6. The patch, zones/<zone>/geometry_patch.json (geopatch.py), comes last and wins.

Floor of no map is `0`, as in the game, unless the zone has a map record 0: then 0 is that map, and "no map" is NONE. In a
zone whose collision is all one map's, everything is that map's, and the steps are not needed. A stray in a zone with one
map is that map's too, but blocks the way only: it keeps its number, as before the cut, so the finished maps stay as they are.
"""
import argparse
import collections
import dataclasses
import hashlib
import os
import pickle
import struct
import sys
import time

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

from tools.gatherers.dat import zone_model_file

from . import bake as B
from . import collision as C
from . import geopatch as G
from . import mmb as M
from . import osys
from . import reach as R
from . import zonefile
from .bundle import work_root
from .frame import project
from .frame import records as map_records
from .imgio import atomic_write
from .params import DEFAULTS, FORMER, floor_cos

VERSION = 2                  # of the rules and of what is written: raise it when a zone would be cut another way
NONE = -1                    # of no map, in a zone that has a map 0
LOST = -2                    # the floor and the room of a stray that no map gets
MARGIN, FAR = 8.0, 40.0      # yalms
WALK = {**DEFAULTS, **FORMER}      # the cut keeps the former limits: it says whose floor each thing is, and all maps of a zone share it
FEW = 4
AROUND, UNDER, OVER = 3.0, 1.0, 2.0      # yalms: the floor round an object's box, from below its lowest point to above it
SKIN = .5                    # yalms: floor this near an object's surface is the object's own
FARTHER = 2.0
DOWN = .7
SMALL = .05                  # a group of a map's objects FAR from the rest is listed under this share of its triangles
THREADS = 4                  # of the searches for the nearest floor
WIDTH = 1.0                  # yalms: a narrower seam between the floors of two maps is no connection
STEPS = {1: 'number', 11: 'stray, by its room', 2: 'same place', 3: 'same room', 4: 'nearest floor', 5: 'the only map',
         6: 'patch', 7: 'far, nearest floor', 12: 'stands on its floor', 0: 'no step'}
STANDS = 12


# ---- reading ----------------------------------------------------------------------------------------------------------

@dataclasses.dataclass
class Zone:
    """A decoded zone. c...: collision objects, v...: visible ones, w...: cells of walkable floor."""
    ids: list                # the maps the client has records for
    tris: dict               # collision.load_zone's
    cown: np.ndarray         # collision object of each of its triangles
    cobj: list               # dicts: src, tf, number, room, m, hash
    vobj: list               # dicts: src, index, name, room, m, hash
    vtri: np.ndarray         # (T, 3, 3)
    vown: np.ndarray
    own: list = ()           # maps of the patch, which the game does not have
    partial: tuple = ()      # maps that are drawn as part of another

    def __post_init__(self):
        self.none = NONE if 0 in self.ids else 0
        drawn = [m for m in self.ids if m not in self.partial]
        self.only = drawn[0] if len(drawn) == 1 else None      # the zone's one map
        self.floors = self.ids + [self.none] + list(self.own)
        self.N, self.M = len(self.vobj), len(self.cobj)
        self.ctri = np.stack([self.tris[k] for k in 'abc'], 1).astype(np.float32)
        self.num = np.array([o['number'] if o['number'] in self.ids else self.none for o in self.cobj], int)
        for k, objs, own in (('c', self.cobj, 'src room'), ('v', self.vobj, 'src room')):
            for f in own.split():
                setattr(self, k + f, np.array([o[f] for o in objs], np.int64))
            setattr(self, k + 'm', np.array([o['m'] for o in objs], float).reshape(-1, 4, 4))
        self.ctris = np.bincount(self.cown, minlength=self.M)
        self.clo, self.chi = _boxes(self.ctri, self.cown, self.M)
        self.vtris = np.bincount(self.vown, minlength=self.N)
        self.vlo, self.vhi = _boxes(self.vtri, self.vown, self.N)
        c = np.cross(self.vtri[:, 2].astype(float) - self.vtri[:, 0], self.vtri[:, 1].astype(float) - self.vtri[:, 0])
        a = np.linalg.norm(c, axis=1)
        self.down = (np.bincount(self.vown, a * (c[:, 2] < -.5 * a), self.N)
                     / np.maximum(np.bincount(self.vown, a, self.N), 1e-9))
        self.short = False                                    # the bake could not hold the zone's height
        self.wx, self.wnum, self.links = np.zeros((0, 3), np.float32), np.zeros(0, int), np.zeros((0, 2), int)

    def rooms(self, cmap):
        """{(source, room): {map: collision objects}}."""
        r = collections.defaultdict(collections.Counter)
        for s, k, m in zip(self.csrc.tolist(), self.croom.tolist(), cmap.tolist()):
            if k:
                r[s, k][m] += 1
        return r


def _boxes(tri, own, n):
    lo, hi = np.full((n, 3), np.inf), np.full((n, 3), -np.inf)
    for j in range(3):
        np.minimum.at(lo, own, tri[:, j])
        np.maximum.at(hi, own, tri[:, j])
    return lo, hi


def _sha(*parts):
    h = hashlib.sha256()
    for p in parts:
        h.update(p)
    return h.hexdigest()[:16]


def _collision_objects(d, src, pieces, objs, own):
    """One object per transform record; the pieces the game cut it into are its triangles."""
    index, shapes = {}, collections.defaultdict(set)
    for tf, mesh, count in pieces:
        if tf not in index:
            index[tf] = len(objs)
            flags, room = struct.unpack_from('<II', d, tf + 0xA4)
            objs.append({'src': src, 'tf': tf, 'number': C.map_floor_of(flags), 'room': room,
                         'm': np.frombuffer(bytes(d[tf:tf + 64]), '<f4').reshape(4, 4).astype(float)})
        positions, _, indices = struct.unpack_from('<III', d, mesh)
        n, = struct.unpack_from('<H', d, mesh + 0x0C)
        shapes[tf].add(_sha(bytes(d[positions:indices + 8 * n])))
        own.append(np.full(count, index[tf]))
    for tf, i in index.items():
        objs[i]['hash'] = _sha(bytes(d[tf:tf + 64]), *(s.encode() for s in sorted(shapes[tf])))


def read(client, zone, ids, subs, ours=(), partial=()):
    """(Zone, placed, lookup, sub-area DATs with collision), all from the game's files. The order of the triangles and of the
    placed meshes is that of collision.load_zone and texture.gather."""
    t1, t2 = C.key_table1(client.root), M.key_table2(client.root)
    cobj, parts, own, vobj, vt, vo, placed, lookup = [], [], [], [], [], [], [], {}
    for sa in [0] + sorted(set(subs)):
        path = client.path(C.interior_file_id(sa) if sa else zone_model_file(zone))
        if not path:
            continue
        with open(path, 'rb') as fh:
            dat = fh.read()
        try:
            d, pieces = C.zonedef_payload(dat), []
            C.decrypt(d, t1)
            tris = C.decode_triangles(d, sa, pieces)
            if sa and not len(tris['a']):
                continue
            model = M.load_dat(path, t1, t2)
        except (ValueError, struct.error):
            if not sa:
                raise
            continue
        parts.append(tris)
        _collision_objects(d, sa, pieces, cobj, own)
        shape = [_sha(dat[off:off + size]) for typ, _, off, size in C.sections(dat) if typ == M.SECTION_MESH]
        shape = {id(m): s for m, s in zip(model.meshes, shape)}
        templates = M.Templates()
        for m in model.meshes:
            templates.add(m)
        new = M.place(model, templates, sa)[0]
        placed += new
        lookup.update({k: v for k, v in M.texture_lookup(model.textures).items() if k not in lookup})
        drawn = collections.defaultdict(list)
        for p in new:
            drawn[p.placement].append(p.xnh[p.tri])
        for k in sorted(drawn):
            pl, t = model.placements[k], np.concatenate(drawn[k])
            vt.append(t.astype(np.float32))
            vo.append(np.full(len(t), len(vobj)))
            vobj.append({'src': sa, 'index': k, 'name': pl.mesh, 'room': pl.room, 'm': M.trs(pl.pos, pl.rot, pl.scale),
                         'hash': _sha(struct.pack('<9f', *pl.pos, *pl.rot, *pl.scale),
                                      shape[id(templates.resolve(pl.mesh))].encode())})
    cat = lambda x, empty: np.concatenate(x) if x else empty
    z = Zone(sorted(ids), C.concat(parts) if len(parts) > 1 else parts[0], cat(own, np.zeros(0, int)).astype(int), cobj, vobj,
             cat(vt, np.zeros((0, 3, 3), np.float32)), cat(vo, np.zeros(0, int)).astype(int), sorted(ours), tuple(partial))
    return z, placed, lookup


def walk(z, folder, params=WALK, warn=print):
    """Fill in the zone's walkable floor: one Recast bake of the zone's file and one per sub-area, each cell tagged with
    the number of the floor under it, and the links between neighbouring cells. `z.short`: a height warning came."""
    z.short = False

    def high(text):
        z.short = True
        warn(text)

    floor = (z.tris['normal'][:, 2] >= floor_cos(params)) & ~z.tris['wall']
    label = {m: k + 1 for k, m in enumerate(z.floors)}
    code = np.where(floor, np.array([label[m] for m in z.num.tolist()], int)[z.cown], 0).astype(np.uint8)
    x, num, links, n0 = [], [], [], 0
    for sa in sorted(set(z.csrc.tolist())):
        s = z.tris['source'] == sa
        if not code[s].any():
            continue
        tri, c = np.stack([z.tris[k][s] for k in 'abc'], 1), code[s]
        f = tri[c > 0]
        lo, hi = f[:, :, :2].min((0, 1)) - 4, f[:, :, :2].max((0, 1)) + 4
        near = B.in_box(tri, (lo[0], hi[0]), (lo[1], hi[1]))
        h0, h1 = B.height_bounds(tri[near], params, high)
        sp = B.run_bake(tri[near], c[near], (lo[0], h0, lo[1]), (hi[0], h1, hi[1]), params, folder, f'cut.{sa}')
        ok = sp['area'] > 0
        row = np.where(ok, np.cumsum(ok) - 1 + n0, -1)
        src, dst = np.repeat(row, 4), sp['nbr'].ravel()
        dst = np.where(dst >= 0, row[dst], -1)
        e = (src >= 0) & (dst > src)
        links.append(np.stack([src[e], dst[e]], 1))
        x.append(np.stack([*R.centres(sp), R.floor_h(sp)], 1)[ok])
        num.append(np.array(z.floors)[sp['area'][ok].astype(int) - 1])
        n0 += int(ok.sum())
    if x:
        z.wx, z.wnum, z.links = np.concatenate(x).astype(np.float32), np.concatenate(num), np.concatenate(links)


# ---- the rules --------------------------------------------------------------------------------------------------------

def groups(z):
    """For each collision object of no map: how many of them its group has."""
    i, size = np.flatnonzero(z.num == z.none), np.zeros(z.M, int)
    if len(i):
        a, b = z.clo[i], z.chi[i]
        near = [np.flatnonzero(_gap(a[k], b[k], a, b) <= MARGIN) for k in range(len(i))]
        at = np.repeat(np.arange(len(i)), [len(n) for n in near])
        g = connected_components(csr_matrix((np.ones(len(at), np.int8), (at, np.concatenate(near))), shape=(len(i),) * 2),
                                 directed=False)[1]
        size[i] = np.bincount(g)[g]
    return size


def _gap(lo, hi, a, b):
    """Yalms between a box and each of the boxes (a, b)."""
    return np.linalg.norm(np.maximum(0, np.maximum(a - hi, lo - b)), axis=1)


def samples(tri, step=1.0):
    """Points on triangles, about one per `step` yalm: (points, triangle)."""
    e = np.stack([np.linalg.norm(tri[:, a] - tri[:, b], axis=1) for a, b in ((0, 1), (1, 2), (2, 0))], 1).max(1)
    k = np.clip(np.ceil(e / step).astype(int), 1, 40)
    p, t = [np.zeros((0, 3))], [np.zeros(0, int)]
    for v in np.unique(k):
        i, j = np.meshgrid(np.arange(v + 1), np.arange(v + 1), indexing='ij')
        ok = i + j <= v
        w = np.stack([i[ok], j[ok], v - i[ok] - j[ok]], 1) / v
        s = np.flatnonzero(k == v)
        p.append(np.einsum('ij,tjk->tik', w, tri[s]).reshape(-1, 3))
        t.append(np.repeat(s, len(w)))
    return np.concatenate(p), np.concatenate(t)


def points(z, sel, step=1.5):
    """(object, point) about every `step` yalms on the visible objects in `sel`."""
    if len(sel) == 1:                                      # its triangles lie together
        t = slice(*np.searchsorted(z.vown, [sel[0], sel[0] + 1]))
    else:
        t = np.isin(z.vown, sel)
    p, i = samples(z.vtri[t].astype(float), step)
    o = z.vown[t][i]
    q = np.round(p / step).astype(np.int64) + 8192
    u = np.unique((((o.astype(np.int64) << 14 | q[:, 0]) << 14 | q[:, 1]) << 14) | q[:, 2])
    return u >> 42, (np.stack([u >> 28, u >> 14, u], 1) % 16384 - 8192) * step


def _thin(w, step, dims):
    q = np.round((w - w.min(0)) / step).astype(np.int64)
    key = (q[:, 0] << 40) | (q[:, 1] << 20) | (q[:, 2] if dims == 3 else 0)
    return w[np.unique(key, return_index=True)[1]][:, :dims]


def distances(z, sel):
    """From above: yalms from the nearest point of each object in `sel` to the walkable floor of each map. With height:
    yalms from its points to that floor, on average."""
    row = np.full(z.N, -1)
    row[sel] = np.arange(len(sel))
    o, p = points(z, sel)
    r = row[o]
    n = np.maximum(np.bincount(r, minlength=len(sel)), 1)
    d2, d3 = np.full((2, len(sel), len(z.floors)), np.inf)
    for j, k in enumerate(z.floors):
        w = z.wx[z.wnum == k]
        if not len(w) or not len(o):
            continue
        np.minimum.at(d2[:, j], r, cKDTree(_thin(w, .5, 2)).query(p[:, :2], distance_upper_bound=25., workers=THREADS)[0])
        d = np.minimum(cKDTree(_thin(w, 1., 3)).query(p, distance_upper_bound=60., workers=THREADS)[0], 60)
        d3[:, j] = np.bincount(r, weights=d, minlength=len(sel)) / n
    return d2, d3


def below(z, i, east):
    """For a ceiling: yalms from its points to the floor of each map under it, on average (inf: none under it). `east`:
    the floor's cells from west to east, as (their x, their order)."""
    p = points(z, [i])[1]
    p = p[np.linspace(0, len(p) - 1, min(len(p), 60)).astype(int)]
    d = np.full(len(z.floors), np.inf)
    near = east[1][slice(*np.searchsorted(east[0], [z.vlo[i, 0] - 3, z.vhi[i, 0] + 3]))]
    x = z.wx[near]
    near = near[(x[:, 1] > z.vlo[i, 1] - 3) & (x[:, 1] < z.vhi[i, 1] + 3) & (x[:, 2] < z.vlo[i, 2] - .5)]
    for j, k in enumerate(z.floors):
        w = z.wx[near[z.wnum[near] == k]]
        if len(w) and len(p):
            d[j] = cKDTree(w).query(p)[0].mean()
    return d


@dataclasses.dataclass
class Cut:
    cmap: np.ndarray
    cstep: np.ndarray
    vmap: np.ndarray
    vstep: np.ndarray
    why: dict                # visible object -> what decided, where the step alone does not say it
    group: np.ndarray        # groups()

    def whole(self):
        """The map everything belongs to, or None."""
        return int(self.cmap[0]) if len(self.cmap) and (self.vstep == 5).all() and len(set(self.cmap.tolist())) == 1 else None


def by_number(z):
    """Steps 0 and 1: the map and step of each collision object, and the size of its group."""
    cmap, step, size = z.num.copy(), np.ones(z.M, int), groups(z)
    raw = z.rooms(z.num)
    for i in np.flatnonzero((size > 0) & (size <= FEW)):
        real = [m for m in raw.get((int(z.csrc[i]), int(z.croom[i])), ()) if m != z.none]
        if len(real) == 1:
            cmap[i], step[i] = real[0], 11
    return cmap, step, size


class Cells:
    """The walkable cells by tile, to find those in a box."""
    TILE = 8.0

    def __init__(self, x):
        self.x = x
        t = self._tile(x)
        self.lo = t.min(0) if len(t) else np.zeros(2, np.int64)
        t -= self.lo
        self.shape = t.max(0) + 1 if len(t) else np.zeros(2, np.int64)
        key = t[:, 0] * self.shape[1] + t[:, 1]
        self.order = np.argsort(key, kind='stable').astype(np.int32)
        self.start = np.searchsorted(key[self.order], np.arange(self.shape.prod() + 1))

    def _tile(self, x):
        return np.floor(np.asarray(x)[..., :2] / self.TILE).astype(np.int64)

    def box(self, lo, hi):
        """The cells from lo to hi, both (x, n, h), edges included."""
        a, b = np.maximum(self._tile(lo) - self.lo, 0), np.minimum(self._tile(hi) - self.lo, self.shape - 1)
        if (a > b).any():
            return np.zeros(0, np.int32)
        w = self.shape[1]
        q = np.concatenate([self.order[self.start[i * w + a[1]]:self.start[i * w + b[1] + 1]] for i in range(a[0], b[0] + 1)])
        return q[((self.x[q] >= lo) & (self.x[q] <= hi)).all(1)]


def near_surface(p, tri, reach):
    """Which of the points lie within `reach` of one of the triangles."""
    hit, east = np.zeros(len(p), bool), np.argsort(p[:, 0], kind='stable')
    p, tri = p.astype(float), tri.astype(float)
    lows, highs = tri.min(1) - reach, tri.max(1) + reach
    for t, lo, hi, a, b in zip(tri, lows, highs, *(np.searchsorted(p[east, 0], x[:, 0], side)
                                                   for x, side in ((lows, 'left'), (highs, 'right')))):
        i = east[a:b]
        i = i[~hit[i]]
        i = i[((p[i] >= lo) & (p[i] <= hi)).all(1)]
        if not len(i):
            continue
        q, n = p[i], np.cross(t[1] - t[0], t[2] - t[0])
        edge, d2, inside = np.roll(t, -1, 0) - t, np.full(len(i), np.inf), np.full(len(i), n.any())
        for a, e in zip(t, edge):
            f = np.clip((q - a) @ e / max(e @ e, 1e-12), 0, 1)
            d2 = np.minimum(d2, ((q - a - f[:, None] * e) ** 2).sum(1))
            inside &= (np.cross(e, q - a) @ n) >= 0
        d2[inside] = ((q[inside] - t[0]) @ n) ** 2 / max(n @ n, 1e-12)
        hit[i] = d2 <= reach ** 2
    return hit


def own_floor(z, cells, objs):
    """{collision object: the cells of no map's floor on its surface}. Its box holds other floor too, under a tree say."""
    order = np.argsort(z.cown, kind='stable')
    of, out = z.cown[order], {}
    for i in objs:
        q = cells.box(z.clo[i] - SKIN, z.chi[i] + SKIN)
        q = q[z.wnum[q] == z.none]
        out[i] = q[near_surface(z.wx[q], z.ctri[order[slice(*np.searchsorted(of, [i, i + 1]))]], SKIN)] if len(q) else q
    return out


def standing(z, cells, cmap):
    """The collision objects of no map that stand on a map's floor: {object: map}."""
    def floor(i, top, but=None):
        q = cells.box(z.clo[i] - [AROUND, AROUND, UNDER], [*(z.chi[i, :2] + AROUND), top + OVER])
        return z.wnum[q if but is None else q[~but[q]]]

    foot = {}
    for i in np.flatnonzero((cmap == z.none) & np.isfinite(z.clo).all(1)).tolist():
        w = floor(i, z.clo[i, 2])
        if len(w):
            m, n = np.unique(w, return_counts=True)
            if m[n.argmax()] != z.none and 2 * n.max() > len(w):
                foot[i] = int(m[n.argmax()])
    if not foot:
        return foot
    theirs = np.zeros(len(z.wx), bool)
    for q in own_floor(z, cells, foot).values():
        theirs[q] = True
    out = {}
    for i, m in foot.items():
        w = floor(i, z.chi[i, 2], theirs)
        if (w == m).sum() > (w == z.none).sum():
            out[i] = m
    return out


def far(z, sel):
    """The visible objects in `sel` much nearer to one map than to any other floor, seen from above: {object: (map, yalms,
    yalms to the next)}."""
    ms = [m for m in z.floors if (z.wnum == m).any()]
    if not ms or not len(sel):
        return {}
    o, p = points(z, sel, 2.)                               # sorted by object, x, n and h: one of each column will do
    if not len(o):
        return {}
    new = np.r_[True, (np.diff(o) != 0) | (np.diff(p[:, :2], axis=0) != 0).any(1)]
    r, p = np.searchsorted(sel, o[new]), p[new, :2]
    d = np.full((len(ms) + 1, len(sel)), np.inf)
    for j, m in enumerate(ms):
        np.minimum.at(d[j], r, cKDTree(_thin(z.wx[z.wnum == m], 1., 2)).query(p, workers=THREADS)[0])
    first, a = d.argmin(0), np.sort(d, 0)
    return {int(i): (ms[j], x, y) for i, j, x, y in zip(sel, first, a[0], a[1])
            if np.isfinite(x) and ms[j] != z.none and y >= FARTHER * x and y > x}


def lose_strays(z, cmap, size, step, cells=None):
    """The floor on top of a stray goes with it: to its map, or out of the count. That on an object that stands on a map's
    floor (STANDS) goes out of the count."""
    stands = np.flatnonzero(step == STANDS).tolist()
    strays = np.flatnonzero((size > 0) & (size <= FEW) & (step != STANDS) & np.isfinite(z.clo).all(1))
    if not len(stands) and not len(strays):
        return
    cells = cells or Cells(z.wx)
    for q in own_floor(z, cells, stands).values():
        z.wnum[q] = LOST
    for i in strays:
        q = cells.box(z.clo[i] - .5, z.chi[i] + .5)
        z.wnum[q[z.wnum[q] == z.none]] = LOST if cmap[i] == z.none else cmap[i]


def cut(z, bake):
    """The rules. `bake()` fills in the zone's walkable floor (walk), only when a step needs it."""
    cmap, cstep, size = by_number(z)
    if len(set(cmap.tolist())) == 1 and cmap[0] in z.ids:
        return Cut(cmap, cstep, np.full(z.N, cmap[0]), np.full(z.N, 5), {}, size)
    bake()
    cells = Cells(z.wx) if (z.num == z.none).any() else None
    if cells:
        for i, m in standing(z, cells, cmap).items():
            cmap[i], cstep[i] = m, STANDS
    lose_strays(z, cmap, size, cstep, cells)
    rooms = z.rooms(np.where((size > 0) & (size <= FEW) & (cmap == z.none), LOST, cmap))
    vmap, vstep, limit, why = np.full(z.N, z.none), np.zeros(z.N, int), {}, {}
    near = cKDTree(z.cm[:, 3, :3]).query_ball_point(z.vm[:, 3, :3], .018) if z.N else []
    for i, js in enumerate(near):
        same = {int(cmap[j]) for j in js if z.csrc[j] == z.vsrc[i] and np.abs(z.cm[j, 3, :3] - z.vm[i, 3, :3]).max() < .01
                and np.abs(z.cm[j, :3, :3] - z.vm[i, :3, :3]).max() < .002}
        if len(same) == 1:
            vmap[i], vstep[i] = same.pop(), 2
            continue
        ms = [m for m in rooms.get((int(z.vsrc[i]), int(z.vroom[i])), ()) if m != LOST]
        if len(ms) == 1:
            vmap[i], vstep[i] = ms[0], 3
        elif ms:
            limit[i] = ms
    left = np.flatnonzero(vstep == 0)
    d2, d3 = distances(z, left)
    order = np.argsort(z.wx[:, 0], kind='stable')
    east = z.wx[order, 0], order
    for n, i in enumerate(left.tolist()):
        ok = np.isin(z.floors, limit[i]) & np.isfinite(d3[n]) if i in limit else d2[n] <= MARGIN
        d, how = np.where(ok, d3[n], np.inf), 'floor'
        if z.down[i] > DOWN and ok.sum() > 1:
            b = np.where(ok, below(z, i, east), np.inf)
            if np.isfinite(b).any():
                d, how = b, 'ceiling, floor below'
        if np.isfinite(d).any():
            vmap[i], vstep[i] = z.floors[int(d.argmin())], 4
            by = [j for j in np.argsort(d) if np.isfinite(d[j])]
            why[i] = f'{how} at ' + ', '.join(f'{d[j]:.1f} of {called(z, z.floors[j])}' for j in by[:4]) \
                + (' (the maps of its room)' if i in limit else '')
        else:
            why[i] = f'no walkable floor within {MARGIN:g} yalms'
            if z.only is not None:                         # the zone's far scenery: there is no other map to have it
                vmap[i], vstep[i], why[i] = z.only, 5, why[i] + '; the zone has one map'
    if not z.short:
        for i, (m, a, b) in far(z, np.flatnonzero(vstep == 0)).items():
            vmap[i], vstep[i], why[i] = m, 7, f'{a:.0f} yalms from {called(z, m)}' + (f', {b:.0f} from the next' if np.isfinite(b) else '')
    return Cut(cmap, cstep, vmap, vstep, why, size)


def numbers(z, c):
    """The map whose floor each collision object is: its map, but for one that only stands there."""
    return np.where(c.cstep == STANDS, z.none, c.cmap)


def patched(z, c, patch, bake):
    """Step 6: the boxes of the patch's maps, then its moves. Returns the moves that found no object or no map."""
    before, stood, left = numbers(z, c), c.cstep == STANDS, []
    parts = ((z.cobj, z.clo, z.chi, c.cmap, c.cstep), (z.vobj, z.vlo, z.vhi, c.vmap, c.vstep))
    for m in sorted(patch['maps'], key=lambda m: m['id']):
        for b in m['boxes']:
            lo, hi = np.array([b['x'], b['n'], b['h']], float).T
            for _, a, z_, to, step in parts:
                inside = ((a + z_ >= 2 * lo) & (a + z_ <= 2 * hi)).all(1) & np.isfinite(a).all(1)
                to[inside], step[inside] = m['id'], 6
    for m in patch['moves']:
        found = False
        for objs, _, _, to, step in parts:
            for i in (i for i, o in enumerate(objs) if o['hash'] == m['hash']):
                found = True
                if m['to'] in z.floors:
                    to[i], step[i] = m['to'], 6
        if not found:
            left.append({**m, 'left': 'the game has no such object any more'})
        elif m['to'] not in z.floors:
            left.append({**m, 'left': f'the zone has no map {m["to"]}'})
    if ((numbers(z, c) != before) | (stood != (c.cstep == STANDS))).any():     # the floor changed hands: bake it again for what comes after
        z.num = numbers(z, c)
        bake()
        lose_strays(z, c.cmap, c.group, c.cstep)
    return left


def called(z, m):
    return 'no map' if m == z.none else f'map {m}'


def doubtful(z, c):
    """Step 5's list for an editor: [(why, visible object)]."""
    out = [('no step placed it', int(i)) for i in np.flatnonzero(c.vstep == 0)]
    if c.whole() is not None:
        return out
    o, p = points(z, np.arange(z.N))
    at = np.zeros((z.N, len(z.floors)), int)               # its points at the floor of each map
    high, up = 2.25, 1.75                                  # within 1 yalm of it, from 0.5 below to 4 above
    for j, k in enumerate(z.floors):
        w = z.wx[z.wnum == k]
        if len(w):
            d = cKDTree(w * [1, 1, 1 / high]).query((p - [0, 0, up]) * [1, 1, 1 / high], distance_upper_bound=1., workers=THREADS)[0]
            np.add.at(at[:, j], o, d <= 1)
    own = at[np.arange(z.N), [z.floors.index(m) for m in c.vmap.tolist()]]
    for i in np.flatnonzero((own == 0) & (at.max(1) >= 5) & (c.vstep > 0) & (c.vstep < 5)):
        out.append((f'stands only on the floor of {called(z, z.floors[int(at[i].argmax())])}', int(i)))
    for m in z.ids:
        i = np.flatnonzero((c.vmap == m) & (c.vstep < 6))
        todo, found = set(range(len(i))), []
        while todo:                                        # groups of its objects, each within FAR of the next
            g, front = [], [todo.pop()]
            while front:
                k = front.pop()
                g.append(k)
                t = np.array(sorted(todo), int)
                n = t[_gap(z.vlo[i[k]], z.vhi[i[k]], z.vlo[i[t]], z.vhi[i[t]]) <= FAR].tolist()
                todo -= set(n)
                front += n
            found.append(g)
        total = z.vtris[i].sum()
        out += [(f'over {FAR:g} yalms from the rest of its map', int(i[k]))
                for g in found if z.vtris[i[g]].sum() < SMALL * total for k in sorted(g)]
    return out


# ---- where maps meet ---------------------------------------------------------------------------------------------------

def passages_of(z, records, boxes):
    """Where the walkable floor of two maps meets: [{maps, kind, at (world x, n, h), px (per map), width}]. Links between
    neighbouring cells of the bake, the lifts (`@` boxes) that touch several maps, and the doors of sub-areas (`m` boxes)."""
    out = []
    real = set(z.floors)

    def add(maps, kind, at, width, **more):
        px = {}
        for m in maps:
            if m in records:
                r = records[m]
                f = {'record': {'off_x': r.off_x, 'off_y': r.off_y}, 's': r.scale / 5}
                px[str(m)] = [round(4 * float(v)) for v in project(f, at[0], at[1])]
        out.append({'maps': [None if m == NONE else int(m) for m in maps], 'kind': kind, 'at': [round(float(v), 1) for v in at],
                    'px': px, 'width': round(float(width), 1), **more})

    a, b = z.wnum[z.links[:, 0]], z.wnum[z.links[:, 1]]
    seam = (a != b) & np.isin(a, list(real)) & np.isin(b, list(real))
    links, pairs = z.links[seam], np.sort(np.stack([a[seam], b[seam]], 1), 1)
    if len(pairs):
        tree = cKDTree(z.wx)
        joined = csr_matrix((np.ones(len(z.links), np.int8), z.links.T), shape=(len(z.wx),) * 2)
    for pair in np.unique(pairs, axis=0) if len(pairs) else []:
        mid = z.wx[links[(pairs == pair).all(1)]].mean(1).astype(float)
        near = cKDTree(mid).query_pairs(1.5, output_type='ndarray')
        g = connected_components(csr_matrix((np.ones(len(near), np.int8), near.T), shape=(len(mid),) * 2), directed=False)[1]
        for k in range(g.max() + 1):
            p = mid[g == k]
            width = np.linalg.norm(np.ptp(p[:, :2], axis=0)) + .25
            if width < WIDTH:
                continue
            at = p[np.linalg.norm(p - p.mean(0), axis=1).argmin()]
            door = next((x for x in boxes if x.kind == '_' and x.contains(at[0], at[1], 1.) and abs(at[2] - x.h)
                         <= x.size[1] / 2 + 2), None)
            here = np.array(tree.query_ball_point(at, 3.5))       # the floor round it that hangs together with it
            g2 = connected_components(joined[here][:, here], directed=False)[1]
            here = z.wx[here[g2 == g2[np.linalg.norm(z.wx[here] - at, axis=1).argmin()]], 2]
            add(pair.tolist(), 'door' if door else 'stairs' if np.ptp(here) > 1.5 else 'floor', at, width,
                **({'box': door.id} if door else {}))
    for x in boxes:
        if x.kind == '@':
            near = np.flatnonzero((np.abs(z.wx[:, 0] - x.x) < 20) & (np.abs(z.wx[:, 1] - x.n) < 20) & np.isin(z.wnum, list(real)))
            near = near[x.contains(z.wx[near, 0], z.wx[near, 1], 1.) & (np.abs(z.wx[near, 2] - x.h) <= x.size[1] / 2 + 2)]
            maps = sorted(set(z.wnum[near].tolist()))
            if len(maps) > 1:
                add(maps, 'lift', (x.x, x.n, x.h), max(x.size[0], x.size[2]), box=x.id)
        elif x.kind == 'm' and x.param > 0 and len(z.wx):
            inside = z.num[z.csrc == x.param]
            d, i = cKDTree(z.wx).query((x.x, x.n, x.floor))
            if len(inside) and d < 5:
                m = collections.Counter(inside.tolist()).most_common(1)[0][0]
                if m != z.wnum[i] and z.wnum[i] in real:
                    add(sorted((int(z.wnum[i]), int(m))), 'door', (x.x, x.n, x.floor), max(x.size[0], x.size[2]), box=x.id)
    return sorted(out, key=lambda c: (str(c['maps']), c['at']))


# ---- the files --------------------------------------------------------------------------------------------------------

def folder(zone, repo='.'):
    return os.path.join(work_root(repo), 'cache', str(zone))


def _read_json(path):
    import json
    try:
        with open(path, encoding='utf-8') as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


def _lines(head, name, rows):
    """A JSON object with one line per field and per row of its last one, a list."""
    import json
    d = lambda x: json.dumps(x, ensure_ascii=False)
    return '{' + ''.join(f'{d(k)}: {d(v)},\n ' for k, v in head.items()) + f'{d(name)}: [' + ','.join(
        '\n  ' + d(r) for r in rows) + ']}\n'


def parts(zone, repo='.'):
    """{map: the maps an editor marked as part of it} (`part_of` in zone.json): its drawing shows them too."""
    out = collections.defaultdict(list)
    for m in (zonefile.load(zone, repo) or {'maps': []})['maps']:
        if m.get('part_of'):
            out[zonefile.resolve(m['part_of'], repo)[1]].append(m['id'])
    return {k: sorted(v) for k, v in sorted(out.items())}


def _key(client, zone, records, subs, patch, shown):
    """What the zone's cut was made from, cheap to look at: the version, the maps, and the game's files by size and date."""
    files = {}
    for fid in [zone_model_file(zone)] + [C.interior_file_id(s) for s in subs]:
        p = client.path(fid)
        if p and os.path.exists(p):
            st = os.stat(p)
            files[os.path.relpath(p, client.root).replace(os.sep, '/')] = [st.st_size, st.st_mtime_ns]
    return {'version': VERSION, 'files': files, 'patch': patch_hash(patch), 'parts': [[k, v] for k, v in shown.items()],
            'records': [[r.map_id, r.scale, r.off_x, r.off_y] for r in sorted(records.values(), key=lambda r: r.map_id)]}


def patch_hash(patch):
    """A short hash of what a patch does; None for one that does nothing. Who and why do not count."""
    what = [sorted((m['hash'], m['to']) for m in patch['moves']),
            sorted((m['id'], m['scale'], m['off_x'], m['off_y'], repr([sorted(b.items()) for b in m['boxes']])) for m in patch['maps'])]
    return _sha(repr(what).encode()) if any(what) else None


PASSAGES = 'passages.json'


def passages(at):
    """Where the maps of a cut zone meet, as {format, zone, passages: [...]}; None when it is not cut. A cut of before
    2026-12-22 has the same list in connections.json."""
    doc = _read_json(os.path.join(at, PASSAGES))
    old = None if doc else _read_json(os.path.join(at, 'connections.json'))
    return doc or old and {'format': 'remapster-passages/1', 'zone': old['zone'], 'passages': old['connections']}


def passages_text(doc):
    return _lines({k: v for k, v in doc.items() if k != 'passages'}, 'passages', doc['passages'])


def _fresh(at, key):
    doc = _read_json(os.path.join(at, 'geometry.json'))
    if doc and doc.get('key') == key and all(os.path.exists(os.path.join(at, n)) for n in (
            'collision.npz', 'scene.pkl', *(f'{m}/cut.json' for m in doc['maps']))) and passages(at) is not None:
        return doc
    return None


def ensure(zone, client=None, repo='.', force=False):
    """The zone's geometry.json as a dict, made when it is missing or the game, the maps or the rules changed. One process
    makes it; the others wait for it. Each file is replaced whole, geometry.json last."""
    from .run import _flock
    if client is None:
        from tools.gatherers.dat import Client
        client = Client()
    at = folder(zone, repo)
    records = {r.map_id: r for r in map_records(client, zone, repo)}
    patch = G.load(zone, repo)
    if not records and not patch['maps']:
        raise SystemExit(f'zone {zone}: the game has no map records of it, and zone.json no map with a frame of our own, so there is nothing to cut')
    subs = sorted({b.param for b in client.rid_boxes(zone) if b.id[:1] == 'm' and b.param > 0})
    shown = parts(zone, repo)
    key = _key(client, zone, records, subs, patch, shown)
    doc = None if force else _fresh(at, key)
    if doc:
        return doc
    os.makedirs(at, exist_ok=True)
    with _flock(os.path.join(at, 'cut.lock')):
        return (None if force else _fresh(at, key)) or _make(zone, client, records, subs, patch, shown, key, at)


def _make(zone, client, records, subs, patch, shown, key, at):
    t0, warnings = time.time(), []
    own = G.records(patch)
    z, placed, lookup = read(client, zone, sorted(records), subs, own, [m for ms in shown.values() for m in ms])
    if not client.map_records().get(zone):                 # the maps are ours: a number that none of them has is no other map's
        z.num[z.num == z.none] = 0
    bake = lambda: walk(z, at, warn=warnings.append)
    c = cut(z, bake)
    left = patched(z, c, patch, bake)
    records = {**records, **own}
    whole, listed = c.whole(), doubtful(z, c)
    ids = [f'{o["src"]}:{o["index"]}' for o in z.vobj]
    name = lambda m: None if m == NONE else int(m)
    centre = lambda lo, hi: [round(float(v), 1) for v in (lo + hi) / 2] if np.isfinite(lo).all() else None
    rows = [{'hash': o['hash'], 'kind': 'collision', 'map': name(m), 'step': STEPS[s], 'source': o['src'], 'number': o['number'],
             'room': o['room'], 'at': centre(lo, hi), 'triangles': int(n),
             **({'group': int(g)} if g else {})}
            for o, m, s, n, g, lo, hi in zip(z.cobj, c.cmap, c.cstep.tolist(), z.ctris, c.group, z.clo, z.chi)]
    rows += [{'hash': o['hash'], 'kind': 'visible', 'map': name(m), 'step': STEPS[s], 'id': ids[i], 'mesh': o['name'],
              'room': o['room'], 'at': centre(lo, hi), 'triangles': int(n), **({'why': c.why[i]} if i in c.why else {})}
             for i, (o, m, s, n, lo, hi) in enumerate(zip(z.vobj, c.vmap, c.vstep.tolist(), z.vtris, z.vlo, z.vhi))]
    everything = sorted(o['hash'] for o in z.cobj)
    maps, num = {}, numbers(z, c)                          # what only stands on a map's floor is not in its collision
    for m in sorted(set(records) | ({0} if z.none == 0 else set())):
        has = {m, *shown.get(m, [])}                       # its own objects, and those of the maps that are part of it
        mine = {'visible': [i for i, k in zip(ids, c.vmap) if k in has],
                'sub_areas': sorted({int(s) for s, k in zip(z.csrc, num) if k in has and s})}
        own = [sorted(o['hash'] for o, k in zip(objs, of) if k in has) for objs, of in ((z.cobj, num), (z.vobj, c.vmap))]
        mine = {'input': _sha(repr([own, everything]).encode()), 'whole': whole == m or len(has) > 1 and {
            *c.cmap.tolist(), *c.vmap.tolist()} <= has, 'collision': len(own[0]), **mine}
        os.makedirs(os.path.join(at, str(m)), exist_ok=True)
        atomic_write(os.path.join(at, str(m), 'cut.json'), _lines({'map': f'{zone}/{m}', 'version': VERSION, 'patch': key['patch'], **{
            k: v for k, v in mine.items() if k != 'visible'}}, 'visible', mine['visible']))
        maps[str(m)] = {**{k: mine[k] for k in ('input', 'whole', 'collision')}, 'visible': len(mine['visible']),
                        'triangles': int(z.vtris[c.vmap == m].sum())}
    z.tris['map_id'] = c.cmap[z.cown].astype(np.int8)
    away = c.cmap[z.cown] == NONE                          # of no map: the game's own number stays on it, which is no map's
    if z.only is not None:                                 # nor is a stray's top floor in a zone with one map: it never was
        away |= c.cstep[z.cown] == 11
    away |= c.cstep[z.cown] == STANDS
    if away.any():
        z.tris['map_id'][away] = np.array([o['number'] for o in z.cobj])[z.cown][away]
    _replace(os.path.join(at, 'collision.npz'), lambda tmp: C.save(tmp, z.tris))
    _replace(os.path.join(at, 'scene.pkl'), lambda tmp: _dump(tmp, (placed, lookup)))
    boxes = [R.Box.from_rid(b) for b in client.rid_boxes(zone)]
    met = passages_of(z, records, boxes) if whole is None else []
    atomic_write(os.path.join(at, PASSAGES), passages_text({'format': 'remapster-passages/1', 'zone': zone, 'passages': met}))
    person = [{'why': why, 'id': ids[i], 'mesh': z.vobj[i]['name'], 'map': name(c.vmap[i]), 'step': STEPS[int(c.vstep[i])],
               'at': centre(z.vlo[i], z.vhi[i]), 'hash': z.vobj[i]['hash']} for why, i in listed]
    head = {'format': 'remapster-geometry/1', 'zone': zone, 'key': key, 'seconds': round(time.time() - t0, 1),
            'warnings': warnings, 'maps': maps, 'moves_left': left, 'for_a_person': person}
    atomic_write(os.path.join(at, 'geometry.json'), _lines(head, 'objects', rows))
    return {**head, 'objects': rows}


def _dump(path, what):
    with open(path, 'wb') as fh:
        pickle.dump(what, fh, protocol=pickle.HIGHEST_PROTOCOL)


def _replace(path, write):
    root, ext = os.path.splitext(path)
    tmp = f'{root}.{os.getpid()}.tmp{ext}'
    try:
        write(tmp)
        osys.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)


# ---- for the stages ----------------------------------------------------------------------------------------------------

def part(bundle, client=None, of=None):
    """The cut.json of the bundle's map, or of map `of` of its zone."""
    zone, mid = bundle.map.split('/')
    ensure(int(zone), client, bundle.repo)
    mid = mid if of is None else str(of)
    mine = _read_json(os.path.join(folder(zone, bundle.repo), mid, 'cut.json'))
    if mine is None:
        raise SystemExit(f'zone {zone} has no map {mid}')
    return mine


def collision(bundle, client=None):
    """The whole zone's collision, `map_id` as the cut has it."""
    zone = bundle.map.split('/')[0]
    ensure(int(zone), client, bundle.repo)
    return C.load(os.path.join(folder(zone, bundle.repo), 'collision.npz'))


def scene(bundle, client=None, of=None):
    """(placed, lookup): the textured geometry of the bundle's map, of map `of`, or of the whole zone (`zone`). A map whose
    frame.json is from before the cut keeps the whole zone's until its data stages run again."""
    zone = bundle.map.split('/')[0]
    if of is None and not bundle.frame().get('cut'):
        of = 'zone'
    mine = None if of == 'zone' else part(bundle, client, of)
    if mine is None:
        ensure(int(zone), client, bundle.repo)
    with open(os.path.join(folder(zone, bundle.repo), 'scene.pkl'), 'rb') as fh:
        placed, lookup = pickle.load(fh)
    if mine is not None and not mine['whole']:
        keep = set(mine['visible'])
        placed = [p for p in placed if f'{p.source}:{p.placement}' in keep]
    return placed, lookup


# ---- the command --------------------------------------------------------------------------------------------------------

def report(doc):
    """What `cut` prints: the maps, and what an editor should look at."""
    out = [f'zone {doc["zone"]}: cut in {doc["seconds"]:g} s']
    steps = collections.defaultdict(collections.Counter)
    for o in doc['objects']:
        steps[o['map']][o['step']] += 1
    for m, x in doc['maps'].items():
        text = ', '.join(f'{k} {v}' for k, v in steps[int(m)].most_common())
        out.append(f'  {doc["zone"]}/{m}: {x["collision"]} collision and {x["visible"]} visible objects ({text or "nothing"})')
    if steps[None]:
        out.append(f'  of no map: {sum(steps[None].values())} objects')
    out += [f'  warning: {w}' for w in doc['warnings']]
    out += [f'  not applied, {G.FILE}: {m["hash"]} to {m["to"]} ({m.get("mesh") or "collision"} at {m.get("at")}): {m["left"]}'
            for m in doc['moves_left']]
    if doc['for_a_person']:
        out.append(f'for an editor to look at ({len(doc["for_a_person"])}):')
        out += [f'  {x["hash"]} {x["id"]} {x["mesh"]} at {x["at"]}, '
                f'{"in no map" if x["map"] is None else "in " + str(x["map"])} ({x["step"]}): {x["why"]}' for x in doc['for_a_person']]
    return '\n'.join(out)


def main(argv=None):
    p = argparse.ArgumentParser(prog='python -m tools.mapgen cut', description='Give each object of a zone to one of its maps, '
                                'and find where the maps meet. The steps of a map do it themselves when it is missing.',
                                epilog='cut <zone> move|unmove|map|unmap ... changes the zone\'s geometry_patch.json and '
                                'cuts it again: `cut <zone> move -h`')
    p.add_argument('zone', type=int)
    p.add_argument('--force', action='store_true', help='again, even if it is up to date')
    p.add_argument('--client', help='FFXI install folder (default as mapgen)')
    argv = list(sys.argv[2:] if argv is None else argv)
    at = next((k for k, x in enumerate(argv) if x in G.COMMANDS), len(argv))     # `cut 9 move ...`: the rest is geopatch's
    a = p.parse_args(argv[:at])
    from tools.gatherers.dat import Client
    if argv[at:]:
        return G.main(a.zone, argv[at:], Client(a.client))
    doc = ensure(a.zone, Client(a.client), force=a.force)
    print(report(doc))
    print(folder(a.zone))
    return 0
