import json,re,math
g=json.load(open('stops.geojson'))
fs=g['features']; print(len(fs), fs[0]['properties'], {k:v for k,v in g.items() if k!='features'})
t=open('out/drawing.svg').read()
segs=[]
for m in re.finditer(r'<path [^>]*data-layer="walls(?:-hidden)?"[^>]*d="([^"]*)"',t):
    for sub in m.group(1).split('M')[1:]:
        p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
        if 'Z' in sub:p.append(p[0])
        segs+=zip(p,p[1:])
def ds(p,s):
    (a,b),(c,d)=s;x,y=p;L=(c-a)**2+(d-b)**2
    u=0 if L==0 else max(0,min(1,((x-a)*(c-a)+(y-b)*(d-b))/L))
    return math.hypot(x-a-u*(c-a),y-b-u*(d-b))
rows=[]
for f in fs:
    c=f['geometry']['coordinates']
    if f['geometry']['type']!='LineString': c=[q for l in c for q in l]
    pts=[]
    for a,b in zip(c,c[1:]):
        n=max(1,int(math.dist(a[:2],b[:2])))
        pts+=[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for i in range(n)]
    pts.append(tuple(c[-1][:2]))
    far=[p for p in pts if min(ds(p,s) for s in segs)>5]
    if len(far)>=6: rows.append((len(far),len(pts),[round(v) for v in far[len(far)//2]],f['properties']))
rows.sort(key=lambda r:-r[0])
print(len(rows))
for r in rows[:45]: print(r)
