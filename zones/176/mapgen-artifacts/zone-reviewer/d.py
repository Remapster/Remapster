from PIL import Image
import numpy as np
a=np.asarray(Image.open('maps/1/heightmap.caves.webp'))[...,0]; b=np.asarray(Image.open('maps/3/heightmap.cave.webp'))[...,0]
f=lambda x,y0,y1,x0,x1:np.median(x[y0:y1,x0:x1])
print('m1 deck',f(a,695,745,370,405)*.3769,'ground',f(a,700,745,415,430)*.3769)
print('m3 deck',f(b,1270,1300,440,490)*.198,'ground',f(b,1310,1325,445,490)*.198)
print('m1 profile y=742',a[742,395:425]); print('m3 profile x=460',b[1295:1318,460])
