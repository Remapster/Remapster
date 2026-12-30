import json
from shapely.geometry import shape, box, Point
U=shape(json.load(open('reachable.geojson'))['features'][0]['geometry']).buffer(0)
R=[shape(f['geometry']).buffer(0) for f in json.load(open('reachable.geojson'))['features']]
W=[shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']]
for n,(x0,y0,x1,y1,s) in {'k6w':(1340,714,1374,740,1),'k6e':(1436,748,1470,772,1),'j3':(1292,406,1312,430,1)}.items():
    print(n,x0,x1)
    for y in range(y0,y1):
        print(y,''.join('#' if any(r.contains(Point(x+.5,y+.5)) for r in R) else '.' if any(w.contains(Point(x+.5,y+.5)) for w in W) else ' ' for x in range(x0,x1)))
