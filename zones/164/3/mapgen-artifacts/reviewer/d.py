from PIL import Image
import numpy as np
im=Image.open('scratch/drops.img');print(im.size,im.mode)
a=np.array(im.convert('RGBA')).astype(int)
for c in range(4): print(c,a[...,c].min(),a[...,c].max())
v=a[...,0];ys,xs=np.where(v>0)
if len(xs): print(xs.min(),xs.max(),ys.min(),ys.max(),len(xs))
import json
h=json.load(open('heightmap.L0.json'));print(str(h)[:600])
