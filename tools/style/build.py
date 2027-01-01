"""Build the style files from assets/style/tokens.json and the stencil sources.

Run from the repo root:  python3 -I tools/style/build.py [--png]

Writes:
  assets/style/tokens.css            CSS classes for every palette colour, stroke and label (see style-sheet.md)
  assets/stencils/<name>.svg         only the <style id="rm-tokens"> block and the line on its use, from the tokens; of the red arrows
                                     (one-way, two-way) the drawing too, from `red_arrow` (arrows.py; --tail, --tail-two-way, --glow-strength)
  assets/stencils/patterns.svg       the same block
  assets/ornaments/*.svg             the same block
  assets/stencils/stencils.svg       every symbol, pattern and filter in one file, with a catalogue to look at
  assets/examples/style/*.jpg        reference crops of the hand-drawn maps
  assets/style/stencil-gallery-*.svg the common stencils, with their ids and when to use each (gallery.py); .png with --png
  assets/style/preview.svg           the review sheet
  assets/style/preview.png           with --png, rendered by rsvg-convert

It stops with an error if a stencil file and the tokens disagree (missing file, wrong id, size or anchor).
Needs Python 3 with Pillow (the crops).
"""
import argparse
import json
import math
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
from xml.sax.saxutils import escape

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import arrows  # noqa: E402
import gallery  # noqa: E402

STYLE = 'assets/style'
CROPS = 'assets/examples/style'
HREF = '../examples/style'       # CROPS from the preview's folder
STENCILS = 'assets/stencils'
ORNAMENTS = 'assets/ornaments/title.svg', 'assets/ornaments/compass.svg'
MAPS = 'addons/remapster/img/maps'
PX_PER_UNIT = 4
NS = ('xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" xmlns:rm="urn:remapster" '
      'xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" xmlns:sodipodi="http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd"')
STYLE_RE = re.compile(r'(<style[^>]*\bid="rm-tokens"[^>]*>)(.*?)(</style>)', re.S)
SYMBOL_RE = re.compile(r'<symbol\b.*?</symbol>', re.S)
GENERATED = '/* Generated from assets/style/tokens.json by tools/style/build.py. Change the tokens, not this block. */'

# Reference crops of the hand-drawn art: name -> (map, (x, y, w, h) in the 2048 px image).
REFS = {
    'map-ronfaure': ('100', (620, 480, 760, 760)),
    'map-yuhtunga': ('123', (1150, 400, 640, 440)),
    'map-sandoria': ('230', (1300, 640, 520, 520)),
    'tree': ('100', (840, 620, 160, 160)),
    'palm': ('103', (770, 850, 110, 110)),
    'canopy': ('123', (600, 1000, 160, 160)),
    'hill': ('4_1', (820, 820, 140, 140)),
    'mountain': ('123', (1240, 480, 440, 220)),
    'tower': ('111', (1050, 870, 100, 100)),
    'building': ('235', (480, 950, 260, 260)),
    'stairs': ('235', (640, 1000, 120, 120)),
    'door': ('230', (760, 1200, 120, 120)),
    'bridge': ('100', (1060, 640, 140, 120)),
    'waterfall': ('123', (1400, 780, 260, 140)),
    'dune': ('103', (480, 840, 160, 120)),
    'compass': ('151_1', (1520, 1480, 420, 460)),
}


def load_tokens():
    with open(os.path.join(STYLE, 'tokens.json')) as f:
        return json.load(f)


def fmt(v):
    return ('%.4f' % v).rstrip('0').rstrip('.')


# ---------------------------------------------------------------- CSS

def stroke_rule(sel, s, pal, scale):
    p = pal[s['colour']]
    r = ['fill:none', 'stroke:' + p['value'], 'stroke-width:' + fmt(s['width_px'] / scale),
         'stroke-linecap:' + s['cap'], 'stroke-linejoin:' + s['join']]
    if 'miterlimit' in s:
        r.append('stroke-miterlimit:%s' % s['miterlimit'])
    op = s.get('opacity', p.get('opacity'))
    if op is not None:
        r.append('stroke-opacity:' + fmt(op))
    if 'dash_px' in s:
        r.append('stroke-dasharray:' + ' '.join(fmt(d / scale) for d in s['dash_px']))
    return '%s{%s}' % (sel, ';'.join(r))


def build_css(t):
    pal, out = t['palette'], [GENERATED]
    out.append('/* Strokes in px at 2048, for stencils and the preview: rm-s-NAME */')
    out += [stroke_rule('.rm-s-' + n, s, pal, 1) for n, s in t['strokes'].items()]
    out.append('/* The same strokes in map units (512 viewBox), for generated map geometry: rm-m-NAME */')
    out += [stroke_rule('.rm-m-' + n, s, pal, PX_PER_UNIT) for n, s in t['strokes'].items()]
    out.append('/* Fills: rm-f-NAME. Stroke colour only: rm-c-NAME (combine with an rm-s class). */')
    for n, p in pal.items():
        op = ';fill-opacity:' + fmt(p['opacity']) if 'opacity' in p else ''
        out.append('.rm-f-%s{fill:%s%s}' % (n, p['value'], op))
    for n, p in pal.items():
        out.append('.rm-c-%s{stroke:%s}' % (n, p['value']))
    out.append('/* Labels in px at 2048: rm-t-NAME */')
    maps = ['/* The same labels in map units (512 viewBox), for generated maps: rm-mt-NAME */']
    for n, l in t['labels'].items():
        if not isinstance(l, dict):
            continue
        f = t['fonts'][l['font']]
        fam = ', '.join("'%s'" % x if ' ' in x else x for x in [f['family']] + f['fallback'] if x != 'TBD')
        r = ['font-family:' + fam, 'font-size:%spx' % fmt(l['size_px']), 'fill:' + pal[l['colour']]['value'],
             *(['fill-opacity:' + fmt(l['opacity'])] if 'opacity' in l else []), 'font-weight:%s' % l.get('weight', f.get('weight', 400)), 'font-style:' + f.get('style', 'normal')]
        if l.get('case') == 'upper':
            r.append('text-transform:uppercase')
        if 'letter_spacing_em' in l:
            r.append('letter-spacing:%sem' % fmt(l['letter_spacing_em']))
        out.append('.rm-t-%s{%s}' % (n, ';'.join(r)))
        r[1] = 'font-size:%spx' % fmt(l['size_px'] / PX_PER_UNIT)
        maps.append('.rm-mt-%s{%s}' % (n, ';'.join(r)))
    out += maps
    out.append('/* Layers */')
    for layer in t['layers']:
        if layer.get('blend'):
            out.append('#%s{mix-blend-mode:%s}' % (layer['id'], layer['blend']))
    css = '\n'.join(out) + '\n'
    assert '<' not in css and '&' not in css, 'CSS must stay valid XML text'
    return css


def inject(path, css):
    with open(path) as f:
        text = f.read()
    if not STYLE_RE.search(text):
        sys.exit('%s: no <style id="rm-tokens"> block' % path)
    new = STYLE_RE.sub(lambda m: m.group(1) + '\n' + css + '  ' + m.group(3), text, count=1)
    if new != text:
        with open(path, 'w') as f:
            f.write(new)
    return new


# ---------------------------------------------------------------- filters

def filters(t):
    """Filters from the tokens, in px and (suffix -m) in map units."""
    pal, sh, glow = t['palette'], t['shading']['ink_shadow'], t['ground_edge']
    out = []
    for suffix, k in (('', 1), ('-m', PX_PER_UNIT)):
        out.append(
            '<filter id="rm-ink-shadow%s" x="-10%%" y="-10%%" width="130%%" height="130%%" color-interpolation-filters="sRGB">'
            '<feGaussianBlur in="SourceAlpha" stdDeviation="%s"/><feOffset dx="%s" dy="%s" result="o"/>'
            '<feFlood flood-color="%s" flood-opacity="%s"/><feComposite in2="o" operator="in" result="s"/>'
            '<feMerge><feMergeNode in="s"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
            % (suffix, fmt(sh['blur_px'] / 2 / k), fmt(sh['dx_px'] / k), fmt(sh['dy_px'] / k),
               pal[sh['colour']]['value'], fmt(sh['opacity'])))
        out.append(
            '<filter id="rm-ground-edge%s" x="-5%%" y="-5%%" width="110%%" height="110%%" color-interpolation-filters="sRGB">'
            '<feGaussianBlur in="SourceAlpha" stdDeviation="%s" result="b"/>'
            '<feComposite in="SourceAlpha" in2="b" operator="arithmetic" k2="2" k3="-2" result="edge"/>'
            '<feFlood flood-color="%s"/><feComposite in2="edge" operator="in" result="g"/>'
            '<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="g"/></feMerge></filter>'
            % (suffix, fmt(glow['width_px'] / 2 / k), pal[glow['colour']]['value']))
        out.append(
            '<filter id="rm-soft-edge%s" x="-10%%" y="-10%%" width="120%%" height="120%%">'
            '<feGaussianBlur stdDeviation="%s"/></filter>'
            % (suffix, fmt(t['fills']['water']['edge_blur_px'] / 2 / k)))
    return out


# ---------------------------------------------------------------- stencils

def say_use(path, text, use):
    """The words on when to use a stencil, from the tokens, in its file too: a role that searches the folder finds them there."""
    new = re.sub(r'<!-- Use: .*? -->\n', '', text)
    if use:
        new = new.replace('<svg ', '<!-- Use: %s -->\n<svg ' % use.replace('--', '-'), 1)
    if new != text:
        with open(path, 'w') as f:
            f.write(new)
    return new


def read_stencils(t, css):
    specs = t['stencils']
    files = sorted(f[:-4] for f in os.listdir(STENCILS)
                   if f.endswith('.svg') and f not in ('stencils.svg', 'patterns.svg'))
    names = [n for n in specs if n != 'note']
    missing = sorted(set(names) - set(files))
    extra = sorted(set(files) - set(names))
    if missing or extra:
        sys.exit('stencils and tokens disagree: no file for %s; no token for %s' % (missing, extra))
    symbols = {}
    for n in names:
        path = os.path.join(STENCILS, n + '.svg')
        text = inject(path, css)
        if n in (*arrows.SHAPES, *arrows.LIT):    # the red arrows are drawn from the tokens, and the glow of the key and the sack
            text = (arrows.redraw if n in arrows.SHAPES else arrows.relit)(n, text, t['red_arrow'])
            with open(path, 'w') as f:
                f.write(text)
        text = say_use(path, text, specs[n].get('use'))
        found = SYMBOL_RE.findall(text)
        if len(found) != 1:
            sys.exit('%s: expected one <symbol>, found %d' % (path, len(found)))
        sym = found[0]
        head = sym[:sym.index('>')]
        w, h = specs[n]['size_px']
        ax, ay = specs[n]['anchor_px']
        checks = {'id': 'rm-' + n, 'viewBox': '0 0 %s %s' % (w, h), 'rm:anchor': '%s %s' % (ax, ay)}
        for attr, want in checks.items():
            m = re.search(r'\s%s="([^"]*)"' % re.escape(attr), head)
            if not m or m.group(1).split() != want.split():
                sys.exit('%s: %s is %r, tokens say %r' % (path, attr, m and m.group(1), want))
        symbols[n] = sym
    return symbols


def read_patterns(css):
    text = inject(os.path.join(STENCILS, 'patterns.svg'), css)
    pats = re.findall(r'<pattern\b.*?</pattern>', text, re.S)
    ids = [re.search(r'id="([^"]+)"', p).group(1) for p in pats]
    scaled = ['<pattern id="%s-m" href="#%s" xlink:href="#%s" patternTransform="scale(%s)"/>'
              % (i, i, i, fmt(1 / PX_PER_UNIT)) for i in ids]
    return pats + scaled, ids


def write_stencils_svg(t, css, symbols, patterns):
    cols, cell = 6, 200
    names = list(symbols)
    rows = math.ceil(len(names) / cols)
    body = []
    for i, n in enumerate(names):
        x, y = (i % cols) * cell, (i // cols) * cell
        w, h = t['stencils'][n]['size_px']
        s = min(2.0, 150 / max(w, h))
        body.append('<use href="#rm-%s" xlink:href="#rm-%s" x="%s" y="%s" width="%s" height="%s"/>'
                    % (n, n, fmt(x + (cell - w * s) / 2), fmt(y + 10 + (150 - h * s) / 2), fmt(w * s), fmt(h * s)))
        body.append('<text x="%s" y="%s" class="rm-t-door" style="font-size:20px;text-anchor:middle">%s</text>'
                    % (x + cell / 2, y + 185, n))
    svg = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<!-- Generated by tools/style/build.py from assets/stencils/*.svg. Edit the single stencil files, not this one. -->',
           '<svg %s width="%d" height="%d" viewBox="0 0 %d %d">' % (NS, cols * cell, rows * cell, cols * cell, rows * cell),
           '<style id="rm-tokens">\n%s</style>' % css,
           '<defs>'] + filters(t) + patterns + list(symbols.values()) + ['</defs>',
           '<rect width="100%%" height="100%%" class="rm-f-paper"/>'] + body + ['</svg>']
    with open(os.path.join(STENCILS, 'stencils.svg'), 'w') as f:
        f.write('\n'.join(svg) + '\n')


# ---------------------------------------------------------------- reference crops and demos

def write_refs():
    if not os.path.isdir(MAPS):                   # the hand-drawn maps are not in this repository: the crops stay
        return
    out = CROPS
    os.makedirs(out, exist_ok=True)
    cache = {}
    for name, (m, (x, y, w, h)) in REFS.items():
        img = cache.setdefault(m, Image.open(os.path.join(MAPS, m + '.png')).convert('RGB'))
        img.crop((x, y, x + w, y + h)).save(os.path.join(out, name + '.jpg'), quality=85)


def wobble_path(t, pts):
    """A closed natural wall in px, as compose draws it (tools/mapgen/draw.py)."""
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    from tools.mapgen import draw
    return draw.wobble_d(pts + pts[:1], {**t, 'units': {**t['units'], 'px_per_map_unit': 1}}, 1, step=2, closed=True)


def blob(cx, cy, r, n=48, seed=3, rough=0.18):
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6.3) for _ in range(3)]
    return [(cx + r * (1 + rough * (math.sin(3 * a + ph[0]) * 0.6 + math.sin(5 * a + ph[1]) * 0.3 + math.sin(9 * a + ph[2]) * 0.2)) * math.cos(a) * 1.3,
             cy + r * (1 + rough * (math.sin(3 * a + ph[0]) * 0.6 + math.sin(5 * a + ph[1]) * 0.3 + math.sin(9 * a + ph[2]) * 0.2)) * math.sin(a))
            for a in (2 * math.pi * i / n for i in range(n))]


def pathd(pts):
    return 'M' + ' L'.join('%.1f %.1f' % p for p in pts) + ' Z'


# ---------------------------------------------------------------- preview

def preview(t, css, symbols, patterns):
    pal, W = t['palette'], 2400
    o = []  # body elements
    y = 0

    def text(x, y, s, cls='rm-t-building', style=''):
        o.append('<text x="%s" y="%s" class="%s"%s>%s</text>' % (fmt(x), fmt(y), cls, ' style="%s"' % style if style else '', escape(s)))

    def heading(s, sub=''):
        nonlocal y
        y += 90
        text(40, y, s, 'rm-t-exit_city')
        if sub:
            text(40, y + 40, sub, 'rm-t-region')
            y += 40
        o.append('<path class="rm-s-leader" d="M40 %s L%s %s"/>' % (y + 18, W - 40, y + 18))
        y += 50

    text(40, 70, 'Remapster map style: draft for Spalose', 'rm-t-nation', 'font-size:56px')
    text(40, 118, 'Generated by tools/style/build.py from assets/style/tokens.json and assets/stencils/. '
         'Sizes are px at 2048, drawn 1:1 unless noted. Red tags mark guesses.', 'rm-t-region')
    y = 130

    # reference crops
    heading('Hand-drawn reference', 'Crops of img/maps at full size: West Ronfaure (100), Yuhtunga Jungle (123), Southern San d\'Oria (230)')
    x = 40
    for name in ('map-ronfaure', 'map-yuhtunga', 'map-sandoria'):
        _, (_, _, w, h) = REFS[name]
        o.append('<image href="%s/%s.jpg" xlink:href="%s/%s.jpg" x="%d" y="%d" width="%d" height="%d"/>' % (HREF, name, HREF, name, x, y, w, h))
        x += w + 40
    y += 760

    # palette
    heading('Palette', 'Swatches over the paper, so washes show the colour you get on the map. Value, opacity, source.')
    names = list(pal)
    cols, cw, ch = 6, 390, 130
    for i, n in enumerate(names):
        p = pal[n]
        x0, y0 = 40 + (i % cols) * cw, y + (i // cols) * ch
        o.append('<rect x="%d" y="%d" width="110" height="90" rx="4" class="rm-f-%s" style="stroke:#00000033;stroke-width:1"/>' % (x0, y0, n))
        text(x0 + 125, y0 + 28, n, 'rm-t-building', 'font-size:26px')
        text(x0 + 125, y0 + 58, p['value'] + (' at %s' % p['opacity'] if 'opacity' in p else ''), 'rm-t-door', 'font-size:22px;font-style:normal')
        tag_cls = 'rm-f-one_way' if p['source'] == 'guess' else 'rm-f-label_light'
        text(x0 + 125, y0 + 84, p['source'], tag_cls, 'font-family:\'Crimson Pro\',serif;font-size:20px')
    y += math.ceil(len(names) / cols) * ch
    text(40, y + 20, 'Theme papers:', 'rm-t-building', 'font-size:26px')
    x = 230
    for n, th in t['themes'].items():
        if isinstance(th, dict):
            o.append('<rect x="%d" y="%d" width="90" height="44" rx="4" style="fill:%s;stroke:#00000033"/>' % (x, y - 10, th['paper']))
            text(x + 100, y + 20, '%s %s' % (n, th['paper']), 'rm-t-door', 'font-size:22px;font-style:normal')
            x += 355
    y += 40

    # strokes
    heading('Line weights', 'At 1:1 (left) and 4x (right). Each with its cap and join.')
    for n, s in t['strokes'].items():
        o.append('<path class="rm-s-%s" d="M60 %d L560 %d"/>' % (n, y, y))
        o.append('<g transform="translate(620 %d) scale(4)"><path class="rm-s-%s" d="M0 0 L60 0 L80 -8"/></g>' % (y, n))
        text(1000, y + 8, '%s  %s px  %s' % (n, fmt(s['width_px']), s['colour']), 'rm-t-building', 'font-size:28px')
        text(1500, y + 8, s['use'], 'rm-t-door', 'font-size:24px')
        if s['source'] == 'guess':
            text(2300, y + 8, 'guess', 'rm-f-one_way', 'font-family:\'Crimson Pro\',serif;font-size:20px')
        y += 52
    # wobble demo
    y += 30
    text(60, y, 'Wobble on natural edges (reference algorithm in build.py):', 'rm-t-building', 'font-size:28px')
    y += 30
    pts = blob(300, y + 120, 110, seed=5)
    o.append('<path class="rm-f-floor_field" d="%s" filter="url(#rm-ground-edge)"/>' % pathd(pts))
    o.append('<path class="rm-f-ink" fill-rule="evenodd" d="%s" filter="url(#rm-ink-shadow)"/>' % wobble_path(t, pts))
    pts2 = [(700, y + 30), (1000, y + 30), (1000, y + 110), (1100, y + 110), (1100, y + 210), (700, y + 210)]
    o.append('<path class="rm-f-floor_built rm-s-wall_built" d="%s" filter="url(#rm-ink-shadow)"/>' % pathd(pts2))
    o.append('<path class="rm-s-step" d="M760 %d L760 %d M780 %d L780 %d M800 %d L800 %d"/>' % ((y + 120, y + 190) * 3))
    text(1160, y + 90, 'Left: field edge, wobbled, 2.25-3 px; the ground darkens softly toward it.', 'rm-t-door', 'font-size:24px')
    text(1160, y + 125, 'Right: town or dungeon wall, straight 3 px, mitred; thin step lines inside.', 'rm-t-door', 'font-size:24px')
    text(1160, y + 160, 'Both carry the soft ink shadow (1, 2) px.', 'rm-t-door', 'font-size:24px')
    y += 260

    # fills and hatching
    heading('Fills and hatching', 'Washes as drawn on the maps; patterns are options for print or for areas the art fills by hand.')
    fills = [('water wash, soft edge', '<path class="rm-f-water" filter="url(#rm-soft-edge)" d="%s"/>'),
             ('pond', '<path class="rm-f-pond" d="%s"/>'),
             ('vegetation', '<path class="rm-f-vegetation" d="%s"/>'),
             ('snow (guess)', '<path class="rm-f-snow" d="%s"/>'),
             ('sand (guess)', '<path class="rm-f-sand" d="%s"/>'),
             ('lava (guess)', '<path class="rm-f-lava" d="%s"/>'),
             ('building', '<path class="rm-f-building rm-s-building" d="%s"/>')]
    for i, (label, tpl) in enumerate(fills):
        x0 = 40 + i * 330
        o.append(tpl % pathd(blob(x0 + 150, y + 90, 85, seed=10 + i, rough=0.12)))
        text(x0 + 20, y + 225, label, 'rm-t-door', 'font-size:24px')
    y += 270
    pat_ids = [re.search(r'id="([^"]+)"', p).group(1) for p in patterns if 'patternTransform' not in p]
    for i, pid in enumerate(pat_ids):
        x0 = 40 + i * 330
        o.append('<rect x="%d" y="%d" width="290" height="180" rx="6" fill="url(#%s)" style="stroke:#00000022"/>' % (x0, y, pid))
        text(x0, y + 215, pid, 'rm-t-door', 'font-size:24px')
    x0 = 40 + len(pat_ids) * 330
    for k in range(8):
        o.append('<use href="#rm-cliff-edge" xlink:href="#rm-cliff-edge" transform="translate(%d %d) rotate(%d)" width="32" height="14"/>'
                 % (x0 + 20 + k * 32, y + 60 + int(8 * math.sin(k)), int(6 * math.sin(k * 1.3))))
    o.append('<path class="rm-s-wall" d="M%d %d %s"/>' % (x0 + 20, y + 62, ' '.join('L%d %d' % (x0 + 20 + k * 32, y + 62 + int(8 * math.sin(k))) for k in range(1, 9))))
    text(x0, y + 215, 'cliff-edge repeated along a cliff top', 'rm-t-door', 'font-size:24px')
    y += 250

    # shading
    d = t['shading']['drops']
    heading('Shading', 'The shadow on the lower ground along the foot of a drop, multiplied over it. The height tone is not shown here.')
    steps = [(2, 'up to a player\'s height'), (5, 'a storey'), (20, 'a high cliff')]
    o.append('<clipPath id="rm-drop-low"><rect x="0" y="%d" width="%d" height="150"/></clipPath>' % (y + 50, W))
    o.append('<filter id="rm-drop-blur" filterUnits="userSpaceOnUse" x="0" y="%d" width="%d" height="300"><feGaussianBlur stdDeviation="%s"/></filter>'
             % (y - 50, W, fmt(d['blur_px'])))
    for i, (h, label) in enumerate(steps):
        x0 = 40 + i * 440
        share = dict(map(tuple, d['strength']))[h]
        o.append('<rect x="%d" y="%d" width="400" height="200" class="rm-f-floor_field"/>' % (x0, y))
        o.append('<g clip-path="url(#rm-drop-low)" style="mix-blend-mode:multiply"><path filter="url(#rm-drop-blur)" d="M%d %d h320" '
                 'style="fill:none;stroke:%s;stroke-width:%s;stroke-opacity:%s"/></g>'
                 % (x0 + 40, y + 50, d['colour'], fmt(2 * d['reach_px']), fmt(share)))
        o.append('<path class="rm-s-wall" d="M%d %d h320"/>' % (x0 + 40, y + 50))
        text(x0, y + 234, '%s: %s%%' % (label, fmt(share * 100)), 'rm-t-door', 'font-size:24px')
    y += 270

    # labels
    heading('Labels', 'Font sizes from the ornament theme (measured off the art). Crimson Pro and Uncial Antiqua are the closest free faces I found.')
    samples = {'zone_title': 'Southern San d\'Oria', 'nation': 'San d\'Oria', 'exit': 'Meriphataud Mountains',
               'exit_city': 'Northern San d\'Oria', 'area': 'Lion Square', 'building': 'Lion Springs Tavern',
               'region': 'Secret Sands', 'door': 'Mythril Door', 'water': 'Zanbibi River', 'sea': 'Sea of Zafmlug',
               'grid': 'A B C 1 2 3'}
    for n, l in t['labels'].items():
        if not isinstance(l, dict):
            continue
        y += max(56, l['size_px'] * 1.3)
        sample = samples.get(n, n)
        # rsvg and Inkscape ignore text-transform, so capitals are written out, as the generator must do
        text(60, y, sample.upper() if l.get('case') == 'upper' else sample, 'rm-t-' + n)
        text(1300, y, '%s  %s px  %s' % (n, fmt(l['size_px']), t['fonts'][l['font']]['family']), 'rm-t-door', 'font-size:24px;font-style:normal')
    y += 20

    # stencils
    heading('Stencils', 'Drawn at up to 3x (the compass at half size). Red cross: anchor. Small crop: where the art uses it. No crop: not in the art, drawn to match.')
    names = list(symbols)
    cols, cw, chh = 6, 390, 330
    for i, n in enumerate(names):
        spec = t['stencils'][n]
        x0, y0 = 40 + (i % cols) * cw, y + (i // cols) * chh
        w, h = spec['size_px']
        s = min(3.0, 210 / max(w, h))
        dw, dh = w * s, h * s
        sx, sy = x0 + (220 - dw) / 2, y0 + (230 - dh) / 2
        o.append('<rect x="%d" y="%d" width="220" height="230" rx="6" style="fill:none;stroke:#00000018"/>' % (x0, y0))
        o.append('<use href="#rm-%s" xlink:href="#rm-%s" x="%s" y="%s" width="%s" height="%s"/>' % (n, n, fmt(sx), fmt(sy), fmt(dw), fmt(dh)))
        ax, ay = sx + spec['anchor_px'][0] * s, sy + spec['anchor_px'][1] * s
        o.append('<path style="stroke:#c0241c;stroke-width:2;fill:none" d="M%s %s h12 M%s %s v12"/>' % (fmt(ax - 6), fmt(ay), fmt(ax), fmt(ay - 6)))
        if n in REFS:
            o.append('<image href="%s/%s.jpg" xlink:href="%s/%s.jpg" x="%d" y="%d" width="140" height="140" preserveAspectRatio="xMidYMid slice"/>' % (HREF, n, HREF, n, x0 + 230, y0 + 45))
        text(x0, y0 + 262, n, 'rm-t-building', 'font-size:28px')
        text(x0, y0 + 292, '%dx%d px, anchor %d,%d' % (w, h, spec['anchor_px'][0], spec['anchor_px'][1]), 'rm-t-door', 'font-size:20px;font-style:normal')
    y += math.ceil(len(names) / cols) * chh + 40

    H = int(y)
    svg = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<!-- Generated by tools/style/build.py. Do not edit; change tokens.json or the stencils and rebuild. -->',
           '<svg %s width="%d" height="%d" viewBox="0 0 %d %d">' % (NS, W, H, W, H),
           '<style id="rm-tokens">\n%s</style>' % css,
           '<defs>'] + filters(t) + patterns + list(symbols.values()) + ['</defs>',
           '<rect width="%d" height="%d" class="rm-f-paper"/>' % (W, H)] + o + ['</svg>']
    path = os.path.join(STYLE, 'preview.svg')
    with open(path, 'w') as f:
        f.write('\n'.join(svg) + '\n')
    return path


def set_arrow(key, value, least):
    """Writes one value of `red_arrow` into the tokens, whose text stays as it is otherwise."""
    if not least <= value <= 1:
        sys.exit('%s of the red arrows is a share, %s to 1' % (key, fmt(least)))
    path = os.path.join(STYLE, 'tokens.json')
    with open(path, encoding='utf-8') as f:
        text = f.read()
    new, n = re.subn(r'("red_arrow": \{(?:(?!\n  \}).)*?"%s": )[0-9.]+' % key, lambda m: m[1] + fmt(value), text, flags=re.S)
    if n != 1:
        sys.exit('%s has no %s in red_arrow' % (path, key))
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--png', action='store_true', help='render assets/style/preview.png with rsvg-convert')
    ap.add_argument('--tail', type=float, help='the tail of the red one-way arrow as a share of the first one\'s; written into the tokens')
    ap.add_argument('--tail-two-way', type=float, help='the same for the two-way arrow')
    ap.add_argument('--glow-strength', type=float, help='the opacity of the glow at the red arrows, 0 to 1; written into the tokens')
    args = ap.parse_args()
    for key, value, least in (('tail', args.tail, 0.15), ('tail_two_way', args.tail_two_way, 0.15), ('strength', args.glow_strength, 0)):
        if value is not None:
            set_arrow(key, value, least)
    t = load_tokens()
    css = build_css(t)
    with open(os.path.join(STYLE, 'tokens.css'), 'w') as f:
        f.write(css)
    symbols = read_stencils(t, css)
    patterns, _ = read_patterns(css)
    write_stencils_svg(t, css, symbols, patterns)
    for path in ORNAMENTS:
        inject(path, css)
    write_refs()
    svg = preview(t, css, symbols, patterns)
    print('wrote tokens.css, %d stencils, stencils.svg, %s' % (len(symbols), svg))
    if args.png:
        exe = shutil.which('rsvg-convert')
        if not exe:
            sys.exit('rsvg-convert not found')
        png = os.path.join(STYLE, 'preview.png')
        with tempfile.TemporaryDirectory() as d:       # rsvg-convert opens only pictures below the SVG's own folder
            shutil.copytree(CROPS, os.path.join(d, 'crops'))
            with open(svg) as f, open(os.path.join(d, 'preview.svg'), 'w') as g:
                g.write(f.read().replace('"%s/' % HREF, '"crops/'))
            subprocess.run([exe, os.path.join(d, 'preview.svg'), '-o', png], check=True)
        print('wrote', png)
    print('wrote', ', '.join(gallery.write(t, symbols, css, png=args.png)))


if __name__ == '__main__':
    main()
