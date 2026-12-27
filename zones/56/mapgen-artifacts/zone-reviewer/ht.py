import json,glob
from PIL import Image
import numpy as np
from collections import deque
def load(m):
    out={}
    for f in sorted(glob.glob(f'maps/{m}/heightmap.*.json')):
        j=json.load(open(f));w=f.replace('.json','.webp')
        a=np.array(Image.open(w));out[j['layer']]=(a,j)
    return out
A,j=load(3)['main']; print([ (p,A[p[1]*2,p[0]*2].tolist()) for p in ((880,985),(940,985),(825,1024),(800,1050),(1300,850))]); print(A[...,0].min(),A[...,0].max(),A[...,1].min(),A[...,1].max(),A[...,2].max(),j.keys())
for m in range(1,11): print(m,[(k,v[1]['height'],v[1]['range']['yalm_per_step']) for k,v in load(m).items()])
print('---')
H={ '3W':(3,(880,1024),[('N bank',867,988,910,988),('S bank',925,1061,867,1061)]),
'3E':(3,(1150,960),[('N bank',1188,932,1122,932),('SW bank',1119,987,1177,987)]),
'4':(4,(1090,1024),[('NE bank',1113,970,1051,990),('SW bank',1051,1047,1117,1059)]),
'5':(5,(1024,1024),[('W bank',985,981,1054,984),('E bank',1062,1042,989,1064)]),
'6N':(6,(900,960),[('E bank',930,925,865,918),('W bank',861,983,934,972)]),
'6E':(6,(1010,1024),[('NE bank',1059,984,990,988),('S bank',990,1054,1044,1054)]),
'7':(7,(824,1210),[('NE bank',854,1172,854,1248),('SW bank',789,1248,789,1208)]),
'8':(8,(896,1010),[('W bank',865,988,926,988),('E bank',926,1050,861,1050)]),
'9':(9,(870,1110),[('NE bank',870,1054,805,1060),('W bank',805,1116,870,1115),('S bank',880,1185,940,1185),('E bank',925,1112,870,1115)]),
'10N':(10,(1096,1000),[('W bank',1058,975,1124,985),('E bank',1124,1052,1058,1048)]),
'10S':(10,(940,1213),[('N bank',928,1179,975,1183),('SE bank',978,1243,932,1243)])}
for name,(m,(cx,cy),bs) in H.items():
    L=load(m)
    zs=[np.where(a[...,3]>0,a[...,0]*j['range']['yalm_per_step']+j['height']['min'],np.nan) for a,j in L.values()]
    Z=np.fmax.reduce(zs)
    for b,x,y,u,v in bs:
        r=170; x0,y0=2*(cx)-r,2*(cy)-r; W=Z[y0:y0+2*r,x0:x0+2*r]
        res=[]
        for lim in (.4,.65):
            s=(2*y-y0,2*x-x0);seen={s};q=deque([s])
            while q:
                p=q.popleft()
                for d in((0,1),(1,0),(0,-1),(-1,0)):
                    n=(p[0]+d[0],p[1]+d[1])
                    if 0<=n[0]<2*r and 0<=n[1]<2*r and n not in seen and abs(W[n]-W[p])<=lim: seen.add(n);q.append(n)
            res.append((2*v-y0,2*u-x0) in seen)
        print(name,b,(x,y),'h=%.1f'%Z[2*y,2*x],'lower',(u,v),'h=%.1f'%Z[2*v,2*u],'walkable back at slope 52/64 deg:',res)
# rims: basin depth against the floor round it
print('rims')
for m,x,y,u,v in ((9,1216,892,1185,870),(9,834,1140,800,1150),(4,1024,1024,1000,1040),(5,1024,960,1050,960),(3,825,1024,800,1050),(6,890,1025,880,1055),(8,896,960,925,960),(7,1144,1152,1115,1140),(10,896,1213,880,1250)):
    zs=[np.where(a[...,3]>0,a[...,0]*j['range']['yalm_per_step']+j['height']['min'],np.nan) for a,j in load(m).values()]
    Z=np.fmax.reduce(zs); print(m,(x,y),'%.1f'%Z[2*y,2*x],'floor',(u,v),'%.1f'%Z[2*v,2*u], 'profile',[round(float(k),1) for k in Z[2*np.linspace(y,v,14).astype(int),2*np.linspace(x,u,14).astype(int)]])
