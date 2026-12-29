import sys; sys.path.insert(0,'scratch')
from h import *
import warnings; warnings.filterwarnings('ignore')
def show(b,step=1):
    x0,y0,x1,y1=b; c0,c1,r0,r1=[int(q) for q in((x0-1240)*4,(x1-1240)*4,(y0-1016)*4,(y1-1016)*4)]
    print('x',x0,'to',x1)
    for r in range(r0,r1,step):
        s=''
        for c in range(c0,c1,step):
            h=[x for x in H[:,r,c] if np.isfinite(x)]
            t='T' if T[r,c] else 'g' if G[r,c] else '.'
            s+=(f'{max(h):4.0f}' if h else '   ~')+('/'+f'{min(h):.0f}' if len(h)>1 else '')+t
        print(f'{o[1]+r/4:.2f}',s)
show((1350,1129,1358,1144),2)
print('way A'); show((1368,1088,1376,1100),2)
