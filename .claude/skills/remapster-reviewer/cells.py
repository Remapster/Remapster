"""The reviewer's images: one folder per map grid cell (H-9) with floor, walls or rooms drawn in it.

    python .claude/skills/remapster-reviewer/cells.py <map> <name> [--cells H-9 I-9] [--force]

(run from the repository root, with numpy, shapely, scipy, pillow and lxml; needs rsvg-convert). It writes
<work root>/runs/<zone>/map<N>/review/<name>/cells/<cell>/, each image showing the cell and its 8 neighbours:

- cell-crop.webp        the composed map (zones/.../map.svg), rendered at 4x, not enlarged
- cell-heightmap.webp   the surveyor's height maps, coloured on one scale for the whole map, with its key
- cell-texturemap.webp  the surveyor's texture maps
- cell-original.webp    the game's own map, enlarged, moved so that its lines fit the walkable floor's edge (`line_shift`)
- cell-composite.webp   those four: crop top left, height map top right, texture map bottom left, original bottom right
- cell-crop-grid.webp   cell-crop with the locating grid: each cell split into 4 x 4 sub-cells, "H-9/b3"
- cell-composite-grid.webp  the composite with that grid on all four, its names larger, as viewers shrink this image
- cell-roles.webp       cell-crop with each shape in the colour of its maker (`role_svg`), with its key

4x is four times the composed map's own 2048 px: 16 px per map unit, 1536 px for the 96 units of a crop. Every source is
first laid out on the same 8192 px sheet of the 512-unit frame, then all are cut with the same box, so a pixel is the
same place in every image. Past the frame's edge (cells in row or column 1 and 15) the crops are padded (OFF_MAP), so
the cell stays in the middle.

Layers. The surveyor makes one picture per layer, and each shows the whole place, so laying the upper one over the
other would hide the street under tree tops and gate roofs. Instead each point comes from the layer whose own target
floor is highest there (trim.json's `target`, the rule `extract` uses), up to NEAR yalm round that floor, and
elsewhere from the first layer, or the next that has something there. So galleries, bridges and upper rooms show
over the street, and what lies under them does not show.

The old hand-drawn map of the place (img/maps/) only validates the pipeline: it is never read here.

The images hold Square Enix data: they stay in the work root and are never committed.
"""
import argparse
import concurrent.futures as cf
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
if REPO not in sys.path:
    sys.path.insert(0, REPO)

import numpy as np                                                        # noqa: E402
import shapely                                                            # noqa: E402
from PIL import Image, ImageDraw, ImageFont                               # noqa: E402
from lxml import etree                                                   # noqa: E402
from scipy import ndimage                                                 # noqa: E402

from tools.mapgen import compose, draw, extract, imgio                    # noqa: E402
from tools.mapgen.bundle import Bundle, file_hash, union                  # noqa: E402
from tools.mapgen.criteria import grid_ref                                # noqa: E402
from tools.mapgen.drawcheck import read_drawing                           # noqa: E402

CELL, ORIGIN, COLS, ROWS = draw.grid_lines.__defaults__                   # the grid `compose` draws, in map units
FRAME = 512                       # map units
PX = 16                           # px per map unit: 4x the composed map's 2048 px
SHEET = FRAME * PX
SUB = 4                           # sub-cells per cell side
CROP = int(3 * CELL * PX)         # px side of every crop
INSET = 0.5                       # map units: a wall on a cell's border, or a sliver across it, is the neighbour's
NEAR = 1.0                        # yalm round a layer's target floor still taken from that layer (railings, walls)
OFF_MAP = (58, 60, 68)            # past the map's 512-unit frame
NO_HEIGHT = (150, 150, 150)       # the height map has nothing there
ABOVE = (255, 255, 255)           # over the highest walkable floor: tree tops, roofs, building walls
ABOVE_BY = 1.0                    # yalm over the highest floor before that
# Blue (low) to red (high), Google's Turbo: the hue tells levels a yalm or two apart.
TURBO = [(48, 18, 59), (70, 98, 215), (53, 171, 248), (27, 229, 181), (116, 254, 93), (202, 239, 51), (251, 185, 56),
         (245, 105, 24), (202, 42, 4), (122, 4, 3)]
PURPLE = (128, 0, 190)
SHIFT_MAX = 4.0                   # map units searched each way for the game map's shift
# cell-roles: each maker's colour, which its darkest ink takes; lighter fills become tints of it.
GRID_K = 1.8                      # the composite's grid names against the crop's: legible at half size
MAKERS = {'cartographer': (0, 70, 210), 'decorator': (225, 60, 0), 'compose': (90, 90, 90), 'by hand': (0, 135, 60)}
INK, PALE = 0.2, 0.95             # the luminance that becomes the full colour, and the one that becomes white
NAMES = ('cell-crop', 'cell-heightmap', 'cell-texturemap', 'cell-original')      # the composite's order


# ---- cells ---------------------------------------------------------------------------------------------------------

def cells():
    """[(name, column, row)] of the whole grid, row by row."""
    return [(grid_ref(ORIGIN + (c + 0.5) * CELL, ORIGIN + (r + 0.5) * CELL), c, r)
            for r in range(ROWS) for c in range(COLS)]


def cell_box(c, r):
    """(u0, v0, u1, v1) of a cell in map units."""
    return (ORIGIN + c * CELL, ORIGIN + r * CELL, ORIGIN + (c + 1) * CELL, ORIGIN + (r + 1) * CELL)


def crop_box(c, r):
    """(x0, y0, x1, y1) on the sheet, in px, of the cell and its 8 neighbours. May run past the sheet."""
    u0, v0, _, _ = cell_box(c, r)
    x0, y0 = int(round((u0 - CELL) * PX)), int(round((v0 - CELL) * PX))
    return x0, y0, x0 + CROP, y0 + CROP


def sub_name(u, v):
    """The locating grid's name of a point in map units, such as H-9/b3 (column a-d, row 1-4), None off the grid."""
    c, r = int((u - ORIGIN) // CELL), int((v - ORIGIN) // CELL)
    if not (0 <= c < COLS and 0 <= r < ROWS):
        return None
    i, j = (int(((t - ORIGIN) % CELL) // (CELL / SUB)) for t in (u, v))
    return f'{grid_ref(u, v)}/{chr(97 + i)}{j + 1}'


def drawn(drawing):
    """What the cartographer drew, as one list of geometries: floors, walls, hidden walls, rooms, thin blocks, doors
    and the approaches past the exits (`context`)."""
    geoms = [*drawing.floors.values(), *drawing.walls, *drawing.hidden, drawing.interiors, drawing.buildings,
             *drawing.context, *drawing.doors]
    return [g for g in geoms if not g.is_empty]


def cells_drawn(geoms):
    """[(name, column, row)] of the cells that hold any of the geometries more than INSET inside their border."""
    tree = shapely.STRtree(geoms)
    return [(n, c, r) for n, c, r in cells()
            if len(tree.query(shapely.box(*cell_box(c, r)).buffer(-INSET, join_style='mitre'), 'intersects'))]


# ---- who drew what ---------------------------------------------------------------------------------------------------

def maker_of(gid):
    """Who filled a group of map.svg: compose's own tables say where it puts each group of drawing.svg and decor.svg.
    None for a group that only holds others; labels.gen is mixed (`role_svg`)."""
    if gid.endswith('.art'):
        return 'by hand'
    if gid in (*compose.DECOR_MAP.values(), 'water.gen.edge'):
        return 'decorator'
    if gid in compose.GROUP_MAP.values() or gid.startswith(('terrain.gen.walkable-L', 'walls.gen.L')):
        return 'cartographer'
    layer, _, rest = gid.partition('.gen')
    if layer in compose.GEN_GROUPS and (rest.startswith('.') or layer in ('grid', 'ornaments')):
        return 'compose'
    return None


def filter_id(maker):
    return 'maker-' + maker.replace(' ', '-')


def role_svg(svg, labels):
    """map.svg with every group tinted by its maker, as bytes. `labels` is the decorator's labels.json; the other
    texts (the exits with their arrows) are compose's."""
    root = etree.parse(svg, etree.XMLParser(huge_tree=True)).getroot()
    ns = compose.SVG
    own = {compose.agent_ornament(lab)['id'] for lab in labels}
    own |= {f'{i}.{part}' for i in own for part in ('leader', 'arrow')}
    defs = etree.SubElement(root, f'{ns}defs')
    for name, rgb in MAKERS.items():
        f = etree.SubElement(defs, f'{ns}filter', {'id': filter_id(name), 'filterUnits': 'userSpaceOnUse', 'x': '0',
                                                   'y': '0', 'width': str(FRAME), 'height': str(FRAME),
                                                   'color-interpolation-filters': 'sRGB'})
        rows = []
        for v in rgb:
            k = (1 - v / 255) / (PALE - INK)
            rows.append(f'{0.2126 * k:.5f} {0.7152 * k:.5f} {0.0722 * k:.5f} 0 {v / 255 - INK * k:.5f}')
        etree.SubElement(f, f'{ns}feColorMatrix', {'type': 'matrix', 'values': ' '.join(rows) + ' 0 0 0 1 0'})
    for g in list(root.iter(f'{ns}g')):
        gid = g.get('id') or ''
        if gid == 'labels.gen':
            for name in ('compose', 'decorator'):
                part = [e for e in g if (e.get('id') in own) == (name == 'decorator')]
                box = etree.Element(f'{ns}g', {'filter': f'url(#{filter_id(name)})'})
                box.extend(part)
                if part:
                    g.append(box)
        elif len(g) and maker_of(gid):
            g.set('filter', f'url(#{filter_id(maker_of(gid))})')
    return etree.tostring(root)


def stale_map(paths, labels):
    """What map.svg lacks of the files it should be made from: compose records the drawing's hash, and copies the
    decorator's shapes and labels with their ids."""
    root = etree.parse(paths['map.svg'], etree.XMLParser(huge_tree=True)).getroot()
    ids = {e.get('id') for e in root.iter() if isinstance(e.tag, str)}
    made = [e.get('drawing') for e in root.iter() if isinstance(e.tag, str) and etree.QName(e).localname == 'mapgen']
    out = ['drawing.svg'] if made != [file_hash(paths['drawing.svg'])] else []
    decor = [e.get('id') for els in compose.read_decor(paths['decor.svg'], REPO).values() for e in els if e.get('id')]
    if not ids.issuperset(decor):
        out.append('decor.svg')
    if not ids.issuperset(compose.agent_ornament(lab)['id'] for lab in labels):
        out.append('labels.json')
    return out


# ---- sheets: each source on the whole frame at PX per map unit -------------------------------------------------------

def map_sheet(svg):
    """The composed map, or another SVG of the frame, rendered at sheet size from its vectors."""
    with tempfile.TemporaryDirectory() as tmp:
        png = os.path.join(tmp, 'map.png')
        subprocess.run(['rsvg-convert', '-w', str(SHEET), '-h', str(SHEET), svg, '-o', png], check=True)
        with Image.open(png) as im:
            out = Image.new('RGB', im.size, (255, 255, 255))
            out.paste(im, mask=im.convert('RGBA').split()[3])
    return out


def role_sheet(svg, labels):
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, 'roles.svg')
        with open(path, 'wb') as fh:
            fh.write(role_svg(svg, labels))
        return map_sheet(path)


def choose(target, has):
    """Which layer each pixel shows: per layer (in trim.json's order) `target`, its highest target floor there in
    yalm (NaN for none), and `has`, where its picture has a surface. The layer with the highest target floor that
    has a surface, else the first that has one; -1 for none."""
    out = np.full(has[0].shape, -1, np.int8)
    best = np.full(has[0].shape, -np.inf, np.float32)
    for k, (t, ok) in enumerate(zip(target, has)):
        h = np.where(ok & np.isfinite(t), t, -np.inf)
        take = h > best
        out[take], best[take] = k, h[take]
    for k, ok in enumerate(has):
        out[(out < 0) & ok] = k
    return out


def target_heights(bundle, trim, frame, size):
    """Per layer, the highest target floor on a size x size grid, widened by NEAR yalm; NaN where it has none."""
    sp = extract.floor_spans(bundle, trim)
    k = size / FRAME
    reach = max(1, int(round(NEAR * frame['s'] * k)))
    out = []
    for lay in trim['layers']:
        m = extract.targets(lay, sp)
        row, col = (np.clip((sp[a][m] * k).astype(int), 0, size - 1) for a in 'vu')
        a = np.full((size, size), -np.inf, np.float32)
        np.maximum.at(a, (row, col), sp['h'][m].astype(np.float32))
        a = np.where(np.isfinite(a), a, ndimage.maximum_filter(a, 2 * reach + 1))
        out.append(np.where(np.isfinite(a), a, np.nan))
    return out


def height_rgb(h, lo, hi):
    """Heights as colours: TURBO from lo to hi, ABOVE more than ABOVE_BY over hi, NO_HEIGHT where there is none."""
    t = np.clip((np.nan_to_num(h, nan=lo) - lo) / max(hi - lo, 1e-6), 0, 1) * (len(TURBO) - 1)
    ramp = np.array(TURBO, float)
    i = np.minimum(t.astype(int), len(TURBO) - 2)
    out = np.rint(ramp[i] + (ramp[i + 1] - ramp[i]) * (t - i)[..., None]).astype(np.uint8)
    with np.errstate(invalid='ignore'):
        out[h > hi + ABOVE_BY] = ABOVE
    out[~np.isfinite(h)] = NO_HEIGHT
    return out


def texture_sheet(folder, name):
    """A texture map at sheet size, read tile by tile, so a 32768 px map is never in memory whole."""
    cols, rows = imgio.sidecar(folder, name)['size']
    out = Image.new('RGB', (SHEET, SHEET))
    k = SHEET / cols
    for _, x, y, w, h in imgio.windows(rows, cols):
        part = Image.fromarray(imgio.read_image(folder, name, (x, y, w, h))[0][..., :3])
        box = tuple(int(round(t * k)) for t in (x, y, x + w, y + h))
        size = (box[2] - box[0], box[3] - box[1])
        out.paste(part if part.size == size else part.resize(size, Image.LANCZOS), box[:2])
    return out


def layer_sheets(bundle, trim, frame):
    """(height sheet, texture sheet, (lowest, highest walkable floor in yalm)) of the surveyor's layers."""
    ex, names = bundle.extract, [lay['name'] for lay in trim['layers']]
    read = [imgio.read_height(ex, f'heightmap.{n}') for n in names]
    heights = [h for h, _ in read]
    floors = [side['range']['floor'] for _, side in read]
    lo, hi = min(f[0] for f in floors), max(f[1] for f in floors)
    size = heights[0].shape[0]
    pick = choose(target_heights(bundle, trim, frame, size), [np.isfinite(h) for h in heights])
    merged = np.full((size, size), np.nan, np.float32)
    for k, h in enumerate(heights):
        merged[pick == k] = h[pick == k]
    height = Image.fromarray(height_rgb(merged, lo, hi)).resize((SHEET, SHEET), Image.NEAREST)
    texture = texture_sheet(ex, f'texturemap.{names[0]}')
    for k, n in enumerate(names[1:], 1):
        if (pick == k).any():
            mask = Image.fromarray(np.uint8(pick == k) * 255).resize((SHEET, SHEET), Image.NEAREST)
            texture.paste(texture_sheet(ex, f'texturemap.{n}'), mask=mask)
    return height, texture, (lo, hi)


def line_shift(arr, edge):
    """(dx, dy) in map units at which the game map's dark lines, sampled at (u + dx, v + dy), fit the lines `edge`
    best, or None when no shift stands out (a map drawn without dark lines). gamemap.json's own shift fits the edge of
    the floor's colour fill instead, which lies inside the line: on 230 it is 1.5 units off both ways."""
    k = arr.shape[1] / FRAME
    grey = arr[..., :3].astype(np.float32).mean(-1)
    dark = ndimage.uniform_filter(grey, int(15 * k)) - grey
    p = shapely.get_coordinates(shapely.segmentize(edge, 0.5))
    steps = np.arange(-SHIFT_MAX, SHIFT_MAX + 1e-6, 0.25)
    fit = np.array([[ndimage.map_coordinates(dark, [(p[:, 1] + dy) * k - 0.5, (p[:, 0] + dx) * k - 0.5], order=1).mean()
                     for dx in steps] for dy in steps])
    row, col = np.unravel_index(fit.argmax(), fit.shape)
    rim = np.concatenate([fit[0], fit[-1], fit[:, 0], fit[:, -1]])
    if fit.max() < 5 or fit.max() < 2 * rim.max():               # grey levels of 255
        return None
    return float(steps[col]), float(steps[row])


def gamemap_sheet(bundle):
    """(the game's own map at sheet size, the shift used, the shift gamemap.json records), shifts in map units."""
    arr, side = imgio.read_image(bundle.cache, 'gamemap')
    recorded = tuple((side.get('shift') or {}).get('map_units', (0.0, 0.0)))
    walk = union(bundle.read_features('geometry', 'walkable.geojson'), {'walkable'})
    dx, dy = line_shift(arr, walk.boundary) or recorded
    k = side['size'][0] / FRAME                                  # game map px per map unit
    src = Image.new('RGB', side['size'], (255, 255, 255))
    rgba = Image.fromarray(arr).convert('RGBA')
    src.paste(rgba, mask=rgba.split()[3])
    return src.transform((SHEET, SHEET), Image.AFFINE, (k / PX, 0, dx * k, 0, k / PX, dy * k), Image.BICUBIC,
                         fillcolor=OFF_MAP), (dx, dy), recorded


# ---- the images of one cell ----------------------------------------------------------------------------------------

def cut(sheet, box):
    """The box of a sheet, padded with OFF_MAP where it runs past the sheet."""
    x0, y0, x1, y1 = box
    out = Image.new('RGB', (x1 - x0, y1 - y0), OFF_MAP)
    a, b = max(x0, 0), max(y0, 0)
    out.paste(sheet.crop((a, b, min(x1, sheet.width), min(y1, sheet.height))), (a - x0, b - y0))
    return out


def font(size):
    return ImageFont.load_default(size=size)


def in_corner(img, key, empty, pad=8):
    """The image with a key in the corner where it hides the least; `empty` marks the pixels with nothing to hide."""
    w, h = key.size
    corners = [(x, y) for y in (pad, img.height - h - pad) for x in (img.width - w - pad, pad)]
    img = img.copy()
    img.paste(key, min(corners, key=lambda p: int((~empty[p[1]:p[1] + h, p[0]:p[0] + w]).sum())))
    return img


def role_key(img):
    """The crop of the makers with the key to their colours."""
    f = font(19)
    key = Image.new('RGB', (160, 14 + 28 * len(MAKERS)), (255, 255, 255))
    d = ImageDraw.Draw(key)
    d.rectangle((0, 0, key.width - 1, key.height - 1), outline=(0, 0, 0))
    for k, (name, rgb) in enumerate(MAKERS.items()):
        d.rectangle((10, 12 + 28 * k, 32, 30 + 28 * k), fill=rgb)
        d.text((42, 21 + 28 * k), name, fill=(0, 0, 0), font=f, anchor='lm')
    px = np.asarray(img).astype(int)
    return in_corner(img, key, (np.ptp(px, axis=-1) == 0) | (px == OFF_MAP).all(-1))      # grey: compose's paper


def height_key(img, lo, hi, over=None):
    """The height colours with their yalms, in the corner of the crop that hides the least. `over` is the crop with
    something drawn on it, such as the locating grid: the key then goes on that, in the same corner."""
    w, h, pad = 84, 300, 8
    bar = h - 60
    key = Image.new('RGB', (w, h), (255, 255, 255))
    d = ImageDraw.Draw(key)
    f = font(15)
    d.rectangle((0, 0, w - 1, h - 1), outline=(0, 0, 0))
    d.text((w / 2, 14), 'yalm', fill=(0, 0, 0), font=f, anchor='mm')
    ramp = np.linspace(hi, lo, bar, dtype=np.float32)[:, None].repeat(20, 1)
    key.paste(Image.fromarray(height_rgb(ramp, lo, hi)), (pad, 30))
    step = next((s for s in (1, 2, 5, 10, 20, 50, 100, 200) if (hi - lo) / s <= 9), 500)
    for t in np.arange(np.ceil(lo / step) * step, hi + 1e-6, step):
        y = 30 + (hi - t) / max(hi - lo, 1e-6) * (bar - 1)
        d.line((pad + 20, y, pad + 26, y), fill=(0, 0, 0))
        d.text((pad + 30, y), f'{t + 0.0:g}', fill=(0, 0, 0), font=f, anchor='lm')
    d.text((w / 2, h - 15), 'white: over', fill=(0, 0, 0), font=font(13), anchor='mm')
    px = np.asarray(img)
    empty = (px == NO_HEIGHT).all(-1) | (px == OFF_MAP).all(-1)
    return in_corner(img if over is None else over, key, empty, pad)


def locating_grid(img, c, r, k=1):
    """The crop with the cells' borders (heavy) and SUB x SUB sub-cells (thin) in purple, each cell's name in its
    top-left corner and each sub-cell's index in its own. No lines or names off the map's grid. `k` enlarges names and
    lines for an image that is looked at smaller, and edges the lines in white so they show on a dark picture."""
    over = Image.new('RGBA', img.size, PURPLE + (0,))
    d = ImageDraw.Draw(over)
    side = int(CELL * PX)
    sub = side // SUB
    big, small = font(round(30 * k)), font(round(17 * k))
    halo = (255, 255, 255, 215)
    inside = [(i, j) for j in range(3) for i in range(3) if 0 <= c - 1 + i < COLS and 0 <= r - 1 + j < ROWS]
    for i, j in inside:
        x, y = i * side, j * side
        for n in range(1, SUB):
            for a in ((x + n * sub, y, x + n * sub, y + side), (x, y + n * sub, x + side, y + n * sub)):
                if k > 1:
                    d.line(a, fill=(255, 255, 255, 120), width=5)
                d.line(a, fill=PURPLE + (150 if k == 1 else 230,), width=1 if k == 1 else 2)
    for i, j in inside:
        x, y = i * side, j * side
        for a, b in (((x, y), (x + side, y)), ((x, y + side), (x + side, y + side)),
                     ((x, y), (x, y + side)), ((x + side, y), (x + side, y + side))):
            d.line((*a, *b), fill=PURPLE + (255,), width=5 if k == 1 else 8)
    for i, j in inside:
        x, y = i * side, j * side
        u0, v0, _, _ = cell_box(c - 1 + i, r - 1 + j)
        for m in range(SUB):
            for n in range(SUB):
                cell, idx = sub_name(u0 + (m + 0.5) * CELL / SUB, v0 + (n + 0.5) * CELL / SUB).split('/')
                at = (x + m * sub + 6, y + n * sub + 4)
                if m == n == 0:
                    d.text((at[0] + 2, at[1] + 2), cell, fill=PURPLE + (255,), font=big, stroke_width=round(3 * k),
                           stroke_fill=halo)
                    at = (at[0], at[1] + round(38 * k))
                d.text(at, idx, fill=PURPLE + (255,), font=small, stroke_width=round(2 * k), stroke_fill=halo)
    return Image.alpha_composite(img.convert('RGBA'), over).convert('RGB')


def composite(images):
    w, h = images[0].size
    out = Image.new('RGB', (2 * w, 2 * h))
    for k, im in enumerate(images):
        out.paste(im, (k % 2 * w, k // 2 * h))
    return out


def save(img, path, lossless):
    """Line art and flat colours lossless, so thin lines stay crisp; renders at quality 90, a tenth of the bytes."""
    img.save(path, 'WEBP', **({'lossless': True, 'method': 2} if lossless else {'quality': 90, 'method': 3}))


def write_cell(folder, sheets, floor_range, c, r):
    """The eight images of one cell; returns their bytes."""
    os.makedirs(folder, exist_ok=True)
    box = crop_box(c, r)
    crop, height, texture, original, roles = (cut(s, box) for s in sheets)
    four = [crop, height_key(height, *floor_range), texture, original]
    jobs = [(im, n, n in ('cell-crop', 'cell-heightmap')) for im, n in zip(four, NAMES)]
    jobs += [(composite(four), 'cell-composite', False), (locating_grid(crop, c, r), 'cell-crop-grid', True)]
    marked = [locating_grid(im, c, r, GRID_K) for im in (crop, height, texture, original)]
    marked[1] = height_key(height, *floor_range, over=marked[1])
    jobs += [(composite(marked), 'cell-composite-grid', False),
             (role_key(roles), 'cell-roles', True)]
    total = 0
    for im, name, lossless in jobs:
        path = os.path.join(folder, f'{name}.webp')
        save(im, path, lossless)
        total += os.path.getsize(path)
    return total


def inputs(bundle):
    """The map's frame, trim and drawing paths; a clear error for anything missing."""
    paths = {n: os.path.join(bundle.zone, n) for n in ('frame.json', 'walkable.geojson', 'trim.json',
                                                         'drawing.svg', 'map.svg')}
    need = [*paths.values(), os.path.join(bundle.cache, 'gamemap.json')]
    missing = [p for p in need if not os.path.exists(p)]
    if missing:
        raise SystemExit('missing: ' + ', '.join(missing) + '; run the data stages, the roles and compose first')
    with open(paths['trim.json'], encoding='utf-8') as fh:
        trim = json.load(fh)
    lost = [lay['name'] for lay in trim['layers'] if not all(imgio.sidecar(bundle.extract, f'{k}.{lay["name"]}')
                                                             for k in ('heightmap', 'texturemap'))]
    if lost:
        raise SystemExit(f'{bundle.extract} lacks the layers {lost}; run `extract build {bundle.map}`')
    paths['decor.svg'] = os.path.join(bundle.zone, 'decor.svg')                  # a map may have no decor yet
    labels = compose.read_labels(os.path.join(bundle.zone, 'labels.json'))
    stale = stale_map(paths, labels)
    if stale:
        raise SystemExit(f'{paths["map.svg"]} was not composed from the present {", ".join(stale)}; run compose')
    return bundle.frame(), trim, paths, labels


def build(bundle, name, only=None, force=False):
    """Write the cells' folders; returns (the cells folder, [cell names], bytes, info)."""
    if os.path.basename(name) != name or name in ('', '.', '..'):
        raise SystemExit(f'{name!r}: the name is one folder in the run\'s review/')
    frame, trim, paths, labels = inputs(bundle)
    todo = cells_drawn(drawn(read_drawing(paths['drawing.svg'], REPO)))
    if only:
        unknown = set(only) - {n for n, _, _ in todo}
        if unknown:
            raise SystemExit(f'nothing is drawn in {", ".join(sorted(unknown))}')
        todo = [t for t in todo if t[0] in only]
    root = os.path.join(bundle.review, name, 'cells')
    if os.path.isdir(root) and os.listdir(root):
        if not force:
            raise SystemExit(f'{root} is not empty: give another name, or --force to replace its cells')
        for n, _, _ in todo if only else cells():          # only ever this command's own folders
            shutil.rmtree(os.path.join(root, n), ignore_errors=True)
    with cf.ThreadPoolExecutor(os.cpu_count()) as pool:    # rsvg-convert and Pillow's codecs run outside the GIL
        a = pool.submit(map_sheet, paths['map.svg'])
        b = pool.submit(layer_sheets, bundle, trim, frame)
        g = pool.submit(gamemap_sheet, bundle)
        m = pool.submit(role_sheet, paths['map.svg'], labels)
        height, texture, floor_range = b.result()
        original, shift, recorded = g.result()
        sheets = (a.result(), height, texture, original, m.result())
        jobs = [pool.submit(write_cell, os.path.join(root, n), sheets, floor_range, c, r) for n, c, r in todo]
        total = sum(j.result() for j in jobs)
    return root, [n for n, _, _ in todo], total, {'floor_range': floor_range, 'shift': shift, 'recorded': recorded}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    p.add_argument('map', help='map key: <zone> or <zone>_<n>')
    p.add_argument('name', help='the review\'s folder in <work root>/runs/<zone>/map<N>/review/')
    p.add_argument('--cells', nargs='+', metavar='H-9', help='only these cells')
    p.add_argument('--force', action='store_true', help='replace the cells a review of this name already has')
    a = p.parse_args(argv)
    t0 = time.time()
    root, names, total, info = build(Bundle(a.map, REPO), a.name, a.cells, a.force)
    print(root)
    print(f'{len(names)} cells: {" ".join(names)}')
    print('heights: blue {:.1f} to red {:.1f} yalm'.format(*info['floor_range']))
    print(f'game map sampled at {info["shift"]} map units off the data (gamemap.json records {info["recorded"]})')
    print(f'{total / 1e6:.0f} MB in {time.time() - t0:.0f} s')
    return 0


if __name__ == '__main__':
    sys.exit(main())
