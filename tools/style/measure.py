"""Measure colours and line widths off the hand-drawn maps for the style sheet.

Run from the repo root:  python3 -I tools/style/measure.py [--crops DIR]
Prints JSON: one entry per sample with the measured value. With --crops, also saves each sample box
as a PNG so you can check that the box holds what its name says.

Boxes are (x, y, w, h) in the 2048 px art.
- "fill" samples take the median colour of the box.
- "ink" samples take the median of the darkest 4% of the box (strokes and letters, not the paper behind them).
- "shade" samples take the median of the 12th-18th luminance percentile: the mid-tone of a painted wash.
- "hue" samples take the median of pixels inside a hue/saturation window (gold buildings, green ponds).
- "width" samples measure dark runs along rows or columns and report the most common run length in px.
"""
import argparse
import colorsys
import json
import os
from collections import Counter

import numpy as np
from PIL import Image

MAPS = 'addons/remapster/img/maps'

# name: (kind, [(map, box), ...], extra)
SAMPLES = {
    # parchment
    'paper.default': ('fill', [('151_1', (300, 1300, 300, 300)), ('100', (200, 1500, 300, 300)), ('230', (1500, 1600, 300, 250))], None),
    'paper.shadowreign': ('fill', [('80', (300, 1300, 200, 200))], None),
    'paper.abyssea': ('fill', [('15', (300, 1000, 200, 200))], None),
    'paper.dynamis': ('fill', [('185', (300, 1300, 200, 200))], None),
    'paper.escha': ('fill', [('288', (300, 1300, 200, 200))], None),
    # walkable fills
    'floor.dungeon': ('fill', [('151_1', (980, 1000, 60, 60))], None),
    'floor.town': ('fill', [('230', (1030, 1050, 40, 40)), ('230', (1220, 1050, 40, 40))], None),
    'floor.field_centre': ('fill', [('103', (1150, 900, 80, 60)), ('103', (1500, 1000, 60, 40))], None),
    'floor.field_edge': ('hue', [('111', (700, 600, 800, 800)), ('4_1', (700, 700, 300, 600))], (25, 45, 0.45, 1.0, 0.0, 0.85)),
    # water
    'water.sea': ('fill', [('103', (1000, 1400, 80, 60)), ('4_1', (1100, 1000, 80, 80)), ('118', (1020, 1430, 80, 60))], None),
    'water.city': ('fill', [('235', (500, 1240, 50, 40))], None),
    'water.pond': ('fill', [('100', (930, 1325, 40, 20))], None),
    'vegetation.grass': ('hue', [('241', (930, 700, 120, 300))], (55, 110, 0.2, 1.0, 0.0, 1.0)),
    # buildings
    'building.gold': ('hue', [('241', (1000, 700, 1100, 800)), ('230', (1080, 1360, 120, 80))], (38, 52, 0.55, 1.0, 0.55, 1.0)),
    # relief and vegetation
    'mountain.wash': ('shade', [('123', (1280, 500, 400, 160))], None),
    'mountain.ink': ('ink', [('123', (1380, 480, 300, 150))], None),
    'tree.broadleaf_ink': ('ink', [('100', (780, 600, 300, 300))], None),
    'tree.canopy_fill': ('hue', [('123', (480, 900, 300, 300))], (30, 45, 0.45, 1.0, 0.6, 1.0)),
    'tree.palm_ink': ('ink', [('103', (900, 860, 120, 120)), ('103', (1240, 720, 100, 100))], None),
    # ink
    'ink.wall': ('ink', [('151_1', (850, 850, 450, 450))], None),
    'ink.coast': ('ink', [('103', (400, 700, 500, 300))], None),
    'ink.label': ('ink', [('230', (1190, 1500, 360, 70)), ('151_1', (260, 970, 320, 110))], None),
    'ink.label_light': ('ink', [('4_1', (710, 530, 280, 50)), ('100', (500, 1220, 180, 50))], None),
    'ink.exit_field': ('ink', [('230', (580, 1350, 200, 120)), ('252', (1100, 1220, 280, 120))], None),
    'ink.residential': ('ink', [('230', (1660, 330, 260, 110))], None),
    'ink.one_way': ('hue', [('123', (1300, 900, 200, 120)), ('123', (780, 1350, 100, 80))], (345, 15, 0.5, 1.0, 0.3, 0.8)),
    'ink.grid': ('ink', [('151_1', (300, 1300, 300, 300))], None),
    'ink.compass': ('ink', [('151_1', (1560, 1520, 340, 380))], None),
    # line widths at 2048 px
    'width.wall_dungeon': ('width', [('151_1', (850, 850, 450, 450))], None),
    'width.wall_town': ('width', [('230', (1300, 700, 400, 400))], None),
    'width.coast_field': ('width', [('103', (400, 700, 1100, 500))], None),
    'width.edge_snow': ('width', [('111', (700, 700, 700, 600))], None),
    'width.grid': ('width', [('151_1', (300, 1300, 300, 300))], None),
    'width.leader': ('width', [('230', (1340, 380, 60, 300))], None),
}


def load(name):
    return np.asarray(Image.open(os.path.join(MAPS, name + '.png')).convert('RGB'), dtype=np.float64)


def crop(img, box):
    x, y, w, h = box
    return img[y:y + h, x:x + w]


def hexcol(rgb):
    return '#%02x%02x%02x' % tuple(int(round(c)) for c in rgb)


def lum(px):
    return px @ np.array([0.2126, 0.7152, 0.0722])


def hsv(px):
    flat = px.reshape(-1, 3) / 255.0
    return np.array([colorsys.rgb_to_hsv(*p) for p in flat]).reshape(px.shape)


def sample_fill(px):
    return np.median(px.reshape(-1, 3), axis=0)


def sample_ink(px):
    flat = px.reshape(-1, 3)
    l = lum(flat)
    return np.median(flat[l <= np.percentile(l, 4)], axis=0)


def sample_shade(px):
    flat = px.reshape(-1, 3)
    l = lum(flat)
    return np.median(flat[(l >= np.percentile(l, 12)) & (l <= np.percentile(l, 18))], axis=0)


def sample_hue(px, win):
    h0, h1, s0, s1, v0, v1 = win
    flat = px.reshape(-1, 3)
    hv = hsv(px).reshape(-1, 3)
    h = hv[:, 0] * 360
    hue_ok = (h >= h0) & (h <= h1) if h0 <= h1 else (h >= h0) | (h <= h1)
    ok = hue_ok & (hv[:, 1] >= s0) & (hv[:, 1] <= s1) & (hv[:, 2] >= v0) & (hv[:, 2] <= v1)
    return np.median(flat[ok], axis=0) if ok.any() else None, int(ok.sum())


def runs(mask_line):
    out, n = [], 0
    for v in mask_line:
        if v:
            n += 1
        elif n:
            out.append(n)
            n = 0
    if n:
        out.append(n)
    return out


DARK = 0.6  # share of the paper-to-ink range a pixel must cross to count as a stroke; 0.6 leaves out the paler grid lines


def sample_width(px):
    l = lum(px)
    paper = np.percentile(l, 60)
    dark = l < paper - DARK * (paper - np.percentile(l, 1))
    c = Counter()
    for row in dark:
        c.update(r for r in runs(row) if r <= 16)
    for col in dark.T:
        c.update(r for r in runs(col) if r <= 16)
    total = sum(c.values()) or 1
    mode = c.most_common(1)[0][0] if c else None
    return mode, {k: round(v / total, 3) for k, v in sorted(c.items()) if v / total >= 0.04}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--crops')
    args = ap.parse_args()
    cache, out = {}, {}
    for name, (kind, boxes, extra) in SAMPLES.items():
        vals, info = [], []
        for m, box in boxes:
            img = cache.setdefault(m, load(m))
            px = crop(img, box)
            if args.crops:
                os.makedirs(args.crops, exist_ok=True)
                Image.fromarray(px.astype(np.uint8)).save(os.path.join(args.crops, f'{name}__{m}.png'))
            if kind == 'fill':
                vals.append(sample_fill(px))
            elif kind == 'ink':
                vals.append(sample_ink(px))
            elif kind == 'shade':
                vals.append(sample_shade(px))
            elif kind == 'hue':
                v, n = sample_hue(px, extra)
                info.append({'map': m, 'pixels': n})
                if v is not None:
                    vals.append(v)
            elif kind == 'width':
                mode, hist = sample_width(px)
                info.append({'map': m, 'mode_px': mode, 'share_by_run_px': hist})
        entry = {'kind': kind}
        if vals:
            entry['value'] = hexcol(np.mean(vals, axis=0))
            entry['per_map'] = [hexcol(v) for v in vals]
        if info:
            entry['detail'] = info
        out[name] = entry
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
