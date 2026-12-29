import re,math,xml.etree.ElementTree as ET
from shapely.geometry import *
from shapely.ops import unary_union
src=open('scratch/build.py').read().split("exec(open('scratch/trees.py')")[0]
exec(src)
W=[];led={}
for e in ET.parse('drawing.svg').iter():
  if e.get('data-layer')=='walls':
    n=[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',e.get('d') or '')]
    if len(n)>1:
      W.append(LineString(n))
gaps=[[(1000,653),(1014,653)],[(1097,1008),(1112,1009)],[(582,1423),(598,1423)],[(781,559),(793,558)],[(840,621),(854,623)],[(688,1448),(687,1461)],[(688,1321),(688,1334)],[(797,1520),(808,1519)],[(880,1545),(879,1559)],[(913,1031),(912,1046)],[(977,1290),(976,1304)]]
W+=[LineString(g).buffer(7) for g in gaps]
W+=[Polygon(lud+[(654,646),(652,627),(656,614)]).buffer(0),Polygon(lakew+lakee+bot).buffer(0),Polygon(mem).buffer(0)]
W+=[LineString(p).buffer(1) for p in ([(672,622),(612,682)],[(840,1312),(772,1210)],[(832,1596),(725,1703)],[(896,1296),(1010,1296)])]
W+=[LineString(p).buffer(8) for p in ([(792,712),(855,676)],[(579,1548),(579,1475)],[(1120,1413),(1171,1464)])]
W+=[box(550-12,1391,570,1428),box(818,585,851,620)]
O=unary_union(W)
fl=[]
for m in re.finditer(r'<path[^>]*data-layer="floor-L0"[^>]*d="([^"]*)"',open('drawing.svg').read()):
  r=[[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',s)] for s in m[1].split('Z') if s.strip()]
  fl.append(Polygon(r[0],r[1:]).buffer(0))
F=unary_union(fl).buffer(.6)
from shapely import affinity
_t=unary_union([affinity.scale(Point(23,14.7).buffer(1),10,8.6),affinity.scale(Point(11.7,26.3).buffer(1),7.6,6.4),affinity.scale(Point(33.5,26.6).buffer(1),7,6.2),Polygon([(20,50.6),(25.4,50.6),(24.6,40),(31,30),(24,29),(22,28),(13,31),(20.8,40)])])
_t=unary_union([_t,affinity.scale(_t,-1,1,origin=(22,0))]) if False else _t
def shape(x,y,k,m=0):
  t=affinity.translate(_t,x-22,y-50)
  return affinity.scale(t,-k if m else k,k,origin=(x,y))

exec(open('scratch/trees.py').read())
for n,a,x,y,k,m in T:
  s=shape(x,y,k,m);print(n,round(s.distance(O),1),round(F.boundary.distance(s),1))
