import sys;sys.path.insert(0,'scratch')
from faces import *
caps=[LineString([(960,655),(960,690)]),LineString([(532,926),(532,937)]),LineString([(1231,1456),(1268,1450)]),LineString([(1233,1456),(1265,1450)])]
eps=.05
paper=box(500,600,1700,1500).difference(floor).difference(unary_union(W+caps).buffer(eps))
seeds=[(560,1048),(994,1082),(1247,1351),(1120,1151),(1048,936),(1028,1117),(1107,1028),(1001,1113),(1184,1247),(801,1056),(1185,1315),(1056,862),(1108,1006),(1056,1123),(1118,1056),(700,1055),(1000,720),(1055,780),(545,980)]
sel=[]
for g in paper.geoms:
    if g.area<5 or g.area>1e5: continue
    if any(g.contains(Point(s)) for s in seeds):
        print(round(g.area),[round(v) for v in g.bounds]);sel.append(g)
u=unary_union(sel+[floor.intersection(box(*b)) for b in ()]).buffer(1.2).buffer(-1.2)
# under the bridges
for i in ['floor-%d'%k for k in range(27,34)]:
    e=next((x for x in r.iter() if x.get('id')==i))
    p=Polygon([tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',e.get('d'))]).buffer(0)
    u=u.union(p.buffer(.3))
u=u.buffer(1).buffer(-1).simplify(.8)
ps=list(u.geoms) if u.geom_type!='Polygon' else [u]
print([(round(p.area),len(p.exterior.coords),len(p.interiors),p.bounds) for p in ps])
d=' '.join('M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in list(q.coords)[:-1])+' Z' for p in ps if p.area>20 for q in [p.exterior,*[h for h in p.interiors if Polygon(h).area>20]])
open('scratch/river.d','w').write(d)
