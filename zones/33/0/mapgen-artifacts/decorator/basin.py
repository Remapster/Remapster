import sys,re; sys.path.insert(0,'scratch')
from shape import P
from shapely.geometry import Polygon,Point,box
from shapely.ops import unary_union
MARK=' data-unreached="1"' if len(sys.argv)>1 and sys.argv[1]=='mark' else ''
def poly(s):
    g=Polygon(s[0]).buffer(0)
    for h in s[1:]: g=g.symmetric_difference(Polygon(h).buffer(0))
    return g
src=open('decor.svg').read()   # always from the placed file
def d_of(i): return re.search(r'<path id="%s"[^>]* d="([^"]*)"'%re.escape(i),src).group(1)
def subs(d): return [[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',s)] for s in d.split('M') if s.strip()]
ring=[]
for i in range(30,35): ring+=P['wall-%d'%i][0]
basin=Polygon(ring); assert basin.is_valid
floors=unary_union([poly(P['floor-%d'%i]) for i in range(1,6)])
old=poly(subs(d_of('water.shallows')))
def dd(g):
    o=[]
    for p in getattr(g,'geoms',[g]):
        if p.area<4: continue
        for q in [p.exterior,*p.interiors]: o.append('M'+' L'.join('%g,%g'%(round(x,1),round(y,1)) for x,y in q.coords[:-1])+' Z')
    return ' '.join(o)
shal=old.difference(basin)
# the basin runs 2 px under the floor at the mouths, so no bare paper shows there
under=basin.buffer(2,join_style=2).intersection(floors)
sea=unary_union([basin,under]).difference(Point(1024,1088).buffer(152,quad_segs=16)).difference(box(1020,1235,1028,1445))
print('old',old.area,'shallows',shal.area,'sea',sea.area,sea.geom_type)
t=src
def put(i,d,extra=''):
    global t
    t=re.sub(r'(<path id="%s")([^>]*?) d="[^"]*"'%re.escape(i),lambda m:m.group(1)+m.group(2)+extra+' d="'+d+'"',t)
put('water.shallows',dd(shal)); put('water.sea',dd(sea),MARK)
open('out/decor.svg','w').write(t)
