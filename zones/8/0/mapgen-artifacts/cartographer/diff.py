import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
a=np.asarray(Image.open('views/view_1060_770_yaw0_pitch-90_h1000.png').convert('RGB'),float)
b=np.asarray(Image.open('views/texture.gully-900-610-1220-930-x4.png').convert('RGB'),float); print(a.shape,b.shape)
b=b[:1280,:1280]
def hp(q): q=nd.gaussian_filter(q.mean(2),1.5); return q-nd.gaussian_filter(q,8)
A,B=hp(a),hp(b); m=lambda q:nd.gaussian_filter(q,7)
c=m(A*B)/np.sqrt(m(A*A)*m(B*B)+1)
im=Image.fromarray(np.uint8(np.clip((1-c)*127,0,255))).convert('RGB'); im.save('scratch/dd.png')
Image.fromarray(np.uint8(np.clip(np.abs(nd.gaussian_filter(a,(1,1,0))-nd.gaussian_filter(b,(1,1,0)))*5,0,255))).save('scratch/dd2.png')
