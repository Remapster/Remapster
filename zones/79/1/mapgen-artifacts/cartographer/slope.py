import sys,re,os
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import median_filter,gaussian_filter
Image.MAX_IMAGE_PIXELS=None
a=np.asarray(Image.open('heightmap.surface.webp')).astype(float)[...,0]*0.3596-18.45
Z=4
def pic(n,x0,y0,x1,y1):
    h=median_filter(a[y0*4:y1*4,x0*4:x1*4],9); h=gaussian_filter(h,2)
    gy,gx=np.gradient(h); s=np.hypot(gx,gy)*3.2  # rise per yalm
    v=np.clip(s/1.5,0,1)
    im=np.stack([255*(1-v),255*(1-v*.8),255*(1-v*.4)],-1).astype('uint8')
    im=Image.fromarray(im); d=ImageDraw.Draw(im)
    for x in range((x0+19)//20*20,x1,20): d.line([((x-x0)*Z,0),((x-x0)*Z,im.height)],fill=(230,210,190)); d.text(((x-x0)*Z+1,1),str(x),fill=(200,0,0))
    for y in range((y0+19)//20*20,y1,20): d.line([(0,(y-y0)*Z),(im.width,(y-y0)*Z)],fill=(230,210,190)); d.text((1,(y-y0)*Z+1),str(y),fill=(200,0,0))
    if os.path.exists('out/drawing.svg'):
        for m in re.finditer(r'<path[^>]*data-layer="(walls|interiors|floor-L0)"[^>]* d="([^"]*)"',open('out/drawing.svg').read()):
            if m[1]=='floor-L0' and 'paper' not in m[0]: continue
            for sub in m[2].split('M')[1:]:
                p=[tuple((float(q)-o)*Z for q,o in zip(c.split(','),(x0,y0))) for c in re.findall(r'[\d.]+,[\d.]+',sub)]
                if 'Z' in sub: p.append(p[0])
                d.line(p,fill=(220,0,0) if m[1]!='floor-L0' else (0,140,0),width=2)
    im.save(f'scratch/slope-{n}.png')
pic('ne',1070,630,1460,1100); pic('s',930,1030,1300,1410); pic('w',510,1080,870,1430)
