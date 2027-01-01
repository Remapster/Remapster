import glob,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
fs=sorted(glob.glob('scratch/tone_*.png'))
ims={f:np.array(Image.open(f).convert('RGB')).astype(int) for f in fs}
h=Image.open('heightmap.L0.webp');print('height mode',h.size,h.mode)
b=ims['scratch/tone_-60_60.png'];print(b.shape)
for f,a in ims.items():
  d=np.abs(a-b).max(2)>3
  ys,xs=np.nonzero(d);print(f,'px differing from -60/60:',d.sum())
  s=b.shape[0]/2048
  from collections import Counter
  c=Counter(zip((xs/s//64).astype(int),(ys/s//64).astype(int)));print('  64px tiles (x,y):',[(k[0]*64,k[1]*64,n) for k,n in c.most_common(14)])
