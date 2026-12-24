import json,re
from shapely.geometry import shape,LineString
import sys
g=json.load(open('walkable.geojson'))
G=[shape(f['geometry']).buffer(0) for f in g['features']]
for y in map(float,sys.argv[1].split(',')):
    L=LineString([(float(sys.argv[2]),y),(float(sys.argv[3]),y)])
    for i,p in enumerate(G):
        r=p.intersection(L)
        if not r.is_empty: print(y,[round(v,1) for v in r.bounds], g['features'][i].get('properties'))
