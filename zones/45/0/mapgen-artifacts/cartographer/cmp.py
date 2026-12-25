import json,re,sys
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
f=sys.argv[1]
polys=[]
for l in open(f):
    m=re.search(r'data-layer="(floor-L0|floor-L1|context)".*? d="([^"]*)"',l)
    if not m: continue
    g=Polygon()
    for s in re.split(r'(?=M)',m[2]):
        n=list(map(float,re.findall(r'-?[\d.]+',s)))
        if n: g=g.symmetric_difference(Polygon(list(zip(n[::2],n[1::2]))).buffer(0))
    polys.append(g)
d=unary_union(polys)
w=unary_union([shape(x['geometry']).buffer(0) for x in json.load(open('walkable.geojson'))['features']])
for name,g in(('walkable, not drawn',w-d),('drawn, not walkable',d-w)):
    print(name)
    for p in sorted(getattr(g.buffer(-1.5).buffer(1.5),'geoms',[g]),key=lambda p:-p.area)[:25]:
        if p.area>25: print(round(p.area),[round(v) for v in p.bounds])
