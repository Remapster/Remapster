import json
import numpy as np
from PIL import Image
im=np.array(Image.open('heightmap.palace.webp').convert('RGBA')).astype(int)
S=im.shape[0]/2048; print('scale',S, im.shape)
def line(f,a,b,n):
    out=[];p=None
    for i in range(n+1):
        t=i/n;x=a[0]+(b[0]-a[0])*t;y=a[1]+(b[1]-a[1])*t
        v=tuple(im[int(y*S),int(x*S)])
        if v!=p: out.append((round(x,1),round(y,1),v[0]))
        p=v
    print(f,out)
line('W',(1024,827),(1024,775),208)
line('N',(1045,766),(1130,766),340)
line('E',(1152,775),(1152,832),228)
b=im[int(738*S):int(836*S),int(996*S):int(1182*S)]
g=b[...,0]
k=(g*37)%200+40
Image.fromarray(np.where(b[...,3]>0,k,0).astype('uint8')).resize((186*8,98*8),0).save('views/bands.png')
