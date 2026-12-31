"""Round r0, 2026-12-31: the five remarks, on top of the decor as it stands. Run from the sandbox: ./mgpy scratch/r0.py"""
import re, json, math, subprocess
from shapely.geometry import Polygon, LineString, Point, box
from shapely import affinity
from shapely.ops import unary_union, nearest_points
D=subprocess.run(['git','show','97bcdc7:out/decor.svg'],capture_output=True,text=True,check=True).stdout
DR=open('drawing.svg').read()
sub=lambda d:[[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',s)] for s in d.split('M')[1:]]
el=lambda s:[(m[1],m[2],m[3]) for m in re.finditer(r'<path id="([^"]+)" class="([^"]+)"[^>]*? d="([^"]+)"',s)]
walls={i:LineString(sub(d)[0]) for i,c,d in el(DR) if 'rm-s-wall' in c}
floor=unary_union([Polygon(sub(d)[0],sub(d)[1:]) for i,c,d in el(DR) if 'floor_field' in c])
W=unary_union(list(walls.values()))
# grass: closed curves whose corners are the old points, scaled back to the old area
def curve(pts,steps=12):
    out=[];n=len(pts);mid=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2)
    for k in range(n):
        a,c,b=mid(pts[k-1],pts[k]),pts[k],mid(pts[k],pts[(k+1)%n])
        for t in range(steps):
            t/=steps; out.append(tuple((1-t)**2*a[j]+2*t*(1-t)*c[j]+t*t*b[j] for j in(0,1)))
    return Polygon(out)
def grass(m):
    pts=[p for p in sub(m[2])[0]]; old=Polygon(pts); q=pts
    for _ in range(6):
        c=curve(q); s=math.sqrt(old.area/c.area); g=affinity.translate(affinity.scale(Polygon(q),s,s,origin=c.centroid),old.centroid.x-c.centroid.x,old.centroid.y-c.centroid.y); q=list(g.exterior.coords)[:-1]
    q=[(round(x),round(y)) for x,y in q]; new=curve(q)
    f=lambda v:f'{v:g}'; mid=lambda a,b:f'{f((a[0]+b[0])/2)},{f((a[1]+b[1])/2)}'
    n=len(q); d='M'+mid(q[-1],q[0])+' '+' '.join(f'Q{f(q[k][0])},{f(q[k][1])} {mid(q[k],q[(k+1)%n])}' for k in range(n))+' Z'
    print(m[1],'area',round(old.area),round(new.area),'same',round(old.intersection(new).area/old.union(new).area,2),'box',old.bounds,[round(v) for v in new.bounds],'wall',round(new.distance(W),1))
    return m[0].replace(m[2],d)
D=re.sub(r'<path id="(grass-\d)"[^>]* d="([^"]+)"/>',grass,D)
# trees: tree-23 down 13, tree-36 left 11
D=D.replace('id="tree-23" data-layer="decorations" href="#rm-tree" x="1144.7" y="1107.0"','id="tree-23" data-layer="decorations" href="#rm-tree" x="1144.7" y="1120.0"')
D=D.replace('x="1268" y="1392" width="44" height="52" transform="translate(2580 0) scale(-1 1)"','x="1257" y="1392" width="44" height="52" transform="translate(2558 0) scale(-1 1)"')
# tree-4 and tree-9 touched the line too: 4 px right and 2 down, 5 px right
def shift(i,dx,dy):
    global D
    def f(m):
        x,y=float(m[2])+dx,float(m[4])+dy; t=m[6]
        t=re.sub(r'translate\((\d+) 0',lambda q:f'translate({int(q[1])+2*dx} 0',t)
        return f'{m[1]}{x:.1f}{m[3]}{y:.1f}{m[5]}{t}'
    D,n=re.subn(rf'(<use id="{i}" [^>]*?x=")([\d.]+)(" y=")([\d.]+)(")([^>]*>)',f,D); assert n==1
shift('tree-4',4,2); shift('tree-9',5,0)
# spire
D=re.sub(r'<path id="spire[^"]*"[^>]*/>\n','',D)
SP='<use id="spire" data-layer="landmarks" href="#rm-spire" x="1148.5" y="858" width="71" height="85"/>\n'
# grid signs
R=json.load(open('decorator.feedback.json'))['remarks']; T=next(r for r in R if r['id']=='grid-signs-at-edges')['text']
ST=json.load(open('style/stencils.json'))
rects={k:[] for k in(1,2,3)}
for k in rects:
    s=open(f'style/stencils/grid-edge-{k}.svg').read(); d=re.search(r'rm-f-ink_deco" d="([^"]+)"',s)[1]
    for p in d.split('M')[1:]:
        v=[float(x) for x in re.findall(r'[\d.]+',p)]; rects[k].append(box(min(v[0::2]),min(v[1::2]),max(v[0::2]),max(v[1::2])))
def stamp(k,X,Y,w,m,a):
    s=ST[f'grid-edge-{k}']; f=w/s['size_px'][0]; ax,ay=s['anchor_px']
    g=affinity.translate(unary_union(rects[k]),-ax,-ay); g=affinity.scale(g,-f if m else f,f,origin=(0,0))
    return affinity.translate(affinity.rotate(g,a,origin=(0,0)),X,Y),f
def use(n,k,X,Y,w,m,a,f):
    s=ST[f'grid-edge-{k}']; ax,ay=s['anchor_px']; t=[]; g=lambda v:f'{round(v,1):g}'
    if a: t.append(f'rotate({a} {X} {Y})')
    if m: t.append(f'translate({2*X} 0) scale(-1 1)')
    return f'<use id="grid-{n}" data-layer="decorations" href="#rm-grid-edge-{k}" x="{g(X-ax*f)}" y="{g(Y-ay*f)}" width="{w}" height="{g(s["size_px"][1]*f)}"'+(f' transform="{" ".join(t)}"' if t else '')+'/>\n'
P=[];parts=re.split(r'(upright:|by 90 degrees:|by 180 degrees:|by 270 degrees:)',T)
for h,b in zip(parts[1::2],parts[2::2]):
    a={'upr':0,'by ':0}.get(h[:3],0) if h=='upright:' else int(h.split()[1])
    P+=[(c,int(x),int(y),int(k),int(w),bool(m),a) for c,x,y,k,w,m in re.findall(r'([A-O]-\d+) \((\d+), (\d+)\) (\d), (\d+)( m)?',b)]
print(len(P),'pieces')
MOVE=json.load(open('scratch/moves.json')) if __import__('os').path.exists('scratch/moves.json') else {}
groups={'northwest-island':[], 'north-island':[],'west-island':[],'southwest-island':[],'southeast-island':[]}
own={i:Polygon(sub(d)[0]) for i,c,d in el(DR) if 'floor_field' in c}; names=dict(zip(['floor-1','floor-2','floor-4','floor-5','floor-6'],groups))
trees=[]
def shape(kind):
    s=open(f'style/stencils/{kind}.svg').read(); s=s[s.index('<symbol'):s.index('</symbol')]; o=[]
    for d in re.findall(r' d="([^"]+)"',s):
        v=[float(x) for x in re.findall(r'-?[\d.]+',re.sub(r'(?<=\d)-',' -',d))]
        if len(v)>=6: o.append(Polygon(list(zip(v[0::2],v[1::2]))).convex_hull)
    return unary_union(o)
KIND={k:shape(k) for k in('tree','palm')}
for m in re.finditer(r'<use id="((?:tree|palm)-\d+)"[^>]* x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',D):
    x,y,w,h=map(float,m.groups()[1:]); kind=m[1].split('-')[0]; k=44 if kind=='tree' else 48; t=re.search(r'translate\(([\d.]+) 0\)',D[m.end():m.end()+60].split('/>')[0])
    g=affinity.translate(affinity.scale(KIND[kind],w/k,h/52,origin=(0,0)),x,y)
    if t: g=affinity.translate(affinity.scale(g,-1,1,origin=(0,0)),float(t[1]),0)
    trees.append((m[1],g))
for i,g in trees:
    if g.distance(W)<4 or m[1] in('tree-23','tree-36') and i in('tree-23','tree-36'): print('tree near wall',i,round(g.distance(W),1),[round(v) for v in g.bounds])
S=[]
for n,(c,X,Y,k,w,m,a) in enumerate(P,1):
    dx,dy=MOVE.get(str(n),(0,0)); X+=dx;Y+=dy
    g,f=stamp(k,X,Y,w,m,a); S.append((n,g)); pt=Point(X,Y)
    near=min(own,key=lambda i:pt.distance(own[i])); groups[names[near]].append(use(n,k,X,Y,w,m,a,f))
    v={0:(0,-1),90:(1,0),180:(0,1),270:(-1,0)}[a]
    # along the piece's own axis: where the wall crosses
    ray=LineString([(X-20*v[0],Y-20*v[1]),(X+20*v[0],Y+20*v[1])]).intersection(W)
    hit=[] if ray.is_empty else [round((q.x-X)*v[0]+(q.y-Y)*v[1],1) for q in getattr(ray,'geoms',[ray]) if hasattr(q,'x')]
    inward=floor.contains(Point(X-6*v[0],Y-6*v[1])); out=not floor.contains(Point(X+6*v[0],Y+6*v[1]))
    ov=g.intersection(floor); deep=0 if ov.is_empty else max(Point(q).distance(W) for gg in getattr(ov,'geoms',[ov]) for q in (gg.exterior.coords if hasattr(gg,'exterior') else gg.coords))
    print(n,c,(X,Y),k,w,'m' if m else '-',a,'edge at',hit,'floor behind',inward,'open ahead',out,'on floor px2',round(ov.area),'deep',round(deep,1), 'tree',[i for i,t in trees if t.intersects(g)])
for i,(a,g) in enumerate(S):
    for b,h in S[i+1:]:
        if g.distance(h)<8: print('pieces close',a,b,round(g.distance(h),1))
for gid,l in groups.items():
    if gid=='north-island': l.append(SP)
    D=re.sub(rf'(<g id="{gid}"[^>]*>\n)(.*?)(</g>)',lambda m:m[1]+m[2]+''.join(l)+m[3],D,flags=re.S)
open('out/decor.svg','w').write(D)
L=json.load(open('labels.json')); e=L['labels'][0]; e.pop('arrow',None)
e['label'].update(offset=[106,160]); e['note']='exits: the name of z0k0; stands right of the tower, without arrow or leader, by the remark spire-no-exit-arrow'
json.dump(L,open('out/labels.json','w'),indent=2)
