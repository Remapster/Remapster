"""A finished map as an SVG without any picture in it, for the SVG pack (pack.py, SPEC 61). Our own code.

map.svg has its shades and fades twice, as pictures and as shapes (SPEC 41). `make` keeps the shapes, and does without the other pictures:
- the paper sheet goes, and the flat paper under the map stays as its plain background. On none, the fades of water and ways would be patches,
  as they are shapes in the colour of the paper, and on a dark page no wall could be seen
- the paper round names on dark ground, in map.svg a part of a mask, is a filter on a copy of the names (`paper_round`)
- the markers are traced from their PNG (`traced`)
- the wear of a banner, a picture of noise, is traced as well
Text stays text. The fonts are files in `FONTS`, as seen from the folder of the maps. Their names there have no [wght] as in the
repository: Inkscape does not find a file with brackets in its name."""
import base64
import functools
import io
import re

import numpy as np
import shapely
from lxml import etree
from PIL import Image

from . import addon
from . import vectors as V

SVG, XLINK = V.SVG, addon.HREFS[1]
PNG = 'data:image/png;base64,'
FONTS = '../fonts/'
FACES = (('Crimson Pro', '200 900', 'normal', 'CrimsonPro.ttf'), ('Crimson Pro', '200 900', 'italic', 'CrimsonPro-Italic.ttf'),
         ('Uncial Antiqua', '400', 'normal', 'UncialAntiqua-Regular.ttf'))
FACE = "@font-face{{font-family:'{}';font-weight:{};font-style:{};src:url('" + FONTS + "{}') format('truetype')}}"
LOOSE = re.compile(r'url\((?![\'"]?(?:#|' + re.escape(FONTS) + '))|@import|data:')      # what a file of the pack must not have: a link to anything else
FINE, COLOURS, EASE = 4, 24, 1.0        # of a traced marker: cells for a px of it, its colours, and how many cells an edge may move


class Picture(ValueError):
    """A picture, or a link to one, is left in the SVG."""


def glow_of(element, name):
    """A <use> of `element` that shows only the paper round it."""
    return etree.fromstring(f'<use xmlns="{SVG[1:-1]}" id="{name}" href="#{element}" filter="url(#paper-round)"/>')


def paper_round(root, tokens):
    """The paper that shows round names and banners on dark ground (style guide N-09), under all lines, as the mask rm-halo lets it show."""
    from . import compose as C
    halo, css = tokens['halo'], V.Map(root).css
    of = ['labels.on-tint'] if addon.by_id(root, 'labels.on-tint') is not None else []
    for mask in [e for e in root.iter(f'{SVG}mask') if (e.get('id') or '').startswith('rm-light.')]:
        of.append(mask.get('id').removeprefix('rm-light.'))
        for light in root.findall(f'.//{SVG}g[@mask="url(#{mask.get("id")})"]'):
            addon.drop(light)                     # the paper is all round this banner here
    if of:
        root.find(f'{SVG}defs').append(C.fragment(C.glow_filter('paper-round', halo['spread_px'], halo['blur_px'], css['rm-f-paper']['fill'], tokens))[0])
        group = etree.Element(f'{SVG}g', {'id': 'paper-round', 'opacity': f'{halo["strength"]:g}'})
        if clip := addon.by_id(root, 'shading').get('clip-path'):
            group.set('clip-path', clip)
        group.extend(glow_of(name, f'paper-round.{n}') for n, name in enumerate(of))
        addon.by_id(root, 'steps').addprevious(group)


@functools.cache
def traced(data, fine=FINE, colours=COLOURS):
    """The shapes of a PNG, in its px: flat colours side by side, whose edges lie between its px and not along them."""
    with Image.open(io.BytesIO(data)) as im:
        im = im.convert('RGBA')
    a = np.asarray(im, float) / 255
    a = np.dstack([a[..., :3] * a[..., 3:], a[..., 3]])            # so that what is see-through gives no colour to its edge
    big = np.dstack([np.asarray(Image.fromarray(a[..., i].astype(np.float32)).resize((im.width * fine, im.height * fine), Image.Resampling.BICUBIC)) for i in range(4)])
    solid = big[..., 3] > 0.5
    flat = np.uint8(np.clip(big[..., :3] / np.maximum(big[..., 3:], 0.01), 0, 1) * 255 + 0.5)
    few = Image.fromarray(flat[solid][None]).quantize(colours, method=Image.Quantize.MEDIANCUT, kmeans=4, dither=Image.Dither.NONE)
    of = np.full(solid.shape, -1)
    of[solid] = np.asarray(few)[0]
    runs = {}
    for y, row in enumerate(of):
        ends = np.flatnonzero(np.diff(row, prepend=-2, append=-2))
        for x0, x1 in zip(ends, ends[1:]):
            if row[x0] >= 0:
                runs.setdefault(int(row[x0]), []).append(shapely.box(x0, y, x1, y + 1))
    areas = shapely.coverage_simplify([shapely.union_all(r) for r in runs.values()], EASE)
    palette = few.getpalette()
    out = []
    for colour, area in zip(runs, areas):
        fill = '#%02x%02x%02x' % tuple(palette[3 * colour:3 * colour + 3])
        out.append(f'<path fill="{fill}" stroke="{fill}" d="{V.path_d(area, 1)}"/>')       # the line closes the seam to the next colour
    return f'<g transform="scale({1 / fine:g})" stroke-width="0.6" stroke-linejoin="round">{"".join(out)}</g>'


def wear(root):
    """The wear of a banner, a small picture of noise in its symbol (SPEC 41), as shapes."""
    for e in [e for s in root.iter(f'{SVG}symbol') for e in s.iter(f'{SVG}image')]:
        data = base64.b64decode(e.get('href').removeprefix(PNG))
        with Image.open(io.BytesIO(data)) as im:
            x, y, kx, ky = float(e.get('x') or 0), float(e.get('y') or 0), float(e.get('width')) / im.width, float(e.get('height')) / im.height
        e.addprevious(etree.fromstring(f'<g xmlns="{SVG[1:-1]}" transform="matrix({kx:g} 0 0 {ky:g} {x:g} {y:g})">{traced(data, 1, 8)}</g>'))
        addon.drop(e)


def markers(root):
    """The markers that targets.add_markers laid on the map, as shapes: one symbol for each kind of them."""
    defs, names = root.find(f'{SVG}defs'), {}
    for e in list(addon.by_id(root, 'markers')):
        data = base64.b64decode(e.get('href').removeprefix(PNG))
        if data not in names:
            names[data] = f'marker-{len(names) + 1}'
            with Image.open(io.BytesIO(data)) as im:
                size = im.size
            defs.append(etree.fromstring(f'<symbol xmlns="{SVG[1:-1]}" id="{names[data]}" viewBox="0 0 {size[0]} {size[1]}">{traced(data)}</symbol>'))
        e.tag = f'{SVG}use'
        e.set('href', f'#{names[data]}')


def check(text):
    """Stops unless the SVG has no picture and no link to anything but itself and the fonts."""
    root = etree.fromstring(text, etree.XMLParser(huge_tree=True))
    for e in addon.elements(root):
        kind = etree.QName(e).localname
        if kind in ('image', 'feImage', 'foreignObject', 'script'):
            raise Picture(f'has a <{kind}> in {addon.place(e)}')
        for key, value in e.attrib.items():
            if key in addon.HREFS and not value.startswith('#') or LOOSE.search(value):
                raise Picture(f'{addon.place(e)} has a link to {value[:40]}')
        if kind == 'style' and (found := LOOSE.search(e.text or '')):
            raise Picture(f'its style has {found[0]}')
    ids = {e.get('id') for e in addon.elements(root)}
    if lost := {i for e in addon.elements(root) for i in addon.points_at(e)} - ids:
        raise Picture(f'points at {", ".join(sorted(lost))}, which it does not have')


def make(root, repo):
    """The SVG of a map.svg with its markers, as bytes (an output of targets.py)."""
    from .compose import load_tokens
    paper_round(root, load_tokens(repo))
    wear(root)
    addon.one_version(root)
    markers(root)
    addon.without_idle(root)
    for e in addon.elements(root):
        if etree.QName(e).localname == 'metadata':
            addon.drop(e)                  # it is for mapgen
        elif e.get(XLINK) and e.get('href'):
            del e.attrib[XLINK]
    style = next(root.iter(f'{SVG}style'))
    style.text = '\n'.join(FACE.format(*f) for f in FACES) + '\n' + re.sub(r'/\*.*?\*/\n?', '', style.text, flags=re.S)
    etree.cleanup_namespaces(root)
    out = etree.tostring(root, encoding='utf-8', xml_declaration=True)
    check(out)
    return out
