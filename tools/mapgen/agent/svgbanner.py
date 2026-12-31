"""The nation's banner of a map (style guide N-16): whose it is, and where it may stand. svgq's `banner` command; svgq.py loads this file.

    svgq banner                 the banner of this map: where it may stand, best first, with the <use> to add; or that it gets none
    svgq banner bastok --at X Y the same for a nation and a place of its gates that you name

Read as `labels` and `labelspot` read the drawing, the decor and the labels. A place is free when nothing drawn or written, no
floor and no water comes within MARGIN of it, and no label within FROM_NAMES of its words. The title and the compass get their places after it, so they make way. The largest size
that is free anywhere counts, then the place whose middle is nearest to a gate of the nation's city. A banner that is in the decor
already is looked at in the same way. Jeuno's may also stand on the open sea, clear of the shore. One that an editor placed is the
editor's: the command says so and asks for nothing.
"""
import json
import os

import shapely
from shapely.geometry import box

Q = None                                          # svgq, set by svgq.helper
# The maps with a banner: {zone: whose}. The style guide has the list too (N-16)
MAPS = {100: 'sandoria', 101: 'sandoria', 81: 'sandoria', 106: 'bastok', 107: 'bastok', 88: 'bastok',
        115: 'windurst', 116: 'windurst', 95: 'windurst',
        105: 'jeuno', 110: 'jeuno', 120: 'jeuno', 126: 'jeuno', 51: 'ahturhgan', 52: 'ahturhgan',
        260: 'adoulin', 261: 'adoulin', 24: 'tavnazia', 25: 'tavnazia'}
ONLY = {52: 1}                                    # of a zone with several maps, the one with the way into the city
ON_SEA = {'jeuno'}                                # Jeuno is an island (Spalose, 2026-12-30)
CITIES = {'sandoria': (230, 231, 232, 80), 'bastok': (234, 235, 236, 87), 'windurst': (238, 239, 240, 241, 94),
          'jeuno': (243, 244, 245, 246), 'ahturhgan': (48, 50), 'adoulin': (256, 257), 'tavnazia': (26,)}
SMALL_NAME = {'sandoria': "the kingdom of san d'oria", 'bastok': 'the republic of bastok', 'windurst': 'the federation of windurst',
              'jeuno': 'the grand duchy of jeuno', 'ahturhgan': 'the empire of aht urhgan', 'adoulin': 'the sacred city of adoulin',
              'tavnazia': 'the marquisate of tavnazia'}
SIZE = {'sandoria': (480, 386), 'bastok': (344, 385), 'windurst': (480, 364),      # px, as size_px of the stencils
        'jeuno': (440, 386), 'ahturhgan': (560, 386), 'adoulin': (400, 386), 'tavnazia': (424, 386)}
WORDS = 122                                       # px from a banner's top to the foot of the nation's name
SIZES = 1, 0.8, 0.7                               # as the title's (title.py)
MARGIN = 16                                       # px round it, as round the title
FROM_NAMES = 32                                   # px from its words to a label: nearer, the two read as one text
FIELD = 80, 1968                                  # px: what it may cover, as the title
HREF = '#rm-banner-'


def words(lab):
    text = (lab.get('label') or {}).get('text')
    return ' '.join(text.split()).lower().replace('’', "'") if isinstance(text, str) else ''


def in_the_way(ds, labels, nation):
    """[(name, shape, whether it is a label)] of all that a banner may not cover. Not the banner itself, nor the small name that it takes the place of."""
    ds = [d for d in ds if d.kind != 'labels']
    out = [(f'{what} {n}', g) for what, n, g in Q.obstacles(ds)]
    for d in ds:
        for it in d.items:
            if it.layer == 'context' or Q.FLOOR_LAYER.match(it.layer) or 'rm-s-wood' in it.cls or it.layer in ('water', 'interiors', 'slopes'):
                g = Q._labels_mod().ring_polygon(it) if 'rm-s-wood' in it.cls else it.area if not it.area.is_empty else it.geom
                if nation in ON_SEA and 'rm-f-water' in it.cls:
                    g = but_the_sea(g)
                out.append((it.name, g))
    mine = {it.name for d in ds for it in d.items if is_banner(it)}
    out = [(n, g, False) for n, g in out if n.partition(' ')[2] not in mine]
    for lab in labels:
        lay = Q.label_layout(lab)
        if lay is None or words(lab) == SMALL_NAME[nation]:
            continue
        lead = Q.leader_line(lab, lay)
        out += [(f'the label {lab.get("id")}', g, text) for g, text in ((Q.label_shape(lay), True), (lead, False)) if g is not None]
    return [(n, shapely.make_valid(g), text) for n, g, text in out if not g.is_empty]


def but_the_sea(water):
    """Of a water that goes on past the grid, so the sea, only its shore; any other stays whole."""
    grid = box(Q.FRAME[0], Q.FRAME[0], Q.FRAME[1], Q.FRAME[1])
    return shapely.union_all([g if grid.contains(g) else g.boundary.intersection(grid) for g in shapely.get_parts(shapely.make_valid(water))])


def by_hand(it):
    """Whether an editor placed it, in the map editor."""
    return it.el.get('data-by-hand') == '1'


def is_banner(it):
    return it.tag == 'use' and (it.el.get('href') or it.el.get(Q.XLINK) or '').startswith(HREF)


def heights(size):
    """The tops a banner may have at a size: its words lie between two lines of the grid, 3 px from each (N-05, N-06)."""
    for line in range(Q.ORIGIN, Q.FRAME[1], Q.CELL):
        yield from range(line + 3, int(line + Q.CELL - 3 - WORDS * size) + 1, 4)


def places(nation, blocked, gates):
    """[{size, x, y, width, height, distance}], the best first, all of one size; [] when it is free nowhere."""
    wall = shapely.union_all([g.buffer(MARGIN) for _, g, _ in blocked])
    names = shapely.union_all([g.buffer(FROM_NAMES) for _, g, text in blocked if text])
    shapely.prepare([wall, names])
    for size in SIZES:
        w, h = (v * size for v in SIZE[nation])
        spots = [(x, y) for y in heights(size) if FIELD[0] <= y <= FIELD[1] - h for x in range(FIELD[0], int(FIELD[1] - w) + 1, 8)]
        boxes = shapely.box(*zip(*[(x, y, x + w, y + h) for x, y in spots]))
        lines = shapely.box(*zip(*[(x, y, x + w, y + WORDS * size) for x, y in spots]))
        free = ~shapely.intersects(wall, boxes) & ~shapely.intersects(names, lines)
        far = shapely.distance(shapely.centroid(boxes), shapely.MultiPoint(gates)) if gates else [0] * len(spots)
        found = sorted((round(float(far[i]), 1), *spots[i]) for i in range(len(spots)) if free[i])
        if found:
            return [{'size': size, 'x': x, 'y': y, 'width': round(w, 1), 'height': round(h, 1), 'distance': d} for d, x, y in found]
    return []


def apart(found, n, least=96):
    """The first `n` that are not nearly the same place."""
    out = []
    for f in found:
        if len(out) < n and all(abs(f['x'] - o['x']) + abs(f['y'] - o['y']) >= least for o in out):
            out.append(f)
    return out


def map_of():
    """(zone, the map's number in it), from frame.json; None for what is not known."""
    path = os.path.join(Q.HERE, 'frame.json')
    if not os.path.exists(path):
        return None, None
    with open(path, encoding='utf-8') as fh:
        frame = json.load(fh)
    return frame.get('zone'), frame.get('map_id')


def run(a):
    zone, number = a.zone or map_of()
    nation = a.nation or (MAPS.get(zone) if number is None or ONLY.get(zone, number) == number else None)
    if nation is None:
        text = [f'banner: this map gets none{f" (zone {zone})" if zone else ""}: only the maps that N-16 names have one']
        there = [it.name for d in Q.docs(a) for it in d.items if is_banner(it) and not by_hand(it)]        # an alternate takes its original's over
        return Q.emit(a, [], text + [f'banner: NOT OK: take out {name}' for name in there])
    labels = Q.read_labels(Q.labels_file(a))
    known = {lab.get('id') for lab in labels}
    labels += [e for e in Q.exit_labels(a.labels) if e.get('id') not in known]
    ds = Q.docs(a)
    gates = [tuple(a.at)] if a.at else [tuple(lab['anchor']['map']) for lab in labels if (lab.get('link') or {}).get('zone') in CITIES[nation]
                                        and 'map' in lab.get('anchor', {})]
    blocked = in_the_way(ds, labels, nation)
    text, have = [], [it for d in ds for it in d.items if is_banner(it)]
    for it in have:
        if by_hand(it):
            text.append(f'banner: OK: an editor placed {it.name}: it stays as it is')
            continue
        g = it.geom.envelope
        x0, y0, x1, y1 = g.bounds
        lines = box(x0, y0, x1, y0 + (y1 - y0) * WORDS / SIZE[nation][1])
        hit = sorted({n for n, s, text in blocked if s.distance(g) < MARGIN - 1            # 1: buffer's circles have corners
                      or text and s.distance(lines) < FROM_NAMES - 1})
        hit += ['the edge of the map'] if min(x0, y0) < FIELD[0] or max(x1, y1) > FIELD[1] else []
        text.append(f'banner: NOT OK: {it.name} covers, or is too near to, {", ".join(hit)}' if hit else f'banner: OK: {it.name} covers nothing')
    found = apart(places(nation, blocked, gates), a.n)
    if not found and not any(by_hand(it) for it in have):
        text.append(f'no place is free for the banner of {nation}, at {SIZES[-1]:.0%} neither: leave it out, and say so in report.md')
    elif found and (not have or a.all):
        text.append(f'the banner of {nation}: free places at {found[0]["size"]:.0%} of its size, the nearest to its gates first. `svgq.py add` one to an area:')
        text += [f'  {f["distance"]:6.1f} px  <use id="banner" data-layer="decorations" href="{HREF}{nation}" x="{f["x"]}" y="{f["y"]}" width="{f["width"]:g}" height="{f["height"]:g}"/>' for f in found]
    small = [lab.get('id') for lab in labels if words(lab) == SMALL_NAME[nation]]
    if small and (found or have):
        text.append(f'the banner says the name of the nation: take out the label {", ".join(small)}')
    Q.emit(a, found, text)


def map_key(text):
    zone, _, number = text.partition('/')
    return int(zone), int(number) if number else None


def add_parser(sub, common):
    s = sub.add_parser('banner', parents=[common], help="the nation's banner of this map, and where it may stand (N-16)")
    s.add_argument('nation', nargs='?', choices=sorted(SIZE), help='whose (default: by the map)')
    s.add_argument('--at', type=float, nargs=2, metavar=('X', 'Y'), help='near this point (default: the exits into the city of the nation)')
    s.add_argument('--zone', type=map_key, metavar='ZONE[/MAP]', help='the map (default: from frame.json)')
    s.add_argument('--all', action='store_true', help='also other places for a banner that is there already')
    s.add_argument('-n', type=int, default=4, help='how many places (4)')
    s.add_argument('-l', '--labels', help='the labels.json (default out/labels.json, else labels.json)')
