import re,runpy,io,contextlib,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as N
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path('scratch/cmp.py')
b=g['d'].copy(); b[850:942,1150:1212]|=g['tx'][850:942,1150:1212]
b=N.binary_dilation(b,iterations=4); c=np.pad(b.astype(int).cumsum(0).cumsum(1),((1,0),(1,0)))
for n,w,h in(('1 line',236,44),('2 lines',134,88),('1 line 36px',203,38),('2 lines 36',115,76)):
    r=[]
    for y in range(700,1300,2):
        for x in range(900,1600,2):
            if c[y+h,x+w]-c[y,x+w]-c[y+h,x]+c[y,x]==0:
                r.append((np.hypot(max(x-1243,0,1243-x-w),max(y-954,0,954-y-h)),x,y))
    r.sort(); print(n,[tuple(int(v) for v in q) for q in r[:4]])
