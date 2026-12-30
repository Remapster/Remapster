# lowest crest of a gap and steepest slope on the easiest way over it, north to south
import numpy as np, heapq
from PIL import Image
from scipy import ndimage as nd
im=np.array(Image.open('heightmap.L0.webp')); print(im.shape,im.dtype)
al=im[...,3]>0; H=im[...,0].astype(float)/255*107.063-5.09
G={'spur':(846,930,857,995),'spur a':(846,925,852,1000),'spur b':(851,925,858,1000),'east hill to cliff':(1206,1180,1225,1250),'tested':(934,1250,948,1310),
'tested G-8 north':(903,965,922,1020),'tested H-8':(1028,1000,1048,1050),
'untested F-8 spur to rock 852':(846,930,857,995),
'untested 936-984':(936,970,984,1020),'untested H-8 to east cliff':(1064,1000,1130,1050),'untested rock 1031 to 1048':(1032,1100,1080,1200)}
for SG in (1.5,2.5,4):
 print('smooth',SG)
 for n,(a,b,c,d) in G.items():
     h=H[b*4:d*4,a*4:c*4].copy(); m=al[b*4:d*4,a*4:c*4]
     i=nd.distance_transform_edt(~m,return_distances=False,return_indices=True); h=h[tuple(i)]
     h=nd.gaussian_filter(h,SG); gy,gx=np.gradient(h,.3125); s=np.degrees(np.arctan(np.hypot(gx,gy)))
     D=np.full(h.shape,1e9); q=[(s[0,x],0,x) for x in range(h.shape[1])]
     for v,y,x in q: D[y,x]=v
     heapq.heapify(q)
     while q:
         v,y,x=heapq.heappop(q)
         if v>D[y,x]: continue
         for Y,X in ((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
             if 0<=Y<h.shape[0] and 0<=X<h.shape[1]:
                 k=max(v,s[Y,X])
                 if k<D[Y,X]: D[Y,X]=k; heapq.heappush(q,(k,Y,X))
     print(n,'| void share',round(1-m.mean(),2),'| crest min',round(h.max(0).min(),1),'foot',round(h[0].mean(),1),round(h[-1].mean(),1),'| easiest way over, steepest deg',round(D[-1].min(),1))
 