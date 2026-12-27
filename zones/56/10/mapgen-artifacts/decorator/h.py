# the gentlest way from the lower floor up to each bank: its steepest slope in degrees, from the height map
import heapq,math
from PIL import Image; import numpy as np
Image.MAX_IMAGE_PIXELS=None
v=np.asarray(Image.open('heightmap.ground.webp')).astype(float)
h=-8.83+0.1941*v[...,0]; h[v[...,3]==0]=np.nan
x0,y0,x1,y1=840,940,1180,1300
S=2 # px between nodes, 1.25 yalm
# mean of 3x3 samples round each node
g=np.array([[np.nanmean(h[2*y-1:2*y+2,2*x-1:2*x+2]) if not np.isnan(h[2*y,2*x]) else np.nan for x in range(x0,x1,S)] for y in range(y0,y1,S)])
def best(a,b,cut):
    n=lambda p:((p[1]-y0)//S,(p[0]-x0)//S)
    a,b=n(a),n(b);D={a:0};Q=[(0,a)];P={}
    while Q:
        d,c=heapq.heappop(Q)
        if c==b: break
        if d>D[c]: continue
        for dy in(-1,0,1):
            for dx in(-1,0,1):
                e=(c[0]+dy,c[1]+dx)
                if e==c or not(0<=e[0]<g.shape[0] and 0<=e[1]<g.shape[1]) or np.isnan(g[e]) or np.isnan(g[c]): continue
                X,Y=x0+e[1]*S,y0+e[0]*S
                if cut(X,Y): continue
                s=math.degrees(math.atan(abs(g[e]-g[c])/(math.hypot(dx,dy)*S*.625)))
                k=max(d,s)
                if k<D.get(e,99): D[e]=k;P[e]=c;heapq.heappush(Q,(k,e))
    w=[];c=b
    while c in P: w.append((x0+c[1]*S,y0+c[0]*S,round(float(g[c]),1)));c=P[c]
    return round(D.get(b,99),1),w[::-1]
# doors shut, so the ways through the caves do not count
cut=lambda X,Y:(1010<=X<=1026 and 976<=Y<=1004) or (920<=X<=938 and 1142<=Y<=1152) or (984<=X<=1000 and 1276<=Y) or X>1146 and Y<1090 or (980<=X<=1000 and 1130<=Y<=1158)
for n,a,b in (('north',(1056,1060),(1046,986)),('east N',(1122,1000),(1124,1052)),('east S',(1120,1110),(1124,1052)),('southwest E',(1000,1184),(928,1180)),('southwest W',(880,1180),(928,1180)),('south W',(930,1250),(980,1248)),('south E',(1050,1250),(980,1248))):
    d,w=best(a,b,cut); up=[p for i,p in enumerate(w) if i%3==0]
    print(n,d,up)
