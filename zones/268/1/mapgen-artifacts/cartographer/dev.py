import json,re
from shapely.geometry import *
from shapely.ops import unary_union
src=open('scratch/build.py').read().split('from shapely.geometry')[0]
exec(src)
d=json.load(open('scratch/outline.json'))
def rings(s): return [LineString([tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',r)]+[]) for r in s.split('Z') if r.strip()]
import shapely
rs=[]
for f in d['floors'][:3]:
    for r in rings(f['d']): rs.append(LinearRing(r.coords))
U=unary_union(rs)
for k,c in C.items():
    L=LineString(c); run=[]
    s=0
    while s<=L.length:
        p=L.interpolate(s); e=p.distance(U)
        if e>3.2: run.append((e,p))
        elif run:
            m=max(run,key=lambda t:t[0]); q=shapely.ops.nearest_points(U,m[1])[0]
            print(k,f'{len(run)*2}px off {m[0]:.1f} at {m[1].x:.0f},{m[1].y:.0f} -> data {q.x:.0f},{q.y:.0f}'); run=[]
        s+=2
