"""Decode a zone's collision triangles (ZoneDef section 0x1C) from the retail install, read-only.

Origin: derived from GordianXI (https://github.com/GordianXI/GordianXI), MIT licence, via the Remapster SVG POC's mzb.py.
It follows these GordianXI sources:
  src/Gordian.Core/Resources/ZoneDataLoader.cs                 TryExtractKeyTables, FindCollisionZoneDef
  src/Gordian.Core/Resources/Graphics/ZoneDefDecoder.cs        DecryptZoneObjects (the XOR pass only)
  src/Gordian.Core/Resources/Graphics/ZoneCollisionDecoder.cs  DecodeTriangles, MapFloorOf
Build-time tool only: it reads the owner's DATs to generate map data. It is never part of the Windower addon.

  MIT License
  Copyright (c) 2026 GordianXI Team

  Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated
  documentation files (the "Software"), to deal in the Software without restriction, including without limitation the
  rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit
  persons to whom the Software is furnished to do so, subject to the following conditions:

  The above copyright notice and this permission notice shall be included in all copies or substantial portions of the
  Software.

  THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE
  WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR
  COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
  OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

Output axes (SPEC.md section 3): x east, n north, h height with up positive. The client stores (x, y down, z north);
this module converts once.
"""
import os
import struct

import numpy as np

from tools.gatherers.dat import zone_model_file

TABLE1_SIG = bytes((0xE2, 0xE5, 0x06, 0xA9))
SECTION_ZONEDEF = 0x1C
KEYS = ('a', 'b', 'c', 'normal', 'wall', 'terrain', 'map_id', 'roofed', 'source')


def key_table1(root):
    """The 256-byte zone key table from FFXiMain.dll, found by its signature."""
    with open(os.path.join(root, 'FFXiMain.dll'), 'rb') as fh:
        dll = fh.read()
    i = dll.find(TABLE1_SIG, 0x30000)
    if i < 0:
        i = dll.find(TABLE1_SIG)
    if i < 0:
        raise ValueError('zone key table not found in FFXiMain.dll')
    return dll[i:i + 256]


def sections(dat):
    """(type, 4-char name, payload offset, payload size) of each section of a DAT, in file order."""
    pos = 0
    while pos + 16 <= len(dat):
        meta, = struct.unpack_from('<I', dat, pos + 4)
        size = ((meta >> 7) & 0x7FFFF) * 16
        if size < 16:
            break
        yield meta & 0x7F, dat[pos:pos + 4].decode('latin-1').rstrip('\0 '), pos + 16, size - 16
        pos += size


def zonedef_payload(dat):
    """Payload of the ZoneDef the player walks (FindCollisionZoneDef): the first ZoneDef outside a 'ship' directory,
    except in a voyage zone (a vessel ZoneDef plus Route sections under 'mode'), where it is the vessel's."""
    zone_def = vessel_def = None
    routes = False
    dirs = []
    for typ, name, off, size in sections(dat):
        if typ == 0x01:
            dirs.append(name)
        elif typ == 0x00:
            if dirs:
                dirs.pop()
        elif typ == 0x06 and dirs and dirs[-1].lower() == 'mode':
            routes = True
        elif typ == SECTION_ZONEDEF:
            if any(d.lower() == 'ship' for d in dirs):
                vessel_def = vessel_def or (off, size)
            else:
                zone_def = zone_def or (off, size)
    pick = vessel_def if routes and vessel_def else zone_def
    if pick is None:
        raise ValueError('no ZoneDef section')
    return bytearray(dat[pick[0]:pick[0] + pick[1]])


def interior_file_id(sub_area):
    return sub_area + (0x14768 - 0x271) if sub_area >= 0x271 else sub_area + 0x64


def decrypt(payload, table1):
    """In-place XOR pass of DecryptZoneObjects (header mode > 0x1A). The collision block lies past the names."""
    meta0, meta4 = struct.unpack_from('<II', payload, 0)
    if (meta0 >> 24) & 0xFF <= 0x1A:
        return
    length = min(meta0 & 0xFFFFFF, len(payload) - 8)
    key = table1[((meta4 >> 24) & 0xFF) ^ 0xFF]
    counter = consumed = 0
    p = 8
    while consumed < length:
        n = ((key >> 4) & 7) + 16
        if key & 1 and consumed + n < length:
            for k in range(p, min(p + n, len(payload))):
                payload[k] ^= 0xFF
        p += n
        counter += 1
        key += counter
        consumed += n


def map_floor_of(flags):
    """The placement's in-game map id: flag bits 3-5 low, bits 26-27 high."""
    return ((flags >> 3) & 7) | (((flags >> 26) & 3) << 3)


def _empty():
    return {k: [] for k in KEYS}


def decode_triangles(payload, source=0, pieces=None):
    """World triangles of a decrypted ZoneDef payload: dict of arrays (see KEYS) plus 'pairs' (placements). `pieces`, a
    list, gets (transform offset, mesh offset, number of triangles) of each placement, in the triangles' order."""
    u32 = lambda o: struct.unpack_from('<I', payload, o)[0]
    block = u32(0x08)
    group_count, groups = u32(block + 0x08), u32(block + 0x0C)
    out = _empty()
    seen = set()
    p = groups
    for _ in range(group_count):
        pairs = u32(p) & 0x7FF
        p += 4
        for _ in range(pairs):
            pair = struct.unpack_from('<II', payload, p)
            p += 8
            if pair not in seen:
                seen.add(pair)
                before = len(out['a'])
                _append_object(payload, *pair, out, source)
                if pieces is not None:
                    pieces.append((*pair, len(out['a'][-1]) if len(out['a']) > before else 0))
        p += 4  # zero terminator
    res = _arrays(out)
    res['pairs'] = len(seen)
    return res


def _arrays(out):
    shapes = {'a': (0, 3), 'b': (0, 3), 'c': (0, 3), 'normal': (0, 3)}
    dtypes = {'wall': bool, 'roofed': bool, 'terrain': np.int8, 'map_id': np.int8, 'source': np.int32}
    res = {}
    for k, v in out.items():
        if k in shapes:
            res[k] = np.asarray(v, np.float64).reshape(shapes[k]) if not v else np.concatenate(v)
        else:
            res[k] = np.asarray(np.concatenate(v) if v else [], dtypes[k])
    return res


def _to_xnh(v):
    """Client (x, y down, z north) -> (x east, n north, h up)."""
    return np.stack([v[:, 0], v[:, 2], -v[:, 1]], axis=1)


def _append_object(payload, tf, mesh, out, source):
    to_world = np.array(struct.unpack_from('<16f', payload, tf), dtype=np.float64).reshape(4, 4)   # row-vector form
    to_local = np.array(struct.unpack_from('<16f', payload, tf + 0x40), dtype=np.float64).reshape(4, 4)
    flags, = struct.unpack_from('<I', payload, tf + 0xA4)
    positions, normals, indices = struct.unpack_from('<III', payload, mesh)
    tri_count, = struct.unpack_from('<H', payload, mesh + 0x0C)
    vcount, ncount = (normals - positions) // 12, (indices - normals) // 12
    if vcount <= 0 or ncount <= 0:
        return
    verts = np.array(struct.unpack_from(f'<{vcount * 3}f', payload, positions)).reshape(-1, 3)
    norms = np.array(struct.unpack_from(f'<{ncount * 3}f', payload, normals)).reshape(-1, 3)
    w = np.array(struct.unpack_from(f'<{tri_count * 4}H', payload, indices), dtype=np.int64).reshape(-1, 4)
    i0, i1, i2, n = w[:, 0] & 0x7FFF, w[:, 1] & 0x3FFF, w[:, 2] & 0x3FFF, w[:, 3] & 0x7FFF
    ok = (i0 < vcount) & (i1 < vcount) & (i2 < vcount) & (n < ncount)
    w, i0, i1, i2, n = w[ok], i0[ok], i1[ok], i2[ok], n[ok]
    world = verts @ to_world[:3, :3] + to_world[3, :3]
    nrm = norms[n] @ to_local.T[:3, :3]  # Vector3.TransformNormal(n, Transpose(toLocal)), row-vector form
    length = np.linalg.norm(nrm, axis=1)
    keep = length > 1e-6
    k = int(keep.sum())
    if not k:
        return
    out['a'].append(_to_xnh(world[i0][keep]))
    out['b'].append(_to_xnh(world[i1][keep]))
    out['c'].append(_to_xnh(world[i2][keep]))
    out['normal'].append(_to_xnh(nrm[keep] / length[keep, None]))
    out['wall'].append(((w[:, 2] & 0x4000) != 0)[keep])
    out['terrain'].append((((w[:, 0] >> 15) & 1) + ((w[:, 1] >> 14) & 2) + ((w[:, 2] >> 13) & 4)
                           + ((w[:, 3] >> 12) & 8))[keep])
    out['map_id'].append(np.full(k, map_floor_of(flags)))
    out['roofed'].append(np.full(k, bool((flags >> 2) & 1)))
    out['source'].append(np.full(k, source))


def load_dat(path, table1, source=0):
    with open(path, 'rb') as fh:
        dat = fh.read()
    payload = zonedef_payload(dat)
    decrypt(payload, table1)
    return decode_triangles(payload, source)


def concat(parts):
    res = {k: np.concatenate([p[k] for p in parts]) for k in KEYS}
    res['pairs'] = sum(p['pairs'] for p in parts)
    return res


def load_zone(client, zone, sub_areas=()):
    """The zone DAT's triangles plus those of each sub-area DAT (interiors are in zone space already).
    Returns (triangles, {sub_area: dat path}); a sub-area whose DAT is missing or empty is left out."""
    table1 = key_table1(client.root)
    tris = load_dat(client.path(zone_model_file(zone)), table1)
    parts, loaded = [tris], {}
    for sa in sorted(set(sub_areas)):
        path = client.path(interior_file_id(sa))
        if not path:
            continue
        try:
            t = load_dat(path, table1, source=sa)
        except (ValueError, struct.error):
            continue
        if len(t['a']):
            parts.append(t)
            loaded[sa] = os.path.relpath(path, client.root)
    return (concat(parts) if len(parts) > 1 else tris), loaded


def save(path, tris):
    from .imgio import write_npz
    write_npz(path, pairs=tris['pairs'], **{k: tris[k] for k in KEYS})


def load(path):
    with np.load(path) as z:
        res = {k: z[k] for k in KEYS}
        res['pairs'] = int(z['pairs'])
    return res


def own(tris, frame):
    """The triangles of the frame's own map, as a mask: all of them unless its zone was cut into several (SPEC 32)."""
    if (frame.get('cut') or {'whole': True})['whole']:
        return np.ones(len(tris['a']), bool)
    return tris['map_id'] == frame['map_id']
