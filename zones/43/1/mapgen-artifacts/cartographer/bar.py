import json,re
from shapely.geometry import shape,LineString,Point
from shapely.ops import unary_union
t=open('out/drawing.svg').read(); L=[]
for m in re.finditer(r'<path id="(?:wall|ledge)[^"]*"[^>]*? d="([^"]*)"',t):
    for s in re.findall(r'M[^M]*',m[1]):
        P=[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',s)]
        if 'Z' in s:P.append(P[0])
        L.append(LineString(P))
U=unary_union(L).buffer(5)
for f in json.load(open('barriers.geojson'))['features']:
    g=shape(f['geometry']); r=g.difference(U).area/max(g.area,.01) if g.area else g.difference(U).length/max(g.length,.01)
    c=g.centroid
    if r>.4: print(round(c.x),round(c.y),[round(v) for v in g.bounds],round(r,2),{k:v for k,v in f['properties'].items() if k in('kind','high','height','level','long','cell')})
