import json,sys;sys.path.insert(0,'.')
import shapely,measure,numpy as np
from shapely.geometry import *
fs=json.load(open('walkable.geojson'))['features'];A=shapely.union_all([shape(f['geometry']).buffer(0) for f in fs])
for x,y in ((1386,998),(1220,1042),(695,888),(696,983),(699,1050),(808,1129),(808,1159),(776,1194),(1315,974),(1400,1000),(1429,1160),(1234,1219),(1323,1224),(1225,1255)):
    g=box(x-9,y-9,x+9,y+9).difference(A);p=min(getattr(g,'geoms',[g]),key=lambda q:q.distance(Point(x,y)))
    f,k,o=measure.heights('land',x-6,y-6,x+6,y+6)
    print((x,y),'hole',[round(v,1) for v in p.bounds],'area',round(p.area,1),'height in it',np.nanpercentile(f,[5,50,95]).round(1))
