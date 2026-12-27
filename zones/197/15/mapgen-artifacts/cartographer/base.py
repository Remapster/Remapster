import json
from shapely.geometry import shape,Polygon,box
from shapely.ops import unary_union
w=json.load(open('walkable.geojson'))
W=shape(w['features'][0]['geometry']).buffer(0)
d=json.load(open('scratch/outline.json'))
import re
def rings(s):
    out=[]
    for sub in re.findall(r'M[^M]*',s):
        n=list(map(float,re.findall(r'-?\d+\.?\d*',sub))); out.append(list(zip(n[::2],n[1::2])))
    return out
M=None
for f in d['floors']:
    rr=rings(f['d']); p=None
    p=Polygon(rr[0]).buffer(0)
    M=p if M is None else M.union(p)
M=M.buffer(1).buffer(-1)
F=W.intersection(M)
F=F.buffer(1.6).buffer(-3.2).buffer(1.6)
F=max(F.geoms,key=lambda g:g.area) if F.geom_type!='Polygon' else F
for c in [(1325,1205,1385,1290),(1222,890,1258,952)]:   # mounds standing at the chamber wall
    C=box(*c); F=F.union(F.intersection(C).buffer(9).buffer(-9).intersection(W.buffer(1)))
F=F.buffer(1).buffer(-1)
print(F.area,len(F.interiors),[Polygon(i).area for i in F.interiors])
from shapely.geometry import LineString
import re
t=open('walls.svg').read()
L={}
for i,s in re.findall(r'id="(wall-t\w+)".*? d="([^"]+)"',t):
    L[i]=LineString(rings(s)[0])
b=F.boundary
for i,l in L.items():
    from shapely.geometry import Point
    ds=[b.distance(l.interpolate(k)) for k in range(0,int(l.length),2)]
    print(i,'max',round(max(ds),1),'mean',round(sum(ds)/len(ds),1))
json.dump({'ext':list(F.exterior.coords),'holes':[list(i.coords) for i in F.interiors]},open('scratch/base.json','w'))
