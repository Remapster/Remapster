# free paper for a title, from the rendered map: ink darker than paper, grid ignored
import sys
from PIL import Image
import numpy as np
im=np.asarray(Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')).astype(int)
paper=np.array([237,208,142]); d=np.abs(im-paper).sum(2)
ink=d>25
# grid lines: full-length columns/rows
g=np.zeros_like(ink)
for k in range(0,1921,128):
    a,b=max(0,k-2),k+3; g[a:b,:]=1; g[:,a:b]=1
# keep grid px only where clearly darker than grid (the grid line is about (200,170,105))
ink=np.where(g,im.sum(2)<400,ink)
ink[1900:,:250]=0
M=16
S=np.pad(ink.cumsum(0).cumsum(1),((1,0),(1,0)))
def free(x,y,w,h):
    x0,y0,x1,y1=[max(0,min(1920,int(v-64))) for v in (x-M,y-M,x+w+M,y+h+M)]
    return S[y1,x1]-S[y0,x1]-S[y1,x0]+S[y0,x0]==0
ys,xs=np.where(ink[:,:1400]); print('wood+rim extent',xs.min()+64,ys.min()+64,xs.max()+64,ys.max()+64)
for s in (1,.9,.8,.7):
    w,h=round(697*s),round(131*s)
    hit=[(x,y) for y in range(80,1969-h,8) for x in range(80,1969-w,8) if free(x,y,w,h)]
    print(s,w,h,len(hit),hit[:3],hit[-3:])
    top=[x for x,y in hit if y==80]; print('  top edge x',top[:1],top[-1:], len(top))
print('corners at 80 % (M=16, frame line of the picture counts as ink, so start at 88):')
for n,X,Y in (('TL',range(88,400,4),range(88,200,4)),('TR',range(1300,1411,2),range(88,200,4)),('BL',range(88,400,4),range(1700,1864,4)),('BR',range(1300,1411,2),range(1700,1864,4))):
    h=[(x,y) for x in X for y in Y if free(x,y,558,105)]
    print(n,len(h),h[:1],h[-1:])
