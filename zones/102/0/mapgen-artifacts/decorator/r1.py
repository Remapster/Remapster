import re,math,subprocess
exec(open('scratch/build.py').read().split('# ---- crag')[0])
s=subprocess.check_output(['git','show','HEAD:out/decor.svg'],text=True) if 0 else open('scratch/decor.r0.svg').read()
s=re.sub(r'<use id="tree-(56|57|58|59)"[^>]*/>\n','',s)
def shape(x,y,k): return Polygon([(x+a*k,y+b*k) for a,b in[(-14,-13),(0,-52),(14,-13),(2,0),(-2,0)]])
ob={'wall':W.buffer(2.5),'road':RL.buffer(4.5),'water':unary_union([w.buffer(3) for w in WAT])}
old=[]
for i,x,y,h in re.findall(r'id="(tree-\d+)"[^>]*x="([\d.]+)" y="([\d.]+)"[^>]*height="([\d.]+)"',s):
    k=float(h)/56; old.append((i,float(x)+16*k,float(y)+54*k))
new=[ # x y scale mirrored
(1240,1438,1.07,0),(1270,1420,.92,1),(1312,1418,.92,0),(1337,1432,1,1),
(806,1129,.92,0),(856,1128,.92,1),(930,1244,.95,0),(968,1258,1,1),
(645,1005,.95,0),(681,1013,1,1),
(660,912,.92,1),(694,936,.92,0)]
for n,(x,y,k,f) in enumerate(new):
    sh=shape(x,y,k); hit=[a for a,g in ob.items() if g.intersects(sh)]
    near=[(i,round(math.hypot(x-a,y-b))) for i,a,b in old if math.hypot(x-a,y-b)<30]
    opts=[]
    for dx in range(-24,25,2):
        for dy in range(-24,25,2):
            q=shape(x+dx,y+dy,k)
            if not any(g.intersects(q) for g in ob.values()) and all(math.hypot(x+dx-a,y+dy-b)>=30 for _,a,b in old): opts.append((math.hypot(dx,dy),x+dx,y+dy))
    if not opts: print(n,(x,y),'NO ROOM',hit,near); continue
    c,X,Y=min(opts); print(n,(x,y),'->',(X,Y),hit,near)
    old.append((f'tree-{n+62}',X,Y))
    t=f'<use id="tree-{n+62}" data-layer="decorations" href="#rm-conifer" x="{X-16*k:.1f}" y="{Y-54*k:.1f}" width="{32*k:.1f}" height="{56*k:.1f}"'+(f' transform="translate({2*X} 0) scale(-1 1)"' if f else '')+'/>\n'
    s=re.sub(r'(<g id="ground"[^>]*>\n(?:<(?!/g).*\n)*)',lambda m:m.group(1)+t,s,count=1)
open('out/decor.svg','w').write(s)
