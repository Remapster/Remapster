import re
from shapely.geometry import LineString
from shapely.ops import nearest_points
s=open('out/drawing.svg').read()
W={m[1]:LineString([tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',m[2])]+([tuple(map(float,re.search(r'[\d.]+,[\d.]+',m[2])[0].split(',')))] if 'Z' in m[2] else [])) for m in re.finditer(r'<path id="((?:wall|ledge|chain)[^"]*)"[^>]* d="([^"]+)"',s)}
new=[k for k in W if re.match(r'ledge-3\d\d$|chain',k)]
seen=set()
for a in new:
    for b in W:
        if a==b or (b,a) in seen: continue
        seen.add((a,b)); D=W[a].distance(W[b])
        if D==0:
            x=W[a].intersection(W[b])
            if x.geom_type!='Point' or not any(x.distance(__import__('shapely').Point(p))<.5 for w in(a,b) for p in(W[w].coords[0],W[w].coords[-1])): print('CROSS',a,b,x)
        elif D<9: print('near',a,b,round(D,1),[tuple(round(c) for c in p.coords[0]) for p in nearest_points(W[a],W[b])])
from collections import Counter
C=Counter(p for w in W if w in new or w.startswith('ledge') or w=='wall-112' for p in (W[w].coords[0],W[w].coords[-1]))
print('free ends',[(p,round(min(W[w].distance(__import__('shapely').Point(p)) for w in W if p not in(W[w].coords[0],W[w].coords[-1])),1)) for p,c in C.items() if c==1])
