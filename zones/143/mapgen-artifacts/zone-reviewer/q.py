import json,sys
def polys(g):
    return [g['coordinates']] if g['type']=='Polygon' else g['coordinates'] if g['type']=='MultiPolygon' else []
def inside(p,r):
    x,y=p;c=False
    for (a,b),(d,e) in zip(r,r[1:]+r[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a:c=not c
    return c
pts={1:[(860,985),(860,970),(896,800),(1184,832),(1118,1052),(1120,1040)],2:[(1118,871),(1120,893),(1120,850),(1120,840),(1080,869),(1160,869),(1118,1052),(1120,925),(1100,930),(1140,930),(896,800),(1184,832)],3:[(860,900),(850,925),(865,955),(860,990),(1120,790),(1080,805),(1160,805),(1120,807),(1120,829),(1118,988),(1100,866)]}
for m in (1,2,3):
    d=json.load(open(f'maps/{m}/walkable.geojson'))
    print('MAP',m,{k:v for k,v in d.items() if k!='features'},len(d['features']))
    for f in d['features'][:60]:
        xs=[p for q in polys(f['geometry']) for p in q[0]]
        print(f['properties'],[round(v) for v in (min(p[0] for p in xs),min(p[1] for p in xs),max(p[0] for p in xs),max(p[1] for p in xs))] if xs else '')
    for p in pts[m]:
        print(p,[i for i,f in enumerate(d['features']) for q in polys(f['geometry']) if inside(p,[tuple(v[:2]) for v in q[0]]) and not any(inside(p,[tuple(v[:2]) for v in h]) for h in q[1:])])
