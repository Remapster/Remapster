"""`mg compose --target`: what a finished map is made into for one use of it (SPEC 56), each in a file of its own,
assets/targets/<name>.json. It reads map.svg, and the zones' markers when it draws some, and writes into the work root, never into
zones/."""
import argparse
import base64
import io
import json
import os
import re

from PIL import Image

from . import vectors as V
from .imgio import atomic_write

FOLDER = os.path.join(os.path.dirname(__file__), '..', '..', 'assets', 'targets')
FORMAT = 1
# what `leave_out` can name, with its id in map.svg; the last two are more than one element (addon.leave_out)
PARTS = {'title': 'title', 'compass': 'compass', 'banner': 'ornaments.gen.banner', 'legend': 'ornaments.gen.legend', 'grid-letters': 'grid.letters', 'paper': 'texture',
         'torn-edge': None, 'ships': None}
ICON_SIZE = 2               # px of the 2048 px map for one of an icon, without `icon_size`: a page of the wiki shows the map at about 800
LAYER = 'layer:'            # before the name of one of the addon's layers in `markers`: all that the addon shows there
COLOURS = 256


def png(root, repo):
    """The map as a PNG of 2048 px, transparent outside a torn edge."""
    from lxml import etree
    from . import picture
    out = io.BytesIO()
    picture.render(etree.tostring(root), repo).quantize(COLOURS, method=Image.Quantize.FASTOCTREE).save(out, 'PNG', optimize=True)
    return out.getvalue()


def full(root, repo):
    """The same in all its colours, as a DAT is made from it (datfiles.py). It has the whole map, so its px lie where the game's do."""
    from lxml import etree
    from . import picture
    out = io.BytesIO()
    picture.render(etree.tostring(root), repo).convert('RGBA').save(out, 'PNG', compress_level=1)
    return out.getvalue()


def png_full(root, repo):
    """The PNG of `png` in all its colours, for the PNG pack. 1% is the most that any other way of packing gains: the paper's grain is noise."""
    from lxml import etree
    from . import picture
    out = io.BytesIO()
    picture.render(etree.tostring(root), repo).save(out, 'PNG', optimize=True)
    return out.getvalue()


def svg(root, repo):
    from . import plainsvg
    return plainsvg.make(root, repo)


OUTPUTS = {'png': png, 'dat': full, 'png-full': png_full, 'svg': svg}      # `output`: the bytes of the file of a map with its markers. `addon` is made by addon.py


def load(name):
    """The target `name`. Stops at one that is not there, and at a name in it that nobody knows."""
    there = sorted(f[:-5] for f in os.listdir(FOLDER) if f.endswith('.json'))
    if name not in there:
        raise SystemExit(f'no target {name}; there are {", ".join(there)}')
    with open(os.path.join(FOLDER, f'{name}.json'), encoding='utf-8') as fh:
        target = json.load(fh)
    if target['format'] != FORMAT:
        raise SystemExit(f'target {name}: its format is {target["format"]}, not {FORMAT}')
    if target['output'] not in ('addon', *OUTPUTS):
        raise SystemExit(f'target {name}: no output is called {target["output"]}; there are {", ".join(("addon", *OUTPUTS))}')
    if target['output'] == 'addon' and target['markers']:
        raise SystemExit(f'target {name}: the addon draws its markers itself, so `markers` has to be empty')
    if unknown := [n for n in target['leave_out'] if n not in PARTS]:
        raise SystemExit(f'target {name}: nothing to leave out is called {", ".join(unknown)}; there are {", ".join(PARTS)}')
    return target


class Icons:
    """The pictures of the markers that a target shows."""

    def __init__(self, target, repo):
        from tools.addon import kinds
        self.repo, self.kinds, self.own = repo, kinds.Kinds(repo), {}
        self.layers = {m[len(LAYER):] for m in target['markers'] if m.startswith(LAYER)}
        if unknown := self.layers - set(kinds.LAYERS):
            raise SystemExit(f'the addon has no layer {", ".join(sorted(unknown))}; there are {", ".join(kinds.LAYERS)}')
        table, icons = self.kinds.table, target.get('icons', {})
        size = target.get('icon_size', ICON_SIZE)
        self.sizes = size if isinstance(size, dict) else dict.fromkeys(target['markers'], size)
        if unknown := set(self.sizes) - set(target['markers']) - {k for k, e in table.items() if e['layer'] in self.layers}:
            raise SystemExit(f'icon_size has {", ".join(sorted(unknown))}, which the target does not show')
        for kind in (m for m in target['markers'] if not m.startswith(LAYER)):
            if kind in icons:
                self.own[kind] = self.read(icons[kind]['file']), icons[kind]['anchor']
            elif 'anchor' in table.get(kind, {}):
                self.own[kind] = self.read(f'{kinds.ICONS}/{table[kind]["icon"]}.png'), table[kind]['anchor']
            else:
                raise SystemExit(f'no picture for the marker {kind}: it is not in the target\'s icons, and has no PNG with an anchor in {kinds.TABLE}')

    def read(self, path):
        with open(os.path.join(self.repo, path), 'rb') as fh:
            return fh.read()

    def of(self, zone, doc):
        """(its PNG, the px of it that is on the place, its `icon_size`) of a marker, or None when the target does not show it."""
        from tools.addon import kinds
        if doc['marker'] in self.own:
            return *self.own[doc['marker']], self.sizes.get(doc['marker'], ICON_SIZE)
        entry, kind = self.kinds.find(zone, doc) if self.layers else (None, None)
        if not entry or entry['layer'] not in self.layers:
            return None
        data = self.read(f'{kinds.ICONS}/{entry["icon"]}.png')
        w, h = Image.open(io.BytesIO(data)).size
        x, y = entry.get('anchor', (0.5, 0.5))
        names = kind, re.sub(r'_(\d+|[a-z])$', '_N', kind), LAYER + entry['layer']        # the nearest one counts
        return data, (x * w, y * h), next((self.sizes[n] for n in names if n in self.sizes), ICON_SIZE)


def add_markers(root, zone, markers, icons):
    """Lays the markers (tools.addon.rules.Placed) that have a picture over the drawing, under the names. Returns how many."""
    from lxml import etree
    from . import addon
    group = etree.Element(f'{V.SVG}g', id='markers')
    for m in markers:
        if not (icon := icons.of(zone, m.doc)):
            continue
        data, (ax, ay), size = icon
        k = size / 4            # map units for a px of the icon
        w, h = Image.open(io.BytesIO(data)).size
        etree.SubElement(group, f'{V.SVG}image', x=f'{m.x - ax * k:.2f}', y=f'{m.y - ay * k:.2f}', width=f'{w * k:g}', height=f'{h * k:g}',
                         href='data:image/png;base64,' + base64.b64encode(data).decode())
    addon.by_id(root, 'labels').addprevious(group)
    return len(group)


def compose(path, target, icons, atlas, repo):
    """(its addon.projection, how many markers it got, the bytes of its picture) of a map.svg, made for a target."""
    from lxml import etree
    from . import addon
    root = etree.parse(path, etree.XMLParser(huge_tree=True)).getroot()
    at = addon.projection(root, path)
    addon.leave_out(root, target['leave_out'])
    n = add_markers(root, at['zone'], atlas.maps[at['map']].markers, icons)
    if end := target.get('box_end'):
        from . import signs
        from .bundle import Bundle
        drawn = [[float(e.get(k)) for k in ('x', 'y', 'width', 'height')] for e in addon.by_id(root, 'markers')]
        if wrong := signs.move_box(root, Bundle(at['map']), end, [(x, y, x + w, y + h) for x, y, w, h in drawn], repo):
            print(f'{at["map"]}: {wrong}', flush=True)
    return at, n, OUTPUTS[target['output']](root, repo)


def each(maps, make):
    """Calls make(the path of its map.svg) for every map, and prints what it returns. One that fails keeps no other from being made: 1 then."""
    from . import zonefile
    from .bundle import Bundle
    code = 0
    for key in maps:
        try:
            path = key if key.endswith('.svg') else os.path.join(Bundle(zonefile.told(key, build=False)).zone, 'map.svg')
            if not os.path.exists(path):
                raise SystemExit(f'{path}: no such file')
            print(make(path))
        except (Exception, SystemExit) as e:          # also after a file that is cut off
            print(e if isinstance(e, SystemExit) else f'{key}: {type(e).__name__}: {e}')
            code = 1
    return code


def main(argv):
    from . import addon
    from .bundle import work_root
    p = argparse.ArgumentParser(prog='mapgen compose', description='Make what one use of the finished maps needs, from their map.svg: '
                                'assets/targets/<target>.json says what. Nothing of it is committed (SPEC 56).')
    p.add_argument('--target', required=True, help='addon (the same as compose-addon), bg-wiki: a PNG in targets/bg-wiki/ of the work root, or dat: a PNG and the game\'s map file made from it, in targets/dat/')
    p.add_argument('maps', nargs='+', help='maps (246, 9/3), or map.svg files')
    a = p.parse_args(argv)
    target = load(a.target)
    if target['output'] == 'addon':
        return addon.main(a.maps)
    from tools.addon.rules import Atlas
    repo = '.'
    icons, atlas = Icons(target, repo), Atlas(repo)
    folder = os.path.join(work_root(repo), 'targets', a.target)
    os.makedirs(folder, exist_ok=True)
    dats = None
    if target['output'] == 'dat':
        from . import datfiles
        dats = datfiles.Maker(folder)

    def make(path):
        at, n, data = compose(path, target, icons, atlas, repo)
        out = os.path.join(folder, f'{at["zone"]}-{at["map_id"]}.png')
        atomic_write(out, data)
        return f'{at["map"]}: {out} ({len(data) // 1024} KB, {n} markers)' + (dats.make((at['zone'], at['map_id']), out) if dats else '')
    return each(a.maps, make)
