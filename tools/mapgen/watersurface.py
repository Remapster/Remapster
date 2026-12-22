"""Where a zone's water stands: the surfaces the game itself draws, read from the zone's DAT.

A zone's sea, lakes and canals are not in its placement list (mmb.place) and not in its collision, which only marks the
bed under them as wet (terrain 9: 239's goes from -14 yalm up to 0.2). The client draws them as effects: a generator
(section 0x05) names a mesh (section 0x2E) in its own folder and puts it at a place, turn and scale. `surfaces` takes
those that are water by shape: level (LEVEL of their area lies flat), LEAST square yalm or more, not weather (the sky's
clouds), with wet collision under them within the frame. So 239, 240 and 238 have theirs at 0, 232 at -1.5, 236 at
-9.84, 246 at -15; 241's river comes down from 0 to -4.

`raster` is what the shore tracer (geolines/shore.py) reads: the water's height over the map, NaN where there is none. A
map whose water the client draws some other way, or that has none, has none here, and is traced as before.
"""
import logging
import os
import struct

import numpy as np

from . import collision
from .imgio import atomic_write

log = logging.getLogger('mapgen')

GENERATOR = 0x05
WEATHER = 'weat'          # the folder of the sky's effects
OP_SETUP, OP_TURN, OP_SCALE = 0x01, 0x09, 0x0F      # a generator's commands: the mesh and its place, its turn, its scale
FLAT = 0.95               # |normal's height| of a triangle that lies flat (18 degrees: a river runs down)
LEVEL = 0.98              # share of a water surface's area that lies flat (a lamp's disc of light 0.9, a cloud 0.5)
LEAST = 150.0             # square yalm: smaller is a fountain, a ring on the water, a lily pad
BED = 1.0                 # yalm: wet collision under a surface may stand this far over it (236: a wet quay, 0.7)
FILE = ('geometry', 'water.npz')
RULES = 1                 # goes up when what `surfaces` takes changes, so kept files are read again


def commands(gen):
    """(op, bytes) of a generator's set-up commands: a word whose low byte is the op and next five bits the length in
    words, from the offset at 0x74 to the one at 0x78 (both count the section's 16 byte header)."""
    if len(gen) < 0x80:
        return
    p, end = (v - 16 for v in struct.unpack_from('<2I', gen, 0x74))
    while 0 <= p and p + 4 <= min(end, len(gen)):
        word, = struct.unpack_from('<I', gen, p)
        op, n = word & 0xFF, (word >> 8) & 0x1F
        if not op or not n or p + 4 * n > len(gen):
            return
        yield op, gen[p:p + 4 * n]
        p += 4 * n


def placed_meshes(dat, table1, table2):
    """[(generator name, triangles (T, 3, 3) as world x, n, h)] of every effect in a DAT, weather left out, that puts
    a mesh of its own folder somewhere."""
    from . import mmb
    folders, gens, meshes = [], [], {}
    for typ, name, off, size in collision.sections(dat):
        if typ == 0x01:
            folders.append(name)
        elif typ == 0x00:
            if folders:
                folders.pop()
        elif WEATHER in folders:
            continue
        elif typ == GENERATOR:
            gens.append((tuple(folders), name, dat[off:off + size]))
        elif typ == mmb.SECTION_MESH:
            meshes.setdefault((tuple(folders), name), (off, size))
    out = []
    for folder, name, gen in gens:
        link, pos, turn, scale = None, (0.0,) * 3, (0.0,) * 3, (1.0,) * 3
        for op, b in commands(gen):
            if op == OP_SETUP and len(b) >= 32:
                link = b[12:16].decode('latin-1').rstrip('\0 ')
                pos = struct.unpack_from('<3f', b, 20)
            elif op == OP_TURN and len(b) >= 16:
                turn = struct.unpack_from('<3f', b, 4)
            elif op == OP_SCALE and len(b) >= 16:
                scale = struct.unpack_from('<3f', b, 4)
        at = meshes.get((folder, link))
        if at is None:
            continue
        buf = bytearray(dat[at[0]:at[0] + at[1]])
        mmb.decrypt_mesh(buf, table1, table2)
        m = mmb.trs(pos, turn, scale)
        tris = [(s.pos @ m[:3, :3] + m[3, :3])[s.tri] for s in mmb.parse_mesh(buf, link).submeshes]
        if tris:
            w = np.concatenate(tris)
            out.append((name, np.stack([w[..., 0], w[..., 2], -w[..., 1]], -1)))     # the client's y points down
    return out


def is_water(tri, wet):
    """Whether an effect's triangles are a sheet of water (module notes). wet: the collision's wet triangles."""
    n = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    size = np.linalg.norm(n, axis=1)
    area = size / 2
    if area.sum() < LEAST or area[np.abs(n[:, 2]) >= FLAT * size].sum() < LEVEL * area.sum() or not len(wet):
        return False
    lo, hi = tri.reshape(-1, 3).min(0), tri.reshape(-1, 3).max(0)
    c = wet.mean(1)
    return bool((((c[:, :2] >= lo[:2]) & (c[:, :2] <= hi[:2])).all(1) & (c[:, 2] <= hi[2] + BED)).any())


def surfaces(bundle, client=None):
    """The map's water as triangles (T, 3, 3) world x, n, h; none when it has none. Kept in the map's cache
    (geometry/water.npz); without the kept file and without the game's files there is none, and the log says so."""
    frame, path = bundle.frame(), bundle.path(*FILE)
    key = f'{RULES} {frame["client"].get("zone_dat")}'
    if not (frame.get('cut') or {'whole': True})['whole']:
        key += f' {frame["cut"]["input"]}'
    try:
        with np.load(path) as z:
            if str(z['key']) == key:
                return z['tri']
    except (OSError, ValueError, KeyError):
        pass
    from . import mmb
    try:
        if client is None:
            from tools.gatherers.dat import Client
            client = Client()
        with open(client.path(collision.zone_model_file(frame['zone'])), 'rb') as fh:
            dat = fh.read()
        found = placed_meshes(dat, mmb.key_table1(client.root), mmb.key_table2(client.root))
    except (Exception, SystemExit) as e:                       # noqa: BLE001 - no game files here: trace without water
        log.warning('water: the zone\'s water surfaces are not read (%s): no shore lines', e)
        return np.zeros((0, 3, 3))
    c = collision.load(bundle.path('collision.npz'))
    wet = (c['terrain'] == frame['params']['water_terrain']) & collision.own(c, frame)      # the map's own
    wet = np.stack([c[k][wet] for k in ('a', 'b', 'c')], 1).astype(float)
    tri = [t for _, t in found if is_water(t, wet)]
    tri = np.concatenate(tri) if tri else np.zeros((0, 3, 3))
    import io
    buf = io.BytesIO()
    np.savez_compressed(buf, key=np.array(key), tri=tri)
    atomic_write(path, buf.getvalue())
    return tri


def raster(tri, frame, g=2048):
    """The water's height per px of the map (the highest where two lie over each other), NaN off it; None for none."""
    from .geolines.detect import to_px
    from .heights import level_raster
    if not len(tri):
        return None
    out = level_raster(to_px(frame, tri.reshape(-1, 3), 512).reshape(-1, 3, 2), tri[:, :, 2], g)
    return out if np.isfinite(out).any() else None
