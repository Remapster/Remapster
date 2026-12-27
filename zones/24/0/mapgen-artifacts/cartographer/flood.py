import numpy as np
from PIL import Image
from scipy import ndimage as nd
Image.MAX_IMAGE_PIXELS=None
X0,Y0,X1,Y1=560,660,1560,1330
a=np.array(Image.open('heightmap.field.webp'))[Y0*4:Y1*4,X0*4:X1*4]
ok=a[...,3]>0; h=-15.95+a[...,0]*.27333
hf=np.where(ok,h,-40); hs=nd.gaussian_filter(hf,1.2)
gy,gx=np.gradient(hs,1/3.2); s=np.degrees(np.arctan(np.hypot(gx,gy)))
gm=Image.open('gamemap.webp').convert('RGB').resize((2048,2048),3)
gm=np.array(gm)[Y0+1:Y1+1,X0+2:X1+2]; 
seeds=[(760,900),(1400,880),(678,1040),(630,1078),(850,1225),(800,1230),(1440,1034),(1329,1000),(860,717),(1370,813)]
cols=[(255,0,0),(255,160,0),(0,160,0),(0,80,255)]
out=np.array(Image.fromarray(gm).resize(((X1-X0)*2,(Y1-Y0)*2)))
for t,c in zip((34,40,46,52),cols):
    m=ok&(s<t)&(h>-12); m=nd.binary_opening(m,iterations=2)
    l,n=nd.label(m); 
    ids=[l[int((y-Y0)*4),int((x-X0)*4)] for x,y in seeds]; print(t,ids,[int((l==i).sum()/16) if i else 0 for i in ids])
    r=np.isin(l,[i for i in ids if i]); r=nd.binary_closing(r,iterations=5); r=nd.binary_fill_holes(r)if 0 else r
    np.save(f'scratch/r{t}.npy',r)
    e=(r^nd.binary_erosion(r,iterations=2))[::2,::2]; out[e]=c
Image.fromarray(out).save('scratch/flood.png')
