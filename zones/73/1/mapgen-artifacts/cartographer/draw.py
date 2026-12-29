import re
from shapely.geometry import box, LineString
from shapely.ops import unary_union
H,C,G=29,12,5   # half hall, half corridor, half opening (between path ends)
halls={}; corr={}
def h(w,*p):
    for q in p: halls[q]=w
def c(w,x,y,d): corr[(x,y)]=(w,d)
nw,ne,sw,se,en='north-west-wing','north-east-wing','south-west-wing','south-east-wing','south-corridor'
h(nw,(768,896),(896,896),(768,1024),(896,1024),(832,960))
h(ne,(1024,896),(1152,896),(1024,1024),(1152,1024),(1088,960))
h(sw,(768,1152),(896,1152),(768,1280),(896,1280),(832,1216))
h(se,(1024,1152),(1152,1152),(1024,1280),(1152,1280),(1088,1216))
for a in [(nw,832,896,'EW'),(nw,768,960,'NS'),(nw,832,1024,'EW'),(nw,896,960,'NW'),(nw,960,1024,'EW'),
 (ne,1088,896,'EW'),(ne,1024,960,'NS'),(ne,1152,960,'NS'),(ne,1088,1024,'NE'),(ne,1024,1088,'NS'),
 (sw,896,1088,'NS'),(sw,832,1152,'WS'),(sw,768,1216,'NS'),(sw,896,1216,'NS'),(sw,832,1280,'EW'),
 (se,1088,1152,'EW'),(se,1152,1216,'NS'),(se,1088,1280,'EW'),(se,1024,1216,'ES'),
 (en,960,1152,'ES'),(en,960,1216,'NS'),(en,960,1280,'NS'),(en,960,1344,'N')]: c(*a)
D={'N':(0,-1),'S':(0,1),'E':(1,0),'W':(-1,0)}
def reach(x,y,d):   # distance from a corridor's centre to the wall it ends on
    n=(x+64*D[d][0],y+64*D[d][1])
    if n in halls: return 64-H
    assert n in corr,(x,y,d); return 32
floor=[]; pieces=[]; gaps=[]
for (x,y),w in halls.items():
    p=box(x-H,y-H,x+H,y+H); floor.append(p); pieces.append((w,(x,y),p.exterior))
for (x,y),(w,ds) in corr.items():
    parts=[box(x-C,y-C,x+C,y+C)]
    for d in ds:
        r=reach(x,y,d); dx,dy=D[d]
        a=box(min(x-C,x+dx*r) if dx else x-C, min(y-C,y+dy*r) if dy else y-C,
              max(x+C,x+dx*r) if dx else x+C, max(y+C,y+dy*r) if dy else y+C); parts.append(a)
        px,py=x+dx*r,y+dy*r; gaps.append(box(px-G if dy else px-1,py-G if dx else py-1,px+G if dy else px+1,py+G if dx else py+1))
    if ds=='N': parts.append(box(x-C,y,x+C,y+30))
    p=unary_union(parts); floor.append(p); pieces.append((w,(x,y),p.exterior))
floor=unary_union(floor); assert floor.geom_type=='Polygon' ; print('holes',len(floor.interiors),floor.is_valid)
gaps=unary_union(gaps)
traced=[]
for m in re.finditer(r'<path id="([^"]+)"[^>]* d="([^"]+)"',open('walls.svg').read()):
    n=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
    if 'Z' not in m[2]: traced.append((m[1],LineString(n)))
used=set(); out={}; done=None
from shapely.ops import linemerge
def simp(g):
    g=g.simplify(0); q=[(round(a),round(b)) for a,b in g.coords]; return q
for w,ctr,ring in pieces:   # halls first; a corridor's end lies on the hall's line and is not drawn twice
    line=ring.difference(gaps)
    if done is not None: line=line.difference(done)
    done=ring if done is None else done.union(ring)
    if line.geom_type!='LineString': line=linemerge(line)
    for g in getattr(line,'geoms',[line]):
        if g.length<2: continue
        best=max(((t.intersection(g.buffer(3)).length,i) for i,t in traced if i not in used),default=(0,''))
        i=best[1] if best[0]>5 else 'auto'; used.add(i)
        out.setdefault(w,[]).append((i,simp(g)))
s=open('drawing.svg').read(); s=s[:s.index('</svg>')]
f=lambda q:'M'+' L'.join(f'{a},{b}' for a,b in q)
names={nw:'North-west wing',ne:'North-east wing',sw:'South-west wing',se:'South-east wing',en:'South corridor'}
q=[(round(a),round(b)) for a,b in floor.simplify(0).exterior.coords][:-1]
s+=f'<g id="halls" data-name="Halls and corridors">\n<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="{f(q)} Z"/>\n</g>\n'
k=0
for w in names:
    s+=f'<g id="{w}" data-name="{names[w]}">\n'
    for i,g in out[w]:
        if i=='auto': k+=1; i=f'wall-door-{k}'
        z=g[0]==g[-1]
        s+=f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{f(g[:-1] if z else g)}{" Z" if z else ""}"/>\n'
    s+='</g>\n'
open('out/drawing.svg','w').write(s+'</svg>\n'); print({w:len(v) for w,v in out.items()},k)
