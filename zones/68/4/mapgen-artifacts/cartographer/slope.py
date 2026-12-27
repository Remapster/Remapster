import numpy as np
from PIL import Image
im=np.array(Image.open('heightmap.cave.webp').convert('RGBA')).astype(float)
h=im[...,0]*.2294-44.94; h[im[...,3]==0]=np.nan
def show(x0,y0,x1,y1):
    print('rise in yalm*10 within a 2 px window (1.25 yalm)')
    print('     '+' '.join('%3d'%(x%1000) for x in range(x0,x1,2)))
    for y in range(y0,y1,2):
        r=[]
        for x in range(x0,x1,2):
            w=h[2*y-2:2*y+3,2*x-2:2*x+3]
            r.append('  .' if np.isnan(w).any() else '%3d'%round(10*(w.max()-w.min())))
        print(y,' '.join(r))
show(1034,1034,1084,1086); show(904,1048,946,1070)
