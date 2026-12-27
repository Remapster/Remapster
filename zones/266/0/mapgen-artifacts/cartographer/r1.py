import re,json
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
s=open('out/drawing.svg').read()
def get(i):return re.search(r'<path id="'+i+r'"[^>]*/>',s).group(0)
def rings(e):
    d=re.search(r' d="([^"]+)"',e)[1]
    return [[tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',r)] for r in d.split('Z') if r.strip()]
def poly(i):
    from functools import reduce
    return reduce(lambda a,b:a.symmetric_difference(b),[Polygon(r) for r in rings(get(i))])
D=lambda cs,z=False:'M'+' L'.join(f'{int(round(x))},{int(round(y))}' for x,y in cs)+(' Z' if z else '')
def pd(p):return ' '.join(D(r.coords[:-1],True) for g in getattr(p,'geoms',[p]) for r in [g.exterior,*g.interiors])
def setd(i,d):
    global s
    e=get(i);s=s.replace(e,re.sub(r' d="[^"]+"',f' d="{d}"',e))
# F001
fl=[i for i in re.findall(r'id="(floor-\d+)" class="rm-f-floor_field" data-layer="floor-L0"',s)]
w=next(i for i in fl if poly(i).contains(Point(596,750)));t=next(i for i in fl if poly(i).contains(Point(606,730)))
print('ledge',w,'terrace',t)
u=unary_union([poly(w),poly(t)]);print(u.geom_type,len(u.interiors))
setd(w,pd(u));s=s.replace(get(t)+'\n','')
setd('wall-37','M590,713 L600,724 L601,738 L600,755')
# F002
arc=[(1262,653),(1256,638),(1254,624),(1252,616),(1254,607),(1266,594),(1276,588),(1282,589),(1294,596),(1303,604),(1307,613),(1306,625),(1312,637),(1322,646),(1335,649),(1349,650),(1360,651)]
setd('wall-16',D(arc))
b=rings(get('wall-tcd3ca'))[0];k=b.index((1358,655));b.insert(k+1,(1360,651));setd('wall-tcd3ca',D(b))
c=rings(get('wall-10'))[0];c=c[c.index((1262,653)):]
setd('floor-9',D(arc+b[:k+1][::-1]+c[::-1][1:-1],True))
# F004
h=rings(get('wall-t50069'))[0];h=h[h.index((1606,1229)):]
r=next(x for i in re.findall(r'id="(wall-tc9156[^"]*)"',s) for x in rings(get(i)) if (1657,1210) in x or (1656,1210) in x)
print([p for p in r if 1625<p[0]<1660 and 1165<p[1]<1215])
a=r.index((1653,1170));z=r.index((1657,1210));r=r[a:z+1] if a<z else r[z:a+1][::-1]
new=[(1606,1229),(1616,1225),(1629,1222),(1642,1215),(1657,1210)]
e=get('wall-t50069')
s=s.replace(e,e+f'\n<path id="floor-39" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{D(h+r[1:]+new[::-1][1:-1],True)}"/>\n<path id="wall-101" class="rm-s-wall" data-layer="walls" d="{D(new)}" data-unreached="1"/>')
for i in('floor-39','floor-9',w):print(i,poly(i).is_valid,round(poly(i).area))
open('out/drawing.svg','w').write(s)
