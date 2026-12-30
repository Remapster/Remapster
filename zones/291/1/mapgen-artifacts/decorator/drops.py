import json,re
from shapely.geometry import shape,Polygon,LineString
from shapely.ops import unary_union
dr=open('drawing.svg').read()
fl=Polygon()
for d in re.findall(r'id="floor-[^"]*"[^>]*d="([^"]+)"',dr):
    g=Polygon()
    for sp in d.split('Z'):
        q=[tuple(map(float,a)) for a in re.findall(r'[ML]\s*([\d.]+) ([\d.]+)',sp)]
        if len(q)>2: g=g.symmetric_difference(Polygon(q).buffer(0))
    fl=fl.union(g)
walls=unary_union([LineString([tuple(map(float,p.split(','))) for p in m.split()]) for m in re.findall(r'<polyline[^>]*points="([^"]+)"',dr)])
j=json.load(open('stops.geojson'));print({k:v for k,v in j.items() if k!='features'})
for f in j['features']:
    p=f['properties']; g=shape(f['geometry']); i=g.intersection(fl)
    if i.length>3: print(p, [round(v) for v in g.bounds], 'len in floor',round(i.length),'far from walls',round(i.difference(walls.buffer(6)).length))
print(fl.bounds)
