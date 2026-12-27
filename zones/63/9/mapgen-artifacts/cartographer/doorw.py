import json
from shapely.geometry import shape,LineString
from shapely.ops import unary_union
W=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features'] if f['properties'].get('kind')=='walkable']).buffer(.05)
for f in json.load(open('features.geojson'))['features']:
    b=shape(f['geometry']).bounds; cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2
    r=[]
    for o in (-8,-4,-2,-1,0,1,2,4,8):
        L=LineString([(cx-20,cy+o),(cx+20,cy+o)]) if b[2]-b[0]>b[3]-b[1] else LineString([(cx+o,cy-20),(cx+o,cy+20)])
        g=W.intersection(L); g=[g] if g.geom_type=='LineString' else list(g.geoms)
        i=0 if b[2]-b[0]>b[3]-b[1] else 1
        r.append((o,[tuple(round(c[i]) for c in q.coords) for q in g if q.length>1]))
    print(f['id'],r)
