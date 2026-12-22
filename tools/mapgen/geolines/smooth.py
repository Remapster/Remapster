"""Pieces of a natural line made into one drawn line: joined where they go on into each other, the saw-tooth taken out,
its curve and its corners kept (the ray tracer's last steps)."""
import heapq

import numpy as np
from scipy.spatial import cKDTree

from . import clean as C

LINK_TURN = 45.0          # degrees: two pieces join when the gap turns at most this from either one's end
LINK_LOOK = 6.0           # px back from an end where its heading is read
SPIKE = 8.0               # px: a turn back between two segments this short is a spike ...
SPIKE_DEG = 100.0         # ... of this many degrees
SMOOTH = 6.0              # px each side along the line that are averaged (about two yalm in a town)
PASSES = 3                # rounds of averaging (near enough a Gaussian)
CORNER_DEG = 50.0         # a turn this sharp over CORNER_SPAN px is a corner and stays where it is
CORNER_SPAN = 10.0        # px (about 3 yalm)
CHORD = 0.75              # px: as clean.JOG


def link(lines, gap, turn=LINK_TURN, level_dh=C.LEVEL_DH):
    """Lines whose ends are at most `gap` px apart (one level) and go on into each other (the bridge between them turns
    at most `turn` degrees from either line's end) become one line, nearest pairs first. Returns (lines, links)."""
    made = 0
    lines = list(lines)
    while True:
        ends, who = [], []
        for i, ln in enumerate(lines):
            if not ln.closed and len(ln.pts) >= 2:
                ends += [ln.pts[0], ln.pts[-1]]
                who += [(i, 0), (i, -1)]
        if len(ends) < 2:
            return lines, made
        E = np.array(ends)
        pr = cKDTree(E[:, :2]).query_pairs(gap, output_type='ndarray')

        def heading(k):
            """Unit vector out of the line at end k (the way it would go on)."""
            i, e = who[k]
            P = lines[i].pts[:, :2]
            L = C.Line(lines[i].pts).length()
            # the direction over the last few px, not the last (possibly tiny) segment
            Q = P if e == -1 else P[::-1]
            acc, j = 0.0, len(Q) - 1
            while j > 0 and acc < min(LINK_LOOK, L):
                acc += float(np.hypot(*(Q[j] - Q[j - 1])))
                j -= 1
            d = Q[-1] - Q[j]
            return d / max(np.hypot(*d), 1e-12)
        cand = []
        for a, b in pr:
            if who[a][0] == who[b][0] or abs(E[a, 2] - E[b, 2]) > level_dh:
                continue
            g = E[b, :2] - E[a, :2]
            dist = float(np.hypot(*g))
            if dist > 1e-9:
                u = g / dist
                ta = np.degrees(np.arccos(np.clip(np.dot(heading(a), u), -1, 1)))
                tb = np.degrees(np.arccos(np.clip(np.dot(heading(b), -u), -1, 1)))
                if max(ta, tb) > turn:
                    continue
            cand.append((dist, a, b))
        if not cand:
            return lines, made
        cand.sort()
        used, merged = set(), []
        for _, a, b in cand:
            i, j = who[a][0], who[b][0]
            if i in used or j in used:
                continue
            used |= {i, j}
            merged.append((who[a], who[b]))
        new = [ln for k, ln in enumerate(lines) if k not in used]
        for (i, ei), (j, ej) in merged:
            Pi = lines[i].pts if ei == -1 else lines[i].pts[::-1]
            Pj = lines[j].pts if ej == 0 else lines[j].pts[::-1]
            new.append(C.Line(np.vstack([Pi, Pj]), False))
            made += 1
        lines = new


def _corners(P, closed):
    """Mask of P's real corners: where the line's heading CORNER_SPAN px before and after a point differs by at least
    CORNER_DEG (a staircase of short steps keeps one heading over that span: no corner), the sharpest point of each
    such stretch."""
    n = len(P)
    pin = np.zeros(n, bool)
    if n < 3:
        return pin
    R = np.vstack([P, P[:1]]) if closed else P
    seg = np.linalg.norm(np.diff(R, axis=0), axis=1)
    cum = np.r_[0, np.cumsum(seg)]
    total = cum[-1]

    def at(s):
        if closed:
            s = s % total
        s = np.clip(s, 0, total)
        i = np.clip(np.searchsorted(cum, s, 'right') - 1, 0, len(seg) - 1)
        t = np.where(seg[i] > 0, (s - cum[i]) / np.maximum(seg[i], 1e-12), 0)
        return R[i] + t[:, None] * (R[i + 1] - R[i])
    s = cum[:n]
    a, b = at(s - CORNER_SPAN), at(s + CORNER_SPAN)
    u, v = P - a, b - P
    lu, lv = np.linalg.norm(u, axis=1), np.linalg.norm(v, axis=1)
    c = np.einsum('ij,ij->i', u, v) / np.maximum(lu * lv, 1e-12)
    turn = np.degrees(np.arccos(np.clip(c, -1, 1)))
    turn[(lu < CORNER_SPAN / 2) | (lv < CORNER_SPAN / 2)] = 0          # an end: no span to read
    sharp = turn >= CORNER_DEG
    for k in np.flatnonzero(sharp):
        ds = np.abs(s - s[k])
        if closed:
            ds = np.minimum(ds, total - ds)
        near = sharp & (ds < CORNER_SPAN)
        if turn[k] >= turn[near].max() and not pin[near].any():
            pin[k] = True
    return pin


def despike(P, closed):
    """P without its spikes: a point where the line turns back (more than SPIKE_DEG) between two segments under
    SPIKE px (the rim stepping round one triangle and back)."""
    P = np.asarray(P)
    n, least = len(P), 3 if closed else 2
    if n <= least:
        return P
    cos = np.cos(np.radians(SPIKE_DEG))
    X = P[:, :2]

    def spike(i, j, k):
        u, v = X[j] - X[i], X[k] - X[j]
        lu, lv = np.hypot(*u), np.hypot(*v)
        return lu < SPIKE and lv < SPIKE and np.dot(u, v) < cos * lu * lv
    # every point that may be one, at once (with a margin for rounding); then the first is taken out until none is left
    U, V = X - np.roll(X, 1, 0), np.roll(X, -1, 0) - X
    lu, lv = np.hypot(U[:, 0], U[:, 1]), np.hypot(V[:, 0], V[:, 1])
    may = (lu < SPIKE + 1e-6) & (lv < SPIKE + 1e-6) & (np.einsum('ij,ij->i', U, V) < cos * lu * lv + 1e-6)
    if not closed:
        may[[0, -1]] = False
    before, after = np.arange(n) - 1, np.arange(n) + 1       # who is beside whom, as points go
    before[0], after[-1] = n - 1, 0
    todo = np.flatnonzero(may).tolist()                      # a heap: the lowest first
    first, last, gone = 0, n - 1, np.zeros(n, bool)
    while todo and n > least:
        k = heapq.heappop(todo)
        if gone[k] or (not closed and k in (first, last)) or not spike(before[k], k, after[k]):
            continue
        a, b = int(before[k]), int(after[k])
        gone[k] = True
        n -= 1
        after[a], before[b] = b, a
        heapq.heappush(todo, a)                              # only its neighbours turn another way now
        heapq.heappush(todo, b)
    return P[~gone]


def _windows(s, pinned, total, width):
    """(points (K,), their windows (K, M), the windows' sizes (K,)), widest first: for every point not pinned the points
    within `width` along the line (positions s; total: a closed line's length, else None), in index order, up to the
    nearest pin either side. Only the first `size` of a window's row count."""
    n = len(s)
    free = np.flatnonzero(~pinned)
    if not len(free):
        return free, np.zeros((0, 0), int), free
    reach = width + 1e-6                                     # a little wide here: the test below is the exact one
    if total is None:
        t, own = s, np.arange(n)
    else:                                                    # the loop laid out three times: windows run over its seam
        t, own = np.r_[s - total, s, s + total], np.tile(np.arange(n), 3)
    lo, hi = np.searchsorted(t, s[free] - reach, 'left'), np.searchsorted(t, s[free] + reach, 'right')
    if (hi - lo).max() >= n:                                 # shorter than a window: every point, once
        t, own, lo, hi = s, np.arange(n), np.zeros(len(free), int), np.full(len(free), n)
    found = []
    for i in range(0, len(free), 4096):
        k, l, h = free[i:i + 4096], lo[i:i + 4096], hi[i:i + 4096]
        at = l[:, None] + np.arange((h - l).max())
        w = at < h[:, None]
        q = own[np.minimum(at, len(own) - 1)]
        ds = s[q] - s[k][:, None]
        if total is not None:
            ds = (ds + total / 2) % total - total / 2
        w &= np.abs(ds) <= width
        # never average across a pinned point: the window stops at the nearest pins either side
        pin = w & pinned[q]
        w &= ds >= np.where(pin & (ds < 0), ds, -np.inf).max(1)[:, None]
        w &= ds <= np.where(pin & (ds > 0), ds, np.inf).min(1)[:, None]
        found.append((k, np.sort(np.where(w, q, n), 1), w.sum(1)))        # n: not in the window, sorted last
    most = max(int(m.max()) for _, _, m in found)
    q = np.concatenate([np.pad(q[:, :most], ((0, 0), (0, max(most - q.shape[1], 0)))) for _, q, _ in found])
    m = np.concatenate([m for _, _, m in found])
    o = np.argsort(-m, kind='stable')
    return free[o], q[o], m[o]


def smooth(ln, step=1.0, width=SMOOTH):
    """A line without its saw-tooth: spikes out, resampled every `step` px and averaged PASSES times over `width` px
    either side along it, never across a corner or an end (those stay where they are), then cut to chords within CHORD
    px. A straight run stays straight, a corner sharp, a curve a curve. None for a loop with nothing left."""
    P = despike(ln.pts, ln.closed)
    closed = ln.closed
    if closed and (len(P) < 3 or not np.ptp(P[:, :2], 0).any()):     # nothing left, or all on one spot
        return None
    pin = _corners(P[:, :2], closed)
    if not closed:
        pin[[0, -1]] = True
    # resample every `step` px, keeping the original points
    R = np.vstack([P, P[:1]]) if closed else P
    D = np.diff(R, axis=0)
    n = np.maximum(np.ceil(np.hypot(D[:, 0], D[:, 1]) / step), 1).astype(int)
    at = np.repeat(np.arange(len(D)), n)
    first = np.cumsum(n) - n
    t = (np.arange(len(at)) - first[at]) / n[at]
    Q = R[at] + t[:, None] * D[at]
    S = np.zeros(len(Q), bool)
    S[first] = pin[:len(D)]
    if not closed:
        Q, S = np.vstack([Q, R[-1:]]), np.r_[S, True]
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.vstack([Q, Q[:1]]) if closed else Q, axis=0)[:, :2], axis=1))]
    total = s[-1]
    s = s[:len(Q)]
    piv = np.flatnonzero(S)
    out = Q.copy()
    k, w, m = _windows(s, S, total if closed else None, width)
    having = np.searchsorted(-m, -np.arange(w.shape[1]), 'left')     # how many windows have a j-th point
    for _ in range(PASSES if len(k) else 0):
        acc = out[w[:, 0]]
        for j in range(1, w.shape[1]):
            acc[:having[j]] += out[w[:having[j], j]]
        out[k] = acc / m[:, None]
    keep = C._dp_pinned(np.vstack([out, out[:1]]) if closed else out, CHORD, piv)
    if closed:
        keep = keep[keep < len(out)]
        if len(keep) < 3:
            return None
    return C.Line(out[keep], closed)
