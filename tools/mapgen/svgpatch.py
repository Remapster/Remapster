"""The text of drawing.svg and decor.svg in one fixed layout, and a patch between two of them (SPEC 46). Our own code.

`layout`: one element to a line, its attributes in one order, paths in absolute commands with at most two decimals, and
nothing of what Inkscape adds, nor comments. Ids and the drawing order stay. A file that only was formatted anew, or saved in Inkscape,
gives the same text, and the text of a text is itself. `wrap` puts each point of a shape on a line of its own: a diff then
shows the two points that moved, not the 6,000 characters of their path.

`make` and `apply` are the unified diff over the wrapped text. A patch names the version it was made from, so `apply`
allows for nothing: a line that is not the expected one stops it.
"""
import difflib
import re

from lxml import etree

from .layout import path_commands

SVG, XLINK = '{http://www.w3.org/2000/svg}', '{http://www.w3.org/1999/xlink}'
FIRST, LAST = ('id', 'data-layer', 'class'), ('transform', 'points', 'd')
# what is a length on the map: only these lose their third decimal
PLACED = {'x', 'y', 'x1', 'y1', 'x2', 'y2', 'cx', 'cy', 'r', 'rx', 'ry', 'width', 'height'}
NUM = re.compile(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?')
HUNK = re.compile(r'@@ -(\d+)(?:,(\d+))? \+\d+(?:,(\d+))? @@')


class Refused(ValueError):
    """The patch does not fit the text it is applied to."""


# ---- the layout -------------------------------------------------------------------------------------------------------

def _num(v, places=2):
    s = f'{float(v):.{places}f}'.rstrip('0').rstrip('.')
    return '0' if s == '-0' else s


def _path(d):
    """Path data as [text], one absolute command each: M, L, C, S, Q, T, A or Z."""
    out, x, y, x0, y0 = [], 0.0, 0.0, 0.0, 0.0
    for c, v in path_commands(d):
        u = c.upper()
        if u == 'Z':
            out.append('Z')
            x, y = x0, y0
            continue
        if c != u:                                # relative
            if u == 'H':
                v = [v[0] + x]
            elif u == 'V':
                v = [v[0] + y]
            elif u == 'A':
                v = [*v[:5], v[5] + x, v[6] + y]
            else:
                v = [a + (y if i % 2 else x) for i, a in enumerate(v)]
        if u in 'HV':
            u, v = 'L', [v[0], y] if u == 'H' else [x, v[0]]
        x, y = v[-2:]
        if u == 'M':
            x0, y0 = x, y
        n = [_num(a) for a in v]
        out.append(f'A{n[0]},{n[1]} {n[2]} {n[3]} {n[4]} {n[5]},{n[6]}' if u == 'A' else
                   u + ' '.join(f'{a},{b}' for a, b in zip(n[::2], n[1::2])))
    return out


def _value(k, v, wrap):
    if k in ('d', 'points'):
        if k == 'd':
            rows = _path(v)
        else:
            n = [_num(a) for a in NUM.findall(v)]
            rows = [f'{a},{b}' for a, b in zip(n[::2], n[1::2])]
        return '\n' + '\n'.join(rows) + '\n' if wrap and len(rows) > 2 else ' '.join(rows)
    v = ' '.join(v.split())
    if k == 'transform':
        return re.sub(r'\s*\(([^)]*)\)', lambda m: f'({",".join(_num(n, 6) for n in NUM.findall(m[1]))})', v)
    return NUM.sub(lambda m: _num(m[0]) if '.' in m[0] else m[0], v) if k in PLACED else v


def _attrs(e, root, wrap):
    a = {}
    for k, v in e.attrib.items():
        k = k.removeprefix(XLINK)
        if k.startswith('{') or e is root and k in ('id', 'version') or k == 'id' and e.tag == f'{SVG}defs':
            continue                              # Inkscape's own
        a.setdefault(k, v)
    order = lambda k: (0, FIRST.index(k)) if k in FIRST else (2, LAST.index(k)) if k in LAST else (1, k)
    safe = lambda v: v.replace('&', '&amp;').replace('<', '&lt;').replace('"', '&quot;')
    return ''.join(f' {k}="{_value(k, safe(a[k]), wrap)}"' for k in sorted(a, key=order))


def layout(text, wrap=False):
    """The text of an SVG (str or bytes) in the fixed layout."""
    parser = etree.XMLParser(remove_comments=True, huge_tree=True, resolve_entities=False)
    root = etree.fromstring(text.encode('utf-8') if isinstance(text, str) else text, parser)
    out = []

    def go(e):
        name, said = e.tag[len(SVG):], (e.text or '').strip()
        kids = [c for c in e if isinstance(c.tag, str) and c.tag.startswith(SVG)]
        if name == 'defs' and not kids:           # Inkscape adds an empty one
            return
        if name == 'style':
            out.append(f'<style{_attrs(e, root, wrap)}>')
            out.extend(' '.join(r.split()) for r in re.findall(r'[^{}]+\{[^}]*\}', said))
            out.append('</style>')
        elif name in ('text', 'tspan') or said and not kids:
            whole = etree.tostring(e, with_tail=False, encoding='unicode').replace(f' xmlns="{SVG[1:-1]}"', '')
            out.append(re.sub(r'\s*\n\s*', ' ', whole))
        elif kids or name == 'g':
            out.append(f'<{name}{_attrs(e, root, wrap)}>')
            for c in kids:
                go(c)
            out.append(f'</{name}>')
        else:
            out.append(f'<{name}{_attrs(e, root, wrap)}/>')
    out.append(f'<svg xmlns="{SVG[1:-1]}"{_attrs(root, root, wrap)}>')
    for c in root:
        if isinstance(c.tag, str) and c.tag.startswith(SVG):
            go(c)
    return '\n'.join([*out, '</svg>']) + '\n'


def twice(text):
    """The ids an SVG uses more than once. Inkscape renames one of them without a word."""
    seen, out = set(), []
    for e in etree.fromstring(text.encode('utf-8') if isinstance(text, str) else text, etree.XMLParser(huge_tree=True)).iter():
        i = e.get('id') if isinstance(e.tag, str) else None
        if i in seen and i not in out:
            out.append(i)
        seen.add(i) if i else None
    return out


# ---- the patch ---------------------------------------------------------------------------------------------------------

def make(old, new, old_name, new_name):
    """The unified diff of two wrapped texts, '' for the same. A hunk's first line names the element it begins in."""
    a = old.split('\n')[:-1]                      # as `apply`: str.splitlines takes other marks for a line's end too
    out = list(difflib.unified_diff(a, new.split('\n')[:-1], old_name, new_name, lineterm=''))
    for i, line in enumerate(out):
        m = HUNK.match(line)
        if m:
            at = next((s for s in reversed(a[:int(m[1])]) if s.startswith('<') and ' id="' in s), '')
            out[i] = f'{line} {at[:80]}'.rstrip()
    return ''.join(f'{line}\n' for line in out)


def hunks(patch):
    """{name of the new file: [(first line of the old, [lines with their ' ', '-' or '+'])]} of a patch's text."""
    out, lines, i, at = {}, patch.split('\n'), 0, None
    while i < len(lines):
        m = HUNK.match(lines[i])
        i += 1
        if m and at is not None:
            old, new = (int(n) if n is not None else 1 for n in m.group(2, 3))
            k = i
            while old > 0 or new > 0:
                sign = lines[i][:1] if i < len(lines) else ''
                if sign not in (' ', '-', '+') or not sign:
                    raise Refused(f'a hunk of {at} ends too early')
                old, new, i = old - (sign != '+'), new - (sign != '-'), i + 1
            out[at].append((int(m[1]) - (m[2] != '0'), lines[k:i]))
        elif lines[i - 1].startswith('+++ '):
            at = lines[i - 1][4:]
            out[at] = []
    return out


def apply(old, changes):
    """The new text, from the old wrapped text and its hunks. Refused when a line is not as the patch has it."""
    a, out, at = old.split('\n')[:-1], [], 0
    for first, lines in changes:
        out += a[at:first]
        was = [s[1:] for s in lines if s[0] != '+']
        if first < at or a[first:first + len(was)] != was:
            raise Refused(f'line {first + 1} is not as the patch has it')
        out += [s[1:] for s in lines if s[0] != '-']
        at = first + len(was)
    return '\n'.join(out + a[at:]) + '\n'
