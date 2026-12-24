import json,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
from scipy import ndimage as nd
import sys; sys.path.insert(0,'.')
import measure
# heights at 2 samples per px
S=2
h=measure.heights('dunes',0,0,2048,2048)
f=h[0] if isinstance(h,tuple) else h
print(type(h), getattr(f,'shape',None), h[1:] if isinstance(h,tuple) else '')
f=np.asarray(f,float); f=f.reshape(4096,2,4096,2)
f=np.nanmean(f,axis=(1,3))
np.save('views/h.npy',f.astype('f4'))
