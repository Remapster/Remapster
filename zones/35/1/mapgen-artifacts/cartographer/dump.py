import json
from shapely.geometry import shape, box
g=json.load(open('walkable.geojson'))
p=max((shape(f['geometry']) for f in g['features'] if f['properties'].get('level')==0),key=lambda s:s.area)
s=p.simplify(1.2)
def show(name,b):
    q=s.intersection(box(*b))
    for part in getattr(q,'geoms',[q]):
        if part.geom_type!='Polygon': continue
        print(name,'EXT',[(round(x),round(y)) for x,y in part.exterior.coords])
        for r in part.interiors: print('   hole',[(round(x),round(y)) for x,y in r.coords])
show('west tower',(410,860,625,1120))
show('west middle',(680,860,1024,1320))
show('north',(980,470,1070,1000))
print('holes',len(p.interiors))
