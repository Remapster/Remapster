import re,shapely
from shapely.geometry import Point,Polygon
import subprocess,collections
s=open('out/drawing.svg').read()
isl={}
for n,d in re.findall(r'data-name="(Island [^"]+)">\s*<path id="floor[^>]* d="([^"]+)"',s): isl[n]=Polygon([tuple(map(float,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',d)])
import json;j=json.load(open('scratch/drops.json'))
print(j.keys() if isinstance(j,dict) else type(j)); rows=next(v for v in (j.values() if isinstance(j,dict) else [j]) if isinstance(v,list) and len(v)>50)
print(rows[0])
c=collections.Counter();deep=[]
for r in rows:
    q=[v for v in r.values() if isinstance(v,list) and len(v)==2 and all(isinstance(x,(int,float)) for x in v)]
    nums=r.get('from') or r.get('a') or (q[0] if q else None)
    if not nums: continue
    p=Point(nums[:2])
    for n,g in isl.items():
        if g.contains(p):
            e=g.exterior.distance(p); c['rim<5' if e<5 else 'inside']+=1
            if e>=5: deep.append((n,round(p.x),round(p.y),round(e),{k:v for k,v in r.items() if isinstance(v,(int,float))}))
            break
    else: c['outside']+=1
print(c); print(*deep[:40],sep='\n')
