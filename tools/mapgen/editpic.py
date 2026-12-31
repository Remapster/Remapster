"""The pictures of the map editor, and the drawing of one label, title or compass, and of the signs (docs/mapgen/EDITOR.md). Our own code.

The page shows the composed map in layers: `below`, the map without what is edited live, then the labels, title and compass as SVG,
then the grid, the paper and the torn edge. Everything comes from map.svg and from the code that compose draws with (draw.label_svg,
title.py, compass.py), in the colours of the map's theme, so that the page looks as the map does after the next compose.

The pictures lie in build/edit/pics/<zone>-<id>/<stamp>/ of the checkout. `pics` names them at once and `path` makes one when it is
asked for, so whoever loads a page waits for none that it does not show yet.
"""
import copy
import functools
import hashlib
import io
import json
import math
import os
import re
import shutil
import subprocess
import tempfile
import threading

import numpy as np
from lxml import etree
from PIL import Image

from . import arrowfade as AF
from . import compass as CO
from . import compose as C
from . import draw as D
from . import edge as EG
from . import editdecor
from . import glow as G
from . import layout as LY
from . import mapnumbers as MN
from . import paper as PR
from . import picture as P
from . import signs as SG
from . import title as T
from .bundle import Bundle
from .imgio import atomic_write

VERSION = 4                         # of the pictures: another number makes them all again
FOLDER = 'build/edit/pics'
STAMP = re.compile('[0-9a-f]{12}')
KEEP = 3                            # stamps of a map: `whole` of the map before a compose is one
SMALL, LARGE = 2048, 4096           # px of `below`: the one to begin with, and the sharp one
OUTSIDE = '#1b1b1d'                 # what lies outside a torn edge: the page's own ground
BELOW, SHARP, GRID, EDGE, WHOLE = 'below.png', 'below-large.png', 'grid.png', 'edge.png', 'whole.png'
# For the shapes of decor.svg, which the page then draws by itself: the ground alone, and the lines over it. The glow is between the two
BARE, BARE_SHARP, LINES, LINES_SHARP = 'bare.png', 'bare-large.png', 'lines.png', 'lines-large.png'
LAND = {BARE: SMALL, BARE_SHARP: LARGE, LINES: SMALL, LINES_SHARP: LARGE}
PICTURES = BELOW, SHARP, GRID, EDGE, WHOLE, *LAND
GROUND = 'water', 'terrain', 'shading'                                  # the layers under the light of the red arrows (compose.light_under)
WAYS = 'steps.gen.ways'                                                  # and one group of a layer over it
LIVE = 'labels.gen', 'ornaments.gen', 'grid.gen', 'texture.gen'         # what `below` is without
SVG = C.SVG
HALO = 'url(#rm-halo)'
# (type, style) of an entry and what a person calls it, in the order of the list. floor_link is not in it: compose writes none.
STYLES = [('exit', 'label.exit', 'Exit'), ('exit', 'label.exit.city', 'Exit of a city'), ('exit', 'label.exit.field', 'Exit to a field'),
          ('exit', 'label.exit.residential', 'Residential Area'), ('place', None, 'Place'), ('building', None, 'Building'),
          ('region', None, 'Region'), ('door', None, 'Door'), ('water_name', None, 'River or lake'), ('sea', None, 'Sea'),
          ('relief_name', None, 'Hill or cliff'), ('callout', None, 'Callout'), ('note', None, 'Note')]

_rsvgs = threading.Semaphore(3)     # pictures drawn at once
_locks, _guard, _reading = {}, threading.Lock(), threading.Lock()


# ---- what is read once --------------------------------------------------------------------------------------------------

_files = {}


def _kept(path, read):
    """`read(path)`, again only when the file changed."""
    at = os.stat(path)
    mark = at.st_mtime_ns, at.st_size
    got = _files.get((path, read))
    if not got or got[0] != mark:
        got = _files[path, read] = mark, read(path)
    return got[1]


def _json(path):
    with open(path, encoding='utf-8') as fh:
        return json.load(fh)


def _text(path):
    with open(path, encoding='utf-8') as fh:
        return fh.read()


def _sha(path):
    with open(path, 'rb') as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def _text(path):
    with open(path, encoding='utf-8') as fh:
        return fh.read()


def _tokens(repo):
    return _kept(os.path.join(repo, C.TOKENS), _json)


_namer = functools.lru_cache(None)(C.zone_namer)


def _theme(bundle):
    return PR.Theme(_tokens(bundle.repo), PR.theme_of(bundle.map, bundle.repo))


def _themed(tokens, theme):
    """The tokens with the paper's colour as the map has it."""
    paper = {**tokens['palette']['paper'], 'value': PR._hex(theme.paper)}
    return {**tokens, 'palette': {**tokens['palette'], 'paper': paper}}


# ---- the pictures -------------------------------------------------------------------------------------------------------

def _map(bundle):
    path = os.path.join(bundle.zone, 'map.svg')
    if not os.path.exists(path):
        raise SystemExit(f'{bundle.map} has no map.svg yet: compose it first')
    return path


def folder(bundle, stamp=''):
    return os.path.join(bundle.repo, *FOLDER.split('/'), bundle.map.replace('/', '-'), stamp)


def stamp_of(bundle):
    """What the pictures are made of, as a short hash."""
    theme = PR.theme_of(bundle.map, bundle.repo)
    of = [_map(bundle)] + [p for _, _, f in PR.files(theme) if os.path.exists(p := os.path.join(bundle.repo, f))]
    return hashlib.sha256(' '.join([str(VERSION), theme, *(_kept(p, _sha) for p in of)]).encode()).hexdigest()[:12]


def pics(bundle):
    """The names of a map's pictures as it is now, for `path`, and what the page needs to draw over them: `css` (tokens.css)
    and `glow` (the usual ones, glow.usual) in the colours of the map's theme, and `line_fade` of the tokens. `paper` has files of the repository."""
    stamp, theme = stamp_of(bundle), _theme(bundle)
    here = folder(bundle, stamp)
    if not os.path.isdir(here):
        os.makedirs(here, exist_ok=True)
        old = sorted((e for e in os.scandir(folder(bundle)) if STAMP.fullmatch(e.name) and e.name != stamp), key=lambda e: -e.stat().st_mtime)
        for e in old[KEEP - 1:]:
            shutil.rmtree(e.path, ignore_errors=True)
    with open(_map(bundle), encoding='utf-8') as fh:
        torn = EG.drawn(fh.read(4096))
    sheet = {i.rpartition('.')[2]: f for i, _, f in PR.files(theme.name)}
    return {'stamp': stamp, 'size': LARGE, 'below': BELOW, 'below_large': SHARP, 'grid': GRID, 'edge': EDGE if torn else None,
            'paper': None if PR.missing(theme.name, bundle.repo) else sheet, 'whole': WHOLE, 'bare': BARE, 'bare_large': BARE_SHARP,
            'lines': LINES, 'lines_large': LINES_SHARP, 'css': css(bundle), 'glow': glows(bundle),
            'line_fade': _tokens(bundle.repo)['red_arrow']['glow']['line_fade']}


def path(bundle, stamp, name):
    """The file of a picture of `pics`, made now when it is not there. None for a name that is none, and for one of an older map
    that was not made in time."""
    if name not in PICTURES or not STAMP.fullmatch(stamp):
        return None
    out = os.path.join(folder(bundle, stamp), name)
    if not os.path.exists(out) and stamp == stamp_of(bundle):
        _once(out, lambda: _make(bundle, stamp, name))
    return out if os.path.exists(out) else None


def _once(out, make):
    """Writes the file `out` from the bytes that `make` gives; whoever asks for it meanwhile waits for it."""
    with _guard:
        lock = _locks.setdefault(out, threading.Lock())
    with lock:
        if not os.path.exists(out):
            data = make()
            os.makedirs(os.path.dirname(out), exist_ok=True)
            atomic_write(out, data)


def _make(bundle, stamp, name):
    if name in (BELOW, SHARP):
        src = os.path.join(folder(bundle, stamp), 'below.svg')
        _once(src, lambda: _below(bundle))
        with open(src, 'rb') as fh:
            svg = fh.read()
        if name == SHARP:                        # nobody waits for this one, so the ground for `draw` comes with it
            _tint(bundle, stamp)
        return _png(svg, SMALL if name == BELOW else LARGE)
    if name in (LINES, LINES_SHARP):
        with open(_lines_svg(bundle, stamp), 'rb') as fh:
            return _png(fh.read(), LAND[name])
    if name in LAND:
        return _png(etree.tostring(_land(bundle, False)), LAND[name])
    if name == WHOLE:
        with _rsvgs, open(_map(bundle), 'rb') as fh:
            img = P.render(fh.read(), bundle.repo)
        data = io.BytesIO()
        img.save(data, 'PNG', compress_level=1)
        return data.getvalue()
    return _png(_grid(bundle) if name == GRID else _edge(bundle), LARGE)


def _png(svg, size):
    with _rsvgs:
        return subprocess.run(['rsvg-convert', '-w', str(size), '-h', str(size)], input=svg, stdout=subprocess.PIPE, check=True).stdout


def _read(bundle):
    return etree.parse(_map(bundle), etree.XMLParser(huge_tree=True)).getroot()


def _bare(root):
    """The map without the paper and colours round its symbols and labels, and without what only the addon draws."""
    for el in root.xpath('//*[@data-for="addon"] | //*[@id="rm-halo"] | //*[starts-with(@id, "rm-glow.")] | //*[starts-with(@mask, "url(#rm-glow.")]'):
        el.getparent().remove(el)
    for el in root.xpath('//*[@mask=$m]', m=HALO):
        del el.attrib['mask']
    return root


def _below(bundle):
    """The map under its labels. The paper round labels on darker ground is in one mask with the paper round the symbols: that mask
    is made again from the symbols alone, so that a label that moves leaves no pale spot. Of a nation's banner only the glow is in it: the
    page draws the banner itself, over the labels."""
    root, tokens = EG.off(_read(bundle)), _tokens(bundle.repo)
    group = C.by_id(root, C.BANNER_GROUP)
    banners = [] if group is None else [e for e in group if C.is_banner(e)]
    if C.by_id(root, 'labels.on-tint') is not None:             # each symbol says by itself what glow it has
        dark = [(u, d) for u, d in zip(banners, C.banner_ground(root, banners, tokens)) if d.any()]
        C.halo(_bare(root), tokens, (), C.hidden_ids(bundle.map, bundle.repo), False, {}, *zip(*dark))
    for e in banners:
        group.remove(e)
    layer = C.by_id(root, 'ornaments')
    _without(root, LIVE)
    if banners:
        layer.append(group)
    return etree.tostring(root)


def _without(root, ids):
    for el in (C.by_id(root, i) for i in ids):
        if el is not None:
            el.getparent().remove(el)
    return root


def _land(bundle, lines):
    """The map without its labels, its decor and its paper: what is left is see-through, so that the page can lay it over the water. The
    ground alone, or the `lines` and all else that lies over the light of the red arrows, whole also where an arrow crosses them."""
    root = _bare(EG.off(_read(bundle)))
    for el in root.xpath('//*[starts-with(@mask, $m)]', m=f'url(#{AF.MASK}.'):
        del el.attrib['mask']
    ways = C.by_id(root, WAYS)                    # shades of the floor, which compose too keeps under the light
    if ways is not None:
        C.by_id(root, GROUND[-1]).addnext(ways)
    ids = [WAYS] * lines + [lid for lid, _ in C.layer_ids(bundle.repo) if (lid in GROUND) == lines]
    return _without(root, (*LIVE, *editdecor.BARE, 'steps.gen.light', 'paper', *ids))


def _lines_svg(bundle, stamp):
    """The file of what the picture `lines` shows, kept with it: the walls that the page has may be older than map.svg."""
    out = os.path.join(folder(bundle, stamp), 'lines.svg')
    if not os.path.exists(out) and stamp == stamp_of(bundle):
        _once(out, lambda: etree.tostring(_land(bundle, True)))
    return out


@functools.lru_cache(KEEP)
def _lines(path, layers):
    return AF.Lines(etree.parse(path, etree.XMLParser(huge_tree=True)).getroot(), layers)


def _outline(path):
    return editdecor.LIGHT.search(_text(path))[1]


def crossed(bundle, stamp, arrows):
    """For each of the red `arrows`, where its glow fades the picture `lines` of `stamp` (arrowfade.Lines), as path data in map units; ''
    where it crosses no line, and for one that cannot be read. An arrow is the `id` of its stencil, `x`, `y`, `scale` and `transform` of its
    <use> in px, and `width_px` of its glow. None when the picture is of an older map and no longer there."""
    path = STAMP.fullmatch(stamp) and _lines_svg(bundle, stamp)
    if not path or not os.path.exists(path):
        return None
    with _reading:                                # the first one reads the map, and the others wait for it
        lines = _lines(path, tuple(lid for lid, _ in C.layer_ids(bundle.repo)))

    def one(a):
        if a['id'] not in G.ARROWS:
            return ''
        m = np.diag([1 / LY.PX, 1 / LY.PX, 1]) @ AF.matrix(a['transform']) @ [[a['scale'], 0, a['x']], [0, a['scale'], a['y']], [0, 0, 1]]
        reach = a['width_px'] * math.sqrt(abs(np.linalg.det(m[:2, :2])))
        return D.poly_d(lines.crossed(_kept(os.path.join(bundle.repo, D.STENCIL_DIR, f'{a["id"]}.svg'), _outline), m, reach)) if np.isfinite([*m.flat, reach]).all() else ''
    out = []
    for a in arrows:
        try:
            out.append(one(a))
        except (KeyError, TypeError, ValueError, OverflowError):
            out.append('')
    return out


def _alone(root, *parts):
    """`parts` of the map alone, with its styles."""
    out = etree.Element(f'{SVG}svg', viewBox='0 0 512 512', nsmap=root.nsmap)
    out.extend([*map(copy.deepcopy, root.iter(f'{SVG}style')), *parts])
    return out


def _grid(bundle):
    root = EG.off(_read(bundle))
    grid = C.by_id(root, 'grid')
    for el in grid.iter():                       # the page cuts the box of the signs out of it, where that is now
        el.attrib.pop('clip-path', None)
    return etree.tostring(_alone(root, grid))


def _edge(bundle):
    """The torn edge as one picture that lies over the map as it is: the burn, multiplied by the paper here and not by the map under
    it, which near the edge is paper; and outside it the page's own ground, since a layer cannot take away what lies below."""
    root, paper = _read(bundle), _theme(bundle).paper
    layer, line = C.by_id(root, EG.LAYER), C.by_id(root, EG.OUTLINE)
    burn = C.by_id(layer, f'{EG.LAYER}.burn')
    del burn.attrib['style']
    burn.set('stroke', PR._hex(PR.rgb(burn.get('stroke')) * paper))
    defs = etree.Element(f'{SVG}defs')
    clip = C.by_id(root, EG.CLIP)
    defs.extend([line, clip, *C.fragment('<mask id="outside" maskUnits="userSpaceOnUse" x="0" y="0" width="512" height="512">'
                                         f'<rect width="512" height="512" fill="#ffffff"/><use href="#{EG.OUTLINE}" fill="#000000"/></mask>')])
    outside = C.fragment(f'<rect width="512" height="512" fill="{OUTSIDE}" mask="url(#outside)"/>')
    return etree.tostring(_alone(root, defs, *outside, layer))


# ---- the colours of the page --------------------------------------------------------------------------------------------

def _recoloured(theme, elements):
    """`elements` of the labels or ornaments in the theme's colours, by the code that changes the whole map's."""
    root = etree.Element(f'{SVG}svg', nsmap={None: C.NS['svg']})
    etree.SubElement(root, f'{SVG}g', id='labels').extend(elements)
    PR.recolour(root, theme)
    return elements


def css(bundle):
    """tokens.css in the colours of the map's theme."""
    style = etree.Element(f'{SVG}style')
    style.text = _kept(os.path.join(bundle.repo, C.TOKENS_CSS), _text)
    return _recoloured(_theme(bundle), [style])[0].text


def glows(bundle):
    """The usual glows (glow.usual) in the colours of the map's theme. The page draws them as compose does: `label` blended with screen,
    `paper` as paper over the ground, `arrow` as the strokes of tools/style/arrows.py."""
    out = G.usual(_themed(_tokens(bundle.repo), _theme(bundle)))
    out['arrow']['colour'] = PR._hex(_theme(bundle).plain(PR.rgb(out['arrow']['colour'])))
    return out


# ---- the ground under a label -------------------------------------------------------------------------------------------

def _bits(path):
    with Image.open(path) as im:
        return np.asarray(im.convert('1'))


def _tint(bundle, stamp):
    """Where the ground is darker than the plain paper (compose.dark_ground), kept with the map's pictures."""
    out = os.path.join(folder(bundle, stamp), 'tint.png')

    def make():
        data = io.BytesIO()
        with _rsvgs:
            dark = C.dark_ground(_bare(EG.off(_read(bundle))), _themed(_tokens(bundle.repo), _theme(bundle)))
        Image.fromarray(dark).save(data, 'PNG')
        return data.getvalue()
    _once(out, make)
    return _kept(out, _bits)


def _place(text):
    """What says where the letters of a <text> lie, the same for the map's own element and for one drawn now."""
    return text.get('class'), text.get('transform'), text.get('text-anchor'), tuple(
        (t.get('x'), t.get('y'), re.sub(r'\bfill[^;]*;?', '', t.get('style') or ''), ''.join(t.itertext())) for t in text)


def _composed(path):
    """{id: (where its letters lie, whether it lies on darker ground)} of the labels of a map.svg."""
    root = etree.parse(path, etree.XMLParser(huge_tree=True)).getroot()
    return {t.get('id'): (_place(t), t.getparent().get('id').startswith('labels.on-tint')) for t in C.by_id(root, 'labels').iter(f'{SVG}text')}


def _on_tint(tint, lay):
    """Whether the lines of a label lie mostly on `tint`, by a few points of each."""
    x0, _, x1, _ = lay['box']
    pts = []
    for i, line in enumerate(lay['lines']):
        wide = min(D.line_wide(line, lay['size'], lay['look']), x1 - x0)
        left = {'start': x0, 'end': x1 - wide}.get(lay['anchor'], (x0 + x1 - wide) / 2)
        base = lay['top'] + i * lay['line']
        pts.append(np.stack(np.meshgrid(np.linspace(left, left + wide, 48), np.linspace(base - 0.6 * lay['size'], base, 6)), -1).reshape(-1, 2))
    a = math.radians(lay['rotate'] or 0)
    at, turn = np.array([lay['cx'], lay['cy']]), np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])
    n = len(tint)
    x, y = ((np.concatenate(pts) - at) @ turn + at).T * n / 512
    inside = (x >= 0) & (y >= 0) & (x < n) & (y < n)
    return bool(inside.any() and tint[y[inside].astype(int), x[inside].astype(int)].mean() > 0.5)


# ---- one label, title or compass ----------------------------------------------------------------------------------------

def _svg(el):
    """An element as text for the page, without the namespaces, which a page has by itself."""
    return re.sub(r' xmlns(:\w+)?="[^"]*"', '', etree.tostring(el, encoding='unicode', with_tail=False)) if el is not None else ''


SPACES = re.compile(r'((?:<tspan dx="([\d.]+)"> </tspan>)+)<tspan dx="[\d.]+">')


def _spaced(text):
    """A sea's name (draw.letters) as rsvg-convert spaces it: a space alone in a <tspan> has no width there, but it has one in a browser.
    The step to the letter after it says the same to both."""
    return SPACES.sub(lambda m: f'<tspan dx="{float(m[2]) * (m[1].count("<tspan") + 1):g}">', text)


def _px(*v):
    return [round(t * LY.PX, 2) for t in v]


def _label(lab, frame, tokens, theme, name, composed, tint):
    """Drawn of one entry of labels.json, in px."""
    if C._not_xml(lab):
        raise ValueError('it has a character that cannot be drawn')
    o = C.agent_ornament(LY.labels_scaled([lab], 1 / LY.PX)[0])
    lay = D.label_layout(o, frame, tokens, name) if C.label_items({'generated': [o], 'manual': []}) else None
    if lay is None:
        raise ValueError('it has no type that compose draws, or no place on the map')
    part = {e.get('id'): e for e in _recoloured(theme, C.fragment(D.label_svg(o, frame, tokens, name)))}
    text, arrow = part[o['id']], part.get(f'{o["id"]}.arrow')
    was = composed.get(o['id'])
    dark = was[1] if was and was[0] == _place(text) else _on_tint(tint(), lay)
    ends = [re.match(r'M(\S+?),(\S+)', e.get('d')).groups() for e in arrow] if arrow is not None else None       # its tail, its tip
    return {'text': _spaced(_svg(text)), 'leader': _svg(part.get(f'{o["id"]}.leader')), 'arrow': _svg(arrow),
            'says': D.resolve_text((o.get('label') or {}).get('text'), name), 'box': _px(*lay['box']), 'turn': lay['rotate'] or 0,
            'at': _px(lay['cx'], lay['cy']), 'anchor': _px(lay['x'], lay['y']), 'size': round(lay['size'] * LY.PX, 2),
            'on_tint': dark, 'arrow_ends': ends and [_px(*map(float, p)) for p in ends]}


def _by_hand(bundle, name, hand, make):
    """`make(bundle)` for the map as if `hand` were saved in its title.json or compass.json: the bundle has a folder of its own with
    that file in it, so title.py and compass.py read and check it as they do for compose."""
    path = os.path.join(bundle.zone, name)
    if not os.path.exists(path):
        return None
    with tempfile.TemporaryDirectory() as tmp:
        with open(os.path.join(tmp, name), 'w', encoding='utf-8') as fh:
            json.dump({**_kept(path, _json), 'by_hand': hand}, fh)
        there = copy.copy(bundle)
        there.zone = tmp
        try:
            return make(there)
        except (SystemExit, Exception) as e:
            return {'error': str(e).replace(os.path.join(tmp, name), name)}


def _title(bundle):
    got = T.standing(bundle, bundle.repo)
    if not got:
        return None
    title, at, align = got
    return {'svg': _svg(_recoloured(_theme(bundle), [title.drawn(at, align, LY.PX)])[0]), 'box': title.box_at(at, align), 'at': at, 'size': title.size}


def _compass(bundle):
    got = CO.drawn(bundle, _tokens(bundle.repo), bundle.repo)
    if not got:
        return None
    k, _, _, _, x, y = map(float, re.findall(r'[-\d.e]+', got[0].get('transform').partition('(')[2]))
    rose, size = CO.Compass(bundle.repo), round(k * LY.PX, 4)
    at = [round(v * LY.PX + mid * size, 1) for v, mid in ((x, rose.x), (y, rose.y))]
    return {'svg': _svg(_recoloured(_theme(bundle), [got[0]])[0]), 'box': rose.box_at(at, size), 'at': at, 'size': size}


def _signs(bundle, hand):
    """Drawn of the signs of a map, their box and what they replace, with this `by_hand`; None for a map without signs."""
    path = os.path.join(bundle.zone, SG.FILE)
    if not os.path.exists(path):
        return None
    with tempfile.TemporaryDirectory() as tmp:         # as _by_hand; the doors that are signs are in the decor
        decor = os.path.join(bundle.zone, 'decor.svg')
        if os.path.exists(decor):
            shutil.copyfile(decor, os.path.join(tmp, 'decor.svg'))
        there = copy.copy(bundle)
        there.zone = tmp
        try:
            with open(os.path.join(tmp, SG.FILE), 'w', encoding='utf-8') as fh:
                json.dump({**_kept(path, _json), 'generated': _box_again(bundle, path, hand), 'by_hand': hand}, fh)
            got = SG.standing(there, bundle.repo)
            if not got:
                return None
            theme, name = _theme(bundle), _namer(bundle.repo)
            colours = lambda svg: ''.join(_svg(e) for e in _recoloured(theme, C.fragment(svg))) if svg else ''
            out = SG.drawn(there, _tokens(bundle.repo), bundle.repo)
            box = out.pop('box', None)
            return {'signs': {i: {**s, 'svg': colours(s['svg']), 'number': colours(s['number']), 'to': name(got.signs[i]['zone'])} for i, s in out.items()},
                    'box': box and {**box, 'svg': colours(box['svg'])}, 'instead': sorted(got.instead), 'arrows': sorted(got.arrows & set(got.signs))}
        except (SystemExit, Exception) as e:
            return {'error': str(e).replace(os.path.join(tmp, SG.FILE), SG.FILE) or type(e).__name__}


_boxes = {}                          # {path: (what it was worked out for, `generated`)}: it can take seconds


def _box_again(bundle, path, hand):
    """`generated` of signs.json with this by_hand: the box that an editor gives back to the step gets a new place."""
    from . import editdoc
    doc, of = _kept(path, _json), (_kept(path, _sha), json.dumps(hand, sort_keys=True))
    if _boxes.get(path, (None,))[0] != of:
        _boxes[path] = of, editdoc.SIGNS.automatic(bundle, doc, hand)
    return _boxes[path][1]


def _numbered(bundle, labels):
    """The labels with the second lines of the exits. A line may count the exits of several labels, so those of labels.json that are
    not asked for count too, as they were saved."""
    path = os.path.join(bundle.zone, 'labels.json')
    doc = LY.px_labels(_kept(path, _text)) if os.path.exists(path) else {}
    asked = {lab.get('id') for lab in labels}
    others = [lab for lab in doc.get('labels', []) if lab.get('id') not in asked]
    gone = {lab.get('id') for lab in doc.get('removed', [])} - asked
    return MN.with_lines(bundle.map, [*labels, *others], bundle.repo, gone)[:len(labels)]


def draw(bundle, labels=(), title=None, compass=None, signs=None):
    """Drawn (EDITOR.md) of each of `labels`, entries of labels.json in px, and of the title, the compass and the signs with these `by_hand`, as
    the next compose would draw them. One that cannot be drawn has an `error`; a title or compass that the map does not have is None."""
    out = {}
    if labels:
        repo = bundle.repo
        tokens, theme, name = _tokens(repo), _theme(bundle), _namer(repo)
        frame, composed = _kept(os.path.join(bundle.zone, 'frame.json'), _json), _kept(_map(bundle), _composed)
        tint = functools.lru_cache(None)(lambda: _tint(bundle, stamp_of(bundle)))
        out['labels'] = {}
        for lab in _numbered(bundle, labels):
            try:
                out['labels'][lab['id']] = _label(lab, frame, tokens, theme, name, composed, tint)
            except Exception as e:
                out['labels'][lab['id']] = {'error': f'it has no {e.args[0]}' if isinstance(e, KeyError) else str(e) or type(e).__name__}
    if title is not None:
        out['title'] = _by_hand(bundle, T.FILE, title, _title)
    if compass is not None:
        out['compass'] = _by_hand(bundle, CO.FILE, compass, _compass)
    if signs is not None:
        out['signs'] = _signs(bundle, signs)
    return out


def styles(repo='.'):
    """The styles a label can have, for a list: the size in px and the opacity are the tokens'."""
    out = []
    for kind, style, name in STYLES:
        look = _tokens(repo)['labels'][D.STYLE_CLASS[style][0] if style else D.TYPE_CLASS[kind]]
        out.append({'id': style or kind, 'name': name, 'type': kind, 'style': style, 'size': look['size_px'], 'opacity': look.get('opacity', 1)})
    return out
