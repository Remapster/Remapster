import json,re,math
load=lambda f: json.load(open(f))['features']
def rings(g):
    return [g['coordinates']] if g['type']=='Polygon' else g['coordinates']
def pip(p,poly):
    c=False
    for r in poly:
        for (a,b),(d,e) in zip(r,r[1:]):
            if (b>p[1])!=(e>p[1]) and p[0]<(d-a)*(p[1]-b)/(e-b)+a: c=not c
    return c
for f in ('walkable.geojson','reachable.geojson'):
    print(f)
    for x in load(f):
        xs=[p for poly in rings(x['geometry']) for p in poly[0]]
        print(' ',x['properties'],[round(v) for v in(min(p[0] for p in xs),min(p[1] for p in xs),max(p[0] for p in xs),max(p[1] for p in xs))])
W=[p for x in load('walkable.geojson') for p in rings(x['geometry'])]
R=[p for x in load('reachable.geojson') if x['properties']['kind']=='reachable' for p in rings(x['geometry'])]
svg=open('out/drawing.svg').read()
fl=[]
for d in re.findall(r'id="floor-\d+"[^>]* d="([^"]+)"',svg):
    fl.append([[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',s)] for s in d.split('M')[1:]])
for f in fl:
    for r in f: r.append(r[0])
print('walkable samples outside drawn floor by >4px:')
n={}
for y in range(440,1740,4):
  for x in range(500,1610,4):
    if any(pip((x,y),p) for p in W) and not any(pip((x+dx,y+dy),f) for f in fl for dx in(-4,0,4) for dy in(-4,0,4)):
        k=(x//32*32,y//32*32); a=n.setdefault(k,[0,0]); a[0]+=1; a[1]+=any(pip((x,y),p) for p in R)
for k,v in sorted(n.items()): print(k,v)
print('stops: drops falling over 10, other kinds')
from collections import Counter
S=load('stops.geojson')
print(Counter((x['properties']['kind'],x['properties'].get('beyond'),x['properties'].get('way_back')) for x in S))
for x in S:
    p=x['properties']
    if p['kind']=='drop' and p.get('fall',0)>4: print(p['fall'],p['h'],p['down_to'],p['length'],p.get('top'),x['geometry']['coordinates'][0], x['geometry']['coordinates'][-1])
