import json,heapq,math
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
def load(t):
    h=json.load(open(f'heightmap.{t}.json'))['height']; a=np.array(Image.open(f'heightmap.{t}.webp').convert('RGBA'))
    f=h['min']+a[...,0].astype(float)/255*(h['max']-h['min']); f[a[...,3]==0]=np.nan; return f
L0,L1=load('L0'),load('L1'); H=np.where(np.isnan(L1),L0,L1)
R=5; hops=[(dy,dx,math.hypot(dx,dy)) for dy in range(-R,R+1) for dx in range(-R,R+1) if 4<=math.hypot(dx,dy)<=5.1]
def go(name,box,a,b):
    x0,y0,x1,y1=[int(v*4) for v in box]; h=H[y0:y1,x0:x1]; hh,w=h.shape
    def near(p):
        x,y=int(p[0]*4)-x0,int(p[1]*4)-y0
        ys,xs=np.where(~np.isnan(h)); i=np.argmin((ys-y)**2+(xs-x)**2); return int(ys[i]),int(xs[i])
    s,t=near(a),near(b); best=np.full(h.shape,9e9); best[s]=0; q=[(0,s)]; prev={}
    while q:
        c,(y,x)=heapq.heappop(q)
        if c>best[y,x]: continue
        if (y,x)==t: break
        for dy,dx,d in hops:
            Y,X=y+dy,x+dx
            if 0<=Y<hh and 0<=X<w and h[Y,X]==h[Y,X]:
                n=max(c,abs(h[Y,X]-h[y,x])/(d/3.2))
                if n<best[Y,X]-1e-9: best[Y,X]=n; prev[Y,X]=(y,x); heapq.heappush(q,(n,(Y,X)))
    c=best[t]; p=t; worst=None
    while p in prev:
        o=prev[p]; r=abs(h[p]-h[o])
        if worst is None or r>worst[0]: worst=(r,(p[1]+x0)/4,(p[0]+y0)/4)
        p=o
    print(name,'heights %.1f -> %.1f'%(h[s],h[t]),'gentlest crossing %.0f deg'%math.degrees(math.atan(c)),'steepest at',worst and worst[1:])
go('D-6 gap 493,771',(484,745,503,800),(493,795),(493,752))
go('E-6 gap 669,819',(640,811,700,827),(645,819),(695,819))
go('D-8 gap 572,1100',(545,1094,600,1107),(550,1100),(596,1100))
go('H-9 gap 1043,1213',(1036,1192,1054,1222),(1044,1196),(1048,1217))
go('J-6 gap 1246,787',(1225,782,1262,794),(1228,787),(1258,785))
go('J-6 wide',(1225,760,1262,812),(1228,768),(1258,790))
go('K-10 gap 1437,1333',(1415,1327,1460,1339),(1418,1333),(1455,1333))
# drawn parts, for comparison
go('D-6 drawn beside',(505,745,520,795),(512,790),(512,750))
go('J-7 drawn',(1255,828,1292,850),(1258,840),(1284,840))
go('E-8 drawn',(700,860,712,915),(690,890),(706,865))
go('K-10 drawn N',(1480,1240,1512,1262),(1484,1250),(1508,1250))
go('F-7 closed',(785,905,800,945),(790,940),(796,910))
go('F-6 ramp',(770,740,800,765),(793,762),(790,742))
print('--- ramps')
go('F-6 plateau->gorge',(735,640,815,830),(800,775),(765,700))
go('F-6 ramp foot',(770,690,800,770),(793,760),(778,700))
go('H-7 plateau->gorge',(960,790,1070,875),(1055,862),(1030,825))
print('--- foot profile')
def prof(pts):
    for x,y in pts: print((x,y), round(float(H[int(y*4),int(x*4)]),1), end=' ')
    print()
prof([(790.5,y) for y in range(766,690,-4)]); prof([(788.5,y) for y in range(766,690,-4)])
prof([(x,853.5) for x in range(1052,994,-3)]); prof([(x,850) for x in range(1052,994,-3)])
go('F-6 inside ramp only',(787.5,695,793,770),(790.5,762),(789,698))
go('H-7 inside ramp only',(990,850,1055,857),(1050,855),(994,853))
