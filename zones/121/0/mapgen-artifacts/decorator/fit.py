import re
from shapely.geometry import LineString,box
from shapely.ops import unary_union
W=[]
for m in re.finditer(r'data-layer="walls" d="([^"]+)"',open('drawing.svg').read()):
    n=[float(v) for v in re.findall(r'-?\d+\.?\d*',m[1])]; p=list(zip(n[::2],n[1::2]))
    if m[1].endswith('Z'):p.append(p[0])
    W.append(LineString(p))
U=unary_union(W)
for w,h in ((250.1,44.1),(164,88)):
    r=[]
    for x in range(900,1130):
        for y in range(2440,2600):
            b=box(x,y/2,x+w,y/2+h); r.append((round(U.distance(b),2),x,y/2)) if y/2+h<1343 else 0
    r.sort(reverse=True); print(w,r[:6]); print([q for q in r if q[2]>=1249][:4])
