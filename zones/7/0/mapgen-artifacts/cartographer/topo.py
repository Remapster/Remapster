import sys;sys.path[:0]=['.','scratch']
from newmask import *
from shapely.ops import unary_union
new=shapely.from_wkb(open(sys.argv[1],'rb').read()) if sys.argv[1].endswith('wkb') else unary_union([p for i,p in shapes(sys.argv[1],'floor-[234]')])
O=[(i,p) for i,p in shapes('scratch/prev.svg','floor-[34]')]+[('plain',unary_union([p for i,p in shapes('scratch/prev.svg','floor-2')]))]
Bx=box(1245,1019,1383,1185)
N=[p for p in new.geoms if p.area>.3 and p.intersects(Bx)];N.sort(key=lambda p:-p.area)
def lab(z):return '(%.0f,%.0f)'%(z.representative_point().x,z.representative_point().y)
tot={i:[] for i,_ in O}
for j,p in enumerate(N):
    c=[(i,q.intersection(p).area) for i,q in O];c=[(i,a) for i,a in c if a>.25]
    for i,a in c:tot[i].append((j,round(a,1)))
    if len(c)!=1: print('new',j,lab(p),'area',round(p.area,1),[round(v) for v in p.bounds],'joins',[(i,round(a,1)) for i,a in c])
for i,v in tot.items():
    q=dict(O)[i]
    if i!='plain':
        lost=[z for z in getattr(q.difference(new.buffer(.25)),'geoms',[q.difference(new.buffer(.25))]) if z.area>.4]
        if len(v)!=1 or lost: print('old',i,round(q.area,1),'in',[(j,a,lab(N[j])) for j,a in v],'LOST',[(round(z.area,1),lab(z)) for z in lost])
