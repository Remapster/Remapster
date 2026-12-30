import json,re
from collections import Counter
f=json.load(open('stops.geojson'))['features']
print(len(f),Counter(str(x['properties'].get('kind')) for x in f), f[0]['properties'] if f else '')
segs=[]
for m in re.finditer(r'<path [^>]*data-layer="(?:walls|interiors)"[^>]* d="([^"]+)"',open('out/drawing.svg').read()):
    for sub in m[1].split('M')[1:]:
        p=[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',sub)]
        if 'Z' in sub:p.append(p[0])
        segs+=zip(p,p[1:])
def d(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/((dx*dx+dy*dy) or 1)))
    return ((p[0]-a[0]-t*dx)**2+(p[1]-a[1]-t*dy)**2)**.5
for x in f:
    g=x['geometry'];L=[g['coordinates']] if g['type']=='LineString' else g['coordinates']
    pts=[p for l in L for p in l]
    m=max(min(d(p,a,b) for a,b in segs) for p in pts)
    if m>5: print(round(m,1),[round(c) for c in pts[0]],[round(c) for c in pts[-1]],{k:v for k,v in x['properties'].items() if k in('kind','beyond','from','down_to','height','length','long','drop')})
