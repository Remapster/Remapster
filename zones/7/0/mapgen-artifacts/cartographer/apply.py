# writes the new Tor, F008 and F009 into out/drawing.svg; every other shape stays as it is
import sys,re;sys.path[:0]=['.','scratch']
import shapely
from shapely.geometry import *
from shapely.ops import unary_union
s=open('scratch/prev.svg').read()
rings=lambda d:[[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',z)] for z in d.split('M')[1:]]
tag=lambda i:re.search(rf'<path id="{re.escape(i)}"[^>]*/>',s)[0]
poly=lambda i:(lambda r:Polygon(r[0],[q for q in r[1:] if len(q)>2]))(rings(re.search(r' d="([^"]+)"',tag(i))[1]))
polys=lambda G:[p for p in getattr(G,'geoms',[G]) if p.geom_type=='Polygon' and p.area>0]
n=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')
d=lambda g:' '.join('M'+' L'.join(f'{n(x)},{n(y)}' for x,y in r.coords[:-1])+' Z' for r in[g.exterior,*g.interiors])
def setd(i,t):
    global s;a=tag(i);s=s.replace(a,re.sub(r' d="[^"]+"',f' d="{t}"',a))
L=lambda f:shapely.from_wkb(open(f,'rb').read())
T=[p for p in L('scratch/T.wkb').geoms];HN=L('scratch/HN.wkb')
# F009: the rock at the corner belongs to the Tor's foot; its outline stands on the foot, with no ground between
rock=[(1378,1162),(1383,1164),(1383,1165),(1380,1168),(1378,1168),(1379,1165)]
setd('wall-532','M'+' L'.join(f'{x},{y}' for x,y in rock)+' Z')
f=poly('floor-200');hole=max((Polygon(r) for r in f.interiors),key=lambda z:z.area if z.intersects(Point(1313,1103)) else 0)
R=Polygon(rock[:5]+[(1376.5,1168.5),(1375.5,1167),(1375.5,1163),(1376.5,1161.75)])
oldrock=Polygon([(1383,1164),(1378,1162),(1378,1168),(1380,1168),(1383,1165)])
base=unary_union([f,hole.buffer(.01),oldrock.buffer(.01)]);foot=unary_union([HN,R]);foot=Polygon(foot.exterior)
walls=[]
for m in re.finditer(r'<path id="wall-[^>]* d="([^"]+)"',s):
    r=rings(m[1])
    if m[1].strip().endswith('Z') and len(r[0])>2 and Polygon(r[0]).buffer(0).intersects(foot.buffer(1)):walls.append(Polygon(r[0]).buffer(0))
g=base.difference(foot).difference(unary_union(walls));P=sorted(polys(g),key=lambda p:-p.area);print('floor-200',[round(p.area,2) for p in P[:5]],round(f.area,1))
g=P[0];g=Polygon(g.exterior,[r for r in g.interiors if Polygon(r).area>.05]);setd('floor-200',d(g))
# F008
W1=[(633,1018),(633,1021),(632,1025),(633,1030)];a=re.search(r' d="([^"]+)"',tag('wall-t43ee9.1'))[1];assert a.endswith('L633,1018 L633,1021')
setd('wall-t43ee9.1',a+' L632,1025 L633,1030')
rk=[(638,1022),(640,1022),(641,1024),(641,1028),(639,1030),(637,1028),(637,1024)];setd('wall-682','M'+' L'.join(f'{x},{y}' for x,y in rk)+' Z')
f=poly('floor-100');h=unary_union([f,Polygon(W1+[(632,1034),(644,1034),(644,1018)]).intersection(Polygon([(633,1018),(633,1021),(632,1025),(633,1030),(632.2,1033.4),(644,1033.4),(644,1018)]))]).difference(Polygon(rk))
P=sorted(polys(h),key=lambda p:-p.area);print('floor-100',[round(p.area,2) for p in P[:4]],round(f.area,1));setd('floor-100',d(P[0]))
# the Tor
body=re.search(r'<g id="parradamo-tor"[^>]*>(.*?)</g>',s,re.S)[1];old=[(m[1],poly(m[1]).buffer(0)) for m in re.finditer(r'<path id="([^"]+)"',body)]
T.sort(key=lambda p:-p.area);used=set();nx=449;row=[]
for p in T:
    c=sorted(((q.intersection(p).area,i) for i,q in old if i not in used),reverse=True)
    if c and c[0][0]>.4:i=c[0][1]
    else:nx+=1;i=f'floor-{nx}'
    used.add(i);row.append(f'<path id="{i}" class="rm-f-floor_field" data-layer="floor-L0" d="{d(p)}"/>')
s=s.replace(body,'\n'+'\n'.join(row)+'\n');open('out/drawing.svg','w').write(s);print('pieces',len(row))
