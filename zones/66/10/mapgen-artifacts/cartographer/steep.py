"""Height map helpers, and a picture of the steep places (looking only)."""
import numpy as np
from PIL import Image
from scipy import ndimage as ni
def load():
    im=np.asarray(Image.open('heightmap.grounds.webp').convert('RGBA')).astype(float)
    h=-25.96+im[...,0]/255*54.8
    h[im[...,3]<128]=np.nan
    return h
if __name__=='__main__':
    h=load()[1360:2700,1480:2740]
    g=np.where(np.isnan(h),-99,h)
    # rise within 3 pixels each way (about 1.9 yalm)
    hi=ni.maximum_filter(np.where(np.isnan(h),-99,h),3); lo=ni.minimum_filter(np.where(np.isnan(h),99,h),3)
    d=np.where(np.isnan(h),np.nan,hi-lo)
    out=np.full(h.shape+(3,),255,np.uint8)
    out[~np.isnan(h)]=(225,215,190)
    for t,c in ((.5,(250,200,120)),(.8,(240,140,60)),(1.2,(200,40,40)),(2,(60,0,60))):
        out[np.nan_to_num(d)>t]=c
    # hide walls' own noise
    Image.fromarray(out).save('scratch/steep.png')
