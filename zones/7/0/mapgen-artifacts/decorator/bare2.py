import sys; sys.path.insert(0,'scratch')
from tor import *
import subprocess, json, math
P=load(); F=unary_union([g for _,g in all_floor()])
T=unary_union(list(P.values()))
B=F.boundary.buffer(.05)
rows=[];pts=[]
for i,g in P.items():
    e=g.boundary.difference(B)
    for l in getattr(e,'geoms',[e]):
        if l.length<.8: continue
        n=max(1,int(l.length/1.5))
        for k in range(n):
            t=(k+.5)/n*l.length; a=l.interpolate(t-.15);b=l.interpolate(t+.15);d=math.hypot(b.x-a.x,b.y-a.y) or 1
            nx,ny=-(b.y-a.y)/d,(b.x-a.x)/d; m=l.interpolate(t)
            pts.append((i,m,nx,ny))
args=[]
for i,m,nx,ny in pts:
    for s in (-1,-.4,.4,1): args+=[f'{m.x+nx*s:.2f}',f'{m.y+ny*s:.2f}']
r=[]
for k in range(0,len(args),1600):
    o=subprocess.run(['./mgpy','measure.py','at','--json']+args[k:k+1600],capture_output=True,text=True); 
    if k==0: print(o.stdout[:300],o.stderr[:300])
    r.append(json.loads(o.stdout))
json.dump([[(i,round(m.x,1),round(m.y,1)) for i,m,_,_ in pts],r],open('scratch/bare.json','w'))
print(len(pts))
