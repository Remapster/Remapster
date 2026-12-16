"""Images in zones/ (SPEC.md section 5): lossless 8-bit WebP with a sidecar JSON, tiled above 16383 px.

The only code that reads and writes these files. `write_image` and `read_image` take (rows, cols, 3 or 4) uint8
arrays; `write_height` and `read_height` take float heights in yalm with NaN for nodata, stored as RGBA with R = G = B,
alpha 0 for nodata, and the level's min and max in the sidecar. Every write goes to a temporary file that is then
renamed over the target, so a read-only original (hardlinked into agent-in) can still be replaced (review round 3, m2).
A rewrite whose pixels and sidecar are unchanged keeps the old files and their date, so reruns leave no diff.
"""
import glob
import io
import json
import os
import time

import numpy as np
from PIL import Image

FORMAT = 'remapster-raster/1'
MAX_SIDE = 16383          # the WebP limit; larger images are tiled
TILE = 8192               # tile side
WEBP = {'format': 'WEBP', 'lossless': True, 'exact': True, 'method': 1}


def atomic_write(path, data):
    """Write bytes or text to path through a temporary file and a rename."""
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    tmp = f'{path}.tmp{os.getpid()}'
    with open(tmp, 'wb') as fh:                   # bytes, so text is UTF-8 with LF line ends on every platform
        fh.write(data if isinstance(data, bytes) else data.encode('utf-8'))
    os.replace(tmp, path)


def json_text(data):
    return json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + '\n'


def encode(arr):
    buf = io.BytesIO()
    Image.fromarray(arr).save(buf, **WEBP)
    return buf.getvalue()


def decode(path, channels=4):
    """Pixels as (rows, cols, channels). libwebp stores an RGBA image whose alpha is all 255 as RGB, so the channel
    count comes from the sidecar, not the file."""
    with Image.open(path) as im:
        return np.asarray(im.convert('RGBA' if channels == 4 else 'RGB'))


def tile_layout(rows, cols):
    """[(row, col, x, y, w, h)] covering the image, or None when it fits in one file."""
    if max(rows, cols) <= MAX_SIDE:
        return None
    return [(r, c, x, y, min(TILE, cols - x), min(TILE, rows - y))
            for r, y in enumerate(range(0, rows, TILE)) for c, x in enumerate(range(0, cols, TILE))]


def write_image(folder, name, arr, meta):
    """Write <name>.webp (or its tiles) and <name>.json. `meta` is the sidecar without format, tiles and size, whose
    `source.date` is filled in. Returns the sidecar."""
    arr = np.ascontiguousarray(arr, dtype=np.uint8)
    if arr.ndim != 3 or arr.shape[2] not in (3, 4):
        raise ValueError(f'{name}: want (rows, cols, 3|4) uint8, got {arr.shape}')
    return write_parts(folder, name, arr.shape[:2], arr.shape[2], lambda x, y, w, h: arr[y:y + h, x:x + w], meta)


def windows(rows, cols):
    """[(file suffix or None, x, y, w, h)]: the parts an image of this size is written in."""
    layout = tile_layout(rows, cols)
    if layout is None:
        return [(None, 0, 0, cols, rows)]
    return [(f'{r}_{c}', x, y, w, h) for r, c, x, y, w, h in layout]


def write_parts(folder, name, shape, channels, part, meta):
    """As write_image, for an image made one part at a time: part(x, y, w, h) returns the (h, w, channels) uint8
    pixels of one window of `windows(*shape)`. Only one encoded part is held at a time."""
    rows, cols = shape
    tiled = tile_layout(rows, cols) is not None
    files, tiles, changed = [], [] if tiled else None, False
    for suffix, x, y, w, h in windows(rows, cols):
        px = np.ascontiguousarray(part(x, y, w, h), dtype=np.uint8)
        if px.shape != (h, w, channels):
            raise ValueError(f'{name}: part at {x},{y} is {px.shape}, want {(h, w, channels)}')
        if tiled and channels == 4 and not px[..., 3].any():
            continue                        # a tile with no content is not written
        fn = f'{name}.webp' if suffix is None else f'{name}.{suffix}.webp'
        data = encode(px)
        files.append(fn)
        if tiled:
            tiles.append({'file': fn, 'x': x, 'y': y, 'w': w, 'h': h})
        p = os.path.join(folder, fn)
        if os.path.exists(p):
            with open(p, 'rb') as fh:
                if fh.read() == data:
                    continue
        changed = True
        atomic_write(p, data)
    side = {**meta, 'format': FORMAT, 'size': [cols, rows], 'channels': int(channels), 'tiles': tiles}
    side['source'] = {**side.get('source', {}), 'date': time.strftime('%Y-%m-%d')}
    old = sidecar(folder, name)
    remove_image(folder, name, keep=set(files) | {f'{name}.json'})   # stale tiles
    if old is not None and not changed and _same_side(old, side):
        return old
    atomic_write(os.path.join(folder, f'{name}.json'), json_text(side))
    return side


def _same_side(old, new):
    undated = lambda s: {**s, 'source': {k: v for k, v in s.get('source', {}).items() if k != 'date'}}
    return json_text(undated(old)) == json_text(undated(new))


def sidecar(folder, name):
    p = os.path.join(folder, f'{name}.json')
    if not os.path.exists(p):
        return None
    with open(p, encoding='utf-8') as fh:
        return json.load(fh)


def remove_image(folder, name, keep=()):
    """Delete <name>.webp, its tiles and its sidecar, except the files in `keep`."""
    for pat in (f'{name}.webp', f'{name}.*_*.webp', f'{name}.json'):
        for p in glob.glob(os.path.join(glob.escape(folder), pat)):
            if os.path.basename(p) not in keep:
                os.remove(p)


def read_image(folder, name, window=None):
    """(array, sidecar). `window` is (x, y, w, h) in pixels; only the tiles it touches are decoded. Pixels of tiles
    that were not written read as zero."""
    side = sidecar(folder, name)
    if side is None:
        raise FileNotFoundError(os.path.join(folder, f'{name}.json'))
    cols, rows = side['size']
    x, y, w, h = window if window is not None else (0, 0, cols, rows)
    if not (0 <= x and 0 <= y and w > 0 and h > 0 and x + w <= cols and y + h <= rows):
        raise ValueError(f'{name}: window {window} is outside {cols}x{rows}')
    if side['tiles'] is None:
        return decode(os.path.join(folder, f'{name}.webp'), side['channels'])[y:y + h, x:x + w], side
    out = np.zeros((h, w, side['channels']), np.uint8)
    for t in side['tiles']:
        x0, y0 = max(x, t['x']), max(y, t['y'])
        x1, y1 = min(x + w, t['x'] + t['w']), min(y + h, t['y'] + t['h'])
        if x0 >= x1 or y0 >= y1:
            continue
        part = decode(os.path.join(folder, t['file']), side['channels'])
        out[y0 - y:y1 - y, x0 - x:x1 - x] = part[y0 - t['y']:y1 - t['y'], x0 - t['x']:x1 - t['x']]
    return out, side


def quantise(h, rng=None):
    """Float heights (NaN = nodata) -> (RGBA uint8 with R = G = B, min, max). One level's own min and max, or the
    fixed range `rng` (lo, hi), outside which heights take the end values."""
    ok = np.isfinite(h)
    if rng is not None:
        lo, hi = rng
    else:
        lo, hi = (float(h[ok].min()), float(h[ok].max())) if ok.any() else (0.0, 0.0)
    lo, hi = round(lo, 3), round(hi, 3)
    t = np.where(ok, (np.nan_to_num(h) - lo) / (hi - lo), 0.0) if hi > lo else np.zeros(h.shape)
    v = np.clip(np.rint(t * 255), 0, 255).astype(np.uint8)
    rgba = np.stack([v, v, v, np.where(ok, 255, 0).astype(np.uint8)], axis=-1)
    rgba[~ok] = 0
    return rgba, lo, hi


def write_height(folder, name, h, meta, rng=None):
    rgba, lo, hi = quantise(h, rng)
    return write_image(folder, name, rgba, {**meta, 'height': {'min': lo, 'max': hi, 'units': 'yalm'}})


def read_height(folder, name, window=None):
    """(float32 heights in yalm with NaN for nodata, sidecar)."""
    rgba, side = read_image(folder, name, window)
    lo, hi = side['height']['min'], side['height']['max']
    h = (lo + rgba[..., 0].astype(np.float32) / 255 * (hi - lo)).astype(np.float32)
    h[rgba[..., 3] == 0] = np.nan
    return h, side
