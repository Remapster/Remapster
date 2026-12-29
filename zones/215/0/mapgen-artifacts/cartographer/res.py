from lib import *
sys.path.insert(0,'scratch')
from pan import sheet,around
E=els();boxes=[]
for name,B in(('west',(555,780,910,1265)),('east',(1075,880,1500,1325))):
    z=np.load(f'scratch/{name}.npz');h=z['h'];D=z['D']
    lo=ndi.minimum_filter(np.where(np.isfinite(h),h,99),61)
    low=np.isfinite(h)&(h-lo<2.2)       # near local ground level
    bad=~np.isfinite(h)|(h-lo>4)
    disk=np.hypot(*np.mgrid[-4:5,-4:5])<=4
    for n,m in(('ground undrawn',low&~D),('drawn on rock',bad&D)):
        if n[0]=='d':
            m=m&(ndi.uniform_filter((~np.isfinite(h)).astype(float),9)>.3)
        o=ndi.binary_opening(m,disk)
        r,_=comps(o,B,40)
        for q in r:
            x,y=(q[1]+q[3])/2,(q[2]+q[4])/2
            if name=='east' and 1250<x<1372 and 1028<y<1178: continue
            print(name,n,'%.1f (%.0f,%.0f)-(%.0f,%.0f)'%q[:5]);boxes.append((x,y,n))
