"""The owner's review sheet for a drawing (SPEC 17): python -m tools.mapgen drawsheet <map> <name> [--against P ...]

Writes build/mapgen/<map>/<name>/: `full.png` and `street.png` set the composed map (zones/.../map.png) beside each
`--against` image (earlier attempts' map.png), Spalose's art and the game map; `spot-<spot>.png` does the same at
full resolution for each review spot of metadata/mapgen/<map>.json, with the extracted texture map of each layer as
the first tiles. The art is shifted by check's measured art offset (criteria L1) and the game map by its measured
shift, so all panels show the same place. These images hold Square Enix-derived renders and Spalose's art: they stay
in build/ and are never committed.
"""
import json
import os

from PIL import Image

from .extract import captioned, row, stack
from .params import load_settings

STREET = (112, 100, 450, 475)                 # map units: the street area, as in earlier reports' side-by-side


def shifted_crop(img, box, dx=0.0, dy=0.0):
    """Map-unit box of a 512-frame image, sampled at (u + dx, v + dy) in map units."""
    k = img.width / 512.0
    return img.crop(tuple(int(round((t + d) * k)) for t, d in zip(box, (dx, dy, dx, dy))))


def panel(img, box, width, caption, dx=0.0, dy=0.0):
    c = shifted_crop(img, box, dx, dy).convert('RGB')
    h = int(round(width * c.height / c.width))
    return captioned(c.resize((width, h), Image.LANCZOS), caption)


def build(bundle, name, against=(), repo='.'):
    root = os.path.join(bundle.root, name)
    os.makedirs(root, exist_ok=True)
    check = bundle.read_json('check', 'check.json') if bundle.exists('check', 'check.json') else {}
    art_px = (check.get('criteria', {}).get('L1') or {}).get('shift') or [0, 0]
    with open(os.path.join(bundle.zone, 'gamemap.json')) as fh:
        game_side = json.load(fh)
    gdx, gdy = (game_side.get('shift') or {}).get('map_units', [0.0, 0.0])
    sources = [(Image.open(os.path.join(bundle.zone, 'map.png')), name, 0.0, 0.0)]
    sources += [(Image.open(p), os.path.basename(os.path.dirname(p)) or p, 0.0, 0.0) for p in against]
    art = os.path.join(bundle.root, 'ref', 'art.png')
    if os.path.exists(art):
        a = Image.open(art)
        k = a.width / 512.0
        sources.append((a, f'Spalose (offset {art_px[0]}, {art_px[1]} px)', art_px[0] / k, art_px[1] / k))
    sources.append((Image.open(os.path.join(bundle.root, 'ref', 'game.png')), 'game map', gdx, gdy))
    paths = []
    for fname, box, width in (('full.png', (0, 0, 512, 512), 700), ('street.png', STREET, 760)):
        img = row([panel(im, box, width, cap, dx, dy) for im, cap, dx, dy in sources])
        p = os.path.join(root, fname)
        img.save(p)
        paths.append(p)
    ex = os.path.join(bundle.zone, 'extract')
    layers = sorted(n[len('texturemap.'):-len('.webp')] for n in os.listdir(ex)
                    if n.startswith('texturemap.') and n.endswith('.webp')) if os.path.isdir(ex) else []
    tex = {lay: Image.open(os.path.join(ex, f'texturemap.{lay}.webp')) for lay in layers}
    for spot in load_settings(bundle.map).get('review_spots', []):
        box = spot['box']
        width = 520
        tiles = [panel(im, box, width, f'texture map, {lay}') for lay, im in tex.items()]
        tiles += [panel(im, box, width, cap, dx, dy) for im, cap, dx, dy in sources]
        rows = [row(tiles[i:i + 3]) for i in range(0, len(tiles), 3)]
        img = captioned(stack(rows), f'{spot["name"]}: {spot["why"]}; box {box} map units', h=34)
        p = os.path.join(root, f'spot-{spot["name"]}.png')
        img.save(p)
        paths.append(p)
    return paths
