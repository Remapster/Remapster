"""The stencil gallery: the common stencils, in pictures that build.py makes from the stencils and the tokens.

assets/style/stencil-gallery-<n>.svg and .png. Of each stencil: its size on a 2048 px map, once larger if there is room, its id
as a drawing names it, and when to use it (`use` in tokens.json, the only place where that stands). `group` puts it under a
heading. `gallery` of a stencil in the tokens says whether it is in here: "common"; "specialized", for one map or a few named
ones, which a role finds in its folder style/stencils; "none", which no role draws. The PNG carries a hash of its SVG.
"""
import hashlib
import io
import math
import os
import subprocess
from xml.sax.saxutils import escape

from PIL import Image, PngImagePlugin

FOLDER = 'assets/style'
PAGES = (('trees and plants', 'hills, rocks and crystals'), ('water', 'buildings', 'marks and arrows'))
MARKS = 'common', 'specialized', 'none'
NOTE = 'Not shown: specialized stencils. Search the folder style/stencils for more.'
WIDE, COLUMNS, MARGIN, GAP = 1500, 5, 24, 16                # px of the picture; a role's viewer shows 1500 without making it smaller
CELL = (WIDE - 2 * MARGIN) / COLUMNS
LARGER, HIGH = 2, 170                                       # the second drawing: this much larger, but no higher than this
ID, USE, LINE = 24, 20, 23                                  # type sizes, and from line to line
OWN = ('.head{font:600 32px "Crimson Pro",Georgia,serif;fill:#432206}.id{font:700 %dpx "Crimson Pro",Georgia,serif;fill:#432206}'
       '.use{font:%dpx "Crimson Pro",Georgia,serif;fill:#432206}.note{font:italic 600 24px "Crimson Pro",Georgia,serif;fill:#432206}' % (ID, USE))


def shown(tokens):
    """{group: [names]} of the common stencils. One without a mark, its `use` or a known `group` stops the build."""
    out = {g: [] for page in PAGES for g in page}
    for name, s in tokens['stencils'].items():
        if name == 'note':
            continue
        mark = s.get('gallery')
        if mark not in MARKS:
            raise SystemExit(f'stencils.{name} in the tokens needs `gallery`, one of: ' + ', '.join(MARKS))
        if mark != 'none' and not s.get('use'):
            raise SystemExit(f'stencils.{name} in the tokens needs `use`, a few words on when to use it')
        if mark == 'common':
            if s.get('group') not in out:
                raise SystemExit(f'stencils.{name} in the tokens needs `group`, one of: ' + ', '.join(out))
            out[s['group']].append(name)
    return out


def sizes(spec):
    """[(width, height)]: as on the map, and larger where the cell has room for a drawing that is worth it."""
    w, h = spec['size_px']
    k = min(LARGER, HIGH / h, (CELL - 2 * GAP - w) / w)
    return [(w, h)] + ([(w * k, h * k)] if k >= 1.25 else [])


def columns(spec):
    """How many columns a stencil takes: more than one if it is wider than a cell."""
    return math.ceil((spec['size_px'][0] + GAP) / CELL)


def rows(tokens, names):
    """The names, as many to a row as its columns hold."""
    out, left = [], 0
    for n in names:
        need = columns(tokens['stencils'][n])
        if need > left:
            out.append([])
            left = COLUMNS
        out[-1].append(n)
        left -= need
    return out


def lines(text, most):
    out = ['']
    for word in text.split():
        if out[-1] and len(out[-1]) + 1 + len(word) > most:
            out.append('')
        out[-1] = f'{out[-1]} {word}'.strip()
    return out


def pictures(tokens, symbols, rules):
    """The SVG of each page. `symbols`: {name: <symbol>}, `rules`: the CSS of the classes."""
    groups, out = shown(tokens), []
    for page in PAGES:
        body, y, used = [], MARGIN, []
        for group in page:
            names = groups[group]
            if not names:
                continue
            y += 34
            body.append(f'<text class="head" x="{MARGIN}" y="{y}">{escape(group[0].upper() + group[1:])}</text>')
            y += GAP
            for row in rows(tokens, names):
                drawn = [sizes(tokens['stencils'][n]) for n in row]
                foot = y + max(h for both in drawn for _, h in both)
                deep = 0
                at = MARGIN
                for name, both in zip(row, drawn):
                    s, x = tokens['stencils'][name], at
                    wide = columns(s) * CELL
                    for w, h in both:
                        body.append(f'<use href="#rm-{name}" x="{at:.1f}" y="{foot - h:.1f}" width="{w:.1f}" height="{h:.1f}"/>')
                        at += w + GAP
                    at = x + wide
                    says = lines(s['use'], int((wide - GAP) / (USE * .43)))
                    body.append(f'<text class="id" x="{x:.1f}" y="{foot + 26:.1f}">rm-{name}</text>')
                    body += [f'<text class="use" x="{x:.1f}" y="{foot + 26 + LINE * (j + 1):.1f}">{escape(t)}</text>' for j, t in enumerate(says)]
                    deep = max(deep, len(says))
                    used.append(name)
                y = round(foot + 26 + LINE * deep + 1.5 * GAP)
        y += LINE + GAP
        body.append(f'<text class="note" x="{MARGIN}" y="{y - GAP}">{NOTE}</text>')
        out.append(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:rm="urn:remapster" width="{WIDE}" height="{y}" viewBox="0 0 {WIDE} {y}">\n'
                   '<!-- Generated by tools/style/build.py (gallery.py) from the stencils and the tokens. -->\n'
                   f'<style>\n{rules}{OWN}\n</style>\n<defs>\n' + '\n'.join(symbols[n] for n in used)
                   + '\n</defs>\n<rect width="100%" height="100%" class="rm-f-paper"/>\n' + '\n'.join(body) + '\n</svg>\n')
    return out


def names():
    return [f'stencil-gallery-{i}' for i in range(1, len(PAGES) + 1)]


def sha(svg):
    return hashlib.sha256(svg.encode()).hexdigest()[:16]


def write(tokens, symbols, css, png=False):
    """The files, the pictures only with `png`. Returns what it wrote."""
    done = []
    for name, svg in zip(names(), pictures(tokens, symbols, css)):
        path = os.path.join(FOLDER, name)
        with open(path + '.svg', 'w', encoding='utf-8', newline='\n') as f:
            f.write(svg)
        done.append(path + '.svg')
        if png:
            raw = subprocess.run(['rsvg-convert', path + '.svg'], capture_output=True, check=True).stdout
            note = PngImagePlugin.PngInfo()
            note.add_text('gallery', sha(svg))
            Image.open(io.BytesIO(raw)).convert('RGB').quantize(256, dither=Image.Dither.NONE).save(path + '.png', 'PNG', optimize=True, pnginfo=note)
            done.append(path + '.png')
    return done
