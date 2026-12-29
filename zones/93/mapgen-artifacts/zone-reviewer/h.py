import json,glob
import numpy as np
from PIL import Image
def H(m):
    f=glob.glob(f'maps/{m}/heightmap.*.json')[0];j=json.load(open(f))
    im=Image.open(f.replace('.json','.webp'));a=np.array(im).astype(float)
    if m==1: print(im.mode,im.size,a[2*1050,2*860],j['height'],j['range'])
    return (a[...,0] if a.ndim==3 else a)*j['range']['yalm_per_step']+j['height']['min'],a
# niche N: rows y from wall inwards, centre column relative
for m,x0,y0 in[(1,858,983),(2,858,1110),(10,1050,917),(14,1050,919),(16,1050,982),(18,986,918),(13,1050,855)]:
    h,a=H(m);print('map',m)
    for dx in range(-24,33,4):
        print('%+3d'%dx,x0+dx,' '.join('%5.1f'%h[2*(y0+dy),2*(x0+dx)] for dy in range(1,26,2)))
