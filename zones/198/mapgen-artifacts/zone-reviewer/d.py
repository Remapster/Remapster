import json
from PIL import Image
import numpy as np
H={}
for m,t in((15,'cave'),(16,'caves')):
    j=json.load(open(f'maps/{m}/heightmap.{t}.json'));a=np.array(Image.open(f'maps/{m}/heightmap.{t}.webp'))
    h=j['height']['min']+a[...,0]*j['range']['yalm_per_step']; h[a[...,3]==0]=np.nan
    H[m]=h; print(m,a[2000,2560],a[1864,1458])
def b(m,x0,y0,x1,y1): return H[m][y0*2:y1*2,x0*2:x1*2]
for n,x in dict(w1=(750,966,764,980),w2=(813,1119,826,1130),w3=(1118,1030,1130,1043),w4=(1220,876,1234,890),w5=(1412,836,1428,850)).items():
    for m in(15,16):
        c=b(m,*x); print(n,m,'min',np.nanmin(c) if np.isfinite(c).any() else None,'med',np.nanmedian(c) if np.isfinite(c).any() else None, 'area<-1.5below med yalm2',(c<np.nanmedian(c)-1.5).sum()/10.24)
for n,x in dict(crackA=(715,920,745,945),crackB=(935,1145,960,1175)).items():
    c=b(16,*x);print(n,np.nanmin(c),np.nanmedian(c),(c<np.nanmedian(c)-1.5).sum()/10.24)
    ys,xs=np.where(c<np.nanmedian(c)-1.5);print(x[0]+xs.min()/2,x[1]+ys.min()/2,x[0]+xs.max()/2,x[1]+ys.max()/2)
print(np.round(H[16][1864,1430:1490:3],1)); print(np.round(H[16][1840:1890:3,1458],1))
# ledges
print(np.round(H[15][1476,2470:2560:4],1));print(np.round(H[15][2242,2870:2950:4],1));print(np.round(H[15][1850,2740:2830:4],1));print(np.round(H[16][2242,1980:2040:3],1))
