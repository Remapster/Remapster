"""Changes of an original that its alternates do not have yet (SPEC 46). Our own code.

    mapgen alternates [--late] [--json]     every alternate on origin/master; --late: those whose original has changed since
    mapgen patch <map> --update             brings the changes of the original into the alternate

`plan` holds three versions against each other: the original as the alternate's patch knows it, the original on origin/master, and
the alternate. merge.py makes them into one. What the original changed is one of three things for the alternate:
- in:    it goes in, and nobody has to look at it;
- look:  it goes in too, but lies within NEAR px of a change of the alternate, so somebody has to see it, as with a change that has
         no place;
- both:  the alternate changed the same piece. Its own stays, and somebody decides;
- held:  a new piece where the alternate took something out, or at an exit it does not have (`_held`): the Crag drawn anew that the
         alternate has not, the red arrow at a way out that is shut there. It stays out, and somebody decides. No run waits for that.
A piece that both drew new under one id, in two places, is no such case: the original's goes in under a free id (`_ids_apart`).
What of the original's change is not in the merged files afterwards is listed as `dropped`, each with its place and why, also in the
brief of the next run (Akaden, 2026-12-29: "We should warn for all drops so the agent can verify"). Nothing is refused for it.
All of it needs only git, no data of the game and no network.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time

import shapely
import shapely.affinity

from . import alternate as AL
from . import byhand
from . import differs as D
from . import glow as G
from . import merge
from . import notes as N
from . import rendered as RD
from . import svgpatch as P
from .agent import svgq
from .agent import ximap as X
from .bundle import Bundle, work_root
from .imgio import atomic_write, json_text
from .layout import PX

NEAR = 16                    # px between a change of the original and one of the alternate
AT_EXIT = 48                 # px round an exit where a mark belongs to it
TAKEN, EXIT_GONE = 'the alternate took out what was here', 'the alternate does not have the exit here'
COLOURS = {'in': '#1c7c3c', 'look': '#d96c00', 'both': '#c01030', 'held': '#7030a0'}
SAID = {'in': 'goes in', 'look': 'goes in, look at it', 'both': 'both changed it', 'held': 'stays out until somebody decides'}
DROPPED = '  Not carried over from the original'
SIDE = {'new': 'New in the original', 'gone': 'Gone in the original', 'changed': 'Changed in the original', 'moved': 'Moved in the original\'s order'}
TOKENS = re.compile(r'<style id="rm-tokens">.*?</style>', re.S)      # compose's colours, in every file: no change of the map


def _show(bundle, ref, name):
    """The bytes of a file of the map's folder at `ref`."""
    rel = os.path.relpath(os.path.join(bundle.zone, name), bundle.repo).replace(os.sep, '/')
    return subprocess.run(['git', '-C', bundle.repo, 'show', f'{ref}:{rel}'], capture_output=True, stdin=subprocess.DEVNULL, check=True).stdout


# ---- what one version has otherwise than another ---------------------------------------------------------------------------

def _drawn(name, text):
    """(the root's line and the groups', {piece: (its text and group, its layer, where it is drawn, its look)}) of an SVG, bottom to top."""
    root, groups = merge.pieces(text)
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, name)
        atomic_write(path, text)
        doc = svgq.Doc(path)
    ink = {}
    for x in doc.items:
        el = x.el
        while el.getparent() is not doc.root and el.getparent().getparent() is not doc.root:
            el = el.getparent()
        layer, where, look = ink.setdefault(el.get('id'), (x.layer, [], []))
        where.extend([*(g.buffer(1) for g in x.lines), x.area])
        look.append(D._look(x))
    heads = {'svg': root, **{g[0]: g[1] for g in groups if g[1]}}
    texts = ((i, TOKENS.sub('', t), g[0]) for g in groups for i, t in g[2].items())
    return heads, {i: ((t, k), *(ink.get(i) or ('', [], []))) for i, t, k in texts if not re.fullmatch(r'<defs>\s*</defs>', t)}


def _named(labels):
    """The same of a list of labels; the exits' are each map's own."""
    at = lambda x: [shapely.Point(p).buffer(1) for p in [(x.get('anchor') or {}).get('map')] if p]
    return {}, {x['id']: (x, x.get('type', ''), at(x), []) for x in labels if x.get('type') != 'exit'}


def _changes(was, now):
    """{id: (new, gone, changed or moved, its layer, where it is another one)} of two versions by `_drawn` or `_named`."""
    (heads, a), (new_heads, b) = was, now
    raised = set(merge._moved(list(a), list(b)))
    out = {i: ('changed', 'group', shapely.Point()) for i in {**heads, **new_heads} if i in heads and i in new_heads and heads[i] != new_heads[i]}
    for i in {**a, **b}:
        x, y = a.get(i), b.get(i)
        if x and y and x[0] == y[0] and i not in raised:
            continue
        p, q = (shapely.union_all(v[2]) if v else shapely.Point() for v in (x, y))
        only = p.symmetric_difference(q)
        what = 'new' if not x else 'gone' if not y else 'moved' if x[0] == y[0] else 'changed'
        shape = not (x and y) or x[3] == y[3] and only.area > .5
        out[i] = (what, (y or x)[1], only if shape else p.union(q))      # another look, or place in the order: all of it
    return out


def _ids_apart(n, b, was, mine, now):
    """(the original's version `b` with a free id for each new piece that the alternate has another new one by, {the new id: the old}).
    Only where the two lie apart: near each other they are likely one wall, drawn twice, and somebody has to decide. Where the
    alternate has the piece already, from an update that was stopped, it is that one."""
    out, taken = {}, {*was[1], *mine[1], *now[1], *was[0], *mine[0], *now[0]}
    drawn = isinstance(b, str)
    if drawn:
        taken |= {i for x in (was, mine, now) for t in x[1].values() for i in re.findall(r' id="([^"]*)"', t[0][0])}
    else:
        b = [dict(x) for x in b]
    for i, y in now[1].items():
        x = mine[1].get(i)
        if i in was[1] or not x or x[0] == y[0]:
            continue
        p, q = (shapely.union_all(v[2]) if v[2] else shapely.Point() for v in (x, y))
        words = lambda v: (v[0].get('label') or {}).get('text')
        if p.is_empty or q.is_empty or p.distance(q) <= NEAR or not drawn and words(x) == words(y):       # one name at two places
            continue
        new = next((j for j in mine[1] if j not in was[1] and _as(y, i, j) == mine[1][j][0]), None) or merge.free_id(i, taken)
        if drawn:
            if not (got := merge.renamed(b, i, new)):
                continue
            b = got
        else:
            next(z for z in b if z['id'] == i)['id'] = new
        taken.add(new)
        out[new] = i
    return b, out


def _as(piece, i, j):
    """What `piece` (of `_drawn` or `_named`) with the id i is under the id j."""
    if isinstance(piece[0], dict):
        return {**piece[0], 'id': j}
    (text, group), *_ = piece
    return text.replace(f' id="{i}"', f' id="{j}"', 1), group


def _taken(versions):
    """Where the alternate took something out, of [(was, mine)] by `_drawn`: not where it drew another piece of the layer instead."""
    out = []
    for was, mine in versions:
        ink = lambda x, but: {k: shapely.union_all([g for i, v in x[1].items() if v[1] == k and i not in but[1] for g in v[2]])
                              for k in {v[1] for v in x[1].values()}}
        own = ink(mine, was)
        out += [g.difference(own[k].buffer(NEAR)) if k in own else g for k, g in ink(was, mine).items()]
    return shapely.union_all(out)


def _gone_exits(bundle, of):
    """Round each exit to another zone that the original has and the alternate has not, by their features.geojson on origin/master;
    nothing when one of them has none."""
    try:
        docs = [json.loads(_show(b, N.MAIN, 'features.geojson'))['features'] for b in (bundle, of)]
    except subprocess.CalledProcessError:
        return shapely.Point()
    mine, theirs = ([shapely.affinity.scale(shapely.geometry.shape(f['geometry']).centroid, PX, PX, origin=(0, 0)) for f in some
                     if f['properties']['kind'] == 'zone_line' and f['properties'].get('dest_zone')] for some in docs)
    return shapely.union_all([p.buffer(AT_EXIT) for p in theirs if all(p.distance(q) > D.EXIT for q in mine)])


def _held(was, mine, now, taken, exits):
    """{id: why} of the original's new pieces that do not go in: at least half of one lies where the alternate took something out
    (`taken`), or it is a mark at one of the `exits` that only the original has."""
    out, near = {}, taken.buffer(NEAR)
    for i, (_, layer, where, _) in now[1].items():
        if i in was[1] or i in mine[1] or not where or (g := shapely.union_all(where)).is_empty:
            continue
        if near.intersection(g).area >= g.area / 2:
            out[i] = TAKEN
        elif not layer.startswith('floor') and layer != 'walls' and exits.intersects(g):
            out[i] = EXIT_GONE
    return out


def _without(b, held):
    """(the original's version `b` without the pieces `held`, those it is without). One that another piece names, as a clip does, stays."""
    if not isinstance(b, str):
        return [x for x in b if x['id'] not in held], held
    texts = {i: t for g in merge.pieces(b)[1] for i, t in g[2].items()}
    out = {i: why for i, why in held.items() if not re.search(rf'[("\']#{re.escape(i)}[)"\']', b)}
    for i in out:
        b = b.replace(f'\n{texts[i]}\n', '\n', 1)
    return b, out


def _exits(old, labels, new):
    """What the original changed in its exits' names, as `dropped` lists it: each map has its own, so none of it goes in."""
    was, mine, now = ({x['id']: x for x in some if x.get('type') == 'exit'} for some in (old, labels, new))
    out = []
    for i in dict.fromkeys([*now, *was]):
        x, y = was.get(i), now.get(i)
        if x != y and mine.get(i) != y:
            at = ((y or x).get('anchor') or {}).get('map')
            out.append(_dropped('labels.json', i, 'new' if not x else 'gone' if not y else 'changed', shapely.Point(at) if at else shapely.Point(),
                                'the names of the exits are each map\'s own'))
    return out


def _only_exits(bundle, patch, labels):
    """`_exits` of an original that changed nothing else, so that there is no plan."""
    now = N.on_main(Bundle(patch[0], bundle.repo)).get('labels.json')
    old = patch[1].get('labels.json', [now])[0]
    return [] if now == old else _exits(*(json.loads(AL.blob(bundle, sha, 'labels.json', patch[0]))['labels'] if sha else labels for sha in (old, None, now)))


def _dropped(n, i, what, where, why):
    from .criteria import grid_ref
    at = None if where.is_empty else where.representative_point()
    return {'file': n, 'id': i, 'what': what, 'cell': at and grid_ref(at.x / PX, at.y / PX), 'at': at and [round(at.x), round(at.y)], 'why': why}


def _kinds(old, new, mine):
    """The glow of all of a kind (glow.py) in the alternate, with what the original changed of it: ({kind: glow}, {kind: (what, whether it
    went in)}). The alternate's own stays where both changed one."""
    out, changes = dict(mine), {}
    for k in dict.fromkeys([*new, *old]):
        x, y = old.get(k), new.get(k)
        if x == y or mine.get(k) == y:
            continue
        went = mine.get(k) == x
        changes[k] = 'new' if x is None else 'gone' if y is None else 'changed', went
        if went:
            out.pop(k, None)
            out.update({k: y} if y is not None else {})
    return out, changes


# ---- the three versions ----------------------------------------------------------------------------------------------------

def plan(bundle, patch, files, names):
    """What the original changed since the alternate's `patch` (alternate.parse), whose built files' texts are `files` and whose
    labels.json is `names`: None when nothing, else (what --json prints, {file: the merged text}, the merged labels, the merged glow of
    the kinds). merge.Unclear when a version cannot be taken apart, SystemExit when git lacks one."""
    from .criteria import grid_ref
    labels, kinds = names['labels'], names.get(G.KEY) or {}
    key, head, _, _ = patch
    of = Bundle(key, bundle.repo)
    if not os.path.isdir(of.zone):
        raise SystemExit(f'{bundle.map}: this checkout has no folder of its original {key}: bring it up to {N.MAIN}')
    have = N.on_main(of)
    if lacks := [n for n in head if n not in have]:
        raise SystemExit(f'{bundle.map}: its original {key} has no {" and no ".join(lacks)} of its own on {N.MAIN} any more')
    if all(have[n] == head[n][0] for n in head):
        return None
    merged, decide, theirs, own, same, ids, dropped, held = {}, [], {}, {}, set(), {}, [], {}
    blobs = {n: [AL.blob(bundle, sha, n, key) for sha in (head[n][0], have[n])] for n in head}
    taken = _taken([[_drawn(n, P.layout(x)) for x in (blobs[n][0], files[n])] for n in head if n in AL.FILES])
    exits = _gone_exits(bundle, of)
    for n in head:
        old, new = blobs[n]
        if n in AL.FILES:
            a, c, b = P.layout(old), P.layout(files[n]), P.layout(new)
            was, mine, now = ((TOKENS.findall(x) or [''])[0] for x in (a, c, b))
            colours = now if mine in (was, '') else mine             # one for all three, so that they are nothing to decide
            a, c, b = (P.layout(TOKENS.sub(lambda _: colours, x)) for x in (a, c, b))
            drawn = [_drawn(n, x) for x in (a, c, b)]
            b, new_ids = _ids_apart(n, b, *drawn)
            whole = _drawn(n, b) if new_ids else drawn[2]
            b, out = _without(b, _held(*drawn[:2], whole, taken, exits))
            merged[n], told = merge.svg(a, c, b)
            a, c, b = *drawn[:2], _drawn(n, b) if out else whole
            heads, got = merge.pieces(merged[n])
            has = {**{i: x for g in got for i, x in g[2].items()}, **{g[0]: g[1] for g in got if g[1]}, 'svg': heads}
            wanted = {**{i: x[0][0] for i, x in b[1].items()}, **b[0]}
        else:
            docs = [json.loads(x) for x in (old, new)]
            kinds, changes = _kinds(*(x.get(G.KEY) or {} for x in docs), kinds)
            theirs.update({(n, f'{G.KEY}.{k}'): (what, 'glow', shapely.Point()) for k, (what, _) in changes.items()})
            other = 'the alternate has another one'
            dropped += [_dropped(n, f'{G.KEY}.{k}', what, shapely.Point(), other) for k, (what, went) in changes.items() if not went]
            decide += [{'file': n, 'id': f'{G.KEY}.{k}', 'why': other} for k, (_, went) in changes.items() if not went]
            a, b = (byhand.unmarked(x['labels']) for x in docs)       # the alternate has them without
            dropped += _exits(a, labels, b)
            b, new_ids = _ids_apart(n, b, _named(a), _named(labels), _named(b))
            whole, names_taken = _named(b), _taken([(_named(a), _named(labels))])
            b, out = _without(b, _held(_named(a), _named(labels), whole, names_taken, shapely.Point()))
            merged[n], told = merge.labels(a, labels, b)
            a, c, b = _named(a), _named(labels), _named(b)
            has, wanted = {x['id']: x for x in merged[n]}, {i: x[0] for i, x in b[1].items()}
        decide += [{'file': n, 'id': i, 'why': why} for why, i in [*told, *((why, i) for i, why in out.items())]]
        ids.update({(n, i): x for i, x in new_ids.items()})
        for i, why in out.items():
            _, layer, where, _ = whole[1][i]
            held[n, i] = 'new', layer, shapely.union_all(where)
            dropped.append(_dropped(n, i, 'new', held[n, i][2], why))
        change, why = _changes(a, b), {}
        for w, i in told:
            why.setdefault(i, w)
        for i, (what, _, where) in change.items():
            if i in why or what != 'moved' and (TOKENS.sub('', x) if isinstance(x := has.get(i), str) else x) != wanted.get(i):
                copy = i in a[1] and next((j for j in c[1] if j not in a[1] and _as(a[1][i], i, j) == c[1][j][0]), None)
                dropped.append(_dropped(n, i, what, where, why.get(i, 'the alternate has another one') + (f' (the original\'s old one is `{copy}` here)' if copy else '')))
        for i in why:                             # by its group, or its place in the order
            if i not in change:
                some = [v for x in (b, c) for j, v in x[1].items() if i in (j, v[0][1] if n in AL.FILES else None)]
                dropped.append(_dropped(n, i, 'changed', shapely.union_all([g for v in some for g in v[2]]) if some else shapely.Point(), why[i]))
        theirs.update({(n, i): x for i, x in change.items()})
        own.update({(n, i): x for i, x in _changes(a, c).items()})
        theirs.update({k: x for k, x in held.items() if k[0] == n})
        same |= {(n, i) for i in {**a[1], **b[1]} if b[1].get(i, [None])[0] == c[1].get(i, [None])[0]}
    if not theirs:
        return None
    both, pieces = {(d['file'], d['id']) for d in decide}, []
    for (n, i), (what, kind, where) in theirs.items():
        beside = i if (n, i) in own and (n, i) not in same else next(
            (j for (m, j), x in own.items() if (m, j) != (n, i) and x[2].distance(where) <= NEAR), None)      # to an empty one: nan
        at = None if where.is_empty else where.representative_point()
        pieces.append({'file': n, 'id': i, 'what': what, 'kind': kind, 'cell': at and grid_ref(at.x / PX, at.y / PX),
                       'box': None if where.is_empty else [round(v) for v in where.bounds],
                       'goes': 'held' if (n, i) in held else 'both' if (n, i) in both else 'look' if beside or where.is_empty else 'in', **({'beside': beside} if beside else {}),
                       **({'was': ids[n, i]} if (n, i) in ids else {})})
    return ({'map': bundle.map, 'original': key, 'from': {n: head[n][0] for n in head}, 'to': {n: have[n] for n in head},
             'changed_by': _changed_by(of, head), 'pieces': pieces, 'decide': decide, 'dropped': dropped}, merged, merged.pop('labels.json', labels), kinds)


def _changed_by(of, head):
    """[{commit, pr, title}] of what brought the changes to origin/master, the newest first. `pr`: None without one in this repository."""
    names = [os.path.relpath(os.path.join(of.zone, n), of.repo).replace(os.sep, '/') for n in head]
    p = subprocess.run(['git', '-C', of.repo, 'log', '--first-parent', '--format=%H%x1f%s%x1f%b%x1e', N.MAIN, '--', *names],
                       capture_output=True, stdin=subprocess.DEVNULL, check=True)
    out = []
    for row in p.stdout.decode('utf-8').split('\x1e')[:-1]:
        commit, title, body = row.strip('\n').split('\x1f')
        then = N.on_main(of, commit)
        if all(then.get(n) == head[n][0] for n in head):
            return out
        pr = re.match(r'Merge pull request (\S*)#(\d+)|.*\(#(\d+)\)$', title)      # [1]: of another repository, `AkadenTK/Remapster#7`
        out.append({'commit': commit, 'pr': int(pr[2] or pr[3]) if pr and not pr[1] else None,
                    'title': (body.strip().split('\n')[0] or title) if pr and pr[2] else title})
    return out


# ---- for people --------------------------------------------------------------------------------------------------------------

def text(doc):
    """The plan as lines."""
    n = lambda goes: sum(p['goes'] == goes for p in doc['pieces'])
    by = ', '.join(f'#{x["pr"]}' if x['pr'] else x['commit'][:9] for x in doc['changed_by']) or 'an unknown commit'
    out = [f'{doc["map"]}: its original {doc["original"]} changed ({by}). Pieces that go in: {n("in") + n("look")}, of them to look at: '
           f'{n("look")}. To decide: {len(doc["decide"])}' + (f', of them {n("held")} new ones that stay out' if n('held') else '')]
    for k, p in enumerate(doc['pieces'], 1):
        out.append(f'  {k}. {p["what"]} `{p["id"]}` ({p["kind"] or p["file"]}){", " + p["cell"] if p["cell"] else ""}: {SAID[p["goes"]]}'
                   + (f' under this new id, since the alternate has another `{p["was"]}`' if p.get('was') else '')
                   + (f', beside `{p["beside"]}`' if p['goes'] == 'look' and p.get('beside') not in (None, p['id']) else ''))
    return out + dropped_lines(doc['dropped'])


def dropped_lines(dropped):
    """What the original changed and the alternate did not get, a line each."""
    return [f'{DROPPED} ({len(dropped)}). The alternate\'s own stays, until you change it:'] * bool(dropped) + [
        f'  - `{d["id"]}` ({d["file"]}): {d["why"]}. {SIDE[d["what"]]}' + (f', {d["cell"]}, px {d["at"][0]},{d["at"][1]}' if d['at'] else '')
        for d in dropped]


def _by_hand(doc, merged, put):
    """The labels of the original's change that byhand.keep took out of the `merged` ones, as `dropped` lists them."""
    stands, said = {x['id']: byhand.unmarked([x])[0] for x in put}, {(d['file'], d['id']) for d in doc['dropped']}
    what = {p['id']: p['what'] for p in doc['pieces'] if p['file'] == 'labels.json'}
    out = []
    for x in merged:
        i, at = x['id'], (x.get('anchor') or {}).get('map')
        if i in what and ('labels.json', i) not in said and stands.get(i) != byhand.unmarked([x])[0]:
            out.append(_dropped('labels.json', i, what[i], shapely.Point(at) if at else shapely.Point(),
                                'an editor placed this label here' if i in stands else 'an editor removed this label here'))
    return out


def _keep(bundle, said):
    """The list of an update as a file of the run folder; its path. What the update before it left out stands in it too when no brief
    was made since, as no role has read that."""
    old, brief = last_dropped(bundle), bundle.path('brief.md')
    path = os.path.join(bundle.root, f'update-{time.strftime("%Y%m%d-%H%M%S")}.md')
    if old and (not os.path.exists(brief) or os.path.getmtime(old[2]) > os.path.getmtime(brief)):
        ids = {x.strip().split(': ')[0] for x in said}
        rows = ['  ' + x for x in old[1] if x.split(': ')[0] not in ids]
        first = next((k for k, x in enumerate(said) if x.startswith(DROPPED)), None)
        said = said + [f'{DROPPED}, by the update before:'] * (first is None and bool(rows)) + rows if first is None else said[:first + 1] + rows + said[first + 1:]
    atomic_write(path, '\n'.join(said) + '\n')
    return path


def last_dropped(bundle):
    """(when the last update was, its lines of what was not carried over, its file), for the brief; None when it dropped nothing."""
    kept = sorted(f for f in os.listdir(bundle.root) if re.match(r'update-.*\.md$', f)) if os.path.isdir(bundle.root) else []
    if not kept:
        return None
    with open(os.path.join(bundle.root, kept[-1]), encoding='utf-8') as fh:
        rows = fh.read().split('\n')
    first = next((k for k, x in enumerate(rows) if x.startswith(DROPPED)), None)
    if first is None:
        return None
    last = next((k for k in range(first + 1, len(rows)) if not rows[k].startswith('  - `')), len(rows))
    return re.sub(r'update-(\d{4})(\d\d)(\d\d).*', r'\1-\2-\3', kept[-1]), [x.strip() for x in rows[first + 1:last]], os.path.join(bundle.root, kept[-1])


def pictures(bundle, doc, files, merged):
    """{original, alternate}: the paths of two pictures, each before and after, drawing and decor without names. The marks carry the
    pieces' numbers in `doc`."""
    from PIL import Image, ImageChops, ImageDraw
    size = (X.SIZE, X.SIZE)

    def paint(some):
        out = Image.new('RGBA', size, 'white')
        for n in AL.FILES:
            out.alpha_composite(X.rsvg(X.viewport(some[n], (0, 0, *size), size), size))
        return out.convert('RGB')

    def marked(img):
        d = ImageDraw.Draw(img)
        for n, p in enumerate(doc['pieces'], 1):
            if p['box']:
                x0, y0, x1, y1 = p['box']
                d.rectangle((x0 - 8, y0 - 8, x1 + 8, y1 + 8), outline=COLOURS[p['goes']], width=3)
                d.text((x0 - 8, y0 - 34), str(n), fill=COLOURS[p['goes']], font=X.font(24))
        return img
    folder, out = os.path.join(work_root(bundle.repo), 'late'), {}
    os.makedirs(folder, exist_ok=True)
    git = lambda shas: {n: AL.blob(bundle, shas[n], n, doc['original']).decode('utf-8') for n in AL.FILES}
    painted = [paint(x) for x in (git(doc['from']), git(doc['to']), files, merged)]
    drawn = [b for b in (ImageChops.invert(x).getbbox() for x in painted) if b] + [p['box'] for p in doc['pieces'] if p['box']]
    x0, y0, x1, y1 = (int(f(c)) for f, c in zip((min, min, max, max), zip(*drawn or [(0, 0, *size)])))
    crop = (max(x0 - 48, 0), max(y0 - 48, 0), min(x1 + 48, X.SIZE), min(y1 + 48, X.SIZE))
    for i, what in enumerate(('original', 'alternate')):
        two = [marked(x).crop(crop) for x in painted[2 * i:2 * i + 2]]
        sheet = Image.new('RGB', (2 * two[0].width + 12, two[0].height), 'black')
        for k, x in enumerate(two):
            sheet.paste(x, (k * (x.width + 12), 0))
        out[what] = os.path.join(folder, f'{bundle.map.replace("/", "-")}-{what}.png')
        sheet.save(out[what])
    return out


# ---- the commands ------------------------------------------------------------------------------------------------------------

def update(bundle):
    """`mapgen patch <map> --update`. The list of what happened is also kept in the run folder, since nothing gives it a second time.
    Returns [lines]; SystemExit, with nothing changed, when the versions cannot be merged."""
    path = lambda n: os.path.join(bundle.zone, n)
    with AL._lock(bundle):
        out = AL._ready(bundle, False, False)          # an edit goes in, unless a pull changed the patch too: then it stops
        was, names = (AL._read(path(n)) for n in (AL.PATCH, 'labels.json'))
        patch, labels = AL.parse(was, path(AL.PATCH)), json.loads(names)
        files = {n: AL._read(path(n)) for n in AL.FILES}
        kept = sorted(f for f in os.listdir(bundle.root) if re.match(r'update-.*\.md$', f)) if os.path.isdir(bundle.root) else []
        try:
            got = plan(bundle, patch, {n: x.decode('utf-8') for n, x in files.items()}, labels)
        except merge.Unclear as e:
            raise SystemExit(f'{bundle.map}: the change of {patch[0]} cannot be merged: {e}. Nothing was changed') from None
        if not got:
            names = _only_exits(bundle, patch, labels['labels'])
            if (rows := dropped_lines(names)) and [x.strip() for x in rows[1:]] != (last_dropped(bundle) or (0, 0))[1]:
                _keep(bundle, rows)
            return out + rows + [f'{bundle.map}: nothing {"else " if names else ""}in {patch[0]} has changed since'
                          + (f'. The list of the last update is in {os.path.join(bundle.root, kept[-1])}' if kept else '')]
        doc, merged, new, kinds = got
        with_kinds = {**{k: v for k, v in labels.items() if k != G.KEY}, **({G.KEY: kinds} if kinds else {})}
        put, back = byhand.keep(with_kinds, {**with_kinds, 'labels': new})
        doc['dropped'] += (gone := _by_hand(doc, new, put['labels']))
        back = [x for x in back if x.split('`')[1] not in {d['id'] for d in gone}]
        new = put['labels']
        now = AL._text(bundle, patch[0], doc['to'], merged)
        for n in AL.FILES:
            AL._build(bundle, AL.parse(now.encode('utf-8')), n)         # it gives the files, or nothing is written
        said = text(doc) + [f'  - {x}' for x in back]
        kept = _keep(bundle, said)
        if {**with_kinds, 'labels': new} != labels:                      # first: stopped after it, the same command goes on
            AL._put(path('labels.json'), json_text({**with_kinds, 'labels': new}), names)
        for n in AL.FILES:
            if AL._read(path(n)) != files[n]:
                raise SystemExit(f'{path(n)} was saved while mapgen read it: run the command again')
        AL._put(path(AL.PATCH), now, was)
        return out + said + AL._ready(bundle, False, False) + [
            f'{bundle.map}: this list is in {kept}. If a file of this map is open in Inkscape, load it again: saving the old one takes '
            f'the changes of {patch[0]} out']


def is_late(bundle):
    """Whether the files here, unlike `late`, lack a change of the original that is on origin/master; so too when nobody can tell."""
    path = lambda n: os.path.join(bundle.zone, n)
    try:
        patch = AL.parse(AL._read(path(AL.PATCH)), path(AL.PATCH))
        return plan(bundle, patch, {n: AL._build(bundle, patch, n) for n in AL.FILES}, json.loads(AL._read(path('labels.json')))) is not None
    except (merge.Unclear, SystemExit, TypeError, subprocess.CalledProcessError):
        return True


def late(bundle, draw):
    """What `--json` prints of one alternate as origin/master has it; None when it has all of its original."""
    patch = None
    try:
        patch = AL.parse(_show(bundle, N.MAIN, AL.PATCH), f'{bundle.map}/{AL.PATCH}')
        files = {n: AL._build(bundle, patch, n) for n in AL.FILES}
        got = plan(bundle, patch, files, json.loads(_show(bundle, N.MAIN, 'labels.json')))
    except (merge.Unclear, SystemExit) as e:
        return {'map': bundle.map, 'original': patch and patch[0], 'cannot': str(e)}
    except subprocess.CalledProcessError as e:
        return {'map': bundle.map, 'original': patch and patch[0], 'cannot': f'git has no {e.cmd[-1]}'}
    if not got:
        return None
    try:
        return {**got[0], 'pictures': pictures(bundle, got[0], files, got[1])} if draw else got[0]
    except X.Missing as e:
        print(f'{bundle.map}: no pictures: {e}', file=sys.stderr)
        return got[0]


def main(argv, repo='.'):
    """`mapgen alternates`."""
    p = argparse.ArgumentParser(prog='mapgen alternates', description='The alternates on origin/master (run `git fetch` first).')
    p.add_argument('--late', action='store_true', help='only those whose original has changed since, with what changed')
    p.add_argument('--json', action='store_true', help='for a program, with two pictures of each late one')
    a = p.parse_args(argv)
    at = RD.Repo(repo)                                   # the regeneration tickets find the alternates the same way (SPEC 48)
    keys = sorted((k for k in at.originals(N.MAIN) if f'zones/{k}/{AL.PATCH}' in at.tree(N.MAIN)), key=RD.key_order)
    rows = {k: late(Bundle(k, repo), a.json) for k in keys}
    if a.json:
        print(json_text({'alternates': [x or {'map': k} for k, x in rows.items() if x or not a.late]}), end='')
        return 0
    for k, x in rows.items():
        if x:
            print(f'{k}: {x["cannot"]}' if 'cannot' in x else '\n'.join(text(x)))
        elif not a.late:
            print(f'{k}: as its original')
    if a.late and not any(rows.values()):
        print(f'none of the {len(rows)} alternates is late')
    return 0
