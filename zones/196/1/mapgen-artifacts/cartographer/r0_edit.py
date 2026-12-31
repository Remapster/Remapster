import re
from shapely.geometry import Polygon, LineString
from shapely.ops import unary_union
F='out/drawing.svg'; s=open(F).read()
def P(t): return [tuple(int(v) for v in p.split(',')) for p in re.sub('[MLZ]',' ',t).split()]
def el(i): return re.search(r'<path id="%s"[^>]*/>\n'%re.escape(i),s).group(0)
def D(p): return 'M'+' L'.join('%d,%d'%q for q in p)
def setd(i,d):
    global s; o=el(i); s=s.replace(o,re.sub(r' d="[^"]*"',' d="%s"'%d,o))
# 1 raised ground: out of the hall floor; both platform floors go
raised=[P(x) for x in (
 '935,810 947,810 947,826 948,835 947,842 944,847 933,843 935,822',
 '961,810 963,814 961,830 959,837 962,845 970,854 976,854 981,852 984,842 986,833 985,826 987,818 987,810',
 '1023,810 1021,814 1022,828 1025,837 1022,845 1014,854 1008,854 1003,852 1000,842 998,833 999,826 997,818 997,810',
 '1038,810 1037,826 1036,835 1040,843 1051,846 1052,840 1050,824 1050,810',
 '930,854 938,855 945,863 945,870 938,877 931,880 930,865',
 '935,908 947,904 947,928 936,925')]
d=re.search(r' d="([^"]*)"',el('floor-1')).group(1)
sub=[x for x in d.split('Z') if x.strip()]; assert len(sub)==2
hall=Polygon(P(sub[1])); cut=hall.difference(unary_union([Polygon(r) for r in raised]))
parts=[g for g in (getattr(cut,'geoms',None) or [cut]) if g.area>1]
print(hall.is_valid,hall.area,cut.area,sum(Polygon(r).area for r in raised),[(round(g.area),g.bounds,len(g.interiors)) for g in parts])
out=sub[0].strip()+' Z'
for g in parts:
    assert not g.interiors
    c=list(g.exterior.coords)[:-1]
    if g.exterior.is_ccw: c=c[::-1]
    out+=' '+D([(round(x),round(y)) for x,y in c])+' Z'
setd('floor-1',out)
for i in ('floor-2','floor-4'): s=s.replace(el(i),'')
# 2 the bridge
for i in ('floor-5','wall-t2df01'):
    o=el(i); s=s.replace(o,o.replace(' d="',' data-unreached="1" d="'))
# 3 ways north
L=P('948,810 948,794 935,788 927,780 923,772 923,760')
R=P('960,810 960,787 946,780 938,776 935,770 935,760')
m=lambda p:[(1984-x,y) for x,y in p]
for f,(a,b),wl,wr in (('floor-10',(L,R),'wall-10','wall-11'),('floor-12',(m(R),m(L)),'wall-14','wall-15'),('floor-11',(P('986,810 986,760'),P('998,810 998,760')),'wall-12','wall-13')):
    setd(f,D(a+b[::-1])+' Z'); setd(wl,D(a)); setd(wr,D(b))
open(F,'w').write(s)
