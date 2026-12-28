import runpy,io,contextlib,numpy as np
from scipy import ndimage as N
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path('scratch/cmp.py')
b=g['d'].copy(); print('floor share',b[700:1300,900:1600].mean())
b[850:942,1150:1212]|=g['tx'][850:942,1150:1212]
b=N.binary_dilation(b,iterations=4); c=np.pad(b.astype(np.int64).cumsum(0).cumsum(1),((1,0),(1,0)))
for n,w,h in (("1line42",236,44),("36px",203,38),("34px",191,36),("w170",170,34),("w150",150,34),("2l42",134,88),("2l36",115,76),("2l34",105,68)):
    r=[]
    for y in range(700,1300,2):
        for x in range(800,1700,2):
            if c[y+h,x+w]-c[y,x+w]-c[y+h,x]+c[y,x]==0: r.append((int(np.hypot(max(x-1243,0,1243-x-w),max(y-954,0,954-y-h))),x,y))
    r.sort(); print(n,r[:3])
print('max free width near the road end')
for h in (23,28,34,36,44):
    best=(0,)
    for y in range(960,1050):
        for x in range(1165,1300):
            w=0
            while x+w+1<1400 and c[y+h,x+w+1]-c[y,x+w+1]-c[y+h,x]+c[y,x]==0: w+=1
            best=max(best,(w,x,y))
    print(h,best)
