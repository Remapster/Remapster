"""`mg compose --target`: what a finished map is made into for one use of it (SPEC 56), each in a file of its own,
assets/targets/<name>.json. It reads map.svg, and the zones' markers when it draws some, and writes into the work root, never into
zones/."""
import argparse
import base64
import io
import json
import os

from PIL import Image

from . import vectors as V
from .imgio import atomic_write

FOLDER = os.path.join(os.path.dirname(__file__), '..', '..', 'assets', 'targets')
FORMAT = 1
# what `leave_out` can name, with its id in map.svg; the last two are more than one element (addon.leave_out)
PARTS = {'title': 'title', 'compass': 'compass', 'banner': 'ornaments.gen.banner', 'legend': 'ornaments.gen.legend', 'grid-letters': 'grid.letters', 'paper': 'texture',
         'torn-edge': None, 'ships': None}
ICON_SCALE = 2 / 4          # map units for a px of an icon: two px of the 2048 px map, which a page of the wiki shows at about 800
COLOURS = 256


def png(root, repo):
    """The map as a PNG of 2048 px, transparent outside a torn edge."""
    from lxml import etree
    from . import picture
    out = io.BytesIO()
    picture.render(etree.tostring(root), repo).quantize(COLOURS, method=Image.Quantize.FASTOCTREE).save(out, 'PNG', optimize=True)
    return out.getvalue()


OUTPUTS = {'png': png}      # `output`, also the file's ending: the bytes of a map with its markers. `addon` is made by addon.py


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


def icons(target, repo):
    """{kind of marker: (its PNG, the px of it that is on the place)} of a target: its own, else the addon's."""
    from tools.addon import kinds
    table, own, out = kinds.Kinds(repo).table, target.get('icons', {}), {}
    for kind in target['markers']:
        if kind in own:
            path, anchor = own[kind]['file'], own[kind]['anchor']
        elif 'anchor' in table.get(kind, {}):
            path, anchor = f'{kinds.ICONS}/{table[kind]["icon"]}.png', table[kind]['anchor']
        else:
            raise SystemExit(f'no picture for the marker {kind}: it is not in the target\'s icons, and has no PNG with an anchor in {kinds.TABLE}')
        with open(os.path.join(repo, path), 'rb') as fh:
            out[kind] = fh.read(), anchor
    return out


def add_markers(root, markers, pictures):
    """Lays the markers (tools.addon.rules.Placed) that have a picture over the drawing, under the names. Returns how many."""
    from lxml import etree
    from . import addon
    shown = [m for m in markers if m.doc['marker'] in pictures]
    group = etree.Element(f'{V.SVG}g', id='markers')
    for m in shown:
        data, (ax, ay) = pictures[m.doc['marker']]
        w, h = Image.open(io.BytesIO(data)).size
        etree.SubElement(group, f'{V.SVG}image', x=f'{m.x - ax * ICON_SCALE:.2f}', y=f'{m.y - ay * ICON_SCALE:.2f}', width=f'{w * ICON_SCALE:g}',
                         height=f'{h * ICON_SCALE:g}', href='data:image/png;base64,' + base64.b64encode(data).decode())
    addon.by_id(root, 'labels').addprevious(group)
    return len(shown)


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
    from lxml import etree
    from . import addon
    from .bundle import work_root
    p = argparse.ArgumentParser(prog='mapgen compose', description='Make what one use of the finished maps needs, from their map.svg: '
                                'assets/targets/<target>.json says what. Nothing of it is committed (SPEC 56).')
    p.add_argument('--target', required=True, help='addon (the same as compose-addon), or bg-wiki: a PNG in targets/bg-wiki/ of the work root')
    p.add_argument('maps', nargs='+', help='maps (246, 9/3), or map.svg files')
    a = p.parse_args(argv)
    target = load(a.target)
    if target['output'] == 'addon':
        return addon.main(a.maps)
    from tools.addon.rules import Atlas
    repo = '.'
    pictures, atlas = icons(target, repo), Atlas(repo)
    folder = os.path.join(work_root(repo), 'targets', a.target)
    os.makedirs(folder, exist_ok=True)

    def make(path):
        root = etree.parse(path, etree.XMLParser(huge_tree=True)).getroot()
        at = addon.projection(root, path)
        addon.leave_out(root, target['leave_out'])
        n = add_markers(root, atlas.maps[at['map']].markers, pictures)
        data = OUTPUTS[target['output']](root, repo)
        out = os.path.join(folder, f'{at["zone"]}-{at["map_id"]}.{target["output"]}')
        atomic_write(out, data)
        return f'{at["map"]}: {out} ({len(data) // 1024} KB, {n} markers)'
    return each(a.maps, make)
