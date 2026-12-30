import json,re
from shapely.geometry import LineString,shape
from shapely.ops import unary_union
s=open('out/drawing.svg').read();W=[]
for t in re.findall(r'<path[^>]*data-layer="walls"[^>]*>',s):
    d=re.search(r' d="([^"]*)"',t)[1];p=[tuple(map(float,a)) for a in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
    if 'Z' in d:p.append(p[0])
    W.append(LineString(p))
W=unary_union(W)
for f in json.load(open('stops.geojson'))['features']:
    g=shape(f['geometry']);c=g.intersection(W.buffer(3)).length/g.length
    if c<.8:print([round(v) for v in g.bounds],f['properties'],'covered',round(c,2))
