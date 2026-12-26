import json
from pathlib import Path
d=json.load(open('walkable.geojson'))
for f in d['features']:
    p=f['properties'];g=f['geometry']
    ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for q in ps:
        xs=[c[0] for c in q[0]];ys=[c[1] for c in q[0]]
        print({k:v for k,v in p.items() if k in('id','level','reached','area')},len(q[0]),min(xs),min(ys),max(xs),max(ys))
        for n,b in (('road',(1318,1155,1445,1212)),('tunnel',(740,842,790,868)),('bridge',(462,935,536,953))):
            pts=[(round(x,1),round(y,1)) for x,y,*_ in q[0] if b[0]<x<b[2] and b[1]<y<b[3]]
            if pts: print(n,pts)
