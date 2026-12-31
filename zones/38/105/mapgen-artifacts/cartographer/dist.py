import json,re
segs=[]
for m in re.finditer(r'<path id="wall[^>]* d="([^"]+)"',open('out/drawing.svg').read()):
    p=[tuple(map(int,q)) for q in re.findall(r'(\d+),(\d+)',m[1])];segs+=zip(p,p[1:]+p[:1])
def d(x,y):
    b=1e9
    for (a,c),(e,f) in segs:
        L=(e-a)**2+(f-c)**2 or 1;t=max(0,min(1,((x-a)*(e-a)+(y-c)*(f-c))/L));b=min(b,((x-a-t*(e-a))**2+(y-c-t*(f-c))**2)**.5)
    return b
r=[]
for f in json.load(open('stops.geojson'))['features']:
    r.append((round(max(d(*q[:2]) for q in f['geometry']['coordinates']),1),f['properties']['length'],f['geometry']['coordinates'][0]))
r.sort(reverse=True);print(len(r),r[:12],r[len(r)//2])
