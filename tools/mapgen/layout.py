"""The agents' pixel space and the two layouts of drawing.svg and decor.svg (SPEC.md section 25). Our own code.

Everything a drawing agent reads or writes is in px of the 2048 px map. The Python code works in map units (512 wide,
PX px each). This module is the one boundary between them: `read` turns an agent's SVG into map units, and the `px_*`
functions turn what `agent-in` places, and what the checks report, into px.

The area layout (viewBox 0 0 2048 2048): one top-level <g> per area of the place, holding that area's pieces.

    <g id="woodworkers-guild" data-name="Woodworkers' Guild">
      <rect id="floor-149" data-layer="interiors" class="rm-s-room" x="1200" y="640" width="96" height="64"/>
      <polyline id="wall-388" class="rm-s-wall_built" points="1200,640 1296,640"/>
      <path id="ledge-232" class="rm-s-wall_built" d="M1200,704 L1296,704"/>
    </g>

`data-layer` says which layer a piece is on, for level, kind and stacking; without it a floor is on floor-L0, a wall or
a ledge on `walls`. In decor.svg every child of an area names its layer. Strokes use the px classes (rm-s-*).

The layer layout (viewBox 0 0 512 512), of the maps finished before: one top-level group per layer, map units, rm-m-*
classes. `read` returns such a file as it is, so those maps check and compose as before. An area file comes out the
same way: layer groups in map units, with each piece's area in `data-area`.
"""
import copy
import json
import math
import os
import re

from lxml import etree

PX = 4                                     # px of the 2048 px map per map unit
SIZE = 2048
NS = 'http://www.w3.org/2000/svg'
XLINK = 'http://www.w3.org/1999/xlink'
STYLE_ID = 'rm-tokens'
DRAWING_LAYERS = ['context', 'interiors', 'buildings', 'walls', 'walls-hidden', 'slopes', 'doors', 'decorations']
DECOR_LAYERS = ['water', 'stairs', 'landmarks', 'decorations']
TREES = ('canopy', 'tree', 'conifer', 'palm', 'tree-bare', 'tree-jungle', 'tree-adoulin', 'bush', 'bamboo', 'pine')           # what a wood can be of (L-07)
CHAINS = ('crystal-chain',)               # what compose lays along a line, data-chain (L-06)
DECOR_ALWAYS = ('landmarks', 'decorations')
# The map draws no door symbols (2026-12-19): pieces on this layer are read into their own group, which compose skips
# and names in compose.json, never drawn as decorations. Stairs are the decorator's again since 2026-12-23 (F-08).
DECOR_DROPPED = ('doors',)
OLD_LAYERS = ('doors', 'buildings', 'decorations')       # the decorator's since SPEC 18, not the cartographer's
LINE_LAYERS = ('walls', 'walls-hidden', 'slopes')         # their pieces are lines: walls, ledges, the lines north of slopes (H-03)
FLOOR_LAYER = re.compile(r'floor-L\d+$')
# A piece's id: its kind and a number (hand-drawn: wall-388), or a traced line's id from walls.svg (wall-t3f9a,
# wall-t3f9ax2 on a hash collision; geolines.walls), kept when the line is copied, moved or made a ledge (ledge-t3f9a);
# a cut adds .1, .2, ... (wall-t3f9a.2, wall-388.1.2).
PIECE = re.compile(r'(floor|wall|ledge)-(t[0-9a-f]+(x\d+)?|\d+)(\.\d+)*$')
SLUG = re.compile(r'[a-z0-9]+(-[a-z0-9]+)*$')
UNSORTED = ('unsorted', 'Not sorted into areas yet')
SHAPES = {'path', 'polygon', 'polyline', 'line', 'rect', 'circle', 'ellipse'}
LENGTHS = {'rect': ('x', 'y', 'width', 'height', 'rx', 'ry'), 'circle': ('cx', 'cy', 'r'),
           'ellipse': ('cx', 'cy', 'rx', 'ry'), 'line': ('x1', 'y1', 'x2', 'y2'), 'use': ('x', 'y', 'width', 'height')}
SIZED = ('stroke-width', 'stroke-dasharray', 'stroke-dashoffset')     # lengths only the token classes may set

_NUM = r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?'
_ARGS = {'M': 2, 'L': 2, 'H': 1, 'V': 1, 'Z': 0, 'C': 6, 'S': 4, 'Q': 4, 'T': 2, 'A': 7}


# ---- numbers and path data -------------------------------------------------------------------------------------------

def num(v):
    """A number as short text: 250, 250.25."""
    v = round(float(v), 6)
    return str(int(v)) if v == int(v) else repr(v)


def path_commands(d):
    """Path data as [(command letter, [numbers])], one entry per repeat; an arc's flags may be run together. ValueError
    on anything else."""
    out, i, cmd = [], 0, None
    gap, number = re.compile(r'[\s,]*'), re.compile(_NUM)
    d = d or ''

    def take(pattern, what):
        nonlocal i
        i = gap.match(d, i).end()
        m = pattern.match(d, i)
        if not m:
            raise ValueError(f'path: {what} expected at {d[i:i + 12]!r}')
        i = m.end()
        return m.group(0)
    while True:
        i = gap.match(d, i).end()
        if i >= len(d):
            return out
        if d[i].isalpha():
            cmd = d[i]
            i += 1
            if cmd.upper() not in _ARGS:
                raise ValueError(f'path: unknown command {cmd!r}')
        elif cmd is None or cmd in 'Zz':
            raise ValueError('path: number before a command')
        args = []
        for k in range(_ARGS[cmd.upper()]):
            flag = cmd in 'Aa' and k in (3, 4)
            args.append(float(take(re.compile('[01]') if flag else number, 'a 0 or 1 flag' if flag else 'a number')))
        out.append((cmd, args))
        if cmd in 'Mm':
            cmd = 'L' if cmd == 'M' else 'l'


def path_text(commands):
    return ' '.join(c + ','.join(num(v) for v in args) for c, args in commands)


def arc_points(p0, args, steps=32):
    """The points of an SVG arc after its start p0 (SVG 1.1 F.6.5), `steps` to a full turn, ending on its end exactly."""
    rx, ry, phi, large, sweep, x, y = args
    rx, ry = abs(rx), abs(ry)
    x0, y0 = p0
    if (x0, y0) == (x, y):
        return []
    if not rx or not ry:
        return [(x, y)]
    c, s = math.cos(math.radians(phi)), math.sin(math.radians(phi))
    dx, dy = (x0 - x) / 2, (y0 - y) / 2
    a, b = c * dx + s * dy, -s * dx + c * dy
    grow = math.sqrt(max((a / rx) ** 2 + (b / ry) ** 2, 1.0))
    rx, ry = rx * grow, ry * grow
    q = (a / rx) ** 2 + (b / ry) ** 2
    k = math.sqrt(max(1 / q - 1, 0.0)) * (1 if bool(large) != bool(sweep) else -1)
    ca, cb = k * rx * b / ry, -k * ry * a / rx
    cx, cy = c * ca - s * cb + (x0 + x) / 2, s * ca + c * cb + (y0 + y) / 2
    t0 = math.atan2((b - cb) / ry, (a - ca) / rx)
    turn = math.atan2((-b - cb) / ry, (-a - ca) / rx) - t0
    if sweep and turn <= 0:
        turn += 2 * math.pi
    elif not sweep and turn >= 0:
        turn -= 2 * math.pi
    n = max(int(math.ceil(abs(turn) / (2 * math.pi) * steps - 1e-9)), 1)
    out = []
    for i in range(1, n):
        t = t0 + turn * i / n
        u, v = rx * math.cos(t), ry * math.sin(t)
        out.append((cx + c * u - s * v, cy + s * u + c * v))
    return out + [(x, y)]


def _path_scaled(d, k):
    out = []
    for c, a in path_commands(d):
        a = [v * k if c not in 'Aa' or i not in (2, 3, 4) else v for i, v in enumerate(a)]
        out.append((c, a))
    return out


def _closes(commands):
    """One open subpath of absolute commands that returns to its start: closed, though it has no Z."""
    if not commands or any(c in 'Zz' or c.islower() or (c == 'M' and i) for i, (c, _) in enumerate(commands)):
        return False
    c, a = commands[-1]
    return len(commands) > 2 and c not in 'HV' and a[-2:] == commands[0][1]


def _transform_scaled(text, k):
    def one(m):
        kind, v = m.group(1), [float(t) for t in re.findall(_NUM, m.group(2))]
        v = [t * k if kind == 'translate' or i else t for i, t in enumerate(v)]
        return f'{kind}({" ".join(num(t) for t in v)})'
    return re.sub(r'(translate|rotate)\s*\(([^)]*)\)', one, text)


def scale_element(el, k, count=None):
    """Every coordinate and length of a shape or <use> times k, in place. `count` ([whole, all]) counts the shapes'
    numbers as they were written. ValueError on one that is no number."""
    tag = etree.QName(el).localname
    seen = []
    if tag == 'path':
        cmds = path_commands(el.get('d', ''))
        seen = [v for c, a in cmds for i, v in enumerate(a) if c not in 'Aa' or i not in (2, 3, 4)]
        el.set('d', path_text(_path_scaled(el.get('d', ''), k)))
    elif tag in ('polygon', 'polyline'):
        seen = [float(t) for t in re.findall(_NUM, el.get('points', ''))]
        v = [num(t * k) for t in seen]
        el.set('points', ' '.join(f'{a},{b}' for a, b in zip(v[0::2], v[1::2])))
    for name in LENGTHS.get(tag, ()):
        if el.get(name) is not None:
            try:
                v = float(el.get(name))
            except ValueError:
                raise ValueError(f'{name}="{el.get(name)}" is not a plain number') from None
            seen += [v] if tag != 'use' else []
            el.set(name, num(v * k))
    if tag == 'use' and el.get('transform'):
        el.set('transform', _transform_scaled(el.get('transform'), k))
    if count is not None:
        count[0] += sum(v == int(v) for v in seen)
        count[1] += len(seen)


# ---- reading ---------------------------------------------------------------------------------------------------------

class Doc:
    """A drawing.svg or decor.svg in map units, its layers as top-level groups (`root`). `px`: it was written in the
    area layout; `source`: the file as written, without the prepared <defs>, for the element rules; `errors`: what is
    wrong with that layout; `whole`: [coordinates on whole px, all coordinates]."""

    def __init__(self, root, source=None):
        self.root, self.source, self.px = root, root if source is None else source, source is not None
        self.errors, self.whole = [], [0, 0]


BY_HAND, REMOVED = 'data-by-hand', 'removed'      # on a shape of decor.svg that a person changed ("1") or removed (docs/mapgen/EDITOR.md)
TONE = 'data-tone-'                     # on drawing.svg's root: the tone points an agent set (tone.py)


def parse(path):
    return etree.parse(path, etree.XMLParser(resolve_entities=False, no_network=True)).getroot()


def viewbox(root):
    return [float(t) for t in re.findall(_NUM, root.get('viewBox', ''))]


def is_px(root):
    """In the area layout: an <svg> whose viewBox is the 2048 px map."""
    return viewbox(root) == [0, 0, SIZE, SIZE]


def px_folder(folder):
    """A sandbox agent-in filled in px: its frame.json gives px per yalm. (One from before SPEC 25 is in map units.)"""
    p = os.path.join(folder, 'frame.json')
    if not os.path.exists(p):
        return False
    with open(p, encoding='utf-8') as fh:
        return json.load(fh).get('units') == 'px'


def local(el):
    return etree.QName(el).localname if isinstance(el.tag, str) else None


def read(path, kind='drawing'):
    """The Doc of a drawing.svg (`kind` drawing) or decor.svg (decor). Raises what lxml raises when it does not parse."""
    root = parse(path)
    return from_px(root, kind) if local(root) == 'svg' and is_px(root) else Doc(root)


def from_px(root, kind='drawing'):
    """An area-layout document as a Doc in map units, its pieces sorted into layers."""
    doc = Doc(etree.Element(f'{{{NS}}}svg', nsmap={None: NS, 'xlink': XLINK}), root)
    doc.root.set('viewBox', '0 0 512 512')
    for k in root.attrib:
        if k.startswith(TONE):                            # the cartographer's tone points (tone.py), in yalms
            doc.root.set(k, root.get(k))
    bad = {}                                              # rule -> the names that break it: one error per rule

    def wrong(rule, name):
        bad.setdefault(rule, []).append(name)
    for side in ('width', 'height'):
        if root.get(side) not in (None, str(SIZE), f'{SIZE}px'):
            wrong(f'the root\'s width and height must be {SIZE}', f'{side}="{root.get(side)}"')
    layers = {}
    for g in list(root):
        tag = local(g)
        if tag in (None, 'desc', 'title'):
            continue
        if tag == 'defs':
            _check_defs(g, wrong)
            root.remove(g)
            continue
        if tag != 'g':
            wrong('every piece goes in the group of its area', g.get('id') or f'<{tag}>')
            continue
        aid = g.get('id') or ''
        if not SLUG.match(aid) or PIECE.match(aid):
            wrong('a top-level group is an area: give it a short id such as victory-square', aid or 'a group with no id')
        elif aid in DRAWING_LAYERS + DECOR_LAYERS + list(DECOR_DROPPED) or FLOOR_LAYER.match(aid):
            wrong('top-level groups are areas, not layers: put the layer in each piece\'s data-layer', aid)
        for k in g.attrib:
            if k not in ('id', 'data-name'):
                wrong('an area group has only an id and a data-name', f'{aid} ({k})')
        for el in g:
            if local(el) in (None, 'desc', 'title') or el.get(BY_HAND) == REMOVED:
                continue
            layer = (_drawing_layer if kind == 'drawing' else _decor_layer)(el, wrong)
            twin = copy.deepcopy(el)
            twin.tail = '\n'
            twin.attrib.pop('data-layer', None)
            twin.set('data-area', aid)
            _piece_from_px(twin, doc, wrong)
            layers.setdefault(layer, []).append(twin)
    if kind == 'drawing':
        order = sorted((n for n in layers if FLOOR_LAYER.match(n)), key=lambda n: int(n[7:])) + DRAWING_LAYERS
    else:
        order = DECOR_LAYERS
        layers = {**{n: [] for n in DECOR_ALWAYS}, **layers}
    for name in [n for n in order if n in layers] + [n for n in layers if n not in order]:
        g = etree.SubElement(doc.root, f'{{{NS}}}g', id=name)
        g.extend(layers[name])
    for rule, names in bad.items():
        more = f' and {len(names) - 8} more' if len(names) > 8 else ''
        doc.errors.append(('structure', f'{rule}: {", ".join(names[:8])}{more}', None))
    return doc


def _check_defs(defs, wrong):
    for el in defs:
        if local(el) is None:
            continue
        if local(el) != 'style' or el.get('id') != STYLE_ID or re.search(r'@|url\(', el.text or ''):
            wrong(f'<defs> holds only the <style id="{STYLE_ID}"> agent-in wrote', el.get('id') or f'<{local(el)}>')


def _drawing_layer(el, wrong):
    """A piece's layer, from its data-layer or its name; what does not fit is noted and placed by its class."""
    name, layer = el.get('id') or f'a <{local(el)}> with no id', el.get('data-layer')
    if local(el) == 'g':
        wrong('an area group holds its pieces themselves, no groups', name)
    if layer in OLD_LAYERS or layer in ('stairs', 'water'):
        return layer                                      # not the cartographer's: kept on its layer
    m = PIECE.match(el.get('id') or '')
    if not m:
        wrong('name each piece by its kind and a number, such as floor-149, wall-388 or ledge-232, or keep a traced '
              'line\'s id from walls.svg (wall-t3f9a; a cut piece wall-t3f9a.1)', name)
    if layer is not None and not (FLOOR_LAYER.match(layer) or layer in DRAWING_LAYERS):
        wrong('data-layer is floor-L0, floor-L1, ..., context or interiors for a floor, walls or walls-hidden for a '
              'wall or ledge, slopes for the line north of a gradual slope', f'{name} ({layer})')
        layer = None
    filled = any(c.startswith('rm-f-') for c in (el.get('class') or '').split())
    floor = m.group(1) == 'floor' if m else filled or layer not in (None, *LINE_LAYERS)
    if layer is None:
        layer = 'floor-L0' if floor else 'walls'
    elif m and floor != (layer not in LINE_LAYERS):
        wrong('a floor goes on a floor layer, a wall or ledge on walls or walls-hidden', f'{name} ({layer})')
    if (layer == 'slopes') != ('rm-s-slope' in (el.get('class') or '').split()):
        wrong('the line north of a gradual slope has data-layer="slopes" and the class rm-s-slope; a wall or ledge has neither', name)
    if floor and layer != 'interiors' and not filled:
        wrong('a floor outside `interiors` has a fill class (rm-f-floor_built); a room\'s outline needs '
              'data-layer="interiors"', name)
    return layer


def _decor_layer(el, wrong):
    layer = el.get('data-layer')
    if layer in DECOR_DROPPED:
        return layer
    if layer not in DECOR_LAYERS:
        wrong(f'each element in an area names its layer, data-layer="{"|".join(DECOR_LAYERS)}"',
              (el.get('id') or f'<{local(el)}>') + (f' ({layer})' if layer else ''))
        return 'decorations'
    if 'rm-s-wood' in (el.get('class') or '').split() and (el.get('data-tree') not in TREES or layer != 'decorations'):
        wrong(f'the outline of a wood is on decorations and names its kind of tree, data-tree="{"|".join(TREES)}"', el.get('id') or f'<{local(el)}>')
    for e in el.iter():
        if e.get('data-chain') and (e.get('data-chain') not in CHAINS or layer != 'decorations' or local(e) not in ('path', 'polyline')):
            wrong(f'a chain is a line on decorations with data-chain="{"|".join(CHAINS)}"', e.get('id') or f'<{local(e)}>')
    return layer


def _piece_from_px(piece, doc, wrong):
    """The piece's shapes in map units, its px stroke classes as their map-unit twins (rm-s-* to rm-m-*), and a shape
    that returns to its start closed."""
    for el in piece.iter():
        tag = local(el)
        if tag is None:
            continue
        name = piece.get('id') or el.get('id') or f'<{tag}>'
        if el is not piece and el.get('data-layer'):
            wrong('data-layer goes on the element directly in the area group', name)
        for k in SIZED:
            if el.get(k) is not None:
                wrong('widths and dashes come from the token classes, never from attributes', f'{name} ({k})')
        cls = (el.get('class') or '').split()
        if any(re.match(r'rm-mt?-', c) for c in cls):
            wrong('use the px stroke classes, rm-s-..., not rm-m-...', name)
        if cls:
            el.set('class', ' '.join('rm-m-' + c[5:] if c.startswith('rm-s-') else c for c in cls))
        try:
            scale_element(el, 1 / PX, doc.whole)
        except ValueError as e:
            wrong('a shape cannot be read', f'{name}: {e}')
            for k in ('d', 'points', *LENGTHS.get(tag, ())):
                el.attrib.pop(k, None)
        if tag == 'path' and _closes(path_commands(el.get('d', ''))):
            el.set('d', el.get('d') + ' Z')
        elif tag == 'polyline':
            pts = el.get('points', '').split()
            if len(pts) > 3 and pts[0] == pts[-1]:
                el.tag = f'{{{NS}}}polygon'
                el.set('points', ' '.join(pts[:-1]))


# ---- writing ---------------------------------------------------------------------------------------------------------

# No role draws with them (style guide): compose's two, the stencils', and two that only older decor has.
SHADES = ('floor_edge', 'pit', 'mountain_wash', 'edge_glow', 'water_city',
          'wave_red', 'wave_green', 'wave_blue', 'wave_purple', 'mesh', 'mesh_ground')


def role_css(css, had=''):
    """px_css for a role that draws: without SHADES, but for those its earlier file (`had`, the text) has."""
    return re.sub(r'^\.rm-[fc]-(%s)\{[^}]*\}\n' % '|'.join(SHADES), lambda m: m[0] if m[1] in had else '', px_css(css), flags=re.M)


def px_css(css, classes=None):
    """The rules of tokens.css an agent may use: the px strokes, the fills and the stroke colours (or only `classes`)."""
    rules = re.findall(r'^\.(rm-[sfc]-[A-Za-z0-9_-]+)(\{[^}]*\})', css, re.M)
    return '\n'.join(f'.{n}{body}' for n, body in rules if classes is None or n in classes) + '\n'


CARTOGRAPHER_CLASSES = ('rm-f-floor_built', 'rm-f-floor_field', 'rm-s-wall_built', 'rm-s-wall', 'rm-s-water_edge',
                        'rm-s-room', 'rm-s-detail', 'rm-s-room_below', 'rm-s-slope', 'rm-f-paper', 'rm-s-trail')          # paper and trail: a covered way, its sides


def _document(css, body):
    return (f'<svg xmlns="{NS}" width="{SIZE}" height="{SIZE}" viewBox="0 0 {SIZE} {SIZE}">\n'
            f'<defs><style id="{STYLE_ID}">\n{css}</style></defs>\n{body}</svg>\n')


def _attr(text):
    return str(text).replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')


def prepared(css, areas=()):
    """The file an agent starts from: the 2048 px canvas, the styles and an empty group per area (id, name). It draws
    nothing: the editor wants no scripted pre-fill."""
    return _document(css, ''.join(f'<g id="{a}" data-name="{_attr(name)}">\n</g>\n' for a, name in areas))


def without_styles(text):
    """A file's text without the prepared styles, which follow tokens.css."""
    return re.sub(rf'<defs><style id="{STYLE_ID}">.*?</style></defs>', '', text, count=1, flags=re.S)


def areas_of(root):
    """[(id, data-name)] of the area groups of an area-layout drawing, in order."""
    return [(g.get('id'), g.get('data-name') or g.get('id')) for g in root if local(g) == 'g' and g.get('id')]


def to_px(text, kind, css, area=None):
    """A layer-layout drawing.svg or decor.svg (text) in the area layout, every shape the same: px, data-layer, px
    stroke classes. A drawing's pieces get names (floor-1, wall-1, ...) and keep their old id as data-name. `area`
    (layer, element in map units) -> (area id, name) sorts them; without it all go in `unsorted`, for the agent to
    sort. Text already in the area layout comes back as it is."""
    root = etree.fromstring(text.encode('utf-8'), etree.XMLParser(resolve_entities=False, no_network=True))
    if is_px(root):
        return text
    groups, names, count = {}, {}, {'floor': 0, 'wall': 0}
    for g in root:
        layer = g.get('id') if local(g) == 'g' else None
        if not layer:
            continue
        pieces = [el for el in g if local(el) not in (None, 'desc', 'title')]
        if kind == 'drawing':                             # pieces stand in the area themselves
            pieces = [el for p in pieces for el in p.iter() if local(el) in SHAPES | {'use'}]
        for el in pieces:
            aid, name = area(layer, el) if area else UNSORTED
            twin = copy.deepcopy(el)
            if kind == 'drawing' and layer not in OLD_LAYERS:
                what = 'wall' if layer in LINE_LAYERS else 'floor'
                count[what] += 1
                if twin.get('id'):
                    twin.set('data-name', twin.get('id'))
                twin.set('id', f'{what}-{count[what]}')
            if kind == 'decor' or layer not in ('floor-L0', 'walls'):
                twin.set('data-layer', layer)
            for s in twin.iter():
                if local(s) is None:
                    continue
                if s.get('class'):
                    s.set('class', re.sub(r'\brm-m-', 'rm-s-', s.get('class')))
                scale_element(s, PX)
                if local(s) == 'desc' and s.text:
                    s.text = px_text(s.text)
            twin.tail = None
            names.setdefault(aid, name)
            out = etree.tostring(twin, encoding='unicode')
            groups.setdefault(aid, []).append(re.sub(rf' xmlns(:\w+)?="({NS}|{XLINK})"', '', out)
                                              .replace('xlink:href=', 'href='))
    return _document(css, ''.join(f'<g id="{a}" data-name="{_attr(names[a])}">\n' + '\n'.join(els) + '\n</g>\n'
                                  for a, els in groups.items()))


# ---- JSON and text ---------------------------------------------------------------------------------------------------

def labels_scaled(doc, k):
    """The labels of labels.json with every position and length times k: anchor.map, the label's offset, wrap and path,
    the leader's points, an arrow's ends, length and gap."""
    def pts(v):
        return [pts(t) for t in v] if isinstance(v, list) else _short(v * k)
    out = copy.deepcopy(doc)
    for lab in out:
        for part, keys in (('anchor', ('map',)), ('label', ('offset', 'wrap', 'path')), ('leader', ('points',)),
                           ('arrow', ('from', 'to', 'length', 'gap'))):
            for key in keys:
                if isinstance(lab.get(part), dict) and lab[part].get(key) is not None:
                    lab[part][key] = pts(lab[part][key])
    return out


def _short(v):
    v = round(v, 6)
    return int(v) if v == int(v) else v


def read_labels(path):
    """(labels in map units, they were in px) of a labels.json; ([], None) when there is none. One that says
    `"units": "px"` is in px; the finished maps' are in map units."""
    if not os.path.exists(path):
        return [], None
    with open(path, encoding='utf-8') as fh:
        doc = json.load(fh)
    labels = doc.get('labels', []) if isinstance(doc, dict) else doc
    px = isinstance(doc, dict) and doc.get('units') == 'px'
    return (labels_scaled(labels, 1 / PX) if px else labels), px


def px_labels(text):
    """labels.json (text) in px."""
    doc = json.loads(text)
    if isinstance(doc, dict) and doc.get('units') == 'px':
        return doc
    labels = doc.get('labels', []) if isinstance(doc, dict) else doc
    out = {'units': 'px', 'labels': labels_scaled(labels, PX)}
    if isinstance(doc, dict) and doc.get('removed'):        # by a person (SPEC 50)
        out['removed'] = labels_scaled(doc['removed'], PX)
    if isinstance(doc, dict) and doc.get('glow'):           # by a person too, in px whatever the units of the labels are
        out['glow'] = doc['glow']
    for lab in out['labels'] + out.get('removed', []):
        if isinstance(lab.get('note'), str):              # where the game map prints it
            lab['note'] = px_text(lab['note'])
    return out


def px_box(b):
    return [_short(round(v * PX, 1)) for v in b]


def units_box(entry):
    """The box a note or finding applies to, in map units, or None. Findings of the drawing agents are in px and say so
    (`units`)."""
    b = (entry.get('applies_to') or {}).get('box')
    return [v / PX for v in b] if b and entry.get('units') == 'px' else b


def px_entry(entry, person=False):
    """A note or finding in px: its box and the map-unit coordinates its words give. An editor's remark (`person`) is an
    instruction in their own words, which may give px, map units or only directions: its words stay as written, and
    only a place marked as map units gets its px added beside it (`px_gloss`). A role's finding without `units` was
    written in map units, so its coordinates become px (`px_text`). `units` is left out of what it returns."""
    entry, px = {k: v for k, v in entry.items() if k != 'units'}, entry.get('units') == 'px'
    if px:
        return entry
    words = px_gloss if person else px_text
    out = {k: words(v) if k in ('text', 'why', 'reason') and isinstance(v, str) else copy.deepcopy(v)
           for k, v in entry.items()}
    if units_box(entry):
        out['applies_to']['box'] = px_box(units_box(entry))
    return out


_N = r'-?\d+(?:\.\d+)?'
_R = rf'{_N}(?:-\d+(?:\.\d+)?)?'                         # a number or a range, 350-395
_AREA = r'(?:m\.u\.|(?:map )?units)[²2]'
_UNITS = r'(?: (?:in )?map units)?'                     # (248, 330) map units: the label becomes px too
_COORDS = re.compile('|'.join((
    rf'\({_R}, ?{_R}\){_UNITS}',                          # (248, 330), (350-395, 222-242)
    rf'(?<![\d.]){_N}, ?{_N} to {_N}, ?{_N}{_UNITS}',     # 411.1,235.6 to 413.7,241.6
    rf'\bbox {_N}(?:,? {_N}){{3}}{_UNITS}',               # box 10 20 30 40
    rf'\[{_N}(?:, {_N}){{3}}\]{_UNITS}',                  # [10, 20, 30, 40]
    rf'\b[uv](?: ?[<>=]| ) ?{_N}(?: ?(?:-|to) ?{_N})?',   # u 262-282, v>240 (not v2)
    rf'(?<![\d.,])\d[\d,]*(?:\.\d+)? {_AREA}',           # 2,046 m.u.²
    rf'(?<![\d.]){_N} (?:map )?units')))                 # 8 map units
_IN_PX = re.compile(r' ?px\b')                           # (912,1668) px: in px already
_MU = r'(?:map units|m\.u\.)'
_MARKED = re.compile('|'.join((                          # a place an editor marks as map units
    rf'(?:\({_R}, ?{_R}\)|(?<![\d.]){_N}, ?{_N} to {_N}, ?{_N}|\bbox {_N}(?:,? {_N}){{3}}|\[{_N}(?:, {_N}){{3}}\]) ?'
    rf'(?:in )?{_MU}',                                    # (103, 417) map units, box 10 20 30 40 in map units
    rf'\b[uv](?: ?[<>=]| ) ?{_N}(?: ?(?:-|to) ?{_N})?',   # u 262-282: u and v are map-unit axes
    rf'(?<![\d.,])\d[\d,]*(?:\.\d+)? {_MU}[²2]',         # 2,046 m.u.²
    rf'(?<![\d.]){_N} map units')))                      # 8 map units


def px_text(text):
    """Words written in map units with their coordinates in px: pairs, boxes, `u` and `v` ranges, lengths and areas in
    map units. Heights, lengths in yalm, ids and whatever is marked px already stay."""
    def one(m):
        t = m.group(0)
        if _IN_PX.match(text, m.end()):
            return t
        if re.search(_AREA + '$', t):
            return num(round(float(t.split()[0].replace(',', '')) * PX * PX, 1)) + ' px²'
        t = re.sub(r'(?<![\d.])' + _N if t[0] in '([b-' else r'(?<![\d.])\d+(?:\.\d+)?',
                   lambda n: num(round(float(n.group(0)) * PX, 1)), t)
        return re.sub(r'(?:map )?units', 'px', t)
    return _COORDS.sub(one, text)


def px_gloss(text):
    """An editor's words as written, with the px of each place they mark as map units added after it: '(103, 417) map
    units' reads '(103, 417) map units (412, 1668 px)', 'u 262-282' reads 'u 262-282 (x 1048-1128 px)'. Numbers in px
    or unmarked stay as they are: a note may give either, and only its writer knows which."""
    def one(m):
        t = m.group(0)
        if t[0] in 'uv':
            n = re.sub(r'\d+(?:\.\d+)?', lambda n: num(round(float(n.group(0)) * PX, 1)), t[1:].lstrip())
            return f'{t} ({"x" if t[0] == "u" else "y"} {n} px)'
        px = re.sub(r' (?:in )?px', ' px', px_text(re.sub(_MU, 'map units', t)))
        return f'{t} ({re.sub(r"[][()]", "", px)})'
    return _MARKED.sub(one, text)


def px_geojson(doc):
    """A GeoJSON document with its coordinates in px."""
    def pts(c):
        return [pts(t) for t in c] if isinstance(c, (list, tuple)) else _short(round(c * PX, 2))
    out = {**doc, 'units': 'px of the 2048 px map (x east, y south)', 'features': []}
    for f in doc['features']:
        g = f.get('geometry')
        out['features'].append({**f, 'geometry': {**g, 'coordinates': pts(g['coordinates'])} if g else g})
    return out


def px_measures(m):
    """A check's measures with every `at` and `box` in px."""
    if isinstance(m, dict):
        return {k: (px_box(v) if k in ('at', 'box') and v else px_measures(v)) for k, v in m.items()}
    return [px_measures(v) for v in m] if isinstance(m, (list, tuple)) else m
