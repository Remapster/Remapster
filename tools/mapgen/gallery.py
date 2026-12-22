"""The wall-simplification gallery (SPEC 9.5): side-by-side crops of the measured data and Spalose's art at the same
spot, from maps other than the one being drawn, so the agent sees how real geometry becomes simple hand-drawn lines.

assets/examples/gallery/gallery.json lists the spots (map key, level, centre and size in map units, caption). `build`
writes, per spot:
- assets/examples/gallery/<map>-<id>.webp: the height map crop beside the art crop (committed; the height map is our
  own measurement, like zones/*/heightmap.*);
- <work root>/cache/gallery/<map>-<id>.texture.png: the texture map crop beside the same two (Square Enix-derived
  render: never committed);
and assets/examples/gallery/contact.webp, every committed pair with its caption.

The art crop is taken at the art's measured offset (check's best edge shift), so both halves show the same place.
"""
import json
import os
import re

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from . import imgio
from .bundle import Bundle, work_root

GALLERY = 'assets/examples/gallery'
INDEX = f'{GALLERY}/gallery.json'
PX = 384                  # px per half of a pair
QUALITY = 80              # webp quality of the committed images
PAPER = (236, 222, 190)   # where the height map has no floor
FONT = '/usr/share/fonts/TTF/DejaVuSans.ttf'


def load(repo='.'):
    with open(os.path.join(repo, INDEX), encoding='utf-8') as fh:
        return json.load(fh)


def zone_of(map_key):
    return int(re.match(r'\d+', str(map_key)).group())


def textures_dir(repo='.'):
    """Where the texture triples go: <work root>/cache/gallery/."""
    return os.path.join(work_root(repo), 'cache', 'gallery')


def name_of(spot):
    return f'{spot["map"]}-{spot["id"]}'


def window(bundle, name, u, v, size, folder=None):
    """(x, y, w, h) in the raster's pixels for a square of `size` map units centred on (u, v), clipped."""
    side = imgio.sidecar(folder or bundle.zone, name)
    k = side['size'][0] / 512.0
    x0, y0 = int(round((u - size / 2) * k)), int(round((v - size / 2) * k))
    n = int(round(size * k))
    x0, y0 = max(0, min(x0, side['size'][0] - n)), max(0, min(y0, side['size'][1] - n))
    return x0, y0, n, n


def shade(h, step=1.0):
    """RGB of a height crop: lighter is higher (the crop's own 2nd to 98th percentile, kept light so lines show),
    with dark lines where the floor ends and where it steps by more than `step` yalm between neighbours; no floor
    is paper."""
    ok = np.isfinite(h)
    out = np.empty(h.shape + (3,), np.uint8)
    out[:] = PAPER
    if not ok.any():
        return out
    lo, hi = np.percentile(h[ok], 2), np.percentile(h[ok], 98)
    t = np.clip((np.where(ok, h, lo) - lo) / max(hi - lo, 1e-3), 0, 1)
    v = 120 + 125 * t
    out[ok] = np.stack([v, v * 0.96, v * 0.88], -1)[ok].astype(np.uint8)
    f = np.where(ok, h, np.nan)
    line = np.zeros_like(ok)
    for dy, dx in ((0, 1), (1, 0)):
        a, b = f[:f.shape[0] - dy, :f.shape[1] - dx], f[dy:, dx:]
        jump = (np.abs(a - b) > step) | (np.isfinite(a) != np.isfinite(b))
        line[:f.shape[0] - dy, :f.shape[1] - dx] |= jump
        line[dy:, dx:] |= jump
    out[line] = (60, 40, 25)
    return out


def height_crop(bundle, spot):
    """The height crop at the spot: every level, the upper ones over the lower where they have floor."""
    best = None
    k = 0
    folder = bundle.zone
    while imgio.sidecar(folder, f'heightmap.L{k}'):
        h, _ = imgio.read_height(folder, f'heightmap.L{k}',
                                 window(bundle, f'heightmap.L{k}', *spot['at'], spot['size'], folder))
        best = h if best is None else np.where(np.isfinite(h), h, best)
        k += 1
    return Image.fromarray(shade(best)).resize((PX, PX), Image.LANCZOS)


def texture_crop(bundle, spot):
    name = 'texturemap.full'
    rgb, _ = imgio.read_image(bundle.cache, name, window(bundle, name, *spot['at'], spot['size'], bundle.cache))
    return Image.fromarray(rgb[..., :3]).resize((PX, PX), Image.LANCZOS)


def art_shift(bundle):
    """The art's offset in px at 2048 (check's best edge shift), (0, 0) before check has run."""
    if bundle.exists('check', 'check.json'):
        return tuple(bundle.read_json('check', 'check.json').get('art', {}).get('best_edge_shift', (0, 0)))
    return (0, 0)


def art_crop(bundle, spot):
    art = Image.open(bundle.path('ref', 'art.png')).convert('RGB')
    k = art.size[0] / 512.0
    dx, dy = spot.get('art_shift') or art_shift(bundle)     # a spot may carry its own (px at 2048)
    u, v, s = spot['at'][0], spot['at'][1], spot['size']
    box = (int((u - s / 2) * k + dx), int((v - s / 2) * k + dy), int((u + s / 2) * k + dx), int((v + s / 2) * k + dy))
    return art.crop(box).resize((PX, PX), Image.LANCZOS)


def side_by_side(*imgs, gap=8):
    out = Image.new('RGB', (sum(i.size[0] for i in imgs) + gap * (len(imgs) - 1), imgs[0].size[1]), (255, 255, 255))
    x = 0
    for i in imgs:
        out.paste(i, (x, 0))
        x += i.size[0] + gap
    return out


def font(size):
    try:
        return ImageFont.truetype(FONT, size)
    except OSError:
        return ImageFont.load_default()


def wrap(text, fnt, width):
    lines, line = [], ''
    for word in text.split():
        trial = f'{line} {word}'.strip()
        if fnt.getlength(trial) > width and line:
            lines.append(line)
            line = word
        else:
            line = trial
    return lines + [line]


def contact(pairs, path, width=776):
    """One image of every pair, scaled to `width`, each over its wrapped caption."""
    rows, fnt = [], font(16)
    for img, caption in pairs:
        img = img.resize((width, int(img.size[1] * width / img.size[0])), Image.LANCZOS)
        lines = wrap(caption, fnt, width - 12)
        row = Image.new('RGB', (width, img.size[1] + 14 + 20 * len(lines)), (255, 255, 255))
        row.paste(img, (0, 0))
        d = ImageDraw.Draw(row)
        for n, ln in enumerate(lines):
            d.text((6, img.size[1] + 6 + 20 * n), ln, fill=(40, 30, 20), font=fnt)
        rows.append(row)
    sheet = Image.new('RGB', (width, sum(r.size[1] for r in rows)), (255, 255, 255))
    y = 0
    for r in rows:
        sheet.paste(r, (0, y))
        y += r.size[1]
    sheet.save(path, quality=QUALITY)


def build(repo='.'):
    """Write every pair, the texture triples and the contact sheet. Returns the written paths."""
    doc = load(repo)
    tex_dir = textures_dir(repo)
    os.makedirs(tex_dir, exist_ok=True)
    pairs, written = [], []
    for spot in doc['spots']:
        b = Bundle(spot['map'], repo=repo)
        hgt, art = height_crop(b, spot), art_crop(b, spot)
        pair = side_by_side(hgt, art)
        p = os.path.join(repo, GALLERY, f'{name_of(spot)}.webp')
        pair.save(p, quality=QUALITY)
        written.append(p)
        pairs.append((pair, f'{name_of(spot)}: {spot["caption"]}'))
        try:
            t = os.path.join(tex_dir, f'{name_of(spot)}.texture.png')
            side_by_side(texture_crop(b, spot), hgt, art).save(t, optimize=True)
            written.append(t)
        except FileNotFoundError:
            pass
    c = os.path.join(repo, GALLERY, 'contact.webp')
    contact(pairs, c)
    written.append(c)
    return written


def from_zone(files, zone):
    """The gallery files (names <map>-<id>...) whose map is in `zone`: none may reach that zone's agent-in."""
    return [f for f in files if f.split('-')[0].split('_')[0] == str(zone)]
