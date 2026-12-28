"""python -m tools.gatherers.moving [ZONE ...] [--list]

Where the moving things of a zone stand: writes moving.generated.json for each door that moving.json names (docs/zone-data.md),
from its box in the game's files. A door is on a map that has drawn floor beside the box, at a height that the box has.
"""
import argparse
import glob
import json
import math
import os
import re

import numpy as np

from tools import zonedata
from tools.mapgen import imgio

from .dat import DEFAULT_ROOT, Client
from .maps import UNITS, record_transform

BESIDE = 2.5                   # yalms from the box to the floor
OVER = 2.0                     # yalms that the floor can be above or below the box
SHARE = 0.05                   # of the ground looked at, how much is such floor


class Floors:
    """The drawn floors of a zone: each heightmap that git has."""

    def __init__(self, zone, repo='.'):
        self.maps = []
        for path in sorted(glob.glob(os.path.join(repo, zonedata.ZONES, str(zone), '*', 'heightmap.L*.json'))):
            folder, name = os.path.split(path[:-len('.json')])
            with open(os.path.join(folder, 'frame.json'), encoding='utf-8') as fh:
                record = argparse.Namespace(**json.load(fh)['record'])
            self.maps.append((int(os.path.basename(folder)), record, imgio.read_height(folder, name)[0]))

    def under(self, box):
        """The numbers of the maps that a box lies on."""
        return sorted({i for i, record, heights in self.maps if self._is_on(record, heights, box)})

    @staticmethod
    def _is_on(record, heights, box):
        k = len(heights) / UNITS                                # pixels in a map unit
        yalm = record.scale / 5 * k
        x, y = (v * k for v in record_transform(record, box.x, box.north))
        wide, high, deep = box.size
        half = wide / 2 + BESIDE, deep / 2 + BESIDE
        far = math.hypot(*half) * yalm
        left, top = max(0, int(x - far)), max(0, int(y - far))
        part = heights[top:max(0, int(y + far) + 1), left:max(0, int(x + far) + 1)]
        down, right = np.indices(part.shape)
        right, down = (right + left - x) / yalm, (down + top - y) / yalm
        cos, sin = math.cos(box.rot_y), math.sin(box.rot_y)     # clockwise, as the map lies with north up
        near = (abs(right * cos + down * sin) <= half[0]) & (abs(down * cos - right * sin) <= half[1])
        floor = abs(part + box.height) <= high / 2 + OVER       # the game's heights count down, those of the map up
        return np.count_nonzero(near & floor) > SHARE * 4 * half[0] * half[1] * yalm ** 2


def boxes(client, zone):
    """{name: box} of the zone's doors (`_`) and lifts (`@`)."""
    return {b.id: b for b in client.rid_boxes(zone) if re.match('[_@]', b.id)}


def entry(box, maps):
    return {'door': box.id, 'maps': maps, 'x': round(box.x, 3), 'y': round(box.north, 3), 'z': round(box.height, 3),
            'turn': round(box.rot_y, 4), 'size': [round(box.size[0], 3), round(box.size[2], 3)]}


def made(client, zone, repo='.'):
    """The entries for what the zone's moving.json names."""
    found, floors, out = boxes(client, zone), Floors(zone, repo), []
    for part in zonedata.read(zone, zonedata.MOVING, repo):
        if 'ship' in part:
            continue                                            # the game says where it is, and its files do not
        name = part['door']
        if name not in found:
            raise SystemExit(f'zone {zone}: the game\'s files have no {name}')
        maps = floors.under(found[name])
        if not maps and 'maps' not in part:
            raise SystemExit(f'zone {zone}: {name} lies on no drawn map. If one shows it, say so with `maps`')
        out.append(entry(found[name], maps))
    return out


def main(argv=None):
    p = argparse.ArgumentParser(prog='python -m tools.gatherers.moving', description=__doc__.split('\n\n')[1])
    p.add_argument('zones', type=int, nargs='*', help='zone ids (default: every zone with a moving.json)')
    p.add_argument('--list', action='store_true', help='print every door and lift of the zones and write nothing')
    p.add_argument('--client', default=DEFAULT_ROOT, help='FINAL FANTASY XI install folder (read-only)')
    p.add_argument('--repo', default='.', help='Remapster repo root (default: current folder)')
    a = p.parse_args(argv)
    client = Client(a.client)
    for zone in a.zones or zonedata.zones(a.repo, (zonedata.MOVING,)):
        if a.list:
            floors = Floors(zone, a.repo)
            print(zone, *(json.dumps(entry(b, floors.under(b))) for b in boxes(client, zone).values()), sep='\n  ')
            continue
        rows, path = made(client, zone, a.repo), zonedata.path(zone, zonedata.GENERATED_MOVING, a.repo)
        if not rows and not os.path.exists(path):
            continue
        with open(path, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(zonedata.text(zonedata.GENERATED_MOVING, zone, rows, generator='tools/gatherers/moving.py',
                                   inputs={'client_tables': client.tables_date}))


if __name__ == '__main__':
    main()
