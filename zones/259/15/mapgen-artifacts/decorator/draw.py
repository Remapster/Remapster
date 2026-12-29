import re,subprocess
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
S='./'
d=re.search(r'id="floor-1"[^>]* d="([^"]+)"',open(S+'drawing.svg').read()).group(1)
rings=[[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',s)] for s in d.split('Z') if s.strip()]
floor=Polygon(rings[0])
print('floor valid',floor.is_valid)
low={'west-channel':('ground.west',box(724,928,836,992)),
 'garden':('ground.garden',unary_union([box(852,904,1092,1144),box(836,944,852,976),box(892,1144,924,1152),box(1020,1144,1052,1160)])),
 'stone-platform':('ground.platform',box(980,1160,1092,1272))}
# fills stop at the inner face of the 3 px wall lines; the openings between the chambers stay whole
W=1.5
allow=unary_union([g for _,g in low.values()]).difference(Polygon(rings[0])).buffer(-W,join_style='mitre')
def path(g):
    out=[]
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        if p.is_empty: continue
        for r in [p.exterior,*p.interiors]:
            c=[(round(x*2)/2,round(y*2)/2) for x,y in r.simplify(0).coords][:-1]
            out.append('M'+' L'.join(f'{x:g},{y:g}' for x,y in c)+' Z')
    return ' '.join(out)
def add(area,xml): subprocess.run([S+'mgpy',S+'svgq.py','add',area,xml],check=True,cwd=S)
for a,(i,g) in low.items():
    add(a,f'<path id="{i}" data-layer="decorations" class="rm-f-rock" d="{path(g.intersection(allow))}"/>')
for n,r in zip(('nw','ne','sw','se'),rings[1:]):
    add('garden',f'<path id="bed.{n}" data-layer="decorations" class="rm-f-vegetation" d="{path(Polygon(r).buffer(-W,join_style='mitre'))}"/>')
for k,x in enumerate(range(1198,1220,5),1):
    add('east-tunnel',f'<path id="stair.east-{k}" data-layer="stairs" class="rm-s-stair" d="M{x},1208 L{x},1224"/>')
