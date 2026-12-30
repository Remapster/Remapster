import json,re
from shapely.geometry import LineString,shape
from shapely.ops import unary_union
import xml.etree.ElementTree as ET
w=[]
for e in ET.parse('out/drawing.svg').iter():
    if e.get('data-layer')=='walls':
        n=re.findall(r'M[^M]*',e.get('d') or '')
        for s in n:
            p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+)[ ,]+(-?[\d.]+)',s)]
            if s.strip().endswith('Z'):p.append(p[0])
            if len(p)>1:w.append(LineString(p))
W=unary_union(w)
for name in('stops.geojson','barriers.geojson'):
    print(name)
    for f in json.load(open(name))['features']:
        g=shape(f['geometry']);far=g.difference(W.buffer(5)).length
        if far>3:
            c=g.centroid;p=f['properties'];print(f.get('id'),round(c.x),round(c.y),'len',round(g.length,1),'far',round(far,1),{k:p.get(k) for k in('kind','beyond','from','down_to','fall','h','length','high')})
