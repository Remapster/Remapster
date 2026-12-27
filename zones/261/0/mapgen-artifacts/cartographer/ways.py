"""The ways as shapes: ground under LEVEL between the banks, over SEA at the bays. Prints rings; draft only."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import contourpy
import numpy as np
import shapely
from scipy.ndimage import gaussian_filter
from shapely.geometry import Polygon, box
import measure

X0, Y0, X1, Y1 = 560, 592, 1600, 1500
SEA = -4.0


def field(sigma=1.2, land=7.0):
    f, k, o = measure.heights('ground', X0, Y0, X1, Y1)
    k = int(k)
    n = 2                                            # 2 samples per px
    q = k // n
    h, w = f.shape[0] // q * q, f.shape[1] // q * q
    f = np.nanmean(f[:h, :w].reshape(h // q, q, w // q, q), axis=(1, 3))
    u, v = np.meshgrid(X0 + (np.arange(f.shape[1]) + .5) / n, Y0 + (np.arange(f.shape[0]) + .5) / n)
    empty = ~np.isfinite(f)
    sea = ((u > 1471) & (v > 928)) | ((u > 1539) & (v > 897)) | ((u > 1396) & (v > 1311)) | ((u > 1440) & (v > 1000))
    f[empty & sea] = -11
    f[empty & ~sea] = land
    f = np.clip(f, -11, land + 3)
    return gaussian_filter(f, sigma * n), u[0], v[:, 0]


def under(f, x, y, level):
    """The ground under a height, as polygons."""
    g = contourpy.contour_generator(x, y, np.pad(f[1:-1, 1:-1], 1, constant_values=50), fill_type='OuterOffset')
    pts, offs = g.filled(-1000, level)
    return shapely.union_all([Polygon(p[a[0]:a[1]], [p[s:e] for s, e in zip(a[1:-1], a[2:])]).buffer(0)
                              for p, a in zip(pts, offs)])


def smooth(g, r):
    return g.buffer(r).buffer(-2 * r).buffer(r)


def rings(g, tol, min_hole=60, min_piece=150):
    out = []
    for p in getattr(g, 'geoms', [g]):
        if p.area < min_piece:
            continue
        out.append(Polygon(p.exterior, [h for h in p.interiors if Polygon(h).area > min_hole]).simplify(tol))
    return out


def shapes(level=1.8, r=1.2):
    f, x, y = field()
    low = under(f, x, y, level)
    sea = under(f, x, y, SEA).intersection(box(1300, 890, X1, Y1))
    return low, sea


if __name__ == '__main__':
    lv = float(sys.argv[1])
    low, sea = shapes(lv)
    w = smooth(low.difference(sea), 2.0)
    for p in rings(w, 1.0):
        print([round(b) for b in p.bounds], 'area', round(p.area), 'pts', len(p.exterior.coords),
              'holes', [(round(Polygon(h).area), [round(b) for b in h.bounds]) for h in p.interiors])
