import json
g=json.load(open('walkable.geojson'))
f=g['features']; print(f[0]['properties'], f[0]['geometry']['type'], g.get('units'), {k:v for k,v in g.items() if k!='features'})
def inside(x,y,r):
    c=False
    for (a,b),(d,e) in zip(r,r[1:]+r[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
pts={'rab':[(872,580),(876,580),(880,584),(896,586),(912,582),(918,580),(876,572),(896,578)],
'spi':[(1338,752),(1340,748),(1334,768),(1340,786),(1346,750),(1350,790)],
'tig':[(1338,1264),(1340,1260),(1334,1280),(1340,1298)],
'wol':[(876,1468),(880,1464),(896,1462),(912,1466)],
'fal':[(580,1008),(576,1004),(584,1024),(580,1040)]}
for n,ps in pts.items():
  for x,y in ps:
    h=[]
    for q in f:
        G=q['geometry']; P=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]
        for p in P:
            if G['type'].endswith('Polygon') and inside(x,y,[tuple(c[:2]) for c in p[0]]) and not any(inside(x,y,[tuple(c[:2]) for c in r]) for r in p[1:]): h.append(q['properties'].get('level',q['properties']))
    print(n,x,y,h)
