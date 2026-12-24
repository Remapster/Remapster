"""Floor no picture shows (SPEC 16): what the surveyor's cover leaves out, named also when it passes.

The cover asks how much of the floor somebody reaches lies open to the sky. Three kinds of floor escape it, and with
them two bridges on 2026-12-22 (240's upper river bridge, 173/2's rock bridge):
- floor nobody reaches is in no share at all, so a trim may cut it away unseen (240);
- floor no layer targets counts only against the 98% of all floor (173/2: 0.6%);
- floor cut away with nothing over it counts as visible: the test is that nothing lies above it, not that it is there.

Here floor is shown when a layer's top surface lies within extract.TOL of it. What no layer shows, or the trim marks
as not floor (`notfloor` ops, scenery boxes), is put together in patches, and those of MIN_U2 or more are named when they
are
- floor the bake reaches (before any mark), or
- a crossing nobody reaches: it lies over water or other floor, and meets solid ground at two ends or more.
Those the trim marks come last: it gives a reason for each. The other patches nobody reaches are a list of their own
(`unreached`), with place and size: most are roofs, hilltops and ledges, but a whole cave or terrace is one too, and
while they were only counted, 123's were missed (2026-12-23). It is a report. Nothing passes or fails by it.
"""
import numpy as np

MIN_U2 = 20.0       # map units²: smaller patches are not named
MOST = 10           # patches named; the rest is a count
SHORT = 40          # of those nobody reaches, how many more `text` gives by place and size alone
HEADROOM = 2.0      # yalm: what lies less than this under a floor is its own thickness or a step
CLIMB = 1.0         # yalm between neighbouring cells of one patch, as the bake's climb
END_GAP = 2.0       # yalm: contacts with the ground closer than this are one end of a crossing
END_WIDTH = 1.0     # yalm: a narrower contact is no end
BIG = 1e5           # a cell and a height in one sorted key (heights within +-10000)
TITLE = 'Floor no picture shows'


def shown(h, sp, tol):
    """Per span: whether the height raster `h` (512 map units wide, NaN where nothing is drawn) has a surface within
    `tol` yalm of it, in its own place or one cell beside it (the bake's cells reach a little past an edge)."""
    g = h.shape[0]
    k = g / 512
    out = np.zeros(len(sp['u']), bool)
    at = np.flatnonzero(~sp['water'])
    c, r = np.floor(sp['u'][at] * k).astype(int), np.floor(sp['v'][at] * k).astype(int)
    d = max(int(round(sp['cell_u2'] ** 0.5 * k)), 1)
    for dc, dr in ((0, 0), (d, 0), (-d, 0), (0, d), (0, -d)):
        got = np.abs(h[np.clip(r + dr, 0, g - 1), np.clip(c + dc, 0, g - 1)] - sp['h'][at]) <= tol
        out[at[got]] = True
        at, c, r = at[~got], c[~got], r[~got]
    return out


def _under(sp, at):
    """What lies HEADROOM or more under each span of `at`, the nearest: (0 nothing, 1 water, 2 other floor; its
    height), over all bakes: a room has the street's floor under it."""
    step = sp['cell_u2'] ** 0.5
    c, r = np.floor(sp['u'] / step).astype(np.int64), np.floor(sp['v'] / step).astype(np.int64)
    w = int(c.max() - c.min()) + 1
    cell = (r - r.min()) * w + c - c.min()
    here = np.zeros(int(cell.max()) + 1, bool)
    here[cell[at]] = True
    pool = np.flatnonzero(here[cell])
    key = cell[pool] * BIG + sp['h'][pool] + BIG / 2
    o = np.argsort(key)
    pool, key = pool[o], key[o]
    p = np.searchsorted(key, cell[at] * BIG + sp['h'][at] - HEADROOM + BIG / 2, 'right') - 1
    low = pool[np.maximum(p, 0)]
    some = (p >= 0) & (cell[low] == cell[at])
    return np.where(some, np.where(sp['water'][low], 1, 2), 0), np.where(some, sp['h'][low], np.nan)


def _links(sp, a, b):
    """Pairs (position in a, position in b) of spans of one bake in neighbouring cells at most CLIMB apart in height."""
    if not len(a) or not len(b):
        return np.empty(0, int), np.empty(0, int)
    i0, j0 = min(sp['i'][a].min(), sp['i'][b].min()), min(sp['j'][a].min(), sp['j'][b].min())
    w = int(max(sp['i'][a].max(), sp['i'][b].max()) - i0) + 3

    def keys(at):
        i, j = sp['i'][at].astype(np.int64) - i0 + 1, sp['j'][at].astype(np.int64) - j0 + 1
        return (j * w + i) * BIG + sp['h'][at] + BIG / 2
    ka, kb = keys(a), keys(b)
    o = np.argsort(kb)
    kb = kb[o]
    x, y = [], []
    for d in (1, -1, w, -w):
        q = ka + d * BIG
        p = np.searchsorted(kb, q - CLIMB)
        ok = (p < len(kb)) & (kb[np.minimum(p, len(kb) - 1)] <= q + CLIMB)
        x.append(np.flatnonzero(ok))
        y.append(o[p[ok]])
    return np.concatenate(x), np.concatenate(y)


def _patches(sp, at, kind):
    """The spans `at` in connected patches of one bake and one `kind` (per span of `at`): [index arrays]."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    out = []
    for src in np.unique(sp['source'][at]):
        for v in np.unique(kind):
            sel = at[(sp['source'][at] == src) & (kind == v)]
            if not len(sel):
                continue
            x, y = _links(sp, sel, sel)
            _, lab = connected_components(coo_matrix((np.ones(len(x), np.int8), (x, y)), shape=(len(sel),) * 2),
                                          directed=False)
            o = np.argsort(lab, kind='stable')
            out += np.split(sel[o], np.cumsum(np.bincount(lab))[:-1])
    return out


def _beside(sp, at, idx, pad):
    """Which spans of `at` lie in the box round the spans `idx`, `pad` wider."""
    u, v = sp['u'][idx], sp['v'][idx]
    return (sp['u'][at] >= u.min() - pad) & (sp['u'][at] <= u.max() + pad) & \
        (sp['v'][at] >= v.min() - pad) & (sp['v'][at] <= v.max() + pad)


def _ends(sp, idx, ground, yalm):
    """At how many places a patch meets solid ground: the cells of `ground` (spans with nothing under them) beside it,
    in groups END_GAP apart, each at least END_WIDTH long."""
    from scipy import ndimage
    step = sp['cell_u2'] ** 0.5
    b = ground[(sp['source'][ground] == sp['source'][idx[0]]) & _beside(sp, ground, idx, 2 * step)]
    _, y = _links(sp, idx, b)
    if not len(y):
        return 0
    b = b[np.unique(y)]
    pad = int(np.ceil(END_GAP * yalm / step / 2)) + 1
    i, j = sp['i'][b] - sp['i'][b].min() + pad, sp['j'][b] - sp['j'][b].min() + pad
    img = np.zeros((int(j.max()) + pad + 1, int(i.max()) + pad + 1), bool)
    img[j, i] = True
    lab, n = ndimage.label(ndimage.binary_dilation(img, np.ones((2 * pad - 1,) * 2)), np.ones((3, 3)))
    size = np.bincount(lab[j, i], minlength=n + 1)
    return int((size * step >= END_WIDTH * yalm).sum())


def patches(sp, seen, yalm, h_all=None, tol=0.0):
    """(the patches to name, largest first, those the trim marks after the others; the others nobody reaches, largest
    first). `seen`: which spans a layer shows; `yalm`: map units a yalm; `h_all`: the heights of the scene untrimmed,
    `tol` yalm exact. A patch: px, box_px, area_u2, h, reached, marked (as not floor, by the trim), undrawn (nothing is
    drawn there, trimmed or not: no trim can show it), roofed (untrimmed, something is drawn HEADROOM or more over most
    of it: a cave, a room, or a hill under trees), under ('water', 'other floor' or 'nothing', the most of it) and
    under_h."""
    a = sp['cell_u2']
    off = sp['notfloor'] | sp['vehicle']
    inside = (sp['u'] >= 0) & (sp['u'] < 512) & (sp['v'] >= 0) & (sp['v'] < 512)
    dry = np.flatnonzero(~sp['water'] & inside)
    out = dry[(~seen | off)[dry]]
    if not len(out):
        return [], []
    went = sp['reached'] | sp.get('was_reached', False)
    kind, low = _under(sp, out)
    under, under_h = np.zeros(len(sp['u']), np.int8), np.full(len(sp['u']), np.nan)
    under[out], under_h[out] = kind, low
    found = [(p, True) for p in _patches(sp, out[went[out]], off[out[went[out]]].astype(int))]
    no = out[~went[out]]
    found += [(p, False) for p in _patches(sp, no, under[no] + 3 * off[no])]
    found = [(p, r) for p, r in found if len(p) * a >= MIN_U2]
    # solid ground is looked for beside the few patches only: all floor with nothing under it, shown or not
    over = [p for p, r in found if not r and under[p[0]]]
    ground = np.empty(0, int)
    if over:
        step, near = a ** 0.5, np.zeros(len(sp['u']), bool)
        for p in over:
            near[dry] |= _beside(sp, dry, p, 2 * step)
        ground = np.flatnonzero(near)
        ground = ground[_under(sp, ground)[0] == 0]
    named, others = [], []
    for p, r in found:
        crosses = not r and under[p[0]] and _ends(sp, p, ground, yalm) >= 2
        u, v, h = sp['u'][p], sp['v'][p], sp['h'][p]
        mid = p[np.argmin((u - u.mean()) ** 2 + (v - v.mean()) ** 2)]       # on the patch, also when it is bent
        most = int(np.bincount(under[p], minlength=3).argmax())
        lows = under_h[p][under[p] == most]
        blank = roofed = False
        if h_all is not None:
            k = h_all.shape[0] / 512
            top = h_all[np.floor(v * k).astype(int), np.floor(u * k).astype(int)]
            blank = bool((~(top >= h - tol)).mean() > 0.5)
            roofed = bool((top >= h + HEADROOM).mean() > 0.5)
        rows = named if r or crosses else others
        rows.append({'px': [round(float(sp['u'][mid]) * 4), round(float(sp['v'][mid]) * 4)],
                     'box_px': [round(float(x) * 4) for x in (u.min(), v.min(), u.max(), v.max())],
                     'area_u2': round(len(p) * a, 1), 'h': [round(float(h.min()), 1), round(float(h.max()), 1)],
                     'reached': r, 'marked': bool(off[p[0]]),
                     'undrawn': blank, 'roofed': roofed, 'under': ('nothing', 'water', 'other floor')[most],
                     'under_h': round(float(np.median(lows)), 1) if most else None})
    for rows in (named, others):
        rows.sort(key=lambda x: (x['marked'], -x['area_u2'], x['px']))
    return named, others


def report(sp, seen, yalm, h_all=None, tol=0.0):
    """The cover report's `left_out`: {patches: [the first MOST], more, more_u2; other, other_u2: count and area of the
    others nobody reaches, unreached: [those of them a trim can show and does not mark]}."""
    named, others = patches(sp, seen, yalm, h_all, tol)
    return {'patches': named[:MOST], 'more': len(named) - len(named[:MOST]), 'more_u2': _area(named[MOST:]),
            'other': len(others), 'other_u2': _area(others),
            'unreached': [x for x in others if not x['marked'] and not x['undrawn']]}


def _area(rows):
    return round(sum(x['area_u2'] for x in rows), 1)


def _line(x, area, why):
    """One patch as a line; `why` it is listed."""
    under = x['under'] + (f' at {x["under_h"]:g}' if x['under_h'] is not None else '')
    lo, hi = x['h']
    return (f'at {x["px"][0]},{x["px"][1]} px (box {x["box_px"]}): {area(x["area_u2"])}, height '
            f'{f"{lo:g}" if lo == hi else f"{lo:g} to {hi:g}"}, under it {under}; {why}'
            + ('; marked as not floor' if x['marked'] else '')
            + ('; nothing is drawn there even untrimmed, so no trim can show it' if x['undrawn'] else ''))


def _unit(per_yalm):
    return lambda a: f'{a / per_yalm ** 2:.1f} yalm²' if per_yalm else f'{a:g} m.u.²'


def lines(rep, per_yalm=None):
    """The patches as lines, without a title; [] when there are none. Areas in map units², or with `per_yalm` (map units
    a yalm) in yalm². For the brief too, so without `unreached`: its warnings have the floor no path reaches."""
    area = _unit(per_yalm)
    out = [_line(x, area, 'the data says players reach it' if x['reached'] else
                 'nobody reaches it, but it crosses from ground to ground') for x in rep.get('patches', [])]
    if rep.get('more'):
        out.append(f'and {rep["more"]} smaller, {area(rep["more_u2"])} in all')
    return out


def text(rep):
    """For `extract cover`, which begins with it: the share below counts none of the floor nobody reaches."""
    area, named, un = _unit(None), rep['patches'], rep.get('unreached', [])
    first, small = un[:MOST], un[MOST:MOST + SHORT]
    n = len(named) + rep['more']
    if not n and not rep['other']:
        return f'{TITLE}: none of {MIN_U2:g} m.u.² or more'
    out = [f'{TITLE}: {n + rep["other"]} places of {MIN_U2:g} m.u.² or more, '
           f'{area(round(_area(named) + rep["more_u2"] + rep["other_u2"], 1))} in all. The cover may pass all the same: '
           'this is a report, it fails nothing']
    if n:
        out += [f'{n} that people walk on or that cross like a bridge (what the trim marks as not floor comes last). Is '
                'one a bridge, a way or a deck the game map draws? Keep it in a trim, or say in handoff.json why not:']
        out += [f'  {x}' for x in lines(rep)]
    if rep['other']:
        out.append(f'{rep["other"]} that nobody reaches, {area(rep["other_u2"])}, which no share counts. Most are roofs, '
                   'hilltops and ledges, but a cave, a terrace or a room is still part of the map. Look at each beside the '
                   'game map; what it draws needs a trim that shows it:' if un else
                   f'{rep["other"]} that nobody reaches, {area(rep["other_u2"])}: the trim marks them as not floor, or '
                   'nothing is drawn there')
        out += ['  ' + _line(x, area, 'something is drawn over it (a cave, a room, or trees)' if x['roofed'] else
                             'open to the sky untrimmed') for x in first]
        if small:
            out.append('  smaller, place in px and m.u.²: ' + '; '.join(
                f'{x["px"][0]},{x["px"][1]} {x["area_u2"]:g}' for x in small))
        if un and rep['other'] > len(first) + len(small):
            out.append(f'  and {rep["other"] - len(first) - len(small)} more, which are smaller still, marked as not '
                       'floor or not drawn at all')
    return '\n'.join(out)
