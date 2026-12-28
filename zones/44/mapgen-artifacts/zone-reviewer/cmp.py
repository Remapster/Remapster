import json
def area(r): return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1])))/2
R={}
for m in '12':
    g=json.load(open(f'maps/{m}/walkable.geojson')); print(m,{k:v for k,v in g.items() if k!='features'},len(g['features']))
    print(g['features'][0]['properties'])
    hs=[];tot=0
    for f in g['features']:
        G=f['geometry'];P=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]
        for p in P:
            tot+=area(p[0])
            for h in p[1:]:
                x=[q[0] for q in h];y=[q[1] for q in h];hs.append((round(sum(x)/len(x)),round(sum(y)/len(y)),round(area(h),1)))
    print('area',tot,'holes',sorted(hs,key=lambda h:-h[2])[:40])
