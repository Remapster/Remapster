from t0 import *
# undrawn or overdrawn patches near the Tor, against walkable + heights
import scipy.ndimage as ndi
yy,xx=np.mgrid[0:h.shape[0],0:h.shape[1]];X=B[0]+(xx+.5)/4;Y=B[1]+(yy+.5)/4
tor=(X>1250)&(X<1384)&(Y>1026)&(Y<1184)
L=measure.floors(h,1.0)
def near(c):
    r=ndi.binary_dilation(c,np.ones((3,3)),iterations=2)&D&~c
    return [(int(i),int((P[r]==i).sum())) for i in np.unique(P[r])]
for n,m in(('NOT DRAWN',(w|f)&~D&tor),('DRAWN, NO DATA',D&~(w|f)&tor),('DRAWN, NOT WALK',D&~w&tor)):
    o=ndi.binary_opening(m,np.ones((2,2)))
    r,lab=comps(o,B,12);print(n,len(r),'px2 %.0f of %.0f'%(o.sum()/16,m.sum()/16))
    for q in r[:70]:
        c=lab==q[6];v=h[c];v=v[np.isfinite(v)]
        print('  %.1f (%.1f,%.1f)-(%.1f,%.1f)'%q[:5],'h %.1f/%.1f/%.1f'%(v.min(),np.median(v),v.max()) if len(v) else 'no h',near(c)[:6])
