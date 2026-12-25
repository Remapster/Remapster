"""The reviewer's pictures: one folder per map cell with something drawn in it, cut with ximap (SPEC 26, 27, 29).

    <sandbox>/mgpy <sandbox>/skill/cells.py [--cells H-9 I-9] [--workers N] [--cache DIR] [--ids all|none|...]

`agent-in --role reviewer` runs it with --index, which only lists the drawn cells in views/cells/index.json and cuts
no picture: the reviewer reads the larger pictures (below) and cuts a cell's own folder only when it wants one,
`cells.py --cells H-9`. It reads only the sandbox (review-in/), through the sandbox's own ximap.py, and writes views/cells/<cell>/,
each picture showing the cell and its 8 neighbours at zoom 4 (1536 px), with the grid: map, roles, height.<layer>,
texture.<layer>, gamemap, and sheet (all of them side by side, smaller), as WebP. map and roles carry the element ids
(ximap --ids: drawing, decor and traced lines, by status colour; --ids none leaves them off); the cached types do not.
Each picture has its ximap sidecar <picture>.json, so `xi px views/cells/H-9/map.webp IX IY` gives map px, on the
sheet too. A cell counts as drawn when the
floorplan has anything in it, or when it lies near a drawn one and the game's map draws shapes there that our map has
no ink for (game_only: what the trim or a role may have left out). It replaces a cell's earlier folder.

The cells are cut in parallel, by up to --workers processes (default: the CPUs, at most 6). With --cache (agent-in
gives the map's cache, <cache>/cells/), the height, texture and gamemap pictures are kept there under a key made of the
contents of the files they are drawn from, ximap.py and this file: only the map and roles change between reviews, so
the next review copies those three instead of drawing them again.

`cells.py blocks CELL ...` (agent-in runs it after) cuts the larger pictures, few enough to show every cell this review
needs: views/blocks/<H-8_I-9>/, 2 by 2 cells each, with map at zoom 5 (1280 px) and, at zoom 3, height, texture and
gamemap, and the sheet of those. views/blocks/index.json lists them. One that fails leaves the others: it is named,
here and by `pictures`. `cells.py blocks H-9` again, by hand, cuts what shows H-9 anew and leaves the rest of this
review's pictures as they are. With --cache, the height, texture and gamemap pictures the cache lacks are cut into
it first, one type and one stretch of the map per process, which keeps its last four decoded files (ximap.KEEP): each
source picture is decoded about once, not once per larger picture.

For the reviewer:

    <sandbox>/mgpy <sandbox>/skill/cells.py pictures [--left]   the pictures that show the cells this review needs;
                                                                --left: only those with a cell that has no words in
                                                                out/review-delta.json yet
    <sandbox>/mgpy <sandbox>/skill/cells.py findings [--id F012] [--zoom Z] [--maps TYPES]
                                                                each open finding's box with its ids (ximap --finding),
                                                                cropped into views/findings/<id>/
    <sandbox>/mgpy <sandbox>/skill/cells.py before CELL ...      the map the last review saw (previous/map.svg) at each
                                                                cell and its 8 neighbours: views/before/<cell>.webp

mg counts the pictures that are read, from the session itself: nothing here logs a cell.

The cut writes views/cells/index.json (the drawn cells, and of them the game_only ones). Findings are read from
findings.json, {"findings": [...]}: each open one (no status, or "open") with a
`box` in px or a `cell` (H-6 or H-6/b3), and optionally `evidence`, the picture types to crop.
"""
import argparse
import hashlib
import json
import re
import math
import os
import shutil
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures.process import BrokenProcessPool

sys.dont_write_bytecode = True      # nothing written beside the sandbox's ximap.py
BOX = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # the sandbox: skill/ is in it
sys.path.insert(0, BOX)
import ximap as X                   # noqa: E402  the sandbox's own copy
import numpy as np                  # noqa: E402
from PIL import Image, ImageDraw    # noqa: E402

ZOOM = 4
BLOCK_ZOOM, SHEET_ZOOM = 5, 3        # of the larger pictures: the map, the data beside it
TYPES = 'map,roles,height:all,texture:all,gamemap'
SPOTS = os.path.join('views', 'spots.json')      # {name: {box, for}}: what mg asks for of an alternate instead of cells
KEPT = {'height': 'heightmap.', 'texture': 'texturemap.', 'gamemap': 'gamemap.'}   # cached type: its files' prefix
MAX_WORKERS = 6                     # each process may hold decoded 8192 px pictures (ximap.WORKERS threads each)
LOSSLESS = ('map', 'roles')
MARKED = ('map', 'roles')           # the types the ids are drawn on (ximap --ids); the cached ones stay plain


class Place(X.Sandbox):
    """The sandbox, with sources named without agent-in's time, so a cached picture says the same as a new one."""

    def stamp(self, path):
        rel = X.rel_in(path, self.base) or path
        return 'placed by agent-in' if rel in self.placed() else super().stamp(path)


def drawn_cells(place):
    """[(column 0-14, row 0-14)] of the cells the floorplan draws in."""
    v = X.View(place, (0, 0, X.SIZE, X.SIZE), 1)
    plan = np.asarray(X.draw_floorplan(v, None).img).astype(int)
    ink = np.abs(plan - np.array(X.paper(v))).sum(-1) > 12
    out = []
    for r in range(X.CELLS):
        for c in range(X.CELLS):
            y, x = X.ORIGIN + r * X.CELL, X.ORIGIN + c * X.CELL
            if ink[y:y + X.CELL, x:x + X.CELL].any():
                out.append((c, r))
    return out


INK = 30                            # levels darker than the game map's paper (its median) that count as its ink
GRID_BAND = 4                       # px either side of a grid line where ink is the grid's
STROKE = 64                         # px a stroke of ink spans both ways to count as a drawn shape (not text, not a leader)
GAME_SHARE, OURS_SHARE = 0.005, 0.002   # of a cell: the game map's strokes there, at most this much of our map's ink
NEAR = 2                            # cells from a drawn one


def game_only(place, drawn):
    """[(column, row)] of the cells within NEAR of a drawn one where the game's map draws shapes and our finished map
    has no ink (Bastok Markets' trusses, cut by the trim and seen by nobody, 2026-12-20). The game map's ink: its
    pixels INK darker than its paper, off the grid lines, in strokes that span STROKE px both ways, so its text and
    leaders do not count. [] when the game map or the map is missing."""
    from scipy import ndimage
    v = X.View(place, (0, 0, X.SIZE, X.SIZE), 1)
    try:
        game = np.asarray(v.gamemap()[0]).astype(float) @ (0.2126, 0.7152, 0.0722)
        ours = np.asarray(X.draw_map(v, None).img).astype(float) @ (0.2126, 0.7152, 0.0722)
    except X.Missing:
        return []
    grid = np.zeros(game.shape, bool)
    for k in range(X.CELLS + 1):
        g = X.ORIGIN + k * X.CELL
        grid[:, max(g - GRID_BAND, 0):g + GRID_BAND + 1] = True
        grid[max(g - GRID_BAND, 0):g + GRID_BAND + 1, :] = True
    inside = game < 254                                         # off the game map is white
    ink = (game < np.median(game[inside]) - INK) & inside & ~grid if inside.any() else np.zeros(game.shape, bool)
    lab, _ = ndimage.label(ink, structure=np.ones((3, 3)))
    big = [i + 1 for i, sl in enumerate(ndimage.find_objects(lab)) if sl
           and sl[0].stop - sl[0].start >= STROKE and sl[1].stop - sl[1].start >= STROKE]
    shapes = np.isin(lab, big)
    mine = (np.abs(ours - np.median(ours)) > 25) & ~grid
    out = []
    for r in range(X.CELLS):
        for c in range(X.CELLS):
            if (c, r) in drawn or not any(abs(c - a) <= NEAR and abs(r - b) <= NEAR for a, b in drawn):
                continue
            y, x = X.ORIGIN + r * X.CELL, X.ORIGIN + c * X.CELL
            if shapes[y:y + X.CELL, x:x + X.CELL].mean() >= GAME_SHARE and \
                    mine[y:y + X.CELL, x:x + X.CELL].mean() < OURS_SHARE:
                out.append((c, r))
    return out


def name(c, r):
    return f'{chr(65 + c)}-{r + 1}'


def labels(place):
    """The labels of TYPES as ximap names them: [(label, type key)]."""
    also = ',original' if os.path.exists(os.path.join(BOX, 'original.svg')) else ''
    return [(label, t.key) for label, t, _ in X.wanted(place, TYPES + also)]


def spots():
    """{name: {box, for}} of the spots of an alternate that the first review of a run looks at; {} for any other."""
    try:
        with open(os.path.join(BOX, SPOTS), encoding='utf-8') as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def file_sha(path, memo={}):
    if path not in memo:
        h = hashlib.sha256()
        with open(path, 'rb') as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b''):
                h.update(chunk)
        memo[path] = h.hexdigest()
    return memo[path]


def key_of(label, kind, box, zoom=ZOOM):
    """The cache key of a cached type's picture of a box: its inputs' contents (of its own layer: height:L1's are
    heightmap.L1.*, and every layer's sidecar, since all height pictures share one colour scale), the code, the box
    and the zoom."""
    h = hashlib.sha256(f'{label}|{box}|{zoom}|{TYPES}'.encode())
    layer = label.partition(':')[2]
    own = KEPT[kind] + (f'{layer}.' if layer else '')
    shared = kind == 'height'
    names = sorted(n for n in os.listdir(BOX) if n.startswith(own) or n == 'frame.json'
                   or (shared and n.startswith(KEPT[kind]) and n.endswith('.json')))
    for n in names + ['ximap.py', os.path.join('skill', 'cells.py')]:
        h.update(n.encode() + file_sha(os.path.join(BOX, n)).encode())
    return h.hexdigest()[:32]


def save(img, path, label):
    lossless = label.split(':')[0] in LOSSLESS
    tmp = path + '.tmp.webp'
    # lossless at the least effort: the same pixels, 17 times faster, a fifth more bytes
    img.save(tmp, lossless=lossless, quality=0 if lossless else 88, method=0 if lossless else 4)
    os.replace(tmp, path)


def sidecar_of(path):
    return os.path.splitext(path)[0] + '.json'


def sheet(folder, order):
    """All the cell's pictures side by side, smaller, each with its name over it; its sidecar places each panel."""
    imgs = [(label, Image.open(os.path.join(folder, f'{label.replace(":", ".")}.webp'))) for label in order
            if os.path.exists(os.path.join(folder, f'{label.replace(":", ".")}.webp'))]
    if not imgs:
        return
    cols = math.ceil(math.sqrt(len(imgs)))
    rows = math.ceil(len(imgs) / cols)
    side, head = min(768, 3072 // cols), 24
    f = min(1, side / max(imgs[0][1].size))       # one box, one zoom: all are of a size
    wide, high = (round(v * f) for v in imgs[0][1].size)
    out = Image.new('RGB', (cols * wide, rows * (high + head)), X.WHITE)
    d = ImageDraw.Draw(out)
    panels, side_doc = [], None
    for i, (label, img) in enumerate(imgs):
        x, y = i % cols * wide, i // cols * (high + head)
        d.text((x + 6, y + 4), label, fill=(0, 0, 0), font=X.font(16))
        out.paste(img.convert('RGB').resize((wide, high), Image.LANCZOS), (x, y + head))
        img.close()
        try:
            with open(sidecar_of(os.path.join(folder, f'{label.replace(":", ".")}.webp')), encoding='utf-8') as fh:
                meta = json.load(fh)
        except (OSError, ValueError):
            continue
        side_doc = side_doc or meta
        for pn in meta.get('panels', []):
            (ox, oy), (w, h) = pn['origin'], pn['size']
            panels.append({'type': label, 'origin': [x + ox * f, y + head + oy * f], 'scale': pn['scale'] * f,
                           'size': [w * f, h * f]})
    save(out, os.path.join(folder, 'sheet.webp'), 'sheet')
    if side_doc:
        with open(os.path.join(folder, 'sheet.json'), 'w', encoding='utf-8') as fh:
            json.dump({**side_doc, 'type': 'sheet', 'panels': panels}, fh, indent=1)


_place = None


def _init():
    global _place
    X.safe_output()
    _place = Place(BOX)


def cut(job):
    """Cut one cell: the cached types from the cache where their key is there, the others with ximap. Returns
    (cell, [missing lines], [cache keys used], cached pictures copied)."""
    c, r, root, cache, ids = job
    place = _place
    cell = name(c, r)
    folder = os.path.join(root, cell)
    if os.path.isdir(folder):
        shutil.rmtree(folder)
    os.makedirs(folder)
    order = labels(place)
    x, y = X.ORIGIN + (c - 1) * X.CELL, X.ORIGIN + (r - 1) * X.CELL
    missing, keys, copied = draw(folder, (x, y, x + 3 * X.CELL, y + 3 * X.CELL), order, cache, ids)
    sheet(folder, [label for label, _ in order])
    return cell, missing, keys, copied


def draw(folder, box, order, cache, ids, zoom_of=lambda label: ZOOM, failed=None):
    """Cut the pictures `order` names of a box into a folder: the cached types from the cache where their key is there, the
    others with ximap. One that a tool fault stops does not take the others along: it is a line in `failed`, or among
    the missing ones without such a list. Returns ([missing lines], [cache keys used], cached pictures copied)."""
    place = _place
    keys, todo, copied = {}, [], 0
    for label, kind in order:
        k = key_of(label, kind, box, zoom_of(label)) if cache and kind in KEPT else None
        dst = os.path.join(folder, f'{label.replace(":", ".")}.webp')
        if k and os.path.exists(os.path.join(cache, f'{k}.webp')) and os.path.exists(os.path.join(cache, f'{k}.json')):
            shutil.copyfile(os.path.join(cache, f'{k}.webp'), dst)
            shutil.copyfile(os.path.join(cache, f'{k}.json'), sidecar_of(dst))
            copied += 1
        else:
            todo.append(label)
        if k:
            keys[label] = k
    missing, groups = [], {}
    failed = missing if failed is None else failed
    for label in todo:
        with_ids = ids if ids and label.split(':')[0] in MARKED else ()
        groups.setdefault((zoom_of(label), tuple(with_ids)), []).append(label)
    for (zoom, with_ids), group in groups.items():
        tmp = os.path.join(folder, 'png')
        crop = lambda some: X.crop(place, box, zoom, ','.join(some), grid=True, out=tmp, sheet_too=False, ids=with_ids)
        try:
            _, written, miss, _ = crop(group)
        except Exception:                         # which one is it: each on its own
            written, miss = [], []
            for label in group:
                try:
                    _, w, m, _ = crop([label])
                    written, miss = written + w, miss + m
                except Exception as e:
                    failed.append(f'{label}: {type(e).__name__}: {e}')
        for path, _, label in written:            # stable names, and WebP: a tenth of the PNG's bytes
            with Image.open(path) as img:
                img.load()
                dst = os.path.join(folder, f'{label.replace(":", ".")}.webp')
                save(img, dst, label)
            if os.path.exists(sidecar_of(path)):  # ximap's sidecar: `xi px` on the WebP
                shutil.copyfile(sidecar_of(path), sidecar_of(dst))
            if label in keys:
                for ext, src in (('.json', sidecar_of(dst)), ('.webp', dst)):
                    if os.path.exists(src):
                        tmp_c = os.path.join(cache, f'{keys[label]}.{os.getpid()}.tmp')
                        shutil.copyfile(src, tmp_c)
                        os.replace(tmp_c, os.path.join(cache, f'{keys[label]}{ext}'))
        shutil.rmtree(tmp, ignore_errors=True)
        missing += [f'{label}: {why}' for label, why in miss]
    return missing, list(keys.values()), copied


def workers_for(n, asked=None):
    return max(1, min(n, asked or min(os.cpu_count() or 1, MAX_WORKERS)))


# ---- the larger pictures, and what the reviewer asks for -------------------------------------------------------------

INDEX = 'index.json'
GAME_ONLY = 'game_only.json'          # the game_only cells of the last cut, whole or part
CELL_RE = re.compile(r'^([A-O])-(\d{1,2})(?:/([a-d])([1-4]))?$')


def review_key():
    """'loop.review' of round.json, or '-' when the sandbox has none."""
    try:
        with open(os.path.join(BOX, 'round.json'), encoding='utf-8') as fh:
            rd = json.load(fh)
        return f'{rd.get("loop", 1)}.{rd["review"]}'
    except (OSError, ValueError, KeyError):
        return '-'


def order(c):
    m = CELL_RE.match(c)
    return (int(m.group(2)), m.group(1)) if m else (99, f'{c[1:]:>4}')


def parse_cell(text):
    """(column, row, px box) of 'H-6' or 'H-6/b3' (the sub-cell's box)."""
    main_, _, sub = (text or '').strip().partition('/')
    m = CELL_RE.match(main_.upper() + ('/' + sub.lower() if sub else ''))
    if not m:
        return None
    c, r = ord(m.group(1)) - 65, int(m.group(2)) - 1
    if not (0 <= r < X.CELLS):
        return None
    x, y = X.ORIGIN + c * X.CELL, X.ORIGIN + r * X.CELL
    if m.group(3):
        sub = X.CELL // 4
        x, y = x + 'abcd'.index(m.group(3)) * sub, y + (int(m.group(4)) - 1) * sub
        return c, r, (x, y, x + sub, y + sub)
    return c, r, (x, y, x + X.CELL, y + X.CELL)


def box_cells(b):
    """The cells a px box touches, in reading order."""
    out = []
    for r in range(X.CELLS):
        for c in range(X.CELLS):
            x, y = X.ORIGIN + c * X.CELL, X.ORIGIN + r * X.CELL
            if b[0] < x + X.CELL and b[2] > x and b[1] < y + X.CELL and b[3] > y:
                out.append(name(c, r))
    if not out and b[0] == b[2] and b[1] == b[3]:
        c, r = int((b[0] - X.ORIGIN) // X.CELL), int((b[1] - X.ORIGIN) // X.CELL)
        if 0 <= c < X.CELLS and 0 <= r < X.CELLS:
            out.append(name(c, r))
    return out


def read_findings():
    """[{id, box, cells, evidence, text}] of the open findings in findings.json."""
    p = os.path.join(BOX, 'findings.json')
    if not os.path.exists(p):
        return []
    with open(p, encoding='utf-8') as fh:
        doc = json.load(fh)
    items = doc.get('findings', []) if isinstance(doc, dict) else doc
    out = []
    for i, f in enumerate(items if isinstance(items, list) else [], 1):
        if not isinstance(f, dict) or f.get('status', 'open') != 'open':
            continue
        b = f.get('box') or (f.get('applies_to') or {}).get('box')
        if not b and f.get('cell'):
            got = parse_cell(str(f['cell']).split()[0])
            b = got[2] if got else None
        if not b or len(b) != 4:
            continue
        ev = f.get('evidence')
        out.append({'id': str(f.get('id') or f'#{i}'), 'box': [float(v) for v in b], 'cells': box_cells(b),
                    'ids': [str(v) for v in f.get('ids') or []],
                    'evidence': ','.join(ev) if isinstance(ev, list) else ev,
                    'text': f.get('title') or f.get('text') or f.get('description') or ''})
    return out


def windows(cells):
    """The 2 by 2 windows, as (column, row) of their first cell, that show all these (column, row) cells: few of them."""
    want = set(cells)
    shows = lambda c, r: {(c + i, r + j) for i in (0, 1) for j in (0, 1)}

    def strips(first, turn):
        """Pairs of rows (columns when turned), each swept from its first cell that is not shown yet."""
        left = {(r, c) if turn else (c, r) for c, r in want}
        out = []
        for lo in range(first, X.CELLS, 2):
            cols = sorted({c for c, r in left if r in (lo, lo + 1)})
            at = -2
            for c in cols:
                if c > at + 1:
                    at = min(c, X.CELLS - 2)
                    w = (at, min(max(lo, 0), X.CELLS - 2))
                    out.append(w[::-1] if turn else w)
        return out

    def greedy():
        left, out = set(want), []
        while left:
            w = max(((c, r) for r in range(X.CELLS - 1) for c in range(X.CELLS - 1)),
                    key=lambda w: (len(shows(*w) & left), len(shows(*w) & want), -w[1], -w[0]))
            out.append(w)
            left -= shows(*w)
        return out
    best = min([greedy()] + [strips(first, turn) for turn in (False, True) for first in (-1, 0)], key=len)
    return sorted(best, key=lambda w: (w[1], w[0]))


def block(job):
    """Cut one larger picture folder beside the one that is there, then put it in its place: a picture that fails leaves
    the others, and what `keep` says still shows this map stays where no new one was made. Returns {name, cells, there:
    whether it has its map, missing: [lines], failed: [lines], keys: [cache keys used]}."""
    at, box, cells, root, cache, ids, keep = job
    whole = at == 'whole'                         # the whole map, beside its original
    folder, new = os.path.join(root, at), os.path.join(root, f'.{at}.new')
    shutil.rmtree(new, ignore_errors=True)
    os.makedirs(new)
    order_ = [(label, kind) for label, kind in labels(_place) if (kind in ('map', 'original') if whole else kind != 'roles')]
    missing, keys, _ = draw(new, box, order_, cache, () if whole else ids,
                            lambda label: 1 if whole else BLOCK_ZOOM if label == 'map' else SHEET_ZOOM, failed := [])
    os.makedirs(folder, exist_ok=True)
    if not keep:
        drop_pictures(folder)
    for f in os.listdir(new):
        os.replace(os.path.join(new, f), os.path.join(folder, f))
    os.rmdir(new)
    if not whole:
        sheet(folder, [label for label, _ in order_ if label != 'map'])
    there = os.path.exists(os.path.join(folder, 'map.webp'))
    if not os.listdir(folder):
        os.rmdir(folder)
    return {'name': at, 'cells': cells, 'there': there, 'missing': missing, 'failed': failed, 'keys': keys}


def fill(job):
    """Cut one cached type of many larger pictures into the cache, box after box in one process, so its picture is
    decoded once (ximap.KEEP) and not once per larger picture. job: (label, kind, root, cache, [(at, box)]). What
    fails here is cut again by block()."""
    label, kind, root, cache, places = job
    X.KEEP = 4                                    # a box spans up to 2 by 2 tiles of a tiled picture
    try:
        for at, box in places:
            tmp = os.path.join(root, f'.fill.{os.getpid()}.{at}')
            os.makedirs(tmp, exist_ok=True)
            try:
                draw(tmp, box, [(label, kind)], cache, (), lambda _: SHEET_ZOOM, [])
            finally:
                shutil.rmtree(tmp, ignore_errors=True)
    finally:
        X.KEEP = 0
        X._kept.clear()


def fill_cache(jobs, n):
    """Before the larger pictures are cut: the cached types they need that the cache lacks, a type at a time (fill)."""
    _init()
    order_ = [(label, kind) for label, kind in labels(_place) if kind in KEPT]
    todo = {}
    for at, box, _, _, cache, _, _ in jobs:
        for label, kind in order_ if at != 'whole' else ():
            k = key_of(label, kind, box, SHEET_ZOOM)
            if not all(os.path.exists(os.path.join(cache, f'{k}.{ext}')) for ext in ('webp', 'json')):
                todo.setdefault((label, kind), []).append((at, box))
    k = max(1, -(-2 * n // max(len(todo), 1)))    # each type in parts along the map, for every process at work
    work = [(label, kind, jobs[0][3], jobs[0][4], places[i * len(places) // k:(i + 1) * len(places) // k])
            for (label, kind), places in todo.items() for i in range(min(k, len(places)))]
    if not work:
        return
    try:                                          # what fails, block() cuts again
        if n == 1 or len(work) == 1:
            for w in work:
                fill(w)
            return
        with ProcessPoolExecutor(min(n, len(work)), initializer=_init) as pool:
            for f in [pool.submit(fill, w) for w in work]:
                f.exception()
    except Exception as e:
        print(f'cells blocks: the cache was not filled ahead ({type(e).__name__}: {e}); each picture cuts its own',
              file=sys.stderr)


def block_of(c, r):
    """(name, box, cells) of the larger picture whose first cell is this one."""
    x, y = X.ORIGIN + c * X.CELL, X.ORIGIN + r * X.CELL
    return (f'{name(c, r)}_{name(c + 1, r + 1)}', (x, y, x + 2 * X.CELL, y + 2 * X.CELL),
            [name(c + i, r + j) for j in (0, 1) for i in (0, 1)])


OWN = re.compile(r'(map|sheet|gamemap|original|height\..+|texture\..+)\.(webp|json)$')      # cells.py's own files in a folder
BLOCK_RE = re.compile(r'[A-O]-\d+_[A-O]-\d+$|S\d+$|whole$')


def drop_pictures(folder):
    """Remove the pictures cells.py made in a folder; a file of the reviewer's own stays."""
    for f in os.listdir(folder):
        if OWN.match(f):
            os.remove(os.path.join(folder, f))


SHOWN = ('map.svg', 'original.svg', 'drawing.svg', 'decor.svg', 'walls.svg', 'frame.json', 'ximap.py')


def shown_from():
    """What the larger pictures are drawn from, by content: the map, the SVGs with its ids, the data and the code. A file
    of the reviewer's own beside them changes nothing."""
    names = [n for n in os.listdir(BOX) if n in SHOWN or n.startswith(tuple(KEPT.values()))]
    names += [os.path.join('skill', 'cells.py')] + [SPOTS] * os.path.exists(os.path.join(BOX, SPOTS))
    return hashlib.sha256('\n'.join(f'{n} {file_sha(os.path.join(BOX, n))}' for n in sorted(names)).encode()).hexdigest()


def cut_blocks(jobs, n):
    """block() of every job, by up to n processes. A folder whose cut fails altogether, or takes its process down, is
    an answer too; the ones a dying process took with it are cut again, each on its own."""
    def lost(job, e):
        at, _, cells, root, _, _, keep = job
        shutil.rmtree(os.path.join(root, f'.{at}.new'), ignore_errors=True)
        if not keep and os.path.isdir(os.path.join(root, at)):
            drop_pictures(os.path.join(root, at))                       # they show another map
        there = keep and os.path.exists(os.path.join(root, at, 'map.webp'))
        return {'name': at, 'cells': cells, 'there': there, 'missing': [], 'keys': [],
                'failed': [f'all of it: {type(e).__name__}: {e}']}

    def in_pool(some, k):
        got = {}
        with ProcessPoolExecutor(k, initializer=_init) as pool:
            for job in some:
                try:
                    got[job[0]] = pool.submit(block, job)
                except BrokenProcessPool as e:    # a process died already
                    got[job[0]] = e
            for at, f in got.items():
                if not isinstance(f, Exception):
                    got[at] = f.exception() or f.result()
        return got
    if n == 1:
        _init()
        out = {}
        for job in jobs:
            try:
                out[job[0]] = block(job)
            except Exception as e:
                out[job[0]] = e
    else:
        out = in_pool(jobs, n)
        for job in jobs:
            if isinstance(out[job[0]], BrokenProcessPool):
                out.update(in_pool([job], 1))
    return [lost(job, got) if isinstance(got := out[job[0]], Exception) else got for job in jobs]


CACHE_DAYS = 30                     # a cached picture no review used for this long goes


def prune(cache, used):
    """Mark the cached pictures this cut used as fresh, and remove those no cut used for CACHE_DAYS."""
    now = time.time()
    for f in os.listdir(cache):
        if not f.endswith(('.webp', '.json')):
            continue
        p = os.path.join(cache, f)
        try:
            if os.path.splitext(f)[0] in used:
                os.utime(p, (now, now))
            elif now - os.path.getmtime(p) > CACHE_DAYS * 86400:
                os.remove(p)
        except OSError:
            pass


def read_blocks():
    """views/blocks/index.json, {} without one."""
    try:
        with open(os.path.join(BOX, 'views', 'blocks', INDEX), encoding='utf-8') as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return {}


def cmd_blocks(a):
    cells, named, known = [], [], spots()
    for text in a.cells:
        got = parse_cell(text)
        if text in known:
            named.append(text)
        elif got is None:
            print(f'cells blocks: {text} is not a cell (A-1 to O-15)', file=sys.stderr)
            return 2
        else:
            cells.append(got[:2])
    root, t0 = os.path.join(BOX, 'views', 'blocks'), time.time()
    os.makedirs(root, exist_ok=True)
    if a.cache:
        os.makedirs(a.cache, exist_ok=True)
    # Pictures of this review and this very map stay, and their folder is the one cut again for a cell it shows.
    was, state = read_blocks(), shown_from()
    same = was.get('review') == review_key() and was.get('of') == state
    old = {b['name']: b for b in was.get('blocks', []) + was.get('failed', [])} if same else {}
    asked = {name(c, r) for c, r in cells} | set(named)
    places, shown = [], set()
    for b in old.values():
        if b['name'] not in known and asked & set(b['cells']) - shown:
            shown |= set(b['cells'])
            places.append(parse_cell(b['name'].partition('_')[0])[:2])
    places += [w for w in windows([cr for cr in cells if name(*cr) not in shown]) if w not in places]
    jobs = [(*what, root, a.cache, X.id_sets('all'), same) for what in
            [(n, tuple(known[n]['box']), [n]) for n in named] + [block_of(c, r) for c, r in places]]
    n = workers_for(len(jobs), a.workers)
    if a.cache and jobs:
        fill_cache(jobs, n)
    results = cut_blocks(jobs, n)
    for b in results:
        for line in b['missing']:
            print(f'{b["name"]}: not available: {line}', file=sys.stderr)
    if a.cache:                                   # mg cuts no cell folders since 2026-12-21: the cache is kept here
        prune(a.cache, {k for b in results for k in b['keys']})
    entry = lambda b: {'name': b['name'], 'cells': b['cells'], **({'lost': b['failed']} if b['failed'] else {})}
    good = {n: b for n, b in old.items() if b in was.get('blocks', [])}
    bad = {n: b for n, b in old.items() if n not in good}
    for b in results:
        good.pop(b['name'], None), bad.pop(b['name'], None)
        (good if b['there'] else bad)[b['name']] = entry(b)
    for n in os.listdir(root):                    # what the last review left: cells.py's own files only
        folder = os.path.join(root, n)
        if BLOCK_RE.match(n) and os.path.isdir(folder) and n not in good and n not in bad:
            drop_pictures(folder)
            if not os.listdir(folder):
                os.rmdir(folder)
    at = lambda b: order(b['name'].partition('_')[0])
    doc = {'review': review_key(), 'of': state, 'needed': sorted(asked | set(was['needed'] if same else ()), key=order),
           'blocks': sorted(good.values(), key=at), **({'failed': sorted(bad.values(), key=at)} if bad else {})}
    with open(os.path.join(root, INDEX), 'w', encoding='utf-8') as fh:
        json.dump(doc, fh, indent=1)
    lost = [b for b in results if b['failed']]
    print(f'{len(asked)} {"spots" if named else "cells"} in {sum(b["there"] for b in results)} larger pictures ({time.time() - t0:.0f} s)'
          + ('; FAILED: ' + '; '.join(f'{b["name"]}: {", ".join(b["failed"])}' for b in lost)
             + '. The others are there' if lost else ''))
    return 1 if lost else 0


def worded():
    """The cells with a few words in out/review-delta.json (`coverage`)."""
    try:
        with open(os.path.join(BOX, 'out', 'review-delta.json'), encoding='utf-8') as fh:
            got = json.load(fh)['coverage']
        return {c if c == 'whole' else c.split('/')[0].upper() for c, words in got.items() if words}
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return set()


def cmd_pictures(a):
    doc = read_blocks()
    if doc.get('review') != review_key():
        print('no larger pictures were cut for this review. START.md names its cells: `cells.py blocks H-9 I-9` cuts '
              'larger pictures that show them, `cells.py --cells H-9` one cell with its neighbours')
        return 0
    left = [c for c in doc['needed'] if c not in worded()] if a.left else doc['needed']
    n, known = 0, spots()
    for b in doc['blocks']:
        here = [c for c in b['cells'] if c in left]
        if here:
            n += 1
            about = f' ({known[b["name"]]["for"]})' if b['name'] in known else ''
            print(f'{" ".join(here)}{about}: views/blocks/{b["name"]}/map.webp, beside it '
                  + ('original.webp' if b['name'] == 'whole' else 'sheet.webp')
                  + (f' (FAILED: {"; ".join(b["lost"])})' if b.get('lost') else ''))
    got = {c for b in doc['blocks'] for c in b['cells']}
    for b in doc.get('failed', []):
        here = [c for c in b['cells'] if c in left and c not in got]
        if here:
            print(f'{" ".join(here)}: no picture, it FAILED: {"; ".join(b["lost"])}. `cells.py blocks {" ".join(here)}` '
                  f'tries it again, `cells.py --cells {" ".join(here)}` cuts each cell\'s own')
    print(f'{len(left)} of {len(doc["needed"])} {"spots" if known else "cells"}' + (' have no words yet' if a.left else '') + f', {n} places')
    return 0


def cmd_findings(a):
    fs = read_findings()
    if a.id:
        want = set(a.id)
        fs = [f for f in fs if f['id'] in want]
    if not fs:
        print('no open finding with a box or cell')
        return 0
    place = Place(BOX)
    for f in fs:
        finding = {'id': f['id'], 'box': f['box'], 'ids': f['ids'], '_box': tuple(f['box'])}
        bx, zoom = X.finding_crop(finding, a.zoom)
        out = os.path.join(BOX, 'views', 'findings', re.sub(r'[^A-Za-z0-9_.-]', '_', f['id']))
        if os.path.isdir(out):
            shutil.rmtree(out)
        _, written, miss, _ = X.crop(place, bx, zoom, a.maps or f['evidence'] or TYPES, grid=True, out=out,
                                     finding=finding)
        print(f'{f["id"]} box {" ".join(str(round(v)) for v in f["box"])} ({" ".join(f["cells"])}), zoom {zoom}: '
              f'{(f["text"] or "")[:80]}')
        for path, _, label in written:
            print(f'  {os.path.relpath(path, BOX).replace(os.sep, "/")}')
        for label, why in miss:
            print(f'  {label}: not available: {why}')
    return 0


def cmd_before(a):
    old = os.path.join(BOX, 'previous', 'map.svg')
    if not os.path.exists(old):
        print('cells before: no previous/map.svg: this is the first review of this sandbox', file=sys.stderr)
        return 2
    with open(old, encoding='utf-8') as fh:
        text = fh.read()
    out = os.path.join(BOX, 'views', 'before')
    os.makedirs(out, exist_ok=True)
    for cell in a.cells:
        got = parse_cell(cell.split('/')[0])
        if got is None:
            print(f'cells before: {cell} is not a cell (A-1 to O-15)', file=sys.stderr)
            return 2
        c, r, _ = got
        x, y, side = X.ORIGIN + (c - 1) * X.CELL, X.ORIGIN + (r - 1) * X.CELL, 3 * X.CELL * ZOOM
        img = X.rsvg(X.viewport(text, (x, y, x + 3 * X.CELL, y + 3 * X.CELL), (side, side)), (side, side))
        path = os.path.join(out, f'{name(c, r)}.webp')
        img.convert('RGB').save(path, 'WEBP', lossless=True)
        print(os.path.relpath(path, BOX).replace(os.sep, '/'))
    return 0


def picker(argv):
    p = argparse.ArgumentParser(prog='cells.py', description='the pictures of a review')
    sub = p.add_subparsers(dest='cmd', required=True)
    s = sub.add_parser('pictures', help='the pictures that show the cells this review needs')
    s.add_argument('--left', action='store_true', help='only those with a cell that has no words in out/review-delta.json')
    s = sub.add_parser('blocks', help='cut the larger pictures for these cells (mg does it before the review)')
    s.add_argument('cells', nargs='+')
    s.add_argument('--workers', type=int)
    s.add_argument('--cache')
    s = sub.add_parser('findings', help='crop each open finding\'s box into views/findings/<id>/')
    s.add_argument('--id', action='append', help='only this finding (repeatable)')
    s.add_argument('--zoom', type=int, help='zoom (default: ximap --finding\'s, at most 8)')
    s.add_argument('--maps', help=f'picture types (default the finding\'s evidence, else {TYPES})')
    s = sub.add_parser('before', help='the map the last review saw, at these cells: views/before/<cell>.webp')
    s.add_argument('cells', nargs='+')
    a = p.parse_args(argv)
    X.safe_output()
    return {'pictures': cmd_pictures, 'blocks': cmd_blocks, 'findings': cmd_findings, 'before': cmd_before}[a.cmd](a)


PICKING = ('pictures', 'blocks', 'findings', 'before')


def write_index(root, cells, extra):
    """views/cells/index.json, the drawn cells mg counts, and game_only.json beside it."""
    with open(os.path.join(root, GAME_ONLY), 'w', encoding='utf-8') as fh:
        json.dump({'game_only': [name(c, r) for c, r in extra]}, fh)
    with open(os.path.join(root, INDEX), 'w', encoding='utf-8') as fh:
        json.dump({'drawn': [name(c, r) for c, r in cells], 'game_only': [name(c, r) for c, r in extra],
                   'review': review_key(), 'at': time.strftime('%Y-%m-%dT%H:%M:%S')}, fh)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] in PICKING:
        return picker(argv)
    if argv and argv[0] == 'cut':
        argv = argv[1:]
    p = argparse.ArgumentParser(description=__doc__.split('\n\n')[0], epilog='''commands (cells.py COMMAND --help):
  pictures [--left]               the pictures that show the cells this review needs
  blocks CELL [CELL ...]          cut the larger pictures that show these cells
  findings [--id F012]            crop each open finding's box into views/findings/<id>/
  before CELL [CELL ...]          the map the last review saw, at these cells
Without a command it cuts each drawn cell's own pictures, views/cells/<cell>/ (--cells H-9: only these).''', formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--cells', nargs='*', help='only these cells (H-9)')
    p.add_argument('--workers', type=int, help=f'processes cutting cells at once (default: the CPUs, at most '
                   f'{MAX_WORKERS})')
    p.add_argument('--cache', help='a folder outside the sandbox that keeps the height, texture and gamemap pictures '
                   'between reviews')
    p.add_argument('--index', action='store_true', help='only list the drawn cells in views/cells/index.json, cutting '
                   'no picture (what mg runs at agent-in)')
    p.add_argument('--ids', default='all', help='the ids drawn on map and roles: traced, drawing, decor, all (default) '
                   'or none')
    a = p.parse_args(argv)
    try:
        ids = () if a.ids == 'none' else X.id_sets(a.ids)
    except X.Wrong as e:
        p.error(f'{e} (or none)')
    X.safe_output()
    place = Place(BOX)
    cells = drawn_cells(place)
    try:
        extra = game_only(place, set(cells))
    except Exception as e:                        # the count goes on without them
        print(f'the cells the game map draws and ours does not: not found ({e})', file=sys.stderr)
        extra = []
    cells = sorted(cells + extra, key=lambda cr: (cr[1], cr[0]))
    root = os.path.join(BOX, 'views', 'cells')
    if a.index:
        os.makedirs(root, exist_ok=True)
        write_index(root, cells, extra)
        print(f'{len(cells)} drawn cells listed in {root}/{INDEX}, no picture cut: '
              + ', '.join(name(c, r) for c, r in cells))
        return 0
    if a.cells:
        want = {s.upper() for s in a.cells}
        cells = [(c, r) for c, r in cells if name(c, r) in want]
    os.makedirs(root, exist_ok=True)
    if a.cache:
        os.makedirs(a.cache, exist_ok=True)
    t0 = time.time()
    n = workers_for(len(cells), a.workers)
    jobs = [(c, r, root, a.cache, ids) for c, r in cells]
    if n == 1:
        _init()
        results = [cut(j) for j in jobs]
    else:
        with ProcessPoolExecutor(n, initializer=_init) as pool:
            results = list(pool.map(cut, jobs))
    used, copied = set(), 0
    for cell, missing, keys, k in results:
        used.update(keys)
        copied += k
        for line in missing:
            print(f'{cell}: not available: {line}', file=sys.stderr)
    if a.cache and not a.cells:                   # keep only what this review used
        for f in os.listdir(a.cache):
            if f.endswith(('.webp', '.json')) and os.path.splitext(f)[0] not in used:
                os.remove(os.path.join(a.cache, f))
    if a.cells:
        with open(os.path.join(root, GAME_ONLY), 'w', encoding='utf-8') as fh:      # for mg's index after a part cut
            json.dump({'game_only': [name(c, r) for c, r in extra]}, fh)
    else:                                         # what mg counts as drawn
        write_index(root, cells, extra)
    print(f'{len(cells)} cells in {root} ({time.time() - t0:.0f} s, {n} workers'
          + (f', {copied} pictures from the cache' if a.cache else '') + f'): '
          + ', '.join(name(c, r) for c, r in cells))
    return 0


if __name__ == '__main__':
    sys.exit(main())
