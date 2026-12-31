import json
from shapely.geometry import shape,Point,LineString
from shapely.ops import unary_union
import math
for fn in ('reachable.geojson','walkable.geojson'):
    d=json.load(open(fn)); fs=d['features']; print(fn,len(fs),{k:v for k,v in fs[0]['properties'].items()})
    for cx in (864,1184):
        # rim midline hexagon, sampled
        o=[(813,1322),(774,1388),(826,1478),(902,1478),(954,1388),(915,1322)]
        i=[(827,1349),(804,1388),(841,1451),(887,1451),(924,1388),(901,1349)]
        m=[((a[0]+b[0])/2+cx-864,(a[1]+b[1])/2) for a,b in zip(o,i)]
        L=LineString(m); s=''
        gs=[shape(f['geometry']) for f in fs]
        gs=[g if g.is_valid else g.buffer(0) for g in gs]
        for k in range(0,int(L.length),2):
            p=L.interpolate(k); s+=''.join('#' if any(g.contains(p) for g in gs) else '.')
        print(cx,s)
        for f,g in zip(fs,gs):
            if g.intersects(L): print('  ',{k:v for k,v in f['properties'].items() if k in('level','h','id','area','doubtful','piece')},round(g.intersection(L).length))
