import numpy as np,heapq
from scipy import ndimage as nd
h=np.load('scratch/h.npy')
def run(name,inside,x0,y0,x1,y1,out):
    g=nd.gaussian_filter(nd.median_filter(np.nan_to_num(h[y0*4:y1*4,x0*4:x1*4],nan=60),5),1.5)
    gy,gx=np.gradient(g); s=np.hypot(gx,gy)*3.2
    st=((inside[1]-y0)*4,(inside[0]-x0)*4); H,W=s.shape
    best=np.full(s.shape,9e9);prev={};q=[(s[st],st)];best[st]=s[st]
    while q:
        c,(y,x)=heapq.heappop(q)
        if c>best[y,x]: continue
        if out(x0+x/4,y0+y/4):
            p=(y,x); w=(y,x)
            while p in prev:
                if s[p]>s[w]: w=p
                p=prev[p]
            print(name,'steepest slope on the best way out %.0f deg'%np.degrees(np.arctan(c)),'at',x0+w[1]/4,y0+w[0]/4,'out at',x0+x/4,y0+y/4); return
        for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
            Y,X=y+dy,x+dx
            if 0<=Y<H and 0<=X<W:
                n=max(c,s[Y,X])
                if n<best[Y,X]: best[Y,X]=n;prev[Y,X]=(y,x);heapq.heappush(q,(n,(Y,X)))
run('pit E',(879,705),860,685,925,735,lambda x,y:x>888 and y<700)
run('pit W',(879,705),860,685,925,735,lambda x,y:x<868)
run('pit N',(879,705),860,684,925,735,lambda x,y:y<684.5)
run('pit S',(895,720),860,685,925,735,lambda x,y:y>732)
