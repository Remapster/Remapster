from t0 import *
yy,xx=np.mgrid[0:h.shape[0],0:h.shape[1]];X=B[0]+(xx+.5)/4;Y=B[1]+(yy+.5)/4
# steepness: larger of one-sided smaller steps in each axis, so the lip of a ledge stays ledge
def slope(h):
    p=np.pad(h,1,mode='edge')
    c=p[1:-1,1:-1]
    a=np.abs(p[1:-1,2:]-c);b=np.abs(c-p[1:-1,:-2]);d=np.abs(p[2:,1:-1]-c);e=np.abs(c-p[:-2,1:-1])
    return np.fmin(a,b),np.fmin(d,e),np.fmax(np.fmax(a,b),np.fmax(d,e))
sx,sy,smax=slope(h)
s=np.hypot(sx,sy)/.3125   # rise per yalm, inner side
S=np.degrees(np.arctan(s))
if __name__=='__main__':
    tor=(X>1251)&(X<1377)&(Y>1028)&(Y<1181)&~((X>1286)&(X<1338)&(Y>1060)&(Y<1146))
    for n,m in(('drawn',D&tor),('undrawn',~D&f&tor)): print(n,m.sum()/16,'slope pct',np.nanpercentile(S[m],[5,25,50,75,90,95]),'maxstep',np.nanpercentile(smax[m],[5,25,50,75,90,95]))
    for t in(35,40,45,50,55,60):
        fl=f&(S<t)&tor
        print(t,'flat undrawn',(fl&~D).sum()/16,'opened',ndi.binary_opening(fl&~D,np.ones((2,2))).sum()/16,'drawn steep',(D&~fl&tor).sum()/16,'opened',ndi.binary_opening(D&tor&~fl,np.ones((2,2))).sum()/16)
