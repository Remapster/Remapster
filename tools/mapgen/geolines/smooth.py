"""Pieces of a natural line made into one drawn line: joined where they go on into each other, the saw-tooth taken out,
its curve and its corners kept (the ray tracer's last steps)."""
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
    changed = True
    while changed and len(P) > (3 if closed else 2):
        changed = False
        n = len(P)
        for k in range(n) if closed else range(1, n - 1):
            a, b, c = P[k - 1, :2], P[k, :2], P[(k + 1) % n, :2]
            u, v = b - a, c - b
            lu, lv = np.hypot(*u), np.hypot(*v)
            if lu < SPIKE and lv < SPIKE and np.dot(u, v) < np.cos(np.radians(SPIKE_DEG)) * lu * lv:
                P = np.delete(P, k, 0)
                changed = True
                break
    return P


def smooth(ln, step=1.0, width=SMOOTH):
    """A line without its saw-tooth: spikes out, resampled every `step` px and averaged PASSES times over `width` px
    either side along it, never across a corner or an end (those stay where they are), then cut to chords within CHORD
    px. A straight run stays straight, a corner sharp, a curve a curve. None for a loop with nothing left."""
    P = despike(ln.pts, ln.closed)
    closed = ln.closed
    if closed and len(P) < 3:
        return None
    pin = _corners(P[:, :2], closed)
    if not closed:
        pin[[0, -1]] = True
    # resample every `step` px, keeping the original points
    R = np.vstack([P, P[:1]]) if closed else P
    pts, pinned = [], []
    for k in range(len(R) - 1):
        a, b = R[k], R[k + 1]
        L = float(np.hypot(*(b - a)[:2]))
        n = max(1, int(np.ceil(L / step)))
        t = np.arange(n) / n
        pts.append(a + t[:, None] * (b - a))
        pinned.append(np.r_[pin[k % len(P)], np.zeros(n - 1, bool)])
    if not closed:
        pts.append(R[-1:])
        pinned.append(np.array([True]))
    Q, S = np.vstack(pts), np.concatenate(pinned)
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.vstack([Q, Q[:1]]) if closed else Q, axis=0)[:, :2], axis=1))]
    total = s[-1]
    s = s[:len(Q)]
    piv = np.flatnonzero(S)
    win = []
    for k in range(len(Q)):
        if S[k]:
            continue
        ds = s - s[k]
        if closed:
            ds = (ds + total / 2) % total - total / 2
        w = np.abs(ds) <= width
        # never average across a pinned point: the window stops at the nearest pins either side
        if len(piv):
            dp = ds[piv]
            lo = dp[dp < 0].max(initial=-np.inf)
            hi = dp[dp > 0].min(initial=np.inf)
            w &= (ds >= lo) & (ds <= hi)
        win.append((k, np.flatnonzero(w)))
    out = Q.copy()
    for _ in range(PASSES):
        prev = out.copy()
        for k, w in win:
            out[k] = prev[w].mean(0)
    keep = C._dp_pinned(np.vstack([out, out[:1]]) if closed else out, CHORD, piv)
    if closed:
        keep = keep[keep < len(out)]
        if len(keep) < 3:
            return None
    return C.Line(out[keep], closed)
