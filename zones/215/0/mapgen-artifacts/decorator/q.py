import sys; sys.path.insert(0,'scratch')
from top import *
def st(b,t):
    x0,y0,x1,y1=b; c0,c1,r0,r1=[int(q) for q in((x0-1240)*4,(x1-1240)*4,(y0-1016)*4,(y1-1016)*4)]
    z=Zf[r0:r1,c0:c1]; f=fl[r0:r1,c0:c1]; print(t); 
    for r in range(z.shape[0]): print(f'{o[1]+(r0+r)/4:.2f}',' '.join((f'{z[r,c]:6.1f}' if fin[r0+r,c0+c] else f'{z[r,c]:5.1f}*')+('T' if T[r0+r,c0+c] else 'g') if f[r,c] else '   .   ' for c in range(z.shape[1])))
st((1368,1091,1373,1094),'way A'); st((1365,1104,1370,1108),'way B')
# steps on top
for i,(a,b,za,zb) in enumerate(((fl[:,:-1]&T[:,:-1],fl[:,1:],Zf[:,:-1],Zf[:,1:]),(fl[:-1]&T[:-1],fl[1:],Zf[:-1],Zf[1:]))):
    d=np.abs(za-zb); m=a&b&(d>1); top=m&(np.minimum(za,zb)>9)
    print('all',np.percentile(d[m],[10,50,90,99]),'top',top.sum(),np.percentile(d[top],[10,50,90,100]))
