import json
from math import hypot
P=[[(887,933),(955,831)],[(961,828),(1079,795)],[(1088,794),(1209,812)],[(1218,814),(1337,847)],[(1346,851),(1411,939)],[(1414,954),(1414,1098)],[(1421,1108),(1362,1197)],[(1348,1216),(1236,1267)],[(1228,1270),(1107,1288)],[(1097,1288),(979,1249)],[(973,1244),(907,1139)]]
P=[[(640,944),(889,951)]]+P+[[(889,1101),(640,1092)]]
for a,b in zip(P,P[1:]): 
  p,q=a[1],b[0]; d=hypot(p[0]-q[0],p[1]-q[1]); print(p,q,round(d,1),'px',round(d/25.6,2),'yalm')
for f in('walkable','reachable'):
  for x in json.load(open(f+'.geojson'))['features']:
    g=x['geometry']; polys=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for r in polys: 
      pts=[p for p in r[0] if 850<p[0]<980 and 1090<p[1]<1260]
      if pts: print(f,x['properties'],pts)
