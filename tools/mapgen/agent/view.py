"""Crops of this map for looking at it closely.

    python view.py <source> <u0> <v0> <size> [--layer L] [--over steps,drawing,decor] [--shifted] [--px N]
    python view.py zoom <u0> <v0> <size>  |  zoom <u0> <v0> <u1> <v1>  [--layer L] [--over steps] [--px N]

<source> is one of:
  texture   the textured top-down render of layer L
  gamemap   the game's own map; --shifted lines it up with the data (always use it for walls and label anchors)
  height    the height map of layer L: dark at its lowest walkable floor, light at its highest, white above that
            (walls, building bases), checkered where there is nothing
  preview   preview/map.png, the last `compose --preview`
  zoom      one picture of a box with a panel per image here, all in the same frame: the texture map of each layer,
            the height map of each layer, the game map (shifted when a shift stands out) and the current drawing
            (out/drawing.svg or drawing.svg, then out/decor.svg) over the texture map of --layer. The box is a square
            (u0 v0 size) or any rectangle (u0 v0 u1 v1). --over steps adds the steps to the layer panels.

The layers are the names in heightmap.<L>.webp here (the brief describes them); --layer defaults to the first.

(u0, v0) is the crop's top-left corner and <size> its side, in px of the 2048 px map, as in drawing.svg. The
crop is written to views/<source>-<layer>-<u0>-<v0>-<size>.png (zoom: views/zoom-<u0>-<v0>-<u1>-<v1>.png), at most 1024 px
(--px; zoom: a panel), with a ruler in px of the map on its border. --over draws the height steps (blue: where the height map of the crop's layer ends or steps by more than
1 yalm between neighbouring pixels), the drawing (out/drawing.svg, or the approved drawing.svg here when out/ has
none) and/or the decor (out/decor.svg) on top; the last two need rsvg-convert. Reads only files in this folder. Needs
numpy and Pillow.
"""
import argparse
import functools
import glob
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
MARGIN = 34
SIZE = 2048.0                     # px across the map: every position here is in these
# the layers from bottom to top, as they lie on the finished map (floor-L<k> goes between `water` and `context`)
LAYERS = ['water', 'floor', 'context', 'interiors', 'buildings', 'walls', 'walls-hidden', 'stairs', 'landmarks', 'doors',
          'decorations']


@functools.lru_cache(maxsize=None)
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


@functools.lru_cache(maxsize=32)
def crop_source(name, u0, v0, size, shift=(0.0, 0.0), height=None):
    """The box (u0, v0, size wide, `height` tall, default square) of an image, sampled (u + dx, v + dy), at
    the image's own resolution, or at 4 times that for a shift of a part of a pixel (the game map has one pixel per 4 px and its
    shift is in whole px). Cached: a zoom reuses its crops (a whole 8192 px map is too big to keep decoded)."""
    side = sidecar(name)
    k = side['size'][0] / SIZE
    if any(d * k % 1 for d in shift):
        x, y = (int(math.floor((t + d) * k * 4 + 0.5)) for t, d in zip((u0, v0), shift))
        w = max(1, int(round(size * k * 4)))
        h = w if height is None else max(1, int(round(height * k * 4)))
        arr, _ = read_window(name, x // 4, y // 4, w // 4 + 2, h // 4 + 2)
        arr = arr.repeat(4, axis=0).repeat(4, axis=1)[y % 4:y % 4 + h, x % 4:x % 4 + w]
        arr.flags.writeable = False
        return arr
    x, y = int(math.floor((u0 + shift[0]) * k)), int(math.floor((v0 + shift[1]) * k))
    w = max(1, int(round(size * k)))
    h = w if height is None else max(1, int(round(height * k)))
    arr, _ = read_window(name, x, y, w, h)
    arr.flags.writeable = False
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


def steps(img, u0, v0, size, layer, step=1.0, height=None):
    """Blue where the height map of a layer ends or steps by more than `step` yalm between neighbouring pixels."""
    name = f'heightmap.{layer}'
    arr = crop_source(name, u0, v0, size, height=height)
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


def drawing_source(names=('out/drawing.svg', 'drawing.svg')):
    """The first of `names` that exists here, or None."""
    return next((os.path.join(HERE, n) for n in names if os.path.exists(os.path.join(HERE, n))), None)


def in_layers(text):
    """The SVG `text` with the pieces of its area groups in layer order, as they lie on the finished map: a floor of one
    area must not hide the walls of the next. Any other SVG comes back as it is."""
    ET.register_namespace('', 'http://www.w3.org/2000/svg')
    ET.register_namespace('xlink', 'http://www.w3.org/1999/xlink')
    root = ET.fromstring(text)
    if root.get('viewBox', '').split() != ['0', '0', '2048', '2048']:
        return text
    pieces = []
    for area in root.findall('{http://www.w3.org/2000/svg}g'):
        for el in area:
            floor = el.get('id', '').startswith('floor-') or 'rm-f-floor' in el.get('class', '')
            layer = el.get('data-layer') or ('floor-L0' if floor else 'walls')
            level = int(layer[7:]) if re.fullmatch(r'floor-L\d+', layer) else 0
            name = 'floor' if layer.startswith('floor-') else layer
            pieces.append((LAYERS.index(name) if name in LAYERS else len(LAYERS), level, len(pieces), el))
        root.remove(area)
    root.extend(el for *_, el in sorted(pieces, key=lambda p: p[:3]))
    return ET.tostring(root, encoding='unicode')


def drawing_overlay(img, u0, v0, size, names=('out/drawing.svg', 'drawing.svg'), height=None):
    src = drawing_source(names)
    if src is None:
        print(f'no {names[0]} yet', file=sys.stderr)
        return img
    if not shutil.which('rsvg-convert'):
        print('rsvg-convert not found: no drawing overlay', file=sys.stderr)
        return img
    with open(src, encoding='utf-8') as fh:
        text = fh.read()
    try:
        text = in_layers(text)
    except ET.ParseError as e:
        print(f'{os.path.relpath(src, HERE)} does not parse: {e}', file=sys.stderr)
        return img
    with open(os.path.join(HERE, 'style', 'tokens.css'), encoding='utf-8') as fh:
        css = fh.read()
    text = re.sub(r'viewBox="[^"]*"', f'viewBox="{u0} {v0} {size} {size if height is None else height}"', text, count=1)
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
    for s in (1, 2, 5, 10, 20, 50, 100, 200):
        if size / s <= 16:
            return s
    return 500


def ruler(img, u0, v0, size, title=None):
    """A margin with ticks and numbers in px of the map on all four sides (the image spans `size` of them), and
    `title` above it."""
    w, ht = img.width, img.height
    top = MARGIN + (14 if title else 0)
    out = Image.new('RGBA', (w + 2 * MARGIN, ht + top + MARGIN), (255, 255, 255, 255))
    out.paste(img, (MARGIN, top), img)
    dr = ImageDraw.Draw(out)
    if title:
        dr.text((MARGIN, 2), title, fill=(0, 0, 0, 255))
    dr.rectangle([MARGIN - 1, top - 1, MARGIN + w, top + ht], outline=(0, 0, 0, 255))
    k = w / size
    step = nice_step(max(size, ht / k))
    t = math.ceil(u0 / step) * step
    while t <= u0 + size + 1e-9:
        x = MARGIN + (t - u0) * k
        dr.line([x, top - 6, x, top], fill=(0, 0, 0, 255))
        dr.line([x, top + ht, x, top + ht + 6], fill=(0, 0, 0, 255))
        lab = f'{t:g}'
        dr.text((x - 3 * len(lab), top - MARGIN + 2), lab, fill=(0, 0, 0, 255))
        dr.text((x - 3 * len(lab), top + ht + 8), lab, fill=(0, 0, 0, 255))
        t += step
    t = math.ceil(v0 / step) * step
    while t <= v0 + ht / k + 1e-9:
        y = top + (t - v0) * k
        dr.line([MARGIN - 6, y, MARGIN, y], fill=(0, 0, 0, 255))
        dr.line([MARGIN + w, y, MARGIN + w + 6, y], fill=(0, 0, 0, 255))
        lab = f'{t:g}'
        dr.text((1, y - 5), lab[:5], fill=(0, 0, 0, 255))
        dr.text((MARGIN + w + 7, y - 5), lab[:5], fill=(0, 0, 0, 255))
        t += step
    return out


def fit(arr, w, h):
    """An RGBA crop scaled to w x h px (nearest when enlarging, so pixels stay pixels) over white."""
    img = Image.fromarray(np.ascontiguousarray(arr), 'RGBA')
    img = img.resize((w, h), Image.NEAREST if img.width < w else Image.LANCZOS)
    return Image.alpha_composite(Image.new('RGBA', img.size, (255, 255, 255, 255)), img)


def game_shift():
    """The measured shift that lines the game map up with the data, in px, or None when none stands out."""
    sh = sidecar('gamemap').get('shift')
    return tuple(sh['px_2048']) if sh else None


def zoom(u0, v0, u1, v1, layer=None, with_steps=False, px=1024):
    """One picture of the box (u0, v0)-(u1, v1): a row with the texture map of each layer and the drawing over the
    texture map of `layer` (default the first), a row with the height map of each layer and the game map (shifted when
    a shift stands out). Every panel is the same frame at the same scale with its ruler; a panel's longer side is
    the images' own resolution, at least 256 and at most `px` (1024) px. Only images in this folder are read."""
    w, h = u1 - u0, v1 - v0
    names = layers()
    layer = layer or (names[0] if names else None)
    here = lambda n: os.path.exists(os.path.join(HERE, f'{n}.json'))
    k = max([sidecar(n)['size'][0] / SIZE for n in (f'texturemap.{x}' for x in names) if here(n)] or [1.0])
    side = min(min(px, 1024), max(256, int(round(max(w, h) * k))))
    pw, ph = (side, max(1, int(round(side * h / w)))) if w >= h else (max(1, int(round(side * w / h))), side)

    def layer_panel(name, lay, colour=None):
        arr = crop_source(name, u0, v0, w, height=h)
        img = fit(colour(arr, sidecar(name)) if colour else arr, pw, ph)
        return steps(img, u0, v0, w, lay, height=h) if with_steps else img

    top, bottom = [], []
    for x in names:
        if here(f'texturemap.{x}'):
            top.append((f'texture {x}', layer_panel(f'texturemap.{x}', x)))
    drawn = [s for s in (drawing_source(), drawing_source(('out/decor.svg',))) if s]
    if not shutil.which('rsvg-convert'):
        print('rsvg-convert not found: no drawing panel', file=sys.stderr)
    elif drawn and layer in names and here(f'texturemap.{layer}'):
        img = fit(crop_source(f'texturemap.{layer}', u0, v0, w, height=h), pw, ph)
        for src in drawn:
            img = drawing_overlay(img, u0, v0, w, (os.path.relpath(src, HERE),), height=h)
        top.append((' + '.join(os.path.relpath(s, HERE) for s in drawn) + f' over texture {layer}', img))
    for x in names:
        lo, hi = floor_range(sidecar(f'heightmap.{x}'))
        bottom.append((f'height {x}: dark {lo:g} to light {hi:g} yalm',
                       layer_panel(f'heightmap.{x}', x, height_colours)))
    if here('gamemap'):
        shift = game_shift()
        arr = crop_source('gamemap', u0, v0, w, shift or (0.0, 0.0), height=h)
        bottom.append(('game map, shifted' if shift else 'game map (no shift stands out)', fit(arr, pw, ph)))
    rows = [[ruler(img, u0, v0, w, title) for title, img in row] for row in (top, bottom) if row]
    cw, ch = rows[0][0].size
    out = Image.new('RGB', (cw * max(len(r) for r in rows), ch * len(rows)), (255, 255, 255))
    for j, row in enumerate(rows):
        for i, panel in enumerate(row):
            out.paste(panel.convert('RGB'), (i * cw, j * ch))
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    p.add_argument('source', choices=['texture', 'gamemap', 'height', 'preview', 'zoom'])
    p.add_argument('box', type=float, nargs='+', metavar='N',
                   help='u0 v0 size; zoom also takes u0 v0 u1 v1 (px of the 2048 px map)')
    p.add_argument('--layer', help='the layer (texture, height, the steps overlay, zoom\'s drawing panel); default the '
                   'first: ' + ', '.join(layers()))
    p.add_argument('--over', default='', help='steps, drawing, decor, or several: steps,drawing,decor (zoom: steps)')
    p.add_argument('--shifted', action='store_true', help='gamemap: line it up with the data')
    p.add_argument('--px', type=int, default=1024, help='largest side of the crop (zoom: of a panel) in px, at most 1024')
    a = p.parse_args(argv)
    if len(a.box) not in ((3, 4) if a.source == 'zoom' else (3,)):
        p.error('give u0 v0 size' + (' or u0 v0 u1 v1' if a.source == 'zoom' else ''))
    u0, v0 = a.box[:2]
    u1, v1 = (u0 + a.box[2], v0 + a.box[2]) if len(a.box) == 3 else a.box[2:]
    if u1 <= u0 or v1 <= v0:
        p.error('the box must have a positive size')
    size = u1 - u0
    px = min(a.px, 1024)
    names = layers()
    layer = a.layer or (names[0] if names else '')
    over = [o for o in a.over.split(',') if o]
    if a.source in ('texture', 'height', 'zoom') or 'steps' in over:
        if layer not in names:
            p.error(f'no layer {layer!r}; layers: {", ".join(names) or "none"}')
    os.makedirs(os.path.join(HERE, 'views'), exist_ok=True)
    if a.source == 'zoom':
        if set(over) - {'steps'}:
            p.error('zoom takes only --over steps: it always shows the drawing')
        img = zoom(u0, v0, u1, v1, layer, 'steps' in over, px)
        out = os.path.join(HERE, 'views', f'zoom-{u0:g}-{v0:g}-{u1:g}-{v1:g}' + ('-steps' if over else '') + '.png')
        img.save(out)
        print(out)
        return 0
    if a.source == 'texture':
        arr = crop_source(f'texturemap.{layer}', u0, v0, size)
    elif a.source == 'gamemap':
        shift = (0.0, 0.0)
        if a.shifted:
            shift = game_shift()
            if not shift:
                p.error('no shift stands out for this game map: look at it without --shifted')
        arr = crop_source('gamemap', u0, v0, size, shift)
    elif a.source == 'height':
        name = f'heightmap.{layer}'
        side = sidecar(name)
        arr = height_colours(crop_source(name, u0, v0, size), side)
        lo, hi = floor_range(side)
        print(f'{name}: dark {lo} to light {hi} yalm, white above', file=sys.stderr)
    else:
        path = os.path.join(HERE, 'preview', 'map.png')
        if not os.path.exists(path):
            p.error('no preview/map.png: run compose --preview first')
        with Image.open(path) as im:
            k = im.width / SIZE
            box = tuple(int(round(t * k)) for t in (u0, v0, u1, v1))
            arr = np.asarray(im.convert('RGBA').crop(box))
    n = arr.shape[1]
    out_px = min(px, max(512, n)) if n < px else px
    img = fit(arr, out_px, out_px)
    if 'steps' in over:
        img = steps(img, u0, v0, size, layer)
    if 'drawing' in over:
        img = drawing_overlay(img, u0, v0, size)
    if 'decor' in over:
        img = drawing_overlay(img, u0, v0, size, ('out/decor.svg',))
    img = ruler(img, u0, v0, size)
    tag = 'shifted' if a.shifted else (layer if a.source in ('texture', 'height') else a.source)
    out = os.path.join(HERE, 'views', f'{a.source}-{tag}-{u0:g}-{v0:g}-{size:g}'
                       + (f'-{"+".join(over)}' if over else '') + '.png')
    img.convert('RGB').save(out)
    print(out)
    return 0


if __name__ == '__main__':
    sys.exit(main())
