import re,math
import numpy as np
from shapely.geometry import Polygon,Point,LineString,MultiPoint
from shapely.ops import unary_union
from shapely import affinity
s=open('preview/map.svg').read()
def ink(box):
    out=[];led=None
    for m in re.finditer(r'<path id="((?:wall|ledge)-[^"]*)" class="rm-f-ink" d="([^"]*)"',s):
        for sub in m.group(2).split('M')[1:]:
            p=[(float(a)*4,float(b)*4) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
            if len(p)<4: continue
            g=Polygon(p).buffer(0)
            if g.intersects(box):
                if m.group(1)=='ledge-t47cac': led=g
                out.append(g)
    return unary_union(out),led
# tube
W,_=ink(Point(727,787).buffer(60))
polys=[W] if W.geom_type=='Polygon' else W.geoms
for g in polys:
    for r in g.interiors:
        h=Polygon(r)
        if h.contains(Point(727,789)):
            f=h.buffer(.3)
            for t in (.15,.25,.4):
                q=f.simplify(t); 
                print(t,len(q.exterior.coords),'gap',round(h.difference(q).area,2),'over',round(q.difference(h).area,2),[(round(x*2)/2,round(y*2)/2) for x,y in q.exterior.coords])
# arrow
W,L=ink(Point(1252,805).buffer(50))
head=Polygon([(78,25.9),(54,11.4),(57,21.4),(50.5,32.4)]); tail=(27.7,20.9)
res=[]
for K in (.45,.5,.55,.6):
  for a in range(-90,-59,2):
    for X in np.arange(1248,1259,.5):
      for Y in np.arange(806,817,.5):
        T=lambda g:affinity.translate(affinity.rotate(affinity.scale(affinity.translate(g,-44,-21),K,K,origin=(0,0)),a,origin=(0,0)),X,Y)
        h=T(head);t=T(Point(tail)); dh=h.distance(W)
        if dh<2.4: continue
        dt=t.distance(W)
        if dt<2.5 or t.y<815: continue
        sh=T(LineString([tail,(57,22)]))
        if not sh.crosses(L): continue
        res.append((round(min(dh,dt),2),K,a,X,Y,round(dh,2),round(dt,2),(round(t.x,1),round(t.y,1)),tuple(round(v,1) for v in h.exterior.coords[0])))
for K in (.45,.5,.55,.6):
    for r in sorted([r for r in res if r[1]==K],reverse=True)[:5]: print(r)
A,_=ink(Point(1134,1000).buffer(30))
for n,c in {'old':[(1130,990),(1138,998),(1132,1004),(1124,996)],'true':[(1132,992),(1140,1000),(1134,1006),(1126,998)],'sq':[(1132,992),(1138,998),(1132,1004),(1126,998)],'+1':[(1131,991),(1139,999),(1133,1005),(1125,997)],'+1,0':[(1131,990),(1139,998),(1133,1004),(1125,996)]}.items():
    print(n,round(Polygon(c).buffer(1.25,join_style=2).distance(A),2))
