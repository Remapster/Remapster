from PIL import Image
import numpy as np
P={1:[(804,1371),(1245,1371)],2:[(478,610),(445,642),(734,866)],3:[(804,934),(1244,858)],5:[(932,987),(965,954)],15:[(1315,922),(1348,890)]}
O={1:(-4,-1),2:(-1,-5),3:(2,-1),5:(-2,-1),15:(-1,-3)}
for m,ps in P.items():
    im=np.asarray(Image.open(f'maps/{m}/gamemap.webp').convert('RGB')).astype(float); print(m,im.shape,end=' ')
    for x,y in ps:
        s=im.shape[0]/2048; ix,iy=int((x-O[m][0])*s),int((y-O[m][1])*s)
        a=im[iy-2:iy+3,ix-2:ix+3].reshape(-1,3).mean(0); print((x,y),a.round(),'r-b',round(a[0]-a[2]),end=' ')
    print()
