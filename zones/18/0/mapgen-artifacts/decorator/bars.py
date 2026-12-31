import re,math,sys
sys.path.insert(0,'scratch')
from grid import *
from shapely.ops import unary_union
def bars(n):
    s=open(f'style/stencils/grid-edge-{n}.svg').read()
    d=re.search(r'rm-f-ink_deco" d="([^"]*)"',s)[1]; o=[]
    for sp in d.split('Z'):
        v=[float(x) for x in re.findall(r'-?[\d.]+',sp)]
        if v: o.append(box(min(v[::2]),min(v[1::2]),max(v[::2]),max(v[1::2])))
    return o
def place(e):
    c,X,Y,n,w,m,d=e; ax,ay,W,H=S[n]; k=w/W; r=math.radians(d); co,si=round(math.cos(r)),round(math.sin(r)); f=-1 if m else 1
    return [affine_transform(b,[co*k*f,-si*k,si*k*f,co*k,X+co*(-ax*k*f)+si*ay*k, Y+si*(-ax*k*f)-co*ay*k]) for b in bars(n)]
def floor():
    P=[]
    for tag in re.findall(r'<path [^>]*data-layer="floor[^>]*>',open('drawing.svg').read()):
        d=re.search(r' d="([^"]*)"',tag)[1]; q=[[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',s)] for s in d.split('M') if s.strip()]
        P.append(Polygon(q[0],q[1:]).buffer(0))
    return unary_union(P)
if __name__=='__main__':
    F=floor()
    for i,e in enumerate(E):
        u=unary_union(place(e)); g=u.intersection(F); 
        # deepest reach into the floor
        deep=max([Point(p).distance(F.boundary) for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon' for p in q.exterior.coords] or [0])
        far=[ (round(q.centroid.x),round(q.centroid.y),round(q.area)) for q in getattr(g,'geoms',[g]) if q.area>4 and q.distance(Point(e[1],e[2]))>16]
        gap=[round(b.distance(F),1) for b in place(e)]
        print(i,e[0],e[1:3],'floor',round(g.area),'deep',round(deep,1),'far',far,'gaps',gap)
