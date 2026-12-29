import re
d=open('drawing.svg').read()
P=lambda i:re.search(r'id="wall-%d"[^>]* d="M([^"]*)"'%i,d).group(1).replace(' L',' ').split()
def L(*a): return ' '.join('L'+p if ',' in p else p for p in a)
w4,w5,w6,w7,w8=map(P,(4,5,6,7,8))
nw=['0,753']+w4+['0,60','0,0','2048,0','2048,60']+w6+['0,1306','0,1048']+w5+['0,915']
se=w7+['2048,770','2048,2048','560,2048']
def path(p,hole=None):
    from shapely.geometry import Polygon
    f=lambda q:Polygon([tuple(map(float,a.split(','))) for a in q if a!='Z']).buffer(0)
    g=f(p)
    if hole: g=g.difference(f(hole))
    print(g.geom_type,g.area)
    gs=[a for a in getattr(g,'geoms',[g]) if a.area>50]
    return ' '.join('M'+' L'.join(f'{round(x)},{round(y)}' for x,y in list(r.coords)[:-1])+' Z' for a in gs for r in [a.exterior,*a.interiors])
g={}
def add(a,s): g.setdefault(a,[]).append(s)
add('coast',f'<path id="water.sicklemoon" class="rm-f-water" data-layer="water" d="{path(nw)}"/>')
add('coast',f'<path id="water.niuhe" class="rm-f-water" data-layer="water" fill-rule="evenodd" d="{path(se,w8)}"/>')
fl=re.search(r'id="floor-1"[^>]* d="([^"]*)"',d).group(1).split('M')[1:]
from shapely.geometry import Polygon as PG, Point as PT
for i,(a,x,y) in {'pond.north':('eastern-woods',1199,908),'pond.east':('eastern-woods',1263,1011),'pond.south':('southern-woods',979,1392),'pond.southwest':('southern-woods',881,1427)}.items():
    h=[q for q in fl if (lambda g:g.contains(PT(x,y)) and g.area<900)(PG([tuple(map(float,t.split(','))) for t in re.findall(r'[\d.]+,[\d.]+',q)]))]
    assert len(h)==1,(i,len(h))
    add(a,f'<path id="{i}" class="rm-f-pond rm-s-water_edge" data-layer="water" d="M{h[0].strip()}"/>')
# the watchtowers upright, as on the game map; the two western ones carry a pole
for a,x,y,pole in(('giwahb-watchtower',784,591,1),('ghuluf-watchtower',432,1010,1),('eastern-watchtower',1616,944,0)):
    n=a.split('-')[0]
    m=lambda t:re.sub(r'(-?\d+),(-?\d+)',lambda k:f'{x+int(k[1])},{y+int(k[2])}',t)
    if pole: add(a,f'<path id="tower.{n}.pole" class="rm-s-building" data-layer="landmarks" d="{m("M0,-19 L0,-25 M-6,-23 L6,-23")}"/>')
    add(a,f'<path id="tower.{n}" class="rm-f-paper rm-s-building" data-layer="landmarks" d="{m("M-14,15 L-16,5 L-13,-3 L-13,-8 L-9,-8 Q-9,-19 0,-19 Q9,-19 9,-8 L13,-8 L13,-3 L16,5 L14,15 Z")}"/>')
    add(a,f'<path id="tower.{n}.lines" class="rm-s-decoration" data-layer="landmarks" d="{m("M-5,15 L-5,7 Q-5,1 0,1 Q5,1 5,7 L5,15 M-13,-3 L13,-3")}"/>')
# Judenah: the game map's figure, foot at the true place
x,b=1402,1216
q=lambda *p:'M'+' L'.join(f'{x+u},{b+v}' for u,v in p)
add('judenah',f'<path id="tower.judenah" class="rm-f-paper rm-s-building" data-layer="landmarks" d="{q((-11,-13),(-5,-13),(-3,-29),(-3,-32),(0,-39),(3,-32),(3,-29),(5,-13),(11,-13),(10,-4),(5,0),(-5,0),(-10,-4))} Z"/>')
add('judenah',f'<path id="tower.judenah.lines" class="rm-s-decoration" data-layer="landmarks" d="{q((-7,-29),(7,-29))} {q((-11,-13),(0,-8),(11,-13))} {q((0,-8),(0,0))}"/>')
import json,os
for k,p in {'z1fg':[(742,1282),(764,1262.5),(797,1262.5)],'z1fe':[(706,1283),(706,1197)],'z1fi':[(672,1299),(611,1294.5)],'z1f6':[(742,1350),(798,1423.5)]}.items():
    q=p[-1]
    add('central-woods',f'<path id="leader.{k}" class="rm-s-leader" data-layer="decorations" d="M{" L".join(f"{u},{v}" for u,v in p)}"/>')
    add('central-woods',f'<circle id="leader.{k}.dot" class="rm-f-label" data-layer="decorations" cx="{q[0]}" cy="{q[1]}" r="3"/>')
if os.path.exists('scratch/hills.json'):
    for a,s in json.load(open('scratch/hills.json')): add(a,s)
o=open('decor.svg').read()
o=re.sub(r'(<g id="[^"]*"[^>]*>\n).*?(</g>)',r'\1\2',o,flags=re.S)
for a,s in g.items():
    o,n=re.subn(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m.group(1)+'\n'.join(s)+'\n',o); assert n==1,a
open('out/decor.svg','w').write(o)
