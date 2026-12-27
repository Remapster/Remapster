import json,glob,re,os
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
from scipy import ndimage as ni
j=json.load(open('texturemap.field.json')); print({k:v for k,v in j.items() if k not in('empty',)} if 1 else '')
X0,Y0,X1,Y1=736,540,1360,1340; S=4
# texture 16 px/px, tiles 2048 => 128 px of map each
rgb=np.zeros(((Y1-Y0)*S,(X1-X0)*S,3),np.uint8)+250
for f in glob.glob('texturemap.field.*_*.webp'):
    b,a=map(int,re.search(r'\.(\d+)_(\d+)\.webp',f).groups())
    im=Image.open(f).convert('RGB'); 
    im=im.resize((128*S,128*S),Image.BOX); A=np.array(im)
    ox,oy=(a*128-X0)*S,(b*128-Y0)*S
    x0,y0=max(ox,0),max(oy,0); x1,y1=min(ox+128*S,rgb.shape[1]),min(oy+128*S,rgb.shape[0])
    if x1>x0 and y1>y0: rgb[y0:y1,x0:x1]=A[y0-oy:y1-oy,x0-ox:x1-ox]
Image.fromarray(rgb).save('scratch/rgb.png'); np.save('scratch/rgb.npy',rgb)
h=np.array(Image.open('heightmap.field.webp').convert('RGBA')); print(h.shape,h[3500,3900])
H=-16.95+h[...,0]*0.2525; H[h[...,3]==0]=np.nan
H=H[Y0*4:Y1*4,X0*4:X1*4]; np.save('scratch/H.npy',H)
