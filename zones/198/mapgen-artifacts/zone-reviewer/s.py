import json
from PIL import Image
import numpy as np
try:
    from scipy import ndimage as N
except ImportError: N=None
print('scipy',bool(N))
for m,t in((15,'cave'),(16,'caves')):
    j=json.load(open(f'maps/{m}/heightmap.{t}.json'));a=np.array(Image.open(f'maps/{m}/heightmap.{t}.webp'))
    h=j['height']['min']+a[...,0]*j['range']['yalm_per_step'];ok=a[...,3]>0
    s=h[::2,::2];o=ok[::2,::2]
    # blockwise local median in 48 px windows
    seen=[]
    for y in range(500,1400,12):
        for x in range(300,1800,12):
            w=s[y-20:y+20,x-20:x+20];k=o[y-20:y+20,x-20:x+20]
            if k.sum()<150: continue
            med=np.median(w[k]);low=k&(w<med-2.5);n=low.sum()
            if 15<n<250:
                ys,xs=np.where(low)
                if xs.min()>1 and ys.min()>1 and xs.max()<38 and ys.max()<38:
                    c=(x-20+int(xs.mean()),y-20+int(ys.mean()))
                    if all(abs(c[0]-q[0])+abs(c[1]-q[1])>16 for q in seen): seen.append(c);print(m,c,n,'px2 med',round(med,1),'min',round(w[low].min(),1))
