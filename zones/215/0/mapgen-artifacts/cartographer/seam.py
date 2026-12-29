from lib import *
B=(1235,1015,1395,1195)
z=np.load('scratch/tor.npz');h,h1=z['h'],z['h1'];hh=np.where(np.isfinite(h),h,h1)
E=[a for a in els() if a['data-layer']=='floor-L0' and a['id']!='floor-100' and poly(a).intersects(shapely.box(*B))]
P=np.zeros(h.shape,int)
ov=0
for a in E:
    m=rast(poly(a),B);ov+=(m&(P>0)).sum();P[m&(P==0)]=int(a['id'][6:])
print('overlap cells',ov)
from collections import defaultdict
S=defaultdict(list);C=defaultdict(list)
for d in (1,2,3):
  for ax in(0,1):
    a=[slice(None)]*2;b=a[:];a[ax]=slice(None,-d);b[ax]=slice(d,None);a,b=tuple(a),tuple(b)
    x,y=P[a],P[b];dh=np.abs(hh[a]-hh[b]);ok=(x>0)&(y>0)&np.isfinite(dh)
    for v,u in zip(*np.nonzero(ok&(x!=y)&(dh<=1.0*1))): S[tuple(sorted((x[v,u],y[v,u])))].append((B[0]+u/4,B[1]+v/4))
    if d==1:
      for v,u in zip(*np.nonzero(ok&(x==y)&(dh>1.3))): C[x[v,u]].append((B[0]+u/4,B[1]+v/4,round(dh[v,u],1)))
for k,v in sorted(S.items(),key=lambda t:-len(t[1])):
    v=np.array(v)
    if len(v)>5:print('level seam',tuple(map(int,k)),len(v),v.min(0),v.max(0))
for k,v in C.items():print('step inside',int(k),len(v),v[::max(1,len(v)//6)][:7])
def at(x,y):
    u,v=int((x-B[0])*4),int((y-B[1])*4);return P[v,u],np.round(hh[v,u],1)
def path(n,pts,m=8):
    o=[]
    for (a,b),(c,d) in zip(pts,pts[1:]):
        for t in np.linspace(0,1,m):
            x,y=a+(c-a)*t,b+(d-b)*t
            # best cell within 1 px closest to -16
            u,v=int((x-B[0])*4),int((y-B[1])*4);w=hh[v-3:v+4,u-3:u+4];p=P[v-3:v+4,u-3:u+4]
            j=np.nanargmin(np.abs(w+16.5));o.append((round(x),round(y),float(np.round(w.flat[j],1)),int(p.flat[j])))
    print(n,o)
path('bay',[(1354,1131),(1352,1134),(1353,1140),(1355,1142)],5)
path('one',[(1369,1114),(1369,1121),(1366,1127),(1357,1129)],5)
path('up1',[(1374,1098),(1369,1089)]);path('up2',[(1371,1103),(1365,1109)]);path('north',[(1369,1089),(1366,1078)])
