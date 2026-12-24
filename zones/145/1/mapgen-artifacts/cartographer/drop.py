import sys,numpy as np
sys.path.insert(0,'.')
import measure
from scipy import ndimage as nd
from PIL import Image
def show(b,out,z):
    u0,v0,u1,v1=b
    r=measure.heights('ground',u0,v0,u1,v1); h=r[0] if isinstance(r,tuple) else r
    h=np.array(h,float); print(h.shape,np.nanmin(h),np.nanmax(h))
    h=np.where(np.isnan(h),30,h)
    k=5   # 2.5 px ~1.5 yalm
    d=nd.maximum_filter(h,k)-nd.minimum_filter(h,k)
    im=np.zeros(h.shape+(3,),'uint8')+240
    im[d>1.2]=(255,200,120); im[d>1.8]=(230,90,40); im[d>2.6]=(90,0,0)
    g=np.clip((h+6)/16*255,0,255).astype('uint8')
    im=(im*.7+g[...,None]*.3).astype('uint8')
    im=Image.fromarray(im).resize((im.shape[1]*z,im.shape[0]*z),0)
    from PIL import ImageDraw
    dr=ImageDraw.Draw(im); s=im.size[0]/(u1-u0)
    for x in range(u0//10*10,u1,10):
        dr.line([((x-u0)*s,0),((x-u0)*s,im.size[1])],fill=(120,160,220) if x%50 else (0,0,255)); dr.text(((x-u0)*s+1,0),str(x),fill=(0,0,0))
    for y in range(v0//10*10,v1,10):
        dr.line([(0,(y-v0)*s),(im.size[0],(y-v0)*s)],fill=(120,160,220) if y%50 else (0,0,255)); dr.text((0,(y-v0)*s),str(y),fill=(0,0,0))
    im.save(out)
show((790,1180,1070,1400),'scratch/d1.png',2)
show((1160,1170,1460,1530),'scratch/d2.png',2)
show((650,1360,950,1520),'scratch/d3.png',2)
show((960,1580,1200,1840),'scratch/d4.png',2)
show((780,530,1130,870),'scratch/d5.png',2)
