# finds clumps of overlapping bushes near the game map's clusters, clear of every line; writes them into out/decor.svg
import re,random,math
from shapely.geometry import Polygon,LineString,Point,MultiPoint
from shapely.affinity import affine_transform
from shapely.ops import unary_union
def nums(s): return [float(v) for v in re.findall(r'-?\d+\.?\d*',s)]
def pts(d):
    n=nums(d); return list(zip(n[::2],n[1::2]))
dr=open('drawing.svg').read()
el={m[1]:m[2] for m in re.finditer(r'id="((?:wall|ledge|floor)-\w+)"[^>]* d="([^"]+)"',dr)}
land=Polygon(pts(el['wall-101'])); floor=Polygon(pts(el['floor-1'])).buffer(0)
lines=unary_union([LineString(pts(d)) for k,d in el.items() if not k.startswith('floor')]+[land.exterior])
from shapely.geometry import box
LIM={'north-west-1':box(925,940,978,1000),'north-west-2':box(982,925,1032,992),'east':box(1055,1012,1110,1066),'south':box(960,1088,1048,1134)}
free=land.difference(floor).difference(lines.buffer(5))
S={1:(88,54,44,51),2:(62,41,31,38),3:(32,25,16,23)}
F={}
for i in S:
    t=open(f'style/stencils/bush-{i}.svg').read(); t=t[t.index('<symbol'):]
    F[i]=Polygon(pts(re.search(r'floor_field" d="([^"]+)"',t)[1])).buffer(1.5).union(MultiPoint(pts(re.search(r'rm-s-detail" d="([^"]+)"',t)[1])).buffer(1.5)).convex_hull
def foot(b):
    i,x,y,s,m=b; w,h,ax,ay=S[i]; k=-s if m else s
    return affine_transform(F[i],[k,0,0,s,x-k*ax,y-s*ay])
C={ # clump: middle, sorts of bush, in the order tried
 'north':((1090,880),[2,2,3,3,3]),'north-west-1':((962,972),[3,3,3]),'north-west-2':((1006,964),[2,3,3,3]),
 'north-east':((1070,975),[2,3,3]),'west':((936,1013),[2,3,3,3]),'east':((1078,1044),[2,3,3,3]),'south':((1000,1112),[1,2,3,3])}
random.seed(79); out=[]; used=[]
for name,(c,kinds) in C.items():
    best=None
    avoid=unary_union(used).buffer(5) if used else Point(0,0)
    for _ in range(8000):
        cl=[];fs=[];score=0
        for i in kinds:
            for _t in range(25):
                b=(i,round(c[0]+random.uniform(-32,32)),round(c[1]+random.uniform(-22,32)),random.choice([.95,1,1.05]),random.random()<.5)
                f=foot(b)
                if not free.contains(f) or (name in LIM and not LIM[name].contains(f)) or f.intersects(avoid): continue
                if fs:
                    u=unary_union(fs); o=f.intersection(u).area/f.area
                    if not .1<o<.35: continue
                    if any(q[0]==i and i!=3 and q[4]==b[4] for q in cl): continue
                cl.append(b);fs.append(f);break
        if len(cl)<2: continue
        g=unary_union(fs).centroid
        score=unary_union(fs).area/25-math.dist((g.x,g.y),c)*3
        if best is None or score>best[0]: best=(score,cl,fs)
    if not best: print(name,'none');continue
    used+=best[2]; print(name,[b[:3] for b in best[1]],[round(v) for v in unary_union(best[2]).bounds],'clear',round(unary_union(best[2]).distance(lines),1))
    out+=[(name,n,b) for n,b in enumerate(sorted(best[1],key=lambda b:b[2]),1)]
new=''
for name,n,(i,x,y,s,m) in out:
    w,h,ax,ay=S[i]; t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    new+=f'<use id="bush-{name}-{n}" data-layer="decorations" href="#rm-bush-{i}" x="{x-ax*s:g}" y="{y-ay*s:g}" width="{w*s:g}" height="{h*s:g}"{t}/>\n'
o=open('out/decor.svg').read()
o=re.sub(r'<use id="(hill|bush)-[^>]*/>\n','',o)
o=re.sub(r'(<path id="water.pond-edge"[^>]*/>\n)',lambda m:m[1]+new,o)
open('out/decor.svg','w').write(o)
