import json
from shapely.geometry import shape,box
from shapely.ops import unary_union
W=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features'] if f['properties'].get('kind')=='walkable'])
R=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('reachable.geojson'))['features'] if f['properties'].get('kind')=='reachable'])
D=W.difference(R).intersection(box(700,540,830,820))
for g in sorted(getattr(D,'geoms',[D]),key=lambda g:-g.area)[:6]:
    # inscribed width
    lo,hi=0,30
    for _ in range(20):
        m=(lo+hi)/2
        if g.buffer(-m).is_empty: hi=m
        else: lo=m
    print([round(v) for v in g.bounds],round(g.area),'length~',round(g.length/2),'mean width',round(2*g.area/g.length,1),'max width',round(2*lo,1))
    for w in (8,10,12): 
        o=g.buffer(-w/2); print('  wider than',w,[ [round(v) for v in q.bounds] for q in getattr(o,'geoms',[o]) if not q.is_empty])
for y in range(560,800,12):
    r=[]
    from shapely.geometry import LineString
    for G in (D,):
        c=G.intersection(LineString([(700,y),(830,y)]))
        for q in getattr(c,'geoms',[c]):
            if not q.is_empty: r.append((round(q.bounds[0],1),round(q.bounds[2],1),round(q.length,1)))
    print(y,r)
