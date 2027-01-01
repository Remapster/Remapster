import json,re
from shapely.geometry import LineString,shape
from shapely.ops import unary_union
t=open('out/drawing.svg').read()
L=[]
for m in re.finditer(r'<path [^>]*data-layer="walls"[^>]*>',t):
    d=re.search(r' d="([^"]*)"',m[0])[1]
    for s in re.split('(?=M)',d):
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',s)]
        if 'Z' in s and p:p.append(p[0])
        if len(p)>1:L.append(LineString(p))
W=unary_union(L).buffer(6)
for f in json.load(open('stops.geojson'))['features']:
    g=shape(f['geometry']);r=g.difference(W)
    if r.length>1.5: print([round(v) for v in r.bounds],f['properties']['kind'],round(r.length,1),'of',round(g.length,1),'px fall',f['properties'].get('fall'))
