# floor of level 0 that lies UNDER the surface the height picture shows: ways under rock arches
import sys;sys.path.insert(0,'.')
import json,shapely
from shapely.geometry import *
fs=json.load(open('walkable.geojson'))['features']
A=shapely.union_all([shape(f['geometry']).buffer(0) for f in fs if f['properties']['level']==0])
for f in fs:
    p=f['properties']
    if p['level']==1:
        g=shape(f['geometry']).buffer(0);i=g.intersection(A);print(p['piece'],p['h'],[round(v) for v in g.bounds],'over level 0 floor',round(i.area,1),'of',round(g.area,1))
print(A.contains(Point(1424,1099)))
