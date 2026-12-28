import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
Image.MAX_IMAGE_PIXELS=None
X0,Y0,X1,Y1=640,610,1360,1360
a=np.asarray(Image.open('heightmap.ground.webp'))[Y0*4:Y1*4,X0*4:X1*4].astype(float)
ok=a[...,3]>0
h=-.45+a[...,0]*.2945
# to 0.5px cells by median
h[~ok]=np.nan
H=h.reshape(h.shape[0]//2,2,h.shape[1]//2,2).transpose(0,2,1,3).reshape(h.shape[0]//2,-1,4)
import warnings;warnings.simplefilter('ignore')
H=np.nanmedian(H,2); bad=np.isnan(H)
idx=nd.distance_transform_edt(bad,return_distances=False,return_indices=True)
H=H[tuple(idx)]
H=nd.median_filter(H,5); G=nd.gaussian_filter(H,1.2)
gy,gx=np.gradient(G,0.625)
s=np.degrees(np.arctan(np.hypot(gx,gy)))
np.savez_compressed('scratch/h.npz',G=G,s=s,bad=bad)
v=np.clip(s/50*255,0,255).astype(np.uint8); v[bad]=255
im=Image.fromarray(v).resize((1440,1500))
d=ImageDraw.Draw(im)
for x in range(700,1360,100): d.line([((x-X0)*2,0),((x-X0)*2,1500)],fill=90); d.text(((x-X0)*2+2,2),str(x),fill=255)
for y in range(700,1360,100): d.line([(0,(y-Y0)*2),(1440,(y-Y0)*2)],fill=90); d.text((2,(y-Y0)*2+2),str(y),fill=255)
im.save('scratch/slope.png')
