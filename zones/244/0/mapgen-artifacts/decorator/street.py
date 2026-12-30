import re,math
from shapely.geometry import LineString,Polygon,box,Point
from shapely.affinity import rotate
from shapely.ops import unary_union
from shapely.prepared import prep
hard=[];soft=[]
for f in('drawing.svg','out/decor.svg'):
    for m in re.finditer(r'<path ([^>]*)/>',open(f).read()):
        a=m[1];d=re.search(r' d="([^"]*)"',a)[1];lay=re.search(r'data-layer="([^"]*)"',a)[1];i=re.search(r'id="([^"]*)"',a)[1]
        if lay.startswith('floor') or lay=='context':continue
        p=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',d)]
        if 'Z' in d:p.append(p[0])
        g=Polygon(p) if 'rm-f-building' in a or 'data-pit' in a else LineString(p)
        if g.distance(Point(880,960))<260:(soft if lay in('stairs','walls-hidden') else hard).append((i,g))
H=unary_union([g for _,g in hard]);S=unary_union([g for _,g in soft])
for typ,L,W in(('place',205,38),('region',183,34)):
    r=[]
    for rot in range(40,81):
        for x in range(820,960,2):
            for y in range(840,1130,2):
                b=rotate(box(x-L/2,y-W/2,x+L/2,y+W/2),rot,origin=(x,y))
                c=H.distance(b)
                if c>0:r.append((round(c,1),rot,x,y,round(S.intersection(b).length,1),round(math.hypot(x-902,y-1003))))
    print(typ,len(r));print(' clearest',sorted(r,reverse=True)[:6])
    print(' >=3 nearest',sorted([q for q in r if q[0]>=3],key=lambda q:q[5])[:5])
    print(' 60deg',sorted([q for q in r if q[1]==60],reverse=True)[:5])
