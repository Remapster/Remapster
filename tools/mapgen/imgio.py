"""Images in zones/ (SPEC.md section 5): lossless 8-bit WebP with a sidecar JSON, tiled above 16383 px.

A tile that is all one colour of nothing (alpha 0, or the `empty` colour the writer names) is not written: the sidecar's
`empty` says which tiles those are and in what colour they read.

The only code that reads and writes these files. `write_image` and `read_image` take (rows, cols, 3 or 4) uint8
arrays; `write_height` and `read_height` take float heights in yalm with NaN for nodata, stored as RGBA with R = G = B,
alpha 0 for nodata, and the level's min and max in the sidecar. Every write goes to a temporary file that is then
renamed over the target, so a read-only original (hardlinked into agent-in) can still be replaced (review round 3, m2).
A rewrite whose pixels and sidecar are unchanged keeps the old files and their date, so reruns leave no diff.
"""
import collections
import glob
import io
import json
import os
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from PIL import Image

from . import osys

FORMAT = 'remapster-raster/1'
MAX_SIDE = 16383          # the WebP limit; larger images are tiled
TILE = 8192               # tile side
SMALL = 2048              # file side of a picture the tools cut from again and again (the texture maps)
WRITERS = 2               # tiles encoded at once while the next is drawn (Pillow lets go of the GIL for it)
WEBP = {'format': 'WEBP', 'lossless': True, 'exact': True, 'method': 1}
# The texture maps (cached, never committed): lossless WebP's `quality` is its effort, 80 unless given. At 0 an 8192 px
# texture map encodes 2 to 5 times faster with 0.5 GB less memory, the same pixels and under 1% more bytes. The
# committed height maps keep WEBP: for them it saves a third of a few seconds and costs a third more bytes.
TEXTURE = {**WEBP, 'quality': 0}


NPZ_LEVEL = 1               # zlib level of the npz caches: 6, numpy's, takes 14 s on 111's spans for 10% less disk


def write_npz(path, **arrays):
    """np.savez_compressed at NPZ_LEVEL: the same arrays, read back by np.load."""
    import zipfile
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED, compresslevel=NPZ_LEVEL) as z:
        for k, v in arrays.items():
            with z.open(f'{k}.npy', 'w', force_zip64=True) as fh:
                np.lib.format.write_array(fh, np.asanyarray(v), allow_pickle=False)


def atomic_write(path, data):
    """Write bytes or text to path through a temporary file and a rename."""
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    tmp = f'{path}.tmp{os.getpid()}'
    with open(tmp, 'wb') as fh:                   # bytes, so text is UTF-8 with LF line ends on every platform
        fh.write(data if isinstance(data, bytes) else data.encode('utf-8'))
    osys.replace(tmp, path)


def json_text(data):
    return json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + '\n'


def encode(arr, webp=WEBP):
    buf = io.BytesIO()
    Image.fromarray(arr).save(buf, **webp)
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


class Encoders:
    """Parts being encoded and written, at most WRITERS at once, for one image or several in a row: so many pictures
    in memory and no more, while the caller draws the next part (Pillow lets go of the GIL to encode). Shared by the
    images of a stage (start_parts), one image's parts encode while the next image is drawn; a town's three 8192 px
    texture maps, one part each, encode side by side instead of one after the other."""

    def __init__(self, n=WRITERS):
        self.n, self.pool, self.flying = n, ThreadPoolExecutor(n), collections.deque()

    def submit(self, fn, *args):
        while len(self.flying) >= self.n:
            self.flying.popleft().result()
        f = self.pool.submit(fn, *args)
        self.flying.append(f)
        return f

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.pool.shutdown(wait=True)


def _files(part, rows, cols, small):
    """(suffix, x, y, w, h, pixels or None) of each file to write: the parts, cut in files of `small` px when given."""
    for suffix, x, y, w, h in windows(rows, cols):
        px = part(x, y, w, h)
        if not small or px is None:
            yield suffix, x, y, w, h, px
            continue
        for v in range(0, h, small):
            for u in range(0, w, small):
                yield (f'{(y + v) // small}_{(x + u) // small}', x + u, y + v, min(small, w - u), min(small, h - v),
                       px[v:v + small, u:u + small])


def write_parts(folder, name, shape, channels, part, meta, empty=None, webp=WEBP, small=None):
    """As write_image, for an image made one part at a time: part(x, y, w, h) returns the (h, w, channels) uint8
    pixels of one window of `windows(*shape)`. The parts are asked for in order, on the caller's thread, and encoded
    beside it, at most WRITERS at a time. `empty`: the colour of a 3-channel image where it shows nothing. A tile that
    is all `empty` is not written, and part may return None for one it knows to be so without drawing it; the
    sidecar's `empty` lists them, so they read as they would have. `webp`: the encoder's settings (TEXTURE for texture
    maps). `small`: the side of the files, when a part is to be written in several: a crop then decodes little more
    than it shows. The parts are drawn as without it."""
    with Encoders() as encoders:
        return start_parts(folder, name, shape, channels, part, meta, encoders, empty, webp, small)()


def start_parts(folder, name, shape, channels, part, meta, encoders, empty=None, webp=WEBP, small=None):
    """write_parts with the Encoders of several images: draws every part now, and returns a function that waits for
    this image's files and writes its sidecar (the sidecar, as write_parts)."""
    rows, cols = shape
    tiled = tile_layout(rows, cols) is not None or bool(small and max(rows, cols) > small)
    files, tiles, blank, writing = [], [] if tiled else None, [], []

    def store(px, p):
        """Encode a part and write it; False when the file is that already."""
        data = encode(px, webp)
        if os.path.exists(p):
            with open(p, 'rb') as fh:
                if fh.read() == data:
                    return False
        atomic_write(p, data)
        return True
    for suffix, x, y, w, h, px in _files(part, rows, cols, small if tiled else None):
        if px is None:
            if empty is None:
                raise ValueError(f'{name}: no part at {x},{y}, and no colour for an empty one')
            if tiled:
                blank.append([x, y, w, h])
                continue
            px = np.full((h, w, channels), empty, np.uint8)
        px = np.ascontiguousarray(px, dtype=np.uint8)
        if px.shape != (h, w, channels):
            raise ValueError(f'{name}: part at {x},{y} is {px.shape}, want {(h, w, channels)}')
        if tiled and channels == 4 and not px[..., 3].any():
            continue                        # a tile with no content is not written
        if tiled and empty is not None and (px == np.asarray(empty, np.uint8)).all():
            blank.append([x, y, w, h])
            continue
        fn = f'{name}.webp' if suffix is None else f'{name}.{suffix}.webp'
        files.append(fn)
        if tiled:
            tiles.append({'file': fn, 'x': x, 'y': y, 'w': w, 'h': h})
        writing.append(encoders.submit(store, px, os.path.join(folder, fn)))

    def finish():
        changed = any([f.result() for f in writing])
        side = {**meta, 'format': FORMAT, 'size': [cols, rows], 'channels': int(channels), 'tiles': tiles}
        if blank:
            side['empty'] = {'colour': [int(v) for v in empty], 'tiles': blank}
        side['source'] = {**side.get('source', {}), 'date': time.strftime('%Y-%m-%d')}
        old = sidecar(folder, name)
        remove_image(folder, name, keep=set(files) | {f'{name}.json'})   # stale tiles
        if old is not None and not changed and _same_side(old, side):
            return old
        atomic_write(os.path.join(folder, f'{name}.json'), json_text(side))
        return side
    return finish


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
                osys.remove(p)


def read_image(folder, name, window=None):
    """(array, sidecar). `window` is (x, y, w, h) in pixels; only the tiles it touches are decoded. Pixels of tiles
    that were not written read as the sidecar's `empty` colour, or zero."""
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
    if side.get('empty'):
        out[:] = side['empty']['colour']
    for t in side['tiles']:
        x0, y0 = max(x, t['x']), max(y, t['y'])
        x1, y1 = min(x + w, t['x'] + t['w']), min(y + h, t['y'] + t['h'])
        if x0 >= x1 or y0 >= y1:
            continue
        part = decode(os.path.join(folder, t['file']), side['channels'])
        out[y0 - y:y1 - y, x0 - x:x1 - x] = part[y0 - t['y']:y1 - t['y'], x0 - t['x']:x1 - t['x']]
    return out, side


def reduced(folder, name, px):
    """A whole picture as RGB, at most about `px` pixels a side, for a look at it: a tiled one is shrunk tile by tile
    by a whole number, no more than its files' side, so it never sits in memory whole; one in a single file comes as
    it is."""
    side = sidecar(folder, name)
    if side is None:
        raise FileNotFoundError(os.path.join(folder, f'{name}.json'))
    if side['tiles'] is None:
        with Image.open(os.path.join(folder, f'{name}.webp')) as im:
            return im.convert('RGB')
    cols, rows = side['size']
    k = 1
    corners = [v for t in side['tiles'] for v in (t['x'], t['y'])] + [TILE]
    while max(cols, rows) / k > px and all(v % (2 * k) == 0 for v in corners):
        k *= 2                                    # a whole number of each tile's pixels to one: tiles may be SMALL
    out = Image.new('RGB', (-(-cols // k), -(-rows // k)), tuple((side.get('empty') or {}).get('colour', (0, 0, 0))))
    for t in side['tiles']:
        with Image.open(os.path.join(folder, t['file'])) as im:
            out.paste(im.convert('RGB').reduce(k), (t['x'] // k, t['y'] // k))
    return out


def crop(folder, name, box):
    """The box (x0, y0, x1, y1) in px of a picture as RGB, only its tiles decoded; black outside, as Image.crop."""
    side = sidecar(folder, name)
    if side is None:
        raise FileNotFoundError(os.path.join(folder, f'{name}.json'))
    (cols, rows), (x0, y0, x1, y1) = side['size'], box
    out = Image.new('RGB', (x1 - x0, y1 - y0))
    a, b, c, d = max(x0, 0), max(y0, 0), min(x1, cols), min(y1, rows)
    if a < c and b < d:
        arr, _ = read_image(folder, name, (a, b, c - a, d - b))
        out.paste(Image.fromarray(arr).convert('RGB'), (a - x0, b - y0))
    return out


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
    """(float32 heights in yalm with NaN for nodata, sidecar). A picture in one file read whole is read by its red and
    alpha channels alone, so no RGBA copy of it is made."""
    side = sidecar(folder, name)
    if side is None:
        raise FileNotFoundError(os.path.join(folder, f'{name}.json'))
    lo, hi = side['height']['min'], side['height']['max']
    lut = (lo + np.arange(256, dtype=np.float32) / 255 * (hi - lo)).astype(np.float32)    # the height of each grey
    if side['tiles'] is None and window is None:
        with Image.open(os.path.join(folder, f'{name}.webp')) as im:
            im.load()
            v = np.asarray(im.getchannel('R'))
            alpha = np.asarray(im.getchannel('A')) if 'A' in im.getbands() else None
    else:
        rgba = read_image(folder, name, window)[0]
        v, alpha = rgba[..., 0], rgba[..., 3]
    h = lut[v]
    if alpha is not None:
        h[alpha == 0] = np.nan
    return h, side
