import json
from shapely.geometry import shape,Point
from shapely.ops import unary_union
def load(f):
    return [(x['properties'],shape(x['geometry']).buffer(0)) for x in json.load(open(f))['features'] if 'Polygon' in x['geometry']['type']]
w=load('walkable.geojson'); r=load('reachable.geojson')
print(w[0][0], r[0][0])
W=unary_union([g for _,g in w]); R=unary_union([g for _,g in r])
for n,p in dict(ne=(782,854),sw=(782,1193),n=(1208,768),s=(1208,1280),e=(1464,1024),plate=(1208,735),ramp=(1250,768),ramp2=(780,1147),deck=(660,1024)).items():
    print(n,W.contains(Point(p)),R.contains(Point(p)))
print('holes in walkable')
for g in getattr(W,'geoms',[W]):
    for i in g.interiors:
        a=shape({'type':'Polygon','coordinates':[list(i.coords)]})
        if a.area>25: print([round(v) for v in a.bounds],round(a.area))
