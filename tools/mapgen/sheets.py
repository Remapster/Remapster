"""Review sheets for a map's pull request (SPEC 21): python -m tools.mapgen sheets <map>

Writes docs/mapgen/sheets/<zone>/map<N>/, which is committed with the map's PR:
- full.webp: the composed map (zones/.../map.svg) whole, FULL_PX wide;
- street.webp: the drawn floor and its labels at STREET_PX_PER_UNIT;
- spot-<name>.webp: a close-up of each spot the run flagged (the `review` notes, and the findings with a box in the
  status files that no review spot already shows, SPEC 18), the composed map beside each extracted layer's height
  map, SPOT_PX wide each.

Lossless WebP, about half the bytes of an optimised PNG: 245's 24 sheets take about 2.6 MB.

Only our own work goes in: the composed map and the extracted height maps (rebuilt from trim.json in the map's cache
folder). The texture and game maps (Square Enix renders) and Spalose's art never do; `drawsheet` sets those beside the
map in the run's review/ folder for a local eye check. The folder is rewritten whole, so a spot that is gone leaves no file behind.
"""
import json
import os
import re
import shutil
import subprocess
import tempfile

from PIL import Image

from . import imgio
from .drawsheet import height_panel
from .extract import captioned, row, stack
from .notes import ROLES, review_spots, status

SHEETS_DIR = 'docs/mapgen/sheets'
FULL_PX = 1024                   # the whole 512-unit map: 2 px per map unit
STREET_PX_PER_UNIT = 4           # the floor's box: the map's own 2048 px scale
STREET_PAD = 16                  # map units around the floor and labels (label_box runs short of the rendered text)
SPOT_PX = 640                    # each close-up panel


def folder(bundle, repo='.'):
    zone, n = os.path.relpath(bundle.zone, os.path.join(repo, 'zones')).replace(os.sep, '/').split('/')
    return os.path.join(repo, SHEETS_DIR, zone, n)


def render(svg_text, box, width):
    """The composed map's map-unit box rendered `width` px wide, through rsvg-convert with the viewBox moved."""
    u0, v0, u1, v1 = box
    height = max(1, int(round(width * (v1 - v0) / (u1 - u0))))
    head = re.sub(r'width="[^"]*" height="[^"]*" viewBox="[^"]*"',
                  f'width="{width}" height="{height}" viewBox="{u0:g} {v0:g} {u1 - u0:g} {v1 - v0:g}"', svg_text,
                  count=1)
    with tempfile.TemporaryDirectory() as tmp:
        src, dst = os.path.join(tmp, 'crop.svg'), os.path.join(tmp, 'crop.png')
        with open(src, 'w', encoding='utf-8') as fh:
            fh.write(head)
        subprocess.run(['rsvg-convert', '-w', str(width), '-h', str(height), src, '-o', dst], check=True)
        with Image.open(dst) as im:
            img = Image.new('RGB', im.size, (255, 255, 255))
            img.paste(im, mask=im.convert('RGBA').split()[3])
    return img


def street_box(bundle, repo='.'):
    """The drawn floor and the labels around it, in map units: the walkable area's box joined with each label's text
    block (the exits and labels.json), padded and clipped to the map."""
    import shapely
    from . import compose as C
    from .draw import label_box
    feats = bundle.read_features('geometry', 'walkable.geojson')
    parts = [f['geometry'] for f in feats if f['properties'].get('kind') == 'walkable']
    from .sandbox import exits_doc
    labels = exits_doc(bundle, repo)['exits']
    lp = os.path.join(bundle.zone, 'labels.json')
    if os.path.exists(lp):
        with open(lp, encoding='utf-8') as fh:
            labels += json.load(fh).get('labels', [])
    tokens, names = C.load_tokens(repo), C.zone_namer(repo)
    parts += [r for r in (label_box(lab, bundle.frame(), tokens, names) for lab in labels) if r is not None]
    u0, v0, u1, v1 = shapely.union_all(parts).bounds if parts else (0, 0, 512, 512)
    return (max(0.0, u0 - STREET_PAD), max(0.0, v0 - STREET_PAD), min(512.0, u1 + STREET_PAD),
            min(512.0, v1 + STREET_PAD))


def spots(bundle):
    """[{name, why, box, slug}]: the review notes, then the findings with a box that lies outside every review spot
    (2 map units of slack), each name once."""
    out = review_spots(bundle)
    shown = [s['box'] for s in out]

    def inside(a, r, t=2):
        return a[0] >= r[0] - t and a[1] >= r[1] - t and a[2] <= r[2] + t and a[3] <= r[3] + t
    for role in ROLES:
        for f in status(bundle, role).get('findings', []):
            box = (f.get('applies_to') or {}).get('box')
            if box and not any(inside(box, r) for r in shown):
                out.append({'name': f'{role}-{f["id"]}', 'why': f['text'], 'box': box})
    seen, unique = set(), []
    for s in out:
        slug = re.sub(r'[^a-z0-9]+', '-', s['name'].lower()).strip('-')
        if slug not in seen:
            seen.add(slug)
            unique.append({**s, 'slug': slug})
    return unique


def save(img, path):
    img.save(path, 'WEBP', lossless=True, method=4)
    return path


def build(bundle, repo='.'):
    """Write the map's review sheets; returns their paths."""
    svg = os.path.join(bundle.zone, 'map.svg')
    if not os.path.exists(svg):
        raise SystemExit(f'{svg}: no composed map; run compose first')
    with open(svg, encoding='utf-8') as fh:
        text = fh.read()
    out = folder(bundle, repo)
    if os.path.isdir(out):
        shutil.rmtree(out)
    os.makedirs(out)
    paths = [save(captioned(render(text, (0, 0, 512, 512), FULL_PX), f'{bundle.map}: the composed map'),
                  os.path.join(out, 'full.webp'))]
    box = street_box(bundle, repo)
    paths.append(save(captioned(render(text, box, int(round((box[2] - box[0]) * STREET_PX_PER_UNIT))),
                                f'{bundle.map}: the floor and its labels, box {[round(t) for t in box]} map units'),
                      os.path.join(out, 'street.webp')))
    ex = bundle.extract
    layers = sorted(n[len('heightmap.'):-len('.json')] for n in os.listdir(ex)
                    if n.startswith('heightmap.') and n.endswith('.json')) if os.path.isdir(ex) else []
    heights = {lay: imgio.read_height(ex, f'heightmap.{lay}')[0] for lay in layers}
    for s in spots(bundle):
        tiles = [captioned(render(text, s['box'], SPOT_PX), 'composed map')]
        tiles += [height_panel(h, s['box'], SPOT_PX, f'height map, {lay}') for lay, h in heights.items()]
        img = captioned(stack([row(tiles[i:i + 3]) for i in range(0, len(tiles), 3)]),
                        f'{s["name"]}: {s["why"]}'[:160] + f'; box {s["box"]}', h=34)
        paths.append(save(img, os.path.join(out, f'spot-{s["slug"]}.webp')))
    return paths
