import re
from shapely.geometry import LineString
s=open('drawing.svg').read();R=[];A=[]
for t in re.findall(r'<path[^>]*>',s):
    i=re.search(r'\bid="([^"]+)"',t); d=re.search(r'\sd="([^"]+)"',t)
    if not i or not d: continue
    n=[float(v) for v in re.findall(r'-?\d+\.?\d*',d.group(1))]; p=list(zip(n[::2],n[1::2]))
    if len(p)<2: continue
    if 'rm-s-slope' in t: A.append((i.group(1),LineString(p)))
    elif 'data-layer="walls"' in t: R.append((i.group(1),LineString(p+([p[0]] if 'Z' in d.group(1) else []))))
for a,l in A:
    for r,m in R:
        q=l.distance(m)
        if q<3: print(a,r,round(q,2))
