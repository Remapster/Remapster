"""The reviewer's pictures: one folder per map cell with something drawn in it, cut with ximap (SPEC 26, 27).

    uv run -q --with numpy,pillow python <sandbox>/skill/cells.py [--cells H-9 I-9]

Run in the reviewer's sandbox (review-in/), from anywhere: it reads only that folder, through the sandbox's own ximap.py.
It writes views/cells/<cell>/, each picture showing the cell and its 8 neighbours at zoom 4 (1536 px), with the grid:
map, roles, height.<layer>, texture.<layer>, original, and sheet (all of them side by side), as WebP. A cell counts as
drawn when the floorplan has anything in it. It replaces a cell's earlier folder.
"""
import argparse
import os
import shutil
import sys
import time

sys.dont_write_bytecode = True      # nothing written beside the sandbox's ximap.py
BOX = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # the sandbox: skill/ is in it
sys.path.insert(0, BOX)
import ximap as X                   # noqa: E402  the sandbox's own copy
import numpy as np                  # noqa: E402
from PIL import Image               # noqa: E402

ZOOM = 4
TYPES = 'map,roles,height:all,texture:all,original'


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


def cut(place, c, r, root):
    folder = os.path.join(root, name(c, r))
    if os.path.isdir(folder):
        shutil.rmtree(folder)
    x, y = X.ORIGIN + (c - 1) * X.CELL, X.ORIGIN + (r - 1) * X.CELL
    code, written, missing, _ = X.crop(place, (x, y, x + 3 * X.CELL, y + 3 * X.CELL), ZOOM, TYPES, grid=True, out=folder)
    for path, _, label in written:                # stable names, and WebP: a tenth of the PNG's bytes
        img = Image.open(path)
        img.load()
        lossless = label in ('map', 'roles')
        img.save(os.path.join(folder, f'{label.replace(":", ".")}.webp'), lossless=lossless, quality=88, method=4)
        os.remove(path)
    return [f'{label}: {why}' for label, why in missing]


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    p.add_argument('--cells', nargs='*', help='only these cells (H-9)')
    a = p.parse_args(argv)
    X.safe_output()
    place = X.Sandbox(BOX)
    cells = drawn_cells(place)
    if a.cells:
        want = {s.upper() for s in a.cells}
        cells = [(c, r) for c, r in cells if name(c, r) in want]
    root = os.path.join(BOX, 'views', 'cells')
    t0 = time.time()
    for c, r in cells:
        for line in cut(place, c, r, root):
            print(f'{name(c, r)}: not available: {line}', file=sys.stderr)
    print(f'{len(cells)} cells in {root} ({time.time() - t0:.0f} s): {", ".join(name(c, r) for c, r in cells)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
