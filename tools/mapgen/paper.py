"""The paper behind a map and the colours of its theme (SPEC 47). Our own code.

Every map lies on one sheet of old paper, Spalose's. compose links it at the end of map.svg, over everything (`lay`): the layer
`texture`, two pictures of assets/paper/, one that darkens and one that lightens. Together they multiply the map by the sheet.
The files are shared by all maps. Our renderer does not follow a link out of the map's folder, so whoever renders map.svg as it is sees
flat paper: the roles, the reviewer and the checks. `embed` puts the pictures in, for the finished picture alone.

A zone of the past, a Dynamis, an Abyssea ... has a theme: `"theme": "shadowreign"` with the zone in zones/world.json. The theme
(assets/style/tokens.json, `themes`) says how each colour of the map changes, and compose writes the changed colours (`recolour`):
- `tint`: three rows of four numbers. A colour's new red, green and blue are its old ones times the first three, plus the fourth, on 0 to 1.
- `ground_step`: the ground's colours move so many times as far from the paper as the tint alone puts them, so that a floor
  stands out as clearly as on a normal map.
"""
import base64
import io
import os
import re

import numpy as np
from lxml import etree
from PIL import Image

from .imgio import atomic_write

DEFAULT = 'default'
FOLDER = 'assets/paper'
LAYER = 'texture'
BLENDS = (('dark', 'multiply'), ('light', 'color-dodge'))
UP = '../../../'                            # from zones/<zone>/<id>/ to the repository's root
GROUND = ('floor_built', 'floor_field', 'floor_edge', 'road', 'snow', 'sand')       # of the palette: what a floor is filled with
OVER = ('grid', 'grid_shade', 'margin', 'ruler', 'ruler_line')      # of the palette: colours of the grid and the margin, multiplied over the map
MULTIPLIED = ('shading', 'grid')            # layers
SVG = '{http://www.w3.org/2000/svg}'
LOCKED = '{http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd}insensitive'
PAINTS = ('fill', 'stroke', 'flood-color', 'stop-color', 'style')
HEX = re.compile(r'(?<!\()#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b')
RULE = re.compile(r'\.(rm-[a-z]+-(\w+))\{([^}]*)\}')
PNG = 'data:image/png;base64,'


def theme_of(key, repo='.'):
    """The theme of a map: its own zone's, for an alternate too."""
    from tools.zonedata import world_zones
    from . import zonefile
    return world_zones(repo).get(zonefile.resolve(key, repo)[0], {}).get('theme', DEFAULT)


def drawn(head):
    """The theme that the start of a map.svg, as text, says it has."""
    said = re.search(r'<rm:mapgen\s[^>]*\btheme="(\w+)"', head)
    return said[1] if said else DEFAULT


def themes(tokens):
    """{name: what the tokens say of it}, the normal one first."""
    return {k: v for k, v in tokens['themes'].items() if isinstance(v, dict)}


class Theme:
    """How the colours change. Each of the three takes and gives colours (..., 3) on 0 to 1."""
    def __init__(self, tokens, name):
        said = themes(tokens).get(name)
        if said is None:
            raise SystemExit(f'zones/world.json: there is no theme {name!r}; assets/style/tokens.json has {", ".join(themes(tokens))}')
        self.name, self.step = name, said.get('ground_step', 1)
        self.tint = np.array(said.get('tint', np.eye(3, 4)), float)
        self.flat = rgb(tokens['palette']['paper']['value'])
        self.paper = self.plain(self.flat)

    def plain(self, c):
        return np.clip(np.asarray(c, float) @ self.tint[:, :3].T + self.tint[:, 3], 0, 1)

    def ground(self, c):
        return np.clip(self.paper + self.step * (self.plain(c) - self.paper), 0, 1)

    def over(self, c):
        """A colour that is multiplied over the map: on the changed paper it gives what it gave on the normal one, changed."""
        return np.clip(self.plain(self.flat * c) / self.paper, 0, 1)

    def sheet(self, share):
        """The sheet, as its share of the flat paper, in the theme's colours."""
        return self.plain(np.clip(self.flat * share, 0, 1)) / self.paper


def rgb(text):
    h = text.lstrip('#')
    h = h if len(h) == 6 else ''.join(2 * c for c in h)
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)]) / 255


def _hex(c):
    return '#%02x%02x%02x' % tuple(int(v) for v in np.round(np.asarray(c) * 255))


def _colours(text, change):
    return HEX.sub(lambda m: _hex(change(rgb(m[0]))), text)


def _picture(uri, change):
    """A picture in the map with its colours changed; one without colours, or a link, as it is."""
    if not uri.startswith(PNG):
        return uri
    with Image.open(io.BytesIO(base64.b64decode(uri[len(PNG):]))) as im:
        if im.mode not in ('RGB', 'RGBA'):
            return uri
        a = np.asarray(im).copy()
    a[..., :3] = np.round(change(a[..., :3] / 255) * 255)
    out = io.BytesIO()
    Image.fromarray(a).save(out, 'PNG')
    return PNG + base64.b64encode(out.getvalue()).decode('ascii')


def recolour(root, theme, kept=()):
    """Changes every colour of a composed map to the theme's. What an editor drew keeps its colours: the `.art` groups, and the layers
    and definitions of their own (`kept`, ids). Masks do too, since theirs are shares and no colours."""
    if theme.name == DEFAULT:
        return
    of_class = lambda name: theme.ground if name in GROUND else theme.over if name in OVER else theme.plain
    for style in root.iter(f'{SVG}style'):
        if style.text:
            style.text = RULE.sub(lambda m: f'.{m[1]}{{{_colours(m[3], of_class(m[2]))}}}', style.text)

    def walk(el, change):
        name = el.get('id') or ''
        if not isinstance(el.tag, str) or el.tag in (f'{SVG}mask', f'{SVG}clipPath') or name.endswith('.art') or name in kept:
            return
        for key in PAINTS:
            if '#' in (el.get(key) or ''):
                el.set(key, _colours(el.get(key), change))
        if el.tag == f'{SVG}image':
            el.set('href', _picture(el.get('href') or '', change))
        for child in el:
            walk(child, change)

    for top in root:
        name = top.get('id') if isinstance(top.tag, str) else None
        walk(top, theme.over if name in MULTIPLIED else theme.ground if name == 'terrain' else theme.plain)


# ---- the sheet -----------------------------------------------------------------------------------------------------------

def files(name):
    """[(id, blend mode, file)] of a theme's paper, in the order they lie on the map."""
    return [(f'{LAYER}.{part}', mode, f'{FOLDER}/{name}-{part}.jpg') for part, mode in BLENDS]


def split(share):
    """(what darkens, what lightens) of a sheet given as its share of the flat paper: times the one, divided by one minus the other."""
    return np.minimum(share, 1), 1 - 1 / np.maximum(share, 1)


def lay(layer, name):
    """Puts the links to the sheet into the map's layer for it, which is locked in Inkscape: it lies over everything else."""
    layer.getparent().set(LOCKED, 'true')
    for i, mode, path in files(name):
        etree.SubElement(layer, f'{SVG}image', id=i, x='0', y='0', width='512', height='512', preserveAspectRatio='none',
                         href=UP + path, style=f'mix-blend-mode:{mode}')


def missing(name, repo='.'):
    """Which files of a theme's paper are not there, as a sentence, or None."""
    gone = [path for _, _, path in files(name) if not os.path.exists(os.path.join(repo, path))]
    return f'{" and ".join(gone)} not found: get them back with git, or make them with ./mgpy tools/style/paper.py' if gone else None


def _links(root):
    return [e for e in root.iter(f'{SVG}image') if (e.get('href') or '').startswith(UP + FOLDER + '/')]


def embed(root, repo='.'):
    """Puts the sheet itself in place of the links. SystemExit when the map has none or a file is not there: its picture would be flat."""
    links = _links(root)
    if not links:
        raise SystemExit('the map was composed before it got its paper: run compose first')
    for el in links:
        path = el.get('href')[len(UP):]
        try:
            with open(os.path.join(repo, path), 'rb') as fh:
                data = fh.read()
        except FileNotFoundError:
            raise SystemExit(f'the paper is missing: {path} not found. Get it back with git, or make it with ./mgpy tools/style/paper.py') from None
        el.set('href', 'data:image/jpeg;base64,' + base64.b64encode(data).decode('ascii'))


def flat(root):
    """Takes the links out: the map on flat paper."""
    for el in _links(root):
        el.getparent().remove(el)
    return root


def make(tokens, repo='.'):
    """Writes the paper files of every theme from the sheet. Returns their paths."""
    with Image.open(os.path.join(repo, FOLDER, 'sheet.webp')) as im:
        sheet = np.asarray(im.convert('RGB')) / 255
    share, out = sheet / np.median(sheet.reshape(-1, 3), 0), []
    for name in themes(tokens):
        for (_, _, path), part in zip(files(name), split(Theme(tokens, name).sheet(share))):
            data = io.BytesIO()
            Image.fromarray(np.uint8(np.round(part * 255))).save(data, 'JPEG', quality=85, subsampling=0, optimize=True)
            atomic_write(os.path.join(repo, path), data.getvalue())
            out.append(path)
    return out
