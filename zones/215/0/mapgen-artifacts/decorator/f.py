from pic import *
from shapely.geometry import box, Polygon, LineString, Point
from scipy import ndimage as nd
fl=tor.union(G)
B=box(1240,1014,1388,1188)
H=max(B.difference(G).geoms,key=lambda p:p.area)
hills=unary_union([Polygon(r) for a,b in D.items() if a.startswith('wall-') and 'Z' in b[1] for r in rings(b[1]) if Polygon(r).is_valid and Polygon(r).area<20000 and Polygon(r).intersects(H) and not Polygon(r).contains(H)])
rock=H.difference(tor).difference(hills)
print('hole',H.area,'hills in hole',hills.intersection(H).area,'rock',rock.area,'pieces',[([round(x,1) for x in p.bounds],round(p.area,2)) for p in getattr(rock,'geoms',[rock])])
idx=nd.distance_transform_edt(np.isnan(Z)|~shapely.contains_xy(fl.buffer(-.1),u,v),return_distances=False,return_indices=True); Zf=Z[idx[0],idx[1]]
def h(x,y): return Zf[min(703,int((y-o[1])*4)),min(607,int((x-o[0])*4))]
from shapely.prepared import prep
P=prep(rock); pf=prep(fl)
if __name__=='__main__':
    small=[]
    for g in getattr(rock,'geoms',[rock]):
        for ring in [g.exterior,*g.interiors]:
            L=ring.length; pts=[ring.interpolate(t) for t in np.arange(0,L,.25)]
            for i,p in enumerate(pts):
                q=ring.interpolate((i*.25+.05)%L); dx,dy=q.x-p.x,q.y-p.y; n=np.hypot(dx,dy) or 1
                for s in (1,-1):
                    nx,ny=-dy/n*s,dx/n*s
                    if P.contains(Point(p.x+nx*.05,p.y+ny*.05)):
                        for w in np.arange(.1,2.5,.1):
                            if pf.contains(Point(p.x+nx*w,p.y+ny*w)):
                                a=h(p.x-nx*.3,p.y-ny*.3); b=h(p.x+nx*(w+.3),p.y+ny*(w+.3))
                                if abs(a-b)<=1.0: small.append((p.x,p.y,w,a,b))
                                break
    s=np.array(small); print(len(s))
    lab=unary_union([Point(x,y).buffer(.5) for x,y,*_ in s])
    for c in getattr(lab,'geoms',[lab]):
        m=[r for r in s if c.contains(Point(r[0],r[1]))]
        if len(m)>=3: m=np.array(m); print(len(m),[round(float(x),1) for x in c.bounds],'w',np.round(np.median(m[:,2]),1),'h',np.round(m[:,3:].min(),1),np.round(m[:,3:].max(),1))
