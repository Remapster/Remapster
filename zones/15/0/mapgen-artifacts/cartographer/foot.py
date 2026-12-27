import sys; sys.path.insert(0,'.')
import numpy as np
from scipy import ndimage as nd
from PIL import Image, ImageDraw
U0,V0=432,336
f=np.load('scratch/h.npy'); nan=~np.isfinite(f)
g=np.where(nan,150,f)
g=nd.median_filter(g,5); g=nd.gaussian_filter(g,3.5)
gy,gx=np.gradient(g,1/3.2); s=np.hypot(gx,gy)
T=float(sys.argv[1]); 
m=(s<T)&~nan
# trees: small steep blobs inside -> fill later. Opening of 1.6px radius to stop leaks
r=int(float(sys.argv[2])*4)
d=nd.distance_transform_edt(m)>r
lab,n=nd.label(d)
seeds=[(1157,1723),(894,1270),(510,950),(926,790),(1218,546),(1406,958),(1360,1400)]
ids={lab[(y-V0)*4,(x-U0)*4] for x,y in seeds}; print([lab[(y-V0)*4,(x-U0)*4] for x,y in seeds])
c=np.isin(lab,[i for i in ids if i])
c=nd.distance_transform_edt(~c)<=r+0.5
np.save('scratch/mask.npy',c)
im=Image.open('views/texture.highlands-0-0-2048-2048-x1-ids-ruler.png').convert('RGB').crop((38+U0,58+V0,38+1584,58+1776)).resize((2304,2880))
b=c[::2,::2]; e=b^nd.binary_erosion(b,iterations=2)
a=np.array(im); a[e]=(255,0,0); Image.fromarray(a).save('scratch/foot.png')
