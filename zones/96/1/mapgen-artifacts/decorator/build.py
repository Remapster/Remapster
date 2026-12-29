# Writes the r0 decor: sea, towers, gatehouse, drops, hills. Run once from the clean out/decor.svg.
import re, math, subprocess
from shapely.geometry import Polygon, LineString, box, Point
from shapely.ops import unary_union
src = open('drawing.svg').read()
P = {}
for m in re.finditer(r'<path ([^>]*)/>', src):
    a = dict(re.findall(r'([\w-]+)="([^"]*)"', m[1]))
    pts = [tuple(map(float, p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+', a['d'])]
    P[a['id']] = (a, pts)
c = lambda i: P[i][1]
sea = ([(740,0),(728,240),(712,400)] + c('wall-66') + [(747,638),(750,648),(744,657),(747,673)] + c('wall-67')
       + [(621,866),(615,884)] + c('wall-68') + [(462,1468),(462,1477),(457,1489),(462,1502)] + c('wall-69')
       + [(100,1590),(0,1640),(0,0)])
d = lambda pts: 'M' + ' L'.join(f'{x:g},{y:g}' for x, y in pts) + ' Z'
out = {'coast': [f'<path id="water.sea" data-layer="water" class="rm-f-water" d="{d(sea)}"/>']}
# towers across the west valley and their wall walks
T = [(628,1080),(619,1104),(631,1127)]
w = []
for i in (0, 1):
    (x0,y0),(x1,y1) = T[i],T[i+1]; L = math.hypot(x1-x0,y1-y0); nx,ny = -(y1-y0)/L*2.5,(x1-x0)/L*2.5
    q = [(round(x0+nx,1),round(y0+ny,1)),(round(x1+nx,1),round(y1+ny,1)),(round(x1-nx,1),round(y1-ny,1)),(round(x0-nx,1),round(y0-ny,1))]
    w.append(f'<path id="valley-walk-{i+1}" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{d(q)}"/>')
for i,(x,y) in enumerate(T):
    w.append(f'<circle id="valley-tower-{i+1}" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="{x}" cy="{y}" r="6"/>')
out['west-valley'] = w
out['east-canyon'] = ['<path id="gatehouse" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1331,1000 L1340,1000 L1340,1010 L1331,1010 Z"/>', '<circle id="gatehouse-tower-1" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1337" cy="999" r="4"/>', '<circle id="gatehouse-tower-2" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1337" cy="1011" r="4"/>']
def arrow(i, x, y, rot=0):
    t = f' transform="rotate({rot} {x} {y})"' if rot else ''
    return f'<use id="{i}" data-layer="decorations" href="#rm-one-way" x="{x-28.6:g}" y="{y-13.65:g}" width="72.8" height="26"{t}/>'
out['main-canyons'] = [arrow('drop-north-yard',953,991,-5), arrow('drop-south-yard',926,1304,94)]
out['east-valley'] = [arrow('drop-east-ledge',1498,1150)]
# hills where the game map draws its hill strokes
H = [tuple(map(int,s.split(','))) for s in open('scratch/hills.txt').read().split()]
obs = []
for a, pts in P.values():
    if a['class'].startswith('rm-f') and len(pts) > 2: obs.append(Polygon(pts).buffer(0))
    elif len(pts) > 1: obs.append(LineString(pts))
obs = unary_union([unary_union(obs).buffer(4), Polygon(sea).buffer(4), unary_union([Point(p).buffer(9) for p in T]),
                   box(1326,992,1342,1018), box(1120,440,1300,570), box(1150,650,1320,730), box(1124,835,1486,934)])
tri = lambda x,y: Polygon([(x-16,y+11),(x-8,y-6),(x-1,y-18),(x+6,y-6),(x+16,y+11)])
kept, lost = [], []
for x,y in H:
    ok = None
    for r in range(0, 25, 2):
        for k in range(16 if r else 1):
            X,Y = round(x+r*math.cos(k*math.pi/8)), round(y+r*math.sin(k*math.pi/8))
            t = tri(X,Y)
            if t.intersects(obs) or any(abs(X-u)<27 and abs(Y-v)<28 for u,v in kept): continue
            ok = (X,Y); break
        if ok: break
    if ok: kept.append(ok)
    else: lost.append((x,y))
hs = []
for i,(X,Y) in enumerate(sorted(kept, key=lambda p:(p[1],p[0]))):
    s = (1,.94,1.06,.92,1.08)[i*3%5]; W,Hh = 36*s,34*s; bx,by = X,Y+13
    m = f' transform="translate({2*bx} 0) scale(-1 1)"' if i%3==1 else ''
    hs.append(f'<use id="hill-{i+1}" data-layer="decorations" href="#rm-hill" x="{bx-18*s:g}" y="{by-32*s:g}" width="{W:g}" height="{Hh:g}"{m}/>')
out['coast'] += []
out['main-canyons'] += hs
subprocess.run(['git','checkout','HEAD','--','out/decor.svg'], check=True) if False else None
t = open('decor.svg').read()
for a, els in out.items():
    t = re.sub(rf'(<g id="{a}"[^>]*>\n)', lambda m: m[1] + '\n'.join(els) + '\n', t)
open('out/decor.svg','w').write(t)
print(len(kept),'hills; no room for', lost)
