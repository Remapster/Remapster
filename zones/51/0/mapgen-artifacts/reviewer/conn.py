import sys,re; sys.path.insert(0,'.')
import numpy as np, measure
from collections import deque
from PIL import Image, ImageDraw
f,k,(ou,ov)=measure.heights('L0',300,480,1730,1860)
print(f.shape,k,ou,ov)
s=open('drawing.svg').read()
H,W=f.shape
def poly(cls,ids=None):
    acc=np.zeros((H,W),bool)
    for m in re.finditer(r'<path\b[^>]*>',s):
        t=m[0]; i=re.search(r'\bid="([^"]+)"',t); d=re.search(r'\bd="([^"]+)"',t)
        if not d or cls not in t: continue
        lay=np.zeros((H,W),bool)
        for q in re.split(r'(?=M)',d[1]):
            n=[float(x) for x in re.findall(r'-?\d+\.?\d*',q)]
            if len(n)<6 or len(n)%2: continue
            im=Image.new('1',(W,H),0); ImageDraw.Draw(im).polygon([((a-ou)*k,(b-ov)*k) for a,b in zip(n[::2],n[1::2])],fill=1)
            lay^=np.array(im)
        acc|=lay
    return acc
F=poly('floor_field')
step=2; g=f[::step,::step]; M=F[::step,::step]; px=step/k
print('px per sample',px, 'floor cells',M.sum(),'nan in floor',(M&np.isnan(g)).sum())
h,w=g.shape
def label(lim):
    L=np.zeros((h,w),int);n=0;sizes={}
    ok=M&~np.isnan(g)
    for y0,x0 in np.argwhere(ok):
        if L[y0,x0]: continue
        n+=1;L[y0,x0]=n;dq=deque([(y0,x0)]);c=0
        while dq:
            y,x=dq.popleft();c+=1
            for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
                a,b=y+dy,x+dx
                if 0<=a<h and 0<=b<w and ok[a,b] and not L[a,b] and abs(g[a,b]-g[y,x])<=lim: L[a,b]=n;dq.append((a,b))
        sizes[n]=c
    return L,sizes
for lim in (1.0,1.5,2.0):
    L,sz=label(lim)
    top=sorted(sz.items(),key=lambda t:-t[1])[:14]
    print('climb',lim)
    for n,c in top:
        ys,xs=np.where(L==n); 
        print('  ',round(c*px*px),'px2 box',[int(ou+xs.min()*px),int(ov+ys.min()*px),int(ou+xs.max()*px),int(ov+ys.max()*px)],'h',round(float(np.nanmin(g[L==n])),1),round(float(np.nanmax(g[L==n])),1))
    if lim==1.0: np.save('scratch/L.npy',L)
