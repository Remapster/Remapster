"""Decode a zone's visual meshes (section 0x2E), textures (0x20) and mesh placements (the 0x1C ZoneDef object list)
from the retail install, read-only. SPEC.md section 7.

Origin: derived from GordianXI (https://github.com/GordianXI/GordianXI), MIT licence. It follows these GordianXI sources:
  src/Gordian.Core/Resources/Graphics/ZoneMeshDecoder.cs   DecryptZoneMesh, ParseZoneMesh, LooksLikeSubmesh,
                                                             ComputeMedianPosition
  src/Gordian.Core/Resources/Graphics/ZoneDefDecoder.cs    DecryptZoneObjects (name unmasking), DetectObjectStride,
                                                             ParseZonePlacements, CreateTrsMatrix, IsMirrored,
                                                             IsSkyMesh, ResolveTemplate, ResolveLodTemplates (high slot)
  src/Gordian.Core/Resources/Graphics/ZoneMeshTemplates.cs Register (name, name tail and section id ranks)
  src/Gordian.Core/Resources/Graphics/TextureDecoder.cs    DecodeTexture (DXT via Pillow's bcn decoder, paletted, 32-bit)
  src/Gordian.Core/Resources/ZoneDataLoader.cs             ParseZoneContainer (which sections feed which table)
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

Output axes (SPEC.md section 3): x east, n north, h height with up positive, as collision.py. Placed vertices are
world positions in the client frame (x, y down, z north), converted once.
"""
import os
import struct
from dataclasses import dataclass, field

import numpy as np
from PIL import Image

from tools.gatherers.dat import zone_model_file

from .collision import decrypt as decrypt_zonedef, interior_file_id, key_table1, sections, \
    zonedef_payload

SECTION_TEXTURE = 0x20
SECTION_MESH = 0x2E
TABLE2_SIG = bytes((0xB8, 0xC5, 0xF7, 0x84))
STRIDE_MODERN, STRIDE_PROTO = 0x64, 0x54
SKY_PREFIXES = ('sun', 'moon', 'star', 'clod', 'cld', 'cloud', 'suny', 'sora', 'dust', 'fogd', 'fog', 'haze', 'mist',
                'ykum')
ALT_OFFSETS = (0x4C, 0x5C, 0x50, 0x58)
RANK_SECTION, RANK_TAIL, RANK_NAME = 0, 1, 2


def key_table2(root):
    with open(os.path.join(root, 'FFXiMain.dll'), 'rb') as fh:
        dll = fh.read()
    i = dll.find(TABLE2_SIG, 0x30000)
    if i < 0:
        i = dll.find(TABLE2_SIG)
    if i < 0:
        raise ValueError('second zone key table not found in FFXiMain.dll')
    return dll[i:i + 256]


# ---- meshes (0x2E) ----

def decrypt_mesh(buf, table1, table2):
    """DecryptZoneMesh, in place on a bytearray."""
    if len(buf) < 16:
        return
    meta, = struct.unpack_from('<I', buf, 0)
    n = min((meta & 0xFFFFFF) - 8, len(buf) - 8)
    if n <= 0:
        return
    if (meta >> 24) & 0xFF >= 5:
        # The C# loop adds the counter (1, 2, 3, ...) to the key twice per byte, so before byte i the key is
        # k0 + 2i^2 + i, and the shift uses the key after the first add, k0 + 2i^2 + 3i + 1. 64-bit, as the C# notes.
        i = np.arange(n, dtype=np.int64)
        k = table1[buf[5] ^ 0xF0] + 2 * i * i + i
        kb = k % 256
        mask = (((kb << 8) | kb) >> ((k + 2 * i + 1) % 8)) & 0xFF
        body = np.frombuffer(bytes(buf[8:8 + n]), np.uint8)
        buf[8:8 + n] = (body ^ mask.astype(np.uint8)).tobytes()
    flag, = struct.unpack_from('<H', buf, 6)
    if flag == 0xFFFF:
        key1 = buf[5] ^ 0xF0
        key2 = table2[key1]
        half = (n & ~0x0F) >> 1
        p = 8
        for _ in range(0, half, 8):
            if key2 % 2:
                a, b = bytes(buf[p:p + 8]), bytes(buf[p + half:p + half + 8])
                buf[p:p + 8], buf[p + half:p + half + 8] = b, a
            p += 8
            key1 += 9
            key2 += key1


def _cstr(b):
    return bytes(b).split(b'\0', 1)[0].decode('latin-1').strip()


def looks_like_submesh(d, pos, stride):
    """(verts, indices) when a plausible submesh header starts at pos, else None."""
    end = len(d)
    if pos + 20 > end:
        return None
    name = d[pos:pos + 16]
    printable, blank = 0, True
    for c in name:
        if c in (0, 0x20):
            continue
        blank = False
        if c < 0x20 or c > 0x7E:
            return None
        printable += 1
    if not blank and printable < 2:
        return None
    nv, = struct.unpack_from('<H', d, pos + 16)
    if nv == 0 or nv > 20000:
        return None
    ih = pos + 20 + nv * stride
    if ih + 4 > end:
        return None
    ni, = struct.unpack_from('<H', d, ih)
    if ni == 0 or ni > 60000 or ih + 4 + ni * 2 > end:
        return None
    return nv, ni


@dataclass
class Submesh:
    texture: str
    pos: np.ndarray          # (V, 3) client frame, template space
    color: np.ndarray        # (V, 4) uint8 RGBA
    uv: np.ndarray           # (V, 2)
    tri: np.ndarray          # (T, 3) int
    blend: bool = False


@dataclass
class Mesh:
    name: str
    section: str
    path: str                # direct, alternate, scan, failed, collision-only
    submeshes: list = field(default_factory=list)


def parse_mesh(d, section=''):
    """ParseZoneMesh: a Mesh whose `path` says how its first submesh was found."""
    if len(d) < 0x40:
        return Mesh('', section, 'failed')
    config, = struct.unpack_from('<I', d, 4)
    strip, blendv = bool(config & 1), bool(config & 2)
    stride = 48 if blendv else 36
    name = _cstr(d[0x10:0x20])
    if struct.unpack_from('<I', d, 0x20)[0] == 0:
        return Mesh(name, section, 'collision-only')
    ok = lambda v: 0 < v < len(d) - 0x20
    off = struct.unpack_from('<I', d, 0x20 + 0x1C)[0] if len(d) >= 0x40 else 0
    path = 'direct'
    if not ok(off) or off > 0x200:
        path, off = 'scan', 0
        for at in ALT_OFFSETS:
            if at + 4 <= len(d):
                alt, = struct.unpack_from('<I', d, at)
                if ok(alt) and alt <= 0x200:
                    path, off = 'alternate', alt
                    break
    start = 0x20 + off if ok(off) else 0
    if start == 0:
        for scan in range(0x20, len(d) - 19, 4):
            if looks_like_submesh(d, scan, stride):
                start = scan
                break
    mesh = Mesh(name, section, path)
    if start == 0:
        mesh.path = 'failed'
        return mesh
    p = start
    for _ in range(128):
        hdr = looks_like_submesh(d, p, stride)
        if hdr is None:
            break
        nv, ni = hdr
        tex = _cstr(d[p:p + 16])
        flags, = struct.unpack_from('<H', d, p + 18)
        vs = p + 20
        raw = np.frombuffer(bytes(d[vs:vs + nv * stride]), np.uint8).reshape(nv, stride)
        f = raw.view('<f4')
        pos = f[:, 0:3].astype(np.float64)
        if blendv:
            col, uv = raw[:, 36:40], f[:, 10:12]
        else:
            col, uv = raw[:, 24:28], f[:, 7:9]
        pos = np.where(np.isfinite(pos), pos, 0.0)
        med = np.sort(pos, axis=0)[nv // 2]          # per-axis median: corrupt vertices are clamped to it
        bad = np.abs(pos - med) > 500
        pos[bad] = np.broadcast_to(med, pos.shape)[bad]
        rgba = col[:, [2, 1, 0, 3]].copy()       # BGRA -> RGBA
        ih = vs + nv * stride
        idx = np.frombuffer(bytes(d[ih + 4:ih + 4 + ni * 2]), '<u2').astype(np.int64)
        tri = strip_triangles(idx, nv) if strip or (ni > 3 and ni % 3) else list_triangles(idx, nv)
        if len(tri):
            mesh.submeshes.append(Submesh(tex, pos, rgba, np.where(np.isfinite(uv), uv, 0.0).astype(np.float32),
                                          tri, bool(flags & 0x8000)))
        p = ih + 4 + ni * 2
        p = (p + 3) & ~3
    if not mesh.submeshes:
        mesh.path = 'failed'
    return mesh


def strip_triangles(idx, nv):
    out, parity = [], 0
    for t in range(len(idx) - 2):
        i0, i1, i2 = idx[t], idx[t + 1], idx[t + 2]
        if i0 == i1 or i1 == i2 or i0 == i2 or i0 >= nv or i1 >= nv or i2 >= nv:
            parity = 0
            continue
        out.append((i0, i1, i2) if parity % 2 == 0 else (i1, i0, i2))
        parity += 1
    return np.asarray(out, np.int64).reshape(-1, 3)


def list_triangles(idx, nv):
    t = idx[:len(idx) // 3 * 3].reshape(-1, 3)
    return t[(t < nv).all(axis=1)]


# ---- textures (0x20) ----

def decode_texture(d):
    """(name, RGBA uint8 array) or (name, None) when the format is not read."""
    if len(d) < 0x20:
        return '', None
    typ, name = d[0], _cstr(d[1:17])
    try:
        if typ == 0xA1:
            return name, _dxt(d)
        if typ in (0x01, 0x05, 0x81, 0x91, 0xB1):
            return name, _paletted(d, typ)
    except (ValueError, struct.error):
        pass
    return name, None


def _dxt(d):
    w, h = struct.unpack_from('<ii', d, 0x15)
    if not (0 < w <= 4096 and 0 < h <= 4096):
        return None
    for at in (0x39, 0x3D):
        cc = bytes(d[at:at + 4])[::-1].decode('latin-1') if at + 4 <= len(d) else ''
        if cc in ('DXT1', 'DXT3', 'DXT5'):
            n = {'DXT1': 1, 'DXT3': 2, 'DXT5': 3}[cc]
            block = 8 if n == 1 else 16
            data = bytes(d[at + 12:])
            need = ((w + 3) // 4) * ((h + 3) // 4) * block
            if len(data) < need:
                data = data + bytes(need - len(data))
            return np.asarray(Image.frombytes('RGBA', (w, h), data[:need], 'bcn', n))
    return None


def _paletted(d, typ):
    w, h = struct.unpack_from('<ii', d, 21)
    bits, = struct.unpack_from('<H', d, 31)
    pal_bits, = struct.unpack_from('<I', d, 53)
    p = 57 + (4 if typ == 0xB1 else 0)
    if not (0 < w <= 4096 and 0 < h <= 4096):
        return None
    if bits == 32:
        px = np.frombuffer(bytes(d[p:p + w * h * 4]).ljust(w * h * 4, b'\0'), '<u4').reshape(h, w)
        rgba = np.stack([(px >> 16) & 255, (px >> 8) & 255, px & 255, px >> 24], -1).astype(np.uint8)
        return rgba[::-1].copy()
    if pal_bits == 0x10:
        v = np.frombuffer(bytes(d[p:p + 512]).ljust(512, b'\0'), '<u2').astype(np.uint32)
        p += 512
        pal = np.stack([((v >> 10) & 31) * 255 // 31, ((v >> 5) & 31) * 255 // 31, (v & 31) * 255 // 31,
                        np.where(v & 0x8000, 0x80, 0)], -1)
    else:
        c = np.frombuffer(bytes(d[p:p + 1024]).ljust(1024, b'\0'), '<u4')
        p += 1024
        pal = np.stack([(c >> 16) & 255, (c >> 8) & 255, c & 255, c >> 24], -1)
    pal = pal.astype(np.uint32)
    pal[:, 3] = np.minimum(255, pal[:, 3] * 2)          # alpha doubled, as the client
    idx = np.frombuffer(bytes(d[p:p + w * h]).ljust(w * h, b'\0'), np.uint8).reshape(h, w)
    return pal[idx].astype(np.uint8)[::-1].copy()


# ---- placements (0x1C object list) ----

@dataclass
class Placement:
    mesh: str
    pos: tuple
    rot: tuple
    scale: tuple
    room: int = 0            # its entry in the zone's table of rooms, which the collision objects point into too; 0: none


def _printable(d, off, mask):
    if off + 16 > len(d):
        return False
    n = 0
    for c in d[off:off + 16]:
        c ^= mask
        if c == 0:
            break
        if c < 0x20 or c > 0x7E:
            return False
        n += 1
    return n >= 2


def object_stride(d, count, mask=0):
    if count < 2:
        return STRIDE_MODERN
    lim = min(count, 32)
    s54 = sum(_printable(d, 0x20 + i * STRIDE_PROTO, mask) for i in range(lim))
    s64 = sum(_printable(d, 0x20 + i * STRIDE_MODERN, mask) for i in range(lim))
    if s54 > s64 + 2:
        return STRIDE_PROTO
    return STRIDE_MODERN


def parse_placements(d, count):
    """ParseZonePlacements on a decrypted, name-unmasked ZoneDef payload."""
    out = []
    stride = object_stride(d, count)
    for i in range(count):
        b = 0x20 + i * stride
        if b + 0x34 > len(d):
            break
        name = _cstr(d[b:b + 16])
        if not name:
            continue
        px, py, pz, rx, ry, rz, sx, sy, sz = struct.unpack_from('<9f', d, b + 0x10)
        if py <= -90000 or not all(np.isfinite((px, py, pz))):
            continue
        dist = struct.unpack_from('<f', d, b + 0x40)[0] if stride >= STRIDE_MODERN and b + 0x44 <= len(d) else 0.0
        if abs(dist - 1.0) < 0.001:
            continue                      # collision-only proxy, never drawn
        room = struct.unpack_from('<I', d, b + 0x48)[0] if stride >= 0x4C and b + 0x4C <= len(d) else 0
        out.append(Placement(name, (px, py, pz), (rx, ry, rz), (sx, sy, sz), room))
    return out


def unmask_names(d, count):
    """The name unmasking of DecryptZoneObjects (after collision.decrypt's XOR pass), for modes above 0x1A."""
    meta0, = struct.unpack_from('<I', d, 0)
    if (meta0 >> 24) & 0xFF <= 0x1A:
        return
    stride = object_stride(d, count, mask=0x55)
    for i in range(count):
        b = 0x20 + i * stride
        if b + 16 > len(d):
            break
        for j in range(16):
            d[b + j] ^= 0x55


def trs(pos, rot, scale):
    """CreateTrsMatrix in row-vector form: world = p @ M[:3, :3] + M[3, :3]."""
    rx, ry, rz = rot
    sx, sy, sz = scale
    sxn, syn, szn = np.sin(rx), np.sin(ry), np.sin(rz)
    cx, cy, cz = np.cos(rx), np.cos(ry), np.cos(rz)
    return np.array([
        [cy * cz * sx, cy * szn * sx, -syn * sx, 0],
        [(sxn * syn * cz - cx * szn) * sy, (sxn * syn * szn + cx * cz) * sy, sxn * cy * sy, 0],
        [(cx * syn * cz + sxn * szn) * sz, (cx * syn * szn - sxn * cz) * sz, cx * cy * sz, 0],
        [pos[0], pos[1], pos[2], 1]], np.float64)


def is_sky(name):
    n = name.lower()
    return not n.startswith('suna') and n.startswith(SKY_PREFIXES)


# ---- templates ----

class Templates:
    def __init__(self):
        self.by_name, self.rank, self.real = {}, {}, set()

    def register(self, name, mesh, rank):
        key = name.strip().lower()
        if not key:
            return
        if rank > RANK_SECTION:
            self.real.add(key)
        if key in self.by_name:
            if rank < self.rank[key]:
                return
            if rank == self.rank[key] and verts(mesh) <= verts(self.by_name[key]):
                return
        self.by_name[key], self.rank[key] = mesh, rank

    def add(self, mesh):
        if not mesh.submeshes:
            return
        self.register(mesh.name, mesh, RANK_NAME)
        if ' ' in mesh.name.strip():
            self.register(mesh.name.strip().rsplit(' ', 1)[1], mesh, RANK_TAIL)
        if mesh.section and mesh.section.lower() != mesh.name.lower():
            self.register(mesh.section, mesh, RANK_SECTION)

    def resolve(self, mesh_id):
        """The high-detail variant of ResolveLodTemplates, falling back to ResolveTemplate."""
        t = self.by_name
        m = mesh_id.lower()
        if len(m) >= 2 and m[-2] == '_' and m[-1] in 'hml':
            base = m[:-2]
            for suf in ('_h', '_m', '_l'):
                if base + suf in t:
                    return t[base + suf]
        if m in t:
            return t[m]
        for suf in ('_h', '_m', '_l'):
            if m + suf in t:
                return t[m + suf]
        norm = lambda s: s.replace(' ', '').replace('_', '').lower()
        want = norm(m)
        if len(want) < 2:
            return None
        for k, v in t.items():
            if norm(k) == want:
                return v
        if len(want) >= 4:
            for k, v in t.items():
                if k not in self.real:
                    continue
                nk = norm(k)
                if len(nk) < 4:
                    continue
                if nk.endswith(want):
                    return v
                if want.endswith(nk) and m.endswith(k.lstrip('_ ')):
                    return v
        return None


def verts(mesh):
    return sum(len(s.pos) for s in mesh.submeshes)


# ---- a DAT ----

@dataclass
class DatModel:
    meshes: list
    textures: dict           # name -> RGBA array or None
    placements: list


def load_dat(path, table1, table2):
    with open(path, 'rb') as fh:
        dat = fh.read()
    meshes, textures = [], {}
    for typ, name, off, size in sections(dat):
        if typ == SECTION_MESH:
            buf = bytearray(dat[off:off + size])
            decrypt_mesh(buf, table1, table2)
            meshes.append(parse_mesh(buf, name))
        elif typ == SECTION_TEXTURE:
            tname, img = decode_texture(dat[off:off + size])
            textures[tname] = img
    try:
        zd = zonedef_payload(dat)
    except ValueError:
        return DatModel(meshes, textures, [])
    count = struct.unpack_from('<I', zd, 4)[0] & 0xFFFFFF
    decrypt_zonedef(zd, table1)
    unmask_names(zd, count)
    return DatModel(meshes, textures, parse_placements(zd, count))


def texture_lookup(textures):
    """Name -> image, by full name, trimmed name, and the name past its 8-character prefix (ParseZoneContainer)."""
    out = {}
    for name, img in textures.items():
        if img is None:
            continue
        out.setdefault(name, img)
        out.setdefault(name.strip(), img)
        if len(name) > 8 and name[8:].strip():
            out.setdefault(name[8:].strip(), img)
    return out


def find_texture(lookup, name):
    for k in (name, name.strip(), name[8:].strip() if len(name) > 8 else None):
        if k and k in lookup:
            return lookup[k]
    return None


@dataclass
class Placed:
    """Placed triangles, one record per submesh instance, in our axes (x east, n north, h up)."""
    xnh: np.ndarray          # (V, 3)
    color: np.ndarray        # (V, 4) uint8
    uv: np.ndarray           # (V, 2)
    tri: np.ndarray          # (T, 3)
    texture: str
    blend: bool
    mesh: str
    source: int
    alpha_test: bool = False
    placement: int = -1      # index in the DAT's placement list: with `source`, the instance's id (extract.py)


def alpha_tested(template_name, placement_name):
    """A leading '_' in the mesh or placement name marks alpha-tested foliage (InstantiateSubmesh IsFoliage). The client
    picks a zone submesh's render state from its flag word and this name byte only: 0x8000 blended, '_' alpha-tested,
    otherwise opaque, whatever the texture's alpha holds."""
    return template_name.startswith('_') or placement_name.startswith('_')


def place(model, templates, source=0):
    """Every placement of the model instantiated with its high-detail template; (placed, unresolved names)."""
    out, missing = [], []
    for k, pl in enumerate(model.placements):
        if is_sky(pl.mesh):
            continue
        mesh = templates.resolve(pl.mesh)
        if mesh is None:
            missing.append(pl.mesh)
            continue
        m = trs(pl.pos, pl.rot, pl.scale)
        mirrored = np.linalg.det(m[:3, :3]) < 0
        for s in mesh.submeshes:
            w = s.pos @ m[:3, :3] + m[3, :3]
            xnh = np.stack([w[:, 0], w[:, 2], -w[:, 1]], axis=1)
            tri = s.tri[:, [0, 2, 1]] if mirrored else s.tri
            out.append(Placed(xnh, s.color, s.uv, tri, s.texture, s.blend, mesh.name, source,
                              alpha_tested(mesh.name, pl.mesh), k))
    return out, missing


def load_zone(client, zone, sub_areas=()):
    """{'zone': DatModel, sa: DatModel, ...} plus the shared key tables."""
    t1, t2 = key_table1(client.root), key_table2(client.root)
    models = {0: load_dat(client.path(zone_model_file(zone)), t1, t2)}
    for sa in sorted(set(sub_areas)):
        p = client.path(interior_file_id(sa))
        if p:
            try:
                models[sa] = load_dat(p, t1, t2)
            except (ValueError, struct.error):
                continue
    return models

