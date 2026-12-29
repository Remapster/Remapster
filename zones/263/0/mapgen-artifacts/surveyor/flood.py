# how steep is the way from the path (about 0 yalm) up to the grass (about 7.5)?
import numpy as np
from PIL import Image
from scipy import ndimage as nd
a=np.asarray(Image.open('views/forest-depth-200-225-60.png').convert('RGB')).astype(float)
L=a[34:1234,34:1234]@np.array([.299,.587,.114])   # 20 px per map unit = 4 px per yalm
h=(L-87.65)/(145.83-87.65)*8.4-0.5
h=nd.grey_opening(h,size=9)       # takes plants off
h=nd.uniform_filter(h,3)[::2,::2] # 2 px per yalm
print('height histogram',np.histogram(h,bins=range(-4,14)))
seed=(int((258-225)*10),int((220-200)*10))
gy,gx=np.gradient(h,0.5); g=np.hypot(gx,gy)
for deg in (30,35,40,45,50,55,60,65):
    ok=g<np.tan(np.radians(deg))
    lab,n=nd.label(ok); r=lab==lab[seed]
    top=(h>6.5)
    print(deg,'deg: path reached %.2f, grass top reached %.2f'%((r&(h<1.5)).sum()/(h<1.5).sum(),(r&top).sum()/top.sum()))
