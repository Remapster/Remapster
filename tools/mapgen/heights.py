"""The `heights` stage (SPEC-v1.md 6.5): a height raster per level from the kept floor triangles, and a hillshade.

heights/L<k>.npy is float32 yalms on the frame grid (2048 by default), NaN where the level has no floor. The highest
surface wins inside a level. heights/L<k>.png previews it, heights/hillshade.png shades level 0 (azimuth 315°,
altitude 45°, slope in yalms) with the gaps filled from the nearest floor. These stay in the map's cache folder (bundle.work_root).

The data of record is zones/<zone>/<id>/heightmap.L<k>.webp (SPEC v2 sections 5 and 6): 8-bit, on the height grid
G_d, one per level that has floor in walkable.geojson (so without what is marked as not floor, notfloor.py); files of
other levels are removed. They are compose's tone source, committed for every map, so a clean checkout shades the same
as one with the cache (SPEC 23). A map with an extraction (trim.json, SPEC 16) also has its layer height maps, rebuilt from trim.json in the map's cache folder
(Bundle.extract); the agents get those instead.
"""
import glob
import os
import time

import numpy as np
from PIL import Image

from . import collision, imgio
from .frame import grids
from .raster import cover, zbuffer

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
    from scipy import ndimage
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


def floor_levels(bundle):
    """Levels with a walkable piece in walkable.geojson."""
    return sorted({f['properties']['level'] for f in bundle.read_features('geometry', 'walkable.geojson')
                   if f['properties']['kind'] == 'walkable'})


def publish(bundle, frame, rasters):
    """heightmap.L<k>.webp and its sidecar for each level with floor, in the map's folder in zones/; {level: sidecar}. Stale levels
    are removed, and so are level maps an earlier version left in the cache's heights/."""
    g = grids(frame['s'])['height']
    folder = bundle.zone
    keep = {}
    for lev in floor_levels(bundle):
        if lev not in rasters:
            continue
        r = rasters[lev]() if callable(rasters[lev]) else rasters[lev]
        keep[lev] = imgio.write_height(folder, f'heightmap.L{lev}', r, {
            'frame': os.path.relpath(os.path.join(bundle.zone, 'frame.json'), folder), 'grid': g,
            'px_per_yalm': round(frame['s'] * g / 512, 4), 'level': lev, 'cut': None,
            'source': {'tiers': frame['tiers'], 'tool': 'tools/mapgen heights'}})
    for d in (folder, bundle.path('heights')):
        for p in glob.glob(os.path.join(glob.escape(d), 'heightmap.L*.json')):
            name = os.path.basename(p)[:-5]
            if d != folder or int(name.split('.L')[1]) not in keep:
                imgio.remove_image(d, name)
    return keep


def build(bundle):
    t0 = time.time()
    frame = bundle.frame()
    grid = frame['grid']
    tris = collision.load(bundle.path('collision.npz'))
    with np.load(bundle.path('geometry', 'kept.npz')) as z:
        kept, level = z['tri'], z['level']
    from .walkable import projected
    tri2d = projected(tris, frame, kept)
    h = np.stack([tris[k][kept, 2] for k in ('a', 'b', 'c')], axis=1)
    out = {}
    levels = sorted(set(level.tolist())) or [0]
    lo, hi = (float(h.min()), float(h.max())) if len(h) else (0.0, 1.0)
    g_d = grids(frame['s'])['height']
    rasters = {}
    for lev in levels:
        sel = level == lev
        r = level_raster(tri2d[sel], h[sel], grid)
        np.save(bundle.path('heights', f'L{lev}.npy'), r)
        Image.fromarray(preview(r, lo, hi)).save(bundle.path('heights', f'L{lev}.png'))
        out[f'L{lev}_px'] = int(np.isfinite(r).sum())
        rasters[lev] = r if g_d == grid else (lambda sel=sel: level_raster(tri2d[sel], h[sel], g_d))
    for p in glob.glob(os.path.join(glob.escape(os.path.dirname(bundle.path('heights', 'L0.npy'))), 'L*.*')):
        if os.path.basename(p).split('.')[0] not in {f'L{k}' for k in levels}:
            os.remove(p)                        # a level that has no floor any more (notfloor.py)
    published = publish(bundle, frame, rasters)
    out['published'] = ','.join(f'L{k}' for k in published) or None
    l0 = np.load(bundle.path('heights', f'L{levels[0]}.npy'))
    Image.fromarray(hillshade(fill_nearest(l0), frame['s'] * grid / 512)).save(bundle.path('heights', 'hillshade.png'))
    bundle.log('heights', t0, levels=len(levels), **out)
    return out
