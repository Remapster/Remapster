import json
from shapely.geometry import shape
g=json.load(open('walkable.geojson'))
k=g['features'][0]
print(len(g['features']),k['properties'],str(k['geometry'])[:150])
fs=[]
for f in g['features']:
    s=shape(f['geometry'])
    for p in getattr(s,'geoms',[s]):
        for h in p.interiors:
            x0,y0,x1,y1=h.bounds
            if max(x1-x0,y1-y0)>=9 and max(x1-x0,y1-y0)<150: fs.append((round(max(x1-x0,y1-y0)),[round(v) for v in h.bounds]))
for q in sorted(fs,reverse=True): print(*q)
