import re,math
from shapely.geometry import LineString,Point
from shapely.ops import unary_union
s=open('drawing.svg').read()
W=[];led={}
for m in re.finditer(r'<path id="([^"]+)" class="rm-s-wall" data-layer="walls"[^>]* d="([^"]+)"',s):
    n=[(float(a),float(b)) for a,b in re.findall(r'([\d.]+),([\d.]+)',m[2])]
    if 'Z' in m[2]: n.append(n[0])
    (led.__setitem__(m[1],LineString(n)) if m[1].startswith('ledge') else W.append(LineString(n)))
walls=unary_union(W); allled=unary_union(list(led.values()))
sp=[(8,26),(14,24.3),(27.4,21.7),(40,19.9),(53,19),(66,18.9),(79.6,19.7),(86,20.4),(104,24)]
def curve(x,y,a,S=.9):
    c,d=math.cos(math.radians(a)),math.sin(math.radians(a))
    return LineString([(x+S*((u-44)*c-(v-21)*d),y+S*((u-44)*d+(v-21)*c)) for u,v in sp])
import sys
cur={'w1':(636,926,166),'w2':(701,929,0),'w3':(573,995,-8),'w4':(698,992,180),'w5':(633,1057,194),'w6':(703,1056,0)}
for k,(x,y,a) in cur.items():
    g=curve(x,y,a);L=led['ledge-'+{'w1':'1','w2':'2','w3':'3','w4':'4','w5':'5','w6':'6'}[k]]
    others=unary_union([v for v in led.values() if v is not L])
    def sc(x,y,a):
        g=curve(x,y,a)
        cr=g.intersection(L)
        if cr.is_empty: return -1
        f=g.project(cr if cr.geom_type=='Point' else cr.geoms[0])/g.length
        if not .25<f<.6: return -1
        if g.distance(others)<3: return -1
        ends=min(Point(g.coords[0]).distance(walls),Point(g.coords[-1]).distance(walls))
        if g.distance(walls)<1: return -1
        return min(g.distance(walls),5)*2+min(ends,6)-.02*abs(a-cur[k][2])
    best=max((sc(x+i,y+j,a+t),x+i,y+j,a+t) for i in range(-14,15) for j in range(-7,8) for t in range(-20,33,1))
    def show(p): 
        g=curve(*p);return round(g.distance(walls),1),[tuple(round(v) for v in g.coords[q]) for q in (0,-1)],[round(Point(g.coords[q]).distance(walls),1) for q in (0,-1)]
    print(k,'now',show((x,y,a)),'best',best,show(best[1:]))
