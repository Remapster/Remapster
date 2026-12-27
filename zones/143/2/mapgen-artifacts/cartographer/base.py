import json
from shapely.geometry import shape,box,Polygon
from shapely.ops import unary_union
def base():
    d=json.load(open('walkable.geojson'))
    g=unary_union([shape(f['geometry']).buffer(.05) for f in d['features'] if f['properties']['piece'] not in (3,8,289,1)])
    g=g.buffer(0.4,join_style=2,mitre_limit=2)
    g=g.buffer(1.5).buffer(-3).buffer(1.5)
    g=unary_union([Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>400]) for p in getattr(g,'geoms',[g])])
    g=g.difference(box(1092,825,1148,960))
    return [p for p in getattr(g,'geoms',[g]) if p.area>60]
if __name__=='__main__':
    for p in base():
        s=p.simplify(1.1)
        print(round(p.area),len(s.exterior.coords),[len(r.coords) for r in s.interiors],p.bounds)
        for r in [s.exterior,*s.interiors]:
            print('  seam pts',[(round(x),round(y)) for x,y in r.coords if 1088<x<1152 and 820<y<962 or 892<x<898 and 790<y<810 or y>828 and y<834 and 1174<x<1194])
