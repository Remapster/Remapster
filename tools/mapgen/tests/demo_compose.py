"""python -m tools.mapgen.tests.demo_compose <out.png>: compose --preview of a synthetic town from a hand-made
drawing.svg and decor.svg (terraces split by a wall and joined by stairs the map no longer draws (compose skips the flight), a walkway with the street edge hidden under it, a sloping
square with a sunken yard below it, a door, a building, a tree, a label with a line break and one with a leader), for looking at the shading."""
import os
import shutil
import sys

import numpy as np
from tools.mapgen import compose
from tools.mapgen.bundle import Bundle
from tools.mapgen.tests import test_compose as T

out_png = sys.argv[1]
DRAW = T.HEAD + f'''
<g id="floor-L0">{T.FLOOR}<path class="rm-f-floor_built" d="M220,60 L300,60 L300,180 L220,180 Z"/></g>
<g id="floor-L1"><path id="floor.walkway" class="rm-f-floor_built" d="M60,40 L80,40 L80,100 L60,100 Z"/></g>
<g id="water"><path id="pond" class="rm-f-water_city" d="M150,30 L170,30 L170,40 L150,40 Z"/></g>
<g id="context"/>
<g id="interiors"/>
<g id="buildings"><path id="house" class="rm-m-building rm-f-building" d="M190,90 L210,90 L210,110 L190,110 Z"/></g>
<g id="walls"><path id="wall.out" class="rm-m-wall_built" d="M20,20 L220,20 L220,60 L300,60 L300,180 L220,180 L220,120 L20,120 Z"/>
<path id="wall.mid" class="rm-m-wall_built" d="M120,20 L120,60 M120,80 L120,120"/>
<path id="wall.walkway" class="rm-m-wall_built" d="M60,40 L80,40 M60,100 L80,100"/></g>
<g id="walls-hidden"><path id="hidden.1" class="rm-m-wall_built" d="M70,40 L70,100"/></g>
<g id="doors"><use id="door.1" href="#rm-door" x="196" y="116" width="8" height="8"/></g>
<g id="decorations"><use href="#rm-tree" x="30" y="100" width="6" height="6"/></g>
</svg>
'''
FLIGHT = T.decor('<g id="flight.mid"><path class="rm-m-step" d="M120,60 L120,80 M122,60 L122,80 M124,60 L124,80 '
                 'M126,60 L126,80 M128,60 L128,80"/></g>')


def hfn(x, y):
    h = np.where(x < 120, 0.0, 6.0)
    ramp = (x >= 120) & (x < 130) & (y >= 60) & (y <= 80)
    h = np.where(ramp, (x - 120) * 0.6, h)
    h = np.where(x >= 220, 6.0 - (x - 220) * 0.1, h)          # a sloping square to the east
    h = np.where((x >= 220) & (y >= 140), -4.0, h)             # a sunken yard below it, no wall
    return h
x, y = T.grid_xy()
h = hfn(x, y).astype(np.float32)
inside = (((x >= 20) & (x <= 220) & (y >= 20) & (y <= 120)) | ((x >= 220) & (x <= 300) & (y >= 60) & (y <= 180)))
h[~inside] = np.nan
labels = [{'id': 'sq', 'type': 'place', 'anchor': {'map': [170, 75]}, 'label': {'text': 'Upper\nTerrace'}, 'note': 'test'},
          {'id': 'shop', 'type': 'building', 'anchor': {'map': [200, 100]},
           'label': {'text': 'Shop', 'offset': [60, -60], 'align': 'left'},
           'leader': {'points': [[20, 0]], 'shape': 'elbow', 'start': 'dot'}}]
with T.TempRepo() as repo:
    b0 = Bundle(T.KEY, repo=repo.root)
    b = repo.bundle(DRAW, {0: h, 1: T.walkway()}, decor=FLIGHT, labels=labels,
                    folder=os.path.join(b0.root, 'agent-in', 'out'))
    png = compose.build(b, repo.root, preview=True, png_size=2048)
    print(b.read_json('compose', 'preview.json'))
    shutil.copyfile(png, out_png)
