import re,math
d=open('drawing.svg').read()
segs=[]
for m in re.finditer(r'<(polyline|path) id="([^"]+)" data-layer="(walls|walls-hidden)"[^>]*?(?:points|\bd)="([^"]*)"',d):
    p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[4])]
    if m[4].strip().endswith('Z'): p.append(p[0])
    segs+=[(m[2],a,b) for a,b in zip(p,p[1:])]
def dist(px,py,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];L=dx*dx+dy*dy or 1
    t=max(0,min(1,((px-a[0])*dx+(py-a[1])*dy)/L))
    return math.hypot(px-a[0]-t*dx,py-a[1]-t*dy)
def clear(x,y,s):
    # triangle silhouette: tip half-width 1, skirt 15 at 8 px above the foot, trunk 2 below
    pts=[]
    for k in range(0,54,3):
        w=2 if k<8 else 14*(54-k)/46+1
        pts+=[(x-w*s,y-k*s),(x+w*s,y-k*s),(x,y-k*s)]
    return min((dist(*p,a,b),n) for p in pts for n,a,b in segs if abs(a[0]-x)<90 and abs(a[1]-y)<110)
for t in [(952,913),(895,962),(1026,828),(1051,898),(1102,1000),(898,1099),(964,1087)]:
    for s in (1,.9):
        best=None
        for dx in range(-26,27):
            for dy in range(-30,31):
                r=math.hypot(dx,dy)
                if best and r>=best[0]: continue
                c=clear(t[0]+dx,t[1]+dy,s)
                if c[0]>=3: best=(r,t[0]+dx,t[1]+dy,c)
        print(t,s,'at trunk',clear(*t,s),'nearest',best)
