import json,re,math
s=open('drawing.svg').read()
els=[]
for m in re.finditer(r'<path\b[^>]*>',s):
    t=m.group(0); g=lambda a:(re.search(r'\b'+a+r'="([^"]*)"',t) or [0,''])[1]
    subs=[]
    for p in re.findall(r'M[^M]*',g('d')):
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',p)]
        subs.append((list(zip(n[::2],n[1::2])),'Z' in p.upper()))
    els.append((g('id'),g('class'),subs,set(re.findall('[A-Za-z]',g('d')))))
floors=[e for e in els if e[0].startswith('floor')]; walls=[e for e in els if e[0].startswith('wall')]
print(len(floors),len(walls),set().union(*[e[3] for e in els]))
def inside(p,e):
    c=False
    for pts,_ in e[2]:
        for (x1,y1),(x2,y2) in zip(pts,pts[1:]+pts[:1]):
            if (y1>p[1])!=(y2>p[1]) and p[0]<(x2-x1)*(p[1]-y1)/(y2-y1)+x1:c=not c
    return c
def dist(p,e):
    b=1e9
    for pts,z in e[2]:
        for (x1,y1),(x2,y2) in zip(pts,pts[1:]+(pts[:1] if z else [])):
            L=(x2-x1)**2+(y2-y1)**2; t=max(0,min(1,((p[0]-x1)*(x2-x1)+(p[1]-y1)*(y2-y1))/L)) if L else 0
            b=min(b,math.hypot(p[0]-x1-t*(x2-x1),p[1]-y1-t*(y2-y1)))
    return b
for f in json.load(open('stops.geojson'))['features']:
    c=f['geometry']['coordinates']; pr=f['properties']; pts=[]
    if f['geometry']['type']!='LineString': c=[q for l in c for q in l]
    for a,b in zip(c,c[1:]):
        n=max(1,int(math.dist(a,b)))
        pts+=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n+1)]
    r=[p for p in pts if any(inside(p,e) for e in floors)]
    if not r: continue
    q=max(r,key=lambda p:min(dist(p,e) for e in walls)); w=min((dist(q,e),e[0]) for e in walls)
    if w[0]>2.5: print(pr['kind'],pr.get('beyond'),'len',pr['length'],'on floor',len(r),'of',len(pts),'far pt',[round(x,1) for x in q],'wall %.1f %s'%w,c[0],c[-1],pr.get('fall'),pr.get('way_back'))
