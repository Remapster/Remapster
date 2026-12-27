"""Writes the shapes into out/decor.svg, from the file as it was given."""
import re, math, random
ring = lambda x, y, r, s: None
def rock(x, y, r, seed):
    # a pillar of rock: a plain round line through 6 slightly uneven points (Catmull-Rom as cubic curves)
    rnd = random.Random(seed); n = 6; p = []
    for i in range(n):
        t = 2*math.pi*(i+0.25*rnd.random())/n; q = r*(0.94+0.12*rnd.random())
        p.append((x+q*math.cos(t), y+q*math.sin(t)))
    d = f'M{p[0][0]:.0f},{p[0][1]:.0f}'
    p = [(round(u), round(v)) for u, v in p]
    for i in range(n):
        o, u, v, w = p[i-1], p[i], p[(i+1) % n], p[(i+2) % n]
        d += f' C{u[0]+(v[0]-o[0])/5:.1f},{u[1]+(v[1]-o[1])/5:.1f} {v[0]-(w[0]-u[0])/5:.1f},{v[1]-(w[1]-u[1])/5:.1f} {v[0]},{v[1]}'
    return d + ' Z'
S = {}
def add(area, xml): S.setdefault(area, []).append(xml)
for i, area, x, y in [('north-west','north-west',704,864), ('south','south-hall',768,1312), ('east','east',1280,1056)]:
    add(area, f'<circle id="machine-{i}" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="{x}" cy="{y}" r="7"/>')
PILLARS = [(1,'north-west',584,860,10),(2,'north-rings',839,842,10),(3,'centre',835,1048,10),(4,'centre',863,1088,9),
           (5,'east',1130,1035,9),(6,'east',1194,1012,9),(7,'east',1237,971,8),(8,'east',1445,1022,12)]
for n, area, x, y, r in PILLARS:
    add(area, f'<path id="pillar-{n}" data-layer="landmarks" data-unreached="1" class="rm-f-paper rm-s-building" d="{rock(x,y,r,n)}"/>')
ARROWS = [('mine-shaft','east',1248,864,180),('east-walk','east',1216,1153,90),('deck','centre',912,1135,0),
          ('north-walk','east',1218,959,262),('deck-ledge','centre',885,1046,280)]
K = 1
BACK = {'deck': 12, 'north-walk': 12}   # px back along the arrow, so that its head lies on the lower floor
for i, area, x, y, a in ARROWS:
    t = f' transform="rotate({a} {x} {y})"' if a else ''
    add(area, f'<use id="one-way-{i}" data-layer="decorations" href="#rm-one-way" x="{x-44*K-BACK.get(i,0):g}" y="{y-21*K:g}" width="{112*K:g}" height="{40*K:g}"{t}/>')
t = open('decor.svg').read()
for area, xs in S.items():
    t, n = re.subn(rf'(<g id="{area}"[^>]*>\n)', lambda m: m[1] + '\n'.join(xs) + '\n', t); assert n == 1, area
open('out/decor.svg','w').write(t)
