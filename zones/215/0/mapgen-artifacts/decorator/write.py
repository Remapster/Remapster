import sys; sys.path.insert(0,'scratch')
from geo import *
from shapely import wkt
import subprocess
def dstr(g):
    g=g.buffer(0).simplify(.05)
    o=[]; f=lambda x:f'{x:.1f}'.rstrip('0').rstrip('.')
    for p in getattr(g,'geoms',[g]):
        if p.geom_type!='Polygon' or p.area<.02: continue
        for r in [p.exterior,*p.interiors]:
            o.append('M'+' L'.join(f'{f(x)},{f(y)}' for x,y in list(r.coords)[:-1])+' Z')
    return ' '.join(o)
lines=wkt.loads(open('scratch/lines.wkt').read()); S=wkt.loads(open('scratch/steps.wkt').read())
faces=wkt.loads(open('scratch/faces.wkt').read())
ve=wkt.loads(open('scratch/ways-east.wkt').read()).difference(faces)
new={'ways-west':wkt.loads(open('scratch/ways-west.wkt').read()),'ways-east':ve,'cliff-faces':faces.simplify(.03)}
C=paths('out/decor.svg')
used=[]
for i in range(2,8):
    old=poly(C[f'cliff-{i}'][1]); a=old.buffer(.4)
    if i==7: continue
    ps=[p for p in lines.geoms if p.intersects(old) and p.difference(old.buffer(1.5)).area<.5*p.area]
    new[f'cliff-{i}']=unary_union(ps); used+=ps; print(i,old.area,new[f'cliff-{i}'].area)
u=unary_union(used); new['cliff-1']=unary_union([p for p in lines.geoms if p not in used])
s=open('out/decor.svg').read()
for k,g in new.items():
    d=dstr(g); s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%k,lambda m:m[1]+d,s); assert n==1
s,n=re.subn(r'\s*<path id="cliff-7"[^>]*/>','',s); print('cliff-7 folded into cliff-1',n)
open('out/decor.svg','w').write(s)
