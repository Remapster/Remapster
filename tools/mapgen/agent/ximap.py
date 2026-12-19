"""Cropped pictures of one map, for every agent of the pipeline and for people (SPEC 26).

    ximap crop <zone> <map> <top-left> <bottom-right> [--zoom 1..16] [--gridlines] [--ruler] --maps KEY,KEY,...
    ximap types [<zone> <map>]

A corner is a point in px of the 2048 px map ("1200,640"), a map cell ("H-8") or a sub-cell ("H-8/b3": columns a-d from
west to east, rows 1-4 from north to south). A cell as the first corner means its top-left corner, as the second its
bottom-right one, so "H-8 H-8" is the whole cell. The two may mix. A box may run past the map; that part is dark grey.
The map is its number in the zone, `1` or `map1`.

At --zoom 1 one image pixel is one px of the map; --zoom N (any whole number from 1 to 16) gives N times as many each way. Vector maps are drawn at the
zoomed size, pictures are read from their sharpest file and resampled once. --maps takes the keys `ximap types` lists.
A key with layers takes one after a colon (texture:upper), `all` for each of them, or `merged` outside a sandbox.

Each type becomes one PNG; all have the same box and size, so a pixel is the same place in each. Several types also
give one sheet with a labelled, ruled panel for each. --gridlines draws the map's cells and their 4 x 4 sub-cells with
their names, --ruler puts a ruler in px of the map round each single picture.

Exit codes: 0 all drawn; 2 wrong arguments, nothing drawn; 3 some types not available, the others drawn; 4 none of them
available. (1 is a crash: a bug to report.)

The file works in two places. Beside a sandbox's frame.json it reads only that folder. In the repository
(tools/mapgen/agent/) it reads zones/ and the work root; only there is the layer `merged`, and `roles` only there and in
the reviewer's sandbox. No type reads
the old hand-drawn maps. Needs numpy and Pillow, rsvg-convert for the vector types, and in the repository also shapely,
scipy and lxml.
"""
import argparse
import copy
import functools
import glob
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
import threading
import time
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field

sys.dont_write_bytecode = True                    # no __pycache__ in the sandbox
import numpy as np                                # noqa: E402
from PIL import Image, ImageDraw, ImageFont       # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
IN_REPO = (HERE == os.path.join(REPO, 'tools', 'mapgen', 'agent')
           and os.path.exists(os.path.join(REPO, 'tools', 'mapgen', 'bundle.py')))

OK, WRONG, SOME_MISSING, ALL_MISSING = 0, 2, 3, 4
SIZE = 2048                       # px across the map: every position here is in these
CELL, ORIGIN, CELLS, SUB = 128, 64, 15, 4       # the map's grid in px: cell side, first line, cells a side, sub-cells
ZOOMS = tuple(range(1, 17))         # any whole zoom from 1 to 16
MAX_SIDE = 4096                   # px a side of a picture or sheet
STEP = 1.0                        # yalm between neighbouring pixels that `steps` marks
ABOVE_BY = 1.0                    # yalm over the highest walkable floor before a height turns white
WORKERS = 3                       # types drawn at once: each may hold a decoded 8192 px picture (270 MB)

WHITE, OFF_MAP, NO_HEIGHT = (255, 255, 255), (58, 60, 68), (150, 150, 150)
PURPLE, RED, BLUE, STEP_BLUE, WATER = (128, 0, 190), '#e00000', '#0046d2', (40, 90, 230), (95, 150, 205)
MAGENTA = '#e020c0'
# Blue (low) to red (high), Google's Turbo: the hue tells levels a yalm or two apart.
TURBO = np.array([(48, 18, 59), (70, 98, 215), (53, 171, 248), (27, 229, 181), (116, 254, 93), (202, 239, 51),
                  (251, 185, 56), (245, 105, 24), (202, 42, 4), (122, 4, 3)], float)
SVG, XLINK = 'http://www.w3.org/2000/svg', 'http://www.w3.org/1999/xlink'
# the layers from bottom to top, as they lie on the finished map (floor-L<k> is `floor`)
STACK = ['water', 'floor', 'context', 'interiors', 'buildings', 'walls', 'walls-hidden', 'stairs', 'landmarks', 'doors',
         'decorations']
LINES = ('interiors', 'buildings', 'walls', 'walls-hidden')       # the floorplan's lines, for the overlays


class Wrong(Exception):
    """The command cannot be run as it was given."""


class Missing(Exception):
    """Data a type needs is not there: what, and the step that makes it."""

    def __init__(self, what, step):
        super().__init__(f'{what}; made by {step}' if step else what)


# ---- corners and cells -----------------------------------------------------------------------------------------------

def corner(text, last):
    """(x, y) in px of a corner; `last` for the bottom-right one."""
    m = re.fullmatch(r'\s*(-?\d+(?:\.\d+)?)\s*,\s*(-?\d+(?:\.\d+)?)\s*', text)
    if m:
        return tuple(int((math.ceil if last else math.floor)(float(v))) for v in m.groups())
    m = re.fullmatch(r'\s*([A-Oa-o])-?(\d{1,2})(?:/([a-dA-D])([1-4]))?\s*', text)
    if not m or not 1 <= int(m.group(2)) <= CELLS:
        raise Wrong(f'{text!r} is no corner: give px such as 1200,640, a cell from A-1 to O-{CELLS} such as H-8, or a '
                    'sub-cell from a1 to d4 such as H-8/b3')
    x, y = ORIGIN + (ord(m.group(1).upper()) - 65) * CELL, ORIGIN + (int(m.group(2)) - 1) * CELL
    side = CELL
    if m.group(3):
        side = CELL // SUB
        x, y = x + (ord(m.group(3).lower()) - 97) * side, y + (int(m.group(4)) - 1) * side
    return (x + side, y + side) if last else (x, y)


NUMBER = r'\s*-?\d+(?:\.\d+)?\s*'


def two_corners(words):
    """The two corners among the command's words. PowerShell hands an unquoted 1200,640 to a program as two words,
    1200 and 640, so two bare numbers in a row are one corner."""
    out, i = [], 0
    while i < len(words):
        if i + 1 < len(words) and re.fullmatch(NUMBER, words[i]) and re.fullmatch(NUMBER, words[i + 1]):
            out.append(f'{words[i].strip()},{words[i + 1].strip()}')
            i += 2
        else:
            out.append(words[i])
            i += 1
    if len(out) != 2:
        raise Wrong(f'give two corners, top-left and bottom-right, not {" ".join(words)!r}; in PowerShell put quotes '
                    "round a corner in px: '1200,640'")
    return out


def parse_box(first, second):
    """(x0, y0, x1, y1) in px of two corners."""
    box = corner(first, False) + corner(second, True)
    x0, y0, x1, y1 = box
    if x1 <= x0 or y1 <= y0:
        raise Wrong(f'the second corner must lie right of and below the first: {first} to {second} is ({x0}, {y0}) to '
                    f'({x1}, {y1})')
    if x0 >= SIZE or y0 >= SIZE or x1 <= 0 or y1 <= 0:
        raise Wrong(f'({x0}, {y0}) to ({x1}, {y1}) lies outside the map, which is 0,0 to {SIZE},{SIZE}')
    return box


def check_size(box, zoom):
    side = max(box[2] - box[0], box[3] - box[1])
    if side * zoom <= MAX_SIDE:
        return
    fits = [z for z in ZOOMS if side * z <= MAX_SIDE]
    most = MAX_SIDE // zoom
    raise Wrong(f'{side} px at zoom {zoom} is {side * zoom} px; the limit is {MAX_SIDE}. '
                + (f'This box fits up to --zoom {fits[-1]}; ' if fits else '')
                + f'--zoom {zoom} takes a box of up to {most} x {most} px ({most / CELL:g} cells a side)')


# ---- paths, the same on Windows and POSIX ---------------------------------------------------------------------------

def real(path, pm=os.path):
    """A path as the system finds it: links, junctions and 8.3 short names resolved, without Windows' `\\\\?\\`
    prefix. `pm` is the path module (ntpath in the tests)."""
    p = pm.realpath(path)
    if p.startswith('\\\\?\\UNC\\'):
        p = '\\\\' + p[8:]
    elif p.startswith('\\\\?\\'):
        p = p[4:]
    return p


def within(path, root, pm=os.path):
    """Whether `path` lies in the folder `root` (or is it), compared as the system compares names: case-blind on
    Windows. A path on another drive is outside."""
    a, b = pm.normcase(real(path, pm)), pm.normcase(real(root, pm))
    try:
        return pm.commonpath([a, b]) == b
    except ValueError:                            # another drive, or one path relative and one absolute
        return False


def rel_in(path, root, pm=os.path):
    """`path` relative to `root` with / between names, or None when it lies outside."""
    if not within(path, root, pm):
        return None
    rel = pm.relpath(real(path, pm), real(root, pm))
    return '.' if rel == pm.curdir else rel.replace(pm.sep, '/')


def same(a, b, pm=os.path):
    """Whether two paths name one file or folder."""
    return pm.normcase(real(a, pm)) == pm.normcase(real(b, pm))


def show_from(path, base, pm=os.path):
    """A path as people read it: relative to `base` when it lies there, else in full."""
    rel = rel_in(path, base, pm)
    return path if rel is None else rel.replace('/', pm.sep)


def safe_output():
    """Never crash on a character the console cannot show (a Windows console in cp1252 or cp437): write it escaped.
    The encoding itself stays the console's, so what it can show reads as it should."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors='backslashreplace')
        except (AttributeError, ValueError):     # replaced by something without reconfigure, or closed
            pass


# ---- where the files are ---------------------------------------------------------------------------------------------

REPLAY = "the surveyor's replay, `mapgen extract build {map}`"
STEPS = {'texturemap': REPLAY, 'heightmap': REPLAY, 'water': REPLAY + ' (none where no water shows)',
         'walls.svg': REPLAY,
         'gamemap': '`mapgen refs {map}`', 'drawing.svg': 'the cartographer', 'decor.svg': 'the decorator',
         'map.svg': '`mapgen compose {map}`', 'trim.json': 'the surveyor',
         'reach.npz': '`mapgen bake {map}` and `mapgen reach {map}`'}


class Place:
    """The files of one map. `svgs`: for each vector map the paths it may be at, the first that exists counts."""
    sandbox = False

    def step(self, name):
        return STEPS[name].format(map=self.key)

    def show(self, path):
        return show_from(path, self.base)

    def svg(self, name):
        """The path of a vector map or Missing."""
        return self.svg_all(name)[0]

    def svg_all(self, name):
        """The paths a vector map is at, best first, or Missing."""
        found = [self.inside(p) for p in self.svgs[name] if os.path.exists(p)]
        if not found:
            raise Missing(f'no {self.show(self.svgs[name][0])}', self.step(name))
        return found

    def inside(self, path):
        return path

    def raster(self, name):
        """The folder that holds a picture (its sidecar `<name>.json`) or Missing."""
        for d in self.folders(name):
            if os.path.exists(os.path.join(d, f'{name}.json')):
                return d
        raise Missing(f'no {self.show(os.path.join(self.folders(name)[0], name))}.webp', self.step(name.split('.')[0]))

    def layers(self, kind):
        """The layers `kind` (texturemap, heightmap) has, the one that shows the most floor first; Missing for none."""
        for d in self.folders(f'{kind}.'):
            names = [os.path.basename(p)[len(kind) + 1:-5] for p in glob.glob(os.path.join(glob.escape(d), f'{kind}.*.json'))]
            names = [n for n in names if n != 'full']
            if names:
                return sorted(names, key=lambda n: (-self._floor(n), n))
        raise Missing(f'no {self.show(os.path.join(self.folders(f"{kind}.")[0], kind))}.<layer>.webp', self.step(kind))

    def _floor(self, layer):
        try:
            return ((self.side(f'heightmap.{layer}').get('coverage')) or {}).get('target_u2', 0)
        except Missing:
            return 0

    def side(self, name):
        with open(os.path.join(self.raster(name), f'{name}.json'), encoding='utf-8') as fh:
            return json.load(fh)

    def warnings(self, paths):
        return []


def when(path):
    return time.strftime('%Y-%m-%d %H:%M', time.localtime(os.path.getmtime(path)))


class Sandbox(Place):
    """An agent's folder: this file's own. Nothing outside it is opened."""
    sandbox = True

    def __init__(self, folder=HERE):
        self.base = folder
        frame = os.path.join(folder, 'frame.json')
        if not os.path.exists(frame):
            raise Wrong(f'{folder} is neither a sandbox (no frame.json) nor the repository')
        with open(frame, encoding='utf-8') as fh:
            self.key = str(json.load(fh)['map'])
        zone, _, n = self.key.partition('_')
        self.zone, self.n = int(zone), int(n or 1)
        here = functools.partial(os.path.join, folder)
        self.svgs = {'drawing.svg': [here('out', 'drawing.svg'), here('drawing.svg')],
                     'decor.svg': [here('out', 'decor.svg'), here('decor.svg')],
                     # a drawing role's last preview; the reviewer's sandbox holds the composed map and its roles.svg
                     'map.svg': [here('preview', 'map.svg'), here('map.svg')], 'roles.svg': [here('roles.svg')],
                     'walls.svg': [here('walls.svg')]}
        self.css, self.stencils = here('style', 'tokens.css'), here('style', 'stencils', 'stencils.svg')
        self.out = here('views')

    def folders(self, name):
        return [self.base]

    def step(self, name):
        if name == 'map.svg':
            return f'`mapgen compose {self.key} --preview`'
        if name == 'roles.svg':
            return 'agent-in, in the reviewer\'s sandbox only'
        if name == 'water':
            return 'the surveyor; only the decorator gets it, and only where water shows'
        if name == 'walls.svg':
            return 'the surveyor\'s replay; only the cartographer gets it'
        return super().step(name)

    def inside(self, path):
        if not within(path, self.base):
            raise Wrong(f'{self.show(path)} leads out of this folder')
        return path

    def raster(self, name):
        """As for any place, and the sidecar and every file it names must lie in the folder too."""
        d = super().raster(name)
        side = self.inside(os.path.join(d, f'{name}.json'))
        with open(side, encoding='utf-8') as fh:
            tiles = json.load(fh).get('tiles') or [{'file': f'{name}.webp'}]
        for t in tiles:
            self.inside(os.path.join(d, t['file']))
        return d

    def stamp(self, path):
        """Where a file in the sandbox came from: agent-in placed it, or the agent wrote it."""
        rel = rel_in(path, self.base) or path
        if rel in self.placed():
            return f'placed by agent-in {when(os.path.join(self.base, "MANIFEST.txt"))}'
        return f'the agent\'s own, {when(path)}'

    @functools.lru_cache(maxsize=None)
    def placed(self):
        p = os.path.join(self.base, 'MANIFEST.txt')
        if not os.path.exists(p):
            return set()
        with open(p, encoding='utf-8') as fh:
            return {line.split()[2] for line in fh if line.strip() and not line.startswith('#')}

    def role(self):
        p = os.path.join(self.base, 'MANIFEST.txt')
        if os.path.exists(p):
            with open(p, encoding='utf-8') as fh:
                for line in fh:
                    if line.startswith('# role: '):
                        return line.split()[2]
        return None

    def make_preview(self):
        """Run `mapgen compose --preview` for this sandbox's role when `map` is asked for and there is no preview
        yet: through the repository's `mg` wrapper (REMAPSTER_REPO, which the sandbox's `xi` sets). It counts as one
        of the round's previews. Returns a line on what happened."""
        repo = os.environ.get('REMAPSTER_REPO')
        mg = os.path.join(repo, 'mg.cmd' if os.name == 'nt' else 'mg') if repo else None
        if not mg or not os.path.exists(mg):
            return (f'no preview yet; run `mapgen compose {self.key} --preview`, or ximap through the sandbox\'s `xi`, '
                    'which runs it for you')
        role = self.role()
        args = [mg, 'compose', self.key, '--preview', '--role', role] + (['--no-labels'] if role == 'cartographer'
                                                                       else [])
        r = subprocess.run(args, capture_output=True, text=True, cwd=repo, stdin=subprocess.DEVNULL)
        for line in (r.stdout + r.stderr).splitlines():
            print(f'compose --preview: {line}', file=sys.stderr)
        return (f'no preview yet: ran `mapgen compose {self.key} --preview` for it (one of this round\'s previews)'
                if r.returncode == 0 else f'no preview yet, and `mapgen compose {self.key} --preview` failed')

    def check_out(self, folder):
        if not any(within(folder, os.path.join(self.base, d)) for d in ('views', 'scratch')):
            raise Wrong(f'--out {folder}: in a sandbox pictures go in views/ or scratch/')


class Repository(Place):
    """The repository's zones/ and the work root."""

    def __init__(self, zone, n, source='run', repo=REPO):
        if repo not in sys.path:
            sys.path.insert(0, repo)
        try:
            from tools.mapgen.bundle import Bundle
            from tools.mapgen import ximap_repo
        except ModuleNotFoundError as e:
            if e.name.split('.')[0] == 'tools':
                raise
            raise Wrong(f'no Python package {e.name}: run it as docs/mapgen/SPEC.md section 26 says') from None
        self.more = ximap_repo
        self.zone, self.n, self.key = zone, n, f'{zone}_{n}' if n > 1 else str(zone)
        self.base = repo
        b = self.bundle = Bundle(self.key, repo)
        if not any(os.path.isdir(d) for d in (b.zone, b.cache, b.root)):
            raise Wrong(f'nothing here for zone {zone} map {n}: no {b.zone}, {b.cache} or {b.root}')
        at = os.path.join
        self.source = source
        self.svgs = {name: [at(b.zone, name)] for name in ('drawing.svg', 'decor.svg', 'map.svg', 'labels.json')}
        self.svgs['walls.svg'] = [at(b.extract, 'walls.svg')]
        if source == 'run':                       # the run's newest work, then what agent-in placed, then zones/
            for name, box in (('drawing.svg', 'agent-in'), ('decor.svg', 'decor-in'), ('labels.json', 'decor-in')):
                self.svgs[name] = [at(b.root, box, 'out', name), at(b.root, box, name), at(b.zone, name)]
            self.svgs['map.svg'] = [at(b.root, box, 'preview', 'map.svg') for box in ('decor-in', 'agent-in')] + [
                at(b.zone, 'map.svg')]
        self.css, self.stencils = at(repo, 'docs/style/tokens.css'), at(repo, 'assets/stencils/stencils.svg')
        self.out = at(b.root, 'views')

    def stamp(self, path):
        return self.more.stamp(self, path)

    def warnings(self, paths):
        return self.more.warnings(self, paths)

    def folders(self, name):
        b = self.bundle
        if name == 'gamemap':
            return [b.cache]
        if name == 'water':
            return [b.extract]
        if glob.glob(os.path.join(glob.escape(b.extract), 'heightmap.*.json')):
            return [b.extract]                    # the layers of trim.json replace the level maps, as in a sandbox
        return [b.extract, b.zone if name.startswith('heightmap.') else b.cache]

    def check_out(self, folder):
        """Pictures of the game's data never land where git could pick them up."""
        d = os.path.abspath(folder)
        while not os.path.isdir(d):
            d = os.path.dirname(d)
        try:
            r = subprocess.run(['git', '-C', d, 'check-ignore', '-q', os.path.join(os.path.abspath(folder), 'x.png')],
                               capture_output=True, stdin=subprocess.DEVNULL)
        except OSError:                           # no git on this machine
            return
        if r.returncode == 1:
            raise Wrong(f'--out {folder}: git does not ignore it, and these pictures hold the game\'s data; use build/ '
                        'or the work root')


# ---- pictures ------------------------------------------------------------------------------------------------------

def read_window(folder, name, x, y, w, h, side=None):
    """Pixels [y:y+h, x:x+w] of a picture (tiled or not), RGBA; outside it they are transparent."""
    out = np.zeros((h, w, 4), np.uint8)
    for part, x0, y0 in _parts(folder, name, x, y, w, h, side):
        out[y0 - y:y0 - y + part.height, x0 - x:x0 - x + part.width] = np.asarray(part)
    return out


def _parts(folder, name, x, y, w, h, side=None):
    """(RGBA picture, its x, its y) of each file's share of a window; one file is decoded at a time."""
    if side is None:
        with open(os.path.join(folder, f'{name}.json'), encoding='utf-8') as fh:
            side = json.load(fh)
    cols, rows = side['size']
    for t in side['tiles'] or [{'file': f'{name}.webp', 'x': 0, 'y': 0, 'w': cols, 'h': rows}]:
        x0, y0 = max(x, t['x']), max(y, t['y'])
        x1, y1 = min(x + w, t['x'] + t['w']), min(y + h, t['y'] + t['h'])
        if x0 < x1 and y0 < y1:
            with Image.open(os.path.join(folder, t['file'])) as im:
                yield im.crop((x0 - t['x'], y0 - t['y'], x1 - t['x'], y1 - t['y'])).convert('RGBA'), x0, y0


def sample(folder, name, side, box, size, shift=(0, 0), nearest=False, smooth=False):
    """The box of a picture at `size`, RGBA, taken at (x + dx, y + dy) and resampled once from its own pixels:
    shrunk by averaging, enlarged with its pixels kept square (`nearest`), or blurred (`smooth`)."""
    k = side['size'][0] / SIZE
    x0, y0, x1, y1 = ((v + shift[i % 2]) * k for i, v in enumerate(box))
    r = (x1 - x0) / size[0]                                       # source pixels per image pixel
    if r >= 1 and r == int(r) and x0 % r == 0 == y0 % r and all(t['x'] % r == 0 == t['y'] % r for t in side['tiles'] or []):
        r, x0, y0 = int(r), int(x0), int(y0)                      # whole blocks: file by file, so any size of map fits
        out = Image.new('RGBA', size)
        for part, px, py in _parts(folder, name, x0, y0, size[0] * r, size[1] * r, side):
            if nearest:
                part = Image.fromarray(np.asarray(part)[r // 2::r, r // 2::r])
            elif r > 1:
                part = part.reduce(r)
            out.paste(part, ((px - x0) // r, (py - y0) // r))
        return out
    pad = 4 * max(1, math.ceil(r))
    a, b = math.floor(x0) - pad, math.floor(y0) - pad
    arr = read_window(folder, name, a, b, math.ceil(x1) + pad - a, math.ceil(y1) + pad - b, side)
    how = Image.NEAREST if nearest else Image.LANCZOS if r > 1 else Image.BICUBIC if smooth else Image.NEAREST
    return Image.fromarray(arr).resize(size, how, box=(x0 - a, y0 - b, x1 - a, y1 - b))


def height_rgb(h, lo, hi):
    """Heights as colours: blue at lo to red at hi, white more than ABOVE_BY over hi, grey where there is none."""
    t = np.clip((np.nan_to_num(h, nan=lo) - lo) / max(hi - lo, 1e-6), 0, 1) * (len(TURBO) - 1)
    i = np.minimum(t.astype(int), len(TURBO) - 2)
    out = np.rint(TURBO[i] + (TURBO[i + 1] - TURBO[i]) * (t - i)[..., None]).astype(np.uint8)
    with np.errstate(invalid='ignore'):
        out[h > hi + ABOVE_BY] = WHITE
    out[~np.isfinite(h)] = NO_HEIGHT
    return out


def height_key(lo, hi):
    """The height colours with their yalms."""
    w, h, pad = 84, 300, 8
    bar = h - 60
    key = Image.new('RGB', (w, h), WHITE)
    d = ImageDraw.Draw(key)
    d.rectangle((0, 0, w - 1, h - 1), outline=(0, 0, 0))
    d.text((w / 2, 14), 'yalm', fill=(0, 0, 0), font=font(15), anchor='mm')
    ramp = np.linspace(hi, lo, bar, dtype=np.float32)[:, None].repeat(20, 1)
    key.paste(Image.fromarray(height_rgb(ramp, lo, hi)), (pad, 30))
    step = next((s for s in (1, 2, 5, 10, 20, 50, 100, 200) if (hi - lo) / s <= 9), 500)
    for t in np.arange(math.ceil(lo / step) * step, hi + 1e-6, step):
        y = 30 + (hi - t) / max(hi - lo, 1e-6) * (bar - 1)
        d.line((pad + 20, y, pad + 26, y), fill=(0, 0, 0))
        d.text((pad + 30, y), f'{t + 0.0:g}', fill=(0, 0, 0), font=font(15), anchor='lm')
    d.text((w / 2, h - 15), 'white: over', fill=(0, 0, 0), font=font(13), anchor='mm')
    return key


# ---- vector maps ---------------------------------------------------------------------------------------------------

def viewport(text, box, size):
    """An SVG document that shows the px box of the map at `size`: its root with another viewBox."""
    m = re.search(r'<svg\b[^>]*>', text)
    vb = re.search(r'\bviewBox\s*=\s*["\']([^"\']*)["\']', m.group(0)) if m else None
    if not vb:
        raise Missing('the file has no <svg> with a viewBox', None)
    k = float(re.split(r'[\s,]+', vb.group(1).strip())[2]) / SIZE
    root = re.sub(r'\s(?:viewBox|width|height|preserveAspectRatio)\s*=\s*(?:"[^"]*"|\'[^\']*\')', '', m.group(0))
    x0, y0, x1, y1 = (v * k for v in box)
    root = root[:4] + (f' width="{size[0]}" height="{size[1]}" viewBox="{x0:g} {y0:g} {x1 - x0:g} {y1 - y0:g}"') + root[4:]
    return text[:m.start()] + root + text[m.end():]


TEMP_KW = {'ignore_cleanup_errors': True} if sys.version_info >= (3, 10) else {}   # a virus scanner may hold a file


def rsvg(text, size):
    """An SVG document as an RGBA picture."""
    if not shutil.which('rsvg-convert'):
        raise Missing('no rsvg-convert on this machine', 'installing librsvg (docs/mapgen/INSTALL.md)')
    # Each file is closed before rsvg-convert opens it, and the picture is read in full before the folder goes, as
    # Windows will not delete an open file. The paths are the system's own (C:\...), which MSYS2's native
    # rsvg-convert takes as they are.
    with tempfile.TemporaryDirectory(**TEMP_KW) as d:
        a, b = os.path.join(d, 'c.svg'), os.path.join(d, 'c.png')
        with open(a, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text)
        subprocess.run([shutil.which('rsvg-convert'), '-w', str(size[0]), '-h', str(size[1]), a, '-o', b], check=True,
                       stdin=subprocess.DEVNULL)
        with Image.open(b) as im:
            im.load()
            return im.convert('RGBA')


def pieces(root):
    """[(layer, element)] of a drawing.svg or decor.svg, bottom to top as on the finished map, in both layouts: one
    group per area in px (SPEC 25), or one group per layer in a 512 viewBox."""
    found = []
    by_area = viewbox(root) == SIZE
    for g in root.findall(f'{{{SVG}}}g'):
        for el in g:
            if not isinstance(el.tag, str) or el.tag in (f'{{{SVG}}}desc', f'{{{SVG}}}title'):
                continue
            layer = g.get('id', '')
            if by_area:
                floor = el.get('id', '').startswith('floor-') or 'rm-f-floor' in el.get('class', '')
                layer = el.get('data-layer') or ('floor-L0' if floor else 'walls')
            level = int(layer[7:]) if re.fullmatch(r'floor-L\d+', layer) else 0
            layer = 'floor' if layer.startswith('floor-') else layer
            found.append((STACK.index(layer) if layer in STACK else len(STACK), level, len(found), layer, el))
    return [(layer, el) for *_, layer, el in sorted(found, key=lambda p: p[:3])]


def viewbox(root):
    v = re.split(r'[\s,]+', root.get('viewBox', '').strip())
    return float(v[2]) if len(v) == 4 else 0.0


def bare(el):
    """A copy of an element with its colours, widths and classes taken off, so it takes its group's."""
    el = copy.deepcopy(el)
    for e in el.iter():
        for k in ('class', 'style', 'fill', 'stroke', 'stroke-width', 'stroke-dasharray', 'opacity'):
            e.attrib.pop(k, None)
    return el


class Svg:
    """A drawing.svg or decor.svg as read: its pieces, and groups of them in another style."""

    def __init__(self, path, shown):
        try:
            root = ET.parse(path).getroot()
        except ET.ParseError as e:
            raise Missing(f'{shown} does not parse ({e})', 'fixing that file') from None
        self.units, self.pieces = viewbox(root), pieces(root)
        if not self.units:
            raise Missing(f'{shown} has no viewBox', 'fixing that file')
        if not self.pieces:
            raise Missing(f'nothing is drawn in {shown} yet', None)

    def styled(self):
        """The pieces in their own style; `compose` dashes the hidden walls, so they are dashed here too."""
        u = self.units / SIZE
        out = []
        for layer, el in self.pieces:
            if layer == 'walls-hidden':
                g = ET.Element(f'{{{SVG}}}g', {'stroke-dasharray': f'{4 * u:g} {6 * u:g}', 'stroke-opacity': '0.8'})
                g.append(el)
                el = g
            out.append(el)
        return out

    def lines(self, colour, width, layers=None, stencils=None):
        """The outlines of the pieces on `layers` (default all) in one colour, `width` px of the map wide; rooms are
        thinner, hidden walls dashed. `stencils`: the filter that turns a symbol into that colour."""
        u = self.units / SIZE
        out = []
        for layer, el in self.pieces:
            if layers and layer not in layers:
                continue
            w = width * u * (0.7 if layer == 'interiors' else 1)
            style = {'fill': 'none', 'stroke': colour, 'stroke-width': f'{w:g}', 'stroke-linejoin': 'round'}
            if layer == 'walls-hidden':
                style['stroke-dasharray'] = f'{3 * w:g} {2 * w:g}'
            if any(e.tag == f'{{{SVG}}}use' for e in el.iter()):
                style = {'filter': f'url(#{stencils})'} if stencils else {}
            g = ET.Element(f'{{{SVG}}}g', style)
            g.append(bare(el))
            out.append(g)
        return out


BLUE_INK = ('<filter id="blue-ink" color-interpolation-filters="sRGB"><feColorMatrix values="0 0 0 0 0 0 0 0 0 0.27 '
            '0 0 0 0 0.82 -0.4 -0.4 -0.4 1.2 0"/></filter>')


# ---- one command's view of the map -------------------------------------------------------------------------------------

@dataclass
class Picture:
    """A type drawn over the box. `note`: what its colours mean; `key`: a legend for a corner, where `empty` has
    nothing to hide."""
    img: Image.Image
    note: str = ''
    key: Image.Image = None
    empty: np.ndarray = None


@dataclass
class View:
    """A box of one map at a zoom: what the renderers draw from."""
    place: Place
    box: tuple
    zoom: int
    used: dict = field(default_factory=dict)      # vector map -> the file it was read from
    notes: list = field(default_factory=list)
    sources: dict = field(default_factory=dict)   # type -> [the files it was drawn from]
    late: dict = field(default_factory=dict)      # file -> [why it is out of date]
    _here: threading.local = field(default_factory=threading.local)
    _made: dict = field(default_factory=dict)
    _lock: threading.Lock = field(default_factory=threading.Lock)

    def __post_init__(self):
        x0, y0, x1, y1 = self.box
        self.size = ((x1 - x0) * self.zoom, (y1 - y0) * self.zoom)
        self.width = (2 if self.zoom < 4 else 3 if self.zoom < 8 else 4) / self.zoom      # an overlay's line, px of the map

    def use(self, path):
        """Note a file the type being drawn on this thread reads."""
        found = self.sources.setdefault(getattr(self._here, 'label', ''), [])
        if path not in found:
            found.append(path)
        return path

    def once(self, key, make):
        """make(), shared by the types of one command that need the same thing."""
        with self._lock:
            lock, box = self._made.setdefault(key, (threading.Lock(), []))
        with lock:
            if not box:
                box.append(make())
        return box[0]

    def picture(self, name, shift=(0, 0), nearest=False, smooth=False):
        """A raster over the box, RGBA."""
        folder = self.place.raster(name)
        self.use(os.path.join(folder, f'{name}.webp'))
        return self.once((name, shift, nearest, smooth), lambda: sample(folder, name, self.place.side(name), self.box,
                                                                        self.size, shift, nearest, smooth))

    def paint(self, rgba, under=WHITE):
        out = Image.new('RGB', self.size, under)
        out.paste(rgba, mask=rgba.getchannel('A'))
        return out

    def heights(self, layer):
        """The layer's heights in yalm over the box, NaN where it shows nothing."""
        if layer == 'merged':
            return self.merged()[0]
        return yalms(np.asarray(self.picture(f'heightmap.{layer}', nearest=True)), self.place.side(f'heightmap.{layer}'))

    def merged(self):
        """(heights, per layer the mask of where it shows): each place from the layer whose own floor is highest."""
        return self.once('merged', lambda: self.place.more.merged(self))

    def texture(self, layer):
        if layer != 'merged':
            return self.paint(self.picture(f'texturemap.{layer}'))
        out = None
        for name, mask in self.merged()[1].items():
            img = self.texture(name)
            if out is None:
                out = img
            elif mask.any():
                out.paste(img, mask=Image.fromarray(np.uint8(mask) * 255))
        return out

    def floor_range(self):
        """(lowest, highest) walkable floor of all layers in yalm: one scale for every height picture."""
        spans = []
        for n in self.place.layers('heightmap'):
            side = self.place.side(f'heightmap.{n}')
            spans.append((side.get('range') or {}).get('floor') or (side['height']['min'], side['height']['max']))
        return min(s[0] for s in spans), max(s[1] for s in spans)

    def original(self):
        """(the game's own map lined up with the data, what to know about its place)."""
        sh = self.place.side('gamemap').get('shift')
        shift = tuple(sh['px_2048']) if sh else (0, 0)
        img = self.paint(self.picture('gamemap', shift, smooth=True))     # 512 px: blurred, as the owner chose
        off_map(img, self.box, self.zoom, (-shift[0], -shift[1], SIZE - shift[0], SIZE - shift[1]))
        return img, (f'moved by ({-shift[0]:g}, {-shift[1]:g}) px to fit the data' if sh else
                     'no shift stands out: it may lie off the data')

    def svg(self, name):
        """The first file of a vector map with something drawn in it (a prepared file is empty)."""
        def first():
            paths = self.place.svg_all(name)
            for i, path in enumerate(paths):
                try:
                    return path, Svg(path, self.place.show(path))
                except Missing:
                    if i == len(paths) - 1 or not empty(path):
                        raise
        path, svg = self.once(name, first)
        self.used[name] = self.use(path)
        return svg

    def document(self, svg, parts, size=None):
        """The elements `parts` of an Svg drawn over the box, RGBA, with the style guide's classes and stencils."""
        ET.register_namespace('', SVG)
        ET.register_namespace('xlink', XLINK)
        body = ''.join(ET.tostring(e, encoding='unicode') for e in parts)
        text = (f'<svg xmlns="{SVG}" xmlns:xlink="{XLINK}" viewBox="0 0 {svg.units:g} {svg.units:g}"><style>'
                f'{css(self.place.css)}</style><defs>{BLUE_INK}{symbols(self.place.stencils)}</defs>{body}</svg>')
        return rsvg(viewport(text, self.box, self.size), self.size)

    def over(self, img, name, colour, layers=None):
        """`img` with the lines of a vector map on top."""
        svg = self.svg(name)
        top = self.document(svg, svg.lines(colour, self.width, layers, 'blue-ink'))
        img = img.copy()
        img.paste(top, mask=top.getchannel('A'))
        return img


def empty(path):
    """A drawing.svg or decor.svg that parses and holds nothing: as agent-in prepares it."""
    try:
        return not pieces(ET.parse(path).getroot())
    except ET.ParseError:
        return False


def yalms(rgba, side):
    h = side['height']
    out = (h['min'] + rgba[..., 0].astype(np.float32) / 255 * (h['max'] - h['min'])).astype(np.float32)
    out[rgba[..., 3] == 0] = np.nan
    return out


@functools.lru_cache(maxsize=None)
def css(path):
    """tokens.css; a sandbox's has only the px strokes (rm-s-*), so the map-unit ones of older drawings are made."""
    with open(path, encoding='utf-8') as fh:
        text = fh.read()
    if '.rm-m-' not in text:
        def quarter(m):
            return m.group(1) + ' '.join(f'{float(v) / 4:g}' for v in m.group(2).split())
        for name, body in re.findall(r'\.rm-s-([\w-]+)(\{[^}]*\})', text):
            text += f'\n.rm-m-{name}' + re.sub(r'(stroke-(?:width|dasharray):)([\d. ]+)', quarter, body)
    return text


@functools.lru_cache(maxsize=None)
def symbols(path):
    if not os.path.exists(path):
        return ''
    with open(path, encoding='utf-8') as fh:
        found = ''.join(re.findall(r'<symbol\b.*?</symbol>', fh.read(), re.S))
    return re.sub(r'\s(rm|inkscape|sodipodi):[\w-]+="[^"]*"', '', found)


def off_map(img, box, zoom, inside=(0, 0, SIZE, SIZE)):
    """Dark grey where the box runs past `inside`."""
    x0, y0, x1, y1 = box
    a, b, c, d = inside
    w, h = img.size
    for x in ((x0, y0, min(a, x1), y1), (max(c, x0), y0, x1, y1), (x0, y0, x1, min(b, y1)), (x0, max(d, y0), x1, y1)):
        if x[0] < x[2] and x[1] < x[3]:
            r = [int(round((v - o) * zoom)) for v, o in zip(x, (x0, y0, x0, y0))]
            img.paste(OFF_MAP, (max(r[0], 0), max(r[1], 0), min(r[2], w), min(r[3], h)))


# ---- the types -------------------------------------------------------------------------------------------------------

def draw_map(v, _):
    path = v.use(v.place.svg('map.svg'))
    v.used['map.svg'] = path
    with open(path, encoding='utf-8') as fh:
        text = fh.read()
    return Picture(v.paint(rsvg(viewport(text, v.box, v.size), v.size)))


def draw_floorplan(v, _):
    svg = v.svg('drawing.svg')
    return Picture(v.paint(v.document(svg, svg.styled()), paper(v)))


def draw_decor(v, _):
    plan, decor = v.svg('drawing.svg'), v.svg('decor.svg')
    img = v.paint(v.document(plan, plan.styled()), paper(v))
    img = Image.blend(img, Image.new('RGB', v.size, WHITE), 0.55)
    top = v.document(decor, decor.styled())
    img.paste(top, mask=top.getchannel('A'))
    return Picture(img, 'the floorplan faded')


def paper(v):
    m = re.search(r'\.rm-f-paper\{fill:#(\w{6})', css(v.place.css))
    return tuple(int(m.group(1)[i:i + 2], 16) for i in (0, 2, 4)) if m else WHITE


def draw_texture(v, layer):
    return Picture(v.texture(layer))


def height_picture(v, img, h, note=''):
    lo, hi = v.floor_range()
    return Picture(img, f'blue {lo:.1f} to red {hi:.1f} yalm, white above, grey nothing' + note, height_key(lo, hi),
                   ~np.isfinite(h))


def draw_height(v, layer):
    h = v.heights(layer)
    return height_picture(v, Image.fromarray(height_rgb(h, *v.floor_range())), h)


def draw_height_overlay(v, layer):
    h = v.heights(layer)
    img = v.over(Image.fromarray(height_rgb(h, *v.floor_range())), 'drawing.svg', RED, LINES)
    return height_picture(v, img, h, '; red the floorplan')


def draw_steps(v, layer):
    """Blue on both sides of each place where the height map ends or jumps, found at the height map's own pixels."""
    name = f'heightmap.{layer}'
    side = v.place.side(name)
    fine = max(1, int(round(side['size'][0] / SIZE / v.zoom)))     # the height map's pixels per image pixel
    size = (v.size[0] * fine, v.size[1] * fine)
    v.use(os.path.join(v.place.raster(name), f'{name}.webp'))
    h = yalms(np.asarray(sample(v.place.raster(name), name, side, v.box, size, nearest=True)), side)
    line = np.zeros(h.shape, bool)
    for a, b in ((np.s_[:, :-1], np.s_[:, 1:]), (np.s_[:-1], np.s_[1:])):
        with np.errstate(invalid='ignore'):
            jump = (np.abs(h[a] - h[b]) > STEP) | (np.isfinite(h[a]) != np.isfinite(h[b]))
        line[a] |= jump
        line[b] |= jump
    if fine > 1:
        line = line.reshape(v.size[1], fine, v.size[0], fine).any((1, 3))
    img = np.array(v.texture(layer))
    img[line] = STEP_BLUE
    return Picture(Image.fromarray(img), f'blue: the height ends or steps by over {STEP:g} yalm')


def draw_water(v, _):
    wet = np.asarray(v.picture('water', nearest=True))[..., 3] > 0
    img = np.full(wet.shape + (3,), 255, np.uint8)
    img[wet] = WATER
    img, note = Image.fromarray(img), 'blue: water seen from above'
    try:
        img, note = v.over(img, 'drawing.svg', '#606060', LINES), note + '; grey the floorplan'
    except Missing:
        pass
    return Picture(img, note)


def draw_original(v, _):
    return Picture(*v.original())


def draw_original_overlay(v, _):
    img, note = v.original()
    return Picture(v.over(img, 'drawing.svg', RED, LINES), 'red: the floorplan; ' + note)


def draw_original_decor(v, _):
    img, note = v.original()
    img = v.over(v.over(img, 'drawing.svg', RED, LINES), 'decor.svg', BLUE)
    return Picture(img, 'red: the floorplan, blue: the decor; ' + note)


def draw_texture_overlay(v, layer):
    return Picture(v.over(v.texture(layer), 'drawing.svg', RED, LINES), 'red: the floorplan')


def draw_walls(v, layer):
    """The layer's texture map with its group of walls.svg, the lines traced from its geometry, on top."""
    path = v.use(v.place.svg('walls.svg'))
    v.used['walls.svg'] = path
    g = ET.parse(path).getroot().find(f'{{{SVG}}}g[@id="walls-{layer}"]')
    if g is None:
        raise Missing(f'{v.place.show(path)} has no lines for layer {layer}', v.place.step('walls.svg'))
    ET.register_namespace('', SVG)
    lines = ET.Element(f'{{{SVG}}}g', {'fill': 'none', 'stroke': MAGENTA, 'stroke-width': f'{v.width:g}',
                                        'stroke-linejoin': 'round'})
    lines.extend(bare(el) for el in g)
    text = f'<svg xmlns="{SVG}" viewBox="0 0 {SIZE} {SIZE}">{ET.tostring(lines, encoding="unicode")}</svg>'
    top = rsvg(viewport(text, v.box, v.size), v.size)
    img = v.texture(layer).copy()
    img.paste(top, mask=top.getchannel('A'))
    return Picture(img, 'magenta: the wall lines traced from the geometry')


def draw_texture_decor(v, layer):
    img = v.over(v.over(v.texture(layer), 'drawing.svg', RED, LINES), 'decor.svg', BLUE)
    return Picture(img, 'red: the floorplan, blue: the decor')


def draw_roles(v, _):
    if not v.place.sandbox:
        return v.place.more.roles(v)
    path = v.use(v.place.svg('roles.svg'))          # the reviewer's: tinted by agent-in (ximap_repo.role_svg)
    v.used['roles.svg'] = path
    with open(path, encoding='utf-8') as fh:
        text = fh.read()
    img = v.paint(rsvg(viewport(text, v.box, v.size), v.size))
    px = np.asarray(img).astype(int)
    return Picture(img, ', '.join(MAKERS), role_key(), np.ptp(px, axis=-1) == 0)


# Each maker's colour in `roles`, which its darkest ink takes; lighter fills become tints of it.
MAKERS = {'cartographer': (0, 70, 210), 'decorator': (225, 60, 0), 'compose': (90, 90, 90), 'by hand': (0, 135, 60)}


def role_key():
    f = font(19)
    key = Image.new('RGB', (160, 14 + 28 * len(MAKERS)), (255, 255, 255))
    d = ImageDraw.Draw(key)
    d.rectangle((0, 0, key.width - 1, key.height - 1), outline=(0, 0, 0))
    for k, (name, rgb) in enumerate(MAKERS.items()):
        d.rectangle((10, 12 + 28 * k, 32, 30 + 28 * k), fill=rgb)
        d.text((42, 21 + 28 * k), name, fill=(0, 0, 0), font=f, anchor='lm')
    return key


@dataclass(frozen=True)
class Type:
    """One kind of picture. To add one, add an entry here and its renderer: (View, layer or None) -> Picture."""
    key: str
    shows: str
    needs: tuple                  # names in STEPS
    draw: object
    merge: bool = True            # a type with layers can show them merged
    repo: bool = False            # not in a sandbox
    boxed: tuple = None           # what it needs in a sandbox instead of `needs`, when that differs

    @property
    def layered(self):
        return next((n for n in self.needs if n in ('texturemap', 'heightmap')), None)


TYPES = {t.key: t for t in (
    Type('map', 'the composed map with shading, grid and labels; in a drawing role\'s sandbox the last `compose '
         '--preview`',
         ('map.svg',), draw_map),
    Type('floorplan', 'the cartographer\'s drawing alone, in its own style', ('drawing.svg',), draw_floorplan),
    Type('decor', 'the decorator\'s decor in its own style over the faded floorplan', ('drawing.svg', 'decor.svg'),
         draw_decor),
    Type('texture', 'the place from above with its own textures', ('texturemap',), draw_texture),
    Type('height', 'how high the surface is, blue to red on one scale for all layers', ('heightmap',), draw_height),
    Type('steps', 'the texture map, blue where the height ends or steps by over 1 yalm', ('texturemap', 'heightmap'),
         draw_steps, merge=False),
    Type('water', 'the water seen from above, with the floorplan\'s lines', ('water',), draw_water),
    Type('original', 'the game\'s own map, lined up with the data', ('gamemap',), draw_original),
    Type('original-overlay', 'the game\'s own map with the floorplan\'s walls, rooms and ledges as red lines',
         ('gamemap', 'drawing.svg'), draw_original_overlay),
    Type('original-decor', 'original-overlay with the decor\'s outlines in blue', ('gamemap', 'drawing.svg', 'decor.svg'),
         draw_original_decor),
    Type('walls', 'the texture map with the wall lines traced from that layer\'s geometry (walls.svg) in magenta; '
         'the cartographer starts from them', ('texturemap', 'walls.svg'), draw_walls, merge=False),
    Type('texture-overlay', 'the texture map with the floorplan as red lines', ('texturemap', 'drawing.svg'),
         draw_texture_overlay),
    Type('texture-decor', 'texture-overlay with the decor\'s outlines in blue', ('texturemap', 'drawing.svg', 'decor.svg'),
         draw_texture_decor),
    Type('height-overlay', 'the height map with the floorplan as red lines', ('heightmap', 'drawing.svg'),
         draw_height_overlay),
    Type('roles', 'the composed map in the colour of each shape\'s maker; in a sandbox the reviewer\'s only',
         ('map.svg',), draw_roles, boxed=('roles.svg',)),
)}


def check_needs(place, t, layer=None):
    """Raise Missing for the first thing a type lacks."""
    if place.sandbox and (t.repo or layer == 'merged'):
        raise Missing(f'`{t.key}{":" + layer if layer else ""}` is not for a sandbox', None)
    for name in (t.boxed or t.needs) if place.sandbox else t.needs:
        if name.endswith('.svg'):
            paths = place.svg_all(name)
            if name not in ('map.svg', 'roles.svg'):
                if all(empty(p) for p in paths):
                    raise Missing(f'nothing is drawn in {place.show(paths[0])} yet', None)
                Svg(next(p for p in paths if not empty(p)), place.show(paths[0]))
        elif name in ('texturemap', 'heightmap'):
            place.layers(name)
        else:
            place.raster(name)
    if layer == 'merged':
        place.more.check_merged(place)


def wanted(place, text):
    """[(label, Type, layer)] of the --maps argument."""
    out = []
    for key in filter(None, (s.strip() for s in text.split(','))):
        name, colon, layer = key.partition(':')
        t = TYPES.get(name)
        if t is None:
            raise Wrong(f'no map type {name!r}; the types: {", ".join(TYPES)}')
        if colon and not t.layered:
            raise Wrong(f'{name} has no layers; write it without `:{layer}`')
        layers = [None]
        if t.layered:
            try:
                have = place.layers(t.layered)
            except Missing:
                have = []                         # drawing it says what is missing
            if layer == 'all':
                layers = have or [None]
            elif not layer:
                layers = have[:1] or [None]
            elif have and layer not in have and not (layer == 'merged' and t.merge):
                known = [x for x in (layer,) if os.path.exists(os.path.join(place.folders(f'{t.layered}.')[0],
                                                                             f'{t.layered}.{x}.json'))]
                if not known:
                    raise Wrong(f'{name} has no layer {layer!r} here; its layers: {", ".join(have)}')
                layers = known
            else:
                layers = [layer]
        for x in layers:
            item = (f'{name}:{x}' if x else name, t, x)
            if item not in out:
                out.append(item)
    if not out:
        raise Wrong('--maps names no type; `ximap types` lists them')
    return out


# ---- what goes on a picture --------------------------------------------------------------------------------------------

@functools.lru_cache(maxsize=None)
@functools.lru_cache(maxsize=None)
def font(size):
    """Pillow's own font at `size`, the same on every system (no font file of Linux or Windows is needed); an old Pillow
    without FreeType gives its small fixed font."""
    try:
        return ImageFont.load_default(size=size)
    except (TypeError, OSError, ImportError, AttributeError):
        return ImageFont.load_default()


def gridlines(img, box, scale, k=1.0):
    """The map's cells (heavy) and their sub-cells (thin) in purple, with each one's name in its top-left corner, or
    where the picture cuts into it. `scale`: image pixels per px of the map; `k` enlarges the names on a picture that is
    looked at smaller."""
    over = Image.new('RGBA', img.size, PURPLE + (0,))
    d = ImageDraw.Draw(over)
    x0, y0, x1, y1 = box
    side, end = CELL // SUB, ORIGIN + CELL * CELLS
    f = min(max(CELL * scale / 512, 0.4), 1.3) * k
    big, small = font(round(max(30 * f, 14))), font(round(max(17 * f, 9)))
    halo = (255, 255, 255, 215)
    to = lambda x, y: ((x - x0) * scale, (y - y0) * scale)
    for heavy in (False, True):
        for i in range(CELLS * SUB + 1):
            if (i % SUB == 0) != heavy:
                continue
            t = ORIGIN + i * side
            for a, b in (((t, max(ORIGIN, y0)), (t, min(end, y1))), ((max(ORIGIN, x0), t), (min(end, x1), t))):
                if x0 <= a[0] <= x1 and y0 <= a[1] <= y1 and a <= b:
                    line = to(*a) + to(*b)
                    if not heavy:
                        d.line(line, fill=(255, 255, 255, 110), width=3)
                    d.line(line, fill=PURPLE + (255 if heavy else 190,), width=max(2, round(5 * f)) if heavy else 1)
    for i in range(CELLS * SUB):
        for j in range(CELLS * SUB):
            u, v = ORIGIN + i * side, ORIGIN + j * side
            a, b, c, e = max(u, x0), max(v, y0), min(u + side, x1), min(v + side, y1)
            if c <= a or e <= b:
                continue
            x, y = to(a, b)
            room = ((c - a) * scale, (e - b) * scale)
            x, y = x + 3 + 3 * f, y + 2 + 2 * f
            first = a == max(x0, u - i % SUB * side) and b == max(y0, v - j % SUB * side)
            if first and (c - a) * scale + (side * scale if i % SUB < SUB - 1 else 0) > 40 * f:
                name = f'{chr(65 + i // SUB)}-{j // SUB + 1}'
                d.text((x, y), name, fill=PURPLE + (255,), font=big, stroke_width=max(2, round(3 * f)), stroke_fill=halo)
                y, room = y + big.size * 1.25, (room[0], room[1] - big.size * 1.25)
            if room[0] > small.size * 1.6 and room[1] > small.size * 1.2:
                d.text((x, y), f'{chr(97 + i % SUB)}{j % SUB + 1}', fill=PURPLE + (255,), font=small,
                       stroke_width=max(1, round(2 * f)), stroke_fill=halo)
    return Image.alpha_composite(img.convert('RGBA'), over).convert('RGB')


def ruled(img, box, scale, title=(), k=1.0):
    """The picture in a white margin with px of the map on all four sides, and lines of text above it."""
    f = font(round(12 * k))
    head = font(round(15 * k))
    m = round(38 * k)
    top = m + round(20 * k) * len(title)
    w, h = img.size
    out = Image.new('RGB', (w + 2 * m, h + top + m), WHITE)
    out.paste(img, (m, top))
    d = ImageDraw.Draw(out)
    for i, line in enumerate(title):
        while len(line) > 4 and d.textlength(line, font=head) > w + 2 * m - 8:
            line = line[:-4] + '...'
        d.text((6, 3 + i * round(20 * k)), line, fill=(0, 0, 0), font=head)
    d.rectangle((m - 1, top - 1, m + w, top + h), outline=(0, 0, 0))
    step = next((s for s in (1, 2, 4, 8, 16, 32, 64, 128, 256, 512) if s * scale >= 44 * k), 1024)
    black = (0, 0, 0)
    for axis, (a, b) in enumerate(((box[0], box[2]), (box[1], box[3]))):
        for t in range(math.ceil(a / step) * step, b + 1, step):
            at = (t - a) * scale
            if axis == 0:
                d.line((m + at, top - 6, m + at, top), fill=black)
                d.line((m + at, top + h, m + at, top + h + 6), fill=black)
                d.text((m + at, top - 8), str(t), fill=black, font=f, anchor='mb')
                d.text((m + at, top + h + 8), str(t), fill=black, font=f, anchor='mt')
            else:
                d.line((m - 6, top + at, m, top + at), fill=black)
                d.line((m + w, top + at, m + w + 6, top + at), fill=black)
                d.text((m - 8, top + at), str(t), fill=black, font=f, anchor='rm')
                d.text((m + w + 8, top + at), str(t), fill=black, font=f, anchor='lm')
    return out


def with_key(img, pic):
    """The picture with its legend in the corner where it hides the least, if it is large enough for one."""
    key, pad = pic.key, 8
    if key is None or img.width < 2.5 * key.width or img.height < 1.4 * key.height:
        return img
    empty = np.asarray(Image.fromarray(np.uint8(pic.empty) * 255).resize(img.size, Image.NEAREST)) > 0
    w, h = key.size
    corners = [(x, y) for y in (pad, img.height - h - pad) for x in (img.width - w - pad, pad)]
    img = img.copy()
    img.paste(key, min(corners, key=lambda p: int((~empty[p[1]:p[1] + h, p[0]:p[0] + w]).sum())))
    return img


def finish(pic, view, grid, scale=1.0, k=1.0, source=''):
    """The picture as it is written: shrunk for a sheet, with gridlines, its legend and its source line."""
    img = pic.img
    if scale < 1:
        img = img.resize(tuple(max(1, round(t * scale)) for t in img.size), Image.LANCZOS)
    if grid:
        img = gridlines(img, view.box, view.zoom * scale, k)
    img = with_key(img, pic)
    return sourced(img, source, k) if source else img


def source_line(view, label):
    """`from <file> (<where it came from>)` for each file a type was drawn from; OUT OF DATE when one is."""
    files = view.sources.get(label, [])
    late = any(p in view.late for p in files)
    text = '; '.join(f'{os.path.basename(p)} ({view.place.stamp(p)})' for p in files)
    return ('OUT OF DATE: ' if late else '') + text


def sourced(img, text, k=1.0):
    """The source line in the bottom-left corner, on a white band, red when a source is out of date."""
    f = font(max(9, round(11 * k)))
    d = ImageDraw.Draw(img)
    while len(text) > 8 and d.textlength(text, font=f) > img.width - 8:
        text = text[:-4] + '...'
    w, h = d.textlength(text, font=f) + 6, f.size + 4
    img = img.copy()
    d = ImageDraw.Draw(img, 'RGBA')
    d.rectangle((0, img.height - h, w, img.height), fill=(255, 255, 255, 200))
    d.text((3, img.height - h + 1), text, fill=(190, 0, 0) if text.startswith('OUT OF DATE') else (40, 40, 40), font=f)
    return img


def blank(size, label, why):
    """The panel of a type that is not available."""
    img = Image.new('RGB', size, (236, 236, 236))
    d = ImageDraw.Draw(img)
    for t in range(-size[1], size[0], 24):
        d.line((t, size[1], t + size[1], 0), fill=(214, 214, 214), width=3)
    f = min(max(size[0] / 420, 0.65), 2.0)
    lines = ['NOT AVAILABLE', label, ''] + textwrap.wrap(why, 44)
    d.multiline_text((size[0] / 2, size[1] / 2), '\n'.join(lines), fill=(150, 0, 0), font=font(round(17 * f)), anchor='mm',
                     align='center', spacing=round(5 * f), stroke_width=3, stroke_fill=(236, 236, 236))
    return img


def sheet(view, made, grid, head):
    """One picture with a panel per type. made: [(label, Picture or Missing)]."""
    w, h = view.size
    n = len(made)
    cols = min(range(1, n + 1), key=lambda c: (max(c * (w + 80), math.ceil(n / c) * (h + 120)), -c))
    rows = math.ceil(n / cols)
    k = min(max(max(cols * w, rows * h) / 1600, 1.0), 2.2)          # viewers shrink a large sheet: larger text on it
    edge, gap = (round(38 * k) * 2, round(38 * k) * 2 + round(20 * k) * 2), round(30 * k)
    scale = min(1.0, (MAX_SIDE / cols - edge[0]) / w, ((MAX_SIDE - gap) / rows - edge[1]) / h)
    small = max(1, round(w * scale)), max(1, round(h * scale))
    panels = []
    for label, p in made:
        missing = isinstance(p, Missing)
        img = blank(small, label, str(p)) if missing else finish(p, view, grid, scale, k if grid else 1.0,
                                                                  source_line(view, label))
        panels.append(ruled(img, view.box, view.zoom * scale, (label, 'not available' if missing else p.note), k))
    pw, ph = panels[0].size
    out = Image.new('RGB', (cols * pw, gap + rows * ph), WHITE)
    ImageDraw.Draw(out).text((6, 5), head, fill=(0, 0, 0), font=font(round(18 * k)))
    for i, p in enumerate(panels):
        out.paste(p, (i % cols * pw, gap + i // cols * ph))
    return out


# ---- the commands ------------------------------------------------------------------------------------------------------

def render(view, items):
    """[(label, Picture or Missing)] of the types, drawn together."""
    def one(item):
        label, t, layer = item
        view._here.label = label
        try:
            check_needs(view.place, t, layer)
            pic = t.draw(view, layer)
        except Missing as e:
            return label, e
        off_map(pic.img, view.box, view.zoom)
        return label, pic
    with ThreadPoolExecutor(WORKERS) as pool:
        return list(pool.map(one, items))


def crop(place, box, zoom, maps, grid=False, ruler=False, out=None, sheet_too=True):
    """Draw and write the types (and, for several, their sheet unless not `sheet_too`). Returns (exit code,
    [(path, size, label)], [(label, Missing)], View)."""
    check_size(box, zoom)
    items = wanted(place, maps)
    if out:
        place.check_out(out)
    out = out or place.out
    view = View(place, box, zoom)
    if place.sandbox and any(t.key == 'map' for _, t, _ in items) and place.role() in ('cartographer', 'decorator'):
        try:
            place.svg('map.svg')
        except Missing:
            view.notes.append(place.make_preview())
    made = render(view, items)
    for path, why in place.warnings(sorted({p for ps in view.sources.values() for p in ps})):
        view.late.setdefault(path, []).append(why)
    ok = [(label, p) for label, p in made if isinstance(p, Picture)]
    missing = [(label, p) for label, p in made if isinstance(p, Missing)]
    if not ok:
        return ALL_MISSING, [], missing, view
    os.makedirs(out, exist_ok=True)
    where = '-'.join(map(str, box)) + f'-x{zoom}' + ('-grid' if grid else '')

    def write(job):
        name, label, make = job
        img = make()
        path = os.path.join(out, name)
        img.save(path, compress_level=1)
        return path, img.size, label

    def single(label, p):
        img = finish(p, view, grid, source=source_line(view, label))
        return ruled(img, box, zoom, (p.note,)) if ruler else img      # one line, noted or not: all one size
    jobs = [(f'{label.replace(":", ".")}-{where}{"-ruler" if ruler else ""}.png', label, functools.partial(single, label, p))
            for label, p in ok]
    if len(made) > 1 and sheet_too:
        names = '+'.join(label.replace(':', '.') for label, _ in made)
        names = names if len(names) <= 60 else f"{names[:50]}+{len(made)}types"
        head = f'zone {place.zone} map {place.n}: ({box[0]}, {box[1]}) to ({box[2]}, {box[3]}) px, zoom {zoom}'
        jobs.append((f'sheet-{names}-{where}.png', 'sheet', lambda: sheet(view, made, grid, head)))
    with ThreadPoolExecutor(WORKERS) as pool:
        written = list(pool.map(write, jobs))
    return (SOME_MISSING if missing else OK), written, missing, view


def types(place):
    """The lines `ximap types` prints; without a place, no word on what is available."""
    out = []
    for t in TYPES.values():
        key = t.key + ('[:layer]' if t.layered else '')
        state = ''
        if place:
            try:
                check_needs(place, t)
                state = 'yes'
                if t.layered:
                    more = [] if place.sandbox or not t.merge else ['merged']
                    state = 'yes: ' + ', '.join(place.layers(t.layered) + more)
            except Missing as e:
                state = f'no: {e}'
        out.append(f'{key:<26}{t.shows}' + (f'\n{"":<26}{state}' if state else ''))
    return out


def map_number(text):
    """The map of the zone: `1` or `map1`."""
    m = re.fullmatch(r'(?:map)?(\d+)', str(text).strip(), re.I)
    if not m:
        raise argparse.ArgumentTypeError(f'{text!r}: the map is a number, 1 or map1')
    return int(m.group(1))


def place_of(a):
    if IN_REPO:
        return Repository(a.zone, a.map, a.source) if a.zone is not None else None
    place = Sandbox()
    if a.zone is not None and (a.zone, a.map) != (place.zone, place.n):
        raise Wrong(f'this folder holds zone {place.zone} map {place.n}, not zone {a.zone} map {a.map}')
    return place


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    argv = [' ' + s if re.match(r'-\d[\d.]*,', s) else s for s in argv]      # a corner left of the map is no option
    p = argparse.ArgumentParser(prog='ximap', description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='what', required=True)
    c = sub.add_parser('crop', help='draw a box of the map')
    c.add_argument('zone', type=int)
    c.add_argument('map', type=map_number, help='the map of the zone, 1 (or map1) for most')
    c.add_argument('corners', nargs='+', metavar='corner',
                   help='top-left, then bottom-right: 1200,640 or H-8 or H-8/b3; a cell as the second means its '
                   'bottom-right corner')
    c.add_argument('--zoom', type=int, choices=ZOOMS, default=1, metavar='1..16',
                   help='image pixels per px of the map, any whole number from 1 to 16 (default 1)')
    c.add_argument('--maps', required=True, nargs='+', help='comma-separated types: ' + ', '.join(TYPES))
    c.add_argument('--gridlines', action='store_true', help='the map\'s cells and 4 x 4 sub-cells, with their names')
    c.add_argument('--ruler', action='store_true', help='a ruler in px round each single picture (a sheet always has it)')
    c.add_argument('--out', help='the folder to write to (default: views/ in a sandbox, else in the map\'s run folder)')
    t = sub.add_parser('types', help='list the map types, and which are available')
    t.add_argument('zone', type=int, nargs='?')
    t.add_argument('map', type=map_number, nargs='?', default=1)
    if IN_REPO:
        for q in (c, t):
            q.add_argument('--from', dest='source', choices=('run', 'zones'), default='run',
                           help='run (default): the run\'s newest work in the work root first (the roles\' out/, what '
                           'agent-in placed, the previews), then zones/; zones: only the committed files')
    safe_output()
    a = p.parse_args(argv)
    try:
        place = place_of(a)
        if a.what == 'types':
            print('\n'.join(types(place)))
            return OK
        box = parse_box(*two_corners(a.corners))
        code, written, missing, view = crop(place, box, a.zoom, ','.join(a.maps), a.gridlines, a.ruler, a.out)
    except Wrong as e:
        print(f'ximap: {e}', file=sys.stderr)
        return WRONG
    for path, size, label in written:
        print(f'{path}  {size[0]} x {size[1]} px  {label}')
    for label, paths in view.sources.items():
        for path in paths:
            print(f'{label}: from {place.show(path)} ({place.stamp(path)})', file=sys.stderr)
    for path, whys in view.late.items():
        for why in whys:
            print(f'out of date: {place.show(path)}: {why}', file=sys.stderr)
    for note in view.notes:
        print(f'note: {note}', file=sys.stderr)
    for label, why in missing:
        print(f'{label}: not available: {why}', file=sys.stderr)
    return code


if __name__ == '__main__':
    sys.exit(main())
