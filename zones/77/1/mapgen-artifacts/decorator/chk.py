import json
from math import hypot
def pip(x,y,r):
    c=False
    for (a,b),(d,e) in zip(r,r[1:]+r[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
for n in ('reachable','walkable'):
    g=json.load(open(n+'.geojson'))
    fs=[]
    for f in g['features']:
        G=f['geometry']; ps=[G['coordinates']] if G['type']=='Polygon' else G['coordinates'] if G['type']=='MultiPolygon' else []
        fs.append((f.get('id'),f['properties'],ps))
    for cx,cy in((1144,864),(1144,1184)):
        for dx in (0,3,5,6,7,8,10,12,14,15,17,19,21):
            print(n,cy,dx,[(i,{k:v for k,v in p.items() if k in('level','kind','class','reach','doubtful')}) for i,p,ps in fs if any(pip(cx+dx+.3,cy+.3,q[0]) and not any(pip(cx+dx+.3,cy+.3,h) for h in q[1:]) for q in ps)])
