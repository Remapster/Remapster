import json
from shapely.geometry import shape,Point,box
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
fs=[(f['properties']['level'],f['properties']['piece'],f['properties']['h'],shape(f['geometry']).buffer(0)) for f in g['features']]
u=unary_union([s for *_,s in fs])
def show(n,b):
    r=u.intersection(box(*b))
    print(n)
    for p in getattr(r,'geoms',[r]):
        if p.area<3: continue
        print('  ',[(round(x),round(y)) for x,y in p.simplify(.8).exterior.coords][:40])
        for h in p.interiors:
            from shapely.geometry import Polygon
            if Polygon(h).area>2: print('    hole',round(Polygon(h).area),[(round(x),round(y)) for x,y in Polygon(h).simplify(.6).exterior.coords][:14])
show('alcove',(1048,840,1084,860)); show('alcN',(928,738,954,760)); show('alc3',(1120,1124,1146,1143))
show('hall',(724,1044,812,1196)); show('sump',(905,722,935,750)); show('sump2',(1100,1106,1130,1134))
show('ch1',(650,1098,735,1142)); show('ch2',(1034,1020,1078,1078)); show('ne',(1160,760,1200,800)); show('e',(1300,910,1350,945)); show('se',(1220,1080,1290,1160)); show('s',(1030,1170,1092,1222))
