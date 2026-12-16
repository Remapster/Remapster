"""Synthetic inputs for the mapgen tests: a ZoneDef payload, a map image DAT, small bundles."""
import struct

import numpy as np

IDENTITY = struct.pack('<16f', *np.eye(4).ravel())


def zonedef_payload(objects):
    """A decrypted ZoneDef payload with one group. objects: list of (flags, verts (client xyz), tris) where tris are
    (i0, i1, i2, normal index, terrain, wall) and the normals list is [(0, -1, 0)] (up in client axes)."""
    blobs = bytearray(0x40)              # header; block at 0x10
    struct.pack_into('<I', blobs, 0x08, 0x10)
    pairs = []
    body = bytearray()
    base = 0x200
    for flags, verts, tris in objects:
        tf = base + len(body)
        t = bytearray(IDENTITY + IDENTITY + bytes(0xB0 - 0x80))
        struct.pack_into('<I', t, 0xA4, flags)
        body += t
        mesh = base + len(body)
        hdr = bytearray(0x10)
        body += hdr
        pos = base + len(body)
        body += struct.pack(f'<{len(verts) * 3}f', *np.asarray(verts, float).ravel())
        nrm = base + len(body)
        body += struct.pack('<3f', 0, -1, 0)
        idx = base + len(body)
        for i0, i1, i2, n, terrain, wall in tris:
            w0 = i0 | ((terrain & 1) << 15)
            w1 = i1 | (((terrain >> 1) & 1) << 15)
            w2 = i2 | (((terrain >> 2) & 1) << 15) | (0x4000 if wall else 0)
            w3 = n | (((terrain >> 3) & 1) << 15)
            body += struct.pack('<4H', w0, w1, w2, w3)
        struct.pack_into('<IIIH', body, mesh - base, pos, nrm, idx, len(tris))
        pairs.append((tf, mesh))
    groups = 0x100
    payload = bytearray(base) + body
    struct.pack_into('<II', payload, 0x10 + 0x08, 1, groups)
    g = struct.pack('<I', len(pairs)) + b''.join(struct.pack('<II', *p) for p in pairs) + bytes(4)
    payload[groups:groups + len(g)] = g
    payload[0:0x08] = bytes(8)            # mode 0: decrypt() leaves it alone
    struct.pack_into('<I', payload, 0x08, 0x10)
    return payload


def dxt3_dat(w, h, top_left_rgb565):
    """A map image DAT (flag 0xA1) of DXT3 blocks, all black and opaque except the top-left block."""
    d = bytearray(0x75 + w * h)
    d[0x30] = 0xA1
    struct.pack_into('<iii', d, 0x41, 40, w, h)
    d[0x69:0x6D] = b'DXT3'
    for i in range(w * h // 16):
        o = 0x75 + 16 * i
        d[o:o + 8] = b'\xff' * 8                                           # alpha 15 everywhere
        struct.pack_into('<HHI', d, o + 8, top_left_rgb565 if i == 0 else 0, 0, 0)
    return bytes(d)


def pal8_dat(index_image, palette):
    """A map image DAT (flag 0xB1) holding a (h, w) index image (top row first) and 256 BGRA palette entries."""
    h, w = index_image.shape
    d = bytearray(0x46D + w * h)
    d[0x30] = 0xB1
    struct.pack_into('<iii', d, 0x41, 40, w, h)
    struct.pack_into('<I', d, 0x69, 10)
    d[0x6D:0x46D] = bytes(np.asarray(palette, np.uint8).ravel())
    d[0x46D:] = bytes(np.ascontiguousarray(index_image[::-1]).ravel())     # stored bottom-up
    return bytes(d)
