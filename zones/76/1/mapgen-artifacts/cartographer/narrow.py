"""Sets the two sides of every doorway 4 px (was 5) from its middle; keeps every id."""
import re
# (middle x, middle y, v = way runs north-south / h = east-west); half the map, mirrored about x 1024
D=[(1024,800,'v'),(1024,992,'v'),(1024,1184,'v'),(1024,1248,'v')]
W=[(992,832,'h'),(960,864,'v'),(960,928,'v'),(928,960,'h'),(864,960,'h'),(832,992,'v'),(800,1024,'h'),(864,1024,'h'),
 (800,896,'h'),(768,928,'v'),(768,992,'v'),(896,1056,'v'),(896,1120,'v'),(832,1056,'v'),(832,1120,'v'),(832,1184,'v'),
 (832,1248,'v'),(864,1280,'h'),(992,1280,'h')]
D+=W+[(2048-x,y,k) for x,y,k in W]
move={}
for x,y,k in D:
    for a in(-1,1):
        for b in(-3,3):
            p,q=((x+5*a,y+b),(x+4*a,y+b)) if k=='v' else ((x+b,y+5*a),(x+b,y+4*a))
            move[p]=q
s=open('out/drawing.svg').read(); hit={}
def f(m):
    p=(int(m[1]),int(m[2])); q=move.get(p)
    if not q: return m[0]
    hit[p]=hit.get(p,0)+1; return f'{q[0]},{q[1]}'
s=re.sub(r' d="[^"]+"',lambda m:re.sub(r'(\d+),(\d+)',f,m[0]),s)
open('out/drawing.svg','w').write(s)
print(len(D),'doorways',len(move),'corners; not found:',set(move)-set(hit)); 
from collections import Counter; print('points per corner',Counter(hit.values()), [p for p in hit if hit[p]!=3])
