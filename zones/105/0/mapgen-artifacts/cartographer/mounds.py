import re,json,numpy as np
from PIL import Image
j=json.load(open('heightmap.L1.json'));lo,hi=j['height']['min'],j['height']['max'];N=j['grid']//2048
a=np.asarray(Image.open('heightmap.L1.webp')).astype(float);H=np.where(a[...,3]>0,lo+a[...,0]/255*(hi-lo),np.nan)
b=np.asarray(Image.open('heightmap.L0.webp')).astype(float);L=np.where(b[...,3]>0,-26.912+b[...,0]/255*100.885,np.nan)
s=open('drawing.svg').read()
ex=[(714,694,'z2x8'),(918,854,'z2xa'),(1130,854,'z2xc'),(980,972,'z2xe'),(908,1012,'z2xg'),(1194,1258,'z2xi'),(532,820,'z2xm')]
out=[]
for n in range(11,26):
    d=re.search(r'id="floor-%d"[^>]* d="([^"]*)"'%n,s).group(1);P=np.array([list(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)])
    c=(P.max(0)+P.min(0))/2
    m=((P[0]+P[-1])/2)            # floor starts and ends at the mouth
    m2=((P[-2]+P[-1])/2)
    e=[x[2] for x in ex if P[:,0].min()-6<x[0]<P[:,0].max()+6 and P[:,1].min()-6<x[1]<P[:,1].max()+6]
    def h(M,q):
        y,x=int(q[1]*N),int(q[0]*N);w=M[y-4:y+5,x-4:x+5];return round(float(np.nanmedian(w)),1) if (~np.isnan(w)).any() else None
    u=(m-c)/np.hypot(*(m-c)); far=2*c-m
    ns='S' if u[1]>0 else 'N';ew='E' if u[0]>0 else 'W'
    best=(9e9,)
    for dy in range(-14,15,1):
        for dx in range(-14,15,1):
            q=c+(dx,dy);v=[]
            for r in (14,18,22,26):
                t=np.radians(np.arange(0,360,10));z=L[((q[1]+r*np.sin(t))*N).astype(int),((q[0]+r*np.cos(t))*N).astype(int)]
                z=z[~np.isnan(z)];v.append(np.median(np.abs(z-np.median(z))))
            best=min(best,(sum(v),q[0],q[1]))
    pk=best[1:]
    out.append((n,c.tolist(),[round(v) for v in pk],m.tolist(),ns+ew,e))
    print(n,'box mid',c,'mound',[round(v) for v in pk],'mouth',m,ns+ew,e,'| just outside mouth L0/L1',h(L,m+u*5),h(H,m+u*5),'| past far end',h(L,far+u*-5),h(H,far-u*5))
json.dump(out,open('scratch/mounds.json','w'))
