"""The `brief` stage (SPEC.md 9.1): brief.md in the map's run folder (<work root>/runs/<zone>/<id>/), the generated facts the drawing agent starts from.

Written from the data stages only: frame.json, the geojsons in zones/, the height map sidecars, the game map's
sidecar (its measured shift), the geometry summary in the map's cache and, when the map has one, the extraction's trim.json,
layer sidecars and floor.geojson (SPEC 16, 18), and the cartographer's notes (SPEC 18, leak-checked like the sandbox).
It reads the roles' findings from their status files and the review record (the open fix notes; earlier ones fold into one
line each under Done, SPEC 29), never the art, check output or any earlier attempt's report. Deterministic: a rerun on the
same data writes the same file. It is generated, so it is not committed. Every position is in px of the 2048 px map,
the drawing roles' one space (SPEC 25), and every area in yalm²; the data is in map units, converted here.
"""
import json
import math
import os
import re
import time

from . import barriers, differs, imgio, reachable, ways, zonefile
from .imgio import atomic_write
from .layout import PX, px_entry, px_text

WALLS_ARE = {'city': 'Most walls are built', 'world': 'Most edges are natural',
             'dungeon': 'Walls are built or natural, place by place'}


def _at(geom):
    p = geom.representative_point() if geom.geom_type in ('Polygon', 'MultiPolygon') else geom.centroid
    return f'({p.x * PX:.0f}, {p.y * PX:.0f})'


def _bbox(b):
    b = [round(v * PX) for v in b]
    return f'({b[0]}, {b[1]}) to ({b[2]}, {b[3]})'


BAR_SPAN = 3.0         # yalm: an upper piece whose own heights span more is a ramp or a stair, not a bar
UNDER_SHARE = 0.5      # of the piece with level-0 floor a storey (agent height) under it
OPEN_SHARE = 0.2       # of the ring round it (1.5 yalm out) where the top floor lies a storey under it


def crossing_pieces(feats, edges, bundle=None):
    """{piece number: True} for the upper pieces that cross the street: structure.overlaps kind crossing, and, when
    the map's level height maps are there, only where level-0 floor lies under the piece (2026-12-21): a storey
    (the agent height) under at least UNDER_SHARE of it, the floor round it a storey lower over at least OPEN_SHARE
    of a ring 1.5 yalm out (a floor flush with the street round it is that street, over a passage below: 243's plaza),
    and the piece level within BAR_SPAN (244's ramp down into the stables is no bar)."""
    from . import structure as ST
    out = {}
    for o in ST.overlaps(feats, edges):
        if o['kind'] == 'crossing' and o['cover'] == 'piece':
            out[o['piece']] = True
    if not out or bundle is None:
        return out
    import numpy as np
    import shapely
    rasters = {}
    for k in range(16):
        try:
            rasters[k] = imgio.read_height(bundle.zone, f'heightmap.L{k}')[0]
        except FileNotFoundError:
            break
    if 0 not in rasters:
        return out
    p = bundle.frame()['params']
    Y, dh = bundle.frame()['s'], p.get('agent_height', 2.0)
    low = rasters[0]
    with np.errstate(invalid='ignore'):
        top = np.fmax.reduce([r for r in rasters.values() if r.shape == low.shape])
    n = low.shape[0]
    f = n / 512

    def at(r, xs, ys):
        c, w = np.clip((xs * f).astype(int), 0, n - 1), np.clip((ys * f).astype(int), 0, n - 1)
        return r[w, c]

    pieces = {}                                   # a piece's parts (one feature each) are tested as one
    for f_ in feats:
        pr = f_['properties']
        if pr['kind'] == 'walkable' and pr.get('piece') in out:
            gs, lo, hi = pieces.get(pr['piece'], ([], math.inf, -math.inf))
            pieces[pr['piece']] = (gs + [f_['geometry']], min(lo, pr['h'][0]), max(hi, pr['h'][1]))
    for piece, (gs, lo, hi) in pieces.items():
        g = shapely.union_all(gs)
        h = (lo + hi) / 2
        x0, y0, x1, y1 = g.bounds
        xs, ys = np.meshgrid(np.arange(x0, x1, 1 / f) + 0.5 / f, np.arange(y0, y1, 1 / f) + 0.5 / f)
        inside = shapely.contains_xy(g, xs, ys)
        under = at(low, xs[inside], ys[inside]) if inside.any() else np.zeros(0)
        rings = [ln for ln in getattr(g.buffer(1.5 * Y).boundary, 'geoms', [g.buffer(1.5 * Y).boundary])
                 if ln.length > 0]
        total = sum(ln.length for ln in rings) or 1
        pts = [ln.interpolate(t) for ln in rings
               for t in np.linspace(0, ln.length, max(1, round(80 * ln.length / total)), endpoint=False)]
        beside = at(top, np.array([q.x for q in pts]), np.array([q.y for q in pts])) if pts else np.zeros(0)
        with np.errstate(invalid='ignore'):
            ok = (hi - lo <= BAR_SPAN and under.size and beside.size and np.mean(under <= h - dh) >= UNDER_SHARE
                  and np.mean(beside <= h - dh) >= OPEN_SHARE)
        if not ok:
            out.pop(piece, None)
    return out


def behind_doors(feats, doors, Y, min_area=20.0):
    """Level-0 pieces other than the largest, of at least `min_area` map units², that a door box touches (within 1
    yalm): floor reached through a door, such as a passage behind a row of shops. [(piece, area, bbox, geometry)]."""
    by = {}
    for f in feats:
        p = f['properties']
        if p['kind'] == 'walkable' and p['level'] == 0:
            by.setdefault(p['piece'], []).append(f['geometry'])
    if len(by) < 2:
        return []
    import shapely
    geoms = {k: shapely.union_all(v) for k, v in by.items()}
    main = max(geoms, key=lambda k: geoms[k].area)
    boxes = shapely.union_all([d['geometry'] for d in doors]).buffer(Y) if doors else None
    out = []
    for k, g in sorted(geoms.items()):
        if k == main or g.area < min_area or boxes is None or not g.intersects(boxes):
            continue
        out.append((k, round(g.area, 1), g.bounds, g))
    return out


ROAD_RISE, ROAD_DROP = 2.5, 2.0     # yalm its lowest floor may lie over, or its highest under, the exit's own floor
ROAD_SPAN, ROAD_AREA = 10.0, 2000.0       # a piece that spans more height than this and is larger than this is a hillside


def ways_on(feats, exits, Y):
    """{component of the unreached floor: [exit features it is the way on from]}: the floor lies within 3 yalm of the
    exit and at the height of its floor, and is no hillside. The plateaus beside an exit lie higher (111 had ten of up to
    65,897 yalm² called roads, 112 five)."""
    import shapely
    parts, out = {}, {}
    for f in feats:
        if f['properties']['kind'] == 'unreached':
            parts.setdefault(f['properties'].get('component'), []).append(f)
    for c, fs in parts.items():
        lo, hi = min(f['properties']['h'][0] for f in fs), max(f['properties']['h'][1] for f in fs)
        g = shapely.union_all([f['geometry'] for f in fs])
        if hi - lo > ROAD_SPAN and g.area > ROAD_AREA * Y * Y:
            continue
        for e in exits:
            pr = e['properties']
            floor = pr['world'][2] - pr['size'][1] / 2 if pr.get('world') and pr.get('size') else None
            if (floor is None or lo - ROAD_RISE <= floor <= hi + ROAD_DROP) and g.distance(e['geometry']) <= 3 * Y:
                out.setdefault(c, []).append(e)
    return out


def near_ids(geom, feats, Y):
    """Ids (rid) of the features whose box lies within 1 yalm of `geom`, sorted."""
    g = geom.buffer(Y)
    return sorted(f['properties']['rid'] for f in feats if f['geometry'].intersects(g))


FLAT_TALL, FLAT_WIDE = 1.0, 1.0         # yalm: a plate in the floor is no taller than the first, and wider than the second both ways


def lies_flat(door):
    """Whether a door's box lies in the floor (a trap door, a lid, a lift's plate) instead of standing in a wall: no
    taller than a yalm, over a yalm wide both ways, and less than half as tall as its shorter side. The levers and lamps
    among the doors are small on every side; a door in a wall is thin one way and tall."""
    x, tall, n = door['properties']['size']
    side = min(x, n)
    return tall <= FLAT_TALL and side > FLAT_WIDE and tall < side / 2


def doors_section(ff):
    """The brief's Doors, from the features: each door's size and height, and the flat ones in a table of their own. The
    zone reviewer gets the same text for each map (zonereview)."""
    doors = sorted((f for f in ff if f['properties']['kind'] == 'door'), key=lambda f: f['id'])
    flat = [f for f in doors if lies_flat(f)]
    upright = [f for f in doors if not lies_flat(f)]

    def row(f):
        p = f['properties']
        x, tall, n = p['size']
        return (f'| {p["rid"]} | {_at(f["geometry"])} | {max(x, n):.1f} x {min(x, n):.1f} | {tall:.1f} | '
                f'{round(p["world"][2] - tall / 2, 1) + 0.0:.1f} |')           # + 0.0: no -0.0
    sizes = ('Sizes are those of the game\'s box for it, in yalm: `size` is its longer by its shorter side seen from '
             'above, `tall` its height, `foot at` the height it starts at.')
    table = ['', '| id | at (px) | size | tall | foot at |', '|---|---|---|---|---|']
    lines = []
    if doors:                                     # a field has none: no word of them
        lines += ['', '## Doors', '']
    if upright:
        lines += [f'{len(upright)} door{"" if len(upright) == 1 else "s"}. Each needs an opening in the wall or the room\'s outline, as wide '
                  'as the door (the cartographer\'s; a room outline is open at its doors and nowhere else). The map draws '
                  f'no door symbols. {sizes}', *table, *map(row, upright)]
    if flat:
        lines += ([''] if upright else []) + [
            f'{len(flat)} {"lies" if len(flat) == 1 else "lie"} in the floor: a trap door, a lid or a lift, not an opening '
            'in a wall.' + ('' if upright else f' {sizes}'), *table, *map(row, flat)]
    return lines


def trim_doc(bundle):
    p = os.path.join(bundle.zone, 'trim.json')
    if not os.path.exists(p):
        return None
    with open(p, encoding='utf-8') as fh:
        return json.load(fh)


def pictures(bundle, trim):
    """The section on the trims' pictures: what each shows, its floor and height range, and what it keeps."""
    lines = ['', '## The pictures', '',
             'The texture and height maps come one per trim. Each trim shows a set of floors seen from above, with '
             'everything over them taken away (roofs, ceilings, the floor of a room stacked above). Trims are '
             'pictures, not drawing levels: the levels above decide `floor-L<k>`, and a floor of level 0 may show '
             'in either trim. A trim named `L1` is a picture, not `floor-L1`. Name the trim after a colon in `ximap`\'s map types, as `texture:<trim>`.', '',
             '| trim | what it shows | walkable floor (yalm) | height map range (yalm) | floor visible |',
             '|---|---|---|---|---|']
    notes = []
    for lay in trim['trims']:
        side = imgio.sidecar(bundle.extract, f'heightmap.{lay["name"]}') or {}
        rng, h, cov = side.get('range', {}), side.get('height', {}), side.get('coverage', {})
        fl = rng.get('floor')
        lines.append(f'| `{lay["name"]}` | {px_text(lay.get("why", ""))} | {f"{fl[0]} to {fl[1]}" if fl else "-"} | '
                     f'{h.get("min", "-")} to {h.get("max", "-")} | '
                     f'{round(100 * cov["visible_share"], 1) if "visible_share" in cov else "-"}% |')
        for op in lay.get('ops', []):
            if op['op'] in ('keep', 'scenery'):
                notes.append(f'- `{lay["name"]}`, {"kept" if op["op"] == "keep" else "scenery"}: {px_text(op["why"])}')
    lines += ['', 'The height map is the height of whatever is on top: floor, but also walls and the bases of '
              'buildings. Heights past the range are drawn at its ends.']
    if notes:
        lines += ['', 'What the trims keep beyond the walkable floor. "Kept" is context left in the picture on '
                  'purpose. "Scenery" is the surroundings: landmarks and structures that are not floor of this map. '
                  'Draw all the floor, under them too where it runs on; the landmarks themselves are added in a '
                  'later step.', ''] + notes
    return lines


def shapely_box_union(boxes):
    import shapely
    return shapely.union_all([shapely.box(*b) for b in boxes] or [shapely.Polygon()])


SHORT = 110                                   # characters of a title or an answer in the findings' list


def short(text):
    """The first sentence of a text, at most SHORT characters."""
    t = ' '.join(str(text).split())
    m = re.match(r'(.+?[.!?])(\s|$)', t)
    t = m.group(1) if m else t
    return t if len(t) <= SHORT else t[:SHORT - 3].rstrip() + '...'


def notes_section(notes):
    """The cartographer's feedback for this map (SPEC 18), as written: when, what they apply to, and why. Not who: the
    leak check skips the `by` field (SPEC 21), so it stays out of the agent's files."""
    if not notes:
        return []
    out = ['', '## Feedback for this map', '', 'From `cartographer.feedback.json`: instructions for this map from the editors. '
           'They override the general rules where they differ. `exclude` means: do not draw it.', '']
    for n in (px_entry(n, person=True) for n in notes):
        at = ', '.join(f'{k} {v}' for k, v in n.get('applies_to', {}).items())
        out.append(f'- **{n["id"]}** ({n["kind"]}{"; " + at if at else ""}; {n["at"]}): {n["text"]}'
                   + (f' Why: {n["why"]}' if n.get('why') else '')
                   + (f' About {", ".join(n["refs"])}.' if n.get('refs') else ''))
    return out


def handoff_section(bundle):
    """What the surveyor and the cartographer hand on to the roles after them (out/handoff.json, SPEC 21). An entry for
    an earlier role or the reviewer is not here: it is in the reviewer's round.json, and only the reviewer turns it into
    a finding. One that fails the leak check is left out."""
    from . import notes as N
    from .sandbox import TRACES
    rows, left_out = [], 0
    for role in ('surveyor', 'cartographer'):
        later = N.ROLES[N.ROLES.index(role) + 1:]
        for f in N.handoff(bundle, role):
            to = [x for x in later if N.meant_for(f, role, x)]
            if not to:
                continue
            f = px_entry(f)
            at = ', '.join(f'{k} {v}' for k, v in (f.get('applies_to') or {}).items())
            at += '; meant' if at and f.get('meant') is True else ''           # svgq reach reads it (svgreach.HANDED)
            whom = f' for the {" and ".join(to)}' if f.get('for') else ''
            line = f'- **{f["id"]}** ({role}{whom}{"; " + at if at else ""}; {f.get("at", "")}): {f["text"]}'
            if TRACES.search(line):
                left_out += 1
            else:
                rows.append(line)
    if not rows and not left_out:
        return []
    return ['', '## Handed on by the earlier roles', '', 'What the surveyor\'s and the cartographer\'s last runs found '
            'and left for the roles after them.', ''] + rows + \
        ([f'- ({left_out} left out: they fail the leak check)'] if left_out else [])


def answers_section(bundle):
    """One line per finding of the map that was answered or ruled on: what it asked, the role's last answer, and the last
    word of the reviewer or an editor on it. The full texts are in findings.json; the open ones are in their role's round
    message too. Of a finding from before the last `mapgen fresh` only an editor's ruling counts still."""
    from . import findings as F
    from .sandbox import TRACES
    rows = {True: [], False: []}
    for f in F.for_agents(F.load(bundle))['findings']:
        if F.since_fresh(f) == [] and not F._settled(f):
            continue
        said = next((h for h in reversed(f['history']) if h['by'] in F.ROLES), None)
        word = next((h for h in reversed(f['history']) if h['by'] not in F.ROLES and not h.get('fresh')), None)
        if f['status'] == 'open' and said is None:
            continue
        parts = [short(f['title'])]
        if said:
            parts.append(f'{said["by"]}{", " + said["reply"] if said.get("reply") else ""}: {short(said.get("text", ""))}')
        if word and word is not f['history'][0]:
            who = 'reviewer' if word['by'] == F.REVIEWER else 'an editor'
            parts.append(f'{who}: {short(word.get("text", ""))}')
        line = f'- {f["id"]} ({f["role"]}{", " + f["cell"] if f.get("cell") else ""}, {f["status"]}): ' + ' / '.join(parts)
        if not TRACES.search(line) and f['status'] != 'withdrawn':      # a withdrawn one asks nothing to keep
            rows[f['status'] == 'open'].append(line)
    out = []
    if rows[True]:
        out += ['', '## Open findings already answered', '', 'The reviewer has yet to rule on the answer, or found it '
                'not enough. One line each, the full texts in `findings.json`.', ''] + rows[True]
    if rows[False]:
        out += ['', '## Done', '', 'Findings of earlier reviews that are settled, one line each (the full texts in '
                '`findings.json`). Keep them so.', ''] + rows[False]
    return out


def left_out(bundle, s):
    """The floor no layer shows (leftout.py), as the replay of the surveyor's trim found it; [] when there is none."""
    from . import leftout as LO
    if not bundle.exists('extract', 'cover.json'):
        return []
    rows = LO.lines(bundle.read_json('extract', 'cover.json').get('left_out') or {}, s)
    if not rows:
        return []
    return ['', f'## {LO.TITLE}', '', 'Floor the data has and the pictures do not: the surveyor\'s trim cut it away, no '
            'trim aims at it, or something still lies over it. The texture and height maps show what is under or over '
            'it instead, so "the data has only water there" may be wrong. Where the game map draws something at one of '
            'these spots, a bridge above all, look at it in 3D with `mg view` before you leave it out. What is not on '
            'the game map may be a roof or a rock over a tunnel. Heights in yalm.', ''] + [f'- {x}' for x in rows]


def not_floor(summary, notes=()):
    """What the surveyor's `notfloor` ops and the editors' `exclude` remarks took out of the floor (notfloor.py; the
    `walkable` stage lists it in the geometry summary): [] when there is none. `notes`: the ids of the notes this brief
    prints, so it points to no other."""
    rows, things, rooms, told = [], False, False, []
    for e in summary.get('notfloor', []):
        pcs, sa = e.get('pieces', []), str(e.get('source', ''))
        if not pcs:
            continue
        room = sa.startswith('sa') and not any(k in e for k in ('box', 'h', 'ids', 'names'))
        things, rooms = things or not room, rooms or room
        told += [i for i in notes if room and e['by'] == f'note {i}']
        if room or e['by'].startswith('note '):           # one row, whatever scraps the floor falls into
            hs, bs = [pc['h'] for pc in pcs], [pc['bbox'] for pc in pcs]
            pcs = [{'h': [min(h[0] for h in hs), max(h[1] for h in hs)],
                    'bbox': [*(min(b[i] for b in bs) for i in (0, 1)), *(max(b[i] for b in bs) for i in (2, 3))]}]
        by = e['by'] + (f' (sub-area {sa[2:]})' if sa.startswith('sa') else '')
        rows.append((by, px_text(e['why']), pcs))
    folded = {}                                   # one row per text: 235 had 56 rows of one roof's words
    for by, why, pcs in rows:
        folded.setdefault((by, why), []).extend(pcs)
    rows = [f'| {by} | {why}{f" ({len(pcs)} pieces)" if len(pcs) > 1 else ""} | {min(pc["h"][0] for pc in pcs)} to '
            f'{max(pc["h"][1] for pc in pcs)} | {"; ".join(_bbox(pc["bbox"]) for pc in pcs)} |'
            for (by, why), pcs in folded.items()]
    if not rows:
        return []
    words = ['What the pictures show that is not floor for this map. It is in none of the tables above. Draw no floor, '
             'outline or ledge for it, and use no traced line that runs round it.']
    if things:
        words.append('Things (carts, crates, roof ornaments, canopy tops): the floor beside them runs on under them.')
    if rooms:
        words.append('Rooms left out (the rows that name a whole room): draw nothing of the room itself.'
                     + (f' What stays, such as a door, is in the feedback: {", ".join(told)}.' if told else ''))
    return ['', '## Not floor', '', ' '.join(words), '',
            '| marked by | why | height (yalm) | box (px) |', '|---|---|---|---|'] + rows


GAME_PX = 12          # game map pixels a water piece needs before its colour there is read


def game_map(bundle):
    """(the game map as an RGB array, its px_2048 shift), or None when there is none."""
    side = imgio.sidecar(bundle.cache, 'gamemap')
    p = os.path.join(bundle.cache, 'gamemap.webp')
    if not side or not os.path.exists(p) or side.get('tiles'):
        return None
    import numpy as np
    from PIL import Image
    with Image.open(p) as im:
        return np.asarray(im.convert('RGB')).astype(float), tuple((side.get('shift') or {}).get('px_2048', (0, 0)))


def game_water(gm, geom):
    """What the game map shows over a piece (map units, a geometry or the (x, y) arrays of its points): `water` where
    most of it has the maps' water colour (green-grey: green as strong as red, or blue stronger than green; 231's
    moat), `unsure` where only a part has (241's canal: 6 of 14 px), else what it shows instead, or `too small to
    tell`. A check of the data's water flag (234's Depot is filled gold on the game map, 236's south
    strip plain ground), never a rule."""
    if gm is None:
        return '-'
    import numpy as np
    import shapely
    img, (dx, dy) = gm
    n = img.shape[0]
    k = n / 2048
    if isinstance(geom, tuple):
        c, r = (((v * PX + d) * k).astype(int) for v, d in zip(geom, (dx, dy)))
        ok = (c >= 0) & (c < n) & (r >= 0) & (r < n)
        at = np.unique(r[ok] * n + c[ok])
        return _game_colour(img.reshape(-1, 3)[at])
    x0, y0, x1, y1 = geom.bounds
    c0, r0 = max(int((x0 * PX + dx) * k), 0), max(int((y0 * PX + dy) * k), 0)
    c1, r1 = min(int((x1 * PX + dx) * k) + 1, n), min(int((y1 * PX + dy) * k) + 1, n)
    if c0 >= c1 or r0 >= r1:
        return 'too small to tell'
    ys, xs = np.mgrid[r0:r1, c0:c1]
    inside = shapely.contains_xy(geom, ((xs + 0.5) / k - dx) / PX, ((ys + 0.5) / k - dy) / PX)
    return _game_colour(img[r0:r1, c0:c1][inside])


def _game_colour(px):
    """`game_water`'s word for the game map's pixels of a piece."""
    import numpy as np
    if len(px) < GAME_PX:
        return 'too small to tell'
    blue = lambda r, g, b: (g >= 0.95 * r) | (b >= g)
    r, g, b = np.median(px, axis=0)
    if blue(r, g, b):
        return 'water'
    share = float(blue(*px.T).mean())
    if share >= PART_WATER:
        return f'unsure: water on {100 * share:.0f}% of it'
    return 'no water: a filled shape' if g < 0.86 * r else 'no water: plain ground'


PART_WATER = 0.2      # of a piece in the water colour: the game map is unsure there, not dry
SEEN_YALM2 = 4.0      # the smallest patch of visible water the brief lists
SEEN_GAP = 2.0        # yalm: patches of visible water this near (a bridge between them) are one
SEEN_STEP = 2.0       # yalm: water that lies this much higher than the rest is a water of its own (240's river)
SEEN_SMALL = 15        # yalm²: more than three patches smaller than this are one line
SEEN_EMPTY = 100      # yalm²: empty space beside the water, from which the brief names it
SEEN_FRAME = (16, 496)          # map units: the grid frame; water past it is not listed


def visible_water(bundle):
    """The water that shows from above (extract/water.webp), as patches [{area (yalm²), h, box (map units), xy}], the
    largest first, and the area (yalm²) of the empty space that picture opens beside them; (None, 0) when the map has no
    such picture. The picture gives empty space the height of the nearest water (111: 87% of the frame, up to 56 yalms
    high), so the patches keep to the water surface of the data."""
    import numpy as np
    from scipy import ndimage
    try:
        h = imgio.read_height(bundle.extract, 'water')[0]
    except FileNotFoundError:
        return None, 0
    step = max(h.shape[0] // 1024, 1)
    h = h[step // 2::step, step // 2::step]
    u, wet = 512 / h.shape[0], np.isfinite(h)                         # map units a cell
    s = bundle.frame()['s']
    near = max(round(SEEN_GAP * s / u / 2), 1)
    at = (np.arange(h.shape[0]) + 0.5) * u
    out_ = (at < SEEN_FRAME[0]) | (at > SEEN_FRAME[1])
    wet[out_], wet[:, out_] = False, False
    empty = 0
    if os.path.exists(bundle.path('collision.npz')):
        from .extract import water_surface
        real = np.isfinite(water_surface(bundle, h.shape[0]))
        empty = int((wet & ~real).sum()) * u * u / (s * s)
        wet &= real
    k = np.unique(np.round(h[wet], 1), return_counts=True)
    v = k[0][k[1] >= 0.0005 * wet.sum()]                              # not the few cells of a fall between two waters
    cuts = (v[1:] + v[:-1])[np.diff(v) > SEEN_STEP] / 2               # between two heights of water
    band = np.where(wet, np.digitize(np.nan_to_num(h), cuts), -1)
    out = []
    for k in range(len(cuts) + 1):
        lab, n = ndimage.label(ndimage.binary_dilation(band == k, iterations=near))
        lab[band != k] = 0
        for i, sl in enumerate(ndimage.find_objects(lab, max_label=n), 1):
            r, c = np.nonzero(lab[sl] == i) if sl is not None else ((), ())
            if len(r) * u * u / (s * s) < SEEN_YALM2:
                continue
            r, c = r + sl[0].start, c + sl[1].start
            v = h[r, c]
            b = (c.min() * u, r.min() * u, (c.max() + 1) * u, (r.max() + 1) * u)
            out.append({'area': len(r) * u * u / (s * s), 'h': [round(float(v.min()), 2), round(float(v.max()), 2)],
                        'box': b, 'xy': ((c + 0.5) * u, (r + 0.5) * u),
                        'edge': min(b) <= SEEN_FRAME[0] + 1 or max(b) >= SEEN_FRAME[1] - 1})
    return sorted(out, key=lambda w: -w['area']), empty


def water_section(bundle, feats, summary, free):
    """All the water the data shows: the walkable stage's water that floor touches, the other water that shows from above
    (240's sea and river: no floor touches them), and the surveyor's unwalked water in neither, each with what the game
    map shows there. [] when there is none."""
    import shapely
    s = bundle.frame()['s']
    rows, seen = [], []
    parts = {}                                    # a component's parts, one feature each
    for f in feats:
        if f['properties']['kind'] == 'water':
            parts.setdefault(f['properties'].get('component'), []).append(f['geometry'])
    comps = {c: shapely.union_all(gs) for c, gs in parts.items()}
    gm = game_map(bundle)
    for w in summary.get('water', []):
        if not w.get('touches'):    # listed below where it shows; the rest is under the town (drains, a cistern)
            continue
        g = comps.get(w.get('component'))
        if g is not None:
            seen.append(g)
        rows.append((w['area_u2'] / (s * s), w['h'], _bbox(w['bbox']), game_water(gm, g) if g is not None else '-'))
    near = shapely.union_all(seen) if seen else shapely.Polygon()
    shapely.prepare(near)
    shown, empty = visible_water(bundle)
    for w in shown or []:
        if shapely.contains_xy(near, *w['xy']).mean() <= 0.5:
            word = game_water(gm, w['xy'])
            if w['edge'] and word.startswith('no water'):         # the game's maps leave a sea as paper
                word = 'bare paper, as it often leaves a sea'
            rows.append((w['area'], w['h'], _bbox(w['box']), word))
    for x in free:
        if x['geom'].intersection(near).area > 0.5 * x['geom'].area or any(
                shapely.contains_xy(x['geom'], *w['xy']).any() for w in shown or []):
            continue
        rows.append((x['area'], x['h'], _bbox(x['geom'].bounds), game_water(gm, x['geom'])))
    if not rows:
        return []
    rows.sort(key=lambda r: -r[0])
    small = [r for r in rows if r[0] < SEEN_SMALL]
    small = small if len(small) > 3 else []
    after = []
    if small:
        after += ['', f'And {len(small)} pieces under {SEEN_SMALL} yalm² each, such as {small[0][2]}.']
    if empty > SEEN_EMPTY:
        after += ['', f'`water.webp` also opens {empty:.0f} yalm² of empty space beside this water, where the data has neither '
                  'ground nor water. Its heights there mean nothing; the game map says whether that is sea.']
    return ['', '## Water', '', 'All the water that shows from above, the largest first. Water is cut out of the floor: draw the floor and walls round '
            'it, no floor over it. Compose draws the decorator\'s water under the floor, so floor drawn over water '
            'hides it. The data\'s water flag can be wrong (a building filled on the game map, a dry strip): the last '
            'column says what the game map shows there. Where it shows no water, look at both. But '
            'at the bottom of a hollow the data decides, not the 3D view or the game map: its water there is water (W-12 in '
            '`style-guide/walls.html`), but where a sheet of ice or snow lies over it.',
            '', '| yalm² | height | box (px) | on the game map |', '|---|---|---|---|'] + \
        [f'| {round(a, 1)} | {h} | {b} | {gm_} |' for a, h, b, gm_ in rows[:len(rows) - len(small)]] + after


def hollows_section(bundle, feats):
    """The hollows whose bottom is water by the terrain of the floor data (`water_bed` of walkable.geojson, walkable.water_beds), each
    with its cell and place; [] when there is none. The pictures may show bare ground there: they do not have the water."""
    s, rows = bundle.frame()['s'], []
    beds = {}
    for f in feats:
        if f['properties']['kind'] == 'water_bed':
            beds.setdefault(f['properties']['component'], []).append(f)
    for fs in beds.values():
        big, p = max((f['geometry'] for f in fs), key=lambda g: g.area), fs[0]['properties']
        area, at = sum(f['geometry'].area for f in fs) / (s * s), big.representative_point()
        at = round(at.x * PX), round(at.y * PX)
        rows.append((area, f'| {ways.cell(at)} | ({at[0]}, {at[1]}) | {area:.0f} | {p["rim"] - p["water"]:.1f} | '
                           f'{"shallow" if p["terrain"] == 8 else "deep"} |'))
    if not rows:
        return []
    return ['', '## Hollows with water', '', 'The floor data has water at the bottom of these hollows. The pictures and the 3D view do not show '
            'this water, so bare ground there says nothing against it: each is a pond and no pit (W-12 in `style-guide/walls.html`), but where a '
            'sheet of ice or snow lies over the water. The cartographer draws its edge and leaves the floor out of it, the decorator fills it.', '',
            '| cell | a point in it (px) | yalm² | yalms under the floor beside it | water |', '|---|---|---|---|---|'] + [row for _, row in sorted(rows, reverse=True)]


def zone_title(frame, repo):
    from tools.gatherers.cli import zone_name
    return zone_name(repo, frame['zone']) or f'Zone {frame["zone"]}'


def other_maps(bundle, repo='.'):
    """Where the map meets the others of its zone (the cut's passages.json): the section's lines. None for a zone that
    is not cut and one whose collision is all one map's. svgq reach reads the table."""
    from . import zonecut
    me = bundle.map.split('/')[-1]
    met = zonecut.passages(os.path.dirname(bundle.cache)) if '/' in bundle.map else None
    found = [c for c in (met or {'passages': []})['passages'] if me in c['px']]
    if not found:
        return []
    from . import zonefile
    zone = bundle.map.split('/')[0]
    names = {m['id']: m.get('name') for m in (zonefile.load(zone, repo) or {'maps': []})['maps']}

    def beyond(m):
        return 'a spot on no map' if m is None else f'{zone}/{m}' + (f' ({names[m]})' if names.get(m) else '')
    out = ['', '## Passages to the other maps', '', 'Where people walk from this map to another map of the zone, measured from '
           'the floor of both. This map\'s data stops there: a straight edge of the floor at such a spot is where the data '
           'was cut, not a wall. `at` is the middle of the way at the cut. `mg view` with `--of zone` shows what lies beyond.',
           '', '| leads to | kind | at (px) | width (yalm) | height (yalm) |', '|---|---|---|---|---|']
    for c in found:
        kind = c['kind'] + (f' {c["box"]}' if c.get('box') else '')
        out.append(f'| {", ".join(beyond(m) for m in c["maps"] if str(m) != me)} | {kind} | '
                   f'({c["px"][me][0]}, {c["px"][me][1]}) | {c["width"]} | {c["at"][2]} |')
    return out


def text(bundle, repo='.'):
    frame = bundle.frame()
    s = frame['s']
    feats = bundle.read_features('geometry', 'walkable.geojson')
    ff = bundle.read_features('geometry', 'features.geojson') if bundle.exists('geometry', 'features.geojson') else []
    summary = bundle.read_json('geometry', 'summary.json') if bundle.exists('geometry', 'summary.json') else {}
    from tools.gatherers.cli import zone_name
    names = {}
    yalm2 = lambda a: round(a / (s * s), 1)               # an area in map units²

    def zname(z):
        if z not in names:
            names[z] = zone_name(repo, z) or f'zone {z}'
        return names[z]

    p, (kind, look) = frame['params'], zonefile.frame_style(frame)
    lines = [f'# {zone_title(frame, repo)}, map {frame["map"]}', '',
             'Generated by `python -m tools.mapgen brief` from the measured data in this folder. Positions '
             'are px of the 2048 px map, as in `drawing.svg` (x east, y south).', '',
             '## The map', '',
             f'- Zone {frame["zone"]}, the game\'s map {frame["map_id"]}, Remapster map {frame["remapster_map"] or "none"}.',
             f'- Type: **{zonefile.style_text(kind, look)}**. ' + WALLS_ARE[look] + ': judge each wall\'s line by the floor '
             'beside it ("Lines follow the ground" in `style-guide/walls.html`).',
             f'- Scale: {s * PX:g} px per yalm ({1 / (s * PX):.2f} yalm per px). Multiply yalm '
             'by this to get px.',
             f'- Climb: people walk up steps of up to {p["climb"]:g} yalm and slopes under {round(p["floor_slope_deg"]):g} degrees; larger rises are edges.']
    lines += differs.brief_lines(bundle)
    lines += not_carried_over(bundle)
    sides = {}
    for k in sorted({f['properties']['level'] for f in feats if f['properties']['kind'] == 'walkable'}):
        side = imgio.sidecar(bundle.zone, f'heightmap.L{k}')
        if side:
            sides[k] = side['height']
    lines += ['', '## Levels', '', 'Level 0 is the lowest floor. A floor of level k is on the layer `floor-L<k>`.', '',
              '| level | floor area (yalm²) | pieces | height range (yalm) |', '|---|---|---|---|']
    for lv in summary.get('levels', []):
        k = lv['level']
        h = sides.get(k)
        lines.append(f'| {k} | {yalm2(lv["area_u2"])} | {lv["pieces"]} | '
                     + (f'{h["min"]} to {h["max"]}' if h else f'{lv["h"][0]} to {lv["h"][1]}') + ' |')
    big = [pc for pc in summary.get('pieces', []) if pc['level'] > 0 and pc['area_u2'] >= 2]
    field = look != 'city'                                # only a city has streets
    if big:
        what = ('a bridge, an arch, a ledge over other floor; the edge of the floor' if field else
                'walkways, bridges, crossbars; the street edge')
        way = 'floor' if field else 'street'
        edges = bundle.read_features('geometry', 'edges.geojson') if bundle.exists('geometry', 'edges.geojson') else []
        cross = crossing_pieces(feats, edges, bundle)
        lines += ['', f'Upper-level pieces ({what} under '
                  f'each goes in `walls-hidden`). A piece that **crosses** the {way} is a bar over it: draw it in '
                  f'`floor-L1` as a plain bar from wall to wall, and the {way}\'s walls under it in `walls-hidden` '
                  'all the way across.', '', f'| piece | level | area (yalm²) | height | box (px) | crosses the {way} |',
                  '|---|---|---|---|---|---|']
        lines += [f'| P{pc["piece"]} | {pc["level"]} | {yalm2(pc["area_u2"])} | {pc["h"]} | {_bbox(pc["bbox"])} | '
                  f'{"yes" if cross.get(pc["piece"]) else ""} |' for pc in sorted(big, key=lambda pc: -pc['area_u2'])]

    lines += barriers.lines(bundle)
    lines += reachable.lines(bundle)
    exits = ways.exits(bundle, ff, repo)
    lines += ['', '## Exits', '', 'Every exit the data has here. Leave the wall open across each one that leads out. Their labels '
              'are in `exits.json`; the decorator places them (they start in its `labels.json` as labels of type '
              '`exit`, with the exit\'s id). An exit without an id is no zone line, so it has no label there. `one way` holds only what the data marks; an empty field says nothing.'
              + (' A residential exit leads to the Mog House, not a road: draw nothing in `context` past it, except a very shallow way where the pictures show one (E-07).'
                 if any(x.get('role') == 'residential' for x in exits) else ''), '',
              '| id | leads to | direction (map °, 0 east, clockwise) | at (px) | cell | one way | note |', '|---|---|---|---|---|---|---|']
    for x in exits:
        to = x['to'] or {}
        dest = f'{zname(to["zone"])} ({to["zone"]}{"/" + str(to["map"]) if to.get("map") is not None and to["zone"] == frame["zone"] else ""})' if to.get('zone') else 'inside this zone'
        if x.get('role') == 'residential':
            dest = 'the Mog House (residential)'
        at = x['at']
        lines.append(f'| {x["rid"]} | {dest} | {x.get("angle") if x.get("angle") is not None else "-"} | {f"({at[0]}, {at[1]})" if at else "-"} | '
                     f'{ways.cell(at) if at else "-"} | {x["way"]} | {x["note"]} |')
    lines += ways.drop_lines(bundle, repo)
    lines += other_maps(bundle, repo)
    lines += doors_section(ff)
    has_rooms = any(f['properties']['kind'] == 'interior' for f in feats)
    markers = sorted((f for f in ff if f['properties']['kind'] == 'marker'), key=lambda f: f['id'])
    if markers:
        lines += ['', '## Markers', '', 'Points the drawn floor must hold (home points, waypoints, survival guides) '
                  'and other placed icons.'
                  + (' A shop marker stands where the shopkeeper is, often inside or behind the shop: anchor a shop\'s '
                     'label on the shop as drawn (its outline in `interiors`, or its gold shape), not on the marker.' if has_rooms else ''), '',
                  '| marker | at (px) |', '|---|---|']
        lines += [f'| {f["properties"].get("marker")} | {_at(f["geometry"])} |' for f in markers]

    trim = trim_doc(bundle)
    if trim and trim.get('trims'):
        lines += pictures(bundle, trim)

    from . import notes as N
    from .svgread import unwalked
    ex_sa, ex_boxes, ex_feats = N.excluded(bundle)
    door_feats = [f for f in ff if f['properties']['kind'] == 'door' and not lies_flat(f)]      # what a room or a passage opens at
    exit_feats = [f for f in ff if f['properties']['kind'] == 'zone_line' and f['properties'].get('dest_zone')]
    homes = [f for f in exit_feats if f['properties'].get('role') == 'residential']      # to the Mog House: no road
    exit_feats = [f for f in exit_feats if f not in homes]
    rooms = {}
    for f in feats:
        if f['properties']['kind'] == 'interior' and f['properties'].get('sub_area') not in ex_sa:
            sa = f['properties'].get('sub_area')
            rooms.setdefault(sa, []).append(f)
    from .extract_tools import brief_rooms
    info = brief_rooms(bundle, trim) if rooms else {}
    scenery = sorted(sa for sa in rooms if info.get(sa, {}).get('scenery'))
    rooms = {sa: v for sa, v in rooms.items() if sa not in scenery}
    if rooms:
        import shapely
        lines += ['', '## Rooms', '', 'The floor of each room (shop, inn, house, stable), measured by its own '
                  'bake. Draw each room\'s own floor as one outline in `interiors`, open at its doors and nowhere else, in the shape the texture '
                  'map shows, not the trigger box in `features.geojson`, and nothing else in it. A building the game map fills with '
                  'gold gets no outline: the decorator draws it as one gold shape (R-06). A room\'s floor includes the part nobody '
                  'reaches (behind its counter, under its furniture): see "Floor nobody walks". Rooms the feedback '
                  'excludes are not listed. Rooms stacked one above the other get one outline each, even where the '
                  'outlines cross: `stacked` says which is upper and which room it lies over, and which room holds two storeys of its own. `trims` lists the '
                  'trims that show the room\'s floor, with the share of it visible in each (the surveyor\'s cover): '
                  'find the room in those trims. `markers` are the markers on the room\'s floor (a stacked room '
                  'shares them with the room under or over it: the marker holds no height). '
                  '`doors` lists the doors within 1 yalm of the room: follow them to see how rooms and back passages '
                  'join.', '',
                  '| room | floor (yalm²) | height (yalm) | box (px) | trims | stacked | markers | doors |',
                  '|---|---|---|---|---|---|---|---|']
        for sa in sorted(rooms):
            g = shapely.union_all([f['geometry'] for f in rooms[sa]])
            hs = [f['properties']['h'] for f in rooms[sa]]
            h = [min(x[0] for x in hs), max(x[1] for x in hs)]
            r = info.get(sa, {})
            lines.append(f'| {sa} | {yalm2(g.area)} | {h} | {_bbox(g.bounds)} | {r.get("layers") or "-"} | '
                         f'{r.get("stacked") or "-"} | {", ".join(r.get("markers", [])) or "-"} | '
                         f'{", ".join(near_ids(g, door_feats, s)) or "-"} |')
    if scenery:
        one = len(scenery) == 1
        lines += ['', f'Sub-area{"" if one else "s"} {", ".join(map(str, scenery))} {"is" if one else "are"} scenery '
                  'in the trim (a vehicle\'s cabin, a neighbour\'s building): not rooms of this map. Draw nothing for '
                  f'{"it" if one else "them"}.']

    lines += notes_section(N.notes(bundle, 'cartographer'))
    lines += handoff_section(bundle)
    lines += answers_section(bundle)
    free = [x for x in unwalked(bundle, ex_sa, shapely_box_union(ex_boxes), N.floor_reasons(bundle))
            if not x['context']]
    wet = [x for x in free if x['water']]
    free = [x for x in free if not x['water']]
    if free:
        lines += ['', '## Floor nobody walks', '', 'Floor the pictures show that no path reaches: '
                  + ('a fountain\'s basin, the strip behind a counter, a planter, a raised plinth. It is still floor: '
                     'draw it as floor (in its room\'s outline when it is in a room).' if has_rooms else
                     'the top of a low rock, a ledge, a strip behind a tree. It is still floor: draw it as floor.')
                  + ' Water is not floor, and not in this table. Someone else draws later why nobody walks there.', '',
                  '| piece | level | room | yalm² | box (px) | reason |', '|---|---|---|---|---|---|']
        lines += [f'| {x["id"]} | {x["level"]} | {x["sub_area"] or ""} | {x["area"]} | {_bbox(x["geom"].bounds)} | '
                  f'{px_text(x["reason"])} |' for x in sorted(free, key=lambda x: -x['area'])]

    lines += left_out(bundle, s)
    lines += water_section(bundle, feats, summary, wet)
    lines += hollows_section(bundle, feats)
    lines += not_floor(summary, [n['id'] for n in N.notes(bundle, 'cartographer')])

    warn, unreached = [], []
    roads = ways_on(feats, exit_feats + homes, s)
    for u in summary.get('unreached', []):
        if u['area_u2'] >= 20:
            on = roads.get(u.get('component'), [])
            beyond = [f for f in on if f not in homes]
            if beyond:
                to = ', '.join(f'{f["properties"]["rid"]} to {zname(f["properties"]["dest_zone"])}' for f in beyond)
                warn.append(f'Floor past exit {to}: {yalm2(u["area_u2"])} yalm² at {_bbox(u["bbox"])}, height '
                            f'{u["h"]}. The way on beyond the zone line (a road, a bridge, a stairway). Not walkable '
                            'here: draw it in `context` as far as the game map draws it; where it draws none, a short piece.')
                continue
            home = [f for f in on if f in homes]
            if home:
                warn.append(f'Floor past the residential exit {", ".join(f["properties"]["rid"] for f in home)}: '
                            f'{yalm2(u["area_u2"])} yalm² at {_bbox(u["bbox"])}, height {u["h"]}. It leads to the '
                            'Mog House, not a road: draw nothing past it, in `context` or anywhere, except where the way is very '
                            'shallow (E-07).')
                continue
            unreached.append(f'{yalm2(u["area_u2"])} yalm² at {_bbox(u["bbox"])}, height {u["h"]}')
    if unreached:                                 # one line: 230 had 13 of the same words
        warn.append(f'Floor no path reaches ({len(unreached)}): {"; ".join(unreached)}. Where the pictures show it at '
                    'floor height it is in "Floor nobody walks": draw it as floor. The rest (a roof, the top of a '
                    'wall, high ground beside an exit) stays out.')
    if rooms and not trim:
        warn.append(f'{len(rooms)} rooms (see Rooms): not street. Draw each as an outline in `interiors`, open at its doors.')
    import shapely as _s
    in_rooms = _s.union_all([f['geometry'] for f in feats if f['properties']['kind'] == 'interior'])
    for k, area, b, g in behind_doors(feats, door_feats, s):
        if g.intersection(in_rooms).area > 0.5 * g.area:          # a room of its own: in Rooms already (241 had five)
            continue
        warn.append(f'Floor behind a door: {yalm2(area)} yalm² at {_bbox(b)}, a separate piece of level 0 that doors '
                    f'{", ".join(near_ids(g, door_feats, s))} open onto (a back passage, yard or stair down). Draw it '
                    'as one outline in `interiors`, open at those doors, not as street, unless the game map draws '
                    'it as street or people walk through it to get on. No wall is needed round it.')
    lines += ['', '## Warnings', '']
    lines += [f'- {w}' for w in warn] or ['None.']

    side = imgio.sidecar(bundle.cache, 'gamemap')
    lines += ['', '## The game map', '']
    if side:
        sh = side.get('shift')
        lines.append(f'`gamemap.webp` is the game map of this area, {side["size"][0]} px square.'
                     + ('' if field else ' Town maps often print the names of shops, squares and bridges.'))
        if sh:
            dx, dy = sh['px_2048']
            lines.append(f'Measured against the data it is off by ({dx}, {dy}) px: a feature at (u, v) in the data shows at '
                         f'(u + {dx}, v + {dy}) on the game map. `ximap`\'s `gamemap` types are moved by it, so '
                         'they line up with the data; take walls and label anchors from them.')
        else:
            lines.append('No shift against the data stands out: its lines do not fit the floor clearly at any offset, so '
                         'it may sit off the data by an unknown amount. `ximap`\'s `gamemap` types show it unmoved. Take '
                         'positions from the texture and height maps, and only names and shapes from the game map.')
    else:
        lines.append('No game map for this map: its place and scale are our own. What the game shows in this zone, if anything, is no picture of it, '
                     'so there is nothing to compare with. Take shapes and positions from the texture and height maps, and leave `gamemap` out of the commands.')
    lines.append('')
    return '\n'.join(lines)


def not_carried_over(bundle):
    """What the last `mg patch --update` of an alternate left out of its original's change (SPEC 46)."""
    from . import late
    day, rows, _ = late.last_dropped(bundle) or ('', [], '')
    return ['', '## Not carried over from the original', '', f'The original changed, and this map took the change over on {day}, but not these. Look at each place '
            'in your part of the map, and bring over what belongs here too. Some may be done already.', '', *rows] if rows else []


def path(bundle):
    return bundle.path('brief.md')


def build(bundle, repo='.'):
    t0 = time.time()
    out = text(bundle, repo)
    atomic_write(path(bundle), out)
    bundle.log('brief', t0, bytes=len(out.encode()))
    return out

