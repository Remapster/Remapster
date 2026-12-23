import json,sys
def pip(p,r):
    x,y=p;c=False
    for i in range(len(r)):
        a,b=r[i],r[i-1]
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
for m in (1,2,3,4,5,6,15):
    d=json.load(open(f'maps/{m}/walkable.geojson'))
    print(m,{k:v for k,v in d.items() if k!='features'},len(d['features']))
    for f in d['features']:
        g=f['geometry'];c=g['coordinates'];ps=c if g['type']=='MultiPolygon' else [c]
        xs=[q[0] for p in ps for q in p[0]];ys=[q[1] for p in ps for q in p[0]]
        print('  ',json.dumps(f['properties'])[:260],[round(min(xs)),round(min(ys)),round(max(xs)),round(max(ys))])
