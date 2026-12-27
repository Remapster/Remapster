import json
from shapely.geometry import shape
d=json.load(open('walkable.geojson'))
for f in d['features']:
    p=f['properties']; s=shape(f['geometry'])
    if p['h'][0]<-5.5: print(p,[round(x) for x in s.bounds],round(s.area))
def show(i,box):
    s=shape(d['features'][i]['geometry'])
    for r in s.interiors:
        c=r.centroid
        if box[0]<c.x<box[2] and box[1]<c.y<box[3]: print([(round(x),round(y)) for x,y in r.coords])
show(0,(990,1050,1060,1120)); show(3,(990,540,1060,610))
print([(round(x),round(y)) for x,y in shape(d['features'][3]['geometry']).exterior.coords if x>1115])
