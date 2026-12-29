import sys,math; sys.path.insert(0,'scratch')
from cliffs2 import *
res,tor,F=build(); I=unary_union([k for _,k,_ in res])
# width of the ink: share of its area that is gone after shrinking by a little under / over half the line width
print('ink',round(I.area,1),'left after .24',round(I.buffer(-.24).area,1),'after .30',round(I.buffer(-.30).area,2),'after .35',round(I.buffer(-.35).area,2))
seg=[];n=0
for g,_,_ in res:
    for r in [g.exterior,*g.interiors]:
        c=list(r.coords)[:-1]
        for a,b in zip(c,c[1:]+c[:1]): seg.append(math.dist(a,b))
print('edge pieces',len(seg),'under .6 px',round(sum(x<.6 for x in seg)/len(seg),2))
# ink on ledges, and ledges' edges at the places that must stay open
from shapely.geometry import Point
for p in ((1371,1097),(1367,1107),(1257,1139),(1325,1175),(1335,1179),(1366.5,1080)): print(p,'nearest ink',round(I.distance(Point(p)),2),'ground/ledge there',round(F.distance(Point(p)),2))
