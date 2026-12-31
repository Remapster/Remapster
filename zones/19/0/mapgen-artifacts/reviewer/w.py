import json
from shapely.geometry import shape,LineString
for f in('reachable.geojson','walkable.geojson'):
    g=json.load(open(f))
    for y in (780,786,790,795,797,800,804,1246,1250,1253,1256,1262,1270):
        L=LineString([(960,y),(1088,y)])
        out=[]
        for x in g['features']:
            s=shape(x['geometry']).buffer(0).intersection(L)
            if not s.is_empty: out.append((tuple(round(b) for b in s.bounds[::2]),s.geom_type,str({k:v for k,v in x['properties'].items() if k in('height','height_range','level','reached','id','state')})[:110]))
        print(f,y,out)
