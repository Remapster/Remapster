"""Floor that is not floor (SPEC 16 `notfloor`): carts, crates, roof ornaments and canopy tops the bake walked onto.

Two things say so, and both end up as the same list of ops (`ops`):
- a `notfloor` op in any layer of trim.json: `box`, `source`, `ids` or `names`, with `h` and `why`;
- an `exclude` remark of the editors (surveyor.feedback.json or cartographer.feedback.json) that applies to a `sub_area` (the
  whole room, as in notes.excluded: a `box` beside it only says where the room is) or to a `box`, with an optional `h`.

An op holds for the whole map, whichever layer it is in, and all its keys must hold:
- `box`, `h`, `source`: as a selector's (extract.py): a box in map units, a height range in yalm, main, sub or sa<id>;
- `ids`, `names`: the floor lying on those meshes: within TOL yalm of one of their surfaces that slope no more than
  MESH_SLOPE, in its own cell or the next one (the bake's cells reach a little past an edge). The steeper ones are the
  mesh's walls: a roof shell's sides reach down to the street, and the street beside it is floor (235, 2026-12-20).
Water is never marked: it is drawn as water.

Who honours it: extract.floor_spans takes the spans out of `reached` (so out of the targets, the cover's shares, the
height ranges and the cuts' floor surface) and out of the floor nobody walks; the `walkable` stage leaves them out of
its pieces and rooms, and with it the level height maps, compose's tone and the brief. `extract build` reruns
`walkable` and `heights` when the ops are not those walkable.geojson was made with (`out_of_date`). The layer height
maps still show the object, so their sidecars list its outline in px (`notfloor`), which measure.py leaves out.
"""
import hashlib
import json

import numpy as np

KEYS = ('source', 'box', 'h', 'ids', 'names')
TOL = 0.5                   # yalm between a floor span and the surface of a mesh it lies on
SIDECAR_BAND = 2.0          # yalm: a height map sidecar's outlines, one per slice this high of a piece (235's roof
                            # shells run from the street to their tops: one outline and band masked the shop under them)
MESH_SLOPE = 60.0           # degrees: a mesh's steeper triangles hold no floor (its walls), for `ids` and `names`
PART_YALM2 = 1.0            # smaller scraps of an op are not listed, unless it has nothing else


def ops(bundle, trim):
    """[{by, why, and the KEYS given}] of the trim's notfloor ops and the editors' exclude remarks."""
    from . import notes as N
    from .layout import units_box
    out = []
    for lay in (trim or {}).get('trims', []):
        for i, op in enumerate(lay.get('ops', [])):
            if op.get('op') == 'notfloor':
                out.append({'by': f'{lay["name"]}.ops[{i}]', 'why': op.get('why', ''),
                            **{k: op[k] for k in KEYS if k in op}})
    for n in N.excludes(bundle):
        at = n.get('applies_to') or {}
        if not ('sub_area' in at or ('box' in at and 'feature' not in at)):
            continue                                    # a note about a door or an exit names no floor
        if 'sub_area' in at:                            # the whole room: its box only says where it is, an h is
            sel = {'source': f'sa{int(at["sub_area"])}'}     # ignored (notes.problems reports it)
        else:
            sel = {'box': units_box(n), **({'h': at['h']} if 'h' in at else {})}
        out.append({'by': f'note {n["id"]}', 'why': n.get('why') or n.get('text', ''), **sel})
    return out


def _floorish(s, rows, per_yalm):
    """Which of the soup's triangles (rows) slope no more than MESH_SLOPE: a surface floor could lie on."""
    p = np.stack([s.u[rows] / per_yalm, s.v[rows] / per_yalm, s.h[rows]], axis=2).astype(float)
    n = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])
    size = np.linalg.norm(n, axis=1)
    return (size > 0) & (np.abs(n[:, 2]) >= np.cos(np.radians(MESH_SLOPE)) * size)


def on_meshes(op, sp, cand, sc, frame):
    """Which of the candidate spans (indices) lie on a mesh the op's ids or names pick."""
    from . import extract as X
    from .extract_tools import names_match, soup
    from .raster import cover
    ks = [k for k, p in enumerate(sc.placed) if sc.ids[k] in op.get('ids', ()) or names_match(op, p.mesh)]
    out = np.zeros(len(cand), bool)
    if not ks or not len(cand):
        return out
    s = soup(sc, frame)
    rows = np.concatenate([np.arange(s.start[k], s.start[k + 1]) for k in ks])
    step = sp['cell_u2'] ** 0.5
    u, v, h = sp['u'][cand], sp['v'][cand], sp['h'][cand]
    org = (float(u.min()) - 2 * step, float(v.min()) - 2 * step)
    shape = (int((v.max() - org[1]) / step) + 3, int((u.max() - org[0]) / step) + 3)
    near = X.in_box(s.u[rows].min(1), s.v[rows].min(1), [-np.inf, -np.inf, float(u.max()) + step, float(v.max()) + step])
    near &= X.in_box(s.u[rows].max(1), s.v[rows].max(1), [*org, np.inf, np.inf])
    rows = rows[near]
    rows = rows[_floorish(s, rows, frame['s'])]     # a shell's walls reach the floor beside it (235's oval roofs)
    if not len(rows):
        return out
    _, r, c, z = cover(np.stack([s.u[rows], s.v[rows]], axis=2), s.h[rows], shape, org, step, centroids=True)
    big = 1e5                                           # cell and height in one sorted key (heights within +-10000)
    surf = np.sort((r * shape[1] + c) * big + z + big / 2)
    if not len(surf):
        return out
    cc, rr = ((u - org[0]) / step).astype(int), ((v - org[1]) / step).astype(int)
    held = np.zeros(shape, bool)                        # the cells with a surface in them or beside them: few
    held[r, c] = True
    held = np.pad(held, 1)
    held = held[:-2] | held[1:-1] | held[2:]
    held = held[:, :-2] | held[:, 1:-1] | held[:, 2:]
    some = np.flatnonzero(held[rr, cc])
    cc, rr, h, got = cc[some], rr[some], h[some], np.zeros(len(some), bool)
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            q = ((rr + dr) * shape[1] + cc + dc) * big + h + big / 2
            i = np.searchsorted(surf, q - TOL)
            got |= (i < len(surf)) & (surf[np.minimum(i, len(surf) - 1)] <= q + TOL)
    out[some] = got
    return out


def match(op, sp, frame, sc=None):
    """The spans an op marks, reached or not; `sc` is a function that gives the scene (ids and names need it)."""
    from . import extract as X
    m = ~sp['water']
    src = op.get('source')
    if src == 'sub':
        m &= sp['source'] != 'main'
    elif src is not None:
        m &= sp['source'] == src
    if 'box' in op:
        m &= X.in_box(sp['u'], sp['v'], op['box'])
    if 'h' in op:
        m &= (sp['h'] >= op['h'][0]) & (sp['h'] <= op['h'][1])
    if 'ids' in op or 'names' in op:
        cand = np.flatnonzero(m)
        m = np.zeros(len(m), bool)
        m[cand[on_meshes(op, sp, cand, sc(), frame)]] = True
    return m


def mark(bundle, trim, sp, sc=None):
    """Adds to extract.floor_spans' dict: `notfloor` (which spans are not floor) and `notfloor_by`, [(op, its spans,
    how many of them were reached)]; takes the spans out of `reached`."""
    from . import extract as X
    sp['notfloor'] = np.zeros(len(sp['u']), bool)
    sp['notfloor_by'] = []
    sp['notfloor_reached'] = 0
    todo = ops(bundle, trim)
    if not todo:
        return sp
    held = [sc]

    def load():
        if held[0] is None:
            held[0] = X.scene(bundle)
        return held[0]
    frame = bundle.frame()
    for op in todo:
        m = match(op, sp, frame, load)
        sp['notfloor_by'].append((op, m, int((m & sp['reached']).sum())))
        sp['notfloor'] |= m
    sp['notfloor_reached'] = int((sp['reached'] & sp['notfloor']).sum())       # each span once, where ops overlap
    sp['reached'] = sp['reached'] & ~sp['notfloor']
    return sp


def rows(sp):
    """What each op took out, for the cover report: [{by, why, its keys, reached_u2, spans}]."""
    return [{**op, 'spans': int(m.sum()), 'reached_u2': round(n * sp['cell_u2'], 1)}
            for op, m, n in sp.get('notfloor_by', [])]


def taken(report):
    """The cover report's ops in one line for agent-out: how much reached floor they took out, in all and each. ''
    when there are none."""
    rs = report.get('notfloor')
    if not rs:
        return ''
    each = '; '.join(f'{r["by"]} {r["reached_u2"]:g}' + (f' ({r["why"]})' if r['why'] else '') for r in rs)
    return f'marked not floor, in none of these shares: {report["notfloor_u2"]:g} m.u.² of reached floor: {each}'


def text(rs):
    """rows as text, '' for none."""
    if not rs:
        return ''
    lines = ['', 'not floor (notfloor ops and exclude remarks; left out of every figure above): by | keys | reached floor '
             'taken out m.u.² | why']
    for r in rs:
        keys = ' '.join(f'{k} {json.dumps(r[k])}' for k in KEYS if k in r)
        hit = str(r['reached_u2']) if r['reached_u2'] else \
            '0 (marks no floor: check box, h and ids)' if not r['spans'] else '0 (only floor nobody reaches)'
        lines.append(f'  {r["by"]} | {keys if len(keys) <= 140 else keys[:137] + "..."} | {hit} | {r["why"]}')
    return '\n'.join(lines)


def _joined(i, j):
    """(a grid of the cells' pieces from 1 on, 0 beside them; its first i and j). Cells of a piece share a side, as in the
    polygons of their union, so a piece's cells need no search in its polygon: 263 has a million in thousands of pieces."""
    from scipy import ndimage
    i0, j0 = int(i.min()), int(j.min())
    m = np.zeros((int(j.max()) - j0 + 1, int(i.max()) - i0 + 1), bool)
    m[j - j0, i - i0] = True
    return ndimage.label(m)[0], i0, j0


def parts(bundle, sp, band=None):
    """Each op's floor as pieces: [{by, why, h, geom (map units), area_u2}], op by op, the largest first. With `band`
    (yalm), each piece is cut in height slices that wide, each with its own outline and heights."""
    import shapely
    from . import bake as B
    from .bundle import polygons
    from .walkable import CellFrame
    frame = bundle.frame()
    Y, out, frames = frame['s'], [], {}
    for op, m, _ in sp.get('notfloor_by', []):
        got = []
        for src in np.unique(sp['source'][m]):
            if src not in frames:
                frames[src] = CellFrame(B.load_spans(bundle.path('nav', f'{src}.spans.npz')), frame)
            every = np.flatnonzero(m & (sp['source'] == src))
            slices = np.floor((sp['h'][every] - sp['h'][every].min()) / band).astype(int) if band else \
                np.zeros(len(every), int)
            for b in np.unique(slices):
                sel = every[slices == b]
                i, j, h = sp['i'][sel], sp['j'][sel], sp['h'][sel]
                pieces = polygons(frames[src].mask_polygon(i, j))
                lab, i0, j0 = _joined(i, j)
                of, low, high = lab[j - j0, i - i0], np.full(lab.max() + 1, np.inf), np.full(lab.max() + 1, -np.inf)
                np.minimum.at(low, of, h)
                np.maximum.at(high, of, h)
                at = shapely.point_on_surface(pieces)             # in one of the piece's cells
                ci, cj = frames[src].cell_of(shapely.get_x(at), shapely.get_y(at))
                for g, k in zip(pieces, lab[cj - j0, ci - i0]):
                    got.append({'by': op['by'], 'why': op['why'],
                                'h': [round(float(low[k]), 2), round(float(high[k]), 2)], 'geom': g,
                                'area_u2': round(g.area, 1)})
        got.sort(key=lambda p: -p['geom'].area)
        out += [p for k, p in enumerate(got) if k == 0 or p['geom'].area >= PART_YALM2 * Y * Y]
    return out


def sidecar(bundle, sp):
    """The pieces for a layer height map's sidecar: [{why, h, px: [ring, ...]}], each in slices SIDECAR_BAND high, the
    outline (and its holes) grown by one cell, in px of the 2048 px map. measure.py leaves out a pixel in an outline
    and its slice's heights: the floor under a roof shell, at the height of the shell's rim elsewhere, stays floor."""
    from .bundle import polygons
    from .layout import PX
    grow = sp['cell_u2'] ** 0.5
    return [{'why': p['why'], 'h': p['h'],
             'px': [[[round(x * PX, 1), round(y * PX, 1)] for x, y in r.coords] for r in (g.exterior, *g.interiors)]}
            for p in parts(bundle, sp, SIDECAR_BAND)
            for g in polygons(p['geom'].buffer(grow, join_style='mitre').simplify(grow / 2))]


def by_bake(bundle):
    """For the `walkable` stage, from the map's trim in zones/ and its notes: ({bake: which of its spans are not
    floor}, the summary's entry: [{by, why, keys, pieces: [{h, bbox, area_u2}]}])."""
    from . import bake as B
    from . import extract as X
    trim = X.read_trim(bundle)
    if not ops(bundle, trim):
        return {}, []
    sp = X.floor_spans(bundle, trim)
    off = {}
    for nm in np.unique(sp['source']):
        area = B.load_spans(bundle.path('nav', f'{nm}.spans.npz'))['area']
        full = np.zeros(len(area), bool)
        full[(area == B.AREA_FLOOR) | (area == B.AREA_WATER)] = sp['notfloor'][sp['source'] == nm]
        off[str(nm)] = full
    ps = parts(bundle, sp)
    entry = [{**op, 'pieces': [{'h': p['h'], 'area_u2': p['area_u2'], 'bbox': [round(x, 1) for x in p['geom'].bounds]}
                               for p in ps if p['by'] == op['by']]} for op, _, _ in sp['notfloor_by']]
    return off, entry


def digest(todo):
    """The ops' keys as a short hash, None for no ops: which floor is out, whatever the order and the reasons."""
    if not todo:
        return None
    sels = sorted(json.dumps({k: op[k] for k in KEYS if k in op}, sort_keys=True) for op in todo)
    return hashlib.sha256(json.dumps(sels).encode()).hexdigest()[:12]


def out_of_date(bundle, trim):
    """Whether walkable.geojson was made with other ops than the trim and notes have now. The `walkable` stage leaves
    their digest in frame.json (`notfloor`), committed beside it: the work root's cache is shared by checkouts."""
    return bundle.frame().get('notfloor') != digest(ops(bundle, trim))


def refresh(bundle, trim, client=None):
    """Reruns `walkable` and `heights` when the ops changed. Returns whether it did. While `heights` still has to run
    the digest says so, so a run cut short is done again."""
    if not out_of_date(bundle, trim):
        return False
    from . import barriers, heights, walkable
    walkable.build(bundle)
    done = bundle.frame()
    bundle.write_json({**done, 'notfloor': 'heights to do'}, 'frame.json')
    heights.build(bundle)
    barriers.advice('barriers', bundle)
    barriers.advice('drops', bundle, client)
    barriers.advice('stops', bundle, client)
    barriers.advice('reachable', bundle, client)
    bundle.write_json(done, 'frame.json')
    return True


def candidates(bundle, sp, feats, sc=None):
    """For `extract rooms --small`: [{id, level, h, box, area_yalm2, mesh, marked, op}] of the walkable pieces
    `feats`: the mesh right under each, whether an op covers it already, and a notfloor op to paste."""
    import shapely
    from .extract_tools import heights_at, near_rows, soup
    Y, pad = bundle.frame()['s'], sp['cell_u2'] ** 0.5
    out = []
    for f in feats:
        p, g = f['properties'], f['geometry']
        box = [round(x + d, 1) for x, d in zip(g.bounds, (-pad, -pad, pad, pad))]
        h = [round(p['h'][0] - 0.2, 2), round(p['h'][1] + 0.2, 2)]
        m = (sp['source'] == 'main') & (sp['h'] >= h[0]) & (sp['h'] <= h[1])
        m[m] = shapely.contains_xy(g, sp['u'][m], sp['v'][m])
        mesh = None
        if sc is not None and m.any():
            i = np.flatnonzero(m)
            c = g.representative_point()
            i = i[np.argmin((sp['u'][i] - c.x) ** 2 + (sp['v'][i] - c.y) ** 2)]
            u, v = float(sp['u'][i]), float(sp['v'][i])
            (rr, hh), = heights_at(sc, [[u, v]], near_rows(sc, [u, v, u, v]))
            if len(hh):
                k = int(soup(sc).k[rr[int(np.argmin(np.abs(hh - sp['h'][i])))]])
                mesh = f'{sc.ids[k]} {sc.placed[k].mesh}'
        out.append({'id': f['id'], 'level': p['level'], 'h': p['h'], 'box': [round(x, 1) for x in g.bounds],
                    'area_yalm2': round(g.area / (Y * Y), 1), 'mesh': mesh,
                    'marked': bool(m.any() and sp['notfloor'][m].mean() > 0.5),
                    'op': {'op': 'notfloor', 'box': box, 'h': h, 'why': ''}})
    return sorted(out, key=lambda r: (r['level'], -r['area_yalm2'], r['id']))


def candidates_text(cs):
    lines = ['id | level | h (yalm) | box u0 v0 u1 v1 | area (yalm²) | on mesh | already not floor']
    lines += [f'{c["id"]} | {c["level"]} | {c["h"]} | {c["box"]} | {c["area_yalm2"]} | {c["mesh"] or "-"} | '
              f'{"yes" if c["marked"] else ""}' for c in cs]
    todo = [c for c in cs if not c['marked']]
    if todo:
        lines += ['', 'Look at each before you mark it (a stair landing or a balcony is floor). An op to paste for '
                  '`mg extract trim <map> add-op <trim>`, with the why filled in. A piece is only the part of a thing that '
                  'lies over other floor; the rest may count as level 0, so widen the box to take it all. `names` or '
                  '`ids` take the floor on the whole mesh, which may be a whole shop and not only its ornament: keep `h` '
                  'with them.']
        lines += [f'{c["id"]} {json.dumps(c["op"])}' for c in todo]
    return '\n'.join(lines)
