"""python -m tools.addon.ships

The pictures of what the addon draws live, from the stencils of the maps (`live` in assets/style/tokens.json), so that a ship has one
drawing: writes addons/remapster2/themes/paper/paper/icons/<name>.svg. Run it when a stencil changed, then make paper.zip again
(addons/remapster2/themes/GUIDE.md). The colours get the names that themes change, as in the maps (tools/mapgen/colour_names.py)."""
import json
import os

from lxml import etree

from tools.mapgen.colour_names import LINES, PALETTE

REPO = os.path.realpath(os.path.join(os.path.dirname(__file__), '..', '..'))
ICONS = 'addons/remapster2/themes/paper/paper/icons'
SVG = '{http://www.w3.org/2000/svg}'


def shape(el, strokes):
    """An element of a stencil, with the names of its colours for its classes and its line as attributes."""
    classes = el.get('class', '').split()
    fill = next((PALETTE[c[5:]] for c in classes if c.startswith('rm-f-')), None)
    line = next((c[5:] for c in classes if c.startswith('rm-s-')), None)
    if len(classes) != bool(fill) + bool(line) or not classes:
        raise SystemExit(f'the addon has no colours for the classes "{el.get("class", "")}" of a ship')
    out = {'class': ' '.join([f'fill-{fill}'] * bool(fill) + ([f'stroke-{LINES[line]}'] if line else []))}
    if not fill:
        out['fill'] = 'none'
    if line:
        s = strokes[line]
        out |= {'stroke-width': f'{s["width_px"]:g}', 'stroke-linecap': s['cap'], 'stroke-linejoin': s['join']}
    out |= {k: v for k, v in el.attrib.items() if k != 'class'}
    return f'<{etree.QName(el).localname} ' + ' '.join(f'{k}="{v}"' for k, v in out.items()) + '/>'


def pictures(repo=REPO):
    """{name: svg} of each stencil that the addon shows live."""
    with open(os.path.join(repo, 'assets/style/tokens.json'), encoding='utf-8') as fh:
        tokens = json.load(fh)
    out = {}
    for name in [n for n, s in tokens['stencils'].items() if isinstance(s, dict) and s.get('live')]:
        symbol = etree.parse(os.path.join(repo, 'assets/stencils', f'{name}.svg')).find(f'.//{SVG}symbol')
        shapes = [shape(e, tokens['strokes']) for e in symbol.iter(f'{SVG}*') if e is not symbol and etree.QName(e).localname not in ('title', 'g')]
        out[name] = '\n'.join([f'<svg xmlns="{SVG[1:-1]}" viewBox="{symbol.get("viewBox")}">', *shapes, '</svg>', ''])
    return out


def main():
    for name, svg in pictures().items():
        with open(os.path.join(REPO, ICONS, f'{name}.svg'), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(svg)
        print(f'wrote {ICONS}/{name}.svg')


if __name__ == '__main__':
    main()
