"""Where the game's data of an alternate and of its original differ (SPEC 46): the places its roles work on. Our own code.

Setup writes them to the cache folder (geometry/differences.json) and the brief lists them (`brief_lines`). `changes` holds the
map against them: what is drawn otherwise than on the original, and at which of the places. The reviewer gets that as changes.md,
and the pull request lists it. All in px of the 2048 px map:

    {"original": "104/0", "places": [{"cell": "I-12", "box": [x0, y0, x1, y1], "ground": ["gone"], "new": ["gate_a", ...],
                                      "gone": ["guard_house", ...], "exits": []}, ...], "plants": 0.41}

Points about 1 yalm apart on the two zones' geometry are compared. One without a counterpart within SAME yalms is a difference:
- ground: where one map has floor people walk and the other has none (walkable.geojson), and the collision agrees: the floor
  itself is not there, or something solid stands on it, such as the rocks that close a valley on 104/0 and not on 82/0.
  Of the original only the floor its drawing shows, its rooms and shaded ways too, for its flood may run over cliff tops
  outside the walls;
- things: visible objects 0.5 to 10 yalms over the floor. Not the plants (the game's names for them begin with `_`): they
  stand elsewhere everywhere in some zones, so only the share of them that is the same is given;
- exits: an exit to another zone that only one side has.
Of a zone with several maps the counterpart is looked for in the whole zone. Floor that only the zone's cut gives one map and not the
other is in the game on both sides: it is no new or gone ground, but a place of its own, `"cut": ["new" or "gone"]`, after the others.
What is close together is one place, the largest first. What stands past an exit is not compared: the floor people walk ends there.
"""
import collections
import itertools
import json
import math
import os
import tempfile

import numpy as np
import shapely

from . import alternate
from . import byhand
from . import zonecut
from .agent import svgq
from .bundle import polygons
from .collision import own
from .frame import project
from .layout import PX, SIZE
from .params import floor_cos

FILE = ('geometry', 'differences.json')
WALKED = ('walkable', 'interior', 'water')
SAME = 2.0                   # yalms: a point this near one of the other side is no difference
NEAR = 5.0                   # yalms beside the floor
SQUARE = 4                   # px: the squares places are made of
FEW, SMALL = 4, 3            # points in a square that make it count, squares that make a place
AREA = 45                    # square yalms: on a map of a small scale fewer squares make a place, if they cover as much
EXIT = 24                    # px: two exits this near are the same one
ALIKE = 0.5                  # the share of the original's floor that an alternate elsewhere in its world must have, to be the same place
HUGE = 600                   # yalms: the sky and the sea around are no things
BESIDE = 24                  # px beside a place or an exit where a change still belongs to it
STILL = 0.75                 # px: a line that moved less did not change
SPOT = 256                   # px: the widest picture of one spot, 2 by 2 cells as in any review
MD = 'changes.md'


def _thin(tri, step=1.0):
    """(points about `step` apart on triangles, the triangle of each)."""
    p, t = zonecut.samples(tri.astype(float), step)
    q = np.round(p / step).astype(np.int64) + (1 << 19)
    i = np.unique((q[:, 0] << 40) | (q[:, 1] << 20) | q[:, 2], return_index=True)[1]
    return p[i], t[i]


def _side(bundle, client, whole=False, move=(0, 0)):
    """What is compared of a map: {solid, floor, things, names, plants}, points in the world. `whole`: of its whole zone, not only of
    what the zone's cut gives the map. `move`: put the points this far east and north, the original's to where the alternate has them."""
    placed, _ = zonecut.scene(bundle, client, 'zone' if whole else None)
    solid = zonecut.collision(bundle, client)
    mine = slice(None) if whole else own(solid, bundle.frame())
    solid = {k: solid[k][mine] for k in ('a', 'b', 'c', 'normal')}
    p, t = _thin(np.stack([solid[k] for k in 'abc'], 1))
    out = {'solid': p, 'floor': p[(solid['normal'][:, 2] >= floor_cos(bundle.frame()['params']))[t]]}
    placed = [q for q in placed if len(q.tri) and np.ptp(q.xnh[:, :2], axis=0).max() < HUGE]
    for kind, some in (('things', [q for q in placed if not q.alpha_test]), ('plants', [q for q in placed if q.alpha_test])):
        if not some:
            out[kind], of = np.zeros((0, 3)), np.zeros(0, int)
        else:
            out[kind], t = _thin(np.concatenate([q.xnh[q.tri] for q in some]), 1.0 if kind == 'things' else 3.0)
            of = np.repeat(np.arange(len(some)), [len(q.tri) for q in some])[t]
        if kind == 'things':
            out['names'] = np.array([q.mesh for q in some] or [''])[of]
    if any(move):
        out.update({k: out[k] + (*move, 0) for k in ('solid', 'floor', 'things', 'plants')})
    return out


def _mask(areas):
    """Areas in map units as a mask of the sheet."""
    from PIL import Image, ImageDraw
    im = Image.new('1', (SIZE, SIZE))
    draw = ImageDraw.Draw(im)
    for area in areas:
        for g in polygons(area):
            draw.polygon([(PX * x, PX * y) for x, y in g.exterior.coords], fill=1)
            for hole in g.interiors:
                draw.polygon([(PX * x, PX * y) for x, y in hole.coords], fill=0)
    return np.asarray(im)


def _ground(bundle, *kinds):
    return _mask(f['geometry'] for f in bundle.read_features('geometry', 'walkable.geojson') if f['properties']['kind'] in kinds)


def _exits(bundle):
    """[(x, y)] in px of the ways out to other zones."""
    return [(PX * f['geometry'].centroid.x, PX * f['geometry'].centroid.y) for f in bundle.read_features('geometry', 'features.geojson')
            if f['properties']['kind'] == 'zone_line' and f['properties'].get('dest_zone')]


def lone_exits(bundle, of):
    """[(new or gone, x, y)] of the exits that only one of the two maps has."""
    a, b = _exits(bundle), _exits(of)
    far = lambda p, other: all(np.hypot(p[0] - q[0], p[1] - q[1]) > EXIT for q in other)
    return [('new', *p) for p in a if far(p, b)] + [('gone', *p) for p in b if far(p, a)]


def compare(bundle, of, client=None):
    """{places, plants} of the alternate `bundle` against its original (both Bundles)."""
    from scipy import ndimage as N
    from scipy.spatial import cKDTree
    from .compose import Drawing, room_area
    from .criteria import grid_ref
    frame, n = bundle.frame(), SIZE // SQUARE
    move = alternate.shift(bundle, of)
    sides = {'new': _side(bundle, client), 'gone': _side(of, client, move=move)}
    # what a map lacks may stand in its zone all the same, on the floor of another map: only the whole zone tells
    zones = {k: sides[k] if (b.frame().get('cut') or {'whole': True})['whole'] else _side(b, client, True, m)
             for k, b, m in (('new', bundle, (0, 0)), ('gone', of, move))}
    drawn = Drawing(os.path.join(of.zone, 'drawing.svg'), of.repo)
    walked = {'new': _ground(bundle, *WALKED), 'gone': _ground(of, *WALKED)}
    ground = {k: walked[k] | _ground(b, 'unreached') for k, b in (('new', bundle), ('gone', of))}
    shown = [room_area(el) for group in ('interiors', 'context') for el, _ in drawn.lines(group)]
    walked['gone'] = walked['gone'] & _mask([*drawn.floors.values(), *shown])
    other = {'new': 'gone', 'gone': 'new'}

    def squares(p):
        """(row and column of each point's square, whether it is on the sheet)."""
        u, v = project(frame, p[:, 0], p[:, 1])
        at = np.floor(np.stack([v, u], 1) * PX / SQUARE).astype(int)
        return at, ((at >= 0) & (at < n)).all(1)

    on = N.binary_dilation(walked['new'] | walked['gone'], iterations=3).reshape(n, SQUARE, n, SQUARE).any((1, 3))
    floors = []
    for s in sides.values():
        at, ok = squares(s['floor'])
        ok[ok] = on[tuple(at[ok].T)]
        floors.append(s['floor'][ok])
    if any(move):                                 # another place of the world: only its ground tells whether it is the same one
        met = cKDTree(sides['new']['solid']).query(floors[1], distance_upper_bound=SAME, workers=4)[0] <= SAME
        if met.sum() < ALIKE * max(len(met), 1) or not len(met):
            raise alternate.not_its_sheet(bundle, of)
    floors = np.concatenate(floors)
    if not len(floors):
        raise SystemExit(f'{bundle.map}: neither it nor {of.map} has floor to compare')
    tree = cKDTree(floors[:, :2])

    def beside(p, low, high):
        """The points this high over floor beside them."""
        d, j = tree.query(p[:, :2], k=6, distance_upper_bound=NEAR, workers=4)
        with np.errstate(invalid='ignore'):
            h = p[:, 2:] - np.append(floors[:, 2], np.nan)[j]
            return ((h > low) & (h < high)).any(1)

    def lone_points(p, there, low, high):
        """(which points are this high over the floor and have no counterpart, their squares, how many are in each square)."""
        keep = beside(p, low, high)
        if len(there):
            keep[keep] = cKDTree(there).query(p[keep], distance_upper_bound=SAME, workers=4)[0] > SAME
        at, ok = squares(p[keep])
        count = np.zeros((n, n), int)
        np.add.at(count, tuple(at[ok].T), 1)
        keep[keep] = ok
        return keep, at[ok], count

    found, cut, hit, points = [], [], np.zeros((n, n), bool), np.zeros((n, n), int)
    for what, low, high, against in (('floor', -3, 3, 'solid'), ('things', .5, 10, 'things')):
        for sign, s in sides.items():
            there = other[sign]
            keep, at, count = lone_points(s[what], zones[there][against], low, high)
            if what == 'things':
                some, names = count >= FEW, s['names'][keep]
            else:                                 # also floor that something solid closes on the other map, whatever it looks like
                shut = lone_points(sides[there]['solid'], zones[sign]['solid'], .5, 10)[2]
                lone = N.binary_opening(walked[sign] & ~ground[there]).reshape(n, SQUARE, n, SQUARE).sum((1, 3)) >= FEW
                near = lambda *of: N.binary_dilation(np.logical_or.reduce([c >= FEW for c in of])) & lone
                some, names = near(count, shut), None
                if zones[there] is not sides[there]:
                    cut.append((sign, near(lone_points(s[what], sides[there][against], low, high)[2]) & ~some))
                count = count + shut
            found.append((what, sign, some, at, names))
            hit |= some
            points += np.where(some, count, 0)
    small = min(SMALL, math.ceil(AREA * (frame['s'] * PX / SQUARE) ** 2))
    exits = lone_exits(bundle, of)

    def box(here):
        ys, xs = np.nonzero(here)
        return [int(v) for v in (xs.min() * SQUARE, ys.min() * SQUARE, (xs.max() + 1) * SQUARE, (ys.max() + 1) * SQUARE)]

    label, _ = N.label(N.binary_dilation(hit, np.ones((3, 3)), iterations=2))
    places = []
    for k, _ in enumerate(N.find_objects(label), 1):
        here = hit & (label == k)
        if here.sum() < small or points[here].sum() < FEW * SMALL:
            continue
        row = {'box': box(here), 'squares': int(here.sum()), 'ground': [], 'new': [], 'gone': [], 'exits': []}
        for what, sign, some, at, names in found:
            if (some & here).sum() < small:
                continue
            if what == 'floor':
                row['ground'].append(sign)
            else:
                row[sign] = [m for m, _ in collections.Counter(names[label[tuple(at.T)] == k].tolist()).most_common(3)]
        places.append(row)
    for sign, some in cut:                        # apart from the others: such ground can be half a map, with real changes in it
        label, _ = N.label(N.binary_dilation(some, np.ones((3, 3)), iterations=2))
        for k in range(1, label.max() + 1):
            here = some & (label == k)
            if here.sum() >= SMALL:
                places.append({'box': box(here), 'squares': int(here.sum()), 'ground': [], 'new': [], 'gone': [], 'exits': [],
                               'cut': [sign]})
    for sign, x, y in exits:
        places.append({'box': [int(x) - EXIT, int(y) - EXIT, int(x) + EXIT, int(y) + EXIT], 'squares': 0, 'ground': [], 'new': [],
                       'gone': [], 'exits': [sign]})
    for p in places:
        b = p['box']
        p['cell'] = grid_ref((b[0] + b[2]) / 2 / PX, (b[1] + b[3]) / 2 / PX)
    a, b = (s['plants'][beside(s['plants'], .5, 10)] for s in sides.values())
    share = float((cKDTree(b).query(a, distance_upper_bound=2 * SAME, workers=4)[0] <= 2 * SAME).mean()) if len(a) and len(b) else None
    return {'original': of.map, 'places': sorted(places, key=lambda p: ('cut' in p, -p['squares'], p['box'])),
            'plants': None if share is None else round(share, 2)}


def build(bundle, of, client=None):
    doc = compare(bundle, of, client)
    bundle.write_json(doc, *FILE)
    return doc


def read(bundle):
    """What setup found, or None: no alternate, or no setup of it on this computer."""
    return bundle.read_json(*FILE) if bundle.exists(*FILE) else None


# ---- the list, for the roles ----------------------------------------------------------------------------------------------

def _box(b):
    return f'({b[0]}, {b[1]}) to ({b[2]}, {b[3]})'


CUT = {'new': 'ground the game has in both, here on this map and in the original on another of its zone',
       'gone': 'ground the game has in both, in the original on this map and here on another of its zone'}


def _told(p):
    """What the game has otherwise at a place."""
    out = [f'{sign} ground' for sign in p['ground']] + [f'{sign} exit' for sign in p['exits']]
    out += [CUT[sign] for sign in p.get('cut', ())]
    return '; '.join(out + [f'{sign}: {", ".join(f"`{n}`" for n in p[sign])}' for sign in ('new', 'gone') if p[sign]])


def brief_lines(bundle):
    """The brief's section of an alternate; [] of any other map."""
    doc = read(bundle)
    if not doc or not alternate.is_one(bundle):
        return []
    of, share = doc['original'], doc['plants']
    out = ['', '## What differs from the original', '',
           f'This map is an alternate of {of}, its original: the same place in another time or state. The original is finished and '
           f'approved, and your files began as a copy of its files. **Change only what the table lists, and the exits. Everything '
           'else is finished and approved.** If you see a change of the game that the table lacks, make it and say so in your '
           'handoff.', '',
           'mg compared the geometry of the two zones; the names are the game\'s own for its objects. A place is only one where the '
           'game differs. Whether the map shows that is for you to judge: a crate or a fence too small to draw changes nothing. Say '
           'in your handoff why a place with new or gone ground stays as it was. The numbers stay the same through the run.', '',
           '| # | cell | box (px) | what differs in the game |', '|---|---|---|---|']
    out += [f'| {n} | {p["cell"]} | {_box(p["box"])} | {_told(p)} |' for n, p in enumerate(doc['places'], 1)] or ['| | | | nothing |']
    if any(p.get('cut') for p in doc['places']):
        out += ['', 'Ground the game has in both is neither new nor gone: mg cut the two zones into their maps in different ways. Draw '
                    'what the walkable floor of this map has, and look at the zone\'s other maps before you take any away.']
    if share is not None:
        out += ['', f'Plants are not in the table: {round(100 * share)} % of them stand where the original has them. The drawn trees '
                    'stay, unless the game map shows them elsewhere.']
    return out + ['', 'The traced wall lines are this map\'s own, so they can have other ids than the same walls in the drawing. The '
                      'drawn walls keep the ids they have: `svgq diff --traced` compares by place.']


# ---- the changes, against the list -----------------------------------------------------------------------------------------

def _ink(x):
    return shapely.union_all(x.lines) if x.lines else x.geom


def _look(x):
    """How an element is drawn, but for its shape and its name. A symbol's shape is only its box, so how it is turned counts."""
    shape = svgq.SHAPE - {'transform'} if x.tag == 'use' else svgq.SHAPE
    return x.layer, tuple(sorted((k, v) for k, v in x.el.attrib.items() if k not in shape and k != 'id'))


def _inks(items):
    """{look: (all lines, all areas) drawn so}."""
    out = collections.defaultdict(list)
    for x in items:
        out[_look(x)].append((_ink(x), x.area))
    return {k: [shapely.union_all(g).buffer(STILL) for g in zip(*v)] for k, v in out.items()}


def _moved(a, b, was, now):
    """What of an element (svgq's Item before and after, None: not there) the other drawing does not have, by `_inks`. By place, not
    by id: a wall cut in two at a gate is new at the gate alone."""
    none = shapely.Point(), shapely.Point()
    part = shapely.union_all([mine.difference(other) for x, there in ((a, now), (b, was)) if x is not None
                              for mine, other in zip((_ink(x), x.area), there.get(_look(x), none))])
    same = a is not None and b is not None and _look(a) == _look(b) and _ink(a).equals_exact(_ink(b), .01, normalize=True)
    return _ink(b) if same else part              # the same: only its group is another


def changes(bundle):
    """([{what: new, gone or changed; file, id, layer, cell, box, parts: the boxes of its pieces, places: [numbers of the brief's table], beside: the box of what
    lies at none of them nor at an exit, or None}], [numbers of the places nothing changed at])."""
    from .criteria import grid_ref
    of, head, _, _ = alternate.read(os.path.join(bundle.zone, alternate.PATCH))
    alternate.ready(bundle)
    places = [shapely.box(*p['box']).buffer(BESIDE) for p in (read(bundle) or {'places': []})['places']]
    listed = shapely.union_all([*places, *(shapely.Point(p).buffer(EXIT + BESIDE) for p in _exits(bundle))])
    found = []

    def add(what, name, i, layer, g):
        b, out, at = g.bounds, g.difference(listed), g.representative_point()      # not the middle, which may lie between two spots
        found.append({'what': what, 'file': name, 'id': i, 'layer': layer, 'box': [round(v) for v in b],
                      'cell': grid_ref(at.x / PX, at.y / PX), 'parts': [q.bounds for q in shapely.get_parts(g)],
                      'places': [n for n, p in enumerate(places, 1) if p.intersects(g)],
                      'beside': None if out.is_empty else [round(v) for v in out.bounds]})
    with tempfile.TemporaryDirectory() as d:
        for name in alternate.FILES:
            path = os.path.join(d, name)
            with open(path, 'w', encoding='utf-8') as fh:
                fh.write(alternate.from_git(bundle, head[name][0], name, of))
            was, now = svgq.Doc(path), svgq.Doc(os.path.join(bundle.zone, name))
            r = svgq.diff(was, now)
            old, new = ({it.id: it for it in x.items if it.id} for x in (was, now))
            inks = _inks(was.items), _inks(now.items)
            for what, rows in (('new', r['added']), ('gone', r['removed']), ('changed', r['changed'])):
                for x in rows:
                    part = _moved(old.get(x['id']), new.get(x['id']), *inks)
                    if not part.is_empty:
                        add(what, name, x['id'], x['layer'], part)
    data = byhand.unmarked(json.loads(alternate.blob(bundle, head['labels.json'][0], 'labels.json', of))['labels'])
    with open(os.path.join(bundle.zone, 'labels.json'), encoding='utf-8') as fh:
        old, new = ({x['id']: x for x in rows if x.get('type') != 'exit'} for rows in (data, byhand.unmarked(json.load(fh)['labels'])))
    r = svgq.label_diff(list(old.values()), list(new.values()))
    for what, ids in (('new', r['added']), ('gone', r['removed']), ('changed', [x['id'] for x in r['changed']])):
        for i in ids:
            add(what, 'labels.json', i, 'labels', shapely.MultiPoint([x[i]['anchor']['map'] for x in (old, new) if i in x]))
    return found, [n for n in range(1, len(places) + 1) if not any(n in f['places'] for f in found)]


def spots(bundle, asked=()):
    """{S1: {box, for: what is there}} what the first review of a run looks at on an alternate, instead of at every cell (SPEC
    46): the listed places, the exits, each change, and `asked`, [(name, box)] of findings and remarks.
    What lies close together shares a spot of at most SPOT px a side, as few pictures cost less than small ones; a longer change
    gets several."""
    todo = [(f'place {n}', p['box']) for n, p in enumerate(read(bundle)['places'], 1)]
    todo += [('exit', (x - EXIT, y - EXIT, x + EXIT, y + EXIT)) for x, y in _exits(bundle)] + list(asked)
    todo += [(f'{f["what"]} {f["id"]}', b) for f in changes(bundle)[0] for b in f['parts']]
    joined = lambda a, b: (min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3]))
    area = lambda b: (b[2] - b[0]) * (b[3] - b[1])
    out = []                                      # [[box, {what is there: None}]]
    for name, b in todo:
        b = [*(math.floor(v) - BESIDE for v in b[:2]), *(math.ceil(v) + BESIDE for v in b[2:])]
        x, y = (np.linspace(a, z, 1 + math.ceil((z - a) / SPOT)).round().astype(int).tolist() for a, z in ((b[0], b[2]), (b[1], b[3])))
        for b in ((*p, *q) for p, q in zip(itertools.product(x[:-1], y[:-1]), itertools.product(x[1:], y[1:]))):
            more = lambda s: area(joined(s[0], b)) - area(s[0])
            near = [s for s in out if more(s) <= area(b) + SPOT ** 2 / 4 and max(np.subtract(joined(s[0], b)[2:], joined(s[0], b)[:2])) <= SPOT]
            spot = min(near, key=more, default=None)
            if not spot:
                out.append(spot := [b, {}])
            spot[0] = joined(spot[0], b)
            spot[1][name] = None
    out.sort(key=lambda s: (s[0][1] // SPOT, s[0][0]))
    return {f'S{n}': {'box': list(b), 'for': ', '.join(names)} for n, (b, names) in enumerate(out, 1)}


def changes_text(bundle):
    """changes.md: the changes by place, those at none, and the places without one."""
    doc = read(bundle)
    if not doc:
        raise SystemExit(f'{bundle.map}: the list of the places where it differs is not in the cache: `mapgen setup {bundle.map}` makes it')
    found, still = changes(bundle)
    piece = lambda f: f'{f["what"]} `{f["id"]}` ({f["layer"]})'
    out = [f'# What this map has otherwise than its original, {doc["original"]}', '',
           'mg compared the drawing, the decor and the names piece by piece. The numbers are those of the table "What differs from the '
           'original" in brief.md, which has the boxes. Exit labels are not listed, as they are always the map\'s own.', '',
           '## At the listed places', '', '| # | cell | what differs in the game | changes |', '|---|---|---|---|']
    out += [f'| {n} | {p["cell"]} | {_told(p)} | {"; ".join(piece(f) for f in found if n in f["places"]) or "none"} |'
            for n, p in enumerate(doc['places'], 1)]
    beside = [f for f in found if f['beside']]
    out += ['', '## Elsewhere', '',
            f'Changes, or parts of one, more than {BESIDE} px from every listed place and exit. Each needs a reason: a change of the '
            'game that the list lacks, a remark of the editors, or a finding. One without any is a finding: it goes back to how the original has it.', '']
    out += [f'- {piece(f)}: {f["cell"]}, the part at {_box(f["beside"])}' for f in beside] or ['None.']
    cut = [n for n in still if doc['places'][n - 1].get('cut')]
    ground = [n for n in still if doc['places'][n - 1]['ground'] or doc['places'][n - 1]['exits']]
    out += ['', '## Places where nothing changed', '',
            f'{len(still)} of {len(doc["places"])}. Of them these have new or gone ground, or an exit that is: '
            f'{", ".join(map(str, ground)) or "none"}. Look whether the map should show it. The others differ only in objects, which may be too small to draw.', '']
    if cut:
        out += [f'At {", ".join(map(str, cut))} the game has the same ground in both, and only the cut of the zone into maps is another. '
                'Look whether the map should show it.', '']
    return '\n'.join(out)
