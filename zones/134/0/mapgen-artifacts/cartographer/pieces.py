import json
from shapely.geometry import shape,box
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
B={'gate':(1165,495,1326,592),'west':(645,1345,712,1370),'south':(1058,1405,1082,1462),'xarc':(700,775,832,826),
'nw':(744,884,760,910),'n':(1096,884,1112,910),'mid':(1000,1044,1016,1070),'sw':(852,1192,876,1208),'s':(1064,1300,1080,1324),'e':(1204,1032,1228,1048)}
for k,b in B.items():
    print('==',k)
    for f in d['features']:
        g=shape(f['geometry'])
        if not g.is_valid: g=g.buffer(0)
        c=g.intersection(box(*b))
        if c.area>3: print({a:v for a,v in f['properties'].items() if not isinstance(v,(list,dict))},[round(v,1) for v in c.bounds],'whole',[round(v) for v in g.bounds],round(c.area,1))
