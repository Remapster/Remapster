pts=[]
import json
from collections import defaultdict
d=json.load(open('walkable.geojson'))
def inside(x,y,poly):
    c=False
    for ring in poly:
        n=len(ring)
        for i in range(n):
            x1,y1=ring[i][:2];x2,y2=ring[(i+1)%n][:2]
            if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
polys=[]
for f in d['features']:
    g=f['geometry']
    if f['properties'].get('level')!=0: continue
    polys+= [g['coordinates']] if g['type']=='Polygon' else g['coordinates']
for j in range(218,292,2):
    for i in range(240,270,2):
        if any(inside(i+dx,j+dy,p) for p in polys for dx in(0,.8,-.8) for dy in (0,.8,-.8)): pts+=[i,j]
print(' '.join(map(str,pts)))
