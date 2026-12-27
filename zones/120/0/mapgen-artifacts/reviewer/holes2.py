import json,numpy as np
from shapely.geometry import shape,box
from shapely.ops import unary_union
polys=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']])
gs=polys.geoms if hasattr(polys,'geoms') else [polys]
for b in [(1200,871),(1264,807),(1328,935),(1468,1104),(1072,1264),(1372,774),(1161,791),(1366,854),(1126,802),(1249,825),(1404,762),(1485,985),(1267,1241),(1136,1170),(880,807)]:
  for p in gs:
    for r in p.interiors:
      q=r.bounds
      if abs(q[0]-b[0])<6 and abs(q[1]-b[1])<9 or (b[0]>=q[0]-1 and b[0]<=q[2] and b[1]>=q[1]-1 and b[1]<=q[3] and q[2]-q[0]<80): print(b,[round(x) for x in q],[(round(x),round(y)) for x,y in list(r.coords)[::max(1,len(r.coords)//14)]])
