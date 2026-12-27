import json,re
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
for f in g['features'][:3]: print({k:v for k,v in f['properties'].items()})
fs=[(f,shape(f['geometry']).buffer(0)) for f in g['features'] if f['geometry']['type'].endswith('Polygon')]
W=unary_union([s for f,s in fs])
s=open('out/drawing.svg').read()
D=unary_union([Polygon([tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)]).buffer(0) for d in re.findall(r'class="rm-f-floor_field"[^>]* d="([^"]+)"',s)])
for n,x in (('walkable outside drawing',W.difference(D)),('drawing outside walkable',D.difference(W))):
    print(n,round(x.area,1))
    for q in sorted(getattr(x.buffer(-.75),'geoms',[x]),key=lambda q:-q.area)[:22]:
        q=q.buffer(.75); print(round(q.area,1),[round(v) for v in q.bounds])
