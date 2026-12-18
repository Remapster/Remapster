"""The reviewer's pictures: one folder per map cell with something drawn in it, cut with ximap (SPEC 26, 27, 29).

    <sandbox>/mgpy <sandbox>/skill/cells.py [--cells H-9 I-9] [--workers N] [--cache DIR]

`agent-in --role reviewer` runs it, so the folders are there when the reviewer starts; run it again only to recut
some cells. It reads only the sandbox (review-in/), through the sandbox's own ximap.py, and writes views/cells/<cell>/,
each picture showing the cell and its 8 neighbours at zoom 4 (1536 px), with the grid: map, roles, height.<layer>,
texture.<layer>, original, and sheet (all of them side by side, smaller), as WebP. A cell counts as drawn when the
floorplan has anything in it. It replaces a cell's earlier folder.

The cells are cut in parallel, by up to --workers processes (default: the CPUs, at most 6). With --cache (agent-in
gives the run folder's cells-cache/), the height, texture and original pictures are kept there under a key made of the
contents of the files they are drawn from, ximap.py and this file: only the map and roles change between reviews, so
the next review copies those three instead of drawing them again.
"""
import argparse
import hashlib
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
TYPES = 'map,roles,height:all,texture:all,original'
KEPT = {'height': 'heightmap.', 'texture': 'texturemap.', 'original': 'gamemap.'}   # cached type: its files' prefix
MAX_WORKERS = 6                     # each process may hold decoded 8192 px pictures (ximap.WORKERS threads each)
LOSSLESS = ('map', 'roles')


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


def key_of(label, kind, cell):
    """The cache key of a cached type's picture of a cell: its inputs' contents, the code, the cell and the zoom."""
    h = hashlib.sha256(f'{label}|{cell}|{ZOOM}|{TYPES}'.encode())
    names = sorted(n for n in os.listdir(BOX) if n.startswith(KEPT[kind]) or n == 'frame.json')
    for n in names + ['ximap.py', os.path.join('skill', 'cells.py')]:
        h.update(n.encode() + file_sha(os.path.join(BOX, n)).encode())
    return h.hexdigest()[:32]


def save(img, path, label):
    lossless = label.split(':')[0] in LOSSLESS
    tmp = path + '.tmp.webp'
    img.save(tmp, lossless=lossless, quality=88, method=1 if lossless else 4)
    os.replace(tmp, path)


def sheet(folder, order):
    """All the cell's pictures side by side, smaller, each with its name over it."""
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
    for i, (label, img) in enumerate(imgs):
        x, y = i % cols * side, i // cols * (side + head)
        d.text((x + 6, y + 4), label, fill=(0, 0, 0), font=X.font(16))
        out.paste(img.convert('RGB').resize((side, side), Image.LANCZOS), (x, y + head))
        img.close()
    save(out, os.path.join(folder, 'sheet.webp'), 'sheet')


_place = None


def _init():
    global _place
    X.safe_output()
    _place = Place(BOX)


def cut(job):
    """Cut one cell: the cached types from the cache where their key is there, the others with ximap. Returns
    (cell, [missing lines], [cache keys used], cached pictures copied)."""
    c, r, root, cache = job
    place = _place
    cell = name(c, r)
    folder = os.path.join(root, cell)
    if os.path.isdir(folder):
        shutil.rmtree(folder)
    os.makedirs(folder)
    order = labels(place)
    keys, todo, copied = {}, [], 0
    for label, kind in order:
        k = key_of(label, kind, cell) if cache and kind in KEPT else None
        dst = os.path.join(folder, f'{label.replace(":", ".")}.webp')
        if k and os.path.exists(os.path.join(cache, f'{k}.webp')):
            shutil.copyfile(os.path.join(cache, f'{k}.webp'), dst)
            copied += 1
        else:
            todo.append(label)
        if k:
            keys[label] = k
    missing = []
    if todo:
        x, y = X.ORIGIN + (c - 1) * X.CELL, X.ORIGIN + (r - 1) * X.CELL
        tmp = os.path.join(folder, 'png')
        _, written, miss, _ = X.crop(place, (x, y, x + 3 * X.CELL, y + 3 * X.CELL), ZOOM, ','.join(todo), grid=True,
                                     out=tmp, sheet_too=False)
        for path, _, label in written:            # stable names, and WebP: a tenth of the PNG's bytes
            with Image.open(path) as img:
                img.load()
                dst = os.path.join(folder, f'{label.replace(":", ".")}.webp')
                save(img, dst, label)
            if label in keys:
                tmp_c = os.path.join(cache, f'{keys[label]}.{os.getpid()}.tmp')
                shutil.copyfile(dst, tmp_c)
                os.replace(tmp_c, os.path.join(cache, f'{keys[label]}.webp'))
        shutil.rmtree(tmp, ignore_errors=True)
        missing = [f'{label}: {why}' for label, why in miss]
    sheet(folder, [label for label, _ in order])
    return cell, missing, list(keys.values()), copied


def workers_for(n, asked=None):
    return max(1, min(n, asked or min(os.cpu_count() or 1, MAX_WORKERS)))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    p.add_argument('--cells', nargs='*', help='only these cells (H-9)')
    p.add_argument('--workers', type=int, help=f'processes cutting cells at once (default: the CPUs, at most '
                   f'{MAX_WORKERS})')
    p.add_argument('--cache', help='a folder outside the sandbox that keeps the height, texture and original pictures '
                   'between reviews')
    a = p.parse_args(argv)
    X.safe_output()
    place = Place(BOX)
    cells = drawn_cells(place)
    if a.cells:
        want = {s.upper() for s in a.cells}
        cells = [(c, r) for c, r in cells if name(c, r) in want]
    root = os.path.join(BOX, 'views', 'cells')
    os.makedirs(root, exist_ok=True)
    if a.cache:
        os.makedirs(a.cache, exist_ok=True)
    t0 = time.time()
    n = workers_for(len(cells), a.workers)
    jobs = [(c, r, root, a.cache) for c, r in cells]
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
            if f.endswith('.webp') and f[:-5] not in used:
                os.remove(os.path.join(a.cache, f))
    print(f'{len(cells)} cells in {root} ({time.time() - t0:.0f} s, {n} workers'
          + (f', {copied} pictures from the cache' if a.cache else '') + f'): '
          + ', '.join(name(c, r) for c, r in cells))
    return 0


if __name__ == '__main__':
    sys.exit(main())
