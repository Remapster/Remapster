# smooth heights out of the stepped height map: the smoothest surface that stays inside each pixel's own step
import sys;sys.path[:0]=['.','scratch']
import numpy as np,measure,os
from scipy import ndimage as nd
B=(1236,1010,1392,1192)
def surface():
    f,k,o=measure.heights('land',*B);fin=np.isfinite(f);p='scratch/surf.npz'
    if os.path.exists(p): return f,k,o,fin,np.load(p)['g']
    step=1/3;lo,hi=f-step/2-.02,f+step/2+.02
    g=np.where(fin,f,0.);
    # neighbour links only where the height does not jump (cliffs hidden from above stay sharp)
    J=2.2
    def links(ax):
        a=np.diff(np.where(fin,f,np.nan),axis=ax);return (np.isfinite(a)&(abs(a)<J)).astype(float)
    ly,lx=links(0),links(1)
    def lap(u):
        dy=np.diff(u,axis=0)*ly;dx=np.diff(u,axis=1)*lx;r=np.zeros_like(u)
        r[:-1]+=dy;r[1:]-=dy;r[:,:-1]+=dx;r[:,1:]-=dx;return r
    for i in range(6000):
        L=lap(g);g=g-.028*lap(L)+.02*L*(i<1500)
        g=np.where(fin,np.clip(g,lo,hi),0)
    g[~fin]=np.nan;np.savez(p,g=g);return f,k,o,fin,g
def slope(g,k):
    # least of the one-sided steps is no good for ledges: central differences, one-sided at jumps and holes
    d=1.25/k
    def ax(a):
        s=np.diff(g,axis=a)/d;s[abs(s)>6]=np.nan
        pad=[(0,0),(0,0)];pad[a]=(1,0);p=np.pad(s,pad,constant_values=np.nan);pad[a]=(0,1);n=np.pad(s,pad,constant_values=np.nan)
        return np.where(np.isnan(p),n,np.where(np.isnan(n),p,(p+n)/2))
    gy,gx=ax(0),ax(1);s=np.degrees(np.arctan(np.hypot(gx,gy)));return gy,gx,np.where(np.isfinite(s),s,90)
if __name__=='__main__':
    from PIL import Image
    f,k,o,fin,g=surface();gy,gx,s=slope(g,k);print(f.shape,k,o)
    x0,y0,x1,y1=1244,1018,1384,1186
    c=lambda a:a[int((y0-o[1])*k):int((y1-o[1])*k),int((x0-o[0])*k):int((x1-o[0])*k)]
    v=c(s);im=np.clip(255-v*2.8,0,255).astype('uint8');im=np.stack([im]*3,-1);m=~c(fin);im[m]=(40,40,200);im[(v<50)&~m]=im[(v<50)&~m]*np.array([.75,1,.75])
    Image.fromarray(im.astype('uint8')).resize((im.shape[1]*3,im.shape[0]*3),0).save('scratch/slope.png')
