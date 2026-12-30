"""The style guide's pictures: keep them true to the tokens, and make the picture sheets.

    ./mgpy tools/style/guide.py               after a change to the guide, the tokens or a stencil
    ./mgpy tools/style/guide.py --check       changes nothing; says what is wrong or out of date (test_guide.py does too)
    ./mgpy tools/style/guide.py --one FILE    the whole guide as one HTML file, pictures and style inside, to send around

The guide is .claude/skills/remapster-style-guide/: HTML pages and one SVG per drawing (pics/), all edited by hand.
Two things in there are written by this script: the <style> and the symbols at the top of each SVG, from
assets/style/tokens.css and assets/stencils/, and sheets/*.png. The sheet of a page shows the drawings of its criteria,
each under their ids. It is what a role looks at, as an agent cannot open an SVG as a picture.
A sheet carries a hash of what it is made of, so a changed drawing shows without making the picture again.
Needs rsvg-convert, as mapgen does, and the fonts of the labels.
"""
import base64
import hashlib
import html
import io
import itertools
import json
import pathlib
import re
import subprocess
import sys

from lxml import etree
from PIL import Image, PngImagePlugin

REPO = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
from tools.mapgen import arrowfade  # noqa: E402

GUIDE = REPO / '.claude/skills/remapster-style-guide'
PAGES = ('index', 'walls', 'floor', 'exits', 'water', 'labels', 'city', 'world', 'dungeon', 'battlefield', 'classes')
TOK = json.loads((REPO / 'assets/style/tokens.json').read_text(encoding='utf-8'))
CSS = dict(re.findall(r'^\.(rm-[a-z]+-\w+)(\{.*\})$', (REPO / 'assets/style/tokens.css').read_text(encoding='utf-8'), re.M))
OWN = ('.back{fill:#17130f}.cap{fill:#f0e5d0;font:17px "Crimson Pro",Constantia,Georgia,serif}'
       '.right,.wrong{fill:none;stroke-width:2.5}.right{stroke:#e8c058}.wrong{stroke:#e08a78}')
SCALE, LONG, GAP = .66, 1500, 12                # of a sheet's drawings, the longest side of its picture, between drawings
MARKS = r'\((?:(?:Akaden|Spalose|proposed), \d{4}-\d\d-\d\d.*|.*(?:Akaden|Spalose).*\d{4}-\d\d-\d\d.*|under discussion.*)\)'
CLASS = r'rm-[sfct]-\w+'


def read(path):
    return path.read_text(encoding='utf-8')


def values(names):
    """The values of a class, or of a line class with a colour class, as the guide has them in brackets."""
    kind, name = re.fullmatch(r'rm-([sfct])-(\w+)', names.split()[0]).groups()
    palette = TOK['palette']
    if kind == 't':
        t = TOK['labels'][name]
        return f'{palette[t["colour"]]["value"]}, ' + (f'{t["opacity"] * 100:.0f} %, ' if 'opacity' in t else '') + f'{t["size_px"]} px'
    t = TOK['strokes'][name] if kind == 's' else {}
    colour = palette[re.sub('^rm-c-', '', names.split()[1]) if ' ' in names else t.get('colour', name)]
    opacity = t.get('opacity', 1) * colour.get('opacity', 1)
    out = [colour['value']] + ([f'{opacity * 100:.0f} %'] if opacity < 1 else [])
    if t:
        out.append(f'{t["width_px"]:g} px')
    if t.get('dash_px'):
        out.append('dashes {} and gaps {}'.format(*t['dash_px']))
    return ', '.join(out)


def rules():
    return OWN + '\n' + '\n'.join(f'.{c}{r}' for c, r in CSS.items() if re.match('rm-[sfct]-', c))


# the drawings

def symbol(name, split):
    """The symbol of a stencil, without what a drawing has no use for. A red arrow may be set in as `rm-<name>.light`, its
    glow alone, under the lines, as compose lays it (light_under); where a drawing does that, its arrow has no glow. As
    `rm-<name>.fade` it is for the mask of the line that the arrow crosses (arrowfade.py)."""
    own, light = re.fullmatch(r'(.*?)(\.light|\.fade)?', name).groups()
    text = re.sub(r'\srm:anchor="[^"]*"|<title>.*?</title>|\n\s*', '', re.search(
        r'<symbol\b.*?</symbol>', read(REPO / f'assets/stencils/{own}.svg'), re.S)[0])
    glow = re.search(r'<g class="rm-glow .*?</g>', text)
    if light == '.fade':
        dark = arrowfade.fade_symbol(etree.fromstring(f'<symbol xmlns="{arrowfade.SVG[1:-1]}" viewBox="{re.search('viewBox="(.*?)"', text)[1]}" '
                                                      f'style="overflow:visible">{glow[0]}</symbol>'), f'rm-{name}', TOK['red_arrow']['glow']['line_fade'])
        return re.sub(r' xmlns="[^"]*"', '', etree.tostring(dark, encoding='unicode'))
    if light:
        return re.match('<symbol[^>]*>', text)[0].replace(f'id="rm-{own}"', f'id="rm-{name}"') + glow[0] + '</symbol>'
    return text.replace(glow[0], '') if split else text


def dressed(svg):
    """A drawing with the <style> and symbols it needs, from the tokens and the stencils."""
    body = re.sub(r'<style>.*?</style>\n|<defs class="stencils">.*?</defs>\n', '', svg, flags=re.S)
    names = dict.fromkeys(re.findall(r'href="#rm-([\w.-]+)"', body))
    symbols = ''.join(symbol(n, f'{n}.light' in names) + '\n' for n in names)
    used = dict.fromkeys(c for a in re.findall(r'class="([^"]*)"', symbols + body) for c in a.split() if c.startswith('rm-'))
    style = '\n'.join(f'.{c}{CSS[c]}' for c in CSS if c in used)          # in the order of tokens.css: a fill goes before a line's none
    head = f'<style>\n{OWN}\n{style}\n</style>\n' + (f'<defs class="stencils">\n{symbols}</defs>\n' if symbols else '')
    return body.replace('</title>\n', '</title>\n' + head, 1)


def inline(svg, name):
    """A drawing to set into another file: without its style, which that file has once (a fill goes before a line's none),
    and its ids with its name before them, so that no two are the same."""
    svg = re.sub(r'\bid="', f'id="{name}.', svg)
    svg = re.sub(r'(href="#|url\(#)', rf'\g<1>{name}.', svg)
    return re.sub(r'<(title|style)>.*?</\1>\n', '', svg, flags=re.S)


# the pages

def articles(text):
    """[(id, its HTML)] of a page."""
    return re.findall(r'<article id="([\w-]+)">\n(.*?)</article>', text, re.S)


def sheets(folder=GUIDE):
    """{page: {drawing: [ids]}}, of the pages with drawings."""
    out = {}
    for page in PAGES:
        for cid, art in articles(read(folder / f'{page}.html')):
            for pic in re.findall(r'src="pics/([\w-]+)\.svg"', art):
                out.setdefault(page, {}).setdefault(pic, []).append(cid)
    return out


def pack(sizes, wide):
    """([(x, y)], height) of boxes set close together in this width: each as high up as it fits, then as far left."""
    sky, out = [(0, 0)], []                       # (x, y) of each step of the lower edge so far, from left to right
    for w, h in sizes:
        best = None
        for x, _ in sky:
            if x + w <= wide:
                y = max(b for i, (a, b) in enumerate(sky) if a < x + w and (i + 1 == len(sky) or sky[i + 1][0] > x))
                best = min(best or (y, x), (y, x))
        y, x = best
        after = [b for a, b in sky if a <= x + w][-1]
        sky = sorted([(a, b) for a, b in sky if a < x or a > x + w] + [(x, y + h)] + ([(x + w, after)] if x + w < wide else []))
        out.append((x, y))
    return out, max(b for _, b in sky)


def sheet_svg(pics, folder=GUIDE):
    """(A sheet, its width, its height): the drawings, each under its ids, in the width that takes the least room."""
    items = []
    for name, ids in pics.items():
        svg = read(folder / f'pics/{name}.svg')
        w, h = (float(v) for v in re.search(r'width="([\d.]+)" height="([\d.]+)"', svg).groups())
        items.append((name, ids, svg, w, h))
    items.sort(key=lambda i: -i[4])               # the highest first: they pack best, and the ids say which is which
    sizes, most = [(w + GAP, h + 20 + GAP) for *_, w, h in items], LONG / SCALE - GAP
    tries = [(wide, *pack(sizes, wide)) for wide in range(int(max(w for w, _ in sizes)) + 1, int(most), 10)]
    wide, at, high = min((t for t in tries if t[2] <= most), key=lambda t: (t[0] + GAP) * (t[2] + GAP), default=tries[-1])
    body = ''.join(f'<text x="{x + GAP:g}" y="{y + GAP + 14:g}" style="font:600 18px \'Crimson Pro\',Georgia,serif;fill:#e8c058">{", ".join(ids)}</text>\n'
                   + inline(svg, name).replace('<svg ', f'<svg x="{x + GAP:g}" y="{y + GAP + 20:g}" ', 1)
                   for (name, ids, svg, *_), (x, y) in zip(items, at))
    wide, high = wide + GAP, high + GAP
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {wide:g} {high:g}"><style>\n{rules()}\n</style>\n'
            f'<rect width="100%" height="100%" fill="#17130f"/>\n{body}</svg>\n'), wide, high


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def draw(svg, wide, high):
    size = [round(wide * SCALE), round(high * SCALE)]
    png = subprocess.run(['rsvg-convert', '-w', str(size[0]), '-h', str(size[1])], input=svg.encode(), capture_output=True, check=True).stdout
    note = PngImagePlugin.PngInfo()
    note.add_text('guide', sha(svg))
    out = io.BytesIO()
    Image.open(io.BytesIO(png)).convert('RGB').quantize(256, dither=Image.Dither.NONE).save(out, 'PNG', optimize=True, pnginfo=note)
    return out.getvalue()


# the checks

def problems(folder=GUIDE):
    """What is wrong in the guide: links, ids, values, drawings nobody shows."""
    out, text = [], {p: read(folder / f'{p}.html') for p in PAGES}
    colours = {v['value'] for v in TOK['palette'].values()}
    ids = {p: re.findall(r'\bid="([\w-]+)"', re.sub(r'<svg.*?</svg>', '', t, flags=re.S)) for p, t in text.items()}
    for page, t in text.items():
        out += [f'{page}.html: {i} stands there twice' for i in sorted({i for i in ids[page] if ids[page].count(i) > 1})]
        for link in re.findall(r'(?:href|src)="([^"]+)"', t):
            path, _, anchor = link.partition('#')
            if '://' in link:
                continue
            if path and not (folder / path).exists():
                out.append(f'{page}.html: {link} is not there')
            elif anchor and anchor not in ids.get(path.removesuffix('.html') if path else page, ()):
                out.append(f'{page}.html: {link} leads to no criterion or class')
        for cid, art in articles(t):
            here = f'{page}.html {cid}'
            said = re.sub(r'</?code>', '`', art)
            for c, got in re.findall(rf'`({CLASS}(?: rm-c-\w+)?): ([^`]*)`', said):
                try:
                    want = values(c)
                except KeyError:
                    want = 'no such class'
                if got != want:
                    out.append(f'{here}: {c} has {got}; the tokens say {want}')
            out += [f'{here}: {h} is not a colour of the tokens' for h in re.findall('`(#[0-9a-f]{6})`', said)
                    if h not in colours and 'Not built yet' not in art]
            out += [f'{here}: {c} is no class' for c in re.findall(rf'`({CLASS})', said) if c not in CSS]
            out += [f'{here}: "{m}" is no mark of an editor' for m in re.findall(r'<i>(.*?)</i>', art) if not re.fullmatch(MARKS, m)]
            if page != 'classes' and not re.fullmatch(r'[A-Z]-\d\d', cid):
                out.append(f'{here}: a criterion needs an id such as W-05')
    listed = dict(articles(text['classes']))
    out += [f'classes.html: {c} is missing' for c in CSS if re.match('rm-[sft]-', c) and c not in listed]
    for c, art in listed.items():
        got = re.search(r'<p class="how">(.*?)</p>', art)
        if c in CSS and (not got or not got[1].startswith(values(c))):
            out.append(f'classes.html {c}: the tokens say {values(c)}')
    for f in sorted((folder / 'pics').glob('*.svg')):
        got = re.findall(r'(?<![\w-])id="([^"]+)"', read(f))
        out += [f'pics/{f.name}: the id {i} stands there twice' for i in sorted(set(got)) if got.count(i) > 1]
    shown = set(re.findall(r'src="pics/([\w-]+)\.svg"', ' '.join(text.values())))
    out += [f'pics/{f.name}: no page shows it' for f in sorted((folder / 'pics').glob('*.svg')) if f.stem not in shown]
    return out


def stale(folder=GUIDE):
    """What this script has to write again."""
    out = [f'pics/{f.name}: not the style of the tokens' for f in sorted((folder / 'pics').glob('*.svg')) if dressed(read(f)) != read(f)]
    want = sheets(folder)
    for name, pics in want.items():
        path = folder / f'sheets/{name}.png'
        svg, *_ = sheet_svg(pics, folder)
        if not path.exists():
            out.append(f'sheets/{name}.png is missing')
        else:
            with Image.open(path) as im:
                if im.info.get('guide') != sha(svg):
                    out.append(f'sheets/{name}.png is out of date')
                if max(im.size) > LONG:
                    out.append(f'sheets/{name}.png is {im.size[0]} x {im.size[1]} px, over {LONG}: split the page')
    return out + [f'sheets/{f.name}: no page has it' for f in sorted((folder / 'sheets').glob('*.png')) if f.stem not in want]


def one(folder=GUIDE):
    """The guide as one HTML file."""
    body, count = '', itertools.count()
    for page in PAGES:
        t = re.search(r'<main.*</main>', read(folder / f'{page}.html'), re.S)[0]
        t = re.sub(r'<img src="pics/([\w-]+)\.svg"[^>]*>', lambda m: inline(read(folder / f'pics/{m[1]}.svg'), f'{m[1]}-{next(count)}'), t)
        t = re.sub(r'(<article id=")', rf'\1{page}.', t)
        t = re.sub(r'href="(?:(\w+)\.html)?(?:#([\w-]+))?"', lambda m: f'href="#{m[1] or page}{"." + m[2] if m[2] else ""}"', t)
        t = re.sub(r'<article id="([\w-]+)\.([\w-]+)"', r'<article id="\1.\2" data-id="\2"', t)
        body += t.replace('<main', f'<main id="{page}"', 1) + '\n'
    nav = re.search(r'<nav>.*?</nav>', read(folder / 'index.html'), re.S)[0]
    nav = re.sub(r'href="(\w+)\.html"', r'href="#\1"', nav)
    icon = base64.b64encode(b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 9 9"><circle cx="4.5" cy="4.5" r="4" fill="#e8c058"/></svg>').decode()
    return ('<!doctype html>\n<html lang="en">\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width">\n'
            f'<title>Remapster style guide</title>\n<link rel="icon" href="data:image/svg+xml;base64,{icon}">\n'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Crimson+Pro:ital,wght@0,400..700;1,400..700&amp;family=Uncial+Antiqua&amp;display=swap">\n'
            f'<style>\n{rules()}\n{read(folder / "guide.css")}</style>\n{nav}\n{body}')


def main(argv):
    wrong = problems()
    if '--check' in argv:
        wrong += stale()
    if wrong:
        raise SystemExit('the style guide has faults:\n  ' + '\n  '.join(wrong))
    if '--one' in argv:
        path = pathlib.Path(argv[argv.index('--one') + 1])
        path.write_text(one(), encoding='utf-8', newline='\n')
        print(f'{path}: {path.stat().st_size // 1024} KB')
    elif '--check' not in argv:
        for f in sorted((GUIDE / 'pics').glob('*.svg')):
            f.write_text(dressed(read(f)), encoding='utf-8', newline='\n')
        (GUIDE / 'sheets').mkdir(exist_ok=True)
        old = {s.split()[0] for s in stale()}
        for name, pics in sheets().items():
            if f'sheets/{name}.png' in old:
                (GUIDE / f'sheets/{name}.png').write_bytes(draw(*sheet_svg(pics)))
                with Image.open(GUIDE / f'sheets/{name}.png') as im:
                    print(f'sheets/{name}.png: {len(pics)} drawings, {im.size[0]} x {im.size[1]} px')
        if stale():
            raise SystemExit('\n'.join(stale()))


if __name__ == '__main__':
    main(sys.argv[1:])
