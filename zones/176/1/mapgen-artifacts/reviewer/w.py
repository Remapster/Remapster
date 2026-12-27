import json,sys
x0,y0,x1,y1=map(float,sys.argv[1:5])
d=json.load(open('walkable.geojson'))
print({k:v for k,v in d.items() if k!='features'})
def pts(c):
    if isinstance(c[0],(int,float)): yield c
    else:
        for i in c: yield from pts(i)
for f in d['features']:
    P=list(pts(f['geometry']['coordinates'])); u=[p[0] for p in P]; v=[p[1] for p in P]
    if max(u)>x0 and min(u)<x1 and max(v)>y0 and min(v)<y1: print(f['properties'],[round(min(u)),round(min(v)),round(max(u)),round(max(v))],len(P))
