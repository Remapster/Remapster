import json,numpy as np
from PIL import Image
s=json.load(open('heightmap.L0.json'))['height']; im=np.asarray(Image.open('heightmap.L0.webp').convert('RGBA')).astype(float)
h=s['min']+im[...,0]/255*(s['max']-s['min']); h[im[...,3]==0]=0
F=(h>1.7)&(h<3.1)
for o in 'hv':
    A=F if o=='h' else F.T
    for k in range(120,540):
        p=3.2*k+1.6; c=int(p*2); B=A[c-1:c+2].any(0); idx=np.nonzero(B)[0]/2
        if len(idx)<3: continue
        g=np.split(idx,np.nonzero(np.diff(idx)>3.4)[0]+1)
        for r in g:
            if r[-1]-r[0]>=5 and len(r)>=4: print('H',o,round(p,1),r[0],r[-1]+.5,round(r[-1]-r[0],1),len(r))
