"""Shared test fixtures: a synthetic map with a street and a crossbar over it (make_map: s = 1, a map unit is a
yalm; the street x 10..110, y 10..50 on level 0, the crossbar x 50..54, y 5..55 five yalm above it, an exit on the east
end, a door in the south edge, a home point); and the decorator's sandbox on the synthetic street of test_sandbox (a
room, a planter nobody walks, the way past the exit, an approved drawing and a draw note), its decor.svg and labels."""
import json
import os
import shutil
import unittest

import numpy as np
from shapely.geometry import Point, box

from tools.mapgen import bundle, imgio, sandbox
from tools.mapgen import layout as LY
from tools.mapgen.bundle import feature
from tools.mapgen.tests import soup
from tools.mapgen.tests import test_compose as TC
from tools.mapgen.tests import test_sandbox as TS

STREET_BOX = (10, 10, 110, 50)
CROSS_BOX = (50, 5, 54, 55)


def poly_d(x0, y0, x1, y1):
    return f'M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z'


GRID = 1024


def heights(b, level, *parts, name=None):
    """A level height map (or, with name, a layer's) holding each (box, yalm or f(u, v)) on NaN, later ones on top."""
    v, u = (np.mgrid[0:GRID, 0:GRID] + 0.5) * 512 / GRID
    h = np.full((GRID, GRID), np.nan, np.float32)
    for (x0, y0, x1, y1), z in parts:
        m = (u >= x0) & (u <= x1) & (v >= y0) & (v <= y1)
        h[m] = z(u, v)[m] if callable(z) else z
    imgio.write_height(b.extract if name else b.zone, f'heightmap.{name or f"L{level}"}', h, {'level': level})


def make_map(root):
    b = bundle.Bundle('900', repo=root)
    fr = soup.frame()
    fr['record'] = {'scale': 5, 'off_x': 0, 'off_y': -512, 'file_id': 0}
    b.write_json(fr, 'frame.json')
    b.write_features([bundle.feature('walkable.0.a', 'walkable', box(*STREET_BOX), level=0, piece=0),
                      bundle.feature('walkable.1.a', 'walkable', box(*CROSS_BOX), level=1, piece=0)],
                     'geometry', 'walkable.geojson')
    b.write_features([bundle.feature('zone_line.z1', 'zone_line', box(108, 25, 112, 35), dest_zone=2, rid='z1', dir=[1, 0]),
                      bundle.feature('door.d1', 'door', box(29, 49.8, 31, 50.2), rid='d1',
                                     size=[2.0, 3.0, 0.4], world=[0.0, 0.0, 1.5]),
                      bundle.feature('marker.hand.homepoint_1.0', 'marker', Point(20, 20), marker='homepoint_1')],
                     'geometry', 'features.geojson')
    heights(b, 0, (STREET_BOX, 0.0))
    heights(b, 1, (CROSS_BOX, 5.0))
    return b


HAVE_RSVG = shutil.which('rsvg-convert') is not None
ROOM = 'M150,40 L200,40 L200,100 L150,100 Z'
DRAWING = TS.DRAWING.replace('<g id="walls">', f'<g id="interiors"><path id="room.5" class="rm-m-detail" d="{ROOM}"/>'
                             '</g>\n<g id="walls">').replace('</svg>', '<g id="decorations"/>\n</svg>')
DECOR = TC.HEAD + '''
<g id="landmarks"><rect id="fountain" class="rm-f-water_city rm-m-water_edge" x="90" y="60" width="10" height="10"/></g>
<g id="decorations">
<rect id="planter" class="rm-m-decoration" x="60" y="50" width="10" height="10"/>
<path id="counter" class="rm-m-detail" d="M185,50 L185,90"/>
</g>
</svg>
'''


def treads(xs, y0=30, y1=50):
    """rm-m-step lines across the street at each x, from y0 to y1."""
    return '<path class="rm-m-step" d="' + ' '.join(f'M{x},{y0} L{x},{y1}' for x in xs) + '"/>'


# What an older decor.svg also held over the street's climb (x 110 to 130): the map draws no stairs and no door
# symbols now (2026-12-19), so compose skips these groups.
OLD_DECOR = DECOR.replace('</svg>', f'''<g id="stairs">
<g id="flight.east"><desc>treads seen as straight lines in the texture map</desc>{treads(range(112, 130, 2))}</g>
</g>
<g id="doors"><use id="door.east" href="#rm-door" x="217" y="68.75" width="6" height="2.5"/></g>
</svg>''')
SHOP = {'id': 'shop', 'type': 'building', 'anchor': {'map': [175, 70]}, 'room': 5,
        'label': {'text': 'Shop', 'offset': [0, 30]}, 'leader': {'points': [[0, 10]]}, 'note': 'gamemap: printed at (175, 95)'}
STREET = {'id': 'street', 'type': 'place', 'anchor': {'map': [60, 30]}, 'label': {'text': 'Street'},
          'note': 'brief: the street'}


def piece(fid, geom, **kw):
    props = dict(level=0, h=[0, 1], area_yalm2=geom.area, layers=['ground'], source='main',
                 reason='not reached: raised, blocked or closed off', context=False, water=False, walkable=False)
    props.update(kw)
    return feature(fid, 'floor', geom, **props)


def write_json(path, doc):
    with open(path, 'w') as fh:
        json.dump(doc, fh)


class Decorator(unittest.TestCase):
    """A street with a room (sub-area 5), a planter nobody walks, the way past the exit, an approved drawing and a
    draw note; the decorator's sandbox built from it. The street climbs east from x 110 to 130 map units."""

    def setUp(self):
        self.repo = TC.TempRepo().__enter__()
        self.repo.code()
        self.b = b = TS.make_map(self.repo)
        imgio.write_height(b.zone, 'heightmap.L0', TC.street(lambda x, y: np.clip((x - 110) * 0.3, 0, 6)), {'level': 0})
        b.write_features([feature('walkable.0.a', 'walkable', box(20, 20, 220, 120), level=0, piece=0, h=[0, 6]),
                          feature('interior.5', 'interior', box(150, 40, 200, 100), level=0, sub_area=5, h=[0, 0])],
                         'geometry', 'walkable.geojson')
        os.makedirs(b.extract)
        bundle.write_geojson(os.path.join(b.extract, 'floor.geojson'), [
            piece('floor.0.planter', box(60, 50, 70, 60)),
            piece('floor.0.way', box(10, 62, 17, 78), context=True,
                  reason='past an exit: the way on beyond the zone line')])
        with open(os.path.join(b.zone, 'drawing.svg'), 'w') as fh:
            fh.write(DRAWING)
        self.approve()
        write_json(os.path.join(b.zone, 'decorator.feedback.json'), {
            'format': 'remapster-feedback/1', 'role': 'decorator', 'remarks': [
                {'id': 'counter-note', 'by': 'owner', 'at': '2026-12-15', 'kind': 'draw', 'text': 'a counter',
                 'applies_to': {'sub_area': 5, 'box': [180, 50, 195, 90]}}]})
        self.folder = sandbox.build(b, self.repo.root, pin=False, role='decorator')

    def tearDown(self):
        sandbox._unlock(self.repo.root)
        self.repo.__exit__()

    def approve(self, blob=None):
        write_json(os.path.join(self.b.zone, 'cartographer.status.json'), {
            'format': 'remapster-status/2', 'role': 'cartographer', 'state': 'approved',
            'approvals': [{'by': 'owner', 'at': '2026-12-15', 'what': 'test', 'commit': 'x',
                           'outputs': {'drawing.svg': blob or sandbox.git_blob(os.path.join(self.b.zone,
                                                                                         'drawing.svg'))}}]})

    def path(self, *p):
        return os.path.join(self.folder, *p)

    def write(self, decor=DECOR, labels=(SHOP, STREET), px=False):
        """The outputs, in map units as the cases here give them (the checks read both), or as an agent does, in px."""
        doc = {'labels': list(labels)}
        if px:
            decor, doc = LY.to_px(decor, 'decor', ''), LY.px_labels(json.dumps(doc))
        with open(self.path('out', 'decor.svg'), 'w') as fh:
            fh.write(decor)
        write_json(self.path('out', 'labels.json'), doc)
