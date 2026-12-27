import sys;sys.path.insert(0,'.')
import numpy as np,pickle,measure
from PIL import Image,ImageDraw
try: h=measure.heights('caves',0,0,2048,2048)
except Exception as e: print(repr(e)); raise
h=np.array(h,dtype=float) if not isinstance(h,tuple) else np.array(h[0],dtype=float)
print(h.shape)
np.save('scratch/h.npy',h)
g=np.zeros(h.shape)
for dy,dx in ((0,1),(1,0),(1,1)):
    a=h[:h.shape[0]-dy,:h.shape[1]-dx];b=h[dy:,dx:]
    s=np.nan_to_num(np.abs(a-b))
    g[:s.shape[0],:s.shape[1]]=np.maximum(g[:s.shape[0],:s.shape[1]],s)
im=np.full(h.shape+(3,),255,np.uint8)
im[~np.isnan(h)]=(200,210,220)
im[g>0.6]=(240,190,60); im[g>1.0]=(220,30,30)
im=Image.fromarray(im)
im.crop((60,440,1060,1000)).resize((2000,1120),0).save('scratch/s1.png')
im.crop((860,840,1860,1580)).resize((2000,1480),0).save('scratch/s2.png')
