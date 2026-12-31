import json,heapq,math,numpy as np
from PIL import Image
a=np.array(Image.open('heightmap.cave.webp')).astype(float)
h=-42.11+a[...,0]/255*68.4; ok=a[...,3]>200
def blur(x,s=1.5):
    k=np.exp(-np.arange(-5,6)**2/(2*s*s));k/=k.sum()
    x=np.apply_along_axis(lambda v:np.convolve(v,k,'same'),0,x);return np.apply_along_axis(lambda v:np.convolve(v,k,'same'),1,x)
y0,y1,x0,x1=480,1660,840,1350
H=h[y0:y1,x0:x1];M=ok[y0:y1,x0:x1].astype(float)
w=blur(M);S=blur(H*M)/np.maximum(w,1e-6)
gy,gx=np.gradient(S);G=np.degrees(np.arctan(np.hypot(gx,gy)*8.8));G[M<.5]=90
def way(s,t):
    s=(s[1]-y0,s[0]-x0);t=(t[1]-y0,t[0]-x0);D={s:(G[s],0)};P={};q=[(G[s],0,s)]
    while q:
        m,l,c=heapq.heappop(q)
        if c==t:break
        for dy in(-1,0,1):
            for dx in(-1,0,1):
                n=(c[0]+dy,c[1]+dx)
                if n==c or not(0<=n[0]<G.shape[0] and 0<=n[1]<G.shape[1]) or M[n]<.5:continue
                v=(max(m,G[n]),l+1)
                if n not in D or v<D[n]:D[n]=v;P[n]=c;heapq.heappush(q,(*v,n))
    p=[];c=t
    while c!=s:p.append(c);c=P[c]
    k=max(p,key=lambda c:G[c]);return round(D[t][0],1),'steepest at',(k[1]+x0,k[0]+y0)
for n,s,t in[('935',(1286,882),(1250,883)),('934',(1306,1065),(1270,1065)),('933',(1290,1240),(1255,1240)),('932',(1136,1491),(1136,1455)),('931',(975,1512),(940,1500)),('td6fc9',(880,1585),(915,1585)),('936',(1166,612),(1130,605))]:
    print(n,way(s,t))
