import sys; sys.path.insert(0,'scratch')
from tor import *
import json, itertools
A=dict(all_floor()); P=load()
W=json.load(open('walkable.geojson')); print(W.keys(), len(W['features']), str(W['features'][0]['properties'])[:400], str(W['features'][0]['geometry'])[:200])
rows=[]
for i,g in P.items():
    for j,h in A.items():
        if j<=i and j in P or j==i: continue
        if g.distance(h)>.01: continue
        s=g.boundary.intersection(h.boundary.buffer(.04))
        if s.length>.3: rows.append((round(s.length,1),i,j,[round(v) for v in s.bounds]))
rows.sort(reverse=True); print(len(rows), sum(r[0] for r in rows)); print(*rows[:25],sep='\n')
