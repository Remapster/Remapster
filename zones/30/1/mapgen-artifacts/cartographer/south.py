from PIL import Image; import numpy as np
from scipy import ndimage as nd
import json
C=(1250,1390); W,H=3000,1000
def comps(h,fov):
    im=np.array(Image.open(f'views/view_1250_1390_yaw0_pitch-90_h{h}_ofzone.png').convert('RGB')).astype(int)
    m=np.abs(im-im[2,2]).sum(2)>20
    m[-40:]=False
    F=(W/2)/np.tan(np.radians(fov/2)); k=F/h/0.8   # img px per map px at z=0
    m=nd.binary_opening(m,iterations=max(2,int(3*k/2)))
    l,n=nd.label(m); return l,n,F,k,im
A=comps(1000,60);B=comps(3000,22)
out={}
for name,(x,y) in dict(s1=(888,1385),s2=(1180,1385),trap=(1260,1430),dia=(1280,1340),ell2=(1365,1390),s4=(1625,1385)).items():
    r=[]
    for (l,n,F,k,im),h in((A,1000),(B,3000)):
        ix=int(W/2+(x-C[0])*k);iy=int(H/2+(y-C[1])*k)
        i=l[iy,ix] if 0<=ix<W else 0
        ar=(l==i).sum() if i else 0
        r.append((i,ar,F,h))
    (i1,a1,F1,h1),(i2,a2,F2,h2)=r
    if a1 and a2:
        q=np.sqrt(a1/a2)*F2/F1      # =(h2-z)/(h1-z)
        z=(q*h1-h2)/(q-1)
        l=B[0]; s=F2/(h2-z)/0.8
        ys,xs=np.nonzero(l==i2)
        print(name,'z',round(z,1),'box',[round(v,1) for v in(C[0]+(xs.min()-W/2)/s,C[1]+(ys.min()-H/2)/s,C[0]+(xs.max()-W/2)/s,C[1]+(ys.max()-H/2)/s)],'px',a2)
    else: print(name,'missing',a1,a2)
