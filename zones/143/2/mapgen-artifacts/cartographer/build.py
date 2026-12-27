import sys; sys.path.insert(0,'scratch')
from base import base
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union,linemerge
P=max(base(),key=lambda p:p.area)
# pin the seam corners by hand
FIX={(1112,825):(1114,825),(1130,825):None,(1126,823):(1126,825),(1177,829):(1178,832),(1179,832):None,(1189,832):(1190,832),
     (896,795):(896,794),(1148,870):(1148,871),(1092,933):(1092,934)}
def ring(r):
    s=LineString(r.coords)
    # start the ring at a corner far from everything pinned so that simplify keeps the shape
    c=[(round(x),round(y)) for x,y in Polygon(r).simplify(1.1).exterior.coords][:-1]
    o=[]
    for p in c:
        p=FIX.get(p,p)
        if p and (not o or o[-1]!=p): o.append(p)
    return o
E=ring(P.exterior); H=[ring(r) for r in P.interiors]
def area(r): return Polygon(r)
def seam(a,b):
    f=lambda u,v:{u,v}
    return (a[0]==b[0] and a[0] in(1092,1148,896) and abs(a[1]-b[1])<20) or (a[1]==b[1] and a[1] in(825,832) and abs(a[0]-b[0])<20)
walls=[]
def cutring(r):
    n=len(r); st=[i for i in range(n) if seam(r[i],r[(i+1)%n])]
    if not st: return [r+[r[0]]]
    out=[]
    for k,i in enumerate(st):
        j=st[(k+1)%len(st)]; m=(i+1)%n; l=[r[m]]
        while m!=j: m=(m+1)%n; l.append(r[m])
        if len(l)>1: out.append(l)
    return out
for r in [E,*H]: walls+=cutring(r)
d=lambda p,z=False:'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
if __name__=='__main__':
    for w in walls: print(len(w),w[0],w[-1], 'closed' if w[0]==w[-1] else '')
