import sys
from PIL import Image, ImageChops
import numpy as np
a=np.array(Image.open('scratch/before.png').convert('RGB')).astype(int);b=np.array(Image.open('preview/map.png').convert('RGB')).astype(int)
print(a.shape); d=np.abs(a-b).max(2)>2; k=a.shape[0]/2048
ys,xs=np.nonzero(d); print('changed box',xs.min()/k,ys.min()/k,xs.max()/k,ys.max()/k)
d=d.copy(); d[int(846*k):int(1274*k),int(774*k):int(1494*k)]=0
ys,xs=np.nonzero(d); print('outside central box:',len(xs), (xs.min()/k,ys.min()/k,xs.max()/k,ys.max()/k) if len(xs) else '')
