import json,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as N
z=np.load('scratch/seg.npz');l,W,h,val,rng=[z[k] for k in('l','W','h','val','rng')]
ub=np.array(Image.open('heightmap.under-bridges.webp'));vu=ub[...,3]>0;hu=-29+ub[...,0]*.3369
n=l.max();s=np.bincount(l.ravel())
Wf=N.binary_closing(W,iterations=2)
# water: ground without walkable floor inside the brief's boxes
wat=np.zeros_like(W)
wbox=[(774,806,890,923,-12.4),(1289,1054,1414,1192,-15),(696,1001,790,1122,-15),(1080,1001,1207,1085,-15),(552,1044,581,1079,-6)]
w0=W.copy()
for a,b,c,d,t in wbox:
    sl=np.s_[b*2:d*2,a*2:c*2]
    x=vu[sl]&(hu[sl]<=t)&(~Wf[sl])
    wat[sl]|=x
wat=N.binary_opening(wat,iterations=3)
wat=N.binary_closing(wat,iterations=6)
wl,wn=N.label(wat);ws=np.bincount(wl.ravel())
wat=(ws>300)[wl]&(wl>0)
# shelves and pockets
out=N.binary_dilation(~N.binary_fill_holes(W|wat)|~(W|wat)&~wat,iterations=5)
shelf=np.zeros_like(W);pocket=np.zeros_like(W);info=[]
big=(s>95/.0977)[l]&(l>0)
for i in [47,188,166]: big[l==i]=0
ob=N.find_objects(l)
for i in range(1,n+1):
    if s[i]<25 or (s[i]>95/.0977 and i not in(47,188,166)): continue
    sl=tuple(slice(max(0,q.start-12),q.stop+12) for q in ob[i-1])
    m=l[sl]==i
    if not (m&out[sl]).any() or i in (166,298,77,328,177): continue
    near=N.binary_dilation(m,iterations=8)&big[sl]
    if not near.any(): 
        info.append(('lone',i));continue
    d=np.median(h[sl][m])-np.median(h[sl][near])
    (shelf if d>1 else pocket)[sl]|=m
    info.append((round(d,1),i,ob[i-1][1].start//2,ob[i-1][0].start//2,round(s[i]*.0977)))
print(info)
# grow shelves over their steep front
sg=N.binary_dilation(shelf,iterations=2)&~big
np.savez_compressed('scratch/m.npz',wat=wat,sg=sg,pocket=pocket,Wf=Wf,hu=hu,vu=vu)
