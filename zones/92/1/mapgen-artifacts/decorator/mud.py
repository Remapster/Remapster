# The green of the mud: the cartographer's floor of the sunken ways, 2 px inside the banks, less bridges and ramps.
import re
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
t=open('drawing.svg').read()
def rings(i):
    d=re.search(r'<path id="%s"[^>]* d="([^"]*)"'%i,t)[1]
    return [[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',s)] for s in d.split('Z') if s.strip()]
def poly(i):
    r=[Polygon(x).buffer(0) for x in rings(i)]
    a=r[0]
    for h in r[1:]: a=a.difference(h)
    return a
def quad(a,b):
    p=rings(a)[0]+rings(b)[0]
    return Polygon(p).convex_hull
bridges=[quad('wall-%d'%k,'wall-%d'%(k+1)) for k in range(9,25,2)]+[poly('floor-%d'%k) for k in range(22,30)]
ramps=[Polygon(p) for p in (
 [(1299,871),(1305,865),(1309,869),(1304,876),(1296,884),(1291,879)],
 [(1234,935),(1241,929),(1245,933),(1240,940),(1233,947),(1227,942)],
 [(1377,935),(1381,931),(1388,937),(1395,944),(1391,949),(1383,941)],
 [(668,1244),(672,1239),(667,1234),(661,1228),(655,1231),(662,1238)])]
cut=unary_union([b.buffer(2,join_style=2) for b in bridges]+ramps)
inn=lambda g:g.buffer(-2,join_style=2,mitre_limit=2)
parts={'north-west-ways':unary_union([poly('floor-8'),poly('floor-13'),box(570,850,576,877)]),
 'south-west-basin':poly('floor-10'),'east-ways':poly('floor-9')}
def ring(r):
    pts=[]
    for x,y in r.coords[:-1]:
        p=(round(x),round(y))
        if not pts or p!=pts[-1]: pts.append(p)
    if pts[0]==pts[-1]: pts.pop()
    return 'M'+' L'.join('%d,%d'%p for p in pts)+' Z'
svg=open('out/decor.svg').read()
for area,g in parts.items():
    g=inn(g.buffer(0.01)).difference(cut)
    if area=='north-west-ways': g=g.intersection(box(592,0,2048,2048))
    ps=[p for p in getattr(g,'geoms',[g]) if p.area>12]
    ds=[]
    for p in ps:
        p=p.simplify(0.4)
        print(area,round(p.area),[round(v) for v in p.bounds],len(p.interiors))
        ds+=[ring(p.exterior)]+[ring(h) for h in p.interiors]
    el='<path id="mud.%s" data-layer="decorations" class="rm-f-pond" fill-rule="evenodd" d="%s"/>\n'%(area,' '.join(ds))
    svg=re.sub(r'<path id="mud\.%s".*?/>\n'%area,'',svg)
    svg=re.sub(r'(<g id="%s"[^>]*>\n)'%area,lambda m:m[1]+el,svg)
open('out/decor.svg','w').write(svg)
