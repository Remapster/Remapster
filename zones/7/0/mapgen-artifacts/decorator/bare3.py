import sys; sys.path.insert(0,'scratch'); sys.path.insert(0,'.')
from tor import *
import numpy as np, math
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
im=np.asarray(Image.open('heightmap.land.webp').convert('RGBA')); 
def H(x,y):
    v=im[int(y*4),int(x*4)]; return None if v[3]==0 else -42.58+(int(v[0])-1)*.3333
print('check',H(1258,1055),H(1364,1092),H(1332,1176))
P=load(); F=unary_union([g for _,g in all_floor()]); B=F.boundary.buffer(.05)
bad=[];n=0;rows=[]
for i,g in P.items():
    e=g.boundary.difference(B)
    for l in getattr(e,'geoms',[e]):
        if l.length<.3: continue
        for k in range(max(1,int(l.length/.5))):
            t=(k+.5)*.5
            if t>l.length: break
            a=l.interpolate(max(0,t-.3));b=l.interpolate(min(l.length,t+.3));m=l.interpolate(t);d=math.hypot(b.x-a.x,b.y-a.y) or 1
            nx,ny=-(b.y-a.y)/d,(b.x-a.x)/d
            hs=[H(m.x+nx*s,m.y+ny*s) for s in (-.75,-.5,-.25,0,.25,.5,.75)]
            n+=1
            st=max((abs(p-q) if None not in(p,q) else 9) for p,q in zip(hs,hs[1:]))
            rows.append((st,i,round(m.x,1),round(m.y,1),[None if h is None else round(h,1) for h in hs]))
print(n, 'points; step over a quarter px (0.31 yalm):')
for lim in (.5,1,1.5,2,4,8): print('>',lim,sum(r[0]>lim for r in rows))
for r in sorted(rows,reverse=True)[:40]: print(r)
