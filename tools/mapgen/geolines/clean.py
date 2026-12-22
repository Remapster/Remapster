"""Meeting segments -> drawn lines, on the 2048 px map frame. Points are (x px, y px, h yalm).

Steps, in this order (the only rules that touch a line):
1. lines: segments whose ends coincide (within NODE px, 3D) are chained into polylines; a segment another one's end lies
   on is split there, so overlapping copies of one meeting become one.
2. collinear: a middle point goes only when it lies within COLLINEAR px of the straight line its neighbours make.
3. duplicates: where two lines run side by side (parallel within PARALLEL_DEG, closer than BESIDE px), the piece of
   the one that does not face floor (its back, or the rim beyond it) is dropped. Nothing is shifted.
4. crossings: where two lines on one level (heights within LEVEL_DH) cross, the smaller of the two pieces from the
   crossing to a line's nearer end is dropped (a closed line is dropped whole only when that is the smaller loss).
5. joins: two line ends closer than JOIN px (same level) are replaced by their average point, shared, and the two lines
   become one. The only step that moves a point besides 6.
2b. columns: a short detour of a line (at most COLUMN_DEEP px off, COLUMN_PATH px of path) around solid ground (no
   floor at the line's height inside it) is a column: along a straight wall it is flattened (the wall goes straight
   across, on its own line); in a corner (the walls meet at 60 to 120 degrees) the two walls are run on to their corner
   point. A column standing apart from the wall line (its outline a separate line with both ends on other lines) is
   dropped. A detour round floor (a niche, a doorway) stays. (Akaden, 2026-12-19: flatten/cornerize columns.)
6. corners: a corner within SQUARE_MOVE px of exactly 90 degrees is squared by moving the corner point alone, the least
   distance (onto the circle over its two neighbours).
7. tidy, last in every round of 3 to 6 (a, the straightening, in the first round only): whole pixels and no
   sub-pixel zigzags (Akaden, 2026-12-19). In this order:
   a. straighten: an open line's end segment shorter than STUB px goes (its end is free); a segment shorter than STUB
      between two that turn (a clipped corner) becomes the corner where those two meet, when that is within JOG px;
      then Douglas-Peucker at JOG px merges near-straight runs and drops jogs and nicks. A point dropped is at most JOG
      px from the line kept; real corners (further off than JOG) stay where they are, and a curve stays a chain of
      chords no further than JOG px from it. Then the tiny jogs (Akaden, 2026-12-19: "drop tiny jogs"): two or more
      segments in a row, each shorter than STEP px (a stepped corner or staircase), become the straight segment between
      their ends when no point of them is further than STEP_DEEP px from it; and a step shorter than STEP px between
      two runs that go on parallel (within STEP_DEG) is taken out by putting the shorter run on the longer one's line,
      when no point moves more than STEP px. Shared points stay.
   b. round: every point to a whole pixel. Points that are one point (shared by lines) stay one; a near-upright or
      near-level segment (at most AXIS px and AXIS_DEG off) keeps its ends on one column or row, so a straight wall
      does not tip over by rounding. Before that, a free end within TEE px of another line on its level is put on it
      and the two share that point, so a T keeps touching (and does not cross) once rounded.
   c. drop repeated points, points left exactly on the line of their neighbours, and lines that collapse (an open line
      under 1 px, a closed one with no area).
   a and b move a line at most TIDY_MOVE px (Hausdorff distance); a T's end moves at most TEE px more. Nothing else
   changes. The hard checks run after it, so they hold for the lines as written.
"""
import numpy as np
import shapely
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

NODE = 0.1            # px: ends this close are one point (raw meetings repeat one edge from several triangle pairs)
COLLINEAR = 0.3       # px
BESIDE = 5.0          # px: about 1.5 yalm at 3.2 px/yalm; a wall's two faces, a kerb and its wall (alleys are 10+)
PARALLEL_DEG = 30.0
LEVEL_DH = 2.0        # yalm: the agent's height; lines further apart in height are on different levels
JOIN = 2.0            # px: ends left apart by a door frame, a pillar's corner or mesh seams; a gap a reader would not see
SQUARE_MOVE = 1.0     # px
SQUARE_WINDOW = 10.0  # degrees: corners further from 90 are not candidates at all
COLUMN_DEEP = 5.0     # px: about 1.5 yalm; a pilaster or column stands out at most this far
COLUMN_PATH = 20.0    # px: about 6 yalm round the column (two sides and its face)
COLUMN_TURN = 30.0    # degrees: walls either side of a corner column meet at 90 +- this
GAP = JOIN + 1.0      # px: the narrowest gap step 3 leaves where it drops a piece
MIN_PIECE = 2.0       # px: shorter leftovers of steps 3 and 4 are dropped
STUB = 1.5            # px: an end hook or clipped corner this short is mesh seam noise, not wall; rounding would turn
                      # one of 1 to 1.5 px into a 1 px tick (Akaden: drop stubs "under about 1 px")
JOG = 0.75            # px: Douglas-Peucker tolerance; jogs and nicks in the traced meshes are 0.4 to 0.7 px deep, and
                      # a curve keeps chords within 0.75 px of it (a 60 px radius keeps a point every 19 px or closer)
STEP = 2.5            # px: a step this short between parallel runs, or a staircase of such steps, is a tiny jog
                      # (246's walls stepped 1 to 2 px, 0.3 to 0.6 yalm, along straight walls and round corners)
STEP_DEEP = 1.5       # px: a staircase becomes one segment when it stays this close to it
STEP_DEG = 15.0       # degrees: runs either side of a step go on parallel within this
AXIS = 1.0            # px: a segment at most this far and at most AXIS_DEG off upright or level ...
AXIS_DEG = 5.0        # degrees: ... is drawn exactly upright or level once rounded
TIDY_MOVE = max(STUB, JOG, STEP) + float(np.hypot(AXIS / 2 + 0.5, 0.5))   # px: the most 7a and 7b move a line (3.6)


class Line:
    __slots__ = ('pts', 'closed', 'h', 'kind', 'also')

    def __init__(self, pts, closed=False, h=None, kind=None):
        self.pts, self.closed = np.asarray(pts, float), closed
        self.kind = kind      # 'cliff', 'shore' for walls.svg's data-kind, set once the line is final; None: a wall
        self.also = ()        # the other layers that have this very line (combine.once)
        self.h = h            # the line's height in yalm for walls.svg when set (tidy keeps the traced one)

    def height(self):
        return float(np.median(self.pts[:, 2])) if self.h is None else self.h

    def ring(self):
        return np.vstack([self.pts, self.pts[:1]]) if self.closed else self.pts

    def length(self):
        r = self.ring()
        return float(np.linalg.norm(np.diff(r[:, :2], axis=0), axis=1).sum())


# ---- 1. lines ------------------------------------------------------------------------------------------------------

def chain(a, b, ppy, spur):
    """Segments (a[i], b[i]) -> [Line]. ppy: px per yalm, so the node test is a true 3D distance; dangling bits shorter
    than `spur` px at a junction are dropped."""
    if not len(a):
        return []
    k = np.array([1.0, 1.0, ppy])
    P = np.vstack([a, b])
    pr = cKDTree(P * k).query_pairs(NODE, output_type='ndarray')
    n = len(P)
    _, lab = connected_components(coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])), shape=(n, n)), directed=False)
    cnt = np.bincount(lab)
    nodes = np.zeros((lab.max() + 1, 3))
    np.add.at(nodes, lab, P)
    nodes /= cnt[:, None]
    m = len(a)
    e0, e1 = lab[:m], lab[m:]
    ok = e0 != e1
    e0, e1 = e0[ok], e1[ok]
    # split each segment at the nodes lying on it
    segs = shapely.linestrings(np.stack([nodes[e0, :2], nodes[e1, :2]], 1))
    tree = shapely.STRtree(segs)
    ni, si = tree.query(shapely.points(nodes[:, :2]), predicate='dwithin', distance=NODE)
    A, B = nodes[e0[si]], nodes[e1[si]]
    d = B - A
    L2 = np.maximum(np.einsum('ij,ij->i', d[:, :2], d[:, :2]), 1e-12)
    t = np.einsum('ij,ij->i', nodes[ni, :2] - A[:, :2], d[:, :2]) / L2
    off = np.linalg.norm((A + t[:, None] * d - nodes[ni]) * k, axis=1)
    inner = (ni != e0[si]) & (ni != e1[si]) & (t > 0) & (t < 1) & (off <= NODE)
    ni, si, t = ni[inner], si[inner], t[inner]
    o = np.lexsort((t, si))
    ni, si = ni[o], si[o]
    edges = []
    split = np.zeros(len(e0), bool)
    split[si] = True
    edges.append(np.stack([e0[~split], e1[~split]], 1))
    if len(si):
        starts = np.r_[0, np.flatnonzero(np.diff(si)) + 1]
        for s0, s1 in zip(starts, np.r_[starts[1:], len(si)]):
            j = si[s0]
            seq = np.r_[e0[j], ni[s0:s1], e1[j]]
            edges.append(np.stack([seq[:-1], seq[1:]], 1))
    E = np.vstack(edges)
    E = E[E[:, 0] != E[:, 1]]
    E = np.unique(np.sort(E, 1), axis=0)
    E = prune(E, nodes, spur)
    return [Line(nodes[c], closed) for c, closed in walk(E, nodes)]


def _chains(E, n):
    """Chains of an edge list broken at nodes of degree other than 2: [(node list, edge list)]."""
    adj = [[] for _ in range(n)]
    for k, (u, v) in enumerate(E):
        adj[u].append((v, k))
        adj[v].append((u, k))
    deg = np.array([len(x) for x in adj])
    used = np.zeros(len(E), bool)
    out = []
    for start in list(np.flatnonzero((deg != 2) & (deg > 0))) + list(np.flatnonzero(deg == 2)):
        for v, k in adj[start]:
            if used[k]:
                continue
            used[k] = True
            path, ks, cur = [start], [k], v
            while cur != start and deg[cur] == 2:
                path.append(cur)
                nxt = [(w, kk) for w, kk in adj[cur] if not used[kk]]
                if not nxt:
                    break
                used[nxt[0][1]] = True
                ks.append(nxt[0][1])
                cur = nxt[0][0]
            path.append(cur)
            out.append((path, ks))
    return out, deg


def prune(E, nodes, spur):
    """Drop dangling chains shorter than `spur` px that hang off a junction (a tail past a corner, a bump's side)."""
    for _ in range(5):
        chains, deg = _chains(E, len(nodes))
        gone = []
        for path, ks in chains:
            a, b = deg[path[0]], deg[path[-1]]
            if not ((a == 1 and b >= 3) or (b == 1 and a >= 3)):
                continue
            P = nodes[path, :2]
            if np.linalg.norm(np.diff(P, axis=0), axis=1).sum() < spur:
                gone += ks
        if not gone:
            return E
        keep = np.ones(len(E), bool)
        keep[gone] = False
        E = E[keep]
    return E


def walk(E, nodes, straight_deg=60.0):
    """Polylines (node lists, closed) of an edge list. At a node of degree 2 a line goes on whatever the turn; at a
    junction the edges are paired straightest first (turn at most `straight_deg`), the rest end there."""
    n = len(nodes)
    inc = [[] for _ in range(n)]
    for k, (u, v) in enumerate(E):
        inc[u].append(k)
        inc[v].append(k)
    partner = {}                       # (node, edge) -> edge it goes on into
    for v in range(n):
        ks = inc[v]
        if len(ks) == 2:
            partner[(v, ks[0])], partner[(v, ks[1])] = ks[1], ks[0]
        elif len(ks) > 2:
            d = []
            for k in ks:
                w = E[k][1] if E[k][0] == v else E[k][0]
                x = nodes[w, :2] - nodes[v, :2]
                d.append(x / max(np.hypot(*x), 1e-12))
            cand = []
            for i in range(len(ks)):
                for j in range(i + 1, len(ks)):
                    turn = 180 - np.degrees(np.arccos(np.clip(np.dot(d[i], d[j]), -1, 1)))
                    if turn <= straight_deg:
                        cand.append((turn, i, j))
            taken = set()
            for _, i, j in sorted(cand):
                if i in taken or j in taken:
                    continue
                taken |= {i, j}
                partner[(v, ks[i])], partner[(v, ks[j])] = ks[j], ks[i]
    used = np.zeros(len(E), bool)
    out = []

    def follow(v, k):
        """From node v along edge k until the line ends; returns the node list (v first)."""
        path = [v]
        while True:
            used[k] = True
            w = E[k][1] if E[k][0] == v else E[k][0]
            path.append(w)
            nk = partner.get((w, k))
            if nk is None or used[nk]:
                return path
            v, k = w, nk
    # start at ends (edges with no partner at one side), then what is left is closed
    for k in range(len(E)):
        if used[k]:
            continue
        for v in E[k]:
            if (v, k) not in partner:
                out.append((follow(v, k), False))
                break
    for k in range(len(E)):
        if not used[k]:
            path = follow(E[k][0], k)
            out.append((path[:-1], True) if path[0] == path[-1] else (path, False))
    return out


# ---- 2. collinear ----------------------------------------------------------------------------------------------------

def _dp(P, tol, segment=False):
    """Indices kept by Douglas-Peucker over P (N,2): every dropped point is within tol of the kept chord's line over it
    (of the chord itself with `segment`, so a point past the chord's end is not dropped)."""
    keep = np.zeros(len(P), bool)
    keep[[0, -1]] = True
    stack = [(0, len(P) - 1)]
    while stack:
        i, j = stack.pop()
        if j <= i + 1:
            continue
        a, b = P[i], P[j]
        d = b - a
        L = np.hypot(*d)
        q = P[i + 1:j] - a
        if segment and L > 1e-12:
            t = np.clip((q @ d) / L ** 2, 0, 1)
            dist = np.hypot(*(q - t[:, None] * d).T)
        else:
            dist = np.abs(q[:, 0] * d[1] - q[:, 1] * d[0]) / L if L > 1e-12 else np.hypot(q[:, 0], q[:, 1])
        k = int(np.argmax(dist))
        if dist[k] > tol:
            keep[i + 1 + k] = True
            stack += [(i, i + 1 + k), (i + 1 + k, j)]
    return np.flatnonzero(keep)


def collinear(lines, tol=COLLINEAR, segment=False):
    out = []
    for ln in lines:
        P = ln.pts
        if ln.closed:
            far = int(np.argmax(np.linalg.norm(P[:, :2] - P[0, :2], axis=1)))
            R = np.vstack([P, P[:1]])
            k1 = _dp(R[:far + 1, :2], tol, segment)
            k2 = _dp(R[far:, :2], tol, segment) + far
            keep = np.unique(np.r_[k1, k2]) % len(P)
            keep = np.unique(keep)
            # the seam point (index 0) also goes when it is on the line of its neighbours
            if len(keep) > 3:
                a, b, c = P[keep[-1], :2], P[keep[0], :2], P[keep[1], :2]
                d = c - a
                if abs((b - a)[0] * d[1] - (b - a)[1] * d[0]) / max(np.hypot(*d), 1e-12) <= tol:
                    keep = keep[1:]
            if len(keep) >= 3:
                out.append(Line(P[keep], True))
        else:
            out.append(Line(P[_dp(P[:, :2], tol, segment)], False))
    return out


# ---- 2b. columns ------------------------------------------------------------------------------------------------------

def _line_x(a0, a1, b0, b1):
    """Intersection of lines a0-a1 and b0-b1 (2D), as (point, t along a beyond a1, u along b before b0) or None."""
    r, q = a1 - a0, b1 - b0
    den = r[0] * q[1] - r[1] * q[0]
    if abs(den) < 1e-12:
        return None
    w = b0 - a0
    t = (w[0] * q[1] - w[1] * q[0]) / den
    u = (w[0] * r[1] - w[1] * r[0]) / den
    return a0 + t * r, t, u


def _off(det, path):
    """Largest distance of the detour's points from the replacement path."""
    g = shapely.LineString(path)
    return max(g.distance(shapely.Point(p)) for p in det)


def _solid(path, chord, is_floor, h):
    """True when the area between a detour and its replacement holds no floor at height h (a column, not a niche)."""
    poly = shapely.Polygon(np.vstack([path, chord[::-1]])).buffer(0)
    if poly.is_empty or poly.area < 1.0:
        return poly.is_empty
    p = poly.representative_point()
    return not is_floor(np.array([[p.x, p.y]]), np.array([h]))[0]


def _column_starts(P, closed, path_max, turn):
    """The vertices after which a column's detour may start (_column_at's first tests, with a little to spare): within
    `path_max` px of path the line goes on nearly as it came, or at a corner of 90 +- `turn` degrees."""
    n = len(P)
    D = np.roll(P[:, :2], -1, axis=0) - P[:, :2]                             # segment k: from point k to the next
    L = np.hypot(D[:, 0], D[:, 1])
    at = np.r_[0.0, np.cumsum(np.r_[L, L])]
    i = np.arange(n) if closed else np.arange(1, n - 2)
    out = np.zeros(n, bool)
    for step in range(2, n - 1):
        i = i[at[i + step] - at[i + 1] <= path_max + 1e-6]      # the detour's first side is not counted there either
        if not closed:
            i = i[i + step < n - 1]
        if not len(i):
            break
        a, b = D[i - 1], D[(i + step) % n]
        ang = np.degrees(np.arccos(np.clip((a * b).sum(1) / np.maximum(L[i - 1] * L[(i + step) % n], 1e-300), -1, 1)))
        hit = (ang <= 3.0 + 1e-6) | (np.abs(ang - 90) <= turn + 1e-6)
        out[i[hit]] = True
        i = i[~hit]
    return out


def _column_at(P, i, closed, is_floor, deep, path_max, turn):
    """(new points, 'flat' or 'corner') when a column detour starts after vertex i, else None."""
    n = len(P)
    acc = 0.0
    a0, a1 = P[(i - 1) % n, :2], P[i, :2]
    da = a1 - a0
    la = np.hypot(*da)
    if la < 1e-9:
        return None
    for j in range(i + 2, i + n - 1 if closed else n - 1):
        J = j % n
        acc += np.hypot(*(P[J, :2] - P[(J - 1) % n, :2]))
        if acc > path_max:
            return None
        b0, b1 = P[J, :2], P[(J + 1) % n, :2]
        db = b1 - b0
        lb = np.hypot(*db)
        if lb < 1e-9:
            continue
        ang = np.degrees(np.arccos(np.clip(np.dot(da, db) / la / lb, -1, 1)))
        ks = [k % n for k in range(i, j + 1)]
        det, h = P[ks, :2], float(np.median(P[ks, 2]))
        drop = set(ks[1:-1])
        if ang <= 3.0:                                   # flatten: the walls either side are one straight line
            d = da / la
            off = abs((b0 - a1)[0] * d[1] - (b0 - a1)[1] * d[0])
            if off > 0.5 or np.dot(b0 - a1, d) <= 0:
                continue
            dev = np.abs((det - a1) @ np.array([d[1], -d[0]])).max()
            if dev > deep or dev <= 0.5:
                continue
            if not _solid(det, np.array([a1, b0]), is_floor, h):
                continue
            return P[[k for k in range(n) if k not in drop]], 'flat'
        if abs(ang - 90) <= turn:                        # a corner: run both walls on to their meeting point
            x = _line_x(a0, a1, b1, b0)
            if x is None:
                continue
            X, t, u = x
            if t < 1 - 1e-9 or u < 1 - 1e-9 or np.hypot(*(X - a1)) > deep or np.hypot(*(X - b0)) > deep:
                continue
            if _off(det, np.array([a1, X, b0])) <= 0.5:
                continue
            if not _solid(det, np.array([a1, X, b0]), is_floor, h):
                continue
            rows = []
            for k in range(n):
                if k not in drop:
                    rows.append(P[k])
                if k == i:
                    rows.append(np.r_[X, h])
            return np.array(rows), 'corner'
    return None


def columns(lines, is_floor, deep=COLUMN_DEEP, path_max=COLUMN_PATH, turn=COLUMN_TURN):
    """Flatten columns along walls and square columns in corners (see the module notes). is_floor(points px (K,2),
    h (K,)) -> mask. Returns (lines, flattened, cornered)."""
    flat = corner = 0
    out = []
    for ln in lines:
        P = ln.pts
        i = 0 if ln.closed else 1
        starts = None
        while len(P) >= 4 and i < (len(P) if ln.closed else len(P) - 2):
            if starts is None:
                starts = _column_starts(P, ln.closed, path_max, turn)
            r = _column_at(P, i, ln.closed, is_floor, deep, path_max, turn) if starts[i] else None
            if r is None:
                i += 1
                continue
            P, kind = r
            starts = None
            flat += kind == 'flat'
            corner += kind == 'corner'
        out.append(Line(P, ln.closed))
    # columns that are lines of their own: both ends on other lines, short, round solid ground
    geoms = [shapely.LineString(ln.ring()[:, :2]) for ln in out]
    tree = shapely.STRtree(geoms)
    keep = []
    for i, ln in enumerate(out):
        if ln.closed or ln.length() > path_max:
            keep.append(ln)
            continue
        e0, e1 = ln.pts[0, :2], ln.pts[-1, :2]
        on = [any(j != i for j in tree.query(shapely.Point(e), predicate='dwithin', distance=1.0)) for e in (e0, e1)]
        chord = np.array([e0, e1])
        d = e1 - e0
        L = np.hypot(*d)
        dev = np.abs((ln.pts[:, :2] - e0) @ np.array([d[1], -d[0]]) / max(L, 1e-9))
        if all(on) and dev.max() <= deep and _solid(ln.pts[:, :2], chord, is_floor, float(np.median(ln.pts[:, 2]))):
            flat += 1
            continue
        keep.append(ln)
    return keep, flat, corner


# ---- helpers ---------------------------------------------------------------------------------------------------------

def _samples(ln, step=1.0):
    """(points (K,3), arc length (K,), direction (K,2)) along a line every `step` px, the vertices included."""
    R = ln.ring()
    d = np.diff(R, axis=0)
    L = np.hypot(d[:, 0], d[:, 1])
    n = np.maximum(1, np.ceil(L / step).astype(int))
    first = np.cumsum(n) - n
    k = np.repeat(np.arange(len(n)), n)
    t = (np.arange(len(k)) - first[k]) / n[k]
    dirs = (d[:, :2] / np.maximum(L, 1e-12)[:, None])[np.r_[k, k[-1:]]]
    acc = np.r_[0.0, np.cumsum(L)]
    return np.vstack([R[k] + t[:, None] * d[k], R[-1:]]), np.r_[acc[k] + t * L[k], acc[-1]], dirs


def _cut(ln, s0, s1):
    """The piece of a line between arc lengths s0 < s1 (open), points on the line itself."""
    R = ln.ring()
    seg = np.linalg.norm(np.diff(R[:, :2], axis=0), axis=1)
    cum = np.r_[0, np.cumsum(seg)]

    def at(s):
        i = min(int(np.searchsorted(cum, s, 'right') - 1), len(seg) - 1)
        t = (s - cum[i]) / seg[i] if seg[i] > 0 else 0.0
        return R[i] + t * (R[i + 1] - R[i])
    inner = R[(cum > s0) & (cum < s1)]
    return np.vstack([at(s0), inner, at(s1)])


def _pieces(ln, drop_s, total):
    """Open lines that remain after dropping the arc-length intervals in drop_s (sorted, merged)."""
    keep, cur = [], 0.0
    for a, b in drop_s:
        if a > cur:
            keep.append((cur, a))
        cur = max(cur, b)
    if cur < total:
        keep.append((cur, total))
    out = []
    if ln.closed and keep and drop_s and keep[0][0] == 0.0 and keep[-1][1] == total and len(keep) > 1:
        # a closed line's piece across its seam is one piece
        first, last = keep.pop(0), keep.pop()
        a = _cut(ln, last[0], total)
        b = _cut(ln, 0.0, first[1])
        out.append(Line(np.vstack([a, b[1:]]), False))
    for a, b in keep:
        if b - a >= MIN_PIECE:
            out.append(Line(_cut(ln, a, b), False))
    return [x for x in out if x.length() >= MIN_PIECE]


def _runs(mask, s):
    """Arc-length intervals where mask holds over consecutive samples."""
    out = []
    i = 0
    while i < len(mask):
        if mask[i]:
            j = i
            while j + 1 < len(mask) and mask[j + 1]:
                j += 1
            out.append((s[max(i - 1, 0)] if i > 0 else s[0], s[min(j + 1, len(s) - 1)]))
            i = j + 1
        else:
            i += 1
    return out


def _segments(lines):
    """(shapely segments, owner line index, segment 3D ends a, b)."""
    A, B, own = [], [], []
    for i, ln in enumerate(lines):
        R = ln.ring()
        A.append(R[:-1])
        B.append(R[1:])
        own.append(np.full(len(R) - 1, i))
    A, B, own = np.vstack(A), np.vstack(B), np.concatenate(own)
    return shapely.linestrings(np.stack([A[:, :2], B[:, :2]], 1)), own, A, B


# ---- 3. duplicates ---------------------------------------------------------------------------------------------------

def duplicates(lines, is_floor, probe, min_win, beside=BESIDE, reach=None):
    """Where two lines run side by side, drop one's piece there: the one that does not face floor. Each line of a pair
    is probed `probe` px off on its side away from the other. The shorter goes, unless the two are the faces of one
    wall (no floor between them) and the shorter faces floor (floor at its own height in at least half the probes: the
    face to the street) while the longer does not (its back, or the rim beyond it), and it is at least `min_win` px
    long. With floor between (a kerb in front of a wall) the shorter always goes. A line that folds back beside itself
    gives up one of the two places. A dropped piece leaves a gap of at least GAP px.
    is_floor(points px (K,2), h (K,)) -> mask. reach: how near counts as side by side (default `beside`).
    Returns (lines, lines cut)."""
    if len(lines) < 2:
        return lines, 0
    lens = np.array([ln.length() for ln in lines])
    segs, own, A, B = _segments(lines)
    seg_len = np.linalg.norm((B - A)[:, :2], axis=1)
    first = np.r_[0, np.flatnonzero(np.diff(own)) + 1]
    start = np.cumsum(seg_len) - seg_len
    seg_s = start - np.repeat(start[first], np.diff(np.r_[first, len(own)]))      # arc length along its own line
    tree = shapely.STRtree(segs)
    cos_par = np.cos(np.radians(PARALLEL_DEG))
    samp = [_samples(ln) for ln in lines]
    # every line's samples at once: per side-by-side pair the sample, the partner line, away unit vector, midpoint, foot arc
    P, s, D = (np.concatenate(x) for x in zip(*samp))
    count = np.array([len(x[1]) for x in samp])
    base = np.cumsum(count) - count
    me = np.repeat(np.arange(len(lines)), count)
    closed = np.array([ln.closed for ln in lines])
    si, sj = tree.query(shapely.points(P[:, :2]), predicate='dwithin', distance=beside if reach is None else reach)
    i, o = me[si], own[sj]
    d = (B[sj] - A[sj])[:, :2]
    L = np.maximum(np.linalg.norm(d, axis=1), 1e-12)
    t = np.clip(np.einsum('ij,ij->i', P[si, :2] - A[sj, :2], d) / L ** 2, 0, 1)
    # a line folding back beside itself pairs with itself where the way round along it is more than BESIDE and
    # more than twice the way across (along a straight run the two are equal); its later part gives way
    ds = s[si] - (seg_s[sj] + t * L)
    ds = np.where(closed[i] & (np.abs(ds) > lens[i] / 2), ds - np.sign(ds) * lens[i], ds)
    foot = A[sj, :2] + t[:, None] * d
    across = np.linalg.norm(P[si, :2] - foot, axis=1)
    m = (o != i) | ((ds > beside) & (ds > 2 * across))
    m &= np.abs(np.einsum('ij,ij->i', D[si], d)) / L >= cos_par
    si, i, o, foot, ds = si[m], i[m], o[m], foot[m], ds[m]
    away = P[si, :2] - foot
    al = np.linalg.norm(away, axis=1)
    away = np.where(al[:, None] > 1e-6, away / np.maximum(al, 1e-12)[:, None], 0.0)
    # how well each line faces floor against each partner
    f = is_floor(P[si, :2] + away * probe, P[si, 2]) & (np.abs(away).sum(1) > 0) if len(si) else np.zeros(0, bool)
    between = is_floor((P[si, :2] + foot) / 2, P[si, 2]) if len(si) else f
    pair, inv, cnt = np.unique(i * len(lines) + o, return_inverse=True, return_counts=True)
    keys = [(int(k // len(lines)), int(k % len(lines))) for k in pair]
    face = dict(zip(keys, (np.bincount(inv, f, len(pair)) / cnt).tolist()))
    solid = dict(zip(keys, (1 - np.bincount(inv, between, len(pair)) / cnt).tolist()))
    ends = np.searchsorted(i, np.arange(len(lines) + 1))
    foot_s = s[si] - ds         # once, not per line: the slices below keep the whole array
    near = {int(k): (si[ends[k]:ends[k + 1]] - base[k], o[ends[k]:ends[k + 1]],
                     foot_s[ends[k]:ends[k + 1]]) for k in np.unique(i)}

    def loses(i, j):
        short, long_ = (i, j) if (lens[i], -i) < (lens[j], -j) else (j, i)
        flip = (solid.get((short, long_), 0.0) >= 0.5 and lens[short] >= min_win
                and face.get((short, long_), 0.0) >= 0.5 > face.get((long_, short), 0.0))
        if (j, i) not in face:    # j does not run beside i where i runs beside j: only i can give way
            return True
        return (i == short) != flip
    out, cut, gone = [], 0, []
    for i, ln in enumerate(lines):
        if i not in near:
            out.append(ln)
            continue
        si, o, foot_s = near[i]
        P, s, _ = samp[i]
        shadow = np.zeros(len(P), bool)
        for j in np.unique(o):
            if j != i:
                if loses(i, j):
                    shadow[si[o == j]] = True
            else:
                # a line folding back beside itself: of the two places (a before b along it), an open line gives up
                # a when a is nearer its start than b is to its end (a stub's leftover is then too short to keep, so
                # there is no gap to rejoin), else b; a closed line gives up b
                a, b = foot_s[o == i], si[o == i]
                head = (a < s[-1] - s[b]) & (not ln.closed)
                shadow[b[~head]] = True
                shadow[np.abs(s[None, :] - a[head, None]).argmin(1)] = True
        if not shadow.any():
            out.append(ln)
            continue
        cut += 1
        # a gap no wider than JOIN would be closed again by joins, bringing the piece back
        runs = [(max(0.0, min(a, (a + b - GAP) / 2)), min(s[-1], max(b, (a + b + GAP) / 2))) for a, b in _runs(shadow, s)]
        out += _pieces(ln, runs, s[-1])
        gone += [(ln, a, b) for a, b in runs]
    return out + _orphans(out, gone, beside), cut


def _orphans(kept, gone, beside):
    """The cut stretches, (line, from, to), that no line kept runs near (2 * beside px): of three lines or more side by
    side each can give way to the next, all round, and the wall would be gone. The longest of them comes back."""
    back = []
    tree = shapely.STRtree([shapely.LineString(x.ring()[:, :2]) for x in kept])
    for ln, a, b in sorted(gone, key=lambda g: g[1] - g[2]):
        P, s, _ = _samples(ln)
        k = np.flatnonzero((s >= a) & (s <= b))
        if b - a < 4 * beside or not len(k):
            continue
        q = shapely.points(P[k, :2])
        bare = np.ones(len(k), bool)
        bare[tree.query(q, predicate='dwithin', distance=2 * beside)[0]] = False
        for x in back:
            bare &= ~shapely.dwithin(q, shapely.LineString(x.ring()[:, :2]), 2 * beside)
        mask = np.zeros(len(P), bool)
        mask[k[bare]] = True
        for u, v in _runs(mask, s) if bare.any() else ():
            if v - u >= 4 * beside:
                back += _pieces(ln, [(0.0, u), (v, s[-1])], s[-1])
    return back


# ---- 4. crossings ----------------------------------------------------------------------------------------------------

def crossings(lines, level_dh=LEVEL_DH):
    """[(i, j, point (3,) on i, s_i, s_j)]: proper crossings of lines i < j on one level. Touching ends do not count."""
    if len(lines) < 2:
        return []
    segs, own, A, B = _segments(lines)
    cum = {}
    for i, ln in enumerate(lines):
        R = ln.ring()
        cum[i] = np.r_[0, np.cumsum(np.linalg.norm(np.diff(R[:, :2], axis=0), axis=1))]
    first = np.r_[0, np.flatnonzero(np.diff(own)) + 1]
    seg_k = np.arange(len(own)) - first[np.searchsorted(first, np.arange(len(own)), 'right') - 1]
    tree = shapely.STRtree(segs)
    a, b = tree.query(segs, predicate='intersects')
    m = own[a] < own[b]
    a, b = a[m], b[m]
    p, r = A[a, :2], (B[a] - A[a])[:, :2]
    q, s = A[b, :2], (B[b] - A[b])[:, :2]
    den = r[:, 0] * s[:, 1] - r[:, 1] * s[:, 0]
    ok = np.abs(den) > 1e-12
    qp = q - p
    t = np.where(ok, (qp[:, 0] * s[:, 1] - qp[:, 1] * s[:, 0]) / np.where(ok, den, 1), -1)
    u = np.where(ok, (qp[:, 0] * r[:, 1] - qp[:, 1] * r[:, 0]) / np.where(ok, den, 1), -1)
    out = []
    eps = 1e-3                    # px: an end this close past the other line still touches it (the SVG's 4 decimals)
    for k in np.flatnonzero(ok & (t >= 0) & (t <= 1) & (u >= 0) & (u <= 1)):
        i, j = own[a[k]], own[b[k]]
        Pi = A[a[k]] + t[k] * (B[a[k]] - A[a[k]])
        Pj = A[b[k]] + u[k] * (B[b[k]] - A[b[k]])
        if abs(Pi[2] - Pj[2]) > level_dh:
            continue
        si = cum[i][seg_k[a[k]]] + t[k] * np.linalg.norm(r[k])
        sj = cum[j][seg_k[b[k]]] + u[k] * np.linalg.norm(s[k])
        # an end of either line on the other is a touch, not a crossing
        end_i = not lines[i].closed and (si <= eps or si >= cum[i][-1] - eps)
        end_j = not lines[j].closed and (sj <= eps or sj >= cum[j][-1] - eps)
        if end_i or end_j:
            continue
        # a shared vertex of consecutive segments appears twice: keep one
        out.append((i, j, Pi, si, sj))
    seen, uniq = set(), []
    for c in out:
        key = (c[0], c[1], round(c[3], 6), round(c[4], 6))
        if key not in seen:
            seen.add(key)
            uniq.append(c)
    return uniq


def uncross(lines):
    """Drop pieces until no two lines on one level cross. Returns (lines, pieces dropped)."""
    dropped = 0
    for _ in range(100):
        cs = crossings(lines)
        if not cs:
            break
        lens = [ln.length() for ln in lines]
        best = {}
        for i, j, _, si, sj in cs:
            for k, s in ((i, si), (j, sj)):
                cost = lens[k] if lines[k].closed else min(s, lens[k] - s)
                if k not in best or cost < best[k][0]:
                    best[k] = (cost, s)
        # per crossing, the cheaper side; one change per line per round
        chosen = {}
        for i, j, _, si, sj in sorted(cs, key=lambda c: min(best[c[0]][0], best[c[1]][0])):
            ci = lens[i] if lines[i].closed else min(si, lens[i] - si)
            cj = lens[j] if lines[j].closed else min(sj, lens[j] - sj)
            k, s, c = (i, si, ci) if ci <= cj else (j, sj, cj)
            if i in chosen or j in chosen:
                continue
            chosen[k] = s
        new = []
        for k, ln in enumerate(lines):
            if k not in chosen:
                new.append(ln)
                continue
            dropped += 1
            s, L = chosen[k], lens[k]
            if ln.closed:
                continue
            new += _pieces(ln, [(0.0, s)] if s < L - s else [(s, L)], L)
        lines = new
    return lines, dropped


# ---- 5. joins --------------------------------------------------------------------------------------------------------

def joins(lines, join=JOIN, level_dh=LEVEL_DH):
    """Join line ends closer than `join` px into one shared, averaged point. Returns (lines, joins made)."""
    made = 0
    while True:
        ends, who = [], []
        for i, ln in enumerate(lines):
            if not ln.closed:
                ends += [ln.pts[0], ln.pts[-1]]
                who += [(i, 0), (i, -1)]
        if len(ends) < 2:
            return lines, made
        E = np.array(ends)
        pr = cKDTree(E[:, :2]).query_pairs(join, output_type='ndarray')
        if not len(pr):
            return lines, made

        def bend(k, side):
            i, e = who[k]
            P = lines[i].pts
            d = P[1, :2] - P[0, :2] if e == 0 else P[-2, :2] - P[-1, :2]       # pointing into the line
            return d / max(np.hypot(*d), 1e-12)
        cand = []
        for a, b in pr:
            if abs(E[a, 2] - E[b, 2]) > level_dh:
                continue
            if who[a][0] == who[b][0] and len(lines[who[a][0]].pts) < 3:
                continue
            straight = -float(np.dot(bend(a, 0), bend(b, 0)))      # 1 when the two go straight on through the joint
            cand.append((float(np.hypot(*(E[a, :2] - E[b, :2]))) - 0.01 * straight, a, b))
        if not cand:
            return lines, made
        cand.sort()
        used_line, used_end = set(), set()
        merged = []
        for _, a, b in cand:
            (i, ei), (j, ej) = who[a], who[b]
            if a in used_end or b in used_end or i in used_line or j in used_line:
                continue
            used_end |= {a, b}
            used_line |= {i, j}
            merged.append((i, ei, j, ej))
        new = [ln for k, ln in enumerate(lines) if k not in used_line]
        for i, ei, j, ej in merged:
            P = (lines[i].pts[ei] + lines[j].pts[ej]) / 2
            made += 1
            if i == j:
                Q = lines[i].pts.copy()
                Q[0] = P
                new.append(Line(Q[:-1], True))
                continue
            Pi = lines[i].pts if ei == -1 else lines[i].pts[::-1]
            Pj = lines[j].pts if ej == 0 else lines[j].pts[::-1]
            new.append(Line(np.vstack([Pi[:-1], [P], Pj[1:]]), False))
        lines = new


# ---- 6. corners ------------------------------------------------------------------------------------------------------

def _angle(a, p, b):
    u, v = a[:2] - p[:2], b[:2] - p[:2]
    c = np.dot(u, v) / max(np.linalg.norm(u) * np.linalg.norm(v), 1e-12)
    return float(np.degrees(np.arccos(np.clip(c, -1, 1))))


def _solve(P, act, closed):
    """Move the corners `act` (vertex indices) of P (N,2) so each is exactly 90 degrees: Gauss-Newton with
    least-norm steps on f_k = (a - p).(b - p) = 0. None when it does not converge."""
    n = len(P)
    X = P.copy()
    col = {k: i for i, k in enumerate(act)}
    for _ in range(50):
        f = np.empty(len(act))
        J = np.zeros((len(act), 2 * len(act)))
        for r, k in enumerate(act):
            ia, ib = (k - 1) % n, (k + 1) % n
            pa, pb, pp = X[ia], X[ib], X[k]
            f[r] = np.dot(pa - pp, pb - pp)
            J[r, 2 * col[k]:2 * col[k] + 2] = 2 * pp - pa - pb
            if ia in col:
                J[r, 2 * col[ia]:2 * col[ia] + 2] += pb - pp
            if ib in col:
                J[r, 2 * col[ib]:2 * col[ib] + 2] += pa - pp
        scale = np.array([np.linalg.norm(X[(k - 1) % n] - X[k]) * np.linalg.norm(X[(k + 1) % n] - X[k]) for k in act])
        if np.all(np.abs(f) / np.maximum(scale, 1e-12) < 1e-12):
            return X
        step = J.T @ np.linalg.lstsq(J @ J.T, f, rcond=None)[0]
        for k, i in col.items():
            X[k] -= step[2 * i:2 * i + 2]
    return None


def square(lines, move=SQUARE_MOVE, window=SQUARE_WINDOW):
    """Square near-90 corners by moving each corner point alone, the least distance; corners side by side are solved
    together. A corner that would move more than `move` px stays as it is.
    Returns (lines, squared corner points (x, y), refused count)."""
    squared, refused = [], 0
    out = []
    for ln in lines:
        P = ln.pts.copy()
        n = len(P)
        idx = range(n) if ln.closed else range(1, n - 1)
        act = [k for k in idx if abs(_angle(P[k - 1], P[k], P[(k + 1) % n]) - 90) <= window]
        while act:
            X = _solve(P[:, :2], act, ln.closed)
            if X is None:                  # no exact solution near: give up the corner that needs the widest turn
                act.remove(max(act, key=lambda k: abs(_angle(P[k - 1], P[k], P[(k + 1) % n]) - 90)))
                refused += 1
                continue
            moved = np.linalg.norm(X - P[:, :2], axis=1)
            if moved[act].max() <= move:
                P[:, :2] = X
                break
            act.remove(max(act, key=lambda k: moved[k]))
            refused += 1
        squared += [tuple(P[k, :2]) for k in act]
        out.append(Line(P, ln.closed))
    return out, squared, refused


# ---- 7. tidy ---------------------------------------------------------------------------------------------------------

TEE = 1.0             # px: a free end this close to another line on its level ends on it (a T): step 4's cuts end
                      # exactly on the other line, and a round's collinear step can take the point there away again
CORNER_TURN = 20.0    # degrees: neighbours of a short segment turning less than this are a jog or a curve, not a corner


def _key(p):
    return (round(float(p[0]), 6), round(float(p[1]), 6))


def _tees(lines, level_dh=LEVEL_DH):
    """A free end within TEE px of another line on its level is put on it, at the nearest point, and that point
    becomes a point of both lines (a vertex of the other line when it is within TEE of one), so the two keep touching
    through rounding. In place; returns how many ends were put on a line."""
    if len(lines) < 2:
        return 0
    use = {}
    for ln in lines:
        for p in ln.pts:
            use[_key(p)] = use.get(_key(p), 0) + 1
    made = 0
    tree = None                                              # of all segments, until an end is moved
    for i in range(len(lines)):
        if lines[i].closed:
            continue
        for e in (0, -1):
            P = lines[i].pts
            if use[_key(P[e])] > 1:                          # already a point of another line (or of its own)
                continue
            if tree is None:
                segs, own, A, B = _segments(lines)
                first = np.r_[0, np.flatnonzero(np.diff(own)) + 1]
                tree = shapely.STRtree(segs)
            best = None
            for sj in tree.query(shapely.Point(P[e, :2]), predicate='dwithin', distance=TEE):
                j = own[sj]
                if j == i:
                    continue
                d = (B[sj] - A[sj])[:2]
                t = float(np.clip(np.dot(P[e, :2] - A[sj, :2], d) / max(np.dot(d, d), 1e-12), 0, 1))
                foot = A[sj] + t * (B[sj] - A[sj])
                dist = float(np.hypot(*(foot[:2] - P[e, :2])))
                if abs(foot[2] - P[e, 2]) <= level_dh and dist <= TEE and (best is None or dist < best[0]):
                    best = (dist, j, sj - first[j], t, foot)
            if best is None:
                continue
            _, j, k, t, foot = best
            Q = lines[j].ring()
            L = np.hypot(*(Q[k + 1, :2] - Q[k, :2]))
            if t * L <= TEE:
                foot = Q[k]
            elif (1 - t) * L <= TEE:
                foot = Q[k + 1]
            else:
                R = np.insert(Q, k + 1, foot, 0)
                lines[j] = Line(R[:-1] if lines[j].closed else R, lines[j].closed, lines[j].h)
            P = P.copy()
            P[e, :2] = foot[:2]
            lines[i] = Line(P, False, lines[i].h)
            use[_key(foot)] = use.get(_key(foot), 0) + 2
            made += 1
            tree = None
    return made


def _dp_pinned(P, tol, pinned):
    """Douglas-Peucker over an open chain P, keeping the pinned indices (and both ends)."""
    cuts = sorted({0, len(P) - 1} | set(int(k) for k in pinned))
    keep = []
    for a, b in zip(cuts[:-1], cuts[1:]):
        keep += list(_dp(P[a:b + 1, :2], tol, True)[:-1] + a)
    return np.array(keep + [len(P) - 1])


def _corners(P, closed, shared, counts):
    """Step 7a's clipped corners: a segment under STUB px between two that turn becomes their meeting point."""
    k = 0
    while len(P) >= 4 and k < len(P):
        n = len(P)
        i, j = k, (k + 1) % n
        k += 1
        if not closed and (i < 1 or j > n - 2):
            continue
        a0, a1, b0, b1 = P[(i - 1) % n, :2], P[i, :2], P[j, :2], P[(j + 1) % n, :2]
        if np.hypot(*(b0 - a1)) >= STUB or shared[i] or shared[j]:
            continue
        da, db = a1 - a0, b1 - b0
        c = np.dot(da, db) / max(np.hypot(*da) * np.hypot(*db), 1e-12)
        x = _line_x(a0, a1, b0, b1)
        if np.degrees(np.arccos(np.clip(c, -1, 1))) < CORNER_TURN or x is None:
            continue
        X = x[0]
        if np.hypot(*(X - a1)) > JOG or np.hypot(*(X - b0)) > JOG:
            continue
        P = P.copy()
        P[i] = np.r_[X, (P[i, 2] + P[j, 2]) / 2]
        P, shared = np.delete(P, j, 0), np.delete(shared, j)
        counts['corners'] += 1
        k = i
    return P, shared


def _straighten(P, closed, shared, counts):
    """One line's points after step 7a. shared[k]: point k is also a point of another line (it stays put)."""
    if not closed and not shared.any() and Line(P).length() < STUB:
        return P[:0]                                         # a stub on its own
    # end stubs: the end goes back over segments while they stay within STUB px of where it was
    if not closed:
        for side in (0, 1):
            Q = P if side == 0 else P[::-1]
            S = shared if side == 0 else shared[::-1]
            k = 0
            while k + 2 < len(Q) and not S[k] and np.hypot(*(Q[k + 1, :2] - Q[0, :2])) < STUB:
                k += 1
            if k:
                counts['stubs'] += 1
                Q, S = Q[k:], S[k:]
            P, shared = (Q, S) if side == 0 else (Q[::-1], S[::-1])
    P, shared = _corners(P, closed, shared, counts)
    # Douglas-Peucker at JOG, shared points pinned
    if closed:
        if len(P) < 3:
            return P
        if shared.any():
            r = int(np.flatnonzero(shared)[0])
            R = np.vstack([np.roll(P, -r, 0), np.roll(P, -r, 0)[:1]])
            S = np.r_[np.roll(shared, -r), True]
            keep = _dp_pinned(R, JOG, np.flatnonzero(S))[:-1]
            P, shared = R[keep], S[keep]
        else:
            c = collinear([Line(P, True)], JOG, True)
            if not c:
                return P[:0]
            P = c[0].pts
            shared = np.zeros(len(P), bool)
    else:
        keep = _dp_pinned(P, JOG, np.flatnonzero(shared))
        P, shared = P[keep], shared[keep]
    P, shared = _jogs(P, closed, shared, counts)
    return _corners(P, closed, shared, counts)[0]


def _seg_dist(q, a, b):
    """Distances of points q (N,2) from the segment a-b."""
    d = b - a
    L2 = float(np.dot(d, d))
    t = np.clip(((q - a) @ d) / L2, 0, 1) if L2 > 1e-12 else np.zeros(len(q))
    return np.hypot(*(q - a - t[:, None] * d).T)


def _simple(P, closed):
    """Whether the line touches itself nowhere (but where a closed one closes)."""
    return shapely.LineString(Line(P, closed).ring()[:, :2]).is_simple


def _staircases(P, closed, shared, counts):
    """Step 7a's staircases: runs of 2 or more segments under STEP px become the segment between their ends, unless
    that segment would cross the line."""
    simple = len(P) > 1 and _simple(P, closed)
    n = len(P)
    m = n if closed else n - 1
    if m < 2:
        return P, shared
    short = np.array([np.hypot(*(P[(i + 1) % n, :2] - P[i, :2])) < STEP for i in range(m)])
    if short.all():
        return P, shared
    start = int(np.flatnonzero(~short)[0]) if closed else 0       # a closed line: read from a long segment on
    drop, i = set(), 0
    while i < m:
        s = (start + i) % m
        if not short[s]:
            i += 1
            continue
        k = 0
        while i + k < m and short[(start + i + k) % m]:
            k += 1
        inner = [(s + t) % n for t in range(1, k)]
        if k >= 2 and not shared[inner].any():
            a, b = P[s, :2], P[(s + k) % n, :2]
            if _seg_dist(P[inner, :2], a, b).max() <= STEP_DEEP and not (
                    simple and not _simple(P[[t for t in range(n) if t not in drop and t not in inner]], closed)):
                drop.update(inner)
                counts['jogs'] += 1
        i += k
    if not drop:
        return P, shared
    keep = [k for k in range(n) if k not in drop]
    return P[keep], shared[keep]


def _jogs(P, closed, shared, counts):
    """Step 7a's tiny jogs (see the module notes): staircases, then steps between parallel runs. A line that does not
    cross itself never does after them: such a move is left out."""
    was = shapely.LineString(Line(P, closed).ring()[:, :2])     # no jog may take the line further than STEP from this
    P, shared = _staircases(P, closed, shared, counts)
    k = 0
    while k < len(P):
        n = len(P)
        if n < (5 if closed else 4):
            break
        h, i, j, l = (k - 1) % n, k, (k + 1) % n, (k + 2) % n
        k += 1
        if not closed and (h != i - 1 or l != j + 1 or l >= n):
            continue
        if np.hypot(*(P[j, :2] - P[i, :2])) >= STEP or shared[i] or shared[j]:
            continue
        u, w = P[i, :2] - P[h, :2], P[l, :2] - P[j, :2]
        lu, lw = np.hypot(*u), np.hypot(*w)
        if lu < 1e-9 or lw < 1e-9 or np.dot(u, w) / (lu * lw) < np.cos(np.radians(STEP_DEG)):
            continue
        # move the shorter run (its two points) onto the longer run's line, if no point moves more than STEP
        for move, onto in (((j, l), (h, i)), ((h, i), (j, l))) if lw <= lu else (((h, i), (j, l)), ((j, l), (h, i))):
            if shared[list(move)].any():
                continue
            a, b = P[onto[0], :2], P[onto[1], :2]
            d = (b - a) / np.hypot(*(b - a))
            Q = P[list(move), :2]
            foot = a + ((Q - a) @ d)[:, None] * d
            if np.hypot(*(Q - foot).T).max() > STEP:
                continue
            R = P.copy()
            R[list(move), :2] = foot
            keep = [t for t in range(n) if t not in (i, j)]
            if shapely.hausdorff_distance(was, shapely.LineString(Line(R[keep], closed).ring()[:, :2])) > STEP:
                continue
            if was.is_simple and not _simple(R[keep], closed):
                continue
            P, shared = R[keep], shared[keep]
            counts['jogs'] += 1
            k = max(0, k - 3)
            break
    return P, shared


def _round(lines):
    """Every point to a whole pixel (step 7b), in place. One point stays one point; near-upright and near-level
    segments keep their ends on one column or row."""
    ids, xy = {}, []
    idx = []
    for ln in lines:
        row = []
        for p in ln.pts:
            k = _key(p)
            if k not in ids:
                ids[k] = len(xy)
                xy.append(p[:2])
            row.append(ids[k])
        idx.append(np.array(row, int))
    xy = np.array(xy).reshape(-1, 2)
    out = np.floor(xy + 0.5)
    for ax in (0, 1):                                        # ax 0: upright segments share x; 1: level ones share y
        par = list(range(len(xy)))

        def find(a):
            while par[a] != a:
                par[a] = par[par[a]]
                a = par[a]
            return a
        for ln, row in zip(lines, idx):
            ring = np.r_[row, row[:1]] if ln.closed else row
            for a, b in zip(ring[:-1], ring[1:]):
                d = np.abs(xy[b] - xy[a])
                if d[ax] <= AXIS and d[ax] <= d[1 - ax] * np.tan(np.radians(AXIS_DEG)):
                    par[find(a)] = find(b)
        groups = {}
        for a in range(len(xy)):
            groups.setdefault(find(a), []).append(a)
        for g in groups.values():
            v = xy[g, ax]
            if np.all(v == np.floor(v)):                     # whole already (a later round): left as it is
                continue
            if len(g) > 1 and v.max() - v.min() <= AXIS:
                out[g, ax] = np.floor((v.max() + v.min()) / 2 + 0.5)
    for ln, row in zip(lines, idx):
        ln.pts = np.c_[out[row], ln.pts[:, 2]]


def _final(P, closed):
    """Step 7c on one rounded line: no repeated points, none exactly on the straight line of its neighbours. None when
    the line collapses."""
    keep = [p for k, p in enumerate(P) if k == 0 or not np.array_equal(p[:2], P[k - 1, :2])]
    P = np.array(keep)
    if closed and len(P) > 1 and np.array_equal(P[0, :2], P[-1, :2]):
        P = P[:-1]
    changed = True
    while changed and len(P) >= 3:
        changed = False
        n = len(P)
        for k in (range(n) if closed else range(1, n - 1)):
            a, b, c = P[k - 1, :2], P[k, :2], P[(k + 1) % n, :2]
            u, v = b - a, c - b
            if u[0] * v[1] - u[1] * v[0] == 0 and np.dot(u, v) > 0:
                P = np.delete(P, k, 0)
                changed = True
                break
    if closed:
        if len(P) < 3 or shapely.Polygon(P[:, :2]).area == 0:
            return None
    elif len(P) < 2:
        return None
    return P


def tidy(lines, straighten=True):
    """Step 7: straighten, round to whole pixels, drop what collapses (see the module notes). Heights in walls.svg stay
    the traced ones. Without `straighten` (the rounds after the first) only new points are rounded: straightening
    lines already straightened and rounded would move them again. Returns (lines, counts: stubs, corners, jogs, tees, collapsed, and move_px, the most any line moved
    (Hausdorff distance between it before and after))."""
    counts = {'stubs': 0, 'corners': 0, 'jogs': 0, 'tees': 0, 'collapsed': 0, 'move_px': 0.0}
    lines = [Line(ln.pts, ln.closed, ln.height()) for ln in lines]
    counts['tees'] = _tees(lines)
    before = [shapely.LineString(ln.ring()[:, :2]) for ln in lines]
    use = {}
    for ln in lines:
        for p in ln.pts:
            use[_key(p)] = use.get(_key(p), 0) + 1
    for ln in lines:
        own = {}
        for p in ln.pts:
            own[_key(p)] = own.get(_key(p), 0) + 1
        shared = np.array([use[_key(p)] > own[_key(p)] for p in ln.pts])
        if straighten:
            ln.pts = _straighten(ln.pts, ln.closed, shared, counts)
    alive = [k for k, ln in enumerate(lines) if len(ln.pts) >= 2]
    lines = [lines[k] for k in alive]
    _round(lines)
    out = []
    for k, ln in zip(alive, lines):
        P = _final(ln.pts, ln.closed)
        if P is None:
            continue
        new = Line(P, ln.closed, ln.h)
        counts['move_px'] = max(counts['move_px'], shapely.hausdorff_distance(before[k], shapely.LineString(new.ring()[:, :2])))
        out.append(new)
    counts['collapsed'] = len(before) - len(out)
    counts['move_px'] = round(float(counts['move_px']), 3)
    return out, counts


# ---- checks ----------------------------------------------------------------------------------------------------------

def square_errs(lines, squared):
    """How far from 90 degrees each squared corner (x, y) still in the lines is."""
    want = set(squared)
    errs = []
    for ln in lines:
        n = len(ln.pts)
        for k in range(n) if ln.closed else range(1, n - 1):
            if tuple(ln.pts[k, :2]) in want:
                errs.append(abs(_angle(ln.pts[k - 1], ln.pts[k], ln.pts[(k + 1) % n]) - 90))
    return errs


def check(lines, squared):
    """Hard checks: same-level crossings, lines still side by side another, pairs of ends of different lines left
    unjoined within JOIN on one level, max squared-corner error (degrees)."""
    beside = 0
    if len(lines) > 1:
        # strictly closer than BESIDE: whole-pixel lines exactly BESIDE apart are where step 3 left them
        _, beside = duplicates([Line(ln.pts, ln.closed) for ln in lines], lambda q, h: np.zeros(len(q), bool), 1.0, 0.0,
                               reach=BESIDE - 0.01)
    errs = square_errs(lines, squared)
    E = np.array([e for ln in lines if not ln.closed for e in (ln.pts[0], ln.pts[-1])]).reshape(-1, 3)
    pr = cKDTree(E[:, :2]).query_pairs(JOIN, output_type='ndarray') if len(E) else np.zeros((0, 2), int)
    loose = int(sum(abs(E[a, 2] - E[b, 2]) <= LEVEL_DH and a // 2 != b // 2 for a, b in pr))
    return {'crossings': len(crossings(lines)), 'beside': beside, 'loose_ends': loose, 'squared_kept': len(errs),
            'square_err_deg': max(errs, default=0.0)}
