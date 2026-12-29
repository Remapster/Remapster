# Draws the west half and the middle, mirrors it about x=1024, writes out/drawing.svg.
import re
from shapely.geometry import box, LineString, Polygon, MultiLineString
from shapely.ops import unary_union, linemerge
from shapely.affinity import affine_transform
R=29;C=12
ch=lambda x,y: box(x-R,y-R,x+R,y+R)
def gap(x,y): return box(x-4,y-4,x+4,y+4)
arc=[(833,801),(844,790),(857,782),(870,776),(883,773),(909,773),(922,776),(935,782),(948,790),(959,801)]
nwhall=Polygon([(834,836),(843,836),(843,811)]+arc+[(949,811),(949,836),(958,836),(958,958),(834,958)])
swhall=box(834,1218,958,1342)
west={
 'northwest-hall':dict(name='Northwest Hall',halls=[nwhall],ch=[(896,1024)],
   cor=[box(800,884,834,908),box(756,884,800,908).union(box(756,884,780,928)),box(756,928,780,995),box(884,958,908,995)]),
 'west-chambers':dict(name='West Chambers',halls=[],ch=[(768,1024),(832,1088),(896,1152)],
   cor=[box(797,1012,844,1036).union(box(820,1012,844,1059)),box(861,1076,931,1100),box(820,1117,844,1164).union(box(820,1140,867,1164))]),
 'southwest-hall':dict(name='Southwest Hall',halls=[swhall],ch=[(960,1408)],
   cor=[box(884,1181,908,1218),box(884,1342,908,1376),box(884,1376,908,1420).union(box(884,1396,931,1420))]),
}
mid=dict(name='Central Chambers',halls=[],ch=[(1024,1024),(1024,1152),(1024,1280),(960,1088),(1088,1088)],
   cor=[box(948,1012,995,1036).union(box(948,1012,972,1059)),box(948,1117,972,1164).union(box(948,1140,995,1164)),box(1012,1181,1036,1251)])
mid['cor']+=[affine_transform(g,[-1,0,0,1,2048,0]) for g in mid['cor'][:2]]
gaps=[(800,896),(768,928),(768,995),(896,995),(797,1024),(832,1059),(861,1088),(931,1088),(832,1117),(867,1152),
 (896,1181),(896,1376),(931,1408),(995,1024),(960,1059),(960,1117),(995,1152),(1024,1181),(1024,1251)]
gaps+=[(2048-x,y) for x,y in gaps]
G=unary_union([gap(*p) for p in gaps])
m=lambda g:affine_transform(g,[-1,0,0,1,2048,0])
areas={}
for k,a in west.items():
    areas[k]=(a['name'],a['halls'],[ch(*c) for c in a['ch']],a['cor'])
areas['central-chambers']=(mid['name'],[],[ch(*c) for c in mid['ch']],mid['cor'])
for k,a in list(west.items()):
    n,h,c,r=areas[k]
    areas[k.replace('west','east')]=(n.replace('west','east').replace('West','East'),[m(x) for x in h],[m(x) for x in c],[m(x) for x in r])
allc=unary_union([x for a in areas.values() for x in a[2]]); allh=unary_union([x for a in areas.values() for x in a[1]])
floor=unary_union([x for a in areas.values() for t in a[1:] for x in t]).simplify(0)
assert floor.geom_type=='Polygon'
def lines(g):
    if g.is_empty: return []
    if g.geom_type=='LineString': gs=[g]
    else:
        gs=[x for x in g.geoms if x.geom_type=='LineString']
        j=linemerge(gs); gs=[j] if j.geom_type=='LineString' else list(j.geoms)
    return [x.simplify(0) for x in gs if x.length>.5]
d=lambda cs,z='':'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in cs)+z
def ring(r):
    cs=list(r.coords)[:-1]
    # start at a true corner
    return d(cs,' Z')
def closed(l):
    cs=list(l.coords)
    return d(cs[:-1],' Z') if cs[0]==cs[-1] else d(cs)
n=0;out=[]
fd=ring(floor.exterior)+''.join(' '+ring(i) for i in floor.interiors)
out.append(f'<g id="ground" data-name="Ground">\n<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{fd}"/>\n</g>')
led={'northwest-hall':('t88b69',0),'northeast-hall':('t27a45',1)}
bay=[(843,836),(877,836),(877,826),(878,818),(882,812),(889,808),(896,806),(903,808),(910,812),(914,818),(915,826),(915,836),(949,836)]
for k,(name,h,c,r) in areas.items():
    ls=[]
    corr=unary_union([x.buffer(0) for x in r])
    for x in h: ls+=lines(x.exterior.difference(unary_union([y.exterior for t in areas.values() for y in t[3]]).intersection(x.exterior).buffer(1e-6)))
    for x in c: ls+=lines(x.exterior.difference(G))
    for x in r:
        rest=x.exterior.difference(allc.buffer(1e-6)).difference(allh.buffer(1e-6)).difference(G)
        ls+=lines(rest)
    seen=[];o=[]
    for l in ls:
        for s in seen: l=l.difference(s.buffer(1e-3)) if not l.is_empty else l
        for q in lines(l):
            seen.append(q);n+=1
            o.append(f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="{closed(q)}"/>')
    if k in led:
        i,f=led[k];b=[(2048-x,y) for x,y in bay] if f else bay
        o.append(f'<path id="ledge-{i}" class="rm-s-wall_built" data-layer="walls" d="{d(b)}"/>')
    out.append(f'<g id="{k}" data-name="{name}">\n'+'\n'.join(o)+'\n</g>')
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(out)+'\n</svg>'))
print(n,'walls',floor.area,len(floor.interiors))
