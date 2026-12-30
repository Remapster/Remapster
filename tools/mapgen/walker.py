"""A simulated walker over a zone's collision: where people get to on foot, where they drop, and what stops them (SPEC 53).

The rules come from our own tries: a test character walked in the client, and the rules were chosen until this walker went
where the character went. No other project's code or numbers are in here.

- The body is a ball of RADIUS, its centre CENTRE over the feet. A face steeper than STEEP pushes it out sideways, but only
  from the side the face's stored normal looks to: a wall stops people from its front alone.
- The feet stand on the highest surface at most STEP over them. With none so near they fall, however deep.

World axes as collision.py: x east, n north, h up, in yalms. The loops are compiled by numba."""
import numba as nb
import numpy as np

RADIUS, CENTRE = 0.70, 0.75
STEEP = 0.72              # the up part of a unit normal, 44 degrees: at or under it a face is a wall, over it ground
STEP = 0.45
PACE = 5 / 30             # yalms a frame: 5 yalms and 30 frames a second
GRAVITY = 0.08            # what a fall gains each frame
CELL = 2.0                # of the grid the faces are looked up in
SPACING = 0.5             # between the places of `Ground`
BURIED = 2.0              # ground less than this under a face that looks up is inside something: nobody stands there
LINK = 1.5                # yalms: of a longer link, a fall, only this much is looked at for a wall passed from behind
SLIDE = 30                # goes on this many SPACINGs down a slope too steep to stand on
DIRS = np.array([(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)], float)
DIRS /= np.hypot(*DIRS.T)[:, None]


class Faces:
    """Triangles (T, 3, 3) with their unit normals, and which of them lie over each cell of a grid."""

    def __init__(self, tri, normal):
        self.tri, self.normal = np.ascontiguousarray(tri, np.float64), np.ascontiguousarray(normal, np.float64)
        flat = self.tri[:, :, :2]
        self.origin = flat.min((0, 1)) - 1
        self.shape = np.ceil((flat.max((0, 1)) + 1 - self.origin) / CELL).astype(np.int64) + 1
        lo, hi = (np.floor((f(flat, 1) - self.origin) / CELL).astype(np.int64) for f in (np.min, np.max))
        self.start, self.item = _grid(lo, hi, *self.shape)

    def some(self, mask):
        """(start, item) of the faces in the mask alone."""
        on = mask[self.item]
        return np.r_[0, np.cumsum(on)][self.start], self.item[on]


@nb.njit(cache=True)
def _grid(lo, hi, w, h):
    n = np.zeros(w * h + 1, np.int64)
    for t in range(len(lo)):
        for y in range(lo[t, 1], hi[t, 1] + 1):
            for x in range(lo[t, 0], hi[t, 0] + 1):
                n[y * w + x + 1] += 1
    for k in range(w * h):
        n[k + 1] += n[k]
    item, at = np.empty(n[-1], np.int32), n[:-1].copy()
    for t in range(len(lo)):
        for y in range(lo[t, 1], hi[t, 1] + 1):
            for x in range(lo[t, 0], hi[t, 0] + 1):
                item[at[y * w + x]] = t
                at[y * w + x] += 1
    return n, item


@nb.njit(cache=True)
def height_at(tri, t, x, n):
    """The height of a face at x, n; nan beside it."""
    a, b, c = tri[t, 0], tri[t, 1], tri[t, 2]
    d = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
    if abs(d) < 1e-9:
        return np.nan
    u = ((b[1] - c[1]) * (x - c[0]) + (c[0] - b[0]) * (n - c[1])) / d
    v = ((c[1] - a[1]) * (x - c[0]) + (a[0] - c[0]) * (n - c[1])) / d
    if u < -1e-6 or v < -1e-6 or u + v > 1 + 1e-6:
        return np.nan
    return u * a[2] + v * b[2] + (1 - u - v) * c[2]


@nb.njit(cache=True)
def nearest(tri, t, x, n, h):
    """The point of a face nearest to x, n, h: inside it, or else on the nearest of its edges. In plain numbers: it is the
    innermost loop."""
    ax, an, ah = tri[t, 0, 0], tri[t, 0, 1], tri[t, 0, 2]
    ex, en, eh = tri[t, 1, 0] - ax, tri[t, 1, 1] - an, tri[t, 1, 2] - ah
    fx, fn, fh = tri[t, 2, 0] - ax, tri[t, 2, 1] - an, tri[t, 2, 2] - ah
    qx, qn, qh = x - ax, n - an, h - ah
    ee, ef, ff = ex * ex + en * en + eh * eh, ex * fx + en * fn + eh * fh, fx * fx + fn * fn + fh * fh
    qe, qf = qx * ex + qn * en + qh * eh, qx * fx + qn * fn + qh * fh
    d = ee * ff - ef * ef
    if d > 1e-12:
        u, v = (ff * qe - ef * qf) / d, (ee * qf - ef * qe) / d
        if u >= 0 and v >= 0 and u + v <= 1:
            return ax + u * ex + v * fx, an + u * en + v * fn, ah + u * eh + v * fh
    best, px, pn, ph = np.inf, ax, an, ah
    for i in range(3):
        k = (i + 1) % 3
        sx, sn, sh = tri[t, i, 0], tri[t, i, 1], tri[t, i, 2]
        gx, gn, gh = tri[t, k, 0] - sx, tri[t, k, 1] - sn, tri[t, k, 2] - sh
        l = gx * gx + gn * gn + gh * gh
        r = min(max(((x - sx) * gx + (n - sn) * gn + (h - sh) * gh) / l, 0.0), 1.0) if l > 0 else 0.0
        rx, rn, rh = sx + gx * r, sn + gn * r, sh + gh * r
        o = (x - rx) ** 2 + (n - rn) ** 2 + (h - rh) ** 2
        if o < best:
            best, px, pn, ph = o, rx, rn, rh
    return px, pn, ph


@nb.njit(cache=True)
def _ground(tri, start, item, origin, shape, x, n, h):
    """The highest surface at x, n that is not over h; -inf without one."""
    i, j, best = int((x - origin[0]) // CELL), int((n - origin[1]) // CELL), -np.inf
    if 0 <= i < shape[0] and 0 <= j < shape[1]:
        for q in range(start[j * shape[0] + i], start[j * shape[0] + i + 1]):
            z = height_at(tri, item[q], x, n)
            if best < z <= h:
                best = z
    return best


@nb.njit(cache=True)
def _push(tri, normal, start, item, origin, shape, x, n, h):
    """(x, n, the last face that pushed or -1, whether there is room): the body moved sideways out of every wall."""
    last = -1
    z = h + CENTRE
    for _ in range(6):
        deep, dx, dn, face = 1e-4, 0.0, 0.0, -1
        i0, i1 = int((x - RADIUS - origin[0]) // CELL), int((x + RADIUS - origin[0]) // CELL)
        j0, j1 = int((n - RADIUS - origin[1]) // CELL), int((n + RADIUS - origin[1]) // CELL)
        for j in range(max(j0, 0), min(j1, shape[1] - 1) + 1):
            for i in range(max(i0, 0), min(i1, shape[0] - 1) + 1):
                for q in range(start[j * shape[0] + i], start[j * shape[0] + i + 1]):
                    t = item[q]
                    front = ((x - tri[t, 0, 0]) * normal[t, 0] + (n - tri[t, 0, 1]) * normal[t, 1]
                             + (z - tri[t, 0, 2]) * normal[t, 2])
                    if not 0 <= front < RADIUS:            # behind the face, or too far off
                        continue
                    c = nearest(tri, t, x, n, z)
                    a, b, up = x - c[0], n - c[1], z - c[2]
                    side, off = np.sqrt(a * a + b * b), a * a + b * b + up * up
                    if off >= RADIUS ** 2 or side < 1e-6 or side < 0.15 * np.sqrt(off):      # over or under the body
                        continue
                    out = np.sqrt(max(RADIUS ** 2 - up * up, 0.0)) - side
                    if out > deep:
                        deep, dx, dn, face = out, a / side * out, b / side * out, t
        if face < 0:
            return x, n, last, True
        last = face
        x += dx
        n += dn
    return x, n, last, False


@nb.njit(cache=True)
def _run(tri, normal, wall, floor, origin, shape, x, n, h, dx, dn, far):
    """Walks `far` yalms one way and comes to rest: (x, n, h, the last wall that pushed on the way or -1, whether it rests)."""
    fall, touched = 0.0, -1
    steps = int(far / PACE)
    for k in range(steps + 61):
        pace = PACE if k <= steps else 0.0
        a, b, face, _ = _push(tri, normal, wall[0], wall[1], origin, shape, x + dx * pace, n + dn * pace, h)
        if face >= 0 and pace:
            touched = face
        g = _ground(tri, floor[0], floor[1], origin, shape, a, b, h + STEP)
        if g == -np.inf:                                   # past the zone's edge: stays
            a, b, g = x, n, _ground(tri, floor[0], floor[1], origin, shape, x, n, h + STEP)
            if g == -np.inf:
                return x, n, h, touched, False
        x, n = a, b
        if g >= h - 0.3:
            h, fall = g, 0.0
        else:
            fall += GRAVITY
            h = max(h - fall, g)
            if h == g:
                fall = 0.0
        if not pace and fall == 0.0:
            break
    return x, n, h, touched, fall == 0.0


@nb.njit(cache=True, parallel=True)
def _runs(tri, normal, wall, floor, origin, shape, x, n, h, dx, dn, far):
    out, touched = np.empty((len(x), 3)), np.empty(len(x), np.int64)
    for k in nb.prange(len(x)):
        out[k, 0], out[k, 1], out[k, 2], touched[k], _ = _run(tri, normal, wall, floor, origin, shape, x[k], n[k], h[k],
                                                              dx[k], dn[k], far[k])
    return out, touched


@nb.njit(cache=True)
def _floors(tri, normal, start, item, origin, shape, x0, n0, nx, nn, spot, height, face):
    """Every spot of the raster that has ground, surfaces under half a yalm apart as one, without what lies BURIED under another
    ground: how many. Writes the spot (j * nx + i), height and face of each into the arrays when they are long enough."""
    count, hs, ts = 0, np.empty(256), np.empty(256, np.int64)
    for j in range(nn):
        for i in range(nx):
            x, n, m = x0 + i * SPACING, n0 + j * SPACING, 0
            a, b = int((x - origin[0]) // CELL), int((n - origin[1]) // CELL)
            if not (0 <= a < shape[0] and 0 <= b < shape[1]):
                continue
            for q in range(start[b * shape[0] + a], start[b * shape[0] + a + 1]):
                z = height_at(tri, item[q], x, n) if m < 256 else np.nan
                if z == z:
                    hs[m], ts[m] = z, item[q]
                    m += 1
            last, over, up = np.inf, np.inf, False            # the last ground, and the next face above: its height, looks it up
            for k in np.argsort(-hs[:m]):
                t = ts[k]
                if normal[t, 2] > STEEP and last - hs[k] >= 0.5:
                    if up and 0.5 <= over - hs[k] < BURIED:
                        continue
                    last = hs[k]
                    if count < len(spot):
                        spot[count], height[count], face[count] = j * nx + i, last, t
                    count += 1
                over, up = hs[k], normal[t, 2] > 0
    return count


@nb.njit(cache=True, parallel=True)
def _settle(tri, normal, wall, floor, origin, shape, x, n, h):
    """Whether there is room to stand at each spot, or within 0.6 yalms of it, and where: x, n and h are changed."""
    ok = np.zeros(len(x), np.bool_)
    for k in nb.prange(len(x)):
        a, b, _, room = _push(tri, normal, wall[0], wall[1], origin, shape, x[k], n[k], h[k])
        if room and (a - x[k]) ** 2 + (b - n[k]) ** 2 <= 0.36:
            g = _ground(tri, floor[0], floor[1], origin, shape, a, b, h[k] + STEP)
            if abs(g - h[k]) <= 0.7:
                x[k], n[k], h[k], ok[k] = a, b, g, True
    return ok


@nb.njit(cache=True)
def _place(x, n, h, cells, corner, nx, nn, a, b, z):
    """The standing place nearest to a spot, within 0.75 yalms and 0.8 up or down; -1 without one."""
    ci, cj = int(np.floor((a - corner[0]) / SPACING + 0.5)), int(np.floor((b - corner[1]) / SPACING + 0.5))
    best, at = 0.75 ** 2, -1
    for j in range(max(cj - 1, 0), min(cj + 2, nn)):
        for i in range(max(ci - 1, 0), min(ci + 2, nx)):
            for q in range(cells[j * nx + i], cells[j * nx + i + 1]):
                r = (x[q] - a) ** 2 + (n[q] - b) ** 2
                if abs(h[q] - z) <= 0.8 and r < best:
                    best, at = r, q
    return at


@nb.njit(cache=True, parallel=True)
def _links(tri, normal, wall, floor, origin, shape, x, n, h, cells, corner, nx, nn, dirs):
    to, hit = np.full((len(x), 8), -1, np.int32), np.full((len(x), 8), -1, np.int32)
    for p in nb.prange(len(x)):
        for k in range(8):
            far = SPACING * (1.0 if k % 2 == 0 else 2 ** 0.5)
            a, b, z, hit[p, k], ok = _run(tri, normal, wall, floor, origin, shape, x[p], n[p], h[p], dirs[k, 0], dirs[k, 1], far)
            at = _place(x, n, h, cells, corner, nx, nn, a, b, z) if ok else -1
            for _ in range(SLIDE):                         # at rest on a slope too steep to stand on: goes on down it
                if at >= 0 or not ok or h[p] - z <= 0.3:
                    break
                a0, b0, z0 = a, b, z
                a, b, z, _t, ok = _run(tri, normal, wall, floor, origin, shape, a, b, z, dirs[k, 0], dirs[k, 1], SPACING)
                if z > z0 + 0.2 or (a - a0) ** 2 + (b - b0) ** 2 < 0.0025:
                    break
                at = _place(x, n, h, cells, corner, nx, nn, a, b, z) if ok else -1
            to[p, k] = at
    return to, hit


@nb.njit(cache=True, parallel=True)
def _backs(tri, normal, start, item, origin, shape, x, n, h, to):
    """Which links pass a wall from behind, at the height of the body's centre, in their first LINK yalms."""
    out = np.zeros(to.shape, np.bool_)
    for p in nb.prange(len(x)):
        z = h[p] + CENTRE
        for k in range(8):
            q = to[p, k]
            if q < 0:
                continue
            dx, dn = x[q] - x[p], n[q] - n[p]
            long = np.sqrt(dx * dx + dn * dn)
            if long > LINK:
                dx, dn = dx / long * LINK, dn / long * LINK
            i0, i1 = int((min(x[p], x[p] + dx) - origin[0]) // CELL), int((max(x[p], x[p] + dx) - origin[0]) // CELL)
            j0, j1 = int((min(n[p], n[p] + dn) - origin[1]) // CELL), int((max(n[p], n[p] + dn) - origin[1]) // CELL)
            for j in range(max(j0, 0), min(j1, shape[1] - 1) + 1):
                for i in range(max(i0, 0), min(i1, shape[0] - 1) + 1):
                    for s in range(start[j * shape[0] + i], start[j * shape[0] + i + 1]):
                        t = item[s]
                        up = dx * normal[t, 0] + dn * normal[t, 1]
                        if up <= 1e-9:                             # along it, or from its front
                            continue
                        r = ((tri[t, 0, 0] - x[p]) * normal[t, 0] + (tri[t, 0, 1] - n[p]) * normal[t, 1]
                             + (tri[t, 0, 2] - z) * normal[t, 2]) / up
                        if 0 <= r <= 1 and _in(tri, normal, t, x[p] + r * dx, n[p] + r * dn, z):
                            out[p, k] = True
    return out


@nb.njit(cache=True)
def _in(tri, normal, t, x, n, h):
    """Whether a point of a face's plane lies on the face. Its corners may run either way round."""
    left = right = False
    for i in range(3):
        a, b = tri[t, i], tri[t, (i + 1) % 3]
        ex, en, eh, qx, qn, qh = b[0] - a[0], b[1] - a[1], b[2] - a[2], x - a[0], n - a[1], h - a[2]
        side = ((en * qh - eh * qn) * normal[t, 0] + (eh * qx - ex * qh) * normal[t, 1] + (ex * qn - en * qx) * normal[t, 2])
        left |= side > 1e-6
        right |= side < -1e-6
    return not (left and right)


@nb.njit(cache=True, parallel=True)
def _ways(to, a, goal, any_of, far):
    """The shortest way from each place a to its goal, a place or (-1) any in the mask: (how many links it has, `far` + 1 when it
    has more, where it ends or -1)."""
    out, at = np.full(len(a), far + 1, np.int64), np.full(len(a), -1, np.int64)
    for k in nb.prange(len(a)):
        seen, now = {np.int64(a[k])}, [np.int64(a[k])]
        for step in range(far + 1):
            after = [np.int64(0) for _ in range(0)]          # an empty list of int64
            for p in now:
                if p == goal[k] or goal[k] < 0 and any_of[p]:
                    out[k], at[k] = step, p
                    break
                for q in to[p]:
                    if q >= 0 and q not in seen:
                        seen.add(np.int64(q))
                        after.append(np.int64(q))
            if at[k] >= 0:
                break
            now = after
    return out, at


class Ground:
    """The places of a zone where a person can stand, one each half yalm on every floor, and where a walk from each gets to.

    x, n, h: where one stands; i, j: its spot of the raster, whose corner is `corner`; face: what it lies on; to (P, 8): the
    place half a yalm on in each of DIRS, or where one lands from there, -1 when nowhere; hit (P, 8): the last wall that
    pushed on the way, or -1."""

    def __init__(self, tri, normal):
        f = self.faces = Faces(tri, normal)
        self.floor = f.some(f.normal[:, 2] >= 0)
        self.common = (f.tri, f.normal, f.some(f.normal[:, 2] <= STEEP), self.floor, f.origin, f.shape)
        flat = f.tri[f.normal[:, 2] > STEEP][:, :, :2]
        self.corner = np.floor(flat.min((0, 1)) - 1) + SPACING / 2
        nx, nn = ((flat.max((0, 1)) + 1 - self.corner) / SPACING).astype(int) + 1
        count = 0
        for _ in range(2):                                  # counts them, then takes them down
            spot, h, face = np.empty(count, np.int64), np.empty(count), np.empty(count, np.int64)
            count = _floors(f.tri, f.normal, f.start, f.item, f.origin, f.shape, *self.corner, nx, nn, spot, h, face)
        j, i = np.divmod(spot, nx)
        x, n = self.corner[0] + i * SPACING, self.corner[1] + j * SPACING
        ok = _settle(*self.common, x, n, h)
        self.i, self.j, self.h, self.face, self.x, self.n = (v[ok] for v in (i, j, h, face, x, n))
        cells = np.r_[0, np.cumsum(np.bincount(self.j * nx + self.i, minlength=nx * nn))]
        self.to, self.hit = _links(*self.common, self.x, self.n, self.h, cells, self.corner, nx, nn, DIRS)

    def walk(self, x, n, h, dx, dn, far, without=None):
        """Many walks at once, each `far` yalms from x, n, h towards the unit vector dx, dn: (where each ends (K, 3), the last
        wall that pushed it or -1). `without`: a mask of walls that are not there."""
        common = self.common
        if without is not None:
            f = self.faces
            common = (*common[:2], f.some((f.normal[:, 2] <= STEEP) & ~without), *common[3:])
        x, n, h, dx, dn, far = (np.ascontiguousarray(v, float) for v in np.broadcast_arrays(x, n, h, dx, dn, far))
        return _runs(*common, x, n, h, dx, dn, far)

    def backs(self):
        """Of each link in `to`, whether it passes a wall from behind that rises before the body: a mask like `to`."""
        f = self.faces
        return _backs(f.tri, f.normal, *self.common[2], f.origin, f.shape, self.x, self.n, self.h, self.to)

    def links(self):
        """The links as a sparse matrix, from a row's place to a column's."""
        from scipy.sparse import coo_matrix
        a, k = np.nonzero(self.to >= 0)
        return coo_matrix((np.ones(len(a), np.int8), (a, self.to[a, k])), (len(self.x),) * 2).tocsr()

    def parts(self):
        """The number of the ground each place belongs to: people walk both ways between any two places of one ground."""
        from scipy.sparse.csgraph import connected_components
        return connected_components(self.links(), directed=True, connection='strong')[1]

    def reached(self, seeds):
        """The places one gets to from the seeds, drops included, as a mask."""
        out = np.zeros(len(self.x), bool)
        out[seeds] = True
        at = np.asarray(seeds, np.int64)
        while len(at):
            to = np.unique(self.to[at])
            at = to[to >= 0]
            at = at[~out[at]]
            out[at] = True
        return out

    def ways(self, a, goal, yalms):
        """The way from each place a to its goal: (about how many yalms, inf when more than `yalms`, the place it ends at or -1).
        goal: one place for each, or a mask of places of which the nearest counts."""
        a, goal = np.asarray(a, np.int64), np.asarray(goal)
        mask = goal if goal.dtype == bool else np.zeros(0, bool)
        n, at = _ways(self.to, a, np.full(len(a), -1) if len(mask) else goal.astype(np.int64), mask, int(yalms / SPACING))
        return np.where(at < 0, np.inf, n * SPACING), at
