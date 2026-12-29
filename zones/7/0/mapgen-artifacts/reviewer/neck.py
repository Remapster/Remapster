import numpy as np
from scipy import ndimage as nd
z=np.load('scratch/m.npz'); h,acc,al,t=z['h'],z['acc'],z['al'],z['t']
hh=np.where(al,h,60)
def nm(o):
    return o
c=nd.grey_closing(hh,size=(9,9))   # fill cracks up to ~2 px
for x,y,G in [(695,888,4.1),(696,983,4.1),(699,1050,4.1),(766,965,4.1),(808,1129,4.1),(808,1159,4.1),(776,1194,4.1),(1315,974,-20.2),(1400,1000,-20.2),(1429,1160,-20.2),(1234,1219,-20.2),(1323,1224,-20.2),(1225,1255,-20.2),(1225,1054,-20.2),(1234,1162,-20.2),(1305,1280,-20.2)]:
    R=16; ys,xs=slice(int((y-R-760)*4),int((y+R-760)*4)),slice(int((x-R-540)*4),int((x+R-540)*4))
    w=c[ys,xs]; fr=(acc&~t)[ys,xs]; best=None
    for lim in(0.8,1.5,2.5):
        g=w<G+lim
        d=nd.distance_transform_edt(np.pad(g,1))[1:-1,1:-1]/4
        F,n=nd.label(fr&g); big=[k for k in range(1,n+1) if (F==k).sum()>60]
        res={}
        for wd in np.arange(.3,6,.3):
            L,_=nd.label(d>=wd)
            for i,a in enumerate(big):
                for b in big[i+1:]:
                    if set(np.unique(L[(F==a)]))&set(np.unique(L[(F==b)]))-{0}: res[(a,b)]=round(2*wd,1)
        cen={k:tuple(np.round(np.array(nd.center_of_mass(F==k))[::-1]/4+[x-R,y-R]).astype(int)) for k in big}
        print(x,y,'lim',lim,[(cen[a],cen[b],v) for (a,b),v in res.items()])
