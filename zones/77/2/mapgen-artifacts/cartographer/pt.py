import json
def rings(f):
    for x in json.load(open(f))['features']:
        g=x['geometry']; ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'] if g['type']=='MultiPolygon' else []
        for p in ps: yield x,p
def inr(x,y,r):
    c=False
    for i in range(len(r)):
        (a,b),(d,e)=r[i-1][:2],r[i][:2]
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
W=list(rings('walkable.geojson'));R=list(rings('reachable.geojson'))
print({k:v for k,v in W[0][0]['properties'].items()}, len(W),len(R),[ {k:v for k,v in r[0]['properties'].items()} for r in R][:4])
pts={'1372,896':0,'1372,1152':0,'1052,832':0,'1052,1472':0,'1308,704':0,'1308,1344':0,'1180,704':0,'988,1408':0,'1116,1024':0,'1052,576':0,'988,512':0}
for k in pts:
    x,y=map(float,k.split(','))
    v=y in(576,704,832,1344,1472)
    o=[]
    for n in (W,R):
        o.append(''.join('1' if any(inr(x+(0 if v else d)+.3,y+(d if v else 0)+.3,p[0]) and not any(inr(x+(0 if v else d)+.3,y+(d if v else 0)+.3,h) for h in p[1:]) for _,p in n) else '0' for d in range(-10,11)))
    print(k,o)
