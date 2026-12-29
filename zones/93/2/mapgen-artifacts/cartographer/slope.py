import numpy as np
from PIL import Image
from scipy import ndimage as nd
im=np.array(Image.open('heightmap.mine.webp')).astype(float)
ok=im[...,3]>0; h=im[...,0]*0.2537-8.16
print(im[2400,1760],h[2400,1760])
def R(x0,y0,x1,y1,z,out):
    a=slice(int(y0*2),int(y1*2)),slice(int(x0*2),int(x1*2))
    H=h[a].copy();O=ok[a]
    k=5 # window 5 samples = 4 steps = 1.25 yalm
    hi=nd.maximum_filter(np.where(O,H,-99),k); lo=nd.minimum_filter(np.where(O,H,99),k)
    d=hi-lo
    c=np.full(H.shape+(3,),255,np.uint8)
    for t,col in [(0,(235,235,225)),(.8,(190,220,190)),(1.2,(240,220,120)),(1.6,(240,150,60)),(2.0,(200,40,40)),(3,(90,0,60))]:
        c[O&(d>=t)]=col
    Image.fromarray(c).resize((H.shape[1]*z,H.shape[0]*z),0).save(out)
R(784,1100,944,1262,4,'scratch/s1.png')
R(984,1172,1064,1256,6,'scratch/s2.png')
R(904,1030,1014,1080,6,'scratch/s3.png')
