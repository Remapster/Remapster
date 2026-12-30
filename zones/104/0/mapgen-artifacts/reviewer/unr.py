# barrier faces and out-of-reach floor that lie ON drawn floor, away from drawn walls
import json,re
from shapely.geometry import shape,LineString,Polygon
from shapely.ops import unary_union
import xml.etree.ElementTree as ET
W=[];F=[]
for e in ET.parse('drawing.svg').iter():
    d=e.get('d'); 
    if not d: continue
    subs=[[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',s)] for s in d.split('M') if s.strip()]
    if e.get('data-layer')=='walls' or 'rm-s' in (e.get('class') or ''):
        for s in subs:
            if len(s)>1: W.append(LineString(s+([s[0]] if 'Z' in d else [])))
    elif 'floor' in (e.get('class') or ''):
        g=None
        for s in subs:
            if len(s)>2:
                p=Polygon(s).buffer(0); g=p if g is None else g.symmetric_difference(p)
        if g is not None: F.append(g)
W=unary_union(W);F=unary_union(F)
print('floor area',F.area)
J=lambda f:json.load(open(f))['features']
print(J('barriers.geojson')[0]['properties'],J('reachable.geojson')[0]['properties'])
for name in('barriers.geojson',):
    out=[]
    for f in J(name):
        g=shape(f['geometry']).buffer(0).intersection(F).difference(W.buffer(8))
        if g.area>40:out.append((round(g.area),[round(x) for x in g.bounds],{k:v for k,v in f['properties'].items() if k in('kind','high','long','cell','high_yalm','long_yalm')}))
    for o in sorted(out,key=lambda x:-x[0])[:40]:print(name,o)
wk=unary_union([shape(f['geometry']).buffer(0) for f in J('walkable.geojson')]);rc=unary_union([shape(f['geometry']).buffer(0) for f in J('reachable.geojson')])
u=wk.difference(rc).intersection(F).difference(W.buffer(4))
for g in sorted(getattr(u,'geoms',[u]),key=lambda g:-g.area)[:25]:print('unreached on drawn floor',round(g.area),[round(x) for x in g.bounds],g.representative_point().coords[0])
print('--- barrier lines on drawn floor, over 5 px from any drawn line')
o=[]
for f in J('barriers.geojson'):
    g=shape(f['geometry']); g=g.intersection(F).difference(W.buffer(5))
    if g.length>12: o.append((round(g.length),[round(v) for v in g.bounds],f['properties']['kind'],f['properties']['drop'],f['properties']['most'],g.geom_type))
for x in sorted(o,key=lambda x:-x[0]):print(x)
