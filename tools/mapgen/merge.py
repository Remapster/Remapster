"""Three versions of a drawing, decor or labels.json made into one, piece by piece (SPEC 46). Our own code.

A change of an original reaches its alternate this way: `a` is the original as the alternate's patch knows it, `c` the alternate,
`b` the original now. A piece that one side alone changed is as that side has it. Where both changed it, the alternate's stays and
the piece is named, for somebody to decide. The same holds for the group a piece is in, for the groups, and for the drawing order.

git's own merge works by line and was wrong without a word 16 times in 660 tests; this one never was (design of 2026-12-24).
"""
import bisect
import collections
import itertools
import re

import numpy as np

from . import svgpatch as P


OPEN = re.compile(r'<\w+(?: [\w:.-]+="[^"]*")*>')      # a row that opens an element; its attributes may hold a >


class Unclear(ValueError):
    """A version whose pieces cannot be told apart: an id is there twice, or missing."""


def pieces(text):
    """(the root's line, [[group id, its line or None, {piece id: text}]]) of an SVG. What is in no group, a style say, is a
    group of its own without a line."""
    rows = P.layout(text).split('\n')[:-2]        # without </svg> and the last line's end
    named = lambda row: (re.match(r'<\w+[^>]*? id="([^"]*)"', row) or [None, None])[1]

    def end(k):
        """The row after the element that begins at row k."""
        if rows[k].endswith('/>') or not OPEN.fullmatch(rows[k]):
            return k + 1
        close, k = f'</{re.match(r"<(\w+)", rows[k])[1]}>', k + 1
        while rows[k] != close:
            k = end(k) if rows[k].startswith('<') else k + 1
        return k + 1

    out, k, seen = [], 1, set()
    while k < len(rows):
        stop, tag, name = end(k), re.match(r'<(\w+)', rows[k])[1], named(rows[k])
        if tag != 'g' or rows[k].endswith('/>'):
            group = [name or tag, None, {name or tag: '\n'.join(rows[k:stop])}]
        else:
            group, i = [name, rows[k], {}], k + 1
            while i < stop - 1:
                j, piece = end(i), named(rows[i])
                if piece is None or piece in group[2]:
                    raise Unclear(f'the id {piece} is there twice' if piece else f'a piece without an id in the group {name}')
                group[2][piece] = '\n'.join(rows[i:j])
                i = j
        ids = [group[0], *group[2]] if group[1] else [group[0]]
        if None in ids or seen & set(ids):
            raise Unclear('a group without an id' if None in ids else f'the id {min(seen & set(ids))} is there twice')
        seen |= set(ids)
        out.append(group)
        k = stop
    return rows[0], out


def _moved(x, y):
    """Which common entries of y lie elsewhere than in x: all but the longest run that kept its order."""
    at = {i: n for n, i in enumerate(x)}
    tails, last, before = [], [], {}
    common = [i for i in y if i in at]
    for i in common:
        n = bisect.bisect_left(tails, at[i])
        before[i] = last[n - 1] if n else None
        tails[n:n + 1], last[n:n + 1] = [at[i]], [i]
    keep, i = set(), last[-1] if last else None
    while i is not None:
        keep.add(i)
        i = before[i]
    return [i for i in common if i not in keep]


def _shifted(x, y):
    """The common entries of y that may have changed their place: all that not every longest run has. Of two that were exchanged
    `_moved` names one, this both."""
    at = {i: n for n, i in enumerate(x)}
    common = [i for i in y if i in at]

    def runs(places):
        """How long the longest rising run is that ends at each place."""
        tails, out = [], []
        for v in places:
            n = bisect.bisect_left(tails, v)
            tails[n:n + 1] = [v]
            out.append(n + 1)
        return out
    to, on = runs([at[i] for i in common]), runs([-at[i] for i in reversed(common)])[::-1]
    whole = max(to, default=0)
    held = collections.Counter(p for p, q in zip(to, on) if p + q - 1 == whole)
    return {i for i, p, q in zip(common, to, on) if p + q - 1 < whole or held[p] > 1}


def _lined(a, c, b, left):
    """(the order of the entries `left`: b's, with what c added or moved behind the entry it stands behind there; those both moved)."""
    moved = _moved(a, c)
    own = {i for i in c if i not in a} | set(moved)
    out = [i for i in b if i in left and i not in own]
    for n, i in enumerate(c):
        if i in left and i not in out:
            out.insert(next((out.index(j) + 1 for j in reversed(c[:n]) if j in out), 0), i)
    out += [i for i in b if i in left and i not in out]
    return out + [i for i in left if i not in out], [i for i in moved if i in _moved(a, b)]


def _misplaced(got, a, c, b):
    """The pieces of the order `got` that lie wrong, by every pair: the side that alone changed which of two lies on top is right, as
    is a side that alone has both. Of a wrong pair the piece in more wrong pairs is named."""
    def says(order):
        """For each pair 1 where the second lies on top, -1 where the first does, 0 where this side lacks one."""
        at = {i: k for k, i in enumerate(order)}
        r = np.array([at.get(i, np.nan) for i in got], float)
        d = r[None, :] - r[:, None]
        return np.where(np.isnan(d), 0, np.sign(d)).astype(np.int8)
    A, C, B = says(a), says(c), says(b)
    want = np.select([C == 0, B == 0, C == A, B == A, B == C], [B, C, B, C, B], 2)
    bad = np.triu((want != 0) & (want != 1), 1)
    bad, out = bad | bad.T, []
    while bad.any():
        k = int(bad.sum(0).argmax())
        out.append(got[k])
        bad[k] = bad[:, k] = False
    return out


def svg(a, c, b):
    """(the merged text in the fixed layout, [(what both sides did, id)]). Unclear when a version cannot be taken apart."""
    versions = [pieces(x) for x in (a, c, b)]
    told = []

    def three(x, y, z, what, i):
        """The value of three: the side's that changed it, the alternate's when both did."""
        if x == y:
            return z
        if z not in (x, y):
            told.append((what + (', gone in the original' if z is None else ', gone in the alternate' if y is None else ''), i))
        return y
    groups = [{g[0]: g for g in v[1]} for v in versions]
    text = [{i: t for g in v[1] for i, t in g[2].items()} for v in versions]
    at = [{i: g[0] for g in v[1] for i in g[2]} for v in versions]
    every = lambda some: dict.fromkeys(i for n in (2, 1, 0) for i in some[n])
    # The pieces each side laid into another group or elsewhere in the order: that is a change too, for one the other side took out.
    laid = [{i for i in at[n] if i in at[0] and at[n][i] != at[0][i]}.union(
        *(_shifted(list(groups[0][k][2]), list(g[2])) for k, g in groups[n].items() if k in groups[0])) for n in range(3)]
    shifted = [_shifted(list(groups[0]), list(g)) for g in groups]       # and the groups laid elsewhere, with all in them

    root = three(*(v[0] for v in versions), 'both changed the root', 'svg')
    what, where = {}, {}
    for i in every(text):
        x, y, z = (d.get(i) for d in text)
        t = three(x, y, z, 'both changed it', i)
        k = at[0].get(i)
        if x == y and z is None and i in laid[1]:
            t, _ = y, told.append(('both changed it, gone in the original', i))
        elif x == y and z is None and k in shifted[1] and k not in groups[2]:
            t = y                                 # the loop over the groups tells it
        elif x == z and y is None and i in laid[2]:
            told.append(('both changed it, gone in the alternate', i))
        elif x == z and y is None and k in shifted[2] and k not in groups[1]:
            told.append(('both changed the group, gone in the alternate', k))
        if t is None:
            continue
        x, y, z = (d.get(i) for d in at)
        what[i], where[i] = t, y if z is None or y not in (None, x) else z
        if None not in (x, y, z) and len({x, y, z}) == 3:
            told.append(('both moved it to another group', i))
    line = lambda n, k: groups[n][k][1] if k in groups[n] else None
    heads = {k: three(*(line(n, k) for n in range(3)), 'both changed the group', k) for k in every(groups)}
    for k in groups[0]:                           # what holds for a group holds for all in it: its level, its look
        was, *now = (line(n, k) for n in range(3))
        for n, other in ((1, 2), (2, 1)):
            if now[other - 1] is None and was is not None and k in where.values():
                told.append(('a group that one side took out stays, for what the other changed', k))
            elif now[n - 1] is not None and now[other - 1] != was and any(
                    at[n][i] == k and (text[n][i] != text[0].get(i) or at[0].get(i) != k) for i in at[n]):
                told.append(('one side changed the group, the other a piece in it', k))
    used = set(where.values())
    for k in used:
        heads[k] = heads.get(k) or next((line(n, k) for n in (2, 1, 0) if line(n, k)), None)
    left = [k for k in heads if k in used or heads[k] and k in groups[1] and k in groups[2]]
    order, both = _lined(*([g[0] for g in v[1]] for v in versions), left)
    told += [('both moved the group', k) for k in both]
    rows, drawn = [root], []
    for k in order:
        some, both = _lined(*(list(d[k][2]) if k in d else [] for d in groups), [i for i in what if where[i] == k])
        told += [('both moved it in the drawing order', i) for i in both]
        drawn += some
        rows += [heads[k]] * bool(heads[k]) + [what[i] for i in some] + ['</g>'] * bool(heads[k])
    known = {i for _, i in told}
    told += [('its place in the drawing order', i) for i in _misplaced(drawn, *(list(d) for d in text)) if i not in known]
    text = '\n'.join([*rows, '</svg>']) + '\n'
    if again := P.twice(text):
        raise Unclear(f'the id {", ".join(again)} would be there twice: each side has it in another place')
    return text, list(dict.fromkeys(told))


def renamed(text, old, new):
    """The SVG `text` with the id `new` for its piece `old`. None where another piece names the old one, as a clip does."""
    row = f' id="{old}"'
    if text.count(row) != 1 or re.search(rf'[("\']#{re.escape(old)}[)"\']', text):
        return None
    return text.replace(row, f' id="{new}"')


def free_id(old, taken):
    """An id like `old` that nothing has: the next number of its kind for a wall, ledge or floor (`wall-t3f9a` too), as compose takes no
    other name for these, else `old` with a number."""
    if m := re.match(r'(wall|ledge|floor)-', old):
        return f'{m[1]}-{max((int(n[1]) for i in taken if (n := re.match(rf"{m[1]}-(\d+)(?:\.\d+)*$", i))), default=0) + 1}'
    return next(x for n in itertools.count(2) if (x := f'{old}-{n}') not in taken)


def labels(a, c, b):
    """(the merged labels, [(what both sides did, id)]) of three lists of labels. Exit labels are each map's own: only c's count."""
    a, b = ({x['id']: x for x in some if x.get('type') != 'exit'} for some in (a, b))
    out, told, mine = [], [], {x['id']: x for x in c}
    for i, y in mine.items():
        x, z = a.get(i), b.get(i)
        if y == x and y.get('type') != 'exit':
            out += [z] if z else []
            continue
        out.append(y)
        if z not in (x, y):
            told.append(('both changed it' + (', gone in the original' if z is None else ''), i))
    told += [('both changed it, gone in the alternate', i) for i in b if i not in mine and i in a and a[i] != b[i]]
    return out + [z for i, z in b.items() if i not in mine and i not in a], told
