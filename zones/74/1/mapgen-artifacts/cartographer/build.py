"""Rebuilds out/drawing.svg: halls, corridors and doorways as clean outlines on the traced dimensions."""
import re, sys
from shapely.geometry import box, LineString, Point
from shapely.ops import unary_union, linemerge
W,X=4,5   # a doorway is 9 px line to line, 6 px clear between 3 px lines; the door is 6.4
def hall(x,y): return box(x-29,y-29,x+29,y+29)
def V(x,y): return box(x-12,y-30,x+12,y+30)
def H(x,y): return box(x-30,y-12,x+30,y+12)
def nh(x,y): return box(x-3,y-W,x+3,y+X)      # doorway in a north-south wall
def nv(x,y): return box(x-W,y-3,x+X,y+3)
B=box
A={
'north-corridor':('North Corridor',[B(948,802,972,862),B(948,867,972,926),B(948,931,972,990),B(948,995,972,1036),nv(960,864),nv(960,928),nv(960,992),B(930,1012,972,1036),nh(928,1024)]),
'northwest-halls':('Northwest Halls',[hall(x,y) for x in(768,896) for y in(896,1024)]+[hall(832,960),
  H(832,896),H(832,1024),V(768,960),B(884,930,908,972),B(866,948,908,972),
  nh(800,896),nh(864,896),nh(800,1024),nh(864,1024),nv(768,928),nv(768,992),nv(896,928),nh(864,960)]),
'northeast-halls':('Northeast Halls',[hall(x,y) for x in(1024,1152) for y in(896,1024)]+[hall(1088,960),
  H(1088,896),V(1024,960),V(1152,960),B(1076,994,1100,1036),B(1076,1012,1118,1036),
  nh(1056,896),nh(1120,896),nv(1024,928),nv(1024,992),nv(1152,928),nv(1152,992),nv(1088,992),nh(1120,1024)]),
'southwest-halls':('Southwest Halls',[hall(x,y) for x in(768,896) for y in(1152,1280)]+[hall(832,1216),
  V(896,1088),V(768,1216),V(896,1216),H(832,1280),B(802,1140,844,1164),B(820,1140,844,1182),
  nv(896,1056),nv(896,1120),nv(768,1184),nv(768,1248),nv(896,1184),nv(896,1248),nh(800,1280),nh(864,1280),
  nh(800,1152),nv(832,1184)]),
'southeast-halls':('Southeast Halls',[hall(x,y) for x in(1024,1152) for y in(1152,1280)]+[hall(1088,1216),
  V(1024,1088),H(960,1152),H(1088,1152),V(1152,1216),H(1088,1280),B(1012,1204,1036,1246),B(1012,1204,1054,1228),
  nv(1024,1056),nv(1024,1120),nh(928,1152),nh(992,1152),nh(1056,1152),nh(1120,1152),nv(1152,1184),nv(1152,1248),
  nh(1056,1280),nh(1120,1280),nv(1024,1248),nh(1056,1216)]),
}
fp={k:unary_union(v[1]).simplify(0) for k,v in A.items()}
# floor belongs to one area: the doorway strips that overlap go to the first
done=None
for k in fp:
    if done is not None: fp[k]=fp[k].difference(done)
    done=fp[k] if done is None else done.union(fp[k])
full=done
assert full.geom_type=='Polygon',full.geom_type
f=lambda v:str(int(v)) if v==int(v) else sys.exit(f'not whole {v}')
def d(c,close=False):
    c=list(c)
    if close: c=c[:-1]
    return 'M'+' L'.join(f(x)+','+f(y) for x,y in c)+(' Z' if close else '')
rim=full.boundary
out=[];n=0
for k,(name,_) in A.items():
    g=fp[k]; assert g.geom_type=='Polygon',(k,g.geom_type)
    fl=' '.join(d(r.coords,True) for r in [g.exterior,*g.interiors])
    out.append(f'<g id="{k}" data-name="{name}">')
    out.append(f'<path id="floor-{len([o for o in out if "floor-L0" in o])+1}" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{fl}"/>')
    ls=g.boundary.intersection(rim)
    ls=linemerge([l for l in getattr(ls,'geoms',[ls]) if l.length>0]) if ls.geom_type!='LineString' else ls
    for l in getattr(ls,'geoms',[ls]):
        l=l.simplify(0); c=list(l.coords); n+=1
        out.append(f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="{d(c,l.is_ring)}"/>')
    if k=='north-corridor': n=7   # wall-2 to wall-7 are gone; the other ids stay
    out.append('</g>')
s=open('drawing.svg').read().split('</defs>')[0]+'</defs>\n</svg>\n'   # the head only: the rest is the last drawing
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(out)+'\n</svg>'))
print(n,'walls'); 
