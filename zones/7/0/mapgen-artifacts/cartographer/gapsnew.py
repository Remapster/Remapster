import sys;sys.path[:0]=['.','scratch']
from newmask import *
from shapely.ops import nearest_points
raw=shapely.from_wkb(open(sys.argv[1],'rb').read());O=[(i,p) for i,p in shapes('scratch/prev.svg','floor-(30[1-9]|3[1-9]|4)')]
hv=lambda x,y:round(float(h[int((y-o[1])*k),int((x-o[0])*k)]),1)
for i,p in O:
    N=[z for z in getattr(raw.intersection(p.buffer(.3)),'geoms',[]) if z.area>.6]
    if len(N)<2:continue
    E=sorted(((a.distance(b),x,y) for x,a in enumerate(N) for y,b in enumerate(N) if x<y),key=lambda t:t[0]);g=list(range(len(N)))
    def r(a):
        while g[a]!=a:a=g[a]
        return a
    for d,x,y in E:
        if d>4 or r(x)==r(y):continue
        g[r(x)]=r(y);a,b=nearest_points(N[x],N[y]);m=[(a.x+(b.x-a.x)*t,a.y+(b.y-a.y)*t) for t in np.linspace(-.3/max(d,.3),1+.3/max(d,.3),6)]
        print(i,'d %.2f'%d,(round(a.x,1),round(a.y,1)),(round(b.x,1),round(b.y,1)),'areas',round(N[x].area,1),round(N[y].area,1),'h',[hv(*q) for q in m],'in old' if LineString([a,b]).within(p.buffer(.15)) else 'OUT')
