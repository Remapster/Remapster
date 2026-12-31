import re
from shapely.geometry import Polygon
from shapely.ops import unary_union
p='out/drawing.svg'; s=open(p).read()
P=lambda t:[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',t)]
# new corner points on the walls, so that floor, wall and shore share them
for a,b,new in(('807,540','838,542','823,541'),('805,613','826,610','812,612'),('807,867','852,864','822,866'),
               ('998,797','1041,800','1012,798'),('1001,866','1008,866','1005,866')):
    n=0
    for x,y in((a,b),(b,a)):
        n+=s.count(f'{x} L{y}'); s=s.replace(f'{x} L{y}',f'{x} L{new} L{y}')
    assert n==2,(new,n)
S={ # shores, north to south
'wall-24':'796,556 806,561 814,567 816,574 816,590 814,599 812,612',
'wall-25':'823,541 826,550 825,560 826,570 826,610',
'wall-26':'813,798 813,806 816,830 815,839 806,848 798,848',
'wall-27':'825,801 826,808 826,840 825,850 826,858 822,866',
'wall-28':'990,816 998,817 1006,823 1008,834 1005,850 1005,866',
'wall-29':'1012,798 1018,806 1018,862'}
def outer(a,b): return P(a)+P(b)[::-1]
W=[Polygon(P(S['wall-25'])+P(S['wall-24'])[::-1]+P('799,547 807,540')),
   Polygon(P(S['wall-27'])+P('807,867 803,865 798,855')+P(S['wall-26'])[::-1]),
   Polygon(P(S['wall-29'])+P('1008,866')+P(S['wall-28'])[::-1]+P('990,809 998,797'))]
B=[Polygon(P('841,1249 838,1257 841,1270 841,1276 841,1288 838,1304 840,1310 854,1313 858,1304 860,1288 860,1276 860,1270 858,1257 855,1246'))]
def cut(fid,holes):
    global s
    m=re.search(r'(<path id="%s"[^>]* d=")([^"]*)"'%fid,s)
    rings=[P(r) for r in m[2].split('M') if r.strip()]
    g=None
    for r in rings:
        q=Polygon(r); assert q.is_valid; g=q if g is None else g.symmetric_difference(q)
    a=g.area
    for h in holes:
        assert h.is_valid; print(fid,'water outside floor',round(h.difference(g).area,1),'area',h.area); g=g.difference(h)
    ps=list(g.geoms) if g.geom_type=='MultiPolygon' else [g]
    print(len(ps),[round(x.area) for x in ps])
    R=[r for x in ps for r in [x.exterior,*x.interiors]]
    d=' '.join('M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in list(r.coords)[:-1])+' Z' for r in R)
    assert all(abs(c-round(c))<1e-6 for r in R for q in r.coords for c in q)
    s=s[:m.start(2)]+d+s[m.end(2):]
cut('floor-1',W); cut('floor-4',B)
add=''.join('<path id="%s" class="rm-s-water_edge" data-layer="walls" data-landing="1" d="M%s"/>\n'%(i,d.replace(' ',' L')) for i,d in S.items())
a=s.index('<g id="north-canyon"'); e=s.index('</g>',a); s=s[:e]+add+s[e:]
for i in(13,15,16,18):
    o='<path id="wall-%d" class="rm-s-water_edge" data-layer="walls"'%i; assert s.count(o)==1; s=s.replace(o,o+' data-landing="1"')
open(p,'w').write(s)
