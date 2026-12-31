import json
from shapely.geometry import shape, LineString
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))['features']
print({(f['properties'].get('kind'),f['properties'].get('level')) for f in g})
fl=unary_union([shape(f['geometry']).buffer(0) for f in g])
X=[624,784,944,1104,1264,1424];Y=[544,704,864,1024,1184,1344,1504]
T=[]
import re
for m in re.finditer(r'id="(wall-t\w+)".*? d="([^"]+)"',open('walls.svg').read()):
    T.append((m[1],LineString([tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m[2])])))
here={(x,y) for x in X for y in Y if fl.contains(LineString([(x-20,y+12),(x-14,y+12)]))}
print(sorted(here))
for x,y in sorted(here):
  for dx,dy in((160,0),(0,160)):
    if (x+dx,y+dy) in here:
      l=LineString([(x+dx*.4,y+dy*.4),(x+dx*.6,y+dy*.6)])
      print((x,y),(x+dx,y+dy),'floor %.2f'%(l.intersection(fl).length/l.length),[i for i,t in T if t.crosses(l)])
