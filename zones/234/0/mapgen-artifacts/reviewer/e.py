import json
def inr(p,r):
    x,y=p;c=False
    for i in range(len(r)):
        a,b=r[i],r[i-1]
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
for p in [(1415,1042),(1124,1208)]:
    for f in json.load(open('reachable.geojson'))['features']:
        g=f['geometry'];P=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'] if g['type']=='MultiPolygon' else []
        for q in P:
            if inr(p,q[0]) and not any(inr(p,h) for h in q[1:]): print(p,str(f['properties'])[:200])
p='out/report.md';r=open(p).read()
a="- doors: all lie in gold buildings (R-06)."
assert a in r
open(p,'w').write(r.replace(a,"- doors: all but _6is lie in gold buildings (R-06); for _6is see below."))
