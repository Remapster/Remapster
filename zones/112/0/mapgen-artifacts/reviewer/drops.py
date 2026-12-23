import re,sys,json
g=json.load(open('walkable.geojson'))
polys=[]
for f in g['features']:
    gm=f['geometry']; polys+= gm['coordinates'] if gm['type']=='MultiPolygon' else [gm['coordinates']] if gm['type']=='Polygon' else []
def inr(x,y,r):
    c=False
    for (a,b,*_),(e,h,*_) in zip(r,r[1:]+r[:1]):
        if (b>y)!=(h>y) and x<(e-a)*(y-b)/(h-b)+a: c=not c
    return c
bb=[(min(q[0] for q in p[0]),min(q[1] for q in p[0]),max(q[0] for q in p[0]),max(q[1] for q in p[0])) for p in polys]
def walk(x,y): return any(b[0]<=x<=b[2] and b[1]<=y<=b[3] and inr(x,y,p[0]) and not any(inr(x,y,h) for h in p[1:]) for p,b in zip(polys,bb))
rows=[]
n=0
for l in open(sys.argv[1]):
    m=re.search(r'\((\d+), (\d+)\) -> \((\d+), (\d+)\)\s+([\d.]+) yalm\s+(\S+) down to (\S+) yalm',l)
    if m:
        n+=1
        v=[float(k) for k in m.groups()]; mx,my=(v[0]+v[2])/2,(v[1]+v[3])/2
        if v[4]>=8 and any(walk(mx+a,my+b) for a in(-3,0,3) for b in(-3,0,3)): rows.append((v[4],l.strip()))
print(n,len(rows)); print('\n'.join(r for _,r in sorted(rows,reverse=True)[:80]))
