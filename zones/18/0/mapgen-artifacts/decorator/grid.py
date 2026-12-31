import json,re,sys
from shapely.geometry import Point,LineString,box,Polygon
from shapely.affinity import affine_transform
import math
t=[r for r in json.load(open('decorator.feedback.json'))['remarks'] if r['id']=='grid-signs-at-edges'][0]['text']
secs=[(0,t.split('Floor below, upright:')[1].split('Floor on the left')[0])]
secs.append((90,t.split('turned by 90 degrees:')[1].split('Floor above')[0]))
secs.append((180,t.split('turned by 180 degrees:')[1].split('Floor on the right')[0]))
secs.append((270,t.split('turned by 270 degrees:')[1].split('If the edge')[0]))
S={1:(16.5,35,37,36),2:(14,33,42,34),3:(20.5,33,40,34)}
E=[]
for d,s in secs:
    for c,X,Y,n,w,m in re.findall(r'([A-O]-\d+) \((\d+), (\d+)\) ([123]), (\d+)( m)?',s):
        E.append((c,int(X),int(Y),int(n),int(w),bool(m),d))
def bounds(e):
    c,X,Y,n,w,m,d=e; ax,ay,W,H=S[n]; k=w/W
    P=[(-ax*k,-ay*k),((W-ax)*k,-ay*k),((W-ax)*k,(H-ay)*k-k),(-ax*k,(H-ay)*k-k)]
    if m: P=[(-x,y) for x,y in P]
    r=math.radians(d); co,si=round(math.cos(r)),round(math.sin(r))
    return Polygon([(X+x*co-y*si,Y+x*si+y*co) for x,y in P])
if __name__=='__main__':
    print(len(E))
    src=open('drawing.svg').read()
    fl=[];walls=[]
    for tag in re.findall(r'<path [^>]*>',src):
        i=re.search(r' id="([^"]*)"',tag);d=re.search(r' d="([^"]*)"',tag)
        if not i: continue
        subs=[]
        for sp in re.split(r'(?=M)',d[1]):
            q=[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',sp)]
            if len(q)>1:
                if 'Z' in sp: q.append(q[0])
                subs.append(q)
            if re.search(r'[A-KN-Ya-y]',sp): print('odd cmds',i[1])
        if i[1].startswith('floor'):
            p=Polygon(subs[0],subs[1:]).buffer(0); fl.append((i[1],p))
        if i[1].startswith('wall'):
            for q in subs: walls.append((i[1],LineString(q)))
    from shapely.ops import unary_union
    F=unary_union([p for _,p in fl]); print(F.geom_type,F.area)
    B=[bounds(e) for e in E]
    for k,(e,b) in enumerate(zip(E,B)):
        p=Point(e[1],e[2])
        wd=min((w.distance(p),i) for i,w in walls)
        # nearest edge along bar axis
        dx,dy={0:(0,1),90:(-1,0),180:(0,-1),270:(1,0)}[e[6]]
        ln=LineString([(e[1]-14*dx,e[2]-14*dy),(e[1]+14*dx,e[2]+14*dy)])
        ax=[]
        for i,w in walls:
            g=ln.intersection(w)
            for q in getattr(g,'geoms',[g]):
                if not q.is_empty:
                    c=q.centroid; ax.append((round((c.x-e[1])*dx+(c.y-e[2])*dy,1),i))
        ov=[j for j in range(len(E)) if j!=k and B[j].intersects(b)]
        # floor under parts further than 3px from foot
        print(k,e,'d=%.1f %s'%wd,'axis',ax,'floor=%.0f of %.0f'%(b.intersection(F).area,b.area),'ov',ov)
