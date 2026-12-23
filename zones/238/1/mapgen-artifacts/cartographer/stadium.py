import json,math,sys
from shapely.geometry import shape, LineString, Point
from shapely.ops import unary_union
R={f['properties']['sub_area']:shape(f['geometry']) for f in json.load(open('rooms.geojson'))['features']}
def fit(ids):
    g=unary_union([R[i] for i in ids]).convex_hull
    mr=g.minimum_rotated_rectangle
    c=list(mr.exterior.coords)[:4]
    e1=(c[1][0]-c[0][0],c[1][1]-c[0][1]); e2=(c[2][0]-c[1][0],c[2][1]-c[1][1])
    L1=math.hypot(*e1);L2=math.hypot(*e2)
    if L1<L2: e1,e2,L1,L2=e2,e1,L2,L1
    u=(e1[0]/L1,e1[1]/L1); cx,cy=mr.centroid.x,mr.centroid.y
    return (cx,cy),u,L1,L2
for ids in ([384,386],[385,387],[384],[386],[385],[387]):
    (cx,cy),u,L,W=fit(ids)
    print(ids,'centre',round(cx,1),round(cy,1),'dir',round(math.degrees(math.atan2(u[1],u[0])),1),'len',round(L,1),'wid',round(W,1))

from shapely.geometry import box, Polygon
from shapely.ops import nearest_points
def stadium(c,deg,L,W):
    r=W/2; h=L/2-r; u=(math.cos(math.radians(deg)),math.sin(math.radians(deg)))
    a=(c[0]-u[0]*h,c[1]-u[1]*h); b=(c[0]+u[0]*h,c[1]+u[1]*h)
    return LineString([a,b]).buffer(r,quad_segs=3)
def opened(poly,doors):
    ring=LineString(poly.exterior.coords)
    cut=unary_union([ring.interpolate(ring.project(Point(x,y))).buffer(w/2) for x,y,w in doors])
    rest=ring.difference(cut)
    from shapely.ops import linemerge
    rest=linemerge(rest) if rest.geom_type=='MultiLineString' else rest
    parts=list(rest.geoms) if hasattr(rest,'geoms') else [rest]
    return ' '.join('M'+' L'.join(f'{round(x)},{round(y)}' for x,y in p.coords) for p in parts)
out={}
out[386]=opened(stadium((758.8,1228.8),22.5,92,36.7),[(745.7,1235.7,8.3)])
out[384]=opened(stadium((758.8,1228.8),22.5,92,36.7),[(765.9,1211.7,9.6),(742.8,1242.3,8.0)])
out[385]=opened(stadium((732.6,1325.3),22.5,38.4,36.8),[(736.8,1307,8.0)])
p387=stadium((717.2,1318.9),22.5,84.3,31.4).difference(box(741,1309,760,1321))
out[387]=opened(p387,[(741,1313.7,8.3)])
json.dump(out,open('scratch/rooms_hand.json','w'))
for k,v in out.items(): print(k,v)
