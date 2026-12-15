"""The `heights` stage (SPEC.md 6.5): a height raster per level from the kept floor triangles, and a hillshade.

heights/L<k>.npy is float32 yalms on the frame grid (2048 by default), NaN where the level has no floor. The highest
surface wins inside a level. heights/L<k>.png previews it, heights/hillshade.png shades level 0 (azimuth 315°,
altitude 45°, slope in yalms) with the gaps filled from the nearest floor.
"""
import time

import numpy as np
from PIL import Image
from scipy import ndimage

from . import collision
from .raster import cover, zbuffer
from .walkable import projected

AZIMUTH, ALTITUDE = 315.0, 45.0


def level_raster(tri2d, h, grid):
    """Highest floor per pixel of the given triangles: (grid, grid) float32, NaN off the floor."""
    k = grid / 512.0
    t, r, c, z = cover(tri2d * k, h, (grid, grid), centroids=True)
    zb, _ = zbuffer(t, r, c, z, (grid, grid))
    return zb


def fill_nearest(a):
    """NaN cells take the value of the nearest finite cell."""
    bad = np.isnan(a)
    if not bad.any() or bad.all():
        return np.where(bad, 0.0, a).astype(np.float32)
    idx = ndimage.distance_transform_edt(bad, return_distances=False, return_indices=True)
    return a[tuple(idx)].astype(np.float32)


def hillshade(h, px_per_yalm, azimuth=AZIMUTH, altitude=ALTITUDE):
    """8-bit hillshade of a filled height raster (rows run south, columns east)."""
    dy, dx = np.gradient(h.astype(float), 1.0 / px_per_yalm)    # per yalm
    slope = np.arctan(np.hypot(dx, dy))
    aspect = np.arctan2(-dx, dy)                                 # image rows grow south
    az, alt = np.radians(360.0 - azimuth + 90.0), np.radians(altitude)
    shade = np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az - aspect)
    return (np.clip(shade, 0, 1) * 255).astype(np.uint8)


def preview(h, lo, hi):
    """Height preview: low blue to high orange, transparent off the floor."""
    t = np.nan_to_num(np.clip((h - lo) / max(hi - lo, 1e-6), 0, 1))
    rgba = np.zeros(h.shape + (4,), np.uint8)
    rgba[..., 0] = (40 + 200 * t).astype(np.uint8)
    rgba[..., 1] = (90 + 80 * np.sin(np.pi * t)).astype(np.uint8)
    rgba[..., 2] = (220 - 190 * t).astype(np.uint8)
    rgba[..., 3] = np.where(np.isnan(h), 0, 255)
    return rgba


def build(bundle):
    t0 = time.time()
    frame = bundle.frame()
    grid = frame['grid']
    tris = collision.load(bundle.path('collision.npz'))
    with np.load(bundle.path('geometry', 'kept.npz')) as z:
        kept, level = z['tri'], z['level']
    tri2d = projected(tris, frame, kept)
    h = np.stack([tris[k][kept, 2] for k in ('a', 'b', 'c')], axis=1)
    out = {}
    levels = sorted(set(level.tolist())) or [0]
    lo, hi = (float(h.min()), float(h.max())) if len(h) else (0.0, 1.0)
    for lev in levels:
        sel = level == lev
        r = level_raster(tri2d[sel], h[sel], grid)
        np.save(bundle.path('heights', f'L{lev}.npy'), r)
        Image.fromarray(preview(r, lo, hi)).save(bundle.path('heights', f'L{lev}.png'))
        out[f'L{lev}_px'] = int(np.isfinite(r).sum())
    l0 = np.load(bundle.path('heights', f'L{levels[0]}.npy'))
    Image.fromarray(hillshade(fill_nearest(l0), frame['s'] * grid / 512)).save(bundle.path('heights', 'hillshade.png'))
    bundle.log('heights', t0, levels=len(levels), **out)
    return out
