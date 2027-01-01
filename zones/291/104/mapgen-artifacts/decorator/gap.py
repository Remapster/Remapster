from PIL import Image
import numpy as np
a=np.asarray(Image.open('preview/map.png').convert('RGB')).astype(int)
print(a.shape)
k=a.shape[0]/2048
L=a.sum(2)
# only bamboo ink: dark pixels; grid lines are excluded by position
d=L<480
for g in range(64,2048,128):
    c=int(g*k); w=int(4*k)+1
    d[c-w:c+w]=0; d[:,c-w:c+w]=0
S=np.pad(d.astype(int).cumsum(0).cumsum(1),((1,0),(1,0)))
def n(x0,y0,x1,y1):
    x0,y0,x1,y1=[int(v*k) for v in(x0,y0,x1,y1)]
    return S[y1,x1]-S[y0,x1]-S[y1,x0]+S[y0,x0]
for name,w,h in(('557x131',557,131),('with 16 px round it',587,161)):
    print(name,[(x,y) for y in range(66,300,2) for x in range(1300,1983-w,2) if n(x,y,x+w,y+h)==0][:12])
