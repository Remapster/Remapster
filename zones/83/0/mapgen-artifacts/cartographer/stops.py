import json,re,collections
from shapely.geometry import shape,LineString,Polygon
from shapely.ops import unary_union
import xml.etree.ElementTree as ET
fl=[];wl=[]
for e in ET.parse('out/drawing.svg').iter():
    d=e.get('d'); l=e.get('data-layer') or ''
    if not d: continue
    subs=[[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',s)] for s in d.split('M')[1:]]
    if l.startswith('floor'):
        g=Polygon()
        for s in subs: g=g.symmetric_difference(Polygon(s).buffer(0))
        fl.append(g)
    elif l=='walls': wl+=[LineString(s+([s[0]] if 'Z' in d else [])) for s in subs if len(s)>1]
F=unary_union(fl).buffer(-2); W=unary_union(wl).buffer(5)
n=collections.Counter();out=[]
for f in json.load(open('stops.geojson'))['features']:
    p=f['properties'];n[p.get('kind')]+=1
    g=shape(f['geometry']).intersection(F).difference(W)
    if g.length>4: out.append((round(g.length),[round(v) for v in g.bounds],p))
print(n,len(out))
for o in sorted(out,key=lambda o:-o[0]): print(*o)
