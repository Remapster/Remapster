import sys;sys.path.insert(0,'scratch')
from trees import *
from shapely.ops import unary_union
WU=unary_union([l for _,l in W])
def near(i,gx,gy,rm=40):
    o=[]
    for x in range(gx-rm,gx+rm):
        for y2 in range(2*(gy-10),2*(gy+60)):
            y=y2/2;b=body(x,y,.9);r=road.distance(b);w=WU.distance(b)-1.5
            if min(r,w)>-.0 and r>0: o.append((round(min(r,w),2),x,y,round(r,1),round(w,1)))
    o.sort(reverse=True);print(i,o[:4])
near(5,1150,774);near(6,1120,752);near(14,893,975,14);near(24,926,1300)
F=json.load(open('scratch/fit.json'))
for i,c in ((11,(966,848)),(21,(959,1225))):
    print(i,c)
    d={int(j):t for j,t in F.items() if t};d.update({j:T[j] for j in T if str(j) not in F})
    for x in range(c[0]-45,c[0]+46,3):
        for y in range(c[1]-10,c[1]+75,3):
            b=body(x,y,.9)
            if road.distance(b)<1 or WU.distance(b)<2.5: continue
            print((x,y),[j for j,t in d.items() if body(*t).buffer(3).intersects(b)],end=' ')
    print()
