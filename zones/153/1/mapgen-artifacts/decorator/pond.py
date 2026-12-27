import re,subprocess
from shapely.geometry import Polygon,LineString,MultiLineString
from shapely.ops import unary_union,linemerge
D=open('drawing.svg').read(); O=re.sub(r'<path id="edge[.][^>]*/>\n?','',open('out/decor.svg').read())
def subs(d): return [[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',s)] for s in d.split('M')[1:]]
fl=[]
for m in re.finditer(r'<path id="floor-\d+"[^>]* d="([^"]+)"',D):
    a=Polygon()
    for s in subs(m[1]): a=a.symmetric_difference(Polygon(s).buffer(0))
    fl.append(a)
F=unary_union(fl)
W=unary_union([LineString(s) for m in re.finditer(r'<path id="(?:wall|ledge)-[^"]*"[^>]* d="([^"]+)"',D) for s in subs(m[1])])

def fmt(c,z=False): return 'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in (c[:-1] if z else c))+(' Z' if z else '')
def lines(k): return unary_union([LineString(s) for m in re.finditer(r'<path id="%s-[^"]*"[^>]* d="([^"]+)"'%k,D) for s in subs(m[1])])
WL,LG=lines('wall'),lines('ledge')
from shapely.geometry import Point
from shapely.ops import nearest_points
def snap(g):
    c=list(g.coords)
    for i in (0,-1):
        p=Point(c[i]); q=nearest_points(W,p)[0]
        if .5<p.distance(q)<11: c.insert(0,(q.x,q.y)) if i==0 else c.append((q.x,q.y))
    return c
def curve(c):
    c=[(round(x),round(y)) for x,y in c]
    if len(c)<3: return fmt(c)
    o='M%d,%d'%c[0]
    for i in range(1,len(c)-1):
        e=c[i+1] if i==len(c)-2 else ((c[i][0]+c[i+1][0])/2,(c[i][1]+c[i+1][1])/2)
        o+=' Q%d,%d %g,%g'%(*c[i],*e)
    return o
T0={}
for n,b in (('west','440 570 710 790'),('south','870 960 1095 1220')):
    t=subprocess.run(['./mgpy','measure.py','water',*b.split(),'--minus-floor'],capture_output=True,text=True).stdout
    T0[n]=re.search(r'd="([^"]+)"',t)[1]
for name,area in (('west','west-hall'),('south','south-hall')):
    d=T0[name]
    T=Polygon(max(subs(d),key=len)).buffer(0)
    P=T.buffer(6,join_style=2).difference(F)
    # behind walls: keep only what touches the traced water, clipped at wall lines
    P=P.difference(W.buffer(.05)); P=[g for g in getattr(P,'geoms',[P]) if g.intersection(T).area>60]
    P=unary_union(P).buffer(.1).buffer(-.1)
    print(name,P.geom_type,P.area,T.area)
    fill=P.buffer(3).intersection(F.union(P)).simplify(.8)
    if fill.geom_type!='Polygon': fill=max(fill.geoms,key=lambda g:g.area)
    e=P.boundary.difference(WL.buffer(2)).difference(LG.buffer(7))
    if e.geom_type!='LineString': e=linemerge(e)
    e=[g.simplify(.7) for g in getattr(e,'geoms',[e]) if g.length>14]
    print([round(g.length) for g in e])
    e=[snap(g) for g in e]
    f=' '.join(fmt(list(r.coords),True) for r in [fill.exterior,*[i for i in fill.interiors if Polygon(i).area>20]])
    O=re.sub(r'<path id="water.%s-pool".*?/>'%name,lambda m:'<path id="water.%s-pool" data-layer="water" class="rm-f-pond" fill-rule="evenodd" d="%s"/>\n<path id="edge.%s-pool" data-layer="decorations" class="rm-s-water_edge" d="%s"/>'%(name,f,name,' '.join(curve(g) for g in e)),O,flags=re.S)
open('out/decor.svg','w').write(O)
