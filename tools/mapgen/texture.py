"""The texture map's renderer and its probe (SPEC.md section 7). Our own code; the decoders are in mmb.py.

`render` draws placed meshes straight down with moderngl on a headless EGL context: colour is vertex colour x 2 x
texture (vertex colour 0x80 is 1.0). Render state follows the client (mmb.alpha_tested): opaque submeshes ignore alpha;
alpha-tested ones ('_' names, foliage) drop fragments where 4 x vertex alpha x texture alpha is under 0.375, the test of
GordianXI's terrain shader (both alphas are half-scale as authored); blended ones (flag 0x8000: decals, water) are drawn
after them over the colour only. The higher surface wins, and a cut raster drops everything above it. Besides the colour it returns the visual mesh's height and a
`textured` mask (fragments whose texture decoded).

`probe` (build step 2) decodes 245's zone and sub-area DATs, counts the decode paths, renders level 0 at the height grid
and measures how much of the level-0 walkable area is covered by textured fragments. The gate: at least 95% of meshes
by the direct or alternate path, and at least 98% of level-0 walkable pixels textured. The renders are Square Enix
data and stay in the work root (Q1).
"""
import collections
import glob
import hashlib
import json
import os
import sys
import time

import numpy as np
from PIL import Image

from . import imgio, mmb, zonecut
from .bundle import union
from .frame import grids

GATE_MESHES, GATE_COVER = 0.95, 0.98
COLOUR_SCALE = 2.0                       # vertex colour 0x80 is 1.0
BACKGROUND = (250, 248, 240)

VERT = '''
#version 330
uniform vec4 frame;      // s, off_x, off_y, unused
uniform vec4 view;       // u0, v0, size (map units), unused
uniform vec2 hrange;
in vec3 xnh;
in vec4 colour;
in vec2 uv;
in vec2 meta;            // instance id + 1, 1 if exempt from the cut
out vec4 v_colour;
out vec2 v_uv;
out float v_h;
out vec2 v_map;
flat out vec2 v_meta;
void main() {
    v_meta = meta;
    float u = frame.x * xnh.x - frame.y;
    float v = -frame.x * xnh.y - frame.z;
    v_map = vec2(u, v);
    v_colour = colour;
    v_uv = uv;
    v_h = xnh.z;
    float z = 1.0 - 2.0 * clamp((xnh.z - hrange.x) / (hrange.y - hrange.x), 0.0, 1.0);
    gl_Position = vec4((u - view.x) / view.z * 2.0 - 1.0, 1.0 - (v - view.y) / view.z * 2.0, z, 1.0);
}
'''

FRAG = '''
#version 330
#define ALPHA_CUT 0.375
uniform sampler2D tex;
uniform sampler2D cut;
uniform int has_tex;
uniform int has_cut;
uniform int mode;        // 0 opaque, 1 alpha-tested, 2 blended
uniform float scale;
uniform vec4 view;
in vec4 v_colour;
in vec2 v_uv;
in float v_h;
in vec2 v_map;
flat in vec2 v_meta;
layout(location = 0) out vec4 out_colour;
layout(location = 1) out vec4 out_data;
void main() {
    if (has_cut == 1 && v_meta.y < 0.5) {
        vec2 c = (v_map - view.xy) / view.z;
        if (v_h > texture(cut, vec2(c.x, c.y)).r) discard;
    }
    vec4 t = has_tex == 1 ? texture(tex, v_uv) : vec4(1.0);
    // Alpha as GordianXI's terrain shader (after the client): 4 x vertex alpha x texture alpha, both half-scale.
    float a = clamp(4.0 * v_colour.a * t.a, 0.0, 1.0);
    if (mode == 1 && a < ALPHA_CUT) discard;
    if (mode == 2 && a < 0.02) discard;
    vec3 rgb = clamp(v_colour.rgb * scale * t.rgb, 0.0, 1.0);
    out_colour = vec4(rgb, mode == 2 ? a : 1.0);
    // A blended surface tints the colour only: alpha 0 leaves height and mask as the opaque pass wrote them.
    // z: covered, holding the instance id + 1 when ids are given (at least 1 either way)
    out_data = vec4(v_h, float(has_tex), max(v_meta.x, 1.0), mode == 2 ? 0.0 : 1.0);
}
'''


def context():
    """A headless OpenGL context: EGL on Linux, the platform's own (WGL, CGL) on Windows and macOS."""
    import moderngl
    kw = {'backend': 'egl'} if sys.platform.startswith('linux') else {}
    try:
        return moderngl.create_standalone_context(**kw)
    except Exception as e:                                   # noqa: BLE001 - any context failure means the same thing
        raise RuntimeError(f'texture: no headless OpenGL context ({e}); see SPEC.md Q8') from e


class Drawing:
    """Placed submeshes on the GPU, ready to be drawn over any window of the map: the vertex buffers and textures go
    there once, however many windows (the tiles of a large map) are drawn from them. `meta`: as for `render`."""

    def __init__(self, placed, textures, frame, ctx, scale=COLOUR_SCALE, meta=None):
        self.ctx, self.meta, self.frame, self.placed = ctx, meta is not None, frame, placed
        self.prog = prog = ctx.program(vertex_shader=VERT, fragment_shader=FRAG)
        s, r = frame['s'], frame['record']
        prog['frame'].value = (s, r['off_x'], r['off_y'], 0.0)
        hs = np.concatenate([p.xnh[:, 2] for p in placed]) if placed else np.zeros(1)
        prog['hrange'].value = (float(hs.min()) - 1, float(hs.max()) + 1)
        prog['scale'].value = scale
        prog['tex'].value = 0
        self.target, self.gl_tex, self.parts, self._boxes = None, {}, [], None      # parts: (mode, texture, vao, vbo)
        groups = collections.defaultdict(list)
        for k, p in enumerate(placed):
            groups[(2 if p.blend else int(p.alpha_test), p.texture)].append(k)
        for (mode, name), ks in sorted(groups.items()):
            img = mmb.find_texture(textures, name)
            if img is not None and id(img) not in self.gl_tex:
                t = ctx.texture(img.shape[1::-1], 4, np.ascontiguousarray(img).tobytes())
                t.build_mipmaps()
                t.repeat_x = t.repeat_y = True
                self.gl_tex[id(img)] = t
            verts = np.concatenate([np.concatenate([
                placed[k].xnh[placed[k].tri.ravel()].astype(np.float32),
                placed[k].color[placed[k].tri.ravel()].astype(np.float32) / 255,
                placed[k].uv[placed[k].tri.ravel()].astype(np.float32),
                (np.repeat(np.asarray(meta[k], np.float32) + np.float32([1, 0]), 3, axis=0) if meta is not None
                 else np.zeros((placed[k].tri.size, 2), np.float32))], axis=1, dtype=np.float32) for k in ks])
            if not len(verts):
                continue
            vbo = ctx.buffer(verts.tobytes())
            vao = ctx.vertex_array(prog, [(vbo, '3f 4f 2f 2f', 'xnh', 'colour', 'uv', 'meta')])
            self.parts.append((mode, None if img is None else self.gl_tex[id(img)], vao, vbo))

    def empty(self, view, size):
        """Whether no triangle reaches the window `view` drawn at `size` px, so that there is nothing to draw. One the
        cut takes away still counts: False says nothing."""
        if self._boxes is None:
            s, r = self.frame['s'], self.frame['record']
            lo, hi = [], []
            for p in self.placed:
                if len(p.tri):
                    c = p.xnh[p.tri]
                    uv = np.stack([s * c[..., 0] - r['off_x'], -s * c[..., 1] - r['off_y']], axis=-1)
                    lo.append(uv.min(1))
                    hi.append(uv.max(1))
            self._boxes = (np.concatenate(lo), np.concatenate(hi)) if lo else (np.zeros((0, 2)), np.zeros((0, 2)))
        lo, hi = self._boxes
        pad = 2 * view[2] / size                      # two pixels: what rounding on the GPU could reach
        return not ((hi[:, 0] >= view[0] - pad) & (lo[:, 0] <= view[0] + view[2] + pad)
                    & (hi[:, 1] >= view[1] - pad) & (lo[:, 1] <= view[1] + view[2] + pad)).any()

    def _draw(self, size, view, cut, data=True):
        """Draw a window; `data` False leaves out the float attachment (heights, mask, ids), which `picture` does not
        read: 16 of the 24 bytes a pixel takes on the GPU (1 GB of an 8192 px target)."""
        ctx, prog = self.ctx, self.prog
        if self.target is None or self.target[0].size != (size, size) or (self.target[1] is not None) != data:
            self._drop_target()
            colour = ctx.texture((size, size), 4)
            extra = ctx.texture((size, size), 4, dtype='f4') if data else None
            depth = ctx.depth_texture((size, size))
            self.target = colour, extra, depth, ctx.framebuffer([colour] + ([extra] if data else []), depth)
        colour, data, _, fbo = self.target
        prog['view'].value = (view[0], view[1], view[2], 0.0)
        fbo.use()
        ctx.disable(ctx.BLEND)
        ctx.depth_mask = True
        fbo.clear(0.0, 0.0, 0.0, 0.0, depth=1.0)       # clears both attachments: the background is painted after
        ctx.enable(ctx.DEPTH_TEST)
        ctx.disable(ctx.CULL_FACE)
        ct = None
        if cut is not None:
            ct = ctx.texture(cut.shape[::-1], 1, np.ascontiguousarray(cut, np.float32).tobytes(), dtype='f4')
            ct.filter = (ctx.LINEAR, ctx.LINEAR)
            ct.use(1)
            prog['cut'].value = 1
        prog['has_cut'].value = int(cut is not None)
        for mode, tex, vao, _ in self.parts:
            prog['mode'].value = mode
            if mode == 2:
                ctx.enable(ctx.BLEND)              # the colour's alpha stays the opaque pass's: 1 where it drew
                ctx.blend_func = ctx.SRC_ALPHA, ctx.ONE_MINUS_SRC_ALPHA, ctx.ZERO, ctx.ONE
                ctx.depth_mask = False
            else:
                ctx.disable(ctx.BLEND)
                ctx.depth_mask = True
            if tex is not None:
                tex.use(0)
            prog['has_tex'].value = int(tex is not None)
            vao.render()
        ctx.disable(ctx.BLEND)
        ctx.depth_mask = True
        if ct is not None:
            ct.release()
        return colour, data

    def picture(self, size, view=(0.0, 0.0, 512.0), cut=None):
        """(rgb, where an opaque surface is drawn) of a window: `window` without the heights, a fifth of the bytes to
        fetch from the GPU."""
        colour, _ = self._draw(size, view, cut, data=False)
        px = np.frombuffer(colour.read(), np.uint8).reshape(size, size, 4)[::-1]
        covered = px[..., 3] > 0
        rgb = px[..., :3].copy()
        rgb[~covered] = BACKGROUND
        return rgb, covered

    def heights(self, size, view=(0.0, 0.0, 512.0), cut=None):
        """The heights of `window` alone (float32, NaN where nothing is drawn): no colour, mask or ids fetched and
        kept beside them, 1.3 GB of memory at 8192 px instead of 2.5."""
        _, data = self._draw(size, view, cut)
        d = np.frombuffer(data.read(), np.float32).reshape(size, size, 4)[::-1]
        return np.where(d[..., 2] > 0.5, d[..., 0], np.float32(np.nan))

    def window(self, size, view=(0.0, 0.0, 512.0), cut=None):
        """What `render` returns, of a window."""
        colour, data = self._draw(size, view, cut)
        rgb = np.frombuffer(colour.read(), np.uint8).reshape(size, size, 4)[::-1, :, :3].copy()
        d = np.frombuffer(data.read(), np.float32).reshape(size, size, 4)[::-1]
        covered = d[..., 2] > 0.5
        rgb[~covered] = BACKGROUND
        height = np.where(covered, d[..., 0], np.nan).astype(np.float32)
        textured = covered & (d[..., 1] > 0.5)
        if not self.meta:
            return rgb, height, textured
        return rgb, height, textured, np.where(covered, np.rint(d[..., 2]).astype(np.int32) - 1, -1)

    def _drop_target(self):
        for t in self.target or ():
            if t is not None:
                t.release()                       # a tile's buffers are 0.5 GB at 8192 px, 1.6 GB with the data
        self.target = None

    def release(self):
        self._drop_target()
        for _, _, vao, vbo in self.parts:
            vao.release()
            vbo.release()
        for t in list(self.gl_tex.values()) + [self.prog]:
            t.release()
        self.parts, self.gl_tex = [], {}


def render(placed, textures, frame, size, view=(0.0, 0.0, 512.0), cut=None, ctx=None, scale=COLOUR_SCALE, meta=None):
    """(rgb uint8 (size, size, 3), height float32 with NaN, textured bool) of the placed submeshes over the map
    window view = (u0, v0, side in map units). `cut` is a float32 raster over the same window (any size).
    `meta`, a list parallel to `placed` of (T, 2) float arrays per triangle (instance id, 1 if the cut spares it),
    adds a fourth result: the id of the top opaque surface per pixel, int32, -1 where nothing was drawn. For several
    windows of the same submeshes, a Drawing."""
    own = ctx is None
    ctx = ctx or context()
    drawing = Drawing(placed, textures, frame, ctx, scale, meta)
    try:
        return drawing.window(size, view, cut)
    finally:
        drawing.release()
        if own:
            ctx.release()


def gather(models):
    """Placed submeshes of every DAT (zone and sub-areas), each with its own templates; plus probe counts."""
    placed, counts, lookup = [], {}, {}
    for source, m in models.items():
        tm = mmb.Templates()
        for mesh in m.meshes:
            tm.add(mesh)
        pl, missing = mmb.place(m, tm, source)
        placed += pl
        lookup.update({k: v for k, v in mmb.texture_lookup(m.textures).items() if k not in lookup})
        counts[source] = {'meshes': dict(collections.Counter(x.path for x in m.meshes)),
                          'textures': len(m.textures), 'textures_decoded': sum(v is not None for v in m.textures.values()),
                          'placements': len(m.placements), 'unresolved': dict(collections.Counter(missing))}
    return placed, lookup, counts


def texture_sections(client, zone):
    """(sections, decoded) of the zone DAT's 0x20 textures, names repeated or not."""
    from tools.gatherers.dat import zone_model_file
    from .collision import sections
    with open(client.path(zone_model_file(zone)), 'rb') as fh:
        dat = fh.read()
    imgs = [mmb.decode_texture(dat[o:o + s])[1] for t, _, o, s in sections(dat) if t == mmb.SECTION_TEXTURE]
    return len(imgs), sum(i is not None for i in imgs)


def probe(bundle, client):
    from .check import fill_mask
    t0 = time.time()
    frame = bundle.frame()
    subs = [int(k) for k in frame['client'].get('sub_area_dats', {})]
    models = mmb.load_zone(client, frame['zone'], subs)
    placed, lookup, counts = gather(models)
    if not (frame.get('cut') or {'whole': True})['whole']:
        placed, lookup = zonecut.scene(bundle, client)
    g = grids(frame['s'])['height']
    cut = np.load(bundle.path('render', 'cut_L0.npy'))
    t1 = time.time()
    rgb, height, textured = render(placed, lookup, frame, g, cut=cut)
    rgb_full, _, _ = render(placed, lookup, frame, g)
    t_render = time.time() - t1
    walk = union([f for f in bundle.read_features('geometry', 'walkable.geojson') if f['properties']['level'] == 0],
                 {'walkable'})
    floor = fill_mask(walk, g)
    covered = ~np.isnan(height)
    tot = {'meshes': collections.Counter(), 'unresolved': 0, 'placements': 0}
    for c in counts.values():
        tot['meshes'].update(c['meshes'])
        tot['unresolved'] += sum(c['unresolved'].values())
        tot['placements'] += c['placements']
    drawable = sum(v for k, v in tot['meshes'].items() if k != 'collision-only')
    good = tot['meshes'].get('direct', 0) + tot['meshes'].get('alternate', 0)
    zone_tex = texture_sections(client, frame['zone'])
    result = {
        'meshes': dict(tot['meshes']), 'mesh_share_direct_or_alternate': round(good / max(drawable, 1), 4),
        'zone_meshes': counts[0]['meshes'],
        'zone_texture_sections': {'sections': zone_tex[0], 'decoded': zone_tex[1]},
        'sub_area_textures': {'unique_names': sum(c['textures'] for k, c in counts.items() if k),
                              'decoded': sum(c['textures_decoded'] for k, c in counts.items() if k)},
        'placements': tot['placements'], 'placements_unresolved': tot['unresolved'],
        'unresolved_names': {str(k): c['unresolved'] for k, c in counts.items() if c['unresolved']},
        'submesh_instances': len(placed),
        'untextured_instances': sum(mmb.find_texture(lookup, p.texture) is None for p in placed),
        'grid': g, 'render_s': round(t_render, 1),
        'l0_walkable_px': int(floor.sum()),
        'l0_walkable_covered': round(float((covered & floor).sum() / max(floor.sum(), 1)), 4),
        'l0_walkable_textured': round(float((textured & floor).sum() / max(floor.sum(), 1)), 4),
        'vertex_colour_rgb_median': float(np.median(np.concatenate([p.color[:, :3] for p in placed]))),
    }
    ok_m = result['mesh_share_direct_or_alternate'] >= GATE_MESHES
    ok_c = result['l0_walkable_textured'] >= GATE_COVER
    result['verdict'] = 'go' if ok_m and ok_c else ('partial' if ok_m or ok_c else 'fallback')
    Image.fromarray(rgb).save(bundle.path('texture', 'probe_L0.png'))
    Image.fromarray(rgb_full).save(bundle.path('texture', 'probe_full.png'))
    gaps = np.zeros(rgb.shape[:2] + (4,), np.uint8)
    gaps[floor & ~textured] = (220, 30, 30, 255)
    gaps[floor & textured] = (40, 160, 60, 90)
    over = Image.fromarray(rgb).convert('RGBA')
    over.alpha_composite(Image.fromarray(gaps))
    over.save(bundle.path('texture', 'probe_coverage.png'))
    with open(bundle.path('texture', 'probe.json'), 'w', encoding='utf-8') as fh:
        json.dump(result, fh, indent=2, sort_keys=True)
    bundle.log('texprobe', t0, verdict=result['verdict'], meshes=result['mesh_share_direct_or_alternate'],
               textured=result['l0_walkable_textured'])
    return result


def tile_cut(cut, g, x, y, w, h):
    """The part of a cut raster (any grid) under the window (x, y, w, h) of a g-px image."""
    k = cut.shape[0] / g
    return cut[int(y * k):int(np.ceil((y + h) * k)), int(x * k):int(np.ceil((x + w) * k))]


def _sha(path):
    with open(path, 'rb') as fh:
        return hashlib.file_digest(fh, 'sha256').hexdigest()


def made_from(bundle, client, levels):
    """What the texture maps are made from, by content: the DATs, the cuts, the floor, the frame's numbers, the code."""
    from PIL import __version__ as pillow
    frame = bundle.frame()
    ids = [mmb.zone_model_file(frame['zone'])] + [mmb.interior_file_id(int(k)) for k in
                                                  sorted(frame['client'].get('sub_area_dats', {}), key=int)]
    dats = [p for p in map(client.path, ids) if p]
    cuts = [bundle.path('render', f'cut_L{lev}.npy') for lev in levels]
    from . import bundle as B, check, collision, frame as F
    code = [__file__, mmb.__file__, imgio.__file__, B.__file__, check.__file__, collision.__file__, F.__file__]
    return {'frame': [frame['s'], frame['record'], frame['params']['cut_above'], frame['tiers']], 'pillow': pillow,
            'cut': (frame.get('cut') or {}).get('input'),
            'levels': levels, 'files': [_sha(p) for p in dats + cuts + [bundle.path('geometry', 'walkable.geojson')] + code]}


def _standing(bundle):
    """{file: sha} of the texture maps and their sidecars in the cache folder."""
    return {os.path.basename(p): _sha(p) for p in
            sorted(glob.glob(os.path.join(glob.escape(bundle.cache), 'texturemap.*')))}


def build(bundle, client):
    """The `texture` stage (SPEC.md 7): texturemap.L<k> for each level with floor (cut as the R0 level render),
    texturemap.full without a cut, on the texture grid G_t, drawn one imgio part at a time (at most 8192 px a side).
    The log records, per level, the share of its walkable floor the visual mesh covers. The maps are Square Enix
    data: they go to the map's cache folder, never zones/ (Q1). When nothing they are made from changed since the last
    time and they are all there as it left them (made/texture.json), they stand."""
    from . import made as MADE
    from .check import fill_mask
    from .heights import floor_levels
    t0 = time.time()
    frame = bundle.frame()
    g = grids(frame['s'])['texture']
    ppy = frame['s'] * g / 512
    levels = [lev for lev in floor_levels(bundle) if bundle.exists('render', f'cut_L{lev}.npy')]
    of, record = made_from(bundle, client, levels), MADE.path(bundle, 'texture')
    try:
        with open(record, encoding='utf-8') as fh:
            was = json.load(fh)
    except (OSError, ValueError):
        was = {}
    if was.get('of') == of and was.get('made') == _standing(bundle):
        bundle.log('texture', t0, unchanged=True)
        return was['out']
    MADE.forget(bundle, 'texture')
    placed, lookup = zonecut.scene(bundle, client)
    walk = bundle.read_features('geometry', 'walkable.geojson')
    ctx = context()
    out = {'grid': g, 'instances': len(placed)}
    t_render = 0.0
    drawing = None
    try:
        drawing = Drawing(placed, lookup, frame, ctx)            # the same meshes for every level: only the cut differs
        with imgio.Encoders() as encoders:                       # one level's maps encode while the next is drawn
            finish = []
            for lev in levels + [None]:
                name = 'texturemap.full' if lev is None else f'texturemap.L{lev}'
                cut = None if lev is None else np.load(bundle.path('render', f'cut_L{lev}.npy'))
                fg = None if cut is None else cut.shape[0]
                drawn = None if cut is None else np.zeros((fg, fg), bool)     # drawn at all, on the cut's grid

                def part(x, y, w, h, cut=cut, drawn=drawn):
                    nonlocal t_render
                    t1 = time.time()
                    view = (512 * x / g, 512 * y / g, 512 * w / g)
                    if drawing.empty(view, w):
                        return None
                    rgb, covered = drawing.picture(w, view, None if cut is None else tile_cut(cut, g, x, y, w, h))
                    t_render += time.time() - t1
                    if drawn is not None:
                        step = g // fg
                        oy, ox = -y % step, -x % step
                        seen = covered[oy::step, ox::step]
                        r0, c0 = (y + oy) // step, (x + ox) // step
                        drawn[r0:r0 + seen.shape[0], c0:c0 + seen.shape[1]] = seen
                    return rgb if covered.any() else None

                finish.append(imgio.start_parts(bundle.cache, name, (g, g), 3, part, {
                    'frame': 'frame.json', 'grid': g, 'px_per_yalm': round(ppy, 4), 'level': lev,
                    'cut': None if lev is None else {'above': frame['params']['cut_above'], 'smooth_yalm': 2.0},
                    'source': {'tiers': frame['tiers'], 'tool': 'tools/mapgen texture'}},
                    encoders, BACKGROUND, imgio.TEXTURE, imgio.SMALL))
                if drawn is None:
                    continue
                floor = fill_mask(union([f for f in walk if f['properties']['level'] == lev], {'walkable'}), fg)
                out[f'L{lev}_walkable_drawn'] = round(float((drawn & floor).sum() / max(floor.sum(), 1)), 4)
            for f in finish:
                f()
    finally:
        if drawing is not None:
            drawing.release()
        ctx.release()
    keep = {f'texturemap.L{lev}' for lev in levels} | {'texturemap.full'}
    for p in glob.glob(os.path.join(glob.escape(bundle.cache), 'texturemap.*.json')):
        if os.path.basename(p)[:-5] not in keep:
            imgio.remove_image(bundle.cache, os.path.basename(p)[:-5])
    out['levels'] = ','.join(f'L{lev}' for lev in levels)
    out['render_s'] = round(t_render, 1)
    os.makedirs(os.path.dirname(record), exist_ok=True)
    imgio.atomic_write(record, imgio.json_text({'of': of, 'made': _standing(bundle), 'out': out}))
    bundle.log('texture', t0, **out)
    return out
