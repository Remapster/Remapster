"""The `stairs` stage (SPEC.md section 8): stair regions found in the texture render, on colour and on depth.

Per level with floor, inside that level's walkable area, two signals at the texture grid: the luminance of
texturemap.L<k> and the visual mesh's height texture/L<k>.depth.npy. Each WINDOW x WINDOW yalm window, stepped by
STRIDE, is analysed on both (`analyse`): a plane is taken off, a structure tensor gives the direction across the
stripes and its coherence, and the first difference of the window's profile across the stripes gives the period, the
first autocorrelation peak between LAG yalm. Neighbouring stripe windows with the same direction and period form a region (`regions`). Its
polygon is the rectangle along the stripes around its windows' centre cells, its tread count the length across the
stripes over the period, and `up` the direction towards the higher end in the collision height raster.

Writes zones/<zone>/map<N>/stairs.geojson (kind `stairs`) and build/mapgen/<map>/stairs/ (overlay.png, windows.json).
"""
import math
import time
import warnings

import numpy as np
import shapely
from PIL import Image, ImageDraw
from scipy import ndimage

from . import imgio
from .bundle import feature, stable_id, union
from .frame import grids

WINDOW = 4.0               # yalm, window side
STRIDE = 1.0               # yalm between window centres
LAG = (0.25, 1.2)          # yalm, the tread periods looked for
MIN_PEAK = 0.35            # autocorrelation at the period
MIN_PROMINENCE = 0.2       # the peak above the lowest autocorrelation before it: a real dip between stripes
MIN_COHERENCE = 0.6        # stripes in one direction: a square grid has about 0
MIN_INSIDE = 0.6           # share of a window inside the walkable floor
MAX_STEP = 0.6             # yalm between neighbouring pixels of one surface: a riser is less, a wall more
MIN_SURFACE = 0.4          # share of a window on the surface joined to its centre
NEAR_FLOOR = 0.5           # yalm between the visual depth and the collision height for a pixel to count
EVEN_RISE = 0.2            # most the rise heights of a depth region may vary (std over mean): a flight's rises are one height
MIN_RISE = 0.1             # yalm a depth window climbs per period (v1's MIN_RISE): relief on flat paving is not a flight
MIN_SPREAD = {'colour': 4.0, 'depth': 0.02}   # residual std below this (luminance 0-255, yalm) is a plain window
TURN = 10.0                # degrees either side of the windows' direction searched for a region's own
MERGE_GAP = 2.0            # yalm between the rectangles of two regions that are joined (a post or a planter)
DIR_TOL = 15.0             # degrees, neighbours in one region
PERIOD_TOL = 0.25          # relative period difference of neighbours
MIN_AREA = 2.0             # yalm², the region's centre cells
MIN_PERIODS = 3.0          # region length across the stripes, in periods
UP_MIN = 0.2               # yalm between the two ends for an `up`
OVERLAY = 2048             # px, side of the overlay image
SIGNALS = ('depth', 'colour')   # a window found by both takes the depth's direction and period


def luminance(rgb):
    return rgb[..., 0] * 0.299 + rgb[..., 1] * 0.587 + rgb[..., 2] * 0.114


def analyse(win, mask, ppy, min_spread=0.0, min_coherence=0.0):
    """(direction across the stripes in radians [0, pi), period in yalm, peak, coherence, spread, rise per period)
    of one window, or None. `win` is the signal (float, NaN allowed), `mask` the pixels to use; `ppy` pixels per
    yalm. A window whose residual spread or coherence is under the minimums stops before its profile is built: most
    windows of a map end there."""
    ok = mask & np.isfinite(win)
    if ok.sum() < 16:
        return None
    ys, xs = np.nonzero(ok)
    v = win[ok].astype(np.float64)
    a = np.column_stack([np.ones_like(v), xs, ys])
    coef, *_ = np.linalg.lstsq(a, v, rcond=None)
    res = np.zeros(win.shape)
    res[ok] = v - a @ coef
    spread = float(res[ok].std())
    if spread < max(min_spread, 1e-6):
        return None                                    # a plane, or plain: nothing across it
    gy, gx = np.gradient(res)
    inner = ndimage.binary_erosion(ok, iterations=1)
    if inner.sum() < 16:
        return None
    jxx, jyy, jxy = (gx[inner] ** 2).sum(), (gy[inner] ** 2).sum(), (gx[inner] * gy[inner]).sum()
    tr = jxx + jyy
    if tr <= 0:
        return None
    coh = math.sqrt((jxx - jyy) ** 2 + 4 * jxy ** 2) / tr
    if coh < min_coherence:
        return None
    theta = 0.5 * math.atan2(2 * jxy, jxx - jyy) % math.pi
    c, s = math.cos(theta), math.sin(theta)
    t = np.rint(xs * c + ys * s).astype(int)
    t -= t.min()
    n = np.bincount(t)
    prof = np.bincount(t, weights=res[ok]) / np.maximum(n, 1)
    raw = np.bincount(t, weights=v) / np.maximum(n, 1)
    good = n >= 3
    # The profile's first difference: risers become a spike train and stripes stay stripes, while a ramp, a lighting
    # gradient or the bend where a flight meets flat floor drop out.
    prof = np.convolve(np.diff(prof), [0.25, 0.5, 0.25], mode='same')
    good = good[1:] & good[:-1]
    lo, hi = max(int(math.floor(LAG[0] * ppy)), 2), int(math.ceil(LAG[1] * ppy))
    if len(prof) < 2 * hi:
        return None
    ac = autocorrelation(np.where(good, prof, 0.0), good, hi + 1)
    for lag in range(lo, hi + 1):
        r = ac[lag]
        if not (np.isfinite(r) and r >= MIN_PEAK and r >= np.nan_to_num(ac[lag - 1], nan=-1)
                and r >= np.nan_to_num(ac[lag + 1], nan=-1)):
            continue
        if r - np.nanmin(ac[1:lag]) < MIN_PROMINENCE:
            continue
        y0, y2 = ac[lag - 1], ac[lag + 1]
        d = y0 - 2 * r + y2
        off = 0.5 * (y0 - y2) / d if np.isfinite(d) and d < 0 else 0.0
        period_px = lag + off
        k = max(int(round(period_px)), 1)
        span = good.nonzero()[0]
        first, last = raw[span[:k]].mean(), raw[span[-k:]].mean()
        rise = abs(last - first) * period_px / max(span[-1] - span[0] - k, 1)
        return theta, period_px / ppy, r, coh, spread, rise
    return None


def autocorrelation(prof, good, max_lag):
    """Pearson correlation of the profile with itself shifted by 0..max_lag bins, over the bins good at both ends
    (NaN where fewer than 8 are). Sums for every lag at once: correlations for the cross terms, cumulative sums for
    the rest."""
    g = good.astype(np.float64)
    x, x2 = prof * g, prof * prof * g
    n = len(prof)
    full = lambda a, b: np.correlate(b, a, mode='full')[n - 1:n + max_lag]   # sum_t a[t] b[t + lag]
    cnt, sxy = full(g, g), full(x, x)
    s1, s2 = full(x, g), full(g, x)                                           # sums of p[t] and p[t + lag]
    q1, q2 = full(x2, g), full(g, x2)
    with np.errstate(invalid='ignore', divide='ignore'):
        cov = sxy / cnt - (s1 / cnt) * (s2 / cnt)
        v1, v2 = q1 / cnt - (s1 / cnt) ** 2, q2 / cnt - (s2 / cnt) ** 2
        ac = cov / np.sqrt(v1 * v2)
    ac[(cnt < 8) | ~(v1 > 1e-12) | ~(v2 > 1e-12)] = np.nan
    ac[0] = 1.0
    return ac


def stripe_window(signals, mask, ppy):
    """The window's stripes on the first signal that has them: (signal, theta, period, peak, coherence), else None.
    Also returns which signals found stripes."""
    found = {}
    for name in SIGNALS:
        r = analyse(signals[name], mask, ppy, MIN_SPREAD[name], MIN_COHERENCE)
        if r is not None and (name != 'depth' or r[5] >= MIN_RISE):
            found[name] = r[:4]
    if not found:
        return None
    name = next(k for k in SIGNALS if k in found)
    return (name,) + found[name], sorted(found)


def scan(lum, depth, floor, height, ppy):
    """Stripe windows over a level: [{'i', 'j', 'x', 'y' (centre px), 'signal', 'signals', 'theta', 'period',
    'peak', 'coh'}]. `floor` is the walkable mask and `height` the collision height raster, both on one coarser grid
    (or the same one). A pixel counts when it is on the floor and its visual depth is within NEAR_FLOOR of the
    collision height, which drops railings, lamps and walls beside a flight but keeps treads over a smooth slope."""
    size = lum.shape[0]
    w = int(round(WINDOW * ppy))
    k = floor.shape[0] / size
    out = []
    for i, cy in enumerate(np.arange(w / 2, size - w / 2, STRIDE * ppy)):
        for j, cx in enumerate(np.arange(w / 2, size - w / 2, STRIDE * ppy)):
            if not floor[int(cy * k), int(cx * k)]:
                continue
            y0, x0 = int(cy - w / 2), int(cx - w / 2)
            yy = (np.arange(y0, y0 + w) * k).astype(int)
            xx = (np.arange(x0, x0 + w) * k).astype(int)
            m = floor[np.ix_(yy, xx)]
            if m.mean() < MIN_INSIDE:
                continue
            dw = np.asarray(depth[y0:y0 + w, x0:x0 + w], dtype=np.float32)
            if height is not None:
                with np.errstate(invalid='ignore'):
                    m = m & (np.abs(dw - height[np.ix_(yy, xx)]) <= NEAR_FLOOR)
            m = surface(dw, m)
            if m.mean() < MIN_SURFACE:
                continue
            r = stripe_window({'colour': lum[y0:y0 + w, x0:x0 + w], 'depth': dw}, m, ppy)
            if r is None:
                continue
            (name, theta, period, peak, coh), names = r
            out.append({'i': i, 'j': j, 'x': float(cx), 'y': float(cy), 'signal': name, 'signals': names,
                        'theta': theta, 'period': period, 'peak': peak, 'coh': coh})
    return out


def surface(depth, mask):
    """The part of the mask joined to the window's centre (or, when the centre is off it, its largest part) through
    neighbours less than MAX_STEP apart in depth: a flight without the street above its side wall or the pit below."""
    d = np.where(mask, depth, np.nan)
    jump = np.zeros(d.shape, bool)
    with np.errstate(invalid='ignore'):
        for axis in (0, 1):
            big = np.abs(np.diff(d, axis=axis)) > MAX_STEP
            if axis == 0:
                jump[1:] |= big
                jump[:-1] |= big
            else:
                jump[:, 1:] |= big
                jump[:, :-1] |= big
    lab, n = ndimage.label(mask & np.isfinite(d) & ~jump)
    if n == 0:
        return np.zeros_like(mask)
    c = lab[lab.shape[0] // 2, lab.shape[1] // 2]
    if c == 0:
        c = int(np.argmax(np.bincount(lab.ravel())[1:])) + 1
    return lab == c


def angle_diff(a, b):
    """Difference of two directions modulo pi, in degrees."""
    d = abs(a - b) % math.pi
    return math.degrees(min(d, math.pi - d))


def regions(windows):
    """Groups of neighbouring windows (8-connected on the window grid) with the same direction and period."""
    parent = list(range(len(windows)))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    at = {(w['i'], w['j']): n for n, w in enumerate(windows)}
    for n, w in enumerate(windows):
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                m = at.get((w['i'] + di, w['j'] + dj))
                if m is None or m <= n:
                    continue
                v = windows[m]
                if (angle_diff(w['theta'], v['theta']) <= DIR_TOL
                        and abs(w['period'] - v['period']) / max(w['period'], v['period']) <= PERIOD_TOL):
                    parent[find(m)] = find(n)
    groups = {}
    for n in range(len(windows)):
        groups.setdefault(find(n), []).append(windows[n])
    return list(groups.values())


def mean_direction(thetas):
    """Mean of directions modulo pi."""
    c, s = np.cos(2 * np.asarray(thetas)).mean(), np.sin(2 * np.asarray(thetas)).mean()
    return (0.5 * math.atan2(s, c)) % math.pi


def describe(group, ppy):
    """Direction, period (yalm) and the box (a0, a1, b0, b1) in px along the normal (a) and along the stripes (b) of a
    region: the centre cells (STRIDE yalm squares) of its windows."""
    theta = mean_direction([w['theta'] for w in group])
    period = float(np.median([w['period'] for w in group]))
    n, t = np.array([math.cos(theta), math.sin(theta)]), np.array([-math.sin(theta), math.cos(theta)])
    half = STRIDE * ppy / 2
    corners = np.array([(w['x'] + dx, w['y'] + dy) for w in group for dx in (-half, half) for dy in (-half, half)])
    a, b = corners @ n, corners @ t
    return theta, period, (a.min(), a.max(), b.min(), b.max())


def straighten(arr, theta, box, k=1.0):
    """arr sampled (nearest) on the box's px grid, rows along the stripes (b) and columns across them (a). `k` maps
    texture px to arr's grid."""
    a0, a1, b0, b1 = box
    n, t = np.array([math.cos(theta), math.sin(theta)]), np.array([-math.sin(theta), math.cos(theta)])
    aa, bb = np.meshgrid(np.arange(a0, a1), np.arange(b0, b1))
    x, y = aa * n[0] + bb * t[0], aa * n[1] + bb * t[1]
    r = np.clip((y * k).astype(int), 0, arr.shape[0] - 1)
    c = np.clip((x * k).astype(int), 0, arr.shape[1] - 1)
    return np.asarray(arr[r, c], dtype=np.float32)


def risers(prof, period_px):
    """Positions (index into prof) of the rises of a depth profile: 2-px sums of its first difference of at least
    MIN_RISE in the direction of the profile's net climb, local maxima, at least half a period apart."""
    dp = np.nan_to_num(np.diff(prof))
    dp = dp[:-1] + dp[1:]
    ok = np.nonzero(np.isfinite(prof))[0]
    if len(ok) < 2:
        return []
    if prof[ok[-1]] < prof[ok[0]]:
        dp = -dp
    out = []
    for i in np.argsort(-dp):
        if dp[i] < MIN_RISE:
            break
        if all(abs(i - j) >= max(2, 0.5 * period_px) for j in out):
            out.append(int(i))
    return sorted(out)


def stripe_span(prof, period_px):
    """(first, last) index of the stripes of a luminance profile: where the energy of its first difference, over one
    period, is at least a quarter of its median over the profile's best half."""
    q = np.nan_to_num(np.diff(prof)) ** 2
    k = max(int(round(period_px)), 1)
    e = np.convolve(q, np.ones(k) / k, mode='same')
    ref = np.median(np.sort(e)[len(e) // 2:])
    on = np.nonzero(e >= 0.25 * ref)[0]
    if len(on) == 0:
        return None
    mid = len(e) // 2
    lab, _ = ndimage.label(e >= 0.25 * ref)
    c = lab[mid] or lab[on[np.argmin(np.abs(on - mid))]]
    idx = np.nonzero(lab == c)[0]
    return int(idx[0]), int(idx[-1])


def patch(box, theta, lum, depth, floor, height, use_depth):
    """(signal, surface mask) straightened over the box: depth or luminance, and the floor pixels near the collision
    height on the surface joined to the box's centre."""
    k = floor.shape[0] / lum.shape[0]
    d = straighten(depth, theta, box)
    m = straighten(floor, theta, box, k) > 0.5
    if height is not None:
        with np.errstate(invalid='ignore'):
            m &= np.abs(d - straighten(height, theta, box, k)) <= NEAR_FLOOR
    m = surface(d, m)
    return (d if use_depth else straighten(lum, theta, box)), m


def column_profile(sig, m, median=False):
    """Mean (or median) of each column's surface pixels, NaN for a column less than 30% on the surface. The mean is
    sharpest when the columns lie exactly along the stripes; the median ignores the odd railing post or kerb that the
    masks keep."""
    cols = m.mean(axis=0) >= 0.3
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', RuntimeWarning)       # all-NaN columns
        v = (np.nanmedian if median else np.nanmean)(np.where(m, sig, np.nan), axis=0)
    return np.where(cols, v, np.nan)


def sharpness(prof):
    """Energy of the profile's first difference: highest when the profile is taken exactly across the stripes."""
    return float(np.nansum(np.diff(prof) ** 2))


def refine(box, theta, period, lum, depth, floor, height, ppy, use_depth):
    """(box, direction, treads) of a region, trimmed to its stripes, or None. The direction is searched within
    TURN degrees of the windows' mean for the sharpest profile across the box (window directions lean towards a
    flight's sides). With depth, the treads are the rises of the profile (one per tread, as v1 counted step lines)
    and the box runs from half a period before the first to half a period after the last; with colour only, the box
    is the span of the stripes and the count its length over the period. Along the stripes the box keeps the rows
    where the surface covers half of it."""
    a0, a1, b0, b1 = box
    p = period * ppy
    ca, cb = (a0 + a1) / 2, (b0 + b1) / 2
    half_a, half_b = (a1 - a0) / 2 + p, (b1 - b0) / 2
    centre = np.array([ca * math.cos(theta) - cb * math.sin(theta), ca * math.sin(theta) + cb * math.cos(theta)])
    best = None
    for dt in np.radians(np.arange(-TURN, TURN + 0.25, 0.5)):
        th = theta + dt
        n, t = np.array([math.cos(th), math.sin(th)]), np.array([-math.sin(th), math.cos(th)])
        bx = (centre @ n - half_a, centre @ n + half_a, centre @ t - half_b, centre @ t + half_b)
        sig, m = patch(bx, th, lum, depth, floor, height, use_depth)
        if m.sum() == 0:
            continue
        prof = column_profile(sig, m)
        sh = sharpness(prof)
        if best is None or sh > best[0]:
            best = (sh, th, bx, sig, m)
    if best is None:
        return None
    _, theta, box, sig, m = best
    prof = column_profile(sig, m, median=True)
    if use_depth:
        rs = risers(prof, p)
        if len(rs) < MIN_PERIODS:
            return None
        dp = np.abs(np.nan_to_num(np.diff(prof)))
        heights = dp[rs] + dp[np.array(rs) + 1]
        if np.std(heights) > EVEN_RISE * np.mean(heights):
            return None                                # rises of many heights: rock ledges, not a flight
        lo, hi, treads = rs[0] + 1 - p / 2, rs[-1] + 1 + p / 2, len(rs)
    else:
        span = stripe_span(prof, p)
        if span is None:
            return None
        lo, hi = span
        treads = int(round((hi - lo) / p))
    rows = m[:, int(max(lo, 0)):int(min(hi, m.shape[1]))].mean(axis=1) >= 0.5
    if not rows.any():
        return None
    ri = np.nonzero(rows)[0]
    return (box[0] + lo, box[0] + hi, box[2] + ri[0], box[2] + ri[-1] + 1), theta, treads


def corners(box, theta):
    a0, a1, b0, b1 = box
    n, t = np.array([math.cos(theta), math.sin(theta)]), np.array([-math.sin(theta), math.cos(theta)])
    return [tuple(a * n + b * t) for a, b in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))]


def climb(height, frame_px_per_px, centre, theta, half_px):
    """Map degrees (0 east, clockwise) towards the higher end, or None when the ends are within UP_MIN. The ends are
    read half_px either side of the centre, across the stripes, as the median of 3 x 3 frame pixels."""
    nx, ny = math.cos(theta), math.sin(theta)
    ends = []
    for sgn in (-1, 1):
        x = (centre[0] + sgn * half_px * nx) * frame_px_per_px
        y = (centre[1] + sgn * half_px * ny) * frame_px_per_px
        r, c = int(y), int(x)
        patch = height[max(r - 1, 0):r + 2, max(c - 1, 0):c + 2]
        ends.append(round(float(np.nanmedian(patch)), 3) if np.isfinite(patch).any() else None)
    if None in ends or abs(ends[1] - ends[0]) < UP_MIN:
        return None, ends
    deg = math.degrees(theta) % 360
    return round(deg if ends[1] > ends[0] else (deg + 180) % 360, 1), ends


def merge(found, ppy):
    """Regions that touch (within MERGE_GAP yalm), with the same direction and period, joined: [(member regions)].
    One flight split by a lamp post, or the pieces of a curved bridge, become one."""
    polys = [shapely.Polygon(r['rect']) for r in found]
    parent = list(range(len(found)))

    def find(a):
        while parent[a] != a:
            a = parent[a]
        return a

    for i in range(len(found)):
        for j in range(i + 1, len(found)):
            a, b = found[i], found[j]
            if (polys[i].distance(polys[j]) <= MERGE_GAP * ppy and angle_diff(a['theta'], b['theta']) <= DIR_TOL
                    and abs(a['tread_yalm'] - b['tread_yalm']) / max(a['tread_yalm'], b['tread_yalm']) <= PERIOD_TOL):
                parent[find(j)] = find(i)
    groups = {}
    for i in range(len(found)):
        groups.setdefault(find(i), []).append(found[i])
    return list(groups.values())


def region(group, box, theta, period, lum, depth, floor, height, ppy, frame_px_per_px):
    """A region dict from its windows and box, or None when refining finds no stairs."""
    names = {}
    for w in group:
        for n in w['signals']:
            names[n] = names.get(n, 0) + 1
    signal = sorted(n for n, c in names.items() if c >= len(group) / 3) or [max(names, key=names.get)]
    got = refine(box, theta, period, lum, depth, floor, height, ppy, 'depth' in signal)
    if got is None:
        return None
    box, theta, treads = got
    across = (box[1] - box[0]) / ppy
    if across / period < MIN_PERIODS:
        return None
    a, b = (box[0] + box[1]) / 2, (box[2] + box[3]) / 2
    centre = (a * math.cos(theta) - b * math.sin(theta), a * math.sin(theta) + b * math.cos(theta))
    up, ends = (None, None) if height is None else climb(height, frame_px_per_px, centre, theta,
                                                         max(across / 2 - 0.5, 0.25) * ppy)
    return {'rect': corners(box, theta), 'theta': theta, 'tread_yalm': period, 'across': across, 'treads': treads,
            'signal': signal[0] if len(signal) == 1 else 'both', 'windows': group,
            'score': float(np.mean([w['peak'] * w['coh'] for w in group])), 'up': up, 'ends': ends,
            'centre': centre}


def detect(lum, depth, floor, height, ppy, frame_px_per_px):
    """Stair regions of one level: ([region dicts], windows). Coordinates are px of the texture grid."""
    windows = scan(lum, depth, floor, height, ppy)
    args = (lum, depth, floor, height, ppy, frame_px_per_px)
    found = []
    for group in regions(windows):
        if len(group) * STRIDE ** 2 < MIN_AREA:
            continue
        theta, period, box = describe(group, ppy)
        r = region(group, box, theta, period, *args)
        if r is not None:
            found.append(r)
    out = []
    for parts in merge(found, ppy):
        if len(parts) == 1:
            out.append(parts[0])
            continue
        group = [w for r in parts for w in r['windows']]
        theta = mean_direction([r['theta'] for r in parts])
        n, t = np.array([math.cos(theta), math.sin(theta)]), np.array([-math.sin(theta), math.cos(theta)])
        pts = np.array([c for r in parts for c in r['rect']])
        box = ((pts @ n).min(), (pts @ n).max(), (pts @ t).min(), (pts @ t).max())
        r = region(group, box, theta, float(np.median([r['tread_yalm'] for r in parts])), *args)
        out.extend([r] if r is not None else parts)
    for r in out:
        r['windows'] = len(r['windows'])
    return out, windows


def tread_lines(geom, direction, treads):
    """One line per tread across a stair region's rectangle (map units), at the middle of each period, so the first
    and last sit half a period inside its ends, where `refine` put the first and last rise."""
    a = math.radians(direction)
    n, t = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    pts = np.asarray(geom.exterior.coords)
    pa, pb = pts @ n, pts @ t
    out = []
    for k in range(treads):
        s = pa.min() + (k + 0.5) * (pa.max() - pa.min()) / treads
        out.append(shapely.LineString([tuple(s * n + pb.min() * t), tuple(s * n + pb.max() * t)]))
    return out


def build(bundle):
    from .check import fill_mask
    from .heights import floor_levels
    t0 = time.time()
    frame = bundle.frame()
    g = grids(frame['s'])['texture']
    ppy = frame['s'] * g / 512                     # texture px per yalm
    mu = 512 / g                                   # map units per texture px
    walk = bundle.read_features('geometry', 'walkable.geojson')
    feats, out, debug = [], {}, {}
    overlay = None
    for lev in floor_levels(bundle):
        if not bundle.exists('texture', f'L{lev}.depth.npy'):
            continue
        lum, small = read_luminance(bundle, f'texturemap.L{lev}', g, OVERLAY)
        depth = np.load(bundle.path('texture', f'L{lev}.depth.npy'), mmap_mode='r')
        floor = fill_mask(union([f for f in walk if f['properties']['level'] == lev], {'walkable'}), 2048)
        height = np.load(bundle.path('heights', f'L{lev}.npy')) if bundle.exists('heights', f'L{lev}.npy') else None
        fpp = (height.shape[0] / g) if height is not None else 1.0
        found, windows = detect(lum, depth, floor, height, ppy, fpp)
        debug[f'L{lev}'] = [{k: (round(v, 3) if isinstance(v, float) else v) for k, v in w.items()} for w in windows]
        for r in found:
            poly = shapely.Polygon([(x * mu, y * mu) for x, y in r['rect']])
            feats.append(feature(stable_id('stairs', lev, poly), 'stairs', poly, level=lev, treads=r['treads'],
                                 tread_yalm=round(r['tread_yalm'], 3), direction=round(math.degrees(r['theta']), 1),
                                 up=r['up'], signal=r['signal'], score=round(r['score'], 3)))
        out[f'L{lev}_regions'] = len(found)
        out[f'L{lev}_windows'] = len(windows)
        if lev == 0:
            overlay = draw_overlay(small, found, windows, g // OVERLAY)
    feats.sort(key=lambda f: f['id'])
    bundle.write_features(feats, 'geometry', 'stairs.geojson')
    if overlay is not None:
        overlay.save(bundle.path('stairs', 'overlay.png'))
    bundle.write_json(debug, 'stairs', 'windows.json')
    out['regions'] = len(feats)
    bundle.log('stairs', t0, **out)
    return {'regions': len(feats), 'features': feats, **out}


def read_luminance(bundle, name, g, small_side):
    """(uint8 luminance on the texture grid, the map at small_side px), read one imgio part and 1024 rows at a time,
    so a 32768-px map needs 1 GiB, not the 12 of its float RGB."""
    lum = np.empty((g, g), np.uint8)
    down = max(g // small_side, 1)
    small = np.empty((g // down, g // down, 3), np.uint8)
    weights = np.array([0.299, 0.587, 0.114], np.float32)
    for _, x, y, w, h in imgio.windows(g, g):
        part, _ = imgio.read_image(bundle.zone, name, (x, y, w, h))
        for r in range(0, h, 1024):
            lum[y + r:y + r + 1024, x:x + w] = np.rint(part[r:r + 1024, :, :3].astype(np.float32) @ weights)
        small[y // down:(y + h) // down, x // down:(x + w) // down] = part[::down, ::down, :3]
    return lum, small


def draw_overlay(small, found, windows, down):
    """The level's texture map at 1/down (small), stripe windows as ticks along their stripes (depth blue, colour
    orange), regions as red rectangles with their tread counts and climbing direction."""
    img = Image.fromarray(small).convert('RGBA')
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for w in windows:
        tx, ty = -math.sin(w['theta']) * 3, math.cos(w['theta']) * 3
        x, y = w['x'] / down, w['y'] / down
        d.line([(x - tx, y - ty), (x + tx, y + ty)], fill=(40, 90, 230, 230) if w['signal'] == 'depth'
               else (240, 140, 20, 230), width=1)
    for r in found:
        pts = [(x / down, y / down) for x, y in r['rect']]
        d.polygon(pts, outline=(220, 20, 20, 255))
        cx, cy = r['centre'][0] / down, r['centre'][1] / down
        d.text((cx + 3, cy - 5), f"{r['treads']}", fill=(220, 20, 20, 255))
        if r['up'] is not None:
            a = math.radians(r['up'])
            d.line([(cx, cy), (cx + 8 * math.cos(a), cy + 8 * math.sin(a))], fill=(220, 20, 20, 255), width=2)
    img.alpha_composite(layer)
    return img
