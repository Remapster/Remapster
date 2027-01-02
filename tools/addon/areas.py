"""python -m tools.addon.areas [ZONE ...]

The areas of a zone whose rooms the addon hides until they can be reached, which is Nyzul Isle: the floor between its doors. Writes
areas.generated.json (docs/zone-data.md) from the finished drawings and the doors in moving.generated.json.
"""
import argparse
import math
import os
import re

import numpy as np
import shapely
from lxml import etree
from shapely.geometry import LineString

from tools import zonedata
from tools.mapgen import svgread

from .rules import PX, UNITS, Atlas, Stop

FLOOR, WALL = re.compile(r'\brm-f-floor'), re.compile(r'\brm-s-wall')
LINE = 1.5                    # half of a wall's line, in px: it parts a room
BESIDE, THICK = 1.0, 1.2      # a door's cut is so many yalms longer at both ends, and at least so thick, as not to leave a gap
LEAST = 60                    # square yalms: what is smaller is a niche behind a line, and no area
SLANT = 4                     # px: the steps of an edge that is neither upright nor level
NEXT_TO = 2 * LINE + 1        # px: only a line is between them
REACH = 5.0                   # how many yalms from a door's middle its areas begin at most
EDGE = 1.0                    # map units beyond the floor that the lines around it take
SHARED = 0.5                  # and so much of a line that parts a room, on both sides of it
MANY_AREAS, MANY_BOXES = 64, 600                # of a map, as many as the addon takes (crates/core/src/pack.rs)


def shapes(path):
    """(the floors, the lines of the walls) of a drawing, in px."""
    root = etree.parse(path, etree.XMLParser(huge_tree=True)).getroot()
    floors, walls = [], []
    for e in root.iter(*(f'{{*}}{t}' for t in svgread.SHAPES)):
        kind, rings = e.get('class', ''), svgread.element_rings(e)
        if FLOOR.search(kind):
            floors.append(svgread.area_of(rings))
        elif WALL.search(kind):
            walls += [LineString([*r, r[0]] if closed else r) for r, closed in rings if len(r) > 1]
    return shapely.union_all(floors), walls


def cut_of(door, scale, at):
    """The ground of a closed door, in px: from wall to wall."""
    long, thick = max(door['size']), min(door['size'])
    turn = door['turn'] + (math.pi / 2 if door['size'][1] > door['size'][0] else 0)
    box = shapely.box(-long / 2 - BESIDE, -max(thick, THICK) / 2, long / 2 + BESIDE, max(thick, THICK) / 2)
    box = shapely.affinity.scale(box, scale, scale, origin=(0, 0))
    return shapely.affinity.translate(shapely.affinity.rotate(box, turn, origin=(0, 0), use_radians=True), *at)


def boxes(inside, xs, ys):
    """[(x, y, right, down)]: the cells between the lines `xs` and `ys` that `inside` marks, put together to few boxes."""
    left, out = inside.copy(), []
    for r, c in np.argwhere(inside):
        if not left[r, c]:
            continue
        wide = len(left[r]) - c if left[r, c:].all() else int(left[r, c:].argmin())
        rows = left[r:, c:c + wide].all(axis=1)
        high = len(rows) if rows.all() else int(rows.argmin())
        left[r:r + high, c:c + wide] = False
        out.append((xs[c], ys[r], xs[c + wide], ys[r + high]))
    return out


def lines_of(*grounds):
    """The places across and down where an edge of these begins or ends. One that lies askew has steps."""
    found = [set(), set()]
    for ground in grounds:
        for part in shapely.get_parts(shapely.get_rings(shapely.get_parts(ground))):
            points = shapely.get_coordinates(shapely.simplify(part, 0.01))
            for a, b in zip(points, points[1:]):
                askew = (abs(a - b) > 0.02).all()
                steps = int(abs(a - b).max() / SLANT) + 1 if askew else 1
                for share in np.linspace(0, 1, steps + 1):
                    for n in (0, 1):
                        found[n].add(round(float(a[n] + (b[n] - a[n]) * share), 1))
    return tuple(np.array(sorted(f)) for f in found)


def within(ground, xs, ys):
    """Which cells between the lines have their middle in there."""
    middle = np.meshgrid((xs[1:] + xs[:-1]) / 2, (ys[1:] + ys[:-1]) / 2)
    return shapely.contains_xy(ground, *middle)


def with_scenery(parts, cuts):
    """Ground that no door leads to, such as a balcony, goes with the area that it lies at, as a box: nobody gets there, and it must not
    show without its room."""
    led = [p for p in parts if any(p.distance(c) < 1 for c in cuts)]
    beside = {n: [] for n in range(len(led))}
    left = [p for p in parts if not any(p is q for q in led)]
    while left and led:
        far, k, n = min((p.distance(shapely.union_all([q, *beside[n]])), k, n) for k, p in enumerate(left) for n, q in enumerate(led))
        if far > NEXT_TO:
            return led + left
        beside[n].append(left.pop(k))
    others = [shapely.union_all([q for j, q in enumerate(led) if j != n]) for n in beside]
    return [p.union(shapely.box(*shapely.union_all(b).bounds) - o) if b else p for p, b, o in zip(led, beside.values(), others)]


def of_map(m, doors):
    """The entries of a map: its areas from the top left on, each with its doors and its floor as boxes. None without a door."""
    if not doors:
        return []
    floor, walls = shapes(os.path.join(m.folder, 'drawing.svg'))
    scale = m.frame.scale * PX
    at = {d['door']: [PX * v for v in m.frame.units(d['x'], d['y'])] for d in doors}
    cuts = {d['door']: cut_of(d, scale, at[d['door']]) for d in doors}
    shut = shapely.union_all(list(cuts.values()))
    parts = shapely.get_parts(floor - shut - shapely.union_all([shapely.buffer(w, LINE, cap_style='square', join_style='mitre') for w in walls]))
    parts = [p for p in parts if p.area > LEAST * scale ** 2]
    # The half of the line that was cut off comes back
    parts = [p.buffer(LINE, join_style='mitre').intersection(floor) - shut for p in parts]
    parts = with_scenery(parts, [cuts[d['door']] for d in doors])
    parts.sort(key=lambda p: (round(p.bounds[1]), round(p.bounds[0])))
    joins = {}
    for door, cut in cuts.items():
        near = [n for n, p in enumerate(parts) if p.distance(cut) < 1 and p.distance(shapely.Point(at[door])) < REACH * scale]
        if len(near) not in (1, 2):                             # one: there is another way around it
            raise Stop(f'{m.key}: the door {door} has {len(near)} areas beside it')
        joins[door] = near
    out = []
    for n, part in enumerate(parts):
        xs, ys = lines_of(part)
        rooms = []
        for x, y, right, down in boxes(within(part, xs, ys), xs, ys):
            (west, north), (east, south) = m.frame.world(x / PX, y / PX), m.frame.world(right / PX, down / PX)
            rooms.append([round(v, 2) + 0.0 for v in (west, south, east, north)])
        out.append({'map': m.id, 'area': n + 1, 'doors': sorted(d for d, j in joins.items() if n in j), 'rooms': rooms})
    return out


def made(atlas, zone):
    doors = zonedata.read(zone, zonedata.GENERATED_MOVING, atlas.repo)
    maps = [m for _, m in sorted((m.id, m) for m in atlas.maps.values() if m.zone == zone and m.frame and not m.home)]
    return [e for m in maps for e in of_map(m, [d for d in doors if m.id in d['maps'] and not d['door'].startswith('@')])]


def text(atlas, zone):
    return zonedata.text(zonedata.GENERATED_AREAS, zone, made(atlas, zone), generator='tools/addon/areas.py')


def for_map(atlas, m):
    """What the addon gets of a map, None when its zone hides nothing: how many areas there are, the whole sheet as boxes, each with the
    areas that it belongs to, and the areas that each door joins. A line between two areas belongs to both, and what lies beyond all
    floors to none. In map units."""
    areas = [a for a in zonedata.read(m.zone, zonedata.GENERATED_AREAS, atlas.repo) if a['map'] == m.id]
    if not areas:
        return None
    at = {d['door']: m.frame.units(d['x'], d['y']) for d in zonedata.read(m.zone, zonedata.GENERATED_MOVING, atlas.repo)}
    floors = []
    for area in areas:
        corners = [(*m.frame.units(w, n), *m.frame.units(e, s)) for w, s, e, n in area['rooms']]
        floors.append(shapely.union_all([shapely.box(*c) for c in corners]))
    sheet, every = shapely.box(0, 0, UNITS, UNITS), shapely.union_all(floors)
    around = [f.buffer(EDGE, join_style='mitre').intersection(sheet) for f in floors]
    near = [f.buffer(SHARED, join_style='mitre') for f in floors]
    near = [f.union(a.intersection(every)) for f, a in zip(floors, near)]
    xs, ys = lines_of(sheet, *near, *around)
    of = np.zeros((len(ys) - 1, len(xs) - 1), np.uint64)
    for n, wide in enumerate(around):
        beyond = within(wide, xs, ys) & ~within(every, xs, ys)
        of |= (within(near[n], xs, ys) | beyond).astype(np.uint64) << np.uint64(n)
    parts = [{'of': [n for n in range(len(areas)) if int(mask) >> n & 1],
              'boxes': [[round(float(v), 2) for v in (x, y, right - x, down - y)] for x, y, right, down in boxes(of == mask, xs, ys)]}
             for mask in np.unique(of)]
    joins = {}
    for n, area in enumerate(areas):
        for door in area['doors']:
            joins.setdefault(door, []).append(n)
    if wrong := [d for d, j in joins.items() if len(j) > 2 or d not in at]:
        raise Stop(f'{m.key}: areas.generated.json does not go with {wrong[0]} of moving.generated.json: run `python -m tools.addon.areas {m.zone}`')
    if len(areas) > MANY_AREAS or sum(len(p['boxes']) for p in parts) > MANY_BOXES:
        raise Stop(f'{m.key}: more areas, or more boxes in them, than the addon takes')
    return {'count': len(areas), 'parts': parts,
            'doors': [{'door': d, 'at': [round(v, 2) for v in at[d]], 'joins': [j[0], j[-1]]} for d, j in sorted(joins.items())]}


def main(argv=None):
    p = argparse.ArgumentParser(prog='python -m tools.addon.areas', description=__doc__.split('\n\n')[1])
    p.add_argument('zones', type=int, nargs='*', help='zone ids (default: every zone with an areas.generated.json)')
    p.add_argument('--repo', default='.', help='Remapster repo root (default: current folder)')
    a = p.parse_args(argv)
    atlas = Atlas(a.repo)
    for zone in a.zones or zonedata.zones(a.repo, (zonedata.GENERATED_AREAS,)):
        said = text(atlas, zone)
        with open(zonedata.path(zone, zonedata.GENERATED_AREAS, a.repo), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(said)


if __name__ == '__main__':
    main()
