import json
d=json.load(open('stops.geojson'))
def fl(c):
    if isinstance(c[0],(int,float)): yield c
    else:
        for y in c: yield from fl(y)
for n,b in {'fences':(825,1040,945,1190),'wall-27':(1462,1225,1505,1300),'wall-30/31':(1562,1318,1620,1395),'wall-3..9':(735,826,870,890),'wall-22..25':(1215,1165,1275,1235)}.items():
    c={}
    for x in d['features']:
        p=list(fl(x['geometry']['coordinates']))
        if all(b[0]<=q[0]<=b[2] and b[1]<=q[1]<=b[3] for q in p):
            k=(x['properties']['kind'],x['properties'].get('beyond')); c.setdefault(k,[0,0]); c[k][0]+=1; c[k][1]+=x['properties']['length']
    print(n,c)
r=json.load(open('reachable.geojson')); print(len(r['features']),[ (x['properties']) for x in r['features']][:4])
