"""The `refs` stage (SPEC.md 6.8): the client's own map image and Spalose's art, both at 2048 in the bundle, and the
client map as gamemap.webp in the map's cache folder (Square Enix data, never committed) at its own size. Its sidecar holds the
measured shift of the client map against the game transform: the offset, in px at 2048 and in map units, at which the
walkable area's edge best fits the client map's walls (`check.compare`, the client map only, never the art). A
viewer lines the client map up with the data by sampling it at (u + dx, v + dy).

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
from PIL import Image

from . import imgio

ART_DIR = 'img/maps'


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
    return os.path.join(repo, ART_DIR, f'{map_key}.png')


def client_shift(bundle, frame, game):
    """[dx, dy] px at 2048 at which the walkable edge best fits the client map's walls, or None without geometry."""
    from . import check
    from .bundle import union
    if not bundle.exists('geometry', 'walkable.geojson'):
        return None
    walk = union(bundle.read_features('geometry', 'walkable.geojson'), {'walkable'})
    if walk.is_empty:
        return None
    geo = check.fill_mask(walk, 2048)
    img = np.asarray(Image.fromarray(game).resize((2048, 2048), Image.NEAREST))
    m, _, _ = check.compare(geo, img, check.client_style(img, frame['params']['client_style']))
    return [int(v) for v in m['best_edge_shift']]


def build(bundle, client, repo='.'):
    t0 = time.time()
    frame = bundle.frame()
    size = frame['grid']
    with open(client.path(frame['record']['file_id']), 'rb') as fh:
        game = decode_map_dat(fh.read())
    Image.fromarray(game).resize((size, size), Image.NEAREST).save(bundle.path('ref', 'game.png'))
    shift = client_shift(bundle, frame, game)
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
    bundle.log('refs', t0, game=f'{game.shape[1]}x{game.shape[0]}', art=has_art, shift=shift)
