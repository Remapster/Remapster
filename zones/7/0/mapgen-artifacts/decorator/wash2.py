"""ways-west / ways-east: the ground colour made again only where the floorplan changed: round the rock at (638,1025) and round the Tor.
Needs a fresh preview/map.svg (./mg compose). Elsewhere the shapes stay point for point."""
import sys; sys.path.insert(0,'scratch')
from tor import *; from gaps import ink,poly
I=ink().buffer(-.35); tor=unary_union(list(load().values())); F=dict(all_floor())
s=open('out/decor.svg').read(); base=open('scratch/decor.r0.svg').read()
for i,k,B in (('floor-100','ways-west',box(752,930,812,990)),('floor-200','ways-east',box(1244,1016,1386,1186))):
    old=poly(re.search(rf'<path id="{k}"[^>]* d="([^"]*)"',base)[1])
    g=unary_union([old.difference(B),F[i].difference(I).difference(tor).intersection(B)]).buffer(.03,join_style=2).buffer(-.03,join_style=2)
    # slivers past the outer side of a smoothed wall line
    g=unary_union([p for p in getattr(g,'geoms',[g]) if not (p.intersects(B) and p.buffer(-.7).is_empty)])
    d=' '.join('M'+' L'.join(f'{x:.2f}'.rstrip('0').rstrip('.')+','+f'{y:.2f}'.rstrip('0').rstrip('.') for x,y in r.simplify(.01).coords[:-1])+' Z' for p in getattr(g,'geoms',[g]) if p.area>.3 for r in [p.exterior,*p.interiors])
    s=re.sub(rf'(<path id="{k}"[^>]* d=")[^"]*"',lambda m:m[1]+d+'"',s)
    n=poly(d); x=n.symmetric_difference(old).difference(B); print(k,len(d),'changed outside the box',round(x.area,3))
open('out/decor.svg','w').write(s)
