import json,re,math,collections
segs=[]
for m in re.finditer(r'<path id="((?:wall|ledge)[^"]*)"[^>]*? d="([^"]+)"',open('drawing.svg').read()):
    cur=[]
    for t in re.finditer(r'([MLZHV])\s*([-\d. ,]*)',m[2]):
        n=[float(x) for x in re.findall(r'-?[\d.]+',t[2])]
        if t[1]=='Z':
            if cur: segs.append((cur[-1],cur[0]))
            continue
        if t[1]=='M': cur=[]
        for i in range(0,len(n)-1,2):
            p=(n[i],n[i+1])
            if cur: segs.append((cur[-1],p))
            cur.append(p)
def dist(p):
    b=1e9
    for a,c in segs:
        dx,dy=c[0]-a[0],c[1]-a[1];L=dx*dx+dy*dy
        t=0 if L==0 else max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/L))
        b=min(b,math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy))
    return b
far=collections.defaultdict(list)
for f in json.load(open('barriers.geojson'))['features']:
    for p in f['geometry']['coordinates']:
        if dist(p)>9: far[(round(p[0]/32),round(p[1]/32))].append((p,f['properties']))
for k,v in sorted(far.items()):
    xs=[p[0][0] for p in v];ys=[p[0][1] for p in v];q=v[0][1]
    print((min(xs),min(ys)),(max(xs),max(ys)),len(v),q['kind'],q['drop'],q.get('most'),q['level'])
