import json
def pts(c):
    if isinstance(c[0],(int,float)): yield c
    else:
        for x in c: yield from pts(x)
for f in ('stops.geojson','reachable.geojson','features.geojson'):
    try: d=json.load(open(f))
    except Exception as e: print(f,e); continue
    print('==',f,{k:v for k,v in d.items() if k!='features'})
    for x in d['features']:
        if not x.get('geometry'): continue
        p=list(pts(x['geometry']['coordinates'])); a=[q[0] for q in p]; b=[q[1] for q in p]
        bb=[round(v) for v in (min(a),min(b),max(a),max(b))]
        if bb[2]>1195 and bb[0]<1390 and bb[3]>640 and bb[1]<860 : print(bb,str(x['properties'])[:260])
