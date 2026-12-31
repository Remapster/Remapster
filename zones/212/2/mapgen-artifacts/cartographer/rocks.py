import json
def inside(p,r):
    x,y=p;c=False
    for (a,b),(d,e) in zip(r,r[1:]+r[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a:c=not c
    return c
P=[(799,1058),(928,798),(799,980),(1400,991),(929,737),(978,800),(643,1128),(1056,1053),(1312,861),(744,895),(1196,812),(1308,1059),(1385,1035),(1098,1053)]
for f in('reachable','walkable'):
    d=json.load(open(f+'.geojson'))
    print(f,set(json.dumps({k:v for k,v in x['properties'].items()}) for x in d['features']) if len(d['features'])<20 else '')
    for p in P:
        r=[]
        for i,x in enumerate(d['features']):
            g=x['geometry'];polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
            for q in polys:
                if inside(p,q[0]):
                    h=[k for k in q[1:] if inside(p,k)]
                    r.append((i,'in hole' if h else 'floor'))
        print(p,r)
