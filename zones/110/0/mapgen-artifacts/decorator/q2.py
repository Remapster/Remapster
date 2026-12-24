import sys;sys.path.insert(0,'scratch')
from trees import *
from shapely.ops import unary_union
WU=unary_union([l for _,l in W])
d0=re.search(r'id="floor-1"[^>]* d="([^"]+)"',D).group(1).split('Z')
R=[P(s) for s in d0 if s.strip()];FL=Polygon(R[0],R[1:]).buffer(0)
def best(i,X,Y,key=min):
    o=[]
    for x in range(*X):
        for y2 in range(Y[0]*2,Y[1]*2):
            b=body(x,y2/2,.9)
            if FL.contains(b): r=road.distance(b);w=WU.distance(b)-1.5; o.append((round(min(r,w),2),x,y2/2,round(r,1),round(w,1)))
    o.sort(reverse=True);print(i,o[:5])
best(5,(1138,1166),(795,815));best(6,(1100,1150),(770,790));best(14,(890,903),(940,1010));best(24,(905,945),(1318,1335))
F={int(j):t for j,t in json.load(open('scratch/fit.json')).items()}
for i,t in {11:(990,841,.9),14:(899,965,.9),21:(968,1263,.9),22:(986,1290,.9)}.items():
    b=body(*t);print(i,t,round(road.distance(b),1),round(WU.distance(b)-1.5,1),'in floor',FL.contains(b))
print('21-22',body(968,1263,.9).distance(body(986,1290,.9)))
