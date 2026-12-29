import json,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
j=json.load(open('heightmap.field.json'))
a=np.asarray(Image.open('heightmap.field.webp'))
print(a[4000,4000],a[3000,2600],a[1,1])
x0,y0,x1,y1=500,480,1560,1480
s=a[y0*4:y1*4,x0*4:x1*4].astype(float)
H=-16.53+s[...,0]/255*(87.57+16.53); H[s[...,3]<128]=np.nan
np.save('scratch/H.npy',H.astype('f4'))
v=H[np.isfinite(H)]
h,e=np.histogram(v,bins=np.arange(-17,88,1))
for a,b in zip(e,h):print(round(a),b,end='; ')
