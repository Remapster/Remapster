import json
from PIL import Image
import numpy as np
for t,horiz in (('halls',1),('tunnel',0)):
    j=json.load(open(f'heightmap.{t}.json'));im=Image.open(f'heightmap.{t}.webp').convert('RGBA');a=np.array(im)
    k=a.shape[0]/2048; lo,hi=j['height']['min'],j['height']['max']
    print(t,a.shape)
    r=range(1204,1282,2) if horiz else range(1084,1284,2)
    out=[]
    for p in r:
        i=int(p*k); w=max(1,int(2*k))
        b=a[int(989*k):int(995*k),i:i+w] if horiz else a[i:i+w,int(1181*k):int(1187*k)]
        b=b[b[...,3]>0]
        out.append(f'{p}:'+('-' if not len(b) else f'{lo+np.median(b[:,0])/255*(hi-lo):.1f}'))
    print(' '.join(out))
