import json
def inr(p,r):
    x,y=p;c=False
    for (a,b),(d,e) in zip(r,r[1:]+r[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a:c=not c
    return c
pts={1:{'t1920f':(1151,923),'t1f289':(1022,730),'t68210':(1215,986),'t441ea':(1283,803),'t0392b':(1346,673),'wall-8':(1036,865),'t7b60f':(827,880),'tce666':(1387,990),'t71b7e':(1340,1040)},2:{'north':(1247,783),'east':(1296,832),'south':(1247,963)}}
for m in pts:
    g=json.load(open(f'maps/{m}/walkable.geojson'));print(m,{k:str(v)[:300] for k,v in g.items() if k!='features'},len(g['features']))
    print(str(g['features'][0]['properties'])[:500])
    for n,p in pts[m].items():
        h=[]
        for i,f in enumerate(g['features']):
            G=f['geometry'];ps=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']] if G['type']=='Polygon' else []
            for q in ps:
                q=[[tuple(c[:2]) for c in r] for r in q]
                if inr(p,q[0]) and not any(inr(p,r) for r in q[1:]): h.append((i,str(f['properties'])[:160]))
        print(n,p,h or 'GAP')
