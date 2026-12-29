import json,re
from shapely.geometry import shape,Polygon,Point
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
W=unary_union([shape(f['geometry']).buffer(0) for f in d['features'] if f['properties'].get('kind')=='walkable'])
P=[]
for m in re.finditer(r'<path id="(floor-\d+)"[^>]* d="([^"]+)"',open('drawing.svg').read()):
    G=None
    for sub in re.findall(r'M([^MZ]+)',m[2]):
        n=list(map(float,sub.split())); q=Polygon(list(zip(n[::2],n[1::2]))).buffer(0)
        G=q if G is None else G.symmetric_difference(q)
    P.append(G)
D=unary_union(P)
for name,A,B in (('walkable not drawn',W,D),('drawn not walkable',D,W)):
    print(name)
    r=A.difference(B)
    g=[x for x in getattr(r,'geoms',[r]) if x.area/2.56>4]
    for x in sorted(g,key=lambda x:-x.area)[:45]:
        far=max(B.distance(Point(c)) for c in x.exterior.coords)
        print(' ',[round(b) for b in x.bounds],'yalm2',round(x.area/2.56,1),'depth px',round(far,1))
print(D.distance(Point(595,782)),D.distance(Point(1427,654)))
