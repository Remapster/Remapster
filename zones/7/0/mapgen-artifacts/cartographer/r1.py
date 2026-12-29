import re,shapely
from shapely.geometry import *
from shapely.ops import unary_union
p='out/drawing.svg';s=open(p).read()
def tag(i): return re.search(rf'<path id="{re.escape(i)}"[^>]*/>',s)[0]
def rings(d): return [[tuple(map(float,a.split(','))) for a in re.findall(r'-?[\d.]+,-?[\d.]+',z)] for z in d.split('M')[1:]]
def poly(i):
    r=rings(re.search(r' d="([^"]+)"',tag(i))[1]);return Polygon(r[0],r[1:])
n=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.')
def d(g): return ' '.join('M'+' L'.join(f'{n(x)},{n(y)}' for x,y in r.coords[:-1])+' Z' for r in[g.exterior,*g.interiors])
def setd(i,g):
    global s;t=tag(i);s=s.replace(t,re.sub(r' d="[^"]+"',f' d="{d(g)}"',t))
new=[]
for a,b,br in(('wall-525','wall-530',[(1385,994),(1383,1000),(1384,1002),(1388,1002),(1389,997)]),('wall-568','wall-584',[(1221,1037),(1218,1040),(1218,1045),(1220,1047),(1225,1047),(1225,1039)])):
    u=unary_union([poly(a),poly(b),Polygon(br)]);u=Polygon(u.exterior,[r for r in u.interiors if Polygon(r).area>2]);assert not u.interiors
    u=shapely.set_precision(u,1);assert u.geom_type=='Polygon' and not u.interiors
    s=s.replace(tag(b)+'\n','');setd(a,u);new.append(u)
rock=Polygon([(1432,1113),(1437,1115),(1439,1116),(1438,1118),(1436,1118),(1432,1115)]);old=poly('wall-516');setd('wall-516',rock)
for m in re.findall(r'<path id="(floor-2\d\d)"',s):
    g=poly(m)
    if not g.intersects(box(1200,1000,1445,1130)): continue
    # the rock's old hole becomes floor again, the new shapes are cut out
    h=g.union(old.buffer(.3)) if g.buffer(1).contains(old.representative_point()) or any(Polygon(r).intersects(old) for r in g.interiors) else g
    h=shapely.set_precision(h.difference(unary_union(new+[rock])),.1)
    ps=sorted((q for q in getattr(h,'geoms',[h]) if q.geom_type=='Polygon'),key=lambda q:-q.area);print(m,round(g.area),[round(q.area,1) for q in ps])
    setd(m,ps[0])
    for j,q in enumerate(ps[1:]):
        if q.area>=8:
            t=tag(m);k=f'floor-{280+j}';s=s.replace(t,t+'\n'+re.sub(r' d="[^"]+"',f' d="{d(q)}"',t).replace(f'id="{m}"',f'id="{k}"'));print('new',k)
open(p,'w').write(s)
