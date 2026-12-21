"""The reviewer's pictures: one folder per map cell with something drawn in it, cut with ximap (SPEC 26, 27, 29).

    <sandbox>/mgpy <sandbox>/skill/cells.py [--cells H-9 I-9] [--workers N] [--cache DIR] [--ids all|none|...]

`agent-in --role reviewer` runs it with --index, which only lists the drawn cells in views/cells/index.json and cuts
no picture: the reviewer reads the larger pictures (below) and cuts a cell's own folder only when it wants one,
`cells.py --cells H-9`. It reads only the sandbox (review-in/), through the sandbox's own ximap.py, and writes views/cells/<cell>/,
each picture showing the cell and its 8 neighbours at zoom 4 (1536 px), with the grid: map, roles, height.<layer>,
texture.<layer>, original, and sheet (all of them side by side, smaller), as WebP. map and roles carry the element ids
(ximap --ids: drawing, decor and traced lines, by status colour; --ids none leaves them off); the cached types do not.
Each picture has its ximap sidecar <picture>.json, so `xi px views/cells/H-9/map.webp IX IY` gives map px, on the
sheet too. A cell counts as drawn when the
floorplan has anything in it, or when it lies near a drawn one and the game's map draws shapes there that our map has
no ink for (game_only: what the trim or a role may have left out). It replaces a cell's earlier folder.

The cells are cut in parallel, by up to --workers processes (default: the CPUs, at most 6). With --cache (agent-in
gives the map's cache, <cache>/cells/), the height, texture and original pictures are kept there under a key made of the
contents of the files they are drawn from, ximap.py and this file: only the map and roles change between reviews, so
the next review copies those three instead of drawing them again.

`cells.py blocks CELL ...` (agent-in runs it after) cuts the larger pictures, few enough to show every cell this review
needs: views/blocks/<H-8_I-9>/, 2 by 2 cells each, with map at zoom 5 (1280 px) and, at zoom 3, height, texture and
original, and the sheet of those. views/blocks/index.json lists them.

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

sys.dont_write_bytecode = True      # nothing written beside the sandbox's ximap.py
BOX = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # the sandbox: skill/ is in it
sys.path.insert(0, BOX)
import ximap as X                   # noqa: E402  the sandbox's own copy
import numpy as np                  # noqa: E402
from PIL import Image, ImageDraw    # noqa: E402

ZOOM = 4
BLOCK_ZOOM, SHEET_ZOOM = 5, 3        # of the larger pictures: the map, the data beside it
TYPES = 'map,roles,height:all,texture:all,original'
KEPT = {'height': 'heightmap.', 'texture': 'texturemap.', 'original': 'gamemap.'}   # cached type: its files' prefix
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
        game = np.asarray(v.original()[0]).astype(float) @ (0.2126, 0.7152, 0.0722)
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
    return [(label, t.key) for label, t, _ in X.wanted(place, TYPES)]


def file_sha(path, memo={}):
    if path not in memo:
        h = hashlib.sha256()
        with open(path, 'rb') as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b''):
                h.update(chunk)
        memo[path] = h.hexdigest()
    return memo[path]


def key_of(label, kind, cell, zoom=ZOOM):
    """The cache key of a cached type's picture of a cell: its inputs' contents (of its own layer: height:L1's are
    heightmap.L1.*, and every layer's sidecar, since all height pictures share one colour scale), the code, the cell
    and the zoom."""
    h = hashlib.sha256(f'{label}|{cell}|{zoom}|{TYPES}'.encode())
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
    img.save(tmp, lossless=lossless, quality=88, method=1 if lossless else 4)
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
    side = min(768, 3072 // cols)
    head = 24
    out = Image.new('RGB', (cols * side, rows * (side + head)), X.WHITE)
    d = ImageDraw.Draw(out)
    panels, side_doc = [], None
    for i, (label, img) in enumerate(imgs):
        x, y = i % cols * side, i // cols * (side + head)
        d.text((x + 6, y + 4), label, fill=(0, 0, 0), font=X.font(16))
        f = side / img.width
        out.paste(img.convert('RGB').resize((side, side), Image.LANCZOS), (x, y + head))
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
    missing, keys, copied = draw(folder, cell, (x, y, x + 3 * X.CELL, y + 3 * X.CELL), order, cache, ids)
    sheet(folder, [label for label, _ in order])
    return cell, missing, keys, copied


def draw(folder, at, box, order, cache, ids, zoom_of=lambda label: ZOOM):
    """Cut the pictures `order` names of a box into a folder: the cached types from the cache where their key is there, the
    others with ximap. Returns ([missing lines], [cache keys used], cached pictures copied)."""
    place = _place
    keys, todo, copied = {}, [], 0
    for label, kind in order:
        k = key_of(label, kind, at, zoom_of(label)) if cache and kind in KEPT else None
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
    for label in todo:
        with_ids = ids if ids and label.split(':')[0] in MARKED else ()
        groups.setdefault((zoom_of(label), tuple(with_ids)), []).append(label)
    for (zoom, with_ids), group in groups.items():
        tmp = os.path.join(folder, 'png')
        _, written, miss, _ = X.crop(place, box, zoom, ','.join(group), grid=True, out=tmp, sheet_too=False, ids=with_ids)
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


def cells_root():
    return os.path.join(BOX, 'views', 'cells')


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
    return (int(m.group(2)), m.group(1)) if m else (99, c)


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
    """Cut one larger picture folder. Returns (name, [missing lines], cached pictures copied, [cache keys used])."""
    c, r, root, cache, ids = job
    cell = f'{name(c, r)}_{name(c + 1, r + 1)}'
    x, y = X.ORIGIN + c * X.CELL, X.ORIGIN + r * X.CELL
    folder = os.path.join(root, cell)
    os.makedirs(folder, exist_ok=True)
    order_ = [(label, kind) for label, kind in labels(_place) if kind != 'roles']
    missing, keys, copied = draw(folder, cell, (x, y, x + 2 * X.CELL, y + 2 * X.CELL), order_, cache, ids,
                                 lambda label: BLOCK_ZOOM if label == 'map' else SHEET_ZOOM)
    sheet(folder, [label for label, _ in order_ if label != 'map'])
    return cell, missing, copied, keys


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


def cmd_blocks(a):
    cells = []
    for text in a.cells:
        got = parse_cell(text)
        if got is None:
            print(f'cells blocks: {text} is not a cell (A-1 to O-15)', file=sys.stderr)
            return 2
        cells.append(got[:2])
    root, t0 = os.path.join(BOX, 'views', 'blocks'), time.time()
    for n in os.listdir(root) if os.path.isdir(root) else []:            # the last review's: cells.py's own files only
        folder = os.path.join(root, n)
        if re.match(r'[A-O]-\d+_[A-O]-\d+$', n) and os.path.isdir(folder):
            for f in os.listdir(folder):
                if re.match(r'(map|sheet|original|height\..+|texture\..+)\.(webp|json)$', f):
                    os.remove(os.path.join(folder, f))
            if not os.listdir(folder):
                os.rmdir(folder)
    os.makedirs(root, exist_ok=True)
    if a.cache:
        os.makedirs(a.cache, exist_ok=True)
    places = windows(cells)
    n = workers_for(len(places), a.workers)
    jobs = [(c, r, root, a.cache, X.id_sets('all')) for c, r in places]
    if n == 1:
        _init()
        results = [block(j) for j in jobs]
    else:
        with ProcessPoolExecutor(n, initializer=_init) as pool:
            results = list(pool.map(block, jobs))
    for cell, missing, _, _ in results:
        for line in missing:
            print(f'{cell}: not available: {line}', file=sys.stderr)
    if a.cache:                                   # mg cuts no cell folders since 2026-12-21: the cache is kept here
        prune(a.cache, {k for *_, keys in results for k in keys})
    doc = {'review': review_key(), 'needed': sorted({name(c, r) for c, r in cells}, key=order), 'blocks': [
        {'name': cell, 'cells': [name(c + i, r + j) for j in (0, 1) for i in (0, 1)]}
        for (cell, *_), (c, r) in zip(results, places)]}
    with open(os.path.join(root, INDEX), 'w', encoding='utf-8') as fh:
        json.dump(doc, fh, indent=1)
    print(f'{len(doc["needed"])} cells in {len(places)} larger pictures ({time.time() - t0:.0f} s)')
    return 0


def worded():
    """The cells with a few words in out/review-delta.json (`coverage`)."""
    try:
        with open(os.path.join(BOX, 'out', 'review-delta.json'), encoding='utf-8') as fh:
            got = json.load(fh)['coverage']
        return {c.split('/')[0].upper() for c, words in got.items() if words}
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return set()


def cmd_pictures(a):
    try:
        with open(os.path.join(BOX, 'views', 'blocks', INDEX), encoding='utf-8') as fh:
            doc = json.load(fh)
    except (OSError, ValueError):
        doc = {}
    if doc.get('review') != review_key():
        print('no larger pictures were cut for this review: START.md names the cells, views/cells/<cell>/map.webp has each')
        return 0
    left = [c for c in doc['needed'] if c not in worded()] if a.left else doc['needed']
    n = 0
    for b in doc['blocks']:
        here = [c for c in b['cells'] if c in left]
        if here:
            n += 1
            print(f'{" ".join(here)}: views/blocks/{b["name"]}/map.webp, beside it sheet.webp')
    print(f'{len(left)} of {len(doc["needed"])} cells' + (' have no words yet' if a.left else '') + f', {n} places')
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
            print(f'  {os.path.relpath(path, BOX)}')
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
        print(os.path.relpath(path, BOX))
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
    p.add_argument('--cache', help='a folder outside the sandbox that keeps the height, texture and original pictures '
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
