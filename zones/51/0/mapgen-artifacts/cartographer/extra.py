import numpy as np, json
from shapely.geometry import LineString
r=np.load('scratch/rng.npy'); X0,Y0=320,250; out=[]
for x0,y0,x1,y1 in ((690,1481,700,1529),(533,1160,541,1198),(805,1138,815,1174),(913,853,939,882)):
    a=r[(y0-Y0)*4:(y1-Y0)*4,(x0-X0)*4:(x1-X0)*4]; a=np.where((a>1.1)&(a<200),a,0); P=[]
    if y1-y0>=x1-x0:
        for i in range(0,a.shape[0],8):
            b=a[i:i+8].sum(0)
            if b.sum(): P.append((x0+(b*np.arange(len(b))).sum()/b.sum()/4,y0+i/4+1))
    else:
        for i in range(0,a.shape[1],8):
            b=a[:,i:i+8].sum(1)
            if b.sum(): P.append((x0+i/4+1,y0+(b*np.arange(len(b))).sum()/b.sum()/4))
    out.append([(round(x),round(y)) for x,y in LineString(P).simplify(1.5).coords]); print(out[-1])
json.dump(out,open('scratch/extra.json','w'))
