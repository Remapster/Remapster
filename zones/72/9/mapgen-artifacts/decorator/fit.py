import math
from shapely.geometry import Polygon,Point,LineString,box
from shapely import affinity
import re
S="7.7 24.7 14.0 22.9 20.4 21.3 26.8 19.9 33.3 18.8 39.8 17.8 46.3 17.1 52.9 16.7 59.5 16.5 66.2 16.6 72.9 16.9 79.6 17.4 86.3 18.1 85.7 22.7 79.1 22.0 72.6 21.5 66.1 21.2 59.6 21.1 53.1 21.3 46.7 21.6 40.2 22.0 33.8 22.7 27.4 23.5 21.1 24.5 14.7 25.8 8.3 27.3"
v=list(map(float,S.split()))
sh=Polygon(list(zip(v[::2],v[1::2]))).union(Polygon([(104,24),(80,9.5),(84,16),(83,19.5),(80.5,24),(76.5,30.5)]))
sh=affinity.translate(sh,-44,-21)
R=82
bow=[(1085,1117),(1077,1124.5),(1067,1132),(1056,1138),(1040,1142.5),(1024,1144),(1008,1142.5),(992,1138),(981,1132),(971,1124.5),(963,1117)]
hall=Polygon([(963,1027),(1085,1027),(1085,1084),(1077,1084),(1077,1109)]+bow+[(971,1109),(971,1084),(963,1084)])
arc=[(1024+19*math.cos(t*math.pi/18),1094+19*math.sin(t*math.pi/18)) for t in range(18,-1,-1)]
upper=Polygon([(963,1027),(1085,1027),(1085,1084),(1043,1084)]+arc[::-1]+[(1005,1084),(963,1084)])
ledge=LineString([(971,1084),(1005,1084)]+arc+[(1043,1084),(1077,1084)])
lower=hall.difference(upper)
obs={'colW':box(993,1091,999,1098),'colE':box(1049,1091,1055,1098),'pW':box(973,1057,991,1075),'pE':box(1057,1057,1075,1075),'pM':box(1015,1083,1033,1101)}
ink={'colW':1.5,'colE':1.5,'pW':1,'pE':1,'pM':1}
res=[]
for m in (1,-1):
  s=affinity.scale(sh,1,m,origin=(0,0)); 
  for a in range(0,360,3):
    r=affinity.rotate(s,a,origin=(0,0)); c,sn=math.cos(math.radians(a)),math.sin(math.radians(a))
    P=lambda x,y:(x*c-y*sn,x*sn+y*c)
    tl=P(-36,5*m);tp=P(60,3*m); hb=P(36,-1*m)
    for x in range(966,1084,2):
      for y in range(1030,1140,2):
        if not upper.contains(Point(x+tl[0],y+tl[1])): continue
        if not lower.contains(Point(x+tp[0],y+tp[1])): continue
        g=affinity.translate(r,x,y)
        w=g.distance(hall.exterior)-1.5
        if w<1.5 or not hall.contains(g): continue
        d={k:g.distance(o)-ink[k] for k,o in obs.items()}
        mn=min(d.values())
        if mn<.5: continue
        head=affinity.translate(affinity.rotate(affinity.scale(affinity.translate(Polygon([(104,24),(80,9.5),(76.5,30.5)]),-44,-21),1,m,origin=(0,0)),a,origin=(0,0)),x,y)
        hl=head.distance(ledge)-1.5
        off=ledge.distance(Point(x,y))
        res.append((min(mn,w,hl),m,a,x,y,round(w,1),round(hl,1),round(off,1),{k:round(q,1) for k,q in d.items()}))
res.sort(key=lambda t:-t[0]); print(len(res))
for t in res[:25]: print(t)
