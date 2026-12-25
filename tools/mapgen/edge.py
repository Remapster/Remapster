"""The torn, burnt edge of a map (SPEC 48). Our own code.

A map ends at one outline, traced from Spalose's torn margins (assets/edge/torn.svg), and outside it is nothing. Along it the paper
is burnt: the outline again, drawn inside itself as strokes from wide and faint to narrow, multiplied over the map, and a dark line
on the rim. All of it is shapes. Towns keep a straight edge (`torn` says which map has which).

compose does it last (`lay`), and `off` undoes it to the byte. Whoever looks at map.svg for a role or a check calls `off` first:
they see the whole sheet, and a drawing never has to do with the edge.
"""
import os
import re

from lxml import etree

from . import paper, zonefile

FILE = 'assets/edge/torn.svg'
LAYER = 'edge'
OUTLINE, CLIP = 'rm-torn', 'rm-clip-torn'
# Straight and torn against the type in zone.json, as the hand-drawn maps are (docs/ornaments/survey.md): Outer Ra'Kaznar [U1], and zones
# that have no zone.json, Heavens Tower and the Dynamis [D] towns; ships, the ferries' and airships' ways, and Leafallia are no towns.
STRAIGHT = {242, 275, 294, 295, 296, 297}
TORN = {1, 3, 46, 47, 58, 59, 220, 221, 223, 224, 225, 226, 227, 228, 281}
SVG = '{http://www.w3.org/2000/svg}'
INK = '{http://www.inkscape.org/namespaces/inkscape}'
MAPGEN = '{urn:remapster}mapgen'
REF = f'url(#{CLIP})'


def torn(key, repo='.'):
    """Whether the map has the torn edge: every map but those of a town. An alternate goes by its own zone."""
    zone = zonefile.resolve(key, repo)[0]
    if zone in STRAIGHT | TORN:
        return zone in TORN
    return zonefile.style_of(key, repo)[1] != 'city'


def drawn(head):
    """Whether the start of a map.svg, as text, says that it is torn."""
    return bool(re.search(r'<rm:mapgen [^>]*\bedge="torn"', head))


def outline(repo='.'):
    """(the outline's path, map units to one of its units)."""
    root = etree.parse(os.path.join(repo, FILE)).getroot()
    return root.find(f'{SVG}path[@id="torn"]').get('d'), 512 / float(root.get('viewBox').split()[2])


def _clip(el, blended):
    """Ends an element at the outline. A clip on a group shuts it off from what lies under it, so where something in the group
    blends with that, its parts are clipped one by one. What has a clip already ends inside the grid (compose.end_at_grid)."""
    if not isinstance(el.tag, str) or el.get('display') == 'none' or el.get('clip-path'):
        return
    if any(e in blended for e in el.iterdescendants()):
        for child in el:
            _clip(child, blended)
    else:
        el.set('clip-path', REF)


def lay(root, tokens, theme, repo='.'):
    """Tears a composed map, in the colours of its theme."""
    path, k = outline(repo)
    look = tokens['edge']
    width = lambda px: f'{px / tokens["units"]["px_per_map_unit"] / k:g}'
    colour = lambda name, change: paper._hex(change(paper.rgb(look[name]['colour'])))
    blended = {e for e in root.iter(f'{SVG}*') if 'mix-blend-mode' in (e.get('style') or '')}
    for g in root.findall(f'{SVG}g'):
        _clip(g, blended)
    defs = root.find(f'{SVG}defs')
    etree.SubElement(defs, f'{SVG}path', id=OUTLINE, transform=f'scale({k:g})', d=path)
    etree.SubElement(etree.SubElement(defs, f'{SVG}clipPath', id=CLIP), f'{SVG}use', href=f'#{OUTLINE}')
    layer = etree.SubElement(root, f'{SVG}g', {'id': LAYER, INK + 'groupmode': 'layer', INK + 'label': LAYER, paper.LOCKED: 'true'})
    burn = etree.SubElement(layer, f'{SVG}g', {'id': f'{LAYER}.burn', 'fill': 'none', 'stroke': colour('burn', theme.over), 'stroke-linejoin': 'round',
                                              'clip-path': REF, 'style': 'mix-blend-mode:multiply'})
    for reach, share in look['burn']['strokes']:
        etree.SubElement(burn, f'{SVG}use', {'href': f'#{OUTLINE}', 'stroke-width': width(2 * reach), 'stroke-opacity': f'{share:g}'})
    etree.SubElement(layer, f'{SVG}use', {'id': f'{LAYER}.rim', 'href': f'#{OUTLINE}', 'fill': 'none', 'stroke': colour('rim', theme.plain),
                                          'stroke-width': width(look['rim']['width_px']), 'stroke-linejoin': 'round'})
    next(root.iter(MAPGEN)).set('edge', 'torn')


def off(root):
    """The map before `lay`: the whole sheet."""
    for mark in root.iter(MAPGEN):
        mark.attrib.pop('edge', None)
    for el in root.xpath('//*[@clip-path=$ref]', ref=REF):
        del el.attrib['clip-path']
    for el in root.xpath('//*[@id=$a or @id=$b]', a=OUTLINE, b=CLIP) + root.xpath('/*/*[@id=$layer]', layer=LAYER):
        el.getparent().remove(el)
    return root
