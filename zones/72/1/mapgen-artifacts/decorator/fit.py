import re, math, numpy as np
from shapely.geometry import Polygon, LineString, Point, box
from shapely.affinity import affine_transform
from shapely.ops import unary_union
sh="M7.7 24.7 L14.0 22.9 L20.4 21.3 L26.8 19.9 L33.3 18.8 L39.8 17.8 L46.3 17.1 L52.9 16.7 L59.5 16.5 L66.2 16.6 L72.9 16.9 L79.6 17.4 L86.3 18.1 L85.7 22.7 L79.1 22.0 L72.6 21.5 L66.1 21.2 L59.6 21.1 L53.1 21.3 L46.7 21.6 L40.2 22.0 L33.8 22.7 L27.4 23.5 L21.1 24.5 L14.7 25.8 L8.3 27.3"
P=[tuple(map(float,p.split())) for p in re.findall(r'[\d.]+ [\d.]+',sh)]
A=unary_union([Polygon(P),Polygon([(104,24),(80,9.5),(83.3,16),(83,19.5),(80.5,24),(76.5,30.5)])])
bz=lambda a,b,c,d:[tuple((1-t)**3*np.array(a)+3*(1-t)**2*t*np.array(b)+3*(1-t)*t*t*np.array(c)+t**3*np.array(d)) for t in np.linspace(0,1,30)]
arc=LineString(bz((1087,1151),(1071,1168),(1048,1178),(1024,1178))+bz((1024,1178),(1000,1178),(977,1168),(961,1151)))
bay=LineString([(1005,1116)]+[(1024-19*math.cos(a),1126+19*math.sin(a)) for a in np.linspace(0,math.pi,40)]+[(1043,1116)])
pil=[Polygon([(996,1130),(999,1128),(999,1125),(996,1123),(993,1125),(993,1128)]),Polygon([(1055,1128),(1055,1125),(1052,1123),(1049,1125),(1049,1128),(1052,1130)])]
O={'arc':arc.buffer(1.5),'bay':bay.buffer(1.5),'walls':unary_union([LineString([(971,1116),(971,1141),(961,1151)]),LineString([(1077,1116),(1077,1141),(1087,1151)])]).buffer(1.5),
 'freepillar':unary_union(pil).buffer(1.5),'hallpillar':unary_union([Point(x,y).buffer(7) for x in(1006,1042) for y in(1038,1074)]),
 'platform':unary_union([box(971,1087,993,1109),box(1055,1087,1077,1109),box(1013,1114,1035,1136)])}
res=[]
for m in (1,):
 for d in np.arange(50,80,1.):
  c,s=math.cos(math.radians(d)),math.sin(math.radians(d))
  for X in np.arange(1040,1055,.5):
   for Y in range(1098,1112):
    # local (dx,dy*m) rotated about (X,Y)
    g=affine_transform(A,[c,-s*m,s,c*m,X-44*c+21*m*s,Y-44*s-21*m*c])
    k={n:(g.distance(o) if not g.intersects(o) else -g.intersection(o).area) for n,o in O.items()}
    v=min(k.values()); res.append((v,m,d,X,Y,{n:round(q,1) for n,q in k.items()}))
for r in sorted(res,key=lambda r:-r[0])[:8]: print(r)
