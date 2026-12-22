"""`view`: a perspective picture of the zone's textured geometry from a place on a map.

    python -m tools.mapgen view <zone> <map> --at (X,Y | H-8 | H-8/b3) --yaw DEG --pitch DEG [--fov DEG] [--size WxH]
                                [--level Ln | --height YALMS] [--out PATH]

It draws the FULL scene: every placed submesh of the map (--of zone: of all the zone's maps), roofs and overhangs included (the
untrimmed scene of extract.py, `scene.pkl` in the map's cache folder, decoded once and reused; sky meshes are left
out as everywhere in the pipeline). Render state is texture.py's: vertex colour x 2 x texture, opaque, alpha-tested
('_' names) and blended (flag 0x8000) submeshes, the blended ones drawn last over the colour only, here with a
perspective camera and the depth test, and no cut.

Conventions:
- X, Y are pixels of the map's 2048 x 2048 drawing (map units x 4), x right, y down, as in drawing.svg; the map's
  frame (zones/<zone>/<id>/frame.json) turns them into world x (east) and n (north). --at also takes a map cell
  (H-8) or sub-cell (H-8/b3, columns a-d west to east, rows 1-4 north to south): the camera stands at its centre.
- yaw is the horizontal angle in degrees: 0 looks at the top of the map (north on the drawing), 90 right (east),
  180 down, 270 left; clockwise positive.
- pitch is the vertical angle in degrees: 0 level, negative looks down (-90 straight down, the map's top at the
  picture's top), positive up.
- fov is the horizontal field of view in degrees (default 90); the vertical one follows from the picture's shape.
- The camera stands EYE (1.5) yalms over the lowest walkable floor at the pixel (the floor levels of the `heights`
  stage), or over level k's floor with --level Lk; --height sets the camera's own height (yalm, world up) outright
  and is needed where no walkable floor lies under the pixel.

The picture goes to <work root>/runs/<zone>/<id>/views/, or, run through a sandbox's `mg` (REMAPSTER_SANDBOX set),
to the sandbox's views/ (or --out, which must lie outside the repository, and in a sandbox in its views/ or scratch/),
with a JSON sidecar holding the camera. Renders are Square Enix data: they never go into git or onto GitHub.
"""
import argparse
import collections
import glob
import json
import math
import os
import re
import time

import numpy as np
from PIL import Image

from . import imgio, mmb, zonefile
from .agent import ximap as X
from .bundle import Bundle, work_root

DRAWING = 2048               # px a side of the map's drawing space
EYE = 1.5                    # yalm from the floor to the camera
NEAR, FAR = 0.1, 4000.0      # yalm
SUPERSAMPLE = 2              # drawn at 2x and reduced: smooth edges on foliage and far geometry
SKY = (178, 196, 214)
SAME_FLOOR = 1.0             # yalm: bake floors closer than this at one pixel are one floor
FIND_PX = 64                 # how far (drawing px) to look for a floor to suggest when the pixel has none
CELL, ORIGIN, CELLS, SUB = 128, 64, 15, 4      # the map's grid in drawing px (ximap's): cell side, first line, cells, sub
SANDBOX_ENV = 'REMAPSTER_SANDBOX'              # set by a sandbox's mg wrapper: renders go to its views/

VERT = '''
#version 330
uniform mat4 mvp;
in vec3 xnh;
in vec4 colour;
in vec2 uv;
out vec4 v_colour;
out vec2 v_uv;
void main() {
    v_colour = colour;
    v_uv = uv;
    gl_Position = mvp * vec4(xnh, 1.0);
}
'''

FRAG = '''
#version 330
#define ALPHA_CUT 0.375
uniform sampler2D tex;
uniform int has_tex;
uniform int mode;        // 0 opaque, 1 alpha-tested, 2 blended (texture.py)
uniform float scale;
in vec4 v_colour;
in vec2 v_uv;
out vec4 out_colour;
void main() {
    vec4 t = has_tex == 1 ? texture(tex, v_uv) : vec4(1.0);
    float a = clamp(4.0 * v_colour.a * t.a, 0.0, 1.0);
    if (mode == 1 && a < ALPHA_CUT) discard;
    if (mode == 2 && a < 0.02) discard;
    out_colour = vec4(clamp(v_colour.rgb * scale * t.rgb, 0.0, 1.0), mode == 2 ? a : 1.0);
}
'''


# ---- camera ------------------------------------------------------------------------------------------------------

def basis(yaw, pitch):
    """(right, up, forward) unit vectors in world x (east), n (north), h (up) for a yaw (degrees clockwise from north)
    and pitch (degrees, up positive). At pitch -90 the picture's up is the yaw's direction (north for yaw 0)."""
    y, p = math.radians(yaw), math.radians(pitch)
    f = np.array([math.sin(y) * math.cos(p), math.cos(y) * math.cos(p), math.sin(p)])
    r = np.array([math.cos(y), -math.sin(y), 0.0])
    return r, np.cross(r, f), f


def view_matrix(eye, yaw, pitch):
    """World -> camera (OpenGL: the camera looks down -z, y up)."""
    r, u, f = basis(yaw, pitch)
    m = np.eye(4)
    m[0, :3], m[1, :3], m[2, :3] = r, u, -f
    m[:3, 3] = -m[:3, :3] @ np.asarray(eye, float)
    return m


def perspective(fov, aspect, near=NEAR, far=FAR):
    """OpenGL projection for a horizontal field of view `fov` (degrees) and aspect = width / height."""
    tx = math.tan(math.radians(fov) / 2)
    ty = tx / aspect
    m = np.zeros((4, 4))
    m[0, 0], m[1, 1] = 1 / tx, 1 / ty
    m[2, 2], m[2, 3] = (far + near) / (near - far), 2 * far * near / (near - far)
    m[3, 2] = -1.0
    return m


def camera(eye, yaw, pitch, fov, size):
    """The model-view-projection matrix for a picture of size (w, h)."""
    return perspective(fov, size[0] / size[1]) @ view_matrix(eye, yaw, pitch)


def to_screen(mvp, size, pts):
    """World points (N, 3) -> (N, 2) picture pixels (x right, y down) and (N,) a mask of points in front."""
    p = np.c_[np.asarray(pts, float), np.ones(len(pts))] @ mvp.T
    ndc = p[:, :2] / p[:, 3:4]
    return np.c_[(ndc[:, 0] + 1) / 2 * size[0], (1 - ndc[:, 1]) / 2 * size[1]], p[:, 3] > 0


# ---- the map's frame and floors -------------------------------------------------------------------------------------

def pixel_to_world(frame, x, y):
    """Drawing pixels (2048 a side) -> world x, n (frame.project's inverse)."""
    r, s = frame['record'], frame['s']
    u, v = np.asarray(x, float) * 512 / DRAWING, np.asarray(y, float) * 512 / DRAWING
    return (u + r['off_x']) / s, -(v + r['off_y']) / s


def floors(bundle):
    """{level: float32 heights (NaN off the floor)}: the `heights` stage's rasters in the map's cache folder, else the
    committed height maps in zones/ (8-bit, coarser)."""
    out = {}
    for p in glob.glob(os.path.join(glob.escape(bundle.cache), 'heights', 'L*.npy')):
        m = re.fullmatch(r'L(\d+)\.npy', os.path.basename(p))
        if m:
            out[int(m.group(1))] = np.load(p)
    if out:
        return out
    for p in glob.glob(os.path.join(glob.escape(bundle.zone), 'heightmap.L*.json')):
        name = os.path.basename(p)[:-5]
        out[int(name.split('.L')[1])] = imgio.read_height(bundle.zone, name)[0]
    return out


def floor_at(rasters, x, y):
    """{level: floor height} under drawing pixel (x, y), levels without floor there left out."""
    out = {}
    for lev, a in rasters.items():
        k = a.shape[0] / DRAWING
        r, c = int(math.floor(y * k)), int(math.floor(x * k))
        if 0 <= r < a.shape[0] and 0 <= c < a.shape[1] and np.isfinite(a[r, c]):
            out[lev] = float(a[r, c])
    return out


def spans(bundle):
    """The bake's reached floor spans (extract.floor_spans: u, v, h, source), or None before the `reach` stage."""
    if not os.path.exists(os.path.join(bundle.cache, 'nav', 'reach.npz')):
        return None
    from .extract import floor_spans
    sp = floor_spans(bundle)
    m = sp['reached']
    return {'u': sp['u'][m], 'v': sp['v'][m], 'h': sp['h'][m], 'source': sp['source'][m],
            'cell': math.sqrt(sp['cell_u2'])}


def spans_at(sp, x, y):
    """[(floor height, source)] of the reached spans under drawing pixel (x, y), one per floor (heights within
    SAME_FLOOR yalm merged, the lowest kept), low to high. A span counts when its cell overlaps the pixel."""
    if sp is None:
        return []
    u0, v0, px = x * 512 / DRAWING, y * 512 / DRAWING, 512 / DRAWING
    r = sp['cell'] / 2
    m = ((sp['u'] + r >= u0) & (sp['u'] - r <= u0 + px) & (sp['v'] + r >= v0) & (sp['v'] - r <= v0 + px))
    out = []
    for h, src in sorted(zip(sp['h'][m].tolist(), sp['source'][m].tolist())):
        if not out or h - out[-1][0] > SAME_FLOOR:
            out.append((float(h), str(src)))
    return out


def nearest_floor(rasters, x, y, reach=FIND_PX):
    """(x, y, level) of the floor pixel nearest (x, y) within `reach` drawing px, or None."""
    best = None
    for lev, a in rasters.items():
        k = a.shape[0] / DRAWING
        r0, c0 = int(y * k), int(x * k)
        w = int(math.ceil(reach * k))
        ra, ca = max(r0 - w, 0), max(c0 - w, 0)
        win = np.isfinite(a[ra:r0 + w + 1, ca:c0 + w + 1])
        if not win.any():
            continue
        rr, cc = np.nonzero(win)
        d = (rr + ra - r0) ** 2 + (cc + ca - c0) ** 2
        i = int(d.argmin())
        if best is None or d[i] / k ** 2 < best[0]:
            best = (d[i] / k ** 2, (cc[i] + ca + 0.5) / k, (rr[i] + ra + 0.5) / k, lev)
    return None if best is None or best[0] > reach ** 2 else (round(best[1]), round(best[2]), best[3])


def rooms_at(bundle, x, y):
    """[(level, lowest, highest height)] of the rooms whose baked floor (walkable.geojson) holds drawing pixel (x, y)."""
    if not bundle.exists('geometry', 'walkable.geojson'):
        return []
    from shapely.geometry import Point, shape
    p, out = Point(x * 512 / DRAWING, y * 512 / DRAWING), []
    for f in bundle.read_features('geometry', 'walkable.geojson'):
        q = f['properties']
        if q.get('kind') == 'interior' and q.get('level') is not None and shape(f['geometry']).covers(p):
            out.append((q['level'], *(q.get('h') or (-math.inf, math.inf))))
    return out


def eye_height(rasters, x, y, level=None, height=None, under=(), rooms=()):
    """(camera height, what it stands on, floor height) at drawing pixel (x, y). --height: as given. --level n: EYE
    over level n's floor (its height map: the level's top floor there; in a room, which those maps leave out, the bake's
    floor of a room of that level, `rooms` from rooms_at). Otherwise EYE over the lowest floor there,
    from the level rasters and `under`, the bake's floors at the pixel (spans_at), which also hold the rooms under a
    walkway of the same level. ValueError when there is no floor to stand on."""
    if height is not None:
        return float(height), 'given', None
    here = floor_at(rasters, x, y)
    if level is not None:
        if level not in here:
            inside_ = [(h, src) for h, src in under if any(k == level and lo - SAME_FLOOR <= h <= hi + SAME_FLOOR
                                                           for k, lo, hi in rooms)]
            if inside_:
                return min(inside_)[0] + EYE, f'L{level}', min(inside_)[0]
            raise ValueError(f'level L{level} has no walkable floor at {x:g},{y:g}'
                             + (f'; levels there: {", ".join(f"L{k}" for k in sorted(here))}' if here else '')
                             + '; give --height')
        return here[level] + EYE, f'L{level}', here[level]
    cands = [(h, f'L{k}') for k, h in here.items()] + [(h, src) for h, src in under]
    if not cands:
        near = nearest_floor(rasters, x, y)
        raise ValueError(f'no walkable floor at {x:g},{y:g}: give --height YALMS (the camera height)'
                         + (f'; the nearest floor is at {near[0]},{near[1]} (L{near[2]})' if near else ''))
    h, what = min(cands)
    return h + EYE, what, h


# ---- render ---------------------------------------------------------------------------------------------------------

def render(placed, textures, mvp, size, ctx=None, supersample=SUPERSAMPLE, scale=2.0, sky=SKY):
    """RGB uint8 (h, w, 3) of the placed submeshes through the camera `mvp`, drawn at `supersample` x the size."""
    from .texture import context
    own = ctx is None
    ctx = ctx or context()
    w, h = size[0] * supersample, size[1] * supersample
    prog = ctx.program(vertex_shader=VERT, fragment_shader=FRAG)
    prog['mvp'].write(np.asarray(mvp, np.float32).T.copy().tobytes())     # column-major
    prog['scale'].value = scale
    prog['tex'].value = 0
    colour = ctx.renderbuffer((w, h), 4)
    depth = ctx.depth_renderbuffer((w, h))
    fbo = ctx.framebuffer([colour], depth)
    fbo.use()
    ctx.viewport = (0, 0, w, h)
    fbo.clear(*(c / 255 for c in sky), 1.0, depth=1.0)
    ctx.enable(ctx.DEPTH_TEST)
    ctx.disable(ctx.CULL_FACE)
    groups = collections.defaultdict(list)
    for k, p in enumerate(placed):
        groups[(2 if p.blend else int(p.alpha_test), p.texture)].append(k)
    gl_tex = {}
    try:
        for (mode, name), parts in sorted(groups.items()):
            prog['mode'].value = mode
            if mode == 2:
                ctx.enable(ctx.BLEND)
                ctx.blend_func = ctx.SRC_ALPHA, ctx.ONE_MINUS_SRC_ALPHA
                ctx.depth_mask = False
            else:
                ctx.disable(ctx.BLEND)
                ctx.depth_mask = True
            img = mmb.find_texture(textures, name)
            if img is not None:
                if id(img) not in gl_tex:
                    t = ctx.texture(img.shape[1::-1], 4, np.ascontiguousarray(img).tobytes())
                    t.build_mipmaps()
                    t.repeat_x = t.repeat_y = True
                    t.anisotropy = 16.0
                    gl_tex[id(img)] = t
                gl_tex[id(img)].use(0)
            prog['has_tex'].value = int(img is not None)
            verts = np.concatenate([np.concatenate([
                placed[k].xnh[placed[k].tri.ravel()].astype(np.float32),
                placed[k].color[placed[k].tri.ravel()].astype(np.float32) / 255,
                placed[k].uv[placed[k].tri.ravel()].astype(np.float32)], axis=1, dtype=np.float32) for k in parts])
            if not len(verts):
                continue
            vbo = ctx.buffer(verts.tobytes())
            vao = ctx.vertex_array(prog, [(vbo, '3f 4f 2f', 'xnh', 'colour', 'uv')])
            vao.render()
            vao.release()
            vbo.release()
        ctx.disable(ctx.BLEND)
        ctx.depth_mask = True
        rgb = np.frombuffer(fbo.read(components=3), np.uint8).reshape(h, w, 3)[::-1]
    finally:
        for t in list(gl_tex.values()) + [colour, depth, fbo, prog]:
            t.release()
        if own:
            ctx.release()
    if supersample > 1:
        rgb = np.asarray(Image.fromarray(rgb).resize(tuple(size), Image.BOX))
    return rgb


# ---- command --------------------------------------------------------------------------------------------------------

def cell_name(x, y):
    """The cell and sub-cell of a drawing px ("J-9/d4"), or None off the grid."""
    i, j = math.floor((x - ORIGIN) / (CELL // SUB)), math.floor((y - ORIGIN) / (CELL // SUB))
    if not (0 <= i < CELLS * SUB and 0 <= j < CELLS * SUB):
        return None
    return f'{chr(65 + i // SUB)}-{j // SUB + 1}/{chr(97 + i % SUB)}{j % SUB + 1}'


def map_key(zone, number=None):
    """'9/3' of `9 3` or `9/3`; '246' of `246`; '151_2', Remapster's map 2, of `151 map2`; '9/3' of `9/3 0` too."""
    m = re.fullmatch(r'(map)?(\d+)', str(number)) if number is not None else None
    if zonefile.is_key(str(zone)):
        if number is None:
            return str(zone)
        k = re.fullmatch(r'\d+/(\d+)', str(zone))        # `9/3 0`, the 0 of a zone with one map, or its number again
        if k and str(number) in ('0', k[1]):
            return str(zone)
    if not m or not re.fullmatch(r'\d+', str(zone)):
        raise ValueError(f'expected <zone> <game map id>, such as 246 0 (or 246/0), not {zone}'
                         + ('' if number is None else f' {number}'))
    return f'{int(zone)}{"_" if m[1] else "/"}{int(m[2])}'


def parse_pair(text, sep, what):
    parts = re.split(sep, text.strip())
    try:
        a, b = (float(p) for p in parts)
    except ValueError:
        raise argparse.ArgumentTypeError(f'{what}: expected two numbers, not {text!r}') from None
    return a, b


def parse_at(text):
    """(X, Y) drawing px of --at: a point (X,Y), or the centre of a cell (H-8) or sub-cell (H-8/b3)."""
    m = re.fullmatch(r'\s*([A-Oa-o])-?(\d{1,2})(?:/([a-dA-D])([1-4]))?\s*', text)
    if not m:
        return parse_pair(text, r'[,\s]+', '--at')
    if not 1 <= int(m.group(2)) <= CELLS:
        raise argparse.ArgumentTypeError(f'--at: {text!r}: the cells run from A-1 to O-{CELLS}')
    x, y, side = ORIGIN + (ord(m.group(1).upper()) - 65) * CELL, ORIGIN + (int(m.group(2)) - 1) * CELL, CELL
    if m.group(3):
        side = CELL // SUB
        x, y = x + (ord(m.group(3).lower()) - 97) * side, y + (int(m.group(4)) - 1) * side
    return x + side / 2, y + side / 2


def sandbox_out(bundle, name, out=None, folder=None):
    """Where a render goes when run through a sandbox's mg (`folder`, default $REMAPSTER_SANDBOX): its views/, or
    `out`, which must lie in its views/ or scratch/. None outside a sandbox. ValueError for another map's sandbox."""
    folder = folder if folder is not None else os.environ.get(SANDBOX_ENV)
    if not folder:
        return None
    of = os.path.join(folder, 'maps', bundle.map.split('/')[-1])            # the zone reviewer's: a folder per map
    if os.path.exists(os.path.join(folder, 'frame.json')) or not os.path.exists(os.path.join(of, 'frame.json')):
        of = folder
    try:
        with open(os.path.join(of, 'frame.json'), encoding='utf-8') as fh:
            key = str(json.load(fh)['map'])
    except (OSError, ValueError, KeyError):
        raise ValueError(f'{SANDBOX_ENV}={folder} is no sandbox (no frame.json naming its map)') from None
    if not same_map(key, bundle):
        raise ValueError(f'this sandbox ({folder}) holds map {key}, not {bundle.map}')
    if out is None:
        return os.path.join(of, 'views', name)
    out = os.path.join(folder, out)               # a relative one is the sandbox's: mg itself runs in the repository
    if not any(inside(out, d) for d in (os.path.join(of, 'views'), *(os.path.join(folder, d) for d in ('views', 'scratch')))):
        raise ValueError(f'--out {out}: in a sandbox pictures go in its views/ or scratch/')
    return out


def same_map(key, bundle):
    """Whether a sandbox's map key names the bundle's map: one from before the game's numbers says `239` or `238_1`."""
    if key == bundle.map:
        return True
    zone, _, n = key.partition('_')
    return zone.isdigit() and (n or '1').isdigit() and \
        f'{zone}/{zonefile.old_id(int(zone), int(n or 1), bundle.repo)}' == bundle.map


def parse_level(text):
    m = re.fullmatch(r'[Ll]?(\d+)', text)
    if not m:
        raise argparse.ArgumentTypeError(f'--level: expected Ln, such as L1, not {text!r}')
    return int(m.group(1))


def inside(path, folder):
    path, folder = os.path.realpath(path), os.path.realpath(folder)
    return os.path.commonpath([path, folder]) == folder


def default_name(x, y, yaw, pitch, level, height, filt=None, of=None):
    where = f'L{level}' if level is not None else (f'h{height:g}' if height is not None else 'low')
    return f'view_{x:g}_{y:g}_yaw{yaw:g}_pitch{pitch:g}_{where}{f"_of{of}" if of else ""}{"-" + filt.tag if filt else ""}.png'


def run(bundle, at, yaw, pitch, fov=90.0, size=(1024, 768), level=None, height=None, out=None, client=None,
        filt=None, of=None):
    """Render one view, with the ximap.Filter `filt` on it; returns its sidecar (camera, timings, path). `of`: extract.scene's,
    another map's geometry or the whole zone's."""
    from .extract import scene
    t0 = time.time()
    name = default_name(*at, yaw, pitch, level, height, filt, of)
    path = sandbox_out(bundle, name, out) or out or os.path.join(bundle.root, 'views', name)
    if inside(path, bundle.repo) and not inside(path, work_root(bundle.repo)):
        raise ValueError(f'{path} is in the repository: renders are Square Enix data and stay in the work root')
    frame = bundle.frame()
    x, y = at
    rasters, under = floors(bundle), spans_at(spans(bundle), x, y)
    here = sorted([(round(h, 2), f'L{k}') for k, h in floor_at(rasters, x, y).items()]
                  + [(round(h, 2), src) for h, src in under])
    cam_h, stand, floor_h = eye_height(rasters, x, y, level, height, under,
                                       rooms_at(bundle, x, y) if level is not None else ())
    wx, wn = pixel_to_world(frame, x, y)
    eye = (float(wx), float(wn), cam_h)
    t1 = time.time()
    sc = scene(bundle, client, of)
    t_scene = time.time() - t1
    t1 = time.time()
    mvp = camera(eye, yaw, pitch, fov, size)
    rgb = render(sc.placed, sc.lookup, mvp, size)
    t_render = time.time() - t1
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    img = Image.fromarray(rgb)
    if filt:
        img = X.sourced(Image.fromarray(filt.apply(rgb)), f'{filt.text}, not the real colours')
    img.save(path, compress_level=1)
    side = {'map': bundle.map, 'at_px': [x, y], 'at_cell': cell_name(x, y), 'yaw': yaw, 'pitch': pitch, 'fov': fov, 'size': list(size),
            'eye_world_xnh': [round(v, 3) for v in eye], 'stands_on': stand,
            'floor_h': None if floor_h is None else round(floor_h, 3), 'floors_here': here, 'height_given': height is not None,
            'instances': len(sc.placed), 'scene_s': round(t_scene, 2), 'render_s': round(t_render, 2),
            'total_s': round(time.time() - t0, 2), 'png': os.path.abspath(path),
            **({'of': of} if of else {}), **({'filter': filt.record} if filt else {})}
    with open(os.path.splitext(path)[0] + '.json', 'w', encoding='utf-8') as fh:
        json.dump(side, fh, indent=1)
    if filt:
        X.log_use_of(bundle, 'view', filt, types=['view'], at_px=[x, y], yaw=yaw, pitch=pitch)
    return side


EPILOG = '''conventions:
  X,Y      pixels of the map's 2048 x 2048 drawing (x right, y down), as in drawing.svg; map units x 4. --at also
           takes a cell (H-8) or sub-cell (H-8/b3): its centre
  --yaw    horizontal angle, degrees clockwise from the map's top: 0 up (north on the drawing), 90 right,
           180 down, 270 left
  --pitch  vertical angle, degrees: 0 level, negative looks down (-90 straight down, map top at the top), positive up
  --fov    horizontal field of view, degrees (the vertical one follows from --size)
  height   the camera stands 1.5 yalms over the lowest walkable floor at X,Y; --level Ln over level n's floor;
           --height sets the camera's own height in yalms (world up, as the height maps), needed off the floor
output     <work root>/runs/<zone>/<id>/views/view_<X>_<Y>_yaw<..>_pitch<..>_<level>.png and a .json sidecar
           with the camera; through a sandbox's mg, the sandbox's views/. Renders are Square Enix data: never commit
           them or attach them to GitHub.
filters    --filter and the single values work on the whole picture, sky included; the name, the sidecar and a line
           at the bottom say so. Local contrast goes by 128 px parts of the picture, so a spot changes with the view
geometry   every mesh of the map, roofs and overhangs included (the untrimmed scene, cached as scene.pkl in the
           map's cache folder; the first view of a map decodes the DATs). In a zone with several maps the other maps'
           meshes are left out: --of zone shows them all, --of 3 those of map 3, at the same place'''


def main(argv=None):
    p = argparse.ArgumentParser(prog='python -m tools.mapgen view', formatter_class=argparse.RawDescriptionHelpFormatter,
                                description='A perspective picture of the full textured geometry from a place on a '
                                            'map.', epilog=EPILOG)
    p.add_argument('zone', help='zone id, such as 246, or the map key, such as 246/0')
    p.add_argument('map', nargs='?', help='the game\'s number of the map, 0 for most zones with one map (map1, map2, ...: '
                   'Remapster\'s number); not with a map key')
    p.add_argument('--at', required=True, metavar='X,Y|CELL', type=parse_at,
                   help='the camera\'s place, in drawing pixels (0-2048), or a cell (H-8) or sub-cell (H-8/b3): its '
                   'centre')
    p.add_argument('--yaw', type=float, required=True, help='degrees clockwise from the map\'s top (north)')
    p.add_argument('--pitch', type=float, default=0.0, help='degrees, negative looks down (default 0, level)')
    p.add_argument('--fov', type=float, default=90.0, help='horizontal field of view in degrees (default 90)')
    p.add_argument('--size', default=(1024, 768), metavar='WxH',
                   type=lambda s: tuple(int(v) for v in parse_pair(s, r'[xX,]', '--size')),
                   help='picture size in pixels (default 1024x768)')
    g = p.add_mutually_exclusive_group()
    g.add_argument('--level', type=parse_level, metavar='Ln', help='stand on level n\'s floor (L0, L1, ...)')
    g.add_argument('--height', type=float, metavar='YALMS', help='the camera\'s height in yalms, outright')
    p.add_argument('--of', metavar='MAP|zone', help='the geometry of another map of the zone, by its number, or of the whole '
                   'zone (default: this map\'s own)')
    p.add_argument('--out', help='the PNG to write (outside the repository; default under the run\'s views/, or the '
                   'sandbox\'s views/ through its mg)')
    p.add_argument('--client', help='FFXI install folder, for the first view of a map (default as mapgen)')
    X.add_filters(p)
    a = p.parse_args(argv)
    try:
        filt = X.filter_of(a)
    except X.Wrong as e:
        p.error(str(e))
    if not 1 <= a.fov <= 170:
        p.error('--fov must be between 1 and 170 degrees')
    if not (16 <= a.size[0] <= 4096 and 16 <= a.size[1] <= 4096):
        p.error('--size must be between 16 and 4096 pixels a side')
    if not -90 <= a.pitch <= 90:
        p.error('--pitch must be between -90 and 90 degrees')
    try:
        bundle = Bundle(zonefile.told(map_key(a.zone, a.map)))
    except ValueError as e:
        p.error(str(e))
    if not os.path.exists(os.path.join(bundle.zone, 'frame.json')):
        p.error(f'no {os.path.join(bundle.zone, "frame.json")}: run the pipeline\'s frame stage for this map first')
    client = None
    if a.client:
        from tools.gatherers.dat import Client
        client = Client(a.client)
    try:
        side = run(bundle, a.at, a.yaw, a.pitch, a.fov, a.size, a.level, a.height, a.out, client, filt, a.of)
    except ValueError as e:
        raise SystemExit(f'view: {e}') from None
    lev = 'given' if side['floor_h'] is None else f'{side["stands_on"]} floor {side["floor_h"]:g} + {EYE:g}'
    where = f'{side["at_px"][0]:g},{side["at_px"][1]:g}' + (f' ({side["at_cell"]})' if side['at_cell'] else '')
    print(f'{bundle.map}: {side["png"]}  at {where}  eye x={side["eye_world_xnh"][0]:g} n={side["eye_world_xnh"][1]:g} '
          f'h={side["eye_world_xnh"][2]:g} ({lev}); scene {side["scene_s"]} s, render {side["render_s"]} s, '
          f'total {side["total_s"]} s')
    if side['floors_here']:
        print('  floors here (yalm, from): ' + ', '.join(f'{h:g} {src}' for h, src in side['floors_here']))
    return 0
