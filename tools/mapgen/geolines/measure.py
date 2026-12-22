"""How good a set of traced lines is, measured on the union of the lines (Akaden's rule: never per drawn sample, which
rewards duplicates and zig-zags).

quality(lines) -> counts, on one layer's lines (2D or 3D point arrays; closed ones repeat no point):
    lines        lines as drawn
    length_px    total drawn length
    union_px     length of their union: where two lines overlap, once
    strokes      continuous strokes of the union: the lines noded where they meet and merged through every point
                 where exactly two pieces meet (a T or a cross ends strokes; a corner does not)
    short        lines under SHORT px (fragments a reader sees as specks)
    free_ends    ends of lines that touch no other line (within TOUCH px) and are not closed
    specks       open lines under SPECK px touching no other line at either end (a tick in a lawn, a crate side)
    crossings    proper crossings of two lines on one level (an end on a line is a touch, not a crossing)
    dup_px       length of line running within DUP px of, and parallel within DUP_DEG to, another line (or to a far
                 part of itself): duplicate or near-parallel strokes
    dup_lines    lines with at least half their length duplicated so
"""
import numpy as np
import shapely

SHORT = 8.0          # px
SPECK = 25.0         # px (about 8 yalm on a 2048 px frame of 3.2 px a yalm)
TOUCH = 1.0          # px
DUP = 3.0            # px
DUP_DEG = 20.0       # degrees
LEVEL_DH = 2.0       # yalm: as clean.LEVEL_DH


def _samples(P, closed, step=1.0):
    R = np.vstack([P, P[:1]]) if closed else P
    pts, dirs, s = [], [], []
    acc = 0.0
    for a, b in zip(R[:-1, :2], R[1:, :2]):
        L = float(np.hypot(*(b - a)))
        if L < 1e-9:
            continue
        n = max(1, int(np.ceil(L / step)))
        t = (np.arange(n) + 0.5) / n
        pts.append(a + t[:, None] * (b - a))
        dirs.append(np.tile((b - a) / L, (n, 1)))
        s.append(acc + t * L)
        acc += L
    if not pts:
        return np.zeros((0, 2)), np.zeros((0, 2)), np.zeros(0), 0.0
    return np.vstack(pts), np.vstack(dirs), np.concatenate(s), acc


def quality(lines, closed=None, heights=None):
    """Counts of the module notes. lines: [points (K,2|3)]; closed: [bool] (default all open); heights: [h] per line
    (default the median of a third column, else 0)."""
    n = len(lines)
    closed = list(closed) if closed is not None else [False] * n
    P = [np.asarray(p, float) for p in lines]
    if heights is None:
        heights = [float(np.median(p[:, 2])) if p.shape[1] > 2 else 0.0 for p in P]
    out = {'lines': n, 'length_px': 0.0, 'union_px': 0.0, 'strokes': 0, 'short': 0, 'free_ends': 0, 'specks': 0,
           'crossings': 0, 'dup_px': 0.0, 'dup_lines': 0}
    if not n:
        return out
    geoms = [shapely.LineString(np.vstack([p[:, :2], p[:1, :2]]) if c else p[:, :2]) for p, c in zip(P, closed)]
    lens = np.array([g.length for g in geoms])
    out['length_px'] = round(float(lens.sum()), 1)
    out['short'] = int((lens < SHORT).sum())
    union = shapely.unary_union(geoms)
    out['union_px'] = round(float(union.length), 1)
    merged = shapely.line_merge(union)
    out['strokes'] = len(shapely.get_parts(merged))
    tree = shapely.STRtree(geoms)
    for i, (p, c) in enumerate(zip(P, closed)):
        if c:
            continue
        free = 0
        for e in (p[0, :2], p[-1, :2]):
            near = tree.query(shapely.Point(e), predicate='dwithin', distance=TOUCH)
            if not any(j != i for j in near):
                free += 1
        out['free_ends'] += free
        out['specks'] += int(free == 2 and lens[i] < SPECK)
    # proper crossings, one level
    for i, g in enumerate(geoms):
        for j in tree.query(g, predicate='crosses'):
            if j <= i or abs(heights[i] - heights[j]) > LEVEL_DH:
                continue
            x = g.intersection(geoms[j])
            for q in shapely.get_parts(x):
                if q.geom_type != 'Point':
                    continue
                ends = [shapely.Point(a) for a in (P[i][0, :2], P[i][-1, :2], P[j][0, :2], P[j][-1, :2])]
                if not any(q.distance(e) < 1e-6 for e in ends):
                    out['crossings'] += 1
    # duplicate / near-parallel strokes
    segs, own, A, B = [], [], [], []
    for i, (p, c) in enumerate(zip(P, closed)):
        R = np.vstack([p[:, :2], p[:1, :2]]) if c else p[:, :2]
        for a, b in zip(R[:-1], R[1:]):
            if np.hypot(*(b - a)) > 1e-9:
                A.append(a)
                B.append(b)
                own.append(i)
    A, B, own = np.array(A).reshape(-1, 2), np.array(B).reshape(-1, 2), np.array(own, int)
    stree = shapely.STRtree(shapely.linestrings(np.stack([A, B], 1)))
    cos_par = np.cos(np.radians(DUP_DEG))
    dup_total = 0.0
    for i, (p, c) in enumerate(zip(P, closed)):
        q, d, s, L = _samples(p[:, :2], c)
        if not len(q):
            continue
        si, sj = stree.query(shapely.points(q), predicate='dwithin', distance=DUP)
        o = own[sj]
        dd = B[sj] - A[sj]
        dl = np.maximum(np.hypot(dd[:, 0], dd[:, 1]), 1e-12)
        par = np.abs(np.einsum('ij,ij->i', d[si], dd)) / dl >= cos_par
        # a line beside a far part of itself (folding back): its own segments whose foot is far along it
        t = np.clip(np.einsum('ij,ij->i', q[si] - A[sj], dd) / dl ** 2, 0, 1)
        foot = A[sj] + t[:, None] * dd
        across = np.hypot(*(q[si] - foot).T)
        self_ok = np.zeros(len(si), bool)
        if (o == i).any():
            seg_start = np.flatnonzero(own == i)[0]
            R = np.vstack([p[:, :2], p[:1, :2]]) if c else p[:, :2]
            seg = np.hypot(*np.diff(R, axis=0).T)
            seg = seg[seg > 1e-9]                     # as the segments listed above
            cum = np.r_[0, np.cumsum(seg)]
            k = np.clip(sj - seg_start, 0, len(cum) - 2)
            fs = cum[k] + t * np.hypot(*dd.T)
            ds = np.abs(s[si] - fs)
            if c:
                ds = np.minimum(ds, L - ds)
            self_ok = (o == i) & (ds > 3 * DUP) & (ds > 3 * across)
        hit = np.zeros(len(q), bool)
        m = par & ((o != i) | self_ok)
        hit[si[m]] = True
        dl_i = L / len(q)
        dup = float(hit.sum()) * dl_i
        dup_total += dup
        out['dup_lines'] += int(dup >= 0.5 * L)
    out['dup_px'] = round(dup_total, 1)
    return out


def read_svg(path):
    """{layer: (points [K,2], closed [bool], heights [h])} of a walls.svg."""
    import re
    import xml.etree.ElementTree as ET
    ns = '{http://www.w3.org/2000/svg}'
    out = {}
    for g in ET.parse(path).getroot().iter(f'{ns}g'):
        gid = g.get('id', '')
        name = gid[len('walls-'):] if gid.startswith('walls-') else gid
        for p in g.iter(f'{ns}path'):
            d = p.get('d', '')
            nums = [float(x) for x in re.findall(r'-?\d+(?:\.\d+)?(?:e-?\d+)?', d)]
            pts = np.array(list(zip(nums[0::2], nums[1::2]))).reshape(-1, 2)
            if len(pts) < 2:
                continue
            L = out.setdefault(name, ([], [], []))
            L[0].append(pts)
            L[1].append('Z' in d.upper())
            L[2].append(float(p.get('data-h') or 0.0))
    return out


def svg_quality(path):
    """{layer: quality} of a walls.svg."""
    return {name: quality(*v) for name, v in read_svg(path).items()}


KEYS = ('lines', 'length_px', 'union_px', 'strokes', 'short', 'free_ends', 'specks', 'crossings', 'dup_px', 'dup_lines')


def text(q):
    """One line per layer of svg_quality's counts."""
    return '\n'.join(f'{name}: ' + ', '.join(f'{k} {v[k]:g}' for k in KEYS) for name, v in q.items())
