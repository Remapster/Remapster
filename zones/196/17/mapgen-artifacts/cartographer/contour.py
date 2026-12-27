from PIL import Image
import numpy as np, sys
im=np.zeros((4096,4096,3),np.uint8)
for f,x,y in(('3_3',0,0),('3_4',2048,0),('4_3',0,2048),('4_4',2048,2048)):
    im[y:y+2048,x:x+2048]=np.asarray(Image.open(f'texturemap.mine.{f}.webp').convert('RGB'))
m=(np.abs(im.astype(int)-[250,248,240]).sum(2)>40)[2::4,2::4]
print(m.sum())
m=np.pad(m,1); nx={}
H,Wd=m.shape
ys,xs=np.nonzero(m)
for y,x in zip(ys,xs):
    if not m[y-1,x]: nx.setdefault((x,y),[]).append((x+1,y))
    if not m[y,x+1]: nx.setdefault((x+1,y),[]).append((x+1,y+1))
    if not m[y+1,x]: nx.setdefault((x+1,y+1),[]).append((x,y+1))
    if not m[y,x-1]: nx.setdefault((x,y+1),[]).append((x,y))
def rdp(p,e):
    if len(p)<3: return p
    a,b=np.array(p[0],float),np.array(p[-1],float);q=np.array(p,float);d=b-a;L=np.hypot(*d)
    D=np.hypot(*(q-a).T) if L==0 else abs(d[0]*(q[:,1]-a[1])-d[1]*(q[:,0]-a[0]))/L
    i=int(D.argmax())
    return rdp(p[:i+1],e)[:-1]+rdp(p[i:],e) if D[i]>e else [p[0],p[-1]]
sys.setrecursionlimit(9999)
while nx:
    s=next(iter(nx)); p=[s]; c=s
    while c in nx:
        l=nx[c]; n=l.pop()
        if not l: del nx[c]
        p.append(n); c=n
    if len(p)<40: continue
    r=rdp(p,float(sys.argv[1])*2)
    print(len(r),' '.join('%d,%d'%(round((x-1)/2+768),round((y-1)/2+768)) for x,y in r))
