import re,math,sys
from shapely.geometry import LineString,box,Point
from shapely.ops import unary_union
from shapely import affinity
s=open('drawing.svg').read()
L=[]
for m in re.finditer(r'<path[^>]*?/>',s):
    t=m.group(0)
    if 'data-layer="walls"' in t or 'context' in t or 'floor-L0' in t:
        d=re.search(r' d="([^"]+)"',t).group(1)
        for sub in d.split('M')[1:]:
            p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
            if 'Z' in sub:p.append(p[0])
            if len(p)>1:L.append(LineString(p))
W=unary_union(L).buffer(1.5)
from shapely.prepared import prep
C=prep(W)
T=Point(1245,953)
for name,w,h in (('single',236,44),('two lines',117,88),('two lines tight',110,78)):
    for rot in (0,-90) if name=='single' else (0,):
        r=[]
        for x in range(1000,1984,4):
            for y in range(640,1240,4):
                a,b=(w,h) if rot==0 else (h,w)
                bx=box(x-a/2-3,y-b/2-3,x+a/2+3,y+b/2+3)
                if bx.bounds[2]>1980 or C.intersects(bx):continue
                g=[k for k in range(64,2048,128) if y-b/2<k<y+b/2] if rot==0 else [k for k in range(64,2048,128) if x-a/2<k<x+a/2]
                r.append((round(bx.distance(T)),x,y,'grid' if g else ''))
        r.sort();print(name,rot,len(r),r[:4],[q for q in r if not q[3]][:4])
