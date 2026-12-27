import re,math
import numpy as np
from PIL import Image
im=np.array(Image.open('views/map-950-960-1100-1090-x8.png').convert('RGB')).astype(int)
red=(im[...,0]>130)&(im[...,1]<70)&(im[...,2]<70)
ys,xs=np.nonzero(red); X=950+xs/8; Y=960+ys/8
w=X<1020; X=X[w][::23]; Y=Y[w][::23]
a=math.radians(-84); dx=X-984; dy=Y-1016
L=np.c_[dx*math.cos(a)-dy*math.sin(a), dx*math.sin(a)+dy*math.cos(a)]
print('local',L.min(0),L.max(0),len(L))
src=open('drawing.svg').read()
def pts(d,step=1.0):
    o=[]
    for sub in re.findall(r'M[^M]*',d):
        p=[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',sub)]
        if 'Z' in sub:p.append(p[0])
        for (x,y),(u,v) in zip(p,p[1:]):
            n=max(1,int(math.hypot(u-x,v-y)/step))
            o+=[(x+(u-x)*i/n,y+(v-y)*i/n) for i in range(n+1)]
    return o
lines={}
for m in re.finditer(r'<path id="([^"]+)" class="rm-s-wall[^"]*"[^>]* d="([^"]+)"',src): lines[m[1]]=pts(m[2])
def ev(px,py,deg,skip):
    t=math.radians(deg);c,s=math.cos(t),math.sin(t)
    P=np.c_[px+L[:,0]*c-L[:,1]*s,py+L[:,0]*s+L[:,1]*c]
    O=np.array([q for k,v in lines.items() if k!=skip for q in v if abs(q[0]-px)<80 and abs(q[1]-py)<80])
    d=np.sqrt(((P[:,None]-O[None])**2).sum(2)); i=np.unravel_index(d.argmin(),d.shape)
    return d.min(),O[i[1]].round()
print('now west',ev(984,1016,84,'ledge-3'),'east',ev(1059,1034,-94,'ledge-2'))
r=[]
for led,angs,xr in(('ledge-1',range(-130,-49,4),(975,1015)),('ledge-3',range(50,131,4),(974,1003))):
    for (x,y) in lines[led][::2]:
        if xr[0]<=x<=xr[1]:
            for g in angs:
                d,o=ev(x,y,g,led); r.append((round(d,1),led,round(x),round(y),g,tuple(o)))
r.sort(reverse=True)
for l in('ledge-1','ledge-3'): print([q for q in r if q[1]==l][:5])
