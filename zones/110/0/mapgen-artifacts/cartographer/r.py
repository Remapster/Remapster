import json
from shapely.geometry import shape,Point,LineString,box
from shapely.ops import unary_union
r=unary_union([shape(x['geometry']).buffer(0) for x in json.load(open('reachable.geojson'))['features'] if 'olygon' in x['geometry']['type']])
b=[shape(x['geometry']) for x in json.load(open('barriers.geojson'))['features']]
L={1:[(1350,791),(1357,810),(1358,835),(1377,881)],2:[(1418,945),(1436,979)],3:[(1480,1072),(1472,1090),(1471,1107)],4:[(1388,1289),(1365,1317),(1344,1354)]}
for k,v in L.items():
    l=LineString(v);bb=l.buffer(12).envelope
    d=r.intersection(l); print(k,l.length,'over reached',d.length, [ [round(c) for c in g.bounds] for g in getattr(d,'geoms',[d])][:20])
    print('  barriers',[(round(x.intersection(bb).length),[round(c) for c in x.intersection(bb).bounds]) for x in b if x.intersects(bb)])
c=r.intersection(box(1330,1280,1425,1395))
for g in getattr(c,'geoms',[c]): print(round(g.area),[round(x) for x in g.bounds])
