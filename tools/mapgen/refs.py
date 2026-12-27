"""The `refs` stage (SPEC-v1.md 6.8): the game map's image and Spalose's art, both at 2048 in the bundle, and the
game map as gamemap.webp in the map's cache folder (Square Enix data, never committed) at its own size. Its sidecar holds the
measured shift of the game map against the game transform (`game_map_shift`, the one place that measures it), in px at
2048 and in map units, or null when none stands out: the offset at which the game map's dark lines best fit the walkable
area's edge (the game map only, never the art). A viewer lines the game map up with the data by sampling it at
(u + dx, v + dy).

Map image DAT layout: flag byte at 0x30, a 16-byte name, a BITMAPINFOHEADER at 0x41 (width and height at 0x45).
Flag 0xB1 is 8-bit palettised: a u32 at 0x69 (10 in the maps checked; meaning unknown), 256 BGRA entries at 0x6D with
PS2-style alpha (0x80 = opaque), then the indices at 0x46D. remy's ffxi_maps.py reads the palette at 0x69 and the
indices at 0x469, which shifts the image 4 px right (with the right edge wrapped to the left) and the palette by one
entry; checked on maps 5358 (151_1) and 5494 (245): with 0x6D/0x46D the burnt frame edge is symmetric and every
palette alpha is 0x80. Flag 0xA1 is DXT3: fourcc at 0x69, blocks at 0x75. The palettised rows are stored bottom-up; the DXT3 blocks top
down (map 5476, 230: flipping it put the title scroll at the bottom). Our own code.
"""
import os
import struct
import time

import numpy as np
import shapely
from PIL import Image
from scipy import ndimage

from . import imgio
from . import made as MADE
from . import zonefile

ART_DIR = 'addons/remapster/img/maps'
SHIFT_MAX = 4.0       # map units searched each way for the game map's shift
SHIFT_STEP = 0.25     # map units: 1 px at 2048
SHIFT_FIT = 7.0       # grey levels of 255 the lines must be darker than their surroundings along the edge. Six maps
                      # fit their own floor at 8.8 (100) to 24.7 (235), and another or a moved map's floor at most at 5.4
SHIFT_AGREE = 1.0     # map units: the west, east, north and south halves must each find the shift this close
LINE_WINDOW = 15      # map units: the box a line is compared with
EDGE_POINTS = 20000   # at most this many points along the edge


def decode_map_dat(data):
    """RGBA array (h, w, 4), top row first."""
    flag = data[0x30]
    w, h = struct.unpack_from('<ii', data, 0x45)
    if flag == 0xB1:
        pal = np.frombuffer(data, np.uint8, 1024, 0x6D).reshape(256, 4)[:, [2, 1, 0, 3]].copy()
        pal[:, 3] = np.minimum(pal[:, 3].astype(int) * 2, 255)
        idx = np.frombuffer(data, np.uint8, w * h, 0x46D)
        rgba = pal[idx].reshape(h, w, 4)[::-1]
    elif flag == 0xA1:
        img = Image.frombytes('RGBA', (w, h), bytes(data[0x75:0x75 + w * h]), 'bcn', 2)
        rgba = np.asarray(img)
    else:
        raise ValueError(f'unknown map image flag 0x{flag:02X}')
    return np.ascontiguousarray(rgba)


def art_path(map_key, repo='.'):
    return os.path.join(repo, ART_DIR, zonefile.entry(map_key, repo).get('image') or f'{zonefile.data_name(map_key, repo)}.png')


def game_map_shift(game, walk):
    """(dx, dy) in map units at which the game map's dark lines, sampled at (u + dx, v + dy), best fit the edge of
    the walkable area `walk`, or None when no shift stands out: the lines are too faint there (a map drawn without
    them), the best fit is at the limit of the search, or the halves of the map disagree. The edge of the floor's
    colour fill is no measure: it takes in labels, icons and parchment, and was up to 3.5 units off."""
    if walk.is_empty:
        return None
    k = game.shape[1] / 512.0
    grey = game[..., :3].astype(np.float32).mean(axis=2)
    dark = ndimage.uniform_filter(grey, int(LINE_WINDOW * k)) - grey
    p = shapely.get_coordinates(shapely.segmentize(walk.boundary, 0.5))
    p = p[::len(p) // EDGE_POINTS + 1]
    mid = np.median(p, axis=0)
    parts = [np.ones(len(p), bool), *(m for i in (0, 1) for m in (p[:, i] < mid[i], p[:, i] >= mid[i]) if m.any())]
    steps = np.arange(-SHIFT_MAX, SHIFT_MAX + SHIFT_STEP / 2, SHIFT_STEP)
    fit = np.empty((len(parts), len(steps), len(steps)))
    for i, dy in enumerate(steps):
        for j, dx in enumerate(steps):
            at = ndimage.map_coordinates(dark, [(p[:, 1] + dy) * k - 0.5, (p[:, 0] + dx) * k - 0.5], order=1)
            fit[:, i, j] = [at[m].mean() for m in parts]
    found = []
    for f in fit:
        i, j = np.unravel_index(f.argmax(), f.shape)
        found.append((float(steps[j]), float(steps[i])))
    dx, dy = found[0]
    if (fit[0].max() < SHIFT_FIT or max(abs(dx), abs(dy)) >= SHIFT_MAX
            or any(max(abs(x - dx), abs(y - dy)) > SHIFT_AGREE for x, y in found[1:])):
        return None
    return dx, dy


def client_shift(bundle, game=None):
    """`game_map_shift` of the map as [dx, dy] px at 2048, or None when no shift stands out or there is no geometry.
    `game` is the game map at its own size, by default the one in the map's cache."""
    from .bundle import union
    if game is None and imgio.sidecar(bundle.cache, 'gamemap'):
        game, _ = imgio.read_image(bundle.cache, 'gamemap')
    if game is None or not bundle.exists('geometry', 'walkable.geojson'):
        return None
    shift = game_map_shift(game, union(bundle.read_features('geometry', 'walkable.geojson'), {'walkable'}))
    return None if shift is None else [round(v * 4) for v in shift]


def build(bundle, client, repo='.'):
    t0 = time.time()
    MADE.forget(bundle, 'refs')
    frame = bundle.frame()
    if frame['record']['file_id'] is None:        # a frame of ours: the game map and the hand-drawn one show something else, or there are none
        for p in (*(os.path.join(bundle.cache, f'gamemap.{x}') for x in ('webp', 'json')), bundle.path('ref', 'game.png'), bundle.path('ref', 'art.png')):
            if os.path.exists(p):
                os.remove(p)
        MADE.record(bundle, 'refs', [])
        bundle.log('refs', t0, game=None, art=False, shift=None)
        return
    size = frame['grid']
    with open(client.path(frame['record']['file_id']), 'rb') as fh:
        game = decode_map_dat(fh.read())
    Image.fromarray(game).resize((size, size), Image.NEAREST).save(bundle.path('ref', 'game.png'))
    shift = client_shift(bundle, game)
    imgio.write_image(bundle.cache, 'gamemap', game, {
        'frame': 'frame.json', 'grid': game.shape[1], 'level': None, 'cut': None,
        'shift': None if shift is None else {'px_2048': shift, 'map_units': [round(v / 4, 2) for v in shift],
                                             'how': 'sample the game map at (u + dx, v + dy) to line it up'},
        'source': {'tiers': ['client'], 'tool': 'tools/mapgen refs', 'file_id': frame['record']['file_id']}})
    art = art_path(bundle.map, repo)
    has_art = os.path.exists(art)
    if has_art:
        img = Image.open(art).convert('RGBA')
        if img.size != (size, size):
            img = img.resize((size, size), Image.BICUBIC)
        img.save(bundle.path('ref', 'art.png'))
    MADE.record(bundle, 'refs', [os.path.join(bundle.cache, 'gamemap.json')])
    bundle.log('refs', t0, game=f'{game.shape[1]}x{game.shape[0]}', art=has_art, shift=shift)
