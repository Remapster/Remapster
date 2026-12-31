import json,re,math
s=open('drawing.svg').read()
segs=[]
for m in re.finditer(r'<path[^>]*id="wall-[^>]*>',s):
    d=re.search(r' d="([^"]*)"',m.group(0)).group(1)
    pts=[tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
    segs+=list(zip(pts,pts[1:]))
    if 'Z' in d: segs.append((pts[-1],pts[0]))
def dist(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; L=dx*dx+dy*dy
    t=0 if not L else max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/L))
    return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
print(len(segs))
n=0
for f in json.load(open('stops.geojson'))['features']:
    c=f['geometry']['coordinates']; m=[sum(q[i] for q in c)/len(c) for i in (0,1)]
    e=min(dist(m,*g) for g in segs); p=f['properties']
    if p['beyond']=='ground' or (e>6 and p['length']>5): n+=1; print(round(e),p['length'],p['beyond'],[round(v) for v in m])
print(n)
