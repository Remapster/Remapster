import json,math
W=[(666,1052),(717,1070),(734,1140),(819,1236),(921,1296),(970,1345),(1024,1364),(1078,1345),(1127,1296),(1229,1236),(1314,1140),(1331,1070),(1382,1052)]
def dist(p):
    m=1e9
    for a,b in zip(W,W[1:]):
        dx,dy=b[0]-a[0],b[1]-a[1]
        t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy)))
        m=min(m,math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy))
    return m
def ywall(x):
    for a,b in zip(W,W[1:]):
        if a[0]<=x<=b[0]: return a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0])
def ins(r,x,y):
    c=False
    for a,b in zip(r,r[1:]):
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
f=json.load(open('reachable.geojson'))['features'][0]['geometry']['coordinates']
r=(f if isinstance(f[0][0][0],(int,float)) else f[0])[0]
best={'floor past wall':[], 'no floor inside wall':[]}
for x in range(668,1382,4):
    for y in range(1030,1400,4):
        i=ins(r,x,y); w=y<ywall(x)
        if i!=w: best['floor past wall' if i else 'no floor inside wall'].append((round(dist((x,y))/25.6,2),x,y))
for k,v in best.items():
    v.sort(reverse=True); print(k,len(v)*16/655,'yalm2',v[:3],[q for q in v if q[1]>1024][:2])
