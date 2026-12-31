import re,json
from shapely.geometry import LineString,Point,Polygon
from shapely.ops import unary_union
s=open('out/drawing.svg').read()
walls=[];floor=None
def subs(d):
    for m in re.findall(r'M[^M]*',d):
        n=list(map(float,re.findall(r'-?\d+\.?\d*',m)));yield list(zip(n[::2],n[1::2])),'Z' in m
for t in re.findall(r'<path [^>]*>',s):
    d=re.search(r' d="([^"]*)"',t)[1];i=re.search(r'id="([^"]*)"',t)[1];L=re.search(r'data-layer="([^"]*)"',t)[1]
    if L=='walls':
        for p,z in subs(d): walls.append((i,LineString(p+(p[:1] if z else []))))
    if L.startswith('floor') or L=='context':
        g=Polygon()
        for p,z in subs(d): g=g.symmetric_difference(Polygon(p).buffer(0))
        print(i,L,round(g.area)); floor=g if floor is None else floor.union(g)
for n,p in dict(maw=(1025,1169),out=(1023,807),fount=(805,536),h1=(675,772),h2=(710,762),h3=(739,886),h4=(897,741),v1=(1025,608),v2=(1120,1407),v3=(671,1341),pond=(1120,1216),spur1=(886,576),spur2=(805,659)).items():
    q=Point(p); w=min(walls,key=lambda w:w[1].distance(q)); print(n,p,'floor' if floor.contains(q) else 'NOT floor',w[0],round(w[1].distance(q),1))
U=unary_union([w for _,w in walls])
for f in json.load(open('stops.geojson'))['features']:
    g=LineString(f['geometry']['coordinates']); r=g.difference(U.buffer(7))
    if r.length>2: print(f['properties'].get('kind'),f['properties'].get('fall'),'uncovered',round(r.length),[round(x) for x in r.bounds])
