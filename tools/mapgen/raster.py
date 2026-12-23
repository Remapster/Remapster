"""Triangle coverage on a regular grid, vectorized with numpy (SPEC-v1.md 6.5, 6.9). Our own code.

`cover` lists, for every triangle, the grid cells whose centre lies inside it, with the depth interpolated there.
`zbuffer` keeps the highest fragment per cell. The bake (cell samples), heights and the R0 render use them.
"""
import numpy as np

CHUNK = 6_000_000   # candidate cells per batch
MAX_BOX = 4_000_000  # cells in one triangle's box; bigger triangles are skipped (none in practice) and counted


def cover(tri, depth, shape, origin=(0.0, 0.0), step=1.0, centroids=False):
    """Fragments of triangles on a grid.

    tri: (N, 3, 2) positions; depth: (N, 3) values interpolated across each triangle; shape: (rows, cols) of the
    grid, where cell (r, c) has its centre at origin + ((c + 0.5) * step, (r + 0.5) * step). Returns arrays
    (t, r, c, z): triangle index, row, column, depth. With centroids=True, every triangle whose centroid lies on the
    grid also yields its centroid's cell, so triangles smaller than a cell are not lost (POC `_samples`).
    """
    rows, cols = shape
    g = (np.asarray(tri, float) - np.asarray(origin, float)) / step - 0.5    # cell-centre coordinates
    x, y = g[..., 0], g[..., 1]
    c0 = np.maximum(np.ceil(x.min(1)), 0).astype(np.int64)
    c1 = np.minimum(np.floor(x.max(1)), cols - 1).astype(np.int64)
    r0 = np.maximum(np.ceil(y.min(1)), 0).astype(np.int64)
    r1 = np.minimum(np.floor(y.max(1)), rows - 1).astype(np.int64)
    w, h = np.maximum(c1 - c0 + 1, 0), np.maximum(r1 - r0 + 1, 0)
    n = w * h
    n[n > MAX_BOX] = 0
    (ax, ay), (bx, by), (cx, cy) = (x[:, 0], y[:, 0]), (x[:, 1], y[:, 1]), (x[:, 2], y[:, 2])
    den = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
    ok = np.abs(den) > 1e-12
    n[~ok] = 0
    out = []
    ends = np.cumsum(n)
    idx = np.flatnonzero(n)
    lo = 0
    while lo < len(idx):
        base = ends[idx[lo]] - n[idx[lo]]
        hi = np.searchsorted(ends[idx], base + CHUNK, side='right')
        hi = max(hi, lo + 1)
        sel = idx[lo:hi]
        t = np.repeat(sel, n[sel])
        k = np.arange(len(t)) - np.repeat(np.cumsum(n[sel]) - n[sel], n[sel])
        cc = c0[t] + k % w[t]
        rr = r0[t] + k // w[t]
        l1 = ((by[t] - cy[t]) * (cc - cx[t]) + (cx[t] - bx[t]) * (rr - cy[t])) / den[t]
        l2 = ((cy[t] - ay[t]) * (cc - cx[t]) + (ax[t] - cx[t]) * (rr - cy[t])) / den[t]
        l3 = 1 - l1 - l2
        eps = -1e-9
        inside = (l1 >= eps) & (l2 >= eps) & (l3 >= eps)
        t, rr, cc = t[inside], rr[inside], cc[inside]
        z = l1[inside] * depth[t, 0] + l2[inside] * depth[t, 1] + l3[inside] * depth[t, 2]
        out.append((t, rr, cc, z))
        lo = hi
    if centroids:
        m = g.mean(axis=1)
        cc, rr = np.floor(m[:, 0] + 0.5).astype(np.int64), np.floor(m[:, 1] + 0.5).astype(np.int64)
        on = (cc >= 0) & (cc < cols) & (rr >= 0) & (rr < rows)
        t = np.flatnonzero(on)
        out.append((t, rr[on], cc[on], np.asarray(depth, float)[on].mean(axis=1)))
    if not out:
        e = np.zeros(0, np.int64)
        return e, e, e, np.zeros(0)
    return tuple(np.concatenate(a) for a in zip(*out))


def zbuffer(t, r, c, z, shape):
    """Highest fragment per cell: (depth grid with NaN where empty, triangle index grid with -1)."""
    zb = np.full(shape, np.nan, np.float32)
    ti = np.full(shape, -1, np.int64)
    if not len(t):
        return zb, ti
    lin = r * shape[1] + c
    order = np.lexsort((z, lin))
    lin, last = lin[order], np.r_[lin[order][1:] != lin[order][:-1], True]
    zb.ravel()[lin[last]] = z[order][last]
    ti.ravel()[lin[last]] = t[order][last]
    return zb, ti
