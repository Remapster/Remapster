"""Make docs/style/reference.html: the style guide to look at, in one page.

Run from anywhere:  python3 tools/style/reference.py [--check]

The rules are read from the guide (.claude/skills/remapster-style-guide/), the values from assets/style/tokens.json,
the classes from tokens.css and the symbols from assets/stencils/. The drawings are in reference_pics.py, what each
class is for in LINES, COLOURS and LETTERS below. No game pictures.

It stops when the guide and the tokens disagree: a value in brackets behind a class, a class or drawing with no place.
--check writes nothing and fails when the page is out of date (tools/mapgen/tests/test_reference.py does the same).
Needs only Python 3.
"""
import html
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import reference_pics as RP  # noqa: E402

REPO = pathlib.Path(__file__).resolve().parents[2]
GUIDE = REPO / '.claude/skills/remapster-style-guide'
OUT = REPO / 'docs/style/reference.html'
TOK, PAL = RP.TOK, RP.TOK['palette']
FILES = {'common': 'All maps', 'city': 'City', 'world': 'World', 'dungeon': 'Dungeon', 'battlefield': 'Battlefield'}
SECTIONS = {'M': 'The whole map', 'W': 'Walls and edges', 'F': 'Floor', 'H': 'Height and shading', 'R': 'Rooms',
            'S': 'Water', 'L': 'Landmarks, decorations and roads', 'E': 'Exits, passages and covered ways',
            'N': 'Names and labels', 'T': 'Map types and battlefields', 'Z': 'Several maps of one zone',
            'P': 'Not built yet'}
PICS = {'W-01': 'walls', 'W-04': 'joins', 'W-05': 'ledge', 'W-06': 'ticks', 'W-07': 'nooks', 'F-01': 'floors ground',
        'F-07': 'bridge', 'F-08': 'stairs', 'H-01': 'tone', 'H-02': 'steps5', 'H-03': 'steps12', 'R-03': 'room',
        'R-04': 'stacked', 'R-06': 'doorway', 'S-03': 'water', 'S-04': 'pond', 'S-05': 'sea', 'L-01': 'landmark',
        'L-04': 'flat', 'L-05': 'road', 'L-06': 'symbols', 'L-07': 'trees', 'L-08': 'hills', 'E-02': 'way',
        'E-06': 'exits', 'E-08': 'covered', 'E-09': 'oneway', 'N-05': 'grid', 'N-09': 'sizes', 'N-11': 'leader',
        'T-06': 'arena', 'P-02': 'papers'}

# what each class is for, and its criterion
LINES = {
    'wall': ('Walls and edges on natural ground, and the coast. Drawn plain; the finished map makes it uneven, 3 to 5 px wide.', 'W-01'),
    'wall_built': ('Walls and edges beside brick, tile or planks, and the solid edges of a bridge there.', 'W-01'),
    'building': ('Outline and inner shapes of a landmark or building.', 'L-01'),
    'detail': ('The thin outline of a room, the sides of the way past an exit, fine lines inside symbols.', 'R-03'),
    'trail': ('The two sides of a covered way. Alone, any other dashed line.', 'E-08'),
    'water_edge': ('The edge of a pond or basin inside the floor.', 'S-04'),
    'decoration': ('Decorations such as tufts, hills and planters. With the red colour it is the one-way line.', 'E-09'),
    'leader': ("The thin line from a label to its place, and the shaft of an exit's arrow.", 'N-11'),
    'grid': ('The grid over the map.', 'N-05'),
    'step': ('Was for steps and stairs, which are no longer drawn. Now only the outline of a few symbols.', 'F-08'),
    'ripple': ('Lines in the waterfall symbol. Water itself is drawn without ripples.', 'S-03'),
    'highlight': ('Light lines inside dark symbols, such as trees and palms.', '')}
COLOURS = {
    'paper': ('The paper under everything, and the floor of a covered way.', 'E-08'),
    'floor_built': ('Floor laid with brick, tile or planks. Also the band of a road in the open.', 'F-01'),
    'floor_field': ('Floor of natural ground: rock, sand, grass, snow. It is to become darker than the paper.', 'F-01'),
    'ink': ('Dark ink as a filled shape. The finished map uses it for uneven natural walls.', 'W-01'),
    'ink_deco': ('Lighter ink as a filled shape, for small decorations.', 'L-03'),
    'water': ('Sea, lakes and rivers.', 'S-03'), 'water_city': ('The lighter water of finished city maps. No longer used for new ones.', 'S-03'),
    'pond': ('Ponds and springs.', 'S-03'), 'water_line': ('The colour of the ripple line.', 'S-03'),
    'building': ('Gold, only where the game map fills a building or landmark.', 'L-01'),
    'vegetation': ('Farms and areas of grass.', 'M-04'), 'tree': ('Broadleaf trees and conifers.', 'L-07'),
    'palm': ('Palms.', ''), 'canopy': ('Crowns of jungle trees.', ''), 'rock': ('Rocks and boulders.', ''),
    'crystal': ('Crystals.', ''),
    'mountain_wash': ('The shaded side of a mountain, hut or rock symbol. Not for drawing by hand.', 'L-04'),
    'edge_glow': ('An earlier, darker plan for the inner edge of natural floor; F-01 has the present one. Not for drawing by hand.', 'F-01'),
    'snow': ('Snow. The guide gives snow no colour of its own.', 'M-04'),
    'sand': ('Sand. The guide gives sand no colour of its own.', 'M-04'),
    'lava': ('Lava. The guide gives lava no colour of its own.', 'M-04'),
    'grid': ('Grid letters.', 'P-01'), 'compass': ('The compass rose.', 'P-01'),
    'compass_light': ('The lit half of the compass points.', 'P-01'),
    'label': ('Dark lettering, and the dot or arrowhead of a leader.', 'N-09'),
    'label_light': ('Light lettering: regions, doors, water.', 'N-09'),
    'label_exit_field': ("A city's exit to a World or Dungeon zone.", 'E-06'),
    'label_residential': ('The exit to the Residential Area.', 'E-07'),
    'one_way': ('One-way signs: the triangle, and the line when used as a line colour.', 'E-09')}
LETTERS = {
    'exit': ('The name of the zone an exit leads to.', 'N-09', 'North Road'),
    'exit_city': ('The same, for an exit from a city to another City.', 'E-06', 'Riverton'),
    'area': ('Streets, squares and other places.', 'N-07', 'Market Square'),
    'building': ('Buildings and shops.', 'N-09', 'Old Mill'), 'region': ('Regions and hills.', 'N-08', 'Windy Hills'),
    'water': ('Rivers, lakes and ponds.', 'N-08', 'Mill Pond'), 'door': ('Doors and gates.', 'N-09', 'West Door'),
    'sea': ('Seas and bays, in wide capitals. Planned.', 'P-01', 'BAY'),
    'zone_title': ("The zone's name in the banner. Planned.", 'P-01', 'OLD MOOR'),
    'nation': ("The nation above a city's map. Planned.", 'P-01', 'RIVERTON'),
    'grid': ('The letters and numbers of the grid. Planned.', 'P-01', 'H 8')}

MARK = r'\((?:(?:Akaden|Spalose|proposed)[, ][^()]*|under discussion)\)'
CLASS = r'rm-[sfct]-\w+'


def values(names):
    """The values of a class, or of a line class with a colour class, as the guide has them in brackets."""
    kind, name = re.fullmatch(r'rm-([sfct])-(\w+)', names.split()[0]).groups()
    if kind == 't':
        t = TOK['labels'][name]
        return f'`{PAL[t["colour"]]["value"]}`, {t["size_px"]} px'
    t = TOK['strokes'][name] if kind == 's' else {}
    colour = PAL[re.sub('^rm-c-', '', names.split()[1]) if ' ' in names else t.get('colour', name)]
    opacity = t.get('opacity', 1) * colour.get('opacity', 1)
    out = [f'`{colour["value"]}`'] + ([f'{opacity * 100:.0f} %'] if opacity < 1 else [])
    if t:
        out.append(f'{t["width_px"]:g} px')
    if t.get('dash_px'):
        out.append('dashes {} and gaps {}'.format(*t['dash_px']))
    return ', '.join(out)


def read_guide(folder=GUIDE):
    """({id: [(file, text, [notes])]}, the ids under discussion), from the guide's five files."""
    out, open_ids = {}, set()
    for name in FILES:
        items = None
        for line in (folder / f'{name}.md').read_text(encoding='utf-8').splitlines():
            m = re.match(r'- \*\*([A-Z]-\d\d)\*\* (.+)', line)
            if m:
                items = (name, m[2], [])
                out.setdefault(m[1], []).append(items)
                if 'under discussion' in m[2]:
                    open_ids.add(m[1])
            elif line.startswith('  - ') and items:
                items[2].append(line[4:])
            elif line.startswith('*') and 'under discussion' in line:
                open_ids.update(re.findall(r'[A-Z]-\d\d', line))
    return out, open_ids


def problems(guide):
    """Where the guide disagrees with the tokens, or a criterion or drawing has no place."""
    out = []
    known = {v['value'] for v in PAL.values()}
    for cid, parts in guide.items():
        if cid[0] not in SECTIONS:
            out.append(f'{cid}: no section for this letter')
        for name, text, notes in parts:
            for t in [text, *notes]:
                for c, got in re.findall(rf'`({CLASS}(?: rm-c-\w+)?)` \((`#[^)]*)\)', t):
                    try:
                        want = values(c)
                    except KeyError:
                        want = 'no such class'
                    if got != want:
                        out.append(f'{name}.md {cid}: {c} has {got}; the tokens say {want}')
                out += [f'{name}.md {cid}: {h} is not a colour of the tokens' for h in re.findall(r'`(#[0-9a-f]{6})`', t)
                        if h not in known and 'Not built yet' not in t]
    pics = {n for v in PICS.values() for n in v.split()} | {'anatomy'}
    out += [f'{c}: a drawing for a criterion the guide does not have' for c in PICS if c not in guide]
    out += [f'the drawing {n} has no place' for n in sorted(pics ^ set(RP.pics()))]
    css = (REPO / 'assets/style/tokens.css').read_text(encoding='utf-8')
    names = set(re.findall(r'^\.(rm-[a-z]+-\w+)\{', css, re.M))
    said = {f'rm-{k}-{x}' for ks, v in (('s m', LINES), ('f c', COLOURS), ('t mt', LETTERS)) for k in ks.split() for x in v}
    out += [f'{c}: a class in only one of tokens.css and the catalog' for c in sorted(names ^ said)]
    crit = {v[1] for d in (LINES, COLOURS, LETTERS) for v in d.values()} - {''}
    return out + [f'the catalog names {c}, which the guide does not have' for c in sorted(crit - set(guide))]


def rich(text, ids):
    """A line of the guide as HTML: bold, italics, code with its swatch, the marks, links to criteria and classes."""
    t = html.escape(text, quote=False)
    t = re.sub(MARK, lambda m: f'<span class="mark {re.match("[A-Za-z]+", m[0][1:])[0].lower()}">{m[0][1:-1]}</span>', t)

    def code(m):
        s = m[1]
        if re.fullmatch('#[0-9a-f]{6}', s):
            return f'<span class="hex"><i style="background:{s}"></i><code>{s}</code></span>'
        first = s.split()[0].replace('rm-c-', 'rm-f-')
        return f'<a href="#{first}"><code>{s}</code></a>' if re.fullmatch(CLASS, first) else f'<code>{s}</code>'
    t = re.sub(r'`([^`]+)`', code, t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'\*(.+?)\*', r'<em>\1</em>', t)
    return re.sub(r'\b([A-Z]-\d\d)\b', lambda m: f'<a href="#{m[1]}">{m[1]}</a>' if m[1] in ids else m[1], t)


def figures(names, pics):
    out = ''
    for q in (q for n in names.split() for q in pics[n]):
        mark = '' if q['ok'] is None else '<b class="{}">{}</b> '.format(*(('yes', 'Right:') if q['ok'] else ('no', 'Wrong:')))
        out += f'<figure{" class=wide" if q["w"] > 300 else ""}>{q["svg"]}<figcaption>{mark}{q["cap"]}</figcaption></figure>\n'
    return f'<div class="pics">\n{out}</div>\n'


def criterion(cid, parts, open_ids, pics):
    body = ''
    for name, text, notes in parts:
        text, *more = text.split('\n')
        where = f'<span class="on">{FILES[name]}</span>' if len(parts) > 1 or name != 'common' else ''
        body += f'<p class="t">{where}{rich(text, IDS)}</p>\n'
        if notes:
            body += '<ul>' + ''.join(f'<li{" class=check" if n.startswith("Check:") else ""}>{rich(n, IDS)}</li>' for n in notes) + '</ul>\n'
    talk = '<span class="talk">under discussion</span>' if cid in open_ids else ''
    body = body if not talk else body.replace('<span class="mark under">under discussion</span>', '')
    return (f'<article id="{cid}"><div class="id"><a href="#{cid}">{cid}</a>{talk}</div><div>{body}'
            + (figures(PICS[cid], pics) if cid in PICS else '') + '</div></article>\n')


def types():
    """T-01: the table of the types in the guide's SKILL.md."""
    rows = re.findall(r'^\| (City|World|Dungeon|Battlefield) \| (.+?) \|', (GUIDE / 'SKILL.md').read_text(encoding='utf-8'), re.M)
    assert len(rows) == 4, 'the table of the types in SKILL.md'
    return [('common', 'Every map has a type.', [f'**{a}**: {b}.' for a, b in rows])]


def catalog(ids):
    symbols = {}
    for f in sorted((REPO / 'assets/stencils').glob('*.svg')):
        if f.stem not in ('stencils', 'patterns'):
            for c in re.findall(r'class="([^"]*)"', re.sub(r'<style.*?</style>', '', f.read_text(encoding='utf-8'), flags=re.S)):
                for x in c.split():
                    symbols.setdefault(x, set()).add(f.stem)

    def card(c, why, crit, svg, vals, code):
        s = sorted(symbols.get(c, ()))
        used = f' In the symbol{"s" * (len(s) > 1)} {", ".join(s)}.' if s else ''
        link = f' <a href="#{crit}">{crit}</a>' if crit else ''
        return (f'<div class="k" id="{c}">{svg}<h4>{c}</h4><p>{html.escape(why, quote=False)}{used}{link}</p>'
                f'<p class="v">{rich(vals, ids)}</p><pre>{html.escape(code)}</pre></div>\n')

    def view(body, w=150, h=56):
        return f'<svg viewBox="0 0 {w} {h}" aria-hidden="true"><rect class="rm-f-paper" width="{w}" height="{h}"/>{body}</svg>'
    lines = fills = text = ''
    for x, (why, crit) in LINES.items():
        c, t = f'rm-s-{x}', TOK['strokes'][x]
        under = {'highlight': 'rm-f-tree', 'ripple': 'rm-f-water', 'trail': 'rm-f-floor_field'}.get(x)
        bg = f'<rect class="{under}" width="150" height="56"/>' if under else ''
        if x in ('wall', 'water_edge', 'decoration', 'ripple', 'highlight'):
            pts = RP.smooth([(14, 34), (50, 22), (96, 34), (136, 22)])
        elif x in ('wall_built', 'building', 'step', 'detail'):
            pts = [(14, 38), (60, 38), (60, 18), (136, 18)]
        else:
            pts = [(14, 28), (136, 28)]
        svg = RP.wob(pts, 5) if x == 'wall' else RP.line(c, *pts)
        if x == 'trail':                          # as it is mostly used: a covered way
            svg = '<rect class="rm-f-paper" x="14" y="14" width="122" height="28"/>' + RP.line(c, (14, 14), (136, 14)) + RP.line(c, (14, 42), (136, 42))
        vals = values(c) + f', {"round" if t["join"] == "round" else "sharp"} corners'
        lines += card(c, why, crit, view(bg + svg), vals, f'<path class="{c}" d="M100 200 L300 200"/>')
    for x, (why, crit) in COLOURS.items():
        c = f'rm-f-{x}'
        code = f'<rect class="{c}" x="100" y="100" width="80" height="60"/>'
        if x == 'one_way':
            code = f'<path class="rm-s-decoration rm-c-one_way" d="M100 200 L100 240"/>\n<path class="{c}" d="M106 213 L106 227 L118 220 Z"/>'
        fills += card(c, why, crit, view(f'<rect class="{c}" x="14" y="10" width="122" height="36"/>'), values(c), code)
    for x, (why, crit, sample) in LETTERS.items():
        c, t = f'rm-t-{x}', TOK['labels'][x]
        f = TOK['fonts'][t['font']]
        vals = values(c) + f', {f["family"]}{" italic" if f.get("style") == "italic" else ""}' + (', capitals' if t.get('case') == 'upper' else '')
        svg = view(f'<text class="{c}" x="{186 if x == "sea" else 170}" y="46" text-anchor="middle">{sample}</text>', 340, 70)
        text += card(c, why, crit, svg, vals, f'<text class="{c}" x="100" y="200">{sample}</text>')
    return [('lines', 'Lines', 'A line class sets colour, width, corners and dashes. The finished map has the same class under another name, <code>rm-m-</code> instead of <code>rm-s-</code>, because it is drawn at a quarter of the scale; it looks the same.', lines),
            ('colours', 'Colours', 'A colour class fills a shape. Each has a twin, <code>rm-c-</code> instead of <code>rm-f-</code>, that gives a line this colour; it is added to a line class.', fills),
            ('lettering', 'Lettering', 'A lettering class sets font, size and colour. In the finished map its name is <code>rm-mt-</code> instead of <code>rm-t-</code>. A colour class does not work on lettering, so the red and the blue exit names set their colour directly.', text)]


STYLE = '''
:root{color-scheme:dark;--ink:INK;--label:LABEL;--bg:#17130f;--raise:#1f1a15;--line:#3a3027;--line2:#54463a;--text:#f0e5d0;--soft:#b9a98f;--quiet:#9a8a72;--gold:#e8c058;--sky:#a9bcc4;--red:#e08a78;
--serif:"Crimson Pro",Constantia,Georgia,serif;--sans:"Segoe UI",system-ui,sans-serif;--mono:ui-monospace,"Cascadia Mono",Consolas,Menlo,monospace}
*{box-sizing:border-box}html{background:var(--bg);scroll-padding-top:20px}
body{margin:0 auto;max-width:1240px;padding:0 32px 120px;color:var(--text);font:400 15px/1.5 var(--sans);display:grid;grid-template-columns:220px minmax(0,1fr);gap:0 56px}
a{color:inherit;text-decoration-color:var(--line2);text-underline-offset:3px}a:hover{color:var(--gold)}:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
header{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,560px);gap:28px 56px;align-items:center;padding:52px 0 32px;border-bottom:1px solid var(--line)}
h1{font:500 50px/1.05 var(--serif);margin:0 0 16px}header p{font:400 18px/1.5 var(--serif);color:var(--soft);margin:0 0 12px}header .mark{font-size:14px}
figure{margin:0}svg{display:block;width:100%;border-radius:8px}figcaption{color:var(--soft);font-size:13.5px;margin-top:6px}.yes{color:var(--gold)}.no{color:var(--red)}
nav{position:sticky;top:0;align-self:start;max-height:100vh;overflow:auto;padding:28px 0}nav a{display:block;color:var(--soft);text-decoration:none;padding:4px 0 4px 13px;border-left:2px solid var(--line)}nav a.gap{margin-top:16px}
main{min-width:0}section{padding-top:44px}h2{font:500 32px/1.15 var(--serif);margin:0 0 8px}.intro{color:var(--soft);max-width:70ch;margin:0 0 10px}
article{display:grid;grid-template-columns:104px minmax(0,1fr);gap:0 16px;padding:18px 0;border-top:1px solid var(--line)}article:target,.k:target{background:var(--raise)}
.id a{font-weight:600;text-decoration:none}.talk{display:block;color:var(--sky);font-size:13px}
.t{font:400 19.5px/1.45 var(--serif);max-width:66ch;margin:0 0 6px}.on{font:600 13px/1 var(--sans);color:var(--gold);margin-right:9px}
.mark{font:400 13px/1 var(--sans);color:var(--quiet)}.mark.proposed{color:var(--sky)}
ul{margin:4px 0 8px;padding-left:18px;color:var(--soft);max-width:80ch}li{margin:3px 0}.check{color:var(--text)}.check::marker{content:'✓ ';color:var(--gold)}code,pre{font:500 13px/1.5 var(--mono)}
.hex{white-space:nowrap}.hex i{display:inline-block;width:15px;height:15px;border-radius:3px;margin-right:6px;vertical-align:-2px;border:1px solid var(--line2)}
.pics{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,280px));gap:14px 18px;margin-top:12px}.wide{grid-column:1/-1;max-width:578px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,370px),1fr));gap:0 36px}.k{padding:18px 0;border-top:1px solid var(--line);min-width:0}.k>svg{height:76px;background:PAPER}
h4{font:600 14.5px/1.4 var(--mono);margin:10px 0 0}.k p{margin:4px 0 0}.k .v{color:var(--soft);font-size:14px}pre{margin:9px 0 0;background:var(--raise);border-radius:8px;padding:9px 12px;white-space:pre-wrap;overflow-wrap:anywhere;color:var(--soft)}
@media(max-width:860px){body,header{grid-template-columns:minmax(0,1fr)}body{padding:0 18px 60px}nav{display:none}article{grid-template-columns:minmax(0,1fr)}.talk{display:inline;margin-left:10px}}
'''.replace('INK', PAL['ink']['value']).replace('LABEL', PAL['label']['value']).replace('PAPER', PAL['paper']['value'])
IDS = set()


def page():
    guide, open_ids = read_guide()
    guide['T-01'] = types()
    bad = problems(guide)
    if bad:
        raise SystemExit('the style guide does not fit:\n  ' + '\n  '.join(bad))
    IDS.clear()
    IDS.update(guide)
    pics = RP.pics()
    css = (REPO / 'assets/style/tokens.css').read_text(encoding='utf-8')
    css = '\n'.join(ln for ln in css.splitlines() if re.match(r'\.rm-[sfct]-', ln))
    stencils = sorted(set(re.findall(r'href="#rm-([\w-]+)"', ' '.join(q['svg'] for v in pics.values() for q in v))))
    symbols = ''.join(re.sub(r'\srm:anchor="[^"]*"|<title>.*?</title>|\n\s*', '', re.search(
        r'<symbol\b.*?</symbol>', (REPO / f'assets/stencils/{n}.svg').read_text(encoding='utf-8'), re.S)[0]) + '\n' for n in stencils)
    body, nav = '', ''
    for letter, title in SECTIONS.items():
        rows = ''.join(criterion(c, guide[c], open_ids, pics) for c in sorted(guide) if c[0] == letter)
        body += f'<section id="{letter}"><h2>{title}</h2>\n{rows}</section>\n'
        nav += f'<a href="#{letter}">{title}</a>\n'
    for n, (sid, title, intro, cards) in enumerate(catalog(IDS)):
        body += f'<section id="{sid}"><h2>{title}</h2><p class="intro">{intro}</p>\n<div class="cards">\n{cards}</div></section>\n'
        nav += f'<a{" class=gap" if n == 0 else ""} href="#{sid}">Classes: {title.lower()}</a>\n'
    first = pics['anatomy'][0]
    return f'''<!doctype html>
<!-- Generated by tools/style/reference.py from the style guide and assets/style/tokens.json. Change those, not this file. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Remapster style guide: reference</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Crimson+Pro:ital,wght@0,400..700;1,400..700&amp;family=Uncial+Antiqua&amp;display=swap">
<style>
{css}{STYLE}</style>
</head>
<body>
<svg style="position:absolute;width:0;height:0" aria-hidden="true"><defs>
{symbols}</defs></svg>
<header><div><h1>Remapster style guide</h1>
<p>How a finished map looks, with an example where one helps. Sizes are px of the 2048 px map.</p>
<p>A name and a date stand after what that editor decided. <span class="mark proposed">proposed</span> is not decided yet. What has no mark is how the maps have been drawn so far. <span class="talk" style="display:inline">under discussion</span>: the editors are still talking about it, and it holds as written until they decide.</p></div>
<figure>{first["svg"]}<figcaption>{first["cap"]}</figcaption></figure></header>
<nav aria-label="Sections">
{nav}</nav>
<main>
{body}</main>
</body>
</html>
'''


def main(argv):
    text = page()
    if '--check' in argv:
        if not OUT.exists() or OUT.read_text(encoding='utf-8') != text:
            raise SystemExit(f'{OUT.relative_to(REPO)} is out of date: run python3 tools/style/reference.py')
        return
    OUT.write_text(text, encoding='utf-8', newline='\n')
    print(f'{OUT.relative_to(REPO)}: {len(IDS)} criteria, {len(LINES) + len(COLOURS) + len(LETTERS)} classes, {len(text) // 1024} KB')


if __name__ == '__main__':
    main(sys.argv[1:])
