# bars of the grid signs, as they stand in out/decor.svg, against the drawn floor
import re,math,sys
from shapely.geometry import box,Polygon,Point
from shapely.affinity import affine_transform
from shapely.ops import unary_union
def bars(n):
    s=open(f'style/stencils/grid-edge-{n}.svg').read(); o=[]
    W=float(re.search(r'viewBox="0 0 ([\d.]+) ',s)[1])
    for sp in re.search(r'rm-f-ink_deco" d="([^"]*)"',s)[1].split('Z'):
        v=[float(x) for x in re.findall(r'-?[\d.]+',sp)]
        if v: o.append(box(min(v[::2]),min(v[1::2]),max(v[::2]),max(v[1::2])))
    return W,o
def mat(t):
    M=(1,0,0,1,0,0)
    def mul(A,B): a,b,c,d,e,f=A;g,h,i,j,k,l=B; return (a*g+c*h,b*g+d*h,a*i+c*j,b*i+d*j,a*k+c*l+e,b*k+d*l+f)
    for n,a in re.findall(r'(\w+)\(([^)]*)\)',t or ''):
        v=[float(x) for x in a.split()]
        if n=='translate': M=mul(M,(1,0,0,1,v[0],v[1]))
        if n=='scale': M=mul(M,(v[0],0,0,v[1],0,0))
        if n=='rotate':
            r=math.radians(v[0]);c,s=round(math.cos(r)),round(math.sin(r));x,y=v[1:]
            M=mul(M,(c,s,-s,c,x-c*x+s*y,y-s*x-c*y))
    return M
P=[]
for tag in re.findall(r'<path [^>]*data-layer="floor[^>]*>',open('drawing.svg').read()):
    d=re.search(r' d="([^"]*)"',tag)[1]
    q=[[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',s)] for s in d.split('M') if s.strip()]
    P.append(Polygon(q[0],q[1:]).buffer(0))
F=unary_union(P)
for line in open(sys.argv[1] if len(sys.argv)>1 else 'out/decor.svg'):
    m=re.search(r'id="(grid-edge-\d+)".*href="#rm-grid-edge-(\d)" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"(?:.*transform="([^"]*)")?',line)
    if not m: continue
    W,B=bars(m[2]);k=float(m[5])/W;x,y=float(m[3]),float(m[4]);a,b,c,d,e,f=mat(m[6])
    B=[affine_transform(q,[a*k,c*k,b*k,d*k,a*x+c*y+e,b*x+d*y+f]) for q in B]
    U=unary_union(B); g=U.intersection(F)
    deep=max([Point(p).distance(F.boundary) for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon' for p in q.exterior.coords] or [0])
    near=sorted(round(q.distance(F),1) for q in B)
    onwall=U.intersection(F.boundary.buffer(1.5)).area
    print(m[1],'deep',round(deep,1),'area',round(g.area),'on line',round(onwall,1),'nearest bars off floor',near[:4],'box',[round(v) for v in U.bounds])
