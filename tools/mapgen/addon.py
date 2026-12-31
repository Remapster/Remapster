"""`mg compose-addon`: what the addon draws a map from (SPEC 41): the map as plain shapes, and its labels as data.

map.svg holds each picture, mask and blur twice, once as it is and once as shapes (vectors.py). This keeps the shapes,
takes the labels and their leaders out, which the addon draws upright whichever way the map is turned, and drops what the
target `addon` leaves out (assets/targets/addon.json, SPEC 56) and what no renderer reads. It needs nothing but the map.svg, and
its output is not committed."""
import argparse
import json
import os
import re

from lxml import etree

from . import colour_names, edge, paper, targets
from . import vectors as V
from .imgio import atomic_write

SVG = V.SVG
HREFS = 'href', '{http://www.w3.org/1999/xlink}href'
FORMAT = 2                 # of both files: a new number when the addon has to read them another way
TOKENS = os.path.join(os.path.dirname(__file__), '..', '..', 'assets', 'style', 'tokens.json')
AT_REST = {'fill-opacity': '1', 'stroke-opacity': '1', 'letter-spacing': 'normal', 'text-transform': 'none'}
TEXT = ('font-family', 'font-size', 'font-weight', 'font-style', 'fill', 'fill-opacity', 'text-transform', 'letter-spacing')


def elements(root):
    return [e for e in root.iter() if isinstance(e.tag, str)]


def drop(el):
    """Takes an element out; the text after it is only space between elements."""
    if el.getparent() is not None:
        el.getparent().remove(el)


def points_at(el):
    """The ids an element points at."""
    for key, value in el.attrib.items():
        yield from re.findall(r'url\(#([^)]+)\)', value)
        if key in HREFS and value.startswith('#'):
            yield value[1:]


def by_id(root, i):
    return next((e for e in elements(root) if e.get('id') == i), None)


def projection(root, name):
    """The map's zone, number, and how the game's positions fall on it, from its own metadata."""
    at = next((e for e in elements(root) if etree.QName(e).localname == 'mapgen'), None)
    if at is None or not at.get('vectors'):
        raise SystemExit(f'{name}: composed before map.svg had the vector versions; compose the map again')
    if at.get('vectors') != V.VERSION:
        raise SystemExit(f'{name}: its vector versions are of kind {at.get("vectors")}, not {V.VERSION}; compose the map again')
    # u = scale * x - off_x, v = -scale * n - off_y (frame.project): map units, 0 to 512, of a position in yalm
    return {'map': at.get('map'), 'zone': int(at.get('zone')), 'map_id': int(at.get('map_id')), 'size': 512,
            'scale': int(at.get('scale')) / 5, 'off_x': int(at.get('off_x')), 'off_y': int(at.get('off_y'))}


def labels(root):
    """The generated labels, taken out of the map, each with its look: [{id, lines: [{text, x, y}], anchor, rotate, ...}]. Arrows
    stay, since they show a direction on the map, and so does what an editor wrote in labels.art."""
    gen, doc, out = by_id(root, 'labels.gen'), V.Map(root), []
    legend = by_id(root, targets.PARTS['legend'])     # its box stays a shape, and its names are drawn as the labels are
    for t in [t for part in (gen, legend) if part is not None for t in part.iter(f'{SVG}text')]:
        look = {k: v for k in TEXT if (v := doc.style(t, k)) is not None and v != AT_REST.get(k)}
        turn = re.fullmatch(r'(?:rotate\((\S+) \S+ \S+\) ?)?(?:matrix\((\S+) 0 0 1 \S+ 0\))?', t.get('transform') or '')
        lines = [{'text': ''.join(s.itertext()), 'x': float(s.get('x')), 'y': float(s.get('y')),
                  **({'font-size': size} if (size := V.Map.style(doc, s, 'font-size')) else {})} for s in t.iterchildren(f'{SVG}tspan')]      # a sea's name has one for each letter inside
        if not turn or not lines:
            raise SystemExit(f'the label {t.get("id")} is written in a way compose-addon does not know')
        out.append({'id': t.get('id'), 'class': t.get('class', '').split()[0], 'anchor': t.get('text-anchor', 'start'),
                    'rotate': float(turn[1] or 0), **({'wide': float(turn[2])} if turn[2] else {}), 'opacity': float(t.get('opacity') or 1),
                    'on_tint': t.getparent().get('id').startswith('labels.on-tint'), 'style': look, 'lines': lines})
        drop(t)
    for glow in [] if gen is None else [e for e in gen.iter(f'{SVG}use') if re.fullmatch(r'labels\.glow(\.\d+)?', e.get('id') or '')]:
        drop(glow)
    return out


def leaders(root, ids):
    """The lines from the labels `ids` to their places, taken out of the map: [{label, points, colour, width, opacity, start}], the
    points from the place to the label. draw.leader_svg writes each as the group `<label>.leader`: the line, then the mark at its start."""
    gen, doc, out = by_id(root, 'labels.gen'), V.Map(root), []

    def ink(el, key):
        return {'colour': doc.style(el, key), 'opacity': float(doc.style(el, f'{key}-opacity') or 1) * float(doc.style(el, 'opacity') or 1),
                **({'width': float(doc.style(el, 'stroke-width'))} if key == 'stroke' else {})}

    for g in [] if gen is None else [g for g in gen.iter(f'{SVG}g') if (g.get('id') or '').endswith('.leader')]:
        line, *marks = g
        found = {'label': g.get('id')[:-len('.leader')], 'points': points(line), **ink(line, 'stroke')}
        for m in marks:
            if m.tag == f'{SVG}circle':
                found['start'] = {'r': float(m.get('r')), **ink(m, 'stroke' if 'rm-m-leader' in m.get('class') else 'fill')}
            else:
                found['start'] = {'points': points(m), **ink(m, 'fill')}
        if found['label'] in ids:                     # an editor hid the label: its line would lead nowhere
            out.append(found)
        drop(g)
    return out


def points(el):
    return [[round(float(v), 2) for v in p] for p in V.SR.element_rings(el)[0][0]]


def whole_lines(root):
    """The lines on to the edge of the map, past the grid where map.svg ends them: the addon draws its grid on past the 15 cells,
    with no ruler and letters on the map, and a coast would stop there in the middle of the sea's edge."""
    for e in elements(root):
        if e.get('clip-path') == f'url(#{V.GRID_CLIP})':
            del e.attrib['clip-path']
            if e.tag == f'{SVG}g':                # compose made it only for the clip
                for line in list(e):
                    line.tail = e.tail
                    e.addprevious(line)
                drop(e)


def without_live(root):
    """Drops what the addon shows where it is in the game now, such as a ship, and draws by itself."""
    for e in elements(root):
        if e.get('data-live'):
            drop(e)


def leave_out(root, names):
    """Takes out of a map.svg what a target does without (targets.PARTS)."""
    for name in names:
        if name == 'torn-edge':
            edge.off(root)
        elif name == 'ships':
            without_live(root)
        elif (el := by_id(root, targets.PARTS[name])) is not None:
            drop(el)
            if name == 'legend':                      # the lines of the grid ended at it
                by_id(root, 'grid.lines').attrib.pop('clip-path', None)


def one_version(root):
    """The shapes in place of what they stand for, and nothing an editor hid."""
    for e in elements(root):
        if e.get(V.FOR) == V.PICTURE:
            drop(e)
        elif e.get(V.FOR) == V.ADDON:
            e.attrib.pop('display', None)
        elif e.get('display') == 'none':
            drop(e)
    masks = {e.get('id'): e for e in root.iter(f'{SVG}mask') if e.find(f'.//{SVG}image') is not None}
    for e in elements(root):
        if (e.get('mask') or '')[5:-1] in masks:
            del e.attrib['mask']
    for m in masks.values():
        drop(m)


def without_idle(root):
    """Drops the definitions and the empty groups that nothing uses, and then those that only they used. Returns the ids in use."""
    while True:
        used = {i for e in elements(root) for i in points_at(e)}
        idle = [e for d in root.iter(f'{SVG}defs') for e in d if isinstance(e.tag, str) and e.tag != f'{SVG}style' and e.get('id') not in used]
        idle += [g for g in root.iter(f'{SVG}g') if not len(g) and g.get('id') not in used]
        if not idle:
            return used
        for e in idle:
            drop(e)


def trimmed(root):
    """Drops metadata, comments, the marks of the editors' programs, and definitions, groups, rules and ids nothing uses."""
    for e in elements(root):
        if not e.tag.startswith(SVG) or etree.QName(e).localname in ('metadata', 'title', 'desc'):
            drop(e)
    used = without_idle(root)
    all_ = elements(root)
    names = {f'.{c}' for e in all_ for c in (e.get('class') or '').split()} | {f'#{e.get("id")}' for e in all_ if e.get('id')}
    for style in root.iter(f'{SVG}style'):
        rules = re.findall(r'([^{}]+)\{([^}]*)\}', re.sub(r'/\*.*?\*/', '', style.text or '', flags=re.S))
        rules = [(s.strip(), body) for s, body in rules if s.strip() in names or s.strip()[0] not in '.#']
        style.text = ''.join(f'{s}{{{body}}}' for s, body in rules)
        used |= {s[1:] for s, _ in rules if s[0] == '#'}
    for e in all_:
        for key in list(e.attrib):
            if key.startswith('data-') or key[0] == '{' and key != HREFS[1] or key == 'id' and e.get('id') not in used \
                    or key == HREFS[1] and e.get('href'):
                del e.attrib[key]
    etree.cleanup_namespaces(root)


def check(root, name):
    """Stops with what the addon could not draw."""
    all_ = elements(root)
    for e in all_:
        if e.tag == f'{SVG}image' or any('data:' in v for v in e.attrib.values()):
            raise SystemExit(f'{name}: a picture is left' + (f' in {where}' if (where := place(e)) else '')
                             + '; the addon draws shapes only. One in an .art layer has to go by hand')
        if e.get('filter'):
            raise SystemExit(f'{name}: a filter is left' + (f' in {where}' if (where := place(e)) else '') + ', which the addon has no time for')
    have = {e.get('id') for e in all_}
    lost = sorted({i for e in all_ for i in points_at(e)} - have)
    if lost:
        raise SystemExit(f'{name}: it points at {", ".join(lost)}, which it does not have')


def place(el):
    return next((e.get('id') for e in (el, *el.iterancestors()) if e.get('id')), None)


def build(path):
    """(the addon's SVG as text, its data) of a map.svg."""
    return built(path)[:2]


def built(path):
    """The same, and {(layer, colour)} of what has no name for the addon's themes."""
    root = etree.parse(path, etree.XMLParser(huge_tree=True, remove_comments=True)).getroot()
    data = {'format': FORMAT, **projection(root, path)}
    leave_out(root, targets.load('addon')['leave_out'])
    whole_lines(root)
    one_version(root)
    data['labels'] = labels(root)
    data['leaders'] = leaders(root, {t['id'] for t in data['labels']})
    without_idle(root)                                # such as those of a banner: the wear of Tavnazia's is a picture
    check(root, path)                                 # before the ids go, so that it can say where
    with open(TOKENS, encoding='utf-8') as tokens, open(path, encoding='utf-8') as head:
        look = json.load(tokens), paper.drawn(head.read(1 << 16))
    colour_names.name_labels(data['labels'], *look)
    without = colour_names.name(root, *look)
    trimmed(root)
    check(root, path)
    root.set('data-format', str(FORMAT))
    return etree.tostring(root, encoding='unicode') + '\n', data, without


def main(argv):
    from .bundle import work_root
    p = argparse.ArgumentParser(prog='mapgen compose-addon', description='Make what the addon draws a map from: <zone>-<id>.svg, its '
                                'shapes without pictures, masks of pictures or filters, and <zone>-<id>.json, its labels with their leaders and where the '
                                'game\'s positions fall on it. From map.svg alone; nothing of it is committed (SPEC 41).')
    p.add_argument('maps', nargs='+', help='maps (246, 9/3), or map.svg files')
    p.add_argument('--out', help='the folder for the files (default: addon/ in the work root)')
    a = p.parse_args(argv)
    out = a.out or os.path.join(work_root(), 'addon')
    os.makedirs(out, exist_ok=True)

    def make(path):
        svg, data, without = built(path)
        name = os.path.join(out, f'{data["zone"]}-{data["map_id"]}')
        atomic_write(f'{name}.svg', svg)
        atomic_write(f'{name}.json', json.dumps(data, ensure_ascii=False, indent=1) + '\n')
        return (f'{data["map"]}: {name}.svg ({len(svg.encode()) // 1024} KB) and .json ({len(data["labels"])} labels, {len(data["leaders"])} leaders)'
                + (f'\n  no theme of the addon can change {", ".join(f"{colour} in {layer}" for layer, colour in sorted(without))}' if without else ''))
    return targets.each(a.maps, make)
