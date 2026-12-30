import json,re
from shapely.geometry import LineString,Polygon,shape
from shapely.ops import unary_union
import xml.etree.ElementTree as T
r=T.parse('out/drawing.svg').getroot(); fl=[];wl=[]
for e in r.iter():
  if not e.tag.endswith('path'): continue
  subs=[[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',s)] for s in e.get('d').split('M')[1:]]
  l=e.get('data-layer')
  if l=='floor-L0':
    p=Polygon(subs[0]).buffer(0)
    for s in subs[1:]: p=p.difference(Polygon(s).buffer(0))
    fl.append(p)
  if l=='walls': wl+=[LineString(s) for s in subs]
F=unary_union(fl).buffer(-1); W=unary_union(wl).buffer(4)
out=[]
for f in json.load(open('stops.geojson'))['features']:
  g=shape(f['geometry']); x=g.intersection(F).difference(W)
  if x.length>4:
    p=f['properties']; out.append((round(x.length,1),[round(v) for v in x.bounds],{k:p.get(k) for k in('kind','fall','h','down_to','from','stops','way_back','beyond')}))
for o in sorted(out,key=lambda o:-o[0]): print(*o)
