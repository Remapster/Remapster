import sys,re; sys.path.insert(0,'.')
import numpy as np, measure
f,k,(ou,ov)=measure.heights('L0',300,480,1730,1860)
s=open('drawing.svg').read()
def h(u,v):
    x=int((u-ou)*k);y=int((v-ov)*k)
    return f[y,x] if 0<=x<f.shape[1] and 0<=y<f.shape[0] else np.nan
res=[];tot=lev=0
for m in re.finditer(r'<path\b[^>]*>',s):
    t=m[0]; i=re.search(r'\bid="(wall-4\d\d)"',t); d=re.search(r'\bd="([^"]+)"',t)
    if not i or not d: continue
    n=[float(x) for x in re.findall(r'-?\d+\.?\d*',d[1])]
    P=np.array(n[:len(n)//2*2]).reshape(-1,2); cur=[]
    if 'Z' in d[1].upper(): P=np.vstack([P,P[:1]])
    for a,b in zip(P[:-1],P[1:]):
        L=np.hypot(*(b-a))
        if L<1: continue
        nn=np.array([-(b-a)[1],(b-a)[0]])/L
        for q in np.arange(0.5,L,1):
            c=a+(b-a)*q/L; pr=np.array([h(*(c+nn*o)) for o in np.arange(-7,7.1,.5)])
            tot+=1
            ok=not np.isnan(pr).any() and np.abs(np.diff(pr)).max()<=1.0
            if ok: lev+=1;cur.append(c)
            else:
                if len(cur)>=18: res.append((len(cur),i[1],cur[0].round().tolist(),cur[-1].round().tolist()))
                cur=[]
    if len(cur)>=18: res.append((len(cur),i[1],cur[0].round().tolist(),cur[-1].round().tolist()))
print(tot,lev)
for r in sorted(res,reverse=True)[:30]: print(r)
