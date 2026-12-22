"""The two tracers' lines put together: one line per wall, no strokes that bound nothing, no way shut.

1. take: a ray line that a city line already traces well (at least COVERED of its length has city lines beside it, in
   few pieces) goes: built places keep their lines as they were. Any other ray line stays, and the pieces of city
   lines beside it (within clean.BESIDE, parallel; NEAR yalm for a city line along leaning faces shorter than PIECE
   yalm: a long one is a wall of its own, as a curb's other edge) go; but beside a built city line (not along leaning
   faces) PIECE yalm or longer, the ray line gives way instead (when BUILT of it runs beside such lines, all but what goes
   on for PIECE yalm or more with no city line within NEAR: a bank that starts at a house is still a bank).
   In a town (TOWN times as much long built line as natural) every city line that long counts as built: a parapet with
   a sloped foot.
2. clutter: on a natural layer (more natural line than long built line) a small group of touching city lines that is no
   edge of the walkable floor (none near it, or floor on both sides) is a rock or a crate: it goes, before take and
   again after the clean-up. The walls of a house (houses) are none, though one walks on both sides of them.
3. close: free ends that lead into each other join, one of the two natural, never across the walkable floor.
4. once: where two layers show the same wall both trace it. walls.svg has it once, on the layer whose own floor it
   bounds, and that line names the other layers (Line.also): theirs have it still.
"""
import numpy as np
import shapely
import shapely.ops
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

from . import clean as C
from .settings import Tracing

COVERED = 0.8        # share of a ray line with city lines beside it ...
PIECE = 10.0         # yalm: ... in at most one city line, and one more per this length: the city lines stay
BUILT = 0.3          # share of a ray line beside long built city lines: it is in a built place and goes whole
NEAR = 3.0           # yalm: a natural city line this near a ray line is the same bank, traced again
TOWN = 5.0           # times as much built line as natural makes a town (Windurst 1.3 to 4.6; 234 to 246 from 5.1)
FAR = 2.0            # yalm: a line with no walkable floor this near ...
FLOORLESS = 0.7      # ... along this share of it bounds no floor
SIDE = 1.0           # yalm: a line with walkable floor this far off both sides of it ...
CROSS = 0.7          # ... along this share of it is no edge: one walks across it
CLOSE = 12.0         # yalm: free ends this near that lead into each other join, one of them natural ...
NEAR_END = 3.0       # yalm: ... ends nearer than this whichever way they head
LEAD = 0.3           # cosine between an end's heading and the way to the other end: at most about 70 degrees off
SAME = 1.5           # px: a line this near another layer's line ...
SAME_H = 2.0         # yalm: ... and this near its height ...
SAME_SHARE = 0.9     # ... along this share of it is a copy of it
OWN = 2.0            # yalm: a layer's walkable floor this near a line, across and up, is floor the line bounds
CROSS_IN = 2.0       # yalm inside the walkable floor: a join never crosses it


def _beside(lines, others, reach=C.BESIDE):
    """Per line of `lines`: (samples (K,3), arc length (K,), mask of samples with a line of `others` beside them
    (within reach px, parallel within clean.PARALLEL_DEG), [index of the other line beside each such sample])."""
    out = []
    if not others:
        return [(*C._samples(ln)[:2], None, None) for ln in lines]
    segs, own, A, B = C._segments(others)
    tree = shapely.STRtree(segs)
    cos_par = np.cos(np.radians(C.PARALLEL_DEG))
    for ln in lines:
        P, s, Dr = C._samples(ln)
        si, sj = tree.query(shapely.points(P[:, :2]), predicate='dwithin', distance=reach)
        d = (B[sj] - A[sj])[:, :2]
        L = np.maximum(np.linalg.norm(d, axis=1), 1e-12)
        par = np.abs(np.einsum('ij,ij->i', Dr[si], d)) / L >= cos_par
        si, sj = si[par], sj[par]
        hit = np.zeros(len(P), bool)
        hit[si] = True
        out.append((P, s, hit, own[sj]))
    return out


def take(rays, city, ppy, natural=None, shortest=Tracing().min_kept, town=False):
    """(ray lines kept, city lines kept, stats) where the two tracers meet (module notes, 1). natural: per city
    line, whether it runs along leaning ground; such a line, if shorter than PIECE yalm, gives way to a ray line further
    off (NEAR yalm). town: on a town's layer (built_layer, TOWN times) every city line PIECE yalm or longer is a built one."""
    st = {'ray_dropped': 0, 'city_cut': 0}
    if not rays:
        return rays, city, st
    keep = []
    for ln, (P, s, hit, who) in zip(rays, _beside(rays, city)):
        if hit is not None and hit.mean() >= COVERED and len(set(who.tolist())) <= 1 + s[-1] / (PIECE * ppy):
            st['ray_dropped'] += 1
            continue
        keep.append(ln)
    if not keep:
        return keep, city, st
    natural = natural if natural is not None else [False] * len(city)
    # a long built city line is a wall: where a ray line runs beside it, the ray line gives way
    built = [ln for ln, nat in zip(city, natural) if (town or not nat) and ln.length() >= PIECE * ppy]
    if built:
        rest = []
        for ln, (P, s, hit, _) in zip(keep, _beside(keep, built)):
            if hit is None or not hit.any():
                rest.append(ln)
                continue
            if hit.mean() >= BUILT:                     # it runs along a built place: its city lines have it ...
                alone = _alone(ln, city, ppy)           # ... but for a long stretch they have no line for
                st['ray_dropped'] += not alone
                st['given_back'] = st.get('given_back', 0) + len(alone)
                rest += alone
                continue
            st['ray_cut'] = st.get('ray_cut', 0) + 1
            rest += [q for q in C._pieces(ln, [(max(0.0, a - C.GAP / 2), min(s[-1], b + C.GAP / 2))
                                               for a, b in C._runs(hit, s)], s[-1])
                     if q.length() >= shortest * ppy]
        keep = rest
        if not keep:
            return keep, city, st
    near = _beside(city, keep)
    far = _beside(city, keep, NEAR * ppy)
    out = []
    for ln, nat, (P, s, hit, _), (_, _, hit_far, _) in zip(city, natural, near, far):
        if nat and s[-1] < PIECE * ppy:
            hit = hit_far                                # a long city line is a wall of its own (a curb's other edge)
        if not hit.any():
            out.append(ln)
            continue
        st['city_cut'] += 1
        out += C._pieces(ln, [(max(0.0, a - C.GAP / 2), min(s[-1], b + C.GAP / 2)) for a, b in C._runs(hit, s)], s[-1])
    return keep, out, st


def _alone(ln, city, ppy):
    """The pieces of a ray line, PIECE yalm or longer, with no city line beside them within NEAR yalm."""
    (_, s, hit, _), = _beside([ln], city, NEAR * ppy)
    return [q for q in C._pieces(ln, C._runs(hit, s), s[-1]) if q.length() >= PIECE * ppy]


def _free(lines, tol=1.0):
    """[(line index, 0 or -1, end point)] of the open lines' ends that touch no other line within tol px."""
    geoms = [shapely.LineString(ln.ring()[:, :2]) for ln in lines]
    tree = shapely.STRtree(geoms)
    out = []
    for i, ln in enumerate(lines):
        if ln.closed:
            continue
        for e in (0, -1):
            p = shapely.Point(ln.pts[e, :2])
            if not any(j != i for j in tree.query(p, predicate='dwithin', distance=tol)):
                out.append((i, e, ln.pts[e, :2]))
    return out


def _filled(walk, ppy, hole=Tracing.ignore_objects_sq_yalm):
    """Where the floor is walkable, with holes under `hole` square yalm (a rock, a crate) filled: (G, G) bool."""
    W = np.isfinite(walk)
    lab, n = ndimage.label(~W)
    if n:
        small = np.bincount(lab.ravel()) < hole * ppy ** 2
        small[0] = False
        W = W | small[lab]
    return W


def _at(a, q):
    G = a.shape[0]
    return a[np.clip(q[:, 1].astype(int), 0, G - 1), np.clip(q[:, 0].astype(int), 0, G - 1)]


def _across(P, d, floor, side):
    """Per point of P (px, unit direction d): whether there is floor `side` px off both sides of it."""
    n = np.stack([-d[:, 1], d[:, 0]], 1)
    return _at(floor, P[:, :2] + side * n) & _at(floor, P[:, :2] - side * n)


def _no_edge(lines, floor, ppy):
    """Per line: whether it is no edge of the floor: no floor within FAR yalm along FLOORLESS of it, or floor on both
    sides along CROSS of it."""
    far = ndimage.distance_transform_edt(~floor) > FAR * ppy
    out = []
    for ln in lines:
        P, _, d = C._samples(ln)
        out.append(_at(far, P).mean() >= FLOORLESS or _across(P, d, floor, SIDE * ppy).mean() >= CROSS)
    return np.array(out, bool)


def _groups(lines, tol=1.0):
    """Per line: the length in px of the group of touching lines (within tol px) it is in."""
    if not lines:
        return np.zeros(0)
    g = [shapely.LineString(ln.ring()[:, :2]) for ln in lines]
    a, b = shapely.STRtree(g).query(g, predicate='dwithin', distance=tol)
    n, lab = connected_components(coo_matrix((np.ones(len(a)), (a, b)), shape=(len(g),) * 2), directed=False)
    return np.bincount(lab, weights=[x.length for x in g], minlength=n)[lab]


def houses(city, natural, ppy, want=Tracing()):
    """The built city lines in a group of touching built lines of Tracing.clutter yalm or more: a house's walls. Its
    doubled faces hold together before the clean-up; after it one wall may stand alone, and is a house's still."""
    built = [ln for ln, nat in zip(city, natural) if not nat]
    return [ln for ln, size in zip(built, _groups(built)) if size >= want.clutter * ppy]


def built_layer(lines, natural, ppy, want=Tracing(), times=1.0):
    """Whether a layer has at least `times` as much long built line (city lines in groups of Tracing.clutter yalm or more, not
    beside a natural line) as natural line: a town, or a building."""
    if not lines:
        return False
    size = np.array([ln.length() for ln in lines])
    return bool(size[(_groups(lines) >= want.clutter * ppy) & ~beside(lines, natural)].sum()
                >= times * sum(ln.length() for ln in natural))


def clutter(lines, natural, walk, ppy, want=Tracing(), keep=()):
    """Per line: whether it is clutter on natural ground (module notes, 2): not beside a natural line, nor one of
    `keep` (houses), in a group of touching lines under Tracing.clutter yalm in all, no edge of the walkable floor
    (_no_edge). Only on a layer with more natural line than long built line: in a town the drawing keeps such strokes
    (a stall, a stair), on natural ground it does not."""
    if not lines or not natural:
        return [False] * len(lines)
    total = _groups(lines)
    nat = beside(lines, natural)
    if built_layer(lines, natural, ppy, want):
        return [False] * len(lines)
    small = (total < want.clutter * ppy) & ~nat & ~beside(lines, keep)
    small[small] = _no_edge([ln for ln, k in zip(lines, small) if k],
                            _filled(walk, ppy, want.ignore_objects_sq_yalm), ppy)
    return list(small)


ROUND = 0.06         # px: how far a buffer of 3 px may be off a true one: its arcs are chords (0.015), and GEOS takes a
#                      line's bends under 1% of the distance away before it draws one (0.03)


def beside(lines, natural, px=3.0):
    """Per line: whether half of it or more runs within px of a natural line."""
    if not lines or not natural:
        return np.zeros(len(lines), bool)
    segs, _, A, B = C._segments(natural)
    g = [shapely.LineString(ln.ring()[:, :2]) for ln in lines]
    who, seg = shapely.STRtree(segs).query(g, predicate='dwithin', distance=px + ROUND)
    out = np.zeros(len(lines), bool)
    whole = None                                             # the buffer round all natural lines: slow, and rarely needed
    for i in np.unique(who):                                 # only the pieces near the line
        k = np.sort(seg[who == i])
        on = np.any(A[k[1:]] != B[k[:-1]], axis=1) | (np.diff(k) > 1)       # where the next piece is not the next segment
        near = [shapely.LineString(np.vstack([A[q, :2], B[q[-1:], :2]])) for q in np.split(k, np.flatnonzero(on) + 1)]
        half = 0.5 * lines[i].length()

        def runs(px):
            return g[i].intersection(shapely.unary_union(shapely.buffer(near, px))).length >= half
        out[i] = runs(px - ROUND)
        if not out[i] and runs(px + ROUND):                  # so near the limit that the arcs' chords decide
            if whole is None:
                whole = shapely.unary_union([shapely.LineString(ln.ring()[:, :2]) for ln in natural]).buffer(px)
            out[i] = g[i].intersection(whole).length >= half
    return out


def _besides(new, lines, owner, but, s):
    """How many pieces clean.check finds side by side among `new` and the current lines near the join s."""
    near = [ln for i, ln in enumerate(lines) if owner[i] == i and i not in but
            and shapely.LineString(ln.ring()[:, :2]).distance(s) <= C.BESIDE]
    return C.check(new + near, [])['beside']


def _corner(p, hp, q, hq, most):
    """Where two ends (points p, q; headings hp, hq) going straight on meet at a corner of 30 to 150 degrees, both
    under `most` px on; else None. A house's corner is carried round, not cut across."""
    det = hp[0] * -hq[1] + hq[0] * hp[1]
    if abs(det) < 0.5:
        return None
    r = q - p
    a, b = (r[0] * -hq[1] + hq[0] * r[1]) / det, (hp[0] * r[1] - hp[1] * r[0]) / det
    return np.round(p + a * hp) if 1.0 < a <= most and 1.0 < b <= most else None


def close(lines, natural, walk, ppy):
    """(lines, gaps closed): free ends within CLOSE yalm of each other that lead into each other join with a straight
    piece, where one of the two lines is natural and the piece crosses neither walkable floor (over CROSS_IN yalm
    inside its edge) nor another line. Nearest pairs first."""
    lines = list(lines)
    if len(lines) < 1 or not natural:
        return lines, 0
    nat = list(beside(lines, natural))
    floor = np.isfinite(walk)
    inside = ndimage.distance_transform_edt(floor)
    geoms = [shapely.LineString(ln.ring()[:, :2]) for ln in lines]
    tree = shapely.STRtree(geoms)

    def heading(ln, e):                                      # out of the line at its end, over 2 yalm of it
        P = ln.pts[:, :2] if e == 0 else ln.pts[::-1, :2]
        s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
        k = min(int(np.searchsorted(s, 2 * ppy)), len(P) - 1)
        d = P[0] - P[max(k, 1)]
        return d / max(np.linalg.norm(d), 1e-9)
    ends = [(i, e, p, heading(lines[i], e)) for i, e, p in _free(lines)]
    if len(ends) < 2:
        return lines, 0
    X = np.array([p for _, _, p, _ in ends])
    pairs = cKDTree(X).query_pairs(CLOSE * ppy, output_type='ndarray')
    d = np.linalg.norm(X[pairs[:, 0]] - X[pairs[:, 1]], axis=1)
    used, n = set(), 0
    owner = list(range(len(lines)))                          # the line a line was joined into

    def find(i):
        while owner[i] != i:
            i = owner[i]
        return i
    for k in np.argsort(d, kind='stable'):
        a, b = pairs[k]
        if a in used or b in used:
            continue
        (i, ei, p, hp), (j, ej, q, hq) = ends[a], ends[b]
        if not (nat[i] or nat[j]):
            continue
        if i == j and d[k] > 0.3 * lines[i].length():
            continue                                         # a line bent back on itself is no loop
        v = (q - p) / max(d[k], 1e-9)
        if d[k] > NEAR_END * ppy and (hp @ v < LEAD or hq @ -v < LEAD):
            continue
        turn = _corner(p, hp, q, hq, CLOSE * ppy)
        way = [p, q] if turn is None else [p, turn, q]
        t, _, td = C._samples(C.Line(np.c_[np.array(way), np.zeros(len(way))], False))
        t = t[:, :2]
        if (_at(inside, t) > CROSS_IN * ppy).any() or (
                d[k] > NEAR_END * ppy and _across(t, td, floor, 1.5 * SIDE * ppy).mean() > 0.3):
            continue                                         # it would shut a way through, or cut a floor in two
        s = shapely.LineString(way)
        s = shapely.ops.substring(s, 0.02, 0.98, normalized=True)
        if any(
                o not in (i, j) and (geoms[o].distance(s) <= 1.0 or
                                     s.intersection(geoms[o].buffer(C.BESIDE)).length > max(C.BESIDE, 0.6 * s.length))
                for o in tree.query(s, predicate='dwithin', distance=C.BESIDE)) or (
                geoms[i].intersects(s) or geoms[j].intersects(s)):
            continue
        ri, rj = find(i), find(j)
        if ri == rj:
            A0 = lines[ri].pts
            if np.linalg.norm(A0[0, :2] - q) > np.linalg.norm(A0[-1, :2] - q):
                A0 = A0[::-1]
            if _besides([C.Line(lines[ri].pts, True, lines[ri].h)], lines, owner, {ri}, s) > _besides(
                    [lines[ri]], lines, owner, {ri}, s):
                continue
            lines[ri] = C.Line(np.vstack([A0, np.r_[turn, A0[-1, 2]]]) if turn is not None else A0, True, lines[ri].h)
            used |= {a, b}
            n += 1
            continue
        A, B_ = lines[ri].pts, lines[rj].pts
        A = A[::-1] if np.linalg.norm(A[0, :2] - p) < np.linalg.norm(A[-1, :2] - p) else A
        B_ = B_[::-1] if np.linalg.norm(B_[-1, :2] - q) < np.linalg.norm(B_[0, :2] - q) else B_
        if turn is not None:
            A = np.vstack([A, np.r_[turn, A[-1, 2]]])
        one = C.Line(np.vstack([A, B_[1:] if np.allclose(A[-1, :2], B_[0, :2]) else B_]), False)
        if _besides([one], lines, owner, {ri, rj}, s) > _besides([lines[ri], lines[rj]], lines, owner, {ri, rj}, s):
            continue
        used |= {a, b}
        n += 1
        lines[ri] = one
        owner[rj] = ri
    return [ln for i, ln in enumerate(lines) if owner[i] == i], n


def _bounds_floor(ln, walk, ppy):
    """The share of a line with walkable floor of `walk` within OWN yalm of it, at its own height (give or take OWN)."""
    P = C._samples(ln)[0]
    r = int(np.ceil(OWN * ppy))
    y, x = np.mgrid[-r:r + 1, -r:r + 1]
    near = x ** 2 + y ** 2 <= r ** 2
    q = P[:, None, :2] + np.stack([x[near], y[near]], 1)[None]
    h = _at(walk, q.reshape(-1, 2)).reshape(len(P), -1)
    return float((np.abs(h - P[:, 2:]) <= OWN).any(1).mean())            # NaN, off the floor, compares False


def once(groups, walks, ppy):
    """(groups, copies left out) of [(layer, [Line])]: a line that runs along lines of other layers for SAME_SHARE of
    its length is a copy and goes, and the lines it copies name its layer in `also`. Lines that bound their own layer's
    walkable floor (walks: one raster per layer, or None) are placed first, then the longer, then the earlier layer's.
    Only a whole line goes, and only for lines that stay: every layer still has each of its walls, its own or named."""
    rows = [(g, k, ln, _bounds_floor(ln, walks[g], ppy) >= 0.5 if walks[g] is not None else False)
            for g, (_, lines) in enumerate(groups) for k, ln in enumerate(lines)]
    if len(groups) < 2 or not rows:
        return groups, 0
    rows.sort(key=lambda r: (not r[3], -round(r[2].length() / 8), r[0], r[1]))
    geoms = [shapely.LineString(r[2].ring()[:, :2]) for r in rows]
    tree = shapely.STRtree(geoms)
    stays, also = np.ones(len(rows), bool), {}
    for i, (g, _, ln, _) in enumerate(rows):
        P = C._samples(ln)[0]
        si, sj = tree.query(shapely.points(P[:, :2]), predicate='dwithin', distance=SAME)
        ok = (sj < i) & stays[sj]
        si, sj = si[ok], sj[ok]
        ok = np.array([rows[j][0] != g and abs(rows[j][2].height() - ln.height()) <= SAME_H for j in sj], bool)
        si, sj = si[ok], sj[ok]
        if len(np.unique(si)) < SAME_SHARE * len(P):
            continue
        stays[i] = False
        for j in np.unique(sj):
            also.setdefault(int(j), set()).add(g)
    out = [[] for _ in groups]
    for i in sorted(np.flatnonzero(stays), key=lambda i: rows[i][:2]):
        ln = rows[i][2]
        ln.also = tuple(groups[g][0] for g in sorted(also.get(int(i), ())))
        out[rows[i][0]].append(ln)
    return [(name, lines) for (name, _), lines in zip(groups, out)], int((~stays).sum())
