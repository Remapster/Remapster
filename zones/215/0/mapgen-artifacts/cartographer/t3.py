from t2 import *
# steepness over 3 cells to one side, the gentler side of each axis: ledge lips stay ledge
hm=h.copy()
def sh(a,dy,dx):
    o=np.full(a.shape,np.nan);H,Wd=a.shape
    o[max(0,-dy):H-max(0,dy),max(0,-dx):Wd-max(0,dx)]=a[max(0,dy):H+min(0,dy),max(0,dx):Wd+min(0,dx)];return o
def side(n):
    r=[]
    for dy,dx in((0,1),(1,0)): r.append(np.fmin(np.abs(sh(h,dy*n,dx*n)-h),np.abs(sh(h,-dy*n,-dx*n)-h)))
    return np.hypot(*r)/(n*.3125)
S3=np.degrees(np.arctan(side(3)))
flat=f&(S3<=46)
flat=ndi.binary_opening(ndi.binary_closing(flat,np.ones((2,2)))&f,np.ones((2,2)))
tor=(X>1250)&(X<1384)&(Y>1026)&(Y<1184)
def rep(n,m,mn=16):
    r,lab=comps(m,B,mn);print(n,len(r),'px2 %.0f'%(m.sum()/16))
    for q in r[:60]:
        c=lab==q[6];v=h[c];v=v[np.isfinite(v)]
        z=ndi.binary_dilation(c,np.ones((3,3)))&D&~c
        nb=[(int(i),int((P[z]==i).sum()),round(float(np.nanmedian(h[z&(P==i)])),1)) for i in np.unique(P[z])]
        print('  %.1f (%.1f,%.1f)-(%.1f,%.1f)'%q[:5],'h %.1f/%.1f/%.1f'%(v.min(),np.median(v),v.max()) if len(v) else 'no h',nb[:5])
if __name__=='__main__':
    k=np.ones((2,2))
    rep('FLAT UNDRAWN',ndi.binary_opening(flat&~D&tor,k))
    rep('DRAWN STEEP',ndi.binary_opening(D&~flat&f&tor,np.ones((3,3))))
    rep('DRAWN HIDDEN',D&~f&tor,4)
