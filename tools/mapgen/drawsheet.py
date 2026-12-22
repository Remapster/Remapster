"""The editor's review sheet for a drawing (SPEC 17): python -m tools.mapgen drawsheet <map> <name> [--against P ...]

Writes review/<name>/ in the map's run folder (<work root>/runs/<zone>/<id>/): `full.png` and `street.png` set the composed map (zones/.../map.png) beside each
`--against` image (earlier attempts' map.png), Spalose's art and the game map; `spot-<spot>.png` does the same at
full resolution for each review spot (the `review` remarks, SPEC 18), with the extracted texture map and height map
(grey, lighter is higher, stretched to the spot's own range) of each layer as the first tiles. The art is shifted by check's measured art offset (criteria L1) and the game map by its measured
shift, so all panels show the same place. These images hold Square Enix-derived renders and Spalose's art: they stay
in the work root and are never committed.
"""
import json
import os

import numpy as np
from PIL import Image

from . import imgio

from .extract import captioned, row, stack
from .notes import review_spots

STREET = (112, 100, 450, 475)                 # map units: the street area, as in earlier reports' side-by-side


class Raster:
    """A picture of the map's folders, tiled or not, as shifted_crop reads it: its width, and a crop that decodes only
    the tiles it touches."""

    def __init__(self, folder, name):
        self.folder, self.name = folder, name
        self.width, self.height = imgio.sidecar(folder, name)['size']

    def crop(self, box):
        return imgio.crop(self.folder, self.name, box)


def shifted_crop(img, box, dx=0.0, dy=0.0):
    """Map-unit box of a 512-frame image, sampled at (u + dx, v + dy) in map units."""
    k = img.width / 512.0
    return img.crop(tuple(int(round((t + d) * k)) for t, d in zip(box, (dx, dy, dx, dy))))


def panel(img, box, width, caption, dx=0.0, dy=0.0):
    c = shifted_crop(img, box, dx, dy).convert('RGB')
    h = int(round(width * c.height / c.width))
    return captioned(c.resize((width, h), Image.LANCZOS), caption)


def height_panel(h, box, width, caption):
    """A height map crop as grey, lighter is higher, stretched to the crop's 2nd to 98th percentile; no height white."""
    k = h.shape[0] / 512.0
    c = h[int(box[1] * k):int(box[3] * k), int(box[0] * k):int(box[2] * k)]
    ok = np.isfinite(c)
    lo, hi = (np.percentile(c[ok], 2), np.percentile(c[ok], 98)) if ok.any() else (0.0, 1.0)
    g = np.where(ok, 40 + 200 * np.clip((np.nan_to_num(c) - lo) / max(hi - lo, 1e-3), 0, 1), 255).astype(np.uint8)
    img = Image.fromarray(g).convert('RGB')
    img = img.resize((width, int(round(width * img.height / img.width))), Image.LANCZOS)
    return captioned(img, f'{caption} ({lo:.1f} to {hi:.1f} yalm)')


def build(bundle, name, against=(), repo='.'):
    root = os.path.join(bundle.review, name)
    os.makedirs(root, exist_ok=True)
    check = bundle.read_json('check', 'check.json') if bundle.exists('check', 'check.json') else {}
    art_px = (check.get('criteria', {}).get('L1') or {}).get('shift') or [0, 0]
    with open(os.path.join(bundle.cache, 'gamemap.json'), encoding='utf-8') as fh:
        game_side = json.load(fh)
    gdx, gdy = (game_side.get('shift') or {}).get('map_units', [0.0, 0.0])
    game_cap = 'game map' if game_side.get('shift') else 'game map (no shift stands out)'
    sources = [(Image.open(os.path.join(bundle.zone, 'map.png')), name, 0.0, 0.0)]
    sources += [(Image.open(p), os.path.basename(os.path.dirname(p)) or p, 0.0, 0.0) for p in against]
    art = os.path.join(bundle.cache, 'ref', 'art.png')
    if os.path.exists(art):
        a = Image.open(art)
        k = a.width / 512.0
        sources.append((a, f'Spalose (offset {art_px[0]}, {art_px[1]} px)', art_px[0] / k, art_px[1] / k))
    sources.append((Image.open(os.path.join(bundle.cache, 'ref', 'game.png')), game_cap, gdx, gdy))
    paths = []
    for fname, box, width in (('full.png', (0, 0, 512, 512), 700), ('street.png', STREET, 760)):
        img = row([panel(im, box, width, cap, dx, dy) for im, cap, dx, dy in sources])
        p = os.path.join(root, fname)
        img.save(p)
        paths.append(p)
    ex = bundle.extract
    layers = sorted(n[len('texturemap.'):-len('.json')] for n in os.listdir(ex)
                    if n.startswith('texturemap.') and n.endswith('.json')) if os.path.isdir(ex) else []
    tex = {lay: Raster(ex, f'texturemap.{lay}') for lay in layers}
    hts = {lay: imgio.read_height(ex, f'heightmap.{lay}')[0] for lay in layers}
    for spot in review_spots(bundle):
        box = spot['box']
        width = 520
        tiles = [panel(im, box, width, f'texture map, {lay}') for lay, im in tex.items()]
        tiles += [height_panel(h, box, width, f'height map, {lay}') for lay, h in hts.items()]
        tiles += [panel(im, box, width, cap, dx, dy) for im, cap, dx, dy in sources]
        rows = [row(tiles[i:i + 3]) for i in range(0, len(tiles), 3)]
        img = captioned(stack(rows), f'{spot["name"]}: {spot["why"]}; box {box} map units', h=34)
        p = os.path.join(root, f'spot-{spot["name"]}.png')
        img.save(p)
        paths.append(p)
    return paths
