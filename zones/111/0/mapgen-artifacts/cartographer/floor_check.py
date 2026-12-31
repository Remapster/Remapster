import re
s=open('out/drawing.svg').read()
d=re.search(r'id="floor-1"[^>]* d="([^"]+)"',s)[1]
rings=[[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',r)] for r in d.split('M')[1:]]
print('rings',[len(r) for r in rings])
def inside(x,y):
    c=False
    for r in rings:
        for (a,b),(e,f) in zip(r,r[1:]+r[:1]):
            if (b>y)!=(f>y) and x<(e-a)*(y-b)/(f-b)+a: c=not c
    return c
segs=[]
for m in re.finditer(r'<path id="([^"]+)" data-layer="walls"[^>]* d="([^"]+)"',s):
    p=[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',m[2])]
    if 'Z' in m[2]: p.append(p[0])
    segs+=[(m[1],a,b) for a,b in zip(p,p[1:])]
def dist(x,y,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((x-a[0])*dx+(y-a[1])*dy)/((dx*dx+dy*dy) or 1)))
    return ((x-a[0]-t*dx)**2+(y-a[1]-t*dy)**2)**.5
T={'northwest':(752,912,752,895),'north':(1104,912,1104,895),'middle':(1008,1072,1008,1055),'southwest':(880,1200,863,1200),'east':(1232,1040,1215,1040),'south':(1072,1296,1072,1313)}
for n,(x,y,ex,ey) in T.items():
    bad=[(i,j) for i in range(x-13,x+14) for j in range(y-13,y+14) if (i-x)**2+(j-y)**2<=169 and not inside(i+.01,j+.01)]
    print(n,'centre floor',inside(x+.01,y+.01),'exit floor',inside(ex+.01,ey+.01),'non-floor px within 13:',len(bad),'nearest line to centre',min((round(dist(x,y,a,b),1),w) for w,a,b in segs),'to exit',min((round(dist(ex,ey,a,b),1),w) for w,a,b in segs))
