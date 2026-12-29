"""Width of the way at each gas place, between the drawn wall ink (preview/map.svg)."""
import re, math, json, sys; sys.path.insert(0,'scratch')
from tor import *
from shapely.geometry import LineString, Point
def poly(d,k=1):
    g=None
    for sub in re.split(r'(?=M)',d):
        p=[(float(a)*k,float(b)*k) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
        if len(p)>2:
            q=Polygon(p).buffer(0); g=q if g is None else g.symmetric_difference(q)
    return g
def ink():
    s=open('preview/map.svg').read(); i=s.index('id="walls.gen.L0"'); j=s.index('<g id="buildings"')
    return unary_union([g for g in (poly(m,4) for m in re.findall(r'<path [^>]*?\bd="([^"]*)"',s[i:j])) if g is not None])
P=dict([((1386,998),45),((695,888),45),((699,1050),45),((808,1129),45),((808,1159),45),((776,1194),45),((1323,1224),45),((1225,1255),45),
 ((1400,1000),-45),((1429,1160),-45),((1220,1042),0),((1234,1219),0),((696,983),90),((1315,974),90),((754,956),90),((1303,967),90)])
FIX={(1400,1000):(1399,999),(1220,1042):(1222,1042)}
if __name__=='__main__':
    I=ink(); 
    from shapely import prepare; prepare(I)
    for (x,y),a in P.items():
        cx,cy=FIX.get((x,y),(x,y)); best=[]
        for da in range(-40,41,5):
            for s in (-3,-2,-1,0,1,2,3):
                t=math.radians(a+da); px,py=cx+s*math.cos(t),cy+s*math.sin(t); n=(-math.sin(t),math.cos(t)); e=[]
                for sg in (1,-1):
                    r=0
                    while r<30 and not I.contains(Point(px+sg*r*n[0],py+sg*r*n[1])): r+=.2
                    e.append(r)
                best.append((round(sum(e),1),a+da,s,round(px+(e[0]-e[1])/2*n[0],1),round(py+(e[0]-e[1])/2*n[1],1)))
        b=min(q for q in best if q[0]>1.5); print((x,y),a,'narrowest',b,'straight',[q for q in best if q[1]==a and q[2]==0][0])
