"""Redraw the eleven machines: one ring (radius 7, open 70 degrees to the arm), three legs 120 degrees apart."""
import re, sys
from math import radians, sin, cos
END = float(sys.argv[1]); MID_BACK = float(sys.argv[2])   # leg ends, px from the middle
R, HALF = 7, 35
# id: middle, direction of the opening (degrees clockwise from east, y down)
M = {'north.east': (1158,576,180), 'north.west': (890,576,0), 'east.south': (1536,1094,270), 'east.north': (1536,826,90),
     'south-east.east': (1414,1536,180), 'south-east.west': (1146,1536,0), 'south-west.east': (902,1536,180),
     'south-west.west': (634,1536,0), 'west.south': (512,1094,270), 'west.north': (512,826,90), 'middle': (1024,1088,90)}
s = open('out/decor.svg').read()
for n, (x, y, a) in M.items():
    p = lambda r, d, t=0: (f'{x + r*cos(radians(a+d)) - t*sin(radians(a+d)):.1f} '
                           f'{y + r*sin(radians(a+d)) + t*cos(radians(a+d)):.1f}')
    o, i, h = R + 1.25, R - 1.25, 1.25   # closed shapes: compose draws an open end on to a wall near it
    d = f'M{p(o, HALF)} A{o} {o} 0 1 1 {p(o, -HALF)} L{p(i, -HALF)} A{i} {i} 0 1 0 {p(i, HALF)} Z'
    for leg in (60, 180, 300):
        e = MID_BACK if n == "middle" and leg == 180 else END
        d += f' M{p(R, leg, -h)} L{p(e, leg, -h)} L{p(e, leg, h)} L{p(R, leg, h)} Z'
    s = re.sub(rf'(id="machine\.{re.escape(n)}"[^>]*)rm-s-building', r'\1rm-f-ink', s)
    s, k = re.subn(rf'(id="machine\.{re.escape(n)}"[^>]* d=")[^"]*"', lambda m: m.group(1) + d + '"', s)
    assert k == 1, n
open('out/decor.svg', 'w').write(s)
