import json,re
from shapely.geometry import shape,LineString
from shapely.ops import unary_union
W=[]
for m in re.finditer(r'<path id="(?:wall|ledge)[^>]*data-layer="walls[^"]*"[^>]* d="([^"]+)"',open('out/drawing.svg').read()):
    if re.search('ledge-t(2961a|34cad|4d6fa|ebc27|57dc2)',m[0]): continue
    W.append(LineString([tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m[1])]))
A=[LineString(o['pts']) for o in json.load(open('scratch/arcs.json')) if o['len']>=17]
U=unary_union(W+A)
g=json.load(open('barriers.geojson'));print(g['features'][0]['properties'], str(g['features'][0]['geometry'])[:200])
for f in g['features']:
    s=shape(f["geometry"]);p=list(getattr(s,"geoms",[s]));far=sum(q.distance(U)>5 for q in p)

    if far>=.5*len(p): print(f['properties'],[round(x) for x in s.bounds],far,len(p))
