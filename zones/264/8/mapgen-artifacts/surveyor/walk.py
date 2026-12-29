from PIL import Image; import numpy as np, subprocess, re, random
from scipy import ndimage as N
im=np.array(Image.open('views/weald-depth-208-240-110.png').convert('RGB')).astype(float)
S=2816/110; off=34
lum=im@[.3,.59,.11]; grey=(abs(im[...,0]-im[...,2])<2)
random.seed(1); P=[(random.uniform(226,303),random.uniform(250,343)) for _ in range(260)]
out=subprocess.run(['./mg','extract','probe','264/8','--trim','weald','--at']+['%.2f'%c for p in P for c in p],capture_output=True,text=True).stdout
X=[];Y=[]
for l in out.splitlines():
    m=re.match(r'([\d.]+) ([\d.]+) \|.*\| h (-?[\d.]+),',l)
    if m:
        u,v,h=map(float,m.groups());x=int(off+(u-208)*S);y=int(off+(v-240)*S)
        w=lum[y-1:y+2,x-1:x+2]
        if not grey[y,x] and np.ptp(w)<3: X.append(lum[y,x]);Y.append(h)
X=np.array(X);Y=np.array(Y);c=np.polyfit(X,Y,4);r=np.polyval(c,X)-Y
ok=abs(r)<1;c=np.polyfit(X[ok],Y[ok],4);r=np.polyval(c,X)-Y
print('calibration',len(X),'median err',np.median(abs(r)),'p90',np.percentile(abs(r),90))
H=np.polyval(c,lum);H[grey]=np.nan
# grid lines of the picture and thin plants: median filter, then ~0.4 yalm cells
k=4;H=H[off:off+2816,off:off+2816];n=2816//k
C=np.nanmedian(H.reshape(n,k,n,k).transpose(0,2,1,3).reshape(n,n,-1),2)
cell=k/S*2.5;print('cell yalm',cell)
C=N.median_filter(np.nan_to_num(C,nan=99),5)
def flood(deg,h0=None):
    step=np.tan(np.radians(deg))
    # slope over a 1.2 yalm baseline
    gy,gx=np.gradient(N.gaussian_filter(C,1.0),cell);sl=np.hypot(gx,gy)
    lab,m=N.label((sl<=step)&(C<50));i=lab[int((288-240)*S/k),int((250-208)*S/k)]
    return lab==i
for d in (35,40,45,50,55):
    f=flood(d);print(d,'reached yalm2',int(f.sum()*cell**2),'of it over 5 yalm',int((f&(C>5)).sum()*cell**2),'over 7',int((f&(C>7)).sum()*cell**2))
    Image.fromarray((np.where(f,np.where(C>5,255,140),0)).astype('uint8')).resize((1056,1056)).save(f'views/reach{d}.png')
print('--- crossings')
import heapq
gy,gx=np.gradient(N.gaussian_filter(C,1.0),cell);sl=np.degrees(np.arctan(np.hypot(gx,gy)));sl[C>50]=90
gy,gx=np.gradient(C,cell);raw=np.degrees(np.arctan(np.hypot(gx,gy)));raw[C>50]=90
import collections
for name,s in (('smoothed',sl),('raw',raw)):
    # minimax path: the gentlest worst slope from the way to every cell
    src=(int((288-240)*S/k),int((250-208)*S/k));D=np.full(s.shape,99.);par={}
    D[src]=s[src];q=[(D[src],src)]
    while q:
        d,(y,x)=heapq.heappop(q)
        if d>D[y,x]:continue
        for a,b in((y-1,x),(y+1,x),(y,x-1),(y,x+1)):
            if 0<=a<s.shape[0] and 0<=b<s.shape[1]:
                e=max(d,s[a,b])
                if e<D[a,b]: D[a,b]=e;par[a,b]=(y,x);heapq.heappush(q,(e,(a,b)))
    top=(C>7)&(C<9);lab,m=N.label(top)
    print(name)
    for i in range(1,m+1):
        z=lab==i;ar=z.sum()*cell**2
        if ar<60: continue
        ys,xs=np.nonzero(z);j=np.argmin(D[ys,xs]);p=(ys[j],xs[j]);w=D[p];path=[p]
        while p!=src: p=par[p];path.append(p)
        cr=max((t for t in path if 3<C[t]<7.5),key=lambda t:s[t],default=None)
        f=lambda t:(round(208+t[1]*k/S,1),round(240+t[0]*k/S,1))
        first=next((t for t in path if C[t]<4),None)
        print(' top area',int(ar),'around',f((int(ys.mean()),int(xs.mean()))),'worst slope %.0f'%w,'climb from',f(first) if first else None,'steepest at',f(cr) if cr else None)
