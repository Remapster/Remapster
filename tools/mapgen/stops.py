"""The `stops` stage: where something unseen stops people, and where they can drop (SPEC 53). Writes stops.geojson, for
the drawing roles to read. Nothing checks a drawing against it.

An unseen wall is a wall of the collision with nothing drawn along it. Its line is in the file when it is what closes the
way: a walker who starts in front of it goes on where it stands, once it is taken away. Where something people can see stops
them there too, the line would say nothing. A drop is where a walker comes down FALL or more and cannot get back up there.

It walks over the zone's fixed ground outside the rooms. What it cannot know: doors and gates, which the server opens, things
that move, and where a cutscene takes people.

The points of a line run so that people who come from its RIGHT are stopped, on the map as one looks at it. For a drop the
right is the low side."""
import math
import time

import numba as nb
import numpy as np
import shapely
from shapely.geometry import LineString, MultiLineString

from . import alternate, collision, reach, zonecut
from . import walker as W
from .bundle import feature, stable_id
from .frame import project
from .params import load_settings
from .walkable import unique_id

NEAR = 0.4              # something drawn this near a wall, and along it, is the wall people see
REACH = 3.0             # how far behind an unseen wall the ground is looked for, and how far a walker tries to go on
STEP_DOWN, FALL = 1.0, 1.5      # yalms: of each place along a drop, and of the drop
ROUND = 100             # yalms: people who can walk round a thing within this are not kept from anywhere by it
SHORT_WALL, POST = 6.0, 12.0    # yalms across: a wider unseen wall is worth a line, also where it stands in the open or is a post
PIECE = 1.5             # the length in which a wall is looked at
GAP, DROP_GAP = 3.0, 5.0      # pieces of one wall, or of one drop, this far apart are one line
MIN_GROUND = 400        # places, 100 square yalms: ground a map shows
FAR = 3000              # yalms from the middle of the world: no zone is so wide
NOOK = 100              # places, 25 square yalms: less than this is no place to go to
LARGE = 4000            # places, 1,000 square yalms: a ground this large may be one people get to in a way the data does not have
SAMPLES = np.array([(1/3, 1/3, 1/3), (.7, .15, .15), (.15, .7, .15), (.15, .15, .7), (.45, .45, .1), (.45, .1, .45), (.1, .45, .45)])
SIDES = ('E', 'SE', 'S', 'SW', 'W', 'NW', 'N', 'NE')


# ---- what is unseen --------------------------------------------------------------------------------------------------------

@nb.njit(cache=True, parallel=True)
def _along(tri, normal, start, item, origin, shape, points, normals, least):
    """Per point: whether a face lies within NEAR of it whose normal has at least the cosine `least` to the point's, either
    way."""
    out = np.zeros(len(points), np.bool_)
    for k in nb.prange(len(points)):
        x, n, h = points[k]
        for j in range(max(int((n - NEAR - origin[1]) // W.CELL), 0), min(int((n + NEAR - origin[1]) // W.CELL), shape[1] - 1) + 1):
            for i in range(max(int((x - NEAR - origin[0]) // W.CELL), 0), min(int((x + NEAR - origin[0]) // W.CELL), shape[0] - 1) + 1):
                for q in range(start[j * shape[0] + i], start[j * shape[0] + i + 1]):
                    t = item[q]
                    if not out[k] and abs((normal[t] * normals[k]).sum()) >= least:
                        a, b, c = W.nearest(tri, t, x, n, h)
                        out[k] = (a - x) ** 2 + (b - n) ** 2 + (c - h) ** 2 < NEAR ** 2
    return out


@nb.njit(cache=True)
def _nearests(tri, faces, points):
    out = np.empty((len(faces), 3))
    for k in range(len(faces)):
        out[k] = W.nearest(tri, faces[k], points[k, 0], points[k, 1], points[k, 2])
    return out


def drawn_faces(tri):
    """The drawn triangles (T, 3, 3) as walker.Faces. A zone without any gets one far off."""
    tri = tri if len(tri) else np.array([[(-9e3, -9e3, 0), (-9e3, -9e3, 1), (-9e3, -9e3 + 1, 0)]])
    across = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    return W.Faces(tri, across / (np.linalg.norm(across, axis=1)[:, None] + 1e-12))


def unseen(ground, drawn):
    """A mask of the walls that stop somebody and have nothing drawn along at least half of them."""
    walls = np.unique(ground.hit[ground.hit >= 0])
    points = np.einsum('kb,tbx->tkx', SAMPLES, ground.faces.tri[walls]).reshape(-1, 3)
    seen = _along(drawn.tri, drawn.normal, drawn.start, drawn.item, drawn.origin, drawn.shape, points,
                  np.repeat(ground.faces.normal[walls], len(SAMPLES), axis=0), 0.7)              # 45 degrees
    out = np.zeros(len(ground.faces.tri), bool)
    out[walls[seen.reshape(-1, len(SAMPLES)).mean(1) < 0.5]] = True
    return out


def seen_behind(drawn, mid, out, h, beyond):
    """Per piece of wall: whether something upright is drawn in the way within REACH behind it, at the height of a body who walks
    there: from the height `h` in front to `beyond` at the back. Over the steps of a stair."""
    back, up = (v.ravel() for v in np.meshgrid(np.arange(0, REACH + 0.1, 0.5), (0.9, 1.3)))
    points = np.concatenate([(mid[:, None] - out[:, None] * back[None, :, None]),
                             (h[:, None] + (beyond - h)[:, None] * back / REACH + up)[:, :, None]], 2)
    points = points.reshape(-1, 3)
    upright = drawn.some(abs(drawn.normal[:, 2]) <= W.STEEP)
    return _along(drawn.tri, drawn.normal, *upright, drawn.origin, drawn.shape, points, np.zeros_like(points), 0.0) \
        .reshape(len(mid), -1).any(1)


# ---- the ground people reach -----------------------------------------------------------------------------------------------

def seeds(bundle, client, ground, part, on_floor):
    """Places to start from: beside each zone line, door and lift of the zone and each seed of settings.json, on every ground
    there. Off the fields, also each large ground on the map's floor (`on_floor`), since people may be let in by the server."""
    from scipy.spatial import cKDTree
    size = np.bincount(part)
    boxes = [b for b in reach.rid_boxes(client, bundle.frame()['zone']) if b.kind in ('z', '_', '@')]
    of = None if alternate.of_its_own(bundle) else alternate.original(bundle)
    if of and not any(b.kind == 'z' for b in boxes):          # Dynamis: where the original's are
        boxes += [b for b in reach.rid_boxes(client, int(of.split('/')[0])) if b.kind == 'z']
    tree, out = cKDTree(np.stack([ground.x, ground.n], 1)), []
    for b in boxes + reach.extra_seeds(load_settings(bundle.map)):
        at = np.array(tree.query_ball_point((b.x, b.n), math.hypot(b.size[0], b.size[2]) / 2 + 2), int)
        at = at[abs(ground.h[at] - b.floor) < 2]
        out += [at[part[at] == p][0] for p in np.unique(part[at]) if size[p] >= 40]
    grounds, first = np.unique(part[on_floor], return_index=True)
    first = np.flatnonzero(on_floor)[first]
    large = np.bincount(part[on_floor], minlength=len(size))[grounds]
    if bundle.frame()['params']['theme_kind'] != 'field':
        out += first[large >= MIN_GROUND].tolist()
    if not out and len(first):
        out = [first[np.argmax(large)]]
    return np.unique(np.array(out, np.int64))


def ground_of(tris):
    """(the walker.Ground of the zone outside the rooms, the mask of its triangles)."""
    tri = np.stack([tris[c] for c in 'abc'], 1)
    street = (tris['source'] == 0) & near_the_map(tri)    # the rooms are other data, which the tries did not cover
    return W.Ground(tri[street], tris['normal'][street]), street


def take_ground(bundle, client):
    """The walker.Ground of the zone outside the rooms. It takes up to a minute to make."""
    return ground_of(zonecut.collision(bundle, client))[0]


# ---- the lines -------------------------------------------------------------------------------------------------------------

def pieces(ground, walls, places):
    """The stretches of the unseen walls that people touch from the places in the mask, in lengths of PIECE at most: arrays a, b
    (K, 2), the way out of the wall (K, 2) and the height people stand at (K,)."""
    p, k = np.nonzero(ground.hit >= 0)
    face = ground.hit[p, k]
    on = walls[face] & places[p]
    p, k, face = p[on], k[on], face[on]
    if not len(p):
        return np.empty((0, 2)), np.empty((0, 2)), np.empty((0, 2)), np.empty(0)
    far = np.where(k % 2, W.SPACING * 2 ** 0.5, W.SPACING)
    end, _ = ground.walk(ground.x[p], ground.n[p], ground.h[p], W.DIRS[k, 0], W.DIRS[k, 1], far)
    at = _nearests(ground.faces.tri, face, end + (0, 0, W.CENTRE))[:, :2]
    out = ground.faces.normal[face][:, :2]
    flat = np.hypot(*out.T) < 0.1                          # the edge of something overhead: out of it is where the body went
    out = np.where(flat[:, None], end[:, :2] - at, out)
    out = out / (np.linalg.norm(out, axis=1)[:, None] + 1e-9)
    near = (np.hypot(*(at - end[:, :2]).T) < W.RADIUS + 0.05) & (np.hypot(*out.T) > 0.5)
    at, out, h = at[near], out[near], ground.h[p][near]
    if not len(at):
        return np.empty((0, 2)), np.empty((0, 2)), np.empty((0, 2)), np.empty(0)
    # one plane: about the same way out, the same distance from the origin, the same height
    turn = np.round(np.degrees(np.arctan2(out[:, 1], out[:, 0])) / 6) % 60
    plane = np.stack([turn, np.round((at * out).sum(1) / 0.4), np.round(h / 3)], 1)
    inv = np.unique(plane, axis=0, return_inverse=True)[1].ravel()
    order = np.argsort(inv, kind='stable')
    rows = []
    for q in np.split(order, np.flatnonzero(np.diff(inv[order])) + 1):
        o = out[q].mean(0) / np.hypot(*out[q].mean(0))
        t = np.array([-o[1], o[0]])
        s, d = at[q] @ t, np.median(at[q] @ o)
        w = np.argsort(s, kind='stable')
        for r in np.split(w, np.flatnonzero(np.diff(s[w]) > 1.1) + 1):
            lo, hi = s[r[0]], max(s[r[-1]], s[r[0]] + 0.3)
            cut = np.linspace(lo, hi, max(1, math.ceil((hi - lo) / PIECE)) + 1)
            rows += [(*(t * u + o * d), *(t * v + o * d), *o, np.median(h[q][r])) for u, v in zip(cut, cut[1:])]
    rows = np.array(rows)
    return rows[:, :2], rows[:, 2:4], rows[:, 4:6], rows[:, 6]


class Places:
    """Looks up the standing places round a spot."""

    def __init__(self, ground):
        from scipy.spatial import cKDTree
        self.ground, self.tree = ground, cKDTree(np.stack([ground.x, ground.n], 1))

    def at(self, xn, h, near, up):
        """The place at a spot, within `near` yalms and `up` higher or lower: the one nearest in height, -1 without one."""
        q = np.array(self.tree.query_ball_point(xn, near), int)
        q = q[abs(self.ground.h[q] - h) < up]
        return int(q[np.argmin(abs(self.ground.h[q] - h))]) if len(q) else -1


def judge(ground, places, walls, reached, a, b, out, h):
    """What each piece of wall does: its label, None where it closes nothing, else (`beyond`, `stops`); and the places in front
    of it, where a walker would come out without it and, as far on as a post may be wide, past it, -1 when there is none."""
    mid, label = (a + b) / 2, [None] * len(a)
    front = np.array([places.at(m, z, 0.6, 2) for m, z in zip(mid + out * 0.9, h)], int)
    back = np.full(len(a), -1)
    end, _ = ground.walk(*(mid + out * 0.8).T, h, *-out.T, REACH + 0.8, without=walls)
    closes = ((mid - end[:, :2]) * out).sum(1) > REACH - 0.5
    left = np.flatnonzero(closes)
    for _ in range(5):                            # on down a slope too steep to stand on
        for k in left:
            back[k] = places.at(end[k, :2], end[k, 2], 0.75, 0.8)
        left = left[back[left] < 0]
        if not len(left):
            break
        end[left], _ = ground.walk(*end[left].T, *-out[left].T, REACH, without=walls)
    on = np.flatnonzero(back >= 0)
    through = np.zeros(len(a), bool)
    for d in np.arange(REACH, 0.9, -0.5):         # the nearest start behind the wall decides whether it stops people from there
        near = np.array([places.at(mid[k] - out[k] * d, h[k], 0.45, 4) for k in on], int)
        k, near = on[near >= 0], near[near >= 0]
        if len(k):
            end, _ = ground.walk(ground.x[near], ground.n[near], ground.h[near], *out[k].T, d + 1.2)
            through[k] = ((end[:, :2] - mid[k]) * out[k]).sum(1) > 0.3
    past = np.full(len(a), -1)
    end, _ = ground.walk(*(mid[on] + out[on] * 0.8).T, h[on], *-out[on].T, POST + 2, without=walls)
    past[on] = [places.at(e[:2], e[2], 0.75, 0.8) for e in end]
    for k in on:
        label[k] = ('ground' if reached[back[k]] else 'unreached', 'from the right' if through[k] else 'both ways')
    return label, front, back, past


def in_the_open(ground, reached, size, across, front, back, past):
    """Whether a wall `across` yalms wide stands on open ground, so that it closes no way: people walk from its front to its
    back and from there to its front again within ROUND. The inside of a post or a tree is a NOOK: what counts is the ground
    past it, if there is any."""
    if front < 0 or across >= POST:
        return False
    if not reached[back]:
        if size[back] >= NOOK or past < 0 or not reached[past] and size[past] >= NOOK:
            return False
        if not reached[past]:
            return True
        back = past
    elif across >= SHORT_WALL:
        return False
    return bool(np.isfinite(ground.ways([front, back], [back, front], ROUND)[0]).all())


def chains(ground, ends, out, h, gap):
    """Pieces end to end: lists of (piece, whether it runs backwards). ends (K, 2, 2), and at each end the way out (K, 2, 2)
    and the height people stand at in front (K, 2). Each end takes the nearest free end that goes on, at most `gap` away. Not
    where a walker gets through from the front between the two."""
    from scipy.spatial import cKDTree
    ends, out, h, mate = ends.reshape(-1, 2), out.reshape(-1, 2), h.reshape(-1), {}
    i, j = cKDTree(ends).query_pairs(gap, output_type='ndarray').T
    on = (i // 2 != j // 2) & (i % 2 != j % 2) & (abs(h[i] - h[j]) < 2) & ((out[i] * out[j]).sum(1) > -0.3)
    i, j = i[on], j[on]
    # the outer ends of two short pieces that lie end to end can be near each other too
    on = np.hypot(*(ends[i] - ends[j]).T) <= np.hypot(*(ends[i ^ 1] - ends[j ^ 1]).T)
    i, j = i[on], j[on]
    far, way = np.hypot(*(ends[i] - ends[j]).T), -(out[i] + out[j])
    way /= np.hypot(*way.T)[:, None] + 1e-9
    mid = (ends[i] + ends[j]) / 2
    end, _ = ground.walk(*(mid - way * 0.8).T, (h[i] + h[j]) / 2, *way.T, 1.6)
    shut = (far < 2 * W.RADIUS) | (((end[:, :2] - mid) * way).sum(1) < 0.3)
    for k in np.argsort(far, kind='stable'):
        if shut[k] and i[k] not in mate and j[k] not in mate:
            mate[i[k]], mate[j[k]] = j[k], i[k]
    done, found = set(), []
    for k in range(len(ends) // 2):
        if k in done:
            continue
        end, seen = 2 * k, {k}
        while end in mate and mate[end] // 2 not in seen:           # back to where the chain starts
            end = mate[end] ^ 1
            seen.add(end // 2)
        chain = []
        while end is not None and end // 2 not in done:
            done.add(end // 2)
            chain.append((end // 2, end % 2 == 1))
            end = mate.get(end ^ 1)
        found.append(chain)
    return found


def smooth(label, length, least=3.0):
    """The labels along a chain and its stretches of one label. A stretch under `least` yalms takes the label of its longer
    neighbour. One that closes nothing (None) is taken only between two that do, and takes none itself."""
    label = list(label)
    while True:
        runs, i = [], 0
        for j in range(1, len(label) + 1):
            if j == len(label) or label[j] != label[i]:
                runs.append((sum(length[i:j]), i, j))
                i = j
        for total, i, j in sorted(runs):
            k = runs.index((total, i, j))
            beside = [runs[q] for q in (k - 1, k + 1) if 0 <= q < len(runs) and label[runs[q][1]] is not None]
            if total < least and len(beside) > (label[i] is None):
                label[i:j] = [label[max(beside)[1]]] * (j - i)
                break
        else:
            return label, [(i, j) for _, i, j in runs]


def wall_lines(ground, walls, drawn, reached, known, size):
    """The unseen walls that people touch from the places in the mask `known`, as dicts: line (world x, n), kind, stops, beyond,
    h, length."""
    a, b, out, h = pieces(ground, walls, known)
    if not len(a):
        return []
    label, front, back, past = judge(ground, Places(ground), walls, reached, a, b, out, h)
    behind, lines = seen_behind(drawn, (a + b) / 2, out, h, np.where(back >= 0, ground.h[back], h)), []
    for chain in chains(ground, np.stack([a, b], 1), np.stack([out, out], 1), np.stack([h, h], 1), GAP):
        names, runs = smooth([label[k] for k, _ in chain], [math.dist(a[k], b[k]) for k, _ in chain])
        for i, j in runs:
            if names[i] is None:
                continue
            ks = [k for k, _ in chain[i:j]]
            line = LineString([p for k, turned in chain[i:j] for p in ((b[k], a[k]) if turned else (a[k], b[k]))]).simplify(0.3)
            k = next((k for k in ks[len(ks) // 2:] + ks if back[k] >= 0), None)
            across = math.dist(line.bounds[:2], line.bounds[2:])           # of a ring round a tree its width
            if across < SHORT_WALL and behind[ks].all() or in_the_open(ground, reached, size, across, front[k], back[k], past[k]):
                continue
            if chain[i][1]:                       # from a to b the front of a piece is on the right
                line = line.reverse()
            lines.append({'line': line, 'kind': 'unseen', 'stops': names[i][1], 'beyond': names[i][0],
                          'h': [float(h[ks].min()), float(h[ks].max())], 'length': line.length})
    # a wall that stops people both ways was found from both sides: the longer line stays
    lines.sort(key=lambda w: -w['length'])
    kept = []
    for w in lines:
        if w['stops'] != 'both ways' or not any(
                v['stops'] == 'both ways' and abs(v['h'][0] - w['h'][0]) < 4
                and w['line'].intersection(v['line'].buffer(1.3)).length > 0.7 * w['length'] for v in kept):
            kept.append(w)
    return kept


def drop_lines(ground, known, part, reached=None, doubtful=None):
    """The drops from the places in the mask `known`, as dicts: line, kind, stops, fall, way_back, h, length. Without those
    from whose foot people walk back up within ROUND: rocks, banks and steps, which every field has by the hundred.

    `reached`: the places people get to from where they arrive, None when nobody knows where that is; `doubtful`: those where the data
    cannot tell. A drop from ground that is not reached says so in `top`, and is left out when that ground is none of the doubtful and
    smaller than LARGE, as a roof."""
    def much(of):                                          # `of`: for each half yalm along a drop, whether its top is such ground
        return of.mean() >= 0.5 or of.sum() * W.SPACING >= 2
    if reached is not None:
        stay = doubtful | (np.bincount(part)[part] >= LARGE)
    a, b, k = [], [], []
    for d in (0, 2, 4, 6):
        to = ground.to[:, d]
        p = np.flatnonzero((to >= 0) & known)
        p = p[ground.h[p] - ground.h[to[p]] > STEP_DOWN]
        a.append(p)
        b.append(to[p])
        k.append(np.full(len(p), d))
    a, b, k = (np.concatenate(v) for v in (a, b, k))
    if not len(a):
        return []
    way = W.DIRS[k]
    mid = ground.corner + np.stack([ground.i[a], ground.j[a]], 1) * W.SPACING + way * W.SPACING / 2
    side = np.stack([way[:, 1], -way[:, 0]], 1) * W.SPACING / 2         # from mid + side to mid - side the low side is on the right
    from scipy.spatial import cKDTree
    tree, found = cKDTree(mid), {}
    merged = shapely.line_merge(MultiLineString(list(np.stack([mid + side, mid - side], 1))), directed=True)
    for line in shapely.get_parts(merged):
        at = tree.query([line.interpolate(s).coords[0] for s in np.arange(W.SPACING / 2, line.length, W.SPACING)])[1]
        top, foot = a[at], b[at]
        if np.median(ground.h[top] - ground.h[foot]) >= FALL and np.isinf(ground.ways(foot[::8], top[::8], ROUND)[0]).any():
            back = bool((part[top] == part[foot]).mean() > 0.5)
            found.setdefault(back, []).append((line.simplify(0.6), top, foot, way[at]))
    lines = []
    for way_back, some in found.items():
        ends = np.array([(w.coords[0], w.coords[-1]) for w, *_ in some])
        out = np.array([(w[:4].mean(0), w[-4:].mean(0)) for *_, w in some])
        for chain in chains(ground, ends, out, np.array([ground.h[f[[0, -1]]] for _, _, f, _ in some]), DROP_GAP):
            line = LineString([p for k, back in chain for p in some[k][0].coords[::-1 if back else 1]])
            top, foot = (np.concatenate([some[k][q] for k, _ in chain]) for q in (1, 2))
            lines.append({'line': line.reverse() if chain[0][1] else line, 'kind': 'drop', 'stops': 'from the right',
                          'way_back': way_back, 'fall': float(np.median(ground.h[top] - ground.h[foot])),
                          'h': [float(ground.h[foot].min()), float(ground.h[top].max())], 'length': line.length})
            if reached is not None and not much(reached[top]):
                lines[-1]['top'] = 'not reached' if much(stay[top]) else 'a roof'
    long = shapely.STRtree([w['line'] for w in lines if w['length'] >= 2])        # specks beside a ledge say nothing more
    return [w for w in lines if w.get('top') != 'a roof'
            and (w['length'] >= 2 or not w['way_back'] and not len(long.query(w['line'], 'dwithin', DROP_GAP)))]


def in_a_door(drop, boxes):
    """Whether most of a drop lies in the box of a door or a lift: what people stand on there opens, or moves."""
    x, n = np.array([drop['line'].interpolate(s, normalized=True).coords[0] for s in (.1, .3, .5, .7, .9)]).T
    low, high = drop['h']
    return any(b.contains(x, n, 1.0).mean() > 0.5 and (b.kind == '@' or low - 1 <= b.floor + b.size[1] and b.floor - 2 <= high)      # a lift is where it stands now
               for b in boxes if b.kind in ('_', '@'))         # not `m`: out of doors that is a whole region of the zone


def compass(points):
    """The side of the map to the right of a line, None when it bends too much to have one. y runs down."""
    d = np.diff(np.array(points), axis=0)
    right = np.array([-d[:, 1].sum(), d[:, 0].sum()])
    if np.hypot(*right) <= 0.6 * np.hypot(*d.T).sum():
        return None
    return SIDES[round(math.degrees(math.atan2(right[1], right[0])) / 45) % 8]


def near_the_map(tri):
    """A mask of the triangles (T, 3, 3) less than FAR from the middle. Zone 261 has a lost object ten million yalms away, and
    the grids would reach as far."""
    return (np.abs(tri[:, :, :2]) < FAR).all((1, 2))


def find(bundle, client):
    """The lines of the map, each a dict (`wall_lines`, `drop_lines`)."""
    from . import reachable
    frame = bundle.frame()
    tris = zonecut.collision(bundle, client)
    own = collision.own(tris, frame)
    ground, street = ground_of(tris)
    placed, _ = zonecut.scene(bundle, client, 'zone')
    seen = np.concatenate([p.xnh[p.tri] for p in placed if p.source == 0] or [np.empty((0, 3, 3))])
    drawn = drawn_faces(seen[near_the_map(seen)])
    walls = unseen(ground, drawn)
    part = ground.parts()
    size = np.bincount(part)[part]
    u, v = project(frame, ground.x, ground.n)
    here = own[street][ground.face] & (np.abs(u - 256) < 261) & (np.abs(v - 256) < 261)
    floor = shapely.union_all([f['geometry'] for f in bundle.read_features('geometry', 'walkable.geojson')
                               if f['properties']['kind'] == 'walkable'])
    shapely.prepare(floor)
    on_floor = here.copy()
    on_floor[here] = shapely.contains_xy(floor, u[here], v[here])
    reached = ground.reached(seeds(bundle, client, ground, part, on_floor))
    known = here & reached
    flood, boxes, _ = reachable.flooded(bundle, client, ground)
    got = np.isin(flood.kind, (reachable.FOOT, reachable.DROP))
    drops = drop_lines(ground, known, part, got if got[on_floor].any() else None, flood.kind == reachable.DOUBT)
    return wall_lines(ground, walls, drawn, reached, known, size) + [d for d in drops if not in_a_door(d, [b for b, _ in boxes])]


def build(bundle, client):
    """The stage. Heights and lengths are in yalms. `from` of a wall and `down_to` of a drop are sides of the map."""
    t0 = time.time()
    frame, feats, seen = bundle.frame(), [], set()
    for w in find(bundle, client):
        line = LineString(np.stack(project(frame, *np.array(w.pop('line').coords).T), 1))
        kind, side = w.pop('kind'), compass(line.coords)
        if side and w['stops'] == 'from the right':
            w['down_to' if kind == 'drop' else 'from'] = side
        w = {k: np.round(v, 1).tolist() if k in ('h', 'fall', 'length') else v for k, v in w.items()}
        feats.append(feature(unique_id(seen, stable_id(kind, 0, line)), kind, line, **w))
    feats.sort(key=lambda f: f['id'])
    bundle.write_features(feats, 'geometry', 'stops.geojson')
    bundle.log('stops', t0, unseen=sum(f['properties']['kind'] == 'unseen' for f in feats),
               drops=sum(f['properties']['kind'] == 'drop' for f in feats))
    return feats
