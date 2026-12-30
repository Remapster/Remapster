import json,re
from shapely.geometry import shape,LineString
from shapely.ops import unary_union
W=[]
for m in re.finditer(r'<path id="((?:wall|ledge)[^"]*)"[^>]* d="([^"]*)"',open('out/drawing.svg').read()):
    p=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',m[2])]
    W.append(LineString(p+([p[0]] if 'Z' in m[2] else [])))
U=unary_union(W).buffer(8)
S=json.load(open('stops.geojson'))
print(len(S['features']),S['features'][0]['properties'])
n=0
for f in S['features']:
    g=shape(f['geometry']);r=g.difference(U)
    if r.length>8:
        n+=1;print({k:v for k,v in f['properties'].items()},round(g.length),round(r.length),[round(x) for x in r.bounds])
print(n)
print('=== unexplained')
from shapely.geometry import Point,Polygon
R=[(716,1077),(876,1173),(748,790),(1004,692),(1004,756),(780,885),(1132,1365),(1132,1237),(908,1237),(1260,693),(972,1077),(1132,820),(1132,948),(1095,888),(844,1044),(780,1236),(1032,820)]
d=re.search(r'id="floor-1"[^>]* d="([^"]*)"',open('out/drawing.svg').read())[1]
H=[Polygon([tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',s)]) for s in d.split('M')[2:]]
X=unary_union([Point(r).buffer(20) for r in R]+[h.buffer(8) for h in H])
for f in S['features']:
    g=shape(f['geometry']);r=g.difference(U).difference(X)
    if r.length>4: print(f['properties'],round(r.length),[round(x) for x in r.bounds])
