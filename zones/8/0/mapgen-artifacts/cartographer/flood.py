import sys; sys.path.insert(0,'.')
import numpy as np, measure
from scipy import ndimage as nd
from PIL import Image
U0,V0,U1,V1=440,560,1620,1500
r=measure.heights('gully',U0,V0,U1,V1)
h=r[0] if isinstance(r,tuple) else r
h=np.array(h,float); print(h.shape,np.nanmin(h),np.nanmax(h))
hs=nd.median_filter(np.where(np.isnan(h),99,h),3)
w=(~np.isnan(h)).astype(float); g=nd.gaussian_filter(np.nan_to_num(h)*w,1.5)/np.maximum(nd.gaussian_filter(w,1.5),1e-3)
gy,gx=np.gradient(g); s=np.hypot(gx,gy)*3.2
np.save('scratch/h.npy',hs); 
im=np.zeros(h.shape+(3,),np.uint8)
im[s<.35]=(235,235,210); im[(s>=.35)&(s<.7)]=(190,210,140); im[(s>=.7)&(s<1)]=(240,170,60); im[(s>=1)&(s<2)]=(200,60,40); im[s>=2]=(60,10,10)
im[np.isnan(h)]=(120,120,130)
ok=(s<1)&~np.isnan(h)
l,n=nd.label(ok); k=l[760-V0,1060-U0]; f=l==k
im[f]=(im[f]*0.6+np.array([0,90,160])*.4).astype(np.uint8)
np.save('scratch/f.npy',f)
Image.fromarray(im).save('scratch/slope.png')
for n,b in dict(a=(820,640,1260,960),b=(740,890,1160,1240),c=(860,1100,1140,1480),d=(1130,880,1560,1200),e=(1280,1080,1600,1420)).items():
    c=Image.fromarray(im).crop((b[0]-U0,b[1]-V0,b[2]-U0,b[3]-V0)); c=c.resize((c.width*3,c.height*3),0)
    from PIL import ImageDraw
    d=ImageDraw.Draw(c)
    for x in range((b[0]+19)//20*20,b[2],20):
        d.line([((x-b[0])*3,0),((x-b[0])*3,c.height)],fill=(150,150,150)); 
        if x%40==0:d.text(((x-b[0])*3+2,2),str(x),fill=(255,0,255))
    for y in range((b[1]+19)//20*20,b[3],20):
        d.line([(0,(y-b[1])*3),(c.width,(y-b[1])*3)],fill=(150,150,150))
        if y%40==0:d.text((2,(y-b[1])*3+2),str(y),fill=(255,0,255))
    c.save(f'scratch/slope-{n}.png')
