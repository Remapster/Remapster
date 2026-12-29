import sys,re; sys.path.insert(0,'.')
import numpy as np, measure
f,k,(ou,ov)=measure.heights('land',250,480,1730,1870)
s=open('drawing.svg').read()
walls={}
for m in re.finditer(r'<(path|polyline|polygon|line)\b[^>]*>',s):
    t=m[0]; i=re.search(r'\bid="(wall-[^"]+)"',t); d=re.search(r'\b(?:d|points)="([^"]+)"',t)
    if i and d:
        subs=re.split(r'(?=M)',d[1]) if m[1]=='path' else [d[1]]
        walls[i[1]]=[np.array([float(x) for x in re.findall(r'-?\d+\.?\d*',q)]).reshape(-1,2) for q in subs if len(re.findall(r'-?\d+\.?\d*',q))>3 and len(re.findall(r'-?\d+\.?\d*',q))%2==0]
def h(u,v):
    x=int((u-ou)*k);y=int((v-ov)*k)
    return f[y,x] if 0<=x<f.shape[1] and 0<=y<f.shape[0] else np.nan
R={}
for w,ps in walls.items():
    pts=[]
    for p in ps:
        for a,b in zip(p[:-1],p[1:]):
            L=np.hypot(*(b-a)); 
            if L<1: continue
            n=np.array([-(b-a)[1],(b-a)[0]])/L
            for t in np.arange(0.5,L,1.0):
                c=a+(b-a)*t/L
                prof=np.array([h(*(c+n*o)) for o in np.arange(-5,5.01,.4)])
                pts.append((c,np.nan if np.isnan(prof).any() else np.abs(prof[2:]-prof[:-2]).max(), np.nan if np.isnan(prof).any() else abs(prof[-1]-prof[0])))
    R[w]=pts
def runs(w,lim):
    out=[];cur=[]
    for c,st,tot in R[w]:
        if st<=lim: cur.append(c)
        else:
            if len(cur)>=8: out.append((len(cur),tuple(cur[0].round()),tuple(cur[-1].round())))
            cur=[]
    if len(cur)>=8: out.append((len(cur),tuple(cur[0].round()),tuple(cur[-1].round())))
    return out
if __name__=='__main__':
    allst=np.array([st for w in R for _,st,_ in R[w]]); g=allst[~np.isnan(allst)]
    print('px of wall',len(allst),'with heights',len(g),'pct of max step per yalm',np.percentile(g,[5,10,25,50,75,90]).round(2))
    for w in R:
        r=runs(w,0.8)
        if r: print(w,len(R[w]),[(n,tuple(map(int,a)),tuple(map(int,b))) for n,a,b in r])
