import json
w=json.load(open('walkable.geojson'))
f=w['features'][0]; print(f['properties'], f['geometry']['type'])
r=json.load(open('barriers.geojson'))
for f in r['features']:
    p=f['properties']; g=f['geometry']; c=g['coordinates']
    while isinstance(c[0][0],list): c=c[0]
    print(p,[round(sum(q[i] for q in c)/len(c)) for i in(0,1)])
