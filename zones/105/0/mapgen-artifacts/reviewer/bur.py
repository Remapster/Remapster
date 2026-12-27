import json,re
g=json.load(open('walkable.geojson'))
print(g['features'][0]['properties'], len(g['features']))
s=open('drawing.svg').read()
fl=re.findall(r'<path[^>]*id="(floor-[^"]+)"[^>]*>',s)
D={}
for m in re.finditer(r'<(path|polygon)[^>]*>',s):
    t=m.group(0); i=re.search(r'\bid="([^"]+)"',t); d=re.search(r'\b(?:d|points)="([^"]+)"',t)
    if i and d and i.group(1).startswith('floor-'):
        n=[float(x) for x in re.findall(r'-?\d+\.?\d*',d.group(1))]
        D[i.group(1)]=(min(n[::2]),min(n[1::2]),max(n[::2]),max(n[1::2]))
        if i.group(1) in('floor-20','floor-21'): print(t[:500])
def pts(c):
    if isinstance(c[0],(int,float)): yield c
    else:
        for x in c: yield from pts(x)
for f in g['features']:
    p=f['properties']
    if p.get('level')==1:
        P=list(pts(f['geometry']['coordinates'])); xs=[q[0] for q in P]; ys=[q[1] for q in P]
        b=(min(xs),min(ys),max(xs),max(ys))
        cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2
        near=[(k,v) for k,v in D.items() if v[2]-v[0]<70 and abs((v[0]+v[2])/2-cx)<30 and abs((v[1]+v[3])/2-cy)<30]
        print(p.get('piece') or p.get('id'),[round(x) for x in b],near)
