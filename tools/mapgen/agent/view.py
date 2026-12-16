"""Crops of this map for looking at it closely.

    python view.py <source> <u0> <v0> <size> [--layer L] [--over steps,drawing,decor] [--shifted] [--px N]

<source> is one of:
  texture   the textured top-down render of layer L
  gamemap   the game's own map; --shifted lines it up with the data (always use it for walls and label anchors)
  height    the height map of layer L: dark at its lowest walkable floor, light at its highest, white above that
            (walls, building bases), checkered where there is nothing
  preview   preview/map.png, the last `compose --preview`

The layers are the names in heightmap.<L>.webp here (the brief describes them); --layer defaults to the first.

(u0, v0) is the crop's top-left corner and <size> its side, in map units (the 512 space of drawing.svg). The crop is
written to views/<source>-<layer>-<u0>-<v0>-<size>.png, at most 1024 px (--px), with a ruler in map units on its
border. --over draws the height steps (blue: where the height map of the crop's layer ends or steps by more than
1 yalm between neighbouring pixels), the drawing (out/drawing.svg, or the approved drawing.svg here when out/ has
none) and/or the decor (out/decor.svg) on top; the last two need rsvg-convert. Reads only files in this folder. Needs
numpy and Pillow.
"""
import argparse
import glob
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
MARGIN = 28


def sidecar(name):
    with open(os.path.join(HERE, f'{name}.json'), encoding='utf-8') as fh:
        return json.load(fh)


def read_window(name, x, y, w, h):
    """Pixels [y:y+h, x:x+w] of an image here (tiled or not), RGBA; outside the image is transparent."""
    side = sidecar(name)
    cols, rows = side['size']
    out = np.zeros((h, w, 4), np.uint8)
    tiles = side['tiles'] or [{'file': f'{name}.webp', 'x': 0, 'y': 0, 'w': cols, 'h': rows}]
    for t in tiles:
        x0, y0 = max(x, t['x']), max(y, t['y'])
        x1, y1 = min(x + w, t['x'] + t['w']), min(y + h, t['y'] + t['h'])
        if x0 >= x1 or y0 >= y1:
            continue
        with Image.open(os.path.join(HERE, t['file'])) as im:
            part = np.asarray(im.crop((x0 - t['x'], y0 - t['y'], x1 - t['x'], y1 - t['y'])).convert('RGBA'))
        out[y0 - y:y1 - y, x0 - x:x1 - x] = part
    return out, side


def crop_source(name, u0, v0, size, shift=(0.0, 0.0)):
    """The map-unit square (u0, v0, size) of an image, sampled (u + dx, v + dy), at the image's own resolution."""
    side = sidecar(name)
    k = side['size'][0] / 512.0
    x, y = int(math.floor((u0 + shift[0]) * k)), int(math.floor((v0 + shift[1]) * k))
    n = max(1, int(round(size * k)))
    arr, _ = read_window(name, x, y, n, n)
    return arr


def layers():
    """The layer names of the height maps here, sorted."""
    names = [os.path.basename(p)[len('heightmap.'):-len('.json')] for p in glob.glob(os.path.join(HERE, 'heightmap.*.json'))]
    return sorted(names)


def floor_range(side):
    """(lo, hi) in yalm the height colours span: the layer's walkable floor when the sidecar gives it, else its min
    and max."""
    h = side['height']
    fl = (side.get('range') or {}).get('floor')
    return (fl[0], fl[1]) if fl else (h['min'], h['max'])


def height_colours(arr, side):
    """8-bit height -> dark brown at the lowest walkable floor to pale at the highest; above that white (walls,
    building bases); nothing checkered grey."""
    h = side['height']
    lo, hi = floor_range(side)
    f = h['min'] + arr[..., 0].astype(float) / 255 * (h['max'] - h['min'])
    t = np.clip((f - lo) / max(hi - lo, 1e-6), 0, 1)
    out = np.zeros(arr.shape[:2] + (4,), np.uint8)
    low, high = np.array([60, 35, 15]), np.array([255, 244, 214])
    out[..., :3] = (low + (high - low) * t[..., None]).astype(np.uint8)
    out[f > hi + 1.0, :3] = 255
    out[..., 3] = 255
    yy, xx = np.indices(arr.shape[:2])
    chk = ((yy // 8 + xx // 8) % 2 == 0)
    out[arr[..., 3] == 0] = (200, 200, 200, 255)
    out[(arr[..., 3] == 0) & chk] = (170, 170, 170, 255)
    return out


def steps(img, u0, v0, size, layer, step=1.0):
    """Blue where the height map of a layer ends or steps by more than `step` yalm between neighbouring pixels."""
    name = f'heightmap.{layer}'
    arr = crop_source(name, u0, v0, size)
    h = sidecar(name)['height']
    f = h['min'] + arr[..., 0].astype(float) / 255 * (h['max'] - h['min'])
    f[arr[..., 3] == 0] = np.nan
    line = np.zeros(f.shape, bool)
    for dy, dx in ((0, 1), (1, 0)):
        p, q = f[:f.shape[0] - dy, :f.shape[1] - dx], f[dy:, dx:]
        jump = (np.abs(p - q) > step) | (np.isfinite(p) != np.isfinite(q))
        line[:f.shape[0] - dy, :f.shape[1] - dx] |= jump
        line[dy:, dx:] |= jump
    mask = Image.fromarray((line * 255).astype(np.uint8)).resize(img.size, Image.NEAREST)
    blue = Image.new('RGBA', img.size, (40, 90, 230, 255))
    img.paste(blue, (0, 0), mask)
    return img


def drawing_overlay(img, u0, v0, size, names=('out/drawing.svg', 'drawing.svg')):
    src = next((os.path.join(HERE, n) for n in names if os.path.exists(os.path.join(HERE, n))), None)
    if src is None:
        print(f'no {names[0]} yet', file=sys.stderr)
        return img
    if not shutil.which('rsvg-convert'):
        print('rsvg-convert not found: no drawing overlay', file=sys.stderr)
        return img
    with open(src, encoding='utf-8') as fh:
        text = fh.read()
    with open(os.path.join(HERE, 'style', 'tokens.css'), encoding='utf-8') as fh:
        css = fh.read()
    text = re.sub(r'viewBox="[^"]*"', f'viewBox="{u0} {v0} {size} {size}"', text, count=1)
    text = re.sub(r'(<svg\b[^>]*>)', r'\1<style>' + css.replace('\\', '\\\\') + '</style>', text, count=1)
    symbols = ''
    stencils = os.path.join(HERE, 'style', 'stencils', 'stencils.svg')
    if os.path.exists(stencils):
        with open(stencils, encoding='utf-8') as fh:
            symbols = ''.join(re.findall(r'<symbol\b.*?</symbol>', fh.read(), re.S))
            symbols = re.sub(r'\s(rm|inkscape|sodipodi):[\w-]+="[^"]*"', '', symbols)
    text = text.replace('</svg>', f'<defs>{symbols}</defs></svg>')
    with tempfile.TemporaryDirectory() as d:
        a, b = os.path.join(d, 'c.svg'), os.path.join(d, 'c.png')
        with open(a, 'w', encoding='utf-8') as fh:
            fh.write(text)
        subprocess.run(['rsvg-convert', '-w', str(img.width), '-h', str(img.height), a, '-o', b], check=True)
        over = Image.open(b).convert('RGBA')
    faded = np.asarray(over).copy()
    faded[..., 3] = (faded[..., 3] * 0.75).astype(np.uint8)
    return Image.alpha_composite(img, Image.fromarray(faded))


def nice_step(size):
    for s in (0.5, 1, 2, 5, 10, 20, 50, 100):
        if size / s <= 16:
            return s
    return 200


def ruler(img, u0, v0, size):
    """A margin with ticks and numbers in map units on all four sides."""
    w = img.width
    out = Image.new('RGBA', (w + 2 * MARGIN, w + 2 * MARGIN), (255, 255, 255, 255))
    out.paste(img, (MARGIN, MARGIN), img)
    dr = ImageDraw.Draw(out)
    dr.rectangle([MARGIN - 1, MARGIN - 1, MARGIN + w, MARGIN + w], outline=(0, 0, 0, 255))
    step = nice_step(size)
    k = w / size
    t = math.ceil(u0 / step) * step
    while t <= u0 + size + 1e-9:
        x = MARGIN + (t - u0) * k
        dr.line([x, MARGIN - 6, x, MARGIN], fill=(0, 0, 0, 255))
        dr.line([x, MARGIN + w, x, MARGIN + w + 6], fill=(0, 0, 0, 255))
        lab = f'{t:g}'
        dr.text((x - 3 * len(lab), 2), lab, fill=(0, 0, 0, 255))
        dr.text((x - 3 * len(lab), MARGIN + w + 8), lab, fill=(0, 0, 0, 255))
        t += step
    t = math.ceil(v0 / step) * step
    while t <= v0 + size + 1e-9:
        y = MARGIN + (t - v0) * k
        dr.line([MARGIN - 6, y, MARGIN, y], fill=(0, 0, 0, 255))
        dr.line([MARGIN + w, y, MARGIN + w + 6, y], fill=(0, 0, 0, 255))
        lab = f'{t:g}'
        dr.text((1, y - 5), lab[:5], fill=(0, 0, 0, 255))
        dr.text((MARGIN + w + 7, y - 5), lab[:5], fill=(0, 0, 0, 255))
        t += step
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    p.add_argument('source', choices=['texture', 'gamemap', 'height', 'preview'])
    p.add_argument('u0', type=float)
    p.add_argument('v0', type=float)
    p.add_argument('size', type=float)
    p.add_argument('--layer', help='the layer (texture, height, the steps overlay); default the first: '
                   + ', '.join(layers()))
    p.add_argument('--over', default='', help='steps, drawing, decor, or several: steps,drawing,decor')
    p.add_argument('--shifted', action='store_true', help='gamemap: line it up with the data')
    p.add_argument('--px', type=int, default=1024, help='largest side of the crop in px (at most 1024)')
    a = p.parse_args(argv)
    if a.size <= 0:
        p.error('size must be positive')
    px = min(a.px, 1024)
    names = layers()
    layer = a.layer or (names[0] if names else '')
    if a.source in ('texture', 'height') or 'steps' in a.over:
        if layer not in names:
            p.error(f'no layer {layer!r}; layers: {", ".join(names) or "none"}')
    if a.source == 'texture':
        arr = crop_source(f'texturemap.{layer}', a.u0, a.v0, a.size)
    elif a.source == 'gamemap':
        shift = (0.0, 0.0)
        if a.shifted:
            sh = sidecar('gamemap').get('shift')
            if not sh:
                p.error('no measured shift for this game map')
            shift = tuple(sh['map_units'])
        arr = crop_source('gamemap', a.u0, a.v0, a.size, shift)
    elif a.source == 'height':
        name = f'heightmap.{layer}'
        side = sidecar(name)
        arr = height_colours(crop_source(name, a.u0, a.v0, a.size), side)
        lo, hi = floor_range(side)
        print(f'{name}: dark {lo} to light {hi} yalm, white above', file=sys.stderr)
    else:
        path = os.path.join(HERE, 'preview', 'map.png')
        if not os.path.exists(path):
            p.error('no preview/map.png: run compose --preview first')
        with Image.open(path) as im:
            k = im.width / 512.0
            box = tuple(int(round(t * k)) for t in (a.u0, a.v0, a.u0 + a.size, a.v0 + a.size))
            arr = np.asarray(im.convert('RGBA').crop(box))
    img = Image.fromarray(arr, 'RGBA')
    out_px = min(px, max(512, img.width)) if img.width < px else px
    img = img.resize((out_px, out_px), Image.NEAREST if img.width < out_px else Image.LANCZOS)
    base = Image.new('RGBA', img.size, (255, 255, 255, 255))
    img = Image.alpha_composite(base, img)
    over = [o for o in a.over.split(',') if o]
    if 'steps' in over:
        img = steps(img, a.u0, a.v0, a.size, layer)
    if 'drawing' in over:
        img = drawing_overlay(img, a.u0, a.v0, a.size)
    if 'decor' in over:
        img = drawing_overlay(img, a.u0, a.v0, a.size, ('out/decor.svg',))
    img = ruler(img, a.u0, a.v0, a.size)
    os.makedirs(os.path.join(HERE, 'views'), exist_ok=True)
    tag = 'shifted' if a.shifted else (layer if a.source in ('texture', 'height') else a.source)
    out = os.path.join(HERE, 'views', f'{a.source}-{tag}-{a.u0:g}-{a.v0:g}-{a.size:g}'
                       + (f'-{"+".join(over)}' if over else '') + '.png')
    img.convert('RGB').save(out)
    print(out)
    return 0


if __name__ == '__main__':
    sys.exit(main())
