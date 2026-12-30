import json,re
from math import hypot
segs=[]
for d in re.findall(r'<path[^>]*data-layer="walls[^"]*"[^>]* d="([^"]+)"',open('out/drawing.svg').read()):
    p=[tuple(map(float,q)) for q in re.findall(r'[ML]\s*([\d.]+) ([\d.]+)',d)]
    segs+=zip(p,p[1:])
def ds(x,y):
    b=1e9
    for (a,c),(e,f) in segs:
        l=(e-a)**2+(f-c)**2; t=max(0,min(1,((x-a)*(e-a)+(y-c)*(f-c))/l)) if l else 0
        b=min(b,hypot(x-a-t*(e-a),y-c-t*(f-c)))
    return b
g=json.load(open('stops.geojson'))
fs=g['features'];print(len(fs),fs[0]['properties'],{k:v for k,v in g.items() if k!='features'})
for f in fs:
    c=f['geometry']['coordinates']
    if f['geometry']['type']!='LineString': c=[q for r in c for q in r]
    L=sum(hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(c,c[1:]))
    n=[q for q in c if ds(*q[:2])>9]
    if L>8 and len(n)*2>=len(c): print(round(L),c[0],c[-1],{k:v for k,v in f['properties'].items()})
