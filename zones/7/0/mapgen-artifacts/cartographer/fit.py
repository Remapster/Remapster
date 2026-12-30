# fit a dense ring with few points on quarter px: fewest pieces that stay within tol of the ring
import numpy as np
from scipy import ndimage as nd
def dense(c,st):
    c=np.asarray(c,float);
    if np.allclose(c[0],c[-1]):c=c[:-1]
    e=np.vstack([c,c[:1]]);d=np.r_[0,np.cumsum(np.hypot(*np.diff(e,axis=0).T))];n=max(8,int(round(d[-1]/st)));t=np.linspace(0,d[-1],n,endpoint=False)
    return np.c_[np.interp(t,d,e[:,0]),np.interp(t,d,e[:,1])]
def smooth(c,sig,st=.05):
    p=dense(c,st);a=nd.gaussian_filter1d(p,sig/st,axis=0,mode='wrap');return a+(a-nd.gaussian_filter1d(a,sig/st,axis=0,mode='wrap'))   # second term takes back the shrinking
def fit(c,tol=.13,q=.25,st=.2,maxl=14.):
    p=dense(c,st);n=len(p);v=np.round(p/q)*q;off=np.hypot(*(p-v).T);M=min(int(maxl/st),n//2)
    if n<10:return None
    # start where the ring turns most: a point there is right anyway
    w=5;t=np.roll(p,-w,0)-p;b=p-np.roll(p,w,0);ang=np.abs(np.angle((t[:,0]+1j*t[:,1])*np.conj(b[:,0]+1j*b[:,1])));s=int(np.argmax(ang-off*2))
    p=np.roll(p,-s,0);v=np.roll(v,-s,0);off=np.roll(off,-s);P=np.vstack([p,p[:1]]);V=np.vstack([v,v[:1]]);O=np.r_[off,off[0]]
    D=np.full(n+1,np.inf);D[0]=0;B=np.zeros(n+1,int)
    for i in range(n):
        if not np.isfinite(D[i]):continue
        for j in range(i+1,min(i+M,n)+1):
            a,b=V[i],V[j];d=b-a;L=np.hypot(*d)
            if L<1e-9:continue
            r=P[i:j+1]-a;e=np.abs(r[:,0]*d[1]-r[:,1]*d[0])/L
            m=e[1:-1].max() if j>i+1 else 0
            if m>tol*2 and j>i+12:break
            if m>tol and j>i+1:continue
            if O[j]>.177 : continue
            c=D[i]+1+2.*np.sqrt((e**2).mean())/tol*.35+(1.0 if L<.55 else .4 if L<.8 else 0)
            if c<D[j]:D[j]=c;B[j]=i
    if not np.isfinite(D[n]):return None
    k=[n]
    while k[-1]:k.append(B[k[-1]])
    r=V[k[::-1]][:-1];return [tuple(x) for x in r]
